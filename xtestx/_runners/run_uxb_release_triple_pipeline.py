#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_uxb_release_triple_pipeline.py

uXBasic release üçlü hat runner'ı.
Aynı test kaynağından üç ayrı ürün hattı üretir:
  1) JSON/log/interpreter hattı
  2) x64/NASM/EXE hattı
  3) WAT/WASM/JS/HTML/browser hattı

Kök: uxb klasörü altından çalışır.
"""
from __future__ import annotations
import argparse, csv, json, os, re, shutil, subprocess, sys, time, webbrowser
from pathlib import Path
from typing import Any

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def norm_lines(text: str) -> list[str]:
    text = ANSI_RE.sub("", text or "").replace("\r\n", "\n").replace("\r", "\n")
    out=[]
    for line in text.split("\n"):
        s=line.strip()
        if not s:
            continue
        if s.startswith(("INFO:", "OK:", "WARN:", "HATA:", "ERROR:")):
            continue
        out.append(s)
    return out


def quote_cmd(cmd: list[str]) -> str:
    return " ".join('"'+c.replace('"','\\"')+'"' if any(ch.isspace() for ch in c) else c for c in cmd)


if __package__:
    from .uxb_runner_status import output_text, process_failure
else:
    from uxb_runner_status import output_text, process_failure


def run_cmd(cmd: list[str], cwd: Path, timeout: int) -> dict[str, Any]:
    t0=time.time()
    try:
        p=subprocess.run(cmd, cwd=str(cwd), text=True, capture_output=True, timeout=timeout)
        return {"rc":p.returncode,"stdout":p.stdout or "","stderr":p.stderr or "","duration_sec":round(time.time()-t0,3),"error":""}
    except subprocess.TimeoutExpired as e:
        return {"rc":124,"stdout":output_text(e.stdout),"stderr":output_text(e.stderr),"duration_sec":round(time.time()-t0,3),"error":"TIMEOUT"}
    except Exception as e:
        return {"rc":125,"stdout":"","stderr":str(e),"duration_sec":round(time.time()-t0,3),"error":"RUNNER_ERROR"}


def find_uxb(root: Path, explicit: str = "") -> Path:
    cands=[]
    if explicit:
        cands.append(Path(explicit))
    cands += [root/'bin'/'uxb.exe', root/'uxb.exe', root/'compiler'/'wrappers'/'uxb_main_wrapper_64.exe']
    for c in cands:
        if not c.is_absolute(): c=(root/c).resolve()
        if c.exists(): return c
    raise SystemExit("uxb.exe bulunamadı. --uxb .\\bin\\uxb.exe ver.")


def load_manifest(root: Path, tests_dir: Path, manifest: str) -> list[dict[str, Any]]:
    p=Path(manifest) if manifest else tests_dir/'release_pipeline_45'/'_expected'/'release_pipeline_manifest.json'
    if not p.is_absolute(): p=(root/p if str(p).startswith('xtestx') else tests_dir/p).resolve()
    if not p.exists():
        raise SystemExit(f"Manifest yok: {p}")
    data=json.loads(p.read_text(encoding='utf-8'))
    return data.get('tests', data if isinstance(data, list) else [])


def prepare_source(root: Path, tests_dir: Path, spec: dict[str, Any], case_dir: Path) -> Path:
    src=(tests_dir/spec['source']).resolve() if not str(spec['source']).startswith(str(tests_dir)) else Path(spec['source']).resolve()
    if not src.exists():
        # source may already include xtestx prefix relative to root
        src=(root/spec['source']).resolve()
    if not src.exists():
        raise FileNotFoundError(str(src))
    if src.suffix.lower() == '.uxbh':
        wrapper=case_dir/'__header_driver.uxb'
        include_path=str(src).replace('\\','/')
        lines=[f'INCLUDE "{include_path}"']
        body=spec.get('header_driver_body') or []
        lines.extend(body)
        wrapper.write_text("\n".join(lines)+"\n", encoding='utf-8')
        return wrapper
    return src


def compare_stdout(spec: dict[str, Any], rc: int, out_text: str, diagnostics: str = '') -> tuple[str,str,list[str]]:
    kind=spec.get('kind','positive')
    expected_rc=spec.get('expected_rc',0)
    lines=norm_lines(out_text)
    failure = process_failure(rc)
    if failure:
        return failure, f'rc={rc}', lines
    if kind == 'negative' or expected_rc == 'nonzero':
        if rc != 0:
            missing = [part for part in spec.get('expected_diagnostic_contains', [])
                       if part.casefold() not in diagnostics.casefold()]
            if missing:
                return 'FAIL_DIAGNOSTIC', ', '.join(missing), lines
        return ('PASS_NEGATIVE' if rc != 0 else 'FAIL_NEGATIVE_PASSED', '' if rc != 0 else 'Negatif test rc=0 döndü', lines)
    if expected_rc != 'any' and rc != int(expected_rc):
        return 'FAIL_RC', f'Beklenen rc={expected_rc}, gelen rc={rc}', lines
    compare=spec.get('compare','exact_lines')
    exp=[str(x) for x in spec.get('expected_stdout_lines',[]) if str(x)!='']
    if spec.get('phase') in {'ast','semantic','preprocess'} or compare == 'rc_only':
        return 'PASS', '', lines
    if compare == 'contains':
        miss=[x for x in exp if x not in "\n".join(lines)]
        return ('PASS','',lines) if not miss else ('FAIL_CONTAINS','Eksik: '+', '.join(miss),lines)
    if lines != exp:
        diffs=[]
        for i in range(max(len(lines),len(exp))):
            a=exp[i] if i < len(exp) else '<YOK>'
            b=lines[i] if i < len(lines) else '<YOK>'
            if a!=b: diffs.append(f'{i+1}: beklenen={a!r}, gelen={b!r}')
            if len(diffs)>=6: break
        return 'FAIL_STDOUT','; '.join(diffs), lines
    return 'PASS','',lines


def lane_json_log(root: Path, uxb: Path, src: Path, spec: dict[str, Any], case_dir: Path, timeout: int, backend: str = 'AST') -> dict[str, Any]:
    out=case_dir/'01_json_log'; out.mkdir(parents=True, exist_ok=True)
    cmd=[str(uxb), str(src),
        '--tokens-json-out', str(out/'tokens.json'),
        '--lexer-diagnostics-json-out', str(out/'lexer_diagnostics.json'),
        '--preprocessed-out', str(out/'preprocessed.uxb'),
        '--ast-json-out', str(out/'ast.json'),
        '--parser-diagnostics-json-out', str(out/'parser_diagnostics.json'),
        '--semantic',
        '--semantic-diagnostics-json-out', str(out/'semantic_diagnostics.json'),
        '--symbol-table-json-out', str(out/'symbols.json'),
        '--type-table-json-out', str(out/'types.json'),
        '--mir-json-out', str(out/'mir.json'),
        '--execmem', '--interpreter-backend', backend, '--console-mode', 'CAPTURE',
        '--program-output-out', str(out/'program_stdout.txt'),
        '--program-output-json-out', str(out/'program_output.json'),
        '--artifact-report-json-out', str(out/'run_report.json')]
    phase = spec.get('phase')
    if phase in ('ast', 'semantic', 'sem', 'preprocess'):
        stop = {'ast': '--semantic', 'semantic': '--mir-json-out',
                'sem': '--mir-json-out', 'preprocess': '--ast-json-out'}[phase]
        cmd = cmd[:cmd.index(stop)]
    (out/'command.txt').write_text(quote_cmd(cmd), encoding='utf-8')
    r=run_cmd(cmd, root, timeout)
    (out/'stdout_raw.txt').write_text(r['stdout'], encoding='utf-8', errors='replace')
    (out/'stderr_raw.txt').write_text(r['stderr'], encoding='utf-8', errors='replace')
    program=(out/'program_stdout.txt')
    out_text=program.read_text(encoding='utf-8', errors='replace') if program.exists() else r['stdout']
    status,detail,lines=compare_stdout(spec, r['rc'], out_text, r['stdout'] + '\n' + r['stderr'])
    (out/'stdout_normalized.txt').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    return {'status':status,'detail':detail,'rc':r['rc'],'dir':str(out),'duration_sec':r['duration_sec']}


def lane_x64(root: Path, uxb: Path, src: Path, spec: dict[str, Any], case_dir: Path, timeout: int, run_exe: bool) -> dict[str, Any]:
    out=case_dir/'02_x64'; out.mkdir(parents=True, exist_ok=True)
    asm=out/'program.asm'; builddir=out/'x64_build'
    cmd=[str(uxb), str(src), '--emit-x64-nasm', '--emit-x64-nasm-out', str(asm), '--build-x64', '--build-x64-out', str(builddir), '--backend-report-json-out', str(out/'x64_backend_report.json')]
    (out/'command.txt').write_text(quote_cmd(cmd), encoding='utf-8')
    r=run_cmd(cmd, root, timeout)
    (out/'stdout_raw.txt').write_text(r['stdout'], encoding='utf-8', errors='replace')
    (out/'stderr_raw.txt').write_text(r['stderr'], encoding='utf-8', errors='replace')
    exe = next((p for p in [builddir/'program.exe', builddir/'main.exe'] if p.exists()), None)
    artifacts=[p for p in [asm, exe] if p is not None and p.exists()]
    kind=str(spec.get('kind','positive')).lower()
    phase=str(spec.get('phase','run')).lower()
    combined_diagnostic=(r['stderr']+'\n'+r['stdout']).strip()
    if process_failure(r['rc']):
        status = process_failure(r['rc'])
    elif kind == 'negative':
        expected_parts=[str(x) for x in spec.get('expected_diagnostic_contains',[]) if str(x)]
        diagnostics_ok=all(part.lower() in combined_diagnostic.lower() for part in expected_parts)
        status='PASS_EXPECTED_REJECT' if r['rc'] != 0 and diagnostics_ok else ('FAIL_NEGATIVE_ACCEPTED' if r['rc'] == 0 else 'FAIL_DIAGNOSTIC')
    elif r['rc'] == 0 and asm.exists() and exe is not None:
        status='PASS_BUILD'
    elif r['rc'] == 0:
        status='FAIL_X64_NO_EXE'
    else:
        status='FAIL_X64'
    detail='' if status.startswith('PASS') else (r.get('error') or combined_diagnostic[:240])
    exe_run=None
    should_run=run_exe and kind != 'negative' and phase in {'run','int','int_ast'}
    if should_run:
        if exe is not None and status.startswith('PASS'):
            rr=run_cmd([str(exe)], root, timeout)
            (out/'exe_stdout.txt').write_text(rr['stdout'], encoding='utf-8', errors='replace')
            (out/'exe_stderr.txt').write_text(rr['stderr'], encoding='utf-8', errors='replace')
            cmp_status, cmp_detail, cmp_lines = compare_stdout(spec, rr['rc'], rr['stdout'])
            (out/'exe_stdout_normalized.txt').write_text('\n'.join(cmp_lines)+'\n', encoding='utf-8')
            status = 'PASS_RUNTIME' if cmp_status == 'PASS' else cmp_status
            detail = cmp_detail
            exe_run={'rc':rr['rc'],'duration_sec':rr['duration_sec'],'status':status}
        elif r['rc'] == 0:
            status='FAIL_X64_NO_EXE'
            detail='--run-exe requested but no executable artifact was produced'
    return {'status':status,'detail':detail,'rc':r['rc'],'dir':str(out),'artifacts':[str(p) for p in artifacts], 'exe_run':exe_run, 'duration_sec':r['duration_sec']}


def lane_web(root: Path, uxb: Path, src: Path, spec: dict[str, Any], case_dir: Path, timeout: int, wat2wasm: str) -> dict[str, Any]:
    out=case_dir/'03_web'; browser=out/'browser'; browser.mkdir(parents=True, exist_ok=True)
    js=browser/'program.js'; wat=browser/'program.wat'; wasm=browser/'program.wasm'; html=browser/'index.html'
    cmd=[str(uxb), str(src), '--emit-js', '--emit-wat', '--emit-wasm', '--emit-browser', '--js-out', str(js), '--wat-out', str(wat), '--wasm-out', str(wasm), '--html-out', str(html), '--manifest-out', str(browser/'manifest.json'), '--backend-report-json-out', str(out/'web_backend_report.json')]
    (out/'command.txt').write_text(quote_cmd(cmd), encoding='utf-8')
    r=run_cmd(cmd, root, timeout)
    (out/'stdout_raw.txt').write_text(r['stdout'], encoding='utf-8', errors='replace')
    (out/'stderr_raw.txt').write_text(r['stderr'], encoding='utf-8', errors='replace')
    # Optional wat2wasm conversion if compiler emitted WAT but no WASM.
    if wat2wasm and wat.exists() and not wasm.exists():
        conv=run_cmd([wat2wasm, str(wat), '-o', str(wasm)], root, timeout)
        (out/'wat2wasm.stdout.log').write_text(conv['stdout'], encoding='utf-8', errors='replace')
        (out/'wat2wasm.stderr.log').write_text(conv['stderr'], encoding='utf-8', errors='replace')
    artifacts=[p for p in [js,wat,wasm,html,browser/'manifest.json'] if p.exists()]
    status='PASS_ARTIFACT' if r['rc']==0 and (js.exists() or wat.exists() or wasm.exists() or html.exists()) else 'FAIL_WEB'
    detail='' if status.startswith('PASS') else (r.get('error') or r['stderr'][:240] or r['stdout'][:240])
    return {'status':status,'detail':detail,'rc':r['rc'],'dir':str(out),'html':str(html),'artifacts':[str(p) for p in artifacts], 'duration_sec':r['duration_sec']}


def main() -> int:
    ap=argparse.ArgumentParser(description='uXBasic 45 modül üçlü release pipeline runner')
    ap.add_argument('--root', default='.', help='uxb proje kökü')
    ap.add_argument('--tests', default='xtestx', help='test kökü')
    ap.add_argument('--manifest', default='', help='manifest yolu')
    ap.add_argument('--uxb', default='', help='uxb.exe yolu')
    ap.add_argument('--only', default='', help='id/source filtresi')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--timeout', type=int, default=60)
    ap.add_argument('--backend', choices=['AST', 'MIR'], default='AST', help='JSON günlüklerindeki yürütme motoru')
    ap.add_argument('--lanes', default='all', help='all,json_log,x64,web gibi virgüllü liste')
    ap.add_argument('--run-exe', action='store_true', help='x64 exe çıkarsa çalıştır')
    ap.add_argument('--open-first-browser', action='store_true')
    ap.add_argument('--wat2wasm', default='', help='wat2wasm.exe yolu')
    args=ap.parse_args()
    root=Path(args.root).resolve(); tests_dir=(root/args.tests).resolve(); uxb=find_uxb(root,args.uxb)
    specs=load_manifest(root, tests_dir, args.manifest)
    lane_filter={'json_log','x64','web'} if args.lanes=='all' else {x.strip() for x in args.lanes.split(',') if x.strip()}
    stamp=time.strftime('%Y%m%d_%H%M%S') + '_' + args.backend
    report_dir=root/'reports'/'xtestx_release_pipeline_45'/stamp; report_dir.mkdir(parents=True, exist_ok=True)
    rows=[]; first_html=None; total=passed=failed=0
    for spec in specs:
        key=(spec.get('id','')+' '+spec.get('source','')).lower()
        if args.only and args.only.lower() not in key: continue
        total += 1
        case_dir=report_dir/spec['id']; case_dir.mkdir(parents=True, exist_ok=True)
        try:
            src=prepare_source(root, tests_dir, spec, case_dir)
        except Exception as e:
            failed += 1
            rows.append({'id':spec.get('id',''),'source':spec.get('source',''),'json_status':'FAIL_SOURCE','x64_status':'SKIP','web_status':'SKIP','overall':'FAIL','detail':str(e),'case_dir':str(case_dir.relative_to(root))})
            continue
        (case_dir/'source_used.txt').write_text(str(src), encoding='utf-8')
        lanes=set(spec.get('lanes',['json_log','x64','web'])) & lane_filter
        res={'json_log':{'status':'SKIP','detail':'','rc':''}, 'x64':{'status':'SKIP','detail':'','rc':''}, 'web':{'status':'SKIP','detail':'','rc':''}}
        if 'json_log' in lanes:
            host_src = src
            if sys.platform.startswith('linux') and spec.get('linux_source'):
                host_src = tests_dir / spec['linux_source']
            res['json_log']=lane_json_log(root,uxb,host_src,spec,case_dir,args.timeout,args.backend)
        if 'x64' in lanes:
            res['x64']=lane_x64(root,uxb,src,spec,case_dir,args.timeout,args.run_exe)
        if 'web' in lanes:
            res['web']=lane_web(root,uxb,src,spec,case_dir,args.timeout,args.wat2wasm)
            if not first_html and res['web'].get('html'): first_html=res['web']['html']
        required=[name for name in ['json_log','x64','web'] if name in lanes]
        ok=True; details=[]
        for name in required:
            st=res[name]['status']
            if not str(st).startswith('PASS'):
                ok=False; details.append(f'{name}:{st}:{res[name].get("detail","")[:120]}')
        overall='PASS' if ok else 'FAIL'
        passed += 1 if ok else 0; failed += 0 if ok else 1
        (case_dir/'summary.json').write_text(json.dumps({'spec':spec,'source':str(src),'results':res,'overall':overall},ensure_ascii=False,indent=2),encoding='utf-8')
        rows.append({'id':spec.get('id',''),'source':spec.get('source',''),'phase':spec.get('phase',''),'kind':spec.get('kind','positive'),'json_status':res['json_log']['status'],'x64_status':res['x64']['status'],'web_status':res['web']['status'],'overall':overall,'detail':' | '.join(details),'case_dir':str(case_dir.relative_to(root))})
        if args.limit and total>=args.limit: break
    csv_path=report_dir/'release_pipeline_results.csv'
    with csv_path.open('w',encoding='utf-8-sig',newline='') as f:
        fields=['id','source','phase','kind','json_status','x64_status','web_status','overall','detail','case_dir']
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    summary={'schema':'uxb-release-triple-pipeline-summary-1','status':'PASS' if failed==0 and total>0 else 'FAIL','total':total,'pass':passed,'fail':failed,'report_dir':str(report_dir),'results_csv':str(csv_path),'first_browser_html':first_html or ''}
    (report_dir/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    md=['# uXBasic release üçlü pipeline raporu','',f'- Toplam: {total}',f'- PASS: {passed}',f'- FAIL: {failed}',f'- uxb: `{uxb}`','', '| overall | id | json | x64 | web | detail |','|---|---|---|---|---|---|']
    for r in rows:
        md.append(f"| {r['overall']} | `{r['id']}` | {r['json_status']} | {r['x64_status']} | {r['web_status']} | {str(r['detail']).replace('|','/')[:160]} |")
    (report_dir/'summary.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    if args.open_first_browser and first_html:
        webbrowser.open(Path(first_html).resolve().as_uri())
    return 0 if summary['status']=='PASS' else 1

if __name__ == '__main__':
    raise SystemExit(main())
