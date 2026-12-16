"""Verify cancellation edges in the compiler's exported real MIR graph."""
import argparse
import json
from pathlib import Path
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--uxb', required=True, type=Path)
p.add_argument('--output', required=True, type=Path)
a = p.parse_args()
a.output.mkdir(parents=True, exist_ok=False)
graph = a.output.resolve() / 'mir.json'
source = Path(__file__).parents[2] / 'task_legacy_v2' / 'cancel_running.uxb'
cmd = [str(a.uxb.resolve()), 'mir', str(source), '--mir-full-json-out', str(graph),
       '--out-root', str(a.output.resolve() / 'build')]
r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60)
result = {'command': cmd, 'exit': r.returncode, 'stdout': r.stdout, 'stderr': r.stderr}
(a.output / 'command.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
assert r.returncode == 0, result
data = json.loads(graph.read_text(encoding='utf-8-sig'))

def functions(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get('blocks'), list) and any('instructions' in b for b in obj['blocks']):
            yield obj
        else:
            for value in obj.values():
                yield from functions(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from functions(value)

counts = {'instructions': 0, 'cancel_edges': 0, 'cleanup_instructions': 0, 'completion_edges': 0}
for fn in functions(data):
    ids = {b.get('id', b.get('block_id')) for b in fn['blocks']}
    for b in fn['blocks']:
        for ins in b['instructions']:
            counts['instructions'] += 1
            for key in ('cancel_target_plus1', 'finally_depth', 'cancel_boundary'):
                assert isinstance(ins.get(key), int), (key, ins)
            if ins['cancel_target_plus1']:
                assert ins['cancel_target_plus1'] - 1 in ids, (ids, ins)
                counts['cancel_edges'] += 1
            counts['cleanup_instructions'] += ins['finally_depth'] > 0
            counts['completion_edges'] += ins['cancel_boundary'] > 0
assert counts['instructions'] > 0, counts

# S-135: a FOR EACH LIST snapshot must carry the provider-specific
# owner metadata on instructions in the task body. This is a structural check
# on the real exported MIR, not a textual fixture check.
snapshot_graph = a.output.resolve() / 'cancel_each_snapshot.mir.json'
snapshot_source = Path(__file__).with_name('cancel_each_snapshot.uxb').resolve()
snapshot_cmd = [str(a.uxb.resolve()), 'mir', str(snapshot_source),
                '--mir-full-json-out', str(snapshot_graph),
                '--out-root', str(a.output.resolve() / 'snapshot-build')]
sr = subprocess.run(snapshot_cmd, capture_output=True, text=True, encoding='utf-8',
                    errors='replace', timeout=60)
assert sr.returncode == 0, {'command': snapshot_cmd, 'stdout': sr.stdout, 'stderr': sr.stderr}
snapshot_data = json.loads(snapshot_graph.read_text(encoding='utf-8-sig'))
snapshot_instructions = []
for fn in functions(snapshot_data):
    for block in fn['blocks']:
        snapshot_instructions.extend(block['instructions'])
snapshot_owner_edges = [ins for ins in snapshot_instructions
                        if ins.get('cancel_cleanup_handles')
                        and ins.get('cancel_cleanup_ops') == 'LISTCLEAR']
assert snapshot_owner_edges, 'FOR EACH LIST owner metadata missing from exported MIR'
backedge_owner_edges = [ins for ins in snapshot_owner_edges
                        if str(ins.get('opcode', '')).upper() in ('JMP', 'MIR_JMP')]
assert backedge_owner_edges, 'iterator back-edge JMP is missing snapshot-owner metadata'

result = {'passed': True, **counts,
          'snapshot_owner_metadata': len(snapshot_owner_edges),
          'backedge_owner_metadata': len(backedge_owner_edges),
          'snapshot_source': str(snapshot_source)}
(a.output / 'result.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print('PASS real MIR cancellation graph:', result)
