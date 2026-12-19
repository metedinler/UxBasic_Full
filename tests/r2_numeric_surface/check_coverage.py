"""Verify the R2 report cannot pass a row with missing or failed evidence."""
import csv
import json
import shutil
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_code_addresses import PROGRAMS as ADDRESS_PROGRAMS, NATIVE
from coverage import ROLES, ENGINES, export_checks, read_checks, write_coverage


def classify(directory, checks):
    (directory / "results.json").write_text(json.dumps({"checks": checks}), encoding="utf-8")
    write_coverage(directory)
    with (directory / "r2.tsv").open(encoding="utf-8") as report:
        return list(csv.DictReader(report, delimiter="\t"))


def check_export_integrity(run):
    """A removed or edited artifact must invalidate its evidence without changing the run."""
    base = run / "exports"
    main = json.loads((run / "six_engines/results.json").read_text(encoding="utf-8"))
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        paths = json.loads((base / "hashes.json").read_text(encoding="utf-8"))
        for name in ["hashes.json", "diagnostics.json", "six_engines/results.json", *paths]:
            path = Path(name)
            if path.is_absolute() or ".." in path.parts:
                raise ValueError("Unexpected export path")
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(base / path, root / path)
        list(export_checks(root, main))
        for key in ("six_engines/sample_bas/AST/sample.ast.json", "six_engines/sample_uxb/WASM/pre.txt",
                    "six_engines/sample_bas/JS/program.js", "six_engines/sample_bas/WASM/program.wat",
                    "six_engines/sample_uxb/WASM/program.wasm"):
            target = root / key
            for content in (None, b"bad export"):
                if content is None:
                    target.unlink()
                else:
                    target.write_bytes(content)
                try:
                    list(export_checks(root, main))
                except ValueError as error:
                    if key not in str(error):
                        raise
                else:
                    raise ValueError(f"Invalid artifact accepted: {key}")
            shutil.copyfile(base / key, target)


def check(run):
    checks = read_checks(run)
    positives = json.loads((run / "six_engines/results.json").read_text(encoding="utf-8"))["cases"]
    wstring = run / "wstring/results.json"
    if wstring.exists():
        positives.extend(json.loads(wstring.read_text(encoding="utf-8"))["positive"]["cases"])
    headers = run / "filetypes/six_engines/results.json"
    if headers.exists():
        positives.extend(json.loads(headers.read_text(encoding="utf-8"))["cases"])
    exports = run / "exports/six_engines/results.json"
    if exports.exists():
        check_export_integrity(run)
        positives.extend(json.loads(exports.read_text(encoding="utf-8"))["cases"])
    declarations = run / "declare/six_engines/results.json"
    if declarations.exists():
        positives.extend(json.loads(declarations.read_text(encoding="utf-8"))["cases"])
    events = run / "events/six_engines/results.json"
    if events.exists():
        positives.extend(json.loads(events.read_text(encoding="utf-8"))["cases"])
    mixins = run / "mixins/six_engines/results.json"
    if mixins.exists():
        positives.extend(json.loads(mixins.read_text(encoding="utf8"))["cases"])
    effects = run / "effects/six_engines/results.json"
    if effects.exists():
        positives.extend(json.loads(effects.read_text(encoding="utf8"))["cases"])
    derive = run / "derive/six_engines/results.json"
    if derive.exists():
        positives.extend(json.loads(derive.read_text(encoding="utf8"))["cases"])
    invariant = run / "invariant/six_engines/results.json"
    if invariant.exists():
        positives.extend(json.loads(invariant.read_text(encoding="utf8"))["cases"])
    base = run / "base/six_engines/results.json"
    if base.exists():
        positives.extend(json.loads(base.read_text(encoding="utf8"))["cases"])
    decorator = run / "decorator/six_engines/results.json"
    if decorator.exists():
        positives.extend(json.loads(decorator.read_text(encoding="utf8"))["cases"])
    while_let = run / "while_let/six_engines/results.json"
    if while_let.exists():
        positives.extend(json.loads(while_let.read_text(encoding="utf8"))["cases"])
    streams = run / "stream/six_engines/results.json"
    if streams.exists():
        positives.extend(json.loads(streams.read_text(encoding="utf8"))["cases"])
    observable = run / "observable/six_engines/results.json"
    if observable.exists():
        positives.extend(json.loads(observable.read_text(encoding="utf8"))["cases"])
    stringx = run / "stringx/six_engines/results.json"
    if stringx.exists():
        positives.extend(json.loads(stringx.read_text(encoding="utf8"))["cases"])
    processes = run / "process/six_engines/results.json"
    if processes.exists():
        positives.extend(json.loads(processes.read_text(encoding="utf8"))["cases"])
    addresses = run / "addresses/six_engines/results.json"
    if addresses.exists():
        positives.extend(json.loads(addresses.read_text(encoding="utf-8"))["cases"])
        inline = run / "addresses/inline/results.json"
        positives.extend(json.loads(inline.read_text(encoding="utf-8"))["cases"])
    shell = run / "shell/six_engines/results.json"
    if shell.exists():
        positives.extend(json.loads(shell.read_text(encoding="utf-8"))["cases"])
    keyboard = run / "keyboard/six_engines/results.json"
    if keyboard.exists():
        positives.extend(json.loads(keyboard.read_text(encoding="utf-8"))["cases"])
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
            if row["Öğe"] in ROLES:
                status = "TOOL_PASS"
            if any(row[engine] != ("NATIVE_REQUIRED" if row["Öğe"] in ADDRESS_PROGRAMS
                                    and engine not in NATIVE else status) for engine in engines):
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
