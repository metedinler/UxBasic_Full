#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_xtestx_expected_tests.py

uXBasic için beklenen-değer karşılaştırmalı test runner.
Bu runner, xtestx/generated_expected_surface/_expected/expected_manifest.json dosyasını okur,
her kaynak dosyayı çalıştırır, stdout / rc / beklenen diagnostik durumunu karşılaştırır ve tablo raporlar.
"""
from __future__ import annotations
import argparse, csv, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")

def norm_text(s: str) -> list[str]:
    s = ANSI_RE.sub("", s or "")
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    lines = []
    for line in s.split("\n"):
        line = line.strip()
        if not line:
            continue
        # uXBasic wrapper bazen INFO/diagnostic gürültüsü verebilir; program output dosyası varsa zaten temizdir.
        if line.startswith(("INFO:", "OK:", "WARN:", "HATA:", "ERROR:")):
            continue
        lines.append(line)
    return lines

def find_uxb(root: Path, explicit: str = "") -> Path:
    cands=[]
    if explicit:
        cands.append(Path(explicit))
    # FIX8B: yamalı ana build çıktısı önce denenir. Wrapper legacy/fallback olarak kalır.
    cands += [
        root/'bin'/'uxb.exe',
        root/'uxb.exe',
        root/'compiler'/'wrappers'/'uxb_main_wrapper_64.exe',
        root/'compiler'/'wrappers'/'uxb_main_wrapper.exe',
    ]
    for c in cands:
        if c.exists():
            return c.resolve()
    raise SystemExit('uXBasic executable bulunamadi. --uxb ile yol ver.')

def load_manifest(tests_dir: Path, manifest_path: str):
    p = Path(manifest_path) if manifest_path else tests_dir/'generated_expected_surface'/'_expected'/'expected_manifest.json'
    if not p.is_absolute(): p = tests_dir / p
    if not p.exists(): raise SystemExit(f'Beklenen test manifesti yok: {p}')
    data=json.loads(p.read_text(encoding='utf-8'))
    return data.get('tests', data if isinstance(data, list) else [])

def command_for(uxb: Path, src: Path, spec: dict, case_dir: Path, backend: str):
    phase = spec.get('phase','run')
    # Program çıktısını dosyaya almayı dene. CLI bu anahtarları tanımıyorsa fallback normal stdout karşılaştırılır.
    if phase in {'run','int_ast'}:
        return [str(uxb), str(src), '--execmem', '--interpreter-backend', backend, '--console-mode', 'CAPTURE', '--program-output-out', str(case_dir/'program_stdout.txt'), '--program-output-json-out', str(case_dir/'program_output.json'), '--artifact-report-json-out', str(case_dir/'run_report.json')]
    if phase in {'sem','sem_or_compile'}:
        return [str(uxb), str(src), '--semantic', '--semantic-diagnostics-json-out', str(case_dir/'semantic_diagnostics.json')]
    if phase == 'ast':
        return [str(uxb), str(src), '--ast-json-out', str(case_dir/'ast.json'), '--parser-diagnostics-json-out', str(case_dir/'parser_diagnostics.json')]
    if phase == 'preprocess':
        return [str(uxb), str(src), '--preprocessed-out', str(case_dir/'preprocessed.uxb')]
    return [str(uxb), str(src)]

if __package__:
    from .uxb_runner_status import output_text, process_failure
else:
    from uxb_runner_status import output_text, process_failure


def run_cmd(cmd, cwd: Path, timeout: int):
    t0=time.time()
    try:
        p=subprocess.run(cmd, cwd=str(cwd), text=True, capture_output=True, timeout=timeout)
        return p.returncode, p.stdout or '', p.stderr or '', time.time()-t0, ''
    except subprocess.TimeoutExpired as e:
        return 124, output_text(e.stdout), output_text(e.stderr), time.time()-t0, 'TIMEOUT'
    except Exception as e:
        return 125, '', str(e), time.time()-t0, 'RUNNER_ERROR'

def compare(spec, rc, stdout_lines):
    failure = process_failure(rc)
    if failure:
        return failure, f'Çalıştırma başarısız (rc={rc})'
    kind=spec.get('kind','positive')
    compare=spec.get('compare','exact_lines')
    expected_rc=spec.get('expected_rc',0)
    exp_lines=[str(x) for x in spec.get('expected_stdout_lines',[]) if str(x)!='']
    contains=[str(x) for x in spec.get('expected_stdout_contains',[]) if str(x)!='']
    if kind == 'negative' or compare == 'rc_nonzero' or expected_rc == 'nonzero':
        if rc != 0:
            return 'PASS_NEGATIVE', ''
        return 'FAIL_NEGATIVE_PASSED', 'Negatif test hata vermeliydi ama rc=0 geldi.'
    if expected_rc != 'any' and rc != int(expected_rc):
        return 'FAIL_RC', f'Beklenen rc={expected_rc}, gelen rc={rc}'
    joined='\n'.join(stdout_lines)
    missing=[x for x in contains if x not in joined]
    if missing:
        return 'FAIL_CONTAINS', 'Eksik stdout parçaları: ' + ', '.join(missing[:8])
    if compare == 'exact_lines':
        if stdout_lines != exp_lines:
            maxn=max(len(stdout_lines), len(exp_lines))
            diffs=[]
            for i in range(maxn):
                a=exp_lines[i] if i < len(exp_lines) else '<YOK>'
                b=stdout_lines[i] if i < len(stdout_lines) else '<YOK>'
                if a != b:
                    diffs.append(f'satır {i+1}: beklenen={a!r}, gelen={b!r}')
                if len(diffs)>=8: break
            return 'FAIL_STDOUT', '; '.join(diffs)
    return 'PASS', ''

def execute_spec(index: int, spec: dict, tests_dir: Path, root: Path, uxb: Path,
                 report_dir: Path, backend: str, timeout: int, keep_info_lines: bool):
    sid=spec.get('id',''); source=spec.get('source','')
    src=tests_dir/source
    if not src.exists():
        row={'id':sid,'source':source,'kind':spec.get('kind',''),'phase':spec.get('phase',''),'status':'FAIL_MISSING_SOURCE','rc':127,'expected_count':len(spec.get('expected_stdout_lines',[])),'actual_count':0,'duration_sec':'0','detail':'source yok','log':''}
        return index, row

    case_dir=report_dir/sid[:120]; case_dir.mkdir(parents=True, exist_ok=True)
    cmd=command_for(uxb, src, spec, case_dir, backend)
    (case_dir/'command.txt').write_text(' '.join('"'+c.replace('"','\\"')+'"' for c in cmd), encoding='utf-8')
    rc,out,err,dur,note=run_cmd(cmd, root, timeout)
    (case_dir/'stdout_raw.txt').write_text(out, encoding='utf-8', errors='replace')
    (case_dir/'stderr_raw.txt').write_text(err, encoding='utf-8', errors='replace')
    program_file=case_dir/'program_stdout.txt'
    raw = program_file.read_text(encoding='utf-8', errors='replace') if program_file.exists() else out
    stdout_lines=norm_text(raw) if not keep_info_lines else [x.strip() for x in raw.replace('\r\n','\n').split('\n') if x.strip()]
    (case_dir/'stdout_normalized.txt').write_text('\n'.join(stdout_lines)+'\n', encoding='utf-8')
    status,detail=compare(spec, rc, stdout_lines)
    row={'id':sid,'source':source,'kind':spec.get('kind',''),'phase':spec.get('phase',''),'status':status,'rc':rc,'expected_count':len(spec.get('expected_stdout_lines',[])),'actual_count':len(stdout_lines),'duration_sec':f'{dur:.3f}','detail':detail or note,'log':str(case_dir.relative_to(root))}
    return index, row

def main():
    ap=argparse.ArgumentParser(description='uXBasic xtestx beklenen değer runner')
    ap.add_argument('--root', default='.', help='Proje kökü')
    ap.add_argument('--tests', default='xtestx', help='xtestx veya tests klasörü')
    ap.add_argument('--manifest', default='', help='Beklenen manifest yolu')
    ap.add_argument('--uxb', default='', help='uxb exe/wrapper yolu')
    ap.add_argument('--backend', default='AST', choices=['AST','MIR'])
    ap.add_argument('--only', default='', help='source/id içinde filtre')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--timeout', type=int, default=45)
    ap.add_argument('--jobs', type=int, default=1, help='Paralel test sureci sayisi')
    ap.add_argument('--keep-info-lines', action='store_true')
    args=ap.parse_args()
    root=Path(args.root).resolve(); tests_dir=(root/args.tests).resolve(); uxb=find_uxb(root,args.uxb)
    specs=load_manifest(tests_dir,args.manifest)
    stamp=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    report_dir=root/'reports'/'xtestx_expected'/stamp; report_dir.mkdir(parents=True, exist_ok=True)
    selected=[]
    for spec in specs:
        sid=spec.get('id',''); source=spec.get('source','')
        if args.only and args.only.lower() not in (sid+' '+source).lower(): continue
        selected.append(spec)
        if args.limit and len(selected)>=args.limit: break

    jobs=max(1, args.jobs)
    if jobs == 1:
        indexed_rows=[execute_spec(i, spec, tests_dir, root, uxb, report_dir, args.backend, args.timeout, args.keep_info_lines) for i, spec in enumerate(selected)]
    else:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures=[pool.submit(execute_spec, i, spec, tests_dir, root, uxb, report_dir, args.backend, args.timeout, args.keep_info_lines) for i, spec in enumerate(selected)]
            indexed_rows=[future.result() for future in futures]
    rows=[row for _, row in sorted(indexed_rows, key=lambda item: item[0])]
    total=len(rows)
    passed=sum(1 for row in rows if str(row['status']).startswith('PASS'))
    failed=total-passed
    csv_path=report_dir/'expected_results.csv'
    with csv_path.open('w', encoding='utf-8-sig', newline='') as f:
        fields=['id','source','kind','phase','status','rc','expected_count','actual_count','duration_sec','detail','log']
        w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    # Markdown failure table
    fails=[r for r in rows if not str(r['status']).startswith('PASS')]
    md=['# xtestx expected runner raporu','',f'- Toplam: {total}',f'- PASS: {passed}',f'- FAIL: {failed}',f'- Runner: `{uxb}`','', '## Hata tablosu','', '| Durum | Kaynak | Faz | rc | Detay | Log |','|---|---|---:|---:|---|---|']
    for r in fails[:300]:
        detail=str(r['detail']).replace('|','/').replace('\n',' ')[:220]
        md.append(f"| {r['status']} | `{r['source']}` | {r['phase']} | {r['rc']} | {detail} | `{r['log']}` |")
    if len(fails)>300: md.append(f'\n> İlk 300 hata gösterildi. Toplam hata: {len(fails)}')
    (report_dir/'expected_summary.md').write_text('\n'.join(md)+'\n', encoding='utf-8')
    summary={'schema':'uxb-expected-run-summary-1','status':'PASS' if failed==0 and total>0 else 'FAIL','total':total,'pass':passed,'fail':failed,'report_dir':str(report_dir),'results_csv':str(csv_path)}
    (report_dir/'expected_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary['status']=='PASS' else 1
if __name__=='__main__':
    raise SystemExit(main())
