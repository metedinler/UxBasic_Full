import importlib.util
from contextlib import contextmanager
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import subprocess
import sys
import unittest
from unittest.mock import patch

SPEC=importlib.util.spec_from_file_location("knowledge_watch",Path(__file__).resolve().parents[2]/"tools/maintenance/uxb_knowledge_watch.py")
watch=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(watch)

class WatchStateTests(unittest.TestCase):
    @contextmanager
    def isolated_cloud_cycle(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d)
            root=base/'uxb'; root.mkdir()
            state_dir=base/'state'; state_dir.mkdir()
            compiler=base/'compiler.exe'; compiler.write_bytes(b'identity fixture; never executed')
            source='b'*64
            state={'mapped_source':source,'cloud_source':'previous_source'}
            with patch.object(watch,'STATE',state_dir), patch.object(watch,'V4',base/'v4'), \
                 patch.object(watch,'ROOT',root), patch.object(watch,'WORKSPACE',base), \
                 patch.object(watch,'snapshot',return_value=(source,0,1)), \
                 patch.object(watch.shutil,'disk_usage',return_value=SimpleNamespace(free=16*1024**3)), \
                 patch.object(watch,'answer_model_loaded',return_value=False), \
                 patch.object(watch,'command') as command:
                yield compiler,source,state,command

    def test_matching_compiler_pin_runs_cloud_and_rag(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            binary=hashlib.sha256(compiler.read_bytes()).hexdigest()
            state['cloud_validation_blocked']={'reason':'old_block'}
            watch.cycle(state,8,120,compiler,compiler_sha256=binary,compiler_source_fingerprint=source)
            self.assertEqual([call.args[1] for call in command.call_args_list],['cloud.log','rag.log'])
            self.assertEqual(state['cloud_source'],source)
            self.assertEqual(state['cloud_compiler_identity']['mode'],'pinned')
            self.assertEqual(state['cloud_compiler_identity']['observed_sha256'],binary)
            self.assertNotIn('cloud_validation_blocked',state)

    def test_binary_pin_mismatch_blocks_cloud_but_rag_continues(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            watch.cycle(state,8,120,compiler,compiler_sha256='0'*64,compiler_source_fingerprint=source)
            self.assertEqual([call.args[1] for call in command.call_args_list],['rag.log'])
            self.assertEqual(state['cloud_source'],'previous_source')
            self.assertEqual(state['cloud_validation_blocked'],{'reason':'compiler_binary_mismatch','stage':'before_cloud'})
            self.assertEqual(state['phase'],'idle')

    def test_unreadable_pinned_compiler_blocks_cloud_but_rag_continues(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            binary=hashlib.sha256(compiler.read_bytes()).hexdigest()
            with patch.object(Path,'read_bytes',side_effect=OSError('temporary compiler read failure')):
                watch.cycle(state,8,120,compiler,compiler_sha256=binary,compiler_source_fingerprint=source)
            self.assertEqual([call.args[1] for call in command.call_args_list],['rag.log'])
            self.assertEqual(state['cloud_source'],'previous_source')
            self.assertEqual(state['cloud_validation_blocked'],{'reason':'compiler_unreadable','stage':'before_cloud'})
            self.assertEqual(state['cloud_compiler_identity']['sha256'],binary)
            self.assertEqual(state['phase'],'idle')

    def test_source_pin_mismatch_allows_mapping_and_selected_rag_python(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            binary=hashlib.sha256(compiler.read_bytes()).hexdigest()
            state['mapped_source']='previous_source'
            selected=Path(sys.executable)
            watch.cycle(state,8,120,compiler,selected,binary,'a'*64)
            self.assertEqual([call.args[1] for call in command.call_args_list],['mapping.log','rag.log'])
            self.assertEqual(command.call_args.kwargs['python'],selected)
            self.assertEqual(state['mapped_source'],source)
            self.assertEqual(state['cloud_source'],'previous_source')
            self.assertEqual(state['cloud_validation_blocked']['reason'],'compiler_source_mismatch')

    def test_unpinned_compiler_keeps_legacy_behavior_and_is_explicit(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            state['cloud_validation_blocked']={'reason':'old_block'}
            watch.cycle(state,8,120,compiler)
            self.assertEqual([call.args[1] for call in command.call_args_list],['cloud.log','rag.log'])
            self.assertEqual(state['cloud_source'],source)
            self.assertEqual(state['cloud_compiler_identity']['mode'],'unpinned')
            self.assertNotIn('cloud_validation_blocked',state)

    def test_source_change_during_cloud_does_not_advance_certified_source(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            binary=hashlib.sha256(compiler.read_bytes()).hexdigest()
            with patch.object(watch,'snapshot',side_effect=[(source,0,1),('c'*64,0,2)]):
                watch.cycle(state,8,120,compiler,compiler_sha256=binary,compiler_source_fingerprint=source)
            self.assertEqual([call.args[1] for call in command.call_args_list],['cloud.log','rag.log'])
            self.assertEqual(state['cloud_source'],'previous_source')
            self.assertEqual(state['source_fingerprint'],'c'*64)
            self.assertEqual(state['cloud_validation_blocked'],{'reason':'compiler_source_mismatch','stage':'after_cloud'})

    def test_binary_change_during_cloud_does_not_advance_certified_source(self):
        with self.isolated_cloud_cycle() as (compiler,source,state,command):
            binary=hashlib.sha256(compiler.read_bytes()).hexdigest()
            def child(*args,**kwargs):
                if args[1]=='cloud.log': compiler.write_bytes(b'replaced while child ran')
            command.side_effect=child
            watch.cycle(state,8,120,compiler,compiler_sha256=binary,compiler_source_fingerprint=source)
            self.assertEqual([call.args[1] for call in command.call_args_list],['cloud.log','rag.log'])
            self.assertEqual(state['cloud_source'],'previous_source')
            self.assertEqual(state['cloud_validation_blocked'],{'reason':'compiler_binary_mismatch','stage':'after_cloud'})

    def test_cli_rejects_incomplete_or_invalid_pins_before_locking(self):
        compiler=str(Path(SPEC.origin).resolve())
        digest='a'*64
        invalid=(['--compiler',compiler,'--compiler-sha256',digest],
                 ['--compiler',compiler,'--compiler-source-fingerprint',digest],
                 ['--compiler-sha256',digest,'--compiler-source-fingerprint',digest],
                 ['--compiler',compiler,'--compiler-sha256','a'*63,'--compiler-source-fingerprint',digest],
                 ['--compiler',compiler,'--compiler-sha256',digest,'--compiler-source-fingerprint','z'*64])
        for flags in invalid:
            with self.subTest(flags=flags), tempfile.TemporaryDirectory() as d, \
                 patch.object(watch,'STATE',Path(d)/'not_created'), \
                 patch.object(sys,'argv',['watch','--once',*flags]), \
                 patch.object(watch,'cycle') as cycle, \
                 patch.object(watch,'acquire_watch_lock') as lock, \
                 patch.object(sys,'stderr',io.StringIO()):
                with self.assertRaises(SystemExit) as result: watch.main()
                self.assertEqual(result.exception.code,2)
                cycle.assert_not_called(); lock.assert_not_called()
                self.assertFalse(watch.STATE.exists())

    def test_cli_accepts_complete_pins_and_normalizes_hex_case(self):
        compiler=Path(SPEC.origin).resolve()
        with tempfile.TemporaryDirectory() as d, patch.object(watch,'STATE',Path(d)), \
             patch.object(watch,'V4',Path(d)), patch.dict(os.environ,{},clear=True), \
             patch.object(sys,'argv',['watch','--once','--compiler',str(compiler),
                                     '--compiler-sha256','A'*64,'--compiler-source-fingerprint','B'*64]), \
             patch.object(watch,'cycle') as cycle:
            watch.main()
            self.assertEqual(cycle.call_args.args[3],compiler)
            self.assertEqual(cycle.call_args.args[5:7],('a'*64,'b'*64))

    def test_rag_step_uses_selected_python(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,'STATE',Path(d)), \
             patch.object(watch,'V4',Path(d)), \
             patch.object(watch,'ROOT',Path(d)), \
             patch.object(watch,'snapshot',return_value=('stable',0,1)), \
             patch.object(watch.shutil,'disk_usage',return_value=SimpleNamespace(free=16*1024**3)), \
             patch.object(watch,'answer_model_loaded',return_value=False), \
             patch.object(watch,'command') as command:
            selected=Path(sys.executable).resolve()
            watch.cycle({'mapped_source':'stable'},8,120,rag_python=selected)
            self.assertEqual(command.call_count,1)
            self.assertEqual(command.call_args.args[1],'rag.log')
            self.assertEqual(command.call_args.kwargs['python'],selected)

    def test_cli_uses_configured_rag_python_without_changing_compiler(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,'STATE',Path(d)), \
             patch.object(watch,'V4',Path(d)), \
             patch.dict(os.environ,{},clear=True), \
             patch.object(sys,'argv',['watch','--once']), \
             patch.object(watch,'cycle') as cycle:
            selected=Path(sys.executable).resolve()
            (Path(d)/'config.core.json').write_text(json.dumps({'chroma_python':str(selected)}),encoding='utf-8')
            watch.main()
            self.assertIsNone(cycle.call_args.args[3])
            self.assertEqual(cycle.call_args.args[4],selected)

    def test_cli_resolves_compiler_before_child_workdir_changes(self):
        compiler=Path(SPEC.origin).resolve()
        relative=os.path.relpath(compiler,Path.cwd())
        with tempfile.TemporaryDirectory() as d, patch.object(watch,'STATE',Path(d)), \
             patch.object(sys,'argv',['watch','--once','--compiler',relative]), \
             patch.object(watch,'cycle') as cycle:
            watch.main()
            self.assertEqual(cycle.call_args.args[3],compiler)

    def test_process_lock_excludes_second_watcher_and_releases_on_close(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,'STATE',Path(d)):
            held=watch.acquire_watch_lock()
            script=("import importlib.util; from pathlib import Path; "
                    f"s=importlib.util.spec_from_file_location('watch',{str(SPEC.origin)!r}); "
                    "m=importlib.util.module_from_spec(s); s.loader.exec_module(m); "
                    f"m.STATE=Path({d!r}); m.acquire_watch_lock()")
            try:
                second=subprocess.run([sys.executable,'-c',script],capture_output=True,text=True,timeout=15)
                self.assertNotEqual(second.returncode,0)
                self.assertIn('already held',second.stderr)
            finally: held.close()
            third=subprocess.run([sys.executable,'-c',script],capture_output=True,text=True,timeout=15)
            self.assertEqual(third.returncode,0,third.stderr)

    def test_empty_and_interrupted_state_can_restart(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,"STATE",Path(d)):
            for content in ("", "{\"phase\":"):
                (Path(d)/"state.json").write_text(content,encoding="utf-8")
                self.assertEqual(watch.read_state(),{})
            watch.write({"phase":"idle","mapped_source":"abc"})
            self.assertEqual(watch.read_state()["mapped_source"],"abc")
            self.assertFalse((Path(d)/"state.json.tmp").exists())

    def test_failed_atomic_replace_keeps_last_valid_state(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,"STATE",Path(d)):
            watch.write({"phase":"idle"})
            with patch.object(Path,"replace",side_effect=OSError("interrupted")):
                with self.assertRaises(OSError):watch.write({"phase":"mapping"})
            self.assertEqual(watch.read_state()["phase"],"idle")

    def test_index_yields_only_to_the_configured_answer_model(self):
        with tempfile.TemporaryDirectory() as d, patch.object(watch,"V4",Path(d)):
            (Path(d)/"config.core.json").write_text(json.dumps({"chat_model":"uxb-coder"}),encoding="utf-8")
            with patch.object(watch,"urlopen",return_value=io.BytesIO(b'{"models":[{"name":"nomic-embed-text:latest"}]}')):
                self.assertFalse(watch.answer_model_loaded())
            with patch.object(watch,"urlopen",return_value=io.BytesIO(b'{"models":[{"name":"uxb-coder:latest"}]}')):
                self.assertTrue(watch.answer_model_loaded())
