"""Require a single square-root keyword and the TIP-P6 rejection in every profile."""
import json
from pathlib import Path
import sys

from run_tests import COMMANDS, six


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
            if removed:
                ok &= stage["exitCode"] > 0 and "SQRT kaldirildi; SQR kullanin (TIP-P6)" in stage["stdout"] + stage["stderr"]
            else:
                ok &= stage["exitCode"] == 0
            results.append({"spelling": spelling, "engine": engine, "kinds": kinds,
                            "passed": ok and not stage["timedOut"]})
    (out / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    failed = [r for r in results if not r["passed"]]
    print(f"SQR token and call checks {len(results) - len(failed)}/{len(results)}")
    for result in failed:
        print(result)
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()))
