# uXBasic araç, derleme ve test kullanım rehberi

### 2026-12-07 S-122 WASM scalar BYREF

WASM B4 sözleşmesinde scalar `BYREF` değer-sonuç olarak çalışır; çağıranın
değişkeni güncellenir. `tests/wasm_model/neg_byref_refused.uxb` tarihsel ret
oracle'ından canlı pozitif çıktıya hizalandı. Model koşucusu taşıma boşluklarını
normalize eder; güncel kabul **57/57 PASS**.

## S-629/M7 AST-x64 CLASS REDIM — 7 Aralık 2026

Legacy AST-x64 codegen, semantic CLASS dizi lowering'ini dinamik descriptor
yoluna geçirir; gerçek TYPE/STRUCT inline kayıt reddi korunur. `oop_redim`
altı motorda **114/114 PASS**.

## S-579 Türkçe INCLUDE rolü — 7 Aralık 2026

Türkçe ad içeren gövdeli INCLUDE dosyaları `.uxb` olmalıdır; `.uxbh` yalnız
declaration header yüzeyidir. `tr16_dahil` altı gerçek motorda **6/6 PASS**.

## S-544 DECLARE kaynak rolü — 7 Aralık 2026

Gövdeli INCLUDE kaynakları `.uxb`, yalnız declaration yüzeyi taşıyan dosyalar
`.uxbh` olmalıdır. Windows wildcard koşucularında gerçek uzantı filtrelenir;
`declare_siki` güncel kabulü **180/180 PASS**.

## V2 kapanış koşucusu — 7 Aralık 2026

Windows süreç hostlarında `ArgumentList`/timeout farkları için ortak kontrollü
koşucu geri dönüşleri aktiftir. `kv_kapanis` doğrulama örnekleri: s301 JS **2/2**,
s623 kanal **12/12**, s540 uzun native/yorumlayıcı matrisi **6/6** PASS.

## R2 kütüphane header uzantısı — 7 Aralık 2026

Aktif library smoke kaynaklarında INCLUDE hedefleri `.uxmh` yerine R2 kanonik
`.uxbh` rolünü kullanır. `.uxmh` uzantısının doğrudan/INCLUDE negatif reddi
bilinçli olarak korunur. Örnek doğrulama: `run_uxgsl_smoke_tests.ps1 -Only
uxgsl_basic_root_bisection_smoke` **4/4 PASS**.

## S-564 MIR null class/interface parity — 7 Aralık 2026

Doğrulama fixture'ları: `null_interface_param.uxb`,
`null_object_compare.uxb`, `null_object_param_return.uxb`. Her fixture AST,
canonical-MIR, x64, AST-x64, JS ve WASM'da beklenen null çıktısını verdi:
**18/18 PASS**. Bu ölçüm, tüm OOP paketinin yerine geçen dar bir regresyon
kanıtıdır; geniş parity paketi ayrıca çalıştırılmalıdır.

## R2 structured diagnostic/catalog köprüsü — 7 Aralık 2026

Semantic normalizasyonlarda `UXB_IFF_ARGUMENT_COUNT` marker'ı structured
diagnostic kodu olarak korunur; structured JSON emission aktif TR/EN catalog
mesajını kullanır. Doğrulama:

`python tests/compiler_consolidation/run_diagnostic_contract_tests.py --compiler .\\bin\\uxb.exe --report reports/diagnostic_contract_r2_after.json --with-iff`

Beklenen sonuç **26/26 PASS**'tir (IFF negatifleri, custom catalog, parser
limitleri ve structured record sözleşmesi dahil).

## S-521 STRING bileşik atama kapısı — 7 Aralık 2026

`STRING += numeric` ifadesi artık semantic-step3 aşamasında
`UXB_MIXED_STRING_NUMERIC` ile açıkça reddedilir. Güncel adayla tüm hedefleri
çalıştırmak için:

`powershell -NoProfile -File tests/kv_kapanis/run_kv_kapanis_tests.ps1 -Uxb .\\bin\\uxb.exe -Filtre s521`

Beklenen sonuç AST, MIR, x64, AST-x64, JS ve WASM için **6/6 PASS**'tir.

## R2 D-036 float→integer pozitif/negatif testi — 7 Aralık 2026

`float_integer_casts.uxb` geçerli TRUNC ve hedef aralık içi dönüşümleri,
`float_integer_casts_negative.uxb` ise `I8(255.9)` aralık dışı dönüşümünü
ölçer. AST, MIR, x64 ve AST-x64 toplam **8/8 PASS**; negatif fixture’ın
beklenen sonucu 6106 `CONV_RANGE`’dir. Eski sessiz sarma beklentisi R2’de
geçerli değildir.

## Özel compiler FFI runtime stage — 7 Aralık 2026

Özel `-OutputPath` compiler yalnız `uxb.exe` olarak kopyalanmamalıdır. Temiz
çalışma dizininde AST/MIR FFI için `uxffi.dll` ve geçişli `libffi-*.dll`
bağımlılıklarını stage etmek üzere şu komut kullanılır:

`pwsh -NoProfile -ExecutionPolicy Bypass -File build_64.ps1 -OutputPath build/compilers/<aday>/uxb.exe -StageRuntimeOnly`

`ffi_optional_metadata` bu stage ile AST/MIR/x64/AST-x64 **4/4 PASS** verir.
Manifest `compiler_interpreter_runtime.json` ve DLL hashleri aday klasöründe
korunur.

## R2 S-061 PEEKQ unsigned — 6 Aralık 2026

`tests/r2_s061/peekq_unsigned.uxb` PEEKQ'nun U64 biçim sözleşmesini doğrular.
Güncel aday `build/compilers/codex_r2_peekq_u64_20261206/uxb.exe` ile AST,
MIR, MIR-x64 ve AST-x64 **4/4 PASS**; rapor
`build/reports/r2_s061_peekq_u64_native_20261206_v2/`. JS/WASM NATIVE çağrısını
bilinçli olarak reddeder.

## R2 S-092 F80 array payload — 7 Aralık 2026

F80 AST native-scalar dizileri 16 bayt hizalı hücre kullanır. `tests/abi_model`
güncel adayda **23/23 PASS**; `tests/r2_f80_storage` dört yerel motorda
**8/8 PASS** ile x87 payload ve `2.25` değerini doğrular. Indexed external-FP
adresi için dizi adımı 16, yük 10 bayt olarak uygulanır.

Bu belge, komut satırına hiç alışık olmayan bir kullanıcı için hazırlanmıştır.

## R2 S-424 — F80 MIR aritmetik ilerlemesi (7 Aralık 2026)

`tests/r2_s424/f80_arithmetic.uxb` ile AST, MIR, MIR-x64, AST-x64 ve JS
motorlarında `3.75` ve `3.375` çıktıları doğrulandı (**5/6 PASS**).
WASM backend extended-FP türünü henüz üretmediği için testte açık ret verir;
bu durum tam özellik kapanışı değildir. Rapor:
`build/reports/r2_s424_mir_20261207/`.

Güncel kapsam: F80 unary/INCDEC/compound semantik retleri kaldırıldı; AST-x64
`+=`/`*=` binary AST şekline normalize edildi. `tests/r2_s424` AST, MIR,
MIR-x64, AST-x64 ve JS yollarında **10/10 PASS** verdi
(`build/reports/r2_s424_final_direct_20261207/`). R2 motor matrisi F80/WASM
F80/WASM için `WASM_UNSUPPORTED` sözleşmesi tanımlar; üç WASM reddi bu nedenle negatif
capability sonucudur ve S-344/S-408 sağlayıcı işine aittir.
F80 unary negatifleme için `uxb_f80_neg` runtime ABI'si ve AST-x64 çağrı yolu
eklendi. `f80_unary.uxb` dahil toplam **15/15 PASS** sonucu
`build/reports/r2_s424_unary_20261207/` altındadır; aday
`build/compilers/codex_r2_s424_unary_20261207/uxb.exe` SHA-256
`06FFA208863B4180973CFB1D4E8F45D0C8F7F790B549F240B5B8D28812CC4645`.
Komutları uXBasic klasöründe PowerShell açarak çalıştırın.

Güncel çalışma kuralları: 31 Ekim 2026. Bu belge araç kullanımının ortak
başvurusudur; her koşu için yeni bir kullanım belgesi açılmaz. Sonuçlar
`reports/workspace_maintenance/` veya paketin sonuç klasöründe tutulur.

## R2 AST-x64 kayan radix literal — 6 Aralık 2026

`tests/r2_hex_float` altı motor parity koşusu `F64 = &HFF` ve 64-bit onaltılık sabiti AST, MIR, MIR-x64, AST-x64, JS ve WASM'da **6/6 PASS** doğrular. Aday `build/compilers/codex_r2_hex_float_astx64_20261206/uxb.exe`; rapor `build/reports/r2_hex_float_final_20261206/`.

## R2 S-086 sayısal dönüşüm — 6 Aralık 2026

`tests/r2_s086` fixture'ı `I32/I32` bölme, `CDBL`, `CSNG` ve `U64 -> F64`
dönüşümünü aynı oracle ile altı motorda **6/6 PASS** doğrular. Kanıt:
`build/reports/r2_s086_final_20261206/`.

## R2 S-091 F80 native link — 6 Aralık 2026

F80 kullanan native programlardan önce `cmd /c runtime_ext\fp80\build_fp80_dll.bat`
çalıştırılmalıdır. `tests/r2_s091/f80_print.uxb` AST/MIR/MIR-x64/AST-x64
yollarında `1.5` çıktısıyla doğrulandı; raporlar `build/reports/s091_probe*`.

## R2 S-077 numeric model — 6 Aralık 2026

`tests/numeric_model` beş fixture ile altı motorda **30/30 PASS** verdi.
Kanıt: `build/reports/r2_numeric_model_six_20261206/`.

## R2 VAL radix parity — 6 Aralık 2026

İzole güncel runtime ile `python tests/support/run_six_engine_parity.py --compiler build/compilers/codex_r2_wasm_collection_20261206/uxb.exe --suite tests/r2_val_radix --out build/reports/r2_val_radix_all_20261206` komutu `VALF64` radix önekleri için AST/MIR/MIR-x64/AST-x64/JS/WASM **6/6 PASS** verir. Runtime adayı `build/runtime/codex_r2_val_radix_20261206/uxb_runtime.dll` ve eş import kütüphanesidir.

## R2 AST-x64 collection iterator — 6 Aralık 2026

`python tests/support/run_six_engine_parity.py --compiler build/compilers/codex_r2_astx64_collection_v2_20261206/uxb.exe --suite tests/r2_collection_js --out build/reports/r2_collection_all_v2_20261206 --timeout 120` komutu LIST/DICT/SET statik iterator fixture'larını altı motorda **12/12 PASS** doğrular. Mutasyonlu snapshot/lifetime testleri ayrıca izlenir.

Güncel v3 adayında aynı paket `static_mutation.uxb` DO EACH mutasyon fixture'ı
ile **18/18 PASS** verir: `build/compilers/codex_r2_astx64_collection_v3_20261206/uxb.exe` ve `build/reports/r2_collection_full_v3_20261206/`. STATIC kaynak yazımı ortak semantic gate tarafından reddedilir.

## R2 dosya-rolü doğrulaması — 6 Aralık 2026

### İkinci dilim: başlık gövdesi ve kaynak kökeni

Bu dilimin adayı `build/compilers/codex_r2_header_v5_20261206/uxb.exe`,
SHA256 `eafbe9885ccb8097ec8c4d7f14903a578234d0af774cc75fd1fe8173aeb9cd2b`.
Ana `bin/uxb.exe` değiştirilmedi. Başlık/köken paketi 138/138 (48 gerçek
altı motor çalışması, 84 ret ve 6 köken kontrolü); kaynak haritası probu
426/426, byte okuyucu probu 15/15. Regresyon sonuçları ve kalan kapsam
`reports/r2_header_20261206/` içinde izlenir. Genel R2/S-492 açık kalır.

### R2 CLI source-kind/include-path/header-surface

Güncel aday `build/compilers/codex_r2_cli_surface_20261206/uxb.exe` ile:

```powershell
python tests/r2_cli_surface/run_tests.py build/compilers/codex_r2_cli_surface_20261206/uxb.exe
python tests/r2_header_policy/run_tests.py --compiler build/compilers/codex_r2_cli_surface_20261206/uxb.exe --out reports/r2_cli_surface_20261206/header_policy --runtime-dir bin
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/cli_flags/run_cli_flag_tests.ps1 -Uxb build/compilers/codex_r2_cli_surface_20261206/uxb.exe -TestRoot tests/cli_flags
```

`--source-kind auto|bas|uxb|uxbh|uxh` açık uzantı rolünü doğrular;
`--include-path` INCLUDE köklerini sıralı olarak ekler; `--emit-header-surface-json-out`
başlık bildiriminin gerçek `uxb.header_surface.v1` JSON yüzeyini üretir. Bu
dilimin ölçümü 6/6, 138/138 ve 59/59 PASS'tir; ürünün bütün R2 kapanışı değildir.

Başlıkta sınıf ileri bildirimi için gövdesiz biçim kullanılır:

```basic
' api.uxbh
CLASS OpaqueWidget
```

Bu bildirim `INCLUDE "api.uxbh"` ile altı motorda geçerlidir. `CLASS OpaqueWidget`
ardından `END CLASS` veya üye gövdesi yazmak header sözleşmesine aykırıdır ve
`UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED` ile reddedilir. Güncel doğrulama adayı
`build/compilers/codex_r2_class_forward_v2_20261206/uxb.exe` (SHA256
`0c4fd7a96072302740f04de8c69d11190a1c3379f45c208d4663154b1b6410ae`) ve
`python tests/r2_header_policy/run_tests.py --compiler build/compilers/codex_r2_class_forward_v2_20261206/uxb.exe --out reports/r2_header_policy_class_forward_v2_20261206 --runtime-dir bin`
komutuyla **156/156 PASS** üretir. Boş ve üyeli gövdeler ayrı negatif
fixture'larla kapsanır.

`uxb/` dizininden, yeni çıktı klasörüyle:

```powershell
python tests/r2_header_policy/run_tests.py --compiler build/compilers/codex_r2_header_v5_20261206/uxb.exe --out build/r2_header_yeni_kosu
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/run_all_model_tests.ps1 -Uxb build/compilers/codex_r2_header_v5_20261206/uxb.exe -Only r2_header_policy
```

`preprocessor_effects/run_effects.py` ile `preprocessor_unified/run_contract.py`
ürettiği programları ve yardımcı girdileri artık kendi `tests/.../generated/`
klasöründe tutar. Geçici CWD ve compiler çıktıları ayrıdır. Başarısız PP
kanıtına EXE/DLL kopyalanmaz. Kaynak dosyası gibi adlandırılması gerekmeyen
önişlenmiş test artifact'i `.txt` olarak saklanır. Eski bu-sohbet PP girdileri
değişmeden tests altına taşındı; özgün komut yollarının karşılığı
`reports/r2_header_20261206/source_relocation.json` içindedir.

PP effects aracı private compiler için `--runtime-dir <klasör>` kabul eder;
varsayılan `UXB_NATIVE_RUNTIME_DIR`, yoksa repo `bin/` dizinidir. Native
senaryolar DLL/import-library çiftini doğrular ve SHA kaydeder. Native
kontrol gerçek build ve execution exit0 ile tam çıktıyı birlikte gerektirir;
boşluklu EXE yolları korunur. Bu host/test seçeneği compiler dil komutu değildir.

PATH_ALIAS include testi yeni header sözleşmesine uyar: header PP tanımı
verir, ana kaynak `PRINT ANSWER` kullanır; beklenen genişletilmiş `PRINT 42`
aynıdır. Bir başlıkta serbest PRINT bekleyen eski fixture korunmuş ham FAIL'dir.

Bu dilimin doğrulanmış ayrı compiler'ı
`build/compilers/codex_r2_filetypes_v2_20261206/uxb.exe`;
ana `bin/uxb.exe` değiştirilmedi. Dosya-rolü paketi 212/212 (72 gerçek altı
motor yürütümü dahil), FB registry/import validator probu 36/36, seçili
CLI/output-isolation/PP regresyonu 151/151. Sonuçlar `reports/r2_20261206/`.
Genel R2/S-492 kapanışı değildir; header yan etki/köken politikası, eski
header göçü ve sınıf yaşam döngüsü dahil diğer R2/V2 dil yüzeyleri açıktır.

### R2 WASM radix metinleri — S-253

`HEX(n)`, `OCT(n)` ve `BIN(n)` artık WASM string-op tablosunda gerçek runtime
karşılıklarına sahiptir. Güncel aday `build/compilers/codex_r2_wasm_radix_20261206/uxb.exe`
(SHA256 `e254aab5261465e980fd76a9c2c9f72786f4a7fcc4f02a70c1345f034a347a52`)
ile doğrulama:

```powershell
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path bin).Path
python tests/r2_numeric_surface/run_tests.py `
  build/compilers/codex_r2_wasm_radix_20261206/uxb.exe `
  reports/r2_wasm_radix_20261206_v4
```

Beklenen sonuç **6/6 PASS** ve `FF`, `377`, `1010` çıktısıdır. Bu kabul I32
taşıyıcıyı kapsar; I64/U64 geniş radix gösterimi ayrı ölçülmelidir.

`uxb/` dizininden:

### WASM STATIC koleksiyon bağları — S-135

```powershell
python tests/r2_collection_wasm/run_tests.py `
  build/compilers/codex_r2_wasm_collection_20261206/uxb.exe `
  reports/r2_collection_wasm_20261206
```

Beklenen sonuç `WASM collection STATIC: PASS`; LIST/DICT/SET oluşturma,
ekleme, STATIC snapshot ve dictionary/set üye erişimi gerçek WASM/Node
yürütmesidir. Aday SHA256
`c88f0fa0bcaa5612ad248fbbc4dd610bf8276bb4347302d7043e5a5d0b20232e`.
AST-x64 collection ABI kapanışı bu komutun kapsamı değildir.
MIR-x64/native karşılığı aynı adayla `bld` üzerinden `5,6,a=1,7,9` çıktısını
vermiştir; AST-x64 emitter için ayrı geliştirme gerekir.

### JS STATIC koleksiyon bağları — S-135

```powershell
python tests/r2_collection_js/run_tests.py `
  build/compilers/codex_r2_js_collection_20261206/uxb.exe `
  reports/r2_collection_js_20261206
```

Beklenen sonuç `JS collection STATIC: PASS`; LIST/DICT/SET ve
`DICTKEYAT`/`DICTVALUEAT`/`SETMEMBERAT` gerçek JS/Node yürütmesidir. Aday
SHA256 `c8872518e3828bcd43ad62937ce726a674fbd2fdb226645f304b577d8ca860d6`.
Bu, x64/WASM koleksiyon parity kapanışı değildir.

### R2 FOR EACH STATIC — S-135

```powershell
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path bin).Path
python tests/r2_each_static/run_tests.py `
  build/compilers/codex_r2_each_static_20261206/uxb.exe `
  reports/r2_each_static_final_20261206
```

Beklenen sonuç **12/12 PASS**: statik dizi pozitif yürütmesi ve gövde içi
kaynak değişikliği negatif kapısı, AST/MIR/MIR-x64/AST-x64/JS/WASM. Aday
SHA256 `294f2034d985864d4519c6cfc875bb8cacbb1d90061a0522931c8f81d272600d`.
Bu alt kabul genel iterator/collection lifetime kapanışı değildir.
Normal iterator regresyonu için aynı adayla `tests/iterators/run_iterator_tests.ps1`
koşusu **44/44 PASS** vermiştir.

I64/U64 geniş taşıyıcılar için güncel aday:

```powershell
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path bin).Path
python tests/r2_numeric_surface/run_tests.py `
  build/compilers/codex_r2_wasm_radix64_20261206/uxb.exe `
  reports/r2_wasm_radix64_20261206
```

Beklenen sonuç **18/18 PASS** (`radix.uxb`, `radix_wide.uxb` ve
`radix_signed.uxb`, altı motor).
Aday SHA256 `5762936474df0659e8894a5ea60eb8db47a172f1cad67127c7121b731e17335b`.
Bu sonuç negatif/taşma sınırlarını veya genel R2/V2 kapanışını tek başına
kanıtlamaz.

```powershell
python tests/r2_file_types/run_tests.py --compiler build/compilers/codex_r2_filetypes_v2_20261206/uxb.exe --out build/r2_filetypes_yeni_kosu
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/run_all_model_tests.ps1 -Uxb build/compilers/codex_r2_filetypes_v2_20261206/uxb.exe -Only r2_file_types
python tools/maintenance/uxb_acceptance_inventory.py --output reports/r2_guncel_envanter --design-root doc/tasarim/UXB_20261201_TASARIM_FINAL_R2
```

İlk komutun çıktı klasörü önceden bulunmamalıdır. Test kaynakları
`tests/r2_file_types/generated/<koşu>/` altında kalır. Koşucu native runtime
DLL/import-library çiftini `--runtime-dir` ile seçer (varsayılan `bin/`);
hashlerini ve her gerçek çalışma çıkışını JSON'a kaydeder. Disposable program
ürünleri iş bitince kimlik kaydıyla kaldırılır; test kaynakları ve ham
FAIL/PASS kanıtı korunur.

Envanter aracı `--design-root` ile 374 korunmuş R2 kararını kimlik, kaynak
satırı ve SHA ile çıkarır. Bütün hedef hücreleri UNMEASURED başlar; kayıt
sayısı çalışan özellik veya tamamlanma yüzdesi değildir. Ortak rol kaynağı
`src/common/file_type_registry.fbs`; güncel ve tarihsel sözleşme ayrımı
`docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md` içindedir.

## Eğitim başvurusu genişletmesi — 6 Aralık 2026

Önceki eğitim belgesi korunup genişletildi:
`tekdosyaklsoru/egitim/bulut/KILAVUZ_BULUT_EGITIM.md`. Bekçi seçenekleri,
RAG hatları, modül/CLI ayrımı, parametre okuma, dil/API kaynakları,
test koşucuları, yama/geri alma ve Colab'a aktarım burada birlikte açıklanır.
Bu rehber araç komutlarının tek güncel başvurusudur; aşağıdaki otomatik
CLI dökümü aktif V4 tools/scripts programlarını da kapsar (`--rag-tools`).
Arşiv ve vendor kopyaları aktif araç sayılmaz.

```powershell
# uxb/ içinden; hazır SFT/model dosyalarını değiştirmeyen ek başvuru paketi:
python tools/maintenance/uxb_cloud_training.py --reference-only --inventory-dir reports/egitim_20261206 --reference-output tekdosyaklsoru/egitim/basvuru
```

Önce belge indeksi ve dil/araç envanteri yenilenmelidir; tam sıra eğitim
belgesindedir. `--reference-only` compiler/model çalıştırmaz. Diğer mod
`--compiler` istemeye devam eder. Çıktı `uxbasic_egitim_basvuru.zip` içinde
birleşik eğitim metni, API kataloğu, kaynaklı JSONL, SHA manifesti ve açık
kapsam raporudur. JSONL ham başvurudur; pozitif çalışan kod/SFT etiketi
taşımaz. Model amaçları taslak; eski tasarım/ölçüm tarihli kayıt olarak
korunur. `KAPSAM.json` açıklama eksiklerini gizlemez. Paket üretimi GPU
eğitimi veya RAG indeksinin tam güncelliği değildir.

## RAG ve tek dosya sistemi — günlük işletim

Güncelleme: 2 Kasım 2026. Bu bölüm çalışan yerel düzenin ortak kullanım başvurusudur. Aşağıdaki komutlar PowerShell içindir; bu bölümde yazılmaları onları çalıştırmaz. Dış sağlayıcı komutları ayrıca kullanıcı tarafından çalıştırılır.

### 1. Çalışma klasörleri ve ilk hazırlık

Her yeni PowerShell penceresinde önce bu bloğu çalıştırın. Sonraki örnekler bu değişkenleri kullanır; çalışma dizini UXBc köküdür.

```powershell
$UxBc = 'C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc'
$UxB = Join-Path $UxBc 'uxb'
$V4 = Join-Path $UxBc 'UxbRAG\UXB_HYBRID_RAG_V4_YORUMLU_JSON'
$Config = Join-Path $V4 'config.core.json'
$Compiler = Join-Path $UxB 'build\compilers\codex33\uxb.exe'
$Runtime = Join-Path $UxB 'build\runtime\codex7'
Set-Location -LiteralPath $UxBc
$env:PYTHONIOENCODING = 'utf-8'
```

`codex33/codex7` bu çalışmada kullanılan doğrulanmış adaydır. Yeni aday kabul edildiğinde bu iki yol güncellenir.

| Yer | İşlev |
|---|---|
| `$UxB` | Aktif derleyici, kütüphaneler, belgeler ve testler |
| `$V4` | Çalışan RAG araçları, ayarlar, ajan paketi ve vektör indeksi |
| `$UxB\tekdosyaklsoru` | Güncel paketler, modül kopyaları, analizler ve eğitim verisi |
| `$UxB\tekdosyaklsoru\paketler` | Kaynak kodun birleştirilmiş metin dosyaları |
| `$UxB\tekdosyaklsoru\kutuphane_paketleri` | Kütüphane başına kaynak paketleri, INDEX ve SHA-256 manifestleri |
| `$UxB\tekdosyaklsoru\harita_master_birlesik.txt` | Analizlerin birleşik raporu; kaynak kod paketinden farklıdır |
| `$UxB\tekdosyaklsoru\egitim\bulut` | Colab veri ZIP'i, defteri ve geri alınan adaptör |
| `$V4\ajan_paketi` | `rutinler.tsv`, modül amaçları, özetler ve soru-cevaplar |
| `$V4\index\chroma_db_core` | Çekirdek vektör veritabanı |
| `$UxB\reports\knowledge_watch` | Canlı bekçi durumu ve günlükleri |
| `$UxB\reports\knowledge_20261031` | Bu çalışmanın ölçümleri, ham cevapları ve kabul raporu |

Arşiv klasörleri aktif derleyici girdisi değildir. Güncel olan `tekdosyaklsoru` klasörüdür; aynı adlı eski ZIP'ler ayrı tarihli kopyalardır ve kendiliğinden yenilenmez.

### 2. Günlük en kısa kullanım: Ollama ve RAG

```powershell
ollama list
ollama ps
& "$V4\scripts\02_sor.bat"
```

`02_sor.bat` ve `34_core_sor.bat` aynı güncel çekirdek profili kullanır. Soru kutusuna örneğin `GenerateX64Code hangi kaynakta tanımlı?` yazılabilir.

Komut satırından tek soru:

```powershell
python "$V4\tools\uxb_hybrid_ask.py" --config "$Config" --q 'GenerateX64Code hangi kaynakta tanımlı?'
python "$V4\tools\uxb_hybrid_ask.py" --config "$Config" --q 'MIRX64EmitModule ne yapar? Kısa cevap ve kaynak etiketi ver.'
```

Yalnız bulunan bağlamı görmek için `--only-context` ekleyin. Bu seçenek cevap modelini çağırmaz; semantik arama yerel embedding modelini kullanabilir. Doğrudan modele, RAG kaynakları eklenmeden soru sormak için `ollama run uxb-coder` kullanılabilir.

Ollama bağlantısı yoksa uygulamayı açın. Uygulama hizmeti çalışmıyorsa ayrı bir pencerede `ollama serve` çalıştırılabilir; bu pencere açık kalır. Çalışan sunucunun yanına ikinci sunucu açılmaz.

Çalışan cevap modeli `uxb-coder`, embedding modeli `nomic-embed-text`tir. `config.core.json` günlük profilidir; `rag_pipeline_config.json` bu ayarlardan üretilen açıklayıcı tarif dosyasıdır. Çalışan araçların ana ayarı `config.core.json` olur.

### 3. Tek dosya klasörünü bütünüyle üretmek/güncellemek

Aynı çıktılara yazan bekçi çalışıyorsa önce aşağıdaki durdurma bölümünü kullanın. Bu komut dış yapay zekâya soru göndermez.

```powershell
$Kaynaklar = ('src','include','libsx','compiler','native','runtime_ext' | ForEach-Object { Join-Path $UxB $_ }) -join ';'
$Uzantilar = '.bas,.bi,.fb,.c,.cc,.cpp,.cxx,.fbs,.h,.hh,.hpp,.hxx,.inc,.js,.uxb,.uxmh'
python "$V4\tools\paketleyici3.py" -s 2048 -B -H -P -d "$Kaynaklar" -e "$Uzantilar" -A -j
```

`-s 2048`, paket başına 2 MiB (2.097.152 bayt) sınırıdır. `-B` (`--kutuphane-paketleri`), aynı sınırla kütüphaneleri `kutuphane_paketleri/<ad>/` altında ayrıca paketler: libsx wrapper'ları, include/modules bildirimleri ve runtime_ext C/C++ kaynakları aynı kütüphane adı altında bağlanır. Ortak native/runtime kaynakları kendi gruplarında durur. Bunlar analiz için kaynak metin paketleridir; DLL derleme işlemi yapılmaz.

`-H` canlı haritayı yeniler, `-P` ajan paketini kurar; `-A` dokuz analizi ve yerel eğitim JSONL hazırlığını çalıştırır. Paketler diskten geri okunarak kaynakla karşılaştırılır. Önceki uzantı listesinde eksik olan 128 `.hh` başlığı yeni listede kapsanır. 31 Ekim ölçümünde 8192 KB sınırıyla 1063 dosya iki pakete sığmıştı; bu tarihsel ölçümdür. Bütün seçilmiş kaynağı tek metinde istiyorsanız `-s 0` kullanılabilir. Boyut sınırı kaynak paketlerine uygulanır; analiz raporları tam olarak korunur.

Kısa eşdeğer komut: `python "$V4\tools\paketleyici3.py" -s 2048 -B -H -P -A -j`. Varsayılan kök ve uzantılar artık aynı kapsamı içerir. Otomatik bekçi de 2048 KB ve `-B` kullanır; `UXB_TEKDOSYA_KB` günlük zincir ayarı 2048'dir. `-k` verilmediğinde modüller bölünmez; sığmayan bir modül varsa program uyarır ve gereken sınırı bildirir.

Bu kapsam yukarıdaki altı kök ve uzantı listesidir. Birleştirilmiş kaynak metinleri `paketler`, ayrı kaynak metinleri `moduller`, analizler `kod_analiz/analiz/haritalar`, RAG dışa aktarımları `rag`, yerel eğitim dosyaları `egitim` altında bulunur.

### 4. RAG vektör indeksini yenilemek ve durumunu görmek

Kod araması canlı `rg` araması ve sembol/ajan haritasıyla yapılır. Vektörler çekirdek profilde `docs` ve `ai_koordinasyon` belgeleri içindir. Harita/paket üretmek ve vektör indekslemek ayrı işlerdir.

Bekçi durdurulmuşken elle16 yeni parça işlemek:

```powershell
python "$V4\tools\uxb_chroma_index.py" --config "$Config" --max-chunks 16
python "$V4\tools\uxb_index_status.py" --config "$Config"
Get-Content "$V4\index\file_manifest_core.json.progress.json"
```

Aynı indeks komutunu tekrar çalıştırmak kaldığı yerden sürdürür. Bütün kalan parçaları tek çalıştırmada işlemek için `--max-chunks 0` verilir; CPU'da uzun sürebilir. `scripts\31_core_indexle.bat` de bütçesiz tam artımlı yenileme başlatır. `partial` hata değildir; tam bitiş `complete` olarak kaydedilir. Eski genel belgelerdeki `06_temiz_index.bat` günlük yenileme komutu değildir; günlük akış mevcut indeksi silmeden sürer.

### 5. Bekçiyi başlatma, izleme ve durdurma

Bekçi kaynak değişimini izler; kaynak120 saniye sakinleşince paket/harita/analiz/eğitim verisini yeniler. `--compiler` verilirse yeni kaynak parmak izi için bulut veri paketini de hazırlar. Yeni GPU eğitimi yapmaz, dış sağlayıcı çağırmaz ve başka yapay zekâ oturumu açmaz. Yalnız belge değişikliğinde vektör yenilemesi yapılır; paketleme tetikleyicisi altı kaynak kökünün parmak izidir.

Ön planda çalıştırma:

```powershell
python "$UxB\tools\maintenance\uxb_knowledge_watch.py" --interval 60 --budget 16 --quiet 120 --compiler "$Compiler"
```

Tek bakım turu için aynı komuta `--once` eklenebilir. İşletim sistemi kilidi ikinci bekçiyi reddeder; `already running` mesajı mevcut bekçinin açık olduğunu gösterir.

Gizli arka plan penceresiyle başlatmak:

```powershell
$Zaman = Get-Date -Format 'yyyyMMdd_HHmmss'
$Log = Join-Path $UxB 'reports\knowledge_watch'
New-Item -ItemType Directory -Force -Path $Log | Out-Null
$Watch = Join-Path $UxB 'tools\maintenance\uxb_knowledge_watch.py'
$Argumanlar = @('-u', ('"'+$Watch+'"'), '--interval','60','--budget','16','--quiet','120','--compiler',('"'+$Compiler+'"'))
Start-Process -FilePath (Get-Command python).Source -ArgumentList $Argumanlar -WorkingDirectory $UxBc -WindowStyle Hidden -RedirectStandardOutput "$Log\watch_$Zaman.out.log" -RedirectStandardError "$Log\watch_$Zaman.err.log"
```

Bu başlangıç açık Windows oturumu içindir; bilgisayar yeniden açılınca bu komut tekrar çalıştırılır. Bu belge otomatik açılış görevi kurmaz. Eski6 Ekim rehberindeki OpenClaw/başlangıç bekçisi başka düzendir; onun açılış iddiası bu yerel bekçinin otomatik açıldığı anlamına gelmez.

Durumu görmek:

```powershell
$StatePath = Join-Path $UxB 'reports\knowledge_watch\state.json'
Get-Content $StatePath
Get-Content "$UxB\reports\knowledge_watch\mapping.log" -Tail 15
Get-Content "$UxB\reports\knowledge_watch\rag.log" -Tail 15
Get-Content "$UxB\reports\knowledge_watch\cloud.log" -Tail 15 -ErrorAction SilentlyContinue
```

`heartbeat` UTC'dir; Türkiye saati+3'tür. `mapping` harita üretimi, `cloud_training_data` eğitim paketi hazırlığı, `rag_indexing` vektörleme, `idle` tur tamamlandı, `waiting_for_source_quiet` kaynak sakinleşmesi demektir. `waiting_for_chat_idle`, cevap modeli Ollama'da yüklü olduğu için indekslemenin ertelendiğini gösterir; model varsayılan bekleme süresiyle boşalınca sürer. `failed` durumunda `error` ve ilgili günlük okunur. `cloud_snapshot_stale_files: []` izlenen bulut anlık görüntüsünde bayat dosya bulunmadığını gösterir.

Elle paketleme/indeksleme öncesi bekçiyi, boş turdayken durdurmak:

```powershell
$Durum = Get-Content $StatePath -Raw | ConvertFrom-Json
if ($Durum.phase -in @('idle','waiting_for_chat_idle','waiting_for_source_quiet')) {
    $Bekci = Get-CimInstance Win32_Process -Filter "ProcessId=$($Durum.pid)"
    if ($Bekci.CommandLine -like '*uxb_knowledge_watch.py*') {
        Stop-Process -Id $Durum.pid
    }
} else {
    Write-Host 'Bakım turu sürüyor; boş duruma geçince bu bloğu tekrar çalıştırın.'
}
```

PID'yi eski rapordan kopyalamayın; güncel `state.json` okunur. Ön plandaki bekçi boşken Ctrl+C ile de durdurulabilir. Elle işler tamamlanınca bekçi yeniden başlatılır.

### 6. Gemini ve diğer sağlayıcılarla haritayı doldurmak

Anahtar ve model ayarları proje dışında `C:\Users\mete\.uxb\api_anahtarlari.env` içindedir. Dosyayı yerelde düzenlemek için:

```powershell
notepad "$env:USERPROFILE\.uxb\api_anahtarlari.env"
```

Anahtar içeriklerini rapora veya sohbete kopyalamayın. Araçtaki sağlayıcı adları: `gemini`, `gemini2`, `chatgpt`, `claude`, `kimi`, `groq`, `omniroute`. Bunlar API erişimi kullanır; ilgili hesabın anahtarı, seçilen modeli ve kotası gerekir. Model seçimi `UXB_GEMINI_MODEL`, `UXB_CHATGPT_MODEL` gibi ayarlardadır; araçtaki varsayılan adın sağlayıcıda hâlen kullanılabildiği varsayılmaz.

Gönderim yapmadan kalan işleri saymak:

```powershell
python "$V4\tools\uxb_harita_doldur.py" --saglayici gemini --is hepsi --dry-run
```

Gemini'ye en fazla bir modül isteği göndermek:

```powershell
python "$V4\tools\uxb_harita_doldur.py" --saglayici gemini --is modul --max-istek 1 --max-dakika 5
python "$V4\tools\uxb_ajan_paketi.py"
```

Başka sağlayıcı için yalnız `--saglayici` değerini değiştirin. `--is amac` rutin amaçları, `modul` dosya özeti+SSS, `ek` tip/global/karar tablosu amaçları, `hepsi` bunların tamamıdır. `--path-filter 'uxb/src/codegen/x64'` gibi bir filtre kapsamı daraltır. Eksik/güncelliği bozulan önbellek işleri seçilir; uygun iş yoksa istek gönderilmez.

Birden fazla iş için sınırlandırılmış örnek:

```powershell
python "$V4\tools\uxb_harita_doldur.py" --saglayici gemini --is hepsi --max-istek 10 --max-dakika 10
```

`--saglayici zincir`, ayar dosyasındaki `UXB_ZINCIR` sırasını izler. Sağlayıcı kota/model/anahtar hatasında sıradakini dener; herkese aynı soruyu sorup karşılaştıran bir komut değildir. `--max-istek 0` çalıştırma sınırını kaldırır; ayar dosyasının günlük sınırı yine geçerlidir. `--max-dakika` döngü sınırıdır, sürmekte olan HTTP isteğini tam o saniyede kesmez.

Harita doldurucu kaynak modüllerin TAM metnini seçilen servise gönderir. Sonuçlar `$V4\ajan_paketi\*_onbellek.jsonl`, kota sayaçları `$V4\logs\kota_*.json` altındadır; açıklamalar model taslağıdır. Ajan paketi yenilenince sonuçlar görünür. Kod analizi/eğitim JSONL'ine de işlensin isteniyorsa3. bölümdeki yerel paketleme tekrar çalıştırılır.

`42_harita_doldur.bat` etkileşimli eski kısayoldur; sınırlandırılmış yukarıdaki komut günlük kullanım için daha açıktır. Yerel bekçi bunu kendiliğinden çalıştırmaz. 31 Ekim çalışmasında yalnız bir Gemini isteği tamamlandı; sürekli dış gönderim kurulmadı.

### 7. Kendi sorunuzu kaynak ekleyerek dış modellere sormak

Bu araç belge/kod incelemesine göre yapılandırılmış Türkçe JSON cevabı üretir. Kaynakta değişiklik yapmaz. Önce bir istek metni oluşturun:

```powershell
$Zaman = Get-Date -Format 'yyyyMMdd_HHmmss'
$Danisma = Join-Path $UxB "reports\dis_danis\$Zaman"
New-Item -ItemType Directory -Force -Path $Danisma | Out-Null
$Istek = Join-Path $Danisma 'istek.md'
'Ekli kaynakta MIRX64EmitModule yordamını incele. Görevini özetle; kanıtlanabilen hata veya tutarsızlık varsa dosya:satır ile göster. Kaynakta değişiklik yapma.' | Set-Content -LiteralPath $Istek -Encoding utf8
python "$UxB\tools\kitap\dis_danis.py" --istek "$Istek" --ek 'src/codegen/x64/mir_x64_codegen.fbs' --saglayici gemini --max-token 1500 --cikti "$Danisma\gemini.json"
```

`--ek` birden fazla verilebilir; göreli ek yolları `uxb` köküne göredir. İstek/çıktı yollarını yukarıdaki gibi mutlak kullanın. Dosya içerikleri satır numaralarıyla servise gönderilir. `--max-token` çıktı sınırıdır.

Yedek sağlayıcı sırası için `--saglayici 'gemini,chatgpt,claude,kimi'` verilebilir; ilk başarılı cevapta durur. Hepsinden ayrı cevap istiyorsanız:

```powershell
foreach ($Saglayici in @('gemini','chatgpt','claude','kimi')) {
    python "$UxB\tools\kitap\dis_danis.py" --istek "$Istek" --ek 'src/codegen/x64/mir_x64_codegen.fbs' --saglayici $Saglayici --max-token 1500 --cikti "$Danisma\$Saglayici.json"
}
```

Bu son blok dört sağlayıcıya ayrı istek girişimi yapar; tek sağlayıcı/tek istek komutu değildir. Başarı `durum: CEVAP_VAR`, başarısızlık nedeni `denemeler` alanında görülür. Ortak günlük kotalar harita doldurucuyla paylaşılır. Bu belgede örnek verilmesi sürekli gönderim açmaz.

### 8. Eğitim verisini yenilemek ve Colab'a vermek

Önce kaynaklar değiştiyse3. bölümü çalıştırın; sonra:

```powershell
python "$UxB\tools\maintenance\uxb_cloud_training.py" --compiler "$Compiler" --report-dir "$UxB\reports\knowledge_watch\cloud_training"
Get-Content "$UxB\tekdosyaklsoru\egitim\bulut\OZET.json"
```

Çıktı `$UxB\tekdosyaklsoru\egitim\bulut\egitim_bulut.zip` olur. Bu, GPU eğitimi değil; kaynak izleri, semantik kontroller ve ayrık train/valid kümeleriyle veri hazırlığıdır. 31 Ekim kabulü7695 eğitim/379 doğrulama,1192 program kontrolü/1089 geçer;103 ret veri dışı. Semantik kabul altı motorun çalışma kanıtı değildir.

Colab'a `uxb_egitim_bulut.ipynb` ile güncel `egitim_bulut.zip` verilir; GPU seçilir, hücreler sırayla çalıştırılır. `C:\Users\mete\Downloads\uxb_egitim_bulut.py`, Colab defterinin dışa aktarılmış Python sürümüdür; Windows günlük RAG başlatıcısı değildir. Eğitimden çıkan `uxb_adaptor.zip`, eğitimde kullanılan taban/revizyon ve `training_metrics.json` ile birlikte saklanır. Güncel veri ZIP'i hazırlamak eski adaptörü yeni kaynaklarla yeniden eğitmez.

### 9. Eğitilmiş modelin kaydı ve gerektiğinde yeniden birleştirilmesi

Şu an `uxb-coder` zaten kurulu. Kayıt bilgisini görmek veya mevcut doğrulanmış blobdan aynı tanımı tekrar kaydetmek:

```powershell
$Adaptor = Join-Path $UxB 'tekdosyaklsoru\egitim\bulut\adaptor_qwen3b_20261019'
ollama show uxb-coder --modelfile
# Gerektiğinde; FROM satırındaki doğrulanmış blobun mevcut olması gerekir:
ollama create uxb-coder -f "$Adaptor\Modelfile"
```

Mevcut445-adım Qwen2.5-Coder-3B adaptörünü yeniden birleştirmek için aşağıdaki blok kullanılabilir. Bu blok başka tabanlı yeni adaptöre olduğu gibi uygulanmaz; onun taban modeli/revizyonu önce eşleştirilir. Doğrudan LoRA aktarımı kurulu Ollama sürümünde desteklenmediği için birleşik GGUF kullanılır.

```powershell
$EgitimPython = Join-Path $env:USERPROFILE '.uxb\egitim_venv\Scripts\python.exe'
$Llama = Join-Path $UxB 'tools\third_party\llama_cpp_b12020'
$ModelIs = Join-Path $UxB ('build\knowledge_models\'+(Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -ItemType Directory -Force -Path $ModelIs | Out-Null
& $EgitimPython "$Llama\llama.cpp-b12020\convert_lora_to_gguf.py" --base "$Adaptor\base_config" --outfile "$ModelIs\adapter-f16.gguf" --outtype f16 "$Adaptor"
if ($LASTEXITCODE -ne 0) { throw 'Adaptör dönüşümü başarısız.' }
$Taban = Join-Path $env:USERPROFILE '.ollama\models\blobs\sha256-4a188102020e9c9530b687fd6400f775c45e90a0d7baafe65bd0a36963fbb7ba'
& "$Llama\uxb-export-lora.exe" "$Taban" "$ModelIs\adapter-f16.gguf" "$ModelIs\birlesik-f16.gguf"
if ($LASTEXITCODE -ne 0) { throw 'Model birleştirme başarısız.' }
& "$Llama\llama-quantize.exe" --leave-output-tensor --tensor-type 'token_embd.weight=q6_k' "$ModelIs\birlesik-f16.gguf" "$ModelIs\uxb-coder-q8.gguf" Q8_0 2
if ($LASTEXITCODE -ne 0) { throw 'Model sıkıştırma başarısız.' }
```

Her aşamanın çıkış kodu0 olmalıdır; hata varsa sonraki komuta geçilmez. Araç ve GGUF/Python ortamı bu bilgisayarda hazırlanmış durumdadır. Bu blok yalnız GGUF üretir; kaydetmek için mevcut `Modelfile` şablonunun bir kopyasında ilk `FROM` satırına yeni GGUF'nin tam yolu yazılır ve `ollama create` ile ayrı bir aday adı kullanılır. Ayrı aday kaydı için:

```powershell
$Aday = 'uxb-coder-aday-'+(Get-Date -Format 'yyyyMMdd_HHmmss')
$YeniTanim = Join-Path $ModelIs 'Modelfile'
$Tanim = @(Get-Content -LiteralPath "$Adaptor\Modelfile" -Encoding utf8)
$GgufYolu = (Join-Path $ModelIs 'uxb-coder-q8.gguf').Replace('\','/')
$Tanim[0] = 'FROM "'+$GgufYolu+'"'
$Tanim | Set-Content -LiteralPath $YeniTanim -Encoding utf8
ollama create $Aday -f "$YeniTanim"
if ($LASTEXITCODE -ne 0) { throw 'Ollama aday kaydı başarısız.' }
python "$UxB\tests\knowledge_pipeline\check_trained_model.py" --model $Aday --compiler "$Compiler" --runtime "$Runtime" --output "$UxB\reports\$Aday"
```

Özgün modeli ve adaptörü doğrulama bitene kadar koruyun. Dönüşüm birkaç GB geçici alan ve CPU süresi kullanır; kaynak belgelerle modelin gerekli runtime blobu silinmez.

### 10. Kabul testleri, sonuçlar ve diğer belgeler

```powershell
python -m unittest discover -s "$UxB\tests\knowledge_pipeline" -v
$Zaman = Get-Date -Format 'yyyyMMdd_HHmmss'
python "$UxB\tests\knowledge_pipeline\check_trained_model.py" --compiler "$Compiler" --runtime "$Runtime" --output "$UxB\reports\knowledge_model_$Zaman"
```

İlk komut RAG/bekçi sözleşmelerini test eder; son ölçüm13/13. İkinci komut modelden üç yeni program üretir ve mevcut altı motor koşucusunda çalıştırır; cevaplar, hashler ve süreç sonuçları saklanır. Yeni test kaynakları `uxb/tests/knowledge_pipeline/generated_<çıktı-klasörü-adı>` altındadır. İlk model kabulü12/18: toplama ve işlev tüm motorlarda geçti, döngü tümünde reddedildi. Model çıktısı derlenmeden doğru sayılmaz.

| Belge / kayıt | Konumu ve kapsamı |
|---|---|
| Bu güncel ortak rehber | `uxb/docs/SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md`, bu bölüm |
| Yapılan işin sonucu | `uxb/reports/knowledge_20261031/SONUC.md` |
| Sayısal kanıt ve model kimlikleri | Aynı klasörde `acceptance.json`, `model_acceptance`, günlükler |
| Bulut eğitim rehberi | `uxb/tekdosyaklsoru/egitim/bulut/KILAVUZ_BULUT_EGITIM.md` |
| Canlı durum | `uxb/reports/knowledge_watch/state.json`; PID değişebilir |
| Eski ayrıntılı hat rehberi | `UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/HATLAR_VE_MODUL_KULLANIM_KILAVUZU.md` |
| Ayar alanları | Aynı V4 klasöründe `CONFIG_REHBERI.md` |
| 6 Ekim tarihli anlatım | Aynı V4 klasöründe `GUNCEL_DURUM_VE_SADE_KILAVUZ_20261006.md`; tarihsel durum ve eski bekçi |
| Mimari yön bulma | `uxb/.claude/skills/uxb-harita/MIMARI.md` |
| Ortak karar/iş kayıtları | `uxb/ai_koordinasyon/DURUM.md`, `SORULAR_CEVAPLAR.md`, `KARAR_VE_GOREV_DEFTERI.md` |

Eski günlük zincir kaynağı `UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/eski_surumler/uxb_gunluk_zincir.py`, eski OpenClaw bekçisi `UXB_CONTROL_CENTER_V1_1/UXB_CONTROL_CENTER_V1_1/openclaw_uxb/uxb_harita_sonrasi.ps1` altındadır. Bunlar yukarıdaki yerel bakım bekçisinin başlatma komutu yerine kullanılmaz; tarihsel kaynaklar korunur.

## Kod grafı, anlamsal bellek ve kasa — günlük işletim (GitNexus, OpenViking, Obsidian, Zotero)

Güncelleme: 5 Kasım 2026. Bu bölüm, Claude'un uXBasic üzerinde verimli çalışması için kurulan yerel düzeni anlatır. Hepsi bu bilgisayarda çalışır: belge veya kod dış sağlayıcıya gönderilmez, Zotero veritabanına yazılmaz. Komutlar PowerShell içindir. Bölüm 1'deki `$UxB` değişkeni kullanılır.

| Araç | Ne işe yarar | Nerede | Durum (5 Kasım 2026) |
|---|---|---|---|
| GitNexus 1.4.5 | Kod grafı: çağıran/çağrılan (`context`), etki analizi (`impact`), anahtar sözcük sorgusu (`query`) | `$UxB\.gitnexus\`, kayıt `~\.gitnexus` | uxb: 1176 dosya, 12.457 sembol, 32.764 ilişki, commit `6b7436e`; 645 FreeBASIC dosyası ve 7.279 rutin dahil |
| OpenViking 0.2.6 | Koordinasyon ve tasarım belgelerinde anlamsal arama (`find`) ve tam eşleşme (`grep`) | sunucu `http://localhost:1933`, çalışma alanı `C:\Users\mete\openviking_workspace_uxb` | 551 belge, 5.514 parça, 0 hata |
| Obsidian kasası | Mete-Beyin notları, kaynak kayıtları, Codex analizleri | `C:\Users\mete\Downloads\mete-beyin` | Zotero aynası 1 kayıt |
| Zotero köprüsü | Zotero → kasa, salt okunur aktarım | kasada `80-Sistem\Betikler\zotero_bridge.py`, yerel API `127.0.0.1:23119` | 5 Kasım'da çalıştı |
| Claude Code MCP | GitNexus araçlarını yeni oturumlara bağlar | `claude mcp list` | `gitnexus` ve `ruflo` bağlı; `omniroute` bağlanamıyor (sunucu kapalı, `OMNIROUTE_API_KEY` tanımsız) |

### GitNexus: indeksi doğru yöntemle kurmak

Düz `gitnexus analyze` bu depoda **kullanılmaz**. GitNexus 1.4.5'in FreeBASIC dilbilgisi yoktur; düz çözümleme `.fbs` rutinlerini (7.279) görmez ve ayrıca `uxb\AGENTS.md` ile `uxb\CLAUDE.md` dosyalarını üretip Codex'in yönergelerini değiştirir. Doğru araç `tools\maintenance\uxb_gitnexus_index.mjs`: yerel kaynaktan FreeBASIC rutinlerini, `#include` bağlarını ve sözcüksel çağrı adaylarını (güven 0,8 tek eşleşme / 0,4 belirsiz; BYREF, makro ve dinamik çağrı çözülmez) grafa ekler, ajan yapılandırmasına dokunmaz. Araç mevcut indeksi ezmeyi bilerek reddeder; yenilemek için önce eskisi kenara alınır:

```powershell
$GN = 'C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\ai-stack\gitnexus-runtime\node_modules\gitnexus'
$Yedek = Join-Path $env:TEMP ('gitnexus_yedek_' + (Get-Date -Format yyyyMMdd_HHmmss))
New-Item -ItemType Directory -Force $Yedek | Out-Null
Move-Item "$UxB\.gitnexus\lbug" "$Yedek\lbug"
Move-Item "$UxB\.gitnexus\meta.json" "$Yedek\meta.json"
node "$UxB\tools\maintenance\uxb_gitnexus_index.mjs" --runtime $GN
node "$UxB\tools\maintenance\uxb_gitnexus_index.mjs" --runtime $GN --register-only
gitnexus status
```

Yaklaşık 1 dakika sürer. `.gitnexusignore` kapsamı `src`, `compiler`, `libsx`, `runtime_ext` ve `native\uxb_runtime` ile sınırlar; `tools`, `tests`, `xtestx`, `include`, `docs`, `ai_koordinasyon`, `tekdosyaklsoru`, `reports`, `build`, `bin` ve `_retired` kapsam dışıdır (bu yüzden test ve araç dosyaları grafta görünmez, onlar için `rg` kullanılır). Sorgular iki depo kayıtlı olduğundan `-r uxb` ister:

```powershell
gitnexus context X64EmitDimStmt -r uxb      # çağıranlar, çağrılanlar, süreçler
gitnexus impact  X64EmitDimStmt -r uxb      # değiştirirsem neyi etkiler, risk düzeyi
gitnexus query "STRING owner release epilog" -r uxb
gitnexus status                              # indeks güncel mi (commit karşılaştırır)
```

`query` anahtar sözcük (BM25) aramasıdır; gömme kapalıdır. `impact` yalnızca sözcüksel çağrıları izler; BYREF ile veya makro içinden yapılan çağrılar görünmeyebilir, sonuç kaynak okumasıyla doğrulanır. Claude Code'a bağlamak için (bir kez, yerel kapsam, yalnızca bu çalışma klasörü):

```powershell
claude mcp add --scope local gitnexus -- cmd /c gitnexus mcp
claude mcp list
```

### OpenViking: yerel anlamsal arama

Yapılandırma `~\.openviking\ov.conf` içindedir: gömme sağlayıcısı yerel Ollama (`http://localhost:11434/v1`), model `all-minilm` (384 boyut). Özgün OpenAI yapılandırmasındaki anahtar `SET_ME` yer tutucusuydu; yapılandırma ve istemci ayarı değiştirilmeden önce `ov.conf.yedek_20261105` ve `ovcli.conf.yedek_20261105` olarak saklandı. Model seçimi ölçüme dayanır (sunucu durmuşken, 20 parça × 600 karakter): `nomic-embed-text` 1,0 parça/sn, `all-minilm` 9,2 parça/sn; CPU'da `nomic` ile 5.514 parça yaklaşık 90 dakika, `all-minilm` ile yaklaşık 10 dakika sürer. Özetleme (VLM) bilerek kapalıdır: `qwen2.5:3b` ile 12 KB'lık tek belge 9,5 dakika sürdü; `ov.conf` içinde `vlm` bölümü yoktur, `.abstract.md` ve `.overview.md` içerikleri boş veya varsayılandır. Arama kalitesi belge içeriğinin gömmesine dayanır; Türkçe için sınırlıdır, kesin terimlerde `grep` veya `uxb_context_index.py` kullanılır.

```powershell
# Sunucu (ayrı pencerede açık kalır; otomatik başlamaz)
& 'C:\Users\mete\anaconda3\Scripts\openviking-server.exe' --config "$env:USERPROFILE\.openviking\ov.conf"
ov health
ov observer queue                                   # gömme kuyruğu: Pending 0 ise bitti
ov find '"S-722 DIM STRING tüketicisi"' -n 5        # anlamsal arama
ov grep -u viking://resources/uxb_ai_koordinasyon -i 'S-722'   # tam eşleşme
ov tree viking://resources/kasa_uxb_tasarimlar
```

Eklenen kaynaklar: `uxb_ai_koordinasyon` (`ai_koordinasyon\*.md`), `uxb_docs_tasarim` (`docs\tasarim`), `kasa_uxb_tasarimlar` (kasa `10-Projeler\uxbasic\40-Tasarimlar`), `kasa_uxb_rehber` (`00-Rehber`), `kasa_calisma_kaydi`. Yeni belge eklemek:

```powershell
ov add-resource "$UxB\ai_koordinasyon" --to viking://resources/uxb_ai_koordinasyon_20261110 --reason=uxb_guncelleme --include "*.md"
ov wait --timeout 900
```

Kurallar: `--to` mevcut bir adresi kabul etmez; değişen klasörü yenilemek için yeni adla eklenir veya eski kaynak kullanıcı terminalinden `ov rm -r` ile kaldırılır (Claude oturumlarında silme komutları engellidir). Boşluk içeren değerler, `ov.exe` komut satırını kendisi ayırdığı için `'"iki sözcük"'` biçiminde çift tırnakla verilir; `--reason` için tek sözcük kullanılır. Gömme boyutunu veya modeli değiştirmek çalışma alanını geçersiz kılar (`Dense vector dimension mismatch`); boş bir `storage.workspace` yoluna geçilir. Sunucuyu kapatmak: `Get-Process openviking-server | Stop-Process`. Ollama sürecinin önceliği `BelowNormal` yapıldı, derleme ve testlerin zaman aşımına uğramaması için ağır gömme işleri bu önceliğin altında yürütülür.

### Obsidian kasası ve Zotero

Kasa haritası `KASA-HARITASI.md`, uXBasic girişi `10-Projeler\uxbasic\INDEX.md`, çalışma günlüğü `80-Sistem\CALISMA-KAYDI.md` dosyasındadır. `61-Kaynak-Kayitlari` ve `62-Zotero-Sync` otomatik aynadır, elle veya yapay zekâyla düzenlenmez. Zotero'dan kasaya aktarım salt okunurdur (yalnızca `GET`, yalnızca `127.0.0.1`):

```powershell
Start-Process 'C:\Program Files\Zotero\zotero.exe'     # açık değilse; yerel API 23119 portunda açılır
python -I 'C:\Users\mete\Downloads\mete-beyin\80-Sistem\Betikler\zotero_bridge.py'
Get-Content 'C:\Users\mete\Downloads\mete-beyin\80-Sistem\SENKRONIZASYON-DURUMU.md'
```

Zotero kapalıysa betik `WinError 10061` ile durur ve son başarılı kopyaları korur. Koleksiyon adı `zotero_bridge.json` içindedir (`Mete-Beyin-Test`, 5 Kasım'da 1 kayıt). Zotero bulut eşitlemesi ve Obsidian Sync bu aktarımla doğrulanmış olmaz.

### Tek dosya klasörü ve bağlam indeksi

`tekdosyaklsoru` görüntüsü 2 Kasım 01:38'e aittir; o tarihten sonra `src` altında 24, `native` altında 2 kaynak dosya değişti. Bekçi (`uxb_knowledge_watch.py`) 5 Kasım'da çalışmıyordu. Kod haritası olarak kullanılırken bu fark akılda tutulur; güncel kaynak için GitNexus (canlı) veya `rg` tercih edilir. Yenilemek isteyen, Codex'in kaynak düzenlemesi durduğunda bölüm 3'ün komutunu çalıştırır. Belge arama için `python tools\maintenance\uxb_context_index.py search "sorgu" --chars 4000`, belge güncellemesinden sonra `... build` kullanılır.

## 0. Komut penceresi ve `.uxcli` dosyası

`uxb.cmd` dosyasına çift tıklamak komut yazılabilen bir Windows komut
penceresi açar; `exit` ile kapanır. PowerShell'de aynı başlatıcıya seçenek
verilebilir. `UXB_EXE` ortam değişkeniyle özel bir aday seçilmediyse
son doğrulanmış özel aday `build/compilers/codex33/uxb.exe` kullanılır; kaynak ve sürüm kanıtı `reports/workspace_maintenance/current_acceptance.json` içindedir;
bu aday yoksa `bin/uxb.exe` seçilir. Eşleşen private runtime
`build/runtime/codex7` olur; `UXB_NATIVE_RUNTIME_DIR` açıkça verilmişse
başlatıcı onu korur. Claude'un ortak `bin` kurulumunun üzerine yazılmaz.
Komutlara verilen göreli yollar çağrılan klasöre
göredir; başlatıcı bu yolları sessizce değiştirmez.

```powershell
.\uxb.cmd --help
.\uxb.cmd "@tests/options/run.uxcli"
.\uxb.cmd tests/options/run.uxcli
```

`.uxcli`, tek bir compiler çağrısının argüman dosyasıdır; ayrı ayrı
komutları çalıştıran bir shell dili değildir. Örneğin:

```text
# tests/options/run.uxcli
run
tests/options/response_source.uxb
--interpreter-backend MIR
--max-steps 1000
```

Boşlukla ayrılan argümanlar ve satır sonları eşdeğerdir; boşluklu bir yol
çift tırnak içine alınır. `#` tırnak dışında yorum başlatır. İç içe
`@dosya.uxcli` çağrısı en çok 8 düzeydir; yollar çalışma klasörüne göredir.
Eksik dosya, kapanmamış tırnak ve aşırı iç içelik açık CLI hatasıdır.
S-325 düzeltmesinin önce/sonra ölçümleri `reports/workspace_maintenance/cli_response*.log`
altındadır. Bu ölçüm eski dağıtım ikililerinin de düzeldiği anlamına gelmez.

## 0.1 Dosya yerleşimi ve çalışma sınırları

| İçerik | Yer ve kural |
|---|---|
| Compiler kaynakları | `src/`; giriş `src/wrappers/uxb_main_wrapper.bas`, kancalar `src/hooks/`; `src/compiler` oluşturulmaz |
| Yeni ve üretilen test kaynakları | `tests/<paket>/` veya `xtestx/`; örnek programı rapora veya köke yazma |
| Ortak compiler / CLI adayı | `bin/uxb.exe` ortak kurulumdur; bu tur üzerine yazılmaz. `uxb.cmd` yukarıda belirtilen doğrulanmış özel adayı seçer; `UXB_EXE` ile değiştirilebilir |
| Özel compiler adayı | `build/compilers/<oturum>/`; `build_64.ps1 -OutputPath` ile ayrı hedef |
| Özel runtime | `build/runtime/<oturum>/`; DLL, import library ve gerekli bağımlılıklar birlikte; `UXB_NATIVE_RUNTIME_DIR` ile seçilir |
| Geçici program/derleme çıktısı | Koşucunun `--temp-builds` ya da geçici `--out-root` alanı; iş bitince kaldırılır |
| Sonuç kanıtı | `reports/` veya `test_results/`: komut, çıkış, stdout/stderr, kimlik/hash ve ölçüm; çoğaltılmış EXE/DLL deposu değildir |
| Gerekli benzersiz eski ikililer | `build/compilers/retained/` veya `build/artifacts/`; taşıma/silme haritası `reports/workspace_maintenance/binary_*.json*` |

Claude ve Codex güncel CLAIM/dosya değişikliklerini okuyup ayrı hedefler
kullanır. Birbirinin sürecini durdurmaz. Yeni aday gerekli testlerle
doğrulandıktan sonra kullanımda olmayan eski kendi compiler çıktısı
kaldırılır. Son doğrulanmış aday ve gerekli çalışma zamanı korunur.
Kaynaklar, test kaynakları, belgeler, rapor kanıtları ve RAG silinmez.

Önce aşağıdaki mevcut aracı kullan; eksikse onu genişlet. Kaynak yamalarını
geçici Python/PowerShell kod üreticisiyle yazdırma: ilgili FreeBASIC, C/C++
veya Python dosyasını doğrudan düzenle. Betik envanteri CLI bildirimlerini
kaynaktan okur; araçların çalıştığına dair kanıt değildir.

## 0.2 Okunan ve bu iş akışında kullanılacak araçlar

S-030 gerçek kabulü için `tests/turkce_ad/run_tests.py` mevcut görev
paketlerini de okuyabilir. `--test-root tests/task_sync` veya
`tests/task_model`; `--uxb`, `--native-runtime-dir`, `--output` açıkça
verilir. `--jobs 1 --timeout 300`, uzun yorumlayıcı döngülerini başka
ağır paketlerle aynı anda koşturmadan ölçer. Varsayılan süreç bütçesi90
saniyedir; zaman aşımı yine FAIL'dir. `--resume` yalnız aynı EXE/DLL ve
test kimliğiyle geçen hücreleri kullanır, başarısız denemeyi saklayıp yeniden
çalıştırır. Süre bütçesini artırmak kendi başına compiler düzeltmesi değildir.
`expected/<test>.directories.txt` yalnız izole çalışma alanı altında gereken
dizinleri açar; `.stdin.txt` gerçek girdi verir; kısmi `.engines.txt` motor
beklentisini ezer. JSON fixture'ında `environment: {"UXB_TASK_WORKERS":"1"}`
tek işçide iç içe görev kanıtını sabitler. `new_console: true` yalnız native programı gerçek fakat gizli Windows konsoluyla başlatır; ekran tamponu ve tuş kuyruğu sınanabilir. `--timeout` aşımında kısmi stdout/stderr saklanır, sonuç yine FAIL olur. Normal testler süreç çıkışı0 ve
beklenen çıktıyı birlikte gerektirir; beklenen hata süreç başarısı sayılmaz.
Geçici EXE/DLL/assembly varsayılan olarak kaldırılır; ham sonuç/hash saklanır.

| Araç | İşlev ve çağrı |
|---|---|
| `tools/maintenance/uxb_context_index.py` | Belgelerde bölüm arar: `search "S-030" --chars 4000`; belge güncellenince `build`. Word sahiplik kilitleri (~$) belge sayılmaz. Okunamayan gerçek DOCX dosya/hash/hata ile `reports/context_index/document_errors.json` içinde raporlanır; arama uyarıyı da gösterir. Anlamsal doğrulama yapmaz. |
| `tools/maintenance/uxb_coordination_inventory.py` | S kayıt/durum/G eşlemesini çıkarır: `--output reports/coordination_status`. Kayıt durumu çalışan özellik kanıtı değildir. |
| `tools/maintenance/uxb_acceptance_inventory.py` | Varsayılan: anahtar/builtin/dispatch/deklarasyon kaydı; kabul hücreleri UNMEASURED. `--tools`: betik kaynaklarını okuyup bu rehberin aşağıdaki dökümünü ve `tools.json` dosyasını yeniler. `--output`, `--guide` ile yer seçilir. |
| `06_Clean_Release_Runner_Products.ps1` | Eski ürün modu: release_runner alanını bütünüyle kaldırma (`-Force`); bu turun temizliği bu modu kullanmaz. `-Root . -Binaries`: ikili envanteri; `-Binaries -Force`: hash ile aynı gereksiz kopyaları kaldırır, benzersizleri doğru build klasörüne taşır. `-Keep` açık koruma listesidir; verilirse varsayılan listeyi değiştirir, gerekli runtime/host yollarını da listeye katın. Çalışan/yeni/korunan compiler ve DLL dosyaları korunur. Önce envanter incelenir. |
| `tools/maintenance/archive_freebasic_c_output.py` | Kaynak ağacındaki generated `main.c` veya büyük C çıktısını `build/generated/freebasic_c` altına taşır. `--root .` önizlemedir, `--apply` uygular; hashli manifest bırakır. Elle yazılmış C'yi genel temizlik diye silmez. |
| `tools/maintenance/uxb_dead_code_scan.py` | Tohum dosyadan başlayıp yalnız ölü koda bağlı dosyaları sembol düzeyinde çağrı grafiğiyle bulur (dosyaya yazmaz): `--seed src/backend/backend_pipeline.fbs` (tekrarlanır), `--root`, `--src`, `--also tests compiler tools`, `--skip PARÇA` (arşiv yama klasörleri), `--json YOL`. Rapor: ölü küme, canlı kalanlar ve nedenleri, include edenler, dolaylı include tehlikesi, include SIRASI uyarısı, betik adları. Çıkış 1 = ölü kümenin bir adı canlı kodda kullanılıyor. Ad temellidir (makro ile üretilen ad bulunamaz) ve `#include once` ilk yüklenme konumunu değiştirebilir: taşımadan sonra derleme ve tam regresyonla doğrulayın (S-688'de `backend_step6` kaldırılınca WASM/JS/x64 dosyaları bu yüzden bir kez kırıldı). |
| `tools/claude/uxb_build.ps1` | Claude adayı için mevcut FreeBASIC koşucusu: `-Name <ad> [-SourceRoot <dondurulmuş-kök>]`. Ana compiler adı korunur; eski snapshot yerleşimi için fallback vardır. Yeni kaynak wrapper yolu `src/wrappers` olur. |
| `tools/claude/uxb_run3.ps1` | `-File <tests/...uxb> [-Uxb <compiler>] [-Legacy] [-NativeRepeat N] [-Workers N]`: AST/MIR ve gerçek native çıktılarını yan yana verir; geçici native çıktıyı kaldırır. Bu çıktı tam test kabulünün yerine geçmez. |
| `tools/claude/uxb_regression.ps1` | `-Uxb <compiler> [-Only paket1,paket2]`: mevcut model paketlerini çağırır; başarısız kontroller ve özet yazar. |
| `tests/run_all_model_tests.ps1` | Kayıtlı paketleri çağırır: `-Uxb`, `-Only`, `-Cases`, `-ReportPath`; Only paketleri, Cases paketin mevcut vaka filtresini seçer. `-Only uxgsl -Cases full_abi` örneğinde dört motor sınanır. Native terminalde virgülle liste kabul edilir. Filtresi olmayan pakete Cases vermek veya bilinmeyen paket açık hatadır. Varsayılan geçici çıktı temizliği; `-KeepBuildFolders` yalnız özel tanı içindir. |
| `tests/turkce_ad/run_tests.py` | Altı motorun ortak program koşucusu: `--uxb`, `--test-root`, `--output`, `--only`, `--engines`, `--jobs 1..8`, `--resume`, `--resume-sha256`, `--native-runtime-dir`, `--temp-builds` (varsayılan), `--keep-builds` (geçici seçeneğiyle karşılıklı dışlayan tanı seçeneği). `cases.json` veya expected dosyalarını okur; komut/çıkış/ham sonucu ve binary kimliğini raporda saklar. Bütün çalıştırma çıktıları varsayılan SystemTemp'te silinir; özellikle saklanan tanı çıktıları build/test_outputs altındadır. |
| `tests/compiler_consolidation/run_consolidation_tests.py` | Gerçek program/native callback kabulü: `--compiler`, zorunlu `--report`, `--runtime-dir`, `--only`, `--engines`, varsayılan `--temp-builds` veya açık `--keep-builds`. İkinci seçenek yalnız build/test_outputs kullanır. Callback probe DLL'si geçici modda temizlenir; rendered UXB test kaynakları tests/compiler_consolidation/generated altında korunur. JSON kanıtında kaynak/runner/compiler/probe hashleri ve çıktı yolları bulunur. |
| `tests/cli_flags/run_cli_flag_tests.ps1` | `-Uxb`, `-TestRoot`, `-OnlyResponse`: CLI fiilleri, bütçeler ve `.uxcli` çağrılarını gerçek süreçlerde sınar. Yalnız kendi oluşturduğu zaman aşımına uğrayan çocuğu sonlandırır. |
| `tests/task_provider_completion/run_native_proofs.py` | `--uxb`, `--output`, `--repeat`: iki native yolda gerçek OS işçisi, örtüşme ve çalışan görevin iptalini ölçer; yalnız JOIN çıktısına bakmaz. |
| `tools/kitap/kilavuz_v2/uret.py` | Mevcut şablon/veri/ölçüm önbelleğinden V2'yi üretir: `--sert`, `--yardim`, `--cikti`. Kitap üretimi program örneklerini yeniden çalıştırmaz. |

Diğer Python/PowerShell/BAT araçlarının gerçek parametre bildirimleri,
rutinleri ve çağırdığı alt dosyalar bu belgenin sonundaki dökümdedir.
Kapsam kökteki betikler ile `tools`, `compiler/scripts` ve `tests` altıdır.
`tool_py`, rapor, dağıtım, RAG ve eski paket kopyaları aktif araç yerine
sayılmaz; bunlardan bir araç gerektiğinde önce canlı eşinin olup olmadığı
doğrulanır. Eski pathfix paketini yeniden kurmak yeni src yerleşimini bozabilir.
Bir seçeneği bilmeden yeni koşucu yazmak yerine burada dosya adı veya
işlev anahtar sözcüğü ara, sonra ilgili kaynağı aç. Dinamik aktarılan
`%*` veya `sys.argv` seçeneğinin anlamı çağrılan araçtan okunur.

## 0.3 Güncel doğrulama ve açık kapsam — 29 Ekim

Güncel kabulün tek makine-okunur kaydı reports/workspace_maintenance/current_acceptance.json,
insan-okunur sonucu aynı klasörde SONUC.md'dir. Önceki adayların sayıları
bu kaydın tarihsel kanıtıdır; güncel çalıştırma gibi toplanmaz. Günlük
başlatıcı ve runtime yolu bu rehberin0. bölümündedir. Genel S-030 açık:
CLASS sahibi/generation, tüm kaynak-slot kilitleri, hata/iptal cleanup,
FFI ömrü ve gerçek JS/WASM worker kabulü tamamlanmadan kapatılmaz.

TUR10–15 uygulanırken eski kümülatif kaynaklar canlı src üzerine kopyalanmadı.
Yeni farklar kontrol edilip birleştirildi; TUR13'ün hazırlama betiği yerine
mevcut tests/turkce_ad/run_tests.py kullanıldı. Paketlerin116 özgün testinin
hash'i korunur. TUR7'nin eksik REDIM AS tipi ayrı _v2.uxb uyarlamasında
düzeltilmiştir; özgün kaynak veya hata beklentisi gevşetilmedi. İki boyutlu
sınır sorgusu legacy hariç beş motorda ölçülür; bu filtre düzeltmesi compiler
onarımı sayılmaz. TUR14 strateji ve TUR15 genel planları topluca yapılmış
ilan edilmez;16. tur kullanıcı tarafından sonraki mesaja bırakılmıştır.

Mevcut koşucuyla örnek:

```powershell
python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/submitted_20261029/package13/tests --output reports/workspace_maintenance/round13_current --jobs 2 --timeout 180
```

Doğrudan JS sözleşmeleri aktif runtime/js/common/ux_runtime_core.js üzerinde
Node ile çalışır. FB I32 testi gerçek ortak yardımcıyı çağırır; bozuk MIR'in
bütün zorunlu kapılarına enjeksiyon veya bütün S-034 kapanışı sayılmaz.
C++ STRING sözleşmesi gerçek DLL'yi ve iki OS işçisini kullanır:

```powershell
$env:PATH = 'C:/msys64/ucrt64/bin;' + $env:PATH
New-Item -ItemType Directory -Force build/test_outputs/round10_15_contracts | Out-Null
& C:/msys64/ucrt64/bin/x86_64-w64-mingw32-g++.exe -std=c++17 -O2 -Wall -Wextra -Werror -pthread tests/submitted_20261029/extra/string_runtime_contract.cpp -Lbuild/runtime/codex7 -luxb_runtime -o build/test_outputs/round10_15_contracts/string_runtime_contract.exe
$env:PATH = (Resolve-Path build/runtime/codex7).Path + ';' + $env:PATH
& ./build/test_outputs/round10_15_contracts/string_runtime_contract.exe
```

PATH yalnız bu terminal sürecinde değişir. Sonuç kaydedildikten sonra bu
geçici test EXE'si kaldırılır; kaynak ve log korunur. C++ testi ortak
kaynak-slot kilidi olmadan stale raw pointer kullanma izni vermez.

### Özel compiler DLL paketini düzeltmek — S-685

`build_64.ps1 -OutputPath build/compilers/<ad>/uxb.exe -StageRuntimeOnly`
var olan özel EXE'yi yeniden derlemeden gerekli DLL setini tamamlar.
Varsayılan `-HostLibraries` kökleri uxgsl.dll, uxraylib.dll, uxsdl3.dll ve
uxcapi.dll'dir; uxffi/libffi de zorunludur. Yalnız seçilen DLL'lerin gerçek
PE import bağımlılıkları alınır, eksik dosya açık hatadır; sistem DLL'leri
kopyalanmaz. `compiler_interpreter_runtime.json` dosya/hash listesidir.
`-HostLibraries uxgsl.dll,uxcapi.dll` terminalde virgüllü liste kabul eder.

```powershell
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path build/runtime/codex7).Path
pwsh -NoProfile -ExecutionPolicy Bypass -File build_64.ps1 -OutputPath build/compilers/codex33/uxb.exe -StageRuntimeOnly
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/run_all_model_tests.ps1 -Uxb build/compilers/codex33/uxb.exe -Only uxgsl -Cases full_abi -ReportPath reports/workspace_maintenance/gsl_contract.md
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/compiler_consolidation/run_host_package_contract.ps1 -Uxb build/compilers/codex33/uxb.exe
```

`UXB_NATIVE_RUNTIME_DIR` DLL ile import library'nin birlikte bulunduğu
native runtime klasörüdür; `UXB_RUNTIME_DIR` eşdeğeri değildir. GSL koşucusu
mevcut ortak Python koşucusuna bağlanır: gerçek exit/çıktı ve kimlikler
`test_results/libraries_uxgsl/<koşu>/` altında, geçici EXE/DLL silinir.
Callback yorumlayıcı retleri gerçek callback çalışması sayılmaz; native
iki sağlayıcı gerçekten çalıştırılır. Son sözleşme testi10/10'dur.
Örneklerdeki Bypass yalnız açılan PowerShell sürecine uygulanır; sistemin
genel yürütme ilkesi değiştirilmez. Bu bilgisayarda işaretli UXB-Common.ps1
normal RemoteSigned çağrısında engellendiği için bu açık seçenek kullanıldı.

S-325/S-661–S-663 komut dosyası, S-657/S-658 STRING ve önceki adayların
ayrıntılı ölçümleri SONUC.md ile current_acceptance.json tarihçesinde korunur.

### Yeni çalışma zamanı dışa aktarımı eklenen aday — derleyici + runtime çifti (S-732)

`native/uxb_runtime/*.cpp` içine yeni dışa aktarım eklenince (S-732:
`__uxb_rt_exc_info_set/get/get_text`) derleyici ve çalışma zamanı birlikte
seçilir; `bin/uxb_runtime.dll` ortak kurulumdur ve değiştirilmez. Adım adım:

```powershell
# 1) derleyici adayı (bin\uxb_<ad>.exe; src değişirken başlatma, fbc dosyaları okurken karışık durum olur)
.\tools\claude\uxb_build.ps1 -Name claude_s732e
# 2) eşleşen çalışma zamanı (yalnız build\runtime\<ad>\ altına, yayımlamaz)
powershell -NoProfile -File native\uxb_runtime\build_runtime_dll.ps1 -Variant auto -OutputDirectory build\runtime\claude14 -SkipPublish
# 3) paket: taze --output dizini ver (var olan dizin eski summary.json'u korur)
python -I tests\turkce_ad\run_tests.py --uxb bin\uxb_claude_s732e.exe --test-root tests\catch_ozel_degisken --output reports\catch_ozel_degisken_claude_s732e --native-runtime-dir build\runtime\claude14 --jobs 4 --timeout 300
# 4) genel model paketleri aynı çifti ortam değişkeniyle görür
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path build\runtime\claude14).Path
.\tests\run_all_model_tests.ps1 -Uxb .\bin\uxb_claude_s732e.exe -Only task_model,task_native,task_sync,exceptions_cross,js_exceptions -ReportPath build\claude_reports\s732e.md
```

Tuzak: `UXB_NATIVE_RUNTIME_DIR` olmadan görev paketleri (task_model/task_native/
task_sync) varsayılan `bin\uxb_runtime.dll` ile derlenir; bu DLL görev
çalışma zamanı dışa aktarımlarından yoksundur, paket derlemede düşer ve bu bir
gerileme değil ortam hatasıdır (S-732'nin ilk regresyonu bu yüzden geçersizdi).
CATCH ayrıntı alanlarının (`__ERR_*`) tek tablosu `src/mir/mir_exc_fields.fbs`,
altı motorun paritesi `tests/catch_ozel_degisken` paketindedir.
Bu rehberde eski aday yolunu güncel varsayılan gibi kullanmayın. Native DLL
paket sözleşmesi için yukarıdaki mevcut StageRuntimeOnly aracını kullanın;
senkron ret testi gerçek worker kabulünün yerine geçmez.

## 0.3 Verilen28 Ekim yama paketlerinin kabulü

Test kaynakları `tests/submitted_20261028/` altındadır. Özgün ve uyarlanmış hashler `reports/workspace_maintenance/submitted_tests_20261028.json` içinde izlenir. ZIP içindeki eski tam kaynak canlı ağaca kopyalanmaz. DECLARE namespace taslağındaki PRINT, bildirim kabının dışındaki nitelikli ileri çağrıya taşındı; dil davranışı değiştirilmedi. S288 checker kökü src/main.bas işaretiyle bulur.

```powershell
python tests/submitted_20261028/s288/check_registry_coverage.py
python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/submitted_20261028/declare --output reports/workspace_maintenance/declare_current --jobs 1 --timeout 120
python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/submitted_20261028/s288 --output reports/workspace_maintenance/s288_current --jobs 1 --timeout 120
```

Bunlar kullanım örneğidir; kayıtlı compiler20 kabulü DECLARE50/50, eski politika176/176, S28884/84, MemoryRef9/9 ve derlenmiş FreeBASIC yordam12/12. Compiler21 konsol12/12 ve OS36/36 ayrı kimlikle kaydedildi. Son compiler21 geniş kapısı `merged21.md`:7/7 paket,1152/1152. Başlatıcının @ ve doğrudan .uxcli biçimleri gerçek UXCLI_OK ile geçti.148 kendi eski/tekrar çıktısı hash/etkin kullanım kontrolüyle kaldırıldı; son compiler21/runtime5 korunur. Eski örnek/raporlardaki kendi compiler yolları tarihsel olabilir. Örnek komut yazılması yeni koşu kanıtı değildir.

## 0.4 Node/WASM dosya kabulü ve TUR3/TUR4

Okunabilir runtime kaynağı `runtime/wasm/ux_value_runtime.js` doğrudan düzenlenir. Mevcut `python tools/maintenance/uxb_wasm_value_runtime.py` bu tek kaynağı compiler’a gömer; `--check` gömülü kopyanın aynı olduğunu doğrular. Yeni kaynak-yama üreticisi eklenmez.

`tests/turkce_ad/run_tests.py` dosya etkisini de denetler: cases.json `files: {"WASM": {"yol": {"hex":"..."}}, "ALL": {...}}`; `text` UTF-8 tam byte eşitliği, `absent: true` yokluk ister. Expected düzeninde aynı veri `<ad>.files.json` dosyasındadır. Yol izole çalışma alanında kalır; byte/hash/başarı file_checks alanında kaydedilir, geçici ürün sonra kaldırılır.

```powershell
python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/wasm_file_provider --engines WASM --output reports/workspace_maintenance/wasm_file_current --jobs 1
```

`check_browser_host.js runtime.js module.wasm [entry]` gerçek üretilen modülü Node erişimi olmayan browser-benzeri VM’de çalıştırır; eksik dosya yeteneği açık ret ve dosya yokluğu gerektirir. `check_file_cleanup.js run_wasm.js [beklenen_program_exit]` gerçek Node open/close çağrılarını gözler; normal/END/THROW bitişinde bütün gerçek fd’ler kapanmalıdır. Bunlar tests/wasm_file_provider altında odaklı kabul araçlarıdır; yeni genel test koşucusu değildir.

TUR3/TUR4 testleri tests/submitted_20261028/tur3 ve tur4 altında;15 özgün ithal dosyanın hashleri submitted_rounds34_20261028.json içinde. Verilen1000 çağrı kaynağı zaten arşivde olduğundan yeniden kaynak üretilmedi. `sem_stress.uxcli` tekrar kullanılır; ölçüm PowerShell Stopwatch ile üçer gerçek çağrı, semantic_index_perf34.csv. Sonuç yalnız bu yükün compiler21/22 kıyasıdır. TYPE[]/BYREF pending kaynakları geçiyor diye sayılmaz.

S-655 eski negatif WASM hücresi, Mete’nin gerçek sağlayıcı kararıyla pozitif dosya/çıktı kabulüne çevrildi. JS ret beklentisi korundu. Önceki başarısız raporlar tutulur; yalnız hata metni değiştirilerek başarı üretilmedi.

## 1. Derleyiciyi üretme

64 bit Windows derleyicisini üretmek için:

```powershell
.\build_64.bat
```

Bu BAT dosyası sırasıyla FreeBASIC araçlarını bulur, ana FreeBASIC sarmalayıcı
kaynağını derler, 64 bit `uxb.exe` üretir ve sonucu `bin\uxb.exe` konumuna
yerleştirir. Kaynaklar değişmediyse zaman kaybetmemek için
`COMPILER_UP_TO_DATE` yazar.

Mete'nin24 Ekim kararıyla x86/32 bit hedef emeklidir. Eski32 bit build
betikleri güncel kullanım yolu değildir; Claude'un S-666 envanteri ve
aşamalı emeklilik işi bunları izler. AST yorumlayıcı ve AST-x64 motoru kalır.

Mimarinin otomatik seçilmesini istiyorsanız:

```powershell
.\build.bat
```

Canlı ana compiler üzerine yazmadan ayrı aday derlemek için:

```powershell
.\build_64.ps1 -Force -OutputPath build/compilers/codex/uxb.exe
```

`build_64.ps1`: `-Force`, `-Release`, `-Debug`, `-OutputPath` seçenekleri
vardır. `-Release` ve `-Debug` birlikte kullanılmaz. Ara nesne dosyası
compiler çıktısının yanında oluşturulur; source/wrapper içine ikili
kopyalanmaz. Alt PS1 ayrıca `-Root` ve `-SkipX86` kabul eder.

Özel runtime DLL'si üretmek için mevcut aracı kullanın:

```powershell
.\native\uxb_runtime\build_runtime_dll.ps1 -Variant auto `
  -OutputDirectory "$PWD/build/runtime/codex" -SkipPublish
$env:UXB_NATIVE_RUNTIME_DIR = "$PWD/build/runtime/codex"
```

Bu aracın diğer seçenekleri `-Root`, `-Variant auto|std|libuv|tbb|full`;
`-SkipPublish` ana DLL'yi değiştirmeden çalışır. Aynı ada sahip eski DLL
ile yeni compiler ABI'sini karıştırmayın; gerekli bağımlılıklar birlikte
doğrulanmalıdır.

## 2. Bir `.uxb` veya `.bas` programını çalıştırma

AST yorumlayıcısı ile hemen çalıştırma:

```powershell
.\bin\uxb.exe int .\program.uxb --interpreter-backend AST
```

MIR yorumlayıcısı ile çalıştırma:

```powershell
.\bin\uxb.exe int .\program.uxb --interpreter-backend MIR
```

Native 64 bit EXE üretme:

```powershell
.\bin\uxb.exe bld .\program.uxb `
  --x64-mode MIR `
  --build-x64-out .\build\program_x64
```

Üretilen programı çalıştırma:

```powershell
.\build\program_x64\program.exe
```

Bir yol boşluk içeriyorsa çift tırnak kullanın:

```powershell
.\bin\uxb.exe int "C:\Benim Projem\program.bas" --interpreter-backend AST
```

Tüm CLI seçeneklerinin güncel açıklaması:

```powershell
.\bin\uxb.exe --help
```

Varsayılan ileti dili İngilizcedir. Türkçe için:

```powershell
.\bin\uxb.exe int .\program.uxb --message-lang tr
```

## 3. Ana doğrulamalar

Tipli EVENT/PIPE/THREAD/PARALEL testleri:

```powershell
.\tests\typed_task_routines\run_typed_task_tests.ps1 -Uxb .\bin\uxb.exe
```

STRUCT/UNION ve UXCAPI testi:

```powershell
.\tests\struct_union_uxcapi\run_struct_union_uxcapi_smoke.ps1 `
  -Uxb .\bin\uxb.exe
```

MIR Full JSON v2:

```powershell
.\tests\mir_full_json_v2\run_mir_full_json_v2_smoke.ps1 `
  -SkipBuild -Uxb .\bin\uxb.exe
```

Kütüphane kaynak, wrapper ve ABI denetimi:

```powershell
python .\tools\library_tools\uxb_library_source_gate.py --root .
python .\tools\library_tools\uxb_library_abi.py --root .
python .\tools\library_tools\uxb_ecosystem_doctor.py --root . --strict-source
```

UXClazz, `uxclz.dll` ve uxbdll testi:

```powershell
.\RUN_UXCLAZZ_UXBDLL_WINDOWS_TESTS.ps1 -Yes
```

VS Code eklentisi:

```powershell
Set-Location .\vscode-extension
npm ci
npm test
npx @vscode/vsce package --out ..\dist\vscode\uxbasic-workbench-0.3.0.vsix
Set-Location ..
```

## 4. PDSX dönüşümü

```powershell
.\tools\pdsx\uxbasic2pdsxS\run_uxbasic_to_pdsx.ps1 `
  -Source .\program.uxb `
  -Out .\build\program_pdsx
```

Araç önce gerçek `uxb.exe` ile AST JSON üretir, ardından pdsX `.prj` ve `.basx`
dosyalarını hazırlar. Ayrıntılı dönüşüm ve kapsam raporları çıktı klasöründeki
`reports` altında bulunur.

## 5. Sorun olduğunda

- `uxb.exe bulunamadı`: önce `.\build_64.bat` çalıştırın.
- DLL bulunamadı: programı dağıtımın `bin` klasöründen çalıştırın; gereken
  runtime DLL’leri aynı klasörde tutulur.
- Kaynak yolu bulunamadı: tam yolu çift tırnakla verin.
- Ayrıntılı compiler tanılama: `--trace` ve `--debug` seçeneklerini ekleyin.
- Makine tarafından okunabilir tanılama için `--all-diagnostics-json-out`
  seçeneğini kullanın.

Daha geniş CLI öğreticisi için `docs\UXB_EXE_CLI_DERLEME_KITABI_TR.md`,
kütüphane API tabloları için `docs\UXB_DLL_WRAPPER_API_ENVANTERI_20260729.md`
dosyasına bakın.

## 0.5 TUR5–9 ve ilk yama paketi kabulü

Mevcut tests/turkce_ad/run_tests.py, TUR5…TUR9 ile patch1 ve abi_extended klasörlerindeki cases.json dosyalarını okur. Örnek: `python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/submitted_20261028/patch1 --output reports/workspace_maintenance/patch1_current --jobs 1 --timeout 180`. --only var olan test adlarını seçer; --engines hedefleri daraltır. Testin motor alt kümesi bütün motorların geçtiği iddiası değildir. Negatif hücre için hem süreç hatası hem doğru tanı gerekir.

Özgün ZIP test kopyaları submitted_round5_20261028.json ve submitted_round6_9_20261028.json ile hashlenir. TUR7 REDIM örneğinde eksik AS I32, ayrı s097_param_dynamic_v2 kaynağında düzeltilmiştir; özgün kaynak ve başarısız26 ölçümü korunur. STATIC array web sağlayıcısı eski24’te de LOCK_ENTER hatası verir; ayrı static_web_before24/static_scope29 raporları bu açık S-245/S-346 kapsamını gerçek olumlu testle gösterir. Bu beklenti geçti diye değiştirilmez.

S-111 iki argümanlı boyut sorgusu iş yükü, dilin mevcut %%FOR/%%ENDFOR önişlemcisiyle test kaynağında açılır: tests/submitted_20261028/tur9/s111_dimension_index_benchmark.uxb. Aynı sem_dimension_benchmark.uxcli dosyasıyla iki adayın SEM süresi Stopwatch ile ölçülebilir. Derleyici/iş yükü kimliği, çıkış ve ham stdout birlikte saklanır; adaylar sırayla ve diğer ağır testler bitince ölçülür. Yeni kaynak yazdıran haricî üretici yoktur.


Konum paketi: `python tests/turkce_ad/run_tests.py --uxb build/compilers/codex33/uxb.exe --native-runtime-dir build/runtime/codex7 --test-root tests/console_cursor --output reports/workspace_maintenance/cursor_current --jobs 2 --timeout 180`. Aynı runner ham byte çıktıyı yakalar; yalnız platform CRLF satır sonunu ham karşılaştırmada normalleştirir, tek CR/TAB/BS/NUL korunur. console_cursor merkezi model listesine mevcut print_zones koşucusu yeniden kullanılarak eklendi: `tests/run_all_model_tests.ps1 -Uxb build/compilers/codex33/uxb.exe -Only console_cursor`. -Cases mevcut test adlarını seçer. Paylaşılan PRINT koşucusu artık -TestRoot ve -Only alır; yeni runner yazılmadı. Native runtime6 için süreçte UXB_NATIVE_RUNTIME_DIR ayarlanır; varsayılan günlük başlatıcı doğrulanmış31/runtime6 kullanır.

Derleme alt süreci yerel UXB-Common.ps1 imzası nedeniyle staging aşamasında engellenirse sistem politikasını değiştirmeden yalnız o süreç için `powershell.exe -NoProfile -ExecutionPolicy Bypass -File build_64.ps1 -StageRuntimeOnly -OutputPath build/compilers/<aday>/uxb.exe` kullanılır. Tam derleme de aynı süreç seçeneğiyle mevcut build_64.ps1 üzerinden yapılabilir. Native API ekleri için mevcut native/uxb_runtime/build_runtime_dll.ps1 -Variant auto -OutputDirectory build/runtime/<aday> -SkipPublish kullanılır; çalışma DLL ve derleyici birlikte doğrulanır.

<!-- UXB_TOOL_CATALOG_BEGIN -->
## Kaynaktan çıkarılan betik ve CLI dökümü

716 betiğin tam içeriği okunarak Python/PowerShell sözdiziminden çıkarıldı. Bu döküm çalıştırma başarısı değildir. Ayrıntılı kaynak kimlikleri: `reports/egitim_20261206/tools.json`.

Python satırlarında seçenek adları, varsayılanlar, zorunluluk ve choices kaynak ifadeleriyle; PowerShell satırlarında gerçek parametre bildirimleriyle gösterilir. BAT/CMD `%*` seçenekleri çağırdığı araca iletir. Dinamik seçenekler ve alt araçlar ayrıca okunmalıdır.

### `00_Create_Sample_Sources.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\tools\release_runners\ps1\03_Run_Triple_Pipeline_One.ps1, UXB-Common.ps1.

### `01_Build_X64_Exe_One.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Source
[string]$Root = ""
[string]$UxbExe = ""
[string]$OutRoot = ""
[ValidateSet("AST","MIR","BOTH")][string]$X64Mode = "AST"
[switch]$RunExe
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: UXB-Common.ps1, program.exe.

### `02_Build_Web_WAT_WASM_JS_One.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Source
[string]$Root = ""
[string]$UxbExe = ""
[string]$OutRoot = ""
[string]$Wat2Wasm = ""
[switch]$RequireWasm
[switch]$OpenBrowser
[int]$Port = 8765
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: UXB-Common.ps1, wat2wasm.exe.

### `03_Run_Triple_Pipeline_One.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Source
[string]$Root = ""
[string]$UxbExe = ""
[string]$OutRoot = ""
[string]$Wat2Wasm = ""
[ValidateSet("AST","MIR","BOTH")][string]$X64Mode = "AST"
[switch]$RunExe
[switch]$OpenBrowser
[int]$Port = 8765
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: 01_Build_X64_Exe_One.ps1, 02_Build_Web_WAT_WASM_JS_One.ps1, UXB-Common.ps1, x64_build\program.exe.

### `04_Run_Triple_Pipeline_XTestX.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[string]$UxbExe = ""
[string]$TestsRoot = "xtestx"
[string]$Pattern = "*.uxb"
[int]$Limit = 0
[string]$OutRoot = ""
[string]$Wat2Wasm = ""
[ValidateSet("AST","MIR","BOTH")][string]$X64Mode = "AST"
[switch]$RunExe
[switch]$OpenFirstBrowserOnly
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: 03_Run_Triple_Pipeline_One.ps1, UXB-Common.ps1.

### `05_Open_Browser_Result.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$WebDir
[int]$Port = 8765
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `06_Clean_Release_Runner_Products.ps1`

This mode never recursively removes folders or touches source/documents. Exact content duplicates can be removed; unique historical binaries are retained under build/, rather than silently treating uniqueness as waste.

```text
[string]$Root = ""
[switch]$Force
[switch]$Binaries
[string[]]$Keep = @('reports/s030_assign_20261022/runtime7', 'bin/uxb_x86.exe', 'bin/uxb_codex1_oop.exe', 'bin/uxb_codex2_operators.exe')
```
Rutinler: Assert-BinaryPath, Get-BinaryHash.
Çağrı/yol başvuruları: UXB-Common.ps1, bin/uxb_codex1_oop.exe, bin/uxb_codex2_operators.exe, bin/uxb_x86.exe, uxb.exe.

### `APPLY_UXCLAZZ_UXBDLL_PATCH.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$false)]
    [string]$TargetRoot = "."
[switch]$Force
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\tools\tests\verify_uxclazz_uxbdll_patch.py.

### `ARCHIVE_FREEBASIC_C_SOURCES.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \tools\archive_freebasic_c_sources.ps1, powershell.exe.

### `build.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build.bat, dpn1.exe.

### `build_64.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_64.bat, dp0tools\FreeBASIC-1.10.1-win64\fbc.exe, dpn1_64.exe, tools\setup_win64_toolchain.bat.

### `build_64.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$Force
[switch]$Release
[switch]$Debug
[string]$OutputPath=''
[switch]$StageRuntimeOnly
[string[]]$HostLibraries=@('uxgsl.dll','uxraylib.dll','uxsdl3.dll','uxcapi.dll')
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: PSScriptRoot/compiler/scripts/build_uxb_main_64.ps1.

### `build_64_fixed_lower.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \uxb.exe, fbc.exe.

### `build_64_fixed_upper.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \uxb.exe, fbc.exe.

### `build_cbase_libraries.ps1`

Batch/terminal çağrılarında -Modules uxsqlite,uxjson biçimini de kabul et.

```text
[string]$Root = "."
[switch]$InstallDeps
[switch]$FetchDeps
[switch]$Clean
[switch]$RunTests
[string[]]$Modules = @(
        "uxsqlite", "uxhttp", "uxjson", "uxregex",
        "uxcompress", "uxarchive", "uxcrypto"
    )
```
Rutinler: Resolve-Tool, Ensure-Directory, Get-PkgFlags, Invoke-GccBuild, Test-Pe64, Get-ImportedDlls, Test-IsSystemDll, Copy-DependenciesRecursive, Fetch-Yyjson.
Çağrı/yol başvuruları: bin\uxb.exe, gcc.exe, objdump.exe, pkg-config.exe, pkgconf.exe, tar.exe, usr\bin\pacman.exe, x86_64-w64-mingw32-gcc.exe, x86_64-w64-mingw32-objdump.exe.

### `build_compiler_64.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, compiler\scripts\build_uxb_main_64.bat, uxb_main_wrapper_64.exe.

### `build_freebasic_a_group.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root="."
[switch]$Clean
[switch]$SkipTests
[string[]]$Modules=@("uxsystem","uxfs","uxpath","uxprocess","uxlog","uxconfig","uxdatetime","uxuuid")
```
Rutinler: Resolve-Fbc.
Çağrı/yol başvuruları: \FreeBASIC\fbc.exe, \FreeBASIC\fbc64.exe, bin\uxb.exe, tools\FreeBASIC-1.10.1-win64\fbc.exe, tools\FreeBASIC-1.10.1-win64\fbc64.exe.

### `build_libraries.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\build_libraries.bat.

### `build_libraries.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet('minimal','core','all')][string]$Set='core'
[string[]]$Library=@()
[switch]$FetchDeps
[switch]$Clean
[switch]$StrictAll
[switch]$StrictRuntime
[switch]$BuildCompiler
[switch]$AuditOnly
[switch]$DeployOnly
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: PSScriptRoot/compiler/scripts/build_libraries.ps1.

### `build_matrix.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_matrix.bat, dp0build_32.bat, dp0build_64.bat.

### `BUILD_UXB_C_FULL_API.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\build_c_full_api.ps1, powershell.exe, pwsh.exe.

### `BUILD_UXB_CBASE_LIBRARIES.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\build_cbase_libraries.ps1, powershell.exe.

### `BUILD_UXB_FREEBASIC_A_GROUP.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\build_freebasic_a_group.ps1, powershell.exe.

### `BUILD_UXB_LIBRARY_SYSTEM.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0BUILD_UXB_LIBRARY_SYSTEM.ps1, powershell.exe.

### `BUILD_UXB_LIBRARY_SYSTEM.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet('core','all')][string]$Set='core'
[switch]$SkipDependencyInstall
[switch]$SkipCompilerBuild
[switch]$SkipSmoke
[switch]$RequireMirX64
[switch]$StrictAll
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: PSScriptRoot/compiler/scripts/build_uxb_library_system.ps1.

### `Collect_UXB_Debug.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$RunBuildAndTests
[switch]$IncludeFullSrc
[switch]$IncludeCBackendProbe
[ValidateSet("Ask","Yes","No")]
    [string]$RebuildCompiler = "Ask"
```
Rutinler: Write-Log, Copy-ItemSafe, Run-CmdLog, Ask-YesNo.
Çağrı/yol başvuruları: .\Collect_UXB_Debug.ps1, .\bin\uxb.exe, .\build_64.bat, .\compiler\scripts\build_libraries.ps1, .\compiler\scripts\build_uxb_main_64.ps1, .\compiler\scripts\run_library_abi10_smoke.ps1, .\tests\libraries\abi10\build_abi10_test_dll.bat, .\tests\libraries\abi10\build_abi10_test_dll.ps1, .\tools\FreeBASIC-1.10.1-win64\fbc.exe, .\tools\FreeBASIC-1.10.1-win64\fbc64.exe, Collect_UXB_Debug.ps1, \msys64\ucrt64\bin\objdump.exe, bin\uxb.exe, build_64.bat, fbc.exe, fbc64.exe, powershell.exe, where.exe.

### `Collect_UXB_Debug_Ask_Rebuild.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$RunBuildAndTests
[switch]$IncludeFullSrc
[switch]$IncludeCBackendProbe
[ValidateSet("Ask","Yes","No")]
    [string]$RebuildCompiler = "Ask"
```
Rutinler: Write-Log, Copy-ItemSafe, Run-CmdLog, Ask-YesNo.
Çağrı/yol başvuruları: .\Collect_UXB_Debug.ps1, .\bin\uxb.exe, .\build_64.bat, .\compiler\scripts\build_libraries.ps1, .\compiler\scripts\build_uxb_main_64.ps1, .\compiler\scripts\run_library_abi10_smoke.ps1, .\tests\libraries\abi10\build_abi10_test_dll.bat, .\tests\libraries\abi10\build_abi10_test_dll.ps1, .\tools\FreeBASIC-1.10.1-win64\fbc.exe, .\tools\FreeBASIC-1.10.1-win64\fbc64.exe, Collect_UXB_Debug.ps1, \msys64\ucrt64\bin\objdump.exe, bin\uxb.exe, build_64.bat, fbc.exe, fbc64.exe, powershell.exe, where.exe.

### `compiler/scripts/apply_adim43_src30_05_5_fixes.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[string]$RepoRoot = "."
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: apply_adim43_src30_05_5_fixes.py, src\tools\control\apply_adim43_src30_05_5_fixes.py, tools\control\apply_adim43_src30_05_5_fixes.py.

### `compiler/scripts/apply_adim44_remaining_gaps.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[string]$RepoRoot = "."
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: apply_adim44_remaining_gaps.py, tools\control\apply_adim44_remaining_gaps.py.

### `compiler/scripts/audit_uxb_library_bundle.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--zip-dir
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_library_importer.py.

### `compiler/scripts/build_all_runtime_ext_dlls.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_libraries.bat.

### `compiler/scripts/build_c_full_api.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$InstallDeps
[switch]$Clean
[switch]$RunTests
[ValidateSet("stable", "experimental")]
    [string]$Profile = "stable"
[string[]]$Modules = @(
        "uxsqlite", "uxhttp", "uxjson", "uxregex",
        "uxcompress", "uxarchive", "uxcrypto"
    )
```
Rutinler: Resolve-Root, Ensure-Directory, Resolve-Tool, Invoke-Logged, Get-PkgTokens, Find-VendorDll, Get-ImportedDlls, Test-SystemDll, Copy-DependencyClosure, Assert-Pe64, Build-InlineShim.
Çağrı/yol başvuruları: ../../UXB-Common.ps1, bin\uxb.exe, clang.exe, cmd.exe, gcc.exe, objdump.exe, pkg-config.exe, pkgconf.exe, runtime_ext\uxcapi\build_uxcapi_dll.bat, tools\library_tools\uxb_c_full_bindgen.py, usr\bin\pacman.exe, uxb.exe, x86_64-w64-mingw32-gcc.exe, x86_64-w64-mingw32-objdump.exe.

### `compiler/scripts/build_c_full_api_group.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_c_full_api.ps1, powershell.exe, pwsh.exe.

### `compiler/scripts/build_cbase_libraries.ps1`

Batch/terminal çağrılarında -Modules uxsqlite,uxjson biçimini de kabul et.

```text
[string]$Root = "."
[switch]$InstallDeps
[switch]$FetchDeps
[switch]$Clean
[switch]$RunTests
[string[]]$Modules = @(
        "uxsqlite", "uxhttp", "uxjson", "uxregex",
        "uxcompress", "uxarchive", "uxcrypto"
    )
```
Rutinler: Resolve-Tool, Ensure-Directory, Get-PkgFlags, Invoke-GccBuild, Test-Pe64, Get-ImportedDlls, Test-IsSystemDll, Copy-DependenciesRecursive, Fetch-Yyjson.
Çağrı/yol başvuruları: ../../UXB-Common.ps1, bin\uxb.exe, gcc.exe, objdump.exe, pkg-config.exe, pkgconf.exe, tar.exe, usr\bin\pacman.exe, x86_64-w64-mingw32-gcc.exe, x86_64-w64-mingw32-objdump.exe.

### `compiler/scripts/build_freebasic_a_group.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_freebasic_a_group.ps1, powershell.exe, pwsh.exe.

### `compiler/scripts/build_freebasic_a_group.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root="."
[switch]$Clean
[switch]$SkipTests
[string[]]$Modules=@("uxsystem","uxfs","uxpath","uxprocess","uxlog","uxconfig","uxdatetime","uxuuid")
```
Rutinler: Resolve-Fbc, Invoke-UxbTest.
Çağrı/yol başvuruları: \FreeBASIC\fbc.exe, \FreeBASIC\fbc64.exe, bin\uxb.exe, tools\FreeBASIC-1.10.1-win64\fbc.exe, tools\FreeBASIC-1.10.1-win64\fbc64.exe.

### `compiler/scripts/build_imported_library_runtimes.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_library_runtime_builder.py.

### `compiler/scripts/build_libraries.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_libraries.ps1.

### `compiler/scripts/build_libraries.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet("minimal","core","all")][string]$Set = "core"
[string[]]$Library = @()
[switch]$FetchDeps
[switch]$Clean
[switch]$StrictAll
[switch]$StrictRuntime
[switch]$BuildCompiler
[switch]$AuditOnly
[switch]$DeployOnly
[string]$Root = ""
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: tools\library_tools\uxb_library_build.py.

### `compiler/scripts/build_uxb_64_and_libraries.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet("minimal","core","all")][string]$Set = "core"
[switch]$FetchDeps
[switch]$StrictAll
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: PSScriptRoot\build_libraries.ps1.

### `compiler/scripts/build_uxb_library_system.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet("core","all")][string]$Set = "core"
[switch]$SkipDependencyInstall
[switch]$SkipCompilerBuild
[switch]$SkipSmoke
[switch]$RequireMirX64
[switch]$StrictAll
[string]$Root = ""
```
Rutinler: Find-UxbRoot, Invoke-UxbChildScript.
Çağrı/yol başvuruları: build_libraries.ps1, library_doctor.ps1, organize_library_layout.ps1, powershell.exe, resolve_uxb_toolchain.ps1, run_library_abi10_smoke.ps1.

### `compiler/scripts/build_uxb_main_64.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_uxb_main_64.ps1, powershell.exe.

### `compiler/scripts/build_uxb_main_64.ps1`

YAMA: host compiler build is x64-only by default. Set UXB_BUILD_X86=1 to opt in.

```text
[string]$Root = ''
[switch]$Force
[switch]$Release
[switch]$Debug
[switch]$SkipX86
[string]$OutputPath = ''
[switch]$StageRuntimeOnly
[string[]]$HostLibraries = @('uxgsl.dll','uxraylib.dll','uxsdl3.dll','uxcapi.dll')
```
Rutinler: Resolve-UxbRoot, Assert-UxbGeneratedRuntimeSource, Get-PeMachine, Invoke-FbcBuild, Copy-InterpreterBridge.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/objdump.exe, Files/CodeBlocks/MinGW/bin/objdump.exe, UXB-Common.ps1, bin/uxb_x86.exe, bin/win64/objdump.exe, bin\uxb.exe, fbc32.exe, fbc64.exe, objdump.exe, tools/js_runtime/generate_js_runtime_fbs.py, tools/maintenance/uxb_embed_guard.py, tools/maintenance/uxb_wasm_value_runtime.py, uxb.exe, uxb_x64.new.exe, uxb_x86.exe, uxb_x86.new.exe.

### `compiler/scripts/build_uxjsruntime.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\.."))
[switch]$SkipFetch
[switch]$SkipBuild
[switch]$SkipNativeSmoke
[switch]$RunUxbSmoke
```
Rutinler: Invoke-NativeChecked.
Çağrı/yol başvuruları: bin\uxb.exe, build_uxjsrt.ps1, fetch_quickjs.ps1, python.exe, tests\libraries\uxjsruntime\test_uxjsrt.py.

### `compiler/scripts/collect_latest_review_from_history.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoCurrent
[string]$OutPrefix = "latest_review"
```
Rutinler: Find-UxbRoot, Read-GateSummary, Pick-LatestByName.
Çağrı/yol başvuruları: yok.

### `compiler/scripts/create_step7_release_candidate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_workspace_clean_guard.bat, uxb\tools\uxb_final_gap_audit.py, uxb\tools\uxb_final_merge.py, uxb\tools\uxb_ide_command_contract.py, uxb\tools\uxb_vscode_contract_audit.py.

### `compiler/scripts/create_wasm_publish_release.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `compiler/scripts/fetch_wabt.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[string]$Version = "1.0.41"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tar.exe, wat2wasm.exe.

### `compiler/scripts/import_uxb_library_bundle.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--apply
--conflict
--zip-dir
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_library_ide_contract_extend.py, uxb\tools\uxb_library_importer.py.

### `compiler/scripts/library_doctor.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Root\compiler\scripts\resolve_uxb_toolchain.ps1, Root\tools\library_tools\uxb_library_abi.py, Root\tools\library_tools\uxb_library_export_audit.py, Root\tools\library_tools\uxb_library_layout_doctor.py, bin\uxb.exe, powershell.exe.

### `compiler/scripts/open_latest_reports.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `compiler/scripts/organize_library_layout.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[switch]$RemoveSourceProducts
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Root\tools\library_tools\uxb_library_build.py, Root\tools\library_tools\uxb_library_layout_doctor.py.

### `compiler/scripts/resolve_uxb_toolchain.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[switch]$RequireCompiler
[switch]$RequireNative
[switch]$RequireWabt
```
Rutinler: Resolve-UxbRoot, First-ExistingFile, Command-Path.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \msys64\ucrt64\bin\pkg-config.exe, \msys64\ucrt64\bin\pkgconf.exe, \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, \msys64\usr\bin\pacman.exe, fbc.exe, fbc64.exe, gcc.exe, pkg-config.exe, pkgconf.exe, py.exe, python.exe, tools\wabt\bin\wat2wasm.exe, wat2wasm.exe, x86_64-w64-mingw32-gcc.exe.

### `compiler/scripts/rotate_current_reports.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$StepName = "run"
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: yok.

### `compiler/scripts/run_adim04_ast_contract_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, compiler\scripts\build_uxb_main_64.bat, compiler\scripts\run_step2_ast_contract_gate.bat, reports\control\current\adim04_ast_contract_negative_harness.exe, tools\FreeBASIC-1.10.1-win64\fbc.exe, uxb_main_64.exe.

### `compiler/scripts/run_adim07_lexer_preprocessor.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
[string]$PythonExe = "python"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools/control/uxb_surface_lifecycle_matrix.py.

### `compiler/scripts/run_adim08_parser_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path "$PSScriptRoot\..\..").Path
[string]$Python = "python"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dist/uxb_main_64.exe, uxb_main_64.exe.

### `compiler/scripts/run_adim10_semantic_step5_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
[string]$Python = "python"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, compiler/scripts/run_adim10_semantic_step5_gate.ps1, compiler/scripts/run_step3_semantic_type_layout_gate.bat, compiler\scripts\build_uxb_main_64.ps1, compiler\scripts\run_step3_semantic_type_layout_gate.bat.

### `compiler/scripts/run_adim11_mir_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$RepoRoot = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, build\uxb_main_64.exe, compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim12_runtime_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$RepoRoot = ""
[string]$PythonExe = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_uxb_main_64.bat, compiler/scripts/build_uxb_main_64.bat, compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim13_backend_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path "$PSScriptRoot\..\..").Path
```
Rutinler: Run-Test.
Çağrı/yol başvuruları: bin/uxb.exe, build/uxb_main_64.exe, compiler/scripts/build_uxb_main_64.bat.

### `compiler/scripts/run_adim14_backend_web_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair = $true
[string]$Python = ""
[string]$RepoRoot = ""
```
Rutinler: Write-TextFile, JsonEscape, Add-ExpectedActual, Add-ErrorRow.
Çağrı/yol başvuruları: bin/uxb.exe, build/uxb_main_64.exe, build_64.bat, compiler/scripts/build_uxb_main_64.bat, dist/uxb_main_64.exe, tools/wabt/bin/wat2wasm.exe, uxb_main_64.exe.

### `compiler/scripts/run_adim15_ffi_library_import_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair = $true
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_64.bat, compiler/scripts/build_uxb_main_64.bat, compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim16_diagnostics_source_mapping_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Add-ErrClass.
Çağrı/yol başvuruları: ../tools/FreeBASIC-1.10.1-win64/fbc.exe, /FreeBASIC/fbc.exe, tests/adim16/harness/adim16_common_harness.exe, tests/adim16/harness/adim16_negative_empty_code.exe, tests/adim16/harness/adim16_negative_missing_location.exe, tools/FreeBASIC-1.10.1-win64/fbc.exe.

### `compiler/scripts/run_adim17_cli_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Add-Err, Run-Positive, Run-Negative.
Çağrı/yol başvuruları: bin/uxb.exe, bin\uxb.exe.

### `compiler/scripts/run_adim18_test_suite_release_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[int]$MaxTests = 0
[switch]$AllowSkips
[switch]$RequireBackendOutputs
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: .venv\Scripts\python.exe, build_64.bat, compiler/scripts/build_64.bat, compiler/scripts/build_uxb_main_64.bat, tools/control/uxb_expected_actual_compare.py, tools/control/uxb_run_layer_tests.py, tools/control/uxb_surface_test_generator.py, tools/release/uxb_release_gate.py.

### `compiler/scripts/run_adim19_20_21_contract_gates.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$NoRepair
[switch]$Strict
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\.venv\Scripts\python.exe, tools/control/uxb_copilot_task_boundary_gate.py, tools/control/uxb_layer_output_contract_gate.py, tools/control/uxb_surface_route_matrix_contract_gate.py.

### `compiler/scripts/run_adim19_surface_route_matrix_contract_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\.venv\Scripts\python.exe, tools/control/uxb_surface_route_matrix_contract_gate.py.

### `compiler/scripts/run_adim20_layer_output_contract_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\.venv\Scripts\python.exe, tools/control/uxb_layer_output_contract_gate.py.

### `compiler/scripts/run_adim21_copilot_task_boundary_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[string]$TaskDoc = ""
[string]$Step = ""
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\.venv\Scripts\python.exe, tools/control/uxb_copilot_task_boundary_gate.py.

### `compiler/scripts/run_adim22_full_layer_expected_suite.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[int]$MaxTests = 0
[string]$UxbExe = ""
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: .venv\Scripts\python.exe, build_64.bat, compiler/scripts/build_64.bat, compiler/scripts/build_uxb_main_64.bat, tools/control/uxb_expected_actual_compare.py, tools/control/uxb_run_layer_tests.py.

### `compiler/scripts/run_adim23_lifecycle_web_output_binding_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Resolve-RepoRoot.
Çağrı/yol başvuruları: build_64.bat.

### `compiler/scripts/run_adim24_js_source_emit_fix_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb/compiler/scripts/run_adim23_lifecycle_web_output_binding_gate.ps1.

### `compiler/scripts/run_adim25_26_27_close_gates.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_64.bat.

### `compiler/scripts/run_adim28_build_test_pipeline.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_64.bat, compiler/scripts/build_uxb_main_64.bat, uxb/compiler/scripts/build_uxb_main_64.bat, uxb/compiler/scripts/run_adim22_full_layer_expected_suite.ps1, uxb/compiler/scripts/run_adim25_26_27_close_gates.ps1, uxb\compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim28_runtime_dll_doctor.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: fbc.exe, tools/FreeBASIC-1.10.1-win64/fbc.exe.

### `compiler/scripts/run_adim29_all_runtime_ext_dll_doctor.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[switch]$Build
[switch]$StrictAll
```
Rutinler: Find-RepoRoot, CsvEscape.
Çağrı/yol başvuruları: uxb/runtime_ext/bigfp/build_bigfp_dll.bat, uxb/runtime_ext/fp128/build_fp128_dll.bat, uxb/runtime_ext/fp80/build_fp80_dll.bat, uxb/runtime_ext/uxaimath/build_uxaimath_dll.bat, uxb/runtime_ext/uxaimath/build_uxaimath_fallback_dll.bat, uxb/runtime_ext/uxcollections/build_uxcollections_dll.bat, uxb/runtime_ext/uxdataframe/build_uxdataframe_dll.bat, uxb/runtime_ext/uxdataset/build_uxdataset_dll.bat, uxb/runtime_ext/uxgraph/build_uxgraph_dll.bat, uxb/runtime_ext/uxgraph/build_uxgraph_fallback_dll.bat, uxb/runtime_ext/uxllama/build_uxllama_dll.bat, uxb/runtime_ext/uxmath/build_uxmath_dll.bat, uxb/runtime_ext/uxmathcore/build_uxmathcore_dll.bat, uxb/runtime_ext/uxmatrix/build_uxmatrix_dll.bat, uxb/runtime_ext/uxmatrix/build_uxmatrix_fallback_dll.bat, uxb/runtime_ext/uxnn/build_uxnn_dll.bat, uxb/runtime_ext/uxnn/build_uxnn_fallback_dll.bat, uxb/runtime_ext/uxnn2/build_uxnn2_dll.bat, uxb/runtime_ext/uxnn3/build_uxnn3_dll.bat, uxb/runtime_ext/uxonnx/build_uxonnx_dll.bat, uxb/runtime_ext/uxonnx2/build_uxonnx2_dll.bat, uxb/runtime_ext/uxstats/build_uxstats_dll.bat, uxb/runtime_ext/uxstats2/build_uxstats2_dll.bat, uxb/runtime_ext/uxtensor/build_uxtensor_dll.bat, uxb/runtime_ext/uxtensor/build_uxtensor_fallback_dll.bat.

### `compiler/scripts/run_adim2_differential_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_adim2_toolchain_gate.bat, uxb\tools\uxb_cli_pipeline_gate.py, uxb\tools\uxb_differential_runner.py.

### `compiler/scripts/run_adim2_toolchain_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_toolchain_doctor.py.

### `compiler/scripts/run_adim30_10step_chain_suite.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[int]$MaxTests = 0
[string]$UxbExe = ""
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: .venv\Scripts\python.exe, build_64.bat, compiler/scripts/build_uxb_main_64.bat, tools/control/uxb_10step_chain_runner.py.

### `compiler/scripts/run_adim31_after_patch_check.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: compiler\scripts\run_adim30_10step_chain_suite.ps1.

### `compiler/scripts/run_adim31b_canonical_check.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: compiler/scripts/run_adim30_10step_chain_suite.ps1.

### `compiler/scripts/run_adim32_force_rebuild_adim30.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: build_64.bat, compiler\scripts\build_uxb_main_64.bat, compiler\scripts\run_adim30_10step_chain_suite.ps1.

### `compiler/scripts/run_adim32b_strict_pass.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: .venv\Scripts\python.exe, bin/uxb.exe, compiler\scripts\build_uxb_main_64.bat, compiler\scripts\rotate_current_reports.ps1, tools/control/uxb_adim32b_strict_runner.py.

### `compiler/scripts/run_adim33_prelexer_meta_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: yok.

### `compiler/scripts/run_adim34_extended_meta_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: build_64.bat, compiler/scripts/build_uxb_main_64.bat, compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim35_big_number_suite.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: bin\uxb.exe, build_64.bat, compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_adim36_full_surface_library_suite.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[int]$MaxTests = 0
[string]$UxbExe = ""
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: .venv\Scripts\python.exe, build_64.bat, compiler\scripts\build_uxb_main_64.bat, compiler\scripts\rotate_current_reports.ps1, tools\control\uxb_adim36_full_surface_runner.py.

### `compiler/scripts/run_adim38_after_second_wave.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: compiler\scripts\rotate_current_reports.ps1, compiler\scripts\run_adim30_10step_chain_suite.ps1, compiler\scripts\run_adim32b_strict_pass.ps1, compiler\scripts\run_adim36_full_surface_library_suite.ps1.

### `compiler/scripts/run_adim40_after_report_driven_fixes.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: compiler\scripts\collect_latest_review_from_history.ps1, compiler\scripts\run_adim30_10step_chain_suite.ps1, compiler\scripts\run_adim32b_strict_pass.ps1, compiler\scripts\run_adim36_full_surface_library_suite.ps1.

### `compiler/scripts/run_adim41_cli_full_contract_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: tools\control\uxb_cli_full_contract_gate.py, uxb_cli_full_contract_gate.py.

### `compiler/scripts/run_adim42_source_driven_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: compiler\scripts\collect_latest_review_from_history.ps1, compiler\scripts\run_adim30_10step_chain_suite.ps1, compiler\scripts\run_adim32b_strict_pass.ps1, compiler\scripts\run_adim36_full_surface_library_suite.ps1.

### `compiler/scripts/run_adim43_src30_05_5_status_scan.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[string]$RepoRoot = "."
```
Rutinler: Find-UxbRoot.
Çağrı/yol başvuruları: scan_adim43_src30_05_5_status.py, src\tools\control\scan_adim43_src30_05_5_status.py, tools\control\scan_adim43_src30_05_5_status.py.

### `compiler/scripts/run_adim44_remaining_status_scan.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
[string]$RepoRoot = "."
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: scan_adim44_remaining_status.py, tools\control\scan_adim44_remaining_status.py.

### `compiler/scripts/run_adim45_error_system_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$NoRepair
```
Rutinler: Find-Root.
Çağrı/yol başvuruları: build_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe.

### `compiler/scripts/run_browser_from_source.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--compiler
--mode
--out-dir
--source
--uxb-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: run_browser_from_source.bat, src\main.exe, src\main_64.exe, tools\uxb_browser_build.py.

### `compiler/scripts/run_browser_hybrid_pro_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--mir-json
--mode
--no-node-check
--out-dir
--uxb-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_browser_build_pro.py.

### `compiler/scripts/run_browser_hybrid_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--backend-report-json-out
--dummy-import-func
--emit-browser
--emit-js
--emit-wasm
--emit-wat
--html-out
--js-out
--js-runtime-out
--manifest-out
--wasm-out
--wat-out
--wat2wasm
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, tools\wabt\bin\wasm-interp.exe, tools\wabt\bin\wasm-validate.exe, tools\wabt\bin\wat2wasm.exe.

### `compiler/scripts/run_browser_js_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--backend-report-json-out
--emit-browser
--emit-js
--html-out
--js-out
--js-runtime-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe.

### `compiler/scripts/run_browser_json_build.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--mir-json
--mode
--out-dir
--uxb-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: run_browser_json_build.bat, tools\uxb_browser_build.py.

### `compiler/scripts/run_browser_surface_contract.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--keyword-layer-csv
--language-surface-csv
--out-dir
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_surface_to_browser_contract.py.

### `compiler/scripts/run_browser_toolchain_install.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\install_browser_wasm_toolchain.ps1.

### `compiler/scripts/run_emit_js_transpiler.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--backend
--js-only
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_emit_js_transpiler.bat, uxb\bin\uxb.exe, uxb\tools\uxb_js_transpiler_wasm_backend.py.

### `compiler/scripts/run_emit_mir_x64_asm.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--codegen-source
--emit-x64-nasm
--emit-x64-nasm-out
--enable-mir-x64-experimental
--mir-full-json-out
--mir-verify
--x64-codegen-policy-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_emit_mir_x64_asm.bat, uxb\bin\uxb.exe.

### `compiler/scripts/run_emit_wasm_backend.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--backend
--emit-wasm
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_emit_wasm_backend.bat, uxb\bin\uxb.exe, uxb\tools\uxb_js_transpiler_wasm_backend.py.

### `compiler/scripts/run_emit_x64_ast_asm.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--codegen-source
--emit-x64-nasm
--emit-x64-nasm-out
--x64-codegen-policy-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_emit_x64_ast_asm.bat, uxb\bin\uxb.exe.

### `compiler/scripts/run_extfp_codegen_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--asm
--debug
--emit-x64-nasm
--emit-x64-nasm-out
--enable-extfp-runtime
--extfp-runtime-dir
--family
--json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\compiler\scripts\build_uxb_main_64.bat, uxb\runtime_ext\build_fp_runtime_all.bat, uxb\tools\uxb_extfp_codegen_audit.py.

### `compiler/scripts/run_final_ffi_quickjs_release_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root=(Resolve-Path (Join-Path $PSScriptRoot '..\..'))
[switch]$SkipCompilerBuild
[switch]$SkipLibraryBuild
[switch]$SkipQuickJsBuild
[switch]$SkipNativeX64
[switch]$SkipFullRegression
[switch]$SkipPackage
```
Rutinler: Invoke-Checked, Run-ScriptCandidate.
Çağrı/yol başvuruları: bin\uxb.exe, build_64.bat, build_64.ps1, cmd.exe, compiler\scripts\build_64.bat, compiler\scripts\build_64.ps1, compiler\scripts\build_freebasic_a_group.bat, compiler\scripts\build_freebasic_a_group.ps1, compiler\scripts\build_uxjsruntime.ps1, compiler\scripts\run_language_surface_full_matrix.bat, pwsh.exe, runtime_ext\uxffi\build_uxffi_dll.bat, runtime_ext\uxjsruntime\build_uxjsrt.bat, runtime_ext\uxjsruntime\build_uxjsrt.ps1, tests\libraries\ffi_final\test_uxffi_uxconfig_roundtrip.py, tests\libraries\uxjsruntime\test_generated_js_e2e.py, tests\libraries\uxjsruntime\test_uxjsrt.py, tools\diagnostics\verify_final_ffi_quickjs_release.py, tools\release\package_uxbasic_distribution_final.ps1, tools\tests\run_ffi_contract_fix.ps1, xtestx\_runners\run_xtestx_expected_tests.py.

### `compiler/scripts/run_full_fp_runtime_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--enable-extfp-runtime
--extfp-diagnostics
--extfp-policy-json-out
--extfp-runtime-dir
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\runtime_ext\build_fp_runtime_all.bat, uxb\tests\fp_runtime\build_and_run_bigfp_runtime_probe.bat.

### `compiler/scripts/run_imported_library_smokes.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--include-probes
--timeout
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_library_smoke_runner.py.

### `compiler/scripts/run_keyword_layer_matrix.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_keyword_layer_decision_gate.py, uxb\tools\uxb_keyword_layer_matrix.py.

### `compiler/scripts/run_language_surface_full_matrix.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_language_surface_full_matrix.py.

### `compiler/scripts/run_layer_json.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory = $true)] [string]$Source
[ValidateSet("AST", "HIR", "MIR", "ALL")] [string]$Layer = "ALL"
[string]$OutDir = "dist/vscode_json"
[ValidateSet("AST", "MIR")] [string]$InterpreterBackend = "AST"
[ValidateSet("AST", "MIR")] [string]$CodegenSource = "AST"
[string]$WorkspaceRoot = ""
```
Rutinler: Read-JsonSafe.
Çağrı/yol başvuruları: build_64.bat, reportJson.exe, workspace_root_helpers.ps1.

### `compiler/scripts/run_library_abi10_smoke.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[switch]$SkipWebFailClose
[switch]$SkipBuild
[switch]$RequireMirX64
```
Rutinler: Read-TextSafe, Invoke-UxbRaw, Run-Case.
Çağrı/yol başvuruları: Name.exe, Root\compiler\scripts\build_libraries.ps1, Root\tests\libraries\abi10\build_abi10_test_dll.ps1, bin\uxb.exe, program.exe.

### `compiler/scripts/run_library_uxpython_smoke.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[switch]$SkipBuild
[switch]$SkipWebFailClose
```
Rutinler: Read-TextSafe, Invoke-InterpreterCase.
Çağrı/yol başvuruları: Root\compiler\scripts\build_libraries.ps1, bin\uxb.exe, uxpython_x64_ast.exe.

### `compiler/scripts/run_localhost_bridge.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_localhost_bridge.py.

### `compiler/scripts/run_mir_x64_completion_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--codegen-source
--debug
--emit-x64-nasm
--emit-x64-nasm-out
--enable-mir-x64-experimental
--mir-verify
--x64-codegen-policy-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe.

### `compiler/scripts/run_mir_x64_prompt3_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--codegen-source
--debug
--emit-x64-nasm
--emit-x64-nasm-out
--enable-mir-x64-experimental
--mir-verify
--x64-codegen-policy-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\compiler\scripts\build_uxb_main_64.bat.

### `compiler/scripts/run_mir_x64_surface_audit.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_mir_x64_surface_audit.py.

### `compiler/scripts/run_post_quickjs_ffi_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\.."))
[string]$Python = "python"
[switch]$SkipCompilerBuild
[switch]$SkipLibraryBuild
[switch]$SkipNativeX64
[switch]$SkipQuickJsGeneratedE2E
```
Rutinler: Invoke-NativeChecked, Invoke-RepoBuildScript.
Çağrı/yol başvuruları: bin\uxb.exe, build_64.bat, build_64.ps1, cmd.exe, compiler\scripts\build_64.bat, compiler\scripts\build_64.ps1, compiler\scripts\build_freebasic_a_group.bat, compiler\scripts\build_freebasic_a_group.ps1, pwsh.exe, runtime_ext\uxffi\build_uxffi_dll.bat, runtime_ext\uxffi\build_uxffi_dll.ps1, tests\libraries\ffi_final\test_uxffi_uxconfig_roundtrip.py, tests\libraries\uxjsruntime\test_generated_js_e2e.py, tools\diagnostics\verify_post_quickjs_patch.py.

### `compiler/scripts/run_prompt0_baseline.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxbc_baseline_runner.py.

### `compiler/scripts/run_release_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--root
--strict
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\release\uxb_release_gate.py.

### `compiler/scripts/run_runtime_library_probes.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[string]$OnnxModel = ""
[string]$LlamaModel = ""
[string]$LlamaCli = ""
[switch]$SkipPython
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: cmd.exe, run_uxjsruntime_smoke.bat, run_uxpython_smoke.bat, tests\fp_runtime\build_and_run_bigfp_runtime_probe.bat, tests\fp_runtime\build_and_run_fp_runtime_probe.bat, tests\uxaimath\build_and_run_uxaimath_probe.bat, tests\uxcollections\build_and_run_uxcollections_probe.bat, tests\uxdataframe\build_and_run_uxdataframe_probe.bat, tests\uxdataset\build_and_run_uxdataset_probe.bat, tests\uxgraph\build_and_run_uxgraph_probe.bat, tests\uxllama\build_and_run_uxllama_probe.bat, tests\uxmath\build_and_run_uxmath_probe.bat, tests\uxmathcore\build_and_run_uxmathcore_probe.bat, tests\uxmatrix\build_and_run_uxmatrix_probe.bat, tests\uxnn2\build_and_run_uxnn2_probe.bat, tests\uxnn3\build_and_run_uxnn3_probe.bat, tests\uxnn\build_and_run_uxnn_probe.bat, tests\uxonnx2\build_and_run_uxonnx2_probe.bat, tests\uxonnx\build_and_run_uxonnx_probe.bat, tests\uxstats2\build_and_run_uxstats2_probe.bat, tests\uxstats\build_and_run_uxstats_probe.bat, tests\uxtensor\build_and_run_uxtensor_probe.bat.

### `compiler/scripts/run_stage4_apply_full_safe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--apply
--move-root-src-duplicate
--move-tests-to-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_stage4_source_artifact_audit.py.

### `compiler/scripts/run_stage4_apply_move_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--apply
--move-tests-to-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_stage4_source_artifact_audit.py.

### `compiler/scripts/run_stage4_audit.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_stage4_source_artifact_audit.py.

### `compiler/scripts/run_step1_surface_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\audit\uxb_build_keyword_layer_matrix.py, tools\audit\uxb_keyword_layer_gate.py.

### `compiler/scripts/run_step1_surface_matrix.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\audit\uxb_build_keyword_layer_matrix.py.

### `compiler/scripts/run_step2_ast_contract_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\audit\uxb_ast_contract_build_matrix.py, tools\audit\uxb_ast_contract_collect_contract_nodes.py, tools\audit\uxb_ast_contract_collect_handlers.py, tools\audit\uxb_ast_contract_collect_parser_nodes.py, tools\audit\uxb_ast_contract_fake_status_scan.py, tools\audit\uxb_ast_contract_gate.py.

### `compiler/scripts/run_step2_ast_contract_matrix.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\audit\uxb_ast_contract_build_matrix.py.

### `compiler/scripts/run_step2_ast_json_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--ast-contract-check
--ast-contract-json-out
--ast-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe.

### `compiler/scripts/run_step2_mir_lowering_cli_audit.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_language_surface_full_matrix.bat, uxb\tools\uxb_step2_mir_lowering_cli_audit.py.

### `compiler/scripts/run_step3_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: compiler\scripts\run_step3_semantic_type_layout_gate.bat.

### `compiler/scripts/run_step3_project_runner.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--alias-layer
--alias-spec
--no-alias-layer
--project
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: run_step3_project_runner.bat, uxb\tools\uxb_differential_project_runner.py.

### `compiler/scripts/run_step3_semantic_type_layout_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--layout-json-out
--no-exe
--semantic-json-out
--target
--type-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: run_step3_semantic_type_layout_gate.bat, uxbasic.exe.

### `compiler/scripts/run_step4_type_class_ffi_audit.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_workspace_clean_guard.bat, uxb\tools\uxb_step4_type_class_ffi_audit.py.

### `compiler/scripts/run_step5_final_close.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_step5_fp_completion_audit.bat, uxb\compiler\scripts\run_workspace_clean_guard.bat, uxb\tools\uxb_codegen_regression_guard.py.

### `compiler/scripts/run_step5_fp_completion_audit.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--current
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_workspace_clean_guard.bat, uxb\tools\uxb_codegen_regression_guard.py, uxb\tools\uxb_step5_fp_completion_audit.py.

### `compiler/scripts/run_step6_release_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--max-tests
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_expected_runner.py, uxb\tools\uxb_layer_gate.py, uxb\tools\uxb_prior_step_gap_audit.py, uxb\tools\uxb_release_gate.py, uxb\tools\uxb_test_matrix_linker.py.

### `compiler/scripts/run_step7_final_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--dry-run
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\compiler\scripts\run_step5_final_close.bat, uxb\compiler\scripts\run_step6_release_gate.bat, uxb\compiler\scripts\run_workspace_clean_guard.bat, uxb\tools\uxb_final_gap_audit.py, uxb\tools\uxb_final_merge.py, uxb\tools\uxb_ide_command_contract.py, uxb\tools\uxb_step7_gate_compose.py, uxb\tools\uxb_vscode_contract_audit.py.

### `compiler/scripts/run_surface_suite.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--root
--strict
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\control\uxb_expected_actual_compare.py, uxb\tools\control\uxb_run_layer_tests.py, uxb\tools\control\uxb_surface_test_generator.py.

### `compiler/scripts/run_uxaimath_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\tests\uxaimath\build_and_run_uxaimath_probe.bat.

### `compiler/scripts/run_uxb_ast_alias_overlay.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--console-mode
--execmem
--interpreter-backend
--out
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_uxb_ast_alias_overlay.bat, uxb\bin\uxb.exe, uxb\tools\uxb_alias_overlay_preprocessor.py.

### `compiler/scripts/run_uxb_mir_alias_overlay.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--console-mode
--execmem
--interpreter-backend
--mir-verify
--out
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, run_uxb_mir_alias_overlay.bat, uxb\bin\uxb.exe, uxb\tools\uxb_alias_overlay_preprocessor.py.

### `compiler/scripts/run_uxcollections_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--build-x64
--build-x64-out
--codegen-source
--console-mode
--execmem
--interpreter-backend
--mir-verify
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \uxcollections_x64.exe, bin\uxb.exe, tests\uxcollections\build_and_run_uxcollections_probe.bat.

### `compiler/scripts/run_uxdataframe_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--build-x64
--build-x64-out
--codegen-source
--console-mode
--execmem
--interpreter-backend
--mir-verify
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \uxdataframe_x64.exe, bin\uxb.exe, powershell.exe, runtime_ext\uxdataframe\build_uxdataframe_dll.bat, runtime_ext\uxdataframe\fetch_uxdataframe_duckdb_deps.ps1, tests\uxdataframe\build_and_run_uxdataframe_probe.bat.

### `compiler/scripts/run_uxdataset_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\tests\uxdataset\build_and_run_uxdataset_probe.bat.

### `compiler/scripts/run_uxgraph_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxgraph\build_and_run_uxgraph_probe.bat.

### `compiler/scripts/run_uxllama_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--debug
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxllama\build_and_run_uxllama_probe.bat.

### `compiler/scripts/run_uxmath_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxmath\build_and_run_uxmath_probe.bat.

### `compiler/scripts/run_uxmathcore_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\tests\uxmathcore\build_and_run_uxmathcore_probe.bat.

### `compiler/scripts/run_uxmatrix_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxmatrix\build_and_run_uxmatrix_probe.bat.

### `compiler/scripts/run_uxnn2_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxnn2\build_and_run_uxnn2_probe.bat.

### `compiler/scripts/run_uxnn3_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxnn3\build_and_run_uxnn3_probe.bat.

### `compiler/scripts/run_uxnn_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxnn\build_and_run_uxnn_probe.bat.

### `compiler/scripts/run_uxonnx2_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxonnx2\build_and_run_uxonnx2_probe.bat.

### `compiler/scripts/run_uxonnx_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\runtime_ext\uxonnx\fetch_uxonnx_deps.bat, uxb\tests\uxonnx\build_and_run_uxonnx_probe.bat.

### `compiler/scripts/run_uxstats2_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\tests\uxstats2\build_and_run_uxstats2_probe.bat.

### `compiler/scripts/run_uxstats_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--execmem
--interpreter-backend
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\tests\uxstats\build_and_run_uxstats_probe.bat.

### `compiler/scripts/run_uxtensor_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_compiler_64.bat, uxb\bin\uxb.exe, uxb\build\uxb_main_64.exe, uxb\tests\uxtensor\build_and_run_uxtensor_probe.bat.

### `compiler/scripts/run_wasm_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--dummy-import-func
--emit-wasm
--emit-wat
--manifest-out
--wasm-out
--wasm-report-json-out
--wat-out
--wat2wasm
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, tools\wabt\bin\wasm-interp.exe, tools\wabt\bin\wasm-validate.exe, tools\wabt\bin\wat2wasm.exe.

### `compiler/scripts/run_webgpu_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--mir-json
--mode
--no-node-check
--out-dir
--uxb-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_browser_build_pro.py.

### `compiler/scripts/run_workspace_clean_guard.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: uxb\tools\uxb_workspace_clean_guard.py.

### `install_vscode_extension_local.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0vscode-extension\scripts\install_local.ps1, powershell.exe.

### `LOCAL_PATCH_AGENT.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \tools\uxb_local_patch_agent.py.

### `run_adim36_full_surface_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--max-tests
--root
--uxb-exe
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\build_64.bat, bin\uxb.exe, dp0bin\uxb.exe, dp0tools\control\uxb_adim36_full_surface_runner.py, run_adim36_full_surface_tests.bat, tools\control\uxb_adim36_full_surface_runner.py.

### `run_all_source_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
%~1
%~2
--exe
--fail-on-any
--limit
--mode
--paths
--quick
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\build_64.bat, bin\uxb.exe, dp0tools\tests\uxb_discover_and_run_all_sources.py, run_all_source_tests.bat.

### `run_all_yama_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--exe
--suite
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, dp0tools\tests\uxb_all_yama_tests.py.

### `run_final_ffi_quickjs_release.cmd`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \compiler\scripts\run_final_ffi_quickjs_release_gate.ps1, pwsh.exe.

### `run_final_ffi_quickjs_release_no_package.cmd`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \compiler\scripts\run_final_ffi_quickjs_release_gate.ps1, pwsh.exe.

### `run_post_quickjs_ffi_gate.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\run_post_quickjs_ffi_gate.ps1.

### `run_runtime_toolchain_doctor.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0tools\tests\uxb_runtime_toolchain_doctor.py.

### `run_uxb_ast.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--alias-layer
--console-mode
--interpreter-backend
--no-alias-layer
--out
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0bin\uxb.exe, run_uxb_ast.bat, uxb\tools\uxb_alias_overlay_preprocessor.py.

### `run_uxb_derin_analiz.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0uxb_derin_analiz.py.

### `RUN_UXB_ECOSYSTEM_DOCTOR.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0tools\library_tools\uxb_ecosystem_doctor.py.

### `run_uxb_mir.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--alias-layer
--exe
--help
--no-alias-layer
--out
--out-root
--run-id
--source
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\build_64.bat, bin\uxb.exe, run_uxb_mir.bat, tools\uxb_alias_overlay_preprocessor.py.

### `run_uxbrarp.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: run_uxbrarp.bat, tools\tools\uxbrarp.py, tools\uxbrarp.py, uxbrarp.py.

### `RUN_UXCLAZZ_UXBDLL_WINDOWS_TESTS.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$UxbExe = ""
[switch]$SkipUxclzBuild
[switch]$SkipDllBuild
[switch]$SkipHostTests
[switch]$Yes
```
Rutinler: Confirm-Step.
Çağrı/yol başvuruları: .\build\uxscalar_module_smoke_x64\program.exe, .\runtime_ext\uxclz\build_uxclz.bat, .\tools\tests\verify_uxclazz_uxbdll_patch.py, .\tools\uxbdll\uxbdll.py, .\tools\uxclazz\uxclazz.py, bin\uxb.exe, compiler\uxb.exe, uxb.exe.

### `run_uxjsruntime_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\build_uxjsruntime.ps1, powershell.exe.

### `run_uxpython_smoke.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0compiler\scripts\run_library_uxpython_smoke.ps1, powershell.exe.

### `run_uxwasmrt_gate.cmd`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0run_uxwasmrt_gate.ps1, powershell.exe, pwsh.exe.

### `run_uxwasmrt_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ''
[switch]$SkipCompilerBuild
[switch]$SkipUxbasicSmoke
[switch]$SkipCompilerGeneratedE2E
[switch]$SkipBrowserSmoke
```
Rutinler: Invoke-NativeStep, Write-FailureReport.
Çağrı/yol başvuruları: .\build_64.bat, .\tests\libraries\uxwasmrt\test_uxwasmrt.py, .\tools\tests\verify_uxwasmrt_patch.py, bin\uxb.exe, cmd.exe, node.exe, run_generated.py, runtime_ext\uxwasmrt\build_uxwasmrt.ps1, runtime_ext\uxwasmrt\fetch_wasm_deps.ps1, tools\wabt\bin\wasm-validate.exe, tools\wabt\bin\wat2wasm.exe.

### `run_yama6_interpreter_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--root
--uxb
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, tools\tests\run_yama6_interpreter_tests.py.

### `run_yama6_native_x64_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--root
--uxb
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, tools\tests\run_yama6_native_x64_tests.py.

### `run_yama6_runtime_abi_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\tests\check_yama6_runtime_dll.py.

### `run_yama7_libuv_backend_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--expect-backend
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: native\uxb_runtime\build_runtime_dll_libuv.bat, tools\tests\check_yama6_runtime_dll.py.

### `run_yama8_tbb_backend_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--expect-backend
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: native\uxb_runtime\build_runtime_dll_tbb.bat, tools\tests\check_yama6_runtime_dll.py.

### `tests/abi_model/run_abi_model_tests.ps1`

S-079 tur ABI (SIZEOF, F80 yuk 10 / adim 16): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\abi_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/array_bounds/run_array_bounds_tests.ps1`

S-101 LBOUND/UBOUND: her test AST, canonical-MIR, native x64 (bld), legacy AST-x64 ve JS (jsw + node) motorlarinda calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir. expected/<ad>.engines.txt: yalniz o motorlar ("AST MIR x64 AST-x64 JS"). expected/<ad>.contains.txt: "MOTOR=alt dize" - o motorun sonucu birebir degil, bu dizeyi ICERMELI (net red iletileri). WASM/WAT: derleme zamani sinirli diziler sabite katlanir (wasm_model paketi); calisma zamani sinirli dizi net reddedilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\array_bounds"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/array_params/run_array_param_tests.ps1`

S-068 dizi parametreleri (arr AS T[]) + dizi argumani dogrulamasi: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\array_params"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/basicCodeTests/run_basiccodetest_matrix.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$CompilerPath = ".\build\uxbasic_ffi_gui.exe"
[string]$SourceGlob = "*.bas"
[string]$OutRoot = "tests\basicCodeTests\out_matrix"
[switch]$RunNativeExe
[switch]$IncludeExternalDllProbes
[switch]$IncludeInteractive
```
Rutinler: Resolve-CompilerPath, Invoke-Step, Test-ExternalProbe, Test-InteractiveProbe, Test-NativeRunSafe.
Çağrı/yol başvuruları: .\build\uxbasic_ffi_gui.exe, .\uxbasic.exe, program.exe.

### `tests/check_yama2_task_ast_json.py`

Yama-2 task AST denetleyicisi. Bir veya birden fazla ast.json dosyasini birlikte okur. EVENT/PIPE/THREAD/PARALEL node turlerinin tumunu ayni tek dosyada aramaz; run_yama2_task_tests.bat tarafindan uretilen tum AST dosyalarini birlikte denetler.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: walk, load_nodes, norm, main.
Çağrı/yol başvuruları: run_yama2_task_tests.bat, tools/tests/check_yama2_task_ast_json.py.

### `tests/claude_val_ref_20261117/js/build_p0p1a.py`

kaynaklari uretilmis .fbs'ten geri kur (kaynak dosyalar S-737'yi kaybetmisti)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: /.exe.

### `tests/claude_val_ref_20261117/js/build_p1b.py`

1 lexer: NAN / INF tirnaksiz anahtar kelime (TRUE/FALSE gibi) 2 parser: NAN -> VAL(""), INF -> VAL("1e999"); tip F64, alti motorda yeni runtime gerekmez

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/claude_val_ref_20261117/js/extract_val.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/claude_val_ref_20261117/js/gen_inputs.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/claude_val_ref_20261117/js/lib.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: read, write, edit, rev_embed, gen_js, gen_wasm.
Çağrı/yol başvuruları: /tools/js_runtime/generate_js_runtime_fbs.py, /tools/maintenance/uxb_wasm_value_runtime.py, spec.loader.exe, sys.exe.

### `tests/cli_flags/run_cli_flag_tests.ps1`

CLI bayrak/fiil testleri (Mete'nin CLI denetim programinin ilk parcasi): her durum uxb'yi verilen argumanlarla calistirir; cikis kodu ve (birlesik stdout+stderr icinde) beklenen metin denetlenir. Sonsuz donguler zaman asimiyla kesilir. Kendi build klasorlerini gecici bir --out-root'a yonlendir (sarmalayici .cmd zaten yapiyorsa ekleme)

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\cli_flags"
[switch]$OnlyResponse
```
Rutinler: Invoke-Uxb.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.cmd.

### `tests/cli_mir_semantic/historical/run_tests_pre_case_normalization.py`

S-024: typed MIR verification must include the semantic gate on every CLI alias.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/cli_mir_semantic/run_cli_mir_semantic_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_tests.py.

### `tests/cli_mir_semantic/run_tests.py`

S-024: typed MIR verification must include the semantic gate on every CLI alias.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/cli_mir_semantic/run_web_report_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_web_reports.py.

### `tests/cli_mir_semantic/run_web_reports.py`

S-027: verify emission evidence separately from actual JS/WASM execution.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main, run.
Çağrı/yol başvuruları: tools/wabt/bin/wasm-validate.exe, tools/wabt/bin/wat2wasm.exe.

### `tests/compiler_consolidation/run_consolidation_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
[string]$TestRoot='.\tests\compiler_consolidation'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_consolidation_tests.py, run_diagnostic_contract_tests.py, run_matrix_export_tests.py.

### `tests/compiler_consolidation/run_consolidation_tests.py`

Run real compiler/native processes, compare exact output and preserve JSON evidence.

```text
ap.add_argument('--compiler', default=str(ROOT / 'bin' / 'uxb.exe'))
ap.add_argument('--report', required=True)
ap.add_argument('--runtime-dir')
artifacts.add_argument('--temp-builds', dest='temp_builds', action='store_true', default=True, help='Default: remove compiler/program artifacts after preserving JSON evidence and hashes.')
artifacts.add_argument('--keep-builds', dest='temp_builds', action='store_false', help='Keep diagnostic binaries under build/test_outputs, never in reports.')
ap.add_argument('--only', nargs='*', default=list(EXPECTED) + list(EXPECTED_ERROR))
ap.add_argument('--engines', nargs='*')
```
Rutinler: norm, invoke, build_probe, main.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, program.exe, uxb.exe, wat2wasm.exe.

### `tests/compiler_consolidation/run_diagnostic_contract_tests.py`

Exercise diagnostic CLI output, requested logs and controlled I/O failures.

```text
parser.add_argument('--compiler', required=True)
parser.add_argument('--report', required=True)
parser.add_argument('--runtime')
parser.add_argument('--with-iff', action='store_true')
```
Rutinler: json_records, main, invoke.
Çağrı/yol başvuruları: diagnostic_record_probe.exe, fbc64.exe, sys.exe.

### `tests/compiler_consolidation/run_host_package_contract.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory)][string]$Uxb
[string]$Objdump = 'C:/msys64/ucrt64/bin/objdump.exe'
[string]$Report = 'reports/workspace_maintenance/host_package_contract.json'
```
Rutinler: Check.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/objdump.exe, UXB-Common.ps1, build_64.ps1, compiler/scripts/build_c_full_api.ps1, compiler/scripts/build_cbase_libraries.ps1, compiler/scripts/build_uxb_main_64.ps1, tests/libraries/uxgsl/run_uxgsl_smoke_tests.ps1, tests/run_all_model_tests.ps1.

### `tests/compiler_consolidation/run_matrix_export_tests.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
ap.add_argument('--compiler', required=True)
ap.add_argument('--report', required=True)
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/compiler_consolidation/run_runtime_variant_tests.py`

Run each runtime variant in its own process, including real task callbacks.

```text
parser.add_argument('--root')
parser.add_argument('--full')
parser.add_argument('--report')
parser.add_argument('--child')
```
Rutinler: child, main, callback.
Çağrı/yol başvuruları: sys.exe.

### `tests/const_scope/run_const_scope_tests.ps1`

S-140: CONST kapsami. Modul duzeyi, NAMESPACE ve rutin ici sabitler (tamsayi, F64, STRING) ilgili kapsamda gorunur; ayni adli parametre/yerel sabiti golgeler. AST, canonical-MIR, native x64 (bld), legacy AST-x64 ve JS (node) ayni programla, ayni expected/<ad>.txt ile birebir karsilastirilir. expected/<ad>.engines.txt varsa yalniz o motorlar. Bir program sonsuz donguye girerse (eski legacy hatasi: namespace sabitli FOR) kosucu kilitlenmesin: sure asiminda oldurulur.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\const_scope"
```
Rutinler: Norm, Run-Exe.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/coordination_20260913/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0s064_reg4.exe.

### `tests/coordination_20260913/run_native_build_probe.py`

Build and RUN both native routes in fresh, nested paths containing spaces.

```text
parser.add_argument('--cwd', type=Path, default=root)
parser.add_argument('--compiler', type=Path, default=root / 'bin/uxb.exe')
```
Rutinler: run.
Çağrı/yol başvuruları: bin/uxb.exe, probe.exe.

### `tests/coordination_20260913/run_wat_memory_probe.py`

Compile the real FreeBASIC emitter, validate its WASM and execute memory operations.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: run.
Çağrı/yol başvuruları: emit.exe, tools/FreeBASIC-1.10.1-win64/fbc64.exe, tools/wabt/bin/wasm-validate.exe, tools/wabt/bin/wat2wasm.exe.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_both_build/both_compare/ast_exe/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_both_build/both_compare/mir_exe/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s025_both_build/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_both_build/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_both_build/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_both_build/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_inf_both/both_compare/ast_exe/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_inf_both/both_compare/mir_exe/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s025_inf_both/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/coordination_20260913/s025_inf_both/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/coordination_20260913/s025_inf_both/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/coordination_20260913/s025_inf_both/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0program.exe.

### `tests/coordination_20260913/s028_log_probe.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
p.add_argument('--compiler', type=Path, default=root / 'bin/uxb.exe')
p.add_argument('--expect-failure', action='store_true')
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin/uxb.exe, lifecycle.exe, tools/FreeBASIC-1.10.1-win64/fbc64.exe.

### `tests/coordination_20260913/s028_output_probe.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
p.add_argument('--compiler', type=Path, default=root / 'bin/uxb.exe')
```
Rutinler: probe.
Çağrı/yol başvuruları: bin/uxb.exe.

### `tests/coordination_20260913/s040_scope_probe.py`

End-to-end coverage scope regression; preserve fixtures/reports for review.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: run.
Çağrı/yol başvuruları: sys.exe, uxb_full_coverage_analyzer.py.

### `tests/coordination_20260913/s042_extract_and_diff.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/declare_siki/run_declare_siki_tests.ps1`

S-544, Mete 2026-10-28: DECLARE optional, including forward calls. Historical neg_ forward-use fixtures now require actual successful output. Explicit missing definitions and signature mismatches remain errors. Kosucu tests\oop_parity ile ortaktir (ayni biçim); yalniz test koku farklidir.

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\oop_parity\run_oop_parity_tests.ps1, .\bin\uxb.exe.

### `tests/diagnostics/run_const_write_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_json_control_byte_tests.py`

Run real interpreter programs; require strict, lossless JSON control-byte reports.

```text
ap.add_argument('--uxb', required=True)
ap.add_argument('--output', required=True)
```
Rutinler: main, check.
Çağrı/yol başvuruları: yok.

### `tests/diagnostics/run_parenless_call_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_report_lifecycle_tests.py`

Do failed invocations replace stale PASS reports without claiming execution success?

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main, check, invoke.
Çağrı/yol başvuruları: yok.

### `tests/diagnostics/run_s219_rotate_width_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/diagnostics/run_s443_magic_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s444_js_exception_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s445_dll_type_list_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check, RunReject.
Çağrı/yol başvuruları: .\bin\uxb.exe, s445.exe.

### `tests/diagnostics/run_s446_f32_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s459_mixed_numeric_string_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s464_interpreter_compare_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, CheckCompare.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s480_ast_regression_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s497_field_bitwise_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/diagnostics/run_s498_runtime_diagnostic_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s499_libtype_target_gate_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Alias('Uxb')][string]$Compiler = 'bin/uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin/uxb.exe.

### `tests/diagnostics/run_s500_libtype_diagnostic_consistency_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s502_f32_array_direct_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s503_f32_storage_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s504_f64_compare_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s505_unary_comparison_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/diagnostics/run_s506_float_to_integer_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s508_fix_type_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_s510_mir_f32_rounding_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Norm, Check.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/diagnostics/run_union_overlay_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check.
Çağrı/yol başvuruları: .\bin\uxb.exe, tools\wabt\bin\wat2wasm.exe, union_overlay.exe.

### `tests/dosya_tutamaci/run_dosya_tutamaci_tests.ps1`

S-548 / S-549: FREEFILE ve FILE_HANDLE. Her program AST, MIR, native x64 (bld), eski AST-x64 ve istege bagli JS / WASM'da kosulur (expected\<ad>.engines.txt); cikti expected\<ad>.txt ile birebir ya da expected\<ad>.contains.txt (motor=metin) ile karsilastirilir. Dosya yazan programlar icin HER program kendi gecici calisma dizininde kosar (olusan dosyalar depoyu ve diger kosulari kirletmez, out\ klasorunu paylasan koşucularla da cakismaz); bu yuzden her yol mutlaktir.

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: Norm, Kos, Motor.
Çağrı/yol başvuruları: .\bin\uxb.exe, m.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/each_typed_20261116/audit_rejection_json.py`

Audit the existing 78 captured rejections without invoking a compiler.  Terminal JSON, sidecar JSON and source-program oracles are independent inputs. This does not certify positive language support or diagnostic-code specificity.

```text
parser.add_argument('--results', required=True, type=Path)
parser.add_argument('--source-oracles', required=True, type=Path)
parser.add_argument('--compiler-sha256', required=True)
parser.add_argument('--out', required=True, type=Path)
```
Rutinler: digest, json_stream, signature, audit_row, main.
Çağrı/yol başvuruları: yok.

### `tests/each_typed_20261116/run_assignment_rejections.py`

Measure EACH assignment rejection and structured diagnostics in six frontends.  Reuses the six-engine runner's bounded subprocess/hash helpers. Rejection is never recorded as positive feature support. Inputs and raw JSON are preserved.

```text
parser.add_argument('--compiler', required=True, type=Path)
parser.add_argument('--manifest', required=True, nargs='+', type=Path)
parser.add_argument('--out', required=True, type=Path)
```
Rutinler: main.
Çağrı/yol başvuruları: spec.loader.exe, tests/support/run_six_engine_parity.py, tools/wabt/bin/wat2wasm.exe.

### `tests/ecosystem/run_ecosystem_hardening.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root=''
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: test_ecosystem_hardening.py, tools\library_tools\uxb_library_source_gate.py.

### `tests/ecosystem/test_ecosystem_hardening.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: load, main.
Çağrı/yol başvuruları: spec.loader.exe, sys.exe, tools/library_tools/uxb_ecosystem_doctor.py, tools/library_tools/uxb_library_build.py.

### `tests/enum_tests/basicCodeTests/run_basiccodetest_matrix.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$CompilerPath = ".\build\uxbasic_ffi_gui.exe"
[string]$SourceGlob = "*.bas"
[string]$OutRoot = "tests\basicCodeTests\out_matrix"
[switch]$RunNativeExe
[switch]$IncludeExternalDllProbes
[switch]$IncludeInteractive
```
Rutinler: Resolve-CompilerPath, Invoke-Step, Test-ExternalProbe, Test-InteractiveProbe, Test-NativeRunSafe.
Çağrı/yol başvuruları: .\build\uxbasic_ffi_gui.exe, .\uxbasic.exe, program.exe.

### `tests/enum_tests/fp_runtime/build_and_run_bigfp_runtime_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \bigfp_runtime_probe.exe, \msys64\ucrt64\bin\gcc.exe, uxb\runtime_ext\bigfp\build_bigfp_dll.bat.

### `tests/enum_tests/fp_runtime/build_and_run_fp_runtime_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \fp_runtime_probe.exe, \msys64\ucrt64\bin\gcc.exe, uxb\runtime_ext\build_fp_runtime_all.bat.

### `tests/enum_tests/trace/trace_smoke_compile.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--hook-trace
--layer-timing-json-out
--session-live-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, build\uxb_main_64.exe, compiler\scripts\build_uxb_main_64.bat.

### `tests/enum_tests/uxaimath/build_and_run_uxaimath_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxaimath_dll_probe.exe, uxb\runtime_ext\uxaimath\build_uxaimath_dll.bat, uxb\runtime_ext\uxaimath\build_uxaimath_fallback_dll.bat.

### `tests/enum_tests/uxcollections/build_and_run_uxcollections_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--cflags
--libs
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \msys64\ucrt64\bin\pkg-config.exe, \uxcollections_probe.exe, uxb\runtime_ext\uxcollections\build_uxcollections_dll.bat.

### `tests/enum_tests/uxdataframe/build_and_run_uxdataframe_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxdataframe_probe.exe, uxb\runtime_ext\uxdataframe\build_uxdataframe_dll.bat.

### `tests/enum_tests/uxdataset/build_and_run_uxdataset_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxdataset_probe.exe, uxb\runtime_ext\uxdataset\build_uxdataset_dll.bat.

### `tests/enum_tests/uxgraph/build_and_run_uxgraph_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxgraph_dll_probe.exe, uxb\runtime_ext\uxgraph\build_uxgraph_dll.bat.

### `tests/enum_tests/uxllama/build_and_run_uxllama_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxllama_dll_probe.exe, uxb\runtime_ext\uxllama\build_uxllama_dll.bat.

### `tests/enum_tests/uxmath/build_and_run_uxmath_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmath_dll_probe.exe, uxb\runtime_ext\uxmath\build_uxmath_dll.bat.

### `tests/enum_tests/uxmathcore/build_and_run_uxmathcore_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmathcore_probe.exe, uxb\runtime_ext\uxmathcore\build_uxmathcore_dll.bat.

### `tests/enum_tests/uxmatrix/build_and_run_uxmatrix_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmatrix_probe.exe, uxb\runtime_ext\uxmatrix\build_uxmatrix_dll.bat, uxb\runtime_ext\uxmatrix\build_uxmatrix_fallback_dll.bat.

### `tests/enum_tests/uxnn/build_and_run_uxnn_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxnn_dll_probe.exe, uxb\runtime_ext\uxnn\build_uxnn_dll.bat, uxb\runtime_ext\uxnn\build_uxnn_fallback_dll.bat.

### `tests/enum_tests/uxnn2/build_and_run_uxnn2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, uxb\dist\runtime_ext\uxnn2_dll_probe.exe, uxb\runtime_ext\uxnn2\build_uxnn2_dll.bat.

### `tests/enum_tests/uxnn3/build_and_run_uxnn3_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxnn3_dll_probe.exe, uxb\runtime_ext\uxnn3\build_uxnn3_dll.bat.

### `tests/enum_tests/uxonnx/build_and_run_uxonnx_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxonnx_probe.exe, uxb\runtime_ext\uxonnx\build_uxonnx_dll.bat.

### `tests/enum_tests/uxonnx2/build_and_run_uxonnx2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, uxb\dist\runtime_ext\uxonnx2_probe.exe, uxb\runtime_ext\uxonnx2\build_uxonnx2_dll.bat, uxb\runtime_ext\uxonnx2\fetch_uxonnx2_deps.bat.

### `tests/enum_tests/uxstats/build_and_run_uxstats_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxstats_dll_probe.exe, uxb\runtime_ext\uxstats\build_uxstats_dll.bat.

### `tests/enum_tests/uxstats2/build_and_run_uxstats2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxstats2_dll_probe.exe, uxb\runtime_ext\uxstats2\build_uxstats2_dll.bat.

### `tests/enum_tests/uxtensor/build_and_run_uxtensor_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxtensor_probe.exe, uxb\runtime_ext\uxtensor\build_uxtensor_dll.bat.

### `tests/exceptions_cross/run_exceptions_cross_tests.ps1`

S-160: THROW/ASSERT istisnasi rutin sinirini gecer (cagirandaki TRY yakalar; TRY disinda program durur; gorevde gorev hatasi). Kosucu tests/task_model ile ayni; ek: expected/<ad>.absent.txt satirlari hicbir motorun ciktisinda gecmemeli. expected/_engines.txt  : motor basina durum, "MOTOR=run" veya "MOTOR=reject" (S-030 faz durumu; tek yerde tutulur). run    -> cikti expected/<ad>.txt ile birebir ayni olmali (ya da <ad>.contains.txt'deki o motor satirini icermeli). reject -> motor TEMIZ reddetmeli: sonuc "ERROR:" icermeli ve "Execution completed successfully" icermemeli (sessiz yanlis sonuc yasak). Red metni kasten sabitlenmez; acik red iletileri Faz 1B/2'de eklenince _engines.txt "MOTOR=reje

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\exceptions_cross"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe, eng.exe.

### `tests/float_text/run_float_text_tests.ps1`

S-142b: ondalik sayi metni her motorda ayni kural: tipin izin verdigi hane sayisi (F64 16, F32 7), ilave sifir yok, us en az iki haneli ("1e+20"), inf/nan yazimi. AST, canonical-MIR, native x64 (bld), legacy AST-x64 ve JS (node) ayni programla, ayni expected/<ad>.txt ile birebir karsilastirilir. expected/<ad>.engines.txt varsa yalniz o motorlar.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\float_text"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/fp_runtime/build_and_run_bigfp_runtime_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \bigfp_runtime_probe.exe, \msys64\ucrt64\bin\gcc.exe, uxb\runtime_ext\bigfp\build_bigfp_dll.bat.

### `tests/fp_runtime/build_and_run_fp_runtime_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \fp_runtime_probe.exe, \msys64\ucrt64\bin\gcc.exe, uxb\runtime_ext\build_fp_runtime_all.bat.

### `tests/iterators/run_iterator_tests.ps1`

S-038 iterator sozlesmesi (FOR EACH / DO EACH: LIST, SET, DICT, dizi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\iterators"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/knowledge_pipeline/check_trained_model.py`

Exercise local trained coder; reuse the six-engine acceptance runner.

```text
parser.add_argument('--model', default='uxb-coder')
parser.add_argument('--compiler', type=Path, required=True)
parser.add_argument('--runtime', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: sys.exe, tests/turkce_ad/run_tests.py.

### `tests/knowledge_pipeline/test_agent_purpose_cache.py`

Legacy/night-review cache interoperability; no provider or model is run.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: record, test_old_and_new_producer_schemas_remain_drafts, test_malformed_and_uncertain_records_are_not_success, test_valid_flag_is_not_truthy_text, test_unknown_runtime_label_is_not_uncertain_model_answer, test_body_identity_and_full_file_hash_remain_required, test_agent_pack_reports_invalid_record_and_writes_both_schemas.
Çağrı/yol başvuruları: UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_ajan_paketi.py, spec.loader.exe, uxb_ajan_paketi.py.

### `tests/knowledge_pipeline/test_cloud_current_references.py`

Current report provenance and real grouped splits, using a tiny isolated corpus.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: temporary, put, reference_fixture, test_reference_archive_preserves_sft_and_verifies_payloads, test_reference_export_rejects_stale_index, test_reference_export_cannot_overwrite_existing_sft_directory, test_reference_snapshot_reports_concurrent_edit_with_original_hash, test_only_named_documents_enter_as_unverified_dated_references, test_empty_secret_and_overlong_or_unfilled_sections_are_excluded, test_changed_snapshot_is_rejected_without_relabelling_it, prepare_build, validation_answer, test_real_split_keeps_duplicate_reference_response_in_one_group, test_edit_after_reference_read_stops_publication, concurrent_edit, change_after_read.
Çağrı/yol başvuruları: db.exe, not_an_executable.exe, spec.loader.exe, tools/maintenance/uxb_cloud_training.py.

### `tests/knowledge_pipeline/test_hybrid_contract.py`

Failure and context-budget contracts; no model quality is inferred here.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: test_definition_location_uses_body_not_forward_declaration, test_behavior_question_keeps_normal_answer_route, test_instructions_survive_large_evidence, test_large_routing_plan_cannot_displace_live_evidence, test_priority_context_preserves_original_citation_rank, test_backend_path_beats_parse_state_hint, test_chat_failure_and_empty_answer_are_not_success.
Çağrı/yol başvuruları: yok.

### `tests/knowledge_pipeline/test_index_resume.py`

Fault-injection tests for index durability, using an isolated in-memory store.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: __init__, get, upsert, delete, test_bounded_refresh_reaches_priority_document_without_dropping_others, test_failure_preserves_old_vectors_and_manifest, test_budget_resume_embeds_each_new_chunk_only_once, scenario, chunks.
Çağrı/yol başvuruları: yok.

### `tests/knowledge_pipeline/test_night_knowledge.py`

Boundaries for unattended documentation generation (no provider requests).

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: test_deadline_rolls_to_next_morning, test_paid_attempt_cap_falls_back_to_local, test_cooldown, test_chunk_source_ranges, test_credentials_redacted, test_incomplete_answers_rejected.
Çağrı/yol başvuruları: spec.loader.exe, tools/maintenance/uxb_night_knowledge.py.

### `tests/knowledge_pipeline/test_source_packages.py`

Byte budgets and complete library source packages; no models or compilers run.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: load, temporary, put, test_library_grouping_preserves_every_source_and_byte_budget, test_non_utf8_source_is_rejected_instead_of_changed, test_full_source_map_includes_cpp_hh_headers, test_requested_analysis_cannot_be_silently_skipped, test_background_refresh_keeps_two_mib_libraries_and_header_coverage.
Çağrı/yol başvuruları: Moduller/paketleyici31.py, spec.loader.exe, uxb/tools/maintenance/uxb_knowledge_watch.py, uxb_map_system.py.

### `tests/knowledge_pipeline/test_symbol_query.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: test_camel_case_symbol_precedes_slot_expansion.
Çağrı/yol başvuruları: yok.

### `tests/knowledge_pipeline/test_watch_disk_safety.py`

Disk scarcity must block writers without certifying skipped source work.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: cycle_fixture, test_skip_mapping_cannot_certify_a_recent_summary_or_run_cloud, test_mapping_shortage_preserves_old_identity_but_smaller_index_can_run, test_explicit_cloud_skip_keeps_old_training_snapshot_with_current_mapping, test_cloud_shortage_never_advances_cloud_source, test_disk_is_rechecked_between_jobs_before_index_writes, test_configured_chroma_volume_is_probed, test_failed_space_probe_blocks_writers_instead_of_assuming_free_space, test_low_space_skip_does_not_mark_missing_mapping_complete, test_cli_negative_disk_limit_is_rejected_before_lock_or_state, test_cli_forwards_skips_and_explicit_byte_budgets.
Çağrı/yol başvuruları: SPEC.loader.exe, old-compiler.exe, tools/maintenance/uxb_knowledge_watch.py.

### `tests/knowledge_pipeline/test_watch_state.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: isolated_cloud_cycle, test_matching_compiler_pin_runs_cloud_and_rag, test_binary_pin_mismatch_blocks_cloud_but_rag_continues, test_unreadable_pinned_compiler_blocks_cloud_but_rag_continues, test_source_pin_mismatch_allows_mapping_and_selected_rag_python, test_unpinned_compiler_keeps_legacy_behavior_and_is_explicit, test_source_change_during_cloud_does_not_advance_certified_source, test_binary_change_during_cloud_does_not_advance_certified_source, test_cli_rejects_incomplete_or_invalid_pins_before_locking, test_cli_accepts_complete_pins_and_normalizes_hex_case, test_rag_step_uses_selected_python, test_cli_uses_configured_rag_python_without_changing_compiler, test_cli_resolves_compiler_before_child_workdir_changes, test_process_lock_excludes_second_watcher_and_releases_on_close, test_empty_and_interrupted_state_can_restart, test_failed_atomic_replace_keeps_last_valid_state, test_index_yields_only_to_the_configured_answer_model, child.
Çağrı/yol başvuruları: SPEC.loader.exe, compiler.exe, s.loader.exe, sys.exe, tools/maintenance/uxb_knowledge_watch.py.

### `tests/kv_kapanis/run_kv_kapanis_tests.ps1`

Kilavuz V2 kayitlarinin (SORUN_TAKIP S-numaralari) kapanis testleri. Dosya adi onekleri kaydi gosterir (s623_..., s569_...). Her program AST, MIR, native x64 (bld), eski AST-x64, JS ve WASM'da kosulur; expected\<ad>.engines.txt motor listesini daraltir. expected\<ad>.txt           : birebir beklenen cikti (INFO/WARN satirlari atilir) expected\<ad>.contains.txt  : "MOTOR=metin" satirlari -> cikti metni icermeli (birebir yerine) expected\<ad>.rc.txt        : "MOTOR=kod" satirlari -> programin cikis kodu (yorumlayicilar: uxb run cikisi; native: exe cikisi) Her program kendi gecici calisma dizininde kosar (dosya acan programlar depoyu kirletmez); her yol mutlaktir. Native yollar icin yalitilmis 

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$Filtre = ""
```
Rutinler: Norm, Kos, Motor, Harita.
Çağrı/yol başvuruları: .\bin\uxb.exe, m.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/language_guards/run_language_guard_tests.ps1`

Dil korumalari (rezerve adlar vb.) -- derleme zamani hatalari: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir. INFO satirlari ve AST'nin FFI ilke uyarilari (stderr, REPORT_ONLY) sonuca dahil degil

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\language_guards"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/libraries/abi10/build_abi10_test_dll.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: build_abi10_test_dll.ps1, powershell.exe.

### `tests/libraries/abi10/build_abi10_test_dll.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = ""
[string]$Gcc = ""
```
Rutinler: Resolve-Tool.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, gcc.exe, x86_64-w64-mingw32-gcc.exe.

### `tests/libraries/ffi_final/test_uxffi_uxconfig_roundtrip.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
parser.add_argument('--root', required=True)
```
Rutinler: require_pe32_plus, main, invoke.
Çağrı/yol başvuruları: yok.

### `tests/libraries/run_library_smoke_parallel.py`

Run the existing isolated library suites with bounded independent workers.

```text
parser.add_argument('--compiler', required=True)
parser.add_argument('--report', required=True)
parser.add_argument('--jobs', type=int, choices=range(1, 5), default=2)
```
Rutinler: run_case.
Çağrı/yol başvuruları: _smoke_tests.ps1.

### `tests/libraries/uxgsl/build_all.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0build_program.bat, dp0link_program.bat.

### `tests/libraries/uxgsl/build_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\build_import.bat, dp0interop\toolchain.env.bat.

### `tests/libraries/uxgsl/interop/build_import.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0toolchain.env.bat.

### `tests/libraries/uxgsl/interop/link_command.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop_program.exe, dp0toolchain.env.bat.

### `tests/libraries/uxgsl/interop/toolchain.env.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Files\CodeBlocks\MinGW\bin\gcc.exe, Files\CodeBlocks\MinGW\bin\nasm.exe.

### `tests/libraries/uxgsl/link_program.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0interop\toolchain.env.bat, dp0uxgsl_basic_root_bisection_smoke.exe.

### `tests/libraries/uxgsl/run_uxgsl_smoke_tests.ps1`

uxgsl (GNU Scientific Library koprusu) duman testleri: her program dort motorda (AST, canonical-MIR, native x64, legacy AST-x64) calistirilir. Beklenen: programin son PRINT'i olan "<AD>_PASS" satiri. CODEPTR kullanan (geri cagirma) testlerde yorumlayicilar (AST/MIR) gercek kod adresi veremez -> NET "requires native x64" hatasi beklenir (S-076); native ve legacy PASS verir. Onkosul: bin\uxgsl.dll (+ libgsl-28.dll, libgslcblas-0.dll); derleme bunlari PE import tablosundan bulup cikti klasorune kopyalar.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\libraries\uxgsl"
[string[]]$Only = @()
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ../../turkce_ad/run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/libraries/uxjsruntime/test_generated_js_e2e.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
parser.add_argument('--root', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: uxb.exe.

### `tests/libraries/uxjsruntime/test_uxjsrt.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--dll', default='bin/uxjsrt.dll')
```
Rutinler: configure, error, check, main.
Çağrı/yol başvuruları: yok.

### `tests/libraries/uxlogic_codex1/test_load_recovery.py`

Execute a freshly built DLL; reject incomplete Lua and recover with real Lua.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe.

### `tests/libraries/uxpython/uxpython_fixture.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: add, greet, describe.
Çağrı/yol başvuruları: yok.

### `tests/libraries/uxraylib/run_uxraylib_smoke_tests.ps1`

uxraylib (raylib/raygui koprusu, CPU-tarafi Image API'si) duman testleri: her program dort motorda (AST, canonical-MIR, native x64, legacy AST-x64) calistirilir. Beklenen: programin son PRINT'i olan "<AD>_PASS" satiri. CODEPTR kullanan (geri cagirma) testlerde yorumlayicilar (AST/MIR) gercek kod adresi veremez -> NET "requires native x64" hatasi beklenir (S-076); native ve legacy PASS verir. Onkosul: bin\uxraylib.dll (+ libraylib.dll, glfw3.dll); runtime_ext\uxraylib\build_wrappers.bat uretir; derleme bagimliliklari PE import tablosundan bulup cikti klasorune kopyalar. Testler PENCERE ACMAZ.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\libraries\uxraylib"
[int]$TimeoutSec = 1200
[string[]]$Only = @()
```
Rutinler: Norm, RunTimed.
Çağrı/yol başvuruları: ..\..\support\controlled_process.ps1, .\bin\uxb.exe, runtime_ext\uxraylib\build_wrappers.bat.

### `tests/libraries/uxsdl3/run_uxsdl3_smoke_tests.ps1`

uxsdl3 (SDL3 sarmalayicisi) duman testleri: her program dort motorda (AST, canonical-MIR, native x64, legacy AST-x64) calistirilir. Beklenen: programin son PRINT'i olan "<AD>_PASS" satiri. Testler PENCERE/HOPARLOR ACMAZ: SDL'in dummy video/ses suruculeri programin icinde ipucu (SDL_VIDEO_DRIVER/SDL_AUDIO_DRIVER) ile secilir. Yazilan gecici dosyalar out\ altindadir ve test sonunda silinir. Onkosul: bin\uxsdl3.dll + bin\SDL3.dll (runtime_ext\uxraylib\build_wrappers.bat uretir; native derleme bagimliliklari PE import tablosundan kopyalar). Her calistirma zaman asimina bagli: takilan bir motor TIMEOUT olarak raporlanir, koşucuyu kilitlemez.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\libraries\uxsdl3"
[int]$TimeoutSec = 240
[string[]]$Only = @()
```
Rutinler: Norm, RunTimed.
Çağrı/yol başvuruları: ..\..\support\controlled_process.ps1, .\bin\uxb.exe, runtime_ext\uxraylib\build_wrappers.bat.

### `tests/libraries/uxwasmrt/test_uxwasmrt.py`

!/usr/bin/env python3

```text
ap.add_argument('--root', default='.')
ap.add_argument('--json-out', default='')
```
Rutinler: fail, configure, err, main.
Çağrı/yol başvuruları: yok.

### `tests/libraries/uxwasmrt/verify_distribution.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--json-out', default='')
```
Rutinler: run, configure, last_error, main.
Çağrı/yol başvuruları: .\\tests\\libraries\\uxwasmrt\\test_uxwasmrt.py, node.exe, sys.exe, uxb.exe, wasm-validate.exe, wat2wasm.exe.

### `tests/library_surface_gaps/run_library_surface_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe')
[string]$ReportRoot = (Join-Path $PSScriptRoot '..\..\reports\library_surface_gaps')
[string[]]$Libraries = @()
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\..\bin\uxb.exe.

### `tests/library_type_contract/run_library_type_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Alias('Uxb')][string]$Compiler = 'bin/uxb.exe'
[string]$ReportPath = 'reports/library_type_contract/results.json'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin/uxb.exe, tools/FreeBASIC-1.10.1-win64/fbc64.exe.

### `tests/memory_model/run_memory_model_tests.ps1`

S-069/S-071 bellek modeli regresyonu: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\memory_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/memoryref_model/run_memoryref_model_tests.ps1`

S-056 MemoryRef (dizi isaretcisi sinir/omur denetimi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\memoryref_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/mir_full_json_v2/run_mir_full_json_v2_smoke.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\.."))
[string]$Uxb = ""
[switch]$SkipBuild
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, build_64.bat, tests\mir_full_json_v2\verify_mir_full_json_v2.py, uxb.exe.

### `tests/mir_full_json_v2/verify_mir_full_json_v2.py`

Static patch gate and runtime schema validator for uxb-mir-full-json-2.

```text
parser.add_argument('--root', type=Path, default=Path.cwd())
parser.add_argument('--json', type=Path)
parser.add_argument('--uxb', type=Path)
parser.add_argument('--source', type=Path)
parser.add_argument('--out', type=Path)
```
Rutinler: fail, assert_type, static_gate, validate_source, validate_runtime_json, run_compiler, main.
Çağrı/yol başvuruları: yok.

### `tests/native/ffi_contract/p13c_20261118/build_pair.py`

Build an isolated normal/probe bridge pair; never deploy to bin or dist.

```text
p.add_argument('--out', type=Path, required=True)
p.add_argument('--source-sha256', required=True)
p.add_argument('--header-sha256', required=True)
```
Rutinler: main, save.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, objdump.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/native/ffi_contract/p13c_20261118/historical/run_overlap_baseline.py`

Windows-only P13-c child-process overlap probe. Preparation is not acceptance.  Build test DLL separately with --build-target --out UNIQUE_DIRECTORY; this never builds uxffi. Run with --ffi EXACT_DLL --target TEST_DLL --out UNIQUE_DIRECTORY. Exit 0 means all measured cases passed, 1 an observed violation, 2 setup error, 3 an allocator-lifetime observation that cannot certify a deferred-free lease.

```text
parser.add_argument('--ffi', type=Path)
parser.add_argument('--target', type=Path)
parser.add_argument('--out', type=Path, required=True)
parser.add_argument('--build-target', action='store_true')
parser.add_argument('--gcc', type=Path)
parser.add_argument('--case', choices=['quiescent', 'release_owned', 'shutdown'])
parser.add_argument('--child-result', type=Path)
```
Rutinler: digest, write, child, main, mark, call, require_call, finish, invoke_worker, mutation_worker.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, /msys64/ucrt64/bin/x86_64-w64-mingw32-gcc.exe, sys.exe.

### `tests/native/ffi_contract/p13c_20261118/run_overlap.py`

Windows-only P13-c child-process overlap probe. Preparation is not acceptance.  Build test DLL separately with --build-target --out UNIQUE_DIRECTORY; this never builds uxffi. Run with --ffi EXACT_DLL --target TEST_DLL --out UNIQUE_DIRECTORY. Exit 0 means all measured cases passed, 1 an observed violation, 2 setup error, 3 an allocator-lifetime observation that cannot certify a deferred-free lease.

```text
parser.add_argument('--ffi', type=Path)
parser.add_argument('--target', type=Path)
parser.add_argument('--out', type=Path, required=True)
parser.add_argument('--build-target', action='store_true')
parser.add_argument('--gcc', type=Path)
parser.add_argument('--case', choices=['quiescent', 'release_owned', 'shutdown', 'validation_errors', 'reentrant', 'closing_result'])
parser.add_argument('--require-probes', action='store_true', help='Require paired test-only DLL lease/retired/owned counters; normal ABI unchanged')
parser.add_argument('--child-result', type=Path)
```
Rutinler: digest, write, child, main, mark, call, require_call, finish, snapshot_probes, probes_empty, invoke_worker, mutation_worker, close_before_result, callback_body.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, /msys64/ucrt64/bin/x86_64-w64-mingw32-gcc.exe, sys.exe.

### `tests/native/ffi_contract/test_uxffi_contract.py`

!/usr/bin/env python3

```text
ap.add_argument('--root', default='.')
ap.add_argument('--dll', type=Path, help='Isolated candidate bridge; default stays bin/uxffi.dll')
ap.add_argument('--target', type=Path, help='Isolated compiled contract fixture DLL')
```
Rutinler: main, call.
Çağrı/yol başvuruları: yok.

### `tests/native/ffi_contract/test_uxffi_pointer_classify.py`

S-653: uxffi.dll ayirimi -- gercek adres (VARPTR, heap) ile 32 bitlik tutamac belirteci.  Belirtecler 32 bitliktir (I32/U32 degiskene sigsin diye) ve 0x40000000..0x7FFFFFFF bandini kullanir; ayni bantta gercek kullanici adresleri de bulunabilir. Eski kural "banttaki her deger belirectir" idi ve gercek bir adresi "stale or invalid pointer handle token" diye reddederdi. Yeni kural: CANLI belirtec -> belirtec; canli degil ve adres bellekte ayrilmissa -> gercek isaretci; ne canli ne ayrilmis ama eskiden dagitilmis bir yuvaya uyuyorsa -> bayat.  Kullanim: python test_uxffi_pointer_classify.py --dll <uxffi.dll yolu>   (varsayilan: <kok>\bin\uxffi.dll)

```text
ap.add_argument('--root', default='.')
ap.add_argument('--dll', default=None)
```
Rutinler: main, call.
Çağrı/yol başvuruları: test_uxffi_pointer_classify.py.

### `tests/native_nul/check_native_span.py`

Validate the real length-bearing memory/C ABI and persistent text ownership.

```text
parser.add_argument('--dll', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--null-slot-probe', action='store_true', help='Internal child: a null destination must raise a runtime error')
```
Rutinler: api, check.
Çağrı/yol başvuruları: sys.exe.

### `tests/native_nul/check_ownership_failure.py`

Exercise production STRING store with real C++ allocation failures.  The baseline is read from Git without changing production source. Generated C++ stays under tests; binaries stay in the explicitly selected build directory.

```text
parser.add_argument('--gxx', default='C:/msys64/ucrt64/bin/g++.exe')
parser.add_argument('--build-dir', default='build/runtime/codex8')
parser.add_argument('--output', default='reports/bss17_s030/allocation_failure_final.json')
parser.add_argument('--baseline-ref', default='HEAD')
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/native_nul/run_native_nul_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/native_runtime/task_v2/run_task_v2_tests.ps1`

S-030 Faz 2A adim 1: gorev ABI v2 calisma zamaninin DLL'siz stres testi. uxb_runtime_task_v2.cpp + task_v2_stress.cpp dogrudan derlenir (DLL derleme bayraklariyla ayni: -Wall -Wextra -Werror). Her kip ayri surectir; beklenen cikis kodu ve stdout/stderr alt dizesi denetlenir. Zamanlamaya bagli hatalari yakalamak icin her kip $Repeat kez, farkli isci sayilariyla (1, 2, AUTO) calistirilir. DLL derleme listesinin aynisi (native/uxb_runtime/build_runtime_dll.ps1, std arka ucu) + test kaynagi.

```text
[string]$Gxx = "C:\msys64\ucrt64\bin\g++.exe"
[int]$Repeat = 3
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: native/uxb_runtime/build_runtime_dll.ps1, task_v2_stress.exe.

### `tests/numeric_model/run_numeric_model_tests.ps1`

S-077/S-078 sayisal model regresyonu (U64/I64/dar tamsayi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\numeric_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/oop_class_arrays/run_oop_class_array_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/oop_codex1/run_matrix.py`

Run expected-output checks against one isolated compiler, including real EXEs.

```text
parser.add_argument('--compiler', type=Path, default=ROOT / 'bin/uxb_codex1_oop.exe')
parser.add_argument('--cases', default=','.join(CASES))
parser.add_argument('--modes', default='AST,MIR,JS,x64_MIR,x64_AST')
parser.add_argument('--label', default='fresh')
```
Rutinler: norm, invoke, main.
Çağrı/yol başvuruları: bin/uxb_codex1_oop.exe, program.exe.

### `tests/oop_multidim/run_oop_multidim_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/oop_parity/run_oop_parity_tests.ps1`

S-037 OOP esitligi (sinif/kalitim/sanal dagitim/SUPER/arayuz/erisim): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir. 2026-10-16: JS ve WASM de istege bagli motorlardir (varsayilan yine AST, MIR, x64, AST-x64): bir testin expected\<ad>.engines.txt dosyasina "JS" / "WASM" yazilirsa o test web hedefinde de koşar ve ayni beklentiyle karsilastirilir (JS: uxb jsw -> node; WASM: uxb wat --emit-wasm -> wat2wasm -> node run_wasm.js).

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\oop_parity"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\tools\wabt\bin\wat2wasm.exe.

### `tests/oop_redim/run_oop_redim_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/oop_remaining/run_oop_remaining_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/operators_codex2/run.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Compiler = 'bin/uxb_codex2_operators.exe'
[switch]$Native
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin/uxb_codex2_operators.exe, powershell.exe, tools/x64_compare/run_with_timeout.ps1.

### `tests/output_isolation/run_output_isolation_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_tests.py.

### `tests/output_isolation/run_tests.py`

S-028: real execution and output ownership from unrelated empty working directories.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--quick', action='store_true')
```
Rutinler: norm, main, execute_case, run.
Çağrı/yol başvuruları: tools/wabt/bin/wat2wasm.exe.

### `tests/p13a_cfg_20261118/run_lightweight.py`

Execute byte-exact compiler helper fragments on the existing graph cases.

```text
p.add_argument('--out', type=Path, required=True)
p.add_argument('--helper-sha256', required=True)
```
Rutinler: main, extract.
Çağrı/yol başvuruları: spec.loader.exe, tests/support/run_six_engine_parity.py, tools/FreeBASIC-1.10.1-win64/fbc64.exe, unit.exe.

### `tests/p13a_cfg_20261118/run_unit.py`

Compile and run the helper unit from an immutable materialized source snapshot.

```text
p.add_argument('--snapshot-dir', type=Path, required=True)
```
Rutinler: main, save, drift.
Çağrı/yol başvuruları: driver.exe, spec.loader.exe, tests/support/run_six_engine_parity.py, tools/FreeBASIC-1.10.1-win64/fbc64.exe.

### `tests/p13a_expanded_20261118/build_host.py`

Build the existing private MIR mutation driver against a pinned source tree.

```text
p.add_argument('--candidate-dir', required=True, type=Path)
p.add_argument('--out', required=True, type=Path)
p.add_argument('--driver', type=Path, default=ROOT / 'tests/p13a_stmtseq_20261117/driver.bas', help='Existing test-only same-translation-unit driver under tests/')
```
Rutinler: main, drift.
Çağrı/yol başvuruları: driver.exe, spec.loader.exe, tests/support/run_six_engine_parity.py, tools/FreeBASIC-1.10.1-win64/fbc64.exe.

### `tests/p13a_expanded_20261118/run_frozen_driver.py`

Run fresh MIR variants with an explicitly pinned test-only host executable.  This measures that host's frozen compiler implementation, never the live tree. No compiler, runtime or production input is built or changed here.

```text
p.add_argument('--driver', required=True, type=Path)
p.add_argument('--driver-sha256', required=True)
p.add_argument('--provenance', required=True, type=Path)
p.add_argument('--provenance-sha256', required=True)
p.add_argument('--source', required=True, type=Path)
p.add_argument('--expected', required=True, type=Path)
p.add_argument('--out', required=True, type=Path)
```
Rutinler: main, save, stage.
Çağrı/yol başvuruları: program.exe, spec.loader.exe, tests/p13a_stmtseq_20261117/run_targeted_attempt2.py, tests/support/run_six_engine_parity.py.

### `tests/p13a_stmtseq_20261117/historical/run_targeted_attempt1.py`

One isolated P13-a native metadata-boundary test; stop on first real error.  Production source, public CLI/importers, existing fixtures and candidate binaries are read-only inputs. The host driver is a separate test program, not a published compiler. No full suite or runtime rebuild is performed.

```text
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--evidence', required=True, type=Path)
```
Rutinler: digest, strip_stmtseq, metadata, main, save, run_stage.
Çağrı/yol başvuruları: build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe, driver.exe, fbc64.exe, program.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/p13a_stmtseq_20261117/historical/run_targeted_preparation_snapshot.py`

One isolated P13-a native metadata-boundary test; stop on first real error.  Production source, public CLI/importers, existing fixtures and candidate binaries are read-only inputs. The host driver is a separate test program, not a published compiler. No full suite or runtime rebuild is performed.

```text
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--evidence', required=True, type=Path)
parser.add_argument('--source-snapshot', type=Path, help='Explicit live-source snapshot for a new backend patch')
parser.add_argument('--source-snapshot-sha256', help='Required SHA256 pin for the explicit source snapshot')
```
Rutinler: digest, strip_stmtseq, metadata, main, save, run_stage.
Çağrı/yol başvuruları: build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe, driver.exe, fbc64.exe, program.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/p13a_stmtseq_20261117/run_targeted.py`

One isolated P13-a native metadata-boundary test; stop on first real error.  Production source, public CLI/importers, existing fixtures and candidate binaries are read-only inputs. The host driver is a separate test program, not a published compiler. No full suite or runtime rebuild is performed.

```text
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--evidence', required=True, type=Path)
```
Rutinler: digest, strip_stmtseq, metadata, main, save, run_stage.
Çağrı/yol başvuruları: build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe, driver.exe, fbc64.exe, program.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/p13a_stmtseq_20261117/run_targeted_attempt2.py`

One isolated P13-a native metadata-boundary test; stop on first real error.  Production source, public CLI/importers, existing fixtures and candidate binaries are read-only inputs. The host driver is a separate test program, not a published compiler. No full suite or runtime rebuild is performed.

```text
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--evidence', required=True, type=Path)
parser.add_argument('--source-snapshot', type=Path, help='Explicit live-source snapshot for a new backend patch')
parser.add_argument('--source-snapshot-sha256', help='Required SHA256 pin for the explicit source snapshot')
```
Rutinler: digest, strip_stmtseq, metadata, main, save, run_stage.
Çağrı/yol başvuruları: build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe, driver.exe, fbc64.exe, program.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/preprocessor_effects/run_effects.py`

Preprocessor directive effects: every directive that used to be "recorded only" (S-672) must change something observable.  Each case writes a program (plus helper files) into a private scratch directory, runs the compiler on it and checks the effect: text on the terminal, the expanded source, the preprocess-result JSON, or files the compiler wrote below the output root. A directive without an effect cannot pass here. Cases are grouped by the stage the effect happens in:   P  preprocessing time (`lex` verb): diagnostics, source rewriting, templates, sections, path aliases, limits   E  package output time (`jsw --emit-browser`): assets, manifest, shell, JSON/Markdown/WAT files, export tables

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--only', default='', help='run only cases whose name contains this text')
```
Rutinler: fnv1a, case, rel_matches, run_case, main.
Çağrı/yol başvuruları: wat2wasm.exe.

### `tests/preprocessor_effects/run_effects_tests.ps1`

S-672: every preprocessor directive must have an observable effect (see ai_koordinasyon\ONISLEMCI_ETKI_MATRISI_20261025.md).

```text
[string]$Uxb = '.\bin\uxb.exe'
[string]$Only = ''
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_effects.py.

### `tests/preprocessor_unified/measure_mir.py`

Serial alternating baseline/candidate measurements with raw timing evidence.

```text
parser.add_argument('--baseline', required=True)
parser.add_argument('--candidate', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--repeat', type=int, default=3)
parser.add_argument('--no-trace', action='store_true')
parser.add_argument('--only', choices=['straight_240', 'loop_100', 'loop_10000'])
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/preprocessor_unified/run_contract.py`

Actual preprocessing effects, removed selectors, and inactive block isolation.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--orphan-all', action='store_true', help='Verify every standalone block terminator is rejected')
```
Rutinler: main, add.
Çağrı/yol başvuruları: yok.

### `tests/preprocessor_unified/run_unified_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_contract.py.

### `tests/print_zones/run_print_zone_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
[string]$TestRoot=$PSScriptRoot
[string[]]$Only=@()
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/program_end/run_program_end_tests.ps1`

S-156: END semantigi -- dort motorlu karsilastirma task_model kosucusuyla ayni (expected\_engines.txt, teste ozel expected\<ad>.engines.txt). Ayrica kosucu yazmamak icin onu bu klasorle cagirir.

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\task_model\run_task_model_tests.ps1, .\bin\uxb.exe.

### `tests/r2_file_types/run_r2_file_type_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_tests.py.

### `tests/r2_file_types/run_tests.py`

R2 file roles: actual six-engine execution, negative admission and output writers.  Fixtures stay under tests; each invocation uses a fresh build directory. JSON contains raw commands, exits, output, hashes and exact oracles. Header body policy/source-kind/migration are separate gates, not inferred from this suite.

```text
ap.add_argument('--compiler', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
ap.add_argument('--timeout', type=int, default=90)
ap.add_argument('--runtime-dir', type=Path, default=ROOT / 'bin')
```
Rutinler: main, save, write, tag, check.
Çağrı/yol başvuruları: spec.loader.exe, sys.exe, tests/support/run_six_engine_parity.py.

### `tests/r2_header_policy/run_header_policy_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, \.exe, run_tests.py.

### `tests/r2_header_policy/run_tests.py`

S-492: real header declarations, rejected bodies, and measured source origins.

```text
ap.add_argument('--compiler', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
ap.add_argument('--runtime-dir', type=Path, default=Path(os.environ.get('UXB_NATIVE_RUNTIME_DIR', ROOT / 'bin')))
```
Rutinler: main, save, write, add, program.
Çağrı/yol başvuruları: spec.loader.exe, sys.exe, tests/support/run_six_engine_parity.py.

### `tests/routine_scope/run_routine_scope_tests.ps1`

S-167 (BYREF takma ad) + S-168 (rutin yereli/parametresi globali golgeler): dort motorlu karsilastirma task_model kosucusuyla ayni (expected\_engines.txt, teste ozel expected\<ad>.engines.txt).

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\task_model\run_task_model_tests.ps1, .\bin\uxb.exe.

### `tests/run_all_model_tests.ps1`

Yalnız belirli paketleri koşmak için: -Only oop_parity,iterators Selected packages must expose their existing -Only case filter. Hızlı tur: yalnız AST + canonical-MIR yerine tüm dört motor değil, paketin kendi koşucusu ne yapıyorsa o. Varsayilan: her uxb cagrisinin urettigi build\<zaman> klasoru (S-117: ~1,7 MB, FFI'li programlarda +53 MB DLL) gecici bir --out-root altina yonlendirilir ve koşu bitince silinir. Klasorleri build\ altinda tutmak icin: S-072 (ilk parça): dil davranış paketlerinin TEK koşucusu. Her paket kendi klasöründeki run_*.ps1 ile çalışır (AST, canonical-MIR, native x64, legacy AST-x64; beklenen çıktı expected/<ad>.txt, hata metni expected/<ad>.contains.txt, motor süzgeci e

```text
[string]$Uxb = ".\bin\uxb.exe"
[string[]]$Only = @()
[string[]]$Cases = @()
[string]$ReportPath = ".\test_results\model_suite_summary.md"
[switch]$KeepBuildFolders
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, tests\abi_model\run_abi_model_tests.ps1, tests\array_bounds\run_array_bounds_tests.ps1, tests\array_params\run_array_param_tests.ps1, tests\cli_flags\run_cli_flag_tests.ps1, tests\cli_mir_semantic\run_cli_mir_semantic_tests.ps1, tests\cli_mir_semantic\run_web_report_tests.ps1, tests\compiler_consolidation\run_consolidation_tests.ps1, tests\const_scope\run_const_scope_tests.ps1, tests\declare_siki\run_declare_siki_tests.ps1, tests\diagnostics\run_const_write_tests.ps1, tests\diagnostics\run_parenless_call_tests.ps1, tests\diagnostics\run_s219_rotate_width_tests.ps1, tests\diagnostics\run_s443_magic_tests.ps1, tests\diagnostics\run_s444_js_exception_tests.ps1, tests\diagnostics\run_s445_dll_type_list_tests.ps1, tests\diagnostics\run_s446_f32_tests.ps1, tests\diagnostics\run_s459_mixed_numeric_string_tests.ps1, tests\diagnostics\run_s464_interpreter_compare_tests.ps1, tests\diagnostics\run_s480_ast_regression_tests.ps1, tests\diagnostics\run_s499_libtype_target_gate_tests.ps1, tests\diagnostics\run_s500_libtype_diagnostic_consistency_tests.ps1, tests\diagnostics\run_s502_f32_array_direct_tests.ps1, tests\diagnostics\run_s503_f32_storage_tests.ps1, tests\diagnostics\run_s505_unary_comparison_tests.ps1, tests\diagnostics\run_s506_float_to_integer_tests.ps1, tests\diagnostics\run_s508_fix_type_tests.ps1, tests\diagnostics\run_s510_mir_f32_rounding_tests.ps1, tests\diagnostics\run_union_overlay_tests.ps1, tests\dosya_tutamaci\run_dosya_tutamaci_tests.ps1, tests\exceptions_cross\run_exceptions_cross_tests.ps1, tests\float_text\run_float_text_tests.ps1, tests\iterators\run_iterator_tests.ps1, tests\kv_kapanis\run_kv_kapanis_tests.ps1, tests\language_guards\run_language_guard_tests.ps1, tests\libraries\uxgsl\run_uxgsl_smoke_tests.ps1, tests\libraries\uxraylib\run_uxraylib_smoke_tests.ps1, tests\libraries\uxsdl3\run_uxsdl3_smoke_tests.ps1, tests\library_type_contract\run_library_type_tests.ps1, tests\memory_model\run_memory_model_tests.ps1, tests\memoryref_model\run_memoryref_model_tests.ps1, tests\native_nul\run_native_nul_tests.ps1, tests\numeric_model\run_numeric_model_tests.ps1, tests\oop_class_arrays\run_oop_class_array_tests.ps1, tests\oop_multidim\run_oop_multidim_tests.ps1, tests\oop_parity\run_oop_parity_tests.ps1, tests\oop_redim\run_oop_redim_tests.ps1, tests\oop_remaining\run_oop_remaining_tests.ps1, tests\output_isolation\run_output_isolation_tests.ps1, tests\preprocessor_effects\run_effects_tests.ps1, tests\preprocessor_unified\run_unified_tests.ps1, tests\print_zones\run_print_zone_tests.ps1, tests\program_end\run_program_end_tests.ps1, tests\r2_file_types\run_r2_file_type_tests.ps1, tests\r2_header_policy\run_header_policy_tests.ps1, tests\routine_scope\run_routine_scope_tests.ps1, tests\sadd_model\run_sadd_model_tests.ps1, tests\string_lifetime\run_string_lifetime_tests.ps1, tests\task_legacy_v2\run_task_legacy_v2_tests.ps1, tests\task_model\run_task_model_tests.ps1, tests\task_native\run_task_native_tests.ps1, tests\task_native\run_task_nul_tests.ps1, tests\task_provider_completion\run_aggregate_assign_tests.ps1, tests\task_provider_completion\run_argument_sync_tests.ps1, tests\task_provider_completion\run_loader_and_incdec_tests.ps1, tests\task_provider_completion\run_lvalue_sync_tests.ps1, tests\task_provider_completion\run_scalar_sync_tests.ps1, tests\task_sync\run_task_sync_tests.ps1, tests\turkce_ad\run_turkce_ad_tests.ps1, tests\typed_task_routines\run_typed_task_tests.ps1, tests\wasm_model\run_wasm_model_tests.ps1, tests\wasm_types\run_wasm_types_tests.ps1, tests\x86_emeklilik\run_x86_emeklilik_tests.ps1, uxb_wrap.cmd.

### `tests/s227_declared_20261118/historical/run_tests_pre_carrier_oracle.py`

S-024: typed MIR verification must include the semantic gate on every CLI alias.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/s227_declared_20261118/run_export_probe.py`

Verify production bridge/JSON export metadata; never claim product import.

```text
parser.add_argument('--host-manifest', required=True, type=Path)
parser.add_argument('--out', required=True, type=Path)
```
Rutinler: digest, main.
Çağrı/yol başvuruları: host/driver.exe, spec.loader.exe, tests/support/run_six_engine_parity.py.

### `tests/s734_snapshot_lifecycle/check_runtime.py`

Private native snapshot ABI lifecycle checks, including fatal diagnostics.

```text
p.add_argument('--dll', type=Path, required=True)
p.add_argument('--output', type=Path)
p.add_argument('--child', default='')
```
Rutinler: fn, worker.
Çağrı/yol başvuruları: sys.exe.

### `tests/sadd_model/run_sadd_model_tests.ps1`

S-076 SADD (string verisinin gercek adresi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir karsilastirilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\sadd_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/string_lifetime/run_string_lifetime_tests.ps1`

S-157: STRING degiskeni / dizi elemani / TYPE ve CLASS alani / yerel donus metni, kendisinden sonraki metin islemlerinde ezilmemeli. Dort motorlu karsilastirma task_model kosucusuyla ayni.

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\task_model\run_task_model_tests.ps1, .\bin\uxb.exe.

### `tests/struct_union_uxcapi/build_testlib.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \ucrt64\bin\gcc.exe, \ucrt64\bin\x86_64-w64-mingw32-gcc.exe.

### `tests/struct_union_uxcapi/run_struct_union_uxcapi_smoke.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$BuildCompiler
[switch]$SkipRuntimeSmoke
[string]$Uxb = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, build_64.bat, build_testlib.bat, compiler\uxb.exe, runtime_ext\uxcapi\build_uxcapi_dll.bat, uxb.exe, validate_mir_records.py, verify_patch.py.

### `tests/struct_union_uxcapi/validate_mir_records.py`

!/usr/bin/env python3

```text
positional: sys.argv[1]
```
Rutinler: require, fields.
Çağrı/yol başvuruları: yok.

### `tests/struct_union_uxcapi/verify_patch.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', type=Path, required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261028/s288/check_registry_coverage.py`

S-288: Ensure builtin call names newly added to runtime/type rules cannot bypass routine-name gate.

```text
positional: sys.argv[1]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261028/span_interval_reference_test.py`

S056/S094 unsigned interval model smoke tests. Runs on Python as a reference for the intended interval predicate. Does not compile or execute FreeBASIC/uXBasic.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: classify, test_cases.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261028/tur4/s111_many_bounds_generator.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261029/package10/tests/tur10/verify_source_contract.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261029/package11/tests/tur10/verify_source_contract.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261029/package11/tests/tur11/verify_embedded_parity.py`

Recover embedded FreeBASIC JS string literal projection and verify byte parity.

```text
positional: sys.argv[1]
positional: sys.argv[2]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/submitted_20261029/package13/tests/tur10/verify_source_contract.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tests/support/controlled_process.ps1`

Shared library-test process boundary: isolated working directory, exit code, bounded execution, and complete redirected output. No workspace cleanup. The all-model runner can supply its own temporary batch wrapper.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: Invoke-UxbControlledProcess, Remove-UxbOwnedTemporaryDirectory.
Çağrı/yol başvuruları: yok.

### `tests/support/run_six_engine_parity.py`

Real executions, exact oracle, exit codes and hashes for six compiler engines.  Each compiler invocation gets a fresh directory. No rejected feature, missing artifact or stale output is counted as a successful positive-language probe. Outputs are kept as evidence; the runner deletes no workspace files.

```text
parser.add_argument('--compiler', required=True, type=Path)
parser.add_argument('--suite', required=True, type=Path)
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--timeout', type=int, default=90)
parser.add_argument('--engines', nargs='+', choices=ENGINES, default=ENGINES)
parser.add_argument('--only', nargs='*')
```
Rutinler: digest, normalized, run, main.
Çağrı/yol başvuruları: program.exe, tools/wabt/bin/wat2wasm.exe.

### `tests/surface_gaps/run_surface_gap_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = (Join-Path $PSScriptRoot '..\..\bin\uxb.exe')
[string]$ReportRoot = (Join-Path $PSScriptRoot '..\..\reports\surface_gaps')
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\..\bin\uxb.exe.

### `tests/task_legacy_v2/run_task_legacy_v2_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_model/run_task_model_tests.ps1`

S-030 TASK/SPAWN/TASKGROUP modeli: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64 motorlarinda calistirilir. expected/_engines.txt  : motor basina durum, "MOTOR=run" veya "MOTOR=reject" (S-030 faz durumu; tek yerde tutulur). run    -> cikti expected/<ad>.txt ile birebir ayni olmali (ya da <ad>.contains.txt'deki o motor satirini icermeli). reject -> motor TEMIZ reddetmeli: sonuc "ERROR:" icermeli ve "Execution completed successfully" icermemeli (sessiz yanlis sonuc yasak). Red metni kasten sabitlenmez; acik red iletileri Faz 1B/2'de eklenince _engines.txt "MOTOR=reject:<metin>" bicimiyle o metni zorunlu kilabilir. expected/<ad>.contains.txt : "MOTOR=alt dize" ya da "ALL=alt d

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\task_model"
```
Rutinler: Norm, Invoke-UxbWithInput.
Çağrı/yol başvuruları: .\bin\uxb.exe, eng.exe.

### `tests/task_native/run_task_native_tests.ps1`

S-030 Faz 2A: YALNIZ native x64'te anlamli gercek eszamanlilik testleri (AST/MIR senkron referansta bu programlar ya sonsuza kadar doner -- iptal testi -- ya da zamanlama anlamini tasimaz). Her program bir kez derlenir, sonra isci sayisi 1, 2 ve AUTO (UXB_TASK_WORKERS) ile $Repeat kez calistirilir; zamanlamaya bagli hatalar tekrarla yakalanir. Zaman asimi = takilma = FAIL. expected/<ad>.txt: birebir cikti. native_print_lines ozel denetim: her satir tek parca.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\task_native"
[int]$Repeat = 3
[int]$TimeoutSec = 60
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe, base.exe.

### `tests/task_native/run_task_nul_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_provider_completion/ownership_cleanup/build_probe.py`

Build an isolated std runtime with test-only STRING ownership queries.  Reuse the production build_runtime_dll.ps1/check_ownership_failure.py source list and options. Nothing is published to bin/dist or to the runtime8 folder. ProbeOwnedCount/Bytes are only present in this separately named test build.

```text
parser.add_argument('--gxx', default='C:/msys64/ucrt64/bin/g++.exe')
parser.add_argument('--build-dir', default='build/runtime/ownership_probe')
```
Rutinler: digest, main.
Çağrı/yol başvuruları: build_runtime_dll.ps1/check_ownership_failure.py, sys.exe.

### `tests/task_provider_completion/run_aggregate_assign_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_provider_completion/run_argument_sync_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_provider_completion/run_ffi_contract.py`

Exercise native FFI return types, ten arguments and STRPTR after task adapter changes.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, sys.exe, tests/turkce_ad/run_tests.py.

### `tests/task_provider_completion/run_loader_and_incdec_tests.ps1`

Publish one combined count for INCDEC and native loader acceptance.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe, run_loader_contract.py.

### `tests/task_provider_completion/run_loader_contract.py`

Real package execution and fault injection; never modify installed DLLs.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--baseline')
parser.add_argument('--runtime-dir', help='Native runtime package; defaults to UXB_NATIVE_RUNTIME_DIR, then the compiler directory')
parser.add_argument('--dynamic-runtime-dll', type=Path, help='Existing full/TBB runtime for the real missing C++ export fault when the selected runtime is static')
parser.add_argument('--output', required=True)
```
Rutinler: digest, stage_runtime, staged_dll_hashes, run, main, build.
Çağrı/yol başvuruları: cmd.exe, link_program.bat, uxb_loader_probe.exe.

### `tests/task_provider_completion/run_lvalue_sync_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_provider_completion/run_native_proofs.py`

Prove OS-worker execution and bounded two-worker overlap, not just JOIN output.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--repeat', type=int, default=2)
```
Rutinler: normalized, main, run.
Çağrı/yol başvuruları: program.exe.

### `tests/task_provider_completion/run_scalar_sync_tests.ps1`

The aggregate runner reads the first Toplam line. Only publish the

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/task_provider_completion/s030_handoff/check_cancel_metadata.py`

Verify cancellation edges in the compiler's exported real MIR graph.

```text
p.add_argument('--uxb', required=True, type=Path)
p.add_argument('--output', required=True, type=Path)
```
Rutinler: functions.
Çağrı/yol başvuruları: yok.

### `tests/task_sync/run_task_sync_tests.ps1`

S-146 Model D (otomatik senkron, LOCK, MUTEX, ATOMIC, UNSAFE): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64 motorlarinda calistirilir (koşucu tests/task_model ile ayni). expected/_engines.txt  : motor basina durum, "MOTOR=run" veya "MOTOR=reject" (S-030 faz durumu; tek yerde tutulur). run    -> cikti expected/<ad>.txt ile birebir ayni olmali (ya da <ad>.contains.txt'deki o motor satirini icermeli). reject -> motor TEMIZ reddetmeli: sonuc "ERROR:" icermeli ve "Execution completed successfully" icermemeli (sessiz yanlis sonuc yasak). Red metni kasten sabitlenmez; acik red iletileri Faz 1B/2'de eklenince _engines.txt "MOTOR=reject:<metin>" bicimiyle o metni zorunlu kilabilir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\task_sync"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe, eng.exe.

### `tests/timer_tanimi/run_timer_tanimi_tests.ps1`

S-624: TIMER = yerel gece yarisindan beri gecen saniye (F64, kesirli), altı yolun hepsinde AYNI tanim. Her program AST, MIR, native x64 (bld), eski AST-x64, JS ve WASM'da kosulur (expected\<ad>.engines.txt ile daraltilir); cikti expected\<ad>.txt ile birebir karsilastirilir. Programlar deterministiktir: TIMER'in kendisini degil aralik/kesir/fark ozelliklerini yazdirir (-1 = dogru). Native yollar __uxb_rt_timer_f64 isteyen bir uxb_runtime.dll ister: UXB_NATIVE_RUNTIME_DIR ortam degiskeni (yalitilmis calisma ani dizini) oldugu gibi derleyiciye aktarilir. Her program kendi gecici calisma dizininde kosar (out\ klasorunu paylasan koşucularla cakismaz); her yol mutlaktir.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$Filtre = ""
```
Rutinler: Norm, Kos, Motor.
Çağrı/yol başvuruları: .\bin\uxb.exe, m.exe, tools\wabt\bin\wat2wasm.exe.

### `tests/tip_p0_p1_20261118/check_generated_guard.ps1`

Load only the exact production guard definition. Do not run the build script.

```text
[string]$OutDirectory='build/tip_generated_guard_20261118'
```
Rutinler: Check-Guard.
Çağrı/yol başvuruları: compiler/scripts/build_uxb_main_64.ps1.

### `tests/tip_p0_p1_20261118/run_val_reference.py`

Windows-ready direct VAL helper comparison. Execution belongs to the verifier.  No compiler product build, production rewrite, network, model or package install. The supplied Mode1 C oracle and generator are preserved. JS/WASM checks execute extracted generated-host helpers under Node, not a complete compiler/WASM module.

```text
parser.add_argument('--out', type=Path, help='New, absent directory below uxb/build')
parser.add_argument('--gcc', type=Path, default=Path('C:/msys64/ucrt64/bin/gcc.exe'))
parser.add_argument('--fbc', type=Path, default=ROOT / 'tools/FreeBASIC-1.10.1-win64/fbc64.exe')
parser.add_argument('--node', default=shutil.which('node'))
parser.add_argument('--timeout', type=int, default=180)
parser.add_argument('--native-runtime-dll', type=Path, help='Optional isolated production DLL: compare the real VAL F64 export too')
```
Rutinler: sha, identity, snapshot, reserve, extract_val, output_lines, main, save, command, compare.
Çağrı/yol başvuruları: /msys64/ucrt64/bin/gcc.exe, extract_val.py, js/gen_inputs.py, sys.exe, tools/FreeBASIC-1.10.1-win64/fbc64.exe, tools/maintenance/uxb_wasm_value_runtime.py, val_fb_probe.exe.

### `tests/trace/trace_smoke_compile.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--debug
--hook-trace
--layer-timing-json-out
--session-live-json-out
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, build\uxb_main_64.exe, compiler\scripts\build_uxb_main_64.bat.

### `tests/turkce_ad/run_tests.py`

Run real programs on six engines; retain commands, exits and raw results.

```text
parser.add_argument('--uxb', required=True)
parser.add_argument('--output')
parser.add_argument('--test-root', default=str(HERE))
parser.add_argument('--only', nargs='*')
parser.add_argument('--engines', nargs='*', choices=ENGINES)
parser.add_argument('--jobs', type=int, default=1, choices=range(1, 9))
parser.add_argument('--timeout', type=int, default=90, help='Per-process time limit in seconds; use a larger budget for loaded interpreter runs')
parser.add_argument('--resume', action='store_true')
parser.add_argument('--native-runtime-dir', help='Stage an isolated candidate DLL next to each generated native executable')
artifacts.add_argument('--temp-builds', dest='temp_builds', action='store_true', default=True, help='Default: remove all compiler/program artifacts after recording raw results and hashes')
artifacts.add_argument('--keep-builds', dest='temp_builds', action='store_false', help='Retain diagnostic artifacts under build/test_outputs; never deploy binaries into reports')
parser.add_argument('--resume-sha256', help='Recorded compiler hash for recovering a run predating identity files')
```
Rutinler: norm, raw_stdout, main, kill_tree, run, run_case, partial.
Çağrı/yol başvuruları: program.exe, tools/wabt/bin/wat2wasm.exe.

### `tests/turkce_ad/run_turkce_ad_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, run_tests.py.

### `tests/typed_task_routines/run_typed_task_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\typed_task_routines"
[string]$ExpectedRoot = ""
[string]$ReportRoot = ""
[switch]$SkipAst
[switch]$SkipMir
[switch]$EmitMirX64
[switch]$UpdateExpected
```
Rutinler: Add-Result, Get-NormalizedText, Get-NormalizedFile, Format-Mismatch, Invoke-Uxb, Test-PositiveBackend.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tests/uxaimath/build_and_run_uxaimath_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxaimath_dll_probe.exe, uxb\runtime_ext\uxaimath\build_uxaimath_dll.bat, uxb\runtime_ext\uxaimath\build_uxaimath_fallback_dll.bat.

### `tests/uxbasic_hamle1_chain_patch/uxbasic_hamle1_chain_patch/tools/tests/run_hamle1_chain_ast.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--compiler
--source-root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \tools\tests\test_hamle1_chain_ast.py, path\to\uxbasic.exe, tools\tests\run_hamle1_chain_ast.bat.

### `tests/uxbasic_hamle1_chain_patch/uxbasic_hamle1_chain_patch/tools/tests/run_hamle1_chain_ast.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Compiler = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\tests\test_hamle1_chain_ast.py.

### `tests/uxbasic_hamle1_chain_patch/uxbasic_hamle1_chain_patch/tools/tests/test_hamle1_chain_ast.py`

HAMLE-1 zincirli nesne/metot parser testi.  Kullanım 1 - sadece yama kaynak kontrolü:     python tools/tests/test_hamle1_chain_ast.py --source-root .  Kullanım 2 - derleyici ile parse-only AST JSON üretip kontrol:     python tools/tests/test_hamle1_chain_ast.py --source-root . --compiler build/uxbasic.exe  Beklenen parser sözleşmesi:     obj.child.method()      -> CALL_EXPR value=obj.child.method, left=FIELD_EXPR(obj.child)     factory().method()      -> CALL_EXPR value=factory.method,   left=CALL_EXPR(factory)     obj.method().next()     -> CALL_EXPR value=obj.method.next,  left=CALL_EXPR(obj.method)     a.b.c()                 -> CALL_EXPR value=a.b.c,            left=FIELD_EXPR(a.b)     other.x.y()             -> CALL_EXPR value=other.x.y,        left=FIELD_EXPR(other.x)

```text
ap.add_argument('--source-root', default='.', help='uXBasic kaynak kökü veya yama paket kökü')
ap.add_argument('--compiler', default='', help='uxbasic.exe yolu; verilmezse sadece statik kaynak kontrolü yapılır')
ap.add_argument('--ast-json', default='', help='önceden üretilmiş AST JSON dosyasını doğrula')
```
Rutinler: fail, ok, read_text, static_source_checks, walk, find_call, assert_kind_value, validate_ast_json, run_compiler_parse_only, main.
Çağrı/yol başvuruları: build/uxbasic.exe, tools/tests/test_hamle1_chain_ast.py, uxbasic.exe.

### `tests/uxbasic_hamle2_runtime_chain_patch/tools/tests/run_hamle2_runtime_chain_patch.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--root
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0test_hamle2_runtime_chain_patch.py.

### `tests/uxbasic_hamle2_runtime_chain_patch/tools/tests/run_hamle2_runtime_chain_patch.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: test_hamle2_runtime_chain_patch.py.

### `tests/uxbasic_hamle2_runtime_chain_patch/tools/tests/test_hamle2_runtime_chain_patch.py`

Hamle-2 runtime zincir yama kontrolu.  Kullanim:   python tools/tests/test_hamle2_runtime_chain_patch.py --root .  Bu test derleyici calistirmaz; kaynakta Hamle-2 sozlesmesinin yerlestigini kontrol eder.

```text
ap.add_argument('--root', default='.')
```
Rutinler: main.
Çağrı/yol başvuruları: tools/tests/test_hamle2_runtime_chain_patch.py.

### `tests/uxbasic_hamle3_mir_x64_chain_patch/uxbasic_hamle3_mir_x64_chain_patch/tools/tests/run_hamle3_mir_x64_chain_patch.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\tests\test_hamle3_mir_x64_chain_patch.py.

### `tests/uxbasic_hamle3_mir_x64_chain_patch/uxbasic_hamle3_mir_x64_chain_patch/tools/tests/run_hamle3_mir_x64_chain_patch.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Compiler = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools/tests/test_hamle3_mir_x64_chain_patch.py.

### `tests/uxbasic_hamle3_mir_x64_chain_patch/uxbasic_hamle3_mir_x64_chain_patch/tools/tests/test_hamle3_mir_x64_chain_patch.py`

Hamle-3 statik yama kontrolü. Derleyici verilirse sadece komut örneği gösterir; asıl kontrol kaynak dosya sözleşmesidir.

```text
ap.add_argument('--compiler', default='', help='İsteğe bağlı uxbasic derleyici yolu')
```
Rutinler: must_contain, main.
Çağrı/yol başvuruları: yok.

### `tests/uxbasic_hamle4_chain_tests/uxbasic_hamle4_chain_tests/tools/tests/hamle4_chain_runner.py`

Hamle-4 uXBasic zincirli nesne/metot testi.  Bu runner iki modda calisir: 1) Kaynak sozlesme testi: Hamle 1-2-3 yama izlerini kaynakta arar. 2) Derleyici/exe testi: uxb/uxbasic exe verilirse AST, runtime, MIR ve x64 ciktilarini uretip kontrol eder.  Kullanim:     python tools/tests/hamle4_chain_runner.py --root .     python tools/tests/hamle4_chain_runner.py --root . --uxb .\bin\uxb.exe     python tools/tests/hamle4_chain_runner.py --root . --uxb .\bin\uxb.exe --require-compiler

```text
parser.add_argument('--root', default='.', help='uXBasic kaynak kok klasoru')
parser.add_argument('--uxb', default=None, help='uxb/uxbasic executable yolu')
parser.add_argument('--require-compiler', action='store_true', help='Derleyici bulunamazsa SKIP degil FAIL ver')
parser.add_argument('--out', default='reports/hamle4_chain', help='Cikti klasoru')
```
Rutinler: read_text, normalize_lines, find_compiler, run_cmd, contract_tests, recursive_json_text, require_patterns, compiler_ast_test, compiler_runtime_ok_test, compiler_runtime_error_test, compiler_recursion_test, compiler_mir_test, compiler_x64_test, compiler_tests, print_results, main.
Çağrı/yol başvuruları: .\\bin\\uxb.exe, bin/uxb.exe, tools/tests/hamle4_chain_runner.py, uxb.exe, uxbasic.exe.

### `tests/uxbasic_hamle4_chain_tests/uxbasic_hamle4_chain_tests/tools/tests/run_hamle4_chain_tests.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
--require-compiler
--root
--uxb
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \yol\uxb.exe, tools\tests\hamle4_chain_runner.py, tools\tests\run_hamle4_chain_tests.bat.

### `tests/uxbasic_hamle4_chain_tests/uxbasic_hamle4_chain_tests/tools/tests/run_hamle4_chain_tests.ps1`

Hamle-4 zincirli nesne/metot regresyon testi Ornek: .\tools\tests\run_hamle4_chain_tests.ps1 .\tools\tests\run_hamle4_chain_tests.ps1 -UxbExe .\bin\uxb.exe -RequireCompiler

```text
[string]$UxbExe = ""
[string]$Root = (Get-Location).Path
[switch]$RequireCompiler
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\tools\tests\run_hamle4_chain_tests.ps1, tools\tests\hamle4_chain_runner.py.

### `tests/uxclazz_codex1/test_generated_names.py`

User-visible generator contract regressions; independent of compiler binaries.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: rejects, test_case_insensitive_field_duplicate, test_trait_accessor_collides_with_field_accessor, test_readonly_still_conflicts_with_trait_getter, test_duplicate_traits, test_duplicate_classes, test_unknown_derive_is_not_silently_ignored, test_valid_composition_and_readonly_contract, test_repository_sample_remains_valid.
Çağrı/yol başvuruları: spec.loader.exe, tools/uxclazz/uxclazz.py.

### `tests/uxclz/run_uxclz_host_parity.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = ".\bin\uxb.exe"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, uxclz_ast.exe, uxclz_mir.exe.

### `tests/uxcollections/build_and_run_uxcollections_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--cflags
--libs
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \msys64\ucrt64\bin\pkg-config.exe, \uxcollections_probe.exe, uxb\runtime_ext\uxcollections\build_uxcollections_dll.bat.

### `tests/uxdataframe/build_and_run_uxdataframe_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxdataframe_probe.exe, uxb\runtime_ext\uxdataframe\build_uxdataframe_dll.bat.

### `tests/uxdataset/build_and_run_uxdataset_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxdataset_probe.exe, uxb\runtime_ext\uxdataset\build_uxdataset_dll.bat.

### `tests/uxgraph/build_and_run_uxgraph_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxgraph_dll_probe.exe, uxb\runtime_ext\uxgraph\build_uxgraph_dll.bat, uxb\runtime_ext\uxgraph\build_uxgraph_fallback_dll.bat.

### `tests/uxllama/build_and_run_uxllama_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxllama_dll_probe.exe, uxb\runtime_ext\uxllama\build_uxllama_dll.bat.

### `tests/uxmath/build_and_run_uxmath_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmath_dll_probe.exe, uxb\runtime_ext\uxmath\build_uxmath_dll.bat.

### `tests/uxmathcore/build_and_run_uxmathcore_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmathcore_probe.exe, uxb\runtime_ext\uxmathcore\build_uxmathcore_dll.bat.

### `tests/uxmatrix/build_and_run_uxmatrix_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxmatrix_probe.exe, uxb\runtime_ext\uxmatrix\build_uxmatrix_dll.bat, uxb\runtime_ext\uxmatrix\build_uxmatrix_fallback_dll.bat.

### `tests/uxmatrix/uxmatrix_complete_probe.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: matrix, remember, values, multiply, transpose, assert_close, assert_matrix_close.
Çağrı/yol başvuruları: yok.

### `tests/uxnn/build_and_run_uxnn_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxnn_dll_probe.exe, uxb\runtime_ext\uxnn\build_uxnn_dll.bat, uxb\runtime_ext\uxnn\build_uxnn_fallback_dll.bat.

### `tests/uxnn2/build_and_run_uxnn2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, uxb\dist\runtime_ext\uxnn2_dll_probe.exe, uxb\runtime_ext\uxnn2\build_uxnn2_dll.bat.

### `tests/uxnn3/build_and_run_uxnn3_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxnn3_dll_probe.exe, uxb\runtime_ext\uxnn3\build_uxnn3_dll.bat.

### `tests/uxonnx/build_and_run_uxonnx_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxonnx_probe.exe, uxb\runtime_ext\uxonnx\build_uxonnx_dll.bat.

### `tests/uxonnx2/build_and_run_uxonnx2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, uxb\dist\runtime_ext\uxonnx2_probe.exe, uxb\runtime_ext\uxonnx2\build_uxonnx2_dll.bat, uxb\runtime_ext\uxonnx2\fetch_uxonnx2_deps.bat.

### `tests/uxstats/build_and_run_uxstats_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxstats_dll_probe.exe, uxb\runtime_ext\uxstats\build_uxstats_dll.bat.

### `tests/uxstats2/build_and_run_uxstats2_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxstats2_dll_probe.exe, uxb\runtime_ext\uxstats2\build_uxstats2_dll.bat.

### `tests/uxtensor/build_and_run_uxtensor_probe.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \uxtensor_probe.exe, uxb\runtime_ext\uxtensor\build_uxtensor_dll.bat.

### `tests/wasm_model/run_wasm_model_tests.ps1`

WASM/WAT ve JS davranis testleri (S-102: WASM/JS ciktisini GERCEKTEN calistiran guvenilir kosucu). Her program: AST yorumlayici (dil referansi), WASM (uxb wat --emit-wasm -> wat2wasm -> node run_wasm.js) ve JS (uxb jsw -> node p.js) ile calistirilir; ikisi de expected/<ad>.txt ile birebir eslesmeli. run_wasm.js ve ux_wasm_runtime.js her derlemede derleyici tarafindan TAZE uretilir (dist\wasm\ altindaki eski kopyalar kullanilmaz). expected\<ad>.contains.txt: "MOTOR=alt dize" -- o motorun sonucu birebir degil, bu dizeyi ICERMELI (net red iletileri)

```text
[string]$Uxb = ".\bin\uxb.exe"
[string]$TestRoot = ".\tests\wasm_model"
```
Rutinler: Norm.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\tools\wabt\bin\wat2wasm.exe.

### `tests/wasm_types/check_wasm_core.py`

Execute emitted WASM with host text operations disabled (console stays bound).

```text
parser.add_argument('--results', required=True)
parser.add_argument('--output', required=True)
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tests/wasm_types/run_wasm_types_tests.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb='.\bin\uxb.exe'
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: ..\turkce_ad\run_tests.py, .\bin\uxb.exe, \.exe.

### `tests/x86_emeklilik/run_x86_emeklilik_tests.ps1`

S-666 (x86 emeklilik, Asama 3): x86 adi hangi yoldan verilirse verilsin ayni acik emekli iletisi doner. 1) CLI: `x86` fiili, --emit-x86, --target-x86, --target x86|win32|windows32|i386|i686 -> CLI_TARGET_RETIRED (tum fiillerde). Eskiden yalniz `x86` fiili reddediliyor, `run --target-x86` sessizce calisiyor, `bld --target x86` sessizce x64 EXE uretiyordu. 2) Satir ici makine kodu: INLINE("x86"|"x86_32"|"i386"|"win32",...) -> bld hattinda "x86 (32-bit) INLINE blocks are retired". 3) Interop arac zinciri: UXB_TARGET_ARCH=x86... ve INLINE politikasindaki ARCH=x86 -> "retired 32-bit (x86) target". 4) (Asama 4) Arac betikleri: uxb_switchboard.ps1 -Mode build-compiler-x86 / -NativeArch x86 ve Resol

```text
[string]$Uxb = '.\bin\uxb.exe'
```
Rutinler: Check, Run, RunPwsh, CheckCliRetired, CheckBldText.
Çağrı/yol başvuruları: .\bin\uxb.exe, _retired\x86\build_32.bat, build_32.bat, fbc32.exe, main_32.exe, main_64.exe, run_ffi_conv3_native_lanes.ps1, tool_py\tools\control\uxb_switchboard.ps1, tool_py\tools\control\workspace_root_helpers.ps1, tools\run_ffi_conv3_native_lanes.ps1, uxb_switchboard.ps1.

### `tools/analyze_surface_example_gaps.py`

Compare lexer/preprocessor surfaces with existing executable examples.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: lexer_keywords, preprocess_commands, source_files, main.
Çağrı/yol başvuruları: yok.

### `tools/archive_freebasic_c_sources.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string[]]$EntryPoint = @("src\wrappers\uxb_main_wrapper.bas")
[string]$ArchiveRoot = "build\freebasic_c_sources"
[string]$Fbc = "tools\FreeBASIC-1.10.1-win64\fbc64.exe"
[switch]$ForceRegenerate
```
Rutinler: Get-RelativePathCompat.
Çağrı/yol başvuruları: tools\FreeBASIC-1.10.1-win64\fbc64.exe.

### `tools/audit/uxb_ast_contract_audit.py`

Step 2 AST contract audit for uXBasic.  Bu araç sadece denetim/rapor üretir. Ana compiler davranışı FreeBASIC kod tabanındadır.

```text
positional: sys.argv[1:]
```
Rutinler: root, text, rel, collect_contract_nodes, nearest_function, collect_parser_nodes, group_for, kind_for, layer_status, mir_lowering_status, mir_verify_status, wasm_status, final_decision, build_matrix, write_csv, write_markdown, write_ast_docs, write_outputs, gate, main.
Çağrı/yol başvuruları: tools/uxb_js_transpiler_wasm_backend.py.

### `tools/audit/uxb_ast_contract_build_matrix.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_ast_contract_collect_contract_nodes.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_ast_contract_collect_handlers.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_ast_contract_collect_parser_nodes.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_ast_contract_fake_status_scan.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_ast_contract_gate.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/audit/uxb_step1_surface_core.py`

Step 1 surface matrix builder and gates for uXBasic.

```text
positional: sys.argv[1:]
```
Rutinler: find_project_root, read_text, iter_layer_files, extract_lexer_keywords, classify_keyword_group, classify_keyword_kind, example_for_name, rel, layer_texts, name_patterns, has_evidence, evidence_file, keyword_rows, operator_rows, extension_rows, library_rows, base_row, apply_layer_statuses, mark_compile_time, execution_present, first_source, infer_ast_node, infer_mir_opcode, library_example, build_surface_rows, write_csv, read_csv, write_matrix_markdown, write_docs, extension_doc, write_library_matrix, wasm_doc, write_reports, write_fake_status_scan, build_all, validate_rows, scan_disallowed, write_gate_report, run_gate, main.
Çağrı/yol başvuruları: tools/uxb_js_transpiler_wasm_backend.py.

### `tools/benchmark_selected_execs.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[int]$Iterations = 30
[string]$OutCsv = "reports/perf_selected_execs.csv"
```
Rutinler: Get-P95, Run-One.
Çağrı/yol başvuruları: tests/run_class_method_dispatch_exec_ast_64.exe, tests/run_collection_engine_exec_64.exe, tests/run_percent_preprocess_exec_64.exe.

### `tools/claude/uxb_build.ps1`

uXBasic derleyicisini (FreeBASIC) bin\uxb_<Name>.exe olarak derler. .\tools\claude\uxb_build.ps1 -Name claude1_f2g Hedef exe o anda calisiyorsa (baska bir test/oturum kullaniyor) DERLEMEZ: 2026-09-27'de ayni exe'ye iki derleme ayni anda yazdi. Cikti: "rc=<kod>" + ilk 15 hata satiri. bin\uxb.exe (Codex'in ana derleyicisi) -Name ile hedeflenemez. Kaynak kok (src/wrappers iceren). Bos = bu deponun canli agaci. Ozel calisma kopyasindan derlemek icin (Codex'in canli agac hash dogrulamasini bozmamak icin): -SourceRoot <kopya>. Cikti HEP bu deponun bin\ klasorune yazilir.

```text
[Parameter(Mandatory = $true)][ValidatePattern('^[A-Za-z0-9_]+$')][string]$Name
[string]$SourceRoot = ''
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\tools\claude\uxb_build.ps1, Name.exe, bin\uxb.exe, fbc64.exe.

### `tools/claude/uxb_regression.ps1`

Model test paketlerini (tests\run_all_model_tests.ps1) koşar; sonucu build\claude_reports\ altina yazar ve yalniz ozet + dusen kontrolleri basar. .\tools\claude\uxb_regression.ps1 -Uxb .\bin\uxb_claude1_f2f.exe [-Only task_sync,routine_scope] Uzun surer (tam kosu ~1 saat): arka planda baslatilmasi onerilir. Dusen bir testin bu degisiklikten mi yoksa onceden mi geldigini ayirmak icin: .\tools\claude\uxb_run3.ps1 -File <test> -Uxb <eski exe> ile karsilastir.

```text
[string]$Uxb = '.\bin\uxb.exe'
[string[]]$Only = @()
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\bin\uxb_claude1_f2f.exe, .\tests\run_all_model_tests.ps1, .\tools\claude\uxb_regression.ps1, .\tools\claude\uxb_run3.ps1, tests\run_all_model_tests.ps1.

### `tools/claude/uxb_run3.ps1`

Bir uXBasic programini AST, canonical-MIR ve native x64 (bld) motorlarinda calistirir, ciktilari tek satirda yan yana verir. -Legacy ile eski AST-x64 motoru da eklenir. .\tools\claude\uxb_run3.ps1 -File build\deneme.bas -Uxb .\bin\uxb_claude1_f2f.exe [-NativeRepeat 3] [-Workers 2] [-Legacy] Satirlar " | " ile birlestirilir; INFO/WARN satirlari atilir. Native derleme klasoru %TEMP% altinda acilir ve silinir.

```text
[Parameter(Mandatory = $true)][string]$File
[string]$Uxb = '.\bin\uxb.exe'
[int]$NativeRepeat = 1
[string]$Workers = ''
[switch]$Legacy
```
Rutinler: Clean.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\bin\uxb_claude1_f2f.exe, .\tools\claude\uxb_run3.ps1, program.exe.

### `tools/claude/uxb_wine_alti.py`

uXBasic alti motor koşucusu (Wine; hedef Windows x64). tests/turkce_ad/run_tests.py vaka sözleşmesinin aynısı: cases.json ya da expected/<ad>.txt, .engines.txt (ENGINE=run/reject[:metin]), .contains.txt, .stdin.txt. Kullanim: alti.py <aday> <test_klasoru> [--engines AST,MIR,...] [--jobs N] [--only a,b]

```text
ap.add_argument('comp')
ap.add_argument('tdir')
ap.add_argument('--engines')
ap.add_argument('--jobs', type=int, default=4)
ap.add_argument('--only')
ap.add_argument('--json')
ap.add_argument('--kv', action='store_true')
```
Rutinler: w, norm, raw_stdout, run, load_cases_kv, load_cases, native_build, run_case, main, harita.
Çağrı/yol başvuruları: /link_program.bat, /program.exe, /tools/wabt/bin/wat2wasm.exe, /uxb.exe, alti.py, link_program.bat, program.exe, tests/kv_kapanis/run_kv_kapanis_tests.ps1, tests/turkce_ad/run_tests.py, uxb_loader_probe.exe.

### `tools/claude/uxb_wine_bench.py`

Motor basina calisma suresi (derleme haric), en iyi N: python3 bench.py <comp_dir> <src.uxb> <ENG,...> [N]

```text
positional: sys.argv[2]
positional: sys.argv[1]
positional: sys.argv[4]
positional: sys.argv[3]
positional: sys.argv[1]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: /tools/wabt/bin/wat2wasm.exe, /uxb.exe, bench.py.

### `tools/claude/uxb_wine_difftest.py`

Fark testi: iki derleyicinin ayni kaynaklarda (motor basina) cikti+rc karsilastirmasi. Beklenen dosya gerekmez.

```text
positional: sys.argv[1]
positional: sys.argv[2]
positional: sys.argv[3]
positional: sys.argv[5]
positional: sys.argv[4]
```
Rutinler: one.
Çağrı/yol başvuruları: /uxb.exe.

### `tools/claude/uxb_wine_kos.py`

uXBasic motor kosucusu (Wine). Kullanim: kos.py <derleyici_klasoru> <test_klasoru> [motorlar]

```text
positional: sys.argv[1]
positional: sys.argv[2]
positional: sys.argv[3]
```
Rutinler: w, run, clean, engine.
Çağrı/yol başvuruları: /uxb.exe, kos.py.

### `tools/claude/uxb_wine_ret_kos.py`

Ret (reddetme) kosucusu: cases.json'daki her vaka icin beklenen mesaj + kaynak satir/sutun kontrolu. Kullanim: ret_kos.py <derleyici> <ret_klasoru> [AST,MIR,JS]

```text
positional: sys.argv[1]
positional: sys.argv[2]
positional: sys.argv[3]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: /uxb.exe, ret_kos.py.

### `tools/claude/uxb_wine_sampler.py`

Yigin taramali ornekleyici: ana is parcacigi yigininda .text'e dusen adresleri sembollestirir (dahil-sayim, ornek basina bir kez).

```text
positional: sys.argv[1]
positional: sys.argv[2]
positional: sys.argv[3]
positional: sys.argv[4]
positional: sys.argv[5]
```
Rutinler: name.
Çağrı/yol başvuruları: yok.

### `tools/control/apply_adim44_remaining_gaps.py`

Idempotently repair the ADIM36/44 negative-test fail-close runner.  The historical copy of this tool was truncated. This implementation either verifies that the active runner already contains the ADIM44 contract or copies the complete fixed runner retained beside it.

```text
ap.add_argument('--repo', default='.')
ap.add_argument('--patch-root', default='patch_files')
```
Rutinler: find_root, main.
Çağrı/yol başvuruları: tool_py/tools/control/adim36_full_surface_runner_FIXED.py, tool_py/tools/control/uxb_adim36_full_surface_runner.py, tools/control/adim36_full_surface_runner_FIXED.py, tools/control/uxb_adim36_full_surface_runner.py.

### `tools/control/uxb_surface_lifecycle_matrix.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--strict', action='store_true')
```
Rutinler: load_core, ensure_dir, write_csv, status_to_route, runtime_route, compile_time_route, lifecycle_route, matrix_row, find_blockers, target_backend_blockers, test_plan, gate_markdown, main.
Çağrı/yol başvuruları: spec.loader.exe, uxb_step1_surface_core.py.

### `tools/diagnostics/verify_final_ffi_quickjs_release.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
ap.add_argument('--root', required=True)
ap.add_argument('--json-out')
```
Rutinler: main, emit, add, read.
Çağrı/yol başvuruları: compiler/scripts/run_final_ffi_quickjs_release_gate.ps1, runtime_ext/uxffi/build_uxffi_dll.bat, tests/libraries/ffi_final/test_uxffi_uxconfig_roundtrip.py, tests/libraries/uxjsruntime/test_generated_js_e2e.py, tools/release/package_uxbasic_distribution_final.ps1.

### `tools/diagnostics/verify_post_quickjs_patch.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
parser.add_argument('--root', required=True)
parser.add_argument('--json-out')
```
Rutinler: main, check.
Çağrı/yol başvuruları: Move-StaleNestedTrees.ps1, runtime_ext/uxffi/build_uxffi_dll.bat, tests/libraries/ffi_final/test_uxffi_uxconfig_roundtrip.py, tests/libraries/uxjsruntime/test_generated_js_e2e.py.

### `tools/docs/audit_pck_documents.py`

Inventory PCK documents and flag legacy claims without rewriting archives.

```text
parser.add_argument('--root', default='.')
parser.add_argument('--output', default='reports/pck_document_audit_20260727.json')
```
Rutinler: sha256, main.
Çağrı/yol başvuruları: yok.

### `tools/docs/generate_cli_reference_table.py`

Generate the complete CLI reference table from the canonical registry export.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: clean.
Çağrı/yol başvuruları: .\bin\uxb.exe.

### `tools/extract_matrix_psrt_nonok.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$InputPath = "reports/uxbasic_operasyonel_eksiklik_matrisi.md"
[string]$OutputCsv = "reports/matrix_psrt_nonok_inventory.csv"
[switch]$Summary
```
Rutinler: Resolve-RepoPath, Normalize-Token, Split-MarkdownRow, Test-SeparatorRow, Get-SectionFamily, Get-HeaderMap, Get-Cell, Normalize-Status, Get-Severity, Get-TrackedStatus.
Çağrı/yol başvuruları: yok.

### `tools/forensic_matrix_full_scan.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: Get-Tokens, Get-FeatureProbePatterns.
Çağrı/yol başvuruları: yok.

### `tools/generate_missing_library_surface_tests.py`

Generate parser/semantic examples only for library APIs absent from tests.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: dummy_for, declarations, main.
Çağrı/yol başvuruları: yok.

### `tools/gsl/generate_gsl_export_catalog.py`

Build and verify a complete installed-GSL export catalog for UXGSL.  The catalog is generated from the exact PE DLLs staged by MSYS2, rather than from a hand-maintained list. It therefore covers every callable GSL/CBlas export in the installed binary, including APIs which require callbacks or aggregate ABI descriptors and are invoked through uxcapi.

```text
parser.add_argument('--objdump', required=True, type=Path)
parser.add_argument('--gsl-dll', required=True, type=Path)
parser.add_argument('--cblas-dll', required=True, type=Path)
parser.add_argument('--out', required=True, type=Path)
parser.add_argument('--verify', action='store_true')
```
Rutinler: exports_from_objdump, group_for, verify_loaded_exports, main.
Çağrı/yol başvuruları: yok.

### `tools/gsl/generate_gsl_header_bindings.py`

Generate auditable UXGSL metadata and checked scalar wrappers from GSL headers.  This deliberately avoids pretending that every C declaration is equally safe. It inventories every public GSL declaration, then generates wrappers only when the header proves a scalar function has a matching ``*_e`` result API.  Those wrappers preserve the UXGSL status contract instead of bypassing GSL errors.

```text
parser.add_argument('--headers', required=True, type=Path)
parser.add_argument('--export-catalog', required=True, type=Path)
parser.add_argument('--metadata-out', required=True, type=Path)
parser.add_argument('--c-include-out', required=True, type=Path)
parser.add_argument('--basic-include-out', required=True, type=Path)
parser.add_argument('--basic-module-dir', required=True, type=Path)
parser.add_argument('--module-header-dir', required=True, type=Path)
parser.add_argument('--header-include-out', required=True, type=Path)
```
Rutinler: squash, strip_source, top_level_statements, split_top_level, normalize_type, parse_argument, canonical_type, scalar_kind, basic_suffix, basic_case_tag, c_arguments, c_call_arguments, basic_arguments, parse_headers, export_names, checked_scalar_wrappers, emit_c_include, basic_function_lines, emit_basic_modules, emit_basic_include, emit_header_include, main.
Çağrı/yol başvuruları: tools/gsl/generate_gsl_header_bindings.py.

### `tools/js_runtime/generate_js_runtime_fbs.py`

JS calisma zamanini derleyiciye gomer: runtime/js/common/ux_runtime_core.js -> js_runtime_embedded_generated.fbs    python tools/js_runtime/generate_js_runtime_fbs.py [--root .] [--check] [--force]  Koruma kurallari ve cikis kodlari: tools/maintenance/uxb_embed_guard.py.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: _render, targets.
Çağrı/yol başvuruları: tools/js_runtime/generate_js_runtime_fbs.py, tools/maintenance/uxb_embed_guard.py.

### `tools/kitap/arac_dogrula.py`

Kılavuzdaki ARAÇ örneklerini (betikler) çalıştırır ve '#=' ile yazılmış beklenen çıktıyla karşılaştırır.  Örnek dosya: tools/kitap/kilavuz_v2/arac_ornekleri/<grup>/<ad>.py (ya da .ps1, .js)     # KONU: ...      # KOMUTLAR: ...      # ACIKLAMA: ...     #= beklenen çıktının 1. satırı  (.py/.ps1 için '#=', .js için '//=') Betik proje kökünden çalıştırılır; derleyici yolu UXB_EXE ortam değişkeniyle verilir. Sonuç: docs/kitaplar/_ortak/arac_sonuclari.json Kullanım: python tools/kitap/arac_dogrula.py [--uxb bin\uxb_kilavuz_20261007.exe] [--grup meta] [--ad ast_api_belgesi]

```text
ap.add_argument('--uxb', default=os.path.join(KOK, 'bin', 'uxb_kilavuz_20261007.exe'))
ap.add_argument('--grup')
ap.add_argument('--ad')
ap.add_argument('--sonuc', default=SONUC)
```
Rutinler: oku, calistir, main.
Çağrı/yol başvuruları: .py/.ps1, bin\\uxb_kilavuz_20261007.exe, sys.exe, tools/kitap/arac_dogrula.py, uxb_kilavuz_20261007.exe.

### `tools/kitap/dil_tanimi_birlestir.py`

uXBasic Dil Tanımı birleştirici.  docs/kitaplar/_ortak/dil_tanimi/alanlar/<alan>/bolum.md bölümlerini sırayla tek belgeye (docs/kitaplar/UXBASIC_DIL_TANIMI.md) birleştirir ve ekleri ogeler.json / sonuc.json / yüzey envanterlerinden MEKANİK olarak üretir (elle yazılmaz, uydurulamaz):    Ek A  Uygunluk tablosu   — her öğe: karar, AST/MIR/x64 durumu, örnek, sorun numaraları   Ek B  Karar bekleyenler  — ÖNERİ ve KARAR GEREKİYOR öğeleri (Mete'nin onayı için)   Ek C  Uyum hataları      — bölümlerin bulduğu sorunlar (SORUN_TAKIP numaraları + yeni bulgular)   Ek D  Kütüphane imza kataloğu — kutuphane_yuzeyi.json'dan 46 kütüphanenin tüm fonksiyon/sub imzaları   Ek E  Kapsam denetimi    — lexer anahtar sözcükleri, yerleşik adlar ve kütüphanelerden belgede                              hiç geçmeyenler (boş değilse belge eksiktir)  Kullanım: python tools/kitap/dil_tanimi_birlestir.py [--denetim-json <yol>] Çıkış kodu: 0 = kapsam tam, 3 = kapsam eksiği var (Ek E dolu), 2 = bölüm/JSON hatası.

```text
ap.add_argument('--denetim-json', help="workflow denetim özetlerinin JSON'u (isteğe bağlı, Ek C'ye eklenir)")
```
Rutinler: oku_json, alan_listesi, bolum_basligi, durum_hucresi, md_kacis, normal_ad, main, geciyor.
Çağrı/yol başvuruları: tools/kitap/dil_tanimi_birlestir.py, tools/kitap/yuzey_tara.py.

### `tools/kitap/dis_danis.py`

Dış yapay zekâ (Kimi / Gemini / ChatGPT) ile belge denetimi.  Bir denetim isteğini (Markdown) ve ek dosyaları (satır numaralı TAM metin) sırayla verilen sağlayıcılara sorar; ilk başarılı cevabı yapılandırılmış JSON olarak kaydeder. Harita doldurucunun istemcisini, kotasını ve anahtar dosyasını kullanır (UxbRAG\UXB_HYBRID_RAG_V4_YORUMLU_JSON\tools\uxb_harita_doldur.py) — günlük sınırlar ortaktır ve aşılmaz. Diskteki hiçbir kaynağı değiştirmez.    python tools/kitap/dis_danis.py --istek istek.md --ek docs/kitaplar/_ortak/dil_tanimi/alanlar/05_ifadeler/bolum.md          --ek src/parser/parser/parser_expr.fbs --saglayici kimi,gemini2,gemini --cikti cevap.json  Çıkış kodu: 0 cevap alındı, 1 hiçbir sağlayıcı cevap vermedi (sebep cikti dosyasında ve ekranda).

```text
ap.add_argument('--istek', required=True, help='Denetim görevini anlatan Markdown dosyası')
ap.add_argument('--ek', action='append', default=[], help='İsteğe eklenecek dosya (birden çok)')
ap.add_argument('--saglayici', default='kimi,gemini2,gemini', help='Sırayla denenecek sağlayıcılar')
ap.add_argument('--cikti', required=True, help='Cevabın yazılacağı JSON dosyası')
ap.add_argument('--max-token', type=int, default=16000)
```
Rutinler: numarali, main.
Çağrı/yol başvuruları: UxbRAG\\UXB_HYBRID_RAG_V4_YORUMLU_JSON\\tools\\uxb_harita_doldur.py, tools/kitap/dis_danis.py.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/kendi_dll.py`

KONU: Kendi C kütüphanenizi derleyip uXBasic'ten çağırmak (üç yerel motorda aynı sonuç) KOMUTLAR: gcc -shared · CALL(DLL) · VARPTR · uxb run · uxb bld ACIKLAMA: C ile küçük bir DLL yazılıp derlenir; uXBasic programı onu CALL(DLL, ...) ile çağırır (tamsayı, ondalıklı, metin ve dizi göstericisi). Aynı program AST, MIR ve x64 motorlarında çalıştırılıp çıktılar karşılaştırılır. DLL adı yalnız dosya adıdır; DLL, programın çalıştığı klasörde bulunmalıdır. = topla = 5 = harf = 3 = kare = 2.25 = ortalama = 3 = buyuk = 5000000000 = motorlar ayni: evet (AST, MIR, x64)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, p.exe, uxb.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/uxbdll_ile_dll.py`

KONU: uXBasic kodunu DLL ürününe dönüştürmek (uxbdll aracı) ve o DLL'i uXBasic'ten çağırmak KOMUTLAR: uxb bld --x64-mode MIR · tools/uxbdll/uxbdll.py · CALL(DLL) · INCLUDE · CLASS · DELETE ACIKLAMA: examples/uxbdll/uxoop_module.uxb, iki sınıf (Counter, Dog:Animal) ve dışarıya açılan düz köprü işlevleri içerir. Önce derleyici bu modülü MIR yolundan x64 yapıtlarına (program.asm, obj, bağlama dosyası) derler. Sonra uxbdll aracı, manifestte (uxoop_module.uxdll.json) sayılan işlevleri DLL'e dışa aktarır, bir .def dosyası, bir uXBasic sarmalayıcısı (.bas) ve dışa aktarım denetimi üretir. Son olarak ayrı bir uXBasic programı sarmalayıcıyı INCLUDE eder ve DLL'in içindeki nesneleri (sayaç, köpek) yar

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari, ileri.
Çağrı/yol başvuruları: p.exe, sys.exe, tools/uxbdll/uxbdll.py, uxb.exe, uxbdll.py.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/uxclazz_uretici.py`

KONU: UXClazz kaynak üreticisi: CLAZZ bildiriminden sınıf kodu üretmek KOMUTLAR: tools/uxclazz/uxclazz.py · CLAZZ DATA · DERIVE EQ, HASH, CLONE, TOSTRING · uxb run · uxb bld ACIKLAMA: UXClazz derleyicinin bir parçası değil, derleyiciden önce çalışan bir Python aracıdır: .uxclz dosyasındaki CLAZZ bildirimini okur ve normal uXBasic CLASS koduna (kurucu, Get/Set metotları, Equals, MAGIC HASH/CLONE/TOSTRING) dönüştürür. Bu betik küçük bir CLAZZ DATA bildirimi yazar, aracı çalıştırır, çıktının başına/sonuna bir MAIN ekler ve üretilen sınıfı AST, MIR ve x64 motorlarında çalıştırıp çıktıları karşılaştırır. Üretici bugünkü derleyiciyle iki yerde uyuşmaz: farklı tipli alanlar için yazdığı Set<Alan>(v

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari.
Çağrı/yol başvuruları: p.exe, sys.exe, tools/uxclazz/uxclazz.py, uxb.exe, uxclazz.py.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/wat_el_yazisi_uxwasmrt.py`

KONU: Elle yazılmış WAT modülünü wat2wasm ile derleyip uxwasmrt (wasmtime) üzerinden uXBasic'ten çağırmak KOMUTLAR: wat2wasm · uxwasmrt.WasmOpenFile · WasmCallI32_1 · WasmCallI32_2 · WasmLastError · uxb wat --emit-wasm · uxb run · uxb bld ACIKLAMA: Üç tamsayı işlevi (EBOB, FIB, COLLATZ) WebAssembly metin biçiminde (WAT) elle yazılır, wat2wasm ile ikiliye çevrilir ve uXBasic programı uxwasmrt ile yükleyip çağırır. Aynı algoritmalar uXBasic'te de yazılmıştır; program iki sonucu 1600 + 41 girdide karşılaştırır. İkinci bölüm bir sınırı gösterir: uXBasic'in kendi ürettiği WASM modülü her zaman dört "ux" içe aktarması taşır ve uxwasmrt (yalnız çekirdek i32 modülleri) onu açıkça reddeder (G-WASM-10

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari.
Çağrı/yol başvuruları: istemci.exe, uxb.exe, wat2wasm.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/yerel_http_istemci.py`

KONU: uxhttp ile bir HTTP hizmetini kullanmak: GET, POST+JSON, yönlendirme, zaman aşımı ve yeniden deneme (üç yerel motorda aynı sonuç) KOMUTLAR: uxhttp.Open · SetUrl · SetMethod · AddHeader · SetBody · SetTimeout · FollowRedirects · Perform · Status · ResponseText · ErrorText · uxjson.Parse · uxdatetime.SleepMilliseconds · uxb run · uxb bld ACIKLAMA: Python ile yerel bir HTTP hizmeti açılır (dış ağ gerekmez); uXBasic programı onu uxhttp (libcurl) ile çağırır. HTTP durum kodu (404, 500) ile ağ kodu (Perform'un döndürdüğü libcurl kodu: 0 tamam, 3 geçersiz adres, 28 zaman aşımı) ayrı şeylerdir; program ikisini ayrı denetler. Yanıt gövdesi uxjson ile çözülür. Kararsız bir uç noktaya artan bekle

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari, motor_calistir, log_message, yanit, do_GET, do_POST, __init__, handle_error.
Çağrı/yol başvuruları: istemci.exe, uxb.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/dis/zip_cikar_dogrula.py`

KONU: ZIP arşivini uxarchive ile açıp içeriği SHA-256 ile doğrulamak ve zip-slip saldırısına karşı korumayı sınamak (üç yerel motorda aynı sonuç) KOMUTLAR: python zipfile · uxarchive.EntryCount · ExtractAll · ErrorText · uxfs.ReadAllText · uxfs.DirectoryExists · uxfs.FileExists · uxcrypto.Sha256Text · uxb run · uxb bld ACIKLAMA: Python iki ZIP üretir: düzgün bir arşiv (iç içe klasör ve boş klasör dahil) ve içinde "../kacak.txt" adlı hileli bir giriş bulunan arşiv (zip-slip saldırısı). uXBasic programı uxarchive (libarchive tabanlı) ile ikisini de açar; düzgün arşivde her dosyanın SHA-256 özetini Python'un hesapladığı özetle karşılaştırır, hileli arşivde kütüphanenin girişi reddettiğini ve he

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, sonuc_satirlari, sha.
Çağrı/yol başvuruları: arsiv.exe, uxb.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/hedefler/bes_motor_ayni_program.py`

KONU: Aynı uXBasic programını beş motorda çalıştırıp çıktıları karşılaştırmak: AST, MIR, x64, JS ve WASM KOMUTLAR: uxb run · uxb run --interpreter-backend MIR · uxb bld --build-x64 · uxb jsw --js-out · uxb wat --emit-wasm --wat2wasm · node ACIKLAMA: Tamsayı, döngü, özyineleme ve koşul kullanan küçük bir program (100'e kadar asal sayıların toplamı, Fibonacci, en büyük ortak bölen, Collatz adım sayısı, faktöriyel) beş hedefte çalıştırılır. Program yalnız tamsayı yazdırır, çünkü WASM hedefi henüz metin (G-WASM-8) ve ondalıklı sayı (G-WASM-7) desteklemez. AST ve MIR yorumlayıcı, x64 yerel kod, JS node ile, WASM wat2wasm + node ile çalışır. Beş çıktı satır satır karşılaştırılır; fark varsa hangi 

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir, satirlar.
Çağrı/yol başvuruları: p.exe, uxb.exe, wat2wasm.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/meta/ast_api_belgesi.py`

KONU: Derleyicinin AST raporundan işlev ve sınıf belgesi çıkarmak KOMUTLAR: uxb ast --ast-json-out ACIKLAMA: Derleyici kaynağı çözümler ve AST'yi JSON olarak yazar. Bu betik o JSON'u okuyup işlev, yordam ve sınıf imzalarını listeler; kaynağı kendisi ayrıştırmaz. = FUNCTION Topla(a AS I32, b AS I32) AS I32   [satir 1] = SUB Selam(ad AS STRING)   [satir 5] = CLASS Nokta { x AS I32, y AS I32 }   [satir 9]

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: ast_al, parametreler, donus_tipi.
Çağrı/yol başvuruları: uxb.exe.

### `tools/kitap/kilavuz_v2/arac_ornekleri/meta/test_kosucu_uret.py`

KONU: AST'den sınama işlevlerini bulup sınama koşucusu üretmek (meta üretim) KOMUTLAR: uxb ast --ast-json-out · uxb run --interpreter-backend MIR ACIKLAMA: Adı Test_ ile başlayan ve BOOLEAN döndüren her işlev bulunur; her biri için çağrı yazan bir koşucu üretilir ve MIR yorumlayıcısıyla çalıştırılır. Elle liste tutmak gerekmez. = bulunan sinamalar: Test_Toplama, Test_Carpma, Test_Hatali = Test_Toplama: gecti = Test_Carpma: gecti = Test_Hatali: KALDI = ozet: 2 gecti, 1 kaldi

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: calistir.
Çağrı/yol başvuruları: uxb.exe.

### `tools/kitap/kilavuz_v2/ilerleme_guncelle.py`

ILERLEME.md'deki "Bölümler ve durum" tablosunun Durum sütununu kaynak şablonlardan sayarak yazar.  Sayılan her değer şablondan gelir, elle girilmez:   satır   = şablon dosyasının satır sayısı   örnek   = {{ORNEK:...}} yer tutucusu (aynı örnek iki bölümde geçerse ikisinde de sayılır)   kayıt   = şablonda geçen benzersiz Ek G kaydı (G-ALAN-n)   hedef   = "◇ HEDEF" işaretli yer Kullanım (proje kökünden): python tools\kitap\kilavuz_v2\ilerleme_guncelle.py

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: sayimlar, durum, main.
Çağrı/yol başvuruları: ilerleme_guncelle.py, tablo_denetle.py, tools\\kitap\\kilavuz_v2\\ilerleme_guncelle.py, uret.py.

### `tools/kitap/kilavuz_v2/sorun_takibe_isle.py`

Kılavuz V2 sınır kataloğunu (veri/sinirlar.txt) ai_koordinasyon/SORUN_TAKIP.md'ye işler.  Her katalog kaydı (G-xxx-n) için SORUN_TAKIP'ta AYRI bir S-numaralı kayıt açar; böylece her kusur sırayla ve tek tek düzeltilebilir. Eşleme veri/sorun_eslemesi.txt dosyasında tutulur ('G-CLI-1 = S-205'); eşlemesi olan kayıt yeniden yazılmaz, bu yüzden betik katalog büyüdükçe yeniden çalıştırılabilir (yalnız yeni kayıtlar eklenir).  Yan çıktı: ai_koordinasyon/KILAVUZ_V2_SORUN_DIZINI.md (önerilen düzeltme sırasına göre dizin; her çalıştırmada yeniden yazılır).  Kullanım:   python tools/kitap/kilavuz_v2/sorun_takibe_isle.py --dene      # ne yapılacağını yazar, dosyaya dokunmaz   python tools/kitap/kilavuz_v2/sorun_takibe_isle.py             # yazar

```text
ap.add_argument('--dene', action='store_true', help='dosyaya yazmadan ne yapılacağını göster')
```
Rutinler: katalog_oku, esleme_oku, kisa_baslik, kayit_metni, dizin_metni, capraz_basvuru, main.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261007.exe, bin\\uxb_kilavuz_20261013.exe, bin\\uxb_kilavuz_20261013_1704.exe, bin\\uxb_kilavuz_20261013_2333.exe, bin\\uxb_kilavuz_20261014_0253.exe, tests\\run_all_model_tests.ps1, tools/kitap/kilavuz_v2/sorun_takibe_isle.py.

### `tools/kitap/kilavuz_v2/tablo_denetle.py`

Üretilen kılavuzdaki Markdown tablolarının sütun sayısı tutarlı mı? (kod blokları ve ters tırnak içindeki | sayılmaz)  Kullanım (proje kökünden): python tools/kitap/kilavuz_v2/tablo_denetle.py [kılavuz.md] Çıkış kodu: sorunlu satır yoksa 0, varsa 1.

```text
positional: sys.argv[1]
```
Rutinler: sutun_say.
Çağrı/yol başvuruları: tools/kitap/kilavuz_v2/tablo_denetle.py.

### `tools/kitap/kilavuz_v2/uret.py`

uXBasic Hedeflenen Sistem ve Kullanma Kılavuzu V2 üreticisi.  sablon/*.md dosyalarını sırayla birleştirir; yer tutucuları DOĞRULANMIŞ içerikle doldurur:    {{ORNEK:grup/ad}}                  docs/kitaplar/_ortak/ornekler/<grup>/<ad>.uxb: kod + beklenen çıktı + motor durumu   {{ORNEK:grup/ad|baslik=Metin}}     aynısı, üstte kalın başlıkla   {{ORNEK:grup/ad|durum=gizle}}      motor durum satırını göstermez   {{ORNEK:grup/ad|anlat=evet}}       örnek dosyasındaki ACIKLAMA metnini kodun üstünde alıntı bloğu olarak gösterir (içindeki G-kayıtları "anılmış" sayılır)   {{ORNEKKOD:grup/ad}}               yalnız kod (çıktısız, durumsuz)   {{ARAC:grup/ad|baslik=..}}         tools/kitap/kilavuz_v2/arac_ornekleri altındaki betik (Python/PowerShell/JS) + beklenen çıktı + doğrulama   {{CLI_SECENEKLER}}                 uxb --help kayıt listesinden seçenek tabloları   {{ESLIK_OZETI}}                    örnek sonuçlarından motor eşliği özeti   {{ESLIK_TOPLAM}}                   aynı verinin tek cümlelik toplamı (her motorda geçen / beklentili örnek)   {{SINIRLAR}}                       veri/sinirlar.txt: bilinen sınırlar kataloğu (alan alan tablo + tür özeti)   {{SINIRLAR:ALAN}}                  yalnız bir alanın tablosu (örn. CLI, JS)   {{ONISLEMCI}}                      veri/onislemci.txt: 125 önişlemci yönergesinin dizini (kaynaktaki listeyle karşılaştırılır)   {{ONISLEMCI:Grup adı}}             yalnız bir grubun tablosu   {{KUTUPHANELER}}                   include/modules/*.uxmh dizini: başlık, ad alanı, işlev sayısı (kaynaktan sayılır), DLL sembol denetimi                                      (veri/dll_denetim.json), el yazması açıklama (veri/kutuphaneler.txt) ve örnek durumu   {{KUTUPHANELER:Kategori}}          yalnız bir kategorinin tablosu   {{SURUM}}                          derleyici dosyası + SHA256 (doğrulamada kullanılan)   {{KARARLAR}}                       her bölümün 'N.k … programlama kararları' maddelerini bölüm bölüm toplar (K<bölüm>.<sıra> numaralı)   {{KARARLAR:OZET}}                  yalnız özet tablo: bölüm başına karar sayısı   {{ANAHTAR_SOZCUKLER}}              Ek A: lexer_keyword_table.fbs'den gruplu sözcük tablosu + 18.09 tasarım karşılaştırması + bağlamsal sözcükler   {{YERLESIK_ISLEVLER}}              Ek B: veri/yerlesik_islevler.csv (uxb sem --type-infer-report-csv-out) + veri/islev_aciklamalari.txt   {{ONISLEMCI_DIZINI}}               Ek C: önişlemci yönergelerinin alfabetik dizini (söz dizimi, durum)   {{CALLDLL_YOGUN}}                  libsx modüllerinde `CALL(DLL, …)` kullanan modül sayısı ve en yoğun altı modül (kaynaktan sayılır)  Sonuç dosyaları (ornek_dogrula.py --web çıktıları) SONUC_DOSYALARI sırasıyla birleştirilir; sonrakiler öncekini ezer. Referans verilen bir örnek bulunamazsa ya da AST/MIR/x64'te beklenen çıktıyı vermiyorsa üretim UYARI yazar; --sert verilirse çıkış kodu 1 olur (sahte "çalışıyor" yazılmasın).

```text
ap.add_argument('--sert', action='store_true', help='uyarı varsa çıkış kodu 1')
ap.add_argument('--yardim', default=os.path.join(VERI, 'cli_help.txt'))
ap.add_argument('--cikti', default=CIKTI)
```
Rutinler: sonuclari_yukle, ornek_oku, sinif, durum_satiri, ornek_yer_tutucu, arac_yer_tutucu, cli_aciklamalari, cli_secenekleri, esdegerlik_ozeti, esdegerlik_toplami, sinirlari_oku, sorun_eslemesi_oku, sorun_durumlari_oku, sinirlar_tablosu, sinir_tutarliligi, onislemci_oku, onislemci_kaynak_listesi, onislemci_tutarliligi, onislemci_tablosu, kutuphaneler_oku, kutuphane_tara, calldll_yogun, kutuphane_oneki, kutuphane_ornekleri, kutuphane_dll_hucresi, kutuphaneler_tablosu, surum_bilgisi, kararlari_topla, kararlar_ozeti, kararlar_metni, anahtar_sozcukler_tablosu, yerlesik_islevler_tablosu, onislemci_dizini, isle, main, takip_hucresi, degistir.
Çağrı/yol başvuruları: bin\uxb_kilavuz_20261013_1704.exe, build_all.bat, ornek_dogrula.py, sorun_takibe_isle.py, tools/kitap/kilavuz_v2/yoklama/dll_sembol_denetimi.py, tools\\kitap\\arac_dogrula.py, uret.py, uxb_kilavuz_20261014_0253.exe.

### `tools/kitap/kilavuz_v2/yoklama/cli_secenek_tarama.py`

uxb komut satırı seçeneklerini TEK TEK ölçer ve özetler (Kılavuz V2, Bölüm 2.8 / Ek G'nin ölçüm kaynağı).  Neden: yardım metni ve kayıt defteri her seçeneğin ne yaptığını söyler; bu betik gerçekten ne yaptığını ölçer. Yeni bir derleyici ikilisi çıktığında aynı ölçüm tekrarlanır ve hangi G-CLI kayıtlarının kapandığı görülür.    A) Dosya çıktılı seçenekler (değer alan `…-out`): her seçenek TEK BAŞINA, her fiille (lex par ast sem hir mir run runmir x64 bld jsw jswb wat wasm),      ayrı klasörde. Ölçülen: dosya oluştu mu, boş mu, geçerli JSON mu, `schema`/`status` var mı, çıkış kodu, ilk ERROR.   B) Bayraklar (değer almayan): altı fiilde bayraksız tabana göre çıkış kodu / stdout / üretilen dosya kümesi farkı.   Ek: aynı içeriği yazan seçenek grupları (normalize edilmiş karma), yalnız sayaç/iskelet yazanlar.  Kullanım (proje kökünden):   python tools\kitap\kilavuz_v2\yoklama\cli_secenek_tarama.py --uxb bin\uxb_kilavuz_20261007.exe --cikti %TEMP%\cli_tarama   seçenekler: --mod AB (varsayılan), --is 4 (paralel işçi), --sinir N (yalnız ilk N seçenek; denemek için) Çıktı: <cikti>\cli_tarama_raporu.json ve konsola özet. Dikkat: ~1300 koşu yapar (4 işçiyle yaklaşık 4-6 dakika).

```text
ap.add_argument('--uxb', default=os.path.join(KOK, 'bin', 'uxb.exe'))
ap.add_argument('--cikti', default=os.path.join(os.environ.get('TEMP', '.'), 'cli_tarama'))
ap.add_argument('--mod', default='AB')
ap.add_argument('--is', dest='isci', type=int, default=4)
ap.add_argument('--sinir', type=int, default=0)
ap.add_argument('--sakla', action='store_true', help='koşu klasörlerini silme (varsayılan: her ölçümden sonra sil; tam saklama ≈ 1 GB tutar)')
```
Rutinler: fiiller, kayit_oku, uzanti, norm, main, __init__, bitir, cal, hazirla, incele, dosya_isi, dosya_kumesi, bayrak_isi.
Çağrı/yol başvuruları: ana.exe, bin\\uxb_kilavuz_20261007.exe, cikti/ana.exe, tools\\kitap\\kilavuz_v2\\yoklama\\cli_secenek_tarama.py, uxb.exe, wat2wasm.exe.

### `tools/kitap/kilavuz_v2/yoklama/dll_sembol_denetimi.py`

libsx sarmalayıcılarındaki CALL(DLL, "x.dll", "sembol", ...) çağrılarının, bin klasöründeki DLL'lerde gerçekten dışa aktarıldığını denetler ve sonucu veri/dll_denetim.json dosyasına yazar (kılavuz üreticisi bu dosyayı okur).  Kullanım (proje kökünden):  python tools\kitap\kilavuz_v2\yoklama\dll_sembol_denetimi.py Not: DLL'ler bu süreçte yüklenir; yüklenemeyen DLL ("yuklenemedi") ayrıca raporlanır.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\\kitap\\kilavuz_v2\\yoklama\\dll_sembol_denetimi.py.

### `tools/kitap/kilavuz_v2/yoklama/fark_sinifla.py`

İki vaka_kos görüntüsünü karşılaştırır ve değişen hücreleri sınıflar:   BOZULDU  : eski rc=0, yeni rc!=0 (çalışırken hata)   DUZELDI  : eski rc!=0, yeni rc=0   CIKTI    : ikisi de rc=0, çıktı farklı   ILETI    : ikisi de hata, ileti/kod farklı Kullanım: fark_sinifla.py eski.json yeni.json [sinif ...] [--motor AST]

```text
positional: sys.argv[sys.argv.index('--motor') + 1]
positional: sys.argv[1:]
```
Rutinler: ok, sinif.
Çağrı/yol başvuruları: fark_sinifla.py.

### `tools/kitap/kilavuz_v2/yoklama/gerileme_sondalari.py`

Kılavuz V2 sırasında bulunan kusurları (SORUN_TAKIP S-480 … S-508) küçük programlarla yoklar; yeni bir derleme için ilk bakış.  Her sonda doğru davranışı bilir; her yol (AST, MIR, MIR-x64, AST-x64, JS, WASM) için sonuç şu simgelerden biridir:   ✔  beklenen çıktıyı verdi   ◌  açıkça reddetti (çıkış kodu sıfırdan farklı ve bir ERROR satırı var) — sessiz yanlış değildir   ✖  yanlış çıktı verdi (sessiz hata) ya da iletisiz çöktü   ·  bu yol için beklenti tanımlı değil Yol başına beklenti 'ok' (tam çıktı), 'ret' (açık ret de kabul) ya da yok. Çıkış: sorun varsa 1.  Kullanım (proje kökünden):   python tools\kitap\kilavuz_v2\yoklama\gerileme_sondalari.py --uxb bin\uxb_kilavuz_20261013_2052.exe [--sadece S-504] [--is 3]

```text
ap.add_argument('--uxb', required=True)
ap.add_argument('--sadece')
ap.add_argument('--is', type=int, default=3, dest='isci')
ap.add_argument('--ayrinti', action='store_true')
```
Rutinler: sonda, sonuc_simge, calistir, tani_dosyasi_sondalari, main.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261013_2052.exe, tools\\kitap\\kilavuz_v2\\yoklama\\gerileme_sondalari.py.

### `tools/kitap/kilavuz_v2/yoklama/goster.py`

vaka_kos anlık görüntüsünü vaka başına motor sütunlarıyla özetler:  goster.py dosya.json [süz]

```text
positional: sys.argv[2]
positional: sys.argv[1]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: goster.py.

### `tools/kitap/kilavuz_v2/yoklama/iddia_beklenen.py`

vaka_kos anlık görüntüsündeki iddia vakalarını, iddia.json dosyalarındaki 'beklenen' değerlerle karşılaştırır. Kullanım: iddia_beklenen.py goruntu.json [--ayrinti]

```text
positional: sys.argv[1]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: iddia_beklenen.py.

### `tools/kitap/kilavuz_v2/yoklama/kararlilik.py`

Bir programı aynı motorda N kez koşturur ve sonuç dağılımını yazar (aralıklı takılma / yarış denetimi).  Neden: Kılavuz V2 örneklerinden `20_esz/mutex` ve `53_kv_gorev/paralel_asal_sayim` MIR yorumlayıcıda bazen doğru çıktıyı yazıp sonlanmıyor (60 sn zaman aşımı); bu tek koşuda görünmez. Bu betik sonucu `ok` (beklenen çıktı + çıkış 0), `takildi` (zaman aşımı) ve `yanlis` diye sayar.  Kullanım (proje kökünden; makine boşken):   python tools\kitap\kilavuz_v2\yoklama\kararlilik.py --uxb bin\uxb_kilavuz_20261007.exe --dosya docs\kitaplar\_ortak\ornekler\20_esz\mutex.uxb --motor MIR --kez 10 [--sure 90]

```text
ap.add_argument('--uxb', required=True)
ap.add_argument('--dosya', required=True)
ap.add_argument('--motor', default='MIR', choices=['AST', 'MIR'])
ap.add_argument('--kez', type=int, default=10)
ap.add_argument('--sure', type=int, default=90)
```
Rutinler: beklenen, main.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261007.exe, tools\\kitap\\kilavuz_v2\\yoklama\\kararlilik.py.

### `tools/kitap/kilavuz_v2/yoklama/memref_dolu_yoklama.py`

K-06 / S-582 yoklaması: MemoryRef tablosu (4096 yuva) dolunca bayat-işaretçi koruması sessizce kapanıyor mu?  N ayrı dizi (DIM a0(3) AS I32 ... a{N-1}) tanımlar, sonuncunun adresini alır, dizi REDIM edilir ve eski işaretçiyle PEEKD okunur. Beklenen: «MemoryRef: stale pointer» hatası. N > 4096'da MIR hatasız `11` yazar (koruma kapalı). Kullanım (depo kökünden):   python tools/kitap/kilavuz_v2/yoklama/memref_dolu_yoklama.py [ikili] [N ...] Varsayılan ikili bin/uxb_kilavuz_20261014_0253.exe, varsayılan N: 10 4000 4200 5000 (AST ve MIR; 4000+ dizi için birkaç dakika sürer). Geçici dosyalar sistem geçici klasörüne yazılır.

```text
positional: sys.argv[1]
positional: sys.argv[1:]
positional: sys.argv[1]
```
Rutinler: kur.
Çağrı/yol başvuruları: bin/uxb_kilavuz_20261014_0253.exe, tools/kitap/kilavuz_v2/yoklama/memref_dolu_yoklama.py, uxb_kilavuz_20261014_0253.exe.

### `tools/kitap/kilavuz_v2/yoklama/ornek_astx64.py`

Kılavuz örneklerini ESKİ AST-x64 yoluyla (`uxb bld --build-x64 --x64-mode AST`) derleyip çalıştırır ve sonucu `ornek_dogrula.py`'nin kullandığı sınıflarla (GECTI / ACIK_RET / FARKLI / HATA / BEKLENTI_YOK) yazar.  Neden: 2026-10-11 kararıyla altı yol (AST, MIR, MIR-x64, AST-x64, JS, WAT/WASM) aynı dil davranışını vermelidir; ama ornek_dogrula.py'nin "x64" sütunu yalnız MIR-x64'tür. Bu betik AST-x64 sütununu ayrıca ölçer; böylece sessiz yanlış sonuç (G-KTIP-7, G-TIP-16) gibi yola özgü kusurlar kitapta gizli kalmaz.  Kullanım (proje kökünden):   python tools\kitap\kilavuz_v2\yoklama\ornek_astx64.py --uxb bin\uxb_kilavuz_20261013_1704.exe --sonuc astx64.json [--is 4] [--desen _kv_] Çıktı: sonuç JSON'u (örnek başına durum/çıktı/rc) ve konsola durum sayıları.

```text
ap.add_argument('--uxb', required=True)
ap.add_argument('--sonuc', required=True)
ap.add_argument('--is', type=int, default=4, dest='isci')
ap.add_argument('--desen', help='grup adı bu düzenli ifadeyle eşleşen klasörler (örn. _kv_)')
ap.add_argument('--kok', default=od.ORNEK)
```
Rutinler: astx64, main.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261013_1704.exe, ornek_dogrula.py, program.exe, tools\\kitap\\kilavuz_v2\\yoklama\\ornek_astx64.py.

### `tools/kitap/kilavuz_v2/yoklama/ornek_fark.py`

Kılavuz örneklerinin iki derleyici sürümündeki sonucunu karşılaştırır.    eski: ornek_sonuclari_web_20261007.json + ornek_sonuclari_kv.json (uret.py'nin kullandığı birleşim; sonrakiler öncekini ezer)   yeni: ornek_dogrula.py --web --sonuc <json> ile yeni ikiliyle alınmış tam sonuç dosyası  Kullanım: python tools/kitap/kilavuz_v2/yoklama/ornek_fark.py <yeni.json> [--sadece-kitap] [--ayrinti]   --sadece-kitap : yalnız şablonlarda {{ORNEK:...}} ile anılan örnekler Çıktı: motor ve durum başına değişim sayısı, ardından değişen örnekler (örnek, motor, eski durum -> yeni durum, yeni çıktı).

```text
positional: sys.argv[1:]
```
Rutinler: yukle, birlestir, kitaptaki_ornekler, main.
Çağrı/yol başvuruları: ornek_dogrula.py, tools/kitap/kilavuz_v2/yoklama/ornek_fark.py, uret.py.

### `tools/kitap/kilavuz_v2/yoklama/tarif_dene.ps1`

Kılavuz V2, Bölüm 2.7.2 "Sık kullanılan tarifler" tablosundaki her komutu verilen derleyiciyle çalıştırır ve [ad] kod=<çıkış> <süre> <üretilen dosya boyutları> | <ilk üç çıktı satırı> biçiminde özetler. İki derleme karşılaştırılırken süre alanı yok sayılmalıdır. Kullanım (proje kökünden): pwsh -File tools\kitap\kilavuz_v2\yoklama\tarif_dene.ps1 -Uxb bin\uxb_kilavuz_20261013_2224.exe

```text
[string]$Uxb = 'bin\uxb.exe'
[string]$Cikti = (Join-Path $env:TEMP 'uxb_tarif_dene')
```
Rutinler: T.
Çağrı/yol başvuruları: bin\uxb.exe, bin\uxb_kilavuz_20261013_2224.exe, k.exe, k_ast.exe, k_w4.exe, tools\kitap\kilavuz_v2\yoklama\tarif_dene.ps1, tools\wabt\bin\wat2wasm.exe.

### `tools/kitap/kilavuz_v2/yoklama/vaka_kos.py`

Kılavuz V2 vaka külliyatını bir uxb ikilisiyle dört motorda (AST, MIR, x64, JS) koşturur ve anlık görüntü (JSON) yazar; iki anlık görüntüyü karşılaştırarak bir derleyici sürümünden ötekine neyin değiştiğini gösterir.  Külliyat: tools/kitap/kilavuz_v2/yoklama/vaka/  (kılavuzdaki her anlatım iddiasının ve sınır kaydının küçük programları)   *.coklu.txt   '=====' ile ayrılmış programlar; her parçanın ilk satırı başlıktır   *.satir.txt   satır başına bir vaka:  ad | kurulum (\n ile) | PRINT edilecek ifade(ler)   *.pp.txt      önişlemci vakaları:  '=== ad' başlığı + kaynak satırları (ayrıca genişletilmiş kaynak da kaydedilir)   *.iddia.json  iddia listesi: {ad, once, ifade | kod, beklenen, yoksay}  (beklenen burada yalnız bilgi; karşılaştırma görüntüler arasındadır)  Kullanım (proje kökünden):   python tools\kitap\kilavuz_v2\yoklama\vaka_kos.py kos  --uxb bin\uxb_kilavuz_20261013.exe --cikti %TEMP%\vaka_yeni.json [--is 6] [--sadece desen]   python tools\kitap\kilavuz_v2\yoklama\vaka_kos.py fark eski.json yeni.json [--tam] Not: 1837 vaka (2026-10-13) x 4 motor; 6 işçiyle ve makine boşken ikili başına yaklaşık 100 dakika sürer (başka iş çalışırken daha uzun); alt küme için --sadece desen (anahtar 'dosya::ad' içinde geçen metin) kullanın. Eski AST-x64 yolu (`bld --build-x64 --x64-mode AST`) varsayılan motor listesinde yoktur; `--motor x64a` ile yalnız onu koşturabilirsiniz (örn. iddia vakaları için: --motor x64a --sadece .iddia.json). Rakam, adres ve geçici dosya yarışı gürültüsü vardır (x64'te çöp değer yazdıran vakalar, ZAMAN_ASIMI): fark çıktısında tek başına şaşırtıcı hücreyi yeniden koşturup doğrulayın.

```text
k.add_argument('--uxb', required=True)
k.add_argument('--cikti', required=True)
k.add_argument('--is', dest='isci', type=int, default=6)
k.add_argument('--sadece', default=None)
k.add_argument('--klasor', default=None, help='vaka klasörü (varsayılan: bu betiğin yanındaki vaka/)')
k.add_argument('--motor', default=','.join(MOTORLAR))
f.add_argument('eski')
f.add_argument('yeni')
f.add_argument('--tam', action='store_true')
```
Rutinler: kodlari_oku, norm, calis, motor_kos, vaka_kos, kos, fark, main, ekle.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261013.exe, p.exe, pa.exe, tools\\kitap\\kilavuz_v2\\yoklama\\vaka_kos.py, wat2wasm.exe.

### `tools/kitap/kilavuz_v2/yoklama/yol_matrisi.py`

Küçük programları ALTI yolda (AST, MIR, MIR-x64, AST-x64, JS, WASM) koşturur ve yan yana yazar.  Neden: 2026-10-11 kararıyla altı yol aynı dil davranışını vermelidir; ornek_dogrula.py ve vaka_kos.py varsayılan olarak AST-x64'ü ve WASM'ı vaka düzeyinde ölçmez. Bu betik bir vaka dosyasındaki (.coklu.txt biçimi: ilk satır ad, sonra kod, `=====` ayırıcı) ya da tek bir .uxb dosyasındaki programlar için altı yolun çıktısını tek tabloda verir; WASM yolu yalnız tamsayı yazdıran programlarda anlamlıdır (G-WASM-7, G-WASM-8).  Kullanım (proje kökünden):   python tools\kitap\kilavuz_v2\yoklama\yol_matrisi.py --uxb bin\uxb_kilavuz_20261013_1704.exe --vaka tools\kitap\kilavuz_v2\yoklama\vaka\ktip_dene2.coklu.txt [--is 3] [--json cikti.json]   python tools\kitap\kilavuz_v2\yoklama\yol_matrisi.py --uxb bin\<x>.exe --dosya program.uxb Tabloda her yol icin ilk 3 cikti satiri gorunur; daha uzun ciktilar icin `--satir 12 --genislik 300`.

```text
ap.add_argument('--uxb', required=True)
ap.add_argument('--vaka')
ap.add_argument('--dosya')
ap.add_argument('--is', type=int, default=3, dest='isci')
ap.add_argument('--json')
ap.add_argument('--satir', type=int, default=3, help='her yol icin tabloda gosterilecek cikti satiri (varsayilan 3; JSON en az 6 tutar)')
ap.add_argument('--genislik', type=int, default=150, help='tablodaki ozet satirinin en fazla karakteri')
```
Rutinler: calis, exe_calistir, kos, vakalari_oku, main.
Çağrı/yol başvuruları: bin\\uxb_kilavuz_20261013_1704.exe, ornek_dogrula.py, p.exe, tools\\kitap\\kilavuz_v2\\yoklama\\yol_matrisi.py, vaka_kos.py, wat2wasm.exe.

### `tools/kitap/kural_belgesi_uret.py`

uXBasic programlama kuralları belgesini üretir: docs/kitaplar/UXBASIC_PROGRAMLAMA_KURALLARI.md  Amaç: yerel kodlayıcı model (uxcoder / qwen2.5-coder) ve insanlar için, dilin KURALLARINI ve her yapının çalışan yazımını tek yerde vermek. Belge uydurma içermez: her {{ORNEK:grup/ad}} yer tutucusu, örneğin AST, MIR ve native x64'te GEÇTİĞİ kayıtlı sonuçlardan (ornek_sonuclari*.json) doğrulanmışsa kod + çıktı ile, doğrulanmamışsa "DOĞRULANMADI + motor durumları" ile doldurulur.  Kullanım: python tools/kitap/kural_belgesi_uret.py            (önce ornek_dogrula.py ile sonuçlar güncel olmalı) Girdi:  docs/kitaplar/_ortak/ornekler/**.uxb ve ornek_sonuclari_20261007.json + ornek_sonuclari_22.json (son çalıştırmalar) Çıktı:  docs/kitaplar/UXBASIC_PROGRAMLAMA_KURALLARI.md  +  docs/kitaplar/_ortak/kural_dogrulama_ozeti.json

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: sonuclari_oku, ornek, sinirlar, main.
Çağrı/yol başvuruları: ornek_dogrula.py, tools/kitap/kural_belgesi_uret.py.

### `tools/kitap/ornek_dogrula.py`

Kitap örneklerini AST, MIR ve native x64 motorlarında çalıştırıp beklenen çıktıyla karşılaştırır.  Örnek dosya biçimi (docs/kitaplar/_ortak/ornekler/<grup>/<ad>.uxb):     ' KONU: IF / ELSEIF / ELSE     ' KOMUTLAR: IF THEN ELSEIF ELSE END     ' ACIKLAMA: tek satırlık açıklama (isteğe bağlı)     '= beklenen çıktının 1. satırı     '= beklenen çıktının 2. satırı     ...program... Beklenen satırlar birebir karşılaştırılır (sağdaki boşluklar ve INFO/WARN satırları yok sayılır).  Sonuç: docs/kitaplar/_ortak/ornek_sonuclari.json  (her örnek için motor -> GECTI/FARKLI/HATA + çıktı) Kullanım: python tools/kitap/ornek_dogrula.py [--uxb bin\uxb_openclaw_S087.exe] [--grup akis] [--ad if_elseif] [--is 3]           [--kok <örnek klasörü>] [--sonuc <sonuç.json>]   (paralel işlerde her iş kendi --kok/--sonuc'unu verir) Yorumlayıcılar ve native derleme geçici bir klasörde çalışır; proje köküne build\<tarih> klasörü açılmaz.

```text
ap.add_argument('--uxb', default=os.path.join(KOK, 'bin', 'uxb_openclaw_S087.exe'))
ap.add_argument('--grup')
ap.add_argument('--ad')
ap.add_argument('--is', type=int, default=3, dest='isci')
ap.add_argument('--web', action='store_true', help='JS (jsw+node) ve WASM (wat+wat2wasm+node) hedeflerini de çalıştır')
ap.add_argument('--desen', help='grup adı bu düzenli ifadeyle eşleşen klasörleri çalıştır (örn. _kv_)')
ap.add_argument('--kok', default=ORNEK, help='örneklerin aranacağı klasör (alt klasörler dahil)')
ap.add_argument('--sonuc', default=SONUC, help='sonuç JSON dosyası (paralel çalışan her iş kendi dosyasını kullanmalı)')
```
Rutinler: oku, temizle, calistir, kisalt, karar, web_dogrula, dogrula, main, oku.
Çağrı/yol başvuruları: bin\\uxb_openclaw_S087.exe, build_all.bat, program.exe, tools/kitap/ornek_dogrula.py, uxb_openclaw_S087.exe, wat2wasm.exe.

### `tools/kitap/yuzey_tara.py`

uXBasic dil yüzeyi tarayıcısı (kitaplar için ortak "gerçek kaynak").  `uxb mtx` matrisleri eksik/tek dosya ürettiği için yüzey DOĞRUDAN kaynaktan çıkarılır: her katmandaki `Case "AD", ...` satırları ve `x = "AD"` karşılaştırmaları toplanır; bir adın hangi katmanda (lexer, parser, AST yorumlayıcı, MIR yorumlayıcı, native x64, legacy x64, JS, WASM) geçtiği tabloya dökülür. "Geçiyor" = o katmanın kaynağında adla eşleşen bir dal var (davranışın doğru olduğu ayrıca testle doğrulanır).  Çıktı: docs/kitaplar/_ortak/dil_yuzeyi.json, dil_yuzeyi.md, dil_yuzeyi.tsv Kullanım: python tools/kitap/yuzey_tara.py

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: katman_bul, dosyalar, satir_adlari, lexer_anahtar, uxb_kullanim, main, kutuphaneler, kutuphane_raporu, tablo.
Çağrı/yol başvuruları: tools/kitap/yuzey_tara.py, uxb_run3.ps1.

### `tools/library_codegen/inventory_dll_and_wrappers.py`

Inventory shipped DLLs and uXBasic wrapper signatures.

```text
parser.add_argument('--root', default='.')
parser.add_argument('--objdump', default='C:\\msys64\\ucrt64\\bin\\objdump.exe')
```
Rutinler: purpose, sha256, exports, wrapper_api, main.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\objdump.exe.

### `tools/library_codegen/mir_record_binding_generator.py`

Generate uXBasic uxcapi aggregate descriptor builders from MIR Full JSON v2.

```text
parser.add_argument('mir_json', type=Path)
parser.add_argument('output', type=Path)
parser.add_argument('--namespace', default='uxcabi_records')
```
Rutinler: ident, extent_product, render, main.
Çağrı/yol başvuruları: yok.

### `tools/library_tools/gen_uxraylib_3d_cpu_test.py`

uxraylib pencere gerektirmeyen 3B geometri duman testi uretici (S-052, raylib Models/3D dilimi 2).  Beklenen degerler, raylib'in KENDI islevlerini (libraylib) DOGRUDAN cagiran bir C referans programindan gelir; test sarmalayicinin yuva/tutamac/kayit mekanigini sinar. Cikti: tests/libraries/uxraylib/uxraylib_3d_cpu_smoke.uxb (dort motorda ayni sonucu vermek zorundadir). Kullanim: python tools/library_tools/gen_uxraylib_3d_cpu_test.py --root .

```text
ap.add_argument('--root', default='.')
```
Rutinler: main.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, ref.exe, tools/library_tools/gen_uxraylib_3d_cpu_test.py.

### `tools/library_tools/gen_uxraylib_math.py`

uxraylib raymath sarmalayici uretici (S-052, raylib Models/3D dilimi 1: CPU-tarafi matematik).  raymath.h'nin `RMAPI` islevlerini okur ve iki dosya uretir:   runtime_ext/uxraylib/uxraylib_math.inc      C (uxraylib_adapter.c icinden #include edilir)   libsx/uxraylib/uxraylib_math.bas            uXBasic `NAMESPACE uxraylib` sarmalayicilari  Sozlesme (uXBasic CALL(DLL) yalniz sayi/isaretci tasir, yapi degil):   * float/double        -> F64 (C tarafinda float'a daralir; raylib float kullanir)   * int                 -> I32   * Vector2/3/4, Quaternion -> bilesenlere acilir: v1x, v1y[, v1z[, v1w]] (F64)   * Matrix              -> I32 MATRIS TUTAMACI (0 = gecersiz). Matris ureten her islev YENI bir tutamac doner;                            isi biten tutamac MatrixRelease ile birakilir.   * Vector/Quaternion sonucu -> islev bir SUB'dur; sonuc "kayit"ta (register 0) durur: ResX/ResY/ResZ/ResW.     Birden cok sonuc ureten islevler kayit 1 ve 2'yi de doldurur (ResGet(kayit, bilesen)).   * 10 argumani asan islevler (Vector3CubicHermite/Barycenter, QuaternionCubicHermiteSpline) "yuva" varyanti ile     sunulur: VectorSlotSet(yuva, x, y, z, w) ile girdiler yuvalara yazilir, islev yuva numaralariyla cagrilir.  Kullanim: python tools/library_tools/gen_uxraylib_math.py --root . [--raymath C:\msys64\ucrt64\include\raymath.h]

```text
ap.add_argument('--root', default='.')
ap.add_argument('--raymath', default=HEADER_DEFAULT)
```
Rutinler: snake, parse_params, flatten, main.
Çağrı/yol başvuruları: tools/library_tools/gen_uxraylib_math.py.

### `tools/library_tools/gen_uxraylib_math_test.py`

uxraylib raymath duman testi uretici (S-052).  Beklenen degerler UXBASIC/ADAPTER kullanmadan, raymath.h'yi DOGRUDAN cagiran kucuk bir C programindan gelir (gcc ile derlenip calistirilir): boylece test, sarmalayicinin argüman siralamasi / bilesen eslemesi / kayit-tutamac mekanigini sinar, matematigin kendisini degil. Uretilen dosya tests/libraries/uxraylib/uxraylib_math_smoke.uxb'dir ve dort motorda (AST, canonical-MIR, native x64, legacy AST-x64) ayni sonucu vermek zorundadir.  Kullanim: python tools/library_tools/gen_uxraylib_math_test.py --root .

```text
ap.add_argument('--root', default='.')
```
Rutinler: cfloat, main, vec_asserts.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, ref.exe, tools/library_tools/gen_uxraylib_math_test.py.

### `tools/library_tools/gen_uxraylib_wrappers.ps1`

uxraylib sarmalayici uretici (S-052): el ile yazilmis `.inc` C dosyalarindaki `UX_EXPORT` islevlerinden, henuz sarmalanmamis olanlar icin `CALL(DLL, ...)` sarmalayicilari uretir (uxsdl3 ureticisinin uxraylib uyarlamasi). raymath sarmalayicilari ayri uretilir (gen_uxraylib_math.py). Kullanim: pwsh tools\library_tools\gen_uxraylib_wrappers.ps1 -CFile runtime_ext\uxraylib\uxraylib_3d_cpu.inc -BasFiles libsx\uxraylib\uxraylib.bas,libsx\uxraylib\uxraylib_math.bas -OutFile <yeni.bas> Adlandirma: uxraylib_check_collision_spheres -> CheckCollisionSpheres. DIKKAT: ToUpperInvariant (tr-TR ToUpper i -> İ yapar). Parametre adlari uXBasic anahtar sozcuklerine (S-128) carpiyorsa paramRename ile degistiril

```text
[string]$CFile
[string[]]$BasFiles
[string]$OutFile
```
Rutinler: PascalName, MapType.
Çağrı/yol başvuruları: gen_uxraylib_math.py, tools\library_tools\gen_uxraylib_wrappers.ps1.

### `tools/library_tools/gen_uxsdl3_wrappers.ps1`

uxsdl3 sarmalayici uretici (S-052): runtime_ext\uxraylib\uxsdl3_adapter.c icindeki `UX_EXPORT` islevlerinden, libsx\uxsdl3\uxsdl3.bas dosyasinda HENUZ SARILMAMIS olanlar icin `CALL(DLL, ...)` sarmalayicilari uretir (yeni islev eklenince: uret, cikti dosyasini uxsdl3.bas'a ekle, sonra `python tools\library_tools\uxb_library_abi.py --root .` ile imzalari C ile karsilastir). Kullanim: pwsh tools\library_tools\gen_uxsdl3_wrappers.ps1 -CFile <adapter.c> -BasFile <uxsdl3.bas> -OutFile <yeni_sarmalayicilar.bas> Adlandirma: uxsdl3_get_window_title -> GetWindowTitle (ns/ms/id/bmp... buyuk harfli); paramRename/overrides tablolari sabit adlari yonetir. DIKKAT: buyuk harfe cevirmede ToUpperInvariant() k

```text
[string]$CFile
[string]$BasFile
[string]$OutFile
```
Rutinler: PascalName, MapType.
Çağrı/yol başvuruları: tools\library_tools\gen_uxsdl3_wrappers.ps1, tools\library_tools\uxb_library_abi.py.

### `tools/library_tools/uxb_c_full_bindgen.py`

Generate complete raw uXBasic bindings from a public C header surface.  The generator does not hand-pick convenience methods.  It scans every public FunctionDecl matching the library manifest, verifies the actual PE DLL export table, emits one uXBasic routine per C function, and emits C shims for public static-inline functions.  Private symbols and function-like preprocessor macros are outside the DLL function surface.  Variadic functions are represented by their original name plus a final uxcapi Args handle.

```text
parser.add_argument('--root', required=True)
parser.add_argument('--manifest', required=True)
parser.add_argument('--clang', required=True)
parser.add_argument('--objdump', required=True)
parser.add_argument('--include-root', required=True)
parser.add_argument('--dll', required=True)
parser.add_argument('--profile', choices=['stable', 'experimental'], default='stable')
parser.add_argument('--target', default='x86_64-w64-windows-gnu')
parser.add_argument('--report-dir', required=True)
parser.add_argument('--allow-no-exports', action='store_true')
```
Rutinler: run, walk, matches_any, sanitize_identifier, clean_type, format_define, is_const_char_pointer, is_wchar_pointer, map_c_type, extract_return_type, parse_exports, enum_value, parse_simple_macros, clang_ast, build_typedef_map, resolve_typedef, safe_type_name, find_owned_record_id, build_record_map, lookup_record, function_from_node, default_value, emit_failure, emit_indirect_return_function, emit_function, c_parameter_declaration, c_shim_parameter, indirect_types, emit_inline_shim, emit_u64_zero_arg_call, field_memory_methods, emit_type_helpers, emit_module, main, make_info.
Çağrı/yol başvuruları: yok.

### `tools/library_tools/uxb_ecosystem_doctor.py`

Cross-check the canonical uXBasic compiler/library ecosystem.  The doctor is intentionally cross-platform. It verifies metadata, wrappers, source layout and tool contracts without pretending to replace Windows builds.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--strict-source', action='store_true')
ap.add_argument('--report-dir', default='reports/libraries/ecosystem_doctor')
```
Rutinler: resolve_root, load_build_tool, main, add.
Çağrı/yol başvuruları: BUILD_UXB_LIBRARY_SYSTEM.bat, BUILD_UXB_LIBRARY_SYSTEM.ps1, RUN_UXB_ECOSYSTEM_DOCTOR.bat, build_64.bat, build_64.ps1, build_libraries.bat, build_libraries.ps1, spec.loader.exe, sys.exe, tools/library_tools/uxb_library_abi.py, tools/library_tools/uxb_library_build.py, tools/maintenance/archive_freebasic_c_output.py.

### `tools/library_tools/uxb_library_abi.py`

uXBasic native library ABI auditor and wrapper normalizer.  The tool is intentionally dependency-free. It treats runtime_ext C headers/sources as the ABI source of truth and validates every CALL(DLL) in libsx wrappers.

```text
parser.add_argument('--root', default='.', help='uxb directory or its parent')
parser.add_argument('--fix', action='store_true', help='rewrite wrappers to canonical ABI syntax')
parser.add_argument('--report-dir', default='reports/libraries/abi')
parser.add_argument('--allowlist', default='build/manual/config/ffi_allowlist.txt', help='write the runtime FFI allowlist after a clean ABI audit')
```
Rutinler: strip_c_comments, strip_c_abi_macros, split_top_level, normalize_c_decl, collect_c_prototypes, fb_type_to_c, collect_freebasic_prototypes, c_type_to_uxb, parse_wrapper_constants, parse_declared_types, find_call_span, parse_existing_call, infer_runtime_args, canonical_call, normalize_wrappers, resolve_root, write_ffi_allowlist, main.
Çağrı/yol başvuruları: yok.

### `tools/library_tools/uxb_library_build.py`

Build, verify, stage and deploy the canonical uXBasic Windows x64 DLL set.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--set', choices=['minimal', 'core', 'all'], default='core')
ap.add_argument('--library', action='append', default=[], help='build only named library; repeatable')
ap.add_argument('--audit-only', action='store_true')
ap.add_argument('--deploy-only', action='store_true')
ap.add_argument('--fetch-deps', action='store_true')
ap.add_argument('--clean', action='store_true')
ap.add_argument('--strict-all', action='store_true')
ap.add_argument('--strict-runtime', action='store_true', help='require x64 bin/uxb.exe and x64 DLLs')
ap.add_argument('--build-compiler', action='store_true')
```
Rutinler: resolve_root, sha256, pe_machine, run_logged, run_bat, run_script, build_compiler_x64, copy_if_different, build_output_candidates, find_expected_dll, remove_stale_build_outputs, select_libraries, stage_all, write_runtime_manifest, main.
Çağrı/yol başvuruları: bin/uxb.exe, cmd.exe, compiler/scripts/build_uxb_main_64.ps1, powershell.exe, powershell.exe/pwsh.exe, pwsh.exe, pwsh.exe/powershell.exe, sys.exe, tools/library_tools/uxb_library_abi.py, tools/library_tools/uxb_library_export_audit.py, tools/library_tools/uxb_library_source_gate.py.

### `tools/library_tools/uxb_library_export_audit.py`

Audit built uXBasic DLL architecture and exports without third-party Python packages.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--report-dir', default='reports/libraries/exports')
ap.add_argument('--require-all', action='store_true')
ap.add_argument('--require-x64', action='store_true')
ap.add_argument('--require-required', action='store_true', help='require manifest libraries marked required')
ap.add_argument('--only-dll', action='append', default=[], help='audit only this DLL name; repeatable')
```
Rutinler: u16, u32, rva_to_offset, parse_pe, resolve_root, wrapper_exports, find_dll, main.
Çağrı/yol başvuruları: yok.

### `tools/library_tools/uxb_library_layout_doctor.py`

!/usr/bin/env python3

```text
ap.add_argument('--root', default='.')
ap.add_argument('--strict', action='store_true')
```
Rutinler: resolve_root, main, add.
Çağrı/yol başvuruları: bin/uxb.exe.

### `tools/library_tools/uxb_library_source_gate.py`

Static integrity gate for the uXBasic canonical library/ABI10 patch.  This gate is intentionally dependency-free. It does not replace a FreeBASIC or Windows runtime build; it catches missing files, stale patch anchors, malformed JSON, broken include forwarders and common source-regression errors before the Windows build is attempted.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--report-dir', default='reports/libraries/source_gate')
```
Rutinler: resolve_root, sha256, main, add.
Çağrı/yol başvuruları: BUILD_UXB_LIBRARY_SYSTEM.bat, BUILD_UXB_LIBRARY_SYSTEM.ps1, RUN_UXB_ECOSYSTEM_DOCTOR.bat, \\msys64\\ucrt64\\bin\\gcc.exe, bin\\uxb.exe, build_64.bat, build_64.ps1, compiler/scripts/build_libraries.ps1, compiler/scripts/build_uxb_library_system.ps1, compiler/scripts/build_uxb_main_64.bat, compiler/scripts/build_uxb_main_64.ps1, compiler/scripts/resolve_uxb_toolchain.ps1, compiler/scripts/run_library_abi10_smoke.ps1, fbc64.exe, native/uxb_runtime/build_runtime_dll.bat, native/uxb_runtime/build_runtime_dll.ps1, runtime_ext/uxffi/build_uxffi_dll.bat, runtime_ext/uxffi/fetch_uxffi_deps_msys2.bat, tests/ecosystem/run_ecosystem_hardening.ps1, tests/ecosystem/test_ecosystem_hardening.py, tools/library_tools/uxb_ecosystem_doctor.py, tools/library_tools/uxb_library_abi.py, tools/library_tools/uxb_library_build.py, tools/library_tools/uxb_library_export_audit.py, tools/library_tools/uxb_library_layout_doctor.py, tools/tests/check_yama6_runtime_dll.py, tools/tests/run_yama6_interpreter_tests.py, tools\\wabt\\bin\\wat2wasm.exe.

### `tools/maintenance/Apply-CodexCompositePatch.ps1`

The v131 finalization package owns the overlapping executor/MIR/uxffi files. Take only the newer source-front-end and x64 contract work from the 28.07

```text
[Parameter(Mandatory = $true)]
    [string]$StageRoot
[string]$TargetRoot = (Get-Location).Path
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: runtime_ext\uxffi\fetch_uxffi_deps_msys2.bat, runtime_ext\uxjsruntime\build_uxjsrt.bat, runtime_ext\uxjsruntime\build_uxjsrt.ps1, runtime_ext\uxjsruntime\fetch_quickjs.ps1, tests\native\ffi_contract\test_uxffi_contract.py, tools\js_runtime\generate_js_runtime_fbs.py, tools\tests\run_ffi_contract_fix.ps1, tools\tests\verify_deep_fix_patch.py, tools\tests\verify_ffi_contract_patch.py.

### `tools/maintenance/Apply-FinalReleaseSelective.ps1`

Only missing release infrastructure and stale v120 test tools are selected. Working FFI sources are intentionally not overwritten.

```text
[Parameter(Mandatory = $true)]
    [string]$PackageRoot
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: compiler\scripts\run_final_ffi_quickjs_release_gate.ps1, run_final_ffi_quickjs_release.cmd, run_final_ffi_quickjs_release_no_package.cmd, tools\diagnostics\verify_final_ffi_quickjs_release.py, tools\release\package_uxbasic_distribution_final.ps1, tools\tests\run_ffi_contract_fix.ps1, tools\tests\verify_ffi_contract_patch.py.

### `tools/maintenance/archive_freebasic_c_output.py`

Move generated FreeBASIC C outputs out of canonical source directories.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--apply', action='store_true')
```
Rutinler: main.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/capture_uxb_fault.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Executable = ''
[string[]]$Arguments = @()
[string]$WorkingDirectory = ''
[string]$OutputDirectory = ''
[ValidateRange(1,7200)][int]$TimeoutSeconds = 120
```
Rutinler: Read-MemorySnapshot.
Çağrı/yol başvuruları: bin/uxb.exe, cc1.exe, fbc64.exe, nasm.exe, program.exe.

### `tools/maintenance/generate_diagnostic_schema.py`

Embed the checked-in diagnostic JSON Schema for standalone compiler builds.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: main.
Çağrı/yol başvuruları: tools/maintenance/generate_diagnostic_schema.py.

### `tools/maintenance/Move-StaleNestedTrees.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root=(Resolve-Path (Join-Path $PSScriptRoot "..\.."))
[switch]$Apply
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/Recover-MissingAuditTools.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
[string]$RagRoot = ''
[string]$X86Source = ''
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\audit\uxb_ast_contract_audit.py, tools\audit\uxb_ast_contract_build_matrix.py, tools\audit\uxb_ast_contract_collect_contract_nodes.py, tools\audit\uxb_ast_contract_collect_handlers.py, tools\audit\uxb_ast_contract_collect_parser_nodes.py, tools\audit\uxb_ast_contract_fake_status_scan.py, tools\audit\uxb_ast_contract_gate.py, tools\audit\uxb_step1_surface_core.py, tools\control\uxb_surface_lifecycle_matrix.py, tools\release\uxb_release_gate.py, tools\tests\uxb_all_yama_tests.py, tools\tests\uxb_discover_and_run_all_sources.py.

### `tools/maintenance/Restore-CodexCompositePatch.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory = $true)]
    [string]$BackupRoot
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/Restore-CodexPatchSet.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$CompositeBackup = 'build\patch_backup_composite_20260726_222346'
[string]$PostQuickJsBackup = 'build\patch_backup_post_quickjs_ffi_20260726_222222'
[string]$NestedTreeQuarantine = 'build\quarantine_nested_20260726_222416'
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
```
Rutinler: Resolve-UnderRoot.
Çağrı/yol başvuruları: Restore-CodexCompositePatch.ps1.

### `tools/maintenance/uxb_acceptance_inventory.py`

Source-derived registration inventory. Registration never implies acceptance.

```text
parser.add_argument('--output', default='reports/acceptance_inventory')
parser.add_argument('--tools', action='store_true', help='Inventory script sources and update the existing tool guide; do not execute tools.')
parser.add_argument('--rag-tools', action='store_true', help='With --tools, include active V4 tools/scripts, excluding archived versions and source copies.')
parser.add_argument('--guide', default='docs/SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md')
parser.add_argument('--design-root', type=Path, help='R2 design directory; extract normative IDs as UNMEASURED requirements, never infer implementation')
```
Rutinler: tool_catalog, read, add, case_function.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/uxb_cloud_notebook.py`

Produce the portable Colab/Kaggle QLoRA notebook; no local GPU fiction.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: md, code.
Çağrı/yol başvuruları: sys.exe.

### `tools/maintenance/uxb_cloud_training.py`

Build a traceable cloud training package from current, grouped source data.

```text
p.add_argument('--compiler', type=Path)
p.add_argument('--reference-only', action='store_true', help='Export source-traced education references; preserve existing SFT/model artifacts; no compiler/model execution')
p.add_argument('--reference-output', type=Path, default=DATA / 'basvuru', help='Reference artifact directory, under tekdosyaklsoru/egitim')
p.add_argument('--inventory-dir', type=Path, default=ROOT / 'reports/egitim_20261206', help='Current acceptance/tool inventory directory')
p.add_argument('--report-dir', type=Path)
p.add_argument('--semantic-workers', type=int, choices=range(1, 5), default=1, help='Concurrent semantic checks (default: 1 for background use).')
```
Rutinler: sha, dump, current_reference_records, export_reference_package, build, load, admit, admit, precheck, find, union.
Çağrı/yol başvuruları: db.exe.

### `tools/maintenance/uxb_collect_history_evidence.py`

Read local project conversation logs for a dated synthesis; never executes them.

```text
parser.add_argument('--output', type=Path, required=True)
```
Rutinler: evidence_kind, lines, message_text, main.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/uxb_context_index.py`

Offline, hash-deduplicated document search; uses only Python's standard library.

```text
find.add_argument('query')
find.add_argument('--limit', type=int, default=6)
find.add_argument('--chars', type=int, default=6000)
```
Rutinler: connect, paths, build, search, flush.
Çağrı/yol başvuruları: db.exe.

### `tools/maintenance/uxb_coordination_inventory.py`

Mechanical coordination inventory; recorded status is not semantic acceptance.

```text
p.add_argument('--output', default=str(ROOT / 'reports/coordination_status'))
```
Rutinler: sid, main.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/uxb_dead_code_scan.py`

uxb_dead_code_scan.py -- FreeBASIC kaynak agacinda "tohum" dosyadan baslayarak yalniz olu koda bagli dosyalari bulur.  Amac : Bir dosya cagrilmiyorsa (tohum), ona bagli olup BASKA HICBIR canli kod tarafindan kullanilmayan dosyalari kanitla        (sembol duzeyinde cagri grafi, sabit noktaya kadar). Tasima/silme karari icin DOGRULAMA aracidir; dosyaya yazmaz. Girdi: --seed src/backend/backend_pipeline.fbs  (birden fazla verilebilir)   --root <depo koku, varsayilan cwd> Cikti: stdout raporu (olu dosya kumesi, her dosya icin kanit, canli kalanlar ve nedenleri, include eden dosyalar,        betik/belge adlari). --json yol verilirse ayni bilgi JSON. Yontem: FreeBASIC buyuk/kucuk harf duyarsiz. Yorum ve metin sabitleri atilir. Ad -> tanimlayan dosya ve her ad icin        kullanan dosyalar cikarilir. Bir dosya, tanimladigi HER adin kullanicilari (Declare satirlari haric) olu kume ya da        kendisi icindeyse olu sayilir. Yalniz tohumun bagimliliklari (include ettigi ya da adini kullandigi dosyalar)        aday olur; boylece ilgisiz yetim dosyalar karismaz. Sinir : Ad temelli (bir ad baska anlamda baska dosyada gecerse "canli" sayilir: muhafazakar). Ust duzey calisan deyimler        "uyari" olarak listelenir; elle bakilmali. Makro ile uretilen adlar ve dinamik ad olusturma bulunamaz. Ornek : python tools/maintenance/uxb_dead_code_scan.py --seed src/backend/backend_pipeline.fbs --skip uxbasic_hamle3 Secenekler: --seed DOSYA (zorunlu, tekrarlanir)  --root KOK  --src KLASOR (src)  --also KLASOR... (tests compiler tools; canli kullanici        sayilan ek klasorler)  --skip PARCA (yolunda parca gecen dosyalari atlar; arsiv yama klasorleri icin)  --json YOL Cikis kodu: 1 = olu kumenin bir adi olu kume disindan kullaniliyor (tasima guvenli degil), 0 = temiz.

```text
ap.add_argument('--seed', action='append', required=True, help='tohum dosya (kokten goreli); tekrar edilebilir')
ap.add_argument('--root', default=os.getcwd())
ap.add_argument('--src', default='src', help='ana kaynak klasoru (varsayilan src)')
ap.add_argument('--also', nargs='*', default=['tests', 'compiler', 'tools'], help='canli kullanici sayilan ek klasorler')
ap.add_argument('--json', help='sonucu JSON olarak yaz')
ap.add_argument('--skip', action='append', default=[], help='yolunda bu parca gecen dosyalari atla (arsiv yama klasorleri); tekrar edilebilir')
```
Rutinler: strip_line, walk_sources, parse, main, resolve_inc.
Çağrı/yol başvuruları: tools/maintenance/uxb_dead_code_scan.py, uxb_dead_code_scan.py.

### `tools/maintenance/uxb_embed_guard.py`

Gomulu calisma zamani ureticileri icin ortak koruma (tek dogruluk kaynagi: okunur kaynak dosya).  Uretilen her .fbs'nin basinda bir damga satiri bulunur:     ' uxb-embed: source=<goreli yol> source-sha256=<hex> body-sha256=<hex>   * body-sha256  : damga satiri haric uretilmis metnin ozeti -> elle duzenleme tespiti   * source-sha256: hedefin hangi kaynak iceriginden uretildigi -> eski kaynakla ezme tespiti  Yazma karari (hedef baska icerige donusecekse):   1. hedef yok                                        -> yaz   2. icerik ayni (satir sonu LF'ye normalize)         -> dokunma   3. damgali hedefin govdesi damgayla uyusmuyor       -> RET (elle duzenlenmis)   4. hedef kaynaktan YENI (mtime) ve baska kaynaktan  -> RET (eski kaynak yeni hedefi ezerdi)      uretilmis (damga source-sha256 farkli ya da damga yok)   5. aksi halde                                       -> yaz --force 3/4'u gecer; uzerine yazilan hedefin kopyasi once _work/embed_yedek/<yol>.<zaman> altina alinir. --check hic yazmaz; eski ya da elle duzenlenmis hedef varsa cikis kodu 3. Cikis kodlari: 0 tamam, 2 ret, 3 check basarisiz.  Uretilen dosya LF yazilir (.gitattributes: *.fbs eol=lf).

```text
ap.add_argument('--root', default=str(default_root))
ap.add_argument('--target', default='all', help='hedef adi ya da all')
ap.add_argument('--check', action='store_true', help='yazmadan dogrula; eskiyse cikis 3')
ap.add_argument('--force', action='store_true', help='korumalari gec; ustune yazilan hedefin kopyasi alinir')
```
Rutinler: _sha, _norm, _split_stamp, basic_string_lines, run, main_for, build.
Çağrı/yol başvuruları: generate_js_runtime_fbs.py, uxb_wasm_value_runtime.py.

### `tools/maintenance/uxb_knowledge_watch.py`

Local source-map/RAG maintenance. Never launches an AI coding agent.

```text
parser.add_argument('--once', action='store_true')
parser.add_argument('--interval', type=int, default=60)
parser.add_argument('--budget', type=int, default=64)
parser.add_argument('--quiet', type=int, default=120)
parser.add_argument('--skip-mapping', action='store_true', help='Do not regenerate full maps/packages/raw training data; never advances mapped_source')
parser.add_argument('--skip-cloud', action='store_true', help='Do not generate cloud training packages; never advances cloud_source')
parser.add_argument('--reserve-bytes', type=nonnegative_bytes, default=DEFAULT_RESERVE_BYTES, help='Free disk bytes reserved for other work (default 512 MiB)')
parser.add_argument('--mapping-required-bytes', type=nonnegative_bytes, default=DEFAULT_MAPPING_REQUIRED_BYTES, help='Additional estimated free space required before full mapping (default 1 GiB)')
parser.add_argument('--cloud-required-bytes', type=nonnegative_bytes, default=DEFAULT_CLOUD_REQUIRED_BYTES, help='Additional estimated free space required before cloud data generation (default 1 GiB)')
parser.add_argument('--index-required-bytes', type=nonnegative_bytes, default=DEFAULT_INDEX_REQUIRED_BYTES, help='Additional estimated free space required before bounded RAG indexing (default 128 MiB)')
parser.add_argument('--compiler', type=Path, help='Validated compiler for refreshing cloud training packages')
parser.add_argument('--compiler-sha256', type=sha256_pin, help='Optional compiler SHA256 pin; requires --compiler-source-fingerprint and --compiler')
parser.add_argument('--compiler-source-fingerprint', type=sha256_pin, help='Optional source snapshot pin paired with --compiler-sha256')
parser.add_argument('--rag-python', type=Path, default=os.environ.get('UXB_RAG_PYTHON'), help='Python compatible with the existing Chroma DB; overrides config.chroma_python')
```
Rutinler: snapshot, write, read_state, acquire_watch_lock, command, answer_model_loaded, sha256_pin, nonnegative_bytes, disk_job_allowed, rag_storage_target, cloud_compiler_allowed, cycle, main.
Çağrı/yol başvuruları: sys.exe, tools/Moduller/paketleyici31.py, tools/maintenance/uxb_cloud_training.py, tools/uxb_chroma_index.py.

### `tools/maintenance/uxb_night_knowledge.py`

Bounded overnight source/design review; reuses the existing provider client.  Never edits compiler sources or authoritative design decisions. Provider answers are dated drafts, with source hashes and separate target/implementation fields. No coding agent or browser automation is launched. Paid generation is limited to Kimi/Gemini; the default fallback is installed local Ollama, not a router whose billing policy is unknown.

```text
p.add_argument('--output', type=Path, default=ROOT / 'reports/knowledge_night/20261106')
p.add_argument('--stop-hour', type=int, default=8, choices=range(24))
p.add_argument('--max-jobs', type=int, default=2000)
p.add_argument('--paid-cap', type=int, default=8)
p.add_argument('--max-output-tokens', type=int, default=700)
p.add_argument('--request-timeout', type=int, default=120)
p.add_argument('--chunk-chars', type=int, default=6500)
p.add_argument('--seed', type=int, default=20261106)
p.add_argument('--dry-run', action='store_true')
p.add_argument('--probe', action='store_true', help='One small request per enabled provider, no source sent')
```
Rutinler: stamp, sha, append, atomic, stop_time, redact, chunks, mix_jobs, collect_jobs, validate_answer, get_json, discover, choose_provider, query, store_answer, main, add.
Çağrı/yol başvuruları: yok.

### `tools/maintenance/uxb_toolchain_probe.py`

Record GCC's required clock symbols and verify a locally isolated C build.  Read-only outside the report directory and disposable scratch. No DLL replacement or package update. pefile is used only for inspection, not by the compiler.

```text
parser.add_argument('--output', required=True)
parser.add_argument('--msys-bin', default='C:/msys64/ucrt64/bin')
```
Rutinler: inspect_pe, main.
Çağrı/yol başvuruları: gcc.exe, probe.exe.

### `tools/maintenance/uxb_wasm_value_runtime.py`

WASM calisma zamani kaynaklarini derleyiciye gomer (okunur kaynak -> *_generated.fbs).    python tools/maintenance/uxb_wasm_value_runtime.py [--target value|string|all] [--check] [--force]  Koruma kurallari ve cikis kodlari: tools/maintenance/uxb_embed_guard.py.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: _fn, targets, render.
Çağrı/yol başvuruları: tools/maintenance/uxb_embed_guard.py, tools/maintenance/uxb_wasm_value_runtime.py.

### `tools/memory_runtime_snapshot.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string[]]$Executables = @()
[int]$Repeat = 3
[int]$TimeoutSeconds = 30
[int]$SampleIntervalMs = 25
[string]$OutputCsv = "reports/runtime_memory_snapshot.csv"
[switch]$UseAllRunExe
[switch]$FailOnError
```
Rutinler: Resolve-ExecutablePath, Get-ExecutableTargets, Update-Peaks.
Çağrı/yol başvuruları: _64.exe.

### `tools/package_uxwasm_distribution.cmd`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0package_uxwasm_distribution.ps1, powershell.exe, pwsh.exe.

### `tools/package_uxwasm_distribution.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot '..'))
[string]$OutputDirectory = ''
[switch]$SkipGate
```
Rutinler: Copy-Tree.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\tests\libraries\uxwasmrt\verify_distribution.py, .\tools\wabt\bin\wat2wasm.exe, bin\uxb.exe, run_uxwasmrt_gate.ps1, tests\libraries\uxwasmrt\test_uxwasmrt.py, tests\libraries\uxwasmrt\verify_distribution.py, tools\wabt\bin\wasm-validate.exe, tools\wabt\bin\wat2wasm.exe.

### `tools/pdsx/uxbasic2pdsxS/run_uxbasic_to_pdsx.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory = $true)]
    [string]$Source
[Parameter(Mandatory = $true)]
    [string]$Out
[string]$ProjectName = ""
[string]$Profile = ""
[string]$Uxb = ""
[switch]$StrictDiagnostics
[switch]$StrictCoverage
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, uxb.exe, uxbasic2pdsxS.py.

### `tools/pdsx/uxbasic2pdsxS/tests/test_smoke.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: run_bridge, test_smoke_source_first_comments_and_call_notes, test_structural_fallback_handles_expression_nodes.
Çağrı/yol başvuruları: sys.exe, uxbasic2pdsxS.py.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/__init__.py`

uXBasic AST JSON -> pdsX BASX/project bridge.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/cli.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
p.add_argument('--json-dir', required=True, help="uXBasic'in tüm JSON çıktılarının bulunduğu klasör")
p.add_argument('--ast-json', default='', help='Varsayılan yerine kullanılacak AST JSON dosyası')
p.add_argument('--source', default='', help='Yorumları aynen taşımak için kaynak veya preprocessed uXBasic dosyası')
p.add_argument('--out', required=True, help='Üretilecek pdsX proje klasörü')
p.add_argument('--project-name', default='uxb_generated', help='pdsX proje adı')
p.add_argument('--profile', default='', help='pdsX profile adı; örn. py30_std, py30_thirdparty, ai_pack')
p.add_argument('--profiles-dir', default='profiles/', help='project.prj içine yazılacak profiles yolu')
p.add_argument('--headers-dir', default='hx/', help='project.prj içine yazılacak hx/headers yolu')
p.add_argument('--copy-profiles-from', default='', help='Hazır profiles klasörünü çıktı içine kopyala')
p.add_argument('--copy-hx-from', default='', help='Hazır hx klasörünü çıktı içine kopyala')
p.add_argument('--requirement', action='append', default=[], help='project.prj [requirements] package satırı; birden çok verilebilir')
p.add_argument('--strict-diagnostics', action='store_true', help='lexer/parser diagnostics JSON hata içerirse dur')
p.add_argument('--strict-coverage', action='store_true', help='AST node kapsam raporunda işlenmemiş node varsa hata kodu 30 ile dur')
p.add_argument('--no-profile-line', action='store_true', help='main.basx başına PROFILE satırı yazma')
```
Rutinler: parse_args, main.
Çağrı/yol başvuruları: yok.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/emitter.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: __init__, _register_handlers, convert, node_key, count_all_nodes, mark_handled, mark_tree_handled, emit_node, emit_line, source_exact, emit_source_or, add_call_dll_api_notes_if_needed, emit_program, emit_block, emit_generic, emit_passthrough_stmt, emit_dim_stmt, emit_redim_stmt, emit_const_stmt, emit_assign_stmt, emit_expr_stmt, emit_print_stmt, emit_input_stmt, emit_if_stmt, emit_elseif_part, emit_else_part, emit_select_stmt, emit_case_block, emit_case_else, emit_for_stmt, emit_for_each_stmt, emit_do_stmt, emit_do_each_stmt, emit_exit_stmt, emit_return_stmt, emit_label_stmt, emit_call_stmt, emit_try_stmt, emit_unary_stmt, emit_assert_stmt, emit_incdec_stmt, emit_inline_stmt, emit_type_stmt, emit_type_field, emit_class_stmt, emit_class_field, emit_class_friend_stmt, emit_method_stmt, emit_constructor_stmt, emit_destructor_stmt, emit_operator_stmt, emit_property_stmt, emit_property_accessor_stmt, emit_interface_stmt, emit_interface_method_decl, emit_enum_stmt, emit_sub_stmt, emit_function_stmt, emit_routine, emit_module_stmt, emit_namespace_stmt, emit_main_stmt, emit_named_block, emit_event_like_stmt, emit_passthrough_block, params, reconstruct_statement, expr, is_statement_like, is_expression_like, walk, walk.
Çağrı/yol başvuruları: .hx/.py.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/loader.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: load_json, discover_file, load_ast, load_optional_json, diagnostics_have_errors, extract_profile_from_preprocess_result.
Çağrı/yol başvuruları: yok.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/model.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: index, kind, value, op, line, column, role, type_name, symbol, flags, source_file, children, left, right, child_kind, children_kind, child_role, visible_children, count_node, count_handled, warn, error.
Çağrı/yol başvuruları: yok.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/project_writer.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: write_text, write_project, write_report, write_usage_doc.
Çağrı/yol başvuruları: \\pdsx_wrapper\\pdsx_cli.py.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS/source_model.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: read_text_any, split_basic_inline_comment, is_full_comment_or_blank, empty, from_path, discover, has_line, raw_line, statement_line, mark_emitted, pending_comments_before, remaining_comments, inline_comment.
Çağrı/yol başvuruları: yok.

### `tools/pdsx/uxbasic2pdsxS/uxbasic2pdsxS.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/perf_runtime_benchmark.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string[]]$Executables = @()
[int]$Repeat = 5
[int]$TimeoutSeconds = 30
[string]$OutputCsv = "reports/runtime_perf_benchmark.csv"
[switch]$UseAllRunExe
[switch]$FailOnError
```
Rutinler: Resolve-ExecutablePath, Get-ExecutableTargets, Get-PercentileValue, Convert-ToInvariantNumberString, Get-CompactErrorMessage.
Çağrı/yol başvuruları: _64.exe, row.exe.

### `tools/phase_commit_push.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory = $true)]
    [string]$Message
[switch]$SkipGate
[switch]$SkipPush
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\tools\run_faz_a_gate.ps1.

### `tools/release/package_uxbasic_buildable_source.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\.."))
[string]$OutputDirectory = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: BUILD_UXB_LIBRARY_SYSTEM.ps1, RUN_UXCLAZZ_UXBDLL_WINDOWS_TESTS.ps1, \.py, build.bat, build_32.bat, build_64.bat, build_release.bat, tools\FreeBASIC-1.10.1-win64\fbc.exe, tools\release\package_uxbasic_buildable_source.ps1.

### `tools/release/package_uxbasic_distribution_final.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Root
[Parameter(Mandatory=$true)][string]$GateSummary
[string]$OutputDirectory = ''
[switch]$KeepStage
```
Rutinler: Copy-TreeFiltered, Assert-Pe64.
Çağrı/yol başvuruları: \.py, bin\uxb.exe, tools\pdsx\uxbasic2pdsxS\run_uxbasic_to_pdsx.ps1, tools\uxbdll\uxbdll.py, tools\uxclazz\uxclazz.py, uxb.exe, uxb\.exe.

### `tools/release/package_uxbasic_full_pck_outside_dist.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
[string]$OutputRoot = ""
```
Rutinler: Copy-Tree.
Çağrı/yol başvuruları: .\VERIFY_PACKAGE.ps1, VERIFY_PACKAGE.ps1, bin\uxb.exe, uxb.exe.

### `tools/release/uxb_release_gate.py`

Adım 18 release gate.  Aggregates lifecycle matrix, blockers, tests, expected/actual comparison and backend/release artifacts. It does not modify source code.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--strict', action='store_true')
ap.add_argument('--allow-skips', action='store_true')
ap.add_argument('--require-backend-outputs', action='store_true')
```
Rutinler: find_uxb_root, read_csv, read_json, latest_existing, locate_matrix, count_empty_cells, count_status, load_blocker_csvs, make_release_candidate, main.
Çağrı/yol başvuruları: yok.

### `tools/release_mini.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%~1
%~2
--cached
--exclude-standard
--exit-code
--notes
--others
--publish
--quiet
--tags
--title
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \uXbasic_main_32.exe, \uXbasic_main_64.exe, \uXbasic_manifest_smoke.exe, build.bat, build_matrix.bat, tests\run_manifest.exe, tools\release_mini.bat.

### `tools/run_err_codegen_parity_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$OutReport = "reports/err_codegen_parity_gate_report.md"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: t.exe, tests/run_err_backend_hooks_64.exe, tests/run_err_codegen_parity_gate_64.exe, tests/run_err_mir_lowering_64.exe, tests/run_err_semantic_pass_64.exe, tools/FreeBASIC-1.10.1-win64/fbc.exe.

### `tools/run_faz_a_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$SkipBuild
[switch]$SkipStructureGate
[switch]$StrictStructureGate
```
Rutinler: Invoke-Step.
Çağrı/yol başvuruları: .\tools\run_err_codegen_parity_gate.ps1, .\tools\validate_module_quality_gate.ps1, .\tools\validate_reference_integrity.ps1, .\tools\validate_test_naming.ps1, build_64.bat, tests\run_call_dll_x64_runtime_smoke_64.exe, tests\run_call_dll_x64_signature_runtime_smoke_64.exe, tests\run_call_exec_64.exe, tests\run_call_user_exec_ast_64.exe, tests\run_case_is_exec_ast_64.exe, tests\run_class_access_friend_parse_64.exe, tests\run_class_access_override_virtual_exec_ast_64.exe, tests\run_class_ctor_dtor_exec_ast_64.exe, tests\run_class_dtor_scope_exit_exec_ast_64.exe, tests\run_class_inheritance_virtual_exec_ast_64.exe, tests\run_class_method_dispatch_call_expr_exec_ast_64.exe, tests\run_class_method_dispatch_exec_ast_64.exe, tests\run_class_oop_transition_exec_ast_64.exe, tests\run_class_this_me_binding_exec_ast_64.exe, tests\run_cmp_interop_64.exe, tests\run_collection_engine_exec_64.exe, tests\run_collection_types_exec_64.exe, tests\run_console_state_exec_ast_64.exe, tests\run_core_types_exec_ast_64.exe, tests\run_decl_directive_exec_ast_64.exe, tests\run_deftype_setstringsize_exec_64.exe, tests\run_diagnostics_log_64.exe, tests\run_dim_const_test_64.exe, tests\run_dim_redim_exec_ast_64.exe, tests\run_each_exec_64.exe, tests\run_end_exec_ast_64.exe, tests\run_exit_if_byval_parse_exec_64.exe, tests\run_file_io_exec_ast_64.exe, tests\run_file_io_exec_ast_negative_64.exe, tests\run_file_io_runtime_64.exe, tests\run_floating_point_exec_64.exe, tests\run_flow_io_exec_ast_64.exe, tests\run_if_exec_ast_64.exe, tests\run_inline_x64_backend_64.exe, tests\run_input_exec_ast_64.exe, tests\run_jump_exec_ast_64.exe, tests\run_layout_intrinsics_64.exe, tests\run_manifest_64.exe, tests\run_memory_exec_ast_64.exe, tests\run_memory_pointer_semantics_64.exe, tests\run_memory_stride_failfast_64.exe, tests\run_memory_vm_64.exe, tests\run_memory_width_semantics_64.exe, tests\run_namespace_module_main_parse_64.exe, tests\run_percent_preprocess_control_failfast_64.exe, tests\run_percent_preprocess_exec_64.exe, tests\run_percent_preprocess_ifc_exec_64.exe, tests\run_pointer_intrinsic_contract_64.exe, tests\run_print_exec_ast_64.exe, tests\run_print_zone_exec_ast_64.exe, tests\run_return_exec_ast_64.exe, tests\run_runtime_intrinsics_64.exe, tests\run_this_me_semantic_pass_64.exe, tests\run_w1_semantic_pass_64.exe.

### `tools/run_faz_b2_failfast.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$SkipBuild
```
Rutinler: Invoke-Step.
Çağrı/yol başvuruları: .\tools\run_layout_indexed_failfast.ps1, .\tools\run_memory_stride_failfast.ps1, .\tools\run_memory_width_failfast.ps1.

### `tools/run_layout_indexed_failfast.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$SkipBuild
```
Rutinler: Invoke-Step.
Çağrı/yol başvuruları: build_64.bat, tests\run_layout_intrinsics_64.exe.

### `tools/run_memory_stride_failfast.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$SkipBuild
```
Rutinler: Invoke-Step.
Çağrı/yol başvuruları: build_64.bat, tests\run_memory_stride_failfast_64.exe.

### `tools/run_memory_width_failfast.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$SkipBuild
```
Rutinler: Invoke-Step.
Çağrı/yol başvuruları: build_64.bat, tests\run_memory_width_semantics_64.exe.

### `tools/run_recovery_tools.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[ValidateSet("testdisk", "photorec", "qphotorec", "recuva", "wise")]
    [string]$Tool = "qphotorec"
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: /Users/mete/AppData/Local/Microsoft/WinGet/Packages/CGSecurity.TestDisk_Microsoft.Winget.Source_8wekyb3d8bbwe/testdisk-7.3-WIP/photorec_win.exe, /Users/mete/AppData/Local/Microsoft/WinGet/Packages/CGSecurity.TestDisk_Microsoft.Winget.Source_8wekyb3d8bbwe/testdisk-7.3-WIP/qphotorec_win.exe, /Users/mete/AppData/Local/Microsoft/WinGet/Packages/CGSecurity.TestDisk_Microsoft.Winget.Source_8wekyb3d8bbwe/testdisk-7.3-WIP/testdisk_win.exe, Files/Recuva/recuva.exe, Recovery/WiseDataRecovery.exe.

### `tools/runtime_memory_benchmark.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string[]]$Executables = @()
[int]$Repeat = 5
[int]$TimeoutSeconds = 30
[string]$OutputCsv = "reports/runtime_memory_benchmark.csv"
[switch]$UseAllRunExe
[switch]$FailOnError
```
Rutinler: Resolve-ExecutablePath, Get-ExecutableTargets, Get-PercentileValue, Update-Peaks.
Çağrı/yol başvuruları: _64.exe.

### `tools/safety_checkpoint.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$SourceRoot = "C:/Users/mete/Downloads/BasicOyunSource/uXBasic_repo"
[string]$BackupRoot = "C:/Users/mete/Backups"
[int]$KeepSnapshots = 10
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/script_bridges/run_lua.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Script
[string[]]$Arguments
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: lua.exe.

### `tools/script_bridges/run_prolog.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Script
[Parameter(Mandatory=$true)][string]$Goal
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: swipl.exe, swipl\bin\swipl.exe.

### `tools/setup_win64_toolchain.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: \fbc.exe, curl.exe, fbc.exe.

### `tools/tests/check_yama6_runtime_dll.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--expect-backend', default='')
```
Rutinler: configure, last_error, run_behavior_smoke, find_root, main, pipe_callback, check.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\objdump.exe, \msys64\ucrt64\bin\x86_64-w64-mingw32-objdump.exe.

### `tools/tests/run_ffi_contract_fix.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[string]$Uxb = ""
[switch]$BuildUxffi
[switch]$RunX64
```
Rutinler: Resolve-FirstExisting, Invoke-UxbExpectPass, Invoke-UxbExpectFail.
Çağrı/yol başvuruları: \msys64\ucrt64\bin\gcc.exe, \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, bin\uxb.exe, ffi_contract_positive.exe, runtime_ext\uxffi\build_uxffi_dll.bat, tools\tests\verify_ffi_contract_patch.py.

### `tools/tests/run_yama6_interpreter_tests.py`

!/usr/bin/env python3

```text
ap.add_argument('--root', default='.')
ap.add_argument('--uxb', default='bin/uxb.exe')
```
Rutinler: find_root, find_exe, run_one, main.
Çağrı/yol başvuruları: bin/uxb.exe, bin/uxb_x64.exe, bin/uxb_x86.exe, root/uxb.exe, uxb.exe.

### `tools/tests/run_yama6_native_x64_tests.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--uxb', default='bin/uxb.exe')
```
Rutinler: find_root, run_process, wait_for_file, main.
Çağrı/yol başvuruları: bin/uxb.exe, program.exe.

### `tools/tests/uxb_all_yama_tests.py`

uXBasic merkezi test runner. - Tek komutla Yama 1.1, Yama 2, Yama 3, Yama 4, Yama 5 testlerini çalıştırır. - Her testin stdout/stderr çıktısını build/all_tests/logs altına yazar. - JSON özetini build/all_tests/summary.json olarak üretir.

```text
ap.add_argument('--exe', default='bin/uxb.exe')
ap.add_argument('--out-root', default='build')
ap.add_argument('--suite', default='all', choices=['all', 'oop', 'task', 'slot', 'trigger', 'tasktable', 'output'])
```
Rutinler: rel, file_text, run_case, main, add.
Çağrı/yol başvuruları: args.exe, bin/uxb.exe.

### `tools/tests/uxb_discover_and_run_all_sources.py`

uXBasic genel kaynak test koşucusu.  Amaç:   tests/examples altındaki .uxb, .uxbh, .bas kaynaklarını keşfeder,   derleyici katmanlarında çalıştırır ve build/source_tests altında raporlar.  Bu araç sahte PASS üretmez. Negatif test adlarını ayrı değerlendirir.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--exe', default='bin/uxb.exe')
ap.add_argument('--paths', default='tests,examples')
ap.add_argument('--ext', default='.uxb,.uxbh,.bas')
ap.add_argument('--out-root', default='build/source_tests')
ap.add_argument('--mode', choices=['safe', 'ast', 'sem', 'int', 'full'], default='safe')
ap.add_argument('--limit', type=int, default=0)
ap.add_argument('--quick', action='store_true', help='Ilk 50 dosyayla hizli kontrol')
ap.add_argument('--timeout', type=int, default=60)
ap.add_argument('--fail-on-any', action='store_true', help='Her fail exit code 1 donsun')
ap.add_argument('--include-headers', action='store_true', help='.uxbh dosyalarini da calistir')
ap.add_argument('--include-enum-tests', action='store_true', help='tests\\enum_tests kopyalarini da calistir')
ap.add_argument('--include-harnesses', action='store_true', help='harness ve probe dosyalarini da calistir')
ap.add_argument('--include-target-gates', action='store_true', help="JS/WASM/X64 hedef-gate testlerini de host runner'a dahil et")
```
Rutinler: find_root, safe_id, read_text, is_probably_header, is_enum_duplicate, is_harness_like, classify_negative, phase_order, host_modes_for_phase, phase_from_output, source_policy, discover, run_one, build_modes, main.
Çağrı/yol başvuruları: args.exe, bin/uxb.exe.

### `tools/tests/verify_all_cli_options.py`

Verify every canonical CLI registry option against help and live parsing.

```text
parser.add_argument('--root', default='.')
parser.add_argument('--uxb', default='bin/uxb.exe')
parser.add_argument('--runtime', action='store_true')
```
Rutinler: main.
Çağrı/yol başvuruları: bin/uxb.exe.

### `tools/tests/verify_deep_fix_patch.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--json-out')
```
Rutinler: main, check.
Çağrı/yol başvuruları: yok.

### `tools/tests/verify_ffi_contract_patch.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
ap.add_argument('--root', default='.')
ap.add_argument('--json-out', default='')
```
Rutinler: read, main, emit, add.
Çağrı/yol başvuruları: yok.

### `tools/tests/verify_uxclazz_uxbdll_patch.py`

!/usr/bin/env python3

```text
parser.add_argument('--native', action='store_true', help='compile and run uxclz C++ smoke test')
```
Rutinler: run, main.
Çağrı/yol başvuruları: build_program.bat, cmd.exe, interop/toolchain.env.bat, runtime_ext/uxclz/build_uxclz.bat, sys.exe, tools/uxbdll/uxbdll.py, tools/uxclazz/uxclazz.py.

### `tools/tests/verify_uxjsruntime_patch.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--json-out')
```
Rutinler: check, main.
Çağrı/yol başvuruları: yok.

### `tools/tests/verify_uxwasmrt_patch.py`

!/usr/bin/env python3

```text
parser.add_argument('--root', default='.')
parser.add_argument('--json-out', default='')
```
Rutinler: main, check.
Çağrı/yol başvuruları: run_uxwasmrt_gate.ps1, runtime_ext/uxwasmrt/build_uxwasmrt.ps1, runtime_ext/uxwasmrt/fetch_wasm_deps.ps1, tests/libraries/uxwasmrt/test_uxwasmrt.py, tests/libraries/uxwasmrt/verify_distribution.py, tools/package_uxwasm_distribution.ps1.

### `tools/uxb_local_patch_agent.py`

Local, API-key-free patch agent for Python, FreeBASIC and C sources.  Dry-run is the default.  The model may propose only a unified diff; this tool validates paths, applies through ``git apply`` and keeps timestamped backups.

```text
parser.add_argument('request', nargs='?', help='istenen degisiklik')
parser.add_argument('--root', default='.')
parser.add_argument('--model', default='qwen2.5:3b')
parser.add_argument('--ollama', default='http://127.0.0.1:11434')
parser.add_argument('--timeout', type=int, default=300)
parser.add_argument('--apply', action='store_true', help='dogrulanmis yamayi uygula')
parser.add_argument('--patch-file', help='Ollama yerine mevcut unified diff dosyasini denetle')
```
Rutinler: run, safe_relative, extract_diff, collect_context, ask_ollama, validate_diff, backup_and_apply, verify_changed_files, main.
Çağrı/yol başvuruları: fbc64.exe, sys.exe.

### `tools/uxbdll/uxbdll.py`

uxbdll: link an existing uXBasic x64 ASM/OBJ build directory as a Win64 DLL.  This tool intentionally does not modify the uXBasic compiler. It consumes the artifacts already emitted by the x64 build pipeline:   program.asm, obj/program.obj, program_link_args.rsp, interop/toolchain.env.bat  It validates exported NASM symbols, writes a GNU/MinGW .def file, generates a CALL(DLL) wrapper, and writes a reproducible build_dll.bat script.

```text
parser.add_argument('--manifest', required=True, type=Path)
parser.add_argument('--force', action='store_true', help='overwrite generated files')
parser.add_argument('--run', action='store_true', help='run generated build_dll.bat on Windows')
parser.add_argument('--verify-only', action='store_true', help='audit an already-built DLL')
parser.add_argument('--version', action='version', version=VERSION)
```
Rutinler: _norm_type, _safe_ident, _bat_quote, _load_json, _resolve, parse_config, scan_globals, promote_existing_labels_to_globals, validate_artifacts, render_def, render_wrapper, render_uxmh, render_build_bat, write_outputs, verify_dll, main.
Çağrı/yol başvuruları: \\build_program.bat, \\interop\\toolchain.env.bat, \msys64\mingw64\bin\objdump.exe, \msys64\ucrt64\bin\objdump.exe, build_dll.bat, build_program.bat, cmd.exe, interop/toolchain.env.bat.

### `tools/uxclazz/uxclazz.py`

UXClazz source generator.  Transforms a deliberately small, line-oriented CLAZZ surface into ordinary uXBasic CLASS/INTERFACE/MAGIC/PROPERTY code. The compiler core is untouched.  Supported MVP surface:   CLAZZ VALUE|DATA|ENTITY|COMPONENT|ACTOR|NATIVE Name [EXTENDS Base]       IMPLEMENTS IOne, ITwo       USES TraitA, TraitB       DERIVE EQ, HASH, CLONE, TOSTRING, JSON       DECORATOR Name[(args)]       [READONLY] FieldName AS Type   END CLAZZ  The generated code is intentionally transparent and auditable.

```text
parser.add_argument('source', type=Path)
parser.add_argument('-o', '--output', required=True, type=Path)
parser.add_argument('--manifest', type=Path)
parser.add_argument('--check', action='store_true', help='parse and report without writing generated source')
parser.add_argument('--version', action='version', version=VERSION)
```
Rutinler: strip_comment, split_names, validate_classes, parse_text, is_string, is_float, backing_name, value_to_string, hash_expr, render_constructor, render_equals, render_hash, render_clone, render_tostring, render_json, render_trait_accessors, render_metadata, render_class, render, manifest, main, reserve.
Çağrı/yol başvuruları: yok.

### `tools/uxotcc_final_release/bootstrap/scripts/bootstrap_windows.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = $env:UXB_EXE
[string]$Gcc = $env:UXB_GCC
[string]$Nasm = "nasm"
```
Rutinler: Resolve-Exe, Invoke-Checked, Assert-SameFile.
Çağrı/yol başvuruları: ..\..\bin\uxb.exe, ..\bin\uxb.exe, .\bin\uxb.exe, .\bootstrap\stages\uxotcc_stage1.exe, .\bootstrap\stages\uxotcc_stage2.exe, .\scripts\build.ps1, bootstrap\stages\uxotcc_stage0.exe, bootstrap\stages\uxotcc_stage1.exe, bootstrap\stages\uxotcc_stage2.exe, build\uxotcc.exe.

### `tools/uxotcc_final_release/bootstrap/scripts/compile_c.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[Parameter(Mandatory=$true)][string]$Source
[string]$Compiler = ".\build\uxotcc.exe"
[string]$OutBase = ".\build\program"
[string]$Nasm = "nasm"
[string]$Gcc = "gcc"
[string]$Wat2Wasm = "wat2wasm"
[switch]$SkipNative
[switch]$SkipWasm
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\build\uxotcc.exe, base.exe.

### `tools/uxotcc_final_release/scripts/build.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Uxb = $env:UXB_EXE
[string]$Source = "examples\fib.c"
[switch]$BootstrapMode
[switch]$SkipUxbBuild
[switch]$SkipNative
[switch]$SkipWasm
[switch]$EnableAsyncValidation
```
Rutinler: Resolve-Uxb, Invoke-Checked.
Çağrı/yol başvuruları: ..\..\bin\uxb.exe, ..\bin\uxb.exe, .\bin\uxb.exe, .\build\program.exe, .\build\uxotcc.exe, \...\bin\uxb.exe, build\program.exe, build\uxotcc.exe, generated.exe, scripts/build.ps1.

### `tools/validate_matrix_psrt_ok.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$MatrixPath = 'reports/uxbasic_operasyonel_eksiklik_matrisi.md'
[string]$AllowListPath
[switch]$Strict
```
Rutinler: Resolve-RepoPath, Normalize-CellText, Normalize-KeyText, Split-MarkdownRow, Is-MarkdownSeparatorRow, Build-AllowKey, Parse-AllowList, Parse-MatrixPsrt.
Çağrı/yol başvuruları: yok.

### `tools/validate_module_quality_gate.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[switch]$Strict
```
Rutinler: Normalize-RelPath, Get-SourceCategory, Is-HeaderLine, Resolve-IncludePath, Visit-Dependency.
Çağrı/yol başvuruları: yok.

### `tools/validate_reference_integrity.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: Add-Issue, Get-RequiredPath.
Çağrı/yol başvuruları: yok.

### `tools/validate_test_naming.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `tools/verify_typed_task_patch.py`

!/usr/bin/env python3

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: check, read.
Çağrı/yol başvuruları: yok.

### `tools/x64_compare/run_with_timeout.ps1`

S-025: timeout-bounded process runner used by the compiler's --x64-mode BOTH real-execution comparison (backend_x64_real_execution_compare.fbs). Runs one built executable with stdin closed (never blocks waiting for input), captures stdout/stderr to files, and kills it if it runs past the timeout instead of hanging the compiler on a user program with an infinite loop.  Exit code: the child process's own exit code, or 124 on timeout (matches the conventional GNU coreutils `timeout` sentinel).

```text
[Parameter(Mandatory = $true)][string]$ExePath
[Parameter(Mandatory = $true)][string]$StdoutPath
[Parameter(Mandatory = $true)][string]$StderrPath
[int]$TimeoutMs = 10000
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: taskkill.exe.

### `uninstall_old_uxbasic_extensions.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0vscode-extension\scripts\remove_old_uxbasic_extensions.ps1, powershell.exe.

### `UXB-Common.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: Get-UxbRunnerRoot, Get-UxbExePath, New-UxbRunId, Get-UxbPeImportedDllNames, Get-UxbRuntimeDllClosure, New-UxbSafeName, Ensure-Dir, Write-TextFileUtf8, Invoke-UxbLogged, Find-Wat2Wasm, New-HeaderDriverIfNeeded, Copy-BrowserFallbackIfNeeded.
Çağrı/yol başvuruları: \msys64\mingw64\bin\wat2wasm.exe, \msys64\ucrt64\bin\wat2wasm.exe, bin\uxb.exe, tools\wabt\bin\wat2wasm.exe, wabt\bin\wat2wasm.exe, wat2wasm.exe.

### `uxb.cmd`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
%~1
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0bin\uxb.exe, dp0build\compilers\codex33\uxb.exe, uxb.cmd.

### `UXB_MIR_STRICT_RUNTIME_TESTS_20260711.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[string]$Uxb = ""
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: bin\uxb.exe, r.exe, uxb.exe.

### `UXB_VISIBLE_TEST_RUNNER_20260711.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
[switch]$SkipCompilerBuild
[switch]$RunReleasePipeline
```
Rutinler: Section, Show-FileIfExists.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\build_64.bat, .\compiler\scripts\run_library_abi10_smoke.ps1, .\reports\libraries\tests\abi10\ast.exe, .\reports\libraries\tests\abi10\mir.exe, .\run_yama6_interpreter_tests.bat, .\run_yama6_runtime_abi_tests.bat, .\run_yama7_libuv_backend_tests.bat, .\run_yama8_tbb_backend_tests.bat, .\tests\libraries\abi10\build_abi10_test_dll.bat, .\tool_py\tools\release_runners_py\run_uxb_release_triple_pipeline.py, .\tools\library_tools\uxb_library_abi.py, .\tools\library_tools\uxb_library_export_audit.py, .\tools\library_tools\uxb_library_layout_doctor.py, .\tools\library_tools\uxb_library_source_gate.py, .\tools\wabt\bin\wat2wasm.exe, \msys64\ucrt64\bin\objdump.exe, \msys64\ucrt64\bin\x86_64-w64-mingw32-gcc.exe, powershell.exe.

### `uxr_calistir.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
%*
%~1
%~2
--help
--ids
--init
--list
--quick
--reserve
--reverse
--run
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: dp0uxr.py, uxr.py, uxr_calistir.bat.

### `UYGULA_LAST2_BIGINIT_FIX.ps1`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
[string]$Root = "."
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: .\bin\uxb.exe, .\build_64.bat, xtestx\_runners\run_xtestx_project_packs.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/00_klasorleri_olustur.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_workspace_setup.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/00_kucuk_model_indir.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/00_model_indir.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/00_model_kontrol.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/01_indexle.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_chroma_index.py, tools\uxb_symbol_scan.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/01_indexle_tam_sifirdan.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--rebuild
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_chroma_index.py, tools\uxb_symbol_scan.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/02_sor.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_hybrid_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/03_sadece_rg_ara.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_rg_search.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/04_sadece_chroma_ara.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_chroma_search.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/05_katman_kontrol.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--symbol
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_layer_check.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/06_temiz_index.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/07_context_uret_model_cagirma.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--only-context
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_hybrid_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/08_kaynak_topla_robocopy.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_collect_sources.ps1.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/09_index_durum.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_index_status.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/10_hepsi_sirali.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/11_kucuk_model_test.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_small_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/12_soru_kelimelere_indir.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_question_reducer.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/13_kucuk_is_sor.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_small_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/14_model_router_test.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--list-installed
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_model_router.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/15_model_sec.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_model_select.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/16_model_goster.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--show
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_model_select.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/20_hat_menu.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--legacy-dir
--q
--size
--symbol
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: scripts\08_kaynak_topla_robocopy.bat, tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/21_hat_1_kurulum_index_sor.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/22_hat_2_arama_teshis.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--q
--symbol
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/23_hat_3_legacy_analiz_yama.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--legacy-dir
--size
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\Moduller\YamaMotoru.py, tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/24_hat_context_only.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--hat
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_pipeline_runner.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/31_core_indexle.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: scripts\41_ajan_paketi_yenile.bat, tools\uxb_chroma_index.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/32_core_index_durum.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_index_status.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/33_core_context_only.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--only-context
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_hybrid_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/34_core_sor.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--config
--q
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_hybrid_ask.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/40_amac_uret.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--max-minutes
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: scripts\41_ajan_paketi_yenile.bat, tools\uxb_purpose_fill.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/41_ajan_paketi_yenile.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--full-inventory
--roots
--skip-modules
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_ajan_paketi.py, tools\uxb_map_system.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/42_harita_doldur.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--dry-run
--is
--max-dakika
--saglayici
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: tools\uxb_ajan_paketi.py, tools\uxb_harita_doldur.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts/install_requirements.bat`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
--upgrade
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/__init__.py`

===================================================================    uXBasic ANALİZ MODÜLLERİ - PAKET BAŞLANGIÇ DOSYASI =================================================================== Bu paket, FreeBasic (.fbs) kaynak kodlarını analiz eden tüm modülleri içerir.  Modüller:     - StatikAnalizor    : Sembol tablosu & bağımlılık grafiği     - DavranissalAnalizor : State mutasyon & type coupling & guard     - CLIAnalizor       : CLI flow & deprecated & exit code     - TopolojikAnalizor : SCC & layer & merkez noktalar     - KaliteAnalizor    : Complexity & metrics & maintainability     - GuvenlikAnalizor  : Taint & buffer overflow & SQL injection     - RAGVeriHazirlayici : Embedding & context & JSON export

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/CLIAnalizor.py`

===================================================================    CLI ANALİZÖR - KONTROL AKIŞI, DEPRECATED & EXIT CODE ANALİZİ =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) kaynak kodlarının CLI (Command Line Interface) özelliklerini analiz eder:      - CLI Kontrol Akışı Analizi (Hangi CLI anahtarları hangi kodları tetikliyor)     - Deprecated (Eski) Anahtar Tespiti     - Exit Code Analizi (Program sonlandırma kodları)     - CLI Bağımlılık Grafiği     - Komut Satırı Argüman Validasyonu (YENİ)     - CLI Kullanım İstatistikleri (YENİ)     - Önerilen CLI Değişiklikleri (YENİ)  NOT: State mutasyon, type coupling ve guard clause analizleri bu modülden  çıkarılmıştır. (DavranissalAnalizor'a taşındı)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: cli_analiz_yap, _analyze_cli_in_file, _detect_cli_flags, _detect_getarg_usage, _detect_conditional_cli, _detect_exit_codes, _detect_cli_dependencies, _collect_triggered_functions, _collect_triggered_functions_from_scope, _generate_recommendations, _write_cli_report, _create_summary.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/DavranissalAnalizor.py`

===================================================================    DAVRANIŞSAL ANALİZÖR - STATE, COUPLING & GUARD ANALİZİ =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) kaynak kodlarının davranışsal özelliklerini analiz eder:      - State Mutasyon Analizi (Read/Write - Veri akışı)     - Type Coupling Analizi (ByRef/ByVal - Tip bağlılığı)     - Guard Clause Tespiti (Hata kontrol kapıları)     - Layer Skorlama ve Kategorilendirme     - Modül Kohezyon Analizi (YENİ - LCOM hesaplama)     - Fonksiyon Çağrı Derinliği Analizi (YENİ)     - Değişken Yaşam Süresi Analizi (YENİ)  NOT: CLI analizi bu modülden çıkarılmıştır. (CLIAnalizor'a taşındı)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: davranissal_analiz_yap, _analyze_behavioral, _categorize_layer, _analyze_state_mutation, _analyze_type_coupling, _analyze_error_handling, _analyze_local_vars, _analyze_global_vars, _analyze_control_flow, _analyze_shadowing, _update_var_lifetimes, _calculate_cohesion, _analyze_call_depth, _write_behavioral_report, _create_behavioral_report, _create_summary, dfs.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/gh.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/ghz.py`

uXBasic Teknik Kitap - Bolum 2: Bolum 1-7 icerigi (Giris, Mimari, Preprocess/Lexer, Parser, Semantic, HIR/Layout, MIR)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: chapter_1, chapter_2, chapter_3.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/GuvenlikAnalizor.py`

===================================================================    GÜVENLİK ANALİZÖR - TAINT, BUFFER OVERFLOW & SQL INJECTION =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) kaynak kodlarının güvenlik açıklarını analiz eder:      - Taint Analizi (Kullanıcı girdilerinin akışı)     - Buffer Overflow Riski     - SQL Injection Potansiyeli     - Güvensiz Fonksiyon Kullanımı     - Format String Vulnerabilities (YENİ)     - Command Injection Riski (YENİ)     - Path Traversal (YENİ)     - Hardcoded Credentials (YENİ)     - Güvenlik Skoru (YENİ)  NOT: Bu modül, StatikAnalizor ve DavranissalAnalizor çıktılarını  kullanarak daha derin güvenlik analizi yapar.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: guvenlik_analiz_yap, _find_user_inputs, _find_unsafe_functions, _find_buffer_overflow, _find_sql_injection, _find_command_injection, _find_path_traversal, _find_hardcoded_credentials, _find_format_string, _analyze_taint_flow, _calculate_security_metrics, _get_context, _generate_recommendations, _write_security_report, _create_summary.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/init_.py`

===================================================================    uXBasic ANALİZ MODÜLLERİ - PAKET BAŞLANGIÇ DOSYASI =================================================================== Bu paket, FreeBasic (.fbs) kaynak kodlarını analiz eden tüm modülleri içerir.  Modüller:     - StatikAnalizor    : Sembol tablosu & bağımlılık grafiği     - DavranissalAnalizor : State mutasyon & type coupling & guard     - CLIAnalizor       : CLI flow & deprecated & exit code     - TopolojikAnalizor : SCC & layer & merkez noktalar     - KaliteAnalizor    : Complexity & metrics & maintainability     - GuvenlikAnalizor  : Taint & buffer overflow & SQL injection     - RAGVeriHazirlayici : Embedding & context & JSON export

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/KaliteAnalizor.py`

===================================================================    KALİTE ANALİZÖR - COMPLEXITY, METRICS & MAINTAINABILITY =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) kaynak kodlarının kalite metriklerini analiz eder:      - Cyclomatic Complexity (McCabe) - Kod karmaşıklığı     - Halstead Metrikleri - Software Science     - Maintainability Index - Bakım kolaylığı     - Kod Tekrarı Analizi (Duplication)     - Dead Code Tespiti (Kullanılmayan kod)     - Yorum Oranı ve Dokümantasyon Kalitesi (YENİ)     - Kod Kokusu Tespiti (Code Smells) (YENİ)     - Derin İç İçe Geçmişlik (Nesting Depth) (YENİ)     - Modül Bağımsızlık Skoru (YENİ)  NOT: Bu modül, StatikAnalizor ve DavranissalAnalizor çıktılarını  kullanarak daha derin kalite analizi yapar.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: kalite_analiz_yap, _calculate_basic_metrics, _calculate_cyclomatic_complexity, _calculate_halstead_metrics, _calculate_maintainability_index, _calculate_comment_ratio, _detect_code_smells, _detect_duplications, _detect_dead_code, _calculate_nesting_depth, _calculate_independence_score, _generate_recommendations, _write_quality_report, _create_summary.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/KodAnalizor.py`

uXBasic derin kod analizcisi  (Moduller\KodAnalizor.py; orkestratör: paketleyici31.py -K)  Amaç: .fbs / .bas / .bi / .inc / .uxmh / .uxb kaynaklarının tamamından, doğrulanabilir biçimde   - her rutinin (FUNCTION, SUB, CONSTRUCTOR, DESTRUCTOR, PROPERTY, OPERATOR, METHOD) imzasını, girdisini, çıktısını,     yerel değişkenlerini, çağırdığı rutinleri, okuduğu/yazdığı global değişkenleri, kullandığı tipleri;   - her TYPE / UNION / ENUM / CLASS / INTERFACE'in alanlarını, metotlarını, miras zincirini;   - global değişken ve sabitleri, makroları;   - dosyalar arası #include ağını (döngüler, katmanlar), rutinler arası çağrı ağını;   - SELECT CASE ve IF/ELSEIF zincirlerinden oluşan karar tablolarını çıkarır; rutin/modül amaçlarını varsa ajan_paketi önbelleklerinden ekler.  Kaynak koda DOKUNMAZ; yalnız okur. Çıktı: tek dosya klasörünün altında kod_analiz\ (uxb\tekdosyaklsoru\kod_analiz). Orkestratör arayüzü: kod_analiz_yap(all_files, target_dir) — diğer analiz modülleriyle aynı imza. Sınırlar (bilerek, raporda da yazılı): satır tabanlı çözümleme (tam bir derleyici ayrıştırıcısı değil); koşullu derleme (#if) dallarının hepsi çözümlenir; çağrılar ada göre çözülür (aşırı yüklemede adaylar listelenir); ByRef argümanla dolaylı yazma ve işaretçi takma adları izlenmez.

```text
ap.add_argument('-d', '--dir', default=';'.join((str(WORKSPACE / r) for r in DEFAULT_ROOTS)), help="kaynak kökleri, ';' ile")
ap.add_argument('-o', '--out', default=str(TEK_DOSYA / 'kod_analiz'), help='çıktı klasörü (varsayılan: tek dosya klasörü\\kod_analiz)')
ap.add_argument('-n', '--no-dogrula', action='store_true', help='ctags / rutinler.tsv çapraz doğrulamasını atla')
```
Rutinler: scan_line, lex_file, split_stmts, split_top, match_paren, squash, parse_params, parse_header, _first_top_char, _name_dims_type_init, parse_declarators, new_routine, parse_structure, rhs_assign_info, describe_case, classify_table, analyze_body, pick_defs, visible, type_has_field, resolve_method, read_text, iter_source_files, build_all, build_ctx, analyze_all, resolve_include, module_graph, load_purposes, attach_purposes, _sha, ek_oge_listesi, attach_ek, link_inheritance, qname, fmt_params, routine_lines, type_lines, var_lines, module_call_graph, module_text, tables_text, jsonable, write_jsonl, write_tsv, routine_row, write_outputs, network_md, summary_md, cross_check, c_cpp_analiz, calistir, kod_analiz_yap, main, __init__, __init__, __init__, active_cases, pop_to, finalize, new_case, lay.
Çağrı/yol başvuruları: Moduller\\KodAnalizor.py, Moduller\\paketleyici31.py, paketleyici31.py, uxb_harita_doldur.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/paketleyici31.py`

===================================================================    uXBasic PAKETLEYICI 3.1 - TÜM SİSTEMİN ORKESTRATÖRÜ (RAG MASTER ORCHESTRATOR) =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO & DeepSeek Sürüm: 3.1 (2026-10-06: tek dosya klasörü, modül başına txt, bayt sınırlı paketler, tek harfli anahtarlar, tüm analiz ve         doldurma adımları bu programın anahtarı)  Tek dosya klasörü (sistemin TEK yeri): uxb\tekdosyaklsoru.  Başka hiçbir klasör "tek dosya klasörü" olarak kullanılmaz.

```text
p.add_argument('-d', '--dir', type=str, default=None)
p.add_argument('-s', '--size', type=int, default=None)
p.add_argument('-o', '--out', type=str, default=None)
p.add_argument('-e', '--ext', type=str, default=None)
p.add_argument('-m', '--modules', type=str, default=None)
p.add_argument('-k', '--kes', action='store_true')
p.add_argument('-n', '--modul-yok', action='store_true')
p.add_argument('-B', '--kutuphane-paketleri', action='store_true')
p.add_argument('-j', '--json', action='store_true')
p.add_argument('-h', '--help', action='store_true')
p.add_argument(f'-{harf}', f'--{ad}', action='store_true')
p.add_argument(f'-{harf}', action='store_true')
```
Rutinler: modulleri_import_et, duz_ad, dosya_listesi, _oku, _baslik, harita_yaz, _eskileri_tasi, modul_txt_yaz, paketle, dogrula, kutuphane_paketleri_yaz, main, yeni_paket, yaz, __init__, help_metni_bas, argumanlari_ayarla, _env_kb, dosyalari_listele, dosyalari_tara, _sinir_raporu_yaz, analiz_zincirini_calistir, _master_rapor_birlestir, _json_export, _oku_beni_yaz, adim, sistem_adimi, _ek_satir, calistir, js, checked.
Çağrı/yol başvuruları: paketleyici3.py, paketleyici31.py, sys.exe, tools/uxb_ajan_paketi.py, tools/uxb_harita_doldur.py, tools/uxb_map_system.py, tools/uxb_token_manager.py, uxb_ajan_paketi.py, uxb_harita_doldur.py, uxb_map_system.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/RAGVeriHazirlayici.py`

===================================================================    RAG VERİ HAZIRLAYICI - EMBEDDING, CONTEXT & VECTOR EXPORT =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, tüm analiz sonuçlarını birleştirerek RAG (Retrieval-Augmented Generation) ve LLM sistemleri için optimize edilmiş veri hazırlar:      - Tüm Analiz Sonuçlarını Birleştirme     - Embedding için Metin Normalizasyonu     - Context Window Optimizasyonu     - JSON/JSONL Export     - Chunking ve Batching (YENİ)     - Metadata Zenginleştirme (YENİ)     - Vektör Database Hazırlığı (YENİ)     - Sorgu Optimizasyonu (YENİ)     - RAG Pipeline Konfigürasyonu (YENİ)  NOT: Bu modül, StatikAnalizor, DavranissalAnalizor, CLIAnalizor, TopolojikAnalizor, KaliteAnalizor ve GuvenlikAnalizor çıktılarını kullanır.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: rag_verisi_hazirla, _load_all_analysis, _build_rag_data, _parse_static_analysis, _add_behavioral_data, _add_cli_data, _add_topological_data, _add_quality_data, _add_security_data, _generate_embeddings, _create_embedding_text, _get_function_context, _optimize_context_windows, _module_to_text, _enrich_metadata, _export_data, _generate_pipeline_config, _collect_recommendations, _calculate_statistics, _create_summary, _extract_section, _parse_list, _egitim_negatif_program, _egitim_kaynak_adi, _egitim_calisma_agaci, _egitim_bolum, _egitim_oku, _egitim_bas_aciklama, _egitim_kesim_noktalari, _dk_kayit_tablolari, _dk_kilavuz_bloklari, _dk_dogrulanmis_ornekler, _dk_test_parcalari, dil_kartlari_ekle, egitim_verisi_uret, govde, sozluk, yaz, satirlar_of.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/RAGVeriHazirlayici_TAM_SURUM.py`

===================================================================    RAG VERİ HAZIRLAYICI - EMBEDDING, CONTEXT & VECTOR EXPORT =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, tüm analiz sonuçlarını birleştirerek RAG (Retrieval-Augmented Generation) ve LLM sistemleri için optimize edilmiş veri hazırlar:      - Tüm Analiz Sonuçlarını Birleştirme     - Embedding için Metin Normalizasyonu     - Context Window Optimizasyonu     - JSON/JSONL Export     - Chunking ve Batching (YENİ)     - Metadata Zenginleştirme (YENİ)     - Vektör Database Hazırlığı (YENİ)     - Sorgu Optimizasyonu (YENİ)     - RAG Pipeline Konfigürasyonu (YENİ)  NOT: Bu modül, StatikAnalizor, DavranissalAnalizor, CLIAnalizor, TopolojikAnalizor, KaliteAnalizor ve GuvenlikAnalizor çıktılarını kullanır.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: rag_verisi_hazirla, _load_all_analysis, _build_rag_data, _parse_static_analysis, _add_behavioral_data, _add_cli_data, _add_topological_data, _add_quality_data, _add_security_data, _generate_embeddings, _create_embedding_text, _get_function_context, _optimize_context_windows, _module_to_text, _enrich_metadata, _export_data, _generate_pipeline_config, _collect_recommendations, _calculate_statistics, _create_summary, _extract_section, _parse_list.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/RaporBirlestirici.py`

===================================================================    RAPOR BİRLEŞTİRİCİ - TÜM ANALİZ RAPORLARINI BİRLEŞTİRİR =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, tüm analiz modüllerinin çıktılarını tek bir kapsamlı rapor altında birleştirir ve çeşitli formatlarda sunar.  Özellikler:     - Tüm raporları tek bir HTML sayfasında birleştirme     - PDF export (opsiyonel)     - Dashboard görselleştirme     - Özet istatistikler     - Modül bazlı detaylı görünüm     - Filtreleme ve arama     - Responsive tasarım  Kullanım:     python RaporBirlestirici.py --dir <target_dir> --format html

```text
parser.add_argument('--dir', '-d', type=str, default='.', help='Analiz çıktılarının bulunduğu dizin')
parser.add_argument('--format', '-f', type=str, default='html', choices=['html', 'md', 'all'], help='Rapor formatı')
parser.add_argument('--output', '-o', type=str, default=None, help='Çıktı dosyası adı')
```
Rutinler: main, __init__, _verileri_yukle, _modulleri_cikar, _istatistikleri_hesapla, html_rapor_olustur, _html_header, _html_ozet_kartlari, _html_istatistikler, _html_modul_listesi, _html_guvenlik, _html_kalite, _html_kalite_metrikleri, _html_cli, _html_cli_oneriler, _html_topolojik, _html_saglik_skoru, _html_footer, md_rapor_olustur, rapor_kaydet.
Çağrı/yol başvuruları: RaporBirlestirici.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/StatikAnalizator.py`

===================================================================    STATİK ANALİZÖR - SEMBOL TABLOSU & BAĞIMLILIK GRAFİĞİ =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) kaynak kodlarını analiz ederek:     - Sembol tablosu (functions, subs, types, declares, globals, locals)     - Include bağımlılık grafiği     - Scope Shadowing (gölgeleme) analizi     - Call graph (çağrı grafiği)     - State read/write analizi     - Type coupling analizi     - Error handling gates analizi     - Layer skorlama ve sınıflandırma  çıktılarını üretir.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: statik_analiz_yap, _first_pass_structural_analysis, _second_pass_deep_analysis, _build_reverse_graph, _calculate_layer_scores, _analyze_shadowing, _write_dependency_graph, _write_master_report, _create_module_report, _create_summary, get_all, get_all_descendants, get_all_ancestors, get_all_descendants, get_all_ancestors.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/TestModulu.py`

===================================================================    TEST MODÜLÜ - TÜM ANALİZ MODÜLLERİNİN TEST EDİLMESİ =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, tüm analiz modüllerini test etmek için kullanılır.  Özellikler:     - Unit test (Birim test)     - Entegrasyon testi     - Performans testi     - Mock veri oluşturma     - Test raporu oluşturma     - Hata yakalama ve raporlama  Kullanım:     python TestModulu.py --module all     python TestModulu.py --module statik     python TestModulu.py --module davranissal --verbose

```text
parser.add_argument('--module', '-m', type=str, default='all', help='Test edilecek modül (statik, davranissal, cli, topolojik, kalite, guvenlik, rag, entegrasyon, all)')
parser.add_argument('--verbose', '-v', action='store_true', help='Detaylı çıktı')
parser.add_argument('--list', '-l', action='store_true', help='Mevcut modülleri listele')
```
Rutinler: main, __init__, add_pass, add_fail, add_error, add_skip, total, success_rate, to_dict, __init__, _setup_test_env, _cleanup_test_env, _assert_equal, _assert_true, _assert_contains, _assert_greater, test_statik_analizor, test_davranissal_analizor, test_cli_analizor, test_topolojik_analizor, test_kalite_analizor, test_guvenlik_analizor, test_rag_veri_hazirlayici, test_entegrasyon, calistir, _rapor_olustur.
Çağrı/yol başvuruları: TestModulu.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/TopolojikAnalizor.py`

===================================================================    TOPOLOJİK ANALİZÖR - SCC, LAYER & MERKEZ NOKTA ANALİZİ =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, FreeBasic (.fbs) projelerinin mimari topolojisini analiz eder:      - Tarjan SCC (Strongly Connected Components) - Döngüsel bağımlılıklar     - Topolojik Derinlik Hesaplama (Layer analizi)     - Fan-In / Fan-Out Analizi     - Kritik Merkez Noktaları (Risk analizi)     - Modül Etki Alanı Analizi (YENİ)     - Bağımlılık Zinciri Optimizasyonu (YENİ)     - Paralel Derleme Önerileri (YENİ)  NOT: Bu modül, StatikAnalizor'un çıktısı olan harita_zincir.txt dosyasını kullanır. Paketleyici3.1 önce StatikAnalizor'u çalıştırmalıdır.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: topolojik_analiz_yap, _verileri_yukle, _tarjan_scc, _topolojik_derinlik_hesapla, _layer_grupla, _fan_analizi, _kategori_belirle, _kritik_merkezler, _etki_alani_analizi, _paralel_derleme_sirasi, _write_topolojik_report, _calculate_health_score, _create_summary, strong_connect, get_depth, get_all_descendants, get_all_ancestors.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/Moduller/YamaMotoru.py`

===================================================================    YAMA MOTORU - KOD DEĞİŞİKLİKLERİNİ GÜVENLİ UYGULAMA =================================================================== Mimar: Zühtü Mete Dinler & Gemini PRO Sürüm: 3.1  Bu modül, LLM tarafından oluşturulan kod değişikliklerini güvenli bir  şekilde uygulamak, geri almak ve yönetmek için tasarlanmıştır.  Özellikler:     - Garantili LIFO Geri Alma (Rollback)     - Atomik İşlem (Tüm emirler başarılı olmalı)     - $.i.$ Esnekliği (Değişken satır aralığı)     - Hafıza Yeteneği (ayarlar.json)     - Geliştirilmiş Loglama  Kullanım:     1) LLM'den gelen kod değişikliklerini emir.txt'ye yapıştırın     2) Programı çalıştırın     3) Geri alma seçenekleri ile hatalı değişiklikleri geri alın

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: main, __init__, _klasorleri_hazirla, _oturum_bilgilerini_yukle, _ayarlari_yukle, _ayarlari_kaydet, _log_yaz, _kaynak_dosya_bul, _satirlara_ayir, _eslesme_kontrolu, geri_al, emirleri_isles, calistir, _geri_alma_menusu.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/OllamaAsistan.py`

Ollama Ayarları Yalnızca bu uzantılara sahip dosyaları okur (Büyük binary dosyaların okunmasını engeller)

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: main, __init__, dosya_ekle, klasor_ekle, baglami_goster, baglami_temizle, ollama_sor, harita_ekle.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/paketleyici3.py`

paketleyici3.py — ADI KORUNUR; HER ŞEYİ Moduller\paketleyici31.py (tüm sistemin orkestratörü) yapar. Eski anahtarlar çevrilir: -d, -s, -o, -h aynen; -m <source|cwd|script|custom> (eski çıkış modu) YOK SAYILIR çünkü sistemin tek dosya klasörü vardır (uxb\tekdosyaklsoru); -m <liste> (analiz listesi) aynen geçer. Analiz anahtarı verilmezse eskisi gibi statik + davranışsal analiz de yapılır (-S -D). Yeni anahtarlar için: python paketleyici3.py -h

```text
positional: sys.argv[i]
positional: sys.argv[i + 1]
positional: sys.argv[i + 1]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: Moduller\\paketleyici31.py, paketleyici3.py, paketleyici31.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/paketleyici3_01.py`

paketleyici3_01.py — paketleyici3.py ile AYNI programdır (eskiden yalnız yardım metnindeki ad farklıydı). Adı korunur.

```text
positional: sys.argv[1:]
```
Rutinler: üst düzey komutlar.
Çağrı/yol başvuruları: paketleyici3.py, paketleyici3_01.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_ajan_paketi.py`

UXBc ajan paketi kurucusu (Claude ve Codex için "tekdosya" düşük-token paketi).  Girdi : en son harita envanteri (symbol_inventory_full.json) + amaç önbelleği (uxb_purpose_fill.py) Çıktı : ajan_paketi/  -> OKU_BENI.md, kapsam.md, rutinler.tsv, modul_dizini.tsv,                          moduller/M*.md (boyut sınırlı paketler), tipler/T*.md  Amaç cümlelerinin kaynağı her satırda etiketlenir:   [yorum]      kaynak kodda rutinin hemen üstündeki yorum satırı (doğruluğu garanti değil)   [llm]        yerel modelin taslağı (DOĞRULANMADI; kullanmadan önce kaynağı oku)   [tanimdan:x] prototipin (declare) adı aynı olan tanımdan miras aldığı amaç  Örnek:   python tools\uxb_ajan_paketi.py   python tools\uxb_ajan_paketi.py --size 48

```text
ap.add_argument('--out', default=str(V4 / 'ajan_paketi'))
ap.add_argument('--size', type=int, default=64, help='Modül/tip paketlerinin hedef üst sınırı (KB).')
ap.add_argument('--cache', default=str(pf.DEFAULT_CACHE))
```
Rutinler: load_layer_rules, layer_of, tsv, group_chunks, slug, cached_purpose, main, latest_by_file.
Çağrı/yol başvuruları: scripts\\40_amac_uret.bat, scripts\\41_ajan_paketi_yenile.bat, scripts\\42_harita_doldur.bat, tools\\uxb_ajan_paketi.py, uxb_gemini_fill.py, uxb_purpose_fill.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_chroma_index.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: CHROMADB INDEX Kaynak dosyaları okur, make_chunks ile parçalara böler, Ollama embedding üretir, ChromaDB PersistentClient ile index/chroma_db altına kalıcı olarak yazar. ids/docs/metas listeleri Chroma upsert işlemine gider. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--rebuild', action='store_true', help='Eski revizyon korunarak yeniden vektörleştirir.')
ap.add_argument('--max-chunks', type=int, default=0)
```
Rutinler: batched, get_or_create_collection, load_old_manifest, build_index, main.
Çağrı/yol başvuruları: scripts\\install_requirements.bat.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_chroma_search.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: SEMANTIC SEARCH Soru embedding'e çevrilir, ChromaDB'de benzer chunklar aranır. Dönen sonuçta source=file:line, layer, score, text ve metadata alanları bulunur. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--top-k', type=int, default=None)
```
Rutinler: chroma_search, main, authority.
Çağrı/yol başvuruları: scripts\01_indexle.bat, scripts\\install_requirements.bat.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_collect_sources.ps1`

Bu dosya config.json icindeki collector_profiles bolumunu kullanir. Hedef: istedigin klasorden istedigin dosya tiplerini kaynaklar/ altina guvenli kopyalamak.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: Read-JsonFile, To-Array, Show-Profiles, Ask-YesNo.
Çağrı/yol başvuruları: cmd.exe, scripts\01_indexle.bat.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_common.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: ORTAK ALT YAPI Bu modül config okuma, dosya tarama, dosya okuma, chunk üretme ve katman tahmini gibi bütün araçların ortak kullandığı fonksiyonları içerir. cfg: dict; config.json ayarlarıdır. Path: pathlib.Path dosya/klasör yoludur. Chunk sözlüğü: text, line_start, line_end, char_start, char_end alanlarını taşır. =============================================================================

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: load_config, abs_from_root, rel_to_root, ensure_dirs, is_excluded, iter_source_files, read_text_file, sha1_text, detect_language_by_ext, detect_layer, line_number_at_offset, make_chunks, safe_json_dump, now_stamp.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_egitim.py`

uxb_egitim.py — yerel kodlayıcı modeli (Qwen2.5-Coder) uXBasic verisiyle LoRA ile ince ayarlar. CPU'da çalışır.  Veri: uxb\tekdosyaklsoru\egitim\{train,valid}.jsonl  (paketleyici31.py -F ile üretilir). Eğitim ortamı: %USERPROFILE%\.uxb\egitim_venv  (torch-cpu + transformers + peft). Bu betik o ortamın python'uyla çalıştırılır:    %USERPROFILE%\.uxb\egitim_venv\Scripts\python.exe tools\uxb_egitim.py dene            3 adımlık hız ölçümü (adım/sn raporlar)   ...python.exe tools\uxb_egitim.py egit --adim 600   eğitimi başlatır / kaldığı adımdan sürdürür (kontrol noktası her 25 adımda)   ...python.exe tools\uxb_egitim.py degerlendir        valid kümesinde kayıp (loss) ölçer   ...python.exe tools\uxb_egitim.py birlestir          LoRA'yı modele gömer, Ollama'ya 'uxb-coder' olarak kaydeder  Not: CPU eğitimi yavaştır (4 çekirdek dizüstü). Bu yüzden varsayılan model 0.5B; --model ile 1.5B/3B seçilebilir (RAM ve süre artar). Güvenli: çıktılar yalnız <UxbRAG V4>\egitim_cikti altına yazılır; Ollama'daki mevcut modellere dokunulmaz (yeni ad: uxb-coder).

```text
ap.add_argument('komut', choices=['dene', 'egit', 'degerlendir', 'birlestir'])
ap.add_argument('--model', default=VARSAYILAN_MODEL)
ap.add_argument('--ad', default='qwen05_uxb_v1', help='çıktı alt klasörü')
ap.add_argument('--tur', default=VARSAYILAN_TURLER)
ap.add_argument('--ornek', type=int, default=2000, help='en çok örnek (0 = hepsi)')
ap.add_argument('--uzunluk', type=int, default=768)
ap.add_argument('--adim', type=int, default=600)
ap.add_argument('--birikim', type=int, default=8, help='gradyan birikimi (etkin batch)')
ap.add_argument('--lr', type=float, default=0.0002)
ap.add_argument('--is-parcacigi', type=int, default=6)
ap.add_argument('--ollama-adi', default='uxb-coder')
```
Rutinler: veri_yukle, tokenle, model_kur, batch_kayip, egit, degerlendir, birlestir, main.
Çağrı/yol başvuruları: ...python.exe, \\.uxb\\egitim_venv\\Scripts\\python.exe, paketleyici31.py, tools\\Moduller\\paketleyici31.py, tools\\uxb_egitim.py, uxb_egitim.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_emir_izleyici.py`

Emir İzleyici — Opera eklentisinden gelen soruları işle

```text
parser.add_argument('--watch', action='store_true', help='Sürekli izle')
parser.add_argument('--interval', type=int, default=5, help='Kontrol süresi (sn)')
```
Rutinler: __init__, process.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_emir_openclaw.py`

Emir Patch Engine — OpenClaw ile test ve rapor

```text
parser.add_argument('--order-id', required=True)
parser.add_argument('--code', required=True)
```
Rutinler: __init__, test_and_report.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_groq.py`

uXBasic Groq API Client — Ücretsiz, sınırsız LLM erişimi  Groq'un mixtral-8x7b-32768 modeli ücretsiz API sunuyor. Token limitı yok; rate limit dakikada 30 istek.  Kullanım:   python uxb_groq.py --prompt "KOD" --model mixtral-8x7b-32768   python uxb_groq.py --validate purpose_cache.jsonl --output groq_verified.jsonl

```text
parser.add_argument('--prompt', type=str, help='Soru gönder')
parser.add_argument('--model', type=str, default=None, help='Model adı (boşsa GROQ_MODEL ya da varsayılan)')
parser.add_argument('--temperature', type=float, default=0.3)
parser.add_argument('--max-tokens', type=int, default=150)
parser.add_argument('--validate', type=str, help='Amaçları doğrula (input JSONL)')
parser.add_argument('--output', type=str, help='Çıktı dosyası')
parser.add_argument('--status', action='store_true', help='Groq durumunu kontrol et')
```
Rutinler: verify_purposes, main, __init__, _rate_limit, generate, batch_process.
Çağrı/yol başvuruları: uxb_groq.py, uxb_purpose_fill.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_harita_doldur.py`

UXBc harita belgelerini dışarıdaki bir yapay zekâ ile doldurur: Gemini, ChatGPT (OpenAI), Claude (Anthropic), Kimi (Moonshot). Mete'nin kararı (2026-09-27/28): kaynak kod bu amaçla seçilen sağlayıcıya gönderilebilir; anahtarları Mete kendisi girer.  İşler (--is):   amac   Rutinlerin tek cümlelik Türkçe amacı.   modul  Her kaynak dosyası için TEK istekte: 2-4 cümlelik özet + derleme hattındaki rolü + önemli rutinler + haritayı          kullanacak ajanın soracağı 4-6 soru-cevap (SSS).   hepsi  amac -> modul.  Gönderim (her istekte modülün TAMAMI gider; satır numaralı "dosya.txt" metni olarak):   --gonderim modul   (varsayılan) istekte hedef modül(ler)in tam metni. Küçük modüller aynı isteğe birlikte girer.   --gonderim paket   Kaynaklar klasör başına tek txt paketlerine (ajan_paketi/gonderim/*.txt; büyük klasörler ≤300 bin                      karakterlik parçalara) toplanır. Gemini ve Claude'a her parça BİR KERE yüklenir (Files API) ve                      sonraki isteklerde yalnız dosya kimliğiyle anılır; ChatGPT/Kimi'de parça metni istekle gider.   Paketleri yalnız üretmek (başka araç/eklenti ile elle yüklemek için): --paket-uret  Sağlayıcı:   --saglayici gemini|chatgpt|claude|kimi   tek sağlayıcı   --saglayici zincir                       UXB_ZINCIR sırasıyla (varsayılan gemini,gemini2,kimi,chatgpt,claude): biri günlük                                            sınırına ya da anahtar/model hatasına ulaşınca sıradaki kaldığı yerden devam eder. Sonuçlar `ajan_paketi/*_onbellek.jsonl`'a `source=<sağlayıcı>` ile yazılır; ardından: python tools\uxb_ajan_paketi.py  Anahtarlar ve ayarlar: %USERPROFILE%\.uxb\api_anahtarlari.env (proje DIŞINDA). Aynı adlı ortam değişkeni dosyanın önüne geçer. Anahtar URL'ye konmaz, istek başlığında gider.

```text
ap.add_argument('--saglayici', default='', help='gemini | chatgpt | claude | kimi | zincir')
ap.add_argument('--is', dest='is_', choices=['amac', 'modul', 'ek', 'hepsi'], default='hepsi', help='amac = rutin amaçları; modul = dosya özeti + SSS; ek = tip/global/karar tablosu amaçları; hepsi = üçü')
ap.add_argument('--gonderim', choices=['modul', 'paket'], default='modul')
ap.add_argument('--paket-uret', action='store_true', help='Yalnız klasör paketlerini üret (ajan_paketi/gonderim) ve çık.')
ap.add_argument('--model', default='')
ap.add_argument('--rpm', type=float, default=0)
ap.add_argument('--rpd', type=int, default=-1, help='Günlük en fazla istek (0 = sınırsız, -1 = ayar dosyası).')
ap.add_argument('--max-istek', type=int, default=0, help='Bu çalıştırmada sağlayıcı başına en fazla istek.')
ap.add_argument('--max-dakika', type=float, default=0)
ap.add_argument('--path-filter', default='')
ap.add_argument('--parti-rutin', type=int, default=40, help='Bir istekte en fazla rutin (amac).')
ap.add_argument('--parti-karakter', type=int, default=120000, help='Küçük modülleri birleştirirken istek başına üst sınır.')
ap.add_argument('--min-rutin', type=int, default=3)
ap.add_argument('--llm-yenile', type=int, default=1)
ap.add_argument('--dry-run', action='store_true')
```
Rutinler: ayarlari_oku, file_sha, load_jsonl, mimari_ozeti, modul_metni, json_coz, slug, paketleri_uret, gemini_semasi, http_json, cerceve_metni, kopru_baglam_metni, bolumlu_cevabi_coz, dur_mesaji, amac_isleri, modul_isleri, ek_isleri, istemci_kur, main, __init__, bekle, say, __init__, walk, __init__, yukle, sor, _http_sor, _kopru_gonder, _kopru_baglam, _kopru_sor, _claude_sdk, _claude_sor, __init__, hazirla, __init__, hata, basari, yaz.
Çağrı/yol başvuruları: Moduller\KodAnalizor.py, paketleyici31.py, tools\\Moduller\\paketleyici31.py, tools\\uxb_ajan_paketi.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_hybrid_ask.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: ANA HIBRIT RAG HATTI Bu ana komuttur: soru -> reducer -> rg -> Chroma -> merge -> Ollama chat_model. build_context modelin okuyacağı bağlamı hazırlar; ask tüm hattı çalıştırır. latest_hybrid_context.json hata analizi için son bağlamı kaydeder. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--only-context', action='store_true')
```
Rutinler: _short, build_prompt, source_definition_answer, ask_hybrid, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_hybrid_ask_yeni.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: ANA HIBRIT RAG HATTI Bu ana komuttur: soru -> reducer -> rg -> Chroma -> merge -> Ollama chat_model. build_context modelin okuyacağı bağlamı hazırlar; ask tüm hattı çalıştırır. latest_hybrid_context.json hata analizi için son bağlamı kaydeder. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--only-context', action='store_true')
```
Rutinler: _short, build_prompt, ask_hybrid, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_index_status.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: DURUM RAPORU Kaç kaynak dosya var, Chroma klasörü var mı, symbol_index yazılmış mı, config hangi modelleri kullanıyor ve Ollama hangi modelleri görüyor gösterir. =============================================================================

```text
ap.add_argument('--config', default='config.json')
```
Rutinler: main.
Çağrı/yol başvuruları: scripts\\01_indexle.bat, tools\\uxb_chroma_index.py, tools\\uxb_symbol_scan.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_layer_check.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: KATMAN KONTROLU Bir sembol/komut hangi katman dosyalarında geçiyor hızlıca gösterir. Örn CALL API için lexer/parser/MIR/runtime/test bulgularını ayırmaya yarar. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--symbol', required=True)
```
Rutinler: layer_check, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_map/grammar_src/tree-sitter-freebasic-main/bindings/python/tests/test_binding.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: test_can_load_grammar.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_map/grammar_src/tree-sitter-freebasic-main/bindings/python/tree_sitter_freebasic/__init__.py`

FreeBasic grammar for tree-sitter

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: _get_query, __getattr__, __dir__.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_map/grammar_src/tree-sitter-freebasic-main/setup.py`

Açıklama başlığı yok; aşağıdaki giriş ve alt araçları inceleyin.

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: run, get_tag.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_map_lookup.py`

UXBc harita çıktılarını düşük-token biçimde sorgular.  Bu araç büyük JSON envanterlerini LLM'e komple vermek yerine yalnız istenen sembolü veya dil yüzeyi maddesini küçük bir metin çıktısı olarak gösterir.

```text
parser.add_argument('--out', default='', help='Belirli bir harita çıktı dizini. Boşsa latest_summary.json kullanılır.')
sym.add_argument('name')
sym.add_argument('--kind', default='')
sym.add_argument('--contains', action='store_true')
sym.add_argument('--limit', type=int, default=20)
surf.add_argument('name')
surf.add_argument('--category', choices=['keywords', 'preprocessor_commands', 'operators', 'types', 'data_structures', 'builtin_candidates'], default='')
surf.add_argument('--contains', action='store_true')
surf.add_argument('--limit', type=int, default=20)
```
Rutinler: read_json, latest_output_dir, short_purpose, print_symbol, print_surface, print_summary, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_map_system.py`

Etkin UXBc çalışma ağacında mevcut UxbRAG Moduller analizlerini çalıştırır ve az tokenla gezinmek için kompakt yüzey/sembol envanteri üretir.  Bu dosya ince bir orkestratördür: var olan analiz modüllerini yeniden kullanır, derleyici kaynaklarını değiştirmeden tüm çıktıları reports/uxb_map_system altına yazar.

```text
parser.add_argument('--workspace', default=str(WORKSPACE_ROOT))
parser.add_argument('--out', default='')
parser.add_argument('--roots', default=','.join(DEFAULT_ROOTS))
parser.add_argument('--modules', default='statik,topolojik,davranissal,cli,kalite,guvenlik,rag')
parser.add_argument('--max-file-kb', type=int, default=1024)
parser.add_argument('--skip-modules', action='store_true', help='Sadece yüzey/sembol envanteri üretir; analiz modüllerini çalıştırmaz.')
parser.add_argument('--dashboard', action='store_true', help='RaporBirlestirici HTML panosunu da üretir. Büyük projelerde yavaş olabilir.')
parser.add_argument('--full-inventory', action='store_true', help='Tam düz sembol listesini ayrıca symbol_inventory_full.json olarak yazar.')
parser.add_argument('--all-code-symbols', action='store_true', help='Sembol taramasına C/Python/Markdown gibi tüm kod uzantılarını da dahil eder.')
```
Rutinler: rel, read_text, iter_files, make_all_files, prior_comment, parse_params, collect_symbols, make_symbol_lookup, collect_surface, write_markdown, json_dump, compact_surface_counts, compact_module_status, run_existing_modules, write_master_report, main, add_limited.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_merge_results.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: SONUC BIRLESTIRME rg_results ve chroma_results tek listeye alınır. Aynı source tekrar edilmez. İleride layer bonusu, karar/iptal önceliği ve skor ağırlığı buraya eklenir. =============================================================================

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: merge_results.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_model_router.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: MODEL ROUTER Sorunun küçük iş mi ana RAG işi mi olduğunu tahmin eder. Config değiştirmez, sadece öneri verir. Gerçek seçim tools/uxb_model_select.py ile yapılır. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', default='')
ap.add_argument('--task', default='auto')
ap.add_argument('--json', action='store_true')
ap.add_argument('--list-installed', action='store_true')
```
Rutinler: _has_any, choose_model, main.
Çağrı/yol başvuruları: tools/uxb_model_select.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_model_select.py`

-*- coding: utf-8 -*- ============================================================================= UXB HYBRID RAG V4 - MODEL SECIM ARACI ============================================================================= Bu dosya Mete abi'nin "model secimi nerede?" sorusunun calisan cevabidir.  GERCEK MODEL AYARLARI: config.json / embed_model  -> ChromaDB embedding modeli. config.json / chat_model   -> Ana RAG cevap modeli. config.json / small_model  -> Soru indirgeme ve kucuk is modeli.  ONEMLI VERI TIPLERI: cfg      : dict[str, Any]  -> config.json ayarlari. models   : list[str]       -> Ollama'da kurulu model adlari. key      : str             -> degisecek alan: embed_model/chat_model/small_mo

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--show', action='store_true')
ap.add_argument('--set', dest='set_key', choices=['embed_model', 'chat_model', 'small_model'])
ap.add_argument('--value')
```
Rutinler: _clean_config, save_config, show_current, _unique, choose, interactive, set_direct, main.
Çağrı/yol başvuruları: scripts\\01_indexle.bat, scripts\\06_temiz_index.bat, tools\uxb_model_select.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_ollama.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: OLLAMA BAGLANTI KATMANI Bu modül yerel Ollama API ile konuşur. list_models model listesini alır, embed_texts Chroma için vektör üretir, chat_with_model cevap modeli çağırır. Model seçimi config.json içindeki embed_model/chat_model/small_model alanlarıdır. =============================================================================

```text
Parametre bildirimi yok; alt araç/ortam değişkeni kullanımı olabilir.
```
Rutinler: _base, list_models, model_installed, embed_texts, chat_with_model, chat.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_pipeline_runner.py`

UXB Hybrid RAG V4 - Hat Runner  Bu araç tek tek BAT dosyaları yerine ana kullanım hatlarını sırayla çalıştırır. Kaynak toplama hâlâ `scripts/08_kaynak_topla_robocopy.bat` ile yapılır; çünkü kaynak klasörü kullanıcıdan güvenli şekilde sorulmalıdır.

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--hat', required=True, choices=['kurulum', 'index', 'rag', 'context', 'arama', 'legacy', 'tam', 'durum'])
ap.add_argument('--q', default=None, help='Soru / arama cümlesi')
ap.add_argument('--symbol', default=None, help='Katman kontrolünde kullanılacak özel sembol')
ap.add_argument('--legacy-dir', default=None, help='Legacy Paketleyici 3.1 için kaynak klasör')
ap.add_argument('--size', type=int, default=4096, help='Legacy paket boyutu KB')
ap.add_argument('--modules', default='statik,davranissal,cli,topolojik,kalite,guvenlik,rag')
```
Rutinler: root_dir, run_step, py, ask_if_missing, make_log, hat_kurulum, hat_index, hat_rag, hat_arama, hat_context, hat_legacy, hat_tam, main.
Çağrı/yol başvuruları: scripts/08_kaynak_topla_robocopy.bat, sys.exe, tools/Moduller/paketleyici31.py, tools/uxb_chroma_index.py, tools/uxb_chroma_search.py, tools/uxb_hybrid_ask.py, tools/uxb_index_status.py, tools/uxb_layer_check.py, tools/uxb_model_select.py, tools/uxb_question_reducer.py, tools/uxb_rg_search.py, tools/uxb_symbol_scan.py, tools/uxb_workspace_setup.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_purpose_fill.py`

UXBc amaç cümlesi üretici (yerel Ollama, kaldığı yerden devam eder).  Codex'in harita envanterindeki (symbol_inventory.json) FUNCTION/SUB/METHOD kayıtları için, kaynak koddan gövdeyi okuyup yerel modele TEK cümlelik Türkçe amaç yazdırır. Sonuçlar yalnız-ekleme (append-only) JSONL önbelleğine yazılır; kod değişmediyse aynı rutin bir daha üretilmez. Modelin ürettiği cümleler her zaman kaynak="llm" etiketi taşır; kesin gerçek sayılmamalıdır.  Örnek:   python tools\uxb_purpose_fill.py --dry-run   python tools\uxb_purpose_fill.py --limit 50   python tools\uxb_purpose_fill.py --max-minutes 120

```text
ap.add_argument('--model', default=DEFAULT_MODEL)
ap.add_argument('--cache', default=str(DEFAULT_CACHE))
ap.add_argument('--limit', type=int, default=0, help='Bu çalıştırmada en fazla kaç rutin (0 = sınırsız).')
ap.add_argument('--max-minutes', type=float, default=0, help='Bu kadar dakika sonra kendiliğinden dur (0 = sınırsız).')
ap.add_argument('--path-filter', default='', help='Yalnız yolu bu metni içeren dosyalar (örn. uxb/src/parser).')
ap.add_argument('--dry-run', action='store_true', help='Model çağırmadan planı ve öncelik listesini göster.')
```
Rutinler: raise_to_background_priority, usable_comment, load_all_symbols, load_inventory, extract_body, shorten, body_key, load_cache, ask_ollama, clean_answer, is_uncertain, looks_english, main, __init__, lines.
Çağrı/yol başvuruları: tools\\uxb_purpose_fill.py, uxb_map_system.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_query_planner.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: KURAL TABANLI QUERY PLANNER İnsan sorusunu keyword, symbol, layer ve regex_patterns alanlarına çevirir. Bu bölüm LLM değildir; hızlı ve denetlenebilir Python kurallarıdır. Kritik düzeltme: CALL API / CALL DLL / DECLARE LIB gibi birleşik semboller önce yazılır; max_regex kırpması değerli birleşik regexleri dışarı atmaz. =============================================================================

```text
ap.add_argument('--q', required=True)
```
Rutinler: _dedupe, _term_in_question, detect_layers, symbol_variants, regex_for_symbol, extract_symbols, _special_regexes, plan_query.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_question_reducer.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: SORU INDIRGEME rule_reduce önce kesin Python kurallarıyla plan üretir. small_model_reduce isterse small_model kullanarak ek regex/keyword önerisi alır. Küçük model hata verirse sistem durmaz, kurallı planla devam eder. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--use-small', action='store_true', help='Config kapalı olsa bile küçük modeli kullan.')
ap.add_argument('--no-small', action='store_true', help='Küçük modeli kesin kapat.')
```
Rutinler: _uniq, rule_reduce, small_model_reduce, reduce_question, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_rg_search.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: RG / REGEX SEARCH Query planner regex üretir. rg varsa hızlı arama yapılır, yoksa Python regex fallback çalışır. Bu taraf TOKEN_CALL/MIR_CALL gibi birebir sembolleri yakalar. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--top-k', type=int, default=None)
```
Rutinler: _glob_args, fallback_regex_search, run_rg, rg_search_question, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_small_ask.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: KUCUK MODEL ARACI small_model ile kısa özet, regex fikri, soru sadeleştirme gibi küçük işler yapılır. Büyük uXBasic mimari/yama işleri için scripts/02_sor.bat kullanılmalıdır. =============================================================================

```text
ap.add_argument('--config', default='config.json')
ap.add_argument('--q', required=True)
ap.add_argument('--model', default=None)
```
Rutinler: main.
Çağrı/yol başvuruları: scripts/02_sor.bat.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_symbol_scan.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: SYMBOL INDEX Büyük harfli keywordleri, TOKEN_/NODE_/MIR_ sembollerini ve parse_/emit_ fonksiyonlarını tarar. Varsayılan index/symbol_index.json mini sembol atlasıdır. =============================================================================

```text
ap.add_argument('--config', default='config.json')
```
Rutinler: scan_symbols, main.
Çağrı/yol başvuruları: yok.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_token_manager.py`

uxb_token_manager.py — dış model sağlayıcılarının kota ve kullanım durumu (GERÇEK sayaçlardan).  Veri kaynağı: logs\kota_<sağlayıcı>.json — uxb_harita_doldur.py'nin istemcisi (ve onu kullanan uxb_harita_doldur.py --is ek, dis_danis.py) her istekte buraya yazar; yani gösterilen sayılar gerçekten yapılan isteklerdir. Sınırlar %USERPROFILE%\.uxb\api_anahtarlari.env içindeki UXB_<SAĞLAYICI>_RPD / _RPM değerlerinden (yoksa varsayılandan) okunur.  Sayaç yalnız o günün istek sayısını tutar; geçmiş için logs\kullanim_gecmisi.jsonl'e günlük kayıt alınır (`--kaydet`; günlük zincir bunu başta ve sonda çalıştırır). Geçmiş kaydı bugünden başlar; öncesi bilinmiyor. Token: sağlayıcılar günlük sınırı İSTEK sayısıyla koyar; token yalnız dakikalık sınır içindir. `--tahmin` bir metnin yaklaşık girdi tokenını (karakter/3,2 — istemcinin kullandığı tahminle aynı) ve hangi sağlayıcıya sığdığını gösterir.    python tools\uxb_token_manager.py                  durum tablosu (bugün / sınır / kalan / toplam)   python tools\uxb_token_manager.py --kaydet         bugünkü sayaçları geçmişe işle   python tools\uxb_token_manager.py --tahmin dosya   dosyanın yaklaşık token sayısı ve uygun sağlayıcılar   python tools\uxb_token_manager.py --csv cikti.csv  tablo + geçmiş toplamı CSV

```text
ap.add_argument('--kaydet', action='store_true', help='bugünkü sayaçları kullanım geçmişine işle')
ap.add_argument('--tahmin', metavar='DOSYA', help='dosyanın yaklaşık token sayısı ve hangi sağlayıcıya sığdığı')
ap.add_argument('--csv', metavar='DOSYA', help="tabloyu CSV'ye yaz")
```
Rutinler: sinirlar, sayac, gecmis_oku, kaydet, tablo, main.
Çağrı/yol başvuruları: dis_danis.py, tools\\uxb_token_manager.py, uxb_harita_doldur.py, uxb_token_manager.py.

### `../UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_workspace_setup.py`

-*- coding: utf-8 -*- ============================================================================= V4 YORUMLU NOT: CALISMA KLASORLERI kaynaklar/, calisma/, index/, logs/ klasörlerini kurar. Bu script çalışmadan kaynak toplama/indexleme düzenli olmaz. =============================================================================

```text
ap.add_argument('--config', default='config.json')
```
Rutinler: setup.
Çağrı/yol başvuruları: yok.

<!-- UXB_TOOL_CATALOG_END -->


### STRING sahipliği allocator hata denetimi — 4 Kasım 2026

`python tests/native_nul/check_ownership_failure.py --baseline-ref 6b7436e707f001b9651e27e6fd1bbf09aef0358f` üretim STRING store yolunda C++ ayırma hatasını gerçekten enjekte eder; önce/sonra karşılaştırması `reports/bss17_s030/allocation_failure_final.json` içine yazılır. `--gxx`, `--build-dir`, `--output`, `--baseline-ref` seçenekleri vardır. Eski kaynak fixture'ı `tests/native_nul` altında, ikililer belirtilen build dizininde kalır. Runtime ABI denetimi mevcut `tests/native_nul/check_native_span.py --dll <aday.dll> --output <rapor.json>` aracıdır. Tam kullanılan commit ve compiler/runtime kimlikleri `reports/bss17_s030/manifest.json` içindedir; bu dar doğrulama genel S-030 kapanışı değildir.


BSS17/S-722 adayı: `build/compilers/codex34/uxb.exe` + `build/runtime/codex8`. Günlük launcher33/runtime7 olarak korunur. DIM STRING senkron okuma/kopya kabulü için mevcut `tests/turkce_ad/run_tests.py --uxb build/compilers/codex34/uxb.exe --native-runtime-dir build/runtime/codex8 --test-root tests/task_provider_completion/expression_reads --jobs 3 --output <yeni-rapor-dizini>` kullanılır. Önce/sonra ve eski S-160-L kapısı ayrımı: `reports/bss17_s030_next/SONUC.md`.


### S030 frame ömrü ve rapor yaşamı — 5 Kasım

Aday `build/compilers/codex37/uxb.exe`, üretim DLL `build/runtime/codex8`; günlük launcher33/runtime7 korunur. Probe yalnız testbuild'dir: `python tests/task_provider_completion/ownership_cleanup/build_probe.py`. Mevcut ortak koşucu `--test-root tests/task_provider_completion/ownership_cleanup --native-runtime-dir build/runtime/ownership_probe` ile registrydelta ölçer; bu DLL dağıtım için değildir. `tests/string_lifetime/cases.json` ortak koşucu için altı-motor manifestidir; bir legacyS159Lret destekli feature sayılmaz. JSONaraçları: `python tests/diagnostics/run_json_control_byte_tests.py --uxb <compiler> --output <yeni-dizin>` ve `python tests/diagnostics/run_report_lifecycle_tests.py --uxb <compiler> --output <yeni-dizin>`. Dosyalar ezilmez; yeni output gerekir. RUNNING/incomplete başarı değildir; terminalexit/diagnostics esas alınır. Tam kaynak/komut/hash/sınır: reports/bss17_s030_cleanup/SONUC.md ve manifest.json.

STRING hata/iptal odağı (S726): yeni aday build/compilers/codex38/uxb.exe. Aynı ownership_cleanup ve expression_reads paketleri mevcut ortak koşucuyla kullanılır; ölçüm DLL'i yalnız build/runtime/ownership_probe altında test içindir. after38 ve regression38 raporları reports/bss17_s030_expression altında. Tek canlı takip notu kasada CANLI-ILERLEME.md; genel S030 açık. Önceki37 JSON ve geniş test kimlikleri tarihsel kalır; yeniden çalıştırılmış sayılmaz.


### Önceki52 S-030 dizi kabulü — tarihsel kanıt

Son izole aday `build/compilers/codex52/uxb.exe`, üretim runtime `build/runtime/codex12/uxb_runtime.dll`. Üretim runtime bu tur değişmedi. Günlük launcher33/runtime7; aday seçilecekse UXB_EXE ve UXB_NATIVE_RUNTIME_DIR birlikte ayarlanır.

PowerShell: `$env:UXB_EXE = (Resolve-Path build/compilers/codex52/uxb.exe).Path`, `$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path build/runtime/codex12).Path`, sonra `./uxb.cmd help`.

Dizi blok sayacı test DLLi `build/runtime/ownership_probe/frame_blocks13` altındadır; üretime dağıtılmaz. Yeni ölçüm derlemesi için mevcut aracı kullanın: `python tests/task_provider_completion/ownership_cleanup/build_probe.py --build-dir build/runtime/ownership_probe/yeni_benzersiz_blok_olcumu`. Daha önceki kanıt DLLinin üzerine derlemeyin.

Mevcut ortak koşucu örneği: `python tests/turkce_ad/run_tests.py --uxb build/compilers/codex52/uxb.exe --native-runtime-dir build/runtime/ownership_probe/frame_blocks13 --test-root tests/task_provider_completion/frame_array_cleanup --jobs 2 --timeout 90 --output reports/yeni_benzersiz_dizi_omru`.

Özyineleme kökü `tests/task_provider_completion/frame_array_cleanup/recursive`; STRING kökü `tests/task_provider_completion/ownership_cleanup`. Sayaçsız üretim regresyonlarında `--native-runtime-dir build/runtime/codex12` kullanılır. Üretim değer kontrolünü ayırmak için frame_array_cleanup kökünde `--only numeric_values` verilir. Yeni output dizini zorunludur; eski raporlar ezilmez.

Son52: dizi ömrü16/16 (15çalışma+1legacyret), özyineleme2/2, STRING38/38 (34çalışma+4ret), dizi parametresi67/67 ve CLASS-array24/24 karışık kontrol. Aynı değer örneği üretim runtimeıyla altı motorda6/6. Gerçek blok payload sayacı RSS ölçümü değildir. GenelS030 açık. Kanıt `reports/bss17_s030_frame_arrays/SONUC.md` ve `manifest.json`.

Önceki S227 record_return_gate ana model koşucusunda korunur; bu tur o özellikte imalat yapılmadı. Asıl kayıt dönüşü açık, fail-closed kabulü gerçek özellik çalışması sayılmaz. Eski38/49/51 raporları tarihsel kimlikleriyle yerinde kalır.


### Güncel birleşik aday — compiler58/runtime15 (6 Kasım)

Son aday `build/compilers/codex58/uxb.exe` + `build/runtime/codex15`; yeni FINALLY snapshot private ABI nedeniyle eski runtime16/14 ile karıştırmayın. Günlük launcher33/runtime7 korunur. Dönüşüm ve seçili S030 kabulü91/91motorhücresi; geniş S030 kapanışı değildir. Tam sınır, hash ve sonuç `reports/type_conversion_20261106/manifest.json` ve `SON_KANIT.md`; aile açıklaması `docs/control/TIP_DONUSUM_AILELERI_20261106.md`.

```powershell
$env:UXB_EXE = (Resolve-Path build/compilers/codex58/uxb.exe).Path
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path build/runtime/codex15).Path
./uxb.cmd help
```

Ölçüm DLL'si `build/runtime/ownership_probe/s734_lifecycle15` yalnız test içindir. `python tests/s734_snapshot_lifecycle/check_runtime.py --dll build/runtime/codex15/uxb_runtime.dll --output build/yeni_snapshot_abi.json` özel snapshot ömrünü/fatal yolları sınar. `tests/turkce_ad/run_tests.py` aynı runner'dır; yeni output dizini kullanın.

Gece inceleme aracı `tools/maintenance/uxb_night_knowledge.py`: `--stop-hour 8 --paid-cap 8 --max-jobs 2000 --output reports/knowledge_night/20261106`. Kimi/Gemini deneme üst sınırları başarısız istekleri de sayar; aynı gece yeniden başlatmada korunur. Durum `state.json`, hatalar `errors.jsonl`, başarılar `reviews.jsonl`; kurulmuş/başlatılmış olmak başarılı üretim değildir. `python tests/knowledge_pipeline/test_night_knowledge.py` ağ isteği yapmadan6 sınır testi çalıştırır. Taslaklar otoriter tasarım veya çalıştırılmış compiler testi sayılmaz.

### Önceki S-030 tam dar-kapsam kabulü — compiler56/runtime14

Son doğrulanan çift `build/compilers/codex56/uxb.exe` + `build/runtime/codex14`. Günlük launcher33/runtime7 korunur. Son56 sonrası canlı JS VAL(S736) dosyası değişti;56 dondurulmuş kaynak ve test kimliği manifestte ayrıdır.

PowerShell aday kullanımı:
```powershell
$env:UXB_EXE = (Resolve-Path build/compilers/codex56/uxb.exe).Path
$env:UXB_NATIVE_RUNTIME_DIR = (Resolve-Path build/runtime/codex14).Path
./uxb.cmd help
```

İptal kabulü: mevcut `tests/turkce_ad/run_tests.py`, kök `tests/task_provider_completion/s030_handoff`; üretim runtime ile `--only catch_payload cancel_finally cancel_nested_helpers cancel_finally_lock cancel_after_normal_finally cancel_finally_label`. `cancel_finally_owned` yalnız testprobe `build/runtime/ownership_probe/cancel_finally14` ister. Probe çıktısını üretime dağıtmayın. `--output` benzersiz yeni dizin olmalı. Toplam94/94 (89 çalışma+5 eski ret), tam kimlik/komut/sonuç `reports/s030_handoff_20261105/manifest.json`.

MIR JSON hedef doğrulaması: `python tests/task_provider_completion/s030_handoff/check_cancel_metadata.py --uxb build/compilers/codex56/uxb.exe --output reports/yeni_benzersiz_metadata`.

Bekçi Windows kilidi ham byte0 kilididir; iki süreç aynı anda çalışamaz. Uzun ilk taramadan önce `phase=starting` ve PID yazılır. Son başlatma PID25224,8 parça RAG bütçesi; asıl durum `reports/knowledge_watch/state.json`. Önceki eğitim dosyaları rapor ZIP'inde yedeklendi. Eğitim verisi hazırlama, Chroma indeksleme ve GPU/model eğitimi ayrı durumlardır. OpenViking CLI için doğrudan `C:/Users/mete/anaconda3/Lib/site-packages/openviking/bin/ov.exe health` gerçek yanıtı gösterir; shim çıkış0 tek başına sağlık kanıtı değildir.

<!-- UXB_EDUCATION_REFERENCE_BEGIN -->
## Eğitim başvurusunun RAG tarafından okunabilen tam eki

Kaynak: `tekdosyaklsoru/egitim/bulut/KILAVUZ_BULUT_EGITIM.md`. Bu ek aynı belgenin eğitim açıklamalarını canlı docs aramasına açar; ayrı araç kılavuzu değildir.

## 6 Aralık genişletmesi: eğitimde kaynak, karar ve kanıt ayrımı

Bu genişletme önceki belgeyi korur. Çalışan derleyicinin kaynakları `uxb/` altındadır. ZIP, `github_publish`, `UxbRAG/.../kaynaklar` ve eski tek dosya paketleri aktif compiler girdisi değildir. Eğitim veri hazırlığı, RAG vektör indeksleme ve GPU ile model ağırlığı eğitimi üç ayrı işlemdir. Bu başvuru paketi GPU eğitimi yapmaz, kurulu `uxb-coder` modelini değiştirmez.

Öncelik: Mete'nin en yeni açık kararı → `doc/tasarim/UXB_20261201_TASARIM_FINAL_R2` → çelişmeyen destek tasarımları → tarihli uygulama/ölçüm kayıtları. `TEMEL_R1`, `TARIHSEL` ve eski kılavuzlar geçmişi açıklar. Bir belgede “çalışır” yazması yeni compiler için kabul kanıtı değildir. Aktif kaynak bildirimi de tek başına çalışan DLL, doğru ABI veya bütün motorlarda parity kanıtı değildir.

`basvuru.jsonl` satırları `source`, `source_sha256`, `start_line`, `end_line`, `kind`, `authority`, `validation` ve `text` taşır. Bu dosya ham başvuru bilgisidir; hazır pozitif program/SFT veri kümesi değildir. `generated_snapshot_unverified_description` sınıfı eski tek dosya analizidir; model amaçları ve ada dayalı çağrı adayları bu sınıfta taslak kalır. Yeni eğitim yanıtlarında her iddia kaynak/karar/ölçüm türüyle belirtilmelidir.

Paket dosya başına okuma anının tarihli görüntüsüdür; tek atomik compiler/build snapshot değildir. Başka yetkili geliştirme sürerken, okumadan mühürleme kontrolüne kadar değişen kaynaklar `KAPSAM.json/changed_since_read` içinde dışa aktarılan SHA ve kontrol anındaki SHA ile birlikte tutulur. İlgili JSONL satırı `read_snapshot_changed_before_seal` diye işaretlenir. Eski metne yeni hash verilmez; bütün dosyaların en son sürüm olduğu iddia edilmez. Başlangıçta belge indeksi veya araç envanteri zaten bayatsa üretim yine reddedilir.

## 1. Bekçi ve tek dosya üretim sistemi

Tek çıktı kökü `uxb/tekdosyaklsoru`dur. `paketleyici3.py` mevcut kullanıcı girişidir; `tools/Moduller/paketleyici31.py` uygulamaya iletir. Harita ve analiz kaynakta değişiklik yapmadan okur. Ortak rehberdeki PowerShell değişkenleri `$UxB`, `$V4`, `$Config` kurulduktan sonra:

```powershell
python "$V4/tools/paketleyici3.py" -s 2048 -B -H -P -A -j
```

`-s 2048` kaynak paketi başına 2048 KiB sınırı; `-s 0` bütününü tek metin; `-B` kütüphane başına ayrıca paket; `-H` harita; `-P` ajan paketi; `-A` analiz/eğitim hazırlığı; `-j` JSON çıktı seçeneğidir. Tam gerçek seçenek bildirimleri ortak rehberin kaynak CLI dökümündedir. Modüllerin bölünmesi, özel kök ve uzantı seçimi için aynı dökümdeki `-k`, `-d`, `-e` açıklamalarını okuyun; boyut sınırı analiz raporlarının eksiksizliği anlamına gelmez.

`moduller`: kaynak başına metin; `paketler`: birleşik kaynak; `kutuphane_paketleri`: wrapper/header/adaptör grupları; `envanter`: özgün yol ve paket eşlemesi; `kod_analiz`: imza, çağrı, tip, global ve karar tabloları; `haritalar/analiz`: fiziksel/topolojik/davranışsal/CLI/kalite raporları; `rag`: RAG hazırlık çıktısı; `egitim`: ham eğitim, bulut ve bu başvuru. `OKU_BENI.txt`, `SINIR_RAPORU.txt`, SHA manifestleri ve `kod_analiz/saglik.txt` birlikte okunur. Başlıktaki üretim tarihi canlı kaynakla eşitlik garantisi değildir.

Bekçi `tools/maintenance/uxb_knowledge_watch.py` dosyasıdır. `--once` bir tur; `--interval` turlar arası saniye; `--quiet` kaynak değişiminden sonra beklenen sakinlik saniyesi; `--budget` tur başına yeni RAG parça bütçesi; `--skip-mapping` paket/haritayı atlar; `--skip-cloud` Colab veri hazırlığını atlar. Bu iki seçenek varken Bekçi çalışıyor olsa bile kaynak paketi/eğitim verisi kendiliğinden yenilenmez. `--compiler` doğrulanmış compiler yolu; `--compiler-sha256` ve `--compiler-source-fingerprint` birlikte compiler/kaynak kimliği sabitler; `--rag-python` mevcut Chroma veritabanıyla uyumlu Python'ı seçer. Pinler birlikte ve compiler ile verilmelidir.

`--reserve-bytes` disk rezervi, `--mapping-required-bytes`, `--cloud-required-bytes`, `--index-required-bytes` ilgili iş için rezervin üstündeki gerekli boş alan tahminidir; birimleri bayttır. Varsayılan değerler ortak rehberin güncel CLI dökümünde bulunur. Varsayılanları düşürmek disk gereksinimini ortadan kaldırmaz.

```powershell
python tools/maintenance/uxb_knowledge_watch.py --once --skip-mapping --skip-cloud --budget 4
python tools/maintenance/uxb_knowledge_watch.py --interval 60 --quiet 120 --budget 16
Get-Content reports/knowledge_watch/state.json
Get-Content reports/knowledge_watch/rag.log -Tail 20
```

Bu üç komut `uxb/` içindir. Çalışan Bekçi varsa ikinci bir tane başlatılmaz. `state.json` PID'sini süreç komut satırıyla karşılaştırın; yalnız eski PID numarasına güvenmeyin. Gizli arka plan başlatma ve boş turda durdurma komutları ortak rehberdedir. Kaynak paketlerini elle üretirken aynı çıktıya yazan Bekçi ile çakışmayın. `idle` son turun bittiğidir; RAG `partial` ise indeks hâlâ eksiktir. `waiting_for_chat_idle`, `waiting_for_source_quiet`, `waiting_for_disk_space` bekleme nedenini; `failed/error` gerçek arızayı gösterir. Zamanlar UTC, Türkiye UTC+3'tür.

## 2. RAG programları ve kullanımları

Çalışan yerel profil `$V4/config.core.json`dur. `source_roots` canlı metin arama köklerini, `chroma_source_roots` vektörlenecek belgeleri, `symbol_source_roots` sembolleri, `supported_extensions` kabul edilen dosyaları, `exclude_dirs` atlanan dizinleri, `collection_name/chroma_path` koleksiyon ve depoyu, `chat_model/embed_model` cevap ve gömme modellerini seçer. `chroma_python` DB ile uyumlu Python yoludur. Anahtar dosyası ve gizli içerik eğitim paketine konulmaz.

```powershell
python "$V4/tools/uxb_hybrid_ask.py" --config "$Config" --q 'LexerHandleInclude hangi kaynakta tanımlı?'
python "$V4/tools/uxb_hybrid_ask.py" --config "$Config" --q 'R2 dosya rolleri nelerdir?' --only-context
python "$V4/tools/uxb_index_status.py" --config "$Config"
```

`--q` sorudur; `--only-context` cevap modelini çağırmadan kaynak bağlamını gösterir, gömme modeli kullanılabilir. Hibrit hat `uxb_question_reducer/query_planner` → canlı `uxb_rg_search` ve `uxb_chroma_search` → `uxb_merge_results/layer_check` → `uxb_ollama` şeklindedir. `uxb_map_system` harita, `uxb_symbol_scan/map_lookup` sembol arama, `uxb_ajan_paketi` ajan TSV/özetleri, `uxb_harita_doldur/purpose_fill` amaç taslakları, `uxb_token_manager/model_router/model_select` bütçe/model seçimi, `uxb_pipeline_runner` zincir, `uxb_egitim` yerel eğitim işleri içindir. Modül olmak ile doğrudan CLI girişi olmak farklıdır; giriş parametresi yoksa kaynakta çağıran program okunur.

Aktif V4 `tools/` ve `scripts/` altındaki her Python/PowerShell/BAT/CMD için imzalar, seçenekler, varsayılanlar, choices, zorunluluklar ve çağırdığı alt araçlar ortak rehberdeki **Kaynaktan çıkarılan betik ve CLI dökümü** bölümündedir. Python `add_argument` ifadesinde `required=True` zorunlu, `default=` varsayılan, `choices=` kabul edilen değerler, `action='store_true'` değer almayan bayrak, `nargs` adet/isteğe bağlılık, `type` dönüşüm tipidir. PowerShell `[switch]` bayrak, `[string[]]` liste, `ValidateSet` izinli küme, `Mandatory` zorunluluk belirtir. BAT `%1` ilk konumsal argüman, `%*` bütün argümanların iletilmesidir. Dinamik olarak kurulan seçenekler kaynakta ayrıca okunur; dökümün ayrıştırma hataları KAPSAM.json'da saklanır.

İndeksi yenileme komutu `uxb_chroma_index.py --config "$Config" --max-chunks 16`dır; aktif Bekçiyle aynı DB'ye eşzamanlı elle yazmayın. `0` bütçesiz devamdır. Günlük yenileme eski DB'yi silmez. Harita amaçlarını dış servislerle dolduran araçlar yerel indeksleme değildir; ortak rehberde dry-run, istek/kota ve sağlayıcı seçenekleri ayrı açıklanır. `OllamaAsistan.py` gibi etkileşimli programlarda `--help` doğrudan güvenli sayılmaz; üst düzey menü kodu çalışabilir.

OpenViking ayrı depodur. Sağlık/URI/kaynak tarihi doğrulanmadan güncel kaynak sayılmaz. MCP status başarısızsa hata kaydedilir; Chroma/canlı rg çalışması OpenViking başarısı diye sunulmaz. Eski kaynak URI'leri `doc/tasarim/UXB_OPENVIKING_20261118_KANIT/LATEST_RESOURCE.json` içindedir.

## 3. Dil, builtin, operatör, tip, veri yapısı ve kütüphane başvurusu

Tam açıklamalı kullanım metinleri `tools/kitap/kilavuz_v2/sablon/00_baslarken.md`–`24_programlar.md`, `90_ekler.md` ve mevcut `docs/kitaplar` belgelerinden bu pakete alınır. `{{ORNEK:...}}` bir üretici yer tutucusudur; uXBasic sözdizimi değildir. Karşılık gelen gerçek `.uxb` örnekleri `tools/kitap/kilavuz_v2` ve `docs/kitaplar/_ortak/ornekler` altındadır; derleyici örneğinin çalıştırıldığı ayrıca kanıtlanmalıdır.

`DIL_API_KATALOGU.md` her canlı kayıt için kategori/ad, kaynak satırı/SHA, gerçek imza veya kayıt ifadesi ve varsa mevcut kılavuz açıklamasını verir. `typed_builtin` kaydındaki return_type dönüş tipidir; argument_policy argüman sayısı/tür politikası; declared_target_policy bildirilen hedef kapısıdır. `ALL` yazması tüm motorlarda yürütme kanıtı değildir. `statement_dispatch.handler` parser yordamıdır. `library_declaration` namespace ve wrapper imzasıdır; DLL export doğrulaması ayrıca gerekir. Bitiş `acceptance=UNMEASURED` hücreleriyle açıkça ayrılır.

| Konu | Açıklama/syntax için başlangıç |
|---|---|
| Program, DIM/CONST/STATIC, kapsam, atama | V2 03 ve 05; parser_stmt_decl ve semantic kaynakları |
| INTEGER/LONG=I32, LONGINT=I64, signed/unsigned, F32/F64/F80/F128, BOOLEAN, STRING, PTR | V2 04; type_binding; en yeni tip kararları |
| Aritmetik, karşılaştırma, bit/LOGIC16, kısa devre, atama operatörleri | V2 06; R2 korunmuş kararlar; lexer/parser_expr/type_infer |
| IF/SELECT/FOR/WHILE/DO/EACH, EXIT/CONTINUE/RETURN | V2 07–08; parser_stmt_flow; gerçek pozitif/negatif testler |
| LEN/VAL/STR/LEFT/RIGHT/MID/INSTR/ASC/CHR ve sayısal builtinler | V2 09; yerlesik_islevler.csv; type_builtin_registry |
| Dizi/REDIM/PRESERVE, TYPE/UNION/ENUM, LIST/MAP ve kayıtlar | V2 10; layout ve lifecycle kaynakları |
| CLASS/EXTENDS/INTERFACE, SUPER, NEW/DELETE, PROPERTY/MAGIC | V2 11; semantic ve MIR; OOP testleri |
| TRY/CATCH/FINALLY/THROW/ASSERT | V2 12; semantic exception pass ve runtime |
| PRINT/INPUT/OPEN/CLOSE/FREEFILE, konsol/dosya | V2 13; FILE_HANDLE ve hedef sağlayıcısı |
| MEMORY/MemoryRef, VARPTR/SADD/CODEPTR, sahiplik | V2 14; owner/generation/span denetimi |
| TASK/SPAWN/JOIN/CANCEL, TASKGROUP, TASKIN/TASKOUT, LOCK/MUTEX/ATOMIC | V2 15; Model D/S-030/S-146 ve hedef sağlayıcıları |
| INCLUDE/IMPORT/NAMESPACE/USING, LIBTYPE, DLL/FFI | V2 16 ve 19–20; file_type_registry; provider manifestleri |
| Ham %% önişlemci ve kaynak üretimi | V2 17; src/preprocessor; PP unified/effects testleri |
| REM %%META/ATTR/MIR ve fazlar | V2 18; R2 ve güncel preprocess_meta_model; hedef/uygulama ayrımı |
| JS/WASM/native ve araç örnekleri | V2 21–24; gerçek Node/WASM/native yürütme koşucuları |

Sintaks örnekleri (yazım gösterimi; bu belgede yeni çalıştırma iddiası yok): `DIM n AS INTEGER = 3`, `PRINT LEN("abc")`, `MID(s, baslangic[, uzunluk])`, `FUNCTION Ad(x AS INTEGER) AS INTEGER ... END FUNCTION`. Köşeli parantez belge gösteriminde isteğe bağlı kısmı belirtir; programda aynen yazılmaz. Her builtin'in gerçek argüman politikası katalogdan ve ilgili parser/semantic kodundan kontrol edilir. Fonksiyon çağrısında parantez gereği ile deyimlerin yazımı birbirine karıştırılmaz.

Kütüphanelerde `libsx/<ad>` uXBasic yüzü, `include/modules` başlık, `runtime_ext/<ad>` adaptör, `native` ortak runtime, `*.library_type.json` provider/tip sözleşmesidir. Katalog bütün bulunan public bildirimleri namespace ve kaynak imzasıyla verir. Eksik açıklama bulunan fonksiyonlar `KAPSAM.json/library_explanation_gaps` altında görünür; isimden davranış uydurulmaz. Pakette tam wrapper/adaptör kaynakları da bulunduğundan parametre taşınması, dönüş, hata ve sahiplik gerçek gövdeden izlenebilir. Birinci sınıf kütüphane tipi primitive ekleme anlamına gelmez.

## 4. Test koşucuları: komut, parametre, örnek

Aşağıdakiler `uxb/` içinde çalışır. `$Compiler` en son doğrulanmış adayın tam yoludur; eski tarihteki compiler yolu yeni kaynak kimliği sayılmaz.

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/run_all_model_tests.ps1 -Uxb $Compiler -Only numeric_model,preprocessor_unified -ReportPath reports/benim_kosum/ozet.md
pwsh -NoProfile -ExecutionPolicy Bypass -File tests/run_all_model_tests.ps1 -Uxb $Compiler -Only r2_file_types
python tests/support/run_six_engine_parity.py --help
```

Merkez koşucu: `-Uxb` compiler, `-Only` paket listesi, `-Cases` seçilen paketin desteklediği vaka filtresi, `-ReportPath` rapor yolu; `-KeepBuildFolders` geçici build çıktılarını saklar. Varsayılan her paketin kendi koşucusu çalışır; altı motorun hepsi otomatik varsayılmaz. Koşucu çalışmazsa CALISMADI/FAIL'dir. Paket listesi ve her alt koşucunun tam parametreleri ortak araç dökümünde bulunur.

Altı motor koşucusunda `--compiler` ikili, `--suite` pozitif `.uxb` ve `expected/<ad>.txt` dizini, `--out` yeni izole ürün dizini, `--engines` seçilen motorlar, `--only` vaka adları, `--timeout` işlem saniyesidir; gerçek seçenek adetleri/choices dökümden okunur. JS için Node, WASM için Node+wat2wasm gerekir. `UXB_NATIVE_RUNTIME_DIR` native DLL ve import-library çiftini seçer. Bu pozitif koşucu ret fixture'ları için kullanılmaz.

`expected/<ad>.txt` doğru stdout; `.contains.txt` tanı oracle'ı; `_engines.txt` ve `<ad>.engines.txt` hedef seçimidir. Derleme çıkış0 gerçek yürütme değildir. Geçmesi beklenen bir ret testi özelliğin uygulandığını göstermez. Ham stdout/stderr, exit, compiler/runtime/source SHA, hedef, süre, oracle ve başarısız ilk sonuç saklanır. Yeni test kaynakları yalnız `tests/` veya `xtestx/`; rapor klasörüne EXE/DLL kopyalanmaz.

## 5. Yama sistemi, dosyalar ve geri alma

Üç giriş birbirinden ayrılır: `LOCAL_PATCH_AGENT.bat/tools/uxb_local_patch_agent.py` unified diff denetimi; `YamaMotoru.py` etkileşimli emir motoru; `tools/maintenance/Apply-*/Restore-*` mevcut bakım paketleri. Kendi gerçek parametreleri ortak araç dökümündedir. Bir motorun biçimi öbürüne verilmez.

```powershell
python tools/uxb_local_patch_agent.py --root . --patch-file reports/benim_yamam/aday.patch
git apply --check reports/benim_yamam/aday.patch
git apply --reverse --check reports/benim_yamam/aday.patch
```

İlk komut mevcut diff'i model çağırmadan denetler; `--apply` yoksa uygulamaz. `--patch-file` verilmezse konumsal `request`, `--model`, `--ollama`, `--timeout` ile yerel modelden diff istenir. Uygulama `--apply` ile yapılır; `.patch_backup/local_agent_<zaman>` önceki dosyaları, `build/local_patch_agent/candidate.patch` adayı, `applied_<zaman>.patch` uygulanmış diff'i tutar. Kaynak denetimi dilin altı motor kabulü yerine geçmez. Reverse-check yalnız uygulanmış aynı yamada geri alınabilirliği denetler; uygulanmamış yamada başarısız olması doğaldır. Geri alırken araya giren değişiklikleri ezmeyin.

Emir motoru çalışma dizinine göre `emir.txt` girdisi, `emirler/session_log.txt` işlem günlüğü, `history` LIFO geçmişi ve `ayarlar.json` ayarları kullanır. `#M(...fbs)=>#{...}#`, değiştirme/ekleme/silme desenleri kaynakta tanımlıdır; noktalama işaretleri tahmin edilmez, ortak rehber ve motorun kendi yazdığı örneklerden aynen alınır. `YamaMotoru` oluşturucusu klasör/dosya hazırladığı için kılavuz çıkarırken modül import edilmez. Yama önce temiz scratch kopyada check/apply/reverse-check ve içerik eşliğiyle doğrulanır; eski kümülatif kaynak bütün canlı ağacın üstüne kopyalanmaz.

## 6. uXBasic geliştirme kuralları ve unutulmaması gereken bilgiler

Root `AGENTS.md`, varsa ilgili alt AGENTS/CLAUDE, ardından `ai_koordinasyon/DURUM.md`, `SORULAR_CEVAPLAR.md`, `SORUN_TAKIP.md`, `KARAR_VE_GOREV_DEFTERI.md` okunur. Aktif köklerde CLAUDE yoksa vendor/arşiv kopyası proje talimatı sayılmaz. En yeni kullanıcı kararı geçmiş CLAIM kaydını aşabilir; başka çalışan inceleme/test görevinin işi, süreçleri ve çıktıları korunur. Yeni AI ortamı açılmaz.

Dil değişikliği lexer → parser/AST → semantic/type → AST runtime → MIR lowering/pass/verifier → MIR interpreter → native/legacy/JS/WASM → runtime/provider → pozitif/negatif gerçek test → kullanıcı/programcı kılavuzu → eğitim değişiklik notu sırasıyla izlenir. Yeni sentaks/ABI/dil kararı gerektiğinde somut öneri ve gerekçeyle Mete'ye sorulur. Mevcut araç önce okunur, uygun araç genişletilir; aynı iş için her tur yeni kılavuz yazılmaz. Compiler FreeBASIC'tir; gerekli runtime C/C++ olabilir; kullanıcı programıyla uygulama dili karıştırılmaz.

Sorunlar S kimliğiyle kaydedilir; kapanış aynı maddede tarih, aday/hash ve ölçümle yapılır. Başarısız sonuç silinmez. `UNMEASURED`, `ACIK`, `KISMEN`, tarihli PASS ve ürünün bütününün bitmesi farklıdır. S-030, S-135, S-227 ve S-492 gibi açık ana kayıtlar dar bir test geçti diye topluca kapatılmaz. R2 374 hüküm sayısı kabul yüzdesi değildir.

## 7. Colab'a verilecek genişletilmiş başvuru paketi

`uxb/` içinde önce indeks ve envanter güncellenir, ardından başvuru üretilir:

```powershell
python tools/maintenance/uxb_acceptance_inventory.py --tools --rag-tools --output reports/egitim_20261206
python tools/maintenance/uxb_acceptance_inventory.py --output reports/egitim_20261206 --design-root doc/tasarim/UXB_20261201_TASARIM_FINAL_R2
python tools/maintenance/uxb_context_index.py build
python tools/maintenance/uxb_cloud_training.py --reference-only --inventory-dir reports/egitim_20261206 --reference-output tekdosyaklsoru/egitim/basvuru
```

`--reference-only` yeni ek başvuru dışa aktarımıdır; compiler gerektirmez. Diğer eğitim modu eskisi gibi `--compiler` ister. `--reference-output` eğitim klasörü içinde ayrı çıktı kökü, `--inventory-dir` yeni dil/araç envanteridir. Aynı başvuru yeniden üretilirse önceki dosyaları rapor ZIP'inde saklar. `train.jsonl`, `valid.jsonl`, `fim_train.jsonl`, bulut modeli ve adaptörü değiştirmez.

Colab'da `uxbasic_egitim_basvuru.zip` açılır. `SHA256.json` her yükün hash'ini, `source_snapshot.json` özgün kaynakları doğrular. `UXB_EGITIM_BASVURU_TAM.md` önceki kılavuz+API kataloğu+belgeler+araç/kaynak/tek dosya bilgilerini birleştirir. `DIL_API_KATALOGU.md` adla gezilebilir imza listesidir. `KAPSAM.json` sayıları ve eksikleri açıklar. Model amaç taslaklarını veya eski tasarım cümlelerini pozitif çalışan kod yanıtı olarak SFT'ye çevirmeyin; ret testlerini doğru tanı görevine, tasarımı hedef açıklamasına dönüştürün.

JSONL'den öğretim örneği üretirken aynı özgün dosyaya ve aynı yanıta bağlı örnekleri aynı train/valid grubunda tutun. Başvuru metninin tümünü train'e, onun parçasını valid'e koymayın. Nihai kod örneklerini güncel compiler ve desteklenen gerçek motorlarda doğrulayın. Yeniden üretim öncesi/sonrası kaynak SHA eşliği, dosya listesi, paket hash'i ve dışarıda bırakılanlar saklanır. Sonraki GPU eğitiminin veri hash'i, taban model/revizyonu, ayarları, adımları, önce/sonra valid kaybı ve adaptör kimliği ayrıca kaydedilir.

## 8. R2 WSTRING yüzeyi (S-107)

R2 için `WSTRING`, parser yerleşik tip listesi, semantic type binding ve ortak
ABI tablosunda etkinleştirilmiştir. MIR ilk-store tipi, native UTF-8 iterator ve
WASM `CPLEN` runtime’ı da tamamlanmıştır. `wstring_assign` ve `wstring_each`
altı motorun tamamında **12/12 PASS**: `build/reports/r2_wstring_each_final_20261207/`.

## 9. R2 F80 WASM aritmetik sağlayıcı (S-424)

WASM emitter F80/F128 modüllerini erken reddetmez; R2 köprüsü bu değerleri açık
f64 taşıyıcıyla canonical aritmetiğe bağlar. `tests/r2_s424` altı motorun
tamamında **18/18 PASS**. F64 taşıyıcı extended-precision
garantisi değildir; precision ve AST-x64 runtime paketleme kapıları kapanmadan
S-424 tamamlanmış sayılmaz. Kanıt:
`build/reports/r2_s424_final_20261207_v3/`.

## 10. `mtx --out-dir` uyumluluk yolu (S-170)

`uxb mtx --out-dir <kök>` ve `--out-dir=<kök>` biçimleri, canonical
`--out-root` ile aynı output contract/run-id/matrices yapısını kullanır. Beş
surface matrix dosyasının gerçek yazımı R2 CLI paketinde **8/8 PASS**:
`reports/r2_cli_surface_20261207/results.json`.

## 11. Döngü-içi DIM kapsamı (S-171)

`DIM` bildirimi bir döngü gövdesinde her turda aynı AST bildirim düğümünden
yeniden çalıştırılabilir; bu, ayrı bir ikinci DIM bildiriminin duplicate olarak
reddedilmesini bozmaz. Pozitif ve negatif regresyonlar:

```powershell
python tests/r2_s171/run_tests.py (Resolve-Path bin/uxb.exe).Path
```

Gerçek AST, MIR, MIR-x64, AST-x64, JS ve WASM yürütmeleri ile negatif duplicate
kapısı **7/7 PASS** olmalıdır. Kanıt:
`reports/r2_s171_20261207/results.json`.

## 12. R2 dosya türü ve header policy kabulü

R2 uzantı/göç ve header gövde politikası için:

```powershell
python tests/r2_file_types/run_tests.py --compiler (Resolve-Path bin/uxb.exe).Path --out reports/r2_file_types_20261207
python tests/r2_header_policy/run_tests.py --compiler (Resolve-Path bin/uxb.exe).Path --out reports/r2_header_policy_20261207
```

Beklenen sonuçlar sırasıyla **212/212** ve **156/156 PASS** olmalıdır. Bu
paketler `.uxcli`, `.uxbh/.uxh`, `.bas/.uxb`, INCLUDE/raw INCLUDE retleri ve
`--preprocessed-out` uzantılarını gerçek motor yürütmeleriyle denetler.

## 13. R2-D035 ROUND çekirdeği

Varsayılan `ROUND(x)` ties-to-even olarak doğrulanır:

```powershell
python tests/support/run_six_engine_parity.py --compiler (Resolve-Path bin/uxb.exe).Path --suite tests/r2_round --out reports/r2_round_20261207c --engines AST MIR MIR-x64 AST-x64 JS WASM --only round
```

`ROUND(x,kip)` için EVEN/AWAY/TRUNC/FLOOR/CEIL kipleri ve giriş sayısal türünü
koruyan sonuç altı yolda çalışır. Güncel kip parity ölçümü
`reports/r2_round_all_20261207i/` altında **12/12 PASS**'tır (iki pozitif fixture,
altı motor). AST-x64 yolu da
aynı inline SSE2 çekirdeğini kullanır.
Negatif tip kapısı ayrıca `uxb run tests/r2_round_negative/negative_text.uxb` ile rc=1
ve `ROUND takes a number, not text` tanısını vermelidir.

<!-- UXB_EDUCATION_REFERENCE_END -->

## S-459/S-460 mixed STRING-sayı kapısı

Karışık STRING ve sayısal operandlar ortak semantic marker üzerinden
`UXB_MIXED_STRING_NUMERIC` olarak reddedilir; structured tanı ile terminal tanısı
aynı kodu taşır. Native parse-family çağrıları için runtime DLL import library'si
`bin/libuxb_runtime.dll.a` ile eşitlenir. Kabul koşusu:

```powershell
powershell -NoProfile -File tests/run_all_model_tests.ps1 -Uxb .\bin\uxb.exe -Only s459_mixed_numeric_string -ReportPath reports/s459_closed.md
```

Beklenen sonuç **29/29 PASS** olmalıdır.
y
### 2026-12-07 R2 notu — indexed STRING `+=` ve AST-x64 exception kapısı

İndeksli `STRING +=` için MIR metadata STRING taşıyıcısını korumalı; JS/WASM emitter sayısal I64 varsayımına düşmemelidir. `task_argument_sync` içindeki `index_once` altı motor çıktısı `6,0,1,21` olmalıdır. AST-x64 süreç-genel exception state nedeniyle cross-routine THROW/TRY biçimini yanlış çalıştırmamalı; `S-160-L` ile açıkça reddetmeli ve MIR tabanlı native x64 yoluna yönlendirmelidir.
### 2026-12-07 S-160-L kapanış düzeltmesi

Eski fail-closed açıklaması tarihsel nottur. Güncel AST-x64 compiler cross-routine THROW/TRY'ı aktif TRY hedefi ve STRING çağrı-yuvası unwinding'i ile çalıştırır. Probe ölçümleri: frame 16/16, ownership 38/38, expression-return-finally 6/6 PASS.
### 2026-12-07 S-135 snapshot cleanup

Canonical MIR array `FOR EACH` snapshot'ı ortak normal/BREAK çıkışında `LISTCLEAR` ile temizlenir. Kabul: `r2_each_static` 12/12, `iterators` 44/44. Erken çıkış owner-unwind'i ayrıca açık kabul alanıdır.
### 2026-12-07 S-135 RETURN unwind

Array `FOR EACH` snapshot handle'ı MIR loop context'e kaydedilir ve RETURN geçişinde temizlenir. `r2_each_static` sonucu 18/18 PASS; THROW/CANCEL erken çıkışları ayrıca ölçülmelidir.
### 2026-12-07 S-135 THROW unwind

Array `FOR EACH` snapshot'ları, THROW loop dışına çıktığında temizlenir; loop içi TRY yakalamasında korunur. `r2_each_static`: 24/24 PASS. CANCEL ve collection-provider erken çıkışları ayrıca doğrulanmalıdır.

### 2026-12-07 S-135 collection snapshot owner unwind

Canonical MIR LIST/DICT/SET `FOR EACH` snapshot'ları provider clear işlemiyle normal/BREAK, RETURN ve loop-dışı THROW çıkışlarına bağlandı (`LISTCLEAR`, `DICTCLEAR`, `SETCLEAR`). `FOR EACH STATIC` ve `DO EACH` snapshot üretmez. `build_64.ps1 -Force` exit 0; `r2_each_static` 24/24, `tests/iterators` 44/44 PASS. CANCEL ve tam lifecycle kapanışı ayrıca ele alınmalıdır.

### 2026-12-07 S-135 collection THROW provider düzeltmesi

### 2026-12-07 S-085 WASM i64 export BigInt taşıyıcısı

WASM JS bridge'de `wasmExport` artık i64/u64 dönüşlerini `Number(r)` ile daraltmadan BigInt olarak döndürür; mevcut i64 parametre `toI64` yolu korunur. `build_64.ps1 -Force` exit 0 ve `tests/wasm_types` **138/138 PASS**. `wasm_model` 56/57; tek `neg_byref_refused` düşüşü mevcut oracle uyuşmazlığıdır. S-085'in kalan FFI/ABI kapsamı açık.

MIR THROW unwind’inde DICT/SET snapshot'larının yanlışlıkla `LISTCLEAR` ile temizlenmesi düzeltildi; loop context provider clear metadata'sı tüketiliyor. Collection RETURN/THROW fixture'ları eklendi. Güncel build exit 0 ve `tests/iterators` matrisi **68/68 PASS**. CANCEL ve tam lifecycle kapanışı ayrıca ele alınmalıdır.

## 14. CLI R2, validate-all kapısı ve `tests/validation` (2026-12-11, Claude)

**CLI R2.** Tasarım ve uygulama durumu: `doc/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md` (§10). Kısa seçenekler `-o -J -e -x -T -s -I -D -L -R -j -q -d -t -h -v`. Her fiilin `-o`/`-J` hedefini görmek için `uxb info --routes`, kayıt dökümü için `uxb hlp --all` ya da `uxb info --options --json`.

```powershell
pwsh -NoProfile -File tests/cli_redesign/run_cli_redesign_tests.ps1 -Uxb $Compiler            # 75 durum (50 olumlu, 25 olumsuz)
pwsh -NoProfile -File tests/cli_redesign/run_cli_redesign_tests.ps1 -Uxb $Compiler -SkipNative
pwsh -NoProfile -File tests/cli_flags/run_cli_flag_tests.ps1 -Uxb $Compiler
```

**validate-all kapısı.** `uxb gate [-J rapor.json] [--validate-all-fail-fast]`. Derleyici betiği `tool_py\tools\Stools\run_validate_all_gate.ps1` olarak arar; yedek olarak `tool_py\tools\` ve `tools\` altında da bakar. Betik doğrudan da çalışır:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tool_py\tools\Stools\run_validate_all_gate.ps1 -OutJson build\json\validate_all\validate_all_gate.json
powershell -NoProfile -ExecutionPolicy Bypass -File tool_py\tools\Stools\run_validate_all_gate.ps1 -SrcRoot <baska_agac>\src -RunId deneme -FailFast
```

Parametreler: `-SrcRoot` (verilmezse `src\main.bas`'ı içeren depo kökü, önce çalışma klasöründen sonra betik klasöründen yukarı doğru aranır; bulunamazsa `UXB_GATE_ROOT_NOT_FOUND`, çıkış 2), `-RunId` (alt rapor klasörü, varsayılan `validate_all`), `-BuildRoot` (varsayılan `<depo>\build`; raporlar `<BuildRoot>\json\<RunId>\` altına), `-OutJson` (özet rapor), `-FailFast` (ilk FAIL'den sonra kalanları atlar), `-SkipBuild`. Herhangi bir alt denetim FAIL verirse özet `status=FAIL` ve çıkış 1 olur (S-751). Alt araçların çıktısı konsolda görünür. 13 alt denetim aynı klasördedir: `lexer_surface_manifest`, `full_surface_lifecycle_matrix`, `uxb_full_surface_coverage_gate`, `include_graph_check`, `no_placeholder_check`, `validation_required_tests_check`, `artifact_schema_check`, `cli_registry_check`, `runtime_handler_existence_check`, `runtime_dummy_services_report`, `mir_x64_required_opcode_gate`, `wasm_surface_matrix`, `classify_sources`.

Denetimlere 2026-12-11'de yapılan düzeltmeler:
- `include_graph_check`: `main.bas` ile birlikte `wrappers/*` girişlerini de kök sayar (S-756).
- `lexer_surface_manifest`: emekli sözcükleri yalnız tırnaklı tam sözcük olarak arar (S-753).
- `no_placeholder_check`: `AUDITED_LINES` listesini kullanır; kayıtlar dosya + birebir satır metni + gerekçe taşır, satır değişirse bulgu yeniden çıkar (S-757).
- `validation_required_tests_check`: yolları depo kökünden çözer, olumsuz testi ve çalıştırıcıyı da ister (S-754).
- `artifact_schema_check` (v2, S-759 seçenek A): kendi yol listesini tutmaz; sözleşmeyi derleyicinin kaynağından okur. Varsayılan çıktı yolları kaynakta `<kök> & "/<yol>"` biçiminde kurulur (`p.artifactRoot & "/frontend/lexer/tokens.json"`, `asmRoot & "/x64/output.asm"`); kökler `<out-root>/<run_id>/{json,asm,obj,exe,dll,web}` (`src/common/artifact_standard.fbs`, `src/main_output_contract_bridge.fbs`). `--mode source` (kapının kullandığı): sözleşme okunabiliyor mu, R2 çekirdeğindeki 41 yolun hepsi tanımlı mı, altı alt kök kuruluyor mu, standart başlık alanları yazılıyor mu. `--mode run --uxb <exe> --sample <ok.uxb> --negative <hata.uxb> [--work <klasör>] [--timeout sn]`: dokuz fiil (`run -e AST`, `run -e MIR`, `cmp`, `bld`, `asm -x AST`, `asm -x BOTH`, `js`, `wat`, `web`) örneği `--out-root` ile derler; tanımlı dosyaların gerçekten üretildiğini ve her `.json`'un okunduğunu, hatalı programın çıkış ≠ 0 ile `error_summary.json` (`status=FAIL`) bıraktığını sınar. Eski sürüm yol metnini kaynakta düz yazı olarak aradığı için birleştirilerek kurulan yolları göremiyor ve hep FAIL veriyordu.
  S-768 (2026-12-11) ile `--mode run` ayrıca: `json/run_manifest.json` dokuz standart başlık alanını (`schema_version, run_id, source_hash, tool_version, layer_name, status, diagnostics_count, started_at, ended_at`) taşıyor mu (`UXB_RUN_MANIFEST_HEADER_MISSING`); durumu olumlu koşuda `PASS`, hatalı programda `FAIL` mi (`UXB_RUN_MANIFEST_STATUS_WRONG`; eskiden derleme hatasında `RUNNING` kalıyordu); öteki her nesne JSON'u kendi biçimini `schema` / `schema_version` / `trace_version` / `ir_version` / `format` alanıyla adlandırıyor mu (`UXB_ARTIFACT_SCHEMA_MISSING`; dizi biçimli `tokens.json`, `lexer_diagnostics.json`, `live/vscode_diagnostics.json` muaf).

Açık kalan: S-758 (yüzey kaydında olmayan 19 sözcük; Codex'in alanı).

**`tests/artifact_contract`.** Artefakt sözleşmesi: üç kaynak durumu (kanonik ağaç PASS; boş ağaç `UXB_ARTIFACT_CONTRACT_NOT_FOUND`; çekirdek yolu eksik ağaç `UXB_ARTIFACT_CORE_PATH_NOT_DECLARED`) ve bir koşu durumu (yukarıdaki dokuz fiil + olumsuz `hata.uxb`). Koşu yaklaşık 2 dakika sürer.

```powershell
pwsh -NoProfile -File tests/artifact_contract/run_artifact_contract_tests.ps1 -Uxb $Compiler [-SkipRun]
```

`diagnostics/error_summary.json` (`--error-summary-json-out`, S-767): her koşuda `all_diagnostics.json` ile birlikte yazılır; şema `uxb.error_summary.v1`, alanlar `status` (PASS/FAIL), `count`, `info_count`, `warning_count`, `error_count`, `fatal_count`, `error_limit`, `error_limit_reached`, `layers[]` (katman başına hata/uyarı sayısı), `first_error` (code, layer, file, line, col, message_tr, message_en).

**`tests/validation`.** Dört gerekli program ve bir olumsuz durum beş yolda koşulur: AST, MIR, eski AST-x64, MIR-x64 (`bld --run`) ve JS (`js` + node).

```powershell
pwsh -NoProfile -File tests/validation/run_validation_tests.ps1 -Uxb $Compiler [-RuntimeDir <klasor>] [-SkipNative] [-SkipJs]
```

`-RuntimeDir`, `bld`'ye `--runtime-dir` olarak geçer; verilmezse derleyicinin klasöründeki `uxb_runtime.dll` kullanılır. 2026-12-11 sonucu (`uxb_claude_cli7`) 21/24. Kalan 3 düşüş BIGINT'te (S-760).

**`tests/r2_contracts` (R2 A12 sözleşmeleri, S-761).** 17 program (6 olumlu, 11 olumsuz) altı yolda koşulur: AST, MIR, eski AST-x64 ve MIR-x64 (`bld --run`), JS (`js` + node), WASM (`wat --emit-wasm` + `tools\wabt\bin\wat2wasm.exe` + `node run_wasm.js`). `wat2wasm` bulunamazsa WASM durumları "atlandı" sayılır ve bir UYARI satırı basılır; sessizce geçmez.

```powershell
pwsh -NoProfile -File tests/r2_contracts/run_tests.ps1 -Uxb $Compiler [-RuntimeDir <klasor>] [-SkipNative] [-SkipJs] [-SkipWasm]
```

Olumlu durumlar çıktıyı satır satır karşılaştırır; olumsuz durumlar sıfırdan farklı çıkış ve adlı tanı ister (`UXB_CONTRACT_REQUIRES: <rutin>: <koşul>`, `UXB_CONTRACT_OLD_SCOPE`, `UXB_CONTRACT_CLAUSE_POSITION` …). Çıkış kodu: hepsi geçerse 0, değilse 1 ve düşenlerin listesi. 2026-12-11 sonucu (`uxb_claude_a12b`) 102/102. Aynı gün `uxb gate`: 10/13 PASS; kalan üç FAIL S-758 (iki denetim) ve S-759.
## Ortak araçlar ve kurallar (2026-12-11)

Bütün yapay zekâlar için kurallar tek belgede: `YAPAY_ZEKA_KURALLARI.md` (kökte; `AGENTS.md` ve `CLAUDE.md` oraya işaret eder). Kim nerede kaldı: `ai_koordinasyon/DEVIR_TESLIM.md`.

### Sürüm (S-770)

Tek kaynak `src/common/uxb_version.fbs` (`UXB_VERSION_MAJOR/MINOR/PATCH`, `UXB_VERSION_TEXT`); kökteki `VERSION.json` aynı değeri ve sürüm geçmişini taşır. `uxb --version` → `uXBasic 0.1.0`; artefakt başlığındaki `tool_version` aynı metin. Kural (SemVer): MAJOR kullanıcı programını bozan değişiklik (R2 kapanışı tam geçene kadar 0), MINOR yeni yetenek, PATCH düzeltme. Canlıya inen her değişiklik sürümü artırır ve `VERSION.json` `gecmis` dizisine kayıt ekler.

```powershell
pwsh -NoProfile -File tests/surum/run_surum_tests.ps1 -Uxb $Compiler
```

Üç kaynağın (fbs, VERSION.json, `--version`) eşitliğini, SemVer biçimini ve geçmişin artan/benzersiz olduğunu denetler; üç olumsuz durumla denetleyicinin bozuk kopyayı reddettiğini sınar (6 denetim).

### Dış araç konumları (S-769)

`config/uxb_araclar.json` (düz JSON: `"nasm"`, `"gcc"`, `"gpp"`, `"wat2wasm"`, `"fbc64"`, `"node"`, `"python"`, `"lua"`, `"swipl"`, `"uxb"` → exe tam yolu; `<ad>_surum` alanları). Derleyici bu dosyayı `UXB_TOOLS_JSON` → `%UXB_HOME%\config` → `<uxb.exe klasörü>\..\config` → `<uxb.exe klasörü>\config` sırasıyla arar (`src/common/uxb_tool_locations.fbs`); kaynakta makineye özgü yol yoktur. Öncelik: komut satırı (`--wat2wasm`, `--assembler`, `--linker` …) ve `UXB_*` ortam değişkenleri > konum dosyası. Dosya bulunamazsa derleyici tahmin yürütmez (bu makinede PATH'teki ilk gcc 32 bittir); `uxb info` hangi dosyanın okunduğunu gösterir. Dosya makineye özgüdür; GitHub'a gönderilmez.

```powershell
pwsh -NoProfile -File tools/uxb_arac_bul.ps1              # bul ve config\uxb_araclar.json yaz
pwsh -NoProfile -File tools/uxb_arac_bul.ps1 -PathEkle    # ayrica kullanici PATH'ine uxb\bin + arac klasorleri, UXB_HOME, UXB_TOOLS_JSON
pwsh -NoProfile -File tools/uxb_arac_bul.ps1 -Denetle     # dosyadaki yollar hala var mi (zorunlu arac eksikse cikis 1)
pwsh -NoProfile -File tools/uxb_arac_bul.ps1 -Derin       # bulunamayanlari sabit disklerde (5 klasor derinligine kadar) ara
```

Arama sırası her araç için: ortam değişkeni, `uxb\tools\…`, bilinen kurulum klasörleri (Program Files, `%LOCALAPPDATA%\Programs`, `C:\msys64\mingw64` …), PATH. gcc/g++ yalnız `-dumpmachine` çıktısı `x86_64` ise kabul edilir; CodeBlocks MinGW, öteki 64 bit MinGW kurulumlarından önce gelir (native derlemenin bugüne kadar kullandığı araç).

### Tek test girişi (S-772)

```powershell
pwsh -NoProfile -File tests/uxb_test.ps1 -KatalogYenile                       # tests/test_katalogu.json + tests/TEST_KATALOGU.md
pwsh -NoProfile -File tests/uxb_test.ps1 -Liste [-Paket 'r2_*'] [-Aralik 1-30]  # secimi goster
pwsh -NoProfile -File tests/uxb_test.ps1 -Uxb <exe> [-Paket 'a,b*'] [-Haric 'x,y*'] [-Aralik 1-20,35] [-Paralel N] [-ZamanSiniri sn] [-Zorla]
```

- Katalog: `tests/` altındaki her klasör, koşucusu (ilk `*.ps1`, `run*` önce), koşucunun exe parametre adı (`-Uxb`/`-Compiler`/`-CompilerPath` — betik kendisi bulur), program ve beklenen-dosya sayısı, açıklama (koşucunun `.SYNOPSIS`'i ya da ilk yorum satırları). 2026-12-11: 227 klasör, 86 koşuculu.
- Paralel: `-Paralel N` (varsayılan çekirdek sayısının yarısı). Terminalde her paketin `[BASLADI]`, `[PASS]/[FAIL]/[ZAMAN_ASIMI]` satırı, süresi, koşucunun özet satırı ve `(i/n, gecen mm:ss)` ilerlemesi görünür.
- Önbellek (varsayılan): aynı exe (SHA256) ve değişmemiş paket dosyaları (ad, boy, tarih; `out` klasörleri hariç) ile daha önce `PASS` vermiş paket yeniden koşulmaz, `[ONBELLEK]` yazılır. `-Zorla` önbelleği yok sayar.
- Tek rapor (zaman damgalı klasör yok): `reports/test_sonuclari.jsonl` (her paket sonucu bir satır: zaman, paket, sonuç, rc, süre, exe, exe_sha256, paket_imza, özet, günlük yolu), `reports/test_son_durum.md` (her paketin son durumu), `reports/test_loglari/<paket>.log` (üzerine yazılır). Çıkış kodu: düşen ya da zaman aşımına uğrayan paket varsa 1.

`tests/kv_kapanis/run_kv_kapanis_tests.ps1` ek seçenekleri (varsayılan davranış değişmedi):

```powershell
pwsh -NoProfile -File tests/kv_kapanis/run_kv_kapanis_tests.ps1 -Uxb <exe> [-Filtre parca] [-Programlar a,b] [-Haric 's540*,s113*'] [-Motorlar AST,MIR,x64,AST-x64,JS,WASM] [-Paralel N]
```

`-Paralel N` programları N ayrı süreçte koşar (her program zaten kendi geçici klasöründe), ilerlemeyi `[i/n] ad (mm:ss)` olarak basar ve PASS/FAIL'leri toplar; `-Motorlar` beklenen motor listesiyle kesişimi koşar (ör. yalnız değişen arka uç).

### Hata kataloğu (S-771)

- Tek katalog: `i18n/hata_katalogu.csv` (UTF-8, BOM yok, `kod;sinif;en;tr`). Derleyici `UXB_HOME\i18n\hata_katalogu.csv` dosyasını kendiliğinden okur. Dosya yoksa kaynağa gömülü asgari katalog kullanılır. `--error-language-file <csv>` aynı biçimde kullanıcı çevirisini üste yükler.
- `uxb info` çıktısında `hata katalogu: <yol> (N kod)` satırı vardır.
- Kaynağa yeni bir tanı kodu (`"UXB_..."`, `"E.dddd"`) eklenince aynı adımda kataloğa satır yazılır. Denetim:

```powershell
python tools/maintenance/uxb_hata_kodlari.py --denetle                          # eksik / yinelenen / bos ceviri varsa rc=1
python tools/maintenance/uxb_hata_kodlari.py --json reports/hata_kodlari.json   # kod -> kaynak yerleri dokumu
pwsh -NoProfile -File tests/hata_katalogu/run_hata_katalogu_tests.ps1 -Uxb <exe>
```

### Kalıcı build klasörü (S-773)

- `--run-id` verilmeyen her `run`/`bld`/`mir`… çağrısı çıktılarını `build\son\` altına yazar. Aynı anda çalışan ikinci derleme `son_2`'ye, üçüncüsü `son_3`'e gider (en çok 64). Yuva, `build\<yuva>.kilit` dosyası paylaşımsız açılarak tutulur; süreç bitince (çökse bile) bırakılır.
- Zaman damgası klasör adında değil belgededir: `build\calisma_gunlugu.tsv` (tarih saat, yuva, kimlik, klasör, komut satırı) ve `run_manifest.json` içindeki `run_id`.
- `--run-id <ad>` verilirse çıktı eskisi gibi `build\<ad>\` altına gider. Test koşucuları "build altındaki en yeni klasör" aramamalı; sabit bir `--run-id` vermeli (örnek: `tests/r2_data_read_restore/run_native_tests.ps1`).
- Test: `pwsh -NoProfile -File tests/kalici_build/run_kalici_build_tests.ps1 -Uxb <exe>` (geçici klasörde koşar).

### Belge özetleri ve haritalar

```powershell
python tools/maintenance/uxb_context_index.py ozet    # docs/BELGE_OZETLERI.md + reports/context_index/summaries.json
```

`docs/BELGE_OZETLERI.md`, `doc/`, `docs/`, `ai_koordinasyon/` ve tasarım belgelerinin her biri için bir paragraf özet ve yol içerir (2026-12-11: 871 benzersiz belge, 619 kopya ayrıldı). Bir konu aranırken önce bu dosyaya bakılır. Kaynak haritası (rutin → dosya:satır) için `uxb-harita` becerisi kullanılır. GitNexus dizini `node tools/maintenance/uxb_gitnexus_index.mjs` ile yenilenir; düz `gitnexus analyze` kullanılmaz.


## Dil köprüleri: Python, Lua, Prolog (S-775, 2026-12-12)

| Kütüphane | uXBasic başlığı | DLL (kaynak → derleme) | Koşucu |
|---|---|---|---|
| uxpython (Python 3 gömülü) | `INCLUDE "include/modules/uxpython.uxbh"` → `libsx/uxpython/uxpython.bas` | `runtime_ext/uxpython/uxpython.c` → `dist/libraries/bin/uxpython.dll` | `compiler/scripts/run_library_uxpython_smoke.ps1` |
| uxlogic (Lua 5.4, SWI-Prolog, bulanık mantık) | `INCLUDE "include/modules/uxlogic.uxbh"` → `libsx/uxlogic/uxlogic.bas` (`uxlogic.` ad alanı) | `runtime_ext/uxlogic/uxlogic.c` → `runtime_ext/uxlogic/build_uxlogic.bat` | `tests/logic_bridges/run_logic_bridges_tests.ps1` |

```powershell
pwsh -NoProfile -File compiler\scripts\run_library_uxpython_smoke.ps1 -SkipBuild -Uxb bin\uxb_claude_a12t.exe
pwsh -NoProfile -File tests\logic_bridges\run_logic_bridges_tests.ps1 -Uxb bin\uxb_claude_a12t.exe [-Motorlar ast,mir,x64]
```

- `run_library_uxpython_smoke.ps1`: `-Uxb` (boşsa `bin\uxb.exe`), `-SkipBuild` (DLL'i yeniden derlemez), `-SkipWebFailClose`. Sınadıkları: AST, MIR, eski AST-x64, MIR-x64 (`bld`) olumlu + olumsuz (`uxpython_bad_json_negative.uxb`), JS'de "UXB host binding missing: DLL" güvenli ret. Raporlar `reports/libraries/tests/uxpython/`.
- `run_logic_bridges_tests.ps1`: `-Uxb`, `-Motorlar` (varsayılan `ast,mir,x64`). Programlar `logic_smoke.uxb` (olumlu) ve `logic_negative.uxb` (bozuk Lua, olmayan dosya); beklenen çıktı `tests/logic_bridges/expected/*.txt`. Her native koşu boş geçici klasörde yapılır.
- `build_uxlogic.bat` derleyiciyi `UXB_GCC` → `UXB_MSYS2_ROOT\ucrt64\bin\gcc.exe` → `C:\msys64` → PATH sırasıyla arar; bu makinede gcc `config/uxb_araclar.json`'daki yoldadır, `UXB_GCC` ile verilir. Lua DLL'i `UXB_LUA_DLL`, PATH ya da `%LOCALAPPDATA%\Programs\Lua\bin\lua54.dll`; Prolog için `swipl` PATH'te ya da `PrologQueryWith(swiplYolu, …)`.
- Her FFI çağrısı `WARN: FFI … REPORT_ONLY decision=deny … deny-not-allowlisted` basar (izin listesi güvenlik turuna bırakıldı); koşucular bu satırları karşılaştırmadan çıkarır.
- Native `bld`, kullanılan DLL'i her derlemede EXE'nin yanına yeniden kopyalar (S-774; önceden yalnız ilk derlemede kopyalanıyor, eski DLL kalıyordu).