"""Boundaries for unattended documentation generation (no provider requests)."""
import importlib.util
from pathlib import Path
import unittest
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('night', ROOT / 'tools/maintenance/uxb_night_knowledge.py')
night = importlib.util.module_from_spec(spec)
spec.loader.exec_module(night)


class NightTests(unittest.TestCase):
    def test_deadline_rolls_to_next_morning(self):
        now = datetime(2026, 11, 6, 19, 0, tzinfo=night.TR)
        self.assertEqual(night.stop_time(8, now).isoformat(), '2026-11-07T08:00:00+03:00')

    def test_paid_attempt_cap_falls_back_to_local(self):
        health = {p: {'enabled': True} for p in ('kimi', 'gemini', 'ollama')}
        self.assertEqual(night.choose_provider(health, {'kimi': 8, 'gemini': 8}, {}, 8, 100), 'ollama')
        health['ollama']['enabled'] = False
        self.assertIsNone(night.choose_provider(health, {'kimi': 8, 'gemini': 8}, {}, 8, 100))

    def test_cooldown(self):
        health = {p: {'enabled': True} for p in ('kimi', 'gemini', 'ollama')}
        self.assertEqual(night.choose_provider(health, {}, {'kimi': 101}, 8, 100), 'gemini')

    def test_chunk_source_ranges(self):
        self.assertEqual(list(night.chunks('abc\ndef\nghi', 8)), [(1, 2, 'abc\ndef'), (3, 3, 'ghi')])
        self.assertTrue(all(len(text) <= 4 for _, _, text in night.chunks('123456789', 4)))

    def test_credentials_redacted(self):
        secret = 'private-example-credential-1234'
        self.assertNotIn(secret, night.redact('a ' + secret, {'MOONSHOT_API_KEY': secret}))

    def test_incomplete_answers_rejected(self):
        with self.assertRaises(ValueError):
            night.validate_answer({'ozet': 'tamam'})
        valid = {k: [] if k == 'belirsizlikler' else 'taslak' for k in night.SCHEMA['required']}
        self.assertEqual(night.validate_answer(valid), valid)


if __name__ == '__main__':
    unittest.main()
