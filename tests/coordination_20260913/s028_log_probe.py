from pathlib import Path
from datetime import datetime
import argparse
import hashlib
import json
import subprocess

root = Path(__file__).resolve().parents[2]
p = argparse.ArgumentParser()
p.add_argument('--compiler', type=Path, default=root / 'bin/uxb.exe')
p.add_argument('--expect-failure', action='store_true')
args = p.parse_args()
compiler = args.compiler.resolve()
out = root / 'reports/coordination_20260913' / ('s028_log_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
out.mkdir(parents=True)
results = []
for mode in ['AST', 'MIR']:
    cwd = out / mode / 'empty cwd'
    cwd.mkdir(parents=True)
    dest = out / mode / 'chosen output'
    command = [str(compiler), 'run', str(root / 'tests/coordination_20260913/s028_output_probe.uxb'),
               '--interpreter-backend', mode, '--out-root', str(dest), '--run-id', 'log_probe']
    proc = subprocess.run(command, cwd=cwd, capture_output=True, timeout=60)
    (out / (mode + '.stdout')).write_bytes(proc.stdout)
    (out / (mode + '.stderr')).write_bytes(proc.stderr)
    leaked = list(cwd.rglob('uxbasic*.log'))
    chosen = dest / 'log_probe/logs/uxbasic.log'
    step5_names = ['adim5_gate.json', 'adim5_gate.md', 'adim5_type_table.csv', 'adim5_layout_report.csv']
    step5_paths = [chosen.parent / name for name in step5_names]
    legacy = [str(x) for x in cwd.rglob('*') if x.is_file()]
    lines = [s for s in proc.stdout.decode(errors='replace').splitlines() if not s.startswith('INFO:')]
    passed = (proc.returncode == 0 and lines == ['PREPROCESS_OUTPUT_PASS', '42']
              and not leaked and chosen.is_file() and not legacy
              and all(x.is_file() and x.stat().st_size for x in step5_paths))
    results.append(dict(case=mode, passed=passed, exit=proc.returncode, output=lines,
                        leaked=[str(x) for x in leaked], legacy_files=legacy,
                        chosen_log=str(chosen), command=command))

if not args.expect_failure:
    # Each report failure must stop compilation with a controlled diagnostic.
    for name in step5_names:
        cwd = out / ('negative_' + name) / 'empty cwd'
        cwd.mkdir(parents=True)
        dest = cwd.parent / 'chosen output'
        blocked = dest / 'negative/logs' / name
        blocked.mkdir(parents=True)
        command = [str(compiler), 'run', str(root / 'tests/coordination_20260913/s028_output_probe.uxb'),
                   '--out-root', str(dest), '--run-id', 'negative']
        proc = subprocess.run(command, cwd=cwd, capture_output=True, timeout=60)
        combined = (proc.stdout + proc.stderr).decode(errors='replace')
        (cwd.parent / 'output.txt').write_text(combined, encoding='utf-8')
        passed = (proc.returncode != 0 and 'PREPROCESS_OUTPUT_PASS' not in combined
                  and 'report write' in combined and 'Aborting due to runtime error' not in combined)
        results.append(dict(case='blocked_' + name, passed=passed, exit=proc.returncode, output=combined))
    harness = out / 'lifecycle.exe'
    build = subprocess.run([str(root / 'tools/FreeBASIC-1.10.1-win64/fbc64.exe'),
        '-lang', 'fb', '-exx', '-x', str(harness),
        str(root / 'tests/coordination_20260913/s028_log_lifecycle.bas')],
        cwd=root, capture_output=True, timeout=60)
    (out / 'lifecycle_build.log').write_bytes(build.stdout + build.stderr)
    assert build.returncode == 0, build.stderr
    cwd = out / 'lifecycle empty cwd'
    cwd.mkdir()
    logs = out / 'lifecycle chosen output'
    proc = subprocess.run([str(harness), str(logs)], cwd=cwd, capture_output=True, timeout=20)
    first = logs / 'first/nested/compiler.log'
    second = logs / 'second/nested/compiler.log'
    texts = [x.read_text() if x.exists() else '' for x in [first, second]]
    passed = (proc.returncode == 0 and proc.stdout.strip() == b'LOG_LIFECYCLE_PASS'
              and not list(cwd.iterdir()) and 'FIRST' in texts[0] and 'SECOND' in texts[1]
              and all(t.count('oturum basladi') == 1 for t in texts)
              and (logs / 'first/debug').is_dir() and (logs / 'second/debug').is_dir())
    results.append(dict(case='deferred_init_and_reconfigure', passed=passed, exit=proc.returncode, logs=texts))

data = dict(passed=all(r['passed'] for r in results), cases=results,
            compiler=str(compiler), compiler_sha256=hashlib.sha256(compiler.read_bytes()).hexdigest())
(out / 'acceptance.json').write_text(json.dumps(data, indent=2), encoding='utf-8')
print(f"{sum(r['passed'] for r in results)}/{len(results)} PASS: {out}")
raise SystemExit(0 if data['passed'] != args.expect_failure else 1)
