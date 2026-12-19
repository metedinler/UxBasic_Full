"""Check generation invalidation and independent live aliases on every engine."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

tests = Path(__file__).resolve().parents[1]
compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
suite = out / "fixtures"
expected = suite / "expected"
expected.mkdir(parents=True)
errors = {}
for name, oracle in (
    ("ref_fresh", "42\n81\n"),
    ("ref_other_live", "99\n"),
    ("ref_redim_bad", None),
    ("ref_stale_write", None),
    ("ref_two_bad", None),
):
    shutil.copyfile(tests / "r2_ptr_ref" / (name + ".uxb"), suite / (name + ".uxb"))
    if oracle:
        (expected / (name + ".txt")).write_text(oracle, encoding="utf-8")
    else:
        errors[name] = "invalid or expired REF"

legacy = tests / "kv_kapanis"
for name in ("s113_ref_param_read", "s765_ref_param_farkli_ad", "s765_ref_param_iki_dizi"):
    shutil.copyfile(legacy / (name + ".uxb"), suite / (name + ".uxb"))
    oracle = (legacy / "expected" / (name + ".txt")).read_text(encoding="utf-8-sig")
    (expected / (name + ".txt")).write_text(oracle.rstrip("\n") + "\n", encoding="utf-8")

error_file = out / "errors.json"
error_file.write_text(json.dumps(errors, indent=2), encoding="utf-8")
subprocess.run([sys.executable, tests / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", suite, "--out", out / "matrix",
                "--runtime-errors", error_file, "--exact-lines", "--response-artifacts"], check=True)
report = json.loads((out / "matrix/results.json").read_text(encoding="utf-8"))
if report["passed"] != 48 or report["failed"]:
    raise ValueError("Incomplete REF matrix")
