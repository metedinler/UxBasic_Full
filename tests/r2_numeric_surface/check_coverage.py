"""Verify the R2 report cannot pass a row with missing or failed evidence."""
import csv
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from coverage import ENGINES, read_checks, write_coverage


def classify(directory, checks):
    (directory / "results.json").write_text(json.dumps({"checks": checks}), encoding="utf-8")
    write_coverage(directory)
    with (directory / "r2.tsv").open(encoding="utf-8") as report:
        return list(csv.DictReader(report, delimiter="\t"))


def check(run):
    checks = read_checks(run)
    positives = json.loads((run / "six_engines/results.json").read_text(encoding="utf-8"))["cases"]
    wstring = run / "wstring/results.json"
    if wstring.exists():
        positives.extend(json.loads(wstring.read_text(encoding="utf-8"))["positive"]["cases"])
    headers = run / "filetypes/six_engines/results.json"
    if headers.exists():
        positives.extend(json.loads(headers.read_text(encoding="utf-8"))["cases"])
    programs = {Path(c["source"]).stem for c in positives}
    engines = {c["engine"] for c in positives}
    if not programs or not set(ENGINES[:6]) <= engines:
        raise ValueError("Expected a complete six-engine run")
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        baseline = classify(directory, checks)
        mapped = [row for row in baseline if row["Test"]]
        for row in mapped:
            status = "SAMPLE_PASS" if row["Test"] in programs else "REMOVED_PASS"
            if any(row[engine] != status for engine in engines):
                raise ValueError(f"Incomplete baseline for {row['Öğe']}")
        for engine in engines:
            for positive in (True, False):
                # Drop only this engine's positives or only its diagnostics.
                def affected(item):
                    stem, target = item["name"].rsplit("/", 1)
                    return target == engine and (stem in programs) == positive

                partial = [item for item in checks if not affected(item)]
                broken = [dict(item, passed=False) if affected(item) else item for item in checks]
                for sample, expected in ((partial, "INCOMPLETE"), (broken, "FAIL")):
                    actual = classify(directory, sample)
                    for row, result in zip(baseline, actual, strict=True):
                        want = row.copy()
                        if row["Test"] and (not positive or row["Test"] in programs):
                            want[engine] = expected
                        if result != want:
                            raise ValueError(f"{row['Öğe']} {engine} expected {want[engine]}, got {result[engine]}")
        print(f"PASS R2 evidence classification for {len(mapped)} rows across {len(engines)} engines")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
