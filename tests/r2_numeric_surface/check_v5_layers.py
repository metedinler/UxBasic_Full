"""Audit emitted typed ASTs and canonical MIR independently from program output."""
import argparse
import csv
import json
from pathlib import Path

from fixture_checks import COMMANDS, execute, fixture_checks, six

SOURCE = Path(__file__).resolve().parents[1] / "r2_v5"
DIAGNOSTICS = {"bad_group": "missing ) near EOL", "bad_power": "expression expected near EOL"}
CASES = {"binding": "binding", "width": "v5_width", "rotate_symbols": "v5",
         "mixed": "v5_numeric/numeric", "power_sign": "v5_numeric/numeric",
         "power_dynamic": "v5_numeric/numeric", "power_once": "v5_numeric/numeric",
         "logic_not": "v5_numeric/numeric"}
# Typed operators in evaluation order, including comparisons introduced by LNOT.
BINDINGS = {
    5: ("&(flags,=(bits,0))", "EQ:BOOL AND:I32"),
    6: ("=(LNOT(a),b)", "EQ:BOOL EQ:BOOL"),
    7: ("LNOT(bits)", "EQ:BOOL"),
    8: ("LNOT(bits)", "EQ:BOOL"),
    9: ("BNOT(bits)", "NOT:I32"),
    10: ("-(**(bits,2))", "POW:I32 NEG:I32"),
    11: ("**(-(bits),2)", "NEG:I32 POW:I32"),
}
WIDTH = {1: "SHL:U8", 2: "ROL:U8", 3: "ROR:U8", 8: "SHL:U8", 9: "SHL:I8",
         10: "SHL:U16", 11: "USHR:U8", 12: "ROL:U8", 13: "ROR:U8"}
ROTATIONS = {2: "ROL:U8", 3: "ROR:U8", 4: "ROL:I32", 5: "ROR:I32",
             6: "ROL:I32", 7: "ROR:I32", 8: "ROL:U8", 10: "ROR:U8"}


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def tree(node):
    if node["kind"] == "CALL_EXPR":
        return node["value"] + "(" + ",".join(tree(c) for c in node["children"]) + ")"
    if node["kind"] in ("BINARY", "UNARY"):
        args = [tree(node[k]) for k in ("left", "right") if node[k]]
        return node["op"] + "(" + ",".join(args) + ")"
    return node["value"]


def checks(name, root):
    prints = {node["line"]: node["children"][0]["left"] for node in root["children"]
              if node["kind"] == "PRINT_STMT"}
    if name == "binding":
        for line, (shape, ops) in BINDINGS.items():
            yield line, prints[line], shape, ops
    elif name in ("width", "rotate_symbols"):
        for line, ops in (WIDTH if name == "width" else ROTATIONS).items():
            node = prints.get(line)
            if node is None:
                assignment, = (x for x in root["children"] if x["line"] == line)
                node = assignment["right"]
            op = ops.split(":")[0]
            yield line, node, "SHR" if op == "USHR" else op, ops
    elif name == "mixed":
        for line in (3, 5, 8):
            yield line, prints[line], "+", "ADD:I64"
        if prints[10]["value"].upper() != "_UXB_CK_ADD_I64":
            raise ValueError("CHECK lost the mixed I64 helper")
    elif name == "power_sign":
        yield 1, prints[1], "-(**(2,2))", "POW:I32 NEG:I32"
        yield 2, prints[2], "**(-2,2)", "POW:I32"
        yield 3, prints[3], "0.25", "LOAD_CONST:F64"
        yield 4, prints[4], "-(**(2,**(3,2)))", "POW:I32 POW:I32 NEG:I32"
    elif name == "power_dynamic":
        yield 3, prints[3], "**(2,F64(n))", "POW:F64"
        for line in (4, 9, 11):
            yield line, prints[line], "**(t,F64(n))", "POW:F64"
        yield 5, prints[5], "**(t,F64(-(t)))", "NEG:I32 POW:F64"
        yield 6, prints[6], "**(2.0,n)", "POW:F64"
        yield 12, prints[12], "**(t,3)", "POW:I32"
        yield 14, prints[14], "**(t,countpositive)", "POW:I64"
    elif name == "power_once":
        yield 7, prints[7], "**(t,F64(nextexponent()))", "POW:F64"
        yield 11, prints[11], "**(t,F64(n))", "POW:F64"
        yield 13, prints[13], "**(t,F64(+(n,1)))", "ADD:I64 POW:F64"
    elif name == "logic_not":
        for line in (1, 2):
            yield line, prints[line], "FALSE", "LOAD_CONST:BOOL"
        yield 3, prints[3], "BNOT", "NOT:I32"


