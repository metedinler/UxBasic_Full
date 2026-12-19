"""D30-16. Check TYPE formatting and the scalar arguments of the generated method."""
import json
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_derive"
PROGRAMS = {
    "fmt_point": ["I32", "F64", "STRING"],
    "fmt_copy": ["STRING", "I32"],
    "fmt_single": ["STRING"],
    "fmt_limits": ["BOOLEAN", "U64"],
}
DIAGNOSTICS = {
    "fmt_mismatch": "UXB_RECORD_INITIALIZER: expected a scalar POSITION target",
    "fmt_duplicate": "UXB_DERIVE_DUPLICATE: repeated TOSTRING",
    "fmt_arg": "UXB_DERIVE_OPERAND: TOSTRING expects no argument",
    "fmt_array": "UXB_DERIVE_FIELD: TOSTRING requires a supported scalar field at METER.VALUES",
    "fmt_pointer": "UXB_DERIVE_FIELD: TOSTRING requires a supported scalar field at METER.LOCATION",
}


def verify(folder):
    proof = json.loads((folder / "six_engines/results.json").read_text(encoding="utf8"))
    compiled = proof["compilerExecutable"]
    if six.digest(compiled["path"]) != compiled["sha256"]:
        raise ValueError("Compiler changed")
    for stem, fields in PROGRAMS.items():
        for engine in COMMANDS:
            root = folder / "six_engines" / stem / engine / "son/json"
            tree = json.loads((root / "frontend/parser/ast.json").read_text(encoding="utf8"))
            method, = [n for n in tree["root"]["children"] if n["role"] == "DERIVE_TOSTRING"]
            if not any(n["kind"] == "RETURN_STMT" for n in method["children"]):
                raise ValueError(f"Missing generated return in {root}")
            if engine != "AST":
                mir = json.loads((root / "mir/semantic_mir.json").read_text(encoding="utf8"))
                fn, = [f for f in mir["functions"] if f["name"] == method["value"].upper()]
                if fn["param_types"] != fields or fn["return_type"] != "STRING":
                    raise ValueError(f"Incorrect TOSTRING signature in {root}")
    results = list(fixture_checks(folder, proof, SUITE, PROGRAMS, DIAGNOSTICS, "TOSTRING"))
    if not all(item["passed"] for item in results):
        raise ValueError("Some TOSTRING cases failed")
    print("PASS DERIVE TOSTRING AST and MIR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "TOSTRING")
    verify(out)
