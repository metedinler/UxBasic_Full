"""Run DATA stream examples and require distinct compile and runtime diagnostics."""
import argparse
import json
from pathlib import Path
import sys

SUITE = Path(__file__).resolve().parent
sys.path.insert(0, str(SUITE.parent / "support"))
import run_six_engine_parity as six


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("compiler", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--elf64", action="store_true")
    args = parser.parse_args()
    compiler = args.compiler.resolve()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    routes = {"AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
              "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
              "JS": ["jsw"], "WASM": ["wat"]}
    if args.elf64:
        routes["ELF64"] = ["elf64"]
    programs = ["data_read_restore", "rewind", "chunk", "negative_unknown_restore",
                "negative_runtime_exhausted"]
    run = six.run([sys.executable, SUITE.parent / "support/run_six_engine_parity.py",
                   "--compiler", compiler, "--suite", SUITE, "--out", out / "execution",
                   "--runtime-errors", SUITE / "runtime_errors.json", "--exact-lines",
                   "--only", *programs, "--engines", *routes], out, 600)
    print(run["stdout"], run["stderr"])
    if run["timedOut"] or run["exitCode"] != 0:
        return 1
    cases = json.loads((out / "execution/results.json").read_text())["cases"]
    expected = {(name, engine) for name in programs for engine in routes}
    if {(Path(c["source"]).stem, c["engine"]) for c in cases if c["passed"]} != expected:
        return 1
    diagnostics = {
        "negative_data_in_function": "DATA must be declared at module level",
        "negative_data_exhausted": "DATA stream exhausted at compile time",
        "negative_data_exhausted_multi_target": "DATA stream exhausted at compile time",
        "negative_data_exhausted_multi_target_unlabelled": "DATA stream exhausted at compile time",
    }
    results = []
    for name, message in diagnostics.items():
        for engine, route in routes.items():
            work = out / name / engine
            work.mkdir(parents=True)
            command = [compiler, *route, SUITE / (name + ".uxb")]
            log = work / "compiler.log"
            if engine == "ELF64":
                command = ["env", f"UXB_ELF64_LOG={log}", *command, "-o", work / "program"]
            else:
                command.extend(["--out-root", work])
            stage = six.run(command, work, 30)
            if log.exists():
                stage["stderr"] += log.read_text()
            passed = (stage["exitCode"] > 0 and not stage["timedOut"]
                      and message in stage["stdout"] + stage["stderr"])
            results.append(dict(case=name, engine=engine, passed=passed, stage=stage))
    (out / "diagnostics.json").write_text(json.dumps(results, indent=2))
    failed = sum(not r["passed"] for r in results)
    print(f"DATA checks {len(cases) + len(results)}, failures {failed}")
    return int(failed != 0)


if __name__ == "__main__":
    raise SystemExit(main())
