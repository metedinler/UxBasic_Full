# uXBasic CLI komutları — kodda gerçekte ne yapıyorlar?

Tarih: 2026-12-10 · Kaynak: `uxb\src` (canlı ağaç) · Yöntem: kaynak kod satır satır okundu; kullanım sayıları `tests\*\run*.ps1` (≈110 koşucu) ve `tools\` betiklerinden çıkarıldı.

---

## 1. Önce en basit hâliyle: komut nasıl işleniyor?

`uxb.exe` bir komut aldığında şu sırayla çalışır:

1. **Kelimeleri okur** (`cli_args.fbs`). `@dosya` verilmişse içindeki kelimeleri de ekler (`cli_response_file.fbs`).
2. **`-` ile başlayan her kelimeyi listeyle karşılaştırır** (`main_cli_bridge_adim41.fbs`).
   - `--` ile başlayan ve listede olmayan bir seçenek → `Bilinmeyen CLI secenegi` hatası, çıkış kodu 20.
   - Tek `-` ile başlayanlar (`-o`, `-x` gibi) **hiç denetlenmez**. Hata vermez, ama hiçbir işe de yaramaz (bkz. 4.1).
3. **İlk kelime bir fiilse** (`run`, `bld`, `jsw` …), o fiil **arka planda gizli seçenekler ekler** (`cli_verb_dispatch.fbs`). Yani fiil bir kısayoldur: asıl işi, eklediği seçenek yapar.
4. **Ana program yalnızca bu seçeneklere bakar** (`main_program_entry.fbs`, `main_program_entry_part2.fbs`). Hangi motorun çalışacağına bu adımda karar verilir.

Kısacası: **motoru fiil seçmez, fiilin eklediği seçenek seçer.** Bir seçenek ana programda hiç okunmuyorsa, yazmanız hiçbir şey değiştirmez.

---

## 2. Fiiller (alt komutlar) — her biri gerçekte ne ekliyor, ne oluyor?

| Fiil | Arka planda eklediği | Gerçekte olan | Programı çalıştırır mı? |
|---|---|---|---|
| `run` | `--execmem` | Programı **AST yorumlayıcıda** çalıştırır. `--interpreter-backend MIR` verilirse MIR'de çalıştırır. | Evet |
| `int` | `--execmem` + (siz vermediyseniz) `--interpreter-backend AST` | `run` ile **birebir aynı.** | Evet |
| `bld` | `--build-x64` + `--x64-mode MIR` (siz başka değer vermediyseniz) | **MIR-x64** ile EXE üretir. EXE'yi çalıştırmaz, yolunu `x64 build tamamlandi: <yol>` diye yazar. | Hayır |
| `x64` | `--emit-x64-nasm` + `--codegen-source MIR` + `--x64-mode MIR` | Yalnız **NASM (.asm) metni** üretir. EXE yapmaz. | Hayır |
| `jsw` | `--emit-js` | JavaScript dosyası üretir (MIR'den). Çalıştırmak için `node` gerekir. | Hayır |
| `wat` | `--emit-wat` | Yalnız WAT metni üretir. `.wasm` istiyorsanız ayrıca `--emit-wasm` yazmalısınız. | Hayır |
| `mir` | `--mir-verify` + `--codegen-source MIR` | MIR'i kurar ve doğrular. **Programı çalıştırmaz.** | Hayır |
| `sem` | `--semantic` | Anlam denetimi yapar (tipler, tanımlar). | Hayır |
| `hir` | `--semantic` | `sem` ile aynı. Tek fark: `--json-out` envanter raporuna gider. | Hayır |
| `ast` | `--ast-contract-check` | Ayrıştırır, AST sözleşme denetimi yapar. | Hayır |
| `lex` | `--debug-token-dump` | Ayrıştırır; sözcükleri günlük dosyasına döker. | Hayır |
| `par` | `--parse-only` | `--parse-only` kodda **hiç okunmuyor**. Sonuçta yalnız ayrıştırır, başka bir şey yapmaz. | Hayır |
| `fmt` | `--format-check` | `--format-check` kodda **hiç okunmuyor**. Biçim denetimi yapılmaz; `par` gibi davranır. | Hayır |
| `map` | `--source-map` | Okunmuyor. Kaynak haritası üretilmez; `par` gibi davranır. | Hayır |
| `doc` | `--doc` | Okunmuyor. Belge üretilmez; `par` gibi davranır. | Hayır |
| `rel` | `--release-gate` | Okunmuyor. Yayın kapısı çalışmaz; `par` gibi davranır. | Hayır |
| `chk` | `--validate-all` + `--mir-verify` + `--ast-contract-check` | **Verdiğiniz programı denetlemez.** `tools\run_validate_all_gate.ps1` betiğini PowerShell ile çalıştırır (tüm proje sağlık kapısı) ve çıkar. Bulunduğunuz klasörde `tools\` yoksa başarısız olur. | Hayır |
| `mtx` | `--emit-surface-matrices` | Kaynak dosyaya bakmadan beş tane yüzey/motor matris JSON'u yazar ve çıkar. | Hayır |
| `hlp`, `help`, `yardim`, `?` | `--help` | Yardım metnini basar. | — |
| `ver`, `version`, `surum` | `--version` | Sürüm basar. | — |
| `x86` | — | Her zaman `CLI_TARGET_RETIRED` hatası verir (x86 emekli). | — |

Kaynak: `src/cli/cli_verb_dispatch.fbs` satır 95–144; motor seçimi `src/main_program_entry.fbs` satır 404–470; çalıştırma ve derleme blokları `src/main_program_entry_part2.fbs` (satır 2: çalıştır, 574: EXE üret).

---

## 3. Motor seçen seçenekler — **asıl önemli olanlar**

| Seçenek | Okunduğu yer | Ne yapar |
|---|---|---|
| `--interpreter-backend AST\|MIR\|BOTH` | `main_program_entry.fbs:463` | **Yorumlayıcı motorunu seçen tek seçenek.** Verilmezse AST çalışır. |
| `--x64-mode AST\|MIR\|BOTH` | `main_program_entry.fbs:425` | EXE ya da NASM üretilirken hangi motorun kullanılacağını seçer. **Verilmezse varsayılan AST'dir (eski AST-x64).** `bld` ve `x64` fiilleri bunu sessizce MIR yapar; `--build-x64` seçeneğini elle yazarsanız AST kalır. |
| `--execmem` | satır 150 | Programı yorumlayıcıda çalıştır. |
| `--build-x64` | satır 154 | EXE üret. |
| `--emit-x64-nasm` / `--x64gen` | satır 152 | NASM metni üret. |
| `--codegen` / `--x64` | satır 153 | Kod üretim modu (NASM yolu). |
| `--emit-js` / `--target-js` / `--target-browser` | satır 155 | JS üret. |
| `--emit-wat` / `--target-wat` | satır 351 | WAT üret. |
| `--emit-wasm` / `--target-wasm` | satır 352 | WAT + `.wasm` üret (`wat2wasm` gerekir). |
| `--codegen-source AST\|MIR` | satır 408 | Kod üretimine AST'den mi MIR'den mi gidileceğini seçer. JS/WAT/WASM için AST yasaktır (satır 456). |

Bu seçenekler birbirini **dışlamaz**. Kodda ayrı ayrı `If` blokları var; hepsi sırayla çalışır. Örneğin `run --build-x64` hem programı AST'de çalıştırır **hem de** EXE üretir.

---

## 4. Yazılan ama hiçbir şey yapmayan seçenekler

### 4.1 `-o` → **tamamen yok sayılır**
- `src` içinde `"-o"`, `"--out"` ya da `"--output"` diye okuyan **tek bir satır yok.**
- Tek tireli olduğu için hata da vermez (bkz. madde 1.2).
- EXE her zaman şuraya gider: `build\<tarih_saat>\exe\x64_build\program.exe` (`main_program_entry.fbs:313–331`, `main_output_contract_bridge.fbs:189–212`).
- EXE'nin adını ve yerini gerçekten belirleyen seçenek **`--build-x64-out yol\ad.exe`**. Yol `.exe` ile bitiyorsa dosya adı olarak alınır, bitmiyorsa klasör sayılır.

### 4.2 `--target` → **motoru değiştirmez**
- Değeri yalnızca bir CLI kutusuna yazılıyor (`cli_verb_dispatch.fbs:26`).
- Ana programda `--target` okuyan satır **yok.**
- Değeri kullanan tek iki yer var:
  - x86 adı verilirse emeklilik hatası (`UXBCliX86Requested`);
  - CLI JSON raporu (`cli_json_report.fbs`). Bu rapor da yazılmıyor, çünkü onu yazan çağrı yorum satırına alınmış (`main_program_entry.fbs:98`).
- Sonuç: `run p.uxb --target mir`, `--target js`, `--target wasm`, `--target x64` → **hepsi AST yorumlayıcıda çalışır.** Bu yüzden dördü aynı çıktıyı veriyordu.

### 4.3 Kodda hiç okunmayan diğer seçenekler (yardımda yazıyor, etkisi yok)
- **Akış ve rapor seçenekleri:** `--stop-after`, `--dump-ast`, `--dump-mir`, `--strict`, `--time-passes`, `--parse-only`, `--format-check`, `--source-map`, `--doc`, `--release-gate`.
- **Rapor dosyası seçenekleri:** `--parser-json-out`, `--source-map-json-out`, `--doc-json-out`, `--release-json-out`, `--json-out` (doğrudan okunmaz; yalnız fiil üzerinden başka bir seçeneğe çevrilir).
- Düzeltme (tam listeyle doğrulandı): `--token-json-out` ve `--semantic-json-out` **okunuyor** (`main_output_contract_bridge.fbs:165, 173`).
- `--emit-surface-matrices` kodda okunuyor ama kayıt listesinde yok. Doğrudan yazılınca "Bilinmeyen CLI secenegi" hatası verir; yalnız `mtx` fiiliyle çalışır.
- **Türkçe adlar:** `--sessiz`, `--ayikla`, `--semantik`. Listede "KALDIR" diye işaretli, ama silinmemişler. Bu yüzden kabul ediliyor, hata vermiyor, hiçbir şey de yapmıyor (`cli_registry_adim41.fbs` 66, 68, 78. kayıtlar; `UXBCliRemovedTurkishAliasAdim41` her zaman 0 döndürüyor).

### 4.4 Üç harfli kısa adlar (`tgt`, `jsn`, `tjs`, `bx6` …) → **çalışmıyor**
- Yardım metni her seçeneğin yanında `[tgt]` gibi kısa bir ad gösteriyor.
- Kısa adı uzun ada çeviren kod yalnızca `-` ile başlayan kelimelere uygulanıyor (`cli_main_bridge.fbs:26`). Kısa adlar ise tiresiz.
- Bu yüzden `uxb tjs p.uxb` yazınca `tjs` kaynak dosya adayı sayılıyor. Böyle bir dosya olmadığı için atlanıyor ve `p.uxb` normal şekilde işleniyor.

### 4.5 `--json-out` her fiilde başka bir yere gidiyor; bazılarında hiçbir yere
| Fiil | `--json-out` nereye gidiyor | Dosya yazılıyor mu? |
|---|---|---|
| `ast` | `--ast-json-out` | Evet |
| `hir` | `--hir-json-out` (envanter) | Evet |
| `mir` | `--mir-full-json-out` | Evet |
| `int` | `--run-report-json-out` | Evet |
| `x64` | `--x64-codegen-policy-json-out` | Evet |
| `jsw`, `wat` | `--backend-report-json-out` | Evet |
| `chk` | `--validate-all-report-json-out` | Evet |
| `lex` | `--token-json-out` | Evet |
| `sem` | `--semantic-json-out` | Evet |
| `par`, `map`, `doc`, `rel` | okunmayan bir seçeneğe | **Hayır** |
| `run`, `bld` | hiçbir yere bağlı değil | **Hayır** |

---

## 5. Codex betiklerinde en çok kullanılanlar

Sayım, `tests\*\run*.ps1` dosyalarında yapıldı. Arama birkaç kez zaman sınırına takıldı; bu yüzden sayılar **"en az"** olarak okunmalı.

| Sıra | Kullanım | Geçiş / dosya | Nasıl kullanılıyor | Doğru mu? |
|---|---|---|---|---|
| 1 | `run p.uxb --interpreter-backend AST\|MIR` | 108 / 52 | Her pakette AST ve MIR yorumlayıcı karşılaştırması | ✔ Doğru |
| 2 | `--run-id` / `--out-root` / `--artifact-root` | 97 / 32 | Her testin çıktısını ayrı klasöre ayırmak | ✔ Doğru |
| 3 | `bld p.uxb …` | 64 / 43 | MIR-x64 EXE üretmek | ✔ Doğru |
| 4 | `-o out\x.exe` (bld ile) | 37 / 24 | EXE adını vermek sanılıyor | ✘ **Etkisiz.** Betikler EXE yolunu çıktıdaki `build tamamlandi:` satırından okuyarak bunu fark ettirmeden telafi ediyor. |
| 5 | `jsw p.uxb --js-out p.js` + `node p.js` | 37 / 32 | JS motoru | ✔ Doğru |
| 6 | `bld p.uxb --x64-mode AST` | 36 / 32 | Eski AST-x64 motoru | ✔ Doğru |
| 7 | `--build-x64`, `--emit-js`, `--target-js`, `--emit-x64-nasm` (fiilsiz, elle) | 29 / 20 | Fiil yerine seçeneği doğrudan yazmak | ⚠ Çalışıyor. Ama `--build-x64` elle yazılınca motor **AST-x64** oluyor (madde 3). |
| 8 | `wat p.uxb --emit-wasm --wasm-out … --wat2wasm=…` | 25 / 19 | WASM motoru | ✔ Doğru |
| 9 | `run p.uxb --target <ad>` | ≈30 / 6 | Motor değiştirmek sanılıyor | ✘ **Etkisiz** (madde 4.2) |
| 10 | `--build-x64-out` | 7 / 6 | EXE adını gerçekten vermek | ✔ Doğru, ama az kullanılıyor |
| 11 | `sem` / `ast` / `mir` fiilleri | ≈15 / 8 | Negatif testler (derleme hatası beklenir) | ✔ Doğru |

`tools\` altında 39 betik bu komutları kullanıyor (çoğu `tools\kitap\…` ve `tools\tests\…`). `tools\claude\…` benim betiklerim, Codex'in değil.

**`run --target` kullanan dosyalar** (hepsi motoru değiştirdiğini sanıyor):
- `tests\r2_record_return\run_tests.ps1` 23, 36–117: "JS", "WAT" etiketli denetimler aslında AST.
- `tests\r2_recursive_type\run_tests.ps1` 18–39: "ast/mir/x64" üçü de AST.
- `tests\r2_uxclazz\run_tests.ps1` 23, 38–68: "ast/mir/x64/js/wasm" beşi de AST.
- `tests\r2_ptr_ref\run_tests.ps1` 245–255: "ast/mir/x64/js/wasm" beşi de AST.
- `tests\r2_ptr_ref\run_inline_field_backend_tests.ps1` 24: "js" aslında AST.
- `tests\r2_ptr_ref\run_tests.ps1` 82 ve `tests\r2_x64_controlflow_array\run_tests.ps1` 16: `run --target x64 --build-x64`. Program AST'de çalışıyor, sonra **eski AST-x64** ile EXE üretiliyor. Yani MIR-x64 hiç denenmiyor.
- `tests\x86_emeklilik\run_x86_emeklilik_tests.ps1`: burada `--target x86` bilerek kullanılıyor (emeklilik hatasını sınamak için). ✔ Doğru.

---

## 6. Benzer, çakışan ya da çelişen komutlar — tek tek

**Ç1 — `run` ile `int`**
Amacı ve yaptığı aynı: ikisi de yorumlayıcıda çalıştırır, varsayılanı AST'dir. İki ayrı ad var ama tek bir iş yapıyorlar.

**Ç2 — `run --target mir` ile `run --interpreter-backend MIR`**
İkisi aynı işi yapıyormuş gibi görünüyor. İlki **hiçbir şey yapmaz**, ikincisi MIR'de çalıştırır. Yazılışı en yanıltıcı çifttir.

**Ç3 — `run --target x64` ile `bld`**
Birincisi AST'de çalıştırır, EXE üretmez. İkincisi MIR-x64 EXE üretir, çalıştırmaz. Adları benzer, işleri tamamen farklı.

**Ç4 — `run --target js` ile `jsw`**
Birincisi AST'de çalıştırır. İkincisi JS dosyası üretir.

**Ç5 — `bld` ile `--build-x64` (elle yazılan seçenek)**
İkisi de EXE üretir. Ama `bld` motoru **MIR-x64** yapar, elle yazılan `--build-x64` ise varsayılanı **AST-x64** bırakır. Aynı iş, farklı motor (`main_program_entry.fbs:425–429`).

**Ç6 — `bld` ile `x64`**
Biri EXE üretir, öteki yalnız `.asm`. Fiilin adı "x64" olduğu için EXE üretiyor sanılabilir.

**Ç7 — `-o` ile `--build-x64-out`**
Amaç aynı: EXE yolunu belirlemek. `-o` yok sayılır, `--build-x64-out` çalışır.

**Ç8 — `--build-x64-out` ile `--emit-x64-nasm-out` aynı kutuya düşüyor**
CLI ikisini tek bir kutuda tutuyor (`emitNasmOut`, `cli_verb_dispatch.fbs:31–34`) ve fiile göre geri dağıtıyor:
- `bld p.uxb --emit-x64-nasm-out a.asm` → `a.asm` EXE klasörü sanılır; EXE `a.asm\program.exe` olarak yazılır.
- `x64 p.uxb --build-x64-out b.exe` → `b.exe` NASM yolu sanılır; "NASM output expected .asm" hatası alınır.

Bu sonuç kod okumasından çıkarıldı, çalıştırılarak denenmedi.

**Ç9 — `wat` ile `--emit-wasm`**
`wat` yalnız metin üretir. `.wasm` için ayrıca `--emit-wasm` gerekir. Testler bu yüzden ikisini birlikte yazıyor.

**Ç10 — `--emit-js` / `--target-js` / `--target-browser` / `--emit-browser`**
Dört ad, neredeyse aynı iş (JS üret). `browser` olanlar ayrıca HTML de hazırlar.

**Ç11 — `--emit-wat` / `--target-wat` ve `--emit-wasm` / `--target-wasm`**
İkişer ad, aynı iş.

**Ç12 — `--emit-x64-nasm` / `--x64gen` / `--codegen` / `--x64`**
Hepsi NASM yoluna giriyor. Dört farklı ad var.

**Ç13 — NASM çıktı yolu için dört ad**
`--emit-x64-nasm-out`, `--x64gen-out`, `--emit-nasm` ve (CLI içinde) `--build-x64-out`. `--emit-nasm` listede değer almayan bir bayrak olarak kayıtlı, ama kod onu değer alan bir seçenek gibi okuyor (`main_program_entry.fbs:161`).

**Ç14 — `--out-root` / `--artifact-root` / `--out-dir`**
Üçü de aynı işi yapar: çıktı kök klasörünü belirler. Kanonik ad `--out-root`; öteki ikisi uyumluluk adı.

**Ç15 — `--wat-out` / `--wasm-wat-out`**
Aynı iş. `wat` fiili ikisini birbirine çeviriyor.

**Ç16 — `--message-lang` / `--language`**
Aynı iş. `--error-log-out` / `-elo` ve `--error-language-file` / `-elf` çiftleri de öyle.

**Ç17 — `--enable-mir-x64` ile `--x64-mode MIR`**
Aynı iş. İlki eskimiş olarak işaretli ama hâlâ çalışıyor.

**Ç18 — `par`, `fmt`, `map`, `doc`, `rel`**
Beş farklı amaç yazıyor (ayrıştır, biçimle, harita, belge, yayın), ama beşi de **aynı şeyi** yapıyor: yalnız ayrıştırıyor. Eklenen bayrakları okuyan kod yok.

**Ç19 — `sem` ile `hir`**
Aynı işi yapıyorlar; yalnız `--json-out` farklı rapora gidiyor (`sem` → anlam raporu, `hir` → envanter).

**Ç20 — `chk` ile adının vaat ettiği iş**
Adı "check" (denetle). Ama verilen kaynağı denetlemiyor, bütün proje için bir PowerShell sağlık betiği çalıştırıyor.

**Ç21 — `--stop-after`**
Yardımda "belirtilen aşamada durur" yazıyor. `lex`, `par`, `ast`, `sem`, `mir` fiilleri bu değeri dolduruyor, ama onu okuyan kod yok. Aşamada durma, aslında fiilin eklediği öteki bayrağın yan etkisiyle oluyor.

**Ç22 — Kısa adlar fiillerle çakışıyor**
Listede `x64` kısa adı `--x64`'e, `wat` kısa adı `--wat-out`'a, `par` `--parse-only`'ye, `sem` `--semantic`'e, `doc` `--doc`'a, `rel` `--release-gate`'e bağlı. Kısa ad mekanizması çalışmadığı için şu an zarar vermiyor; çalıştırılırsa fiillerle çakışacak.

---

## 7. Bu bulguların oop_parity düşüşüyle bağı

- Çıktı klasörünün adı, `--run-id` verilmezse **saniye çözünürlüklü tarih-saat** oluyor (`artifact_standard.fbs:27–28`: `Date$ & "_" & Time$`).
- oop_parity betiği `--run-id` ya da `--out-root` vermiyor; `-o` ise yok sayılıyor.
- Bu yüzden aynı saniyede başlayan iki `bld` (örneğin iki tam koşu aynı anda çalışırken) **aynı `build\<tarih_saat>\exe\x64_build\program.exe` dosyasına** yazmaya çalışıyor.
- Boş `BUILDFAIL:` satırlarının en olası nedeni budur. Bu, kod okumasından çıkarılan bir neden; çalıştırılarak kanıtlanmadı.

---

## 8. Doğru kullanım — kopyalayıp kullanılacak biçimler

| İstenen | Doğru komut |
|---|---|
| AST'de çalıştır | `uxb run p.uxb` |
| MIR'de çalıştır | `uxb run p.uxb --interpreter-backend MIR` |
| MIR-x64 EXE | `uxb bld p.uxb --build-x64-out out\p.exe --run-id <benzersiz>` |
| Eski AST-x64 EXE | `uxb bld p.uxb --x64-mode AST --build-x64-out out\p_ast.exe --run-id <benzersiz>` |
| Yalnız NASM | `uxb x64 p.uxb --emit-x64-nasm-out out\p.asm` |
| JS | `uxb jsw p.uxb --js-out out\p.js` → `node out\p.js` |
| WAT + WASM | `uxb wat p.uxb --emit-wasm --wat-out out\p.wat --wasm-out out\p.wasm --wat2wasm=tools\wabt\bin\wat2wasm.exe` |
| Yalnız anlam denetimi (negatif test) | `uxb sem p.uxb` |

**Kullanılmaması gerekenler:** `-o`, `run --target …`, `--stop-after`, `--dump-ast`, `--dump-mir`, `--strict`, `--time-passes`, `fmt`, `map`, `doc`, `rel`, üç harfli kısa adlar, Türkçe seçenek adları. Kaynak bir programı denetlemek için `chk` kullanılmamalı.
