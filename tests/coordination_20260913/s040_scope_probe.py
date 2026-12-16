"""End-to-end coverage scope regression; preserve fixtures/reports for review."""
from pathlib import Path
from datetime import datetime
import csv
import hashlib
import json
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
analyzer = root / 'uxb_full_coverage_analyzer.py'
out = root / 'reports/coordination_20260913' / ('s040_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
# A parent named build must not exclude the explicitly selected source tree.
project = out / 'build/project'
src = project / 'src'
files = {
    'src/parser/lexer/lexer_keyword_table.fbs': 'Function IsKeyword()\nSelect Case word\nCase "INSIDE_SENTINEL"\nEnd Select\nEnd Function\n',
    'src/codegen/probe.fbs': 'Print "INSIDE_SENTINEL"\n',
    'src/BUILD/ignored.fbs': 'Print "BUILD_SENTINEL"\n',
    'src/node_modules/ignored.js': 'const vendor = 1;\n',
    'docs/outside.md': 'OUTSIDE_SENTINEL\n',
    'src/surface/uxb_surface_registry.fbs': 'Function UXBSurfaceKnown()\nSelect Case word\nCase "REGISTRY_SENTINEL"\nEnd Select\nEnd Function\n',
}
for name, content in files.items():
    target = project / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')

results = []
def run(label, source, dest, extra=(), expected=None):
    command = [sys.executable, str(analyzer), '--src', str(source), '--out', str(dest), *extra]
    proc = subprocess.run(command, capture_output=True, timeout=60)
    (out / (label + '.stdout')).write_bytes(proc.stdout)
    (out / (label + '.stderr')).write_bytes(proc.stderr)
    ok = proc.returncode == (2 if expected is None else 0)
    inventory = []
    if expected is not None and proc.returncode == 0:
        with (dest / 'uxb_file_inventory.csv').open(encoding='utf-8-sig', newline='') as f:
            inventory = list(csv.DictReader(f))
        # Inventory header is part of the public report, inspect its path field.
        paths = {row['relpath'] for row in inventory}
        ok = paths == set(expected)
    results.append(dict(case=label, passed=ok, exit=proc.returncode, command=command,
                        inventory=inventory))
    assert ok, results[-1]
    return dest

normal = ['src/parser/lexer/lexer_keyword_table.fbs', 'src/codegen/probe.fbs',
          'src/surface/uxb_surface_registry.fbs']
run('src_scope', src, out / 'normal', expected=normal)
run('include_dist', src, out / 'inclusive', extra=['--include-dist'],
    expected=normal + ['src/BUILD/ignored.fbs', 'src/node_modules/ignored.js'])
run('nested_output_first', src, src / 'coverage output', expected=normal)
run('nested_output_repeat', src, src / 'coverage output', expected=normal)
run('same_output_first', src / 'codegen', src / 'codegen', expected=['src/codegen/probe.fbs'])
run('same_output_repeat', src / 'codegen', src / 'codegen', expected=['src/codegen/probe.fbs'])
# Separate branch: canonical registry outside this selection must not be read.
dest = run('codegen_only', src / 'codegen', src / 'codegen', expected=['src/codegen/probe.fbs'])
with (dest / 'uxb_full_surface_coverage.csv').open(encoding='utf-8-sig', newline='') as f:
    surfaces = {row['surface_name'] for row in csv.DictReader(f)}
assert 'INSIDE_SENTINEL' not in surfaces and 'REGISTRY_SENTINEL' not in surfaces
run('invalid_source', project / 'absent', out / 'invalid')
run('source_is_file', src / 'codegen/probe.fbs', out / 'file')
run('ancestor_output', src / 'parser', project, expected=['src/parser/lexer/lexer_keyword_table.fbs'])
(out / 'acceptance.json').write_text(json.dumps({
    'passed': all(r['passed'] for r in results), 'cases': results,
    'analyzer_sha256': hashlib.sha256(analyzer.read_bytes()).hexdigest(),
}, indent=2), encoding='utf-8')
print(f'{len(results)}/{len(results)} PASS: {out}')
