"""R2 S-061. Keep unsigned execution evidence separate from native policy diagnostics."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests/support"))
import run_six_engine_parity as six

NATIVE = ("AST", "MIR", "MIR-x64", "AST-x64")
WEB = {"JS": "js", "WASM": "wat"}


def main():
    if len(sys.argv) != 3:
        print("usage: run_tests.py COMPILER OUT", file=sys.stderr)
        return 2
    compiler = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=False)
    root = Path(__file__).resolve().parent

    def execute(name, suite, stems, engines):
        dest = out / name
        stage = six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py",
                         "--compiler", compiler, "--suite", suite, "--out", dest,
                         "--exact-lines", "--engines", *engines, "--only", *stems], ROOT, 240)
        if stage["timedOut"] or not (dest / "results.json").is_file():
            raise RuntimeError(stage)
        report = json.loads((dest / "results.json").read_text(encoding="utf-8"))
        cases = report["cases"]
        actual = [(Path(c["source"]).stem, c["engine"]) for c in cases]
        expected = [(stem, engine) for stem in stems for engine in engines]
        if sorted(actual) != sorted(expected):
            raise ValueError(f"Missing or duplicate results in {name}")
        return report, stage["exitCode"] == 0 and all(c["passed"] for c in cases)

    native, native_ok = execute("native", root, ["peekq_unsigned"], (*NATIVE, *WEB))
    virtual, virtual_ok = execute("virtual", root / "virtual",
                                  ["max_b", "max_w", "max_d", "max_q"], (*NATIVE, *WEB))
    diagnostics = []
    for target, command in [*WEB.items(), ("semantic", "sem")]:
        source = "negative_invalid.uxb" if command == "sem" else "negative_raw.uxb"
        extra = ["--emit-wasm"] if target == "WASM" else []
        stage = six.run([compiler, command, root / source, "--out-root", out / target, *extra], ROOT, 30)
        output = stage["stdout"] + stage["stderr"]
        ok = stage["exitCode"] > 0 and not stage["timedOut"]
        if command == "sem":
            ok = ok and "PEEKQ expects 1 to 2 argument" in output
        else:
            errors = [json.loads(line[7:]) for line in output.splitlines() if line.startswith("ERROR: {")]
            ok = ok and len(errors) == 1 and errors[0].get("ok") is False and (
                errors[0].get("code"), errors[0].get("target"), errors[0].get("surface")
            ) == ("NATIVE_ONLY_UNSUPPORTED_ON_" + target, target, "NATIVE")
        diagnostics.append({"target": target, "passed": ok, "stage": stage})
    rejected = sum(d["passed"] for d in diagnostics)
    print(f"Virtual execution {virtual['passed']}/24, address execution {native['passed']}/6, "
          f"expected rejections {rejected}/3")
    (out / "results.json").write_text(json.dumps({
        "virtual": virtual, "native": native, "diagnostics": diagnostics,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(not (native_ok and virtual_ok and rejected == 3))


if __name__ == "__main__":
    raise SystemExit(main())
