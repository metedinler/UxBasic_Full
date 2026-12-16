"""Execute byte-exact compiler helper fragments on the existing graph cases."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--helper-sha256', required=True)
    a = p.parse_args()
    out = a.out.resolve()
    assert (ROOT / 'build') in out.parents
    out.mkdir(parents=True, exist_ok=False)
    generated = HERE / 'generated' / out.name
    generated.mkdir(parents=True, exist_ok=False)
    report = {'schema': 'uxb.p13a.exact-fragment-unit.v1', 'fragments': [], 'sources': {},
              'scope': 'helper semantics on synthetic graphs; not CLI/backend acceptance'}
    chunks = []

    def extract(relative, pattern):
        data = (ROOT / relative).read_bytes()
        report['sources'][relative] = hashlib.sha256(data).hexdigest()
        matches = list(re.finditer(pattern.encode(), data, re.M | re.S))
        assert len(matches) == 1, (relative, pattern, len(matches))
        m = matches[0]
        report['fragments'].append({'source': relative, 'byteStart': m.start(),
            'byteEnd': m.end(), 'sha256': hashlib.sha256(m.group()).hexdigest()})
        chunks.append(m.group())

    helper = 'src/codegen/x64/mir_x64_codegen.fbs'
    assert six.digest(ROOT / helper) == a.helper_sha256.lower()
    extract('src/common/source_location.fbs', r'^Type SourceLocation\r?\n.*?^End Type\r?\n')
    for name in ('MIRIRInstruction', 'MIRBasicBlock', 'MIRFunction'):
        extract('src/semantic/mir_model.fbs', rf'^Type {name}\r?\n.*?^End Type\r?\n')
    for name in ('JMP', 'JZ', 'JNZ', 'RET'):
        extract('src/semantic/mir_model.fbs', rf'^Const MIR_OP_{name} As String[^\r\n]*\r?\n')
    for name in ('MIRX64IsIntegerLiteral', 'MIRX64TryParseBlockId'):
        extract('src/codegen/x64/mir_x64_emit_helpers.fbs', rf'^Function {name}\(.*?^End Function\r?\n')
    extract(helper, r'^Private Function MIRX64StringTempLiveFromBlock\(.*?^End Function\r?\n')
    extract('src/semantic/mir_tail.fbs', r'^Private Sub MIRCfgAddEdge\(.*?^End Sub\r?\n')
    extract('src/semantic/mir_tail.fbs', r'^Private Function MIRFinalizeCfgForFunction\(.*?^End Function\r?\n')
    driver = HERE / 'driver.bas'
    tests = driver.read_bytes()
    marker = b'Private Sub P13CfgInit('
    assert tests.count(marker) == 1
    chunks.append(tests[tests.index(marker):])
    report['driverSha256'] = six.digest(driver)
    source = generated / 'exact_helper_unit.bas'
    source.write_bytes(b'\n'.join(chunks))
    report['generatedSource'] = str(source)
    report['generatedSourceSha256'] = six.digest(source)
    fbc = ROOT / 'tools/FreeBASIC-1.10.1-win64/fbc64.exe'
    os.environ['PATH'] = os.pathsep.join(['C:/msys64/ucrt64/bin',
        str(ROOT / 'tools/FreeBASIC-1.10.1-win64/bin/win64'), os.environ.get('PATH', '')])
    exe = out / 'unit.exe'
    command = [fbc, '-lang', 'fb', '-gen', 'gas64', '-w', 'all', '-exx', '-t', '65536',
               '-O', '2', '-o', out / 'unit.o', '-x', exe, source]
    report['fbcSha256'] = six.digest(fbc)
    report['build'] = six.run(command, generated, 60)
    if report['build']['exitCode'] == 0 and not report['build']['timedOut']:
        report['exeSha256'] = six.digest(exe)
        report['execution'] = six.run([exe], out, 10)
        report['status'] = 'PASS' if report['execution']['exitCode'] == 0 and not report['execution']['timedOut'] else 'ACCEPTANCE_MISMATCH'
        print(report['execution']['stdout'], flush=True)
    else:
        report['status'] = 'BUILD_ERROR'
        print(report['build']['stdout'] + report['build']['stderr'], flush=True)
    report['sourceDriftAfter'] = [n for n,h in report['sources'].items() if six.digest(ROOT / n) != h]
    if report['sourceDriftAfter']:
        report['status'] = 'SOURCE_DRIFT'
    (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(report['status'], flush=True)
    return int(report['status'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
