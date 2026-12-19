"""Verify forward DECLAREs, definition arity and parameter types in six engines."""
from pathlib import Path
import json
import sys

from fixture_checks import execute, fixture_checks
from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parents[1] / "declare_siki"
PROGRAMS = ("declare_fonksiyon_ileri", "declare_ileri_cagri",
            "declare_karsilikli_ozyineleme", "declare_yerel_ad", "declare_ad_alani")
DIAGNOSTICS = {
    "neg_declare_arite_uyusmazligi": "UXB_DECLARE_MISSING_DEFINITION",
    "neg_declare_imza_uyusmazligi": "declaration signature mismatch TOPLA",
}


def checks(out, main):
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "DECLARE")


def check_web_boundary(compiler, out):
    """A real qualifier must still reach the native-only gate."""
    qualifiers = {"library": 'LIB "example.dll"', "alias": 'ALIAS "foreign_symbol"',
                  "both": 'CDECL LIB "example.dll" ALIAS "foreign_symbol"'}
    for name, qualifier in qualifiers.items():
        source = out / (name + ".uxb")
        source.write_text(f"DECLARE FUNCTION ExternalValue {qualifier}() AS I32\nPRINT 1\n",
                          encoding="utf-8")
        for engine in ("JS", "WASM"):
            folder = out / name / engine
            folder.mkdir(parents=True)
            stage = six.run([compiler, *COMMANDS[engine], source, "--out-root", folder], folder, 30)
            stage["sourceSha256"] = six.digest(source)
            (folder / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
            output = stage["stdout"] + stage["stderr"]
            if (stage["exitCode"] <= 0 or stage["timedOut"]
                    or f"NATIVE_ONLY_UNSUPPORTED_ON_{engine}" not in output
                    or '"surface":"DECLARE_EXTERNAL"' not in output):
                raise ValueError(stage)
    print("PASS DECLARE_EXTERNAL 6 checks")


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "DECLARE")
    check_web_boundary(compiler, out)
