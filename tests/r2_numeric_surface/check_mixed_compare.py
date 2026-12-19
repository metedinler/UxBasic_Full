"""D-026 lossless ordering without relaxing the arithmetic or string boundary."""
import csv
from pathlib import Path
import json
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_v5"
PROGRAMS = ("compare_limits", "compare_order", "compare_once", "compare_narrow")
DIAGNOSTICS = {
    "compare_string": "UXB_MIXED_STRING_NUMERIC",
    "mixed_reject": "UXB_NO_COMMON_INTEGER",
    "mixed_checked_reject": "UXB_NO_COMMON_INTEGER",
}


def check_layers(path, engine):
    expected = {"_UXB_CMP_SU_0": ["I64", "U64"], "_UXB_CMP_US_0": ["U64", "I64"]}
    ast = json.loads((path / "frontend/parser/ast.json").read_text(encoding="utf8"))
    found = {}
    for node in ast["root"]["children"]:
        if node["kind"] == "FUNCTION_STMT" and node["value"].upper().startswith("_UXB_CMP_"):
            found[node["value"].upper()] = [c["type"].removeprefix("TYPE_") for c in node["children"]
                                            if c["kind"] == "PARAM_DECL"]
    if found != expected:
        raise ValueError(f"{path}: wrong mixed comparison AST {found}")
    if engine != "AST":
        mir = json.loads((path / "mir/semantic_mir.json").read_text(encoding="utf8"))
        found = {f["name"]: f["param_types"] for f in mir["functions"]
                 if f["name"].startswith("_UXB_CMP_") and f["return_type"] == "I32"}
        if found != expected:
            raise ValueError(f"{path}: wrong mixed comparison MIR {found}")


def audit(out):
    data = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    exe = data["compilerExecutable"]
    if six.digest(exe["path"]) != exe["sha256"]:
        raise ValueError("Comparison compiler changed")
    checks = list(fixture_checks(out, data, SUITE, PROGRAMS, DIAGNOSTICS, "D-026"))
    if not all(c["passed"] for c in checks):
        raise ValueError("Missing comparison sample or diagnostic")
    for stem in PROGRAMS:
        for engine in COMMANDS:
            check_layers(out / "six_engines" / stem / engine / "son/json", engine)
    with (out / "comparison.tsv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Beklenen", *COMMANDS, "Derleyici SHA-256"])
        for stem in (*PROGRAMS, *DIAGNOSTICS):
            expected = DIAGNOSTICS.get(stem)
            if expected is None:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text().strip().replace("\n", " / ")
            writer.writerow([stem, expected, *(["PASS"] * len(COMMANDS)), exe["sha256"]])


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "D-026 comparison")
    audit(out)
