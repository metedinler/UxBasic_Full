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
    print("PASS MIR array scope and element types")


if __name__ == "__main__":
    main(sys.argv[1])
