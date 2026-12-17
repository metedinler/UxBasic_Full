"""Static K2 contract guard for the shared semantic iterator binding."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
contract = (root / "src" / "common" / "iterator_contract.fbs").read_text(encoding="utf-8")
lowering = (root / "src" / "semantic" / "iterator_lowering.fbs").read_text(encoding="utf-8")
mir_types = (root / "src" / "mir" / "mir_types.fbs").read_text(encoding="utf-8")
opcode = (root / "src" / "mir" / "mir_opcode_catalog.bi").read_text(encoding="utf-8")
registry = (root / "src" / "mir" / "mir_registry.fbs").read_text(encoding="utf-8")
interp = (root / "src" / "interpreter" / "mir" / "mir_interp_iterator.fbs").read_text(encoding="utf-8")
js_emit = (root / "src" / "codegen" / "js" / "js_stmt_emit.fbs").read_text(encoding="utf-8")
js_runtime = (root / "runtime" / "js" / "common" / "ux_runtime_core.js").read_text(encoding="utf-8")
wasm_emit = (root / "src" / "codegen" / "wasm" / "wasm_instr_emit.fbs").read_text(encoding="utf-8")
wasm_cov = (root / "src" / "codegen" / "wasm" / "wasm_mir_opcode_coverage_adim26.fbs").read_text(encoding="utf-8")
wasm_bridge = (root / "src" / "codegen" / "wasm" / "runtime" / "wasm_runtime_bridge.fbs").read_text(encoding="utf-8")
x64_emit = (root / "src" / "codegen" / "x64" / "mir_x64_opcode_surface_emitters.fbs").read_text(encoding="utf-8")
x64_runtime = (root / "native" / "uxb_runtime" / "uxb_runtime_mir.cpp").read_text(encoding="utf-8")

required_kinds = {"ARRAY", "STRING", "LIST", "DICT", "SET", "OBJECT"}
seen = set(re.findall(r"UXB_ITER_KIND_([A-Z]+)", contract))
if not required_kinds.issubset(seen):
    raise SystemExit(f"K2_FAIL: kinds missing: {sorted(required_kinds - seen)}")

if "Type UXBIteratorBinding" not in contract:
    raise SystemExit("K2_FAIL: UXBIteratorBinding missing")
for field in ("kind", "elementType", "policy", "supportsSnapshot", "supportsLive", "ownerRequired", "closeIdempotent"):
    if not re.search(rf"\b{re.escape(field)}\s+As\s+", contract):
        raise SystemExit(f"K2_FAIL: binding field missing: {field}")

if "If normalizedKind = UXB_ITER_KIND_OBJECT Then Return 0" not in contract:
    raise SystemExit("K2_FAIL: OBJECT provider is not fail-closed")
for kind in ("ARRAY", "STRING", "LIST", "DICT", "SET"):
    if f"UXBIteratorBindingConfigure(UXB_ITER_KIND_{kind}" not in lowering and kind not in ("STRING",):
        raise SystemExit(f"K2_FAIL: {kind} lowering is not bound")
if "UXBIteratorBindingConfigure(sourceType, \"STRING\"" not in lowering:
    raise SystemExit("K2_FAIL: STRING lowering is not bound")
for op in ("MIR_ITER_CREATE", "MIR_ITER_NEXT", "MIR_ITER_CLOSE"):
    if op not in lowering:
        raise SystemExit(f"K5_FAIL: STRING lowering missing {op}")
if "MIRLowerListEachLoopCanonical" not in lowering or 'Chr(34) & "LIST" & Chr(34)' not in lowering:
    raise SystemExit("K6_FAIL: LIST lowering is not bound to canonical iterator ABI")
if "MIRLowerDictEachLoopCanonical" not in lowering or 'Chr(34) & "DICT" & Chr(34)' not in lowering:
    raise SystemExit("K7_FAIL: DICT key lowering is not bound to canonical iterator ABI")
if "MIR_ITER_AUX" not in lowering:
    raise SystemExit("K10_FAIL: DICT auxiliary value lane is not lowered")
if "MIRLowerSetEachLoopCanonical" not in lowering or 'Chr(34) & "SET" & Chr(34)' not in lowering:
    raise SystemExit("K8_FAIL: SET member lowering is not bound to canonical iterator ABI")
if "MIRLowerArrayEachLoopCanonical" not in lowering or '"ARRAY:"' not in lowering:
    raise SystemExit("K12_FAIL: numeric ARRAY lowering is not bound to canonical iterator ABI")
if "UXB_MIR_TYPE_ITERATOR" not in mir_types:
    raise SystemExit("K5_FAIL: MIR iterator type is not registered")

for op in ("MIR_ITER_CREATE", "MIR_ITER_NEXT", "MIR_ITER_CLOSE", "MIR_ITER_AUX"):
    rows = re.findall(rf'^UXB_ROW\({op},\s*(\d+),\s*"{op}",\s*1,\s*UXB_OPID_{op},', opcode, re.M)
    if len(rows) != 1 or int(rows[0]) <= 0 or f"UXB_OPID_{op}" not in registry:
        raise SystemExit(f"K3_FAIL: opcode not registered: {op}")
if "Function UXBMIRInterpExecIterator" not in interp:
    raise SystemExit("K3_FAIL: MIR iterator interpreter handler missing")
if "NEXT writes hasValueTarget explicitly" not in interp:
    raise SystemExit("K3_FAIL: NEXT hasValue ABI not documented")
if 'If UXBAstExactKindId(kindText) = UXB_AST_KIND_STRING Then expectedKind = "STRING"' not in interp or "UXBMIRIteratorUtf8Width" not in interp:
    raise SystemExit("K3_FAIL: STRING provider lane missing")
if "UXBInterpHeapGetIndex(ctx.heap, sourceId" not in interp:
    raise SystemExit("K12_FAIL: MIR ARRAY iterator does not read heap elements through the shared array accessor")
for op in ("ITER_CREATE", "ITER_NEXT", "ITER_CLOSE", "ITER_AUX"):
    if f'Case UXB_OPID_{op}' not in js_emit:
        raise SystemExit(f"K3_FAIL: JS emitter missing {op}")
if "uxb.iterators =" not in js_runtime or "hasValue" not in js_runtime:
    raise SystemExit("K3_FAIL: JS iterator runtime missing")
if 'Case "ITER_CREATE": Return 140' not in wasm_emit or 'Case "ITER_NEXT": Return 141' not in wasm_emit or 'Case "ITER_AUX": Return 144' not in wasm_emit:
    raise SystemExit("K3_FAIL: WASM iterator host-call IDs missing")
if 'Case UXB_OPID_ITER_CREATE, UXB_OPID_ITER_NEXT, UXB_OPID_ITER_CLOSE' not in wasm_cov:
    raise SystemExit("K3_FAIL: WASM iterator coverage missing")
for marker in ("case 140:", "case 141:", "case 142:", "case 143:", "case 144:", "const iterators = new Map()"):
    if marker not in wasm_bridge:
        raise SystemExit(f"K3_FAIL: WASM runtime bridge missing {marker}")
for marker in ('Case UXB_OPID_ITER_CREATE', 'Case UXB_OPID_ITER_NEXT', 'Case UXB_OPID_ITER_CLOSE', 'Case UXB_OPID_ITER_AUX', 'ITER_HASVALUE'):
    if marker not in x64_emit:
        raise SystemExit(f"K4_FAIL: x64 emitter missing {marker}")
for marker in ("iterator_create_native", "iterator_next_native", "iterator_has_value_native", "iterator_close_native", "iterator_aux_native"):
    if marker not in x64_runtime:
        raise SystemExit(f"K4_FAIL: native runtime missing {marker}")

print("K2 iterator binding contract: PASS")
