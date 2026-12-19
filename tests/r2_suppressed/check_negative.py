"""Reject writes to exception snapshots and invalid item references."""
import json
from pathlib import Path
import sys

tests = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(tests / "r2_numeric_surface"))
from run_tests import COMMANDS, six

compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
base = (Path(__file__).parent / "chain.uxb").read_text(encoding="utf-8")
cases = {
    "code_write": ("PRINT item.Code", "item.Code = 3", "ERROR.Suppressed read-only"),
    "message_write": ("PRINT item.Message", 'item.Message = "x"', "ERROR.Suppressed read-only"),
    "bad_field": ("PRINT item.Code", "PRINT item.Invalid", "ERROR.Suppressed read-only"),
    "bare_item": ("PRINT item.Code", "PRINT item", "ERROR.Suppressed item requires"),
    "count_write": ("PRINT e.SuppressedOmittedCount", "e.SuppressedOmittedCount = 1", "ERROR alanlari salt"),
}
failed = []
for stem, (before, after, required) in cases.items():
    folder = out / stem
    folder.mkdir(parents=True)
    source = folder / "input.uxb"
    assert base.count(before) == 1
    source.write_text(base.replace(before, after), encoding="utf-8")
    for engine, flags in COMMANDS.items():
        dest = folder / engine
        dest.mkdir()
        stage = six.run([compiler, *flags, source, "--out-root", dest], dest, 30)
        (dest / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
        if stage["timedOut"] or stage["exitCode"] <= 0 or required not in stage["stderr"] + stage["stdout"]:
            failed.append((stem, engine))
total = len(cases) * len(COMMANDS)
print(f"Suppressed diagnostics {total - len(failed)}/{total}")
if failed:
    raise SystemExit(str(failed))
