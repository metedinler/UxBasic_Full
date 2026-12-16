"""Compare the original extended floating-point fixtures under AST and MIR."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
cases = {
    "f80_mixed_integer.uxb": ["1", "-1", "-1", "-1"],
    "f80_unit_above_f64.uxb": ["9007199254740993", "1", "-1", "-9007199254740993",
                               "18014398509481986", "4503599627370496.5"],
    "f80_storage.uxb": ["17", "9223372036854775809", "19", "1", "-1",
                        "9223372036854775810", "1.08420217248550443401e-19"],
    "f128_decimal_literal.uxb": ["1.00000000000000000000000000000000019",
                                 "1.92592994438723585305597794258492732e-34", "-1",
                                 "1.92592994438723585305597794258492732e-34", "0"],
    "f80_array_field_assignment_binary_print.bas": ["3.75", "11.75"],
    "f80_local_global_assignment_binary_print.bas": ["3.75", "8"],
    "f80_type_policy.bas": ["1.25", "1.25"],
    "f128_array_field_assignment_binary_print.bas": ["3.75", "11.75"],
    "f128_local_global_assignment_binary_print.bas": ["3", "7"],
    "f128_type_policy.bas": ["3.14159265358979300000000000000000003"],
    "f128_unit_above_f64.uxb": ["9007199254740993", "1", "-1", "-9007199254740993",
                                "18014398509481986", "4503599627370496.5"],
}
failed = 0
for name, expected in cases.items():
    for engine in ("AST", "MIR"):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [compiler, "run", root / name, "--interpreter-backend", engine,
                 "--out-root", tmp], cwd=tmp, capture_output=True, text=True, timeout=30)
            output = [s for s in result.stdout.splitlines() if not s.startswith("INFO:")]
            if result.returncode or output != expected:
                print("FAIL", engine, name, output, result.stderr)
                failed += 1
            else:
                print("PASS", engine, name)
sys.exit(int(failed != 0))
