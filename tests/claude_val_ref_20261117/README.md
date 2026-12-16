# tests/claude_val_ref_20261117 — VAL() referans oracle'ı (Claude)

Üretim kaynağı değildir. AI_CALISMA_POLITIKASI: Claude kapsamı = tasarım/kapsam incelemesi + kendi testleri. Production `src/`, `native/` dosyalarına yazılmadı; öneri yamaları `ai_koordinasyon/gelen_yamalar/20261117_claude_tip_p0/` altında.

## Ortam kimliği

| Alan | Değer |
|---|---|
| Ortam | Claude bulut konteyneri, Linux x86-64, Ubuntu 24.04, glibc 2.39 |
| Derleyici | gcc/g++ 13.3.0 (`-O2 -std=c++17`) |
| Oracle kaynağı | `native/uxb_runtime/uxb_runtime_mir.cpp` SHA256 `7caaaccdf1b1f8377a51d07112c2e2f3dc88791c686d9067b1b14d42084fd3e5` (Mete makinesinden 17.11.2026 okundu, mtime 1793912934998) |
| `oracle_body.inc` | yukarıdaki dosyadan `struct UxbValResult` … `uxb_val_parse` sonu, değiştirilmeden kesildi |
| uXBasic `uxb.exe` | **koşulmadı** (bu ortamda Windows/Wine yok). Aşağıdaki sonuçlar motor kabulü değildir |

## Dosyalar

| Dosya | Görev |
|---|---|
| `uxb_val_ref.c` | `uxb_val_ref(s, mode, &isRadix, &bits)`; `mode 0` = S-737, `mode 1` = TIP-P0 (D1+D8) |
| `parity.cpp` | `mode 0` ↔ canlı native `uxb_val_parse` bit eşliği |
| `parity_new.cpp` | `mode 1` ↔ önerilen native yama (`patched_body.inc`) bit eşliği |
| `diff.c` | stdin'deki her girdi için S-737 / yeni sonuç tablosu |
| `val_diff.tsv` | `tests/val_taban_oneki/*.uxb` literal girdileri + ek uç durumlar için tablo |

## Sonuçlar (17.11.2026)

| Ölçüm | Sonuç |
|---|---|
| `parity` (S-737 eşliği) | 62/62 sabit + 320000/320000 rastgele, bit-bit eşit; 5000 basamak, 3000 sıfırlı kesir, 800+ basamakta yarım-nokta (sticky) dahil |
| `parity_new` (yama ↔ referans) | 62/62 + 320000/320000 eşit |
| `static_cast<int64_t>(NaN)` | x86-64'te `-9223372036854775808`; C++'ta tanımsız davranış (`__uxb_rt_val_i64` NaN gelirse) |

```
g++ -O2 -std=c++17 parity.cpp uxb_val_ref.c -o parity && ./parity          # beklenen exit 0
g++ -O2 -std=c++17 parity_new.cpp uxb_val_ref.c -o parity_new && ./parity_new
gcc -O2 uxb_val_ref.c diff.c -o diff -lm && ./diff < girdiler.txt
```

(Windows MinGW/MSVC ile de derlenebilir; `strtod` doğru yuvarlamalı olmalı: UCRT ve glibc öyledir.)

## Yeni kipte değişen hücreler (`val_taban_oneki`)

Rakam okunan hiçbir girdi değişmedi. Değişenler:

| Girdi | S-737 | Yeni | Karar |
|---|---|---|---|
| `""` `"ic"` `"."` `"-"` `"+"` | 0 | NaN | D1 |
| `"&H"` `"&HZZ"` `"&H 1F"` `"-&H1F"` | 0 | NaN | D1 |
| `"inf"` `"INF"` `"-inf"` `"+Infinity"` `"nan"` `"-NaN"` `"  inf"` `"infx"` `" -Inf 5"` | 0 | NaN | D1 + K9 |
| `"0x1F"` `"0X1f"` | 0 | 31 | D8 |
| `"0b101"` | 0 | 5 | D8 |
| `"0o17"` | 0 | 15 | D8 |

`"0x"`, `"0xZ"` → 0 (önekten sonra rakam yok, ondalık `0` okunur); `"-0x1F"` → -0 (radix işaretsiz; değişmedi).

`cases.json` beklenen metinleri PRINT biçimine bağlıdır; NaN'ın PRINT/STR yazımı karar bekliyor (koordinasyon belgesi K-A). O karar gelmeden `cases.json` değiştirilmemeli.
