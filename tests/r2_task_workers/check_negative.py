"""Check SPAWN rejection before any target-specific code runs."""
import json
from pathlib import Path
import sys

tests = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(tests / "r2_numeric_surface"))
from run_tests import COMMANDS, six

compiler, out = map(lambda arg: Path(arg).resolve(), sys.argv[1:])
prefix = """THREAD Sum(x AS I64, y AS I64) AS I64
RETURN x + y
END THREAD
DIM t AS TASK OF I64 = SPAWN Sum"""
text_task = """THREAD CopyText(content AS STRING) AS STRING
RETURN content
END THREAD
DIM t AS TASK OF STRING = SPAWN CopyText"""
mixed = """THREAD CheckSlots(x AS F64, labelText AS STRING) AS F64
RETURN x
END THREAD
DIM t AS TASK OF F64 = SPAWN CHECKSLOTS"""
cases = {
    "mixed_first": (mixed + '("bad","ok")', "UXB_TASK_ARGUMENT: SPAWN checkslots #1:"),
    "mixed_second": (mixed + "(2.25,7)", "UXB_TASK_ARGUMENT: SPAWN checkslots #2:"),
    "text_arity": (text_task + "()", "UXB_TASK_ARITY: SPAWN"),
    "text_variable": ("DIM numberArg AS I32 = 42\n" + text_task + "(numberArg)", "UXB_TASK_ARGUMENT: SPAWN"),
    "text_type": (text_task + "(42)", "UXB_TASK_ARGUMENT: SPAWN"),
    "missing": (prefix + "(1)", "UXB_TASK_ARITY: SPAWN"),
    "extra": (prefix + "(1,2,3)", "UXB_TASK_ARITY: SPAWN"),
    "text": (prefix + '("bad",1)', "UXB_TASK_ARGUMENT: SPAWN"),
    "variable": ('DIM s AS STRING = "bad"\n' + prefix + "(1,s)", "UXB_TASK_ARGUMENT: SPAWN"),
    "parallel": ("PARALEL P(x AS I32)\nRETURN x\nEND PARALEL\nDIM t AS TASK = SPAWN P()",
                 "UXB_TASK_ARITY: SPAWN"),
    "isolation": ((tests / "task_model/neg_iso_arg_list.uxb").read_text(encoding="utf-8"),
                  "gorev sinirindan gecemiyor"),
}
failed = []
for name, (source, diagnostic) in cases.items():
    folder = out / name
    folder.mkdir(parents=True)
    src = folder / "input.uxb"
    src.write_text(source + "\n", encoding="utf-8")
    for engine, flags in COMMANDS.items():
        dest = folder / engine
        dest.mkdir()
        stage = six.run([compiler, *flags, src, "--out-root", dest], dest, 30)
        (dest / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
        if (stage["timedOut"] or stage["exitCode"] <= 0
                or diagnostic not in stage["stderr"] + stage["stdout"]):
            failed.append((name, engine))
total = len(cases) * len(COMMANDS)
print(f"SPAWN diagnostics {total - len(failed)}/{total}")
if failed:
    raise SystemExit(str(failed))
