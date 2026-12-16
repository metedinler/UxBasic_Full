Mete abi, istediğin yapıya göre **25 katman × 9 test = 225 testlik uXBasic test bankası** hazırladım.

Dosya:

[UXB_25KATMAN_225_TEST_BANKASI_UXR25.zip](sandbox:/mnt/data/UXB_25KATMAN_225_TEST_BANKASI_UXR25.zip)

Paket içinde:

```text
tests/                  225 adet .uxb test dosyası
expected/               Her test için beklenen stdout çıktısı
manifests/
  uxb_25layer_225tests_manifest.csv
  uxb_25layer_output_matrix.csv
  uxb_library_function_test_matrix.csv
tools/
  uxr25.py
  uxr25.bat
  uxr25.ps1
external_snippets/
  add_i32.c
  tiny_vector.cpp
  fast_add.asm
  browser_probe.js
  add_i32.wat
  index_probe.html
  style_probe.css
docs/
  PY_TOOL_SINIFLANDIRMA.txt
  25_KATMAN_TEST_BANKASI_MIMARISI.txt
  COPILOT_UYGULAMA_TALIMATI.txt
  00_TUM_BELGELER_BIRLESIK.txt
README.txt
MANIFEST.json
```

Mevcut Python ekosistemine göre kurdum: `uxb_differential_project_runner.py` zaten AST interpreter, MIR interpreter, x64 AST NASM, MIR x64 NASM ve JSON çıktılarını aynı run klasörüne topluyor; yeni `uxr25.py` bunu merkez alacak şekilde yazıldı.  Var olan run analiz mantığı da AST/MIR uyuşmazlığı, kırılan katman ve özellik özetlerini çıkarıyor; bu yüzden paket ters-runner mantığına uyumlu. 

`uxr25.py` kullanım örnekleri:

```powershell
python tools\uxr25.py --root . --manifest manifests\uxb_25layer_225tests_manifest.csv --quick
```

```powershell
python tools\uxr25.py --root . --ids UXR0101,UXR1408
```

```powershell
python tools\uxr25.py --root . --groups operator_logic,preprocess_meta
```

```powershell
python tools\uxr25.py --root . --layer 14
```

```powershell
python tools\uxr25.py --root . --dry-run --quick
```

Paket şunları kapsıyor:

```text
lexer
preprocessor
parser
AST contract
semantic/type/layout
MIR lower
MIR verify
AST interpreter
MIR interpreter
x64 AST codegen
MIR x64 codegen
x86 codegen
JS transpiler
WAT/WASM backend
browser backend
runtime services
FFI/IMPORT/DECLARE/CALL
memory/PTR/VARPTR/SADD
veri tipleri
ARRAY/LIST/DICT/SET
TYPE/CLASS/INTERFACE
EVENT/PIPE/THREAD/PARALEL/SLOT
math/stats/matrix kütüphaneleri
AI/data/web kütüphaneleri
negative fail-close/release gate
```

Kütüphane fonksiyonları için ayrıca `uxb_library_function_test_matrix.csv` içine **106 fonksiyon/görev satırı** koydum. Bunlar `uxstats`, `uxmatrix`, `uxtensor`, `uxdataframe`, `uxcollections`, `uxgraph`, `uxnn`, `uxllama`, `uxonnx`, `uxhttp`, `uxjson`, `uxregex`, `uxsqlite` ailelerini kapsıyor.

Beklenen değer yapısı hazır:

```text
Her test için:
- .uxb kaynak
- expected stdout
- hangi katmanlarda çalışacağı
- hangi çıktıların beklendiği
- hızlı/full etiketi
- negatif testlerde beklenen diagnostic
```

Mevcut `uxb_expected_runner.py` zaten `--ids`, `--id-range`, `--name-contains`, `--manifest`, `--alias-layer` gibi seçmeli koşu mantığına sahipti; `uxr25.py` aynı seçme fikrini 25 katman test bankasına taşıyor.  Full surface parity için `uxb_keyword_layer_matrix.py` de lexer yüzeyini parser, AST, semantic, MIR, interpreter, x64, JS, WASM, runtime, test ve belge katmanlarında izlemeye çalışıyor; bu test bankası onun pratik test tarafını besleyecek. 

Bu paket doğrudan Copilot’a verilecek çalışma paketi olarak hazır.

