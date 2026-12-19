"""R2 address profile. Only machine code has an actual procedure or label address."""
import json
from pathlib import Path
import sys

from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "sadd_model"
PROGRAMS = {"CODEPTR": "codeptr_routines", "LPTR": "lptr_label"}
NATIVE = ("AST-x64", "MIR-x64")


def checks(out, main, run=False):
    compiler = main["compiler"]
    native = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    for field in ("compiler", "compilerSha256", "compilerExecutable", "nativeRuntime"):
        if native[field] != main[field]:
            raise ValueError(f"Code address compiler mismatch in {field}")
    exe = native["compilerExecutable"]
    if six.digest(compiler) != main["compilerSha256"] or six.digest(exe["path"]) != exe["sha256"]:
        raise ValueError("Code address compiler changed")
    cases = {(Path(c["source"]).stem, c["engine"]): c for c in native["cases"]}
    if len(cases) != len(native["cases"]) or len(cases) != len(PROGRAMS) * len(NATIVE):
        raise ValueError("Incomplete or duplicate Win64 executions")

    def rejected(source, name, engine, *messages):
        folder = out / name / engine
        args = [compiler, *COMMANDS[engine], str(source), "--out-root", str(folder)]
        path = folder / "stage.json"
        if run:
            folder.mkdir(parents=True)
            stage = six.run(args, folder, 30)
            stage["sourceSha256"] = six.digest(source)
            path.write_text(json.dumps(stage, indent=2), encoding="utf8")
        stage = json.loads(path.read_text(encoding="utf8"))
        return (stage["args"] == args and stage["sourceSha256"] == six.digest(source)
                and not stage["timedOut"] and stage["exitCode"] > 0
                and all(msg in stage["stdout"] + stage["stderr"] for msg in messages))

    for builtin, stem in PROGRAMS.items():
        source = SUITE / (stem + ".uxb")
        expected = (SUITE / "expected" / (stem + ".txt")).read_text(encoding="utf-8-sig")
        invalid = out / (stem + "_bad.uxb")
        content = f"DIM p AS PTR\np = {builtin}(1)\n"
        if run:
            invalid.write_text(content, encoding="utf8")
        if invalid.read_text(encoding="utf8") != content:
            raise ValueError(f"Invalid diagnostic fixture for {builtin}")
        for engine in COMMANDS:
            if engine in NATIVE:
                c = cases[stem, engine]
                ok = (c["passed"] and c["source"] == str(source) and c["sourceSha256"] == six.digest(source)
                      and c["actual"] == c["expected"] == expected)
            elif engine in ("JS", "WASM"):
                ok = rejected(source, stem, engine, f"NATIVE_ONLY_UNSUPPORTED_ON_{engine}",
                              f'"surface":"{builtin}"')
            else:
                ok = rejected(source, stem, engine, builtin, "requires native x64")
            yield dict(name=f"{stem}/{engine}", passed=ok)
            bad = rejected(invalid, stem + "_bad", engine, f"{builtin} expects an identifier argument")
            yield dict(name=f"{stem}_bad/{engine}", passed=bad)


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    out.mkdir(parents=True)
    result = six.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", SUITE,
                      "--out", out / "six_engines", "--exact-lines", "--engines", *NATIVE,
                      "--only", *PROGRAMS.values()], SUITE, 180)
    if result["timedOut"] or result["exitCode"]:
        raise RuntimeError(result)
    main = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    items = list(checks(out, main, run=True))
    failed = [item["name"] for item in items if not item["passed"]]
    if failed:
        raise ValueError(failed)
    print(f"PASS CODEPTR and LPTR {len(items)} checks")
