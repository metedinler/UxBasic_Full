"""D30-26 routine effect declarations and transitive effect checks."""
from pathlib import Path
import csv
import json
import sys

from fixture_checks import execute, fixture_checks
from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "r2_effects"
LAYERS = {
    "fx_square": ("KARE", "PURE", "PURE"),
    "fx_local": ("LOCALSUM", "PURE", "PURE"),
    "fx_rec": ("COUNTDOWN", "PURE", "PURE"),
    "fx_transitive": ("ANNOUNCE", "IO", "IO"),
    "fx_cycle": ("VISITA", "IO", "IO"),
    "fx_state": ("ADDONE", "READ,WRITE", "READ,WRITE"),
    "fx_byref": ("FILLVALUE", "WRITE", "WRITE"),
    "fx_thread": ("LAUNCHJOB", "SPAWN", "SPAWN"),
    "fx_bounds": ("CHECKBOUNDS", "READ,WRITE,IO,FFI,ALLOC,SPAWN,THROW,NONDETERMINISTIC", "IO"),
}
METHODS = {
    "fx_narrow": [("ANIMAL_SPEAK", "IO", "PURE"), ("DOG_SPEAK", "PURE", "PURE")],
    "fx_inherit": [("ANIMAL_SPEAK", "PURE", "PURE"), ("DOG_SPEAK", "PURE", "PURE")],
    "fx_field": [("ACCOUNT_DEPOSIT", "READ,WRITE", "READ,WRITE")],
}
PROGRAMS = (*LAYERS, *METHODS)
DIAGNOSTICS = {
    "fx_transitive_bad": "UXB_EFFECTS_VIOLATION: ANNOUNCE declares PURE but requires IO",
    "fx_cycle_bad": "UXB_EFFECTS_VIOLATION: VISITA declares PURE but requires IO",
    "fx_state_bad": "UXB_EFFECTS_VIOLATION: ADDONE declares READ but requires WRITE",
    "fx_byref_bad": "UXB_EFFECTS_VIOLATION: FILLVALUE declares PURE but requires WRITE",
    "fx_read": "UXB_EFFECTS_VIOLATION: CURRENTVALUE declares PURE but requires READ",
    "fx_io": "UXB_EFFECTS_VIOLATION: WRONG declares PURE but requires IO",
    "fx_rng": "UXB_EFFECTS_VIOLATION: WRONG declares PURE but requires NONDETERMINISTIC",
    "fx_throw": "UXB_EFFECTS_VIOLATION: WRONG declares PURE but requires THROW",
    "fx_alloc": "UXB_EFFECTS_VIOLATION: ALLOCATEITEMS declares PURE but requires ALLOC",
    "fx_spawn": "UXB_EFFECTS_VIOLATION: LAUNCHJOB declares PURE but requires SPAWN [line 4]",
    "fx_widen": "UXB_EFFECTS_OVERRIDE: DOG.SPEAK exceeds PURE",
    "fx_inherit_bad": "UXB_EFFECTS_VIOLATION: SPEAK declares PURE but requires IO",
    "fx_field_bad": "UXB_EFFECTS_VIOLATION: DEPOSIT declares PURE but requires READ,WRITE",
    "fx_unknown": "UXB_EFFECTS_VIOLATION: WRAPPER declares PURE but requires UNKNOWN",
    "fx_dual": "UXB_EFFECTS_VIOLATION: PARENTCALL declares PURE but requires IO,NONDETERMINISTIC",
    "fx_dup": "UXB_EFFECTS_DUPLICATE: repeated IO",
    "fx_empty": "UXB_EFFECTS_NAME:",
    "fx_comma": "UXB_EFFECTS_NAME:",
    "fx_bad_name": "UXB_EFFECTS_NAME:",
    "fx_sep": "UXB_EFFECTS_SEPARATOR:",
    "fx_mix": "UXB_EFFECTS_PURE_MIX:",
    "fx_mixed": "UXB_EFFECTS_PURE_MIX:",
}
EVIDENCE = {"EFFECTS": (*PROGRAMS, *DIAGNOSTICS)}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def layer_checks(out, stem, engine):
    root = out / "six_engines" / stem / engine / "son/json"
    ast = read(root / "frontend/parser/ast.json")["root"]["children"]
    expected = METHODS[stem] if stem in METHODS else [LAYERS[stem]]
    observed = []
    for node in ast:
        if node["kind"] == "CLASS_STMT":
            prefix = node["value"].upper() + "_"
            observed.extend(entries(node["children"], "value", prefix))
        else:
            observed.extend(entries([node], "value"))
    if observed != expected:
        raise ValueError(f"{stem}/{engine} AST effects differ: {observed}")
    if engine != "AST":
        mir = read(root / "mir/semantic_mir.json")["functions"]
        observed = list(entries(mir, "name"))
        if observed != expected:
            raise ValueError(f"{stem}/{engine} MIR effects differ: {observed}")


def entries(nodes, key, prefix=""):
    for n in nodes:
        if "effects" in n or "inferred_effects" in n:
            yield prefix + n[key].upper(), n["effects"], n["inferred_effects"]


def checks(out, main):
    observed = read(out / "six_engines/results.json")["compilerExecutable"]
    if observed != main["compilerExecutable"] or six.digest(observed["path"]) != observed["sha256"]:
        raise ValueError("EFFECTS compiler executable mismatch")
    for stem in PROGRAMS:
        for engine in COMMANDS:
            layer_checks(out, stem, engine)
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "EFFECTS")


def report(out, dest):
    main = json.loads((out / "six_engines/results.json").read_text(encoding="utf8"))
    exe = main["compilerExecutable"]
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
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "EFFECTS")
    report(out, out / "effects.tsv")
