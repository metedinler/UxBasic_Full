"""Six-engine regressions for old collection fixtures and revised R2 arithmetic."""
from pathlib import Path
import sys

from fixture_checks import execute

HERE = Path(__file__).resolve().parent
COLLECTIONS = HERE.parent / "r2_collection_literals"
NUMERIC = HERE.parent / "r2_v5"
CALLS = ("list_literal_basic", "dict_literal_basic", "set_literal_basic",
         "collection_element_copy", "dict_element_copy", "nested_dict_list_read",
         "typed_collection_param_read", "typed_dict_param_read",
         "typed_collection_param_mutation", "collection_assignment_copy")
REJECT = {
    "neg_collection_clone_unsupported": "UXB_UNDEFINED_ROUTINE: 'CLONE'",
    "neg_dict_literal_duplicate_key": "UXB_LITERAL_DUPLICATE_KEY",
    "neg_dict_literal_missing_colon": "assignment cannot convert SET to DICT",
    "neg_list_literal_missing_bracket": "missing ] in LIST literal",
    "neg_set_literal_missing_brace": "missing } in collection literal",
}


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    numeric = ("mixed", "logic_not", "power_sign", "power_dynamic", "power_once")
    diagnostics = dict.fromkeys(("mixed_reject", "mixed_checked_reject"), "UXB_NO_COMMON_INTEGER")
    diagnostics.update(dict.fromkeys(("power_type_bad", "power_base_bad"), "UXB_MIXED_STRING_NUMERIC"))
    execute(compiler, out / "numeric", NUMERIC, numeric, diagnostics, "R2 numeric")
    execute(compiler, out / "collections", COLLECTIONS, CALLS, REJECT, "R2 collections")
