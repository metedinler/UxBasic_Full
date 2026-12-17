"""Compare an exported compiler CSV with the D-050 public parsing surface."""
import csv
from pathlib import Path
import sys

from flow_cases import HELPERS, PARSE_RETIRED, SYNTAX


def check(path):
    with path.open(encoding="utf-8-sig", newline="") as report:
        rules = list(csv.DictReader(report))
    names = [rule["name"].strip().upper() for rule in rules]
    if len(set(names)) != len(names):
        raise ValueError("Duplicate builtin name")
    removed = set(names).intersection(PARSE_RETIRED)
    if removed:
        raise ValueError(f"Obsolete parse rules: {sorted(removed)}")
    policies = dict(zip(names, (r["arg_policy"] for r in rules)))
    for key, cases in SYNTAX.items():
        if key in HELPERS:
            expected = ",".join(["STRING"] + ["I32"] * (HELPERS[key] - 1))
            if policies.get(key) != expected:
                raise ValueError(f"Incorrect internal VAL contract for {key}")
            continue
        if cases[0] in ("val", "valn") and key != "VAL(OF T,...)":
            if not policies.get(key, "").startswith("PARSE:STRING"):
                raise ValueError(f"Missing typed parser contract for {key}")
    for kind in ("LIST", "DICT", "SET"):
        if policies.get(kind + "NEW") != "NOARGS" or kind + "_NEW" in policies:
            raise ValueError(f"Invalid public {kind} constructor")
    if policies.get("CPLEN") != "STRING[,INTEGER]" or "REF" not in policies:
        raise ValueError("Registry no longer contains CPLEN and REF contracts")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: check_parse_registry.py REPORT.csv")
    check(Path(sys.argv[1]))
    print("PASS typed parse registry")
