"""Run actual native/Node programs, checking worker identities independently of PRINT."""
import json
import os
from pathlib import Path
import subprocess
import sys

suite = Path(__file__).resolve().parent
compiler, output = [Path(arg).resolve() for arg in sys.argv[1:]]
engines = ["AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM"]
expected = {
    "task_group": [("WORKER", [4]), ("WORKER", [6])],
    "task_join": [("W", [21])],
    "task_zero": [("READY", [])],
    "task_two": [("SUM", [20, -25]), ("SUM", [39, 3])],
    "task_shadow": [("SUM", [20, -25]), ("SUM", [39, 3])],
}
env = os.environ.copy()
env["NODE_OPTIONS"] = env.get("NODE_OPTIONS", "") + f' --require="{(suite / "trace.cjs").as_posix()}"'
subprocess.run([sys.executable, suite.parent / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", suite, "--out", output,
                "--exact-lines", "--response-artifacts", "--engines", *engines],
               env=env, check=True)
report = json.loads((output / "results.json").read_text(encoding="utf-8"))
if report["passed"] != len(engines) * len(expected) or report["failed"]:
    raise ValueError("Incomplete worker matrix")
for stem, calls in expected.items():
    for engine in ["JS", "WASM"]:
        folder = output / stem / engine
        rows = [json.loads(p.read_text()) for p in folder.glob("worker-*.json")]
        ids = {row["threadId"] for row in rows}
        if len(ids) != len(calls) or min(ids) <= 0:
            raise ValueError(f"Missing distinct worker threads in {folder}")
        actual = sorted((r["lane"], r["args"]) for r in rows)
        if actual != [("__SLOTLANE_THREAD_" + fn, args) for fn, args in calls]:
            raise ValueError(f"Worker input mismatch in {folder}: {actual}")
        print("PASS workers", stem, engine, sorted(ids))
