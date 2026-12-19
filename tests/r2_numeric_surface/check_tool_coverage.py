"""Verify shared tool-role positives, route-specific negatives and missing evidence."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_coverage import classify
from tool_roles import ROLES, ROUTES, tool_checks


def verify(run):
    main = json.loads((run / "six_engines/results.json").read_text(encoding="utf8"))
    evidence = list(tool_checks(run / "tool_roles", main))
    with TemporaryDirectory() as tmp:
        def measure(items):
            return {row["Öğe"]: row for row in classify(Path(tmp), items) if row["Öğe"] in ROLES}

        baseline = measure(evidence)
        if any(row[engine] != "TOOL_PASS" for row in baseline.values() for engine in ROUTES):
            raise ValueError("Missing role or diagnostic")
        for item in evidence:
            stem, engine = item["name"].split("/")
            other = [entry for entry in evidence if entry != item]
            for status, items in (("INCOMPLETE", other), ("FAIL", other + [dict(item, passed=False)])):
                measured = measure(items)
                for name, row in baseline.items():
                    expected = row.copy()
                    if row["Test"] == stem:
                        expected[engine] = status
                    if measured[name] != expected:
                        raise ValueError(f"Incorrect {name}/{engine} status")
    print(f"PASS {len(baseline)} tool roles, {len(evidence)} routes, {2 * len(evidence)} mutations")


if __name__ == "__main__":
    verify(Path(sys.argv[1]).resolve())
