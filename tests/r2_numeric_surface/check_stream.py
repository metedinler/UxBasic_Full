"""D30-24. Single-consumer finite I32 streams with a tail YIELD."""
from pathlib import Path
import sys

from check_base import load, walk
from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_stream"
# Number of static consumers. The second consumer is a runtime failure
# in three of these programs, whose error messages are compared verbatim.
PROGRAMS = {"s_range": 1, "s_lazy": 1, "s_once": 2, "s_empty": 3,
            "s_for": 1, "s_multi": 2, "s_local": 1, "s_error": 2}
DIAGNOSTICS = {
    "s_missing": "UXB_STREAM_INIT: expected one initialized DIM",
    "s_other": "UXB_STREAM_TYPE: expected STREAM OF I32",
    "s_init": "UXB_STREAM_INIT: expected a range generator call",
    "s_direct": "UXB_STREAM_CONTEXT: initialize a STREAM OF I32 first",
    "s_ytype": "UXB_STREAM_YIELD_TYPE: expected I32",
    "s_ret": "UXB_STREAM_YIELD: expected YIELD expression",
    "s_step": "UXB_STREAM_RANGE: expected 1 TO parameter",
    "s_ycount": "UXB_STREAM_YIELD: expected NEXT after YIELD",
    "s_bad_param": "UXB_STREAM_PARAM: expected one I32 value parameter",
    **{s: "UXB_STREAM_ARGUMENT: expected one I32 bound" for s in ("s_arg", "s_arity")},
    **{s: "UXB_STREAM_USE: expected one stream in DO EACH or FOR EACH"
       for s in ("s_print", "s_copy", "s_assign", "s_list")},
    **{s: "UXB_STREAM_USE: expected a single item without STATIC or ELSE"
       for s in ("s_static", "s_alias")},
}
EVIDENCE = {s: (*PROGRAMS, *DIAGNOSTICS) for s in ("STREAM", "STREAM OF T", "YIELD")}


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("STREAM compiler executable mismatch")
    for stem, consumers in PROGRAMS.items():
        for engine in COMMANDS:
            root = out / "six_engines" / stem / engine / "son/json"
            nodes = list(walk(load(root / "frontend/parser/ast.json")["root"]))
            for role in ("STREAM_RANGE_GENERATOR", "STREAM_YIELD", "STREAM_CURSOR"):
                if sum(n["role"] == role for n in nodes) != 1:
                    raise ValueError(f"Invalid {role} at {root}")
            if engine == "AST":
                continue
            funcs = load(root / "mir/semantic_mir.json")["functions"]
            calls = [i["operands"][0] for f in funcs for b in f["blocks"]
                     for i in b["instructions"] if i["opcode"] == "CALL"]
            if sum(c.upper().startswith("_UXB_LET_NEXT_") for c in calls) != consumers:
                raise ValueError(f"Unexpected calls at {root}: {calls}")
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "STREAM")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "STREAM")
    if not all(row["passed"] for row in checks(out, load(out / "six_engines/results.json"))):
        raise ValueError("Incomplete STREAM evidence")
    print("PASS STREAM AST and MIR")
