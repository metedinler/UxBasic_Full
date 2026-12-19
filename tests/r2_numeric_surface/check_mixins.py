"""State, base class, member collision and multiple consumers of MIXIN."""
from pathlib import Path
import csv
import json
import sys

from fixture_checks import execute, fixture_checks
from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "r2_mixins"
PROGRAMS = ("mix_state", "mix_uses", "mix_legacy", "mix_prefer", "mix_rename", "mix_exclude")
DIAGNOSTICS = {
    "mix_double": "UXB_RESOLUTION_CONFLICT: CODEVALUE",
    "mix_no_member": "UXB_RESOLUTION_TARGET_UNKNOWN: BLUE.NOTHINGHERE",
    "mix_unrelated": "UXB_RESOLUTION_TARGET_UNKNOWN: OTHERCLASS.CODEVALUE",
    "mix_dual_rule": "UXB_RESOLUTION_CONFLICT: CODEVALUE",
    "mix_private": "UXB_RESOLUTION_TARGET_UNKNOWN: VAULT.LOCKED",
    "mix_solo": "UXB_RESOLUTION_CONFLICT: PREFER requires a conflict for UNIQUEVALUE",
    "mix_conflict": "MIXIN member conflict BLUE.CODEVALUE",
    "mix_unknown": "USES requires a MIXIN template MISSINGTRAIT",
    "mix_extends": "use MIXIN or USES instead of EXTENDS for MARKER",
    "mix_new": "NEW target class is ABSTRACT COUNTERPART",
}


EVIDENCE = {
    "EXCLUDE": ("mix_exclude", "mix_unrelated", "mix_dual_rule"),
    "MIXIN": ("mix_state", "mix_legacy", "mix_new", "mix_conflict", "mix_extends"),
    "PREFER": ("mix_prefer", "mix_double", "mix_solo"),
    "RENAME": ("mix_rename", "mix_no_member", "mix_private", "mix_dual_rule"),
    "USES": ("mix_uses", "mix_unknown", "mix_private"),
}


def checks(out, main):
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "MIXIN")


def report(out, dest):
    main = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    exe = main["compilerExecutable"]
    if six.digest(exe["path"]) != exe["sha256"]:
        raise ValueError("Compiler executable changed")
    measured = {c["name"]: c["passed"] for c in checks(out, main)}
    with dest.open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Öğe", "Örnekler", *COMMANDS, "Derleyici SHA-256"])
        for label, stems in EVIDENCE.items():
            statuses = []
            for engine in COMMANDS:
                if not all(measured[f"{stem}/{engine}"] for stem in stems):
                    raise ValueError(f"Missing or failed {label}/{engine}")
                statuses.append("SAMPLE_PASS")
            writer.writerow([label, ", ".join(stems), *statuses, exe["sha256"]])


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "MIXIN")
    report(out, out / "mixins.tsv")