Mete abi, Python araçlarını sınıflandırdım ve bunları tek ekosistemde kullanan kısa adlı ana koşucuyu yazdım.

Paket burada:

[UXB_UXR_TERS_RUNNER_EKOSISTEM_PAKETI.zip](sandbox:/mnt/data/UXB_UXR_TERS_RUNNER_EKOSISTEM_PAKETI.zip)

İçindeki yeni ana araç:

```text
tools/uxr.py
```

Kısa adı: **uxr**

Görevi:

```text
uXBasic testlerini seçer,
mevcut differential runner merkezini kullanır,
AST interpreter / MIR interpreter / x64 AST / MIR x64 çıktılarını toplar,
beklenen değerlerle karşılaştırır,
başarı / başarısızlık / hata katmanı / istatistik raporu üretir.
```

Yani istediğin “ters runner” yapısını kurar: yalnız test çalıştırmaz; derleyicinin ürettiği bütün çıktı klasörlerini okuyup **neyin hangi katmanda kırıldığını** gösterir.

## Paket içeriği

```text
tools/
  uxr.py
  uxr.bat
  uxr.ps1

docs/
  PY_TOOL_SINIFLANDIRMA_VE_KALICI_ARACLAR.txt
  TEST_SINIFLANDIRMA_VE_RUNNER_MIMARISI.txt
  UXR_KULLANIM_KILAVUZU.txt
  README_COPILOT_UXR_TALIMATI.txt
  00_TUM_BELGELER_BIRLESIK.txt

manifests/
  uxr_tests_seed.csv

expected/
  t00002.stdout.txt
  t00005.stdout.txt

examples/
  smoke/001_print_dim.uxb
  big_programs/big_surface_quality_report.uxb

freebasic_snippets/
  FREEBASIC_OUTPUT_CONTRACT_SNIPPETS.txt

existing_tools/
  yüklediğin mevcut Python araçlarının kopyaları
```

## Araç sınıflandırması

Kalıcı kullanılacak çekirdek araçlar şunlar:

```text
uxb_differential_project_runner.py
uxb_runs_deep_analyzer.py
uxb_expected_runner.py
uxb_keyword_layer_matrix.py
uxb_release_gate.py
uxb_json_to_js.py
uxb_json_to_wasm.py
uxb_js_transpiler_wasm_backend.py
uxb_cli_pipeline_gate.py
uxr.py
```

Neden böyle seçtim?

`uxb_differential_project_runner.py`, AST interpreter, MIR interpreter, x64 AST NASM, MIR x64 NASM ve JSON çıktılarını aynı run klasöründe topluyor; bu yüzden yeni `uxr.py` bunun üstüne oturuyor. 

`uxb_runs_deep_analyzer.py`, run klasörlerinden katman durumlarını, AST/MIR uyuşmazlıklarını ve kırılan katmanları çıkarıyor; mevcut rapora göre 58 run, 30 benzersiz test ve 14 AST/MIR çıktı uyuşmazlığı görülmüş. 

`uxb_expected_runner.py`, test seçme için zaten `--ids`, `--id-range`, `--name-contains`, `--manifest`, `--alias-layer` gibi hızlı koşu seçeneklerine sahip; `uxr.py` bu fikri daha geniş çıktı karşılaştırmasına taşıyor. 

`uxb_keyword_layer_matrix.py`, lexer yüzeyini parser, AST, semantic, MIR, interpreter, x64, JS, WASM, runtime, test ve belge katmanlarında arıyor; full surface parity için gerekli. 

`uxb_release_gate.py`, workspace guard, gap audit, keyword matrix, expected runner, layer gate gibi kontrolleri topluyor; bu release kapısı olarak kalmalı. 

JS/WASM tarafında `uxb_json_to_js.py`, MIR JSON’u browser JavaScript çalıştırıcısına bağlıyor; `uxb_json_to_wasm.py` ise saf sayısal MIR fonksiyonlarını WAT/WASM manifestine çevirmeyi hedefliyor.  

## UXR hızlı kullanım

Kurulum:

```powershell
copy tools\uxr.py uxb\tools\uxr.py
copy tools\uxr.bat uxb\tools\uxr.bat
copy tools\uxr.ps1 uxb\tools\uxr.ps1
```

Manifest üret:

