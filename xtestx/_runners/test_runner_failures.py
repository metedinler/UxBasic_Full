import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

import run_uxb_release_triple_pipeline as release
import run_xtestx_expected_tests as expected
import run_xtestx_project_packs as packs
import run_xtestx_source_tests as source


class RunnerFailures(unittest.TestCase):
    def test_rejections(self):
        for spec in (dict(kind='negative'), dict(expected_rc='any')):
            for rc in (124, 125, 126, 127, -11, 139, 3221225477, -1073741819):
                with self.subTest(rc=rc, spec=spec):
                    self.assertTrue(source.process_failure(rc))
                    for result in (expected.compare(spec, rc, []),
                                   packs.compare(spec, rc, [], ''),
                                   release.compare_stdout(spec, rc, '')):
                        self.assertFalse(result[0].startswith('PASS'))
        for rc in (1, 2, 5):
            self.assertIsNone(source.process_failure(rc))
            self.assertEqual(expected.compare(dict(kind='negative'), rc, [])[0], 'PASS_NEGATIVE')

    def test_diagnostics(self):
        spec = dict(kind='negative', expected_diagnostic_contains=['missing SLOT'])
        self.assertEqual(packs.compare(spec, 1, [], 'syntax error')[0], 'FAIL_DIAGNOSTIC')
        self.assertEqual(packs.compare(spec, 1, [], 'Missing slot')[0], 'PASS_NEGATIVE')

    def test_timeout_bytes(self):
        timeout = subprocess.TimeoutExpired('uxb', 1, output=b'a', stderr=b'b')
        with patch('subprocess.run', side_effect=timeout):
            for run in (source.run_one, expected.run_cmd, packs.run):
                self.assertEqual(run([], Path('.'), 1)[:3], (124, 'a', 'b'))
            result = release.run_cmd([], Path('.'), 1)
            self.assertEqual((result['rc'], result['stdout'], result['stderr']), (124, 'a', 'b'))
