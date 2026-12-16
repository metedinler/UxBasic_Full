# uXBasic — `src/` İncelemesinden Çıkan CLI Seçeneği Önerileri

Tarih: 2026-12-10 · Durum: **ÖNERİ (uygulanmadı, kod değiştirilmedi)**

Bu belge `src/` klasöründeki kodu tarayarak üç soruya cevap arar:
1. Kodda olup CLI'den ulaşılamayan yetenekler hangileri?
2. Ortam değişkeniyle ya da sabit yolla gizlenmiş ayarlar hangileri?
3. CLI katmanında ne bozuk?

Her öneri, dayandığı kod yeriyle birlikte verilir. Yeni seçenek adları `UXB_CLI_YENIDEN_TASARIM_20261210.md` belgesindeki gruplara (G1…G10) göre yazıldı.

**Etiketler:**
- **[kod hazır]**: Yetenek kodda var, yalnız CLI'ye bağlanmamış. Bağlamak birkaç satırlık iştir.
- **[kod eksik]**: Seçenek ya da fiil kayıtlı, ama arkasındaki iş yazılmamış.
- **[düzeltme]**: Var olan CLI davranışı yanlış ya da tutarsız.

---

## 1. Kodda hazır olup CLI'ye bağlanmamış yetenekler

| No | Yetenek | Kod yeri | Bugünkü durum | Öneri | Etiket |
|---|---|---|---|---|---|
| Ö1 | Kaynak haritası yazıcısı (JSON ve CSV) | `common/source_mapping.fbs:89` `UXBSourceMapWriteCsv`, `:127` `UXBSourceMapWriteJson` | İkisi de hiçbir yerden çağrılmıyor. Harita yalnız tanı kapısında kullanılıyor (`main_program_entry_part2.fbs:818–822`). `map` fiili bu yüzden etkisiz. | `map` fiili ve `--source-map-json-out` → `UXBSourceMapWriteJson`; `--source-map-csv-out` → `UXBSourceMapWriteCsv` | [kod hazır] |
| Ö2 | MIR iyileştirme geçişleri (sabit katlama) | `semantic/mir_opt_pass.fbs:27` `MIRRunOptimizationPasses`, `semantic/mir_opt_const_fold.fbs:24` | Tanımlı, ama **hiçbir yerden çağrılmıyor** (2026-12-11 düzeltmesi: her MIR kurulumunda çalışan ayrı bir geçiş var, `semantic/mir_tail.fbs:1332` `MIROptimizeModule`, `main_program_entry.fbs` MIR kurulumu. Yani MIR hiç iyileştirilmiyor değil; çağrılmayan, ikinci geçiş takımı olan sabit katlama + ölü blok silme). `--mir-opt-report-json-out` okunuyor, fakat bu ikinci takım hiç çalışmıyor. | `-O0` / `-O1` (ya da `--opt 0\|1`). Varsayılan `-O0` olur ki motor eşitliği bozulmasın. `-O1` MIR modülü kurulduktan sonra `MIRRunOptimizationPasses` çağırır. Dört motor eşitlik paketi `-O1` ile ayrıca koşulmadan varsayılan yapılmaz. | [kod hazır] |
| Ö3 | Önişlemci değer tanımlama | `preprocessor/preprocess_engine.fbs:1817` `PreprocessSetMetaValue` | Yalnız kaynak içindeki yönergelerden çağrılıyor. Komut satırından bir değer verilemiyor. | `-D AD=DEĞER` / `--define`. Birden çok kez verilebilir. Kaynakta `%%IF` / `%%IFC AD, DEĞER` ile sınanır, ya da ad doğrudan değeriyle yer değiştirir. | [kod hazır] |
| Ö4 | Aşama süre ölçümü | `runtime/hook_trace.fbs:234` `UxbTraceBuildTimingJson` | Yalnız `--layer-timing-json-out` ile dosyaya yazılıyor. `--time-passes` kayıtta var ama okunmuyor. | `--time-passes` → aynı veriyi çalışma sonunda stderr'e okunur tablo olarak basar. | [kod hazır] |
| Ö5 | CLI başlangıç raporları (rota matrisi + CLI JSON) | `cli/cli_main_bridge.fbs:87` `UXBCliWriteStartupReports` | Çağrısı yorum satırına alınmış (`main_program_entry.fbs:98`). Rota matrisi bu yüzden hiç yazılmıyor. | Her çalışmada değil, `--cli-report-json-out <yol>` verildiğinde ya da `uxb info --routes` ile çalışsın. | [kod hazır] |
| Ö6 | İki yorumlayıcıyı karşılaştırma | `main_program_entry_part2.fbs:50, 141, 256, 304`; `--interpreter-compare-json-out` | Yalnız `--interpreter-backend BOTH` ile ulaşılıyor. Yardımda görünmüyor. | `-e both` (tasarım §3.3). İstenirse kısayol fiili `cmp`: `uxb cmp p.uxb` = `run -e both --interpreter-compare-json-out …`. Fark çıkarsa çıkış kodu ≠ 0. | [kod hazır] |
| Ö7 | Native kodu iki motordan üretme | `main_program_entry_part2.fbs:388, 635` (x64BothMode) | `--x64-mode BOTH` ile çalışıyor ama belgelenmemiş. | `-x both` (tasarım §3.3). Yardımda "AST-x64 ve MIR-x64 çıktısını üretip karşılaştırır" diye anlatılır. | [kod hazır] |
| Ö8 | Dış dil bağlama (interop/FFI) artefaktları | `main_program_entry_part2.fbs:345–380` (`ResolveInteropManifestForSource`, `EmitInteropArtifacts`, `FfiX64BackendEmitArtifacts`) | Yalnız `--interop` bayrağıyla. Çıktı `buildRoot/interop/runId` klasörüne gidiyor; `-o` ile verilemiyor. | `ffi` fiili + `-o klasör` | [kod hazır] |
| Ö9 | Başlık dosyası yüzey raporu | `main_program_entry.fbs:626` `--emit-header-surface-json-out` | Yalnız `.uxbh`/`.uxh` için çalışıyor; başka dosyada ne yaptığı belli değil. | Başka bir uzantıda açık hata (R2 I-037: belgesiz no-op olmaz). `info --header p.uxbh` kısayolu. | [düzeltme] |
| Ö10 | WAT→WASM dönüştürücü | `main_program_entry.fbs:1446–1449` | `--wat2wasm` ve `UXB_WAT2WASM` ikisi de çalışıyor. | Değişmez. Yalnız G9 grubunda belgelenir. | — |
| Ö11 | Test düzeneğinden kaynak çıkarma | `main_program_entry.fbs:677, 693–721` (`IsHarnessSource`, `ExtractInnerSource`) | Çalışıyor. Düzenek görünümlü dosyada `--extract-src` verilmezse çıkış kodu 2. | Değişmez. Hata iletisine örnek komut eklenir. | — |

