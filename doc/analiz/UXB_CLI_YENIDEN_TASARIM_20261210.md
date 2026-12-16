# uXBasic CLI — Yeniden Tasarım Belgesi

Tarih: 2026-12-10 · Durum: **TASARIM (uygulanmadı)**

**Dayanaklar:**
- Kaynak kod: `src/cli/*.fbs`, `src/main_program_entry*.fbs`, `src/main_output_contract_bridge.fbs`, `src/build/main_cli_runtime_helpers.fbs`.
- Yardım metni: `src/cli/cli_help.fbs`.
- Tasarım belgeleri:
  - `doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` §4
  - `03_CLI_TAM_ENVANTER.md`
  - `02_KARAR_KIMLIK_ESLEMESI.tsv` (I-002, I-032…I-037, J-002, J-024)
  - `TEMEL_20261130/01_KARAR_SOZLESMESI_D30.md` (D30-21)
- `docs/` CLI belgeleri: `UXB_CLI_TUM_ANAHTARLAR_KULLANIM_TABLOSU_20260729_TR.md`, `adim41_cli_contract/*`, `uxb_pck_book/.../cli_option_cheat_sheet.md`.
- Bugünkü kod incelemesi: `docs/analiz/UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md`.

**Görevlerin nereden alındığı:** Her komutun görevi, adından tahmin edilerek yazılmadı. Sıra şöyle:
1. Kodun gerçekte yaptığı iş;
2. Yardım metni;
3. R1/R2 tasarım tabloları;
4. `docs` belgeleri.

Bu kaynaklardan hiçbiri bir görevi tanımlamıyorsa, satırda **[ad çıkarımı]** yazar. Bu satırlar Mete'nin onayını bekler.

---

## 0. Bağlayıcı ilkeler

| No | İlke | Dayanak |
|---|---|---|
| İ1 | Tek otorite: seçenekler tek bir kayıt tablosunda tutulur. Yardım metni, ayrıştırıcı, fiil yönlendirmesi, IDE ve belge bu tablodan üretilir. | R2 I-032, D30-21 |
| İ2 | **Etkisiz seçenek olmaz.** Her seçenek ya gerçek bir iş yapar ya da açık bir hata verir. Sessizce yok sayılan seçenek yasaktır. | R2 I-032, I-037 ("belgesiz no-op seçenek olmaz") |
| İ3 | Kaldırılan ad hata verir ve doğru adı söyler. "Kabul edip hiçbir şey yapmamak" yoktur. | R2 I-002 ("no-op alias yok"), ADIM44 |
| İ4 | **Eylemler birleşebilir.** `run --build` hem çalıştırır hem EXE üretir. Mete bu davranışı onayladı (2026-12-10). | Mete kararı; mevcut kod `main_program_entry_part2.fbs` |
| İ5 | Fiil "ne yapılacağını" söyler. Seçenek "nasıl, hangi motorla, nereye" yapılacağını söyler. Bir fiil, kendi işinin dışında bir iş yapmaz. | Yardım metni felsefesi: "`emit` üretimi açar, `out` yol söyler, `report` kanıt üretir, `trace` çalışma anını izler" (`cli_help.fbs:211–212`) |
| İ6 | Altı motor açıkça seçilir: AST, MIR, AST-x64, MIR-x64, JS, WAT/WASM. x86 emeklidir. | R1-06 §1, S-666 |
| İ7 | Eski adlar bir geçiş dönemi boyunca **uyarıyla** çalışır, sonra hata verir. Codex betikleri bu dönemde güncellenir. | D30-21 ("eski programın anlamı sessiz değişmez") |
| İ8 | Kapasite: 512 argüman, `@dosya` derinliği en çok 8. | R2 J-024 |

---

## 1. Komut biçimi

```
uxb <fiil> [kaynak] [seçenekler...]
uxb @komutlar.uxcli
```

- **Fiil** her zaman ilk kelimedir. Fiil yazılmazsa varsayılan `run` olur. Bugün fiilsiz komut yalnızca ayrıştırma yapıyor; bu değişiklik bir karar gerektirir (bkz. §9-K1).
- **Kaynak**, `-` ile başlamayan ilk kelimedir. İstenirse `-s` / `--source` ile açıkça verilir.
- **Seçenek biçimleri:**
  - uzun biçim: `--ad değer`, `--ad=değer`
  - kısa biçim: `-x değer`, `-x=değer`
- Kısa bayraklar birleştirilmez: `-qd` geçersizdir, `-q -d` yazılır. Böylece bir değer yanlışlıkla bayrak sanılmaz.
- Büyük/küçük harf: seçenek adları küçük harfe çevrilir. Değerler olduğu gibi kalır. Motor adları büyük-küçük harf duyarsızdır (`mir` = `MIR`).
- Bilinmeyen tek tireli seçenek → hata, çıkış kodu 20. Bugün bu seçenekler sessizce kabul ediliyor.

---

## 2. Fiiller — sınıflandırılmış yeni tablo

### 2.1 Grup A — Çalıştırma

