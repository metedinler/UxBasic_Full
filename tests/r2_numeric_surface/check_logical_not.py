"""ADIM25 must recognize logical negation through its own MIR zero test."""
from pathlib import Path
import json
import sys

from fixture_checks import COMMANDS, execute

SUITE = Path(__file__).resolve().parents[1] / "r2_v5"
CASES = {"not_record": {14}, "not_scalar": {2, 4, 6}}
ERRORS = dict.fromkeys(("not_missing", "bang_missing"), "expression expected near EOL")


def inspect(path, stem, engine):
    root = json.loads((path / "frontend/parser/ast.json").read_text(encoding="utf8"))["root"]
    negations = {}
    for node in root["children"]:
        if node["kind"] == "IF_STMT":
            op = node["children"][0]
            if op["kind"] == "UNARY" and op["op"] == "LNOT":
                negations[op["line"]] = op["column"]
    if set(negations) != CASES[stem]:
        raise ValueError(f"Incorrect LNOT expression in {path}")
    if engine == "AST":
        return
    code = json.loads((path / "mir/canonical_mir.json").read_text(encoding="utf8"))["instructions"]
    for line, column in negations.items():
        def matches(i):
            return (i["source_line"], i["source_column"]) == (line, column)

        if not any(matches(a) and matches(b) and a["opcode"] == "MIR_LOAD_CONST"
                   and a["operands"] == ["0"] and b["opcode"] == "MIR_EQ"
                   and b["operands"][1] == a["result"] for a, b in zip(code, code[1:])):
            raise ValueError(f"No EQ with the matching zero for {path} {line}/{column}")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, tuple(CASES), ERRORS, "logical NOT")
    for stem in CASES:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    print("PASS LNOT source positions and EQ operands")
