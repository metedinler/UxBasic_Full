"""Check existing DELETE contracts and real uncaught destructor exits."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parent
tests = here.parent
compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]


def run(suite, target, count, *extra):
    subprocess.run([sys.executable, tests / "support/run_six_engine_parity.py",
                    "--compiler", compiler, "--suite", suite, "--out", target,
                    "--exact-lines", "--response-artifacts", *extra], check=True)
    report = json.loads((target / "results.json").read_text(encoding="utf-8"))
    if report["passed"] != count or report["failed"]:
        raise ValueError(f"Incomplete DELETE matrix for {suite}")
    return report["cases"]


uncaught = here / "uncaught"
for case in run(uncaught, out / "errors", 24, "--runtime-errors", uncaught / "errors.json"):
    stem, engine = Path(case["source"]).stem, case["engine"]
    if engine in ("AST", "MIR"):
        printed = (out / "errors" / stem / engine / "program_stdout.txt").read_text(encoding="utf-8-sig")
    else:
        printed = case["stages"][-1]["stdout"]
    lines = printed.splitlines()
    if stem.endswith("_alias") and lines[:2] != ["DTOR", "CAUGHT"]:
        raise ValueError(f"Lost destructor error in {stem}/{engine}: {printed}")
    if not lines or lines[0] != "DTOR" or lines.count("DTOR") != 1 or "UNREACHABLE" in lines:
        raise ValueError(f"Unexpected control flow in {stem}/{engine}: {printed}")

fixtures = out / "fixtures"
expected = fixtures / "expected"
expected.mkdir(parents=True)
for suite, pattern in (("p13b_dtor_20261118", "destructor_*.uxb"),
                       ("oop_parity", "delete_*.uxb")):
    for source in sorted((tests / suite).glob(pattern)):
        oracle = source.parent / "expected" / (source.stem + ".txt")
        if source.stem == "delete_then_read_after_alloc":
            continue  # runtime error, no exact stdout oracle
        shutil.copyfile(source, fixtures / source.name)
        output = oracle.read_text(encoding="utf-8-sig").rstrip("\n")
        (expected / oracle.name).write_text(output + "\n", encoding="utf-8")

arrays = tests / "oop_class_arrays"
cases = json.loads((arrays / "cases.json").read_text(encoding="utf-8-sig"))
shutil.copyfile(arrays / "delete_index_once.uxb", fixtures / "delete_index_once.uxb")
(expected / "delete_index_once.txt").write_text(cases["delete_index_once"]["output"] + "\n", encoding="utf-8")
run(fixtures, out / "matrix", 126)