```powershell
python uxb\tools\uxr.py init --root . --out uxb\tests\expected\uxr_tests.csv
```

Testleri listele:

```powershell
python uxb\tools\uxr.py list --root . --manifest uxb\tests\expected\uxr_tests.csv
```

Hızlı koşu:

```powershell
python uxb\tools\uxr.py run --root . --quick --manifest uxb\tests\expected\uxr_tests.csv
```

Belirli testleri koş:

```powershell
python uxb\tools\uxr.py run --root . --ids 1,7,12
```

Grup koş:

```powershell
python uxb\tools\uxr.py run --root . --groups operator,preprocess
```

Eski run klasörlerini tekrar çalıştırmadan ters analiz et:

```powershell
python uxb\tools\uxr.py reverse --root . --runs uxb\_work\projects\default\runs
```

Çıktılar:

```text
uxb/dist/uxr/uxr_report.md
uxb/dist/uxr/uxr_summary.json
uxb/dist/uxr/uxr_results.csv
uxb/dist/uxr/uxr_layer_details.csv
```

## Test sınıfları

Runner şu ailelere göre çalışacak şekilde tasarlandı:

```text
lexer
preprocess
operator
literal
type
datatype
datastructure
basic
flow
loop
function
oop
memory
file
ffi
library
ast_interpreter
mir_interpreter
js
wasm
wat
x64
browser
negative
big_program
```

Her test için beklenen değer manifestte tutuluyor:

```text
test_id
test_path
group
feature_family
tags
expected_status
expected_stdout
expected_stdout_path
expected_stderr_contains
expected_ast_mir_equal
required_layers
strictness
ignore
notes
```

## Önemli karar

Bu runner şunu yapacak:

```text
Bir test AST’te geçti ama MIR’de farklı çıktı verdiyse PASS saymayacak.
Bir test x64 hedefinde desteklenmiyorsa bunu saklamayacak.
Bir negatif test hata vermesi gerekirken exit 0 dönerse bunu fail sayacak.
Toolchain yoksa bunu gerçek hata gibi değil, TOOLCHAIN_OR_FILE_MISSING olarak yazacak.
```

Böylece artık “çalıştı mı çalışmadı mı” değil, **hangi katmanda ne oldu** görülecek.

Mete abi, istediğin kırık konular için **tek ZIP içinde TXT imalat belgeleri** hazırladım. Her dosyada uXBasic mimari kararına göre neyin hangi katmanda nasıl işleneceği, FreeBasic iskelet kodları, uXBasic sözdizimi, görev/amaç ve test-gate beklentileri var.

Dosya:

[UXB_KIRIK_KATMAN_IMAR_BELGELERI.zip](sandbox:/mnt/data/UXB_KIRIK_KATMAN_IMAR_BELGELERI.zip)

Paket içeriği:

```text
00_OKUMA_SIRASI_VE_ANA_KURAL.txt
00_TUM_BELGELER_BIRLESIK.txt
01_BIG_TYPES_RUNTIME_ZINCIRI.txt
02_PTR_FFI_IMPORT_DECLARE_CALL_ZINCIRI.txt
03_PREPROCESSOR_NEGATIF_FAIL_CLOSE.txt
04_NATIVE_ONLY_JS_WASM_FAIL_CLOSE.txt
05_AST_INTERPRETER_STRING_RUNTIME.txt
06_MIR_INTERPRETER_LOOP_GUARD.txt
07_BUILD_REBUILD_EXE_KILIDI.txt
08_TUM_KATMAN_UYGULAMA_SIRASI.txt
09_TEST_GATE_VE_CIKTI_SOZLESMESI.txt
10_COPILOT_UYGULAMA_TALIMATI.txt
MANIFEST.json
```

Ana karar dosyası gibi okunacak birleşik metin:

[00_TUM_BELGELER_BIRLESIK.txt](sandbox:/mnt/data/uxbasic_kirik_katman_imar_belgeleri/00_TUM_BELGELER_BIRLESIK.txt)

Bu paket Copilot’a şu mantığı dayatmak için yazıldı:

```text
Build kırıkken yeni özellik ekleme.
Her turda bir hata ailesini kapat.
Lexer yüzeyindeki her öğe mimari yaşam döngüsüne bağlanacak.
Çalışmayan hedefte sessiz geçme yok; açık fail-close olacak.
Placeholder, dummy, sahte PASS yasak.
```

