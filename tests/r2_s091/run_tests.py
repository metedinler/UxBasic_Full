"""R2 S-091 F80 print/link parity."""
from pathlib import Path
import importlib.util, json, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("six", ROOT / "tests/support/run_six_engine_parity.py")
six = importlib.util.module_from_spec(spec); spec.loader.exec_module(six)

def main():
    if len(sys.argv) != 3: print("usage: run_tests.py COMPILER OUT", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    suite = out / "positive"; suite.mkdir(); (suite / "expected").mkdir(); root = Path(__file__).parent
    (suite / "f80_print.uxb").write_bytes((root / "f80_print.uxb").read_bytes())
    (suite / "expected" / "f80_print.txt").write_bytes((root / "expected" / "f80_print.txt").read_bytes())
    parity = out / "six_engines"
    six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
             "--suite", suite, "--out", parity], ROOT, 180)
    data = json.loads((parity / "results.json").read_text(encoding="utf-8"))
    checks = [bool(c.get("passed")) for c in data.get("cases", [])]
    passed = sum(checks); failed = len(checks) - passed
    neg = subprocess.run([str(compiler), "sem", str(root / "negative_invalid.uxb"), "--out-root", str(out / "negative")],
                         cwd=ROOT, text=True, capture_output=True)
    neg_ok = neg.returncode != 0 and "cannot convert TYPE_STRING to TYPE_F80" in (neg.stdout + neg.stderr)
    passed += int(neg_ok); failed += int(not neg_ok)
    print(f"Toplam: {passed + failed} PASS: {passed} FAIL: {failed}")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
