"""Exercise uxnn with owned layers and tensor buffers."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
expected = "1 uxnn-c-fallback 2 1 3 1 1 1 1 2 1 1 2 1 1 2 0 2 0 1 0.25 1.5".split()
cases = {
    "tensor": "1 fallback-c 3 5 25 1 1 2 2 2 4 8 8 9 2 0 25 1 1 7 1 24 14 0 13 4 14 24 24 7 4 4 7".split(),
    "nn": expected,
    "nn2": ["2", "uxnn2 pure-c training core", *"0 1 1 1 2 1 1 0.25 1 0.625 0.625 0".split()],
    "nn3": ["3", "0", "invalid dataset dimensions",
            *"1 1 1 1 2 1 1 1 1 1 -1 1 1 1 1 1 1 1 0.25 1 1 0 0.5 0.5 0.5".split()],
}


def run(name, expected, engine):
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / "libsx").symlink_to(here.parents[1] / "libsx", target_is_directory=True)
        src = work / f"{name}.uxb"
        shutil.copyfile(here / src.name, src)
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
        print("PASS", engine, name)


for name, expected in cases.items():
    for engine in ("AST", "MIR"):
        run(name, expected, engine)
