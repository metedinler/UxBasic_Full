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


def verify_web(stage, wabt):
    """Reject a candidate that cannot execute a local forward in both web engines."""
    wine = os.environ.get('WINE', 'wine')
    suite = ROOT / 'tests/declare_siki'
    name = 'declare_yerel_ad'
    expected = (suite / 'expected' / (name + '.txt')).read_text(encoding='utf-8')
    wasm_tool = 'Z:' + str(wabt.resolve(strict=True)).replace('/', chr(92))
    for engine, options, script in (
        ('JS', ['--js-out', 'program.js'], 'program.js'),
        ('WASM', ['--emit-wasm', '--wat-out', 'program.wat', '--wasm-out', 'program.wasm',
                  '--wat2wasm=' + wasm_tool], 'run_wasm.js'),
    ):
        folder = stage / engine
        folder.mkdir()
        source = name + '.uxb'
        shutil.copyfile(suite / source, folder / source)
        verb = 'jsw' if engine == 'JS' else 'wat'
        subprocess.run([wine, stage / 'uxb.exe', verb, source, '--out-root', '.', *options],
                       cwd=folder, timeout=30, check=True)
        result = subprocess.check_output(['node', script], cwd=folder, text=True, timeout=15)
        if result != expected:
            raise ValueError(f'{engine} DECLARE: {result!r} != {expected!r}')
        print(f'PASS {engine} {name}')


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
        verify_web(stage, out / 'wat2wasm')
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
