"""D30-26. Program-lifetime synchronous numeric subscriptions."""
from pathlib import Path
import sys

from check_base import load, walk
from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_observable"
# Statically declared sinks, statically routed events (including closed
# sources), and calls to the user function that produces the payload.
PROGRAMS = {
    "obs_sensor": (1, 3, 0),
    "obs_once": (2, 6, 2),
    "obs_independent": (2, 4, 0),
    "obs_lifetime": (1, 2, 0),
    "obs_loop": (1, 1, 0),
    "obs_user": (0, 0, 0),
}
DIAGNOSTICS = {
    "obs_bad_type": "UXB_OBSERVABLE_TYPE: expected F64 or I32",
    "obs_bad_missing": "UXB_SUBSCRIBE_SOURCE: expected a declared observable",
    "obs_bad_wrong_owner": "UXB_SUBSCRIBE_SOURCE: expected a declared observable",
    "obs_bad_arrow": "UXB_SUBSCRIBE_LAMBDA: expected ==> BEGIN",
    "obs_bad_capture": "UXB_SUBSCRIBE_CAPTURE: expected only the bound item",
    "obs_bad_duplicate": "UXB_OBSERVER_NAME: expected a fresh identifier",
    "obs_bad_dup_var": "UXB_OBSERVER_NAME: duplicate declaration",
    "obs_bad_no_value": "UXB_EMIT_ARITY: expected one value",
    "obs_bad_extra": "UXB_EMIT_ARITY: expected one value",
    "obs_bad_sub_args": "UXB_SUBSCRIPTION_CALL: expected Dispose()",
    "obs_bad_method": "UXB_OBSERVER_CALL: expected Emit, Complete or Dispose",
    "obs_bad_close": "UXB_OBSERVER_CALL: expected no arguments",
    "obs_bad_sink": "UXB_SUBSCRIBE_BODY: expected PRINT item",
    "obs_bad_text": "UXB_EMIT_TYPE: expected I32",
    "obs_bad_float": "UXB_EMIT_TYPE: expected I32",
    "obs_bad_nested": "UXB_OBSERVER_SCOPE: expected program scope",
}
EVIDENCE = {s: (*PROGRAMS, *DIAGNOSTICS) for s in ("OBSERVABLE", "OBSERVABLE OF T")}


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("OBSERVABLE compiler executable mismatch")
    for stem, (n, deliveries, measures) in PROGRAMS.items():
        for engine in COMMANDS:
            root = out / "six_engines" / stem / engine / "son/json"
            nodes = list(walk(load(root / "frontend/parser/ast.json")["root"]))
            if sum(i["role"] == "OBSERVABLE_EVENT" for i in nodes) != n:
                raise ValueError(f"Unexpected EVENT count at {root}")
            if engine == "AST":
                continue
            funcs = load(root / "mir/semantic_mir.json")["functions"]
            calls = [i["operands"][0] for f in funcs for b in f["blocks"]
                     for i in b["instructions"] if i["opcode"] == "CALL"]
            if (sum(c.upper().startswith("__SLOTLANE_EVENT_") for c in calls) != deliveries
                    or calls.count("MEASURE") != measures):
                raise ValueError(f"Unexpected calls at {root}: {calls}")
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "OBSERVABLE")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "OBSERVABLE")
    if not all(row["passed"] for row in checks(out, load(out / "six_engines/results.json"))):
        raise ValueError("Incomplete OBSERVABLE evidence")
    print("PASS OBSERVABLE AST and MIR")
