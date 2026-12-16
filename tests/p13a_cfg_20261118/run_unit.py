"""Compile and run the helper unit from an immutable materialized source snapshot."""
import argparse
import importlib.util
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--snapshot-dir', type=Path, required=True)
    a = p.parse_args()
    out = a.snapshot_dir.resolve()
    assert (ROOT / 'build') in out.parents
    result = out / 'results.json'
    assert not result.exists(), 'Preserve previous evidence; select a fresh snapshot directory'
    snapshot_file = out / 'SOURCE_SNAPSHOT.json'
    snapshot = json.loads(snapshot_file.read_text(encoding='utf-8-sig'))
    report = {'schema': 'uxb.p13a.cfg-helper-test.v2',
              'scope': 'real helper on synthetic graphs; ordinary-source reachability not certified',
              'sourceSnapshotSha256': six.digest(snapshot_file), 'liveSourceAcceptance': False,
              'runnerSha256': six.digest(Path(__file__)), 'status': 'PREPARING'}

    def save():
        result.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    def drift():
        return [name for name, h in snapshot['sourceFiles'].items()
                if six.digest(out / 'source' / name) != h]

    try:
        assert not drift()
        driver = out / 'source/driver.bas'
        assert six.digest(driver) == snapshot['driverSha256']
        for dep in snapshot['hostDependencies']:
            assert six.digest(dep['path']) == dep['sha256']
        os.environ['PATH'] = os.pathsep.join(['C:/msys64/ucrt64/bin',
            str(ROOT / 'tools/FreeBASIC-1.10.1-win64/bin/win64'), os.environ.get('PATH', '')])
        fbc = ROOT / 'tools/FreeBASIC-1.10.1-win64/fbc64.exe'
        host = out / 'host'
        exe = host / 'driver.exe'
        command = [fbc, '-v', '-lang', 'fb', '-gen', 'gas64', '-w', 'all', '-exx', '-mt',
                   '-t', '65536', '-O', '2', '-strip', '-i', out / 'source/src',
                   '-o', host / 'driver.o', '-x', exe, driver]
        report.update(fbcSha256=six.digest(fbc), status='BUILDING')
        save()
        report['build'] = six.run(command, out / 'source', 420)
        save()
        assert report['build']['exitCode'] == 0 and not report['build']['timedOut'], 'Unit host build failed'
        report['driverSha256'] = six.digest(exe)
        report['execution'] = six.run([exe], host, 30)
        report['status'] = 'PASS' if report['execution']['exitCode'] == 0 and not report['execution']['timedOut'] else 'ACCEPTANCE_MISMATCH'
        print(report['execution']['stdout'], report['execution']['stderr'], flush=True)
    except Exception as exc:
        report['status'], report['error'] = 'ERROR', repr(exc)
    finally:
        report['frozenSourceDrift'] = drift()
        if report['frozenSourceDrift']:
            report['status'] = 'SOURCE_DRIFT'
        save()
    print(report['status'], flush=True)
    return int(report['status'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
