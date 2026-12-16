"""Check pack 16 independently of uXB and MPFR (manual part 3, §21.6)."""
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from fractions import Fraction
import json
from pathlib import Path
import unittest


class BigFpContract(unittest.TestCase):
    def test_default_precision(self):
        # 7.1 lies in [4, 8), so a 256-bit significand has 253 fractional bits.
        scale = 1 << 253
        mantissa = round(Fraction(71, 10) * scale)
        with localcontext() as ctx:
            ctx.prec = 79  # floor(256 * log10(2)) + 2, uxb_ball_to_str
            ctx.rounding = ROUND_HALF_EVEN
            mid = Decimal(mantissa) / Decimal(scale)
            expected = ['12345', '23456', str(Decimal('12.50').normalize()),
                        '3.5', f'{mid} +/- 0']
        root = Path(__file__).resolve().parents[1]
        for directory, case, manifest in (
            ('project_packs', 'pack_16_big_extfp_canonical', 'project_pack_manifest'),
            ('release_pipeline_45', 'tp_16_pack16_big_extfp_canonical', 'release_pipeline_manifest'),
        ):
            base = root / directory
            single = json.loads((base / case / 'expected.json').read_text(encoding='utf-8'))
            suite = json.loads((base / '_expected' / (manifest + '.json')).read_text(encoding='utf-8'))
            entries = [t for t in suite['tests'] if t['id'].startswith(('pack_16_', 'tp_16_'))]
            self.assertEqual(len(entries), 1)
            for spec in [single, *entries]:
                with self.subTest(directory=directory, case=spec['id']):
                    self.assertEqual(spec['compare'], 'exact_lines')
                    self.assertEqual(spec['expected_stdout_lines'], expected)
