"""Check numeric CSV and batch loader lifetimes in both interpreters."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
expected = "1 uxdataset.c/std-c 3 2 1 5 10 1 -1 0.5 2 1 split 1 2 5 20 BX BY 1 1 0 X Y 7 8".split()
for engine in ("AST", "MIR"):
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / "libsx").symlink_to(here.parents[1] / "libsx", target_is_directory=True)
        src = work / "data.uxb"
        shutil.copyfile(here / src.name, src)
        (work / "input.csv").write_bytes(b"a,b,y\r\n# comment\n1,,10\n2;4;20\n3\t6\t30\n")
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
        if (work / "output.csv").read_text() != "1,5,10\n2,4,20\n3,6,30\n":
            raise ValueError(f"{engine} CSV mismatch")
        print("PASS", engine, "uxdataset")
