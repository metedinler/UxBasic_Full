"""Verify fixed-width shifts and public builtin contracts emitted by each backend."""
import csv
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute

SUITE = Path(__file__).resolve().parents[1] / "r2_v5"
SIGNATURES = {
    "LEN": ("TYPE_I32", "[SELECTOR,]STRING", "ALL"),
    "ROUND": ("SAME_AS_ARG1", "NUMERIC[,MODE]", "ALL"),
    "SQR": ("TYPE_F64", "NUMONLY:1", "ALL"),
}


def verify(path):
    found = {}
    with path.open(encoding="utf-8-sig", newline="") as report:
        for row in csv.DictReader(report):
            name = row["name"]
            if name in ("VAL", "SQRT"):
                raise ValueError(f"{path} exposed {name}")
            if name in SIGNATURES:
                if name in found:
                    raise ValueError(f"{path} duplicate {name}")
                found[name] = tuple(row[key] for key in ("return_type", "arg_policy", "target_policy"))
    if found != SIGNATURES:
        raise ValueError(f"{path} unexpected signatures {found}")


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, SUITE, ("width", "round_cases", "round_types", "grapheme_cases"),
            {"bad_shift": "integer operands required",
             "round_text": "ROUND takes a number, not text",
             "round_mode_bad": "ROUND: unknown mode OUTSIDE"}, "R2 shifts and selectors")
    for engine in COMMANDS:
        path = out / "six_engines" / "width" / engine
        report, = path.rglob("type_infer_report.csv")
        verify(report)
        print("PASS registry", engine)
    execute(compiler, out / "legacy_round", SUITE.parent / "kv_kapanis",
            ("s_d035_round_all_engines",),
            {"s_d035_round_negative": "ROUND takes a number"}, "D-035 legacy")
