"""Combine measured Full rows with the historical baseline, preserving provenance."""
import csv
import json
from pathlib import Path
import sys

from check_providers import HERE, PROVIDERS, COMMANDS, six

LIBRARIES = {"archive_count": "ARCHIVE", "http_limits": "HTTP", "sqlite_memory": "SQLITE",
             "math_version": "MATH", "curl_info": "CURL", "regex_match": "REGEX",
             "json_array": "JSON", "lua_parse": "LUA", "crypto_digest": "CRYPTO",
             "os_win": "OS", "audio_tone": "AUDIO", "graphics_color": "GRAPHICS", "image_size": "IMAGE",
             "prolog_query": "PROLOG", "onnx_tensor": "ONNX", "llama_context": "LLAMA"}
DOCS = HERE.parents[1] / "docs/analiz"


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def rows(path):
    with path.open(encoding="utf8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def write(delta, run, dest, *, live=False, canvas=None):
    module = load(delta / "six_engines/results.json")
    native = load(run / "native/results.json")
    for field, key in (("compilerExecutable", "sha256"), ("nativeRuntime", "dllSha256"),
                       ("nativeRuntime", "importLibrarySha256")):
        if native[field][key] != module[field][key]:
            raise ValueError(f"Different tools in {key}")
    runtime = Path(native["nativeRuntime"]["directory"])
    report = load(run / "diagnostics.json")
    for dll in {*PROVIDERS.values(), "uxffi.dll"}:
        if report["dlls"][dll] != six.digest(runtime / dll):
            raise ValueError(f"Changed provider {dll}")
    expected = {(name, engine) for name in PROVIDERS for engine in COMMANDS if engine not in ("JS", "WASM")}
    for case in native["cases"]:
        source, engine = Path(case["source"]), case["engine"]
        expected.remove((source.stem, engine))
        oracle = (HERE / "expected" / (source.stem + ".txt")).read_text(encoding="utf8")
        if (not case["passed"] or case["actual"] != oracle or case["expected"] != oracle
                or case["sourceSha256"] != six.digest(source)):
            raise ValueError(f"Invalid provider execution {source}/{engine}")
        if engine.endswith("x64"):
            dll = PROVIDERS[source.stem]
            if six.digest(run / "native" / source.stem / engine / dll) != report["dlls"][dll]:
                raise ValueError(f"Different runtime for {source.stem}/{engine}")
    if expected:
        raise ValueError(expected)
    diagnostics = {f"{name}_bad/{engine}" for name in PROVIDERS for engine in COMMANDS}
    diagnostics.update(f"{name}/{engine}" for name in PROVIDERS for engine in ("JS", "WASM"))
    for entry in report["checks"]:
        diagnostics.remove(entry["name"])
        stage = entry["stage"]
        if (not entry["passed"] or stage["exitCode"] <= 0 or stage["timedOut"]
                or entry["sourceSha256"] != six.digest(stage["args"][-3])):
            raise ValueError(entry["name"])
    if diagnostics:
        raise ValueError(diagnostics)

    # Never use historical results to fill holes in a fresh run.
    if live:
        from coverage import write_coverage
        from check_coverage import check
        check(delta)
        write_coverage(delta)
        baseline = rows(delta / "r2.tsv")
        current = {r["Öğe"]: r for r in baseline if r["Test"]}
        if len(baseline) != 490 or len({r["Öğe"] for r in baseline}) != 490:
            raise ValueError("Missing or duplicate R2 rows")
        if any(r[e] in ("FAIL", "INCOMPLETE") for r in baseline for e in COMMANDS):
            raise ValueError("Incomplete run")
        if module["failed"] or not all(c["passed"] for c in load(delta / "results.json")["checks"]):
            raise ValueError("Failed execution or diagnostic")
    else:
        from check_full_delta import SELECTED, verify
        verify(delta)
        baseline = rows(DOCS / "R2_20261217.tsv")
        current = {r["Öğe"]: r for r in rows(delta / "delta.tsv")}
        if len(baseline) != 490 or len(current) != len(SELECTED):
            raise ValueError("Unexpected coverage inputs")
    if current.keys() & set(LIBRARIES.values()) != {"MATH"}:
        raise ValueError("Unexpected provider overlap")
    if canvas is not None:
        from check_canvas import check as check_canvas
        if not live or {"BROWSER", "CANVAS"} & current.keys():
            raise ValueError("Canvas requires an independent live measurement")
        check_canvas(canvas.resolve(), module)
    programs = {name: stem for stem, name in LIBRARIES.items()}
    with dest.open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["R2", "Öğe", "Tür", "Test", *COMMANDS, "Kaynak", "Win64 DLL testi"])
        for base in baseline:
            name = base["Öğe"]
            row = current.get(name, base)
            values = [row[engine] for engine in COMMANDS]
            if live:
                evidence = "FULL_RUN" if name in current else "-"
            elif name in current:
                evidence = "KAPSAM-198" if name == "STRINGX" else "KAPSAM-195"
            else:
                evidence = "R2_20261217"
            stem = row["Test"]
            if name in programs and name not in current:
                evidence = "WIN64_PROVIDER_RUN" if live else "KAPSAM-197"
                stem = programs[name]
                values = ["DLL_REQUIRED" if e in ("JS", "WASM") else "DLL_PASS" for e in COMMANDS]
            if canvas is not None and name in ("BROWSER", "CANVAS"):
                evidence, stem = "CHROMIUM_RUN", "03_canvas_rect"
                values = ["BROWSER_PASS" if e in ("JS", "WASM") else "BROWSER_REQUIRED" for e in COMMANDS]
            if not live and (name in current or name in programs):
                if base["AST"] != "UNMAPPED" or row["R2"] != base["R2"]:
                    raise ValueError(f"Unexpected baseline for {name}")
            writer.writerow([row["R2"], name, row["Tür"], stem, *values, evidence, programs.get(name, "-")])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Only fresh evidence, no historical baseline")
    parser.add_argument("--canvas", type=Path, help="Live check_canvas.py output from this compiler")
    parser.add_argument("suite", type=Path)
    parser.add_argument("providers", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    write(args.suite.resolve(), args.providers.resolve(), args.output.resolve(), live=args.live, canvas=args.canvas)
