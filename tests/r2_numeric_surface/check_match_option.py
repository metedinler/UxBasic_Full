"""D30-20. Closed OPTION OF I32 patterns and lazy guarded arms."""
from pathlib import Path
import sys

from check_base import load, walk
from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_match_option"
PROGRAMS = {"m_zero": 1, "m_none": 1, "m_once": 1, "m_lazy": 1, "m_default": 0,
            "m_edges": 2, "m_nested": 2, "m_user": 0, "m_param": 1}
DIAGNOSTICS = {
    **{stem: "UXB_MATCH_INCOMPLETE: cover Some and NONE"
       for stem in ("m_no_none", "m_no_some", "m_guard_only", "m_guard_none")},
    "m_arity": "UXB_MATCH_BINDING: expected one name",
    "m_bad_id": "UXB_MATCH_BINDING: expected identifier",
    "m_dup": "UXB_MATCH_BINDING: duplicate binding",
    "m_num": "UXB_MATCH_OPTION: expected Some or NONE",
    "m_guard_type": "MATCH WHEN requires BOOLEAN",
    "m_escape": "unknown symbol: v",
    "m_scalar": "UXB_MATCH_SOURCE: Some requires OPTION OF I32",
    "m_other": "UXB_MATCH_SOURCE: Some requires OPTION OF I32",
}
EVIDENCE = {"MATCH": (*PROGRAMS, *DIAGNOSTICS)}


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("MATCH compiler executable mismatch")
    for stem, expected in PROGRAMS.items():
        for engine in COMMANDS:
            root = out / "six_engines" / stem / engine / "son/json"
            nodes = list(walk(load(root / "frontend/parser/ast.json")["root"]))
            for role in ("MATCH_OPTION_SOURCE", "MATCH_OPTION_INPUT", "MATCH_OPTION_PAYLOAD"):
                if sum(n["role"] == role for n in nodes) != expected:
                    raise ValueError(f"Invalid {role} at {root}")
            if engine == "AST":
                continue
            funcs = load(root / "mir/semantic_mir.json")["functions"]
            calls = [i["operands"][0] for f in funcs for b in f["blocks"]
                     for i in b["instructions"] if i["opcode"] == "CALL"]
            if calls.count("READITEM") != int(stem == "m_once") or calls.count("SOME") != int(stem == "m_user"):
                raise ValueError(f"Unexpected calls at {root}: {calls}")
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "MATCH OPTION")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "MATCH OPTION")
    if not all(row["passed"] for row in checks(out, load(out / "six_engines/results.json"))):
        raise ValueError("Incomplete MATCH OPTION evidence")
    print("PASS MATCH OPTION AST and MIR")
