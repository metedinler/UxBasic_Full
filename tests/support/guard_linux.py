"""Run one Linux build/test tree as a subreaper, including detached Wine children."""
import argparse
import ctypes
import json
import os
from pathlib import Path
import shutil
import signal
import sys
import time

CG = Path('/sys/fs/cgroup')
GIB = 1 << 30


def sample(work):
    info = {}
    for key in ('pids.current', 'pids.max', 'memory.current', 'memory.max'):
        value = (CG / key).read_text().strip()
        info[key] = None if value == 'max' else int(value)
    for label, path in [('disk', work), ('tmpfs', '/dev/shm')]:
        usage = shutil.disk_usage(path)
        info[label] = usage.free
        info[label + '.total'] = usage.total
    return info


def limit(info, max_tasks):
    if info['pids.current'] >= min(max_tasks, (info['pids.max'] or max_tasks * 2) * .8):
        return 'pids'
    if info['memory.max'] and info['memory.current'] >= info['memory.max'] * .85:
        return 'memory'
    for name, reserve in [('disk', 4 * GIB), ('tmpfs', GIB)]:
        total = info[name + '.total']
        if info[name] < max(total * .15, min(total * .5, reserve)):
            return name


def stop_children():
    # Only our own direct children can be signalled. Orphans become direct
    # children on the next pass, including processes that called setsid().
    # Kernels without CONFIG_CHECKPOINT_RESTORE lack /proc/*/task/*/children.
    # A matching PID cannot be reused until this supervisor calls waitpid.
    for path in Path('/proc').glob('[0-9]*/stat'):
        try:
            fields = path.read_bytes().rsplit(b') ', 1)[1].split()
            if int(fields[1]) == os.getpid() and fields[0] != b'Z':
                os.kill(int(path.parent.name), signal.SIGKILL)
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue


def supervise(command, work, max_tasks, timeout, grace):
    start = time.monotonic()
    initial = sample(work)
    reason = limit(initial, max_tasks)
    if reason:
        print('Refused:', reason, initial, file=sys.stderr)
        return 75
    if ctypes.CDLL(None, use_errno=True).prctl(36, 1, 0, 0, 0):
        raise OSError(ctypes.get_errno(), 'PR_SET_CHILD_SUBREAPER')
    interrupted = []
    def request_stop(sig, frame):
        interrupted.append(sig)
    for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(sig, request_stop)
    runner = os.fork()
    if not runner:
        for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
            signal.signal(sig, signal.SIG_DFL)
        os.setsid()
        os.execvp(command[0], command)
    status = None
    adopted = 0
    peak = initial.copy()
    deadline = start + timeout
    while True:
        try:
            pid, code = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            break
        if pid == runner:
            status = os.waitstatus_to_exitcode(code)
            deadline = min(deadline, time.monotonic() + grace)
        elif pid:
            adopted += 1
        if not reason:
            try:
                current = sample(work)
                for key in ('memory.current', 'pids.current'):
                    peak[key] = max(peak[key], current[key])
                for key in ('disk', 'tmpfs'):
                    peak[key] = min(peak[key], current[key])
                reason = limit(current, max_tasks)
            except (OSError, ValueError) as exc:
                reason = str(exc)
            if interrupted:
                reason = 'signal'
            elif time.monotonic() >= deadline:
                reason = 'timeout' if status is None else 'orphan timeout'
        if reason:
            stop_children()
        if not pid:
            time.sleep(.05)
    print(json.dumps(dict(start=initial, worst=peak, end=sample(work),
                          adopted=adopted, status=status, stop=reason)), file=sys.stderr)
    if reason:
        return 75
    return status if status is not None and status >= 0 else 1


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work', type=Path, default=Path.cwd())
    p.add_argument('--max-tasks', type=int, default=2048)
    p.add_argument('--timeout', type=float, default=1800)
    p.add_argument('--grace', type=float, default=15)
    p.add_argument('command', nargs='+')
    args = p.parse_args()
    sys.exit(supervise(**vars(args)))
