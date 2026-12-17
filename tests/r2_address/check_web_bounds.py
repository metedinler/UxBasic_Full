"""Require real runtime bounds checks and keep raw native memory unavailable on Web."""
import json
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "r2_numeric_surface"))
from run_tests import six


def check(compiler, out):
    node = shutil.which("node")
    wat = six.ROOT / "tools/wabt/bin/wat2wasm.exe"
    if not wat.is_file():
        wat = Path(shutil.which("wat2wasm") or "wat2wasm").resolve()
    if not node or not wat.is_file():
        raise RuntimeError("node and wat2wasm are required")
    out.mkdir(parents=True)
    results = []
    scenarios = (
        ("before", "@x - 4"), ("past", "@x + 4"), ("unaligned", "@x + 1"),
        ("raw", "PTR(1234)"), ("text_before", "SADD(t) - 1"), ("text_past", "SADD(t) + 4"),
    )
    for key, expr in scenarios:
        text = key.startswith("text_")
        decl = 'DIM t AS STRING = "abc"' if text else "DIM x AS I32 = 20"
        read = "PRINT PEEKB(p)" if text else "PRINT PEEKD(p)"
        for op, statement in (("read", read), ("write", "POKED p, 42")):
            source = out / f"{key}_{op}.uxb"
            source.write_text(f"{decl}\nDIM p AS PTR\np = {expr}\n{statement}\n",
                              encoding="utf-8")
            for engine in ("JS", "WASM"):
                folder = out / source.stem / engine
                folder.mkdir(parents=True)
                if engine == "JS":
                    entry = folder / "program.js"
                    args = ["jsw", source, "--out-root", folder, "--js-out", entry]
                else:
                    entry = folder / "run_wasm.js"
                    args = ["wat", source, "--out-root", folder, "--emit-wasm",
                            "--wat-out", folder / "program.wat", "--wasm-out",
                            folder / "program.wasm", f"--wat2wasm={wat}"]
                build = six.run([compiler, *args], folder, 60)
                stages = [build]
                if key == "raw" or (text and op == "write"):
                    error = "NATIVE_ONLY_UNSUPPORTED_ON_" + engine
                    ok = build["exitCode"] > 0 and not build["timedOut"]
                else:
                    error = "UXB_ADDRESS_RANGE"
                    ok = build["exitCode"] == 0 and not build["timedOut"] and entry.is_file()
                    if ok:
                        run = six.run([node, entry], folder, 30)
                        stages.append(run)
                        ok = run["exitCode"] > 0 and not run["timedOut"]
                ok = ok and error in stages[-1]["stdout"] + stages[-1]["stderr"]
                results.append(dict(test=source.stem, engine=engine, passed=ok, stages=stages))
                print("PASS" if ok else "FAIL", source.stem, engine)
    (out / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    return int(not all(case["passed"] for case in results))


if __name__ == "__main__":
    sys.exit(check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()))
