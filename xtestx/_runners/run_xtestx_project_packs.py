#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_xtestx_project_packs.py
uXBasic proje-paket test runner.

Bu runner xtestx/project_packs/_expected/project_pack_manifest.json dosyasini okur.
Her paketi ilgili fazda calistirir ve beklenen rc/stdout/diagnostic karsilastirmasi yapar.
"""
from __future__ import annotations
import argparse, csv, json, re, subprocess, time, sys
from pathlib import Path
ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
CRASH_CODES = {3221225477, -1073741819, 3221225725, -1073741571}

def norm_lines(text: str) -> list[str]:
    text = ANSI_RE.sub('', text or '').replace('\r\n','\n').replace('\r','\n')
    out=[]
    for line in text.split('\n'):
        s=line.strip()
        if not s: continue
        if s.startswith(('INFO:','OK:','WARN:','HATA:','ERROR:')): continue
        out.append(s)
    return out

def find_uxb(root: Path, explicit: str='') -> Path:
    cands=[]
    if explicit: cands.append(Path(explicit))
    cands += [root/'compiler'/'wrappers'/'uxb_main_wrapper_64.exe', root/'compiler'/'wrappers'/'uxb_main_wrapper.exe', root/'bin'/'uxb.exe', root/'uxb.exe']
    for c in cands:
        if c.exists(): return c.resolve()
    raise SystemExit('uXBasic executable bulunamadi. --uxb ile yol ver.')

def load_manifest(tests: Path, manifest: str):
    p = Path(manifest) if manifest else tests/'project_packs'/'_expected'/'project_pack_manifest.json'
    if not p.is_absolute(): p = tests / p
    if not p.exists(): raise SystemExit(f'Manifest yok: {p}')
    data=json.loads(p.read_text(encoding='utf-8'))
    return data.get('tests', data if isinstance(data, list) else [])

def cmd_for(uxb: Path, root: Path, tests: Path, spec: dict, case: Path, backend: str):
    src = tests / spec['entry']
    phase = spec.get('phase','run')
    if phase in ('run','int','int_ast'):
        return [str(uxb), str(src), '--execmem', '--interpreter-backend', backend, '--console-mode', 'CAPTURE', '--program-output-out', str(case/'program_stdout.txt'), '--program-output-json-out', str(case/'program_output.json'), '--artifact-report-json-out', str(case/'run_report.json')]
    if phase in ('sem','semantic'):
        return [str(uxb), str(src), '--semantic', '--semantic-diagnostics-json-out', str(case/'semantic_diagnostics.json')]
    if phase == 'ast':
        return [str(uxb), str(src), '--ast-json-out', str(case/'ast.json'), '--parser-diagnostics-json-out', str(case/'parser_diagnostics.json')]
    if phase == 'preprocess':
        return [str(uxb), str(src), '--preprocessed-out', str(case/'preprocessed.uxb')]
    return [str(uxb), str(src)]

if __package__:
    from .uxb_runner_status import output_text, process_failure
else:
    from uxb_runner_status import output_text, process_failure


def run(cmd, cwd: Path, timeout: int):
    t=time.time()
    try:
        p=subprocess.run(cmd,cwd=str(cwd),text=True,capture_output=True,timeout=timeout)
        return p.returncode,p.stdout or '',p.stderr or '',time.time()-t,''
    except subprocess.TimeoutExpired as e:
        return 124,output_text(e.stdout),output_text(e.stderr),time.time()-t,'TIMEOUT'
    except Exception as e:
        return 125,'',str(e),time.time()-t,'RUNNER_ERROR'

def compare(spec, rc, out_lines, stderr_text):
    kind=spec.get('kind','positive')
    exp_rc=spec.get('expected_rc',0)
    compare=spec.get('compare','exact_lines')
    if rc in CRASH_CODES:
        return 'CRASH', f'Kontrollu diagnostic degil, crash rc={rc}'
    failure = process_failure(rc)
    if failure:
        return failure, f'rc={rc}'
    if kind == 'negative' or compare == 'rc_nonzero' or exp_rc == 'nonzero':
        if rc != 0:
            diag='\n'.join(out_lines)+'\n'+stderr_text
            need=spec.get('expected_diagnostic_contains') or []
            missing=[x for x in need if x and x.lower() not in diag.lower()]
            if missing:
                return 'FAIL_DIAGNOSTIC', 'Hata verdi ama beklenen diagnostic parcalari bulunamadi: '+', '.join(missing[:5])
            return 'PASS_NEGATIVE',''
        return 'FAIL_NEGATIVE_PASSED','Negatif test rc=0 ile gecti.'
    if compare == 'rc_only':
        if exp_rc != 'any' and rc != int(exp_rc): return 'FAIL_RC', f'Beklenen rc={exp_rc}, gelen rc={rc}'
        return 'PASS',''
    if exp_rc != 'any' and rc != int(exp_rc): return 'FAIL_RC', f'Beklenen rc={exp_rc}, gelen rc={rc}'
    contains=spec.get('expected_stdout_contains') or []
    joined='\n'.join(out_lines)
    missing=[x for x in contains if x not in joined]
    if missing: return 'FAIL_CONTAINS', 'Eksik stdout parcasi: '+', '.join(missing[:5])
    exp=[str(x) for x in spec.get('expected_stdout_lines',[])]
    if compare == 'exact_lines' and out_lines != exp:
        diffs=[]
        for i in range(max(len(out_lines),len(exp))):
            a=exp[i] if i < len(exp) else '<YOK>'
            b=out_lines[i] if i < len(out_lines) else '<YOK>'
            if a != b: diffs.append(f'satir {i+1}: beklenen={a!r}, gelen={b!r}')
            if len(diffs)>=8: break
        return 'FAIL_STDOUT','; '.join(diffs)
    return 'PASS',''

def main():
    ap=argparse.ArgumentParser(description='uXBasic proje paketleri beklenen deger runner')
    ap.add_argument('--root',default='.',help='Proje koku')
    ap.add_argument('--tests',default='xtestx',help='xtestx veya tests klasoru')
    ap.add_argument('--manifest',default='',help='manifest yolu')
    ap.add_argument('--uxb',default='',help='uxb exe/wrapper yolu')
    ap.add_argument('--backend',default='AST',choices=['AST','MIR'])
    ap.add_argument('--only',default='',help='id/package/tag filtresi')
    ap.add_argument('--limit',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=60)
    args=ap.parse_args()
    root=Path(args.root).resolve(); tests=(root/args.tests).resolve(); uxb=find_uxb(root,args.uxb)
    specs=load_manifest(tests,args.manifest)
    stamp=time.strftime('%Y%m%d_%H%M%S')
    report=root/'reports'/'xtestx_project_packs'/stamp; report.mkdir(parents=True,exist_ok=True)
    rows=[]; total=passed=failed=0
    for spec in specs:
        if sys.platform.startswith("linux") and spec.get("linux_entry"):
            spec = dict(spec, entry=spec["linux_entry"])
        hay=(spec.get('id','')+' '+spec.get('package','')+' '+' '.join(spec.get('surface_tags',[]))).lower()
        if args.only and args.only.lower() not in hay: continue
        src=tests/spec['entry']
        total+=1
        if not src.exists():
            failed+=1; rows.append({'id':spec.get('id'),'package':spec.get('package'),'phase':spec.get('phase'),'kind':spec.get('kind'),'status':'FAIL_MISSING_SOURCE','rc':127,'duration_sec':'0','detail':f'Source yok: {src}','log':''}); continue
        case=report/spec.get('id','case')[:100]; case.mkdir(parents=True,exist_ok=True)
        cmd=cmd_for(uxb,root,tests,spec,case,args.backend)
        (case/'command.txt').write_text(' '.join('"'+c.replace('"','\\"')+'"' for c in cmd),encoding='utf-8')
        rc,out,err,dur,note=run(cmd,root,args.timeout)
        (case/'stdout_raw.txt').write_text(out,encoding='utf-8',errors='replace')
        (case/'stderr_raw.txt').write_text(err,encoding='utf-8',errors='replace')
        program_file=case/'program_stdout.txt'
        raw=program_file.read_text(encoding='utf-8',errors='replace') if program_file.exists() else out
        lines=norm_lines(raw)
        (case/'stdout_normalized.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
        st,detail=compare(spec,rc,lines,err+'\n'+out)
        if st.startswith('PASS'): passed+=1
        else: failed+=1
        rows.append({'id':spec.get('id'),'package':spec.get('package'),'phase':spec.get('phase'),'kind':spec.get('kind'),'status':st,'rc':rc,'duration_sec':f'{dur:.3f}','detail':detail or note,'log':str(case.relative_to(root))})
        if args.limit and total>=args.limit: break
    fields=['id','package','phase','kind','status','rc','duration_sec','detail','log']
    csvp=report/'project_pack_results.csv'
    with csvp.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    fails=[r for r in rows if not str(r['status']).startswith('PASS')]
    md=['# uXBasic proje paket test raporu','',f'- Toplam: {total}',f'- PASS: {passed}',f'- FAIL: {failed}',f'- Wrapper: `{uxb}`','', '## Hatalar','', '| Durum | Paket | Faz | rc | Detay | Log |','|---|---|---:|---:|---|---|']
    for r in fails[:250]:
        detail=str(r['detail']).replace('|','/').replace('\n',' ')[:260]
        md.append(f"| {r['status']} | `{r['package']}` | {r['phase']} | {r['rc']} | {detail} | `{r['log']}` |")
    (report/'project_pack_summary.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    summary={'schema':'uxb-project-pack-run-summary-1','status':'PASS' if failed==0 and total else 'FAIL','total':total,'pass':passed,'fail':failed,'report_dir':str(report),'results_csv':str(csvp)}
    (report/'project_pack_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    return 0 if summary['status']=='PASS' else 1
if __name__=='__main__':
    raise SystemExit(main())
