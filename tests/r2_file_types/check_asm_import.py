"""Resolve actual IMPORT plans, assemble Win64 objects and call the imported function."""
import csv
import json
import os
from pathlib import Path, PureWindowsPath
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "support"))
import run_six_engine_parity as six


def winpath(path):
    if os.name == "nt":
        return PureWindowsPath(path)
    return PureWindowsPath("Z:" + path.as_posix())


def check(compiler, out):
    out.mkdir(parents=True)
    stages = []

    def run(*args, error=None, cwd=out):
        if os.name != "nt" and args[0] == compiler and compiler.suffix.lower() == ".exe":
            args = [os.getenv("WINE", "wine"), compiler, *(
                str(winpath(arg)) if isinstance(arg, Path) and arg.is_absolute() else arg
                for arg in args[1:])]
        stage = six.run(list(args), cwd, 30)
        stages.append(stage)
        (out / "stages.json").write_text(json.dumps(stages, indent=2), encoding="utf-8")
        if stage["timedOut"] or (stage["exitCode"] != 0 if error is None else
                                 stage["exitCode"] <= 0 or error not in stage["stdout"] + stage["stderr"]):
            raise RuntimeError(stage)
        return stage["stdout"]

    probe = out / "probe.c"
    probe.write_text('#include <stdio.h>\nextern int plus(int,int);\n'
                     'int main(void) { printf("%d\\n", plus(51, -9)); return 0; }\n')
    for ext in ("asm", "nasm", "s"):
        folder = out / ("test " + ext)
        folder.mkdir()
        source = folder / "unit.uxb"
        asm = folder / ("plus." + ext)
        asm.write_text("global plus\nsection .text\nplus:\n mov eax, ecx\n add eax, edx\n ret\n")
        source.write_text(f'IMPORT(ASM, "{asm.name}")\nPRINT 42\n')
        for mode, arg in (("relative", source.relative_to(out)), ("absolute", source), ("bare", source.name)):
            target = folder / mode
            run(compiler, "ffi", arg, "--out-root", target, cwd=folder if mode == "bare" else out)
            manifest, = target.rglob("import_build_manifest.csv")
            with manifest.open(encoding="utf-8-sig", newline="") as stream:
                row, = [r for r in csv.DictReader(stream) if r["kind"] == "IMPORT"]
            if (row["language"] != "ASM" or PureWindowsPath(row["source_file"]) != winpath(source)
                    or PureWindowsPath(row["resolved_path"]) != winpath(asm)
                    or f'-f win64 "{row["resolved_path"]}"' not in row["compile_cmd"]):
                raise ValueError(row)
            obj = target / PureWindowsPath(row["object_path"]).name
            run(os.getenv("NASM", "nasm"), "-f", "win64", asm, "-o", obj)
            exe = target / "probe.exe"
            run(os.getenv("CCWIN", "gcc" if os.name == "nt" else "x86_64-w64-mingw32-gcc"), probe, obj, "-o", exe)
            command = [exe] if os.name == "nt" else [os.getenv("WINE", "wine"), exe]
            if run(*command).splitlines() != ["42"]:
                raise ValueError("Unexpected imported sum")
            print("PASS", mode, ext)

    for filename, diagnostic in (("absent.asm", "IMPORT file not found"),
                                 ("bad.txt", "invalid extension for language")):
        source = out / (filename + ".uxb")
        source.write_text(f'IMPORT(ASM, "{filename}")\n')
        target = out / ("reject_" + filename)
        run(compiler, "ffi", source.name, "--out-root", target, error=diagnostic)
        if list(target.rglob("import_build_manifest.csv")):
            raise ValueError("Unexpected manifest for invalid import")
        print("PASS reject", filename)


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
