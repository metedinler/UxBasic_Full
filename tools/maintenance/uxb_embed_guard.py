"""Generate FreeBASIC runtime literals. Refuse edits to generated bodies unless forced."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import Callable


@dataclass
class EmbedTarget:
    name: str
    source: Path
    output: Path
    render: Callable


def basic_string_lines(lines):
    return ['    s &= "' + line.replace('"', '""') + '" & Chr(10)' for line in lines]


def digest(text):
    return sha256(text.encode('utf-8')).hexdigest()


def main_for(targets, root):
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=root)
    parser.add_argument('--target', choices=['all', *targets(root)], default='all')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--force', action='store_true')
    opts = parser.parse_args()
    pending = {}
    for name, target in targets(opts.root).items():
        if opts.target not in ('all', name):
            continue
        source = target.source.read_text(encoding='utf-8-sig')
        body = target.render(source.splitlines())
        checksum = digest('\n'.join(body))
        path = target.source.relative_to(opts.root).as_posix()
        body.insert(1, f"' uxb-embed: source={path} source-sha256={digest(source)} body-sha256={checksum}")
        expected = '\n'.join(body)
        old = target.output.read_text(encoding='utf-8-sig') if target.output.exists() else ''
        if old == expected:
            continue
        previous = old.split('\n')
        if previous[:1] == body[:1] and previous[2:] == body[2:] and len(previous) > 1 and previous[1].startswith("' uxb-embed:"):
            # Historical bundles use different digest conventions but identical code.
            continue
        if old and not opts.force and not opts.check:
            marker = previous.pop(1) if len(previous) > 1 else ''
            if not marker.endswith(' body-sha256=' + digest('\n'.join(previous))):
                print('Generated body changed or legacy checksum, inspect before --force:', target.output)
                return 2
        pending[target.output] = expected
    for path, text in pending.items():
        print('stale' if opts.check else 'updated', path)
        if not opts.check:
            path.write_text(text, encoding='utf-8')
    return int(opts.check and bool(pending))
