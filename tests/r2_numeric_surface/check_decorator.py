"""Validate compile-time class tags and executable outputs on six engines."""
from pathlib import Path
import sys

from check_base import load, walk
from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_decorator"


def tag(owner, name, *args):
    return {"owner": owner, "name": name, "access": "PUBLIC",
            "kinds": [kind for kind, _ in args], "values": [value for _, value in args]}


TAGS = {
    "deco_tags": [tag("SAMPLE", "AUDIT", ("STRING", "demo"), ("NUMBER", "12"),
                      ("BOOLEAN", "TRUE"), ("NUMBER", "-3")), tag("SAMPLE", "LOCALONLY")],
    "deco_owner": [tag("LEFTSIDE", "LABEL", ("STRING", "left")),
                   tag("RIGHTSIDE", "LABEL", ("STRING", "right"))],
    "deco_shadow": [tag("SAMPLE", "MARK")],
}
DIAGNOSTICS = {
    "deco_name": "DECORATOR: name expected",
    "deco_trailing": "DECORATOR: unexpected trailing tokens",
    "deco_paren": "DECORATOR: missing )",
    "deco_variable": "UXB_DECORATOR_LITERAL: expected literal argument for SAMPLE.AUDIT",
    "deco_dynamic": "UXB_DECORATOR_LITERAL: expected literal argument for SAMPLE.AUDIT",
}
EVIDENCE = {"DECORATOR": (*TAGS, *DIAGNOSTICS)}


def inspect(root, stem, engine):
    ast = load(root / "frontend/parser/ast.json")["root"]
    actual = []
    for owner in walk(ast):
        if owner["kind"] != "CLASS_STMT":
            continue
        for child in owner["children"]:
            if child["kind"] != "CLASS_DECORATOR_REF":
                continue
            if child["contract_status"] != "COMPILE_TIME_ONLY":
                raise ValueError(f"Unexpected runtime tag at {root}")
            actual.append({"owner": owner["value"].upper(), "name": child["value"].upper(),
                           "access": child["op"], "kinds": [a["kind"] for a in child["children"]],
                           "values": [a["value"] for a in child["children"]]})
    if actual != TAGS[stem]:
        raise ValueError(f"Unexpected AST tags at {root}: {actual}")
    if engine != "AST":
        mir = load(root / "mir/semantic_mir.json")
        if mir.get("class_decorators") != actual:
            raise ValueError(f"MIR lost class metadata at {root}")


def checks(out, main):
    observed = load(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("DECORATOR compiler executable mismatch")
    for stem in TAGS:
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", stem, engine)
    yield from fixture_checks(out, main, SUITE, TAGS, DIAGNOSTICS, "DECORATOR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, TAGS, DIAGNOSTICS, "DECORATOR")
    evidence = list(checks(out, load(out / "six_engines/results.json")))
    if not all(item["passed"] for item in evidence):
        raise ValueError("Incomplete DECORATOR evidence")
    print("PASS DECORATOR AST and MIR")
