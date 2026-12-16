#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
UXBc runs deep analyzer

Kullanım:
  python uxb_runs_deep_analyzer.py "C:\...\UXBc\uxb\_work\projects\default\runs"

Çıktılar:
  runs_analysis_out/run_level_analysis.csv
  runs_analysis_out/test_level_summary.csv
  runs_analysis_out/feature_level_summary.csv
  runs_analysis_out/layer_failure_summary.csv
  runs_analysis_out/status_pivot.csv
  runs_analysis_out/output_mismatch_details.csv
  runs_analysis_out/UXBc_runs_deep_analysis_report.md
"""
from pathlib import Path
from collections import Counter, defaultdict
import json, csv, re, sys, shutil, textwrap

KEYWORDS = [
    'PRINT','INPUT','DIM','CONST','IF','THEN','ELSE','END IF','SELECT','CASE','FOR','NEXT','DO','LOOP','EXIT','EXIT IF','EXIT FOR','EXIT DO',
    'FOR EACH','DO EACH','TYPE','END TYPE','CLASS','END CLASS','INTERFACE','END INTERFACE','METHOD','FUNCTION','END FUNCTION','RETURN','CALL',
    'DLL','API','IMPORT','INLINE','END INLINE','VARPTR','OFFSETOF','POKEB','POKEW','POKED','POKES','PEEKB','PEEKW','PEEKD','PEEKS',
    'MEMFILLB','MEMFILLW','MEMFILLD','MEMCOPYB','MEMCOPYW','MEMCOPYD','RANDOMIZE','TIMER','RND','SLEEP','GETTICKCOUNT',
    'DICT','DICTSET','DICTGET','NAMESPACE','MODULE','ALIAS','MAIN','END MAIN','ASSERT','REDIM','PRESERVE',
    'LEN','INT','SIN','COS','TAN','EXP','LOG','SQR','ABS','FIX','CINT','CLNG','CSNG','CDBL','%%DEFINE','%%IF','%%ELSE','%%ENDIF'
]
FEATURE_MAP = {
    'basic_print_dim': ['PRINT','DIM','CONST'],
    'string_len': ['LEN'],
    'float_f64_int': ['F64','INT'],
    'boolean_compare': ['BOOLEAN','>','<','='],
    'ffi_call_dll_api': ['CALL','DLL','API','IMPORT','INLINE'],
    'preprocess_meta': ['%%DEFINE','%%IF','%%ELSE','%%ENDIF'],
    'assert_error_guard': ['ASSERT'],
    'dict_collection': ['DICT','DICTSET','DICTGET'],
    'type_offset': ['TYPE','OFFSETOF'],
    'function_recursion': ['FUNCTION','RETURN'],
    'control_if_select': ['IF','SELECT','CASE','EXIT IF'],
    'loop_for_do': ['FOR','DO','EXIT FOR','EXIT DO'],
    'each_loop': ['FOR EACH','DO EACH'],
    'array_redim': ['REDIM','PRESERVE'],
    'memory_intrinsics': ['VARPTR','POKE','PEEK','MEMFILL','MEMCOPY'],
    'time_random': ['RANDOMIZE','TIMER','RND'],
    'namespace_module_alias': ['NAMESPACE','MODULE','ALIAS'],
    'class_interface': ['CLASS','INTERFACE','METHOD'],
    'math_intrinsics': ['SIN','COS','TAN','EXP','LOG','SQR','ABS'],
    'windows_kernel': ['SLEEP','GetTickCount','kernel32'],
    'test_harness_input': ['test harness','run_'],
}

def read(path):
    return path.read_text(encoding='utf-8', errors='ignore') if path.exists() else ''

def extract_source_features(text, name):
    upper=text.upper()
    feats=set()
    tokens=set()
    for kw in KEYWORDS:
        if kw.startswith('%%'):
            if kw.upper() in upper: tokens.add(kw)
        elif ' ' in kw:
            if kw.upper() in upper: tokens.add(kw)
        else:
            if re.search(r'\b'+re.escape(kw.upper())+r'\b', upper):
                tokens.add(kw)
    if re.search(r'\bPOKE[A-Z]?\b', upper): tokens.add('POKE')
    if re.search(r'\bPEEK[A-Z]?\b', upper): tokens.add('PEEK')
    if re.search(r'\bMEMFILL[A-Z]?\b', upper): tokens.add('MEMFILL')
    if re.search(r'\bMEMCOPY[A-Z]?\b', upper): tokens.add('MEMCOPY')
    for feat, keys in FEATURE_MAP.items():
        if any(k.upper() in upper or k in tokens or k.lower() in name.lower() for k in keys):
            feats.add(feat)
    if not feats:
        feats.add('basic_unknown')
    return sorted(feats), sorted(tokens)

def extract_log_errors(text):
    msgs=[]
    for part in re.split(r'\s*\|\s*|\n', text):
        part=part.strip()
        if not part: continue
        if any(x in part.upper() for x in ['ERROR:', 'WARN:', '[WARN]', 'FAILED', 'BASARISIZ', 'HATA:', 'PENDING', 'NOT SUPPORTED', 'NOT PRESENT', 'CRASH', 'EXCEPTION']):
            msgs.append(part)
    seen=set(); out=[]
    for m in msgs:
        if m not in seen:
            seen.add(m); out.append(m)
    return out[:12]

def classify_failure(run_dir, checks, comp):
    logs={layer: read(run_dir/'logs'/f'{layer}.log') for layer in ['ast_interpreter','mir_interpreter','x64_ast_asm','mir_x64_asm']}
    all_logs='\n'.join(logs.values())
    if 'Girdi test harness gibi gorunuyor' in all_logs:
        return 'SOURCE_LOAD', 'test_harness_file_requires_extract_src'
    if checks.get('ast_interpreter',{}).get('status') not in (None,'PASS'):
        return 'AST_INTERPRETER', '; '.join(extract_log_errors(logs['ast_interpreter']))[:300]
    if checks.get('mir_interpreter',{}).get('status') not in (None,'PASS'):
        if 'CALL arguman cozumlene' in logs['mir_interpreter']:
            m=re.search(r'MIR:.*', logs['mir_interpreter'])
            return 'MIR_INTERPRETER', m.group(0)[:250] if m else 'MIR CALL argument resolution'
        return 'MIR_INTERPRETER', '; '.join(extract_log_errors(logs['mir_interpreter']))[:300]
    if comp.get('ast_equals_mir') is False:
        return 'INTERPRETER_SEMANTIC_MISMATCH', 'AST ve MIR interpreter PASS ama çıktı farklı'
    if checks.get('x64_ast_asm',{}).get('status') not in (None,'PASS'):
        return 'X64_AST_CODEGEN', '; '.join(extract_log_errors(logs['x64_ast_asm']))[:300] or f"returncode={checks.get('x64_ast_asm',{}).get('returncode')}"
    if checks.get('mir_x64_asm',{}).get('status') not in (None,'PASS'):
        if 'MIR x64 emitter' in logs['mir_x64_asm'] or 'MIR_X64_CODEGEN' in logs['mir_x64_asm']:
            return 'MIR_X64_CODEGEN', '; '.join(extract_log_errors(logs['mir_x64_asm']))[:400]
        return 'MIR_X64_ASM_OR_TOOLCHAIN', '; '.join(extract_log_errors(logs['mir_x64_asm']))[:300] or f"status={checks.get('mir_x64_asm',{}).get('status')}"
    return 'PASS_ALL_OBSERVED', ''

def write_csv(path, rows):
    fields=[]
    for row in rows:
        for k in row.keys():
            if k not in fields: fields.append(k)
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        w=csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)

def md_table(rows, columns, max_rows=30):
    lines=['| ' + ' | '.join(columns) + ' |','| ' + ' | '.join(['---']*len(columns)) + ' |']
    for row in rows[:max_rows]:
        vals=[]
        for c in columns:
            val=str(row.get(c,'')).replace('|','/').replace('\n',' ')
            if len(val)>120: val=val[:117]+'...'
            vals.append(val)
        lines.append('| ' + ' | '.join(vals) + ' |')
    return '\n'.join(lines)

def main():
    runs_dir=Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
    outdir=Path(sys.argv[2]) if len(sys.argv)>2 else runs_dir.parent/'runs_analysis_out'
    outdir.mkdir(parents=True, exist_ok=True)
    rows=[]
    for run in sorted([p for p in runs_dir.iterdir() if p.is_dir()]):
        rep=run/'reports'/'differential_report.json'
        srcs=list((run/'source').glob('*')) if (run/'source').exists() else []
        src=srcs[0] if srcs else None
        source=src.name if src else ''
        text=read(src) if src else ''
        feats,toks=extract_source_features(text, source)
        if rep.exists():
            data=json.loads(read(rep))
            checks={c.get('name'):c for c in data.get('checks',[])}
            comp=data.get('comparison',{})
            broken,cause=classify_failure(run, checks, comp)
            statuses={k: checks.get(k,{}).get('status','MISSING') for k in ['ast_interpreter','mir_interpreter','x64_ast_asm','mir_x64_asm']}
            rcs={k: checks.get(k,{}).get('returncode','') for k in ['ast_interpreter','mir_interpreter','x64_ast_asm','mir_x64_asm']}
        else:
            comp={}; broken='RUNNER_REPORT_MISSING'; cause='reports/differential_report.json yok'
            statuses={k:'NO_REPORT' for k in ['ast_interpreter','mir_interpreter','x64_ast_asm','mir_x64_asm']}
            rcs={k:'' for k in statuses}
        rows.append({
            'run_id': run.name, 'source': source, 'features': ';'.join(feats), 'tokens': ';'.join(toks),
            'ast_status': statuses['ast_interpreter'], 'mir_status': statuses['mir_interpreter'],
            'x64_ast_status': statuses['x64_ast_asm'], 'mir_x64_status': statuses['mir_x64_asm'],
            'ast_rc': rcs['ast_interpreter'], 'mir_rc': rcs['mir_interpreter'],
            'x64_ast_rc': rcs['x64_ast_asm'], 'mir_x64_rc': rcs['mir_x64_asm'],
            'ast_equals_mir': comp.get('ast_equals_mir',''),
            'ast_output': str(comp.get('ast_output','')).replace('\n','\\n'),
            'mir_output': str(comp.get('mir_output','')).replace('\n','\\n'),
            'broken_layer': broken, 'cause': cause
        })
    write_csv(outdir/'run_level_analysis.csv', rows)
    # source summary
    groups=defaultdict(list)
    for r in rows: groups[r['source']].append(r)
    src_sum=[]
    for source,rs in sorted(groups.items()):
        src_sum.append({
            'source': source, 'run_count': len(rs), 'features': rs[0]['features'],
            'ast_pass': sum(r['ast_status']=='PASS' for r in rs),
            'mir_pass': sum(r['mir_status']=='PASS' for r in rs),
            'x64_ast_pass': sum(r['x64_ast_status']=='PASS' for r in rs),
            'mir_x64_pass': sum(r['mir_x64_status']=='PASS' for r in rs),
            'ast_mir_equal_false': sum(str(r['ast_equals_mir'])=='False' for r in rs),
            'broken_layers': ';'.join(f'{k}:{v}' for k,v in Counter(r['broken_layer'] for r in rs).most_common()),
            'sample_cause': next((r['cause'] for r in rs if r['cause']), '')
        })
    write_csv(outdir/'test_level_summary.csv', src_sum)
    # feature
    fg=defaultdict(list)
    for r in rows:
        for f in r['features'].split(';'):
            if f: fg[f].append(r)
    fs=[]
    for f,rs in sorted(fg.items()):
        total=len(rs)
        fs.append({
            'feature': f, 'run_count': total, 'unique_test_count': len(set(r['source'] for r in rs)),
            'ast_pass_rate': round(sum(r['ast_status']=='PASS' for r in rs)/total,3),
            'mir_pass_rate': round(sum(r['mir_status']=='PASS' for r in rs)/total,3),
            'x64_ast_pass_rate': round(sum(r['x64_ast_status']=='PASS' for r in rs)/total,3),
            'mir_x64_pass_rate': round(sum(r['mir_x64_status']=='PASS' for r in rs)/total,3),
            'ast_mir_mismatch_count': sum(str(r['ast_equals_mir'])=='False' for r in rs),
            'top_broken_layers': ';'.join(f'{k}:{v}' for k,v in Counter(r['broken_layer'] for r in rs).most_common(5)),
            'sample_tests': ';'.join(sorted(set(r['source'] for r in rs))[:10])
        })
    write_csv(outdir/'feature_level_summary.csv', fs)
    # layer
    layers=[]
    for layer,rs in defaultdict(list, {k:[r for r in rows if r['broken_layer']==k] for k in set(r['broken_layer'] for r in rows)}).items():
        layers.append({'broken_layer':layer,'run_count':len(rs),'unique_test_count':len(set(r['source'] for r in rs)),
                       'sample_tests':';'.join(sorted(set(r['source'] for r in rs))[:15]),
                       'sample_cause':next((r['cause'] for r in rs if r['cause']),'')})
    layers=sorted(layers, key=lambda x:x['run_count'], reverse=True)
    write_csv(outdir/'layer_failure_summary.csv', layers)
    pivot=[]
    for key in ['ast_status','mir_status','x64_ast_status','mir_x64_status']:
        cnt=Counter(r[key] for r in rows)
        for st,n in cnt.items():
            pivot.append({'layer':key.replace('_status',''),'status':st,'count':n,'rate':round(n/len(rows),3)})
    write_csv(outdir/'status_pivot.csv', pivot)
    mism=[r for r in rows if str(r['ast_equals_mir'])=='False']
    write_csv(outdir/'output_mismatch_details.csv', mism)
    report=[
        "# UXBc Runs Deep Analysis",
        f"- run_count: **{len(rows)}**",
        f"- unique_test_count: **{len(groups)}**",
        f"- output_mismatch_count: **{len(mism)}**",
        "## Status pivot",
        md_table(pivot, ['layer','status','count','rate'], 50),
        "## Broken layers",
        md_table(layers, ['broken_layer','run_count','unique_test_count','sample_tests','sample_cause'], 50),
        "## Test summary",
        md_table(src_sum, ['source','run_count','features','ast_pass','mir_pass','x64_ast_pass','mir_x64_pass','ast_mir_equal_false','broken_layers','sample_cause'], 80),
        "## Feature summary",
        md_table(fs, ['feature','run_count','unique_test_count','ast_pass_rate','mir_pass_rate','x64_ast_pass_rate','mir_x64_pass_rate','ast_mir_mismatch_count','top_broken_layers'], 80),
        "## Mismatches",
        md_table(mism, ['source','run_id','features','ast_output','mir_output','cause'], 80)
    ]
    (outdir/'UXBc_runs_deep_analysis_report.md').write_text('\n\n'.join(report), encoding='utf-8')
    print("OUTDIR=", outdir)

if __name__ == '__main__':
    main()