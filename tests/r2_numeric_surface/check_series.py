"""Six-target copy, axis and failure contracts for the typed Series library."""
from pathlib import Path
import sys

from fixture_checks import execute, prepare_library

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parents[1] / "libsx/uxcollections/series.bas"
SUITE = HERE.parent / "r2_series"
PROGRAMS = ("axes", "copies", "errors")
DIAGNOSTICS = {"missing_fill": "no matching overload for SERIES.SHIFT with 2 argument(s)"}


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    suite = prepare_library(out, True, LIBRARY, SUITE, PROGRAMS, DIAGNOSTICS)
    execute(compiler, out, suite, PROGRAMS, DIAGNOSTICS, "Series")
    prepare_library(out, False, LIBRARY, SUITE, PROGRAMS, DIAGNOSTICS)
