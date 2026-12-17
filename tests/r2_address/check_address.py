"""Check the address lowering in a six-engine parity run and reject non-lvalues."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "r2_numeric_surface"))
from run_tests import COMMANDS, six
from check_pipe_ir import ast_nodes


def check(compiler, out):
    for engine in ("AST-x64", "MIR-x64", "JS", "WASM"):
        folder = out / "identity" / engine / "son" / "json"
        tree = json.loads((folder / "frontend/parser/ast.json").read_text(encoding="utf-8-sig"))
        calls = [n for n in ast_nodes(tree["root"])
                 if n["kind"] == "CALL_EXPR" and n["value"].upper() == "VARPTR"]
        module = json.loads((folder / "mir/canonical_mir.json").read_text(encoding="utf-8-sig"))
        names = [op["operands"][0].strip('"').upper() for op in module["instructions"]
                 if op["opcode"] == "MIR_VARPTR" and op["type"] == "TYPE_PTR"]
        if len(calls) != 4 or names != ["X", "X", "Y", "X"]:
            raise ValueError(f"{engine} expected four address operations, AST {len(calls)}, MIR {names}")
        print("PASS", engine, "AST and MIR")

    for name, expr in (("literal", "@4"), ("sum", "@(2 + 3)"),
                       ("nested", "@@x"), ("string", '@"abc"')):
        case = out / "negative" / name
        case.mkdir(parents=True)
        source = case / "test.uxb"
        source.write_text(f"DIM x AS I32\nDIM p AS PTR\np = {expr}\n", encoding="utf-8")
        for engine, args in COMMANDS.items():
            folder = case / engine
            folder.mkdir()
            stage = six.run([compiler, *args, source, "--out-root", folder], folder, 30)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
            error = "VARPTR expects an identifier or an array element argument"
            if stage["timedOut"] or stage["exitCode"] <= 0 or error not in stage["stdout"] + stage["stderr"]:
                raise ValueError(f"Unexpected rejection for {name}/{engine}")
            print("PASS", name, engine)


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
