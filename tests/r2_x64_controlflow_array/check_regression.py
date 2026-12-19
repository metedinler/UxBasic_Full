"""S-203. Require runtime output after block splitting and real bounds errors."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parent
tests = here.parent
compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
fixtures = out / "fixtures"
expected = fixtures / "expected"
expected.mkdir(parents=True)
errors = {}


def add(source, output=None, error=None):
    target = fixtures / source.name
    if target.exists():
        raise ValueError(f"Duplicate fixture {source.name}")
    shutil.copyfile(source, target)
    if error:
        errors[source.stem] = error
    else:
        (expected / f"{source.stem}.txt").write_text(output.rstrip("\n") + "\n", encoding="utf-8")


add(here / "dim_after_assert_call.uxb", "6")
add(here / "dim_after_try_throw.uxb", "caught\n6")
for name in ("array_params", "array_param_model", "array_bounds"):
    suite = tests / name
    for oracle in sorted((suite / "expected").glob("*.txt")):
        if "." in oracle.stem or oracle.stem.startswith("neg_"):
            continue
        add(suite / (oracle.stem + ".uxb"), oracle.read_text(encoding="utf-8-sig"))

for name in ("oop_class_arrays", "oop_redim", "r2_len_array"):
    suite = tests / name
    cases = json.loads((suite / "cases.json").read_text(encoding="utf-8-sig"))
    for stem, spec in cases.items():
        if "output" in spec:
            add(suite / (stem + ".uxb"), spec["output"])

for stem in ("oob_plain_read", "oob_plain_write", "oob_negative_index"):
    add(tests / "array_params" / (stem + ".uxb"), error="array index out of bounds")

error_file = out / "errors.json"
error_file.write_text(json.dumps(errors, indent=2), encoding="utf-8")
subprocess.run([sys.executable, tests / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", fixtures, "--out", out / "matrix",
                "--runtime-errors", error_file, "--exact-lines", "--response-artifacts"], check=True)
report = json.loads((out / "matrix/results.json").read_text(encoding="utf-8"))
if report["passed"] != 6 * len(list(fixtures.glob("*.uxb"))) or report["failed"]:
    raise ValueError("Incomplete array matrix")
