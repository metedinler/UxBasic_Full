"""Join this suite's actual results to all 490 R2 rows. No inference from spelling."""
import csv
import hashlib
import json
from pathlib import Path
import sys
from flow_cases import FLOW, RETIRED, TYPES, SYNTAX, PARSE_RETIRED, COLLECTION_RETIRED, OTHER_RETIRED
from operator_cases import OPERATORS, operator_id

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT / "doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/04_MOTOR_TAM_YUZEY_MATRISI_R2.tsv"
ENGINES = ["AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM", "ELF64"]
PROBES = {
    "unary": "ABS ASC ATN CHR COS EXP FIX INT LCASE LEN LOG LTRIM RTRIM SGN SIN SQR TAN UCASE",
    "text": "LEFT RIGHT MID TRIM SPACE STR",
    # STRING is a type row in R2. STRING(count, text) alone does not cover that contract.
    "conversions": "CINT CLNG CDBL CSNG ISNAN ISINF ISFINITE",
}


def read_checks(directory):
    data = json.loads((directory / "results.json").read_text(encoding="utf-8"))
    internal = directory / "internal_val/results.json"
    if internal.exists():
        extra = json.loads(internal.read_text(encoding="utf-8"))
        digest = hashlib.sha256((directory / "positive/val.uxb").read_bytes()).hexdigest()
        if extra["compiler"] != data["compiler"] or extra["val_sha256"] != digest:
            raise ValueError("Compiler or VAL fixture mismatch")
        data["checks"].extend(extra["checks"])
    wstring = directory / "wstring/results.json"
    if wstring.exists():
        report = json.loads(wstring.read_text(encoding="utf-8"))
        positive = report["positive"]
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        for key in ("compiler", "compilerSha256", "nativeRuntime"):
            if positive.get(key) != main.get(key):
                raise ValueError(f"WSTRING {key} mismatch")
        fixtures = ROOT / "tests/r2_wstring_each"
        def verify_source(filename, digest):
            if hashlib.sha256((fixtures / filename).read_bytes()).hexdigest() != digest:
                raise ValueError(f"WSTRING source mismatch for {filename}")

        verify_source("negative_invalid.uxb", report["negativeSha256"])
        for case in positive["cases"]:
            path = Path(case["source"])
            verify_source(path.name, case["sourceSha256"])
            data["checks"].append({"name": path.stem + "/" + case["engine"], "passed": case["passed"]})
        for item in report["diagnostics"]:
            if item["engine"] in ENGINES:
                data["checks"].append({"name": "invalid_wstring/" + item["engine"], "passed": item["passed"]})
    filetypes = directory / "filetypes/results.json"
    if filetypes.exists():
        report = json.loads(filetypes.read_text(encoding="utf-8"))
        parity = json.loads((filetypes.parent / "six_engines/results.json").read_text(encoding="utf-8"))
        main = json.loads((directory / "six_engines/results.json").read_text(encoding="utf-8"))
        for key in ("compiler", "compilerSha256", "nativeRuntime"):
            if parity[key] != main[key]:
                raise ValueError(f"Header suite {key} mismatch")
        if not report["compilerUnchanged"] or report["compilerSha256"] != main["compilerSha256"]:
            raise ValueError("File role compiler mismatch")
        for case in parity["cases"]:
            stem = Path(case["source"]).stem
            if stem.startswith(("plain_", "raw_")):
                data["checks"].append({"name": stem + "/" + case["engine"], "passed": case["passed"]})
        for item in report["checks"]:
            stem, _, engine = item["name"].rpartition("_")
            if engine in ENGINES and stem.startswith(("reject_entry_", "reject_include_")):
                data["checks"].append({"name": stem + "/" + engine, "passed": item["passed"]})
    return data["checks"]


def write_coverage(directory):
    items = read_checks(directory)
    checks = {item["name"]: item["passed"] for item in items}
    if len(checks) != len(items):
        raise ValueError("Duplicate test result")
    with MATRIX.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    if len(rows) != 490:
        raise ValueError("R2 matrix changed, review probe mapping")
    probes = {name: stem for stem, names in PROBES.items() for name in names.split()}
    operators = {op: stem for stem, tokens in OPERATORS.items() for op in tokens}
    probes.update(operators)
    flow = {name: "flow_" + case for case, (_, _, names) in FLOW.items() for name in names.split()}
    probes.update(dict.fromkeys(flow, "flow"))
    probes.update(dict.fromkeys(TYPES, "types"))
    probes.update({name: keys[0] for name, keys in SYNTAX.items()})
    retired = {name: "retired_" + name for name in RETIRED}
    retired.update({fn: "removed_" + fn for fn in (*PARSE_RETIRED, *COLLECTION_RETIRED, *OTHER_RETIRED)})
    retired["SQRT"] = "negative_sqrt"
    if probes.keys() - {row["Öğe"] for row in rows}:
        raise ValueError("Unknown R2 item")
    with (directory / "r2.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["R2", "Öğe", "Tür", "Test", *ENGINES])
        for index, row in enumerate(rows, 1):
            name = row["Öğe"]
            stem = retired.get(name, probes.get(name))
            statuses = []
            for engine in ENGINES:
                status = "UNMAPPED"
                if name in retired:
                    rejected = checks.get(f"{stem}/{engine}")
                    status = "INCOMPLETE" if rejected is None else ("REMOVED_PASS" if rejected else "FAIL")
                elif stem:
                    keys = [stem, operator_id(name)] if name in operators else [
                        stem, "missing_" + name, "extra_" + name]
                    if name in SYNTAX:
                        keys = SYNTAX[name]
                    if name in TYPES:
                        keys = [stem, "invalid_" + name]
                    if name == "LEN":
                        keys.extend(("lengths", "len_bad_selector", "len_bad_ascii"))
                        keys.extend(("grapheme", "grapheme_missing", "grapheme_extra", "grapheme_type"))
                    if name == "LOG":
                        keys.extend(("edges", "text_LOG"))
                    if name == "SQR":
                        keys.extend(("edges", "text_SQR"))
                    if name in flow:
                        keys = [stem, flow[name]]
                    results = [checks.get(f"{key}/{engine}") for key in keys]
                    status = "FAIL" if False in results else "SAMPLE_PASS" if all(results) else "INCOMPLETE"
                statuses.append(status)
            writer.writerow([index, name, row["Tür"], stem or "", *statuses])


if __name__ == "__main__":
    write_coverage(Path(sys.argv[1]))
