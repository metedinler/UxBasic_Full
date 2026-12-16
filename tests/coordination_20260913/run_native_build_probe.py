"""Build and RUN both native routes in fresh, nested paths containing spaces."""
import hashlib
import json
from pathlib import Path
import subprocess
import argparse
from datetime import datetime

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser()
parser.add_argument("--cwd", type=Path, default=root)
parser.add_argument("--compiler", type=Path, default=root / "bin/uxb.exe")
args = parser.parse_args()
cwd = args.cwd.resolve()
compiler = args.compiler.resolve()
source = Path(__file__).with_name("native_build_probe.uxb")
out = root / "reports/coordination_20260913" / datetime.now().strftime("%Y%m%d_%H%M%S")
out.mkdir(parents=True, exist_ok=False)
results = []

def run(args, cwd, prefix):
    p = subprocess.run(list(map(str, args)), cwd=cwd, capture_output=True, timeout=180)
    (out / (prefix + ".stdout.txt")).write_bytes(p.stdout)
    (out / (prefix + ".stderr.txt")).write_bytes(p.stderr)
    return p

for mode in ("MIR", "AST"):
    target = out / (mode + " nested output") / "level two"
    exe = target / "probe.exe"
    args = [compiler, "bld", source, "--x64-mode", mode,
            "--out-root", target, "--build-x64-out", exe]
    p = run(args, cwd, mode + "_build")
    row = dict(mode=mode, cwd=str(cwd), command=list(map(str, args)),
               build_exit=p.returncode, exe=str(exe), status="FAIL")
    if p.returncode == 0 and exe.exists():
        execution = run([exe], out, mode + "_run")
        row.update(run_exit=execution.returncode,
                   exe_sha256=hashlib.sha256(exe.read_bytes()).hexdigest())
        if execution.returncode == 0 and execution.stdout.replace(b"\r\n", b"\n") == b"NATIVE_BUILD_PATH_PASS\n42\n":
            row["status"] = "PASS"
    results.append(row)
manifest = dict(compiler=str(compiler), compiler_sha256=hashlib.sha256(compiler.read_bytes()).hexdigest(),
                source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(), results=results,
                scope="Native nested/space path build and execution; not full S-028 acceptance")
(out / "acceptance.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(json.dumps(manifest, indent=2))
print("REPORT=" + str(out))
raise SystemExit(0 if all(r["status"] == "PASS" for r in results) else 1)
