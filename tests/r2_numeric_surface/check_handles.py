"""S-154/S-386. Typed empty handles only. No host acquisition or calls."""
import csv
import json
from pathlib import Path
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

SUITE = Path(__file__).resolve().parents[1] / "r2_handle_types"
TYPES = ("FUNCTION_PTR", "DLL_HANDLE", "JS_OBJECT", "WASM_EXTERNREF")
PROGRAMS = {"handle_" + name.lower(): name for name in TYPES}
DIAGNOSTICS = {
    stem + "_number": "type: assignment cannot convert TYPE_I32 to TYPE_" + name
    for stem, name in PROGRAMS.items()
}
DIAGNOSTICS.update({
    "handle_cross_function_ptr": "type: assignment requires explicit cast TYPE_FUNCTION_PTR to TYPE_DLL_HANDLE",
    "handle_cross_wasm_externref": "type: assignment requires explicit cast TYPE_WASM_EXTERNREF to TYPE_JS_OBJECT",
    "handle_comparison": "UXB_HANDLE_COMPARISON:",
    "handle_abi": "use PTR or STRPTR for managed/reference fields",
})
for stem in [*(s + "_add" for s in PROGRAMS), "handle_array", "handle_field",
             "handle_unary", "handle_update", "handle_order", "handle_param"]:
    DIAGNOSTICS[stem] = "UXB_HANDLE_OPERATOR:"


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def inspect(root, name, engine):
    items = load(root / "frontend/parser/ast.json")["root"]["children"]
    routine = next(x for x in items if x["kind"] == "SUB_STMT")
    declarations = [x for x in routine["children"] if x["kind"] == "PARAM_DECL"]
    declarations += [x for d in items if d["kind"] == "DIM_STMT" for x in d["children"]]
    refs = [x["value"] for d in declarations for x in d["children"] if x["kind"] == "TYPE_REF"]
    if refs != [name] * 3:
        raise ValueError(f"Lost handle declaration in {root}: {refs}")
    if engine != "AST":
        functions = load(root / "mir/semantic_mir.json")["functions"]
        inspect_fn = next(f for f in functions if f["name"] == "INSPECTVALUE")
        if inspect_fn["param_types"] != [name]:
            raise ValueError(f"Handle parameter changed type in {root}")


def report(out):
    main = load(out / "six_engines/results.json")
    observed = main["compilerExecutable"]
    if six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("Handle compiler executable mismatch")
    results = list(fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "handles"))
    if not all(item["passed"] for item in results):
        raise ValueError([item["name"] for item in results if not item["passed"]])
    for stem, name in PROGRAMS.items():
        for engine in COMMANDS:
            inspect(out / "six_engines" / stem / engine / "son/json", name, engine)
    with (out / "handles.tsv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["Örnek", "Beklenen", *COMMANDS, "Derleyici SHA-256"])
        for stem in (*PROGRAMS, *DIAGNOSTICS):
            expected = DIAGNOSTICS.get(stem)
            if expected is None:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text().strip().replace("\n", " / ")
            writer.writerow([stem, expected, *(["PASS"] * len(COMMANDS)), observed["sha256"]])
    print("PASS handle types in AST and MIR")


if __name__ == "__main__":
    compiler, out = (Path(x).resolve() for x in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "handles")
    report(out)
