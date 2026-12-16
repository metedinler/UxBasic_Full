"""R2 WSTRING assignment and EACH six-engine parity."""
from pathlib import Path
import importlib.util, json, subprocess, sys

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
    six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
             "--suite", suite, "--out", parity], ROOT, 180)
    data = json.loads((parity / "results.json").read_text(encoding="utf-8"))
    checks = [bool(c.get("passed")) for c in data.get("cases", [])]
    passed = sum(checks); failed = len(checks) - passed
    negative = subprocess.run([str(compiler), "sem", str(root / "negative_invalid.uxb"),
                               "--out-root", str(out / "negative")], cwd=ROOT, text=True, capture_output=True)
    neg_ok = negative.returncode != 0 and "cannot convert TYPE_I32 to TYPE_WSTRING" in (negative.stdout + negative.stderr)
    passed += int(neg_ok); failed += int(not neg_ok)
    print(f"Toplam: {len(checks) + 1} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"positive": data, "negative_passed": int(neg_ok),
        "negative_total": 1}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
