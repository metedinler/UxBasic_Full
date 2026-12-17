"""R2 WSTRING assignment and EACH six-engine parity."""
from pathlib import Path
import importlib.util, json, sys

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("six", ROOT / "tests/support/run_six_engine_parity.py")
six = importlib.util.module_from_spec(spec); spec.loader.exec_module(six)

def main():
    if len(sys.argv) != 3:
        print("usage: run_tests.py COMPILER OUT", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    suite = out / "positive"; suite.mkdir(); (suite / "expected").mkdir()
    root = Path(__file__).parent
    for p in root.glob("*.uxb"):
        if not p.name.startswith("negative_"): (suite / p.name).write_bytes(p.read_bytes())
    for p in (root / "expected").glob("*.txt"): (suite / "expected" / p.name).write_bytes(p.read_bytes())
    parity = out / "six_engines"
    stage = six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py",
                     "--compiler", compiler, "--suite", suite, "--out", parity,
                     "--exact-lines"], ROOT, 180)
    data = json.loads((parity / "results.json").read_text(encoding="utf-8"))
    required = {(p.stem, engine) for p in suite.glob("*.uxb") for engine in six.ENGINES}
    actual = {(Path(c["source"]).stem, c["engine"]) for c in data["cases"]}
    if stage["timedOut"] or not required or actual != required or len(data["cases"]) != len(required):
        raise ValueError("Incomplete WSTRING parity run")
    negative = root / "negative_invalid.uxb"
    diagnostics = []
    for engine, args in {
        "sem": ["sem"], "AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
        "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
        "JS": ["js"], "WASM": ["wat"],
    }.items():
        folder = out / "negative" / engine
        folder.mkdir(parents=True)
        result = six.run([compiler, *args, negative.resolve(), "--out-root", folder], folder, 30)
        ok = (result["exitCode"] > 0 and not result["timedOut"] and
              "cannot convert TYPE_I32 to TYPE_WSTRING" in result["stdout"] + result["stderr"])
        diagnostics.append({"engine": engine, "passed": ok, "stage": result})
    passed = sum(c["passed"] for c in diagnostics)
    report = {"positive": data, "negative_passed": passed, "negative_total": len(diagnostics),
              "diagnostics": diagnostics, "negativeSha256": six.digest(negative)}
    (out / "results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WSTRING execution {data['passed']}/{len(required)}, rejection {passed}/{len(diagnostics)}")
    return int(stage["exitCode"] != 0 or data["passed"] != len(required) or passed != len(diagnostics))

if __name__ == "__main__": raise SystemExit(main())
