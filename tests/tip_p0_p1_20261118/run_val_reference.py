#!/usr/bin/env python3
"""Windows-ready direct VAL helper comparison. Execution belongs to the verifier.

No compiler product build, production rewrite, network, model or package install.
The supplied Mode1 C oracle and generator are preserved. JS/WASM checks execute
extracted generated-host helpers under Node, not a complete compiler/WASM module.
"""
from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import hashlib
import json
import locale
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import textwrap
import uuid


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SUPPLIED = ROOT / "tests/claude_val_ref_20261117"
EXPECTED_GENERATED_COUNT = 220041
GENERATED = {
    "js": ROOT / "src/codegen/js/runtime/js_runtime_embedded_generated.fbs",
    "wasm_host": ROOT / "src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs",
}
PRODUCTION = [
    ROOT / "src/common/uxb_val_text.fbs",
    ROOT / "src/common/float_text.fbs",
    ROOT / "native/uxb_runtime/uxb_runtime_mir.cpp",
    ROOT / "runtime/js/common/ux_runtime_core.js",
    ROOT / "tools/maintenance/uxb_wasm_value_runtime.py",
    *GENERATED.values(),
]
INPUT_SOURCES = [
    Path(__file__).resolve(), HERE / "val_fb_probe.bas",
    SUPPLIED / "uxb_val_ref.c", SUPPLIED / "js/gen_inputs.py",
    SUPPLIED / "js/jsparity.js",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identity(path: Path) -> dict:
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha(path)}


def snapshot(paths: list[Path]) -> list[dict]:
    return [identity(p) for p in paths]


def reserve(path: Path) -> None:
    free = shutil.disk_usage(path).free
    if free < 256 * 1024 * 1024:
        raise RuntimeError(f"Disk reserve below 256 MiB: {free} bytes")


def extract_val(path: Path) -> str:
    """Decode plain FB literals, preserving backslashes; fail on unknown syntax.

    These generated emitters use doubled quotes and Chr(10), not FB ! literals.
    Function closure is identified by its original indentation, matching the
    supplied extract_val.py approach without its /home/claude dependencies.
    """
    decoded = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if re.match(r"\s*s\s*&=", line, re.I):
            match = re.fullmatch(r'\s*s\s*&=\s*"((?:[^"]|"")*)"\s*&\s*Chr\(10\)\s*', line, re.I)
            if not match:
                raise ValueError(f"Unknown generated FB literal in {path}: {line[:100]}")
            decoded.append(match[1].replace('""', '"') + "\n")
    runtime = "".join(decoded)
    matches = list(re.finditer(r"^(?P<indent>[ \t]*)const uxbVal = \(value\) => \{\n", runtime, re.M))
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one uxbVal in {path}, got {len(matches)}")
    start = matches[0]
    closing = re.search(r"^" + re.escape(start["indent"]) + r"\};[ \t]*$", runtime[start.end():], re.M)
    if closing is None:
        raise ValueError(f"Missing uxbVal closure in {path}")
    end = start.end() + closing.end()
    return textwrap.dedent(runtime[start.start():end]) + "\n"


