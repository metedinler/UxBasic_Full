"""Verify forward DECLAREs, definition arity and parameter types in six engines."""
import json
from pathlib import Path
import sys

from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "declare_siki"
PROGRAMS = ("declare_fonksiyon_ileri", "declare_ileri_cagri",
            "declare_karsilikli_ozyineleme", "declare_ad_alani")
DIAGNOSTICS = {
    "neg_declare_arite_uyusmazligi": "UXB_DECLARE_MISSING_DEFINITION",
    "neg_declare_imza_uyusmazligi": "declaration signature mismatch TOPLA",
}


def checks(out, main):
    parity = json.loads((out / "six_engines/results.json").read_text(encoding="utf-8"))
    for field in ("compiler", "compilerSha256", "nativeRuntime"):
        if parity[field] != main[field]:
            raise ValueError(f"DECLARE compiler mismatch in {field}")
    if six.digest(main["compiler"]) != main["compilerSha256"]:
        raise ValueError("DECLARE compiler changed")
    expected = {(stem, engine) for stem in PROGRAMS for engine in COMMANDS}
    for case in parity["cases"]:
        source = Path(case["source"])
        key = source.stem, case["engine"]
        if key not in expected or source != SUITE / (source.stem + ".uxb"):
            raise ValueError(f"Unexpected DECLARE sample {key}")
        expected.remove(key)
        oracle = (SUITE / "expected" / (source.stem + ".txt")).read_text(encoding="utf-8")
        ok = (case["passed"] and case["sourceSha256"] == six.digest(source)
              and case["expected"] == case["actual"] == oracle)
        yield {"name": "/".join(key), "passed": ok}
    if expected:
        raise ValueError(f"Missing DECLARE executions {expected}")
    for stem, diagnostic in DIAGNOSTICS.items():
        source = SUITE / (stem + ".uxb")
        for engine, args in COMMANDS.items():
            folder = out / stem / engine
            stage = json.loads((folder / "stage.json").read_text(encoding="utf-8"))
            ok = (stage["args"] == [main["compiler"], *args, str(source), "--out-root", str(folder)]
                  and stage["sourceSha256"] == six.digest(source) and stage["exitCode"] > 0
                  and not stage["timedOut"] and diagnostic in stage["stdout"] + stage["stderr"])
            yield {"name": stem + "/" + engine, "passed": ok}


def main(compiler, out):
    out.mkdir(parents=True)
    run = six.run([sys.executable, six.__file__, "--compiler", compiler,
                   "--suite", SUITE, "--out", out / "six_engines",
                   "--exact-lines", "--engines", *COMMANDS, "--only", *PROGRAMS], SUITE, 240)
    if run["timedOut"] or run["exitCode"]:
        raise RuntimeError(run)
    for stem in DIAGNOSTICS:
        source = SUITE / (stem + ".uxb")
        for engine, args in COMMANDS.items():
            folder = out / stem / engine
            folder.mkdir(parents=True)
            stage = six.run([compiler, *args, source, "--out-root", folder], folder, 30)
            stage["sourceSha256"] = six.digest(source)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
    reference = json.loads((out / "six_engines/results.json").read_text(encoding="utf-8"))
    results = list(checks(out, reference))
    failed = [item["name"] for item in results if not item["passed"]]
    if failed:
        raise ValueError(failed)
    print(f"PASS DECLARE {len(results)} checks")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
