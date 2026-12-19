"""Verify a standalone SHELL run and export just its measured R2 rows."""
import csv
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_coverage import classify, ENGINES
from check_shell import checks, PROGRAMS, DIAGNOSTICS
from flow_cases import SYNTAX
from run_tests import six


def verify(out):
    run = json.loads((out / "six_engines/results.json").read_text(encoding="utf-8"))
    exe = run["compilerExecutable"]
    if six.digest(exe["path"]) != exe["sha256"]:
        raise ValueError("Compiler executable has changed")
    evidence = list(checks(out, run))
    names = set(PROGRAMS) | set(DIAGNOSTICS)
    rows = {item: keys for item, keys in SYNTAX.items() if keys[0] in PROGRAMS}
    if {key for keys in rows.values() for key in keys} != names:
        raise ValueError("Incomplete SHELL evidence mapping")
    with TemporaryDirectory() as tmp:
        def measure(items):
            return {row["Öğe"]: row for row in classify(Path(tmp), items) if row["Öğe"] in rows}

        measured = measure(evidence)
        if measured.keys() != rows.keys() or any(
                row[engine] != "SAMPLE_PASS" for row in measured.values() for engine in ENGINES[:6]):
            raise ValueError("Incomplete or failed SHELL run")
        # Remove each result, then mark just that result failed. All other
        # engine columns and all unrelated rows must remain unchanged.
        for item in evidence:
            stem, engine = item["name"].split("/")
            other = [entry for entry in evidence if entry != item]
            for status, entries in (("INCOMPLETE", other), ("FAIL", other + [dict(item, passed=False)])):
                actual = measure(entries)
                for name, row in measured.items():
                    expected = row.copy()
                    if stem in rows[name]:
                        expected[engine] = status
                    if actual[name] != expected:
                        raise ValueError(f"{name}/{engine} did not track {stem} {status}")
    with (out / "shell_delta.tsv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["R2", "Öğe", "Tür", "Test", *ENGINES],
                                delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(measured.values())
    print(f"PASS {len(rows)} R2 rows, {2 * len(evidence)} evidence mutations")


if __name__ == "__main__":
    verify(Path(sys.argv[1]).resolve())
