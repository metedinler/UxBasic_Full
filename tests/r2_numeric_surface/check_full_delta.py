"""Reproduce the measured subset of the original R2-71 backlog, without filling other rows."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys

from check_code_addresses import PROGRAMS, NATIVE
from coverage import ENGINES, ROLES, write_coverage
from flow_cases import MATH_CASES, REJECTIONS
from run_tests import COMMANDS, six

HERE = Path(__file__).resolve().parent
SELECTED = {22, 26, 31, 105, 106, 154, 155, 158, 159, 208, 244, 250, 271, 299, 300, 350, 351, 371, 390, 407, 415}


def basic(compiler, out):
    out.mkdir(parents=True, exist_ok=True)
    suite = out / "positive"
    (suite / "expected").mkdir(parents=True)
    manifest = HERE.parents[1] / "manifests/library_types/uxmath/rational.library_type.json"
    for folder in (out, suite):
        (folder / manifest.name).write_bytes(manifest.read_bytes())
    for stem in ("typed_native", "internal_type_literals", *MATH_CASES):
        for name in (stem + ".uxb", "expected/" + stem + ".txt"):
            (suite / name).write_bytes((HERE / name).read_bytes())
    subprocess.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", suite,
                    "--out", out / "six_engines", "--exact-lines", "--only",
                    "typed_native", "internal_type_literals", *MATH_CASES], check=True)
    report = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    results = [dict(name=Path(c["source"]).stem + "/" + c["engine"], passed=c["passed"])
               for c in report["cases"]]
    for name in ("native_missing_address", "native_bad_address", "internal_error",
                 "math_rational_type", "math_rational_empty"):
        source, expected = REJECTIONS[name]
        for engine, route in COMMANDS.items():
            folder = out / name / engine
            folder.mkdir(parents=True)
            path = out / (name + ".uxb")
            path.write_text(source + "\n", encoding="utf8")
            stage = six.run([compiler, *route, path], folder, 30)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf8")
            ok = not stage["timedOut"] and stage["exitCode"] > 0 and expected in stage["stdout"] + stage["stderr"]
            results.append(dict(name=name + "/" + engine, passed=ok))
    if len(results) != 90 or any(not r["passed"] for r in results):
        raise ValueError([r["name"] for r in results if not r["passed"]])
    (out / "results.json").write_text(json.dumps(dict(checks=results), indent=2), encoding="utf8")
    print("PASS NATIVE, TYPE_ERROR and uxmath 90 checks")


def verify(out):
    write_coverage(out)
    with (out / "r2.tsv").open(encoding="utf8") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        rows = [row for row in reader if int(row["R2"]) in SELECTED]
    if {int(r["R2"]) for r in rows} != SELECTED:
        raise ValueError("R2 rows missing")
    for row in rows:
        name = row["Öğe"]
        for engine in ENGINES[:6]:
            required = "TOOL_PASS" if name in ROLES else "SAMPLE_PASS"
            if name in PROGRAMS and engine not in NATIVE:
                required = "NATIVE_REQUIRED"
            if row[engine] != required:
                raise ValueError(f"{name}/{engine} expected {required}, got {row[engine]}")
    with (out / "delta.tsv").open("w", newline="", encoding="utf8") as stream:
        writer = csv.DictWriter(stream, fieldnames=reader.fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"PASS {len(rows)} R2 rows across six routes")


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    executable = Path(os.environ.get("UXB_COMPILER_EXE", compiler)).resolve()
    runtime = Path(os.environ.get("UXB_NATIVE_RUNTIME_DIR", executable.parent)).resolve()
    os.environ["UXB_NATIVE_RUNTIME_DIR"] = str(runtime)
    if out.exists():
        raise ValueError("Use a new output directory")
    basic(compiler, out)
    for script, *args in [
        ("check_code_addresses.py", compiler, out / "addresses"),
        ("../r2_file_types/check_tool_roles.py", executable, out / "tool_roles", runtime),
        ("check_tool_coverage.py", out),
        ("check_process.py", compiler, out / "process"),
        ("check_stringx.py", compiler, out / "stringx"),
        ("check_shell.py", compiler, out / "shell"),
        ("check_shell_coverage.py", out / "shell"),
        ("../r2_shell_win64/check_options.py", compiler, out / "options"),
    ]:
        subprocess.run([sys.executable, HERE / script, *args], check=True)
    verify(out)