| Fiil | Görev | Görevin dayanağı | Yeni davranış | Bugünkü durum | Kodda yapılacak |
|---|---|---|---|---|---|
| `run` | Programı yorumlayıcıda çalıştırır. | Yardım: "Programı çalıştır (interpreter)"; R1-06: "Runtime çalıştırma, açık backend" | `-e ast\|mir\|both` ile motor seçilir; varsayılan AST. `-T x64` verilirse önce EXE üretilir, sonra çalıştırılır (§3.3). | AST'de doğru çalışıyor; `--target` etkisiz | `--target` okunacak (§3.3) |
| `int` | `run` ile aynı | Yardım: "AST interpreter ile çalıştırma"; route matrisi | **Takma ad**: `run` | Aynı | Kayıtta `aliasOf=run` |

### 2.2 Grup B — Üretim (derleme)

| Fiil | Görev | Dayanak | Yeni davranış | Bugünkü durum | Kodda yapılacak |
|---|---|---|---|---|---|
| `bld` | Native Windows x64 EXE üretir. | Yardım: "Tam x64 build pipeline"; R1-06: "Gerçek obj/exe" | Varsayılan motor MIR-x64; `-x ast` eski AST-x64. `-o yol.exe` çıktı yolunu verir. `--run` eklenirse EXE üretildikten sonra çalıştırılır (yeni; İ4). | Doğru, ama `-o` etkisiz | `-o` → `--build-x64-out` |
| `asm` (yeni ad) / `x64` (eski ad) | Yalnız x64 NASM metni üretir. | Yardım: "x64 NASM üretimi"; R1-06 | `-o yol.asm` | Doğru; adı yanıltıcı (EXE üretiyor sanılıyor) | `x64` → `asm` takma adı; yardım metnindeki "+ build" ifadesi silinir |
| `js` (yeni ad) / `jsw` (eski ad) | JavaScript üretir. | Yardım: "JavaScript / Web backend" | `-o yol.js`; `--run` → `node` ile çalıştırır (yeni) | Doğru | `-o` → `--js-out` |
| `wasm` (yeni ad) / `wat` (eski ad) | WebAssembly üretir. | Yardım: "WAT üretimi"; R1-06: "WAT/WASM tek hedef ailesi" | `wasm`: WAT + `.wasm` birlikte. `wat`: yalnız metin (eski davranış korunur). `-o yol.wasm`. `--run` → node + host ile çalıştırır. | `wat` yalnız metin; `.wasm` için ayrıca `--emit-wasm` gerekiyor | `wasm` fiili `--emit-wasm` ekler |
| `web` (yeni) | Tarayıcı paketi üretir: JS + HTML + manifest. | Kodda `--emit-browser` / `--target-browser` var (`main_program_entry.fbs:353`); yardım: "Tarayıcı uyumlu HTML/JS" | `-o klasör` | Fiil yok; yalnız seçenek var | Yeni fiil → `--emit-browser` |

### 2.3 Grup C — İnceleme (derleyicinin iç aşamaları)

Bu fiiller "derleyicinin iç organlarını görmek" içindir (`cli_help.fbs:34–36`). Her biri kendi aşamasında **durur**. `--dump` ile sonucu ekrana basar.

| Fiil | Görev | Dayanak | Yeni davranış | Bugünkü durum |
|---|---|---|---|---|
| `pp` (yeni) | Önişlemci çıktısını gösterir. | Kodda `--preprocessed-out` var; R2 I-035 | Önişlenmiş kaynak ekrana ya da `-o` dosyasına yazılır, sonra durur. | Fiil yok |
| `lex` | Sözcük (token) üretimi | Yardım, route matrisi | Token'lar ekrana ya da `-o` JSON'a yazılır, sonra durur. | Token dökümü günlüğe gidiyor; `--json-out` çalışıyor |
| `par` | Yalnız sözdizimi denetimi | Yardım: "Sadece syntax kontrol" | Ayrıştırma hatasında çıkış kodu ≠ 0; başarıda "OK". `-o` → ayrıştırıcı AST JSON'u. | Yalnız ayrıştırıyor; `--parse-only` ve `--parser-json-out` etkisiz |
| `ast` | AST + sözleşme denetimi | Yardım, R1-06 | `--dump` → okunur AST ekrana. `-o` → AST JSON. | Doğru; `--dump-ast` etkisiz |
| `sem` | Anlam ve tip denetimi | Yardım, R1-06 | Yalnız denetim; `-o` → anlam raporu | Doğru |
| `hir` | HIR envanteri | Yardım, R1-06 | `-o` → envanter JSON | Doğru |
| `mir` | MIR üretimi ve doğrulama | Yardım, R1-06: "MIR üretimi yürütme ile aynı değil" | `--dump` → okunur MIR ekrana. `-o` → MIR JSON. Programı **çalıştırmaz**. | Doğru; `--dump-mir` etkisiz |

### 2.4 Grup D — Denetim ve kalite

| Fiil | Görev | Dayanak | Yeni davranış | Bugünkü durum |
|---|---|---|---|---|
| `chk` | **Verilen programı** baştan sona denetler; çalıştırmaz. | Yardım: "Toplu doğrulama"; R1-06: "Tüm doğrulama"; D30-21: "`uxb chk kaynak` profiline `--alloc-report`/`--effect-report`" | Önişlem + ayrıştırma + anlam + MIR doğrulama + seçilen hedeflerin kapsam kapıları (`-T js,wasm,x64`). Tek bir JSON sonuç raporu. | Kaynağı denetlemiyor; `tools\run_validate_all_gate.ps1` betiğini çalıştırıyor |
| `gate` (yeni) | Proje sağlık kapısı: tüm test paketleri | Bugünkü `chk` davranışı (`main_program_entry.fbs:584–604`) | Bugünkü `--validate-all` buraya taşınır. Betik yolu, `uxb.exe`'nin bulunduğu klasöre göre çözülür. | `chk` içinde |
| `fmt` | Biçim denetimi | Yardım: "Format kontrolü" | **Kodda biçimleyici yok.** Uygulanana kadar `UXB_NOT_IMPLEMENTED` hatası, çıkış kodu 30. | Sessizce yalnız ayrıştırıyor |