Öncelik sırası da belgede net:

```text
1. Build/rebuild exe kilidi
2. AST/type çekirdek kırıkları
3. AST interpreter string crash
4. MIR interpreter loop guard
5. PTR/FFI/IMPORT/DECLARE/CALL zinciri
6. Native-only JS/WASM fail-close
7. BIGI/BIGINT/BIGD/BIGF/BALL zinciri
8. Preprocessor negatif fail-close
9. Full surface parity gate
```
Mete abi, bugünün Copilot ekran yazısını, dünkü/bugünkü ADIM36–ADIM32B–ADIM30 zip raporlarını ve `current.zip` durumunu zaman sırasına koyup inceledim. Copilot ekran yazısında da görüldüğü gibi önce PTR, native-only JS/WASM, preprocessor negatif gate ve PRINT_FILE tarafına müdahale edilmiş; sonra derleme kırığına düşülmüş, ardından tekrar toparlama denenmiş. 

Hazırladığım tam raporlar:

[Copilot bugün-dün karşılaştırma raporu.md](sandbox:/mnt/data/copilot_rapor_zaman_analizi/COPILOT_BUGUN_DUN_KARSILASTIRMA_RAPORU.md)

[Copilot bugün-dün karşılaştırma raporu.txt](sandbox:/mnt/data/copilot_rapor_zaman_analizi/COPILOT_BUGUN_DUN_KARSILASTIRMA_RAPORU.txt)

[timeline gate özeti.csv](sandbox:/mnt/data/copilot_rapor_zaman_analizi/zaman_sirali_gate_ozeti.csv)

[current hata listesi sınıflı.csv](sandbox:/mnt/data/copilot_rapor_zaman_analizi/current_fail_list_classified.csv)

[tüm fail satırları sınıflı.csv](sandbox:/mnt/data/copilot_rapor_zaman_analizi/all_adim36_fail_rows_classified.csv)

Toplu paket:

[copilot_bugun_dun_hata_analizi.zip](sandbox:/mnt/data/copilot_bugun_dun_hata_analizi.zip)

## Kısa hüküm

Dün gece durum çok kötüleşmişti: ADIM36 bir ara **411 fail / 858 eksik çıktı**, sonra **461 fail / 908 eksik çıktı** seviyesine çıkmış. Bu büyük semantic/type ve AST contract regresyonuydu.

Bugün toparlama var: ADIM30 zinciri PASS olmuş, ADIM32B strict en sonunda PASS olmuş, `current.zip` içinde ADIM36 **41 fail / 67 eksik çıktı** seviyesine düşmüş.

Ama en son saatli ADIM36 zipinde `20260601_005936` build yine fail. Bu defa ana sebep kod değil gibi: build log’da wrapper `.exe` için **Permission denied** var. Yani derleyici exe açık/kitli kalmış veya yeniden yazılamamış.

## Dün neydik, bugün ne olduk?

```text
Dün:
Build kırılıyor + semantic/type çöküyor + AST contract kırılıyor.
411–461 fail görülüyor.

Bugün:
ADIM30 PASS.
ADIM32B PASS.
ADIM36 current.zip içinde 41 fail’e düşmüş.
Ama ADIM36 rebuild hâlâ güvenilmez.
```

Yani “mahvolduk” noktasından biraz toparlanmışız. Fakat “bitti” değiliz.

## En son çalışır kanıta göre kalan ana hatalar

`current.zip` içindeki ADIM36 durumuna göre 41 fail şu ailelerde toplanıyor:

| Hata sınıfı            | Sayı | Anlamı                                                                                |
| ---------------------- | ---: | ------------------------------------------------------------------------------------- |
| semantic/type          |   24 | BIGI/BIGINT/BIGD/BIGF/BALL ve PTR/FFI zinciri hâlâ type/semantic tarafında kırılıyor  |
| preprocessor gate      |    5 | ALIAS cycle, ASSERT_META, raw JS, asset escape, WAT import negatifleri exit 0 veriyor |
| negative gate          |    3 | Bilerek hata vermesi gereken bazı testler geçiyor                                     |
| native-only fail-close |    2 | WinAPI/DLL yüzeyi JS/WASM hedefinde düzgün fail-close vermiyor                        |
| string/runtime         |    1 | String fonksiyonları AST interpreter’da çöküyor                                       |
| AST interpreter        |    1 | Döngü örneğinde `unsupported statement kind BINARY`                                   |
| MIR interpreter        |    1 | Döngü örneğinde `execution guard exceeded`                                            |
| file/runtime           |    1 | Açılmamış dosyaya PRINT negatif testi exit 0                                          |
| diğer                  |    3 | RND ve bazı string builtin crash durumları                                            |

