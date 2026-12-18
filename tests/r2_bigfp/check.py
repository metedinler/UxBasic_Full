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
for rel in ('bigi_quotient.uxb', 'expected/bigi_quotient.txt'):
    (suite / rel).write_bytes((root / 'r2_bigfp' / rel).read_bytes())
errors = {}
diagnostics = {}
for family in ('big_dispatch', 'big_precision', 'ball_interval'):
    source = root / family
    for stem, case in json.loads((source / 'cases.json').read_text()).items():
        if stem == 'ball_idiv':
            diagnostics[source / (stem + '.uxb')] = case['error']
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

# The semantic gate rejects integer division of balls before code emission.
sys.path.insert(0, str(numeric))
from run_tests import COMMANDS, six

checks = []
for path, wanted in diagnostics.items():
    for engine, args in COMMANDS.items():
        folder = out / 'diagnostics' / path.stem / engine
        folder.mkdir(parents=True)
        stage = six.run([compiler, *args, path, '--out-root', folder], folder, 30)
        ok = (stage['exitCode'] > 0 and not stage['timedOut']
              and wanted in stage['stdout'] + stage['stderr'])
        checks.append(dict(engine=engine, source=str(path), expected=wanted, passed=ok, stage=stage))
(out / 'diagnostics.json').write_text(json.dumps(checks, indent=2))
if not checks or not all(row['passed'] for row in checks):
    raise SystemExit('BIGFP diagnostic mismatch, see diagnostics.json')
print(f'PASS BIGFP diagnostics {len(checks)}')

# Verify the type on the nested product, even where a dynamic value could
# otherwise hide an accidental F64 promotion.
for engine in COMMANDS:
    report = out / 'executions' / 'bigi_quotient' / engine / 'son/json/mir/canonical_mir.json'
    instructions = json.loads(report.read_text(encoding='utf-8-sig'))['instructions']
    arithmetic = [i for i in instructions if i['opcode'] in
                  ('MIR_FDIV', 'MIR_DIV', 'MIR_IDIV', 'MIR_MUL', 'MIR_FMUL')]
    if len(arithmetic) != 4 or any(i['type'] != 'TYPE_BIGINT' for i in arithmetic):
        raise SystemExit(f'{engine}: BIGI quotient or product lost precision in MIR')
print(f'PASS BIGI MIR types {len(COMMANDS)}')
