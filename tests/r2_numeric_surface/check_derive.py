"""D30-16 typed TYPE equality and cloning. Inspect generated routine bodies."""
import csv
import json
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_derive"
PROGRAMS = ("derive_nan", "derive_point", "derive_dot", "derive_text", "derive_two", "derive_clone", "derive_copy_text")
DIAGNOSTICS = {
    "derive_abi": "UXB_DERIVE_RECORD: DERIVE requires TYPE",
    "derive_duplicate": "UXB_DERIVE_DUPLICATE: repeated EQ",
    "derive_trailing": "UXB_DERIVE_TARGET:",
    "derive_unsupported": "UXB_DERIVE_TARGET: unsupported TYPE behavior 'MISSING'",
    "derive_array": "UXB_DERIVE_FIELD: EQ requires a supported scalar field at METER.VALUES",
    "derive_empty": "UXB_DERIVE_EMPTY: no fields for MARKER",
    "derive_mismatch": "UXB_DERIVE_OPERAND: EQ requires one METER operand",
    "derive_arg": "UXB_DERIVE_OPERAND: EQ requires one METER operand",
    "derive_clone_arg": "UXB_DERIVE_OPERAND: CLONE expects no argument",
}
EVIDENCE = {"DERIVE": (*PROGRAMS, *DIAGNOSTICS)}

EQUALITY_FIELDS = {
    "derive_nan": [["F64"]],
    "derive_point": [["I32", "I32"]],
    "derive_dot": [["F64", "F64"]],
    "derive_text": [["STRING", "I32"]],
    "derive_two": [["I64"], ["BOOLEAN", "BOOLEAN"]],
    "derive_clone": [["I32", "I32"]],
    "derive_copy_text": [],
}


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def inspect(root, stem, engine):
    ast = load(root / "frontend/parser/ast.json")["root"]["children"]
    eq = [n for n in ast if n["role"] == "DERIVE_EQ"]
    expected = EQUALITY_FIELDS[stem]
    if len(eq) != len(expected):
        raise ValueError(f"Missing generated function in {root}")
    for fn in eq:
        if not any(n["kind"] == "RETURN_STMT" for n in fn["children"]):
            raise ValueError(f"Missing typed return in {root}")
    clone = [n for n in ast if n["role"] == "DERIVE_CLONE"]
    copy_types = {"derive_clone": ["I32", "I32"], "derive_copy_text": ["STRING"]}.get(stem)
    if len(clone) != int(copy_types is not None):
        raise ValueError(f"Wrong number of generated CLONE bodies in {root}")
    if clone:
        args = [c for c in clone[0]["children"] if c["kind"] == "PARAM_DECL"]
        if (clone[0]["kind"] != "SUB_STMT" or [n["op"] for n in args] !=
                [""] * len(copy_types) + ["BYREF"] * len(copy_types)):
            raise ValueError(f"Missing BYVAL input or hidden result fields in {root}")
    if engine != "AST":
        mir = load(root / "mir/semantic_mir.json")["functions"]
        functions = {f["name"]: f for f in mir}
        if clone:
            fn = functions[clone[0]["value"].upper()]
            if fn["param_types"] != copy_types * 2 or fn["return_type"] != "VOID":
                raise ValueError(f"Wrong CLONE signature in {root}")
        for node, fields in zip(eq, expected, strict=True):
            fn = functions[node["value"].upper()]
            if fn["param_types"] != fields * 2 or fn["return_type"] != "BOOLEAN":
                raise ValueError(f"Wrong equality signature in {root}")


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("DERIVE compiler executable mismatch")
    for stem in PROGRAMS:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "DERIVE")


def report(out):
    data = load(out / "six_engines/results.json")
    evidence = list(checks(out, data))
    if not all(item["passed"] for item in evidence):
        raise ValueError("Incomplete DERIVE execution")
    with (out / "derive.tsv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Beklenen", *COMMANDS, "Derleyici SHA-256"])
        for stem in EVIDENCE["DERIVE"]:
            expected = DIAGNOSTICS.get(stem)
            if expected is None:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text().strip().replace("\n", " / ")
            writer.writerow([stem, expected, *(["PASS"] * len(COMMANDS)), data["compilerExecutable"]["sha256"]])
    print("PASS DERIVE AST and MIR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "DERIVE")
    report(out)
