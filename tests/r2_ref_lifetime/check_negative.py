"""Check the shared semantic diagnostic before any access to expired storage."""
import hashlib
import json
import re
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
tests = here.parent
sys.path.insert(0, str(tests / "r2_numeric_surface"))
from run_tests import COMMANDS, six

compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
cases = [(here / "negative" / (name + ".uxb"), "items")
         for name in ("direct", "copy", "conditional", "byref", "returned", "method", "dynamic", "shadow")]
cases += [(tests / "r2_ptr_ref" / ("ref_" + name + "_escape.uxb"), "innerHolder.vals")
          for name in ("local", "copy", "branch", "rebind")]
failed = []
for source, owner in cases:
    content = source.read_bytes()
    lines = content.decode("utf-8-sig").splitlines()
    [escape_line] = [number for number, line in enumerate(lines, 1)
                     if line.strip().lower().startswith(("active =", "target =", "return ref("))]
    required = f"semantic: REF escapes local owner {owner} at line {escape_line}"
    for engine, flags in COMMANDS.items():
        dest = out / source.stem / engine
        dest.mkdir(parents=True)
        stage = six.run([compiler, *flags, source, "--out-root", dest], dest, 30)
        stage["sourceSha256"] = hashlib.sha256(content).hexdigest()
        stage["required"] = required
        (dest / "stage.json").write_text(json.dumps(stage, indent=2), encoding="utf-8")
        if (stage["timedOut"] or stage["exitCode"] <= 0 or
                not re.search(re.escape(required) + r"\b", stage["stderr"] + stage["stdout"], re.I)):
            failed.append((source.stem, engine))
total = len(cases) * len(COMMANDS)
print(f"REF lifetime diagnostics {total - len(failed)}/{total}")
if failed:
    raise SystemExit(str(failed))
