"""Legacy/night-review cache interoperability; no provider or model is run."""
import contextlib
import csv
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

WORKSPACE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    'agent_pack_cache', WORKSPACE / 'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_ajan_paketi.py')
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)


class AgentPurposeCache(unittest.TestCase):
    item = {'file': 'uxb/sample.fbs', 'name': 'Sample'}
    body = 'Function Sample() As Integer\nReturn 1\nEnd Function'

    def record(self, **fields):
        return {'key': pack.pf.body_key(self.item, self.body), 'valid': True, **fields}

    def test_old_and_new_producer_schemas_remain_drafts(self):
        purpose = 'Verilen sayıyı değiştirmeden döndürür.'
        self.assertEqual(pack.cached_purpose(self.record(purpose=purpose), self.item, self.body),
                         ('llm', purpose, ''))
        self.assertEqual(pack.cached_purpose(self.record(amac=purpose, source='ollama', source_sha256='fresh'),
                                             self.item, self.body, 'fresh'), ('ollama', purpose, ''))

    def test_malformed_and_uncertain_records_are_not_success(self):
        for fields in ({}, {'purpose': None}, {'amac': []}, {'purpose': ''}, {'amac': 'belirsiz'},
                       {'purpose': '???'}, {'purpose': 'unknown'},
                       {'purpose': 'Birinci sayıyı döndürür.', 'amac': 'İkinci sayıyı döndürür.'}):
            with self.subTest(fields=fields):
                source, purpose, reason = pack.cached_purpose(self.record(**fields), self.item, self.body)
                self.assertEqual((source, purpose), ('', ''))
                self.assertTrue(reason)

    def test_valid_flag_is_not_truthy_text(self):
        for valid in (False, None, 'true', 1):
            row = self.record(purpose='Verilen sayıyı döndürür.')
            row['valid'] = valid
            self.assertEqual(pack.cached_purpose(row, self.item, self.body)[2], 'not_valid')

    def test_unknown_runtime_label_is_not_uncertain_model_answer(self):
        purpose = "Sayısal teşhis önem düzeyini 'info' veya 'unknown' metnine eşler."
        self.assertEqual(pack.cached_purpose(self.record(purpose=purpose), self.item, self.body),
                         ('llm', purpose, ''))

    def test_body_identity_and_full_file_hash_remain_required(self):
        row = self.record(purpose='Verilen sayıyı döndürür.')
        self.assertEqual(pack.cached_purpose(row, self.item, self.body + '\nReturn 2')[2], 'body_key_mismatch')
        self.assertEqual(pack.cached_purpose({**row, 'file': 'other.fbs'}, self.item, self.body)[2], 'identity_mismatch')
        row['source_sha256'] = 'old-file-hash'
        self.assertEqual(pack.cached_purpose(row, self.item, self.body, 'new-file-hash')[2], 'source_sha256_mismatch')

    def test_agent_pack_reports_invalid_record_and_writes_both_schemas(self):
        with tempfile.TemporaryDirectory(prefix='agent-cache-', dir=Path(__file__).parent) as directory:
            root = Path(directory)
            source = root / 'uxb/sample.fbs'
            source.parent.mkdir()
            source.write_text('Function Legacy() As Integer\nReturn 1\nEnd Function\n\n'
                              'Function Modern() As Integer\nReturn 2\nEnd Function\n\n'
                              'Function Broken() As Integer\nReturn 3\nEnd Function\n', encoding='utf-8')
            symbols = [{'file': 'uxb/sample.fbs', 'name': name, 'line': line, 'kind': 'FUNCTION'}
                       for name, line in (('Legacy', 1), ('Modern', 5), ('Broken', 9))]
            cache = {}
            for item in symbols:
                _, body = pack.pf.extract_body(source.read_text(encoding='utf-8').splitlines(), item['line'], item['name'])
                row = {'key': pack.pf.body_key(item, body), 'valid': True, 'name': item['name'], 'file': item['file']}
                if item['name'] == 'Legacy':
                    row.update(purpose='Birinci sayıyı döndürür.', source='llm')
                elif item['name'] == 'Modern':
                    row.update(amac='İkinci sayıyı döndürür.', source='ollama',
                               source_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
                cache[row['key']] = row
            (root / 'symbol_inventory.json').write_text('{}', encoding='utf-8')
            out = root / 'pack'
            stdout, stderr = io.StringIO(), io.StringIO()
            with (patch.object(pack, 'WORKSPACE', root), patch.object(pack.pf, 'WORKSPACE', root),
                  patch.object(pack.pf, 'load_all_symbols', return_value=(symbols, root)),
                  patch.object(pack.pf, 'load_cache', return_value=cache),
                  patch.object(pack, 'load_layer_rules', return_value=({}, [])),
                  patch.object(sys, 'argv', ['uxb_ajan_paketi.py', '--out', str(out)]),
                  contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
                self.assertEqual(pack.main(), 0)
            with (out / 'rutinler.tsv').open(encoding='utf-8', newline='') as f:
                rows = {row['ad']: row for row in csv.DictReader(f, delimiter='\t')}
            self.assertEqual(rows['Legacy']['amac'], 'Birinci sayıyı döndürür.')
            self.assertEqual(rows['Modern']['kaynak'], 'ollama')
            self.assertEqual(rows['Broken']['amac'], '')
            validation = json.loads((out / 'purpose_cache_validation.json').read_text(encoding='utf-8'))
            self.assertEqual(validation['accepted_by_field'], {'purpose': 1, 'amac': 1})
            self.assertEqual(validation['reasons'], {'missing_purpose': 1})
            self.assertIn('1 purpose-cache record(s) rejected', stderr.getvalue())


if __name__ == '__main__':
    unittest.main()
