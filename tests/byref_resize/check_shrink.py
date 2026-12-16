"""Verify that writing back to a removed element fails after a successful call."""
import argparse
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def run(args, cwd, *, build=False):
    result = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=30)
    output = result.stdout.decode("utf-8", "replace")
    if build:
        if result.returncode:
            raise RuntimeError(output)
    elif (result.returncode <= 0 or "array index out of bounds" not in output.lower()
          or "UNREACHABLE" in output):
        raise RuntimeError(f"Expected a bounds error, got {result.returncode} {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("compiler", type=Path)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parent / "negative" / "shrink.uxb")
    args = parser.parse_args()
    compiler = args.compiler.resolve()
    source = args.source.resolve()
    with TemporaryDirectory() as root:
        for engine in ("AST", "MIR", "JS", "WASM"):
            folder = Path(root) / engine
            folder.mkdir()
            common = [source, "--out-root", folder]
            if engine in ("AST", "MIR"):
                run([compiler, "run", *common, "--interpreter-backend", engine], folder)
            elif engine == "JS":
                script = folder / "shrink.js"
                run([compiler, "jsw", *common, "--js-out", script], folder, build=True)
                run(["node", script], folder)
            else:
                wabt = shutil.which("wat2wasm")
                if not wabt:
                    raise RuntimeError("wat2wasm required on PATH")
                run([compiler, "wat", *common, "--emit-wasm", "--wat-out", folder / "test.wat",
                     "--wasm-out", folder / "test.wasm", f"--wat2wasm={wabt}"], folder, build=True)
                run(["node", folder / "run_wasm.js"], folder)
            print(f"PASS {engine} rejected removed index")


if __name__ == "__main__":
    main()
