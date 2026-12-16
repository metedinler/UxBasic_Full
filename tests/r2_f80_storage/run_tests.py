"""R2 F80 storage: native payload contract plus portable value probe."""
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
    for p in (root / "expected").glob("*"): (suite / "expected" / p.name).write_bytes(p.read_bytes())
    parity = out / "six_engines"
    six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
             "--suite", suite, "--out", parity], ROOT, 180)
    data = json.loads((parity / "results.json").read_text(encoding="utf-8"))
    passed = failed = 0
    for case in data.get("cases", []):
        ok = bool(case.get("passed"))
        source = Path(case.get("source", "")).name
        engine = case.get("engine", "")
        actual = str(case.get("actual", ""))
        if source == "raw_payload.uxb" and engine in ("JS", "WASM") and "NATIVE_ONLY_UNSUPPORTED" in actual:
            ok = True
        passed += int(ok); failed += int(not ok)
    negative = subprocess.run([str(compiler), "sem", str(root / "negative_invalid.uxb"),
                               "--out-root", str(out / "negative")], cwd=ROOT, text=True, capture_output=True)
    neg_ok = negative.returncode != 0 and "cannot convert TYPE_STRING to TYPE_F80" in (negative.stdout + negative.stderr)
    passed += int(neg_ok); failed += int(not neg_ok)
    print(f"Toplam: {passed + failed} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"positive": data, "negative_passed": int(neg_ok),
        "negative_total": 1}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
