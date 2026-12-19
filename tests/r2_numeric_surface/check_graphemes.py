"""Unicode cluster movement and error contracts for the Unicode grapheme library."""
from pathlib import Path
import sys

from fixture_checks import execute, prepare_library

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parents[1] / "libsx/uxstringx/graphemes.bas"
SUITE = HERE.parent / "r2_graphemes"
PROGRAMS = ("cluster_roll", "cluster_shift", "cluster_boundary", "cluster_fill", "cluster_param", "cluster_large", "cluster_wide")
DIAGNOSTICS = {"cluster_missing": "no matching overload for STRINGX.SHIFTGRAPHEMES with 2 argument(s)",
               "cluster_extra": "no matching overload for STRINGX.ROLLGRAPHEMES with 3 argument(s)"}


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    suite = prepare_library(out, True, LIBRARY, SUITE, PROGRAMS, DIAGNOSTICS)
    execute(compiler, out, suite, PROGRAMS, DIAGNOSTICS, "Graphemes")
    prepare_library(out, False, LIBRARY, SUITE, PROGRAMS, DIAGNOSTICS)
