"""Disk scarcity must block writers without certifying skipped source work."""
from contextlib import contextmanager
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

SPEC=importlib.util.spec_from_file_location('watch_disk_safety',Path(__file__).resolve().parents[2]/'tools/maintenance/uxb_knowledge_watch.py')
watch=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(watch)


class WatchDiskSafetyTests(unittest.TestCase):
    @contextmanager
    def cycle_fixture(self,free=1000):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory)
            root=base/'uxb'; root.mkdir()
            v4=base/'v4'; v4.mkdir()
            state_dir=base/'state'; state_dir.mkdir()
            compiler=base/'old-compiler.exe'; compiler.write_bytes(b'never executed')
            with patch.object(watch,'ROOT',root),patch.object(watch,'V4',v4), \
                 patch.object(watch,'WORKSPACE',base),patch.object(watch,'STATE',state_dir), \
                 patch.object(watch,'snapshot',return_value=('new-source',0,7)), \
                 patch.object(watch,'answer_model_loaded',return_value=False), \
                 patch.object(watch.shutil,'disk_usage',return_value=SimpleNamespace(free=free)) as usage, \
                 patch.object(watch,'command') as command:
                yield root,v4,compiler,command,usage

    def test_skip_mapping_cannot_certify_a_recent_summary_or_run_cloud(self):
        with self.cycle_fixture() as (root,v4,compiler,command,usage):
            summary=root/'tekdosyaklsoru/kod_analiz/OZET.md'
            summary.parent.mkdir(parents=True); summary.write_text('recent but not source evidence')
            state={'cloud_source':'old-source'}
            watch.cycle(state,8,0,compiler,skip_mapping=True,skip_cloud=True,
                        reserve_bytes=100,index_required_bytes=20)
            self.assertEqual([c.args[1] for c in command.call_args_list],['rag.log'])
            self.assertNotIn('mapped_source',state)
            self.assertEqual(state['cloud_source'],'old-source')
            self.assertEqual(state['skipped_jobs'],['mapping','cloud'])
            self.assertEqual(state['phase'],'idle')

    def test_mapping_shortage_preserves_old_identity_but_smaller_index_can_run(self):
        with self.cycle_fixture(free=300) as (_,_,_,command,_):
            state={'mapped_source':'old-source'}
            watch.cycle(state,8,0,reserve_bytes=100,mapping_required_bytes=500,index_required_bytes=20)
            self.assertEqual([c.args[1] for c in command.call_args_list],['rag.log'])
            self.assertEqual(state['mapped_source'],'old-source')
            self.assertEqual(state['phase'],'waiting_for_disk_space')
            check=state['disk_waiting_jobs']['mapping']
            self.assertEqual((check['required_bytes'],check['reserve_bytes'],check['free_bytes']),(500,100,300))
            self.assertEqual(check['total_required_bytes'],600)
            self.assertIn('last_index_success',state)
            self.assertNotIn('last_success',state)

    def test_explicit_cloud_skip_keeps_old_training_snapshot_with_current_mapping(self):
        with self.cycle_fixture() as (_,_,compiler,command,_):
            state={'mapped_source':'new-source','cloud_source':'old-source'}
            watch.cycle(state,8,0,compiler,skip_cloud=True,reserve_bytes=100,index_required_bytes=20)
            self.assertEqual([c.args[1] for c in command.call_args_list],['rag.log'])
            self.assertEqual(state['cloud_source'],'old-source')
            self.assertNotIn('cloud',state['disk_checks'])

    def test_cloud_shortage_never_advances_cloud_source(self):
        with self.cycle_fixture(free=300) as (_,_,compiler,command,_):
            state={'mapped_source':'new-source','cloud_source':'old-source'}
            watch.cycle(state,8,0,compiler,reserve_bytes=100,cloud_required_bytes=500,index_required_bytes=20)
            self.assertEqual([c.args[1] for c in command.call_args_list],['rag.log'])
            self.assertEqual(state['cloud_source'],'old-source')
            self.assertIn('cloud',state['disk_waiting_jobs'])
            self.assertEqual(state['phase'],'waiting_for_disk_space')

    def test_disk_is_rechecked_between_jobs_before_index_writes(self):
        with self.cycle_fixture() as (_,_,compiler,command,usage):
            usage.side_effect=[SimpleNamespace(free=1000),SimpleNamespace(free=1000),SimpleNamespace(free=40)]
            state={'mapped_source':'old-source','cloud_source':'old-source'}
            watch.cycle(state,8,0,compiler,reserve_bytes=100,mapping_required_bytes=20,
                        cloud_required_bytes=20,index_required_bytes=20)
            self.assertEqual([c.args[1] for c in command.call_args_list],['mapping.log','cloud.log'])
            self.assertEqual(usage.call_count,3)
            self.assertEqual(state['phase'],'waiting_for_disk_space')
            self.assertEqual(state['disk_waiting_jobs']['rag_index']['free_bytes'],40)

    def test_configured_chroma_volume_is_probed(self):
        with self.cycle_fixture() as (_,v4,_,command,usage):
            database=v4/'different-volume-fixture'; database.mkdir()
            (v4/'config.core.json').write_text(json.dumps({'chroma_path':str(database)}))
            watch.cycle({'mapped_source':'new-source'},8,0,reserve_bytes=100,index_required_bytes=20)
            self.assertEqual(usage.call_args.args[0],database)
            self.assertEqual(command.call_args.args[1],'rag.log')

    def test_failed_space_probe_blocks_writers_instead_of_assuming_free_space(self):
        with self.cycle_fixture() as (_,_,_,command,usage):
            usage.side_effect=OSError('volume unavailable')
            state={}
            watch.cycle(state,8,0,skip_mapping=True,skip_cloud=True)
            command.assert_not_called()
            check=state['disk_waiting_jobs']['rag_index']
            self.assertIsNone(check['free_bytes'])
            self.assertEqual(check['reason'],'disk_space_unavailable')
            self.assertEqual(state['phase'],'waiting_for_disk_space')

    def test_low_space_skip_does_not_mark_missing_mapping_complete(self):
        with self.cycle_fixture(free=0) as (_,_,_,command,_):
            state={}
            watch.cycle(state,8,0,skip_mapping=True,skip_cloud=True,reserve_bytes=100,index_required_bytes=20)
            command.assert_not_called()
            self.assertNotIn('mapped_source',state)
            self.assertNotIn('cloud_source',state)
            self.assertEqual(state['disk_waiting_jobs']['rag_index']['total_required_bytes'],120)

    def test_cli_negative_disk_limit_is_rejected_before_lock_or_state(self):
        for option in ('--reserve-bytes','--mapping-required-bytes','--cloud-required-bytes','--index-required-bytes'):
            with self.subTest(option=option),patch.object(sys,'argv',['watch','--once',option,'-1']), \
                 patch.object(watch,'acquire_watch_lock') as lock,patch.object(watch,'write') as write, \
                 patch.object(sys,'stderr',io.StringIO()):
                with self.assertRaises(SystemExit) as result: watch.main()
                self.assertEqual(result.exception.code,2)
                lock.assert_not_called();write.assert_not_called()

    def test_cli_forwards_skips_and_explicit_byte_budgets(self):
        with tempfile.TemporaryDirectory() as directory,patch.object(watch,'STATE',Path(directory)), \
             patch.object(watch,'V4',Path(directory)),patch.dict(watch.os.environ,{},clear=True), \
             patch.object(sys,'argv',['watch','--once','--skip-mapping','--skip-cloud',
                                     '--reserve-bytes','100','--mapping-required-bytes','200',
                                     '--cloud-required-bytes','300','--index-required-bytes','400']), \
             patch.object(watch,'acquire_watch_lock'),patch.object(watch,'cycle') as cycle:
            watch.main()
            self.assertEqual(cycle.call_args.kwargs,{'skip_mapping':True,'skip_cloud':True,
                             'reserve_bytes':100,'mapping_required_bytes':200,
                             'cloud_required_bytes':300,'index_required_bytes':400})


if __name__=='__main__':
    unittest.main()
