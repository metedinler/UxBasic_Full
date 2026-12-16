#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hamle-4 uXBasic zincirli nesne/metot testi.

Bu runner iki modda calisir:
1) Kaynak sozlesme testi: Hamle 1-2-3 yama izlerini kaynakta arar.
2) Derleyici/exe testi: uxb/uxbasic exe verilirse AST, runtime, MIR ve x64 ciktilarini uretip kontrol eder.

Kullanim:
    python tools/tests/hamle4_chain_runner.py --root .
    python tools/tests/hamle4_chain_runner.py --root . --uxb .\\bin\\uxb.exe
    python tools/tests/hamle4_chain_runner.py --root . --uxb .\\bin\\uxb.exe --require-compiler
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


@dataclass
class TestResult:
    name: str
    status: str  # PASS / FAIL / SKIP
    detail: str = ""


ROOT_CONTRACTS = [
    {
        "name": "Hamle-1 parser receiver AST sozlesmesi",
        "path": "src/parser/parser/parser_expr.fbs",
        "must": ["HAMLE-1", "CALL_EXPR", "FIELD_EXPR", "ASTSetLeft ps.ast, dottedCall, baseExpr"],
    },
    {
        "name": "Hamle-2 runtime receiver method dispatch sozlesmesi",
        "path": "src/runtime/exec/exec_call_dispatch_helpers.fbs",
        "must": [
            "HAMLE-2",
            "ExecMethodLeafName",
            "ExecResolveReceiverExpr",
            "ExecResolveReceiverMethodRoutineIndex",
            "ExecTryEvalReceiverMethodCall",
        ],
    },
    {
        "name": "Hamle-2 memory_exec CALL_EXPR.left baglantisi",
        "path": "src/runtime/memory_exec.fbs",
        "must": ["HAMLE-2", "ExecTryEvalReceiverMethodCall", "receiverMethodRv"],
    },
    {
        "name": "Hamle-3 MIR model METHOD_CALL/FIELD_GET sozlesmesi",
        "path": "src/semantic/mir_model.fbs",
        "must": ["MIR_OP_METHOD_CALL", "METHOD_CALL", "MIR_OP_FIELD_GET", "FIELD_GET"],
    },
    {
        "name": "Hamle-3 MIR expression lowering receiver sozlesmesi",
        "path": "src/semantic/mir_lower_expr.fbs",
        "must": [
            "MIRNormalizeMethodTargetFromReceiver",
            "MIRResolveMethodCallRoute",
            "__METHOD_CALL__:",
            "MIR_OP_METHOD_CALL",
        ],
    },
    {
        "name": "Hamle-3 MIR statement lowering receiver sozlesmesi",
        "path": "src/semantic/mir_lower_stmt.fbs",
        "must": ["MIRResolveMethodCallRoute", "injectStmtReceiver", "stmtReceiverVar"],
    },
    {
        "name": "Hamle-3 x64 receiver type/arg sozlesmesi",
        "path": "src/codegen/x64/code_generator.fbs",
        "must": [
            "X64TryResolveReceiverExprType",
            "X64MethodLeafName",
            "methodReceiverNodeIdx",
            "methodPrependReceiver",
        ],
    },
    {
        "name": "Hamle-3 MIR x64 METHOD_CALL sozlesmesi",
        "path": "src/codegen/x64/mir_x64_codegen.fbs",
        "must": ["METHOD_CALL", "FIELD_GET", "MIRX64EmitMethodCallSynthetic"],
    },
    {
        "name": "Hamle-3 MIR x64 sentetik field/method helper sozlesmesi",
        "path": "src/codegen/x64/mir_x64_field_synthetic.fbs",
        "must": ["MIRX64EmitMethodCallSynthetic", "METHOD_CALL requires", "receiver", "method"],
    },
]

