"""Verify error exits, retained primary message and control flow on six engines."""
import json
from pathlib import Path
import subprocess
import sys

tests = Path(__file__).resolve().parents[1]
suite = tests / "r2_finally" / "uncaught"
compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
subprocess.run([sys.executable, tests / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", suite, "--out", out,
                "--runtime-errors", suite / "errors.json", "--exact-lines",
                "--response-artifacts"], check=True)
report = json.loads((out / "results.json").read_text(encoding="utf-8"))
if report["passed"] != 12 or report["failed"]:
    raise ValueError("Incomplete FINALLY error matrix")
for case in report["cases"]:
    stem, engine = Path(case["source"]).stem, case["engine"]
    if engine in ("AST", "MIR"):
        printed = (out / stem / engine / "program_stdout.txt").read_text(encoding="utf-8-sig")
    else:
        printed = case["stages"][-1]["stdout"]
    lines = printed.splitlines()
    first = "cleanup" if stem == "body_error" else "body"
    if not lines or lines[0] != first or lines.count(first) != 1 or "unreachable" in lines:
        raise ValueError(f"Unexpected control flow in {stem}/{engine}: {printed}")
    if stem == "body_error":
        text = case["actual"]
        if "cleanup-failure" in text and text.index("cleanup-failure") < text.index("body-failure"):
            raise ValueError(f"Lost primary error in {engine}: {text}")