## Mimariye yaklaşılıyor mu?

Kısmen yaklaşılıyor.

Yaklaşan yerler:

```text
ADIM30 PASS
ADIM32B PASS
Bazı PTR/native/file/event testlerinde toparlanma
ADIM36 fail sayısının 461’den 41’e düşmesi
```

Uzak veya kırık kalan yerler:

```text
BIGI/BIGINT/BIGD/BIGF/BALL type/runtime zinciri
PTR/STRPTR/BYVAL/BYREF/IMPORT/DECLARE/CALL zinciri
Preprocessor negatif fail-close
Native-only JS/WASM fail-close
AST interpreter string crash
MIR interpreter loop guard
Build/rebuild exe kilidi
```

Net kararım:

```text
Copilot bazı şeyleri toparlamış.
Ama hâlâ full surface parity compiler çizgisinde değiliz.
Lexer yüzeyi = mimari yaşam döngüsü = test kanıtı hedefi kapanmadı.
```

## Bundan sonra sıra

Önce yeni özellik değil, şu sıra:

```text
1. Build/rebuild kilidi çözülmeli.
2. BIGI/BIGINT/BIGD/BIGF/BALL semantic/type/runtime zinciri kapatılmalı.
3. PTR/FFI/import/declare/call zinciri kapatılmalı.
4. Preprocessor negatif gate’ler exit 0 vermemeli.
5. Native-only JS/WASM fail-close kesinleşmeli.
6. AST interpreter string/RND crash düzelmeli.
7. FOR/WHILE/DO AST ve MIR interpreter davranışı düzelmeli.
```

Şu anki gerçek durum: **dünkü büyük yıkımdan daha iyiyiz, ama son rebuild hâlâ güvenilmez ve current ADIM36’da 41 kritik fail var.**

Haklısın Mete abi. Önceki paket **dar kapsamlı ana karar özeti** olmuştu; bütün patch/readme/talimat/plan/gate/contract kararlarını süpürmemişti.

Bu kez **önceki pakete koyduklarımı tekrar koymadan** ek karar bankası hazırladım.

Dosya:

[UXB_EK_YAMA_KARAR_BANKASI_PAKETI.zip](sandbox:/mnt/data/UXB_EK_YAMA_KARAR_BANKASI_PAKETI.zip)

İçinde özellikle şunlar var:

```text
extracted_decision_docs/
  Önceki pakete girmeyen README, TALİMAT, PLAN, CONTRACT, GATE, PATCH, ADIM, MATRIX, REPORT dosyaları

nested_patch_zips/
  uxb(30.05_4).zip ve benzeri paketlerin içindeki gömülü patch zipleri

raw_adim_snapshots/
  Önceki pakette yalnız analizi bulunan ham ADIM snapshot zipleri

manifests/
  Hangi dosya hangi zipten geldi, iç yolu ne, boyutu ne, SHA256 ne

docs/
  BIRLESIK_EK_YAMA_KARAR_DOKUMANLARI.md
  EK_GOMULU_PATCH_ZIP_ENVANTERI.md
  EK_KARAR_HARITASI_KONUYA_GORE.md
```

Sayısal özet:

```text
Çıkarılan ek karar/doküman dosyası: 14.470
Bulunan gömülü zip/patch: 33
Önceki pakette olduğu için tekrar edilmeyen dosya/hash: atlandı
Paket boyutu: yaklaşık 19 MB
```

Bu paket, önceki `UXB_ANA_IMALAT_BILGI_BANKASI_PAKETI.zip` dosyasının **ekidir**. Yani doğru okuma sırası:

```text
1. UXB_ANA_IMALAT_BILGI_BANKASI_PAKETI.zip
2. UXB_EK_YAMA_KARAR_BANKASI_PAKETI.zip
```

