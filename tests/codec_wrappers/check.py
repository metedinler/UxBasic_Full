"""Run unmodified uXBasic wrappers in separate working directories."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
expected = "1 2 42 2 2 4 0 regex 7 buffer zstd 1 1 0".split()
for engine in ("AST", "MIR"):
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / "libsx").symlink_to(here.parents[1] / "libsx", target_is_directory=True)
        src = work / "roundtrip.uxb"
        shutil.copyfile(here / src.name, src)
        payload = bytes(range(256)) * 128
        (work / "source.bin").write_bytes(payload)
        result = subprocess.run(
            [compiler, "run", src, "--interpreter-backend", engine, "--out-root", work / "out"],
            cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=30)
        warnings = [line for line in result.stdout.splitlines() if line.startswith("WARN:")]
        if warnings:
            print(engine, len(warnings), "warnings", warnings[0])
        output = [line for line in result.stdout.splitlines()
                  if not line.startswith(("INFO:", "WARN:"))]
        if result.returncode or output != expected:
            raise RuntimeError(result.stdout)
        if (work / "restored.bin").read_bytes() != payload:
            raise ValueError(f"{engine} file mismatch")
        print("PASS", engine, "uxregex + uxcompress", len(payload), "bytes")
