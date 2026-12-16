"""Compare the original extended floating-point fixtures under AST and MIR."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
compiler = Path(sys.argv[1]).resolve()
cases = {
    "f64_subnormal_widen.uxb": ["4.94065645841246544176568792868221372e-324",
                               "4.94065645841246544177e-324", "0", "0"],
    "f128_nan_compare.uxb": ["0", "-1", "0", "0"],
    "f80_nan_compare.uxb": ["0", "-1", "0", "0"],
    # Direct casts of 0.1, 0.1L, 0.1f, 0.3 and 0.3L to GCC __float128.
    "f128_widen_fraction.uxb": [
        "0.100000000000000005551115123125782702",
        "0.100000000000000000001355252715606881",
        "5.54975987041017582157564902445301414e-18",
        "5.54975987041017582157564902445301414e-18", "-1",
        "0.100000001490116119384765625",
        "0.299999999999999988897769753748434596",
        "0.300000000000000000010842021724855044", "-1", "0", "0",
        "-0.100000000000000005551115123125782702",
    ],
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
