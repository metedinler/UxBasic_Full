"""Build the existing private MIR mutation driver against a pinned source tree."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--candidate-dir', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--driver', type=Path,
                   default=ROOT / 'tests/p13a_stmtseq_20261117/driver.bas',
                   help='Existing test-only same-translation-unit driver under tests/')
    a = p.parse_args()
    candidate, out = a.candidate_dir.resolve(), a.out.resolve()
    assert (ROOT / 'build') in out.parents
    out.mkdir(parents=True, exist_ok=False)
    build = json.loads((candidate / 'CANDIDATE_BUILD_MANIFEST.json').read_text(encoding='utf-8'))
    assert build['status'] == 'BUILT_VERSION_OK_TEST_PENDING'
    snapshot_path = Path(build['sourceSnapshot'])
    assert six.digest(snapshot_path) == build['sourceSnapshotSha256']
    snap = json.loads(snapshot_path.read_text(encoding='utf-8'))

    def drift():
        return [n for n,h in snap['sourceFiles'].items() if six.digest(ROOT / n) != h]

    assert not drift(), 'Pinned source changed before host build'
    host = out / 'host'
    host.mkdir()
    driver = a.driver.resolve()
    assert (ROOT / 'tests') in driver.parents and driver.is_file()
    schema = ('uxb.p13a.host-build.v1' if driver == ROOT / 'tests/p13a_stmtseq_20261117/driver.bas'
              else 'uxb.private-mir.host-build.v2')
    record = {'schema': schema, 'status': 'BUILDING',
              'driverSource': str(driver), 'driverSourceSha256': six.digest(driver),
              'liveSourceSnapshot': {'path': str(snapshot_path), 'sha256': six.digest(snapshot_path),
                                     'sourceCount': len(snap['sourceFiles'])},
              'hostDependencies': [], 'compilerProductBuilt': False, 'runtimeBuilt': False}
    for name,h in build['privateDependencies'].items():
        src, dst = candidate / name, host / name
        assert six.digest(src) == h
        shutil.copy2(src, dst)
        assert six.digest(dst) == h
        record['hostDependencies'].append({'path': str(dst), 'sha256': h})
    os.environ['PATH'] = os.pathsep.join(['C:/msys64/ucrt64/bin',
        str(ROOT / 'tools/FreeBASIC-1.10.1-win64/bin/win64'), os.environ.get('PATH', '')])
    fbc = ROOT / 'tools/FreeBASIC-1.10.1-win64/fbc64.exe'
    exe = host / 'driver.exe'
    cmd = [fbc, '-v', '-lang', 'fb', '-gen', 'gas64', '-w', 'all', '-exx', '-mt',
           '-t', '65536', '-O', '2', '-strip', '-i', ROOT / 'src',
           '-o', host / 'driver.o', '-x', exe, driver]
    manifest = out / 'HOST_BUILD_MANIFEST.json'
    manifest.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    record['fbcSha256'] = six.digest(fbc)
    record['build'] = six.run(cmd, driver.parent, 600)
    record['sourceDriftAfter'] = drift()
    if record['build']['exitCode'] == 0 and not record['build']['timedOut'] and not record['sourceDriftAfter']:
        record['driverExeSha256'] = six.digest(exe)
        record['status'] = 'READY_FOR_TARGETED_TESTS'
    else:
        record['status'] = 'BUILD_OR_SOURCE_ERROR'
        print(record['build']['stdout'][-4000:] + record['build']['stderr'][-2000:], flush=True)
    manifest.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(record['status'], flush=True)
    return int(record['status'] != 'READY_FOR_TARGETED_TESTS')


if __name__ == '__main__':
    raise SystemExit(main())
