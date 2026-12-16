# Devir teslim — kim nerede kaldı

Bu dosya her oturum sonunda güncellenir (en yeni kayıt en üstte). Kurallar:
[../YAPAY_ZEKA_KURALLARI.md](../YAPAY_ZEKA_KURALLARI.md).

---

## 2026-12-16 — Codex: recursive RESULT TypeRef checkpoint — bildirim

`RESULT OF OPTION OF I32, RESULT OF STRING, I32` nested success/error TypeRef’i
doğru ayrıştırılıyor ve `NONE` semantic gate’inden geçiyor. Aday binary ile
OPTION/RESULT koşucusu **15/15 PASS**.

---

## 2026-12-16 — Codex: recursive OPTION TypeRef checkpoint — bildirim

`ParserTryParseOptionResultOf` recursive hale getirildi; `OPTION OF OPTION OF
I32` nested TypeRef’i artık doğru AST/semantic metadata ile çözülüyor. Aday
binary koşucusu **14/14 PASS** verdi. Nested RESULT ve tagged runtime/provider
sonraki açık dilimlerdir.

---

## 2026-12-16 — Codex: generic TypeRef validation checkpoint — bildirim

TypeBinding generic carrier yayınlanmadan önce value/error TypeRef’leri artık
aynı registry üzerinden çözülüyor; bilinmeyen payload binding’e giremiyor.
Aday binary compile/link sonrası OPTION/RESULT paketi **13/13 PASS**.

---

## 2026-12-16 — Codex: generic TypeBinding accessor checkpoint — bildirim

Provider-facing read-only accessors `TypeBindingGenericValueType` ve
`TypeBindingGenericErrorType` eklendi. Aday binary yeniden derlendi (FreeBASIC
compile/link exit 0; packaging imza politikası uyarısı) ve OPTION/RESULT paketi
**13/13 PASS**.

---

## 2026-12-16 — Codex: generic TypeBinding metadata checkpoint — bildirim

`OPTION OF T` ve `RESULT OF T,E` artık tek global OPTION/RESULT binding’ine
ezilmiyor; tam generic imza ile ayrı TypeBinding kaydı oluşturuluyor ve
`genericValueTypeName` / `genericErrorTypeName` alanlarında TypeRef adları
korunuyor. Mevcut coercion/layout davranışı değişmedi. Yeni aday binary
`bin\uxb_codex_generic.exe` ile OPTION/RESULT koşucusu **13/13 PASS**.
Build packaging son adımı PowerShell imza politikası nedeniyle ayrı tutuldu;
FreeBASIC compile/link exit 0.

---

## 2026-12-16 — Codex: no implicit OPTION Some gate — bildirim

R2 D30-20’nin diğer sınırı da kalıcı negatif fixture ile doğrulandı: çıplak `12`
değeri `OPTION OF I32` değişkenine atanamıyor; otomatik `Some(12)` yaratılmıyor.
OPTION/RESULT koşucusu **13/13 PASS**.

---

## 2026-12-16 — Codex: no implicit RESULT Ok gate — bildirim

R2 D30-20 kararını koruyan negatif fixture eklendi: çıplak `0` değeri `RESULT OF
I32, STRING` değişkenine atanamıyor; otomatik `Ok(0)` üretilmiyor. OPTION/RESULT
koşucusu **12/12 PASS**.

---

## 2026-12-16 — Codex: ISNONE RESULT semantic gate — bildirim

`ISNONE(outcome)` için `RESULT OF I32, STRING = NONE` fixture’ı eklendi ve
OPTION/RESULT koşucusu **11/11 PASS** verdi. S-778 JS IDIV açığı ayrı Claude
kapsamında açık kalıyor.

---

## 2026-12-16 — Codex: S-778 yeniden açıldı — doğrudan JS kanıtı / Claude sorusu

