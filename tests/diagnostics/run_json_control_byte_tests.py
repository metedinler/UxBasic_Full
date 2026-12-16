"""Run real interpreter programs; require strict, lossless JSON control-byte reports."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--uxb', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    compiler = Path(args.uxb).resolve()
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    repo = Path(__file__).resolve().parents[2]
    needle = 'BEGIN:' + ''.join(chr(i) for i in range(32)) + ':END:'
    results = []
    for case in ['json_control_bytes', 'json_control_error']:
        source = Path(__file__).with_name(case + '.uxb')
        for backend in ['AST', 'MIR', 'BOTH']:
            dest = output / (case + '_' + backend)
            dest.mkdir()
            command = [str(compiler), 'run', str(source), '--interpreter-backend', backend,
                       '--out-root', str(dest / 'build')]
            selected = ['AST', 'MIR'] if backend == 'BOTH' else [backend]
            for engine in selected:
                low = engine.lower()
                command += ['--' + low + '-exec-result-json-out', str(dest / (low + '_result.json')),
                            '--' + low + '-live-json-out', str(dest / (low + '_live.json'))]
            command += ['--all-diagnostics-json-out', str(dest / 'diagnostics.json')]
            if backend == 'BOTH':
                command += ['--interpreter-compare-json-out', str(dest / 'compare.json')]
            proc = subprocess.run(command, cwd=repo, capture_output=True, timeout=90)
            (dest / 'stdout.bin').write_bytes(proc.stdout)
            (dest / 'stderr.bin').write_bytes(proc.stderr)
            checks = []

            def check(name, ok, detail=''):
                checks.append(dict(name=name, passed=bool(ok), detail=detail))

            failure = case == 'json_control_error'
            check('process exit', proc.returncode != 0 if failure else proc.returncode == 0,
                  str(proc.returncode))
            for engine in selected:
                low = engine.lower()
                for kind in ['result', 'live']:
                    path = dest / (low + '_' + kind + '.json')
                    try:
                        report = json.loads(path.read_bytes())
                    except (OSError, ValueError, UnicodeError) as exc:
                        check(engine + '/' + kind + ' strict JSON', False, str(exc))
                        continue
                    check(engine + '/' + kind + ' strict JSON', True)
                    check(engine + '/' + kind + ' status',
                          report.get('status') == ('FAIL' if failure else 'PASS'))
                    field = 'error_text' if failure else 'program_output'
                    value = report.get(field, '')
                    check(engine + '/' + kind + ' all 32 controls preserved', needle in value,
                          repr(value))
                    if not failure:
                        check(engine + '/' + kind + ' quotes slash UTF8 preserved',
                              ':END:"\\Türkçe' in value, repr(value))
            if failure:
                try:
                    diag = json.loads((dest / 'diagnostics.json').read_bytes())
                    check('runtime diagnostic persisted', diag.get('error_count', 0) > 0)
                except (OSError, ValueError, UnicodeError) as exc:
                    check('runtime diagnostic persisted', False, str(exc))
            if backend == 'BOTH':
                try:
                    comparison = json.loads((dest / 'compare.json').read_bytes())
                    check('comparison strict JSON', True)
                    check('comparison status', comparison.get('status') == ('FAIL' if failure else 'PASS'))
                except (OSError, ValueError, UnicodeError) as exc:
                    check('comparison strict JSON', False, str(exc))
            passed = all(c['passed'] for c in checks)
            results.append(dict(case=case, engine=backend, passed=passed, exit=proc.returncode,
                                command=command, source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                                checks=checks))
            print(('PASS ' if passed else 'FAIL ') + case + '/' + backend, flush=True)
    summary = dict(schema='uxb.json_control_bytes.v1', compiler=str(compiler),
                   compiler_sha256=hashlib.sha256(compiler.read_bytes()).hexdigest(),
                   programs=len(results), checks=sum(len(r['checks']) for r in results),
                   passed_checks=sum(c['passed'] for r in results for c in r['checks']),
                   results=results)
    (output / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(summary['passed_checks']) + '/' + str(summary['checks']) + ' checks')
    return 0 if all(r['passed'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