Böylece önceki paketteki kitaplar/ana özetler tekrar şişirilmedi; eksik kalan yama kararları, gömülü patch zipleri ve ham kanıt dosyaları ayrı toplandı.
Mete abi, istediğin şekilde **ana imalat bilgi bankası** paketini hazırladım. Yeni kitap gibi yeniden yazmadım; eldeki PCK kitapları, son kaynak zip manifestleri, operatör/logic16 karar paketleri, full-surface parity analizleri, ADIM36/ADIM45 kurtarma raporları ve ana mimari kararları tek pakette topladım.

Ana paket:

[UXB_ANA_IMALAT_BILGI_BANKASI_PAKETI.zip](sandbox:/mnt/data/UXB_ANA_IMALAT_BILGI_BANKASI_PAKETI.zip)

Kaynak zip dosya adı/boyut/SHA ve karşılaştırma manifestleri ayrıca:

[UXB_KAYNAK_ZIP_MANIFESTLERI.zip](sandbox:/mnt/data/UXB_KAYNAK_ZIP_MANIFESTLERI.zip)

Paket içinde ana dosyalar:

```text
README_ANA_IMALAT_BILGI_BANKASI.md
docs/UXB_ANA_IMALAT_KARAR_DEFTERI.md
docs/UXB_FULL_SURFACE_PARITY_YASAM_DONGUSU.md
docs/UXB_DIL_YUZEYI_TOPLU_OZET.md
docs/UXB_IPTAL_RED_KARARLAR.md
docs/UXB_KURTARMA_REGRESYON_GUNLUGU.md
docs/UXB_LLM_EGITIM_VERI_FABRIKASI_NOTU.md
```

Ayrıca içinde şunlar var:

```text
pck_books/        → PCK 1–6, tek kitap, güncel kitap metinleri
patch_decisions/ → operatör, BASIC eşitliği, TRUE/FALSE, Logic16, browser/wasm patch zipleri
analyses/        → full surface parity, NO görev yorumu, ADIM36/45 hata analizi
manifests/       → tüm kaynak zip dosya listeleri, boyut matrisleri, SHA256 kayıtları
evidence_docs/   → yama karar metinlerinden birleştirilmiş kanıt metni
```

Özellikle `docs/UXB_ANA_IMALAT_KARAR_DEFTERI.md` dosyası bundan sonra ana üretim karar defteri gibi kullanılabilir. Orada şunları özellikle sabitledim:

```text
Full Surface Parity hedefi
Lexer yüzeyi = mimari yaşam döngüsü zorunluluğu
= / == BASIC-modern eşitlik kararı
** / ^ / & operatör kararları
TRUE/FALSE ve Logic16 kararları
THREAD / PARALEL / MAGIC kanonik adları
IMPORT yalnız C/CPP/ASM kaynak ekleme kararı
IMPORT DLL/API/LIB reddi
Türkçe CLI seçeneklerinin aktif yüzeyden çıkarılması
Placeholder/dummy/test-output uydurma yasağı
Kütüphane ve LLM eğitim veri fabrikası kararları
```

Kaynak zip manifestlerinde şu dosyalar var:

```text
source_zip_summary.csv
source_file_size_matrix.csv
source_version_delta.csv
src(30.05_1)_file_list.csv
src(30.05_2)_file_list.csv
src(30.05_3)_file_list.csv
src(30.05_4)_file_list.csv
src(30.05_5)_file_list.csv
src(31.05_1)_file_list.csv
src(31.05_2)_file_list.csv
src_file_list.csv
all_available_files_manifest.csv
```

Kısa hüküm:

```text
Bu paket artık “uXBasic nasıl imal edilecek, hangi kararlar geçerli, hangi kararlar reddedildi, hangi yüzeyler kapanacak, hangi dosyalar kanıt sayılacak?” sorularının ana bilgi bankasıdır.
```
Mete abi, haklısın. **Full Surface Parity Compiler** hedefinde kural şu olmalı:

```text
Lexer yüzeyinde görünen her öğenin mimaride yaşam döngüsü olacak.
Lexer coverage %100 ise implementation coverage da %100 hedeflenecek.
```

Ama burada “implementation” sadece her hedefte çalışmak demek değil. Örneğin `CALL(DLL)` browser hedefinde çalışmayabilir; fakat o zaman bile:

