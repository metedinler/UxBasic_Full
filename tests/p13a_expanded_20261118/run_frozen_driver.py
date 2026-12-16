"""Run fresh MIR variants with an explicitly pinned test-only host executable.

This measures that host's frozen compiler implementation, never the live tree.
No compiler, runtime or production input is built or changed here.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)
spec = importlib.util.spec_from_file_location('old', ROOT / 'tests/p13a_stmtseq_20261117/run_targeted_attempt2.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--driver', required=True, type=Path)
    p.add_argument('--driver-sha256', required=True)
    p.add_argument('--provenance', required=True, type=Path)
    p.add_argument('--provenance-sha256', required=True)
    p.add_argument('--source', required=True, type=Path)
    p.add_argument('--expected', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args()
    out, driver, source = a.out.resolve(), a.driver.resolve(), a.source.resolve()
    assert (ROOT / 'build') in out.parents
    out.mkdir(parents=True, exist_ok=False)
    report = {'schema': 'uxb.p13a.frozen-driver.v1', 'scope': 'native MIR positive vs zero metadata',
              'liveSourceAcceptance': False, 'driver': str(driver), 'driverSha256': six.digest(driver),
              'source': str(source), 'sourceSha256': six.digest(source),
              'expected': six.normalized(a.expected.read_text(encoding='utf-8-sig')),
              'expectedSha256': six.digest(a.expected), 'stages': [], 'variants': [], 'status': 'PREPARING'}

    def save():
        (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    def stage(name, command, cwd, timeout):
        row = {'name': name, **six.run(command, cwd, timeout)}
        report['stages'].append(row)
        save()
        if row['timedOut'] or row['exitCode'] != 0:
            raise RuntimeError('Process failure: ' + name)
        return row

    try:
        assert report['driverSha256'] == a.driver_sha256.lower()
        assert six.digest(a.provenance) == a.provenance_sha256.lower()
        provenance = json.loads(a.provenance.read_text(encoding='utf-8-sig'))
        assert provenance['driverExeSha256'] == report['driverSha256']
        report['frozenSourceProvenance'] = {'path': str(a.provenance.resolve()), 'sha256': six.digest(a.provenance),
                                           'snapshot': provenance['liveSourceSnapshot']}
        for item in provenance['hostDependencies']:
            assert six.digest(item['path']) == item['sha256']
        probe = ROOT / 'build/runtime/ownership_probe/each_20261116'
        assert six.digest(probe / 'uxb_runtime.dll') == '96209f3e818277b2049d330e2cebb6e952b4ac85e716e551430cca2b26764e25'
        os.environ['UXB_NATIVE_RUNTIME_DIR'] = str(probe)
        os.environ['UXB_RT_BACKEND'] = 'std'
        os.environ['PATH'] = os.pathsep.join([str(Path('C:/msys64/ucrt64/bin')),
            str(ROOT / 'tools/FreeBASIC-1.10.1-win64/bin/win64'), os.environ.get('PATH', '')])
        for name in ('positive', 'stmtseq_zero'):
            (out / name).mkdir()
        stage('fresh_native_emission', [driver, source, out], ROOT, 180)
        for name in ('positive', 'stmtseq_zero'):
            folder = out / name
            before, after = old.metadata(folder / 'before.tsv'), old.metadata(folder / 'after.tsv')
            assert before and len(before) == len(after)
            for b, c in zip(before, after):
                assert {k:v for k,v in b.items() if k != 'stmtSeq'} == {k:v for k,v in c.items() if k != 'stmtSeq'}
                assert int(c['stmtSeq']) == (0 if name == 'stmtseq_zero' else int(b['stmtSeq']))
            bj = json.loads((folder / 'before.json').read_text(encoding='utf-8-sig'))
            aj = json.loads((folder / 'after.json').read_text(encoding='utf-8-sig'))
            assert old.strip_stmtseq(bj) == old.strip_stmtseq(aj)
            assert six.digest(folder / 'uxb_runtime.dll') == six.digest(probe / 'uxb_runtime.dll')
            run = stage(name, [folder / 'program.exe'], folder, 90)
            actual = six.normalized(run['stdout'] + '\n' + run['stderr'])
            report['variants'].append({'name': name, 'actual': actual,
                'passed': actual == report['expected'], 'metadataOnlyMutationVerified': True,
                'instructionCount': len(before), 'positiveStmtSeqBefore': sum(int(r['stmtSeq']) > 0 for r in before)})
            save()
        report['status'] = 'PASS' if all(v['passed'] for v in report['variants']) else 'ACCEPTANCE_MISMATCH'
    except Exception as exc:
        report['status'], report['error'] = 'ERROR', repr(exc)
    finally:
        report['driverIdentityUnchanged'] = six.digest(driver) == a.driver_sha256.lower()
        report['sourceIdentityUnchanged'] = six.digest(source) == report['sourceSha256']
        report['artifacts'] = {str(f.relative_to(out)): six.digest(f) for f in out.rglob('*')
            if f.is_file() and f.name != 'results.json'}
        save()
    print(json.dumps({'status': report['status'], 'variants': report['variants'], 'error': report.get('error')}, ensure_ascii=False), flush=True)
    return int(report['status'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
