"""Private native snapshot ABI lifecycle checks, including fatal diagnostics."""
import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

p = argparse.ArgumentParser()
p.add_argument('--dll', type=Path, required=True)
p.add_argument('--output', type=Path)
p.add_argument('--child', default='')
a = p.parse_args()
dll_path = a.dll.resolve()
search = os.add_dll_directory(str(dll_path.parent))
dll = ctypes.CDLL(str(dll_path))


def fn(name, args):
    f = getattr(dll, '__uxb_rt_exc_' + name)
    f.argtypes = args
    f.restype = ctypes.c_int64
    return f


mark = fn('value_mark', [])
save = fn('value_save', [])
save_into = fn('value_save_into', [ctypes.c_void_p])
restore = fn('value_restore', [ctypes.c_int64])
discard = fn('value_discard_to', [ctypes.c_int64])
set_value = fn('set_value', [ctypes.c_int64, ctypes.c_int64])
if a.child:
    if a.child == 'bad_handle':
        restore(0)
    elif a.child == 'bad_mark':
        discard(-1)
    elif a.child == 'null_owner':
        save_into(None)
    elif a.child == 'overflow':
        for _ in range(1025):
            save()
    raise SystemExit('fatal path unexpectedly returned')

checks = []
outer, inner = ctypes.c_int64(), ctypes.c_int64()
start = mark()
assert start == 0
set_value(5, 0)
h1 = save_into(ctypes.byref(outer))
for _ in range(1300):
    set_value(7, 0)
    h2 = save_into(ctypes.byref(inner))
    assert h2 == h1 + 1 and mark() == start + 2
restore(h2)
assert mark() == start + 1
restore(h1)
assert mark() == start
checks.append({'name': 'same_owner_1300_and_nested_restore_depth', 'passed': True})

text = ctypes.create_string_buffer(b'owned-snapshot-text')
set_value(ctypes.cast(text, ctypes.c_void_p).value, 1)
for _ in range(1300):
    save_into(ctypes.byref(inner))
assert mark() == start + 1
discard(start)
assert mark() == start
checks.append({'name': 'text_snapshot_discard_depth', 'passed': True})

thread_errors = []


def worker():
    try:
        owner = ctypes.c_int64()
        assert mark() == 0
        save_into(ctypes.byref(owner))
        assert mark() == 1
        discard(0)
    except BaseException as exc:
        thread_errors.append(type(exc).__name__)


threads = [threading.Thread(target=worker) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
assert not thread_errors and mark() == start
checks.append({'name': 'two_os_threads_tls_isolation', 'passed': True})

for name, needle in [('bad_handle', 'invalid exception snapshot handle'),
                     ('bad_mark', 'invalid exception snapshot frame mark'),
                     ('null_owner', 'owner slot is null'),
                     ('overflow', 'nesting exceeds 1024')]:
    r = subprocess.run([sys.executable, __file__, '--dll', str(dll_path), '--child', name],
                       capture_output=True, text=True, timeout=20)
    passed = r.returncode != 0 and needle in r.stdout + r.stderr
    checks.append({'name': name, 'passed': passed, 'exit': r.returncode,
                   'stdout': r.stdout, 'stderr': r.stderr})
    assert passed, checks[-1]

result = {'dll': str(dll_path), 'sha256': hashlib.sha256(dll_path.read_bytes()).hexdigest(),
          'checks': checks, 'passed': len(checks), 'total': len(checks),
          'limitation': 'Logical snapshot depth and diagnostics, not RSS or all allocations.'}
if a.output:
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'passed': len(checks), 'total': len(checks)}))
