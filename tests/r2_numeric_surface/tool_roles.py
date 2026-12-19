"""Join actual Win64 tool executions to each route's own entry-point rejection."""
import hashlib
import json
from pathlib import Path

ROLES = {".ASM": "AST.asm", ".NASM": "AST.nasm", ".H": "value.h"}
ROUTES = {"AST": ["run", "-e", "ast"], "MIR": ["run", "-e", "mir"],
          "AST-x64": ["asm", "-x", "ast"], "MIR-x64": ["asm", "-x", "mir"],
          "JS": ["jsw"], "WASM": ["wat"]}


def tool_checks(root, main):
    report = json.loads((root / "tool_roles.json").read_text(encoding="utf8"))
    executable = main["compilerExecutable"]
    if (report["roles"] != list(ROLES) or report["compilerSha256"] != executable["sha256"]
            or hashlib.sha256(Path(executable["path"]).read_bytes()).hexdigest() != executable["sha256"]):
        raise ValueError("Tool role compiler or manifest mismatch")

    def stages(name, key, count):
        raw = (root / name).read_bytes()
        rows = json.loads(raw)
        if (hashlib.sha256(raw).hexdigest() != report[key] or len(rows) != count
                or any(item["timedOut"] for item in rows)):
            raise ValueError(f"Invalid tool evidence in {name}")
        return rows

    tests = stages("stages.json", "stagesSha256", 37)
    imports = stages("imports/stages.json", "importsSha256", 38)
    if any(stage["exitCode"] != 0 for stage in tests[:19] + imports[:36]):
        raise ValueError("Tool chain failure")
    for row, message in zip(imports[-2:], ("IMPORT file not found", "invalid extension for language")):
        if row["exitCode"] <= 0 or message not in row["stdout"] + row["stderr"]:
            raise ValueError("Missing IMPORT diagnostic")

    def outputs(rows):
        return {Path(row["args"][-1]).resolve() for row in rows if row["stdout"].splitlines() == ["42"]}

    expected = {root / "header.exe"} | {root / f"{mode}.{ext}.exe" for mode in ("AST", "MIR")
                                       for ext in ("asm", "nasm")}
    probes = {root / "imports" / ("test " + ext) / mode / "probe.exe"
              for ext in ("asm", "nasm", "s") for mode in ("relative", "absolute", "bare")}
    if outputs(tests[:19]) != expected or outputs(imports[:36]) != probes:
        raise ValueError("Missing or incorrect Win64 executable output")
    rejections = iter(tests[19:])
    for extension, filename in ROLES.items():
        for engine, flags in ROUTES.items():
            stage = next(rejections)
            command = [executable["path"], *flags, filename]
            if stage["args"][-len(command):] != command:
                raise ValueError("Tool route mismatch")
            passed = (stage["exitCode"] > 0 and
                      "Unsupported source file extension" in stage["stdout"] + stage["stderr"])
            yield {"name": "tool_" + extension[1:] + "/" + engine, "passed": passed}
