"""Exercise REF views on fixed-size integer arrays and check rejected declarations."""
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "support/run_six_engine_parity.py"
spec = importlib.util.spec_from_file_location("six", RUNNER)
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)
COMMANDS = {
    "AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
    "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
    "JS": ["js"], "WASM": ["wat"],
}
REJECTIONS = {
    "type": "type expected near EOL",
    "scalar": "REF expects an array identifier",
    "missing": "REF expects an array operand",
    "mismatch": "assignment requires explicit cast REF TO I32 to REF TO I16",
}


def main(compiler, out):
    out.mkdir(parents=True)
    program_names = {"copy", "refs", "narrow", "local", "bounds"}
    execution = out / "execution"
    result = six.run([sys.executable, RUNNER, "--compiler", compiler, "--suite", HERE,
                      "--out", execution, "--runtime-errors", HERE / "runtime_errors.json",
                      "--exact-lines", "--engines", *COMMANDS], HERE, 300)
    print(result["stdout"], result["stderr"])
    report = json.loads((execution / "results.json").read_text(encoding="utf-8"))
    seen = {(Path(c["source"]).stem, c["engine"]) for c in report["cases"] if c["passed"]}
    required = {(name, engine) for name in program_names for engine in COMMANDS}
    success = (result["exitCode"] == 0 and not result["timedOut"] and seen == required
               and len(report["cases"]) == len(required))
    checks = []
    for name, message in REJECTIONS.items():
        for engine, command in COMMANDS.items():
            folder = out / name / engine
            folder.mkdir(parents=True)
            source = HERE / "negative" / (name + ".uxb")
            stage = six.run([compiler, *command, source, "--out-root", folder], folder, 30)
            passed = (stage["exitCode"] == 1 and not stage["timedOut"]
                      and message in stage["stdout"] + stage["stderr"])
            checks.append(dict(name=name, engine=engine, expected=message, passed=passed, stage=stage))
            if not passed:
                print("FAIL", name, engine, stage)
    (out / "diagnostics.json").write_text(json.dumps(checks, indent=2), encoding="utf-8")
    print("REF diagnostics", sum(c["passed"] for c in checks), "/", len(checks))
    return int(not success or not all(c["passed"] for c in checks))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: run_tests.py COMPILER OUT")
    sys.exit(main(*(Path(a).resolve() for a in sys.argv[1:])))
