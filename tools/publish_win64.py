"""Build and smoke-test in one private slot before replacing the Linux-hosted Win64 tools."""
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def publish(out):
    stage = out / '.uxb-candidate'
    if stage.exists():
        if stage.is_symlink() or not (stage / '.owned').is_file():
            raise ValueError('Bilinmeyen aday dizini korunuyor')
        shutil.rmtree(stage)
    stage.mkdir()
    (stage / '.owned').touch()
    try:
        subprocess.run(['bash', ROOT / 'tools/linux_win64_smoke.sh', stage], check=True)
        version = subprocess.check_output([os.environ.get('WINE', 'wine'), 'uxb.exe', '--version'],
                                          cwd=stage, text=True).strip()
        match = re.fullmatch(r'uXBasic (\d+\.\d+\.\d+)', version)
        if not match:
            raise ValueError('Geçersiz sürüm')
        exe = stage / 'uxb.exe'
        record = dict(utc=datetime.now(timezone.utc).isoformat(), exe=exe.name,
                      version=match[1], sha256=hashlib.sha256(exe.read_bytes()).hexdigest())
        with (out / 'compiler-history.jsonl').open('a') as history:
            for name in ('libuxb_runtime.a', 'uxb_runtime.dll', exe.name):
                (stage / name).replace(out / name)
            print(json.dumps(record), file=history, flush=True)
            os.fsync(history.fileno())
        print(json.dumps(record))
    finally:
        shutil.rmtree(stage)


if __name__ == '__main__':
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if sys.argv[2:] == ['--candidate']:
        publish(out)
    else:
        with (out / '.publish.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            cmd = [sys.executable, ROOT / 'tests/support/guard_linux.py', '--work', out, '--',
                   sys.executable, Path(__file__).resolve(), out, '--candidate']
            sys.exit(subprocess.run(cmd).returncode)
