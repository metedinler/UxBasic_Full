"""Check compiler-only VAL calls in emitted IR and reject direct source use."""
import hashlib
import json
from pathlib import Path
import sys

from run_tests import COMMANDS, six

from flow_cases import HELPERS


def nodes(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from nodes(child)
    elif isinstance(value, list):
        for child in value:
            yield from nodes(child)


def calls(path):
    return nodes(json.loads(path.read_text(encoding="utf-8-sig")))


def check(compiler, run):
    source = run / "positive/val.uxb"
    if source.read_bytes() != Path(__file__).with_name("val.uxb").read_bytes():
        raise ValueError("Unexpected VAL fixture")
    out = run / "internal_val"
    out.mkdir()
    ast, mir = out / "ast.json", out / "mir.json"
    stage = six.run([compiler, "run", source, "--ast-json-out", ast, "--mir-json-out", mir], out, 60)
    (out / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
    if stage["exitCode"] or stage["timedOut"]:
        raise ValueError("VAL IR export failed")
    generated = {n["symbol"] for n in calls(ast)
                 if n.get("kind") == "CALL_EXPR" and n.get("line") == 0 and n.get("symbol")}
    lowered = {(n["operands"][0], len(n["operands"]) - 1) for n in calls(mir)
               if n.get("opcode") == "CALL" and n.get("operands")}
    checks = []
    for name, arity in HELPERS.items():
        if name not in generated or (name, arity) not in lowered:
            raise ValueError(f"Missing generated call {name} with arity {arity}")
        bad = out / (name + ".uxb")
        args = '"42", 0' if arity == 2 else '"42", 1, 0'
        bad.write_text(f"PRINT {name}({args})\n", encoding="utf-8")
        for engine, args in COMMANDS.items():
            folder = out / name / engine
            folder.mkdir(parents=True)
            result = six.run([compiler, *args, bad, "--out-root", folder], folder, 30)
            (folder / "stage.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
            text = result["stdout"] + result["stderr"]
            ok = (result["exitCode"] > 0 and not result["timedOut"]
                  and "underscore commands are disabled" in text and name.lower() in text.lower())
            checks.append({"name": f"private{name}/{engine}", "passed": ok})
    report = {"checks": checks, "compiler": str(compiler),
              "val_sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
    (out / "results.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    passed = sum(c["passed"] for c in checks)
    print(f"VAL generated calls {len(HELPERS)}, direct call rejections {passed}/{len(checks)}")
    return int(passed != len(checks))


if __name__ == "__main__":
    raise SystemExit(check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()))
