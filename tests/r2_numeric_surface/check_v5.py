"""December R2 audit. Verify literal construction, rotations, Unicode and parsing."""
from pathlib import Path
import sys

from fixture_checks import execute

SUITE = Path(__file__).resolve().parents[1] / "r2_v5"
PROGRAMS = ("empty_braces", "dynamic_duplicate", "each_once", "ph_values", "failed_value",
            "grapheme_cases", "rotate_symbols", "u64_parse", "round_cases")
DIAGNOSTICS = {
    "../r2_collection_literals/neg_dict_literal_duplicate_key": "UXB_LITERAL_DUPLICATE_KEY",
    "duplicate_number": "UXB_LITERAL_DUPLICATE_KEY",
    "rotate_missing": "expression expected near EOL",
    "rotate_invalid": "UXB_MIXED_STRING_NUMERIC",
}


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "R2 v5")