```text
lexer tanır
parser node üretir
AST sözleşmesi vardır
semantic karar verir
MIR veya runtime yolu bellidir
backend desteklemiyorsa fail-close döner
test/gate bunu doğrular
kitap/LLM verisinde açıklaması bulunur
```

Yani lexer’da olup mimaride karşılığı olmayan hiçbir öğe kalmamalı.

## Karşılaştırma sonucu

İncelediğim kaynak paketleri:

```text
src(30.05_1).zip
src(30.05_2).zip
src(30.05_3).zip
src(30.05_4).zip
src(30.05_5).zip
src(31.05_1).zip
src.zip
```

Özet:

| Sürüm        | Dosya sayısı | Toplam bayt |
| ------------ | -----------: | ----------: |
| src(30.05_1) |          469 |   3,353,764 |
| src(30.05_2) |          476 |   3,389,213 |
| src(30.05_3) |          476 |   3,401,549 |
| src(30.05_4) |          478 |   3,473,174 |
| src(30.05_5) |          482 |   3,541,903 |
| src(31.05_1) |          485 |   3,714,197 |
| src.zip      |          485 |   3,714,197 |

Önemli bulgu:

```text
src(31.05_1) ile son src.zip içerik olarak aynı görünüyor.
Dosya sayısı: 485
Toplam boyut: 3,714,197 bayt
Değişen dosya: 0
```

Sürüm geçişleri:

| Geçiş             | Eklenen | Silinen | Değişen |
| ----------------- | ------: | ------: | ------: |
| 30.05_1 → 30.05_2 |       7 |       0 |       2 |
| 30.05_2 → 30.05_3 |       0 |       0 |      17 |
| 30.05_3 → 30.05_4 |       2 |       0 |      58 |
| 30.05_4 → 30.05_5 |       4 |       0 |       0 |
| 30.05_5 → 31.05_1 |       3 |       0 |      19 |
| 31.05_1 → src.zip |       0 |       0 |       0 |

## Üretilen dosyalar

Ana Excel matrisi:

[uxbasic_surface_parity_matrix.xlsx](sandbox:/mnt/data/uxbasic_surface_parity_matrix.xlsx)

Toplu analiz paketi:

[uxbasic_full_surface_parity_analysis.zip](sandbox:/mnt/data/uxbasic_full_surface_parity_analysis.zip)

Paket içinde şunlar var:

```text
FULL_SURFACE_PARITY_REPORT.md
FULL_SURFACE_PARITY_REPORT.txt
version_summary.csv
version_delta.csv
file_size_matrix.csv
changed_files_matrix.csv
layer_summary.csv
lexer_surface_proxy.csv
operator_surface_proxy.csv
uxbasic_surface_parity_matrix.xlsx
```

Excel içinde sayfalar:

```text
README
VersionSummary
VersionDelta
LayerSummary
FileSizeMatrix
ChangedFiles
LexerSurfaceProxy
OperatorSurfaceProxy
```

## En önemli sonuç

Son kaynakta lexer keyword tablosundan **196 anahtar öğe** çıkarıldı. Operatör yüzeyi için ayrıca sembollü ve kelime operatörleri tarandı.

Şu eksikler hâlâ kritik görünüyor:

```text
TRUE / FALSE lexer literal değil.
== lexer operatörü olarak eklenmeli.
**= lexer operatörü olarak eklenmeli.
Logic16 ailesi yok:
NAND, NOR, XNOR, IMP, CIMP, NIMP, NCIMP, IDA, IDB, NOTA, NOTB
```

Bu nedenle benim net hükmüm:

```text
Mevcut mimari güçlü.
Ama hedef artık yeni komut eklemek değil.
Hedef: lexer yüzeyindeki her öğeyi tüm mimari yaşam döngüsüne bağlamak.
```

Bundan sonra yapılacak en doğru iş:

```text
1. LexerSurfaceProxy tablosunu gerçek Layer Coverage Gate’e çevirmek.
2. Her lexer öğesi için:
   Lexer / Parser / AST / Semantic / MIR / Interpreter / Runtime / JS / WASM / x64 / Test / Belge
   sütunlarıyla gerçek PASS/FAIL matrisi üretmek.
3. FAIL olan her öğeyi ya implemente etmek ya da fail-close olarak resmi sözleşmeye bağlamak.
```
