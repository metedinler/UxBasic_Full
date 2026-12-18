"""Reject integer-only division on extended real operands before emission."""
import json
from pathlib import Path
import sys

tests = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(tests / 'r2_numeric_surface'))
from run_tests import COMMANDS, six

compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
out.mkdir(parents=True)
results = []
for kind in ('BIGF', 'BIGD', 'BALL'):
    src = out / (kind + '.uxb')
    src.write_text(f'''DIM a AS {kind}
DIM b AS {kind}
a = BIGINIT({kind}, "12")
b = BIGINIT({kind}, "3")
PRINT a \\ b
''')
    for engine, flags in COMMANDS.items():
        dest = out / kind / engine
        dest.mkdir(parents=True)
        stage = six.run([compiler, *flags, src, '--out-root', dest], dest, 20)
        ok = (not stage['timedOut'] and stage['exitCode'] > 0
              and 'integer operands required' in stage['stdout'] + stage['stderr'])
        results.append(dict(kind=kind, engine=engine, passed=ok, stage=stage))
        if not ok:
            print(kind, engine, stage['stdout'][:140])
(out / 'diagnostics.json').write_text(json.dumps(results, indent=2))
passed = sum(r['passed'] for r in results)
print(f'BIGFP diagnostics {passed}/{len(results)}')
sys.exit(int(passed != len(results)))
