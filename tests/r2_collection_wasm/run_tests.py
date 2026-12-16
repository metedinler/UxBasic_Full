"""WASM LIST/DICT/SET STATIC host ABI acceptance."""
from pathlib import Path
import json, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "tests/r2_collection_js/static_collections.uxb"
EXPECTED = (ROOT / "tests/r2_collection_js/expected.txt").read_text(encoding="utf-8").strip()
def norm(s): return "\n".join(x.strip("\r") for x in s.splitlines() if x and not x.startswith("INFO:"))
def main():
    if len(sys.argv) != 3: print("usage: run_tests.py COMPILER OUT", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    wat = out / "program.wat"; wasm = out / "program.wasm"; wabt = ROOT / "tools/wabt/bin/wat2wasm.exe"
    build = subprocess.run([str(compiler), "wat", str(SRC), "--out-root", str(out), "--emit-wasm", "--wat-out", str(wat), "--wasm-out", str(wasm), "--wat2wasm", str(wabt)], cwd=ROOT, text=True, capture_output=True)
    runner = out / "run_wasm.js"
    run = subprocess.run(["node", str(runner)], cwd=ROOT, text=True, capture_output=True) if build.returncode == 0 and runner.is_file() else None
    actual = norm((run.stdout if run else "") + (run.stderr if run else ""))
    ok = build.returncode == 0 and run is not None and run.returncode == 0 and actual == EXPECTED
    result = {"compiler": str(compiler), "build_exit": build.returncode, "run_exit": None if run is None else run.returncode, "expected": EXPECTED, "actual": actual, "passed": ok}
    (out / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("WASM collection STATIC: " + ("PASS" if ok else "FAIL")); return 0 if ok else 1
if __name__ == "__main__": raise SystemExit(main())
