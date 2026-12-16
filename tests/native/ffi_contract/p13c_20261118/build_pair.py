"""Build an isolated normal/probe bridge pair; never deploy to bin or dist."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location('six', ROOT / 'tests/support/run_six_engine_parity.py')
six = importlib.util.module_from_spec(spec)
spec.loader.exec_module(six)
PUBLIC = {'uxffi_version', 'uxffi_max_args', 'uxffi_invoke10', 'uxffi_string_length',
          'uxffi_copy_string', 'uxffi_release_handle', 'uxffi_clear_handles', 'uxffi_shutdown'}
PROBES = {'uxffi_probe_active_calls', 'uxffi_probe_handle_pins',
          'uxffi_probe_retired_handles', 'uxffi_probe_owned_buffers'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--source-sha256', required=True)
    p.add_argument('--header-sha256', required=True)
    a = p.parse_args()
    out = a.out.resolve()
    assert (ROOT / 'build') in out.parents
    out.mkdir(parents=True, exist_ok=False)
    source, header = ROOT / 'runtime_ext/uxffi/uxffi.c', ROOT / 'runtime_ext/uxffi/uxffi.h'
    assert six.digest(source) == a.source_sha256.lower()
    assert six.digest(header) == a.header_sha256.lower()
    gcc = Path('C:/msys64/ucrt64/bin/gcc.exe')
    objdump = gcc.with_name('objdump.exe')
    dep = gcc.with_name('libffi-8.dll')
    os.environ['PATH'] = str(gcc.parent) + os.pathsep + os.environ.get('PATH', '')
    record = {'schema': 'uxb.ffi.private-pair.v1', 'sourceSha256': six.digest(source),
        'headerSha256': six.digest(header), 'gccSha256': six.digest(gcc),
        'libffiImportLibrarySha256': six.digest(Path('C:/msys64/ucrt64/lib/libffi.dll.a')),
        'libffiHeaderSha256': six.digest(Path('C:/msys64/ucrt64/include/ffi.h')),
        'installedLibraryChanged': False, 'variants': [], 'status': 'BUILDING'}

    def save():
        (out / 'BUILD_MANIFEST.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    try:
        for name in ('normal', 'probe'):
            folder = out / name
            folder.mkdir()
            dll = folder / 'uxffi.dll'
            command = [gcc, '-std=c11', '-O2', '-Wall', '-Wextra', '-Werror', '-shared', '-static-libgcc',
                '-IC:/msys64/ucrt64/include', '-LC:/msys64/ucrt64/lib',
                '-Wl,--enable-auto-import', '-Wl,--out-implib,' + str(folder / 'libuxffi.dll.a'),
                '-o', dll, source, '-lffi']
            if name == 'probe': command.insert(1, '-DUXFFI_TEST_PROBE')
            row = {'name': name, 'build': six.run(command, ROOT, 90)}
            record['variants'].append(row)
            save()
            assert row['build']['exitCode'] == 0 and not row['build']['timedOut'], name + ' build failed'
            row['pe'] = six.run([objdump, '-f', dll], folder, 20)
            assert row['pe']['exitCode'] == 0 and 'pei-x86-64' in row['pe']['stdout']
            row['exportInspection'] = six.run([objdump, '-p', dll], folder, 20)
            assert row['exportInspection']['exitCode'] == 0
            names = set(re.findall(r'\buxffi_[A-Za-z_0-9]+\b', row['exportInspection']['stdout']))
            assert names == (PUBLIC | PROBES if name == 'probe' else PUBLIC), (name, names)
            row['exports'] = sorted(names)
            row['dllSha256'] = six.digest(dll)
            row['importLibrarySha256'] = six.digest(folder / 'libuxffi.dll.a')
            shutil.copy2(dep, folder / dep.name)
            row['dependencySha256'] = six.digest(folder / dep.name)
            save()
        assert six.digest(source) == record['sourceSha256'] and six.digest(header) == record['headerSha256']
        record['status'] = 'BUILT_PRIVATE_PAIR_TEST_PENDING'
    except Exception as exc:
        record['status'], record['error'] = 'ERROR', repr(exc)
        print(record['error'], flush=True)
    finally:
        save()
    print(record['status'], flush=True)
    return int(record['status'] != 'BUILT_PRIVATE_PAIR_TEST_PENDING')


if __name__ == '__main__':
    raise SystemExit(main())
