"""R2 radix text builtins: six-engine output and diagnostic parity."""
from pathlib import Path
import importlib.util, json, sys

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("six", ROOT / "tests/support/run_six_engine_parity.py")
six = importlib.util.module_from_spec(spec); spec.loader.exec_module(six)

def main():
    if len(sys.argv) != 3:
        print("usage: run_tests.py COMPILER OUT", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    positive = out / "positive"
    positive.mkdir()
    (positive / "expected").mkdir()
    fixture_root = Path(__file__).parent
    positives = ["radix", "radix_signed", "radix_wide", "unary"]
    for stem in positives:
        src = fixture_root / (stem + ".uxb")
        (positive / src.name).write_bytes(src.read_bytes())
    for expected in (fixture_root / "expected").glob("*.txt"):
        (positive / "expected" / expected.name).write_bytes(expected.read_bytes())
    parity = out / "six_engines"
    run = six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
                   "--suite", positive, "--out", parity], ROOT, 180)
    results = json.loads((parity / "results.json").read_text(encoding="utf-8")) if (parity / "results.json").is_file() else {}
    cases = results.get("cases", [])
    required = {(stem, engine) for stem in positives for engine in six.ENGINES}
    actual = {(Path(c["source"]).stem, c["engine"]) for c in cases}
    if run["exitCode"] or run["timedOut"] or actual != required or len(cases) != len(required):
        print(run["stdout"], run["stderr"], file=sys.stderr)
        print("Positive parity run failed or incomplete", file=sys.stderr)
        return 1
    checks = [(Path(c["source"]).stem + "/" + c["engine"], c["passed"]) for c in cases]
    commands = {
        "AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
        "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
        "JS": ["js"], "WASM": ["wat"],
    }
    negatives = []
    for stem, name in [("negative_text", "HEX"), ("negative_oct", "OCT"), ("negative_bin", "BIN")]:
        negatives.append((fixture_root / (stem + ".uxb"),
                          "UXB_RADIX_ARGUMENT_COUNT: " + name + " expects one argument"))
    for line in (positive / "unary.uxb").read_text(encoding="utf-8").splitlines():
        name = line.split("(", 1)[0].split()[1]
        source = out / ("missing_" + name + ".uxb")
        source.write_text(f"PRINT {name}()\n", encoding="utf-8")
        count = "1 to 2" if name == "LEN" else "exactly 1"
        negatives.append((source, f"{name} expects {count} argument(s)"))
    for source, diagnostic in negatives:
        stem = source.stem
        for engine, args in commands.items():
            folder = out / stem / engine
            folder.mkdir(parents=True)
            stage = six.run([compiler, *args, source,
                             "--out-root", folder], folder, 30)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
            ok = (stage["exitCode"] > 0 and not stage["timedOut"]
                  and diagnostic in stage["stdout"] + stage["stderr"])
            checks.append((stem + "/" + engine, ok))
    passed = sum(ok for _, ok in checks); failed = len(checks) - passed
    print(f"Six-engine numeric checks: {len(checks)} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"compiler": str(compiler), "passed": passed, "failed": failed,
        "checks": [{"name": n, "passed": ok} for n, ok in checks]}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
