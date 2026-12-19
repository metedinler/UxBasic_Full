"""Join this suite's actual results to all 490 R2 rows. No inference from spelling."""
import csv
import hashlib
import json
from pathlib import Path
import sys
from flow_cases import FLOW, RETIRED, TYPES, SYNTAX, PARSE_RETIRED, COLLECTION_RETIRED, OTHER_RETIRED
from tool_roles import ROLES, tool_checks
from operator_cases import OPERATORS, operator_id

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT / "doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/04_MOTOR_TAM_YUZEY_MATRISI_R2.tsv"
ENGINES = ["AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM", "ELF64"]
PROBES = {
    "unary": "ABS ASC ATN CHR COS EXP FIX INT LCASE LEN LOG LTRIM RTRIM SGN SIN SQR TAN UCASE",
    "text": "LEFT RIGHT MID TRIM SPACE STR",
    # STRING is a type row in R2. STRING(count, text) alone does not cover that contract.
    "conversions": "CINT CLNG CDBL CSNG ISNAN ISINF ISFINITE",
}


def read_checks(directory):
    data = json.loads((directory / "results.json").read_text(encoding="utf-8"))
    keyboard = directory / "keyboard/six_engines/results.json"
    if keyboard.exists():
        report = json.loads(keyboard.read_text(encoding="utf-8"))
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        for key in ("compiler", "compilerSha256", "nativeRuntime"):
            if report[key] != main[key]:
                raise ValueError(f"Keyboard {key} mismatch")
        fixture = ROOT / "tests/r2_numeric_surface/keyboard"
        digest = hashlib.sha256((fixture / "key_queue.uxb").read_bytes()).hexdigest()
        expected = (fixture / "expected/key_queue.txt").read_text(encoding="utf-8")
        for case in report["cases"]:
            if case["sourceSha256"] != digest or case["expected"] != expected:
                raise ValueError("Keyboard source or oracle mismatch")
            data["checks"].append({"name": "key_queue/" + case["engine"],
                                   "passed": case["passed"] and case["actual"] == expected})
    internal = directory / "internal_val/results.json"
    if internal.exists():
        extra = json.loads(internal.read_text(encoding="utf-8"))
        digest = hashlib.sha256((directory / "positive/val.uxb").read_bytes()).hexdigest()
        if extra["compiler"] != data["compiler"] or extra["val_sha256"] != digest:
            raise ValueError("Compiler or VAL fixture mismatch")
        data["checks"].extend(extra["checks"])
    wstring = directory / "wstring/results.json"
    if wstring.exists():
        report = json.loads(wstring.read_text(encoding="utf-8"))
        positive = report["positive"]
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        for key in ("compiler", "compilerSha256", "nativeRuntime"):
            if positive.get(key) != main.get(key):
                raise ValueError(f"WSTRING {key} mismatch")
        fixtures = ROOT / "tests/r2_wstring_each"
        def verify_source(filename, digest):
            if hashlib.sha256((fixtures / filename).read_bytes()).hexdigest() != digest:
                raise ValueError(f"WSTRING source mismatch for {filename}")

        verify_source("negative_invalid.uxb", report["negativeSha256"])
        for case in positive["cases"]:
            path = Path(case["source"])
            verify_source(path.name, case["sourceSha256"])
            data["checks"].append({"name": path.stem + "/" + case["engine"], "passed": case["passed"]})
        for item in report["diagnostics"]:
            if item["engine"] in ENGINES:
                data["checks"].append({"name": "invalid_wstring/" + item["engine"], "passed": item["passed"]})
    filetypes = directory / "filetypes/results.json"
    if filetypes.exists():
        report = json.loads(filetypes.read_text(encoding="utf-8"))
        parity = json.loads((filetypes.parent / "six_engines/results.json").read_text(encoding="utf-8"))
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        for key in ("compiler", "compilerSha256", "nativeRuntime"):
            if parity[key] != main[key]:
                raise ValueError(f"Header suite {key} mismatch")
        if not report["compilerUnchanged"] or report["compilerSha256"] != main["compilerSha256"]:
            raise ValueError("File role compiler mismatch")
        for case in parity["cases"]:
            stem = Path(case["source"]).stem
            if stem.startswith(("plain_", "raw_")):
                data["checks"].append({"name": stem + "/" + case["engine"], "passed": case["passed"]})
        for item in report["checks"]:
            stem, _, engine = item["name"].rpartition("_")
            if engine in ENGINES and stem.startswith(("reject_entry_", "reject_include_")):
                data["checks"].append({"name": stem + "/" + engine, "passed": item["passed"]})
    exports = directory / "exports"
    if exports.exists():
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        data["checks"].extend(export_checks(exports, main))
    declarations = directory / "declare"
    if declarations.exists():
        from check_declare import checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        data["checks"].extend(checks(declarations.resolve(), main))
    events = directory / "events"
    if events.exists():
        from check_events import checks as event_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        data["checks"].extend(event_checks(events.resolve(), main))
    shell = directory / "shell"
    if shell.exists():
        from check_shell import checks as shell_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        data["checks"].extend(shell_checks(shell.resolve(), main))
    mixins = directory / "mixins"
    if mixins.exists():
        from check_mixins import checks as mixin_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(mixin_checks(mixins.resolve(), main))
    effects = directory / "effects"
    if effects.exists():
        from check_effects import checks as effect_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(effect_checks(effects.resolve(), main))
    derive = directory / "derive"
    if derive.exists():
        from check_derive import checks as derive_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(derive_checks(derive.resolve(), main))
    invariant = directory / "invariant"
    if invariant.exists():
        from check_invariant import checks as invariant_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(invariant_checks(invariant.resolve(), main))
    base = directory / "base"
    if base.exists():
        from check_base import checks as base_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(base_checks(base.resolve(), main))
    decorator = directory / "decorator"
    if decorator.exists():
        from check_decorator import checks as decorator_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(decorator_checks(decorator.resolve(), main))
    while_let = directory / "while_let"
    if while_let.exists():
        from check_while_let import checks as while_let_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(while_let_checks(while_let.resolve(), main))
    stream_dir = directory / "stream"
    if stream_dir.exists():
        from check_stream import checks as stream_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(stream_checks(stream_dir.resolve(), main))
    observable = directory / "observable"
    if observable.exists():
        from check_observable import checks as observable_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(observable_checks(observable.resolve(), main))
    stringx = directory / "stringx"
    if stringx.exists():
        from check_stringx import checks as stringx_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(stringx_checks(stringx.resolve(), main))
    processes = directory / "process"
    if processes.exists():
        from check_process import checks as process_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(process_checks(processes.resolve(), main))
    addresses = directory / "addresses"
    if addresses.exists():
        from check_code_addresses import checks as address_checks
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf8"))
        data["checks"].extend(address_checks(addresses.resolve(), main))
    roles = directory / "tool_roles"
    if roles.exists():
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        data["checks"].extend(tool_checks(roles.resolve(), main))
    return data["checks"]


