"""Turn the pinned Unicode break tests into uXBasic programs and expected counts."""
import argparse
from pathlib import Path
from grapheme import records


def literal(points):
    parts = []
    run = ''
    for cp in points:
        if cp < 32:
            if run:
                parts.append('"' + run + '"')
                run = ''
            parts.append(f'CHR({cp})')
        else:
            run += chr(cp).replace('"', '""')
    if run:
        parts.append('"' + run + '"')
    return ' + '.join(parts)


def emit(directory, output):
    groups = {'text': [], 'nul': []}
    for line in records(directory, 'GraphemeBreakTest.txt'):
        items = line.split()
        points = [int(x, 16) for x in items[1::2]]
        groups['nul' if 0 in points else 'text'].append(
            (f'PRINT LEN(GRAPHEME, {literal(points)})', str(items.count('÷') - 1)))
    for group, rows in groups.items():
        suite = output / group
        (suite / 'expected').mkdir(parents=True, exist_ok=True)
        print(group, len(rows))
        for index in range(0, len(rows), 64):
            stem = f'grapheme_{index:03d}'
            src, expected = zip(*rows[index:index+64])
            (suite / (stem+'.uxb')).write_text('\n'.join(src)+'\n', encoding='utf-8')
            (suite / 'expected' / (stem+'.txt')).write_text('\n'.join(expected)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    emit(args.directory, args.output)