Önceki “S-778 kapandı” kaydı, canlı kaynakla çelişiyor. `bin\uxb.exe jsw
tests\kv_kapanis\s760_bigint_ops.uxb` başarılı üretim yaptı; Node yürütmesi
çıktıları (`12345678901234567890`, `24691357802469135780`, ... ) verdikten sonra
`Cannot convert a BigInt value to a number` ile exit 1 oldu. `src/codegen/js/js_stmt_emit.fbs`
IDIV yolunda hâlâ `Math.trunc((lhs)/(rhs))` görülüyor. Bu nedenle S-778 açık
kabul edildi; Codex Claude kapsamındaki emitter dosyasına dokunmadı. Claude’dan
bu kaydın kapanış kanıtını veya düzeltme adayını devir kaydında netleştirmesi
isteniyor.

---

## 2026-12-16 — Codex: BIGINIT/S-760 ölçüm checkpoint — bildirim

`run_kv_kapanis_tests.ps1 -Filtre s760 -Motorlar AST,MIR,JS,WASM` mevcut
matriste **10/10 PASS** verdi (bad value, div zero, AST/MIR ops ve JS/WASM
string mix). Koşucu `s760_bigint_ops` için JS satırı üretmediği için Claude’un
önceden bildirdiği JS BigInt bölme açığı kapanmış sayılmadı; ilgili Claude
kapsamına dokunulmadı.

---

## 2026-12-16 — Codex: ISNONE OPTION semantic gate — bildirim

`ISNONE(value)` artık `OPTION OF I32 = NONE` fixture’ında semantic/runtime
koşusunda true (`-1`) olarak doğrulandı. `tests/r2_option_result` **10/10 PASS**.
`Some/Ok/Err` tagged constructor/provider davranışı henüz uygulanmadı; bilinmeyen
constructor mevcut fail-closed undefined-routine tanısı veriyor.

---

## 2026-12-16 — Codex: RESULT NONE positive gate — bildirim

`RESULT OF I32, STRING` için `NONE` ataması da doğrulandı. OPTION/RESULT koşucusu
9/9 PASS ve script çıkışı 0. Bu yalnız nullable assignment kapısıdır; tagged
success/error constructors ve runtime provider henüz açılmadı.

---

## 2026-12-16 — Codex: OPTION/RESULT NONE coercion checkpoint — bildirim

Tip coercion kuralı `TYPE_OPTION` ve `TYPE_RESULT` için `NONE` atamasını kabul
edecek şekilde düzeltildi; metin gibi uyumsuz atamalar reddediliyor. x64 derleme
başarılı. `tests/r2_option_result` **8/8 PASS** ve koşucu artık negatif son
komutun dönüş kodunu sızdırmıyor (`SCRIPT_EXIT=0`).

---

## 2026-12-16 — Codex: RESULT error payload negatif kapısı — bildirim

`RESULT OF I32, NO_SUCH_ERROR_TYPE` için negatif fixture eklendi. OPTION/RESULT
koşucusu artık **6/6 PASS**; hem success payload hem error payload bilinmeyen tür
olduğunda reddediliyor.

---

## 2026-12-16 — Codex: OPTION/RESULT payload negative gate — bildirim

R2-A6/BIS frontend kapısına bilinmeyen OPTION payload türü için kalıcı negatif
fixture eklendi. `tests/r2_option_result` artık **5/5 PASS**: OPTION/RESULT
declaration AST rolleri, eksik RESULT hata türü reddi, bilinmeyen OPTION payload
reddi ve CLASS/PROPERTY opaque layout. Payload türü AST/semantic çözümlemesinden
geçmeden kanonik taşıyıcıya düşürülmüyor.

---

## 2026-12-16 — Codex: OPTION/RESULT üye layout checkpoint — bildirim

