"""D30-15. Single-inheritance BASE views reuse the original receiver."""
import csv
import json
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_base"
VIEWS = {"base_field": 2, "base_path": 5, "base_virtual": 1, "base_shadow": 0}
PROGRAMS = tuple(VIEWS)
DIAGNOSTICS = {
    "base_arguments": "UXB_BASE_ARGUMENTS:",
    "base_badpath": "UXB_BASE_PATH: invalid inheritance path from CHILD",
    "base_skip": "UXB_BASE_PATH: invalid inheritance path from CHILD",
    "base_missing": "UXB_BASE_MEMBER: no member PARENT.MISSING",
    "base_receiver": "UXB_BASE_RECEIVER:",
    "base_escape": "UXB_BASE_VIEW:",
    "base_private": "PRIVATE field access denied PARENT.AMOUNT",
}
EVIDENCE = {"BASE": (*PROGRAMS, *DIAGNOSTICS)}


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def walk(node):
    if isinstance(node, dict):
        if "kind" in node:
            yield node
        for child in node.values():
            yield from walk(child)
    elif isinstance(node, list):
        for child in node:
            yield from walk(child)


def inspect(root, stem, engine):
    ast = load(root / "frontend/parser/ast.json")["root"]
    views = [n for n in walk(ast) if n["role"] == "BASE_VIEW"]
    if len(views) != VIEWS[stem] or any(n["kind"] != "IDENT" or n["value"] != "d" for n in views):
        raise ValueError(f"Invalid BASE receiver in {root}")
    if engine != "AST":
        mir = load(root / "mir/semantic_mir.json")["functions"]
        main = next(f for f in mir if f["name"] == "MAIN")
        calls = [i for b in main["blocks"] for i in b["instructions"]
                 if "CALL" in i["opcode"] and "BASE" in i["operands"]]
        if bool(calls) != (stem == "base_shadow"):
            raise ValueError(f"Unexpected BASE call in {root}: {calls}")


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("BASE compiler executable mismatch")
    for stem in PROGRAMS:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "BASE")


def report(out):
    data = load(out / "six_engines/results.json")
    evidence = list(checks(out, data))
    if not all(item["passed"] for item in evidence):
        raise ValueError("Incomplete BASE execution")
    with (out / "base.tsv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Beklenen", *COMMANDS, "Derleyici SHA-256"])
        for stem in EVIDENCE["BASE"]:
            expected = DIAGNOSTICS.get(stem)
            if expected is None:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text().strip().replace("\n", " / ")
            writer.writerow([stem, expected, *(["PASS"] * len(COMMANDS)), data["compilerExecutable"]["sha256"]])
    print("PASS BASE AST and MIR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "BASE")
    report(out)
