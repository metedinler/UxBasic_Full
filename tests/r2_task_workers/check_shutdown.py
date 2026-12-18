"""Repeat Win64 binaries from check.py OUT, requiring successful process exit."""
import json
import os
from pathlib import Path
import subprocess
import sys

out = Path(sys.argv[1]).resolve()
launcher = [] if os.name == "nt" else [os.environ.get("WINE", "wine")]
checks = []
for stem in ("task_shadow", "task_two"):
    expected = (Path(__file__).parent / "expected" / (stem + ".txt")).read_text()
    for engine in ("AST-x64", "MIR-x64"):
        folder = out / stem / engine
        for i in range(25):
            try:
                proc = subprocess.run([*launcher, str(folder / "program.exe")], cwd=folder,
                                      stdin=subprocess.DEVNULL, text=True, capture_output=True, timeout=6)
                ok = proc.returncode == 0 and proc.stdout == expected and not proc.stderr
                detail = [proc.returncode, proc.stdout, proc.stderr]
            except subprocess.TimeoutExpired:
                ok, detail = False, ["timeout"]
            checks.append(dict(stem=stem, engine=engine, iteration=i, passed=ok, detail=detail))
(out / "shutdown.json").write_text(json.dumps(checks, indent=2))
passed = sum(row["passed"] for row in checks)
print(f"Win64 shutdown {passed}/{len(checks)}")
sys.exit(int(passed != len(checks)))
