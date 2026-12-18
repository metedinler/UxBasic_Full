"""Run the reference arithmetic and enclosure examples on all six backends."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
suite = out / 'inputs'
(suite / 'expected').mkdir(parents=True)
numeric = root / 'r2_numeric_surface'
for rel in ('bigi_ops.uxb', 'expected/bigi_ops.txt'):
    (suite / rel).write_bytes((numeric / rel).read_bytes())
errors = {}
for family in ('big_dispatch', 'big_precision', 'ball_interval'):
    source = root / family
    for stem, case in json.loads((source / 'cases.json').read_text()).items():
        if stem in ('bigi', 'ball_idiv', 'short_buffer'):
            continue
        program = stem + '.uxb'
        (suite / program).write_bytes((source / program).read_bytes())
        if 'output' in case:
            (suite / 'expected' / (stem + '.txt')).write_text(case['output'] + '\n')
        else:
            errors[stem] = case['error']

manifest = out / 'errors.json'
manifest.write_text(json.dumps(errors, indent=2))
subprocess.run([sys.executable, root / 'support/run_six_engine_parity.py',
                '--compiler', compiler, '--suite', suite, '--out', out / 'executions',
                '--runtime-errors', manifest, '--timeout', '15', '--exact-lines',
                '--response-artifacts', '--engines', 'AST', 'MIR', 'AST-x64', 'MIR-x64', 'JS', 'WASM'],
               check=True)