### 2.5 Grup E — Araç, rapor ve bilgi

| Fiil | Görev | Dayanak | Yeni davranış | Bugünkü durum |
|---|---|---|---|---|
| `map` | Kaynak → hedef eşleme haritası | Yardım: "Source map üretimi"; kodda `UXBSourceMapWriteJson` ve `mir_source_mapping_adim16.fbs` var | Haritayı `-o` dosyasına yazar (yazıcı kodda mevcut, yalnız bağlı değil). | Etkisiz |
| `doc` | Dokümantasyon üretimi | Yardım: "Dokümantasyon üretimi" | Kodda üretici yok → `UXB_NOT_IMPLEMENTED`. **[ad çıkarımı]** Hedef: SUB/FUNCTION/CLASS imzalarından API listesi. | Etkisiz |
| `rel` | Yayın kapısı | Yardım: "Release gate kontrolü" | Kodda karşılığı yok → `UXB_NOT_IMPLEMENTED`. Tanımlanana kadar `gate --release` önerilir. | Etkisiz |
| `mtx` | Yüzey/motor matrislerini üretir. | Kod (`main_program_entry.fbs:556–582`) | Aynen kalır. `-o klasör` desteklenir. | Doğru |
| `info` (yeni) | Sözleşme ve yetenek sorgusu | D30-21: `uxb info --contract`, `uxb info --capabilities --json` | `--contract`, `--capabilities`, `--routes` (route matrisi), `--options` (kayıt tablosu JSON) | Yok |
| `ffi` (yeni) | Dış dil bağlama artefaktları | Kodda `--interop` var (`main_program_entry_part2.fbs:345–380`); yardım: "Harici dil bağlama modunu açar" | `--interop` işini fiil olarak sunar. | Yalnız seçenek |
| `hlp` / `help` / `yardim` / `?` | Yardım | Kod | `uxb hlp <fiil>` → o fiilin yardımı. `uxb hlp --all` → tüm kayıt. | Tek, uzun metin |
| `ver` / `version` / `surum` | Sürüm | Kod | Derleyici kimliği + sözleşme kimliği | Doğru |

### 2.6 Emekli fiiller

| Fiil | Davranış |
|---|---|
| `x86` | `CLI_TARGET_RETIRED` (değişmez) |

---

## 3. Seçenekler — gruplar, kısa adlar ve gerçek etkileri

Her satırda üç bilgi var: **uzun ad**, **kısa ad** (varsa) ve **bağlandığı mevcut iç seçenek ya da kod yeri**. Kısa adlar tek harflidir ve tek tire ile yazılır. Bugünkü üç harfli adlar (`tgt`, `jsn`, `bx6` …) hiç çalışmadı; kaldırılır.

### 3.1 G1 — Genel

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--help` | `-h` | Yardım | mevcut |
| `--version` | `-v` | Sürüm (`-v` bugün de sürüm demek; değiştirilmez) | mevcut |
| `--quiet` | `-q` | Yalnız hatalar | `quietMode` |
| `--debug` | `-d` | Derleyici iç ayıklama çıktısı | `debugMode` |
| `--trace` | `-t` | Aşama izleme | `traceMode` |
| `--message-lang tr\|en` | `-L` | Mesaj dili | mevcut; `--language` takma ad |

### 3.2 G2 — Girdi

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--source <dosya>` | `-s` | Kaynağı açıkça verir. | mevcut (`-s` bugün de çalışıyor) |
| `--include-path <yol;yol>` | `-I` | INCLUDE arama yolları | `PreprocessSetIncludePaths` |
| `--define AD=DEĞER` | `-D` | Önişlemci değeri tanımlar (yeni). | `PreprocessSetMetaValue` mevcut (bkz. öneri belgesi) |
| `--source-kind auto\|bas\|uxb\|uxbh\|uxh` | — | Dosya rolü | mevcut (R2 I-036) |
| `--extract-src` | — | Test düzeneğinin içinden kaynağı çıkarır. | mevcut |
| `@dosya.uxcli` | — | Toplu argüman dosyası | mevcut |

### 3.3 G3 — Motor ve hedef (**en önemli grup**)

