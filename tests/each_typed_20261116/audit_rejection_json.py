"""Audit the existing 78 captured rejections without invoking a compiler.

Terminal JSON, sidecar JSON and source-program oracles are independent inputs.
This does not certify positive language support or diagnostic-code specificity.
"""
import argparse
import hashlib
import json
from pathlib import Path

ENGINES = {'AST', 'MIR', 'MIR-x64', 'AST-x64', 'JS', 'WASM'}
FIELDS = ('code', 'layer', 'phase', 'message_en', 'message_tr', 'source')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def json_stream(text):
    """Read every adjacent pretty-printed JSON value; reject trailing junk."""
    decoder, values, pos = json.JSONDecoder(), [], 0
    text = text.lstrip('\ufeff')
    while pos < len(text):
        if text[pos].isspace():
            pos += 1
            continue
        value, pos = decoder.raw_decode(text, pos)
        if not isinstance(value, dict):
            raise ValueError('Terminal JSON value is not an object')
        values.append(value)
    return values


def signature(diagnostic):
    return {key: diagnostic.get(key) for key in FIELDS}


def audit_row(row, oracle):
    failures, objects = [], []
    stage = row.get('stage', {})
    if not row.get('passed') or stage.get('exitCode') in (None, 0) or stage.get('timedOut'):
        failures.append('Original rejection/layer/message acceptance failed')
    try:
        objects = json_stream(stage.get('stdout', ''))
    except (ValueError, TypeError) as exc:
        failures.append('Invalid terminal JSON stream: ' + str(exc))
    terminal_errors = [d for d in objects if d.get('severity') == 'error']
    side_errors = [d for d in (row.get('structured') or {}).get('diagnostics', [])
                   if d.get('severity') == 'error']
    first = terminal_errors[0] if terminal_errors else {}
    side = side_errors[0] if side_errors else {}
    if not first or not side:
        failures.append('Missing primary error in terminal or sidecar')
    else:
        for key in FIELDS:
            if key not in first or key not in side or first[key] != side[key]:
                failures.append('Terminal/sidecar mismatch: ' + key)
        if first.get('layer', '').lower() != row['expectedDiagnosticLayer']:
            failures.append('Primary terminal error has wrong layer')
        if len(terminal_errors) != len(side_errors):
            failures.append('Terminal/sidecar error counts differ')
        if any(signature(d) not in [signature(s) for s in side_errors] for d in terminal_errors):
            failures.append('Extra terminal error is not a sidecar diagnostic')
    # The fixed cases have no warning oracle. A report-path notice is INFO,
    # not another failure, and cannot replace the primary diagnostic.
    if any(d.get('severity') not in ('error', 'info') for d in objects):
        failures.append('Supplemental terminal JSON is neither ERROR nor INFO')
    source = Path(row['source']).resolve()
    if not source.is_file() or digest(source) != row.get('sourceSha256'):
        failures.append('Source changed after capture or is missing')
    if not oracle:
        failures.append('No source-program oracle')
    elif source.is_file() and digest(source) != oracle.get('sourceSha256'):
        failures.append('Source does not match oracle hash')
    location = side.get('source') or {}
    line, col = location.get('line'), location.get('col')
    known = location.get('known') is True
    if not known or type(line) is not int or type(col) is not int or line < 1 or col < 1:
        failures.append('Primary source location is unknown or invalid')
    else:
        try:
            if Path(location.get('file', '')).resolve() != source:
                failures.append('Diagnostic points to a different source file')
            lines = source.read_text(encoding='utf-8-sig').splitlines()
            if line > len(lines) or col > len(lines[line - 1]) + 1:
                failures.append('Diagnostic location is outside physical source')
            if oracle and not any(site['line'] == line and site['colStart'] <= col <= site['colEnd']
                                  for site in oracle['allowedSites']):
                failures.append('Diagnostic is outside the source-program error site')
        except (OSError, ValueError, TypeError) as exc:
            failures.append('Cannot validate source location: ' + str(exc))
    return {'source': str(source), 'engine': row['engine'],
            'expectedLayer': row['expectedDiagnosticLayer'], 'passed': not failures,
            'failures': failures, 'terminalObjects': objects,
            'primarySidecar': side, 'knownSourceLocation': known}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results', required=True, type=Path)
    parser.add_argument('--source-oracles', required=True, type=Path)
    parser.add_argument('--compiler-sha256', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    raw = json.loads(args.results.read_text(encoding='utf-8-sig'))
    oracles = json.loads(args.source_oracles.read_text(encoding='utf-8-sig'))['cases']
    oracles = {str(Path(k).resolve()): v for k, v in oracles.items()}
    issues = []
    expected_sha = args.compiler_sha256.lower()
    compiler = Path(raw['compiler'])
    if raw.get('compilerSha256', '').lower() != expected_sha or digest(compiler) != expected_sha:
        issues.append('Captured/current compiler does not match selected candidate')
    rows = raw.get('cases', [])
    identities = [(str(Path(r['source']).resolve()), r['engine']) for r in rows]
    if len(rows) != 78 or len(set(identities)) != 78:
        issues.append('Expected exactly 78 distinct source/engine cells')
    sources = {s for s, _ in identities}
    if len(sources) != 13 or sources != set(oracles):
        issues.append('Expected exactly the 13 source-program oracles')
    if any({e for s, e in identities if s == source} != ENGINES for source in sources):
        issues.append('A source lacks one of the six required frontends')
    audited = [audit_row(r, oracles.get(str(Path(r['source']).resolve()))) for r in rows]
    for source in sources:
        cells = [r for r in audited if r['source'] == source]
        ast = next((r for r in cells if r['engine'] == 'AST'), None)
        if ast:
            wanted = signature(ast['primarySidecar'])
            for cell in cells:
                if signature(cell['primarySidecar']) != wanted:
                    cell['failures'].append('Diagnostic fields differ from AST frontend')
                    cell['passed'] = False
    report = {'schema': 'uxb.rejection.terminal_source_audit.v1',
              'compiler': str(compiler), 'compilerSha256': expected_sha,
              'results': str(args.results.resolve()), 'resultsSha256': digest(args.results),
              'sourceOracles': str(args.source_oracles.resolve()),
              'sourceOraclesSha256': digest(args.source_oracles),
              'positiveFeatureSupport': False, 'compilerInvokedByAuditor': False,
              'structuralIssues': issues, 'passed': sum(r['passed'] for r in audited),
              'total': len(audited), 'cases': audited,
              'genericSemanticCodeCount': sum(r['primarySidecar'].get('code') == 'UXB_SEMANTIC_FAILED'
                                              for r in audited),
              'diagnosticCodeSpecificityCertified': False}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x', encoding='utf-8') as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    print(f"Strict terminal/source: {report['passed']}/{report['total']}; structural issues={len(issues)}")
    return int(bool(issues) or report['total'] != 78 or report['passed'] != 78)


if __name__ == '__main__':
    raise SystemExit(main())
