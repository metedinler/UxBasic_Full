"""D30-20. OPTION OF I32, single evaluation and binding scope."""
from pathlib import Path
import sys

from check_base import load, walk
from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_while_let"
LOOPS = {"let_once": 1, "let_empty": 1, "let_break": 1, "let_edges": 2,
         "let_discard": 1, "let_nested": 2, "let_source_scope": 1, "opt_typed": 0, "opt_local": 0, "opt_forward": 1}
DIAGNOSTICS = {
    "opt_copy_wrong": "UXB_OPTION_PAYLOAD: incompatible OPTION payloads",
    "opt_param_wrong": "UXB_OPTION_PAYLOAD: incompatible OPTION payloads",
    "opt_return_wrong": "UXB_OPTION_PAYLOAD: incompatible OPTION payloads",
    "opt_arithmetic": "UXB_OPTION_USE: match Some or test for NONE first",
    "opt_show": "UXB_OPTION_USE: match Some or test for NONE first",
    "opt_compound": "UXB_OPTION_USE: match Some or test for NONE first",
    "opt_text": "UXB_SOME_PAYLOAD: expected I32",
    "opt_missing": "UXB_SOME_ARITY: expected one payload",
    "opt_extra": "UXB_SOME_ARITY: expected one payload",
    "opt_number": "UXB_SOME_CONTEXT: expected OPTION OF I32 destination",
    "opt_mismatch": "UXB_SOME_CONTEXT: expected OPTION OF I32 destination",
    "let_wrong": "UXB_WHILE_LET_SOURCE: Some requires OPTION OF I32",
    "let_payload": "UXB_WHILE_LET_SOURCE: Some requires OPTION OF I32",
    "let_duplicate": "UXB_WHILE_LET_BINDING: duplicate binding",
    "let_escape": "unknown symbol: v",
    "let_unbound": "UXB_WHILE_LET_BINDING: expected identifier",
}
EVIDENCE = {"WHILE LET": (*LOOPS, *DIAGNOSTICS)}


def inspect(root, stem, engine):
    nodes = list(walk(load(root / "frontend/parser/ast.json")["root"]))
    for kind, role in [("DO_STMT", "WHILE_LET_SOME"), ("INIT_EXPR", "WHILE_LET_SOURCE"),
                       ("DIM_DECL", "WHILE_LET_PAYLOAD")]:
        if sum(n["kind"] == kind and n["role"] == role for n in nodes) != LOOPS[stem]:
            raise ValueError(f"Invalid {role} at {root}")
    if engine == "AST":
        return
    functions = load(root / "mir/semantic_mir.json")["functions"]
    main = next(f for f in functions if f["name"] == "MAIN")
    calls = [i["operands"][0] for b in main["blocks"] for i in b["instructions"] if i["opcode"] == "CALL"]
    for name, expected in [("READAT", int(stem == "let_once")),
                           ("WRAPVALUE", 2 if stem == "let_edges" else 0),
                           ("SOME", int(stem == "opt_local"))]:
        if calls.count(name) != expected:
            raise ValueError(f"Unexpected {name} call count at {root}: {calls}")


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("WHILE LET compiler executable mismatch")
    for stem in LOOPS:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    yield from fixture_checks(out, main, SUITE, LOOPS, DIAGNOSTICS, "WHILE LET")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, LOOPS, DIAGNOSTICS, "WHILE LET")
    evidence = list(checks(out, load(out / "six_engines/results.json")))
    if not all(item["passed"] for item in evidence):
        raise ValueError("Incomplete WHILE LET evidence")
    print("PASS WHILE LET AST and MIR")
