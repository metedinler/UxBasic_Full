"""R2 CLI source-kind, include-path and header-surface acceptance tests."""
from __future__ import annotations
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIX = Path(__file__).parent / "fixtures"

def run(compiler: Path, *args: str):
    env = os.environ.copy()
    env["UXB_NATIVE_RUNTIME_DIR"] = str(ROOT / "bin")
    return subprocess.run([str(compiler), *args], cwd=ROOT, text=True,
                          capture_output=True, env=env, timeout=90)

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: run_tests.py COMPILER", file=sys.stderr)
        return 2
    compiler = Path(sys.argv[1]).resolve()
    rows = []
    def check(name, proc, ok, detail):
        passed = bool(ok)
        rows.append({"name": name, "passed": passed, "exit": proc.returncode,
                     "stdout": proc.stdout, "stderr": proc.stderr, "detail": detail})
        print(("PASS" if passed else "FAIL") + " " + name)

    source = FIX / "app" / "main.uxb"
    include_root = FIX / "headers"
    p = run(compiler, "run", str(source), "--include-path", str(include_root))
    check("include-path/positive", p, p.returncode == 0 and "42" in p.stdout + p.stderr,
          "declared include root resolves api.uxbh")

    p = run(compiler, "run", str(source), "--include-path", str(FIX / "missing"))
    check("include-path/negative", p, p.returncode != 0 and "LEX_INCLUDE_FAILED" in p.stdout + p.stderr,
          "missing declared root remains a first-cause include failure")

    p = run(compiler, "run", str(source), "--source-kind", "bas")
    check("source-kind/mismatch", p, p.returncode != 0 and "CLI_SOURCE_KIND_MISMATCH" in p.stdout + p.stderr,
          "explicit role cannot silently accept another extension")

    p = run(compiler, "run", str(source), "--source-kind", "old")
    check("source-kind/invalid", p, p.returncode != 0 and "CLI_SOURCE_KIND_INVALID" in p.stdout + p.stderr,
          "retired/unknown role is rejected")

    header = FIX / "role" / "api.uxh"
    out = ROOT / "reports" / "r2_cli_surface_20261206" / "acceptance_header.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    p = run(compiler, "--source", str(header), "--source-kind", "uxh",
            "--emit-header-surface-json-out", str(out))
    doc = json.loads(out.read_text(encoding="utf-8")) if out.is_file() else {}
    check("header-surface/positive", p, p.returncode == 0 and
          doc.get("schema") == "uxb.header_surface.v1" and
          doc.get("declaration_count") == 1 and
          "DECLARE FUNCTION API_VALUE() AS I32" in doc.get("declarations", []),
          "header declaration surface is real JSON")

    p = run(compiler, "run", str(FIX / "role" / "main.uxb"),
            "--emit-header-surface-json-out", str(out))
    check("header-surface/negative", p, p.returncode != 0 and
          "UXB_HEADER_SURFACE_REQUIRES_HEADER" in p.stdout + p.stderr,
          "surface option is not a silent no-op for source programs")

    matrix_root = ROOT / "reports" / "r2_cli_surface_20261207" / "matrices_out_dir"
    matrix_root.mkdir(parents=True, exist_ok=True)
    p = run(compiler, "mtx", "--out-dir", str(matrix_root))
    matrix_names = {"surface_backend_matrix.json", "builtin_backend_matrix.json",
                    "type_backend_matrix.json", "library_target_matrix.json",
                    "design_semantics_matrix.json"}
    matrix_files = {f.name for f in matrix_root.rglob("*.json")}
    check("surface-matrices/out-dir", p, p.returncode == 0 and matrix_names.issubset(matrix_files),
          "legacy --out-dir is an explicit output-root alias and writes all five matrices")

    p = run(compiler, "mtx", "--out-dir=" + str(matrix_root / "inline"))
    inline_files = {f.name for f in (matrix_root / "inline").rglob("*.json")}
    check("surface-matrices/out-dir-inline", p, p.returncode == 0 and matrix_names.issubset(inline_files),
          "inline --out-dir=value form uses the same output contract")

    report = ROOT / "reports" / "r2_cli_surface_20261206" / "results.json"
    report.write_text(json.dumps({"schema": "uxb.r2.cli_surface.v1", "checks": rows},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Toplam: {len(rows)} PASS: {sum(r['passed'] for r in rows)} FAIL: {sum(not r['passed'] for r in rows)}")
    return 0 if all(r["passed"] for r in rows) else 1

if __name__ == "__main__":
    raise SystemExit(main())
