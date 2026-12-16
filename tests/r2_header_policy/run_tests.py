"""S-492: real header declarations, rejected bodies, and measured source origins."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six_support', ROOT / 'tests/support/run_six_engine_parity.py')
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
CODE = 'UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--compiler', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--runtime-dir', type=Path, default=Path(os.environ.get('UXB_NATIVE_RUNTIME_DIR', ROOT / 'bin')))
    args = ap.parse_args()
    compiler, out = args.compiler.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    fixtures = Path(__file__).parent / 'generated' / out.name
    fixtures.mkdir(parents=True, exist_ok=False)
    positive = fixtures / 'positive'
    positive.mkdir()
    (positive / 'expected').mkdir()
    runtime = args.runtime_dir.resolve()
    os.environ['UXB_NATIVE_RUNTIME_DIR'] = str(runtime)
    report = dict(schema='uxb.r2.header_policy.v1', compiler=str(compiler),
                  compilerSha256=support.digest(compiler), checks=[],
                  nativeRuntime={name: support.digest(runtime / name) for name in ['uxb_runtime.dll', 'libuxb_runtime.dll.a']})

    def save():
        report.update(passed=sum(c['passed'] for c in report['checks']),
                      failed=sum(not c['passed'] for c in report['checks']))
        (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')

    def write(folder, name, text):
        path = folder / name
        path.write_text(text, encoding='utf8', newline='\n')
        return path

    def add(name, passed, **evidence):
        report['checks'].append(dict(name=name, passed=bool(passed), **evidence))
        save()
        print(f"{'PASS' if passed else 'FAIL'} {name}", flush=True)

    def program(name, body, files, expected='42'):
        write(positive, name + '.uxb', body)
        for filename, text in files.items():
            write(positive, filename, text)
        write(positive / 'expected', name + '.txt', expected + '\n')

    program('constants', 'INCLUDE "constants.uxh"\nPRINT answer\n', {'constants.uxh': 'CONST answer AS I32 = 42\n'})
    program('declarations', 'INCLUDE "declarations.uxbh"\nFUNCTION Twice(BYVAL n AS I32) AS I32\nRETURN n * 2\nEND FUNCTION\nPRINT Twice(21)\n',
            {'declarations.uxbh': 'DECLARE FUNCTION Twice(BYVAL n AS I32) AS I32\nTYPE HeaderPoint\nvalue AS I32\nEND TYPE\n'})
    program('namespace', 'INCLUDE "namespace.uxbh"\nPRINT HeaderValues.answer\n',
            {'namespace.uxbh': 'NAMESPACE HeaderValues\nCONST answer AS I32 = 42\nEND NAMESPACE\n'})
    program('forwarder', 'INCLUDE "forwarder.uxbh"\nPRINT HeaderValue()\n',
            {'forwarder.uxbh': 'INCLUDE "implementation.bas"\n',
             'implementation.bas': 'FUNCTION HeaderValue() AS I32\nRETURN 42\nEND FUNCTION\n'})
    program('macro', 'INCLUDE "macro.uxh"\nPRINT ANSWER\n', {'macro.uxh': '%%DEFINE ANSWER 42\n'})
    program('inactive', 'INCLUDE "inactive.uxh"\nPRINT answer\n',
            {'inactive.uxh': "' PRINT 777 is a comment\n%%IF FALSE\nPRINT 777\n%%ENDIF\nCONST answer AS I32 = 42\n"})
    program('template', 'INCLUDE "template.uxbh"\nPRINT answer\n',
            {'template.uxbh': '%%TEMPLATE_BEGIN makeconstant\nCONST answer AS I32 = 42\n%%TEMPLATE_END\n%%TEMPLATE_USE makeconstant\n'})
    program('class_forward', 'INCLUDE "class_forward.uxbh"\nPRINT 42\n',
            {'class_forward.uxbh': 'CLASS HeaderOpaque\n'})
    program('raw_nested', '%%INCLUDE "raw_outer.uxbh"\nPRINT answer\n',
            {'raw_outer.uxbh': '%%INCLUDE "raw_inner.uxh"\n', 'raw_inner.uxh': 'CONST answer AS I32 = 42\n'})
    parity_out = out / 'six_engines'
    stage = support.run([sys.executable, ROOT / 'tests/support/run_six_engine_parity.py', '--compiler', compiler,
                         '--suite', positive, '--out', parity_out], ROOT, 1800)
    (out / 'six_engines.log').write_text(stage['stdout'] + stage['stderr'], encoding='utf8')
    if (parity_out / 'results.json').is_file():
        parity = json.loads((parity_out / 'results.json').read_text(encoding='utf8'))
        for c in parity['cases']:
            add(f"execute/{Path(c['source']).stem}/{c['engine']}", c['passed'], case=c)
    else:
        add('positive_runner', False, stage=stage)

    negatives = [
        ('print', "' first line\nPRINT 777\n", 2, 1),
        ('input', 'INPUT answer\n', 1, 1),
        ('loop', 'DO\nLOOP\n', 1, 1),
        ('dim', 'DIM answer AS I32 = 777\n', 1, 1),
        ('main', 'MAIN\nEND MAIN\n', 1, 1),
        ('routine', 'SUB HeaderBody()\nEND SUB\n', 1, 1),
        ('namespace_body', 'NAMESPACE HeaderValues\nPRINT 777\nEND NAMESPACE\n', 2, 1),
        ('macro_body', '%%DEFINE RUNME PRINT 777\nRUNME\n', 2, 1),
        ('template_body', '%%TEMPLATE_BEGIN body\nPRINT 777\n%%TEMPLATE_END\n%%TEMPLATE_USE body\n', 4, 1),
        ('pp_loop_body', '%%REPEAT 2\nPRINT 777\n%%ENDREPEAT\n', 1, 1),
        ('colon_body', 'CONST answer AS I32 = 42: PRINT 777\n', 1, 27),
        ('raw_print', 'PRINT 777\n', 1, 1),
        ('nested_print', 'PRINT 777\n', 1, 1),
        ('inside_routine', 'PRINT 777\n', 1, 1),
        ('class_body', 'CLASS HeaderBody\nEND CLASS\n', 1, 1),
        ('class_body_member', 'CLASS HeaderBody\nDIM value AS I32\nEND CLASS\n', 1, 1),
    ]
    routes = [('AST', ['run']), ('MIR', ['run', '--interpreter-backend', 'MIR']),
              ('MIR-x64', ['bld']), ('AST-x64', ['bld', '--x64-mode', 'AST']), ('JS', ['jsw']), ('WASM', ['wat'])]
    for name, body, line, column in negatives:
        suffix = 'uxh' if len(name) % 2 else 'uxbh'
        header = write(fixtures, name + '.' + suffix, body)
        main_text = f'INCLUDE "{header.name}"\nPRINT 42\n'
        if name == 'raw_print':
            main_text = f'%%INCLUDE "{header.name}"\nPRINT 42\n'
        elif name == 'nested_print':
            outer = write(fixtures, 'nested_outer.uxbh', f'INCLUDE "{header.name}"\n')
            main_text = f'INCLUDE "{outer.name}"\nPRINT 42\n'
        elif name == 'inside_routine':
            main_text = f'FUNCTION HeaderValue() AS I32\nINCLUDE "{header.name}"\nRETURN 42\nEND FUNCTION\nPRINT HeaderValue()\n'
        source = write(fixtures, name + '.uxb', main_text)
        for engine, route in routes:
            folder = out / f'reject_{name}_{engine}'
            folder.mkdir()
            stage = support.run([compiler, *route, source, '--out-root', folder,
                                 '--tokens-json-out', folder / 'tokens.json', '--all-diagnostics-json-out', folder / 'diagnostics.json'], ROOT, 90)
            actual = stage['stdout'] + stage['stderr']
            tokens = json.loads((folder / 'tokens.json').read_text(encoding='utf-8-sig')) if (folder / 'tokens.json').is_file() else []
            anchored = any(Path(t['sourceFile']).name == header.name and t['lineNo'] == line and t['colNo'] == column for t in tokens)
            # The unified typed diagnostic must name the actual header, not the
            # including program. Keep the full JSON for independently inspecting it.
            diagnostic = json.loads((folder / 'diagnostics.json').read_text(encoding='utf-8-sig')) if (folder / 'diagnostics.json').is_file() else None
            typed = [d for d in (diagnostic or {}).get('diagnostics', [])
                     if d.get('code') == CODE and Path(d.get('source', {}).get('file', '')).name == header.name
                     and d['source'].get('line') == line and d['source'].get('col') == column and d['source'].get('known')]
            passed = stage['exitCode'] != 0 and not stage['timedOut'] and CODE in actual and header.name in actual and f'[{line}:{column}]' in actual and anchored and bool(typed)
            add(f'reject/{name}/{engine}', passed, stage=stage, expectedFile=header.name,
                expectedLine=line, expectedColumn=column, anchoredToken=anchored, diagnostics=diagnostic)

    # Token origin checks include original suffix lines after generated inserts,
    # nested includes, macro expansion, UTF-8 bytes and CRLF source offsets.
    lexical = fixtures / 'lexical'
    lexical.mkdir()
    write(lexical, 'nested.uxbh', 'CONST nestedvalue AS I32 = 42\n')
    write(lexical, 'outer.uxh', "' outer comment\nINCLUDE \"nested.uxbh\"\nCONST outervalue AS I32 = 1\n")
    source = write(lexical, 'origins.uxb', '%%TEMPLATE_BEGIN emit\nPRINT 1\nPRINT 2\n%%TEMPLATE_END\n%%TEMPLATE_USE emit\nINCLUDE "outer.uxh"\nPRINT 42\n')
    folder = out / 'origins'
    folder.mkdir()
    stage = support.run([compiler, 'lex', source, '--out-root', folder, '--tokens-json-out', folder / 'tokens.json',
                         '--preprocess-result-json-out', folder / 'preprocess.json', '--preprocessed-out', folder / 'expanded.txt'], ROOT, 90)
    tokens = json.loads((folder / 'tokens.json').read_text(encoding='utf-8-sig'))
    pp = json.loads((folder / 'preprocess.json').read_text(encoding='utf-8-sig'))
    spans = pp.get('sourceOrigins', [])
    expanded = (folder / 'expanded.txt').read_bytes()
    # Artifact text may normalize its newline on Windows; span offsets refer to
    # the actual LF expanded source, not to the report writer's CRLF encoding.
    mapped_length = len(expanded.replace(b'\r\n', b'\n'))
    coverage = bool(spans) and spans[0]['start'] == 1 and all(b['start'] == a['start'] + a['length'] for a, b in zip(spans, spans[1:]))
    coverage &= spans[-1]['start'] + spans[-1]['length'] - 1 == mapped_length
    add('origin/contiguous_coverage', stage['exitCode'] == 0 and coverage, stage=stage, spans=spans, expandedBytes=mapped_length)
    expected = [('nestedvalue', 'nested.uxbh', 1), ('outervalue', 'outer.uxh', 3), ('42', 'origins.uxb', 7)]
    for lexeme, filename, line in expected:
        source_bytes = (lexical / filename).read_bytes()
        expected_offset = source_bytes.rindex(lexeme.encode('utf8')) + 1
        matches = [t for t in tokens if t['rawLexeme'] == lexeme and Path(t['sourceFile']).name == filename
                   and t['lineNo'] == line and t['offset'] == expected_offset]
        add('origin/' + lexeme, bool(matches), expectedFile=filename, expectedLine=line,
            expectedByteOffset=expected_offset, matchingTokens=matches)
    utf_header = lexical / 'utf.uxh'
    utf_header_data = "' Türkçe başlık\r\nCONST utfvalue AS I32 = 42\r\n".encode('utf8')
    utf_header.write_bytes(utf_header_data)
    utf_source = lexical / 'utf.uxb'
    utf_source_data = "' İki baytlı harfler\r\nINCLUDE \"utf.uxh\"\r\nPRINT 42\r\n".encode('utf8')
    utf_source.write_bytes(utf_source_data)
    folder = out / 'utf_origins'
    folder.mkdir()
    stage = support.run([compiler, 'lex', utf_source, '--out-root', folder, '--tokens-json-out', folder / 'tokens.json'], ROOT, 90)
    tokens = json.loads((folder / 'tokens.json').read_text(encoding='utf-8-sig'))
    for lexeme, filename, line, offset in [('CONST', 'utf.uxh', 2, utf_header_data.index(b'CONST') + 1),
                                           ('PRINT', 'utf.uxb', 3, utf_source_data.index(b'PRINT') + 1)]:
        matching = [t for t in tokens if t['rawLexeme'] == lexeme and Path(t['sourceFile']).name == filename
                    and t['lineNo'] == line and t['colNo'] == 1 and t['offset'] == offset]
        add('origin/utf_crlf_' + lexeme, stage['exitCode'] == 0 and bool(matching), stage=stage,
            expectedLine=line, expectedByteOffset=offset, matchingTokens=matching)
    report['fixtureHashes'] = {p.relative_to(fixtures).as_posix(): support.digest(p) for p in fixtures.rglob('*') if p.is_file()}
    report['compilerUnchanged'] = support.digest(compiler) == report['compilerSha256']
    save()
    print(f"Toplam: {len(report['checks'])} PASS: {report['passed']} FAIL: {report['failed']}", flush=True)
    return int(report['failed'] != 0 or not report['compilerUnchanged'])


if __name__ == '__main__':
    raise SystemExit(main())
