"""Real executions, exact oracle, exit codes and hashes for six compiler engines.

Each compiler invocation gets a fresh directory. No rejected feature, missing
artifact or stale output is counted as a successful positive-language probe.
Outputs are retained unless --compact is requested for a fresh output tree.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import nullcontext
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import sys
import signal

ROOT = Path(__file__).resolve().parents[2]
ENGINES = ('AST', 'MIR', 'MIR-x64', 'AST-x64', 'JS', 'WASM')

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def normalized(text):
    return '\n'.join(line.strip() for line in text.replace('\r', '').splitlines()
                     if line.strip() and not re.match(r'^(?:INFO:|WARN:)', line))

def run(args, cwd, timeout):
    start = time.monotonic()
    p = subprocess.Popen([str(a) for a in args], cwd=cwd, stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         start_new_session=(os.name == "posix"),
                         creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
    timed_out = False
    try:
        stdout, stderr = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        if os.name == 'nt':
            subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True,
                           creationflags=subprocess.CREATE_NO_WINDOW, check=False)
        else:
            try:
                os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        # A Wine debugger or another descendant may still hold the output pipes.
        # Keep the timeout bounded even when the original process has exited.
        try:
            stdout, stderr = p.communicate(timeout=3)
        except subprocess.TimeoutExpired as exc:
            stdout, stderr = exc.output or b'', exc.stderr or b''
            p.stdout.close()
            p.stderr.close()
            p.wait(timeout=3)
    return {'args': [str(a) for a in args], 'exitCode': p.returncode, 'timedOut': timed_out,
            'seconds': round(time.monotonic() - start, 3),
            'stdout': stdout.decode('utf8', 'surrogateescape'), 'stderr': stderr.decode('utf8', 'replace')}


def resource_sample(out):
    # tmpfs is charged to the memory cgroup. Keep it separate from process RSS.
    sample = {'unixTime': time.time(), 'freeBytes': shutil.disk_usage(out).free}
    if sys.platform == 'linux':
        root = Path('/sys/fs/cgroup')
        for name in ('pids.current', 'memory.current'):
            try:
                sample[name] = int((root / name).read_text())
            except (OSError, ValueError):
                pass
        try:
            for entry in (root / 'memory.stat').read_text().splitlines():
                name, size = entry.split()
                if name in ('anon', 'file', 'shmem', 'kernel'):
                    sample[name] = int(size)
        except (OSError, ValueError):
            pass
    return sample


def supervised_main():
    if sys.platform != 'linux':
        return main()
    # Adopt orphaned Wine grandchildren in a separate supervisor. Only this
    # process calls waitpid(-1), so it cannot steal Popen's children.
    import ctypes
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(36, 1, 0, 0, 0) != 0:  # PR_SET_CHILD_SUBREAPER
        raise OSError(ctypes.get_errno(), 'cannot enable child subreaper')
    runner = os.fork()
    if runner == 0:
        return main()
    status = None
    adopted = 0
    deadline = None
    while True:
        try:
            pid, code = os.waitpid(-1, 0 if deadline is None else os.WNOHANG)
            if pid == 0:
                if time.monotonic() >= deadline:
                    print('Child processes still alive 30s after runner exit', file=sys.stderr)
                    return status or 1
                time.sleep(0.1)
                continue
        except ChildProcessError:
            break
        if pid == runner:
            status = os.waitstatus_to_exitcode(code)
            deadline = time.monotonic() + 30
        else:
            adopted += 1
    print(f'Collected {adopted} adopted child processes', file=sys.stderr)
    return status if status is not None and status >= 0 else 1

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--compiler', required=True, type=Path)
    parser.add_argument('--suite', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--timeout', type=int, default=90)
    parser.add_argument('--engines', nargs='+', choices=ENGINES + ('ELF64',), default=ENGINES)
    parser.add_argument('--raw-cases', action='store_true',
                        help='Compare exact UTF-8 stdout bytes with suite/cases.json raw_stdout')
    parser.add_argument('--exact-lines', action='store_true',
                        help='Allow CRLF/LF differences only, preserving spaces and blank lines')
    parser.add_argument('--runtime-errors', type=Path,
                        help='JSON mapping of negative case stems to required runtime diagnostics')
    parser.add_argument('--response-artifacts', action='store_true',
                        help='Run isolated .bas and .uxb fixtures via .uxcli and export frontend and MIR files')
    parser.add_argument('--compact', action='store_true',
                        help='Remove successful per-engine outputs after checking them. '
                             'Do not use for follow-up artifact checks.')
    parser.add_argument('--ffi-artifacts', action='store_true',
                        help='Link the generated Win64 resolver and optional MIR stubs for trusted DLL fixtures')
    parser.add_argument('--only', nargs='*')
    opts = parser.parse_args()
    compiler, suite, out = opts.compiler.resolve(), opts.suite.resolve(), opts.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    initial_resources = resource_sample(out)
    node = shutil.which('node')
    w2w = ROOT / 'tools/wabt/bin/wat2wasm.exe'
    if os.name != 'nt':
        w2w = Path(shutil.which('wat2wasm') or 'wat2wasm').resolve()
    if ('JS' in opts.engines or 'WASM' in opts.engines) and not node:
        raise RuntimeError('Node is required for real web-target execution')
    if 'WASM' in opts.engines and not w2w.is_file():
        raise RuntimeError('wat2wasm is required for real WASM execution')
    report = {'compiler': str(compiler), 'compilerSha256': digest(compiler),
              'suite': str(suite), 'engines': opts.engines, 'positiveExecutionOnly': True,
              'cases': [], 'passed': 0, 'failed': 0}
    # On Linux the CLI may be a stable Wine wrapper. Record the actual
    # compiler separately without breaking consumers that check the wrapper.
    executable = Path(os.environ.get('UXB_COMPILER_EXE', compiler)).resolve(strict=True)
    report['compilerExecutable'] = {'path': str(executable), 'sha256': digest(executable)}
    runtime_dir = os.environ.get('UXB_NATIVE_RUNTIME_DIR')
    runtime_dll = Path(runtime_dir).resolve() / 'uxb_runtime.dll' if runtime_dir else None
    if runtime_dll and any(e in opts.engines for e in ('MIR-x64', 'AST-x64')):
        implib = runtime_dll.parent / 'libuxb_runtime.dll.a'
        if not runtime_dll.is_file() or not implib.is_file():
            raise RuntimeError(f'Configured native DLL/import library pair is incomplete: {runtime_dll.parent}')
        report['nativeRuntime'] = {'directory': str(runtime_dll.parent),
                                  'dllSha256': digest(runtime_dll),
                                  'importLibrarySha256': digest(implib)}
        if executable != compiler:
            # Existing evidence joins compare nativeRuntime as a whole.
            report['nativeRuntime']['compilerExeSha256'] = report['compilerExecutable']['sha256']
        numeric_libs = []
        for module, label in (("bigfp", "bigNumber"), ("fp80", "fp80"), ("fp128", "fp128")):
            library = runtime_dll.parent / f'libuxb_{module}.dll.a'
            if not library.is_file():
                continue
            dll = runtime_dll.parent / f'uxb_{module}.dll'
            if not dll.is_file():
                raise RuntimeError(f'Missing runtime for {library}')
            numeric_libs.append(library)
            report['nativeRuntime'][label + 'DllSha256'] = digest(dll)
            report['nativeRuntime'][label + 'ImportLibrarySha256'] = digest(library)
    cross = os.name != 'nt' and runtime_dll is not None
    # For large cross-target runs, share only private copies created in this
    # fresh output tree. Never link a program directly to the toolchain.
    runtime_cache = None
    if cross and os.environ.get('UXB_TEST_LINK_RUNTIME') == '1':
        runtime_cache = out / '.runtime'
        runtime_cache.mkdir()
        for dll in runtime_dll.parent.glob('*.dll'):
            staged = runtime_cache / dll.name
            shutil.copyfile(dll, staged)
            staged.chmod(0o444)
    errors = {}
    if opts.runtime_errors:
        errors = json.loads(opts.runtime_errors.read_text(encoding="utf-8"))
        report["positiveExecutionOnly"] = False
        if not errors or any(not isinstance(v, str) or not v.strip() for v in errors.values()):
            raise ValueError("A runtime failure must have a nonempty diagnostic")
    raw_cases = None
    if opts.raw_cases:
        raw_cases = json.loads((suite / 'cases.json').read_text(encoding='utf-8-sig'))
        report['comparison'] = 'raw_stdout'
    def compile_stage(argv, source, folder):
        if opts.response_artifacts:
            # Keep absolute output paths on the command line so cross-platform
            # compiler wrappers can convert them for the Windows process.
            shutil.copyfile(source, folder / source.name)
            index = argv.index(source)
            response = folder / "compile.uxcli"
            text = ' '.join(argv[1:index]) + f' "{source.name}"'
            text += ' --tokens-json-out tokens.json --preprocessed-out pre.txt'
            text += ' --ast-json-out sample.ast.json --mir-json-out sample.mir.json'
            response.write_text(text + '\n', encoding='utf-8')
            argv = [compiler, '@' + response.name, *argv[index + 1:]]
        return run(argv, folder, opts.timeout)

    def execute_source(source):
        cases = []
        expected_file = suite / 'expected' / (source.stem + '.txt')
        runtime_error = errors.get(source.stem)
        if runtime_error:
            expected = runtime_error
        elif opts.raw_cases:
            expected = raw_cases[source.stem]['raw_stdout']
        elif not expected_file.is_file():
            raise RuntimeError(f'Positive oracle missing: {expected_file}')
        else:
            expected = expected_file.read_text(encoding='utf-8-sig')
            if not opts.exact_lines:
                expected = normalized(expected)
        for engine in opts.engines:
            folder = out / source.stem / engine
            folder.mkdir(parents=True)
            common = [compiler, 'run', source, '--out-root', folder]
            stages = []
            native_runtime = None
            expected_stages = 2
            if engine in ('AST', 'MIR'):
                capture = folder / 'program_stdout.txt'
                common += ['--interpreter-backend', engine, '--console-mode', 'CAPTURE',
                           '--program-output-out', capture]
                stages.append(compile_stage(common, source, folder))
            else:
                if engine == 'ELF64':
                    artifact = folder / 'program'
                    build = [compiler, 'elf64', source, '-o', artifact]
                    execute = [artifact]
                elif cross and engine in ('MIR-x64', 'AST-x64'):
                    artifact = folder / 'program.exe'
                    build = [compiler, 'asm', source, '--x64-mode', engine.split('-')[0],
                             '--emit-x64-nasm-out', 'program.asm', '--out-root', folder]
                    execute = [os.environ.get('WINE', 'wine'), artifact]
                    expected_stages = 4
                elif engine in ('MIR-x64', 'AST-x64'):
                    artifact = folder / 'program.exe'
                    build = [compiler, 'bld', source, '--out-root', folder, '-o', artifact]
                    if engine == 'AST-x64':
                        build += ['--x64-mode', 'AST']
                    execute = [artifact]
                elif engine == 'JS':
                    artifact = folder / 'program.js'
                    build = [compiler, 'jsw', source, '--out-root', folder, '--js-out', artifact]
                    execute = [node, artifact]
                else:
                    artifact = folder / 'program.wasm'
                    build = [compiler, 'wat', source, '--out-root', folder, '--emit-wasm',
                             '--wat-out', folder / 'program.wat', '--wasm-out', artifact,
                             f'--wat2wasm={w2w}']
                    execute = [node, folder / 'run_wasm.js']
                stages.append(compile_stage(build, source, folder))
                if cross and engine in ('MIR-x64', 'AST-x64'):
                    nasm = os.environ.get('NASM', 'nasm')
                    cc = os.environ.get('CCWIN', 'x86_64-w64-mingw32-gcc')
                    objects = ['program.obj']
                    commands = [[nasm, '-f', 'win64', 'program.asm', '-o', 'program.obj']]
                    if opts.ffi_artifacts and stages[-1]['exitCode'] == 0 and not stages[-1]['timedOut']:
                        commands.append([compiler, 'ffi', source, '--out-root', 'plan'])
                        plan = Path('plan/son/interop/son')
                        commands.append([cc, '-c', plan / 'ffi_resolver.c', '-o', 'resolver.obj'])
                        objects.append('resolver.obj')
                        asm = (folder / 'program.asm').read_text(encoding='utf-8-sig')
                        if 'extern __uxb_ffi_stub_' in asm and 'global __uxb_ffi_stub_' not in asm:
                            commands.append([nasm, '-f', 'win64', plan / 'ffi_call_x64_stubs.asm',
                                             '-o', 'stubs.obj'])
                            objects.append('stubs.obj')
                    commands.append([cc, *objects, implib, *numeric_libs, '-o', artifact])
                    expected_stages = len(commands) + 2
                    for command in commands:
                        if stages[-1]['exitCode'] or stages[-1]['timedOut']:
                            break
                        stages.append(run(command, folder, opts.timeout))
                    if artifact.is_file():
                        # Link only the snapshot prepared for this run.
                        staging = runtime_cache if runtime_cache is not None else runtime_dll.parent
                        for dll in staging.glob('*.dll'):
                            if runtime_cache is None:
                                shutil.copyfile(dll, folder / dll.name)
                            else:
                                os.link(dll, folder / dll.name)
                elif engine in ('MIR-x64', 'AST-x64'):
                    match = re.search(r'build tamamlandi:\s*([^\r\n]+)', stages[-1]['stdout'])
                    if match:
                        produced = Path(match.group(1).strip()).resolve()
                        if not produced.is_relative_to(folder.resolve()):
                            raise RuntimeError(f'Build artifact escaped isolated output directory: {produced}')
                        artifact, execute = produced, [produced]
                if stages[-1]['exitCode'] == 0 and not stages[-1]['timedOut'] and artifact.is_file():
                    if engine in ('MIR-x64', 'AST-x64'):
                        staged_dll = artifact.parent / 'uxb_runtime.dll'
                        native_runtime = {'path': str(staged_dll),
                                          'sha256': digest(staged_dll) if staged_dll.is_file() else None}
                        native_runtime['matchesConfigured'] = (runtime_dll is None or
                            native_runtime['sha256'] == report['nativeRuntime']['dllSha256'])
                    stages.append(run(execute, folder, opts.timeout))
            final = stages[-1]
            if engine in ('AST', 'MIR'):
                output = capture.read_bytes() if capture.is_file() else None
            else:
                output = final['stdout'].encode('utf-8', 'surrogateescape')
            actual = output.decode('utf-8', 'replace') if output is not None else ''
            if opts.raw_cases:
                matches = output == expected.encode('utf-8')
            else:
                actual = actual.replace("\r\n", "\n") if opts.exact_lines else normalized(actual)
                matches = output is not None and actual == expected
            passed = (all(s['exitCode'] == 0 and not s['timedOut'] for s in stages)
                      and (engine in ('AST', 'MIR') or len(stages) == expected_stages) and matches
                      and (native_runtime is None or native_runtime['matchesConfigured']))
            if runtime_error:
                actual = final["stdout"] + final["stderr"]
                passed = (len(stages) == (1 if engine in ("AST", "MIR") else expected_stages)
                          and all(s["exitCode"] == 0 and not s["timedOut"] for s in stages[:-1])
                          and final["exitCode"] > 0 and not final["timedOut"]
                          and runtime_error in actual
                          and (native_runtime is None or native_runtime["matchesConfigured"]))
            case = {'source': str(source), 'sourceSha256': digest(source), 'engine': engine,
                    'expected': expected, 'actual': actual, 'passed': passed, 'stages': stages}
            if native_runtime is not None:
                case['nativeRuntime'] = native_runtime
            if opts.compact and passed:
                shutil.rmtree(folder)
            cases.append(case)
        return cases

    # Each source owns its output tree. Only the caller updates the ordered report.
    patterns = ('*.uxb', '*.bas') if opts.response_artifacts else ('*.uxb',)
    sources = [s for pattern in patterns for s in sorted(suite.glob(pattern))
               if not opts.only or s.stem in opts.only]
    if len({s.stem for s in sources}) != len(sources):
        raise ValueError('Source stems must be unique across extensions')
    jobs = int(os.environ.get("UXB_PARITY_JOBS", "1"))
    with (nullcontext() if jobs == 1 else ThreadPoolExecutor(max_workers=jobs)) as pool:
        ordered_map = map if pool is None else pool.map
        for cases in ordered_map(execute_source, sources):
            for case in cases:
                report['cases'].append(case)
                report['passed' if case['passed'] else 'failed'] += 1
                label = 'PASS' if case['passed'] else 'FAIL'
                print(f"{label} {Path(case['source']).stem}/{case['engine']}", flush=True)
                if not case['passed']:
                    print(f"  wanted={case['expected']!r} actual={case['actual'][:1800]!r}", flush=True)
            latest = resource_sample(out)
            resources = report.setdefault('resources', {'start': initial_resources, 'samples': []})
            resources['samples'].append(dict(latest, cases=len(report['cases'])))
            report['compact'] = opts.compact
            if digest(executable) != report['compilerExecutable']['sha256'] or digest(compiler) != report['compilerSha256']:
                raise RuntimeError('Compiler changed during execution')
            pending = out / 'results.json.tmp'
            pending.write_text(json.dumps(report, ensure_ascii=True, indent=2), encoding='utf8')
            pending.replace(out / 'results.json')
    if opts.compact and runtime_cache is not None:
        shutil.rmtree(runtime_cache)
    print(f"Total {len(report['cases'])}; PASS {report['passed']}; FAIL {report['failed']}", flush=True)
    observed = {Path(c["source"]).stem for c in report["cases"]}
    missing = (set(opts.only or []) | set(errors)) - observed
    if missing:
        print("Missing fixtures:", sorted(missing))
    return int(report['failed'] != 0 or not report['cases'] or bool(missing))

if __name__ == '__main__':
    raise SystemExit(supervised_main())