def output_lines(path: Path):
    with path.open("r", encoding="ascii") as stream:
        for line in stream:
            yield line.rstrip("\r\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="New, absent directory below uxb/build")
    parser.add_argument("--gcc", type=Path, default=Path("C:/msys64/ucrt64/bin/gcc.exe"))
    parser.add_argument("--fbc", type=Path, default=ROOT / "tools/FreeBASIC-1.10.1-win64/fbc64.exe")
    parser.add_argument("--node", default=shutil.which("node"))
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--native-runtime-dll", type=Path,
                        help="Optional isolated production DLL: compare the real VAL F64 export too")
    args = parser.parse_args()
    command_env = dict(os.environ)
    command_env["PATH"] = str(args.gcc.resolve().parent) + os.pathsep + command_env.get("PATH", "")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_id = stamp + "_" + uuid.uuid4().hex[:8]
    out = (args.out or ROOT / "build" / ("tip_p0_val_reference_" + run_id)).resolve()
    if not out.is_relative_to((ROOT / "build").resolve()) or out == (ROOT / "build").resolve():
        parser.error("--out must be a new directory below this repository's build/")
    if out.exists():
        parser.error("--out already exists; original evidence will not be overwritten")
    reserve(ROOT)
    out.mkdir(parents=True)
    generated = HERE / "generated" / run_id
    report = {
        "schema": "uxb.val.direct-reference.v1", "started_utc": stamp,
        "status": "RUNNING", "output": str(out), "generated_test_source": str(generated),
        "scope": "production FB helper and generated JS/WASM-host uxbVal helpers only",
        "not_proven": ["compiler CLI folding/dispatch", "WASM module execution/ABI",
                       "current native CPP parser execution", "six-engine parity",
                       "numeric conversion families", "S-030 closure"],
        "oracle": {"file": str(SUPPLIED / "uxb_val_ref.c"), "mode": 1,
                   "independence": "supplied Claude reference; shares algorithm ancestry with production",
                   "comparison": "FB: raw F64 bits + radix flag + I64 bits; JS: F64 bits, canonicalized NaN only"},
        "commands": [], "comparisons": [], "extractions": [], "artifacts": [],
    }
    tracked = PRODUCTION + INPUT_SOURCES
    if args.native_runtime_dll:
        tracked.append(args.native_runtime_dll.resolve())
    before = []

    def save() -> None:
        (out / "summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def command(name: str, argv: list[str], cwd: Path, stdin: Path | None = None) -> Path:
        reserve(ROOT)
        stdout, stderr = out / (name + ".stdout"), out / (name + ".stderr")
        entry = {"name": name, "argv": [str(a) for a in argv], "cwd": str(cwd),
                 "stdin": identity(stdin) if stdin else None,
                 "stdout": str(stdout), "stderr": str(stderr),
                 "exit_code": None, "timed_out": False}
        report["commands"].append(entry)
        save()
        in_stream = stdin.open("rb") if stdin else subprocess.DEVNULL
        try:
            with stdout.open("wb") as so, stderr.open("wb") as se:
                result = subprocess.run([str(a) for a in argv], cwd=cwd, stdin=in_stream,
                                        stdout=so, stderr=se, timeout=args.timeout, check=False,
                                        env=command_env)
            entry["exit_code"] = result.returncode
        except subprocess.TimeoutExpired:
            entry["timed_out"] = True
            raise
        finally:
            if stdin:
                in_stream.close()
            entry["stdout_identity"] = identity(stdout)
            entry["stderr_identity"] = identity(stderr)
            save()
        reserve(ROOT)
        if result.returncode:
            raise RuntimeError(f"{name} exited {result.returncode}; see {stderr}")
        return stdout

    def compare(label: str, expected: Path, actual: Path, field_count: int) -> None:
        from itertools import zip_longest
        total = differences = 0
        examples = []
        for index, (want, got) in enumerate(zip_longest(output_lines(expected), output_lines(actual)), 1):
            total += 1
            # FB full triples; JS output compared against just the first F64 field.
            if want is not None and field_count == 1:
                want = want.split(",")[0]
            if want is None or got is None or want.lower() != got.lower():
                differences += 1
                if len(examples) < 12:
                    examples.append({"index_1_based": index, "expected": want, "actual": got})
        report["comparisons"].append({"label": label, "records": total,
                                      "differences": differences, "examples": examples,
                                      "expected": identity(expected), "actual": identity(actual)})
        save()

    try:
        before = snapshot(tracked)
        report["inputs_before"] = before
        if not args.node:
            raise RuntimeError("Node executable not found; pass --node")
        node = Path(args.node).resolve()
        report["tools"] = snapshot([args.gcc.resolve(), args.fbc.resolve(), node, Path(sys.executable).resolve()])
        generated.mkdir(parents=True, exist_ok=False)
        dll = out / "uxb_val_reference.dll"
        command("compile_reference", [str(args.gcc.resolve()), "-std=c11", "-O2", "-shared",
                "-Wl,--export-all-symbols", str(SUPPLIED / "uxb_val_ref.c"), "-o", str(dll)], ROOT)
        exe = out / "val_fb_probe.exe"
        command("compile_fb_probe", [str(args.fbc.resolve()), "-lang", "fb", "-gen", "gas64",
                "-w", "all", "-exx", "-O", "2", "-o", str(out / "val_fb_probe.o"),
                "-x", str(exe), str(HERE / "val_fb_probe.bas")], ROOT)
        command("generate_supplied_corpus", [sys.executable, str(SUPPLIED / "js/gen_inputs.py")], out)
        corpus = out / "inputs.jsonl"
        count = sum(1 for _ in output_lines(corpus))
        if count != EXPECTED_GENERATED_COUNT:
            raise RuntimeError(f"Generator count changed: {count} != {EXPECTED_GENERATED_COUNT}")
        controls = out / "controls.jsonl"
        values = [""] + [prefix + chr(c) + suffix for c in [*range(32), 127]
                         for prefix, suffix in [("", "3"), ("2", "3"), ("", "")]]
        controls.write_text("".join(json.dumps(s) + "\n" for s in values), encoding="ascii")
        report["corpora"] = [{**identity(corpus), "records": count, "kind": "supplied-fixed-random"},
                              {**identity(controls), "records": len(values), "kind": "binary-control-wire"}]
        lib = ctypes.CDLL(str(dll))
        ref = lib.uxb_val_ref
        ref.restype = ctypes.c_double
        ref.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int64)]
        report["oracle"]["dll"] = identity(dll)
        report["oracle"]["ctypes"] = "c_double(c_char_p,c_int=1,int*,int64_t*)"
        report["oracle"]["python_locale"] = locale.setlocale(locale.LC_NUMERIC)
        for jsonl in (corpus, controls):
            wire = out / (jsonl.stem + ".bin")
            expected = out / (jsonl.stem + ".reference.csv")
            with wire.open("wb") as binary, expected.open("w", encoding="ascii", newline="\n") as expected_stream:
                with jsonl.open("r", encoding="ascii") as stream:
                    for line in stream:
                        value = json.loads(line)
                        raw = value.encode("utf-8")
                        if len(raw) > 1048576:
                            raise ValueError("Input exceeds the FB probe's 1 MiB record limit")
                        binary.write(struct.pack("<I", len(raw)))
                        binary.write(raw)
                        radix, bits = ctypes.c_int(), ctypes.c_int64()
                        number = ref(raw, 1, ctypes.byref(radix), ctypes.byref(bits))
                        f64 = struct.unpack("<Q", struct.pack("<d", number))[0]
                        expected_stream.write(f"{f64:016x},{radix.value},{bits.value & ((1 << 64) - 1):016x}\n")
            report["artifacts"].extend([identity(wire), identity(expected)])
            actual = command("fb_" + jsonl.stem, [str(exe), str(wire), "--binary"], ROOT)
            compare("fb_" + jsonl.stem, expected, actual, 3)
        for label, fbs in GENERATED.items():
            work = generated / label
            work.mkdir()
            val = work / "uxbval.js"
            val.write_text(extract_val(fbs), encoding="utf-8", newline="\n")
            report["extractions"].append({"label": label, "from": identity(fbs), "function": identity(val),
                                          "method": "decode FB doubled-quote literals; retain exact uxbVal body"})
            for jsonl in (corpus, controls):
                actual = command(label + "_" + jsonl.stem,
                                 [str(node), str(SUPPLIED / "js/jsparity.js")], work, jsonl)
                compare(label + "_" + jsonl.stem, out / (jsonl.stem + ".reference.csv"), actual, 1)
        if args.native_runtime_dll:
            native_path = args.native_runtime_dll.resolve()
            search = os.add_dll_directory(str(native_path.parent)) if os.name == "nt" else None
            try:
                native = ctypes.CDLL(str(native_path))
                parse_native = native.__uxb_rt_val_f64
                parse_native.argtypes = [ctypes.c_char_p]
                parse_native.restype = ctypes.c_double
                report["native_runtime"] = identity(native_path)
                for jsonl in (corpus, controls):
                    actual = out / ("native_" + jsonl.stem + ".csv")
                    with jsonl.open("r", encoding="ascii") as stream, actual.open("w", encoding="ascii", newline="\n") as target:
                        for line in stream:
                            number = parse_native(json.loads(line).encode("utf-8"))
                            bits = struct.unpack("<Q", struct.pack("<d", number))[0]
                            target.write(f"{bits:016x}\n")
                    compare("native_" + jsonl.stem, out / (jsonl.stem + ".reference.csv"), actual, 1)
            finally:
                if search is not None:
                    search.close()
        report["artifacts"].extend([identity(exe), identity(corpus), identity(controls)])
        report["status"] = "PASS_DIRECT_HELPERS_ONLY" if all(c["differences"] == 0 for c in report["comparisons"]) else "FAIL"
    except Exception as exc:
        report["status"] = "ERROR"
        report["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        if before:
            try:
                after = snapshot(tracked)
                report["inputs_after"] = after
                report["source_drift"] = [{"before": a, "after": b} for a, b in zip(before, after) if a != b]
                if report["source_drift"]:
                    report["status"] = "INVALIDATED_SOURCE_DRIFT"
            except Exception as exc:
                report["status"] = "INVALIDATED_SOURCE_GUARD_ERROR"
                report["source_guard_error"] = str(exc)
        report["finished_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        save()
    print(json.dumps({"status": report["status"], "summary": str(out / "summary.json")}, ensure_ascii=False))
    return 0 if report["status"] == "PASS_DIRECT_HELPERS_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
