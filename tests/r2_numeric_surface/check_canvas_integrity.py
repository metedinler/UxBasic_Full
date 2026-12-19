"""Mutate only in-memory copies. Incomplete browser evidence must not enter R2."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_canvas import verify_record


def main(folder):
    source = json.loads((folder / "browser.json").read_text(encoding="utf8"))
    reference = json.loads((folder / "common/six_engines/results.json").read_text(encoding="utf8"))
    verify_record(source, folder, reference)
    changes = [
        (("source",), ""), (("runtime",), ""), (("compilerExecutable",), ""),
        (("cases", "JS", "canvas", 2), 255), (("cases", "WASM", "canvas", 4), 0),
        (("cases", "JS", "compile", "exitCode"), 1),
        (("cases", "WASM", "artifactSha256"), ""),
        (("cases", "JS", "noDOM", "timedOut"), True),
        (("cases", "WASM", "noDOM", "exitCode"), 0),
        (("cases", "MIR", "rejection", "args"), []),
        (("cases", "AST-x64", "rejection", "exitCode"), 0),
    ]
    for path, value in changes:
        changed = deepcopy(source)
        node = changed
        for key in path[:-1]:
            node = node[key]
        node[path[-1]] = value
        try:
            verify_record(changed, folder, reference)
        except ValueError:
            continue
        raise AssertionError(f"Invalid record accepted at {path}")
    print(f"PASS {len(changes)} rejected browser evidence mutations")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