---

## 2. Ortam değişkeniyle gizlenmiş ayarlar → CLI karşılığı

Ortam değişkenleri betiklerde kolaydır, ama komut satırına bakan kişi neyin etkili olduğunu göremez. Her birine bir CLI karşılığı önerilir. **Öncelik sırası:** CLI > ortam değişkeni > yerleşik varsayılan. Hangisinin kullanıldığı `--debug` çıktısında yazılır.

| Ortam değişkeni | Kod yeri | Görev | Önerilen seçenek |
|---|---|---|---|
| `UXB_ASM`, `UXB_ASM_PATH` | `build/interop_manifest.fbs:173, 177` | NASM | `--assembler <yol>` |
| `UXB_LINK`, `UXB_LINK_PATH` | `:174, 178` | Bağlayıcı | `--linker <yol>` |
| `UXB_CC`, `UXB_CC_PATH` | `:171, 175` | C derleyicisi (FFI) | `--cc <yol>` |
| `UXB_CXX`, `UXB_CXX_PATH` | `:172, 176` | C++ derleyicisi (FFI) | `--cxx <yol>` |
| `UXB_TARGET_ARCH` | `:179` | FFI hedef mimarisi | **Ayrı seçenek önerilmez.** x86 emekli olduğundan tek değer x64'tür. Değişken okunmaya devam ederse x64 dışındaki değerler `CLI_TARGET_RETIRED` vermeli. |
| `UXB_NATIVE_RUNTIME_DIR` | `build/x64_build_pipeline.fbs:137`, `common/uxb_ffi_dll_path.fbs:30` | Native çalışma zamanı DLL klasörü | `--runtime-dir <klasör>`. Bellek kaydındaki tuzak: bu değişken verilmezse görev paketleri düşüyor. Yokluğunda net hata iletisi verilmeli. |
| `UXB_WAT2WASM` | `main_program_entry.fbs:1446` | WASM dönüştürücü | `--wat2wasm` zaten var |
| `UXB_NATIVE_INTERP_CALLBACKS` | `runtime/native/uxb_runtime_integration.fbs:10` | Native ↔ yorumlayıcı geri çağrıları | **[ad çıkarımı]** Uzman/iç ayar. CLI'ye açılmaz; `info --capabilities` çıktısında durumu gösterilir. |
| `UXB_TASK_WORKERS` | `cli/cli_registry_adim41.fbs:1948` (sözleşme metni) | Native SPAWN işçi sayısı | `--task-workers` / `-j` zaten var. Sözleşmede yazan öncelik kuralı yardımda da gösterilir. |

