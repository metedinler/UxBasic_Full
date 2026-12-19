"""D30-25. Match class boundary guards in the AST and lowered MIR."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_invariant"
BOUNDARIES = {
    "inv_account": ("ACCOUNT", ["balance >= 0"]),
    "inv_void": ("GAUGE", ["amount >= 0", "amount <= 10"]),
    "inv_exception": ("COUNTER", ["hits >= 0"]),
    "inv_constructor": ("READING", ["level > 0"]),
    "inv_inherit": ("HOLDER", ["amount >= 0"]),
    "inv_nested": ("HOLDER", ["amount >= 0"] * 2),
    "inv_shadow": ("GAUGE", ["THIS . amount >= 0"]),
}
PROGRAMS = tuple(BOUNDARIES)
DIAGNOSTICS = {
    "inv_condition": "UXB_INVARIANT_CONDITION: expected a Boolean field or comparison",
    "inv_receiver": "UXB_INVARIANT_RECEIVER: only THIS fields are allowed",
    "inv_effect": "UXB_INVARIANT_EFFECT: expected a side-effect-free field condition",
    "inv_unknown": "UXB_INVARIANT_FIELD: unknown field ABSENT",
    "inv_placement": "UXB_CONTRACT_INVARIANT_PLACEMENT:",
}
EVIDENCE = {"INVARIANT": (*PROGRAMS, *DIAGNOSTICS)}


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def walk(node):
    yield node
    for child in node["children"]:
        yield from walk(child)


def inspect(root, stem, engine):
    owner, rules = BOUNDARIES[stem]
    phases = ["CONSTRUCTOR"] if stem == "inv_constructor" else ["ENTRY", "EXIT"]
    prefix = "UXB_CONTRACT_INVARIANT: "
    expected = Counter(f"{prefix}{owner} {phase} {rule}" for rule in rules for phase in phases)
    ast = load(root / "frontend/parser/ast.json")["root"]
    messages = Counter(n["children"][0]["value"] for n in walk(ast)
                       if n["kind"] == "THROW_STMT" and n["children"][0]["value"].startswith(prefix))
    if messages != expected:
        raise ValueError(f"Unexpected AST guards in {root}: {messages}")
    bodies = [n for n in walk(ast) if n["role"] == "INVARIANT_BODY"]
    if stem == "inv_void":
        statements = [n for n in walk(ast) if n["kind"] == "EXPR_STMT"]
        if not any((n.get("left") or {}).get("kind") == "CALL_EXPR" for n in statements):
            raise ValueError(f"Missing standalone expression call in {root}")
    if engine != "AST":
        mir = load(root / "mir/semantic_mir.json")["functions"]
        called = {i["operands"][0] for f in mir for b in f["blocks"] for i in b["instructions"]
                  if i["opcode"] == "MIR_METHOD_CALL"}
        for method in bodies:
            if not any(c.endswith("_" + method["value"].upper()) for c in called):
                raise ValueError(f"Missing method call in {root}")
        constants = Counter(op[1:-1] for f in mir for b in f["blocks"] for i in b["instructions"]
                            if i["opcode"] == "LOAD_CONST" for op in i["operands"]
                            if op.startswith('"' + prefix))
        if constants != expected:
            raise ValueError(f"Unexpected MIR guards in {root}: {constants}")


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("INVARIANT compiler executable mismatch")
    for stem in PROGRAMS:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "INVARIANT")


def report(out):
    data = load(out / "six_engines/results.json")
    evidence = list(checks(out, data))
    if not all(item["passed"] for item in evidence):
        raise ValueError("Incomplete INVARIANT execution")
    with (out / "invariant.tsv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Beklenen", *COMMANDS, "Derleyici SHA-256"])
        for stem in EVIDENCE["INVARIANT"]:
            expected = DIAGNOSTICS.get(stem)
            if expected is None:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text().strip().replace("\n", " / ")
            writer.writerow([stem, expected, *(["PASS"] * len(COMMANDS)), data["compilerExecutable"]["sha256"]])
    print("PASS INVARIANT AST and MIR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "INVARIANT")
    report(out)
