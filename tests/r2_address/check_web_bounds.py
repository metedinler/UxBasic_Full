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
    probes = []
    for key, expr in scenarios:
        text = key.startswith("text_")
        decl = 'DIM t AS STRING = "abc"' if text else "DIM x AS I32 = 20"
        read = "PRINT PEEKB(p)" if text else "PRINT PEEKD(p)"
        for op, statement in (("read", read), ("write", "POKED p, 42")):
            reject_build = key == "raw" or (text and op == "write")
            probes.append((f"{key}_{op}", f"{decl}\nDIM p AS PTR\np = {expr}\n{statement}", reject_build))
    for kind, suffix, width in (("I8", "B", 1), ("I16", "W", 2), ("I64", "Q", 8)):
        for offset in sorted({1, width}):
            decl = f"DIM x AS {kind}\nDIM p AS PTR\np = @x + {offset}\n"
            probes.append((f"{kind}_{offset}_read", decl + f"PRINT PEEK{suffix}(p)", False))
            probes.append((f"{kind}_{offset}_write", decl + f"POKE{suffix} p, 1", False))
    arrays = "DIM a(1 TO 3) AS I32\nDIM b(1 TO 3) AS I32\n"
    for name, statement in (
        ("overread", "MEMCOPYD @b(1), @a(2), 3"),
        ("overwrite", "MEMCOPYD @b(2), @a(1), 3"),
        ("fill_past", "MEMFILLD @a(3), 10, 2"),
        ("fill_unaligned", "MEMFILLD @a(1) + 1, 10, 1"),
        ("negative_count", "MEMCOPYD @b(1), @a(1), -1"),
    ):
        probes.append((name, arrays + statement, False))
    for name, program, reject_build in probes:
        source = out / f"{name}.uxb"
        source.write_text(program + "\n", encoding="utf-8")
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
            if reject_build:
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
