"""R2 numeric and text builtins across six engines and optional Linux ELF64."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import importlib.util, json, sys
from flow_cases import OPERATOR_PROGRAMS, CHECK_PROGRAMS, PRESENCE_PROGRAMS, POINTER_PROGRAMS, FLOW, RETIRED, TYPES, REJECTIONS
from operator_cases import OPERATORS, operator_id
from oop_cases import fixtures as oop_fixtures

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("six", ROOT / "tests/support/run_six_engine_parity.py")
six = importlib.util.module_from_spec(spec); spec.loader.exec_module(six)

COMMANDS = {
    "AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
    "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
    "JS": ["js"], "WASM": ["wat"],
}

def file_oracle(stem, engine):
    if stem == "binary_seek":
        return "bytes.bin", bytes.fromhex("ff3412c01dfeff")
    if stem == "random_records":
        return "records.bin", bytes.fromhex("e8030000d007")
    # Cross-compiled PE programs run under Wine. Node uses its host newline.
    newline = os.linesep if engine in ("JS", "WASM", "ELF64") else "\r\n"
    if stem == "file_float":
        return "uxb_roundtrip.txt", f"39.5{newline}FILE{newline}".encode("ascii")
    if stem == "fh_okuma_geri":
        return "fh_rw.txt", f"bir{newline}iki{newline}".encode("ascii")
    return "uxb_roundtrip.txt", f"39{newline}FILE{newline}".encode("ascii")


def main():
    if len(sys.argv) != 3 and not (len(sys.argv) == 4 and sys.argv[3] == '--elf64'):
        print("usage: run_tests.py COMPILER OUT [--elf64]", file=sys.stderr); return 2
    compiler = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=False)
    positive = out / "positive"
    positive.mkdir()
    (positive / "expected").mkdir()
    fixture_root = Path(__file__).parent
    manifest = ROOT / "manifests/library_types/uxmath/rational.library_type.json"
    (positive / manifest.name).write_bytes(manifest.read_bytes())
    (out / manifest.name).write_bytes(manifest.read_bytes())
    positives = ["radix", "radix_signed", "radix_wide", "unary", "edges", "text", "conversions", "special", "select", "flow", "types", "round", "each", "static_each", "cplen", "lengths", "bounds", "find", "val", "valn", "branches", "named", "routines", "void_call", "space", "tipn", "grapheme", "list", "dict", "set",
                 "typed_list", "typed_set", "typed_dict", "conditional", "steps", "labels", "inline",
                 "catch_full", "catch_short", "catch_range", "catch_fields", "catch_filters", "catch_scalar", "catch_nested",
                 "layout", "records", "rotations", "assertions", "optional", "bigi", "bigi_ops", "bigi_boundary", "bigi_initializer", "bigi_zero",
                 "contracts", "f80", "f128", "brackets", "literal_nested", "literal_dict", "literal_set",
                 "rational", "rational_sign", "timer", "randomize", "rng_sequence", "rng_reseed", "rng_high",
                 "def_defaults", "def_ranges", "def_original", "def_override", "cursor", "unicode_cursor",
                 "choice_expr", "pipe_expr", "pipe_order", *OPERATORS]
    positives.extend(POINTER_PROGRAMS)
    positives.extend(("case_is", "rawdist", "object", "virtual_b", "virtual_w", "virtual_d", "virtual_q", "virtual_plain",
                      "virtual_string", "virtual_saved", "virtual_block", "block_names", "strptr", "castptr",
                      "sizeonce", "sizeroutine", "sizetry", "offset", "offset_memory",
                      "offset_auto", "offset_chain", "offset_branch", "offset_routine",
                      "offset_recursive", "offset_local_memory", "break_loop", "break_nested",
                      "break_else", "break_inner", "break_each", "value_while", "value_each", "value_inner",
                      "value_paths", "value_nested", "pipe_block", "pipe_once", "pipe_text",
                      "pipe_nested", "pipe_outer_return", "pipe_loop", "pipe_finally", "pipe_multiloop",
                      "match_once", "match_text", "match_guard", "field_modes", "field_scope",
                      "friend_call", "restricted_inside", "inside_module", "inside_namespace",
                      *OPERATOR_PROGRAMS, "arg_div", "arg_fraction",
                      "shadow_global", "shadow_len", "shadow_ns", "shadow_arity", "nonblocking", "key_state",
                      "file_alias", "file_many", "file_number", "file_float", "wide", "wide_empty", "wide_lifetime",
                      "lib_fraction", "lib_sub", "lib_mul", "lib_div", "lib_compare", "lib_implicit", "lib_nested", "lib_order",
                      "lib_wide", "mutex_local", "lock_distinct",
                      "declare_cdecl", "declare_stdcall", "internal_type_literals", "any_none", "unsafe_nested"))
    runtime_errors = fixture_root / "runtime_errors.json"
    failures = json.loads(runtime_errors.read_text(encoding="utf-8"))
    if set(failures).intersection(positives):
        raise ValueError("Runtime rejection cannot replace a positive oracle")
    for stem in positives:
        src = fixture_root / (stem + ".uxb")
        (positive / src.name).write_bytes(src.read_bytes())
    for expected in (fixture_root / "expected").glob("*.txt"):
        (positive / "expected" / expected.name).write_bytes(expected.read_bytes())
    for stem in ("atomic_methods", "lock_exit_paths", "lock_goto_exit", "continue_lock", *failures):
        family = "compiler_consolidation" if stem == "continue_lock" else "task_sync"
        folder = fixture_root.parent / family
        if stem in ("lib_zero", "lib_divzero"):
            folder = fixture_root
        src = folder / (stem + ".uxb")
        (positive / src.name).write_bytes(src.read_bytes())
        if stem not in failures and family == "task_sync":
            expected = folder / "expected" / (stem + ".txt")
            (positive / "expected" / expected.name).write_bytes(expected.read_bytes())
        positives.append(stem)
    for header in ("publicmath.uxbh", "nestedmath.uxbh"):
        (positive / header).write_bytes((fixture_root.parent / "r2_import" / header).read_bytes())
    for family, names in (
            ("r2_import", ("module_header",)),
            ("r2_task_workers/wide", ("task_wide", "spin_wide")),
            ("r2_task_workers/many", ("eleven", "eleven_wide")),
            ("r2_task_workers", ("task_join", "task_shadow", "task_zero", "task_two", "task_group")),
            ("task_model", ("spawn_paralel_order", "task_group_join", "task_status_wait_cancel"))):
        for stem in names:
            positives.append(stem)
            for rel in (Path(stem + ".uxb"), Path("expected", stem + ".txt")):
                (positive / rel).write_bytes((fixture_root.parent / family / rel).read_bytes())
    for stem in ("channel", "binary_seek", "random_records"):
        family = "file_services" if stem == "channel" else "wasm_file_provider"
        folder = fixture_root.parent / family
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes((folder / (stem + ".uxb")).read_bytes())
        if stem == "channel":
            (positive / "expected/channel.txt").write_bytes((folder / "expected/channel.txt").read_bytes())
    for stem, source, expected in oop_fixtures():
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes(source)
        (positive / "expected" / (stem + ".txt")).write_bytes(expected)
    alias_root = fixture_root.parent / "operators_codex2"
    positives.append("aliases")
    (positive / "aliases.uxb").write_bytes((alias_root / "aliases.uxb").read_bytes())
    (positive / "expected/aliases.txt").write_bytes((alias_root / "aliases.expected.txt").read_bytes())
    for family, stems in (("tip_p5_check_20261121", CHECK_PROGRAMS),
                          ("tip_p6_ad_20261122", PRESENCE_PROGRAMS),
                          ("big_dispatch", ("bigf", "bigd", "ball")),
                          ("big_precision", ("bigf128", "bigf384", "bigd28", "ball128", "mixed")),
                          ("ball_interval", ("divide",))):
        check_root = fixture_root.parent / family
        oracles = json.loads((check_root / "cases.json").read_text(encoding="utf-8"))
        for stem in stems:
            positives.append(stem)
            (positive / (stem + ".uxb")).write_bytes((check_root / (stem + ".uxb")).read_bytes())
            oracle = oracles[stem]["output"].rstrip("\n") + "\n"
            (positive / "expected" / (stem + ".txt")).write_text(oracle, encoding="utf-8")
    sadd = fixture_root.parent / "sadd_model"
    for stem in ("sadd_variable", "sadd_literal", "sadd_empty", "sadd_length_scan", "sadd_dword",
                 "sadd_utf8", "sadd_alias"):
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes((sadd / (stem + ".uxb")).read_bytes())
        (positive / "expected" / (stem + ".txt")).write_bytes(
            (sadd / "expected" / (stem + ".txt")).read_bytes())
    address = fixture_root.parent / "r2_address"
    for name in ("identity", "scalar", "element", "direct", "rebind", "unsigned",
                 "lane_i8", "lane_u8", "lane_i16", "lane_u16", "lane_i32", "lane_u32",
                 "lane_i64", "lane_u64", "lane_f32", "lane_f64", "copy_u8", "copy_i16", "copy_i32"):
        stem = "address_" + name
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes((address / (name + ".uxb")).read_bytes())
        (positive / "expected" / (stem + ".txt")).write_bytes(
            (address / "expected" / (name + ".txt")).read_bytes())
    handles = fixture_root.parent / "dosya_tutamaci"
    for stem in ("fh_okuma_geri", "fh_tasarim_ornegi", "fh_tip_adi_her_motor", "fh_freefile_siralama"):
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes((handles / (stem + ".uxb")).read_bytes())
        expected = handles / "expected" / (stem + ".txt")
        (positive / "expected" / expected.name).write_bytes(expected.read_bytes())
    ref_root = fixture_root.parent / "r2_ref_views"
    for case in ("refs", "local", "narrow", "copy"):
        stem = "ref_" + case
        positives.append(stem)
        (positive / (stem + ".uxb")).write_bytes((ref_root / (case + ".uxb")).read_bytes())
        (positive / "expected" / (stem + ".txt")).write_bytes((ref_root / "expected" / (case + ".txt")).read_bytes())
    engines = six.ENGINES + (("ELF64",) if len(sys.argv) == 4 else ())
    parity = out / "six_engines"

    def run_positive():
        run = six.run([sys.executable, ROOT / "tests/support/run_six_engine_parity.py", "--compiler", compiler,
                       "--suite", positive, "--out", parity, "--runtime-errors", runtime_errors,
                       "--exact-lines", "--engines", *engines], ROOT, max(600, 6 * len(positives)))
        results = json.loads((parity / "results.json").read_text(encoding="utf-8")) if (parity / "results.json").is_file() else {}
        cases = results.get("cases", [])
        required = {(stem, engine) for stem in positives for engine in engines}
        actual = {(Path(c["source"]).stem, c["engine"]) for c in cases}
        if run["exitCode"] or run["timedOut"] or actual != required or len(cases) != len(required):
            print(run["stdout"], run["stderr"], file=sys.stderr)
            print("Positive parity run failed or incomplete", file=sys.stderr)
            return None
        checks = []
        evidence = []
        for case in cases:
            stem = Path(case["source"]).stem
            engine = case["engine"]
            ok = case["passed"]
            if stem in ("channel", "binary_seek", "random_records", "fh_okuma_geri",
                        "file_alias", "file_many", "file_number", "file_float"):
                name, expected = file_oracle(stem, engine)
                target = parity / stem / engine / name
                actual = target.read_bytes() if target.is_file() else None
                ok = ok and actual == expected
                evidence.append({"case": stem, "engine": engine, "file": name,
                                 "expected": expected.hex(), "actual": actual.hex() if actual is not None else None,
                                 "passed": ok})
            checks.append((stem + "/" + engine, ok))
        (out / "file_bytes.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")
        return checks

    commands = dict(COMMANDS)
    if "ELF64" in engines:
        commands["ELF64"] = ["elf64"]
    negatives = [(fixture_root / "negative_sqrt.uxb", "SQRT kaldirildi; SQR kullanin (TIP-P6)")]
    for stem, name in [("negative_text", "HEX"), ("negative_oct", "OCT"), ("negative_bin", "BIN")]:
        negatives.append((fixture_root / (stem + ".uxb"),
                          "UXB_RADIX_ARGUMENT_COUNT: " + name + " expects one argument"))
    arities = {"LEN": "1 to 2", "MID": "2 to 3", "LEFT": "exactly 2",
               "RIGHT": "exactly 2", "STRING": "exactly 2"}
    functions = [line.split("(", 1)[0].split()[1] for line in
                 (positive / "unary.uxb").read_text(encoding="utf-8").splitlines()]
    functions += ["LEFT", "RIGHT", "MID", "TRIM", "SPACE", "STR", "CINT", "CLNG",
                  "CDBL", "CSNG", "ISNAN", "ISINF", "ISFINITE", "STRING"]
    for name in functions:
        count = arities.get(name, "exactly 1")
        diagnostic = f"{name} expects {count} argument(s)"
        if name in ("LEFT", "RIGHT", "TRIM"):
            diagnostic = "UXB_TEXT_ARGUMENT_COUNT: " + diagnostic
        for label, args in (("missing", ""), ("extra", "1, 2, 3, 4")):
            source = out / f"{label}_{name}.uxb"
            source.write_text(f"PRINT {name}({args})\n", encoding="utf-8")
            negatives.append((source, diagnostic))
    for name in ("ABS", "SIN", "COS", "TAN", "ATN", "LOG", "EXP", "SQR", "SGN"):
        source = out / f"text_{name}.uxb"
        source.write_text(f'PRINT {name}("5")\n', encoding="utf-8")
        negatives.append((source, f"{name} takes a number, not text"))
    for tokens in OPERATORS.values():
        for token in tokens:
            source = out / (operator_id(token) + ".uxb")
            if token in OPERATORS["assign"] or token == "**=":
                prefix = "DIM x AS I32 = 1\nx "
            elif token in ("NOT", "~", "!"):
                prefix = "PRINT "
            else:
                prefix = "PRINT 7 "
            source.write_text(prefix + token + "\n", encoding="utf-8")
            negatives.append((source, "expression expected near EOL"))
    for name, (code, message, _) in FLOW.items():
        source = out / f"flow_{name}.uxb"
        source.write_text(code + "\n", encoding="utf-8")
        negatives.append((source, message))
    for name, (code, message) in TYPES.items():
        source = out / f"invalid_{name}.uxb"
        source.write_text(code + "\n", encoding="utf-8")
        negatives.append((source, message))
    for name, (code, message) in REJECTIONS.items():
        source = out / (name + ".uxb")
        source.write_text(code + "\n", encoding="utf-8")
        negatives.append((source, message))
    for token in RETIRED:
        source = out / f"retired_{token}.uxb"
        source.write_text(f"PRINT 1 {token} 0\n", encoding="utf-8")
        negatives.append((source, f"UXB_REMOVED_OPERATOR: {token} kaldirildi, XNOR kullanin (S-809)"))
    source = out / "missing_IFF.uxb"
    source.write_text("PRINT IFF()\n", encoding="utf-8")
    negatives.append((source, "UXB_IFF_ARGUMENT_COUNT: IFF requires exactly three arguments"))
    def run_negative(pair):
        source, diagnostic = pair
        results = []
        stem = source.stem
        for engine, args in commands.items():
            folder = out / stem / engine
            folder.mkdir(parents=True)
            extra = ["--out-root", folder]
            log = folder / "elf64.log"
            if engine == "ELF64":
                extra = ["-o", folder / "program"]
            cmd = [compiler, *args, source, *extra]
            if engine == "ELF64":
                cmd = ["env", f"UXB_ELF64_LOG={log}", *cmd]
            stage = six.run(cmd, folder, 30)
            if engine == "ELF64" and log.is_file():
                stage["stderr"] += log.read_text(encoding="utf-8")
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
            ok = (stage["exitCode"] > 0 and not stage["timedOut"]
                  and diagnostic in stage["stdout"] + stage["stderr"])
            results.append((stem + "/" + engine, ok))
        return results

    jobs = int(os.environ.get("UXB_TEST_JOBS", "1"))
    if jobs == 1:
        checks = run_positive()
        if checks is None:
            return 1
        for pair in negatives:
            checks.extend(run_negative(pair))
    else:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            positive_job = pool.submit(run_positive)
            negative_jobs = pool.map(run_negative, negatives)
            checks = positive_job.result()
            if checks is None:
                return 1
            for results in negative_jobs:
                checks.extend(results)
    passed = sum(ok for _, ok in checks); failed = len(checks) - passed
    print(f"{len(engines)}-engine numeric checks: {len(checks)} PASS: {passed} FAIL: {failed}")
    (out / "results.json").write_text(json.dumps({"compiler": str(compiler), "passed": passed, "failed": failed,
        "checks": [{"name": n, "passed": ok} for n, ok in checks]}, ensure_ascii=False, indent=2), encoding="utf-8")
    return int(failed != 0)

if __name__ == "__main__": raise SystemExit(main())
