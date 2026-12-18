"""Reject missing, cyclic, executable and invalid bare imports on every route."""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'r2_numeric_surface'))
from run_tests import COMMANDS, six

compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
out.mkdir(parents=True)
for stem, body in [('circlea', 'IMPORT circleb'), ('circleb', 'IMPORT circlea'), ('sidefx', 'PRINT 17')]:
    (out / (stem + '.uxbh')).write_text(body + '\n')
checks = []
for name, stmt, expected in [
    ('cycle', 'IMPORT circlea', 'LEX_INCLUDE_CYCLE'),
    ('missing', 'IMPORT absentmodule133', 'LEX_INCLUDE_FAILED'),
    ('effect', 'IMPORT sidefx', 'UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED'),
    ('dll', 'IMPORT DLL "foo.dll"', 'IMPORT: expected syntax'),
    ('abi', 'IMPORT(DLL, "foo.dll")', 'IMPORT: unsupported language'),
]:
    src = out / (name + '.uxb')
    src.write_text(stmt + '\nPRINT 42\n')
    for engine, flags in COMMANDS.items():
        folder = out / name / engine
        folder.mkdir(parents=True)
        stage = six.run([compiler, *flags, src, '--out-root', folder], folder, 20)
        ok = (stage['exitCode'] > 0 and not stage['timedOut']
              and expected in stage['stdout'] + stage['stderr'])
        checks.append(dict(name=name, engine=engine, passed=ok, stage=stage))
        if not ok:
            print(name, engine, stage['stdout'][:160])
(out / 'checks.json').write_text(json.dumps(checks, indent=2))
passed = sum(c['passed'] for c in checks)
print(f'IMPORT diagnostics {passed}/{len(checks)}')
sys.exit(int(passed != len(checks)))
