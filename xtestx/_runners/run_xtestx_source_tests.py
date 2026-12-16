#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Temiz xtestx manifestine göre uXBasic kaynak testlerini çalıştırır."""
from __future__ import annotations
import argparse, csv, json, os, subprocess, sys, time
from pathlib import Path


LINUX_SOURCES = {
    "adim08/positive/adim08_call_dll.bas": "platform/linux/wait.bas",
    "adim15/positive/adim15_call_dll_beep.bas": "platform/linux/bell.bas",
    "adim36_full_surface/positive/32_winapi_messagebox_decl.bas": "platform/linux/api.bas",
}


def q(s: str) -> str:
    return '"' + s.replace('"', '\\"') + '"'


def find_uxb(root: Path, explicit: str = "") -> Path:
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    candidates += [
        root / "compiler" / "wrappers" / "uxb_main_wrapper_64.exe",
        root / "compiler" / "wrappers" / "uxb_main_wrapper.exe",
        root / "bin" / "uxb.exe",
        root / "uxb.exe",
    ]
    for c in candidates:
        if c.exists():
            return c.resolve()
    raise SystemExit("UXB executable bulunamadi. --uxb ile yol ver veya wrapper/bin kontrol et.")


def load_manifest(tests_dir: Path):
    p = tests_dir / "_meta" / "active_tests.json"
    if not p.exists():
        raise SystemExit(f"Manifest bulunamadi: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)


def command_for_phase(uxb: Path, source: Path, phase: str, outdir: Path, target: str = ""):
    s = str(source)
    if phase in {"lex", "preprocess"}:
        return [str(uxb), s,
                "--tokens-json-out", str(outdir / "tokens.json"),
                "--lexer-diagnostics-json-out", str(outdir / "lexer_diagnostics.json"),
                "--preprocessed-out", str(outdir / "preprocessed.uxb")]
    if phase == "ast":
        return [str(uxb), s,
                "--ast-json-out", str(outdir / "ast.json"),
                "--parser-diagnostics-json-out", str(outdir / "parser_diagnostics.json")]
    if phase == "sem":
        return [str(uxb), s,
                "--semantic",
                "--symbol-table-json-out", str(outdir / "symbol_table.json"),
                "--type-table-json-out", str(outdir / "type_table.json"),
                "--semantic-diagnostics-json-out", str(outdir / "semantic_diagnostics.json")]
    if phase == "int_ast":
        return [str(uxb), s,
                "--execmem", "--interpreter-backend", "AST", "--console-mode", "CAPTURE",
                "--program-output-out", str(outdir / "stdout.txt"),
                "--program-output-json-out", str(outdir / "output.json"),
                "--artifact-report-json-out", str(outdir / "run_report.json")]
    if phase == "int_mir":
        return [str(uxb), s,
                "--execmem", "--interpreter-backend", "MIR", "--console-mode", "CAPTURE",
                "--program-output-out", str(outdir / "stdout.txt"),
                "--program-output-json-out", str(outdir / "output.json"),
                "--artifact-report-json-out", str(outdir / "run_report.json")]
    if phase == "target_gate":
        target_key = (target or "").strip().lower()
        common = [str(uxb), s, "--backend-report-json-out", str(outdir / "backend_report.json")]
        if target_key == "js":
            return common + ["--target", "js", "--emit-js", "--js-out", str(outdir / "program.js")]
        if target_key == "wasm":
            return common + ["--target", "wasm", "--emit-wat", "--wat-out", str(outdir / "program.wat")]
        if target_key == "browser":
            return common + ["--target", "browser", "--emit-browser", "--html-out", str(outdir / "index.html")]
        if target_key in {"native", "native_backend", "x64"}:
            return common + ["--target", "x64", "--emit-x64-nasm", "--emit-x64-nasm-out", str(outdir / "program.asm")]
        raise ValueError(f"target_gate icin bilinmeyen hedef: {target}")
    raise ValueError(f"Bilinmeyen faz: {phase}")


if __package__:
    from .uxb_runner_status import output_text, process_failure
else:
    from uxb_runner_status import output_text, process_failure


def run_one(cmd, cwd: Path, timeout: int):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=str(cwd), text=True, capture_output=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr, time.time() - t0, ""
    except subprocess.TimeoutExpired as e:
        return 124, output_text(e.stdout), output_text(e.stderr), time.time() - t0, "TIMEOUT"
    except Exception as e:
        return 125, "", str(e), time.time() - t0, "RUNNER_ERROR"


def main():
    ap = argparse.ArgumentParser(description="xtestx manifestine göre uXBasic source test runner")
    ap.add_argument("--root", default=".", help="Proje kökü")
    ap.add_argument("--tests", default="xtestx", help="Temiz test klasörü: xtestx veya tests")
    ap.add_argument("--uxb", default="", help="uxb exe/wrapper yolu")
    ap.add_argument("--only", default="", help="Kaynak path içinde filtre")
    ap.add_argument("--phase", default="", help="Sadece belirtilen fazı koş: ast,sem,int_ast,...")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--include-target-gates", action="store_true")
    ap.add_argument("--host-profile", choices=("linux", "original"),
                    default="linux" if sys.platform.startswith("linux") else "original",
                    help="Linux için yerel .so örnekleri veya özgün kaynaklar")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    tests_dir = (root / args.tests).resolve()
    uxb = find_uxb(root, args.uxb)
    active = load_manifest(tests_dir)

    stamp = time.strftime("%Y%m%d_%H%M%S")
    report_dir = root / "reports" / "xtestx" / stamp
    ensure_dir(report_dir)
    rows = []
    total = passed = failed = skipped = 0

    for rec in active:
        rel = rec["new_path"]
        effective = LINUX_SOURCES.get(rel, rel) if args.host_profile == "linux" else rel
        src = tests_dir / effective
        if not src.exists():
            rows.append({"source": rel, "phase": "ALL", "polarity": rec.get("polarity", ""), "rc": 127, "status": "FAIL_MISSING_SOURCE", "duration_sec": 0, "log": "", "note": "source missing"})
            failed += 1; total += 1
            continue
        if args.only and args.only.lower() not in rel.lower():
            continue
        phases = list(rec.get("expected_phases") or [])
        if args.phase:
            phases = [p for p in phases if p == args.phase]
        if not phases:
            skipped += 1
            continue
        if rec.get("target") in {"js", "wasm"} and not args.include_target_gates:
            # Browser/WASM pozitif testler parse+semantic ile sınanır; int/native zorlanmaz.
            phases = [p for p in phases if p in {"ast", "sem", "preprocess", "lex"}]
        for phase in phases:
            total += 1
            case_dir = report_dir / rel.replace("\\", "/").replace("/", "__") / phase
            ensure_dir(case_dir)
            cmd = command_for_phase(uxb, src, phase, case_dir, rec.get("target", ""))
            rc, out, err, dur, note = run_one(cmd, root, args.timeout)
            (case_dir / "stdout.txt").write_text(out or "", encoding="utf-8", errors="replace")
            (case_dir / "stderr.txt").write_text(err or "", encoding="utf-8", errors="replace")
            (case_dir / "command.txt").write_text(" ".join(q(x) for x in cmd), encoding="utf-8")
            polarity = rec.get("polarity", "positive")
            status = process_failure(rc)
            if not status and polarity == "negative":
                status = "PASS_NEGATIVE" if rc != 0 else "FAIL_NEGATIVE_PASSED"
            elif not status:
                status = "PASS" if rc == 0 else "FAIL"
            if status.startswith("PASS"):
                passed += 1
            else:
                failed += 1
            rows.append({
                "source": rel,
                "suite": rec.get("suite", ""),
                "phase": phase,
                "polarity": polarity,
                "target": rec.get("target", ""),
                "rc": rc,
                "status": status,
                "duration_sec": f"{dur:.3f}",
                "log": str(case_dir.relative_to(root)),
                "note": note if effective == rel else f"{effective} {note}".strip(),
            })
        if args.limit and total >= args.limit:
            break

    csv_path = report_dir / "xtestx_results.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        fields = ["source", "suite", "phase", "polarity", "target", "rc", "status", "duration_sec", "log", "note"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)

    summary = {
        "schema": "uxb-xtestx-run-summary-1",
        "uxb": str(uxb),
        "tests": str(tests_dir),
        "host_profile": args.host_profile,
        "report_dir": str(report_dir),
        "total_steps": total,
        "pass_count": passed,
        "fail_count": failed,
        "skipped_records": skipped,
        "status": "PASS" if failed == 0 and total > 0 else "FAIL",
    }
    (report_dir / "xtestx_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    md = "# xtestx koşu özeti\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in summary.items()) + "\n"
    (report_dir / "xtestx_summary.md").write_text(md, encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
