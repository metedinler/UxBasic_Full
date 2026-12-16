"""List declared surfaces separately from runtime evidence. Run at repo root."""
import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


def read(path):
    return Path(path).read_text(encoding='utf-8-sig')


def inventory():
    surface = read('src/surface/uxb_surface_registry.fbs')
    group = surface.split('Function UXBSurfaceGroup(', 1)[1].split('End Function', 1)[0]
    for keys, kind in re.findall(r'Case (.*?):\s*Return "([^"]+)"', group):
        for key in re.findall('"([^"]+)"', keys):
            yield 'surface', kind, key
    lexer = read('src/parser/lexer/lexer_keyword_table.fbs')
    for line in re.findall(r'^\s*Case (".*)', lexer, re.M):
        for word in re.findall('"([^"]+)"', line.split(':')[0]):
            yield 'lexer', 'keyword', word
    for path, pattern, kind in [
        ('type_builtin_registry', r'UXBBuiltinTypeRuleMake\("([^"]+)"', 'builtin'),
        ('type_kinds', r'Const (TYPE_\w+) As String', 'type'),
    ]:
        for key in re.findall(pattern, read('src/type_binding/' + path + '.fbs')):
            yield 'type_binding', kind, key
    with open('tests/plan/command_compatibility_win11.csv', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            yield 'command', row['command'], row['syntax']
    for lib in json.loads(read('manifests/uxb_library_system.json'))['libraries']:
        yield 'library', lib['tier'], lib['name']
    data = json.loads(read('manifests/uxb_dll_inventory.json'))
    for api in data['wrapper_apis']:
        yield 'wrapper', api['wrapper'], api['syntax']
    for dll in data['dlls']:
        for symbol in dll['exports']:
            yield 'export', dll['name'], symbol


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    engines = 'AST MIR MIR_Win64 Linux_ELF Ranix JS WAT WASM'.split()
    counts = Counter()
    with args.output.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['registry', 'group', 'entry', *engines])
        for source, group, entry in inventory():
            counts[source] += 1
            writer.writerow([source, group, entry, *(['UNMAPPED'] * len(engines))])
    print(dict(counts))
