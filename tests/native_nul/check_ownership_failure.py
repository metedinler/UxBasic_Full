"""Exercise production STRING store with real C++ allocation failures.

The baseline is read from Git without changing production source. Generated C++
stays under tests; binaries stay in the explicitly selected build directory.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gxx', default='C:/msys64/ucrt64/bin/g++.exe')
    parser.add_argument('--build-dir', default='build/runtime/codex8')
    parser.add_argument('--output', default='reports/bss17_s030/allocation_failure_final.json')
    parser.add_argument('--baseline-ref', default='HEAD')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    runtime = root / 'native/uxb_runtime'
    production = runtime / 'uxb_runtime_mir.cpp'
    harness = Path(__file__).with_name('ownership_registration_failure.cpp')
    baseline = harness.with_name('ownership_registration_baseline_mir.cpp')
    build = (root / args.build_dir).resolve()
    build.mkdir(parents=True, exist_ok=True)
    output = (root / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    tracked = subprocess.check_output(
        ['git', 'ls-files', '--full-name', str(production)], cwd=root, text=True).strip()
    baseline.write_bytes(subprocess.check_output(
        ['git', 'show', args.baseline_ref + ':' + tracked], cwd=root))
    other_sources = [runtime / name for name in (
        'uxb_runtime.cpp', 'uxb_runtime_state.cpp', 'uxb_runtime_task.cpp',
        'uxb_runtime_task_v2.cpp', 'uxb_runtime_sync.cpp', 'uxb_runtime_shell.cpp',
        'backends/runtime_backend.cpp', 'backends/std_backend.cpp',
        'backends/libuv_backend.cpp', 'backends/tbb_backend.cpp')]
    env = dict(os.environ)
    env['PATH'] = str(Path(args.gxx).parent) + os.pathsep + env.get('PATH', '')
    report = {'baseline_ref': args.baseline_ref, 'sources_sha256': {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [baseline, production, harness, *other_sources]}, 'results': []}
    for version in ('before', 'after'):
        exe = build / ('ownership_failure_' + version + '.exe')
        command = [args.gxx, '-std=gnu++17', '-O2', '-DUXB_RT_BUILD_DLL', '-I' + str(runtime)]
        if version == 'before':
            command.append('-DUXB_OWNERSHIP_RUNTIME_SOURCE="' + baseline.as_posix() + '"')
        command += [str(harness), *map(str, other_sources), '-static-libgcc', '-static-libstdc++', '-o', str(exe)]
        compiled = subprocess.run(command, env=env, capture_output=True, text=True, timeout=180)
        if compiled.returncode:
            raise RuntimeError(compiled.stdout + compiled.stderr)
        for mode in ('registration', 'snapshot'):
            child = subprocess.run([str(exe)] + (['snapshot'] if mode == 'snapshot' else []),
                                   env=env, capture_output=True, text=True, timeout=15)
            expected = 9 if version == 'before' else 1
            passed = child.returncode == expected
            if version == 'after':
                diagnostic = 'STRING ' + ('snapshot allocation failed' if mode == 'snapshot'
                                           else 'ownership registration failed')
                passed = passed and diagnostic in child.stderr and 'PASS: original ownership retained' in child.stderr
            else:
                passed = passed and 'FAIL: uncaught ownership allocation failure' in child.stderr
            report['results'].append(dict(version=version, mode=mode, exit=child.returncode,
                                          stdout=child.stdout, stderr=child.stderr, passed=passed,
                                          command=command))
            print(version, mode, 'PASS' if passed else 'FAIL', 'exit=' + str(child.returncode), flush=True)
    report['passed'] = all(row['passed'] for row in report['results'])
    output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
