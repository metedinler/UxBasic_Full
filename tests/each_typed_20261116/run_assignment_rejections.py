"""Measure EACH assignment rejection and structured diagnostics in six frontends.

Reuses the six-engine runner's bounded subprocess/hash helpers. Rejection is
never recorded as positive feature support. Inputs and raw JSON are preserved.
"""
import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six_engine', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compiler', required=True, type=Path)
    parser.add_argument('--manifest', required=True, nargs='+', type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    compiler, out = args.compiler.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    report = {'compiler': str(compiler), 'compilerSha256': six.digest(compiler),
              'positiveFeatureSupport': False, 'cases': [], 'passed': 0, 'total': 0}
    for manifest in args.manifest:
        manifest = manifest.resolve()
        expectations = json.loads(manifest.read_text(encoding='utf-8-sig'))['cases']
        for name, expected in expectations.items():
            source = (manifest.parent / expected.get('source', name + '.uxb')).resolve() if isinstance(expected, dict) else manifest.parent / (name + '.uxb')
            expected_layer = expected.get('layer', 'semantic') if isinstance(expected, dict) else 'semantic'
            expected = expected['message'] if isinstance(expected, dict) else expected
            signature = None
            for engine in six.ENGINES:
                folder = out / manifest.parent.name / name / engine
                folder.mkdir(parents=True, exist_ok=False)
                diagnostic = folder / 'diagnostics.json'
                verb = 'bld' if engine in ('MIR-x64', 'AST-x64') else 'run'
                command = [compiler, verb, source, '--out-root', folder,
                           '--diag-format=json', '--all-diagnostics-json-out', diagnostic]
                if engine == 'MIR':
                    command += ['--interpreter-backend', 'MIR']
                elif engine == 'AST-x64':
                    command += ['--x64-mode', 'AST']
                elif engine == 'JS':
                    command += ['--emit-js', '--js-out', folder / 'program.js']
                elif engine == 'WASM':
                    command += ['--emit-wasm', '--wat-out', folder / 'program.wat',
                                '--wasm-out', folder / 'program.wasm',
                                '--wat2wasm=' + str(ROOT / 'tools/wabt/bin/wat2wasm.exe')]
                stage = six.run(command, folder, 90)
                structured, parse_error = None, None
                try:
                    structured = json.loads(diagnostic.read_text(encoding='utf-8-sig'))
                except (OSError, ValueError) as exc:
                    parse_error = str(exc)
                errors = [d for d in (structured or {}).get('diagnostics', [])
                          if d.get('severity') == 'error']
                messages = '\n'.join(str(d.get('message_en', '')) for d in errors)
                current = [(d.get('code'), d.get('layer'), d.get('message_en')) for d in errors]
                if signature is None:
                    signature = current
                passed = (stage['exitCode'] != 0 and not stage['timedOut']
                          and bool(errors) and expected in messages
                          and all(d.get('layer', '').lower() == expected_layer for d in errors)
                          and current == signature)
                row = {'source': str(source), 'sourceSha256': six.digest(source),
                       'engine': engine, 'expectedDiagnostic': expected,
                       'expectedDiagnosticLayer': expected_layer,
                       'passed': passed, 'sameDiagnosticAsAST': current == signature,
                       'knownSourceLocations': all(d.get('source', {}).get('known', False) for d in errors) if errors else False,
                       'stage': stage, 'structured': structured, 'parseError': parse_error}
                report['cases'].append(row)
                report['total'] += 1
                report['passed'] += int(passed)
                (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
                print(('PASS' if passed else 'FAIL') + ' ' + name + '/' + engine, flush=True)
    if six.digest(compiler) != report['compilerSha256']:
        raise RuntimeError('Compiler changed during measurement; results cannot be accepted')
    print(f"Total {report['total']}; PASS {report['passed']}; FAIL {report['total'] - report['passed']}")
    return int(report['passed'] != report['total'])


if __name__ == '__main__':
    raise SystemExit(main())
