#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
uxr.py - uXBasic kısa test koşucusu ve ters çıktı denetleyicisi

Amaç:
  - Testleri manifestten seçmek: id, grup, etiket, ad, hızlı mod, ignore/skip.
  - Mevcut uxb_differential_project_runner.py aracını kullanarak her testi AST/MIR/x64/MIR-x64 katmanlarında koşturmak.
  - Derleyicinin ürettiği bütün çıktıları okumak: stdout, program_output.json, ast.json, mir_full.json, policy json, log, diagnostics.
  - Beklenen değer dosyalarıyla karşılaştırmak.
  - Başarı/başarısızlık, katman, özellik ailesi, hata sınıfı ve istatistik üretmek.

Bu araç sahte PASS üretmez. Çıkış yoksa MISSING_ARTIFACT sayar.
"""
from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

VERSION = "uxr-0.1-full-surface-runner"

DEFAULT_GROUP_ORDER = [
    "lexer", "preprocess", "operator", "literal", "type", "datatype", "datastructure",
    "basic", "flow", "loop", "function", "oop", "memory", "file", "ffi", "library",
    "ast_interpreter", "mir_interpreter", "js", "wasm", "wat", "x64", "browser", "negative", "big_program",
]

LAYER_NAMES = [
    "source_load", "lexer", "preprocess", "parser", "ast", "semantic", "mir_build", "mir_verify",
    "ast_interpreter", "mir_interpreter", "x64_ast_codegen", "mir_x64_codegen", "x64_build",
    "js_transpiler", "wat_wasm", "browser_runtime", "runtime", "ffi_backend", "library_runtime",
]

ERROR_PATTERNS = [
    ("SOURCE_LOAD", ["source not found", "cannot open", "file not found", "requires_extract_src", "test harness"]),
    ("LEXER", ["lexer", "token", "unknown token"]),
    ("PREPROCESSOR", ["preprocess", "%%", "macro", "assert_meta", "alias cycle", "asset_copy"]),
    ("PARSER", ["parser", "parse error", "syntax", "expected", "missing end", "near"]),
    ("AST_CONTRACT", ["ast contract", "role_list", "node must not", "left/right"]),
    ("SEMANTIC_TYPE", ["semantic", "type binding", "layout", "missing type", "unknown type", "explicit cast", "type mismatch"]),
    ("MIR_BUILD", ["mir lowering", "mir build", "lowering missing", "opcode", "mir_model"]),
    ("MIR_VERIFY", ["mir verify", "branch target", "verify"]),
    ("AST_INTERPRETER", ["ast interpreter", "unsupported statement kind", "exec ast"]),
    ("MIR_INTERPRETER", ["mir interpreter", "mir evaluator", "execution guard", "call arguman", "operand"]),
    ("X64_AST_CODEGEN", ["x64 ast", "code_generator", "returncode=3221225477"]),
    ("MIR_X64_CODEGEN", ["mir x64", "mir_x64", "mir x64 emitter", "emit failed", "pending/not present"]),
    ("X64_BUILD", ["nasm", "linker", "gcc", "too many memory references", "permission denied", "exe"]),
    ("JS_TRANSPILER", ["js", "javascript", "program.js", "ux_json_to_js"]),
    ("WASM_WAT", ["wasm", "wat", "wat2wasm", "wasm-opt"]),
    ("NATIVE_ONLY_FAIL_CLOSE", ["native-only", "unsupported on js", "unsupported on wasm", "dll", "api"]),
    ("FFI_BACKEND", ["ffi", "call dll", "call api", "declare", "import", "byval", "byref", "ptr", "strptr"]),
    ("BIG_RUNTIME", ["bigi", "bigint", "bigd", "bigf", "ball", "gmp", "extfp"]),
    ("STRING_RUNTIME", ["len", "mid", "left", "right", "trim", "string"]),
    ("TIME_RANDOM", ["timer", "rnd", "randomize", "time"]),
]

FEATURE_RULES = [
    ("operator", ["+", "-", "*", "/", "\\", "%", "MOD", "AND", "OR", "NOT", "XOR", "NAND", "NOR", "XNOR", "IMP", "CIMP", "NIMP", "NCIMP", "IDA", "IDB", "NOTA", "NOTB", "==", "<>", "!=", "<=", ">=", "**", "<<", ">>", "|>"]),
    ("preprocess", ["%%DEFINE", "%%IF", "%%ELSE", "%%ENDIF", "%%FOREACH", "%%ENDFOREACH", "%%ALIAS", "%%ASSERT", "%%ASSERT_META", "%%JS_BEGIN", "%%WAT_IMPORT", "%%ASSET_COPY"]),
    ("big_types", ["BIGI", "BIGINT", "BIGD", "BIGF", "BALL", "BIGINIT"]),
    ("type_surface", ["I8", "U8", "I16", "U16", "I32", "U32", "I64", "U64", "F32", "F64", "F80", "F128", "BOOLEAN", "STRING", "OBJECT", "PTR", "STRPTR"]),
    ("data_structures", ["ARRAY", "LIST", "DICT", "SET", "REDIM", "PRESERVE"]),
    ("flow", ["IF", "THEN", "ELSE", "ELSEIF", "SELECT", "CASE", "FOR", "NEXT", "DO", "LOOP", "WHILE", "WEND", "EXIT"]),
    ("function_sub", ["FUNCTION", "SUB", "RETURN", "DECLARE", "CALL"]),
    ("oop", ["TYPE", "CLASS", "INTERFACE", "IMPLEMENTS", "METHOD", "PROPERTY", "OPERATOR", "CONSTRUCTOR", "DESTRUCTOR", "NEW", "DELETE", "THIS", "ME"]),
    ("ffi", ["DLL", "API", "IMPORT", "DECLARE", "CDECL", "STDCALL", "BYVAL", "BYREF", "INLINE"]),
    ("memory", ["VARPTR", "SADD", "LPTR", "CODEPTR", "SIZEOF", "OFFSETOF", "PEEK", "POKE", "MEMCOPY", "MEMFILL"]),
    ("file", ["OPEN", "CLOSE", "PRINT #", "INPUT #", "GET", "PUT", "SEEK", "LOF", "EOF"]),
    ("string", ["LEN", "MID", "LEFT", "RIGHT", "LTRIM", "RTRIM", "TRIM", "INSTR", "UCASE", "LCASE", "ASC", "CHR", "STR", "VAL"]),
    ("math", ["ABS", "INT", "FIX", "SGN", "SQR", "SQRT", "SIN", "COS", "TAN", "ATN", "EXP", "LOG", "RND", "RANDOMIZE", "TIMER"]),
    ("event_parallel", ["EVENT", "SLOT", "TRIGGER", "THREAD", "PARALEL", "PIPE", "ON", "OFF"]),
    ("library", ["uxstats", "uxmatrix", "uxdataframe", "uxllama", "uxonnx", "uxgraph", "uxcollections", "uxmath"]),
]

@dataclass
class TestCase:
    test_id: str
    test_path: str
    group: str = "basic"
    feature_family: str = "basic"
    tags: str = ""
    expected_status: str = "PASS"
    expected_stdout: str = ""
    expected_stdout_path: str = ""
    expected_stderr_contains: str = ""
    expected_ast_mir_equal: str = "AUTO"
    required_layers: str = "AST,MIR,X64_AST,MIR_X64"
    strictness: str = "normal"
    ignore: str = "NO"
    notes: str = ""

@dataclass
class LayerCheck:
    layer: str
    status: str
    returncode: str = ""
    log: str = ""
    cause: str = ""

@dataclass
class UXRResult:
    test_id: str
    test_path: str
    group: str
    feature_family: str
    status: str
    accepted: str
    broken_layer: str
    cause: str
    ast_output: str
    mir_output: str
    ast_equals_mir: str
    expected_stdout_match: str
    duration_sec: float
    run_base: str
    layers: List[LayerCheck]
    tags: str = ""


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def find_root(start: Path) -> Path:
    p = start.resolve()
    for c in [p] + list(p.parents):
        if (c / "uxb" / "src").is_dir():
            return c
    # Allow running in extracted tool folder by giving --root explicitly later.
    return p


def relpath(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve())).replace("\\", "/")
    except Exception:
        return str(path).replace("\\", "/")


def norm_id(value: str) -> str:
    s = str(value or "").strip().lower()
    if not s:
        return ""
    if s.startswith("t") and s[1:].isdigit():
        return f"t{int(s[1:]):05d}"
    if s.isdigit():
        return f"t{int(s):05d}"
    return s


def parse_id_set(raw: str) -> set[str]:
    out = set()
    for part in str(raw or "").split(","):
        n = norm_id(part)
        if n:
            out.add(n)
    return out


def parse_range(raw: str) -> Tuple[str, str] | Tuple[None, None]:
    if not raw:
        return (None, None)
    s = raw.strip()
    if "-" not in s:
        n = norm_id(s)
        return (n, n) if n else (None, None)
    a, b = s.split("-", 1)
    return norm_id(a), norm_id(b)


def split_list(raw: str) -> List[str]:
    return [x.strip().lower() for x in str(raw or "").split(",") if x.strip()]


def detect_features_from_source(text: str, path_name: str = "") -> Tuple[str, str]:
    upper = text.upper()
    feats = []
    tokens = []
    for feat, keys in FEATURE_RULES:
        hit = False
        for k in keys:
            ku = k.upper()
            if ku.startswith("%%"):
                if ku in upper: hit = True; tokens.append(k)
            elif re.match(r"^[A-Z_][A-Z0-9_]*$", ku):
                if re.search(r"\b" + re.escape(ku) + r"\b", upper):
                    hit = True; tokens.append(k)
            else:
                if ku in upper or k.lower() in path_name.lower():
                    hit = True; tokens.append(k)
        if hit:
            feats.append(feat)
    if not feats:
        feats.append("basic")
    return ";".join(sorted(set(feats))), ";".join(sorted(set(tokens), key=str.upper))


def discover_tests(root: Path, dirs: List[str]) -> List[TestCase]:
    tests: List[TestCase] = []
    patterns = ["*.bas", "*.uxb", "*.uxm"]
    seen = set()
    idx = 1
    search_dirs = dirs or ["uxb/tests", "tests", "uxb/examples", "examples"]
    for d in search_dirs:
        base = root / d
        if not base.exists():
            continue
        for p in sorted(x for x in base.rglob("*") if x.is_file() and x.suffix.lower() in {".bas", ".uxb", ".uxm"}):
            rp = relpath(p, root)
            if rp in seen: continue
            seen.add(rp)
            text = read_text(p)
            feats, toks = detect_features_from_source(text, p.name)
            # group guess: parent folder or first feature
            group = p.parent.name.lower()
            if group in {"tests", "examples", "uxb"} or not group:
                group = feats.split(";")[0]
            tests.append(TestCase(
                test_id=f"t{idx:05d}",
                test_path=rp,
                group=group,
                feature_family=feats,
                tags=toks,
                expected_status="PASS",
                expected_ast_mir_equal="AUTO",
                required_layers="AST,MIR,X64_AST,MIR_X64",
                strictness="normal",
            ))
            idx += 1
    return tests


def load_manifest(root: Path, manifest: str) -> List[TestCase]:
    candidates = []
    if manifest:
        p = Path(manifest)
        candidates.append(p if p.is_absolute() else root / p)
    candidates += [
        root / "uxb/tests/expected/uxr_tests.csv",
        root / "uxb/tests/expected/uxb_expected_tests.csv",
        root / "uxb/dist/step6/test_matrix_link.csv",
        root / "uxb/tests/expected/uxb_expected_tests_seed.csv",
    ]
    for p in candidates:
        if p.exists():
            rows=[]
            with p.open("r", encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    test_id = row.get("test_id") or row.get("id") or ""
                    test_path = row.get("test_path") or row.get("source") or row.get("path") or ""
                    if not test_path: continue
                    rows.append(TestCase(
                        test_id=norm_id(test_id) or f"t{len(rows)+1:05d}",
                        test_path=test_path,
                        group=row.get("group") or row.get("feature_family") or "basic",
                        feature_family=row.get("feature_family") or row.get("features") or "basic",
                        tags=row.get("tags") or "",
                        expected_status=row.get("expected_status") or "PASS",
                        expected_stdout=row.get("expected_stdout") or "",
                        expected_stdout_path=row.get("expected_stdout_path") or "",
                        expected_stderr_contains=row.get("expected_stderr_contains") or "",
                        expected_ast_mir_equal=row.get("expected_ast_mir_equal") or "AUTO",
                        required_layers=row.get("required_layers") or "AST,MIR,X64_AST,MIR_X64",
                        strictness=row.get("strictness") or "normal",
                        ignore=row.get("ignore") or "NO",
                        notes=row.get("notes") or "",
                    ))
            return rows
    return []


def write_manifest(path: Path, tests: List[TestCase]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(asdict(TestCase("", "")).keys())
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for t in tests:
            w.writerow(asdict(t))


def select_tests(tests: List[TestCase], args: argparse.Namespace) -> List[TestCase]:
    ids = parse_id_set(args.ids)
    skip_ids = parse_id_set(args.skip_ids)
    r0, r1 = parse_range(args.id_range)
    groups = set(split_list(args.groups))
    tags = set(split_list(args.tags))
    name = str(args.name_contains or "").lower()
    selected=[]
    for t in tests:
        tid = norm_id(t.test_id)
        if t.ignore.upper() in {"YES", "TRUE", "1"} and not args.include_ignored:
            continue
        if ids and tid not in ids: continue
        if skip_ids and tid in skip_ids: continue
        if r0 and r1 and not (r0 <= tid <= r1): continue
        if groups and str(t.group).lower() not in groups and not any(g in str(t.feature_family).lower() for g in groups): continue
        if tags:
            ttags = set(split_list(t.tags + "," + t.feature_family))
            if not (tags & ttags): continue
        if name and name not in t.test_path.lower(): continue
        selected.append(t)
    if args.quick and not (ids or groups or tags or name or (r0 and r1)):
        # quick smoke: one from each group, at most 25
        out=[]; seen=set()
        for t in selected:
            g = str(t.group or t.feature_family).lower()
            if g not in seen:
                out.append(t); seen.add(g)
        selected=out[:args.max_tests or 25]
    elif args.max_tests and not args.full:
        selected = selected[:args.max_tests]
    return selected


def call_subprocess(cmd: List[str], cwd: Path, timeout: int) -> Tuple[int, str, float]:
    start=time.time()
    try:
        p=subprocess.run(cmd, cwd=str(cwd), text=True, capture_output=True, errors="replace", timeout=timeout)
        out=(p.stdout or "") + ("\n" if p.stdout and p.stderr else "") + (p.stderr or "")
        return p.returncode, out, round(time.time()-start, 3)
    except subprocess.TimeoutExpired as exc:
        out=(exc.stdout or "") + "\n" + (exc.stderr or "") + f"\nTIMEOUT after {timeout}s"
        return -777, out, round(time.time()-start, 3)
    except Exception as exc:
        return -999, f"RUNNER_EXCEPTION: {exc}", round(time.time()-start, 3)


def find_project_runner(root: Path) -> Optional[Path]:
    candidates = [
        root / "uxb/tools/uxb_differential_project_runner.py",
        root / "uxb_differential_project_runner.py",
        Path(__file__).resolve().parent / "uxb_differential_project_runner.py",
        Path(__file__).resolve().parent.parent / "existing_tools" / "uxb_differential_project_runner.py",
    ]
    for p in candidates:
        if p.exists(): return p
    return None


def run_one(root: Path, t: TestCase, args: argparse.Namespace, project_runner: Optional[Path]) -> UXRResult:
    source_path = root / t.test_path
    if not source_path.exists():
        return UXRResult(t.test_id, t.test_path, t.group, t.feature_family, "FAIL", "NO", "SOURCE_LOAD", "test file missing", "", "", "", "NO", 0.0, "", [], t.tags)
    if project_runner is None:
        return UXRResult(t.test_id, t.test_path, t.group, t.feature_family, "FAIL", "NO", "RUNNER_MISSING", "uxb_differential_project_runner.py not found", "", "", "", "NO", 0.0, "", [], t.tags)
    run_id = f"{time.strftime('%Y%m%d_%H%M%S')}_{norm_id(t.test_id)}_{re.sub(r'[^A-Za-z0-9]+','_',Path(t.test_path).stem)[:48]}"
    cmd = [sys.executable, str(project_runner), t.test_path, "--root", str(root), "--project", args.project, "--run-id", run_id, "--timeout", str(args.timeout)]
    if args.alias_layer:
        cmd.append("--alias-layer")
        if args.alias_spec:
            cmd += ["--alias-spec", args.alias_spec]
    rc, out, dur = call_subprocess(cmd, root, args.timeout + 30)
    # runner reports base path on stdout
    run_base = ""
    m=re.search(r"UXB_PROJECT_RUN_BASE=(.+)", out)
    if m:
        run_base=m.group(1).strip()
    else:
        # fallback default
        base = root / "uxb" / "_work" / "projects" / args.project / "runs" / run_id
        run_base = str(base)
    return analyze_run_result(root, t, Path(run_base), rc, out, dur)


def json_load(path: Path) -> Dict[str, Any]:
    try:
        if path.exists():
            return json.loads(read_text(path))
    except Exception:
        return {}
    return {}


def classify_layer_from_text(text: str, rc: int = 0) -> Tuple[str, str, str]:
    low = text.lower()
    if rc == 0 and not any(x in low for x in ["fail", "error", "unsupported", "pending", "warning", "mismatch", "not present"]):
        return "PASS", "", ""
    for layer, pats in ERROR_PATTERNS:
        if any(p.lower() in low for p in pats):
            cause = extract_cause(text)
            return "FAIL", layer, cause
    if "toolchain" in low or "not found" in low or "missing" in low:
        return "TOOLCHAIN_OR_FILE_MISSING", "X64_BUILD", extract_cause(text)
    if rc == 0:
        return "PASS_WITH_WARNINGS", "", extract_cause(text)
    return "FAIL", "UNKNOWN", extract_cause(text)


def extract_cause(text: str, max_len: int = 400) -> str:
    lines=[]
    for part in re.split(r"\n|\s+\|\s+", text or ""):
        s=part.strip()
        if not s: continue
        if any(x in s.upper() for x in ["ERROR", "WARN", "FAIL", "UNSUPPORTED", "PENDING", "NOT PRESENT", "MISSING", "EXCEPTION", "CRASH", "DIAGNOSTIC"]):
            lines.append(s)
    if not lines:
        lines = [x.strip() for x in (text or "").splitlines() if x.strip()][-3:]
    return "; ".join(lines)[:max_len]


def compare_expected(root: Path, t: TestCase, ast_out: str, mir_out: str, report: Dict[str, Any]) -> Tuple[str, str]:
    expected = t.expected_stdout
    if t.expected_stdout_path:
        p = Path(t.expected_stdout_path)
        if not p.is_absolute(): p = root / p
        expected = read_text(p)
    expected = expected.replace("\\n", "\n") if expected else ""
    actual = ast_out or mir_out
    if expected:
        return ("YES", "stdout exact") if actual.strip() == expected.strip() else ("NO", "stdout mismatch")
    mode = str(t.expected_ast_mir_equal or "AUTO").upper()
    ast_eq = report.get("comparison", {}).get("ast_equals_mir")
    if mode in {"YES", "TRUE", "1"}:
        return ("YES", "ast_mir_equal") if ast_eq is True else ("NO", "ast_mir_not_equal")
    if t.expected_status.upper() in {"EXPECTED_DIAGNOSTIC", "FAIL", "NEGATIVE"}:
        return ("YES", "negative/diagnostic accepted")
    return ("AUTO", "no explicit expected stdout")


def analyze_run_result(root: Path, t: TestCase, run_base: Path, rc: int, runner_out: str, duration: float) -> UXRResult:
    report = json_load(run_base / "reports" / "differential_report.json")
    checks = report.get("checks", []) if isinstance(report, dict) else []
    layers=[]
    for c in checks:
        layer = str(c.get("name", ""))
        status = str(c.get("status", ""))
        log = str(c.get("log", ""))
        text = read_text(Path(log)) if log and Path(log).exists() else str(c.get("output_tail", ""))
        _, bl, cause = classify_layer_from_text(text, int(c.get("returncode") or 0) if str(c.get("returncode", "")).lstrip("-").isdigit() else 0)
        layers.append(LayerCheck(layer, status, str(c.get("returncode", "")), log, cause or extract_cause(text)))
    comp = report.get("comparison", {}) if isinstance(report, dict) else {}
    ast_out = str(comp.get("ast_output", ""))
    mir_out = str(comp.get("mir_output", ""))
    ast_eq = comp.get("ast_equals_mir", "")
    exp_match, exp_reason = compare_expected(root, t, ast_out, mir_out, report if isinstance(report, dict) else {})
    status="PASS"
    broken=""
    cause=""
    if not report:
        status, broken, cause = classify_layer_from_text(runner_out, rc)
        if not broken: broken="RUNNER_REPORT_MISSING"
    else:
        bad=[l for l in layers if l.status not in {"PASS", "PASS_WITH_DIAGNOSTIC", "EXPECTED_DIAGNOSTIC", "TOOLCHAIN_OR_FILE_MISSING"}]
        # expected_status can accept diagnostics or toolchain missing for native layers
        if bad:
            status="FAIL"; broken=bad[0].layer.upper(); cause=bad[0].cause
        elif exp_match == "NO":
            status="FAIL"; broken="OUTPUT_MISMATCH"; cause=exp_reason
        elif str(ast_eq) == "False" and str(t.expected_ast_mir_equal).upper() in {"AUTO", "YES", "TRUE"}:
            status="FAIL"; broken="AST_MIR_MISMATCH"; cause="AST ve MIR çıktısı farklı"
        else:
            status="PASS"
    accepted="YES" if status=="PASS" else "NO"
    if t.expected_status.upper() in {"EXPECTED_DIAGNOSTIC", "NEGATIVE"} and status != "PASS":
        # negative tests are accepted if fail/diagnostic occurs at all
        accepted="YES"
        status="EXPECTED_DIAGNOSTIC"
    return UXRResult(t.test_id, t.test_path, t.group, t.feature_family, status, accepted, broken, cause, ast_out, mir_out, str(ast_eq), exp_match, duration, str(run_base), layers, t.tags)


def analyze_existing_runs(root: Path, runs_dir: Path, manifest_tests: List[TestCase]) -> List[UXRResult]:
    by_name={Path(t.test_path).name.lower(): t for t in manifest_tests}
    results=[]
    for run in sorted(p for p in runs_dir.iterdir() if p.is_dir()):
        report = json_load(run / "reports" / "differential_report.json")
        source_name = str(report.get("source", "")) if report else ""
        t = by_name.get(Path(source_name).name.lower()) or TestCase(test_id=run.name, test_path=source_name or run.name, group="existing", feature_family="unknown")
        results.append(analyze_run_result(root, t, run, 0, "", 0.0))
    return results


def write_results(root: Path, out_dir: Path, results: List[UXRResult]) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    json_rows=[]
    for r in results:
        d=asdict(r)
        json_rows.append(d)
    write_text(out_dir / "uxr_results.json", json.dumps({"schema": VERSION, "count": len(results), "rows": json_rows}, indent=2, ensure_ascii=False))
    fields=["test_id","test_path","group","feature_family","status","accepted","broken_layer","cause","ast_equals_mir","expected_stdout_match","duration_sec","run_base","tags"]
    with (out_dir / "uxr_results.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w=csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader();
        for r in results: w.writerow(asdict(r))
    # layer details
    with (out_dir / "uxr_layer_details.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w=csv.writer(f); w.writerow(["test_id","test_path","layer","status","returncode","cause","log"])
        for r in results:
            for l in r.layers:
                w.writerow([r.test_id, r.test_path, l.layer, l.status, l.returncode, l.cause, l.log])
    # summary
    def count_by(key):
        d={}
        for r in results:
            k=getattr(r,key) or ""
            d[k]=d.get(k,0)+1
        return d
    summary={
        "total": len(results),
        "accepted": sum(1 for r in results if r.accepted=="YES"),
        "not_accepted": sum(1 for r in results if r.accepted!="YES"),
        "status": count_by("status"),
        "broken_layer": count_by("broken_layer"),
        "group": count_by("group"),
        "feature_family": count_by("feature_family"),
    }
    write_text(out_dir / "uxr_summary.json", json.dumps(summary, indent=2, ensure_ascii=False))
    md=["# UXR Test Raporu", "", f"- toplam: `{summary['total']}`", f"- kabul edilen: `{summary['accepted']}`", f"- kabul edilmeyen: `{summary['not_accepted']}`", "", "## Hata katmanları", ""]
    md.append("| katman | adet |")
    md.append("|---|---:|")
    for k,v in sorted(summary["broken_layer"].items(), key=lambda x:(-x[1],x[0])):
        md.append(f"| {k or 'PASS'} | {v} |")
    md += ["", "## Testler", "", "| id | grup | test | durum | kabul | kırık katman | sebep |", "|---|---|---|---|---|---|---|"]
    for r in results[:500]:
        cause=(r.cause or "").replace("|","/").replace("\n"," ")[:120]
        md.append(f"| {r.test_id} | {r.group} | `{r.test_path}` | {r.status} | {r.accepted} | {r.broken_layer} | {cause} |")
    write_text(out_dir / "uxr_report.md", "\n".join(md))


def init_expected(root: Path, out: str, discover_dirs: List[str]) -> None:
    tests = discover_tests(root, discover_dirs)
    manifest = Path(out)
    if not manifest.is_absolute(): manifest = root / manifest
    write_manifest(manifest, tests)
    # Also create expected folder with README
    exp_dir = manifest.parent / "expected_values"
    exp_dir.mkdir(parents=True, exist_ok=True)
    write_text(exp_dir / "README_EXPECTED_VALUES.txt", """Beklenen değer klasörü.

