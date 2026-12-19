"""Run the standalone AST contract validator, separately from execution."""
import json
from pathlib import Path
import sys

from check_base import load, walk
import check_match_option as match
import check_while_let as loops
from fixture_checks import six


def check(compiler, out, suite, stem, role, count):
    source = suite / (stem + ".uxb")
    root = out / stem
    root.mkdir(parents=True)
    artifact = root / "tree.json"
    stage = six.run([compiler, "ast", source, "-o", artifact, "--out-root", root / "build"], root, 45)
    stage["sourceSha256"] = six.digest(source)
    (root / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf8")
    if stage["timedOut"] or stage["exitCode"]:
        raise RuntimeError(stage)
    tree = load(artifact)
    if tree["schema"] != "uxb.ast.v1" or sum(n["role"] == role for n in walk(tree["root"])) != count:
        raise ValueError(f"{stem} expected {count} {role} roles")
    print("PASS AST", stem)


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    for stem, count in loops.LOOPS.items():
        check(compiler, out, loops.SUITE, stem, "WHILE_LET_SOME", count)
    for stem, count in match.PROGRAMS.items():
        check(compiler, out, match.SUITE, stem, "MATCH_OPTION_INPUT", count)
