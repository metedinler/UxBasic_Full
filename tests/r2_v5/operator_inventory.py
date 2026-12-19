"""Count spelling candidates in tracked UXBasic sources, excluding strings and comments."""
from collections import Counter
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
WORDS = "NOT AND OR XOR CIMP NIMP NCIMP IDA IDB NOTA NOTB XNOR EQV ONE IFF".split()
token = re.compile(r'"(?:""|[^"])*"|\'.*|\b(?:' + "|".join(WORDS) + r')\b|\*\*|=\+|=-', re.I)
hits = Counter()
files = Counter()
total = 0
for name in subprocess.check_output(["git", "ls-files", "-z", "--", "tests", "examples", "libsx"],
                                    cwd=ROOT).decode().split("\0"):
    path = ROOT / name
    if path.suffix.lower() not in (".uxb", ".bas", ".uxbh") or set(path.parts) & {"build", "out", "generated", "son"}:
        continue
    total += 1
    seen = set()
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        if re.match(r"^\s*REM\b", line, re.I):
            continue
        for raw in token.findall(line):
            if raw[0] not in ("'", '"'):
                hits[raw.upper()] += 1
                seen.add(raw.upper())
    files.update(seen)
print(f"{total} files")
for name in [*WORDS, "**", "=+", "=-"]:
    print(name, hits[name], files[name], sep="\t")
