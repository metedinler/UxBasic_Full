"""Run the shipped StringX source library in all six targets."""
from pathlib import Path
import sys

from fixture_checks import execute, fixture_checks, prepare_library

HERE = Path(__file__).resolve().parent
SUITE = HERE.parent / "r2_stringx"
LIBRARY = HERE.parents[1] / "libsx/uxstringx/stringx.bas"
PROGRAMS = ("replace_all", "split_parts", "stringx_edges")
DIAGNOSTICS = {
    "replace_missing": "no matching overload for STRINGX.REPLACEALL with 2 argument(s)",
    "split_extra": "no matching overload for STRINGX.SPLIT with 3 argument(s)",
}


def prepare(out, create):
    return prepare_library(out, create, LIBRARY, SUITE, PROGRAMS, DIAGNOSTICS)


def checks(out, main):
    yield from fixture_checks(out, main, prepare(out, False), PROGRAMS, DIAGNOSTICS, "StringX")


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, prepare(out, True), PROGRAMS, DIAGNOSTICS, "StringX")
