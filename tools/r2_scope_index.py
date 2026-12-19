"""Generate links to recorded work, preserving multiple headings and historical records."""
from collections import defaultdict
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TRACKER = ROOT / "ai_koordinasyon/SORUN_TAKIP.md"
OUTPUT = ROOT / "docs/analiz/KAPSAM_DIZINI.md"
LINK = "../../ai_koordinasyon/SORUN_TAKIP.md"
SCOPE = re.compile(r"\bKAPSAM-(\d{3})\b")


def generate():
    links = defaultdict(list)
    headings = defaultdict(list)
    for line, text in enumerate(TRACKER.read_text(encoding="utf-8-sig").splitlines(), start=1):
        for number in dict.fromkeys(SCOPE.findall(text)):
            links[number].append((line, text))
            if text.startswith("#"):
                headings[number].append((line, text.lstrip("# ")))
    lines = ["# UXBasic kapsam dizini", "",
             f"[Sorun takip dosyasında]({LINK}) {len(links)} farklı kapsam numarası geçiyor. "
             "Aynı numaradaki birden fazla başlık dosya sırasındadır. "
             "Başlık yoksa ilk kaydın başlangıcı gösterilir. "
             "Satır bağlantıları geçmiş kayıtlara gider. Bir başlıktaki durum, "
             "son sürümün doğrulama sonucu olarak yorumlanmamalıdır.", "",
             "Dizini güncellemek için depo kökünde `python tools/r2_scope_index.py` çalıştırın.", "",
             "| Kapsam | Kayıt başlıkları ve işlemler | Geçtiği satırlar |",
             "| --- | --- | --- |"]
    for number, entries in sorted(links.items()):
        tag = "KAPSAM-" + number
        titles = [title for _, title in headings[number]]
        if not titles:
            initial = entries[0][1].split(tag, 1)[1].split(" [", 1)[0].strip()
            titles = [initial if len(initial) <= 160 else initial[:160].rsplit(" ", 1)[0] + "…"]
        label = "<br>".join(title.removeprefix(tag).lstrip(" —•") for title in titles)
        label = label.replace("|", r"\|")
        refs = " · ".join(f"[{line}]({LINK}#L{line})" for line, _ in entries)
        lines.append(f"| {tag} | {label} | {refs} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(generate(), encoding="utf8")