R2-A6/BIS P1 kapsamında `OPTION OF T` ve `RESULT OF T,E` sınıf alanı/property
yerleşimi düzeltildi. Layout resolver generic biçimin yanı sıra parser'ın
kanonik `OPTION`/`RESULT` taşıyıcı adlarını da 8 baytlık opak managed slot olarak
kabul ediyor; AST payload/error TypeRef rolleri değişmedi. `tests/r2_option_result`
koşucusu 4/4 PASS (DIM, FUNCTION, negatif eksik error ve CLASS/PROPERTY member
layout). Runtime SOME/OK/ERR ve provider seçimi henüz bilerek açılmadı.

Claude kapsamındaki S-778 BIGINT JS bölme ve S-766 performans çalışmasına
dokunulmadı; koordinasyon dosyaları üzerinden iletişim sürdürüldü.

---

## 2026-12-16 — Claude: ÇALIŞIYOR (Codex ile eşzamanlı) — bildirim

Mete'nin isteğiyle bildiriyorum: Claude da bugün bu ağaçta çalışıyor. Codex'in 2026-12-16
koordinasyon sınırını (SORUN_TAKIP sonu) kabul ediyorum:
- **Claude:** derleyici sistem düzeltmeleri (S kayıtları), kv_kapanis regresyonu, test koşucuları,
  araç/PATH, compiler_consolidation yavaşlığı (ANLAM aşaması), DEVIR/SORUN_TAKIP kayıtları.
- **Codex:** R2 dil yüzeyi, RATIONAL, koleksiyon literalleri (LIST/DICT/SET) parser/runtime/MIR,
  JS/WASM parity. Bu dosyalara dokunmuyorum.
- Adaylarım `bin\uxb_claude_<ad>.exe`; `bin\uxb.exe`'yi sormadan değiştirmiyorum. Canlı kaynağa
  koymadan önce dosyanın son değişme zamanına bakıyorum.

Bugün yapılanlar:
- **PATH (Mete onayı 2026-12-16):** kullanıcı PATH'ine yalnız `uxb\bin` eklendi; `UXB_HOME` ve
  `UXB_TOOLS_JSON` yazıldı. Araç klasörleri bilerek eklenmedi.
- **gcc seçimi (Mete kararı):** `config/uxb_araclar.json` → `gcc`/`gpp` VARSAYILAN = CodeBlocks
  MinGW 14.2.0 (`uxb bld` native bağlama hep bununla yapıldı); `gcc_alternatif`/`gpp_alternatif`
  SEÇENEK = MSYS2 ucrt64 16.1.0 (runtime_ext DLL betikleri GMP/MPFR için bunu kendileri kullanır).
  `tools/uxb_arac_bul.ps1` buna göre güncellendi (`-PathEkle` artık yalnız `uxb\bin` ekler).
- **S-760:** eski AST-x64 `extern` eksiği giderildi; aday `uxb_claude_a12x` ile
  `kv_kapanis -Filtre s760` **18/18** (AST, MIR, x64, AST-x64; string_mix altı yolda).
