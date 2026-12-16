#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hamle-2 runtime zincir yama kontrolu.

Kullanim:
  python tools/tests/test_hamle2_runtime_chain_patch.py --root .

Bu test derleyici calistirmaz; kaynakta Hamle-2 sozlesmesinin yerlestigini kontrol eder.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import sys

REQUIRED_CALL_HELPERS = [
    "ExecMethodLeafName",
    "ExecResolveReceiverExpr",
    "ExecResolveReceiverMethodRoutineIndex",
    "ExecTryEvalReceiverMethodCall",
    "ExecTryResolveRuntimeClassByObjectAddr",
    "ExecTryResolveBinaryReceiver",
]

REQUIRED_MEM_SNIPPETS = [
    "receiverMethodRv = ExecTryEvalReceiverMethodCall",
    "If receiverMethodRv >= 0 Then Return receiverMethodRv",
    "Return ExecEvalMethodCall(ps, es, callName, callNodeIdx, expectValue, valueOut, errText)",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ns = ap.parse_args()
    root = Path(ns.root)
    call_file = root / "src" / "runtime" / "exec" / "exec_call_dispatch_helpers.fbs"
    mem_file = root / "src" / "runtime" / "memory_exec.fbs"
    if not call_file.exists():
        print(f"YOK: {call_file}", file=sys.stderr)
        return 2
    if not mem_file.exists():
        print(f"YOK: {mem_file}", file=sys.stderr)
        return 2
    call_text = call_file.read_text(encoding="utf-8", errors="replace")
    mem_text = mem_file.read_text(encoding="utf-8", errors="replace")
    missing = []
    for s in REQUIRED_CALL_HELPERS:
        if s not in call_text:
            missing.append(f"call_helpers:{s}")
    for s in REQUIRED_MEM_SNIPPETS:
        if s not in mem_text:
            missing.append(f"memory_exec:{s}")
    if missing:
        print("Hamle-2 eksik sozlesme:")
        for m in missing:
            print(" -", m)
        return 1
    print("PASS: Hamle-2 runtime zincir yama sozlesmesi kaynakta gorundu.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
