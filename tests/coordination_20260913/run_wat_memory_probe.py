"""Compile the real FreeBASIC emitter, validate its WASM and execute memory operations."""
from pathlib import Path
from datetime import datetime
import hashlib
import json
import subprocess

root = Path(__file__).resolve().parents[2]
test = Path(__file__).resolve().parent
out = root / 'reports/coordination_20260913' / ('wat_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
out.mkdir(parents=True, exist_ok=False)
steps = []

def run(label, args):
    args = list(map(str, args))
    p = subprocess.run(args, cwd=root, capture_output=True, timeout=120)
    (out / (label + '.stdout')).write_bytes(p.stdout)
    (out / (label + '.stderr')).write_bytes(p.stderr)
    steps.append(dict(label=label, command=args, cwd=str(root), exit=p.returncode))
    if p.returncode:
        raise RuntimeError(label + ': ' + p.stderr.decode(errors='replace') + p.stdout.decode(errors='replace'))
    return p.stdout

try:
    run('fbc', [root/'tools/FreeBASIC-1.10.1-win64/fbc64.exe', '-x', out/'emit.exe', test/'wat_memory_emit.bas'])
    (out/'memory.wat').write_bytes(run('emit', [out/'emit.exe']))
    run('wat2wasm', [root/'tools/wabt/bin/wat2wasm.exe', out/'memory.wat', '-o', out/'memory.wasm'])
    run('validate', [root/'tools/wabt/bin/wasm-validate.exe', out/'memory.wasm'])
    print(run('runtime', ['node', test/'wat_memory_runtime.cjs', out/'memory.wasm']).decode())
finally:
    manifest = dict(source_sha256=hashlib.sha256((root/'src/codegen/wasm/wat/wat_memory.fbs').read_bytes()).hexdigest(), steps=steps)
    (out/'acceptance.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print('REPORT=' + str(out))
