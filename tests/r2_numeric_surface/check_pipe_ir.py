"""Check B-015 single evaluation and argument order in pipe_order.uxb exports."""
import json
from pathlib import Path
import sys


def ast_nodes(tree):
    if isinstance(tree, dict):
        if tree.get("kind"):
            yield tree
        for item in tree.values():
            yield from ast_nodes(item)
    elif isinstance(tree, list):
        for item in tree:
            yield from ast_nodes(item)


def check(ast, mir):
    calls = [n for n in ast_nodes(ast["root"]) if n["kind"] == "CALL_EXPR"]
    difference, = [n for n in calls if n["symbol"] == "DIFFERENCE"]
    args = difference["children"]
    if [a.get("symbol") for a in args] != ["TRACEINT", "TRACEINT"]:
        raise ValueError("Expected two TRACEINT arguments")
    if any(a["parent"] != difference["index"] for a in args):
        raise ValueError("Broken pipe argument parent")
    if [[c["value"] for c in a["children"]] for a in args] != [["9"], ["4"]]:
        raise ValueError("Incorrect AST argument order")

    main, = [f for f in mir["functions"] if f["name"] == "MAIN"]
    instructions = [i for b in main["blocks"] for i in b["instructions"]]
    constants = {i["result"]: i["operands"][0] for i in instructions if i["opcode"] == "LOAD_CONST"}
    relevant = [i for i in instructions if i["opcode"] == "CALL"
                and i["operands"][0] in ("TRACEINT", "DIFFERENCE")]
    if [i["operands"][0] for i in relevant] != ["TRACEINT", "TRACEINT", "DIFFERENCE"]:
        raise ValueError("Extra, missing or reordered MIR calls")
    first, second, result = relevant
    if [constants[i["operands"][1]] for i in (first, second)] != ["9", "4"]:
        raise ValueError("Incorrect MIR evaluation order")
    if first["result"] == second["result"] or result["operands"][1:] != [first["result"], second["result"]]:
        raise ValueError("MIR did not forward both results exactly once")


if __name__ == "__main__":
    check(*(json.loads(Path(p).read_text(encoding="utf-8-sig")) for p in sys.argv[1:]))
    print("PASS pipe AST and MIR evaluation order")
