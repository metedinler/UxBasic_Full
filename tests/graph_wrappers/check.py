"""Check all uxgraph wrappers with an isolated edge list per engine."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
expected = "1 2 1 1 4 2 1 0 2 1 1 0 2 0 2 -1 0 4 2 -1 1 4 1 3 1 300".split()
for engine in ("AST", "MIR"):
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / "libsx").symlink_to(here.parents[1] / "libsx", target_is_directory=True)
        src = work / "paths.uxb"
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
        edges = (work / "edges.csv").read_text().splitlines()
        if edges != ["from,to"] + [f"{i},{i+1}" for i in range(300)]:
            raise ValueError(f"{engine} CSV mismatch")
        print("PASS", engine, "uxgraph 300 edges")
