import re, difflib
from pathlib import Path

root = Path(__file__).resolve().parents[2]
fbs_path = root / "src/codegen/js/runtime/js_runtime_embedded_generated.fbs"
src_path = root / "runtime/js/common/ux_runtime_core.js"

fbs_text = fbs_path.read_text(encoding="utf-8")
pat = re.compile(r'^\s*s &= "(.*)" & Chr\(10\)\s*$')
embedded_lines = []
for line in fbs_text.splitlines():
    m = pat.match(line)
    if m:
        embedded_lines.append(m.group(1).replace('""', '"'))

src_lines = src_path.read_text(encoding="utf-8").splitlines()

out_dir = Path(__file__).parent
(out_dir / "s042_embedded_extracted.js").write_text("\n".join(embedded_lines) + "\n", encoding="utf-8")

diff = list(difflib.unified_diff(src_lines, embedded_lines, fromfile="runtime/js/common/ux_runtime_core.js (source)", tofile="js_runtime_embedded_generated.fbs (embedded, extracted)", lineterm=""))
print(f"source_lines={len(src_lines)} embedded_lines={len(embedded_lines)}")
print(f"diff_hunks_lines={len(diff)}")
(out_dir / "s042_diff.txt").write_text("\n".join(diff), encoding="utf-8")
print("wrote s042_diff.txt and s042_embedded_extracted.js")
