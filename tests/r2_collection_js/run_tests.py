"""JS collection STATIC host-binding acceptance."""
from pathlib import Path
import json, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
def norm(s): return "\n".join(x.strip("\r") for x in s.splitlines() if x and not x.startswith("INFO:"))
def main():
    if len(sys.argv) != 3: print("usage: run_tests.py COMPILER OUT", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    src = Path(__file__).parent / "static_collections.uxb"; artifact = out / "program.js"
    build = subprocess.run([str(compiler), "jsw", str(src), "--out-root", str(out), "--js-out", str(artifact)], cwd=ROOT, text=True, capture_output=True)
    run = subprocess.run(["node", str(artifact)], cwd=ROOT, text=True, capture_output=True) if build.returncode == 0 and artifact.is_file() else None
    actual = norm((run.stdout if run else "") + (run.stderr if run else ""))
    expected = (Path(__file__).parent / "expected.txt").read_text(encoding="utf-8").strip()
    ok = build.returncode == 0 and run is not None and run.returncode == 0 and actual == expected
    result = {"compiler": str(compiler), "build_exit": build.returncode, "run_exit": None if run is None else run.returncode, "expected": expected, "actual": actual, "passed": ok}
    (out / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("JS collection STATIC: " + ("PASS" if ok else "FAIL")); return 0 if ok else 1
if __name__ == "__main__": raise SystemExit(main())
