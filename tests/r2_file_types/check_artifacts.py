"""Execute response-file jobs and inspect the exported PRINT operand in each IR."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests/support"))
import run_six_engine_parity as six

ROUTES = {"AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
          "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
          "JS": ["jsw"], "WASM": ["wat"]}
WEB = {"program.js": "JS", "program.wat": "WASM", "program.wasm": "WASM"}
VALUES = {"bas": "42", "uxb": "73"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def inspect(folder, value):
    tokens = read(folder / "tokens.json")
    if [(t["kind"], t["canonicalLexeme"]) for t in tokens if t["kind"] not in ("EOL", "EOF")] != [
            ("KEYWORD", "PRINT"), ("NUMBER", value)]:
        raise ValueError(f"Unexpected token stream in {folder}")
    ast = read(folder / "sample.ast.json")
    stmt, = ast["root"]["children"]
    item, = stmt["children"]
    if (ast["schema"], ast["root"]["kind"], stmt["kind"], item["kind"], item["left"]["kind"],
            item["left"]["value"]) != ("uxb.ast.v1", "PROGRAM", "PRINT_STMT", "PRINT_ITEM", "NUMBER", value):
        raise ValueError(f"Unexpected AST in {folder}")
    mir = read(folder / "sample.mir.json")
    main, = [f for f in mir["functions"] if f["name"] == "MAIN"]
    ops = [op for block in main["blocks"] for op in block["instructions"]]
    load, = [op for op in ops if op["opcode"] == "LOAD_CONST"]
    output, = [op for op in ops if op["opcode"] == "CALL" and op["operands"][0] == "PRINT"]
    if (mir["ir_version"] != "uxb-mir-module-1" or load["operands"] != [value] or not load["result"]
            or output["operands"][1:] != [load["result"]] or ops.index(load) >= ops.index(output)):
        raise ValueError(f"Unexpected MIR in {folder}")
    if (folder / "pre.txt").read_text(encoding="utf-8-sig").strip() != "PRINT " + value:
        raise ValueError(f"Incorrect preprocessed source in {folder}")


def main(compiler, out):
    suite = out / "sources"
    (suite / "expected").mkdir(parents=True)
    for ext, value in VALUES.items():
        (suite / f"sample_{ext}.{ext}").write_text(f"PRINT {value}\n", encoding="utf-8")
        (suite / f"expected/sample_{ext}.txt").write_text(value + "\n", encoding="utf-8")
    parity = out / "six_engines"
    result = six.run([sys.executable, Path(six.__file__), "--compiler", compiler, "--suite", suite,
                      "--out", parity, "--exact-lines", "--response-artifacts"], ROOT, 300)
    if result["exitCode"] or result["timedOut"]:
        raise RuntimeError(result["stdout"] + result["stderr"])
    report = read(parity / "results.json")
    expected = {(f"sample_{ext}", engine) for engine in ROUTES for ext in VALUES}
    cases = report["cases"]
    if len(cases) != len(expected) or {(Path(c["source"]).stem, c["engine"]) for c in cases} != expected:
        raise ValueError("Incomplete response file matrix")
    hashes = {}
    for case in cases:
        source = Path(case["source"])
        folder = parity / source.stem / case["engine"]
        if not case["passed"] or "@compile.uxcli" not in case["stages"][0]["args"]:
            raise ValueError(f"Missing execution through compile.uxcli in {folder}")
        inspect(folder, VALUES[source.suffix[1:]])
        for name in (source.name, "compile.uxcli", "tokens.json", "pre.txt", "sample.ast.json", "sample.mir.json"):
            path = folder / name
            hashes[path.relative_to(out).as_posix()] = six.digest(path)
        for name, producer in WEB.items():
            if producer != case["engine"]:
                continue
            path = folder / name
            raw = path.read_bytes()
            if (not raw or (name.endswith(".wat") and not raw.lstrip().startswith(b"(module"))
                    or (name.endswith(".wasm") and not raw.startswith(b"\0asm\x01\0\0\0"))):
                raise ValueError(f"Bad emitted web artifact {path}")
            hashes[path.relative_to(out).as_posix()] = six.digest(path)
    (out / "hashes.json").write_text(json.dumps(hashes, indent=2), encoding="utf-8")

    def reject(engine):
        rows = []
        for name in ("bad.bas", "bad.uxb", "missing.uxcli", "pre.txt", "tokens.json",
                     "sample.ast.json", "sample.mir.json", *WEB):
            folder = out / "rejected" / engine / name.replace(".", "_")
            folder.mkdir(parents=True)
            if name.startswith("bad."):
                (folder / name).write_text("PRINT 7 +\n", encoding="utf-8")
                error = "expression expected near EOL"
            elif name == "missing.uxcli":
                name = "@" + name
                error = "CLI_RESPONSE_FILE_NOT_FOUND"
            else:
                (folder / name).write_bytes((parity / "sample_bas" / WEB.get(name, engine) / name).read_bytes())
                error = "Unsupported source file extension"
            stage = six.run([compiler, *ROUTES[engine], name, "--out-root", folder], folder, 30)
            passed = (stage["exitCode"] > 0 and not stage["timedOut"]
                      and error in stage["stdout"] + stage["stderr"])
            rows.append({"engine": engine, "name": name.lstrip("@"), "passed": passed,
                         "expected": error, "stage": stage})
        return rows

    with ThreadPoolExecutor(max_workers=int(os.getenv("UXB_TEST_JOBS", "1"))) as pool:
        negatives = [item for group in pool.map(reject, ROUTES) for item in group]
    (out / "diagnostics.json").write_text(json.dumps(negatives, indent=2), encoding="utf-8")
    failed = [r for r in negatives if not r["passed"]]
    print(f"Artifact executions {len(cases)}, rejections {len(negatives)-len(failed)}/{len(negatives)}")
    for row in failed:
        print(row["engine"], row["name"], row["stage"]["stdout"][:140])
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()))