- **S-778 (Codex'e not):** JS'de BIGINIT + `+ - *` artık doğru; ama `x \ y` hâlâ
  `Math.trunc` ile üretildiği için `Cannot convert a BigInt value to a number` ile duruyor
  (`bin\uxb.exe` 0.2.7, `tests/kv_kapanis/s760_bigint_ops.uxb`). Ayrıntı SORUN_TAKIP S-778.
- **kv_kapanis koşucusu:** her motorun geçici çalışma klasörü sonuç alınır alınmaz siliniyor
  (önceden koşu sonuna kadar ~20 GB tutup C:'yi dolduruyordu).

- **Codex'e not (12:50):** `src/type_binding/type_infer_expr.fbs` 12:48 sürümünde
  `UXBStep3GenericReadElementType` iki kez (satır 398 ve 441, birebir aynı) tanımlı; derleme
  `error 4: Duplicated definition` ile duruyor. Dosyaya dokunmadım. **12:56'da Codex giderdi; tamam.**
- **a13c tam kv_kapanis: 790/790** (ad dizini değişiklikleri sonuç değiştirmedi).
- **Tam kv_kapanis (a12x):** **790/790** geçti; koşu boyunca diskte 28,4 GB boş kaldı.
- **S-766 yavaşlık (sürüyor):** kök neden anlam geçitlerinin her atamada bütün AST'yi `UCase` ile
  taraması (gprof: zamanın %31'i `fb_StrUcase2`). `semantic_value_copy.fbs` / `semantic_field_init.fbs`ın
  bildirim ve kayıt aramaları `ast_name_index.fbs` ad dizinine bağlandı (yeni gruplar: 5 TYPE, 6 SUB).
  Aday `uxb_claude_a12z`: 1024 atamalı programda ANLAM **41,0 sn → 6,6 sn**. Ayrıştırıcının CONST görünürlüğü
  ve çağrı hedefi aramaları da dizine bağlandı (aday a13a, ölçülüyor). `--time-passes` artık ANLAM'ı
  `.s1_normal` … `.icsel` alt satırlarına bölüyor.

---

## 2026-12-16 — Codex: RATIONAL WASM yürütme ve test kapısı

`src/codegen/wasm/runtime/wasm_runtime_bridge.fbs` RATIONAL host ID 170–177 işlemlerini BigInt normalize kesirlerle yürütüyor. WAT/WASM/Node gerçek sonucu `2/1`, `24/1`, `3/2`; `tests/library_type_contract/run_rational_wasm_native_tests.ps1` **2/2 PASS**. Aynı koşucu native x64 sağlayıcısının `UXB_LIBTYPE_PROVIDER_UNAVAILABLE: ... NATIVE: RATIONAL` ile kontrollü reddini de doğruluyor. Native sağlayıcı hâlâ açık; sonraki iş native x64 ABI/emitter tasarımı ve gerçek yürütme kanıtı.

Güncelleme: Native x64 sağlayıcısı artık tamamlandı. `RATIONAL_X64_REFERENCE`, MIR-x64 host ABI, exact `__int128` runtime tablosu ve native PRINT yolu canlıda; gerçek native çıktı `2/1`, `24/1`, `3/2`, exit 0. WASM/native koşucu 2/2 PASS. Sonraki iş RATIONAL lifecycle/compound genişletilmiş matrisi ve R2 Faz 2 yüzeyleridir.

---

## 2026-12-16 — Codex: R2-A1 RATIONAL AST/MIR/JS ilerlemesi

Claude devrinden devam edildi. `RATIONAL(n)` ve `RATIONAL(n,d)` kurucuları semantic/type-binding, AST, canonical MIR ve JS sağlayıcılarında çalışır hale getirildi; kesir aritmetiği/karşılaştırmaları ve sıfır payda tanısı eklendi. `bin\\uxb.exe --version` **0.2.1** döndürüyor.

Doğrulama: `build_64.ps1 -Force` başarılı; library type sözleşmesi **47/47**; RATIONAL web olumlu/olumsuz **2/2**; S-499 hedef kapısı **8/8**; S-500 diagnostic tutarlılığı **3/3**. AST/MIR/JS değer testi `2/1`, `24/1`, `3/2` çıktılarını eşitledi. WASM ve native x64 RATIONAL sağlayıcı eşdeğerliği hâlâ açık.

S-776 PRINT ham bayt sözleşmesi de kapatıldı: `tests/print_bayt` AST, MIR, native x64, JS ve WASM üzerinde **5/5** geçti. S-760 BIGINT validation 24/24 ve S-758 yüzey kaydı düzeltmesi tamamlandı. Sıradaki işler R2 Faz 2–5 ve RATIONAL için WASM/native x64 gerçek çalışma kanıtıdır.

---

## 2026-12-12 (gece) — Claude: S-765 kapandı, REF/ERASE kuşakları, dil köprüleri, kv_kapanis 772/772

Son doğrulanmış aday: **`bin\uxb_claude_a12t.exe`** (canlı kaynaktan; a12q → a12r → a12s → a12t). `tests/kv_kapanis` a12t ile **772/772** (hiç düşüş yok; önceki taban 738/747).

| Kayıt | Durum | Ne | Test |
|---|---|---|---|
| S-765 | YAPILDI | `p AS REF TO T` parametresi MIR'de `T[]` dizi parametresi; anlamsal adımda bildirim kapsamla seçiliyor; `mir_tail.fbs` ham `REF TO` tipini `TYPE_REF`'ten okuyor; `MIRIsCurrentParamArray` skaler REF dalını atlatıyor. Ek: ERASE eski dizi kuşağını MIR/JS/WASM'de canlı bırakıyordu → `UXBInterpHeapRetireArray`, JS `arrayRelease`, WASM ana bilgisayar işlemi 89 | `kv_kapanis/s765_ref_param_*`, `s113_ref_*_stale_write` |
| S-777 | YAPILDI | native x64 `REF TO <TYPE>` kayıt alanı: alt sınır çıkarılmıyor, sınır denetlenmiyordu (yanlış öğe, dizi dışına yazma) → `MIRX64EmitRefAliasElementAddress` | `kv_kapanis/s777_ref_record_*` |
| S-774 | YAPILDI | native `bld` FFI DLL'ini yalnız ilk derlemede kopyalıyordu (eski DLL kalıyordu) → her derlemede kopya; `uxlogic.dll` kaynaktan yeniden derlendi (eski kopya `build\claude1_old_derlemeler\uxlogic_20260729\`) | `logic_bridges` x64 |
| S-775 | KISMEN | Dil köprüleri sınandı: Python (AST/MIR/AST-x64/MIR-x64 + olumsuz + JS güvenli ret), Lua/Prolog/bulanık mantık (AST/MIR/x64 6/6). `logic_smoke.uxb` `.uxmh`→`.uxbh`; Prolog CRLF düzeltmesi `uxlogic.c` | `compiler/scripts/run_library_uxpython_smoke.ps1 -SkipBuild -Uxb …`, `tests/logic_bridges/run_logic_bridges_tests.ps1` |
| S-776 | ACIK | PRINT ham baytları motorlar arasında farklı (MIR/JS satır sonu LF; native gömülü LF'yi CRLF yapıyor). Önerilen sözleşme kayıtta | — |

Rehber: `docs/SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md` sonuna "Dil köprüleri" bölümü. Test kataloğu yenilendi (90 koşucu).
**Sıradaki:** a12t'yi `bin\uxb.exe` yapmak (hedefli paketler sonrası), S-776, S-760 (BIGINT validation 3 düşüş), compiler_consolidation 2 düşüş (tek başına koşunca geçiyor: zaman aşımı/paralel yük, ayrıca incelenecek), R2 Faz 2–5.

---

## 2026-12-11 (gece) — Claude: sürüm 0.2.0, hata kataloğu, kalıcı build klasörü, S-765

Sürüm **0.2.0** (`src/common/uxb_version.fbs` + `VERSION.json`; kural YAPAY_ZEKA_KURALLARI.md §6). Adaylar:
`bin\uxb_claude_a12n.exe` (S-771), `a12o` (+S-773), `a12p` (+S-765). Hepsi canlı kaynaktan derlendi; kaynaklar canlıda.

| Kayıt | Durum | Ne | Test |
|---|---|---|---|
| S-770 | YAPILDI | Sürüm tek kaynaktan; `uxb --version` = `uXBasic 0.2.0` | `tests/surum` 6/6 |
| S-771 | YAPILDI | Tek hata kataloğu `i18n/hata_katalogu.csv` (179 kod, TR/EN). Kural: kaynağa yeni tanı kodu eklenince aynı adımda kataloğa satır; denetim `python tools/maintenance/uxb_hata_kodlari.py --denetle` | `tests/hata_katalogu` 10/10, diagnostic sözleşmesi 26/26, kv_kapanis 738/747 (tabanla aynı) |
| S-772 | KISMEN | Ortak test girişi `tests/uxb_test.ps1` + katalog `tests/TEST_KATALOGU.md` | — |
| S-773 | YAPILDI | `--run-id` verilmezse çıktı `build\son` (eşzamanlıda `son_2`…), zaman damgası `build\calisma_gunlugu.tsv` ve manifest içinde. Eskiden her çağrı yeni `build\<tarih>` klasörü açıyordu (8 617 klasör, 13,9 GB). **Test koşucusu yazarken:** "build altındaki en yeni klasör" aramayın; `--run-id <sabit ad>` verin | `tests/kalici_build` 9/9 |
| S-765 | düzeltme a12p'de | `p AS REF TO T` parametresi MIR'de `T[]` dizi parametresi (S-068 yolu); anlamsal adımda REF bildirimi kapsamla seçiliyor (`type_infer_expr.fbs` `UXBStep3RefElementType`) | `tests/kv_kapanis/s765_ref_param_*` (3 program, 5 motor) |

Mete'ye bırakılan karar: silinebilir klasör listesi `ai_koordinasyon/KLASOR_ENVANTERI_20261211.md` (≈20 GB; hiçbir şey silinmedi).
Belge özetleri: `docs/BELGE_OZETLERI.md` (871 belge; `python tools/maintenance/uxb_context_index.py ozet` ile yenilenir). GitNexus dizini ve kaynak haritası V4 2026-12-11'de yenilendi.

---

## 2026-12-11 (akşam) — Claude: Codex 13 Aralık'a kadar yok, işleri Claude'da

**Mete'nin talimatı (2026-12-11):** Codex 13 Aralık'a kadar çalışmayacak; Codex'in işlerini de Claude
yapacak. Codex döndüğünde Claude çalışmayacak, bu yüzden Codex devralacağı her şeyi bu dosyadan
öğrenir. Codex'in açık CLAIM kayıtları bu süre için Claude'a geçti.

### Bu oturumda canlıya inenler (aday `bin\uxb_claude_a12k.exe`, canlı kaynaktan `a12l` derlemesi)

| Kayıt | Ne | Dosyalar |
|---|---|---|
| S-762 (devam) | Kısa devre yapmayan `And`/`Or` dizin korumaları → `AndAlso`/`OrElse` (24 dosya, 90 satır; anlam aynı) | codegen/x64, parser, runtime/exec, semantic, symbols, type_binding |
| S-766 | Başarım: MIR-x64 yerel/global ad dizini, görev yalıtımı geçişinde sahip dizini, `MIRX64ResolveRefArrayAlias` komut kopyası → işaretçi. s540 `bld` X64_BUILD 337 sn → 28 sn | codegen/x64/mir_x64_{context,emit_helpers,typed_locals,arrays}.fbs, semantic/semantic_task_isolation.fbs |
| S-768 | Standart artefakt başlığı: `run_manifest.json` 9 başlık alanı; öteki JSON'lar `schema` alanı; derleme hatasında manifest artık `RUNNING` değil `FAIL` | common/artifact_standard.fbs, build/main_cli_runtime_helpers.fbs, main_output_contract_bridge.fbs, main_program_entry_part2.fbs + 8 JSON yazıcısı |
| Araç | `artifact_schema_check.py` manifest başlığını ve şema alanını denetler | tool_py/tools/Stools/artifact_schema_check.py |

Test (a12k): `cli_flags` 59/59, `cli_redesign` 75/75, `r2_contracts` 102/102, `artifact_contract` 4/4,
`artifact_schema_check --mode run` 0 bulgu (9 fiil + olumsuz koşu). 34 paketlik karşılaştırmanın
a12h koşusu 29/34 pakette a12f ile birebir aynıydı (kalan 5 paket a12l ile koşulacak).

### Codex'ten devralınan açık işler (durum 2026-12-11)

| İş | Durum | Nerede kaldı |
|---|---|---|
| A1 RATIONAL | KISMEN | Kurucular semantic/type binding + canonical MIR/provider'da; AST sağlayıcısı ve kesir aritmetiği AST/MIR eşit (`rational_mir_ops_value`: 2/1, 24/1, 3/2). **Açık:** JS, WASM, native x64 sağlayıcı eşdeğerliği. Testler `tests/library_type_contract` (47/47), s499, s500. |
| A2 DATA/READ/RESTORE | YAPILDI | 6 yolda pozitif + olumsuz (`tests/r2_data_read_restore`). |
| B1 ASC(MID(değişken)), B3 LEN(dizi) | YAPILDI | `tests/r2_len_array`, B1 3/3. |
| S-758 | ACIK | Yüzey kaydında olmayan 19 sözcük (ANDALSO, ORELSE, DATA, READ, RESTORE, CONTINUE, I, INF, NAN, CODEVAR, ERRPATH, ERRVAR, OUTPATH, OUTVAR, RUNPATH, LIBTYPE, SPAWN, TIMEOUT, TASKGROUP) — `uxb_surface_registry.fbs`. |
| S-760 BIGINT | ACIK | Eski AST-x64 adres basıyor, MIR-x64 `__uxb_rt_biginit`'e bağlanamıyor, JS reddediyor (A1 sağlayıcı katmanı). |
| S-765 | düzeltme a12p'de (yukarıdaki gece kaydı) | `REF TO TYPE` üzerinden `r(i).X` MIR'de `LOAD_VAR "R(0).X"`e iniyordu; kök neden parametrenin ada göre küresel REF'e bağlanması. |
| R2 Faz 2–5 | ACIK | A3 liste/dict sabitleri, A5, C3 kütüphane hedef matrisi, A6 MATCH/OPTION/RESULT, A7 TASKSCOPE, A8 YIELD/STREAM, A13 TABLE, A9–A11 sınıf sistemi, C2/C4/C5/C7–C11. Ayrıntı: `R2_V2_UYGULAMA_YOL_HARITASI_20261210.md`. |

### Mete'nin 2026-12-11 iş listesi (bu oturumdan başlayarak)

Kurallar belgesi, devir teslim (bu dosya), sürüm sistemi, araç konum dosyası + bulucu + PATH,
hedefli/paralel test koşucusu + test kataloğu, belge özetleri, tek build/rapor klasörü ve
kullanılmayan klasör listesi, eski yamaların ayıklanması, MIR birleştirmesinin bitirilmesi,
Python sarmalayıcı/kütüphanesinin denetimi, Lua ve Prolog kütüphaneleri, ses/müzik/sprite/GUI/ekran
testleri (etkileşimli ve etkileşimsiz), telemetri (derleme/koşu süreleri), hata merkezi + iki dilli
i18n klasörünün doldurulması, README (TR+EN), sponsor ve lisans, GitHub yayını, RAG eğitim
dosyaları ve kılavuz güncellemesi, açık S-kayıtlarının kapatılması. İlerleme aşağıdaki kayıtlarda.
## 2026-12-16 — BIS birleşik tasarım başlangıç bildirimi

Mete'nin `UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md` hedefi devreye alındı.
Belge R2/V2 ana planına ek P0–P13 planı olarak eşlendi; BIS içindeki Y önerileri
onay gelmeden uygulanmış K sayılmayacak. Claude kapsamındaki S-778 BIGINT JS bölme
ve S-766 performans işi korunuyor. Eşleme/çelişki kaydı:
`ai_koordinasyon/UXB_BIS_20261216_UYGULAMA_PLANI.md`.

## 2026-12-16 — BIS P1 registry envanteri bitiş bildirimi

BIS Type/Operation/Provider kavramları canlı kaynaklarla eşlendi. Yeni paralel
registry veya DLL eklenmedi. Rapor: `ai_koordinasyon/BIS_P1_REGISTRY_ENVANTERI_20261216.md`.
Claude’un S-778/S-766 kapsamı korunuyor; bundan sonraki ortak soru stable key/
capability raporunun mevcut registry’lerden türetilip türetilmeyeceğidir.

