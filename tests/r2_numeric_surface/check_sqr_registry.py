"""Check the public SQR type contract in live compiler CSV reports."""
import csv
from pathlib import Path
import sys


def check(path):
    with path.open(encoding="utf-8-sig", newline="") as report:
        rows = [row for row in csv.DictReader(report)
                if row["name"].strip().upper() in ("SQR", "SQRT")]
    expected = {"name": "SQR", "return_type": "TYPE_F64",
                "arg_policy": "NUMONLY:1", "target_policy": "ALL"}
    if len(rows) != 1 or any(rows[0][key] != value for key, value in expected.items()):
        raise ValueError(f"{path}: expected a single SQR contract, got {rows}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: check_sqr_registry.py REPORT.csv [REPORT.csv ...]")
    for filename in sys.argv[1:]:
        check(Path(filename))
        print("PASS", filename)
