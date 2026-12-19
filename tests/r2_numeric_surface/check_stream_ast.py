"""Standalone AST contract validation for the finite range producer."""
from pathlib import Path
import sys

from check_pattern_ast import check
from check_stream import PROGRAMS, SUITE


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    for stem in PROGRAMS:
        check(compiler, out, SUITE, stem, "STREAM_YIELD", 1)
