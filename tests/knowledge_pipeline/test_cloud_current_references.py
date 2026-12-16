"""Current report provenance and real grouped splits, using a tiny isolated corpus."""
import contextlib
from collections import Counter
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import re
import tempfile
import sqlite3
import zipfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('cloud_references', ROOT / 'tools/maintenance/uxb_cloud_training.py')
cloud = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cloud)


class CurrentReferences(unittest.TestCase):
    def temporary(self):
        return tempfile.TemporaryDirectory(prefix='cloud-reference-', dir=Path(__file__).parent)

    @staticmethod
    def put(root, relative, text):
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def reference_fixture(self, workspace):
        root = workspace / 'uxb'
        data = root / 'tekdosyaklsoru/egitim'
        guide = self.put(data, 'bulut/KILAVUZ_BULUT_EGITIM.md', '# Eski eğitim\n\nKorunan metin.\n')
        self.put(data, 'bulut/train.jsonl', 'previous-sft-data\n')
        self.put(root, 'tools/kitap/kilavuz_v2/veri/islev_aciklamalari.txt', 'LEN :: 9 :: Bayt uzunluğu\n')
        self.put(root, 'tools/kitap/kilavuz_v2/veri/kutuphaneler.txt', 'uxjson :: Veri :: yyjson :: JSON okuma\n')
        path = self.put(root, 'docs/rehber.md', '# Başlık\nKaynaklı başvuru\n')
        database = root / 'reports/context_index/documents.sqlite3'
        database.parent.mkdir(parents=True)
        with contextlib.closing(sqlite3.connect(database)) as db:
            db.execute('CREATE TABLE chunks(path,hash,start,end,heading,body)')
            db.execute('INSERT INTO chunks VALUES(?,?,?,?,?,?)', ('uxb/docs/rehber.md', cloud.sha(path), 1, 2, 'Başlık', path.read_text(encoding='utf-8')))
            db.commit()
        inventory = root / 'reports/inventory'
        self.put(inventory, 'tools.json', json.dumps({'records': [], 'count': 0}))
        self.put(inventory, 'inventory.json', json.dumps({'rows': [], 'counts': {}}))
        return root, data, inventory, guide

    def test_reference_archive_preserves_sft_and_verifies_payloads(self):
        with self.temporary() as directory:
            workspace = Path(directory).resolve()
            root, data, inventory, guide = self.reference_fixture(workspace)
            # A very long single line must remain intact, never silently clipped.
            long_line = 'X' * 20000
            self.put(root, 'src/current.fbs', long_line + '\n')
            self.put(root, 'src/secret.fbs', 'sk-' + 'a' * 30 + '\n')
            with patch.multiple(cloud, ROOT=root, WORKSPACE=workspace, DATA=data, CLOUD=data/'bulut'), contextlib.redirect_stdout(io.StringIO()):
                cloud.export_reference_package(data/'basvuru', inventory)
            self.assertEqual((data/'bulut/train.jsonl').read_text(), 'previous-sft-data\n')
            rows = [json.loads(line) for line in (data/'basvuru/basvuru.jsonl').read_text(encoding='utf-8').splitlines()]
            self.assertTrue(any(long_line in row['text'] for row in rows))
            self.assertTrue(all(row['training_policy'] == 'reference_only_not_positive_program' for row in rows))
            self.assertFalse(any('sk-' in row['text'] for row in rows))
            with zipfile.ZipFile(data/'basvuru/uxbasic_egitim_basvuru.zip') as archive:
                hashes = json.loads(archive.read('SHA256.json'))
                for name, digest in hashes.items():
                    self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), digest)
            coverage = json.loads((data/'basvuru/KAPSAM.json').read_text(encoding='utf-8'))
            self.assertEqual(len(coverage['omitted']), 1)
            self.assertFalse(coverage['gpu_training_executed'])

    def test_reference_export_rejects_stale_index(self):
        with self.temporary() as directory:
            workspace = Path(directory).resolve()
            root, data, inventory, guide = self.reference_fixture(workspace)
            (root/'docs/rehber.md').write_text('changed', encoding='utf-8')
            with patch.multiple(cloud, ROOT=root, WORKSPACE=workspace, DATA=data, CLOUD=data/'bulut'):
                with self.assertRaisesRegex(RuntimeError, 'Rebuild context index'):
                    cloud.export_reference_package(data/'basvuru', inventory)

    def test_reference_export_cannot_overwrite_existing_sft_directory(self):
        with self.temporary() as directory:
            workspace = Path(directory).resolve()
            root, data, inventory, guide = self.reference_fixture(workspace)
            with patch.multiple(cloud, ROOT=root, WORKSPACE=workspace, DATA=data, CLOUD=data/'bulut'):
                with self.assertRaisesRegex(ValueError, 'separate reference output'):
                    cloud.export_reference_package(data/'bulut', inventory)

    def test_reference_snapshot_reports_concurrent_edit_with_original_hash(self):
        with self.temporary() as directory:
            workspace = Path(directory).resolve()
            root, data, inventory, guide = self.reference_fixture(workspace)
            source = self.put(root, 'src/changing.fbs', 'original snapshot\n')
            original_hash = cloud.sha(source)
            actual_sha = cloud.sha
            def concurrent_edit(path):
                if Path(path) == source:
                    source.write_text('subsequent development\n', encoding='utf-8')
                return actual_sha(path)
            with patch.multiple(cloud, ROOT=root, WORKSPACE=workspace, DATA=data, CLOUD=data/'bulut'), patch.object(cloud, 'sha', side_effect=concurrent_edit), contextlib.redirect_stdout(io.StringIO()):
                cloud.export_reference_package(data/'basvuru', inventory)
            coverage = json.loads((data/'basvuru/KAPSAM.json').read_text(encoding='utf-8'))
            changed = next(row for row in coverage['changed_since_read'] if row['source'] == 'uxb/src/changing.fbs')
            self.assertEqual(changed['exported_sha256'], original_hash)
            self.assertNotEqual(changed['observed_at_seal_sha256'], original_hash)
            rows = [json.loads(line) for line in (data/'basvuru/basvuru.jsonl').read_text(encoding='utf-8').splitlines()]
            row = next(row for row in rows if row['source'] == 'uxb/src/changing.fbs')
            self.assertEqual(row['text'].replace('\r\n', '\n'), 'original snapshot\n')
            self.assertEqual(row['source_sha256'], original_hash)
            self.assertEqual(row['validation']['source'], 'read_snapshot_changed_before_seal')

    def test_only_named_documents_enter_as_unverified_dated_references(self):
        with self.temporary() as directory:
            workspace = Path(directory)
            root = workspace / 'uxb'
            text = '## Tarihli eski ölçüm\n' + ('Eski adayın 87 hücresi güncel yasal pozitif değildir; yeni aday bekleniyor. ' * 4)
            for relative in cloud.DATED_REFERENCE_DOCUMENTS:
                self.put(root, relative, text)
            self.put(root, 'doc/tasarim/manual_87_hucre.jsonl', '{"tur":"program"}\n')
            self.put(root, 'doc/tasarim/degisiklik_notlari.jsonl', '{"tur":"program"}\n')
            snapshot, counts = {}, Counter()
            records = cloud.current_reference_records(snapshot, counts, re.compile('FAKE_SECRET'), root, workspace)
            self.assertEqual({row['kaynak'] for row in records},
                             {'uxb/' + name for name in cloud.DATED_REFERENCE_DOCUMENTS})
            self.assertEqual(len(records), 3)
            for row in records:
                self.assertEqual(row['tur'], cloud.DATED_REFERENCE_KIND)
                self.assertEqual(row['validation'], {'source': 'current', 'runtime': 'not_claimed'})
                self.assertNotIn('semantic', row['validation'])
                self.assertEqual(row['source_sha256'], hashlib.sha256((workspace / row['kaynak']).read_bytes()).hexdigest())
                self.assertTrue(row['messages'][-1]['content'].startswith(cloud.REFERENCE_NOTICE))
                self.assertIn('87 hücresi', row['messages'][-1]['content'])
                self.assertLessEqual(len(row['messages'][-1]['content']), 16000)

    def test_empty_secret_and_overlong_or_unfilled_sections_are_excluded(self):
        with self.temporary() as directory:
            workspace = Path(directory)
            root = workspace / 'uxb'
            first, second, third = cloud.DATED_REFERENCE_DOCUMENTS
            self.put(root, first, '   \n')
            self.put(root, second, '## Kaynak\n' + 'Gizli bilgi FAKE_SECRET. ' * 10)
            self.put(root, third, '## Çok uzun\n' + 'X' * 16001 + '\n## Yer tutucu\n' + '{{tamamlanmadi}} ' * 12)
            counts = Counter()
            self.assertEqual(cloud.current_reference_records({}, counts, re.compile('FAKE_SECRET'), root, workspace), [])
            self.assertEqual(counts['excluded:reference_empty'], 1)
            self.assertEqual(counts['excluded:reference_credential_pattern'], 1)
            self.assertEqual(counts['excluded:reference_section_bounds_or_template'], 2)

    def test_changed_snapshot_is_rejected_without_relabelling_it(self):
        with self.temporary() as directory:
            workspace = Path(directory)
            root = workspace / 'uxb'
            first = cloud.DATED_REFERENCE_DOCUMENTS[0]
            self.put(root, first, '## Değişen kaynak\n' + 'Yeni içerik. ' * 20)
            snapshot = {'uxb/' + first: 'old-hash'}
            with self.assertRaisesRegex(RuntimeError, 'Stale generated source'):
                cloud.current_reference_records(snapshot, Counter(), re.compile('FAKE_SECRET'), root, workspace)
            self.assertEqual(snapshot['uxb/' + first], 'old-hash')

    def prepare_build(self, workspace):
        root = workspace / 'uxb'
        data, output = root / 'data', root / 'cloud_output'
        data.mkdir(parents=True)
        compiler = self.put(root, 'not_an_executable.exe', 'test-only compiler hash input')
        shared = '## Ortak tarihli kayıt\n' + ('Bu ölçüm eski aday içindir; güncel dil kararı ve yeni test kanıtı değildir. ' * 4)
        for relative in cloud.DATED_REFERENCE_DOCUMENTS:
            self.put(root, relative, shared)
        for name in ('03_program_yapisi.md', '11_nesne.md', '23_kararlar.md'):
            self.put(root, 'tools/kitap/kilavuz_v2/sablon/' + name, '## Kılavuz\n' + 'Bu bir hedef tasarım notudur. ' * 8)
        rows = []
        for name, answer in (('shared', cloud.REFERENCE_NOTICE + shared), ('valid', self.validation_answer())):
            path = self.put(root, f'fixtures/{name}.fbs', 'Function Example() As Integer\nReturn 1\nEnd Function\n')
            rows.append({'tur': 'rutin_yaz', 'kaynak': path.relative_to(workspace).as_posix(),
                         'messages': [{'role': 'system', 'content': 'test'},
                                      {'role': 'user', 'content': 'Kaynak yordamını açıkla: ' + name},
                                      {'role': 'assistant', 'content': answer}]})
        (data / 'train.jsonl').write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows), encoding='utf-8')
        (data / 'valid.jsonl').write_text('', encoding='utf-8')
        return root, data, output, compiler

    @staticmethod
    def validation_answer():
        # Find a nonessential response group in the existing deterministic 5% split.
        for value in range(1000):
            text = 'Bağımsız sentetik doğrulama kaydı ' + str(value)
            response = hashlib.sha256(text.encode()).hexdigest()
            if int(hashlib.sha256(('response:' + response).encode()).hexdigest()[:8], 16) % 20 == 0:
                return text
        raise AssertionError('No isolated validation group found')

    def test_real_split_keeps_duplicate_reference_response_in_one_group(self):
        with self.temporary() as directory:
            workspace = Path(directory)
            root, data, output, compiler = self.prepare_build(workspace)
            with (patch.object(cloud, 'ROOT', root), patch.object(cloud, 'WORKSPACE', workspace),
                  patch.object(cloud, 'DATA', data), patch.object(cloud, 'CLOUD', output),
                  patch.object(cloud.subprocess, 'run', side_effect=AssertionError('Compiler must not run')) as run,
                  contextlib.redirect_stdout(io.StringIO())):
                cloud.build(compiler, workspace / 'evidence')
                run.assert_not_called()
            split = {name: [json.loads(line) for line in (output / (name + '.jsonl')).read_text(encoding='utf-8').splitlines()]
                     for name in ('train', 'valid')}
            self.assertTrue(split['train'] and split['valid'])
            references = [row for rows in split.values() for row in rows if row['tur'] == cloud.DATED_REFERENCE_KIND]
            self.assertEqual(len(references), 3)
            self.assertTrue(all(row['validation']['runtime'] == 'not_claimed' for row in references))
            for field in ('kaynak', 'response_sha256', 'group_id'):
                self.assertFalse({row[field] for row in split['train']} & {row[field] for row in split['valid']})
            shared_rows = [row for rows in split.values() for row in rows if row['response_sha256'] == references[0]['response_sha256']]
            self.assertEqual(len(shared_rows), 4)
            self.assertEqual(len({row['group_id'] for row in shared_rows}), 1)
            report = json.loads((output / 'OZET.json').read_text(encoding='utf-8'))
            self.assertEqual(report['semantic_workers'], 1)
            self.assertEqual(report['semantic_sources_checked'], 0)

    def test_edit_after_reference_read_stops_publication(self):
        with self.temporary() as directory:
            workspace = Path(directory)
            root, data, output, compiler = self.prepare_build(workspace)
            original = cloud.current_reference_records
            def change_after_read(*args, **kwargs):
                records = original(*args, **kwargs)
                with (root / cloud.DATED_REFERENCE_DOCUMENTS[0]).open('a', encoding='utf-8') as f:
                    f.write('\nKaynak çalışma sırasında değişti.\n')
                return records
            with (patch.object(cloud, 'ROOT', root), patch.object(cloud, 'WORKSPACE', workspace),
                  patch.object(cloud, 'DATA', data), patch.object(cloud, 'CLOUD', output),
                  patch.object(cloud, 'current_reference_records', side_effect=change_after_read),
                  patch.object(cloud.subprocess, 'run', side_effect=AssertionError('Compiler must not run')),
                  contextlib.redirect_stdout(io.StringIO())):
                with self.assertRaisesRegex(AssertionError, 'Source changed during preparation'):
                    cloud.build(compiler, workspace / 'evidence')
            self.assertFalse((output / 'train.jsonl').exists())
            self.assertFalse((output / 'egitim_bulut.zip').exists())


if __name__ == '__main__':
    unittest.main()
