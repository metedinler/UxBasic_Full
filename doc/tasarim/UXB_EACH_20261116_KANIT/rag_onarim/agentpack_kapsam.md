# Kapsam ve güven raporu

Paket üretimi: 2026-11-17 00:12:57
Harita kaynağı: `20261117_000052` (2026-11-17 00:06)
Haritadan sonra değişen kaynak dosya: 0 / 607  (0 değilse `scripts\41_ajan_paketi_yenile.bat` çalıştır)

## Rutinler
- Toplam rutin kaydı: 7973  (tanım: 7459, prototip/declare: 514, eskimiş atlanan: 4)
- Tanımlarda amaç durumu:
  - yorum kaynaklı: 734 (%9.8)
  - dış model taslağı (gemini/chatgpt/claude/kimi, doğrulanmadı): 5936 (%79.6) — gemini 1785, gemini2 87, kimi 4064
  - yerel model taslağı (llm/ollama, doğrulanmadı): 9 (%0.1)
  - model "belirsiz" dedi / geçersiz: 1
  - önbellek retleri: 1 (nedenler ve kayıtlar: `purpose_cache_validation.json`; boş amaç başarı sayılmaz)
  - amaç henüz yok: 780 (%10.5)
- Prototiplerde tanımdan miras alınan amaç: 357 / 514
- Tip/enum/sınıf kaydı: 505
- Gemini dosya özeti: 253 dosya · soru-cevap: 1436 soru (253 dosya)

## Güven düzeyi
- İmza (parametre, dönüş tipi), dosya ve satır bilgisi kaynak koddan doğrudan okunur; güvenilirdir.
- `[yorum]`: rutinin hemen üstündeki yorum satırı. Yanlış rutine yapışmış olabilir.
- `[llm]` / `[ollama]` / `[gemini]` / `[chatgpt]` / `[claude]` / `[kimi]`: model(ler): gemini-2.5-flash, gemini-3.5-flash, kimi-k2.7-code, qwen2.5-coder:3b. `llm/ollama` yerel
  model taslağıdır; diğerleri dış servislerdir (mimari haritası + dosyanın imza listesiyle birlikte
  sorulur, daha isabetli). Hepsi DOĞRULANMAMIŞ taslaktır; karar vermeden önce kaynak koda bak.

## Bu pakette OLMAYANLAR
- Dil yüzeyi (lexer anahtar kelimeleri, preprocessor komutları, operatörler, veri tipleri): mevcut envanter
  gürültülü (ölçüm: preprocessor adlarının yalnız 7/73'ü FreeBASIC/uXBasic kaynağında geçiyor). Gerçek lexer
  tablolarından ayrıca çıkarılmalı; bu pakete güvenilir diye konmadı.
- C/C++/Python/PowerShell kaynakları: harita yalnız .fbs/.bas/.bi/.inc/.fb dosyalarını kapsar.
- Global değişkenler, sabitler ve yerel değişkenler: ayrı listelenmedi (harita envanterinde var).
- Çağrı grafiği / etki analizi: yok; adın kaynakta geçtiği yerler için `rg -w <ad> uxb/src` kullan.
