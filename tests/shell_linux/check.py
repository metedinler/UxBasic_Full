"""Linux synchronous SHELL contract, including timeout of a child process group."""
import concurrent.futures
from pathlib import Path
import subprocess
import sys
import tempfile
import time

suite = Path(__file__).resolve().parent
runner = Path(sys.argv[1]).resolve()


def run(mode, case, cwd, out):
    return subprocess.run([runner, 'run', suite / case, '--interpreter-backend', mode,
                           '--console-mode', 'CAPTURE', '--program-output-out', out],
                          cwd=cwd, capture_output=True, timeout=8)


def check(mode):
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(tmp)
        (cwd / 'work dir').mkdir()
        (cwd / 'work dir/input.txt').write_bytes(b'ok')
        for name in ['empty.txt', 'empty.err', '.uxb_shell_stdout.tmp', '.uxb_shell_stderr.tmp']:
            (cwd / name).write_bytes(b'preserve')
        result = run(mode, 'capture.uxb', cwd, 'capture.txt')
        if result.returncode:
            raise RuntimeError((mode, result.stdout, result.stderr))
        for name, expected in {
            'capture.txt': b'First\nSecond\n23\nready\n0\n124\nok\n0\n124\n0\n',
            'out.txt': b'First', 'err.txt': b'Second',
            'empty.txt': b'', 'empty.err': b'',
            '.uxb_shell_stdout.tmp': b'preserve', '.uxb_shell_stderr.tmp': b'preserve',
        }.items():
            actual = (cwd / name).read_bytes()
            if actual != expected:
                raise AssertionError((mode, name, actual, expected))
        bad = run(mode, 'duplicate.uxb', cwd, 'bad.txt')
        if not 0 < bad.returncode < 124 or b'duplicate SHELL option: TIMEOUT' not in bad.stdout + bad.stderr:
            raise AssertionError((bad.returncode, bad.stdout, bad.stderr))
        time.sleep(0.8)
        if (cwd / 'late').exists():
            raise AssertionError('child survived SHELL timeout')
        print('PASS', mode, 'capture, paths, codes, timeout, group cleanup, duplicate')


if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(2) as workers:
        list(workers.map(check, ('AST', 'MIR')))
