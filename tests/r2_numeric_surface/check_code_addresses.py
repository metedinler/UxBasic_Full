"""R2 address profile. Only machine code has an actual procedure or label address."""
import json
import re
from pathlib import Path
import sys

from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "sadd_model"
PROGRAMS = {"CODEPTR": "codeptr_routines", "LPTR": "lptr_label", "INLINE": "inline_x64"}
INLINE_SUITE = SUITE.parent / "x86_emeklilik"
NATIVE = ("AST-x64", "MIR-x64")


def checks(out, main, run=False):
    compiler = main["compiler"]
    runs = [json.loads((out / folder / "results.json").read_text(encoding="utf8"))
            for folder in ("six_engines", "inline")]
    for field in ("compiler", "compilerSha256", "compilerExecutable", "nativeRuntime"):
        if any(r[field] != main[field] for r in runs):
            raise ValueError(f"Code address compiler mismatch in {field}")
    exe = main["compilerExecutable"]
    if six.digest(compiler) != main["compilerSha256"] or six.digest(exe["path"]) != exe["sha256"]:
        raise ValueError("Code address compiler changed")
    executions = [c for r in runs for c in r["cases"]]
    cases = {(Path(c["source"]).stem, c["engine"]): c for c in executions}
    if len(cases) != len(executions) or len(cases) != len(PROGRAMS) * len(NATIVE):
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
        suite = INLINE_SUITE if builtin == "INLINE" else SUITE
        source = suite / (stem + ".uxb")
        expected = (suite / "expected" / (stem + ".txt")).read_text(encoding="utf-8-sig")
        invalid = out / (stem + "_bad.uxb")
        content = f"DIM p AS PTR\np = {builtin}(1)\n"
        diagnostic = f"{builtin} expects an identifier argument"
        surface = builtin
        if builtin == "INLINE":
            content = source.read_text(encoding="utf-8-sig").split("END INLINE")[0]
            diagnostic = "INLINE requires END INLINE"
            surface = "INLINE_STMT"
        if run:
            invalid.write_text(content, encoding="utf8")
        if invalid.read_text(encoding="utf8") != content:
            raise ValueError(f"Invalid diagnostic fixture for {builtin}")
        for engine in COMMANDS:
            if engine in NATIVE:
                c = cases[stem, engine]
                ok = (c["passed"] and c["source"] == str(source) and c["sourceSha256"] == six.digest(source)
                      and c["actual"] == c["expected"] == expected)
                if builtin == "INLINE":
                    asm = (out / "inline" / stem / engine / "program.asm").read_text(encoding="utf-8-sig")
                    ok = ok and bool(re.search(r"(?im)^\s*call\s+(__UXB_INLINE_\d+)\s*$[\s\S]*?^\1:[\s\S]*?mov\s+rax\s*,\s*1\b", asm))
            elif engine in ("JS", "WASM"):
                ok = rejected(source, stem, engine, f"NATIVE_ONLY_UNSUPPORTED_ON_{engine}",
                              f'"surface":"{surface}"')
            else:
                ok = rejected(source, stem, engine, builtin, "requires native x64")
            yield dict(name=f"{stem}/{engine}", passed=ok)
            bad = rejected(invalid, stem + "_bad", engine, diagnostic)
            yield dict(name=f"{stem}_bad/{engine}", passed=bad)


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    out.mkdir(parents=True)
    for suite, folder, stems in [(SUITE, "six_engines", ("codeptr_routines", "lptr_label")),
                                 (INLINE_SUITE, "inline", ("inline_x64",))]:
        result = six.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", suite,
                          "--out", out / folder, "--exact-lines", "--engines", *NATIVE,
                          "--only", *stems], suite, 180)
        if result["timedOut"] or result["exitCode"]:
            raise RuntimeError(result)
    main = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    items = list(checks(out, main, run=True))
    failed = [item["name"] for item in items if not item["passed"]]
    if failed:
        raise ValueError(failed)
    print(f"PASS CODEPTR, LPTR and INLINE {len(items)} checks")