def export_checks(exports, main):
    def read(filename):
        return json.loads((exports / filename).read_text(encoding="utf-8"))

    parity = read("six_engines/results.json")
    for key in ("compiler", "compilerSha256", "nativeRuntime"):
        if parity[key] != main[key]:
            raise ValueError(f"Response job {key} mismatch")
    hashes = read("hashes.json")
    expected = {(stem, engine) for stem in ("sample_bas", "sample_uxb") for engine in ENGINES[:6]}
    actual = {(Path(c["source"]).stem, c["engine"]) for c in parity["cases"]}
    if actual != expected or len(parity["cases"]) != len(expected):
        raise ValueError("Incomplete response artifact matrix")
    if not all(c["passed"] for c in parity["cases"] if c["engine"] in ("JS", "WASM")):
        raise ValueError("Failed web artifact execution")
    for case in parity["cases"]:
        source = Path(case["source"])
        engine = case["engine"]
        if engine not in ENGINES or source.name not in ("sample_bas.bas", "sample_uxb.uxb"):
            raise ValueError("Unexpected export fixture")
        artifacts = {"JS": ("program.js",), "WASM": ("program.wat", "program.wasm")}
        for name in (source.name, "compile.uxcli", "tokens.json", "pre.txt", "sample.ast.json",
                     "sample.mir.json", *artifacts.get(engine, ())):
            key = f"six_engines/{source.stem}/{engine}/{name}"
            path = exports / key
            if not path.is_file() or hashes.get(key) != hashlib.sha256(path.read_bytes()).hexdigest():
                raise ValueError(f"Missing or modified export: {key}")
            if name == source.name and hashes[key] != case["sourceSha256"]:
                raise ValueError(f"Unexpected source copy: {key}")
        yield {"name": source.stem + "/" + engine, "passed": case["passed"]}
    for item in read("diagnostics.json"):
        yield {"name": "reject_" + item["name"] + "/" + item["engine"], "passed": item["passed"]}


