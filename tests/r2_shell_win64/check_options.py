"""Windows host provider checks and frontend rejections on all six routes."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "support"))
import run_six_engine_parity as six

ROUTES = {"AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
          "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
          "JS": ["jsw"], "WASM": ["wat"]}
INVALID = {
    "TIMEOUT": ('"no"', "must be an integer"),
    **{opt: ("1", "must be STRING") for opt in ["RUNPATH", "OUTPATH", "ERRPATH"]},
    "OUTVAR": ("n", "target must be STRING"),
    "ERRVAR": ("n", "target must be STRING"),
    "CODEVAR": ("s", "target must be integer"),
}


def check(compiler, dest):
    dest.mkdir(parents=True)
    host = dest / "windows"
    subprocess.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", HERE,
                    "--out", host, "--exact-lines", "--engines", *list(ROUTES)[:4]], check=True)
    for engine in list(ROUTES)[:4]:
        folder = host / "options" / engine
        if (folder / "out.txt").read_bytes() != b"UXB_OK\r\n" or (folder / "err.txt").read_bytes():
            raise ValueError(f"Wrong redirected bytes on {engine}")

    raw = six.run([compiler, "mir", HERE / "options.uxb", "--mir-json-out", "options.mir.json"], dest, 30)
    if raw["exitCode"] or raw["timedOut"]:
        raise ValueError(raw)
    report = json.loads((dest / "options.mir.json").read_text(encoding="utf-8-sig"))
    calls = [i["operands"] for f in report["functions"] for block in f["blocks"]
             for i in block["instructions"] if i["opcode"] == "CALL" and i["operands"][0].startswith("SHELL")]
    if [c[0] for c in calls] != [*("SHELL_" + k for k in INVALID), "SHELL"] or any(
            len(c) != 2 or not c[1] for c in calls):
        raise ValueError(calls)
    print("PASS MIR option arity")
    results = []
    for key, (arg, message) in INVALID.items():
        source = dest / f"bad_{key}.uxb"
        source.write_text(f'DIM n AS I32\nDIM s AS STRING\nSHELL "cmd /d /c echo OK" {key} {arg}\n')
        for engine, route in ROUTES.items():
            folder = dest / key / engine
            folder.mkdir(parents=True)
            stage = six.run([compiler, *route, source], folder, 30)
            expected = f"SHELL {key} {message}"
            ok = (not stage["timedOut"] and stage["exitCode"] > 0 and
                  expected in stage["stdout"] + stage["stderr"])
            results.append(dict(option=key, engine=engine, passed=ok, stage=stage))
            if not ok:
                print("FAIL", key, engine, stage)
    (dest / "rejections.json").write_text(json.dumps(results, indent=2))
    if not all(row["passed"] for row in results):
        raise ValueError("Option diagnostics failed")
    print(f"PASS {len(results)} rejections")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
