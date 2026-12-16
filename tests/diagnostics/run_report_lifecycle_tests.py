"""Do failed invocations replace stale PASS reports without claiming execution success?"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--uxb', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    compiler = Path(args.uxb).resolve()
    root = Path(__file__).resolve().parents[2]
    fixtures = Path(__file__).parent
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    source = fixtures / 's444_uncaught_throw.uxb'
    checks = []
    commands = []

    def check(name, passed, detail=''):
        checks.append(dict(name=name, passed=bool(passed), detail=detail))
        print(('PASS ' if passed else 'FAIL ') + name, flush=True)

    def invoke(name, verb, program, run_report, artifact_report, backend='AST'):
        dest = output / name
        dest.mkdir()
        diagnostics = dest / 'diagnostics.json'
        cmd = [str(compiler), verb, str(program), '--interpreter-backend', backend,
               '--run-report-json-out', str(run_report),
               '--artifact-report-json-out', str(artifact_report),
               '--all-diagnostics-json-out', str(diagnostics), '--out-root', str(dest / 'build')]
        proc = subprocess.run(cmd, cwd=root, capture_output=True, timeout=90)
        (dest / 'stdout.bin').write_bytes(proc.stdout)
        (dest / 'stderr.bin').write_bytes(proc.stderr)
        commands.append(dict(name=name, command=cmd, exit=proc.returncode))
        return proc, diagnostics

    cases = [('ast_failure', 'run', source, 'AST', 'FAIL', 'ast_interpreter'),
             ('mir_failure', 'run', source, 'MIR', 'FAIL', 'mir_interpreter'),
             ('both_failure', 'run', source, 'BOTH', 'FAIL', 'interpreter_compare'),
             ('parse_failure', 'sem', fixtures / 'parser_single_diagnostic_negative.uxb', 'AST', 'RUNNING', None),
             ('pp_failure', 'sem', fixtures / 'json_report_invalid_directive.uxb', 'AST', 'RUNNING', None),
             ('source_failure', 'sem', fixtures / 'intentionally_missing_report_source.uxb', 'AST', 'RUNNING', None)]
    for name, verb, program, backend, expected, phase in cases:
        paths = output / (name + '_reports')
        paths.mkdir()
        run_report, artifact_report = paths / 'run.json', paths / 'artifact.json'
        warm, _ = invoke(name + '_warm', 'sem', source, run_report, artifact_report)
        warm_reports = [json.loads(p.read_bytes()) for p in [run_report, artifact_report]]
        check(name + '/compile-only PASS scope', warm.returncode == 0 and all(
            r.get('status') == 'PASS' and r.get('execution', {}).get('mode') == 'none' for r in warm_reports))
        previous = [p.read_bytes() for p in [run_report, artifact_report]]
        proc, diag_path = invoke(name, verb, program, run_report, artifact_report, backend)
        check(name + '/failure process exit', proc.returncode != 0, str(proc.returncode))
        for index, report_path in enumerate([run_report, artifact_report]):
            report = json.loads(report_path.read_bytes())
            label = name + '/' + ('run' if index == 0 else 'artifact')
            check(label + '/old PASS replaced', report_path.read_bytes() != previous[index] and report.get('status') == expected)
            check(label + '/source identity', report.get('source') == str(program))
            check(label + '/diagnostic link', report.get('diagnostics', {}).get('all') == str(diag_path))
            if expected == 'FAIL':
                check(label + '/terminal failure recorded', report.get('completion_recorded') is True and
                      report.get('exit_code') == proc.returncode and report.get('phase') == phase and bool(report.get('message')))
            else:
                check(label + '/incomplete is not success', report.get('completion_recorded') is False and
                      report.get('exit_code') is None and 'not an execution-success result' in report.get('message', ''))
        if name == 'source_failure':
            # Source-path validation occurs before the existing frontend
            # diagnostic list is initialized. This root only invalidates
            # stale success there; terminal diagnostic persistence is still
            # a separate gap and must not be claimed as fixed.
            check(name + '/early validation exit is observable',
                  proc.returncode != 0 and bool(proc.stdout + proc.stderr))
        else:
            try:
                diagnostic = json.loads(diag_path.read_bytes())
                check(name + '/canonical failure diagnostic', diagnostic.get('error_count', 0) > 0)
            except (OSError, ValueError, UnicodeError) as exc:
                check(name + '/canonical failure diagnostic', False, str(exc))

    nested_run = output / 'missing_parent/nested/run.json'
    nested_artifact = output / 'other_missing_parent/nested/artifact.json'
    proc, _ = invoke('nested_output', 'sem', source, nested_run, nested_artifact)
    check('missing parent directories created', proc.returncode == 0 and nested_run.is_file() and nested_artifact.is_file())
    bad_parent = output / 'parent_is_file'
    bad_parent.write_text('not a directory', encoding='utf-8')
    proc, _ = invoke('bad_parent', 'sem', source, bad_parent / 'run.json', output / 'bad_parent_artifact.json')
    check('bad report parent is loud failure', proc.returncode != 0 and b'ERROR' in proc.stdout + proc.stderr)
    bad_directory = output / 'report_is_directory'
    bad_directory.mkdir()
    proc, _ = invoke('bad_directory', 'sem', source, bad_directory, output / 'bad_directory_artifact.json')
    check('directory report path is loud failure', proc.returncode != 0 and b'ERROR' in proc.stdout + proc.stderr)

    result = dict(schema='uxb.run_report_lifecycle.v1', compiler=str(compiler),
                  compiler_sha256=hashlib.sha256(compiler.read_bytes()).hexdigest(),
                  checks=checks, total=len(checks), passed=sum(c['passed'] for c in checks), commands=commands,
                  scope='Compiler invocation reports only; early source validation may have no diagnostic file. Native/JS/WASM external runtime journals are not implemented here.')
    (output / 'summary.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(result['passed']) + '/' + str(result['total']) + ' checks')
    return 0 if all(c['passed'] for c in checks) else 1


if __name__ == '__main__':
    raise SystemExit(main())
