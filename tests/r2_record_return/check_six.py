"""Run the S-227 examples with strict output and rejection checks."""
from pathlib import Path
import sys

SUITE = Path(__file__).resolve().parent
sys.path.insert(0, str(SUITE.parent / "r2_numeric_surface"))
from fixture_checks import COMMANDS, execute, six

PROGRAMS = (
    "dim_initializer", "chain_return", "argument_nested", "array_element_assign",
    "conditional_field", "finally_return", "finally_throw_catch", "throw_catch",
    "nested_array_field", "nested_string", "repeat_nested", "nested_type_array_field",
    "nested_type_2d_field", "negative_nested_array_field", "nested_offset",
)
DIAGNOSTICS = {
    "negative_member": "UXB_MIXED_STRING_NUMERIC",
    "negative_product": "araligi gecersiz veya fazla buyuk",
    "negative_conditional": "atama hedefi ayni turden kayit olmali",
    "negative_byref_temporary": "BYREF gecici record-return",
}

if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "S-227")
    runtime = six.run([sys.executable, six.__file__, "--compiler", compiler,
                       "--suite", SUITE, "--out", out / "bounds",
                       "--runtime-errors", SUITE / "runtime_errors.json",
                       "--engines", *COMMANDS, "--only", "blank_bounds"], SUITE, 180)
    if runtime["timedOut"] or runtime["exitCode"]:
        raise RuntimeError(runtime)
    print("PASS uninitialized inline field bounds on all six engines")