def write_coverage(directory):
    items = read_checks(directory)
    checks = {item["name"]: item["passed"] for item in items}
    if len(checks) != len(items):
        raise ValueError("Duplicate test result")
    with MATRIX.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    if len(rows) != 490:
        raise ValueError("R2 matrix changed, review probe mapping")
    probes = {name: stem for stem, names in PROBES.items() for name in names.split()}
    operators = {op: stem for stem, tokens in OPERATORS.items() for op in tokens}
    probes.update(operators)
    flow = {name: "flow_" + case for case, (_, _, names) in FLOW.items() for name in names.split()}
    probes.update(dict.fromkeys(flow, "flow"))
    probes.update(dict.fromkeys(TYPES, "types"))
    from check_mixins import EVIDENCE as mixin_cases
    syntax = dict(SYNTAX)
    if any(k.startswith("mix_") for k in checks):
        syntax.update(mixin_cases)
    if any(k.startswith("fx_") for k in checks):
        from check_effects import EVIDENCE as effect_cases
        syntax.update(effect_cases)
    if any(k.startswith("derive_") for k in checks):
        from check_derive import EVIDENCE as derive_cases
        syntax.update(derive_cases)
    if any(k.startswith("inv_") for k in checks):
        from check_invariant import EVIDENCE as invariant_cases
        syntax.update(invariant_cases)
    if any(k.startswith("base_") for k in checks):
        from check_base import EVIDENCE as base_cases
        syntax.update(base_cases)
    if any(k.startswith("deco_") for k in checks):
        from check_decorator import EVIDENCE as decorator_cases
        syntax.update(decorator_cases)
    if any(k.startswith("let_") for k in checks):
        from check_while_let import EVIDENCE as while_let_cases
        syntax.update(while_let_cases)
    from check_stream import EVIDENCE as stream_cases
    stream_stems = set().union(*stream_cases.values())
    if any(k.partition("/")[0] in stream_stems for k in checks):
        syntax.update(stream_cases)
    if any(k.startswith("obs_") for k in checks):
        from check_observable import EVIDENCE as observable_cases
        syntax.update(observable_cases)
    probes.update({name: keys[0] for name, keys in syntax.items()})
    from check_code_addresses import PROGRAMS as address_programs, NATIVE
    for name, program in address_programs.items():
        if any(f"{program}/{engine}" in checks or f"{program}_bad/{engine}" in checks for engine in ENGINES):
            probes[name] = program
    for role in ROLES:
        key = "tool_" + role[1:]
        if any(f"{key}/{engine}" in checks for engine in ENGINES):
            probes[role] = key
    retired = {name: "retired_" + name for name in RETIRED}
    retired.update({fn: "removed_" + fn for fn in (*PARSE_RETIRED, *COLLECTION_RETIRED, *OTHER_RETIRED)})
    retired["SQRT"] = "negative_sqrt"
    if probes.keys() - {row["Öğe"] for row in rows}:
        raise ValueError("Unknown R2 item")
    with (directory / "r2.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["R2", "Öğe", "Tür", "Test", *ENGINES])
        for index, row in enumerate(rows, 1):
            name = row["Öğe"]
            stem = retired.get(name, probes.get(name))
            statuses = []
            for engine in ENGINES:
                status = "UNMAPPED"
                if name in address_programs and stem:
                    pair = [checks.get(f"{stem}{suffix}/{engine}") for suffix in ("", "_bad")]
                    passed = "SAMPLE_PASS" if engine in NATIVE else "NATIVE_REQUIRED"
                    status = "FAIL" if False in pair else passed if all(pair) else "INCOMPLETE"
                elif name in ROLES and stem:
                    result = checks.get(f"{stem}/{engine}")
                    status = "INCOMPLETE" if result is None else ("TOOL_PASS" if result else "FAIL")
                elif name in retired:
                    rejected = checks.get(f"{stem}/{engine}")
                    status = "INCOMPLETE" if rejected is None else ("REMOVED_PASS" if rejected else "FAIL")
                elif stem:
                    keys = [stem, operator_id(name)] if name in operators else [
                        stem, "missing_" + name, "extra_" + name]
                    if name in syntax:
                        keys = syntax[name]
                    if name in TYPES:
                        keys = [stem, "invalid_" + name]
                    if name == "LEN":
                        keys.extend(("lengths", "len_bad_selector", "len_bad_ascii"))
                        keys.extend(("grapheme", "grapheme_missing", "grapheme_extra", "grapheme_type"))
                    if name == "LOG":
                        keys.extend(("edges", "text_LOG"))
                    if name == "SQR":
                        keys.extend(("edges", "text_SQR"))
                    if name in flow:
                        keys = [stem, flow[name]]
                    results = [checks.get(f"{key}/{engine}") for key in keys]
                    status = "FAIL" if False in results else "SAMPLE_PASS" if all(results) else "INCOMPLETE"
                statuses.append(status)
            writer.writerow([index, name, row["Tür"], stem or "", *statuses])


if __name__ == "__main__":
    write_coverage(Path(sys.argv[1]))