| Uzun | Kısa | Değerler | Görev | Bağlantı |
|---|---|---|---|---|
| `--engine` | `-e` | `ast`, `mir`, `both` | Yorumlayıcı motoru (`run`) | Yeni kanonik ad. `--interpreter-backend` takma ad olarak kalır (Codex'te 108 kullanım). `both` = iki motoru çalıştır ve karşılaştır (kodda var: `main_program_entry_part2.fbs:256, 304`). |
| `--x64-mode` | `-x` | `ast`, `mir`, `both` | Native üretim motoru | mevcut. **Varsayılan her yolda MIR olur.** Bugün `bld` fiilinde MIR, elle yazılan `--build-x64`'te AST; bu tutarsızlık giderilir (§9-K2). |
| `--target` | `-T` | `x64`, `asm`, `js`, `wat`, `wasm`, `browser` (virgülle birden çok) | Hangi ürünün üretileceği | **Artık gerçek etkisi var.** `x64`→`--build-x64`, `asm`→`--emit-x64-nasm`, `js`→`--emit-js`, `wat`→`--emit-wat`, `wasm`→`--emit-wasm`, `browser`→`--emit-browser`. `x86` ve türevleri `CLI_TARGET_RETIRED` verir (mevcut). Geçersiz değer exit 20 verir. |
| `--codegen-source` | — | `ast`, `mir` | Kod üretimi girdisi (uzman seçeneği) | mevcut |

**Birleşme kuralı (İ4):**
- `run -T x64` → AST'de çalıştırır **ve** EXE üretir.
- `run -e mir -T js` → MIR'de çalıştırır **ve** JS üretir.
- `bld --run` → EXE üretir ve çalıştırır.

Hepsi bugünkü bağımsız `If` blok yapısıyla uyumludur.

**`--target` için uyarı:** Codex'in `run --target ast/mir/x64/js/wasm` yazan 6 testi bu değişiklikten sonra gerçekten JS/WASM üretmeye başlar. Bu testler AST çıktısını beklediği için önce düzeltilmeleri gerekir (§8).

### 3.4 G4 — Çıktı ve yerleşim

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--out <yol>` | `-o` | **Fiilin ana ürününün** yolu | Yeni: fiile göre yönlendirilir: `bld`→`--build-x64-out`, `asm`→`--emit-x64-nasm-out`, `js`→`--js-out`, `wat`→`--wat-out`, `wasm`→`--wasm-out` (WAT aynı adla `.wat`), `web`→klasör, `pp`→`--preprocessed-out`, `lex`→`--tokens-json-out`, `par`→`--parser-ast-json-out`, `ast`→`--ast-json-out`, `sem`→`--semantic-json-out`, `hir`→`--hir-json-out`, `mir`→`--mir-full-json-out`, `chk`→sonuç raporu, `map`→harita, `mtx`→klasör. `run` için `-o` = program çıktısı dosyası (`--program-output-out`). |
| `--out-root <klasör>` | `-R` | Tüm ara çıktıların kökü | mevcut; `--artifact-root` ve `--out-dir` takma ad |
| `--run-id <kimlik>` | — | Çıktı alt klasörü | mevcut. **Varsayılan değişir:** tarih + saat + milisaniye + süreç numarası. Bugün yalnız saniye kullanılıyor; aynı saniyede başlayan iki derleme aynı klasöre yazıyor. |
| `--emit-x64-nasm-out`, `--build-x64-out`, `--js-out`, `--wat-out`, `--wasm-out`, `--html-out`, `--manifest-out`, `--js-runtime-out` | — | Ürün başına açık yol (uzman) | mevcut; `-o` bunların kısayoludur |

### 3.5 G5 — Aşama ve döküm

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--stop-after lex\|pp\|par\|ast\|sem\|mir` | — | Belirtilen aşamadan sonra durur. | **Okuma kodu eklenecek.** R1-06: "Sonraki fazı çalıştırmaz; geçersiz hedef ret". İnceleme fiilleri bunu kendiliğinden kullanır. |
| `--dump tokens\|pp\|ast\|mir` | — | Aşama çıktısını okunur biçimde ekrana basar. | Yeni tek seçenek. `--dump-ast` ve `--dump-mir` takma ad olur; `--debug-token-dump` = `--dump tokens`. |

### 3.6 G6 — Tanı (hata ve uyarı)

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--diag-format text\|json` | — | Hata biçimi | mevcut |
| `--error-limit N` | — | En çok hata sayısı (1…1 000 000) | mevcut |
| `--error-log-out` | `-elo` (kalır) | Hata günlüğü | mevcut |
| `--error-language-file` | `-elf` (kalır) | Hata dil dosyası | mevcut |
| `--error-to-terminal` | `-ett` (kalır) | Hataları terminale de yaz | mevcut |
| `--strict` | — | Katı mod | **Kodda anlamı yok.** Yardımdaki tanım "katı mod kurallarını devreye alır"; hangi kurallar olduğu yazılmamış. Karar gelene kadar `UXB_NOT_IMPLEMENTED` (§9-K3). |
| `--time-passes` | — | Aşama süreleri | `UxbTraceBuildTimingJson` (`runtime/hook_trace.fbs:234`) mevcut. Süre tablosu stderr'e basılır; ayrıntı için `--layer-timing-json-out`. |

`-elo`, `-elf`, `-ett` üç harfli olmalarına rağmen kalır, çünkü bugün çalışan tek kısa seçeneklerdir. Kayıtta `--error-*` uzun adlarının takma adı olarak işaretlenir.

### 3.7 G7 — Çalışma zamanı

| Uzun | Kısa | Görev | Bağlantı |
|---|---|---|---|
| `--max-steps N` | — | Yorumlayıcı adım bütçesi (0 = sınırsız) | mevcut (R2 J-002) |
| `--task-workers N` | `-j` | Native SPAWN işçi sayısı (1…1024) | mevcut |
| `--virtual RAM[,DISK]` | — | Sanal bellek bölgesi | mevcut |
| `--console-mode direct\|capture\|virtual` | — | Konsol modu | mevcut |
| `--stdout-out`, `--stderr-out`, `--program-output-out`, `--program-output-json-out`, `--final-screen-json-out` | — | Program çıktısını yakalama | mevcut |
| `--run` | — | Üretilen EXE/JS/WASM'ı hemen çalıştırır (`bld`, `js`, `wasm` fiillerinde). | Yeni; `x64 build tamamlandi:` yolunu kullanır |

### 3.8 G8 — Raporlar (kanıt dosyaları)

Bugün 70'ten fazla `*-json-out` seçeneği var. Hepsi kalır. Ayrıca iki toplu kısayol eklenir:

| Uzun | Görev |
|---|---|
| `--report-dir <klasör>` | Seçilen fiilin bütün raporlarını bu klasöre standart adlarla yazar. |
| `--report <grup>[,<grup>]` | Yalnız seçilen grubun raporlarını yazar. |

Rapor grupları (her grup kayıtta işaretlenir):

| Grup | Seçenekler (bugünkü adlarıyla) |
|---|---|
| `lexer` | `--tokens-json-out` (`--token-json-out` takma ad), `--lexer-diagnostics-json-out`, `--preprocessed-out`, `--preprocess-result-json-out`, `--original-source-out` |
| `parser` | `--parser-ast-json-out` (`--parser-json-out` takma ad olur; bugün etkisiz), `--parser-diagnostics-json-out`, `--parser-surface-contract-json-out`, `--ast-json-out`, `--ast-contract-*` |
| `semantic` | `--semantic-json-out`, `--semantic-diagnostics-json-out`, `--symbol-table-json-out`, `--type-table-json-out`, `--layout-report-json-out`, `--semantic-types/layouts/enums-json-out`, `--type-cast-report-json-out`, `--type-infer-report-csv-out`, `--hir-json-out`, `--hir-inventory-json-out`, `--ir-json-out`, `--inventory-json-out` |
| `mir` | `--mir-full-json-out`, `--mir-json-out`/`--mir-module-json-out`, `--mir-opcodes-json-out`/`--mir-surface-json-out`, `--mir-pipeline-json-out`/`--pipeline-json-out`, `--mir-verify-*-json-out`, `--semantic-mir-json-out`, `--canonical-mir-json-out`, `--mir-opt-report-json-out`, `--mir-x64-required-opcode-gate-json-out` |
| `backend` | `--backend-report-json-out`, `--backend-matrix-json-out`, `--x64-codegen-policy-json-out`, `--x64-ast-report-json-out`, `--x64-mir-report-json-out`, `--js-report-json-out`, `--wasm-report-json-out`, `--active-bind-plan-*` |
| `run` | `--run-report-json-out`, `--ast-/mir-exec-result-json-out`, `--interpreter-compare-json-out`, `--ast-/mir-live-json-out`, `--ast-/mir-stdout/stderr/program-output-out`, `--runtime-trace-json-out`, `--runtime-route-matrix-json-out` |
| `session` | `--run-manifest-json-out`, `--artifact-report-json-out`, `--all-diagnostics-json-out`, `--error-summary-json-out`, `--vscode-diagnostics-json-out`, `--session-live-json-out`, `--layer-timing-json-out`, `--trace-json`, `--hook-trace`, `--log-out`, `--debug-log-out` |

**Eşanlamlı çiftler** tek kanonik ada indirilir; öteki ad uyarıyla kabul edilir:
- `--mir-json-out` = `--mir-module-json-out`
- `--mir-surface-json-out` = `--mir-opcodes-json-out`
- `--pipeline-json-out` = `--mir-pipeline-json-out`
- `--ir-json-out` = `--inventory-json-out` = `--hir-json-out` (üçü de aynı değişkene yazıyor: `main_program_entry.fbs:172–178`)
- `--ast-contract-json-out` = `--ast-contract-report-json-out`

`--json-out` (`-J`) kalır ve **her fiilde** o fiilin ana raporuna gider. Bugün `run` ve `bld` fiillerinde hiçbir yere bağlı değil, `par`, `map`, `doc`, `rel` fiillerinde de etkisiz. Yeni bağlantılar:
- `run` → `--run-report-json-out`
- `bld` → `--x64-mir-report-json-out` (ya da `-x ast` verilmişse `--x64-ast-report-json-out`)
- `par` → `--parser-ast-json-out`

### 3.9 G9 — Araç zinciri

| Uzun | Görev | Bağlantı |
|---|---|---|
| `--wat2wasm <yol>` | WAT→WASM dönüştürücüsü | mevcut (`UXB_WAT2WASM` ortam değişkeni de okunuyor) |
| `--runtime-dir <klasör>` | Native çalışma zamanı DLL klasörü | Yeni; bugün yalnız `UXB_NATIVE_RUNTIME_DIR` ortam değişkeniyle verilebiliyor |
| `--assembler <yol>`, `--linker <yol>`, `--cc <yol>` | NASM, bağlayıcı, C derleyicisi | Yeni; bugün `UXB_ASM`, `UXB_LINK`, `UXB_CC` (+ `_PATH`) ortam değişkenleri (`build/interop_manifest.fbs:171–179`) |
| `--enable-extfp-runtime`, `--extfp-strict`, `--extfp-diagnostics`, `--extfp-runtime-dir`, `--extfp-policy-json-out` | Geniş sayı çalışma zamanı | mevcut |

### 3.10 G10 — Kaldırılan ve emekli adlar (hepsi açık hata)

| Ad | Hata | Önerilen doğru ad |
|---|---|---|
| `x86` fiili, `--emit-x86`, `--target-x86`, `--target x86/win32/i386/i686` | `CLI_TARGET_RETIRED` | `bld` / `-T x64` |
| `--sessiz`, `--ayikla`, `--semantik` | `CLI_OPTION_REMOVED` (bugün sessizce kabul ediliyor) | `--quiet`, `--debug`, `--semantic` |
| `--pp`, `--preprocessor`, `b28`, `b30` | `CLI_OPTION_REMOVED` (mevcut) | — |
| `--parse-only`, `--format-check`, `--source-map`, `--doc`, `--release-gate` | Fiillerin içine alınır. Doğrudan yazılırsa uyarı verilir ve ilgili fiile yönlendirilir. | `par`, `fmt`, `map`, `doc`, `rel` |
| `--adim25-27-close-gate`, `--adim25-26-27-close-gate` | Uzman seçeneği olarak kalır; yardımda "iç kapı" grubunda gösterilir. | — |
| Üç harfli kısa adlar (`tgt`, `jsn` …) | Kaldırılır; hiçbir zaman çalışmadılar. | §3 tablolarındaki tek harfli kısa adlar |

---

## 4. Kısa adların tam listesi (çakışmasız)

| Kısa | Uzun | Grup |
|---|---|---|
| `-h` | `--help` | G1 |
| `-v` | `--version` | G1 |
| `-q` | `--quiet` | G1 |
| `-d` | `--debug` | G1 |
| `-t` | `--trace` | G1 |
| `-L` | `--message-lang` | G1 |
| `-s` | `--source` | G2 |
| `-I` | `--include-path` | G2 |
| `-D` | `--define` | G2 |
| `-e` | `--engine` | G3 |
| `-x` | `--x64-mode` | G3 |
| `-T` | `--target` | G3 |
| `-o` | `--out` | G4 |
| `-R` | `--out-root` | G4 |
| `-J` | `--json-out` | G8 |
| `-j` | `--task-workers` | G7 |
| `-elo`, `-elf`, `-ett` | `--error-log-out`, `--error-language-file`, `--error-to-terminal` | G6 (eski, korunur) |

Yazımı benzer olan büyük/küçük çiftler bilerek farklı işlere verildi (`-T`/`-t`, `-J`/`-j`). Seçenek adları küçük harfe çevrildiği için kısa adlar **büyük-küçük harf duyarlı** karşılaştırılmalıdır. Kodda yapılacak değişiklik §6-D2'de.

---

## 5. Çakışma ve çelişkilerin çözümü (Ç1–Ç22)

| Kod | Sorun | Karar |
|---|---|---|
| Ç1 | `run` = `int` | `int` takma ad |
| Ç2 | `run --target mir` etkisiz | `-T` ürün seçer, `-e` motor seçer. `--target mir` → hata: "motor için -e kullanın" |
| Ç3 | `run --target x64` ile `bld` | `run -T x64` = çalıştır + EXE üret (İ4); `bld` = yalnız EXE |
| Ç4 | `run --target js` ile `jsw` | `run -T js` = çalıştır + JS üret; `js` = yalnız JS |
| Ç5 | `bld` MIR, elle `--build-x64` AST | Her yolda varsayılan MIR (§9-K2) |
| Ç6 | `x64` fiili EXE yapıyor sanılıyor | Ad `asm` olur; `x64` takma ad. Yardım metni düzeltilir. |
| Ç7 | `-o` etkisiz | `-o` her fiilde ana ürüne gider |
| Ç8 | NASM yolu ile EXE yolu aynı CLI kutusunda | İki ayrı alan: `route.emitNasmOut` ve `route.buildExeOut` |
| Ç9 | `wat` `.wasm` üretmiyor | `wasm` fiili ikisini birlikte üretir; `wat` yalnız metin |
| Ç10–Ç12 | Aynı iş için 4'er ad | Bir kanonik ad + takma adlar (§3.3, §3.8) |
| Ç13 | `--emit-nasm` kayıtta bayrak, kodda değer | Kanonik `--emit-x64-nasm-out`; `--emit-nasm` değer alan takma ad olarak işaretlenir |
| Ç14–Ç17 | Kök klasör, WAT yolu, dil ve MIR-x64 eşanlamlıları | Kanonik ad + takma ad |
| Ç18 | `par/fmt/map/doc/rel` aynı işi yapıyor | Her biri kendi işini yapar ya da açıkça `UXB_NOT_IMPLEMENTED` verir |
| Ç19 | `sem` ile `hir` | İkisi de kalır; `hir` envanter odaklıdır |
| Ç20 | `chk` kaynağı denetlemiyor | `chk` = kaynak denetimi; eski davranış `gate` fiiline taşınır |
| Ç21 | `--stop-after` etkisiz | Okuma kodu eklenir |
| Ç22 | Kısa adlar fiillerle çakışıyor | Üç harfli kısa adlar kaldırılır |

---

## 6. Kodda yapılacaklar (tasarımın uygulama haritası)

| No | Dosya | Değişiklik |
|---|---|---|
| D1 | `src/cli/cli_registry_adim41.fbs` | `UXBCliOptionAdim41` türüne şu alanlar eklenir: `groupId`, `shortFlag` (tek harf), `aliasOf`, `removedMessage`, `implStatus` (`ACTIVE`/`ALIAS`/`NOT_IMPLEMENTED`/`RETIRED`), `verbs` (hangi fiillerde geçerli). `needsValue` alanı tek doğru kaynak olur. Kayıt elle yazılmış tek dosya olmaktan çıkar ve bir TSV'den üretilir (dosya başındaki "otomatik üretilmiş" ifadesi bugün doğru değil). |
| D2 | `src/main_cli_bridge_adim41.fbs` | Tek tireli seçenekler de kayıtla doğrulanır. Kısa ad uzun ada çevrilir; bilinmeyen kısa ad hata verir. `aliasOf` → kanonik ada çevirip uyarı basar. `removedMessage` → hata. |
| D3 | `src/build/main_cli_runtime_helpers.fbs` | Elle yazılmış `IsValueArgKey` listesi (≈100 satır) silinir; değer alan seçenekler kayıttaki `needsValue` alanından okunur. Bugün üç ayrı liste var ve birbirinden kopmuş durumda. |
| D4 | `src/cli/cli_verb_dispatch.fbs` | Yeni fiil tablosu (§2). `-o` yönlendirmesi (§3.4). `--target` → emit bayrakları (§3.3). `emitNasmOut` ile `buildExeOut` ayrılır. |
| D5 | `src/main_program_entry.fbs` | `--stop-after` her aşama sonunda denetlenir. `--x64-mode` varsayılanı MIR yapılır. `chk` ile `gate` ayrılır. `--dump` ve `--time-passes` bağlanır. |
| D6 | `src/common/artifact_standard.fbs` | `UXBArtifactDefaultRunId` → milisaniye + süreç numarası |
| D7 | `src/cli/cli_help.fbs` | Yardım metni elle yazılmaz; kayıttan gruplara göre üretilir. `uxb hlp <fiil>` desteklenir. "x64 NASM üretimi + build" ve "`--execmem` kod üretimi için dinamik bellek" gibi yanlış açıklamalar düzeltilir. |
| D8 | `src/cli/cli_main_bridge.fbs` | Yorum satırına alınmış `UXBCliWriteStartupReports` çağrısı `--cli-report-json-out` ile isteğe bağlı açılır. |
| D9 | `src/cli/cli_route_matrix.fbs` | Kayıttan üretilir; `uxb info --routes` ile gösterilir. |

---

## 7. Hata ve çıkış kodları

| Kod | Anlam |
|---|---|
| 0 | Başarılı |
| 2 | Geçersiz değer ya da yol politikası (mevcut) |
| 20 | CLI hatası: bilinmeyen fiil/seçenek, eksik değer, kaldırılmış ad, emekli hedef (mevcut 20 korunur) |
| 30 | `UXB_NOT_IMPLEMENTED`: kayıtlı ama henüz uygulanmamış iş (yeni) |
| Diğerleri | Mevcut aşama kodları korunur (1, 3–27) |

---

## 8. Geçiş planı

1. **Aşama 1:** Yeni adlar eklenir; eski adlar uyarıyla çalışır; `-o` ve `--target` gerçek iş yapmaya başlar. Codex'in `run --target` kullanan 6 testi bu aşamadan **önce** düzeltilir:
   - `r2_record_return`, `r2_recursive_type`, `r2_uxclazz`;
   - `r2_ptr_ref` (2 dosya);
   - `r2_x64_controlflow_array`.

   Bu testler `-e mir` / `bld` / `js` / `wasm` doğru yazımlarına geçirilir. Yoksa test anlamı sessizce değişir.
2. **Aşama 2:** `-o` kullanan 24 test dosyası, `--build-x64-out` yerine `-o` ile doğru yolu kullandığını doğrular. Çıktıdan yol okuma yöntemi isteğe bağlı kalır.
3. **Aşama 3:** Bir sürüm sonra uyarılar hataya dönüşür.
4. **Kabul testi** (`tests/cli_flags` genişletilir): kayıttaki her seçenek için en az bir olumlu ve bir olumsuz test yazılır. Kayıtta `ACTIVE` görünen ama kodda okunmayan bir seçenek kalırsa test düşer (İ2'nin otomatik denetimi).

---

## 9. Mete'nin kararını bekleyen konular

| No | Soru | Varsayılan öneri |
|---|---|---|
| K1 | Fiilsiz `uxb p.uxb` ne yapsın? | `run` (en doğal kullanım) |
| K2 | `--x64-mode` varsayılanı her yolda MIR olsun mu? | Evet. AST-x64 yalnız `-x ast` ile çalışır (F30-01 gereği yol korunur). |
| K3 | `--strict` neyi denetlesin? | Karar verilene kadar `UXB_NOT_IMPLEMENTED` |
| K4 | `doc` ve `rel` fiillerinin görevi nedir? | Tanımlanana kadar `UXB_NOT_IMPLEMENTED` |
| K5 | Yeni fiil adları (`asm`, `js`, `wasm`, `web`, `pp`, `gate`, `info`, `ffi`) uygun mu? | Evet; eski adlar takma ad olarak kalır |

Mete 2026-12-11'de tasarımı ve önerileri kabul etti. K1–K5 önerilen varsayılanlarla uygulandı; K3'te bir sapma var (§10.3).

---

## 10. Uygulama durumu (2026-12-11, aday `bin\uxb_claude_cli5.exe`, kaynak canlıya indi)

### 10.1 Yapılanlar

| Tasarım maddesi | Kod | Durum |
|---|---|---|
| Kısa seçenekler (§4) | `src/cli/cli_options_r2.fbs` `UXBCliR2ShortToLong` (yeni dosya: kısa ad, kanonik ad, kaldırılan ad ve değer alan seçenek tabloları) | Yapıldı. Bilinmeyen tek tireli seçenek artık hata verir (çıkış 20). |
| Değer alan seçeneklerin tek listesi (D3) | `UXBCliR2NeedsValue`; `IsValueArgKey` önce bunu sorar | Yapıldı. Eski el listesi geri uyumluluk için duruyor. |
| Değerin seçenek sanılmaması | `cli_main_bridge.fbs` normalleştirme döngüsü (`expectValue`) | Yapıldı (`--max-steps -5`). |
| Yeni fiiller (§2) | `cli_verb_dispatch.fbs` | `asm`, `js`, `wasm`, `web`, `pp`, `gate`, `info`, `ffi`, `cmp` yapıldı. `chk` artık verilen kaynağı denetler; proje kapısı `gate`'e taşındı. `fmt`/`doc`/`rel` → çıkış 30. |
| `-o` / `-J` yönlendirmesi (§3.4, §3.8) | `UXBCliAddDerivedValue`: açık verilmiş ayrıntılı seçenek her zaman önce gelir | Yapıldı. Her fiilin `-o` hedefi `uxb info --routes` ile görülür. |
| `--target` (§3.3) | `UXBCliR2ApplyTargets` | `run`/`int`/`cmp` dışında gerçek etki (virgüllü çoklu değer). `run`'da Codex'e verilen söz gereği yalnız uyarı. Motor adı verilirse `-e`'ye yönlendiren hata. |
| `--stop-after` / `--dump` (§3.5) | `main_program_entry.fbs` pp, lex, par, ast/sem/hir, mir sınırları | Yapıldı. Geçersiz değer çıkış 20. `--dump-ast`/`--dump-mir`/`--debug-token-dump` artık terminale basar. |
| `-D` / `--define`, çoklu `-I` (Ö3) | `preprocess_engine.fbs` `PreprocessSetCliDefines` | Yapıldı. Ad denetimi, varsayılan değer 1, en çok 64 tanım. |
| `--time-passes` (Ö4) | `UXBCliR2Mark` + modül yıkıcısı → stderr tablosu | Yapıldı. |
| `map` fiili (Ö1) | `main_program_entry_part2.fbs`: AST düğümlerinden kaynak haritası, JSON + CSV | Yapıldı. |
| `--run` | `bld` (EXE tam yolla), `js` (node) | Yapıldı. Öteki fiillerde hata. |
| Araç zinciri (G9) | `--runtime-dir`, `--assembler`, `--linker`, `--cc`, `--cxx` → ortam değişkeni | Yapıldı. Olmayan yol çıkış 2. CodeBlocks satırları artık verilen `UXB_*_PATH`'i ezmiyor (S-448). |
| `run-id` (D6) | milisaniye + süreç numarası | Yapıldı. |
| Yardım (D7) | gruplanmış özet, `hlp <fiil>`, `hlp --all` | Yapıldı. |
| Rota matrisi (D9) | `cli_route_matrix.fbs`, `info --routes` | Yapıldı. |
| Yalın EXE adı (S-461) | `bld -o p.exe` | Yapıldı (derleme klasörü çalışma klasörünün tam yolu olur). |

### 10.2 Testler

| Paket | Sonuç |
|---|---|
| `tests/cli_redesign` (yeni: 50 olumlu, 25 olumsuz durum) | 75/75 |
| `tests/cli_flags` (Codex) | 59/59 |
| `library_type_contract` | 47/47 (taban da 47/47) |
| `typed_task_routines` | 33/33 (taban aynı) |
| `kv_kapanis` | 732/747, düşen 15 durum tabanla birebir aynı (WASM `wat2wasm` hataları; CLI dışı) |
| `timer_tanimi` | 47/48, tabanla birebir aynı |

### 10.3 Tasarımdan sapmalar ve kalanlar

- **K3 `--strict`:** Tasarım "çıkış 30" diyordu. Ama `tests/options/long_language.uxcli` ve `mir.uxcli` `--strict`'i dolgu seçeneği olarak kullanıyor. Bu yüzden `--strict` kabul ediliyor ve `UXB_NOT_IMPLEMENTED ... henüz etkisiz` uyarısı basıyor. Katı modun içeriği hâlâ Mete'nin kararını bekliyor.
- **D1 (kayıt tablosunu TSV'den üretmek):** ◇ HEDEF. Yapılmadı. Bugün kısa ad, kanonik ad ve değer bilgisi `cli_options_r2.fbs`'te, uzun ad kaydı `cli_registry_adim41.fbs`'te; ikisi ayrı dosyada.
- **D8 (`--cli-report-json-out`):** ◇ HEDEF. Seçenek tanınıyor ama rapor yazılmıyor.
- **`--report-dir` / `--report`:** ◇ HEDEF. Uygulanmadı.
- **Ö2 (`-O0`/`-O1`):** ◇ HEDEF. Dört motor eşitlik koşusu gerektirdiği için ertelendi.
- **`gate`:** Derleyici kapı betiğini artık buluyor (S-323), ama betik alt araçlarını yanlış klasörde aradığı için düşüyor. Bu araç tarafı bir kusur: S-750.
- **§8 Aşama 1 (`run --target`):** Yalnız uyarı. Codex'in altı testi `-e`/`js`/`wasm` yazımına geçince `run` da ürün üretecek.
