#!/usr/bin/env python3
"""Windows-only P13-c child-process overlap probe. Preparation is not acceptance.

Build test DLL separately with --build-target --out UNIQUE_DIRECTORY; this never
builds uxffi. Run with --ffi EXACT_DLL --target TEST_DLL --out UNIQUE_DIRECTORY.
Exit 0 means all measured cases passed, 1 an observed violation, 2 setup error,
3 an allocator-lifetime observation that cannot certify a deferred-free lease.
"""
from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time

VOID, I32, U32, I64, U64, F64, PTR, STRPTR = range(8)
SIZE = 2 * 1024 * 1024
WAIT_OBJECT_0 = 0


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def child(ns):
    if os.name != 'nt' or ctypes.sizeof(ctypes.c_void_p) != 8:
        raise RuntimeError('64-bit Windows Python required')
    ffi_path, target = Path(ns.ffi).resolve(), Path(ns.target).resolve()
    directories = [ffi_path.parent, target.parent, Path('C:/msys64/ucrt64/bin')]
    directory_handles = [os.add_dll_directory(str(p)) for p in directories if p.is_dir()]
    ffi = ctypes.CDLL(str(ffi_path))
    # Signatures are the actual runtime_ext/uxffi/uxffi.h API (cdecl).
    invoke = ffi.uxffi_invoke10
    invoke.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_double), ctypes.c_char_p, ctypes.c_int]
    invoke.restype = ctypes.c_int
    release = ffi.uxffi_release_handle
    release.argtypes, release.restype = [ctypes.c_uint32], ctypes.c_int
    ffi.uxffi_shutdown.argtypes, ffi.uxffi_shutdown.restype = [], None
    ffi.uxffi_version.argtypes, ffi.uxffi_version.restype = [], ctypes.c_int
    probes = {}
    for name in ('active_calls', 'handle_pins', 'retired_handles', 'owned_buffers'):
        probe = getattr(ffi, 'uxffi_probe_' + name, None)
        if probe is not None:
            probe.argtypes = [ctypes.c_uint32] if name == 'handle_pins' else []
            probe.restype = ctypes.c_uint64
            probes[name] = probe
    if ns.require_probes and len(probes) != 4:
        raise RuntimeError('Paired test-probe DLL must export all four lifetime counters')
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.CreateEventW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.BOOL, wintypes.LPCWSTR]
    kernel.CreateEventW.restype = wintypes.HANDLE
    kernel.SetEvent.argtypes, kernel.SetEvent.restype = [wintypes.HANDLE], wintypes.BOOL
    kernel.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel.WaitForSingleObject.restype = wintypes.DWORD
    kernel.CloseHandle.argtypes, kernel.CloseHandle.restype = [wintypes.HANDLE], wintypes.BOOL
    handles = [kernel.CreateEventW(None, True, False, None) for _ in range(5)]
    if not all(handles): raise ctypes.WinError(ctypes.get_last_error())
    entered, resume, leaving, detached, requested = handles
    cell = ctypes.c_uint64()
    result = {'case': ns.case, 'schema': 'uxb.p13c.overlap.v1', 'pid': os.getpid(),
        'ffi': str(ffi_path), 'ffiSha256': digest(ffi_path), 'target': str(target),
        'targetSha256': digest(target), 'ffiVersion': ffi.uxffi_version(), 'events': [],
        'python': sys.executable}
    kernel.GetModuleHandleW.argtypes, kernel.GetModuleHandleW.restype = [wintypes.LPCWSTR], wintypes.HMODULE
    kernel.GetModuleFileNameW.argtypes = [wintypes.HMODULE, wintypes.LPWSTR, wintypes.DWORD]
    kernel.GetModuleFileNameW.restype = wintypes.DWORD
    dependency = kernel.GetModuleHandleW('libffi-8.dll')
    if dependency:
        dependency_path = ctypes.create_unicode_buffer(32768)
        kernel.GetModuleFileNameW(dependency, dependency_path, len(dependency_path))
        result['loadedLibffi'] = {'path': dependency_path.value, 'sha256': digest(dependency_path.value)}

    def mark(name, **fields):
        result['events'].append({'name': name, 'timeNs': time.perf_counter_ns(), **fields})

    def call(name, ret, kinds=(), args=()):
        n = len(kinds)
        ka = (ctypes.c_int * max(1, n))(*(kinds or (0,)))
        ua = (ctypes.c_uint64 * max(1, n))(*(args or (0,)))
        fa = (ctypes.c_double * max(1, n))()
        ru, rf, err = ctypes.c_uint64(), ctypes.c_double(), ctypes.create_string_buffer(512)
        ok = invoke(os.fsencode(target), name.encode('ascii'), ret, n, ka if n else None,
            ua if n else None, fa if n else None, ctypes.byref(ru), ctypes.byref(rf), err, len(err))
        return {'ok': ok, 'u64': ru.value, 'f64': rf.value, 'error': err.value.decode(errors='replace')}

    def require_call(value, name):
        if not value['ok']: raise RuntimeError(f'{name}: {value}')
        return value['u64']

    def finish(outcome, code):
        result['outcome'] = outcome
        write(ns.child_result, result)
        # End the isolated process explicitly. On an unsafe shutdown, a thread
        # can be blocked inside kernel32 with its return address in unloaded
        # target code. Never resume or run Python teardown in that state.
        os._exit(code)

    require_call(call('p13c_configure', I32, (U64,) * 5 + (PTR,),
        tuple(int(h) for h in handles) + (ctypes.addressof(cell),)), 'configure')
    token = require_call(call('p13c_text', STRPTR, (I32,), (65,)), 'owned text')
    if not token: raise RuntimeError('STRPTR did not return an owned token')
    result['token'] = token

    def snapshot_probes(label):
        if len(probes) != 4: return None
        value = {name: int(fn(token) if name == 'handle_pins' else fn())
                 for name, fn in probes.items()}
        result.setdefault('lifetimeProbes', {})[label] = value
        return value

    def probes_empty(value):
        return value is not None and all(n == 0 for n in value.values())

    if ns.case == 'validation_errors':
        checks = [
            ('invalid_return', call('p13c_same_pointer10', 255), 'invalid return kind'),
            ('missing_symbol', call('p13c_no_such_function', I32), 'GetProcAddress'),
            ('ninth_pin_then_bad_kind', call('p13c_same_pointer10', I32,
                (PTR,) * 9 + (255,), (token,) * 10), 'invalid argument kind'),
            ('over_abi_limit', call('p13c_same_pointer10', I32,
                (PTR,) * 11, (token,) * 11), 'argument count'),
        ]
        result['validationErrors'] = [{'name': name, **value} for name, value, _ in checks]
        if any(value['ok'] or needle.lower() not in value['error'].lower()
               for _, value, needle in checks):
            finish('FAIL_VALIDATION_ERROR_CONTRACT', 1)
        result['repeatedTokenTenArgs'] = call('p13c_same_pointer10', I32,
            (PTR,) * 10, (token,) * 10)
        value = result['repeatedTokenTenArgs']
        if not value['ok'] or value['u64'] != 1:
            finish('FAIL_REPEATED_TOKEN_RESOLUTION', 1)
        after_errors = snapshot_probes('after_errors_and_repeated_token')
        if ns.require_probes and after_errors != {
                'active_calls': 0, 'handle_pins': 0, 'retired_handles': 0, 'owned_buffers': 1}:
            finish('FAIL_ERROR_PATH_PIN_OR_CALL_LEAK', 1)
        result['releaseAfterErrors'] = release(token)
        ffi.uxffi_shutdown()
        end = snapshot_probes('after_error_cleanup_shutdown')
        if result['releaseAfterErrors'] != 1 or (ns.require_probes and not probes_empty(end)):
            finish('FAIL_ERROR_CLEANUP', 1)
        finish('PASS_VALIDATION_ERRORS_AND_REPEATED_TOKEN', 0)

    if ns.case == 'closing_result':
        callback_type = ctypes.CFUNCTYPE(ctypes.c_int)

        def close_before_result():
            ffi.uxffi_shutdown()
            result['shutdownBeforeStringResultReturned'] = True
            if kernel.WaitForSingleObject(detached, 0) == WAIT_OBJECT_0:
                finish('FAIL_RESULT_MODULE_UNLOADED_IN_CALLBACK', 1)
            return 1

        callback = callback_type(close_before_result)
        value = call('p13c_return_after_callback', STRPTR, (PTR,),
                     (ctypes.cast(callback, ctypes.c_void_p).value,))
        result['resultPublicationDuringClosing'] = value
        end = snapshot_probes('after_closing_result')
        good = not value['ok'] and value['u64'] == 0 and bool(value['error'])
        good &= any(word in value['error'].lower() for word in ('clos', 'shut'))
        good &= result.get('shutdownBeforeStringResultReturned', False)
        good &= kernel.WaitForSingleObject(detached, 2000) == WAIT_OBJECT_0
        if ns.require_probes: good &= probes_empty(end)
        finish('PASS_CLOSING_RESULT_NOT_PUBLISHED' if good else 'FAIL_CLOSING_RESULT_PUBLICATION', 0 if good else 1)

    if ns.case == 'reentrant':
        kernel.SetEvent(requested)
        kernel.SetEvent(resume)
        callback_type = ctypes.CFUNCTYPE(ctypes.c_int)

        def callback_body():
            mark('callback_entered')
            result['releaseInsideCallback'] = release(token)
            ffi.uxffi_shutdown()
            result['shutdownInsideCallbackReturned'] = True
            if kernel.WaitForSingleObject(detached, 0) == WAIT_OBJECT_0:
                finish('FAIL_REENTRANT_MODULE_UNLOADED', 1)
            held = snapshot_probes('inside_callback_after_shutdown')
            if ns.require_probes and held != {
                    'active_calls': 1, 'handle_pins': 1, 'retired_handles': 1, 'owned_buffers': 1}:
                finish('FAIL_REENTRANT_LEASE_NOT_RETAINED', 1)
            return 1

        callback = callback_type(callback_body)
        result['callbackCall'] = call('p13c_callback_roundtrip', I32, (PTR, PTR),
            (token, ctypes.cast(callback, ctypes.c_void_p).value))
        value = result['callbackCall']
        end = snapshot_probes('after_reentrant_call')
        good = value['ok'] and value['u64'] == 1 and result.get('releaseInsideCallback') == 1
        good &= result.get('shutdownInsideCallbackReturned', False)
        good &= kernel.WaitForSingleObject(detached, 2000) == WAIT_OBJECT_0
        if ns.require_probes: good &= probes_empty(end)
        finish('PASS_REENTRANT_RELEASE_AND_SHUTDOWN' if good else 'FAIL_REENTRANT_CALL', 0 if good else 1)

    if ns.case == 'quiescent':
        kernel.SetEvent(requested)
        kernel.SetEvent(resume)
        result['completedCall'] = call('p13c_read_blocked', I32, (PTR, I32, U64), (token, 65, SIZE))
        result['releaseAfterCall'] = release(token)
        result['secondRelease'] = release(token)
        result['staleCall'] = call('p13c_read_blocked', I32, (PTR, I32, U64), (token, 65, SIZE))
        ffi.uxffi_shutdown()
        result['detachedAfterShutdown'] = kernel.WaitForSingleObject(detached, 0) == WAIT_OBJECT_0
        good = result['completedCall']['ok'] and result['completedCall']['u64'] == 1
        good &= result['releaseAfterCall'] == 1 and result['secondRelease'] == 0
        good &= not result['staleCall']['ok'] and 'stale' in result['staleCall']['error'].lower()
        good &= result['detachedAfterShutdown']
        end = snapshot_probes('after_quiescent_shutdown')
        if ns.require_probes: good &= probes_empty(end)
        finish('PASS_QUIESCENT' if good else 'FAIL_QUIESCENT', 0 if good else 1)

    call_done, mutation_done = threading.Event(), threading.Event()
    def invoke_worker():
        try: result['blockedCall'] = call('p13c_read_blocked', I32, (PTR, I32, U64), (token, 65, SIZE))
        except BaseException as error: result['callThreadError'] = repr(error)
        finally: mark('call_returned'); call_done.set()
    def mutation_worker():
        mark('mutation_requested')
        kernel.SetEvent(requested)
        try:
            if ns.case == 'release_owned': result['releaseWhileInFlight'] = release(token)
            else: ffi.uxffi_shutdown(); result['shutdownReturned'] = True
        except BaseException as error: result['mutationThreadError'] = repr(error)
        finally: mark('mutation_returned'); mutation_done.set()
    threading.Thread(target=invoke_worker, daemon=True).start()
    if kernel.WaitForSingleObject(entered, 3000) != WAIT_OBJECT_0:
        finish('FAIL_FOREIGN_CALL_DID_NOT_ENTER', 1)
    mark('foreign_entered', rawPointer=cell.value)
    entered_state = snapshot_probes('foreign_entered')
    if ns.require_probes and entered_state != {
            'active_calls': 1, 'handle_pins': 1, 'retired_handles': 0, 'owned_buffers': 1}:
        finish('FAIL_CALL_DID_NOT_ACQUIRE_LIFETIME_LEASE', 1)
    threading.Thread(target=mutation_worker, daemon=True).start()
    if kernel.WaitForSingleObject(requested, 3000) != WAIT_OBJECT_0:
        finish('FAIL_MUTATION_NOT_REQUESTED', 1)
    early = mutation_done.wait(0.5)
    result['mutationReturnedBeforeResume'] = early
    if kernel.WaitForSingleObject(detached, 0) == WAIT_OBJECT_0:
        mark('module_detached_before_foreign_resume')
        finish('FAIL_MODULE_UNLOADED_DURING_CALL', 1)
    retired_state = snapshot_probes('after_mutation_before_resume')
    if ns.require_probes and (not early or retired_state != {
            'active_calls': 1, 'handle_pins': 1, 'retired_handles': 1, 'owned_buffers': 1}):
        finish('FAIL_IN_FLIGHT_LIFETIME_NOT_RETAINED', 1)
    # A release implementation may return immediately yet defer physical free.
    # Churn owned copies to expose reuse; do not call churn when release blocks
    # because an implementation may hold an internal lock while waiting.
    churn = []
    if ns.case == 'release_owned' and early and not ns.require_probes:
        for _ in range(8):
            value = call('p13c_text', STRPTR, (I32,), (90,))
            result.setdefault('churnCalls', []).append(value)
            if value['ok'] and value['u64']: churn.append(value['u64'])
    mark('resume_foreign')
    kernel.SetEvent(resume)
    if not call_done.wait(4) or not mutation_done.wait(4):
        finish('FAIL_CALL_OR_MUTATION_DEADLOCK', 1)
    if 'callThreadError' in result or 'mutationThreadError' in result:
        finish('FAIL_THREAD_ERROR', 1)
    value = result['blockedCall']
    good = value['ok'] and value['u64'] == 1 and not value['error']
    if not good: finish('FAIL_POINTER_READ_AFTER_REQUEST', 1)
    completed_state = snapshot_probes('after_call')
    if ns.require_probes and not probes_empty(completed_state):
        finish('FAIL_LIFETIME_LEDGER_NOT_EMPTY_AFTER_CALL', 1)
    if ns.case == 'release_owned':
        for item in churn: release(item)
        result['secondRelease'] = release(token)
        result['staleCall'] = call('p13c_read_blocked', I32, (PTR, I32, U64), (token, 65, SIZE))
        good = result['releaseWhileInFlight'] == 1 and result['secondRelease'] == 0
        good &= not result['staleCall']['ok'] and 'stale' in result['staleCall']['error'].lower()
        if not good: finish('FAIL_RELEASE_OR_STALE_CONTRACT', 1)
        ffi.uxffi_shutdown()
        if ns.require_probes:
            finish('PASS_DEFERRED_RELEASE_LEDGER_AND_CONTENT', 0)
        if early:
            finish('INCONCLUSIVE_EARLY_RETURN_CONTENT_SURVIVED_NEEDS_DEFERRED_FREE_PROOF', 3)
        finish('PASS_BLOCKING_RELEASE_OVERLAP', 0)
    result['detachedAfterCall'] = kernel.WaitForSingleObject(detached, 2000) == WAIT_OBJECT_0
    if not result['detachedAfterCall']: finish('FAIL_MODULE_LEASE_NOT_RELEASED', 1)
    finish('PASS_MODULE_SHUTDOWN_OVERLAP', 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ffi', type=Path)
    parser.add_argument('--target', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--build-target', action='store_true')
    parser.add_argument('--gcc', type=Path)
    parser.add_argument('--case', choices=['quiescent', 'release_owned', 'shutdown',
                                        'validation_errors', 'reentrant', 'closing_result'])
    parser.add_argument('--require-probes', action='store_true',
        help='Require paired test-only DLL lease/retired/owned counters; normal ABI unchanged')
    parser.add_argument('--child-result', type=Path)
    ns = parser.parse_args()
    if ns.child_result:
        try: child(ns)
        except BaseException as error:
            write(ns.child_result, {'case': ns.case, 'outcome': 'SETUP_ERROR', 'error': repr(error)})
            return 2
    ns.out = ns.out.resolve()
    ns.out.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).with_name('p13c_overlap_target.c')
    if ns.build_target:
        candidates = [ns.gcc, os.environ.get('UXB_GCC'),
            'C:/msys64/ucrt64/bin/x86_64-w64-mingw32-gcc.exe', 'C:/msys64/ucrt64/bin/gcc.exe']
        gcc = next((str(p) for p in candidates if p and Path(p).is_file()), None)
        if not gcc: raise RuntimeError('Existing UCRT64 GCC not found; no installation attempted')
        target = ns.out / 'p13c_overlap_target.dll'
        command = [gcc, '-std=c11', '-O2', '-Wall', '-Wextra', '-Werror', '-shared',
            '-static-libgcc', '-o', str(target), str(source)]
        completed = subprocess.run(command, capture_output=True, timeout=60)
        (ns.out / 'build.stdout').write_bytes(completed.stdout)
        (ns.out / 'build.stderr').write_bytes(completed.stderr)
        write(ns.out / 'build.json', {'command': command, 'exit': completed.returncode,
            'sourceSha256': digest(source), 'targetSha256': digest(target) if target.exists() else None})
        return completed.returncode
    if not ns.ffi or not ns.target: parser.error('--ffi and --target required for run')
    if os.name != 'nt': raise RuntimeError('This is a Win32 rendezvous probe, not a Linux substitute')
    identities = {str(p.resolve()): digest(p) for p in [ns.ffi, ns.target, source, Path(__file__)]}
    records = []
    for case in ([ns.case] if ns.case else ['quiescent', 'release_owned', 'shutdown',
                                         'validation_errors', 'reentrant', 'closing_result']):
        result_file = ns.out / f'{case}.json'
        command = [sys.executable, str(Path(__file__).resolve()), '--ffi', str(ns.ffi.resolve()),
            '--target', str(ns.target.resolve()), '--out', str(ns.out), '--case', case,
            '--child-result', str(result_file)]
        if ns.require_probes: command.append('--require-probes')
        started = time.perf_counter()
        try:
            completed = subprocess.run(command, capture_output=True, timeout=20)
            exit_code, stdout, stderr = completed.returncode, completed.stdout, completed.stderr
        except subprocess.TimeoutExpired as error:
            exit_code, stdout, stderr = 'TIMEOUT', error.stdout or b'', error.stderr or b''
        (ns.out / f'{case}.stdout').write_bytes(stdout)
        (ns.out / f'{case}.stderr').write_bytes(stderr)
        records.append({'case': case, 'exit': exit_code, 'seconds': time.perf_counter() - started,
            'result': json.loads(result_file.read_text(encoding='utf-8')) if result_file.exists() else None})
    after = {p: digest(p) for p in identities}
    status = 'PASS' if all(r['exit'] == 0 for r in records) else 'INCONCLUSIVE' if all(r['exit'] in (0, 3) for r in records) else 'FAIL'
    if after != identities: status = 'IDENTITY_DRIFT'
    write(ns.out / 'results.json', {'schema': 'uxb.p13c.overlap.suite.v1', 'status': status,
        'before': identities, 'after': after, 'records': records,
        'scope': 'Win32 uxffi owned token and cached module during synchronous foreign call; not CLASS, arbitrary borrowed owner, or async retained callback'})
    print(json.dumps({'status': status, 'report': str(ns.out / 'results.json')}))
    return 0 if status == 'PASS' else 3 if status == 'INCONCLUSIVE' else 1


if __name__ == '__main__':
    raise SystemExit(main())
