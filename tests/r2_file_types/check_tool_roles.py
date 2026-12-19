"""R2-10 and C headers are tool roles. Report them separately from execution."""
import csv
import json
import os
import shutil
from pathlib import Path, PureWindowsPath
import sys

from check_asm_import import check, six, winpath


def verify(compiler, out, runtime):
    out.mkdir(parents=True)
    cc = os.getenv("CCWIN", "gcc" if os.name == "nt" else "x86_64-w64-mingw32-gcc")
    wine = [] if os.name == "nt" else [os.getenv("WINE", "wine")]
    stages = []
    digest = six.digest(compiler)
    check(compiler, out / "imports")

    def run(*args, error=None):
        stage = six.run(args, out, 30)
        stages.append(stage)
        (out / "stages.json").write_text(json.dumps(stages, indent=2))
        if stage["timedOut"] or (stage["exitCode"] != 0 if not error else
                stage["exitCode"] <= 0 or error not in stage["stdout"] + stage["stderr"]):
            raise RuntimeError(stage)
        return stage["stdout"].splitlines()

    def uxb(*args, **kwargs):
        return run(*(wine if compiler.suffix.lower() == ".exe" else []), compiler, *args, **kwargs)

    def execute(exe):
        if (out / exe).read_bytes()[:2] != b"MZ" or run(*wine, out / exe) != ["42"]:
            raise ValueError(exe)

    # Compile a real consumer of a .h file resolved by the imported C unit.
    (out / "value.h").write_text("#define ANSWER 42\n")
    (out / "value.c").write_text('#include "value.h"\nint answer(void){return ANSWER;}\n')
    (out / "header.uxb").write_text('IMPORT(C, "value.c")\nPRINT 42\n')
    uxb("ffi", "header.uxb", "--out-root", "plan")
    manifest, = (out / "plan").rglob("import_build_manifest.csv")
    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        row, = [r for r in csv.DictReader(stream) if r["kind"] == "IMPORT"]
    if row["language"] != "C" or PureWindowsPath(row["resolved_path"]) != winpath(out / "value.c"):
        raise ValueError(row)
    (out / "main.c").write_text('#include <stdio.h>\nextern int answer(void);\n'
                                'int main(void){printf("%d\\n", answer());return 0;}\n')
    run(cc, "main.c", "value.c", "-o", "header.exe")
    execute("header.exe")
    print("PASS .H consumer")
    (out / "program.uxb").write_text("PRINT 42\n")
    shutil.copyfile(runtime / "uxb_runtime.dll", out / "uxb_runtime.dll")
    for mode in ("AST", "MIR"):
        for ext in ("asm", "nasm"):
            name = f"{mode}.{ext}"
            uxb("asm", "program.uxb", "-x", mode.lower(), "-o", name)
            run(os.getenv("NASM", "nasm"), "-f", "win64", name, "-o", name + ".obj")
            run(cc, name + ".obj", runtime / "libuxb_runtime.dll.a", "-o", name + ".exe")
            execute(name + ".exe")
            print("PASS", name)
    for ext in ("asm", "nasm", "h"):
        for route in (["run", "-e", "ast"], ["run", "-e", "mir"], ["asm", "-x", "ast"],
                      ["asm", "-x", "mir"], ["jsw"], ["wat"]):
            uxb(*route, "value.h" if ext == "h" else "AST." + ext,
                error="Unsupported source file extension")
        print("PASS reject entry", ext, "6/6")
    if digest != six.digest(compiler):
        raise ValueError("compiler changed")
    (out / "tool_roles.json").write_text(json.dumps(dict(compilerSha256=digest,
        stagesSha256=six.digest(out / "stages.json"),
        importsSha256=six.digest(out / "imports/stages.json"), roles=[".ASM", ".NASM", ".H"]), indent=2))


if __name__ == "__main__":
    verify(*(Path(arg).resolve() for arg in sys.argv[1:]))
