"""Check standalone EVENT generation for numeric subscriptions."""
from pathlib import Path
import sys

from check_pattern_ast import check
from check_observable import PROGRAMS, SUITE


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    for stem, (count, _, _) in PROGRAMS.items():
        check(compiler, out, SUITE, stem, "OBSERVABLE_EVENT", count)
