#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hamle-3 statik yama kontrolü.
Derleyici verilirse sadece komut örneği gösterir; asıl kontrol kaynak dosya sözleşmesidir.
"""
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[2]

def must_contain(path: Path, needle: str) -> None:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if needle not in text:
        raise AssertionError(f"Eksik işaret: {needle!r} dosya={path}")

def main() -> int:
    ap = argparse.ArgumentParser(description="uXBasic Hamle-3 MIR/x64 chain patch statik kontrol")
    ap.add_argument("--compiler", default="", help="İsteğe bağlı uxbasic derleyici yolu")
    ns = ap.parse_args()

    must_contain(ROOT / "patched/src/semantic/mir_model.fbs", "Const MIR_OP_METHOD_CALL")
    must_contain(ROOT / "patched/src/semantic/mir_lower_expr.fbs", "MIRAppendMethodCallInstruction")
    must_contain(ROOT / "patched/src/semantic/mir_lower_expr.fbs", "MIR_OP_METHOD_CALL")
    must_contain(ROOT / "patched/src/semantic/mir_lower_stmt.fbs", "MIRAppendMethodCallInstruction")
    must_contain(ROOT / "patched/src/codegen/x64/code_generator.fbs", "X64TryResolveReceiverExprType")
    must_contain(ROOT / "patched/src/codegen/x64/code_generator.fbs", "methodReceiverNodeIdx")
    must_contain(ROOT / "patched/src/codegen/x64/mir_x64_field_synthetic.fbs", "MIRX64EmitMethodCallSynthetic")
    must_contain(ROOT / "patched/src/codegen/x64/mir_x64_codegen.fbs", 'Case "METHOD_CALL"')

    test_src = ROOT / "tests/mir/hamle3_chain_mir_x64.uxb"
    for snippet in ["obj.child.method()", "factory().method()", "obj.method().child.next()", "a.child.method()"]:
        must_contain(test_src, snippet)

    print("PASS: Hamle-3 MIR/x64 zincir yama sözleşmesi kaynakta göründü.")
    if ns.compiler:
        print("NOT: Derleyici entegrasyon komutu projeye göre değişebilir. Örnek test kaynağı:")
        print(test_src)
        print("MIR JSON ve x64 çıktı üretiminde METHOD_CALL / receiver argümanı aranmalıdır.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
