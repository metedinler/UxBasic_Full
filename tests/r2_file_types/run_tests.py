"""R2 file roles: actual six-engine execution, negative admission and output writers.

Fixtures stay under the isolated output directory; each invocation uses a fresh build directory. JSON
contains raw commands, exits, output, hashes and exact oracles. Header body
policy/source-kind/migration are separate gates, not inferred from this suite.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six_engine_support', ROOT / 'tests/support/run_six_engine_parity.py')
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--compiler', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--timeout', type=int, default=90)
    ap.add_argument('--runtime-dir', type=Path, default=ROOT / 'bin')
    args = ap.parse_args()
    compiler, out = args.compiler.resolve(), args.out.resolve()
    runtime = args.runtime_dir.resolve()
    for name in ['uxb_runtime.dll', 'libuxb_runtime.dll.a']:
        if not (runtime / name).is_file():
            ap.error(f'native runtime dependency missing: {runtime / name}')
    os.environ['UXB_NATIVE_RUNTIME_DIR'] = str(runtime)
    out.mkdir(parents=True, exist_ok=False)
    fixtures = out / 'fixtures'
    fixtures.mkdir(parents=True, exist_ok=False)
    positive = fixtures / 'positive'
    positive.mkdir()
    (positive / 'expected').mkdir()
    rows = []
    report = dict(schema='uxb.r2.filetypes.v1', compiler=str(compiler),
                  compilerSha256=support.digest(compiler), fixtureRoot=str(fixtures), checks=rows)
    report['nativeRuntime'] = {name: support.digest(runtime / name)
                              for name in ['uxb_runtime.dll', 'libuxb_runtime.dll.a']}

    def save():
        report.update(passed=sum(r['passed'] for r in rows), failed=sum(not r['passed'] for r in rows))
        (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')

    def write(folder, name, text):
        path = folder / name
        path.write_text(text, encoding='utf8')
        return path

    def tag(ext):
        return 'upper_' + ext.lower() if ext.isupper() else ext

    def check(name, argv, *, output=None, error=None, artifact=None, content=None):
        folder = out / name
        folder.mkdir()
        result = support.run([compiler, *argv, '--out-root', folder], fixtures, args.timeout)
        actual = support.normalized(result['stdout'] + '\n' + result['stderr'])
        passed = not result['timedOut']
        if error is not None:
            passed &= result['exitCode'] != 0 and error in actual
            if artifact is not None:
                passed &= not artifact.exists()
        else:
            passed &= result['exitCode'] == 0
            if output is not None:
                passed &= actual == output
            if artifact is not None:
                passed &= artifact.is_file()
                if artifact.is_file() and content is not None:
                    passed &= content in artifact.read_text(encoding='utf8', errors='replace')
        rows.append(dict(name=name, passed=bool(passed), expectedOutput=output,
                         expectedError=error, artifact=str(artifact) if artifact else None,
                         actual=actual, stages=[result]))
        save()
        print(f"{'PASS' if passed else 'FAIL'} {name}", flush=True)
        if not passed:
            print(actual[:1200], flush=True)

    write(positive, 'plain.uxb', 'PRINT 42\n')
    (positive / 'expected/plain.txt').write_text('42\n')
    # Real header declarations feed the printed value; an ignored INCLUDE
    # cannot satisfy this oracle. Both phases retain their distinct policies.
    for phase, extensions in [('plain', ['bas', 'uxb', 'uxbh', 'uxh', 'bi', 'inc', 'UXBH']),
                              ('raw', ['uxbh', 'uxh', 'bi', 'inc'])]:
        for ext in extensions:
            name = f'{phase}_{tag(ext)}'
            header = f'value_{name}.{ext}'
            write(positive, header, 'CONST r2_value AS I32 = 42\n')
            directive = 'INCLUDE' if phase == 'plain' else '%%INCLUDE'
            write(positive, name + '.uxb', f'{directive} "{header}"\nPRINT r2_value\n')
            (positive / 'expected' / (name + '.txt')).write_text('42\n')
    # Source fragments above also have .uxb suffixes. Select only program files.
    program_names = [p.stem for p in positive.glob('*.uxb') if not p.name.startswith('value_')]
    parity_out = out / 'six_engines'
    result = support.run([sys.executable, ROOT / 'tests/support/run_six_engine_parity.py',
                          '--compiler', compiler, '--suite', positive, '--out', parity_out,
                          '--timeout', str(args.timeout), '--only', *program_names], ROOT, 1800)
    (out / 'six_engines.log').write_text(result['stdout'] + result['stderr'], encoding='utf8')
    if (parity_out / 'results.json').is_file():
        parity = json.loads((parity_out / 'results.json').read_text(encoding='utf8'))
        rows.extend(dict(name=f"execute/{Path(c['source']).stem}/{c['engine']}", **c) for c in parity['cases'])
        if result['exitCode'] != 0 and not parity['failed']:
            rows.append(dict(name='parity_runner_completion', passed=False, stages=[result]))
    else:
        rows.append(dict(name='parity_runner_completion', passed=False, stages=[result]))
    save()
    print(f"Six-engine executions: {report['passed']} PASS / {report['failed']} FAIL", flush=True)

    for ext in ['bas', 'BAS', 'UXB']:
        source = write(fixtures, f'entry_{tag(ext)}.{ext}', 'PRINT 42\n')
        for engine, extra in [('AST', []), ('MIR', ['--interpreter-backend', 'MIR'])]:
            check(f'entry_{tag(ext)}_{engine}', ['run', source, *extra], output='42')
    routes = [('AST', ['run']), ('MIR', ['run', '--interpreter-backend', 'MIR']),
              ('MIR-x64', ['bld']), ('AST-x64', ['bld', '--x64-mode', 'AST']),
              ('JS', ['jsw']), ('WASM', ['wat'])]
    for ext in ['uxbh', 'uxh', 'bi', 'inc', 'uxm', 'uxmh', 'uxbasic', 'hx', 'uxcli']:
        source = write(fixtures, f'reject.{ext}', 'PRINT 777\n')
        marker = 'header files cannot be executed directly' if ext in ['uxbh', 'uxh'] else 'Unsupported source file extension'
        for engine, route in routes:
            check(f'reject_entry_{ext}_{engine}', [*route, source], error=marker)
    for phase in ['plain', 'raw']:
        for ext in ['uxm', 'uxmh', 'uxbasic', 'hx', 'txt']:
            include = write(fixtures, f'reject_include.{ext}', 'PRINT 777\n')
            directive = 'INCLUDE' if phase == 'plain' else '%%INCLUDE'
            source = write(fixtures, f'reject_{phase}_{ext}.uxb', f'{directive} "{include.name}"\nPRINT 42\n')
            for engine, route in routes:
                check(f'reject_include_{phase}_{ext}_{engine}', [*route, source], error='LEX_INCLUDE_UNSUPPORTED_EXTENSION')
    for ext in ['bas', 'uxb']:
        include = write(fixtures, f'raw_source.{ext}', 'PRINT 777\n')
        source = write(fixtures, f'raw_source_{ext}.uxb', f'%%INCLUDE "{include.name}"\nPRINT 42\n')
        check(f'reject_raw_source_{ext}', ['run', source], error='LEX_INCLUDE_UNSUPPORTED_SOURCE')
    source = positive / 'plain.uxb'
    for ext in ['txt', 'bas', 'uxb', 'uxbh', 'UXBH', 'uxh', 'json', 'uxm']:
        artifact = out / f'preprocessed_{tag(ext)}.{ext}'
        check(f'preprocessed_{tag(ext)}', ['lex', source, '--preprocessed-out', artifact], artifact=artifact,
              content='PRINT 42', error=None if ext.lower() in ['txt', 'bas', 'uxb', 'uxbh'] else 'CLI_OUTPUT_CONTRACT')
    for option in ['--emit-x64-nasm-out', '--x64gen-out']:
        for ext in ['asm', 'nasm', 'NASM', 'txt']:
            artifact = out / f'{option[2:]}_{tag(ext)}.{ext}'
            check(f'{option[2:]}_{tag(ext)}', ['x64', source, option, artifact], artifact=artifact,
                  content='section .text', error='CLI_OUTPUT_CONTRACT' if ext == 'txt' else None)
    for prefix, name in [('', 'bare'), ('@', 'at')]:
        response = write(fixtures, f'{name}.uxcli', 'run "positive/plain.uxb"\n')
        check('response_' + name, [prefix + response.name], output='42')
    report['fixtureHashes'] = {str(p.relative_to(fixtures)): support.digest(p)
                               for p in fixtures.rglob('*') if p.is_file()}
    report['compilerUnchanged'] = report['compilerSha256'] == support.digest(compiler)
    save()
    print(f"Total {len(rows)}; PASS {report['passed']}; FAIL {report['failed']}", flush=True)
    return int(report['failed'] != 0 or not report['compilerUnchanged'])


if __name__ == '__main__':
    raise SystemExit(main())
