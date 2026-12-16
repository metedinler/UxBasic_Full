"""Byte budgets and complete library source packages; no models or compilers run."""
from pathlib import Path
import contextlib
import copy
import importlib.util
import io
import tempfile
import unittest
from unittest.mock import patch

WORKSPACE = Path(__file__).resolve().parents[3]
TOOLS = WORKSPACE / 'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools'

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

pack = load('source_packages', TOOLS / 'Moduller/paketleyici31.py')
watch = load('package_watch', WORKSPACE / 'uxb/tools/maintenance/uxb_knowledge_watch.py')
source_map = load('package_map', TOOLS / 'uxb_map_system.py')

class SourcePackages(unittest.TestCase):
    def temporary(self):
        return tempfile.TemporaryDirectory(prefix='package-test-', dir=Path(__file__).parent)

    @staticmethod
    def put(root, rel, body):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body)
        return p

    def test_library_grouping_preserves_every_source_and_byte_budget(self):
        with self.temporary() as directory, contextlib.redirect_stdout(io.StringIO()):
            root = Path(directory)
            self.put(root, 'src/shared.bas', b'PRINT 1\n')
            a = self.put(root, 'libsx/alpha/shared.bas', ("' ü\n" * 300000).encode())
            b = self.put(root, 'runtime_ext/alpha/shared.c', ("// ö\n" * 200000).encode())
            header = self.put(root, 'runtime_ext/alpha/api.hh', b'#pragma once\nvoid alpha();\n')
            api = self.put(root, 'include/modules/alpha_generated/part.uxmh', b'DECLARE SUB alpha()\n')
            other = self.put(root, 'libsx/beta/shared.bas', b'PRINT 2\n')
            out = root / 'tekdosyaklsoru'
            files = pack.dosya_listesi([str(root)], hedef_dizin=str(out))
            pack.modul_txt_yaz(files, out)
            packages, _ = pack.paketle(files, out, 2 * 1024 * 1024)
            self.assertTrue(pack.dogrula(files, out, packages, 2 * 1024 * 1024)['tamam'])
            main_before = {p.name: p.read_bytes() for p in (out / 'paketler').glob('*.txt')}
            original = copy.deepcopy(files)
            with patch.object(pack, 'UXB', root):
                result = pack.kutuphane_paketleri_yaz(files, out, 2 * 1024 * 1024)
            self.assertEqual(files, original)
            self.assertEqual(main_before, {p.name: p.read_bytes() for p in (out / 'paketler').glob('*.txt')})
            groups = {g['ad']: g for g in result['gruplar']}
            self.assertEqual(set(groups), {'alpha', 'beta'})
            self.assertEqual({x['yol'] for x in groups['alpha']['kaynaklar']}, {str(p.resolve()) for p in (a, b, header, api)})
            self.assertEqual({x['yol'] for x in groups['beta']['kaynaklar']}, {str(other.resolve())})
            self.assertGreaterEqual(len(groups['alpha']['paketler']), 2)
            for group in groups.values():
                self.assertTrue(group['dogrulama']['tamam'])
                for item in group['paketler']:
                    self.assertLessEqual((out / item['yol']).stat().st_size, 2 * 1024 * 1024)

    def test_non_utf8_source_is_rejected_instead_of_changed(self):
        with self.temporary() as directory:
            root = Path(directory)
            source = self.put(root, 'bad.bas', b'\xff\xfeInvalid')
            files = pack.dosya_listesi([str(source)])
            with self.assertRaises(UnicodeDecodeError):
                pack.paketle(files, root / 'out', 2048)
            self.assertEqual(source.read_bytes(), b'\xff\xfeInvalid')

    def test_full_source_map_includes_cpp_hh_headers(self):
        with self.temporary() as directory:
            root = Path(directory)
            header = self.put(root, 'runtime_ext/alpha/api.hh', b'int alpha(int value);\n')
            files = source_map.iter_files(root, ['runtime_ext'], source_map.CODE_EXTS, 4 * 1024 * 1024)
            self.assertIn(header, files)

    def test_requested_analysis_cannot_be_silently_skipped(self):
        obj = object.__new__(pack.Paketleyici31)
        obj.moduller = {'statik': lambda *_: {}}
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(RuntimeError, 'kod'):
            obj.analiz_zincirini_calistir(['statik', 'kod'], False)

    def test_background_refresh_keeps_two_mib_libraries_and_header_coverage(self):
        state = {'mapped_source': 'old'}
        with self.temporary() as directory, \
             patch.object(watch, 'ROOT', Path(directory)), \
             patch.object(watch, 'snapshot', return_value=('new', 0, 1191)), \
             patch.object(watch, 'command') as command, \
             patch.object(watch, 'write'), \
             patch.object(watch, 'answer_model_loaded', return_value=True):
            watch.cycle(state, budget=0, quiet=0)
        args = list(map(str, command.call_args_list[0].args[0]))
        self.assertEqual(args[args.index('-s') + 1], '2048')
        self.assertIn('-B', args)
        self.assertIn('.hh', args[args.index('-e') + 1].split(','))

if __name__ == '__main__':
    unittest.main()
