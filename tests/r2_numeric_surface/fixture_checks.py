"""Run and verify fixed six-engine programs and their companion rejection cases."""
import json
import shutil
from pathlib import Path
import sys

from run_tests import COMMANDS, six


def fixture_checks(out, main, suite, programs, diagnostics, label):
    parity = json.loads((out / "six_engines/results.json").read_text(encoding="utf-8"))
    for field in ("compiler", "compilerSha256", "nativeRuntime"):
        if parity[field] != main[field]:
            raise ValueError(f"{label} compiler mismatch in {field}")
    if six.digest(main["compiler"]) != main["compilerSha256"]:
        raise ValueError(f"{label} compiler changed")
    expected = {(stem, engine) for stem in programs for engine in COMMANDS}
    for case in parity["cases"]:
        source = Path(case["source"])
        key = source.stem, case["engine"]
        if key not in expected or source != suite / (source.stem + ".uxb"):
            raise ValueError(f"Unexpected {label} sample {key}")
        expected.remove(key)
        oracle = (suite / "expected" / (source.stem + ".txt")).read_text(encoding="utf-8")
        ok = (case["passed"] and case["sourceSha256"] == six.digest(source)
              and case["expected"] == case["actual"] == oracle)
        yield {"name": "/".join(key), "passed": ok}
    if expected:
        raise ValueError(f"Missing {label} executions {expected}")
    for stem, diagnostic in diagnostics.items():
        source = (suite / (stem + ".uxb")).resolve()
        for engine, args in COMMANDS.items():
            folder = out / source.stem / engine
            stage = json.loads((folder / "stage.json").read_text(encoding="utf-8"))
            ok = (stage["args"] == [main["compiler"], *args, str(source), "--out-root", str(folder)]
                  and stage["sourceSha256"] == six.digest(source) and stage["exitCode"] > 0
                  and not stage["timedOut"] and diagnostic in stage["stdout"] + stage["stderr"])
            yield {"name": source.stem + "/" + engine, "passed": ok}


def execute(compiler, out, suite, programs, diagnostics, label):
    out.mkdir(parents=True)
    run = six.run([sys.executable, six.__file__, "--compiler", compiler,
                   "--suite", suite, "--out", out / "six_engines",
                   "--exact-lines", "--engines", *COMMANDS, "--only", *programs], suite, 600)
    if run["timedOut"] or run["exitCode"]:
        raise RuntimeError(run)
    run_diagnostics(compiler, out, suite, diagnostics)
    reference = json.loads((out / "six_engines/results.json").read_text(encoding="utf-8"))
    results = list(fixture_checks(out, reference, suite, programs, diagnostics, label))
    failed = [item["name"] for item in results if not item["passed"]]
    if failed:
        raise ValueError(failed)
    print(f"PASS {label} {len(results)} checks")


def run_diagnostics(compiler, out, suite, diagnostics):
    for stem in diagnostics:
        source = (suite / (stem + ".uxb")).resolve()
        for engine, args in COMMANDS.items():
            folder = out / source.stem / engine
            folder.mkdir(parents=True)
            stage = six.run([compiler, *args, source, "--out-root", folder], folder, 30)
            stage["sourceSha256"] = six.digest(source)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")


def prepare_library(out, create, library, sources, programs, diagnostics):
    suite = out.with_name(out.name + "_fixtures")
    if create:
        (suite / "expected").mkdir(parents=True)
    files = [library, *(sources / (n + ".uxb") for n in (*programs, *diagnostics)),
             *(sources / "expected" / (n + ".txt") for n in programs)]
    for source in files:
        target = suite / (source.name if source == library else source.relative_to(sources))
        if create:
            shutil.copyfile(source, target)
        if target.read_bytes() != source.read_bytes():
            raise ValueError(f"Library input differs from repository: {source}")
    return suite
