"""R2 FOR EACH STATIC six-engine positive parity."""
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
    for p in (Path(__file__).parent).glob("*.uxb"):
        if not p.name.startswith("negative_"): (suite / p.name).write_bytes(p.read_bytes())
    for p in (Path(__file__).parent / "expected").glob("*.txt"): (suite / "expected" / p.name).write_bytes(p.read_bytes())
    parity = out / "six_engines"
    six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
             "--suite", suite, "--out", parity], ROOT, 180)
    data = json.loads((parity / "results.json").read_text(encoding="utf-8"))
    checks = [bool(c.get("passed")) for c in data.get("cases", [])]
    passed = sum(checks); failed = len(checks) - passed
    neg = Path(__file__).parent / "negative_modify.uxb"
    neg_results = []
    commands = [
        [compiler, "run", neg], [compiler, "run", neg, "--interpreter-backend", "MIR"],
        [compiler, "bld", neg, "-o", out / "negative_x64.exe"],
        [compiler, "bld", neg, "--x64-mode", "AST", "-o", out / "negative_ast_x64.exe"],
        [compiler, "jsw", neg, "--out-root", out / "negative_js"],
        [compiler, "wat", neg, "--out-root", out / "negative_wasm"],
    ]
    for cmd in commands:
        p = subprocess.run([str(x) for x in cmd], cwd=ROOT, text=True, capture_output=True)
        ok = p.returncode != 0 and "FOR EACH STATIC source is modified directly" in (p.stdout + p.stderr)
        neg_results.append(ok)
    passed += sum(neg_results); failed += len(neg_results) - sum(neg_results)
    print(f"Toplam: {len(checks) + len(neg_results)} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"positive": data, "negative_passed": sum(neg_results),
        "negative_total": len(neg_results)}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