**Sabit yol sorunu:** `build/interop_manifest_emit_helpers.fbs:90–93`, üretilen `.bat` dosyalarına `C:\Program Files\CodeBlocks\MinGW\bin\` yolunu sabit yazıyor. Yukarıdaki `--assembler`/`--linker`/`--cc` seçenekleri bu sabit yolu da geçersiz kılmalı. Başka bir makinede derleme kurulumu bu yüzden kırılır. **[düzeltme]**

---

## 3. CLI katmanındaki kusurlar (kodda doğrulandı)

| No | Kusur | Kod yeri | Etki | Öneri | Etiket |
|---|---|---|---|---|---|
| K1 | Kısa ad çevirisi hiç çalışmıyor | `main_cli_bridge_adim41.fbs`, kısa ad dalı yalnız `-` + 3 karakter uzunluğundaki kelimede deneniyor; `UXBCliShortToLongAdim41` (`cli_registry_adim41.fbs:2003`) | Kayıttaki 170'ten fazla kısa ad (`tgt`, `jsn`, `bx6` …) ölü | Tek harfli yeni kısa ad tablosu (tasarım §4) + tek tireli seçeneklerin de kayıtla denetlenmesi | [düzeltme] |
| K2 | Bilinmeyen tek tireli seçenek sessizce geçiyor | Aynı dosya | `-o çıktı.exe` hata vermiyor, hiçbir şey de yapmıyor. Codex'in 24 test dosyası bunu kullanıyor. | Ya bağlanır (`-o`) ya da hata verir | [düzeltme] |
| K3 | Değer alan seçeneklerin listesi üç yerde ve birbiriyle tutmuyor | `cli_registry_adim41.fbs:24–33` `UXBCliOptionNeedsValueAdim41`; `build/main_cli_runtime_helpers.fbs` `IsValueArgKey`; kayıt kayıtlarının kendisi | `--target`, `--max-steps`, `--task-workers`, `--diag-format`, `--error-limit`, `--virtual`, `--emit-nasm` `IsValueArgKey` listesinde yok. Bu yüzden `uxb --max-steps 100 p.uxb` gibi kaynak dosyadan önce yazılan bir değerde `TryGetSourcePath` değeri (`100`) kaynak sanabilir. | Tek liste: kayıttaki `needsValue` alanı | [düzeltme] |
| K4 | `--emit-x64-nasm-out` ile `--build-x64-out` aynı CLI kutusunda | `cli_verb_dispatch.fbs` (`route.emitNasmOut`) | `x64` ve `bld` fiillerinin çıktı yolları birbirine karışabiliyor (Ç8) | İki ayrı alan | [düzeltme] |
| K5 | `--target` yalnız x86 denetimi için okunuyor | `cli_verb_dispatch.fbs` x86 denetimi; başka okuyan yok | `run --target js` hiçbir şey üretmiyor; kullanan 6 Codex testi yanlış güven içinde | Tasarım §3.3 (önce testler düzeltilir) | [düzeltme] |
| K6 | `--emit-surface-matrices` kayıtta yok | `main_program_entry.fbs:556`; kayıt listesi | Doğrudan yazılınca "Bilinmeyen CLI secenegi" hatası; yalnız `mtx` fiiliyle çalışıyor | Kayda eklenir ya da yalnız fiil olarak belgelenir | [düzeltme] |
| K7 | `chk` kaynağı denetlemiyor, bir PowerShell betiği çalıştırıyor | `main_program_entry.fbs:584–604` (`Shell powershell tools\run_validate_all_gate.ps1 … -SkipBuild`) | Göreli yol: `uxb.exe` depo kökünden başka bir klasörde çalışırsa betik bulunmaz. `-SkipBuild` sabit. Kaynak dosya hiç kullanılmıyor. | `chk` = kaynak denetimi; eski davranış `gate` fiiline taşınır; betik yolu exe klasörüne göre çözülür | [düzeltme] |
| K8 | `run-id` saniye çözünürlüğünde | `common/artifact_standard.fbs:27` `UXBArtifactDefaultRunId` = `Date$ & "_" & Time$` | Paralel test koşularında aynı saniyede başlayan iki derleme aynı klasöre yazıyor. Codex bunu her yerde `--run-id` vererek aşıyor (97 kullanım). | Milisaniye (`Timer`) + süreç numarası | [düzeltme] |
| K9 | Yardım metninde yanlış ve olmayan şeyler | `cli/cli_help.fbs` | `x64` "NASM üretimi + build" (EXE üretmiyor). `--execmem` "kod üretimi için dinamik bellek" (aslında yorumlayıcıda çalıştırır). "`uxb hlp --verbose`" (`--verbose` kayıtta yok). Yardımda `--pp` yok, cheat sheet'te var (kaldırılmış). | Yardım kayıttan üretilir (tasarım D7). Elle yazılan metin yalnız örnekler için kalır. | [düzeltme] |
| K10 | Kayıt dosyası "otomatik üretilmiş" diyor ama elle düzenleniyor | `cli_registry_adim41.fbs` başlığı; 172–175. kayıtlar sonradan elle eklenmiş, kısa adları boş | Üretici yeniden koşulursa elle eklenen kayıtlar kaybolur | Kayıt tek bir TSV'den üretilir ve üretici depoda tutulur | [düzeltme] |
| K11 | `--sessiz`, `--ayikla`, `--semantik` kabul ediliyor ama etkisiz | Kayıtta var; `UXBCliRemovedTurkishAliasAdim41` her zaman 0 döndürüyor | Kullanıcı sessiz mod sanıyor, çıktı yine geliyor | `CLI_OPTION_REMOVED` + doğru adı söyleyen ileti | [düzeltme] |
| K12 | `--json-out` `run` ve `bld` fiillerinde hiçbir yere bağlı değil | `cli_verb_dispatch.fbs` fiil tablosu | Rapor dosyası oluşmuyor, hata da yok | Tasarım §3.8 | [düzeltme] |

---

## 4. Kayıtlı ama arkasında kod olmayan fiil ve seçenekler

Bunlar için iki yol var: ya iş yazılır ya da seçenek açıkça `UXB_NOT_IMPLEMENTED` (çıkış kodu 30) verir. Bugünkü gibi sessizce yalnız ayrıştırma yapmak, R2 I-032'ye aykırı.

| Ad | Kodda arandı | Sonuç | Uygulama için ne gerekir? |
|---|---|---|---|
| `fmt` / `--format-check` | biçimleyici işlevi (`Format`, `Indent`, `Reformat`) | Yok | Token akışından yeniden yazıcı: anahtar sözcük büyük harfi, girinti. Lexer'ın token konumları var (`parser/lexer`). |
| `doc` / `--doc` | belge çıkarıcı | Yok | AST'deki SUB/FUNCTION/CLASS/TYPE düğümlerinden imza listesi. `--hir-inventory-json-out` verisi büyük ölçüde hazır; `doc` bunun Markdown görünümü olabilir. **[ad çıkarımı]** |
| `rel` / `--release-gate` | yayın kapısı | Yok | Görevi tanımlı değil. Mete karar verene kadar `gate --release` olarak düşünülür. |
| `--strict` | katı mod | Yok | Hangi kuralların katılaşacağı tanımlı değil. Adaylar: sıkı DECLARE (S-544 altyapısı var: `semantic_declare.fbs`), örtük tip yasağı, uyarıları hata sayma. **[ad çıkarımı]**, Mete'nin kararı gerekir. |
| `--stop-after` | aşama sonu denetimi | Yok | Her aşama bloğunun sonunda tek satırlık denetim. Aşama adları mevcut iz adlarından alınır (`PREPROCESSOR`, `EXTRACT_SRC` …). |
| `--dump-ast`, `--dump-mir` | okunur döküm | Yok (yalnız JSON yazıcıları var) | JSON yazıcısının yanına girintili metin yazıcı; ya da JSON'u stdout'a basmak (en ucuz yol) |
| `--parse-only`, `--parser-json-out` | — | Okunmuyor | `par` fiili zaten ayrıştırmada duruyor; `--parser-json-out` → `--parser-ast-json-out` takma adı yapılır |
| `--doc-json-out`, `--release-json-out` | — | Okunmuyor | İlgili fiiller yazılana kadar `UXB_NOT_IMPLEMENTED` |

---

## 5. Yeni seçenek önerileri (kodun yapısından çıkan)

| Öneri | Gerekçe (kod yeri) | Grup |
|---|---|---|
| `--run` (`bld`, `js`, `wasm` fiillerinde) | `bld` "x64 build tamamlandi: <yol>" satırını basıyor (`main_program_entry_part2.fbs:615, 625`). Codex betikleri bu satırı ayrıştırıp EXE'yi ayrıca çalıştırıyor. Bu iş tek bir seçenekle derleyiciye alınabilir. | G7 |
| `--cli-report-json-out` | Ö5 | G8 |
| `--report-dir`, `--report <grup>` | 70'ten fazla `*-json-out` seçeneği tek tek yazılıyor (`main_output_contract_bridge.fbs:164–256`). Grup kısayolu Codex betiklerini kısaltır. | G8 |
| `info --options --json` | IDE ve araçlar kayıt tablosunu okuyabilsin (R2 06 §4: "IDE ve CLI aynı registry/route katmanını kullanır") | G-info |
| `info --capabilities` | D30-21. Hangi motorların hangi özellikleri desteklediğini `surface/uxb_unified_matrix_schema.fbs` verisinden basar (`mtx` aynı veriyi dosyaya yazıyor). | G-info |
| `-O0`/`-O1` | Ö2 | G3 |
| `-D` | Ö3 | G2 |
| `--assembler`, `--linker`, `--cc`, `--cxx`, `--runtime-dir` | §2 | G9 |
| `--source-map-csv-out` | Ö1 | G8 |

---

## 6. Önerilmeyen şeyler (bilerek dışarıda bırakıldı)

- **`-x86` ya da herhangi bir 32 bit seçeneği:** S-666 emekliliği.
- **Tarihsel `--asm-only`, `--obj-only`, `--exe`, `--diag`, `--opt-report`, `-x` adları:** R2 06 §4 "alias icat edilmez" diyor. `-x` adını tasarımda `--x64-mode` için kullandım; bu tarihsel `-x` ile ilgisizdir ve R2 belgesiyle çakışıp çakışmadığını Mete onaylamalıdır.
- **`--pp`, `--preprocessor`:** R2 kararıyla kaldırıldı.
- **Birden çok kaynak dosyası (`uxb run a.uxb b.uxb`):** Kod tek kaynak varsayıyor (`TryGetSourcePath`). Çok dosya `INCLUDE` ve `IMPORT` ile çözülüyor; CLI'de ayrıca açmaya gerek yok.

---

## 7. Öncelik sırası (önerilen)

| Sıra | İş | Neden önce? |
|---|---|---|
| 1 | K3 (tek değer listesi) + K2 (tek tireli doğrulama) + K1 (kısa adlar) | Diğer her şey bunun üstüne kurulur. Sessiz hatayı ortadan kaldırır. |
| 2 | `-o` + K4 + K12 | En çok kullanılan ama etkisiz olan seçenekler |
| 3 | K5 `--target` (önce 6 test düzeltilir) | Testlerin anlamı sessizce değişmesin |
| 4 | Ö1 `map`, Ö3 `-D`, Ö4 `--time-passes`, Ö5 rapor | Kod hazır, iş küçük |
| 5 | K7 `chk`/`gate` ayrımı, K8 run-id, K11 Türkçe adlar | Davranış düzeltmesi |
| 6 | §2 araç zinciri seçenekleri + sabit CodeBlocks yolu | Taşınabilirlik |
| 7 | Ö2 `-O1` | Motor eşitliği ayrıca sınanmalı |
| 8 | §4 `fmt`, `doc`, `--strict`, `--stop-after`, `--dump` | Yeni kod yazılması gerekiyor |
