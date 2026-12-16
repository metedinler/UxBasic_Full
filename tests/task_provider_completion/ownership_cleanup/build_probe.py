"""Build an isolated std runtime with test-only STRING ownership queries.

Reuse the production build_runtime_dll.ps1/check_ownership_failure.py source
list and options. Nothing is published to bin/dist or to the runtime8 folder.
ProbeOwnedCount/Bytes are only present in this separately named test build.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gxx', default='C:/msys64/ucrt64/bin/g++.exe')
    parser.add_argument('--build-dir', default='build/runtime/ownership_probe')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    runtime = root / 'native/uxb_runtime'
    probe = Path(__file__).with_name('ownership_probe.cpp')
    production = runtime / 'uxb_runtime_mir.cpp'
    build = (root / args.build_dir).resolve()
    allowed = (root / 'build/runtime/ownership_probe').resolve()
    if build != allowed and allowed not in build.parents:
        raise ValueError('Select build/runtime/ownership_probe or one of its subdirectories')
    build.mkdir(parents=True, exist_ok=True)
    other_sources = [runtime / name for name in (
        'uxb_runtime.cpp', 'uxb_runtime_state.cpp', 'uxb_runtime_task.cpp',
        'uxb_runtime_task_v2.cpp', 'uxb_runtime_sync.cpp', 'uxb_runtime_shell.cpp',
        'backends/runtime_backend.cpp', 'backends/std_backend.cpp',
        'backends/libuv_backend.cpp', 'backends/tbb_backend.cpp')]
    dll = build / 'uxb_runtime.dll'
    implib = build / 'libuxb_runtime.dll.a'
    command = [args.gxx, '-std=gnu++17', '-O2', '-Wall', '-Wextra', '-Werror',
               '-DUXB_RT_BUILD_DLL', '-shared', '-I' + str(runtime),
               str(probe), *map(str, other_sources), '-static-libgcc',
               '-static-libstdc++', '-Wl,--enable-auto-import',
               '-Wl,--out-implib,' + str(implib), '-o', str(dll)]
    env = dict(os.environ)
    env['PATH'] = str(Path(args.gxx).parent) + os.pathsep + env.get('PATH', '')
    env['UXB_RT_BACKEND'] = 'std'
    sources = [production, probe, *other_sources,
               *sorted(runtime.glob('*.h')), *sorted((runtime / 'backends').glob('*.h'))]
    report = {'schema': 'uxb.test_ownership_probe.v1', 'published': False,
              'variant': 'std', 'command': command,
              'sources_sha256': {str(p.relative_to(root)): digest(p) for p in sources}}
    result = subprocess.run(command, cwd=root, env=env, capture_output=True,
                            text=True, timeout=240)
    report['build'] = {'exit': result.returncode, 'stdout': result.stdout,
                       'stderr': result.stderr}
    if result.returncode == 0:
        dependency = Path(args.gxx).parent / 'libwinpthread-1.dll'
        if dependency.exists():
            target = build / dependency.name
            shutil.copy2(dependency, target)
            report['dependency_sha256'] = {target.name: digest(target)}
        report['dll_sha256'] = digest(dll)
        # A child process unloads the DLL before this runner exits. Check that
        # the queries observe actual production str_store/release operations,
        # including embedded zeros, without mutating the ownership registry.
        smoke = r'''
import ctypes, json, sys
runtime = ctypes.CDLL(sys.argv[1])
for name in ('ProbeOwnedCount', 'ProbeOwnedBytes', 'ProbeArrayCount', 'ProbeArrayBytes'):
    getattr(runtime, name).restype = ctypes.c_int64
    getattr(runtime, name).argtypes = []
store = runtime.__uxb_rt_str_store
store.restype = ctypes.c_int64
store.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p]
release = runtime.__uxb_rt_str_release
release.restype = ctypes.c_int64
release.argtypes = [ctypes.POINTER(ctypes.c_void_p)]
register = runtime.__uxb_rt_register_string_literals
register.restype = ctypes.c_int64
register.argtypes = [ctypes.POINTER(ctypes.c_int64), ctypes.c_int64]
length = runtime.__uxb_rt_strlen
length.restype = ctypes.c_int64
length.argtypes = [ctypes.c_void_p]
sample = lambda: [runtime.ProbeOwnedCount(), runtime.ProbeOwnedBytes()]
before = sample()
source = ctypes.create_string_buffer(b'A\0B\0C')
pairs = (ctypes.c_int64 * 2)(ctypes.addressof(source), 5)
assert register(pairs, 1) == 1
slots = [ctypes.c_void_p(), ctypes.c_void_p()]
for slot in slots:
    assert store(ctypes.byref(slot), ctypes.addressof(source)) == 1
    assert length(slot) == 5
during = sample()
for slot in slots:
    assert release(ctypes.byref(slot)) == 1
after = sample()
assert before == [0, 0], before
assert during == [2, 12], during
assert after == before, after
resize = runtime.__uxb_rt_array_resize
resize.restype = ctypes.c_int64
resize.argtypes = [ctypes.POINTER(ctypes.c_int64), ctypes.c_int64, ctypes.c_int64, ctypes.c_uint64]
descriptor = (ctypes.c_int64 * 3)(0, 0, -1)
array_sample = lambda: [runtime.ProbeArrayCount(), runtime.ProbeArrayBytes()]
array_before = array_sample()
assert resize(descriptor, 1, 2, 16) == 2
array_during = array_sample()
assert resize(descriptor, 0, 3, 16 | (1 << 32)) == 4
array_preserved = array_sample()
assert resize(descriptor, 0, -1, 16 | (1 << 63)) == 0
array_after = array_sample()
assert array_before == [0, 0], array_before
assert array_during == [1, 32], array_during
assert array_preserved == [1, 64], array_preserved
assert array_after == array_before, array_after
print(json.dumps({'before': before, 'during': during, 'after': after,
                  'array_before': array_before, 'array_during': array_during,
                  'array_preserved': array_preserved, 'array_after': array_after}))
'''
        checked = subprocess.run([sys.executable, '-c', smoke, str(dll)],
                                 cwd=build, env=env, capture_output=True,
                                 text=True, timeout=20)
        report['smoke'] = {'exit': checked.returncode, 'stdout': checked.stdout,
                           'stderr': checked.stderr}
    report['passed'] = (result.returncode == 0 and report.get('smoke', {}).get('exit') == 0)
    (build / 'build_result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(('PASS' if report['passed'] else 'FAIL') + ': ' + str(dll))
    if not report['passed']:
        print(result.stdout + result.stderr)
        print(report.get('smoke', {}).get('stderr', ''))
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
