#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HAMLE-1 zincirli nesne/metot parser testi.

Kullanım 1 - sadece yama kaynak kontrolü:
    python tools/tests/test_hamle1_chain_ast.py --source-root .

Kullanım 2 - derleyici ile parse-only AST JSON üretip kontrol:
    python tools/tests/test_hamle1_chain_ast.py --source-root . --compiler build/uxbasic.exe

Beklenen parser sözleşmesi:
    obj.child.method()      -> CALL_EXPR value=obj.child.method, left=FIELD_EXPR(obj.child)
    factory().method()      -> CALL_EXPR value=factory.method,   left=CALL_EXPR(factory)
    obj.method().next()     -> CALL_EXPR value=obj.method.next,  left=CALL_EXPR(obj.method)
    a.b.c()                 -> CALL_EXPR value=a.b.c,            left=FIELD_EXPR(a.b)
    other.x.y()             -> CALL_EXPR value=other.x.y,        left=FIELD_EXPR(other.x)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def ok(msg: str) -> None:
    print(f"OK: {msg}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def static_source_checks(source_root: Path) -> None:
    parser_expr = source_root / "src" / "parser" / "parser" / "parser_expr.fbs"
    if not parser_expr.exists():
        # Paket içinden çalıştırıldığında patched/src/... altında olabilir.
        parser_expr = source_root / "patched" / "src" / "parser" / "parser" / "parser_expr.fbs"
    if not parser_expr.exists():
        fail("parser_expr.fbs bulunamadı")

    text = read_text(parser_expr)
    required = [
        "Private Function ParseExprLegacyPath",
        "dottedCall = MakeNodeFromToken(ps, \"CALL_EXPR\", dottedCallName, \".\", memberTok)",
        "ASTSetLeft ps.ast, dottedCall, baseExpr",
        "fieldNode = MakeNodeFromToken(ps, \"FIELD_EXPR\", memberTok.lexeme, \".\", memberTok)",
        "ASTSetLeft ps.ast, fieldNode, baseExpr",
    ]
    for needle in required:
        if needle not in text:
            fail(f"kaynakta beklenen parça yok: {needle}")
    if "method call base must be identifier-like" in text:
        fail("eski kısıt hâlâ duruyor: method call base must be identifier-like")
    ok("parser_expr.fbs statik yama kontrolünden geçti")


def walk(node: Any) -> Iterable[dict[str, Any]]:
    if isinstance(node, dict):
        yield node
        left = node.get("left")
        if isinstance(left, dict):
            yield from walk(left)
        right = node.get("right")
        if isinstance(right, dict):
            yield from walk(right)
        for child in node.get("children") or []:
            yield from walk(child)
    elif isinstance(node, list):
        for item in node:
            yield from walk(item)


def find_call(nodes: list[dict[str, Any]], value: str) -> dict[str, Any]:
    matches = [n for n in nodes if n.get("kind") == "CALL_EXPR" and n.get("value") == value]
    if not matches:
        fail(f"CALL_EXPR bulunamadı: {value}")
    return matches[0]


def assert_kind_value(node: Any, kind: str, value: str, label: str) -> dict[str, Any]:
    if not isinstance(node, dict):
        fail(f"{label}: node yok")
    if node.get("kind") != kind or node.get("value") != value:
        fail(f"{label}: beklenen {kind}/{value}, gelen {node.get('kind')}/{node.get('value')}")
    return node


def validate_ast_json(ast_json: Path) -> None:
    data = json.loads(read_text(ast_json))
    nodes = list(walk(data))

    call = find_call(nodes, "obj.child.method")
    recv = assert_kind_value(call.get("left"), "FIELD_EXPR", "child", "obj.child.method receiver")
    assert_kind_value(recv.get("left"), "IDENT", "obj", "obj.child.method receiver root")

    call = find_call(nodes, "factory.method")
    assert_kind_value(call.get("left"), "CALL_EXPR", "factory", "factory().method receiver")

    call = find_call(nodes, "obj.method.next")
    recv = assert_kind_value(call.get("left"), "CALL_EXPR", "obj.method", "obj.method().next receiver")
    assert_kind_value(recv.get("left"), "IDENT", "obj", "obj.method receiver root")

    call = find_call(nodes, "a.b.c")
    recv = assert_kind_value(call.get("left"), "FIELD_EXPR", "b", "a.b.c receiver")
    assert_kind_value(recv.get("left"), "IDENT", "a", "a.b.c receiver root")

    call = find_call(nodes, "other.x.y")
    recv = assert_kind_value(call.get("left"), "FIELD_EXPR", "x", "other.x.y receiver")
    assert_kind_value(recv.get("left"), "IDENT", "other", "other.x.y receiver root")

    call = find_call(nodes, "f")
    children = call.get("children") or []
    if not any(isinstance(ch, dict) and ch.get("kind") == "CALL_EXPR" and ch.get("value") == "g" for ch in children):
        fail("f(g(1)) iç içe argüman CALL_EXPR(g) olarak korunmadı")

    ok(f"AST JSON zincir sözleşmesi doğrulandı: {ast_json}")


def run_compiler_parse_only(source_root: Path, compiler: Path) -> Path:
    test_file = source_root / "tests" / "parser" / "hamle1_chain_postfix.uxb"
    if not test_file.exists():
        test_file = source_root / "uxbasic_hamle1_chain_patch" / "tests" / "parser" / "hamle1_chain_postfix.uxb"
    if not test_file.exists():
        fail("hamle1_chain_postfix.uxb bulunamadı")

    out_dir = source_root / "reports" / "parser"
    out_dir.mkdir(parents=True, exist_ok=True)
    ast_out = out_dir / "hamle1_chain_postfix.ast.json"

    cmd = [
        str(compiler),
        "--source", str(test_file),
        "--parse-only",
        "--ast-json-out", str(ast_out),
    ]
    print("RUN:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=source_root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(result.stdout)
    if result.returncode != 0:
        fail(f"derleyici parse-only başarısız: exit={result.returncode}")
    if not ast_out.exists():
        fail(f"AST JSON üretilmedi: {ast_out}")
    return ast_out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", default=".", help="uXBasic kaynak kökü veya yama paket kökü")
    ap.add_argument("--compiler", default="", help="uxbasic.exe yolu; verilmezse sadece statik kaynak kontrolü yapılır")
    ap.add_argument("--ast-json", default="", help="önceden üretilmiş AST JSON dosyasını doğrula")
    args = ap.parse_args()

    source_root = Path(args.source_root).resolve()
    static_source_checks(source_root)

    if args.ast_json:
        validate_ast_json(Path(args.ast_json).resolve())
        return

    if args.compiler:
        ast_out = run_compiler_parse_only(source_root, Path(args.compiler).resolve())
        validate_ast_json(ast_out)
    else:
        ok("derleyici verilmedi; parse-only AST JSON testi atlandı")


if __name__ == "__main__":
    main()