def measure(folder, name, engine):
    path = folder / "six_engines" / name / engine / "son/json"
    source = (SOURCE / (name + ".uxb")).read_text(encoding="utf8").splitlines()
    ast = load(path / "frontend/parser/ast.json")
    # The compatibility AST interpreter does not emit canonical MIR.
    if engine != "AST":
        mir = load(path / "mir/canonical_mir.json")
        if mir["verify_status"] != "PASS" or mir["invalid_instruction_count"]:
            raise ValueError(f"Invalid MIR {name}/{engine}")
    for line, node, expected, ops in checks(name, ast["root"]):
        if expected in ("SHL", "SHR"):
            if node["kind"] != "CALL_EXPR" or node["value"] != ops.split(":")[-1]:
                raise ValueError(f"Missing narrowing conversion {name}/{engine}/{line}")
            inner, = node["children"]
            if inner["type"] != node["type"]:
                raise ValueError("Shift changed type before narrowing")
            actual = inner["op"]
        else:
            actual = tree(node) if "(" in expected or not node["op"] else node["op"]
        result_type = node["type"].removeprefix("TYPE_")
        if actual != expected or result_type != ops.split(":")[-1]:
            raise ValueError(f"{name}/{engine}/{line} AST {actual}, {result_type}, expected {expected}, {ops}")
        emitted = ""
        if engine != "AST":
            ignored = {"MIR_CAST", "MIR_CALL", "MIR_RETURN", "MIR_STORE_LOCAL", "MIR_STORE_GLOBAL"}
            if not ops.startswith("LOAD_CONST"):
                ignored.add("MIR_LOAD_CONST")
            items = [i for i in mir["instructions"] if i["source_line"] == line and i["opcode"] not in ignored]
            emitted = " ".join(i["opcode"].removeprefix("MIR_") + ":" + i["type"].removeprefix("TYPE_")
                               for i in items)
            if emitted != ops:
                raise ValueError(f"{name}/{engine}/{line} MIR {emitted}, expected {ops}")
            if ops.startswith("LOAD_CONST") and items[0]["operands"] != ["0" if expected == "FALSE" else expected]:
                raise ValueError(f"Wrong folded constant {name}/{engine}/{line}")
        yield [name, line, source[line-1], engine, tree(node), result_type, emitted]


def audit(out, dest):
    main = load(out / "binding/six_engines/results.json")
    exe = main["compilerExecutable"]
    if exe["sha256"] != six.digest(exe["path"]):
        raise ValueError("Compiler has changed")
    evidence = list(fixture_checks(out / "binding", main, SOURCE, ("binding",), DIAGNOSTICS, "binding"))
    if not all(t["passed"] for t in evidence):
        raise ValueError("Missing diagnostics or failed binding program")
    rows = []
    for name, group in CASES.items():
        folder = out / group
        parity = load(folder / "six_engines/results.json")
        if parity["compilerExecutable"] != exe:
            raise ValueError("Mismatched compiler")
        for engine in COMMANDS:
            case, = (c for c in parity["cases"] if c["engine"] == engine and Path(c["source"]).stem == name)
            oracle = (SOURCE / "expected" / (name + ".txt")).read_text(encoding="utf8")
            if (not case["passed"] or case["actual"] != oracle or case["expected"] != oracle or
                    case["sourceSha256"] != six.digest(SOURCE / (name + ".uxb"))):
                raise ValueError(f"Source or execution mismatch {name}/{engine}")
            rows.extend(measure(folder, name, engine))
    with dest.open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Satır", "Kaynak", "Motor", "AST", "Tür", "MIR", "Derleyici SHA-256"])
        for row in rows:
            writer.writerow([*row, exe["sha256"]])
    print("PASS AST", len(rows), "MIR", sum(bool(row[-1]) for row in rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("compiler", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    execute(args.compiler.resolve(), out / "binding", SOURCE, ("binding",), DIAGNOSTICS, "Binding")
    audit(out, args.report)
