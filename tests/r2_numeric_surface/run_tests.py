"""R2 radix text builtins: six-engine positive parity."""
from pathlib import Path
import importlib.util, json, subprocess, sys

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
    for src in fixture_root.glob("*.uxb"):
        (positive / src.name).write_bytes(src.read_bytes())
    for expected in (fixture_root / "expected").glob("*.txt"):
        (positive / "expected" / expected.name).write_bytes(expected.read_bytes())
    parity = out / "six_engines"
    run = six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
                   "--suite", positive, "--out", parity], ROOT, 180)
    results = json.loads((parity / "results.json").read_text(encoding="utf-8")) if (parity / "results.json").is_file() else {}
    checks = [("positive/" + c.get("engine", ""), bool(c.get("passed"))) for c in results.get("cases", [])]
    passed = sum(ok for _, ok in checks); failed = len(checks) - passed
    print(f"Six-engine numeric checks: {len(checks)} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"compiler": str(compiler), "passed": passed, "failed": failed,
        "checks": [{"name": n, "passed": ok} for n, ok in checks]}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
