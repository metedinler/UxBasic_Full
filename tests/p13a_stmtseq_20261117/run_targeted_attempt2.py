"""One isolated P13-a native metadata-boundary test; stop on first real error.

Production source, public CLI/importers, existing fixtures and candidate binaries
are read-only inputs. The host driver is a separate test program, not a published
compiler. No full suite or runtime rebuild is performed.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('six_engine', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def strip_stmtseq(value):
    if isinstance(value, dict):
        return {k: strip_stmtseq(v) for k, v in value.items() if k.lower() != 'stmtseq'}
    if isinstance(value, list):
        return [strip_stmtseq(v) for v in value]
    return value


def metadata(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return [{k: v.strip() for k, v in row.items()}
                for row in csv.DictReader(handle, delimiter='\t')]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--evidence', required=True, type=Path)
    parser.add_argument('--source-snapshot', type=Path,
                        help='Explicit live-source snapshot for a new backend patch')
    parser.add_argument('--source-snapshot-sha256',
                        help='Required SHA256 pin for the explicit source snapshot')
    args = parser.parse_args()
    if bool(args.source_snapshot) != bool(args.source_snapshot_sha256):
        parser.error('Source snapshot path and SHA256 must be supplied together')
    out, evidence = args.out.resolve(), args.evidence.resolve()
    allowed_build = ROOT / 'build'
    allowed_docs = ROOT / 'doc/tasarim'
    if allowed_build not in out.parents or allowed_docs not in evidence.parents:
        parser.error('Output must be under build; evidence must be under doc/tasarim')
    out.mkdir(parents=True, exist_ok=False)
    if evidence.exists():
        raise FileExistsError(evidence)
    record = {'schema': 'uxb.p13a.targeted.v1', 'status': 'PREPARING',
              'scope': 'One fixture, positive stmtSeq versus zero; native MIR only',
              'productionSourceChangedByRunner': False, 'publicImporterOrCliAdded': False,
              'compilerProductBuilt': False, 'runtimeBuilt': False,
              'fixture': str(HERE / 'fixture.uxb'), 'fixtureSha256': digest(HERE / 'fixture.uxb'),
              'driverSource': str(HERE / 'driver.bas'), 'driverSourceSha256': digest(HERE / 'driver.bas'),
              'runnerSourceSha256': digest(Path(__file__)),
              'stages': [], 'variants': []}
    evidence.parent.mkdir(parents=True, exist_ok=True)

    def save():
        evidence.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    def run_stage(name, command, cwd, timeout):
        record['status'] = 'RUNNING_' + name.upper()
        save()
        stage = {'name': name, **six.run(command, cwd, timeout)}
        record['stages'].append(stage)
        save()
        if stage['exitCode'] != 0 or stage['timedOut']:
            raise RuntimeError('Stopped after first process error: ' + name)
        return stage

    source_inputs = {}
    try:
        base = ROOT / 'build/compilers/codex_diag_anchor_20261117'
        manifest_path = base / 'CANDIDATE_BUILD_MANIFEST.v2.json'
        assert digest(manifest_path) == 'ea989c129d64c0f3413c34d4003a3b11841ff479d0533602a20e1d172ddbfef2'
        candidate = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
        references = {
            ROOT / 'build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe': 'd6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d',
            ROOT / candidate['output']: '889360ed66499a5fb5f150582b311f7e13f298e3438c2c95d8535ad0a197ecba',
        }
        probe = ROOT / 'build/runtime/ownership_probe/each_20261116'
        references.update({probe / 'uxb_runtime.dll': '96209f3e818277b2049d330e2cebb6e952b4ac85e716e551430cca2b26764e25',
                           probe / 'libuxb_runtime.dll.a': 'faaaf44cc493e0758b28b9d0a5956bba8b920596c54006a5f51b91c860936856'})
        for name, expected in candidate['selectedNativeRuntimeIdentity'].items():
            references[ROOT / candidate['selectedNativeRuntime'] / name] = expected
        record['referenceIdentities'] = [{'path': str(p), 'expectedSha256': h,
                                           'actualSha256': digest(p)} for p, h in references.items()]
        assert all(x['expectedSha256'] == x['actualSha256'] for x in record['referenceIdentities'])
        snapshot_path = (args.source_snapshot.resolve() if args.source_snapshot else
                         ROOT / candidate['prebuildSourceSnapshot']['path'])
        snapshot_sha = (args.source_snapshot_sha256.lower() if args.source_snapshot else
                        candidate['prebuildSourceSnapshot']['sha256'])
        assert digest(snapshot_path) == snapshot_sha
        snapshot = json.loads(snapshot_path.read_text(encoding='utf-8-sig'))
        assert len(snapshot['sourceFiles']) == 1219, 'Unexpected live-source input count'
        if args.source_snapshot:
            assert snapshot['driverSha256'] == record['driverSourceSha256']
            assert snapshot['fixtureSha256'] == record['fixtureSha256']
            assert snapshot['allowedProductionDelta'] == ['src/codegen/x64/mir_x64_codegen.fbs']
            record['referenceCandidateMatchesLiveSource'] = False
            record['allowedProductionDeltaFromReference'] = snapshot['allowedProductionDelta']
        else:
            record['referenceCandidateMatchesLiveSource'] = True
        source_inputs = snapshot['sourceFiles']
        drift = [name for name, expected in source_inputs.items() if digest(ROOT / name) != expected]
        record['liveSourceSnapshot'] = {'path': str(snapshot_path), 'sha256': digest(snapshot_path),
                                        'sourceCount': len(source_inputs), 'driftBefore': drift}
        assert not drift, 'Live source differs from selected reference: ' + repr(drift)
        prelude = re.findall(r'^#include once "([^"]+)"', (ROOT / 'src/main.bas').read_text(encoding='utf-8-sig'), re.M)
        prelude = ['hooks/uxb_global_noop_hook.fbs'] + [p for p in prelude if p != 'main_program_entry.fbs']
        actual = re.findall(r'^#include once "([^"]+)"', (HERE / 'driver.bas').read_text(encoding='utf-8'), re.M)
        assert actual == prelude, 'Test prelude differs from current main prelude order'
        record['includeBoundary'] = {'mainProgramEntryExcluded': True, 'preludeMatches': True,
                                      'orderedIncludes': actual, 'noRuntimeResolverStub': True}
        host = out / 'host'
        host.mkdir()
        rt = json.loads((ROOT / candidate['privateCompilerRuntime']['path']).read_text(encoding='utf-8-sig'))
        record['hostDependencies'] = []
        for item in rt['files']:
            src = base / item['name']
            assert digest(src) == item['sha256']
            dest = host / item['name']
            shutil.copy2(src, dest)
            assert digest(dest) == item['sha256']
            record['hostDependencies'].append({'path': str(dest), 'sha256': digest(dest)})
        fbc_root = ROOT / 'tools/FreeBASIC-1.10.1-win64'
        fbc = fbc_root / 'fbc64.exe'
        record['fbc'] = {'path': str(fbc), 'sha256': digest(fbc)}
        path_prefix = [Path('C:/msys64/ucrt64/bin'), fbc_root / 'bin/win64', fbc_root / 'bin/win32', ROOT / 'tools/wabt/bin']
        os.environ['PATH'] = os.pathsep.join(map(str, path_prefix)) + os.pathsep + os.environ.get('PATH', '')
        os.environ['UXB_NATIVE_RUNTIME_DIR'] = str(probe)
        os.environ['UXB_RT_BACKEND'] = 'std'
        exe = host / 'driver.exe'
        command = [fbc, '-v', '-lang', 'fb', '-gen', 'gas64', '-w', 'all', '-exx', '-mt',
                   '-t', '65536', '-O', '2', '-strip', '-i', ROOT / 'src',
                   '-o', host / 'driver.o', '-x', exe, HERE / 'driver.bas']
        run_stage('host_driver_build', command, HERE, 360)
        record['driverExeSha256'] = digest(exe)
        data = out / 'programs'
        for case in ('positive', 'stmtseq_zero'):
            (data / case).mkdir(parents=True)
        run_stage('fresh_module_native_emission', [exe, HERE / 'fixture.uxb', data], ROOT, 180)
        for case in ('positive', 'stmtseq_zero'):
            folder = data / case
            before, after = metadata(folder / 'before.tsv'), metadata(folder / 'after.tsv')
            assert before and len(before) == len(after)
            assert any(int(r['stmtSeq']) > 0 for r in before)
            for original, changed in zip(before, after):
                assert {k: v for k, v in original.items() if k != 'stmtSeq'} == {k: v for k, v in changed.items() if k != 'stmtSeq'}
                assert int(changed['stmtSeq']) == (0 if case == 'stmtseq_zero' else int(original['stmtSeq']))
            before_json = json.loads((folder / 'before.json').read_text(encoding='utf-8-sig'))
            after_json = json.loads((folder / 'after.json').read_text(encoding='utf-8-sig'))
            assert strip_stmtseq(before_json) == strip_stmtseq(after_json)
            program = folder / 'program.exe'
            assert digest(folder / 'uxb_runtime.dll') == references[probe / 'uxb_runtime.dll']
            stage = run_stage(case + '_native_execution', [program], folder, 90)
            lines = six.normalized(stage['stdout']).splitlines()
            assert len(lines) == 9, (case, lines)
            # The last seven values prove live data and frame cleanup independently
            # of the two catch-time dead-temporary retention measurements.
            safe = lines[2:] == ['6', '0', '5', '0', 'CD', '0', '0']
            early = lines[:2] == ['0', '0']
            item = {'name': case, 'programSha256': digest(program), 'lines': lines,
                    'metadataOnlyMutationVerified': True, 'livePayloadAndFrameCleanup': safe,
                    'catchDeadTemporaryDeltaZero': early,
                    'nativeRuntimeSha256': digest(folder / 'uxb_runtime.dll')}
            record['variants'].append(item)
            save()
            if not safe or not early:
                raise RuntimeError('P13-a acceptance differs in ' + case + ': ' + repr(lines))
        record['status'] = 'PASS_TARGETED_P13A_ONLY'
        record['positiveFeatureOrGeneralS030Closure'] = False
        return 0
    except Exception as exc:
        record['status'] = 'STOPPED_FIRST_ERROR'
        record['error'] = repr(exc)
        print(record['error'], file=sys.stderr)
        return 1
    finally:
        if source_inputs:
            record['productionSourceDriftAfter'] = [name for name, h in source_inputs.items()
                                                     if digest(ROOT / name) != h]
        save()
        print('P13 status=' + record['status'] + '; evidence=' + str(evidence))


if __name__ == '__main__':
    sys.exit(main())
