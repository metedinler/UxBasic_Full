"""Check the evaluated size, positive guard and committed setting in emitted IR."""
import json
from pathlib import Path
import sys

from check_pipe_ir import ast_nodes


def check(parity):
    for engine in ("MIR", "AST-x64", "MIR-x64", "JS", "WASM"):
        folder = parity / "sizeonce" / engine / "son" / "json"
        tree = json.loads((folder / "frontend/parser/ast.json").read_text(encoding="utf-8-sig"))
        calls = [node for node in ast_nodes(tree["root"])
                 if node["kind"] == "CALL_EXPR" and node["value"].upper() == "SIZEARG"]
        ir = json.loads((folder / "mir/canonical_mir.json").read_text(encoding="utf-8-sig"))
        ops = ir["instructions"]
        result, = [op["result"] for op in ops
                   if op["opcode"] == "MIR_CALL" and op["operands"] == ["SIZEARG"]]
        setting = "_UXB_STRING_SIZE"
        candidate = setting + "_CANDIDATE"
        literals = {op["result"]: op["operands"][0] for op in ops if op["opcode"] == "MIR_LOAD_CONST"}
        stores = [(op["result"], op["operands"][0]) for op in ops if op["opcode"] == "MIR_STORE_LOCAL"]
        values = [literals.get(src, src) for target, src in stores if target == setting]
        comparisons = [op for op in ops if op["opcode"] == "MIR_GT"
                       and op["operands"][0] == candidate and literals.get(op["operands"][1]) == "0"]
        if (len(calls) != 1 or len(comparisons) != 1 or (candidate, result) not in stores
                or values != ["0", "255", candidate]):
            raise ValueError(f"{engine} missing string size evaluation, guard or setting: {stores}")
        print("PASS", engine, "SETSTRINGSIZE")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
