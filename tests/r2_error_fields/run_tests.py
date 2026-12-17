"""S-805/806: check all 13 fields of the error caught across a SUB boundary."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "support" / "run_six_engine_parity.py"
ENGINES = ("AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM")


def main(compiler, out):
    out.mkdir(parents=True, exist_ok=False)
    failed = []
    for engine in ENGINES:
        suite = out / engine / "sources"
        (suite / "expected").mkdir(parents=True)
        for form in ("short", "typed"):
            name = form + ".uxb"
            # Keep the filename, exclude the runner-specific drive and absolute prefix.
            source = (HERE / name).read_text(encoding="utf-8")
            source = source.replace("PRINT e.File", f"PRINT RIGHT(e.File, {len(name)})")
            (suite / name).write_text(source, encoding="utf-8")
            engine_label = "x64" if engine == "MIR-x64" else engine
            expected = ["6102", "2", "5", "THROW", "THROW 6102", "PARSE_SYNTAX",
                        engine_label, "RAISEME", name, "6102", "6102", "INTEGER", "0"]
            (suite / "expected" / (form + ".txt")).write_text("\n".join(expected) + "\n", encoding="utf-8")
        results = out / engine / "execution"
        run = subprocess.run([sys.executable, RUNNER, "--suite", suite, "--out", results,
                              "--compiler", compiler, "--engines", engine, "--exact-lines"])
        if run.returncode:
            failed.append(engine)
            continue
        report = json.loads((results / "results.json").read_text(encoding="utf-8"))
        if report["passed"] != 2 or report["failed"]:
            failed.append(engine)
    if failed:
        sys.exit("Error field failures in " + ", ".join(failed))
    print("PASS 12 executions of 13 error fields")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: run_tests.py COMPILER OUT")
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
