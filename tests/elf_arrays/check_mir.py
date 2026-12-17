"""Verify the emitted IR independently of the execution backends."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def instructions(compiler, case):
    source = Path(__file__).resolve().with_name(case + ".uxb")
    with tempfile.TemporaryDirectory() as output:
        subprocess.run([compiler, "mir", source, "--out-root", output], check=True)
        artifact, = Path(output).glob("*/json/mir/canonical_mir.json")
        return json.loads(artifact.read_text(encoding="utf-8-sig"))["instructions"]


def main(compiler):
    stores = [i["type"] for i in instructions(compiler, "integers")
              if i["opcode"] == "MIR_ARRAY_STORE" and i["operands"][0].upper() == "V"]
    if stores != ["TYPE_I8", "TYPE_I64"]:
        raise SystemExit(f"Wrong element types for independent V parameters: {stores}")
    calls = [i["opcode"] for i in instructions(compiler, "scope")
             if i["opcode"] in ("MIR_CALL", "MIR_ARRAY_LOAD")
             and i["operands"][0].upper() == "BUF"]
    if calls != ["MIR_CALL"]:
        raise SystemExit(f"Expected one call to BUF outside Fill: {calls}")
    wide = [i["type"] for i in instructions(compiler, "unsigned64")
            if i["opcode"] == "MIR_LOAD_CONST"
            and i["operands"][0] in ("9223372036854775808", "18446744073709551615")]
    if wide != ["TYPE_U64", "TYPE_U64"]:
        raise SystemExit(f"Wrong unsigned constant types: {wide}")
    with tempfile.TemporaryDirectory() as output:
        source = Path(output) / "overflow.uxb"
        source.write_text("DIM wide AS U64 = 18446744073709551616\n", encoding="ascii")
        run = subprocess.run([compiler, "mir", source, "--out-root", output],
                             capture_output=True, text=True)
        if not run.returncode or "integer literal out of range for TYPE_U64" not in run.stdout + run.stderr:
            raise SystemExit("Expected U64 overflow rejection")
    print("PASS MIR array scope, element types and unsigned constants")


if __name__ == "__main__":
    main(sys.argv[1])
