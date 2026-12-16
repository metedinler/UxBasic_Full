"""S-171 loop-local DIM regression: positive six-engine parity plus a negative duplicate gate."""
from __future__ import annotations
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUITE = Path(__file__).parent

def run(compiler: Path, *args: str):
    env = os.environ.copy()
    env["UXB_NATIVE_RUNTIME_DIR"] = str(ROOT / "bin")
    return subprocess.run([str(compiler), *args], cwd=ROOT, text=True,
                          capture_output=True, env=env, timeout=120)

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: run_tests.py COMPILER", file=sys.stderr)
        return 2
    compiler = Path(sys.argv[1]).resolve()
    rows = []
    positive = SUITE / "dim_loop_scope.uxb"
    expected = "1\n2"
    parity_out = ROOT / "reports" / "r2_s171_20261207" / "positive_six_engine"
    parity_cmd = [sys.executable, str(ROOT / "tests" / "support" / "run_six_engine_parity.py"),
                  "--compiler", str(compiler), "--suite", str(SUITE), "--out", str(parity_out),
                  "--engines", "AST", "MIR", "MIR-x64", "AST-x64", "JS", "WASM",
                  "--only", positive.stem]
    parity = subprocess.run(parity_cmd, cwd=ROOT, text=True, capture_output=True,
                            env={**os.environ, "UXB_NATIVE_RUNTIME_DIR": str(ROOT / "bin")},
                            timeout=600)
    parity_report = parity_out / "results.json"
    if parity_report.is_file():
        data = json.loads(parity_report.read_text(encoding="utf-8"))
        for case in data.get("cases", []):
            name = case["engine"]
            ok = bool(case.get("passed"))
            rows.append({"name": "positive/" + name, "passed": ok,
                         "exit": 0 if ok else 1, "stdout": case.get("actual", ""),
                         "stderr": ""})
            print(("PASS" if ok else "FAIL") + " positive/" + name)
    else:
        rows.append({"name": "positive/six-engine-runner", "passed": False,
                     "exit": parity.returncode, "stdout": parity.stdout,
                     "stderr": parity.stderr})
        print("FAIL positive/six-engine-runner")

    negative = SUITE / "duplicate_same_scope.uxb"
    p = run(compiler, "run", str(negative))
    text = (p.stdout + p.stderr).lower()
    ok = p.returncode != 0 and "duplicate" in text
    rows.append({"name": "negative/duplicate_same_scope", "passed": ok,
                 "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr})
    print(("PASS" if ok else "FAIL") + " negative/duplicate_same_scope")

    out = ROOT / "reports" / "r2_s171_20261207" / "results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"schema": "uxb.r2.s171.v1", "cases": rows},
                              ensure_ascii=False, indent=2), encoding="utf-8")
    passed = sum(1 for r in rows if r["passed"])
    print(f"Toplam: {len(rows)} PASS: {passed} FAIL: {len(rows)-passed}")
    return 0 if passed == len(rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
