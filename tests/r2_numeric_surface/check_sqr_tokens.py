"""Require a single square-root keyword and the TIP-P6 rejection in every profile."""
import json
from pathlib import Path
import sys

from run_tests import COMMANDS, six


def ast_calls(node):
    if not isinstance(node, dict):
        return
    if node["kind"] == "CALL_EXPR":
        yield node["value"]
    for child in (node.get("left"), node.get("right"), *node.get("children", [])):
        yield from ast_calls(child)


def check(compiler, out):
    out.mkdir(parents=True)
    results = []
    for spelling in ("SQR", "sQr", "SQRT", "sQrT"):
        removed = spelling.upper() == "SQRT"
        source = out / (("lower_" if spelling != spelling.upper() else "upper_") + spelling + ".uxb")
        source.write_text(f"PRINT {spelling}(49)\n", encoding="utf-8")
        for engine, args in COMMANDS.items():
            folder = out / source.stem / engine
            folder.mkdir(parents=True)
            tokens = folder / "tokens.json"
            stage = six.run([compiler, *args, source, "--out-root", folder,
                             "--tokens-json-out", tokens], folder, 30)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
            entries = json.loads(tokens.read_text(encoding="utf-8-sig"))
            kinds = [(t["kind"], t["tokKind"]) for t in entries if t["rawLexeme"] == spelling]
            ok = kinds == ([("IDENT", 4)] if removed else [("KEYWORD", 3)])
            calls, targets = [], []
            if removed:
                ok &= stage["exitCode"] > 0 and "SQRT kaldirildi; SQR kullanin (TIP-P6)" in stage["stdout"] + stage["stderr"]
            else:
                reports = folder / "son/json"
                tree = reports / "frontend/parser/ast.json"
                if tree.exists():
                    calls = list(ast_calls(json.loads(tree.read_text(encoding="utf-8-sig"))["root"]))
                ok &= stage["exitCode"] == 0 and calls == ["SQR"]
                if engine != "AST":
                    mir = reports / "mir/canonical_mir.json"
                    if mir.exists():
                        instructions = json.loads(mir.read_text(encoding="utf-8-sig"))["instructions"]
                        targets = [i["operands"][0] for i in instructions
                                   if i["opcode"] == "MIR_CALL" and i["operands"]]
                    ok &= targets.count("SQR") == 1 and "SQRT" not in targets
            results.append({"spelling": spelling, "engine": engine, "kinds": kinds,
                            "ast_calls": calls, "mir_targets": targets,
                            "passed": ok and not stage["timedOut"]})
    (out / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    failed = [r for r in results if not r["passed"]]
    print(f"SQR token and call checks {len(results) - len(failed)}/{len(results)}")
    for result in failed:
        print(result)
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()))
