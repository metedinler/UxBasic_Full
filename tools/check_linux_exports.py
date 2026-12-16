"""Compare linux/check_libraries.py call evidence with public ELF functions."""
import argparse
import csv
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("libdir", type=Path)
    parser.add_argument("calls", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    called = {tuple(pair) for pair in json.loads(args.calls.read_text())}
    exports = set()
    for path in sorted(args.libdir.glob("lib*.so")):
        lib = path.name[3:-3]
        output = subprocess.check_output(
            ["nm", "-D", "--defined-only", "--format=posix", str(path)], text=True)
        for line in output.splitlines():
            name, kind, *_ = line.split()
            if kind in ("T", "W", "i"):
                exports.add((lib, name.split("@")[0]))
    if not called or called - exports:
        raise SystemExit(f"Empty or unmatched call evidence: {sorted(called - exports)}")
    with args.report.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["library", "symbol", "ctypes_call"])
        for pair in sorted(exports):
            writer.writerow([*pair, "CALLED" if pair in called else "UNMAPPED"])
    for lib in sorted({lib for lib, _ in exports}):
        symbols = {pair for pair in exports if pair[0] == lib}
        print(f"{lib} {len(symbols & called)}/{len(symbols)}")
    print(f"Total {len(called)}/{len(exports)}")


if __name__ == "__main__":
    main()
