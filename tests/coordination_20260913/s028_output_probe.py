from pathlib import Path
from datetime import datetime
import argparse
import concurrent.futures
import hashlib
import json
import subprocess

root = Path(__file__).resolve().parents[2]
p = argparse.ArgumentParser()
p.add_argument('--compiler', type=Path, default=root/'bin/uxb.exe')
args = p.parse_args()
compiler = args.compiler.resolve()
out = root/'reports/coordination_20260913'/('s028_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
out.mkdir(parents=True)
cwd = out/'empty cwd'
cwd.mkdir()
source = Path(__file__).with_suffix('.uxb')

def probe(case):
    mode, custom = case
    label = mode + ('_explicit' if custom else '_default')
    target = out/label/'nested output'
    cmd = [str(compiler), 'run', str(source), '--interpreter-backend', mode,
           '--out-root', str(target)]
    explicit = target/'custom preprocess'/'chosen.json'
    if custom: cmd += ['--preprocess-result-json-out', str(explicit)]
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=120)
    (out/(label+'.stdout')).write_bytes(proc.stdout)
    (out/(label+'.stderr')).write_bytes(proc.stderr)
    jsons = [explicit] if custom and explicit.exists() else list(target.rglob('preprocess_result.json'))
    valid = False
    if len(jsons) == 1:
        text = jsons[0].read_text(encoding='utf-8-sig')
        data = json.loads(text)
        valid = data.get('schema') == 'uxb.preprocess.result.v1' and data.get('diagnosticCount') == 0
    output_lines = [line for line in proc.stdout.decode(errors='replace').splitlines()
                    if not line.startswith('INFO:')]
    return dict(case=label, command=cmd, cwd=str(cwd), exit=proc.returncode,
                preprocess_json=[str(x) for x in jsons],
                status='PASS' if proc.returncode == 0 and valid and
                output_lines == ['PREPROCESS_OUTPUT_PASS', '42'] else 'FAIL')

# Independent CLI processes must not race through a shared build/manual preprocessor artifact.
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(probe, [('AST',False),('MIR',False),('AST',True),('MIR',True)]))
blocked = out/'negative'/'directory_instead_of_json'
blocked.mkdir(parents=True)
cmd = [str(compiler), 'run', str(source), '--out-root', str(out/'negative'/'artifacts'),
       '--preprocess-result-json-out', str(blocked)]
proc = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=120)
(out/'invalid_destination.stdout').write_bytes(proc.stdout)
(out/'invalid_destination.stderr').write_bytes(proc.stderr)
results.append(dict(case='invalid_destination', command=cmd, cwd=str(cwd), exit=proc.returncode,
                    status='PASS' if proc.returncode != 0 and b'PREPROCESS_OUTPUT_PASS' not in proc.stdout else 'FAIL'))
leaks = [str(x.relative_to(cwd)) for x in cwd.rglob('preprocess_result.json')]
manifest = dict(compiler=str(compiler), compiler_sha256=hashlib.sha256(compiler.read_bytes()).hexdigest(),
                results=results, unexpected_preprocess_files=leaks)
(out/'acceptance.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(manifest,indent=2))
print('REPORT='+str(out))
raise SystemExit(0 if not leaks and all(r['status']=='PASS' for r in results) else 1)
