"""Verify forward DECLAREs, definition arity and parameter types in six engines."""
from pathlib import Path
import sys

from fixture_checks import execute, fixture_checks

SUITE = Path(__file__).resolve().parents[1] / "declare_siki"
PROGRAMS = ("declare_fonksiyon_ileri", "declare_ileri_cagri",
            "declare_karsilikli_ozyineleme", "declare_ad_alani")
DIAGNOSTICS = {
    "neg_declare_arite_uyusmazligi": "UXB_DECLARE_MISSING_DEFINITION",
    "neg_declare_imza_uyusmazligi": "declaration signature mismatch TOPLA",
}


def checks(out, main):
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "DECLARE")


if __name__ == "__main__":
    execute(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), SUITE, PROGRAMS, DIAGNOSTICS, "DECLARE")