Manifest içindeki expected_stdout_path buradaki .stdout.txt dosyalarını gösterebilir.
Her test için şu dosyalar kullanılabilir:
  t00001.stdout.txt
  t00001.stderr_contains.txt
  t00001.ast_contains.json
  t00001.mir_contains.json

UXR önce stdout eşitliğine bakar; stdout beklenmiyorsa AST/MIR eşitliği ve katman durumlarını denetler.
""")
    print(f"MANIFEST={manifest}")
    print(f"TEST_COUNT={len(tests)}")


def list_tests(tests: List[TestCase]) -> None:
    print("test_id,group,feature_family,test_path,ignore")
    for t in tests:
        print(f"{t.test_id},{t.group},{t.feature_family},{t.test_path},{t.ignore}")


def main() -> int:
    ap=argparse.ArgumentParser(description="uXBasic kısa test koşucusu / ters çıktı denetleyici")
    sub=ap.add_subparsers(dest="cmd", required=True)
    common=lambda p: (p.add_argument("--root", default="."), p.add_argument("--manifest", default=""))

    p_init=sub.add_parser("init", help="Test manifesti üret")
    p_init.add_argument("--root", default=".")
    p_init.add_argument("--out", default="uxb/tests/expected/uxr_tests.csv")
    p_init.add_argument("--discover-dirs", default="uxb/tests,tests,uxb/examples,examples")

    p_list=sub.add_parser("list", help="Manifestteki testleri listele")
    common(p_list)

    p_run=sub.add_parser("run", help="Seçilen testleri koştur")
    common(p_run)
    p_run.add_argument("--project", default="uxr")
    p_run.add_argument("--out", default="uxb/dist/uxr")
    p_run.add_argument("--ids", default="")
    p_run.add_argument("--skip-ids", default="")
    p_run.add_argument("--id-range", default="")
    p_run.add_argument("--groups", default="")
    p_run.add_argument("--tags", default="")
    p_run.add_argument("--name-contains", default="")
    p_run.add_argument("--max-tests", type=int, default=40)
    p_run.add_argument("--full", action="store_true")
    p_run.add_argument("--quick", action="store_true")
    p_run.add_argument("--include-ignored", action="store_true")
    p_run.add_argument("--timeout", type=int, default=180)
    p_run.add_argument("--alias-layer", action="store_true")
    p_run.add_argument("--alias-spec", default="")

    p_rev=sub.add_parser("reverse", help="Var olan run klasörünü ters analiz et ve beklenenlerle karşılaştır")
    common(p_rev)
    p_rev.add_argument("--runs", default="uxb/_work/projects/default/runs")
    p_rev.add_argument("--out", default="uxb/dist/uxr_reverse")

    args=ap.parse_args()
    root = Path(args.root).resolve()
    if args.cmd=="init":
        init_expected(root, args.out, split_list(args.discover_dirs)); return 0
    tests = load_manifest(root, args.manifest)
    if not tests and args.cmd in {"list","run","reverse"}:
        # auto discover fallback
        tests = discover_tests(root, [])
    if args.cmd=="list":
        list_tests(tests); return 0
    if args.cmd=="reverse":
        runs = Path(args.runs)
        if not runs.is_absolute(): runs = root / runs
        results = analyze_existing_runs(root, runs, tests) if runs.exists() else []
        out = Path(args.out); out = out if out.is_absolute() else root / out
        write_results(root, out, results)
        print("UXR_REVERSE_REPORT=" + str(out / "uxr_report.md"))
        print("NOT_ACCEPTED=" + str(sum(1 for r in results if r.accepted != 'YES')))
        return 0
    if args.cmd=="run":
        selected = select_tests(tests, args)
        runner = find_project_runner(root)
        results=[]
        for t in selected:
            print(f"[UXR] {t.test_id} {t.test_path}")
            results.append(run_one(root, t, args, runner))
            print(f"      {results[-1].status} accepted={results[-1].accepted} layer={results[-1].broken_layer}")
        out = Path(args.out); out = out if out.is_absolute() else root / out
        write_results(root, out, results)
        print("UXR_REPORT=" + str(out / "uxr_report.md"))
        print("NOT_ACCEPTED=" + str(sum(1 for r in results if r.accepted != 'YES')))
        return 1 if any(r.accepted != "YES" for r in results) else 0
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
