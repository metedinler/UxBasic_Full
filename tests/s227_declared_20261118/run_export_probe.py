"""Verify production bridge/JSON export metadata; never claim product import."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host-manifest', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    manifest = args.host_manifest.resolve()
    host = json.loads(manifest.read_text(encoding='utf-8'))
    assert host['status'] == 'READY_FOR_TARGETED_TESTS'
    assert digest(host['driverSource']) == host['driverSourceSha256']
    snapshot_path = Path(host['liveSourceSnapshot']['path'])
    assert digest(snapshot_path) == host['liveSourceSnapshot']['sha256']
    snapshot = json.loads(snapshot_path.read_text(encoding='utf-8'))
    source_drift = [name for name, sha in snapshot['sourceFiles'].items()
                    if digest(ROOT / name) != sha]
    assert not source_drift
    dependencies = host['hostDependencies']
    assert all(digest(item['path']) == item['sha256'] for item in dependencies)
    exe = manifest.parent / 'host/driver.exe'
    assert digest(exe) == host['driverExeSha256']
    fixture = ROOT / 'tests/step4/type_field_direct_backend.bas'
    out = args.out.resolve()
    assert ROOT / 'build' in out.parents
    out.mkdir(parents=True, exist_ok=False)
    fixture_sha = digest(fixture)
    result = six.run([exe, out, fixture], ROOT, 120)
    (out / 'stdout.txt').write_text(result['stdout'], encoding='utf-8')
    (out / 'stderr.txt').write_text(result['stderr'], encoding='utf-8')
    expected = {
        'scalar': ('I32', 'TYPE_I32'),
        'named_record_tag': ('Point', 'POINT'),
        'prefixed_record_tag': ('TYPE_Point', 'TYPE_OBJECT'),
        'named_class_tag': ('ReviewClass', 'REVIEWCLASS'),
        'prefixed_class_tag': ('TYPE_ReviewClass', 'TYPE_OBJECT'),
        'library_tag': ('RATIONAL', 'RATIONAL'),
        'scalar_alias': ('TYPE_I32', 'TYPE_I32'),
        'parsed_record_load': ('TPOINT', 'TPOINT'),
    }
    rows = []
    for name, (declared, carrier) in expected.items():
        path = out / (name + '.json')
        row = {'case': name, 'expectedDeclared': declared, 'expectedCarrier': carrier}
        try:
            payload = json.loads(path.read_text(encoding='utf-8-sig'))
            ins = payload['instructions'][0]
            fn = payload['functions'][0]
            target = 'parsed_record_probe' if name == 'parsed_record_load' else 'caller_result_slot'
            row['checks'] = {
                'driver_exit_zero': result['exitCode'] == 0 and not result['timedOut'],
                'one_instruction': len(payload['instructions']) == 1,
                'result_identity': ins['result'] == target,
                'exact_declared_type': ins['declared_type'] == declared,
                'execution_carrier_unchanged': ins['type'] == carrier,
                'function_signature': fn['return_type'] == ('I64' if name == 'parsed_record_load' else declared),
            }
            row['instruction'] = ins
            row['artifactSha256'] = digest(path)
            row['passed'] = all(row['checks'].values())
        except (OSError, ValueError, KeyError, IndexError) as error:
            row.update(passed=False, error=str(error))
        rows.append(row)
    final_source_drift = [name for name, sha in snapshot['sourceFiles'].items()
                          if digest(ROOT / name) != sha]
    report = {
        'schema': 'uxb.s227a.synthetic-and-parsed-type-export.v1',
        'hostManifest': str(manifest), 'hostManifestSha256': digest(manifest),
        'hostExeSha256': digest(exe), 'sourceFingerprint': snapshot['sourceFingerprint'],
        'sourceCount': len(snapshot['sourceFiles']), 'sourceDrift': final_source_drift,
        'runnerSha256': digest(__file__), 'fixture': str(fixture),
        'fixtureSha256': fixture_sha, 'fixtureUnchanged': digest(fixture) == fixture_sha,
        'run': result, 'total': len(rows), 'passed': sum(row['passed'] for row in rows),
        'results': rows, 'productImportTested': False,
        'aggregateLayoutTransferTested': False, 'recordReturnExecutionTested': False,
        'scope': 'Production bridge helper, append/copy, signature and JSON writer. Seven synthetic CALL type tags and one parsed real TYPE declaration plus synthetic LOAD_VAR metadata. External JSON parsing is only the test oracle.',
        'generalS030Closed': False,
    }
    report['status'] = ('PASS_EXPORT_METADATA_ONLY' if report['passed'] == len(rows)
                        and not final_source_drift and report['fixtureUnchanged']
                        else 'EXPORT_PROBE_FAILED')
    (out / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(report['status'], str(report['passed']) + '/' + str(len(rows)))
    return int(report['status'] != 'PASS_EXPORT_METADATA_ONLY')


if __name__ == '__main__':
    raise SystemExit(main())
