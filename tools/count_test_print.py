"""Estimate files with a PRINT statement, counting each source path once."""
from collections import Counter
from pathlib import Path
import argparse
import re

# Replace strings and line comments before recognizing statement boundaries.
IGNORED = re.compile(r'"(?:""|[^"\n])*"|\x27[^\n]*|^\s*rem\b[^\n]*', re.I | re.M)
PRINT = re.compile(r'(?:^|:|\bthen\b|\belse\b)\s*print\b', re.I | re.M)


def measure(folder):
    totals, hits = Counter(), Counter()
    for path in folder.rglob('*'):
        ext = path.suffix.lower()
        if ext not in ('.uxb', '.bas') or not path.is_file():
            continue
        source = path.read_text(encoding='utf-8-sig', errors='replace')
        totals[ext] += 1
        if PRINT.search(IGNORED.sub(' ', source)):
            hits[ext] += 1
    for ext in sorted(totals):
        print(folder, ext, hits[ext], totals[ext], sep='\t')
    print(folder, 'ALL', sum(hits.values()), sum(totals.values()), sep='\t')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', nargs='+', type=Path)
    print('folder', 'extension', 'with_print', 'files', sep='\t')
    for root in parser.parse_args().folders:
        if not root.is_dir():
            parser.error(f'{root} is not a directory')
        measure(root)
