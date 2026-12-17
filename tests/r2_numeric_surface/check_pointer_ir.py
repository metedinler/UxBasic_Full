"""Verify that a typed pointer offset is scaled once, before backend selection."""
import json
from pathlib import Path
import sys

from check_pipe_ir import ast_nodes
from run_tests import six


def check(compiler, out):
    out.mkdir(parents=True)
    for stem, stride, count in (("rawdist", 1, 0), ("ptr_byte", 1, 0),
                                ("ptr_i16", 2, 4), ("ptr_i32", 4, 4),
                                ("ptr_i64", 8, 4), ("ptr_f80", 16, 4),
                                ("ptr_record", 12, 1), ("ptr_eval", 4, 1)):
        source = Path(__file__).resolve().with_name(stem + ".uxb")
        folder = out / stem
        folder.mkdir()
        ast, mir = folder / "ast.json", folder / "mir.json"
        stage = six.run([compiler, "run", source, "--ast-json-out", ast,
                         "--mir-json-out", mir, "--out-root", folder], folder, 60)
        (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
        if stage["exitCode"] or stage["timedOut"]:
            raise ValueError(f"IR export failed for {stem}")
        nodes = list(ast_nodes(json.loads(ast.read_text(encoding="utf-8-sig"))["root"]))
        factors = [n["right"]["value"] for n in nodes if n["kind"] == "BINARY" and n["op"] == "*"]
        module = json.loads(mir.read_text(encoding="utf-8-sig"))
        main, = [fn for fn in module["functions"] if fn["name"] == "MAIN"]
        ops = [i for block in main["blocks"] for i in block["instructions"]]
        literals = {i["result"]: i["operands"][0] for i in ops if i["opcode"] == "LOAD_CONST"}
        lowered = [literals.get(i["operands"][1]) for i in ops if i["opcode"] == "MUL"]
        if factors != [str(stride)] * count or lowered != factors:
            raise ValueError(f"{stem}: expected {count} scales by {stride}, AST {factors}, MIR {lowered}")
        print("PASS", stem, count, stride)


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