SCRIPT_DIR = Path(__file__).resolve().parent
PKG_ROOT = SCRIPT_DIR.parent.parent
TEST_DIR = PKG_ROOT / "tests" / "hamle4"
EXPECTED_DIR = PKG_ROOT / "expected"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def normalize_lines(text: str) -> list[str]:
    return [line.strip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n") if line.strip()]


def find_compiler(root: Path, explicit: str | None) -> Path | None:
    if explicit:
        p = Path(explicit)
        if p.exists():
            return p.resolve()
        # Windows tarzı goreli path calistiran kullanici icin root'a gore dene.
        rp = (root / explicit).resolve()
        if rp.exists():
            return rp
        return None

    names = ["uxb.exe", "uxbasic.exe", "uxb", "uxbasic"]
    candidates = []
    for d in [root, root / "bin", root / "build", root / "dist", root / "out", root / "release"]:
        for n in names:
            candidates.append(d / n)
    for c in candidates:
        if c.exists() and c.is_file():
            return c.resolve()
    for n in names:
        hit = shutil.which(n)
        if hit:
            return Path(hit).resolve()
    return None


def run_cmd(cmd: Sequence[str], cwd: Path, timeout: int = 60) -> tuple[int, str, str]:
    proc = subprocess.run(
        list(map(str, cmd)),
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    return proc.returncode, proc.stdout, proc.stderr


def contract_tests(root: Path) -> list[TestResult]:
    results: list[TestResult] = []
    for c in ROOT_CONTRACTS:
        path = root / c["path"]
        if not path.exists():
            results.append(TestResult(c["name"], "FAIL", f"Dosya yok: {path}"))
            continue
        text = read_text(path)
        missing = [needle for needle in c["must"] if needle not in text]
        if missing:
            results.append(TestResult(c["name"], "FAIL", "Eksik izler: " + ", ".join(missing)))
        else:
            results.append(TestResult(c["name"], "PASS", c["path"]))
    return results


def recursive_json_text(path: Path) -> str:
    try:
        obj = json.loads(read_text(path))
    except Exception:
        return read_text(path)
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def require_patterns(name: str, text: str, patterns: Iterable[str]) -> TestResult:
    missing = [p for p in patterns if not re.search(p, text, flags=re.IGNORECASE | re.MULTILINE)]
    if missing:
        return TestResult(name, "FAIL", "Eksik desenler: " + ", ".join(missing))
    return TestResult(name, "PASS")


def compiler_ast_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_ast_contract.uxb"
    ast_json = out_dir / "hamle4_ast.json"
    cmd = [exe, "ast", src, "--ast-json-out", ast_json]
    code, stdout, stderr = run_cmd(cmd, root)
    if code != 0:
        return TestResult("AST JSON zincir testi", "FAIL", f"exit={code}\nSTDOUT={stdout}\nSTDERR={stderr}")
    if not ast_json.exists():
        return TestResult("AST JSON zincir testi", "FAIL", f"AST JSON uretilmedi: {ast_json}")
    text = recursive_json_text(ast_json)
    return require_patterns(
        "AST JSON zincir testi",
        text,
        [r"CALL_EXPR", r"FIELD_EXPR|MEMBER_EXPR", r"left", r"method", r"child"],
    )


def compiler_runtime_ok_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_runtime_ok.uxb"
    stdout_file = out_dir / "hamle4_runtime_ok.stdout.txt"
    report = out_dir / "hamle4_runtime_ok.report.json"
    cmd = [exe, "int", src, "--execmem", "--stdout-out", stdout_file, "--run-report-json-out", report]
    code, stdout, stderr = run_cmd(cmd, root)
    if code != 0:
        return TestResult("Runtime zincir OK testi", "FAIL", f"exit={code}\nSTDOUT={stdout}\nSTDERR={stderr}")
    actual_text = read_text(stdout_file) if stdout_file.exists() else stdout
    expected_text = read_text(EXPECTED_DIR / "hamle4_chain_runtime_ok.expected.txt")
    if normalize_lines(actual_text) != normalize_lines(expected_text):
        return TestResult(
            "Runtime zincir OK testi",
            "FAIL",
            "Beklenen=" + repr(normalize_lines(expected_text)) + " Gelen=" + repr(normalize_lines(actual_text)),
        )
    return TestResult("Runtime zincir OK testi", "PASS")


def compiler_runtime_error_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_error_null_receiver.uxb"
    stdout_file = out_dir / "hamle4_error.stdout.txt"
    stderr_file = out_dir / "hamle4_error.stderr.txt"
    report = out_dir / "hamle4_error.report.json"
    cmd = [exe, "int", src, "--execmem", "--stdout-out", stdout_file, "--stderr-out", stderr_file, "--run-report-json-out", report]
    code, stdout, stderr = run_cmd(cmd, root)
    combined = "\n".join([
        stdout,
        stderr,
        read_text(stdout_file) if stdout_file.exists() else "",
        read_text(stderr_file) if stderr_file.exists() else "",
        read_text(report) if report.exists() else "",
    ])
    # Bu test basarisiz programin kontrollu hata vermesini ister. Sessiz PASS tehlikelidir.
    if code == 0 and not re.search(r"null|empty|receiver|object|hata|error|runtime", combined, re.I):
        return TestResult("Runtime null receiver hata testi", "FAIL", "Program sessiz basarili gorundu; null receiver yakalanmadi.")
    if re.search(r"segmentation|access violation|crash|traceback", combined, re.I):
        return TestResult("Runtime null receiver hata testi", "FAIL", "Kontrollu hata yerine crash izi var: " + combined[-800:])
    if not re.search(r"null|empty|receiver|object|hata|error|runtime", combined, re.I):
        return TestResult("Runtime null receiver hata testi", "FAIL", "Anlamli hata metni bulunamadi: " + combined[-800:])
    return TestResult("Runtime null receiver hata testi", "PASS")


def compiler_recursion_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_recursion.uxb"
    stdout_file = out_dir / "hamle4_recursion.stdout.txt"
    report = out_dir / "hamle4_recursion.report.json"
    cmd = [exe, "int", src, "--execmem", "--stdout-out", stdout_file, "--run-report-json-out", report]
    code, stdout, stderr = run_cmd(cmd, root)
    if code != 0:
        return TestResult("Runtime recursion + chain testi", "FAIL", f"exit={code}\nSTDOUT={stdout}\nSTDERR={stderr}")
    actual_text = read_text(stdout_file) if stdout_file.exists() else stdout
    expected_text = read_text(EXPECTED_DIR / "hamle4_chain_recursion.expected.txt")
    if normalize_lines(actual_text) != normalize_lines(expected_text):
        return TestResult(
            "Runtime recursion + chain testi",
            "FAIL",
            "Beklenen=" + repr(normalize_lines(expected_text)) + " Gelen=" + repr(normalize_lines(actual_text)),
        )
    return TestResult("Runtime recursion + chain testi", "PASS")


def compiler_mir_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_mir_contract.uxb"
    mir_json = out_dir / "hamle4_mir.json"
    verify_json = out_dir / "hamle4_mir_verify.json"
    cmd = [exe, "mir", src, "--mir-verify", "--mir-json-out", mir_json, "--mir-verify-json-out", verify_json]
    code, stdout, stderr = run_cmd(cmd, root)
    if code != 0:
        return TestResult("MIR METHOD_CALL/FIELD_GET testi", "FAIL", f"exit={code}\nSTDOUT={stdout}\nSTDERR={stderr}")
    if not mir_json.exists():
        return TestResult("MIR METHOD_CALL/FIELD_GET testi", "FAIL", f"MIR JSON uretilmedi: {mir_json}")
    text = recursive_json_text(mir_json)
    return require_patterns(
        "MIR METHOD_CALL/FIELD_GET testi",
        text,
        [r"METHOD_CALL", r"FIELD_GET|LOAD_FIELD", r"receiver|__METHOD_CALL__"],
    )


def compiler_x64_test(root: Path, exe: Path, out_dir: Path) -> TestResult:
    src = TEST_DIR / "hamle4_chain_x64_contract.uxb"
    asm_out = out_dir / "hamle4_chain_x64.asm"
    report = out_dir / "hamle4_chain_x64.report.json"
    cmd = [exe, "x64", src, "--x64-mode=BOTH", "--emit-x64-nasm", "--emit-x64-nasm-out", asm_out, "--backend-report-json-out", report]
    code, stdout, stderr = run_cmd(cmd, root, timeout=90)
    combined = "\n".join([stdout, stderr, read_text(report) if report.exists() else "", read_text(asm_out) if asm_out.exists() else ""])
    if code != 0:
        return TestResult("x64 zincir codegen testi", "FAIL", f"exit={code}\n" + combined[-1500:])
    if not asm_out.exists():
        return TestResult("x64 zincir codegen testi", "FAIL", f"ASM uretilmedi: {asm_out}")
    if re.search(r"unsupported|pending|not implemented|TODO|FIXME", combined, re.I):
        return TestResult("x64 zincir codegen testi", "FAIL", "Unsupported/pending izi bulundu: " + combined[-1500:])
    return TestResult("x64 zincir codegen testi", "PASS")


def compiler_tests(root: Path, exe: Path, out_dir: Path) -> list[TestResult]:
    out_dir.mkdir(parents=True, exist_ok=True)
    tests = [
        compiler_ast_test,
        compiler_runtime_ok_test,
        compiler_runtime_error_test,
        compiler_recursion_test,
        compiler_mir_test,
        compiler_x64_test,
    ]
    results: list[TestResult] = []
    for t in tests:
        try:
            results.append(t(root, exe, out_dir))
        except subprocess.TimeoutExpired:
            results.append(TestResult(t.__name__, "FAIL", "Zaman asimi"))
        except Exception as exc:
            results.append(TestResult(t.__name__, "FAIL", f"Runner istisnasi: {exc}"))
    return results


def print_results(results: list[TestResult]) -> None:
    width = max(10, *(len(r.name) for r in results)) if results else 10
    for r in results:
        print(f"[{r.status:4}] {r.name:<{width}} {r.detail}")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="uXBasic Hamle-4 chain regression runner")
    parser.add_argument("--root", default=".", help="uXBasic kaynak kok klasoru")
    parser.add_argument("--uxb", default=None, help="uxb/uxbasic executable yolu")
    parser.add_argument("--require-compiler", action="store_true", help="Derleyici bulunamazsa SKIP degil FAIL ver")
    parser.add_argument("--out", default="reports/hamle4_chain", help="Cikti klasoru")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    out_dir = (root / args.out).resolve() if not Path(args.out).is_absolute() else Path(args.out).resolve()

    results = contract_tests(root)

    exe = find_compiler(root, args.uxb)
    if exe is None:
        status = "FAIL" if args.require_compiler else "SKIP"
        results.append(TestResult("Derleyici/exe bulunmasi", status, "--uxb ile uxb.exe yolunu ver veya bin/uxb.exe koy."))
    else:
        results.append(TestResult("Derleyici/exe bulunmasi", "PASS", str(exe)))
        results.extend(compiler_tests(root, exe, out_dir))

    print_results(results)
    fail_count = sum(1 for r in results if r.status == "FAIL")
    skip_count = sum(1 for r in results if r.status == "SKIP")
    pass_count = sum(1 for r in results if r.status == "PASS")
    print(f"\nOZET: PASS={pass_count} FAIL={fail_count} SKIP={skip_count}")
    return 1 if fail_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
