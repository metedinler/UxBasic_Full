# uXBasic R2/V2 uygulama yol haritası

Kaynak: 2026-12-10 tarihli `Yapıştırılan metin.txt`, R2 karar/motor matrisi,
D30/BDS sözleşmeleri ve mevcut koordinasyon kanıtları. Sıra, R2 önceliği ve
motorlar arası kapanış ölçümüne göre düzenlenmiştir. Gün sayıları kesin takvim
değil, bağımlılıkları görünür kılan mühendislik tahmin aralıklarıdır.

## Mevcut kapılar

- Iterator yüzeyi: 121/121 PASS (AST, MIR, x64, AST-x64).
- Array bounds yüzeyi: 37/37 PASS.
- S-227 1D nested TYPE array/record-return çekirdeği: pozitif paketlerde geçiyor;
  multidim TYPE array fail-closed.
- `record_return_gate`: 5/12 PASS; record-return ve WASM number16 kapıları açık.
- Runtime deployment: `build/compiler/uxb_runtime.dll` artık runtime derlemesiyle
  otomatik senkronlanıyor.

## Sıralı uygulama planı

### Faz 0 — ölçüm ve temizlik (1–2 gün)

Ek listedeki B1–B3 ve C1–C11 maddelerini `tests/` veya `xtestx/` altında
kalıcı fixture'lara taşımak; eski geçici denemeleri kaynak/sonuç/engine ile
etiketlemek; syntax hatası ile gerçek runtime hatasını ayıran koşucular kurmak.

### Faz 1 — mevcut dil hataları ve sözleşme kapıları (2–4 gün)

- B1: değişken indeksli `ASC(MID(...))` AST/MIR/x64/JS parity.
- B3: `LEN(array)` için açık dizi eleman sayısı sözleşmesi veya tanı.
- C1: `.uxmh`/`.uxbh` include uzantısı kararını tekleştirip tüm library fixture'larını
  güncellemek.
- C6: testsiz dokuz preprocessor yönergesine pozitif/negatif etki testleri (**KAPANDI: 11/11 seçili, 144/144 tam preprocessor etkileri**).

### Faz 2 — R2 veri ve koleksiyon yüzeyi (4–8 gün)

- A2 DATA/READ/RESTORE ve etiketli veri akışı.
- A3 liste/dict veri sabitleri; A5 işlev biçimi önce, metot biçimi sonra.
- A1 RATIONAL LIBTYPE sağlayıcı kapısı, MIR layout ve altı motor kabul testi.
- C3 kütüphane hedef matrisi için önce küçük yürütülebilir dilimler, sonra 46
  kütüphaneye yayılım.

### Faz 3 — kontrol akışı, generic ve görev modeli (5–10 gün)

- A6 MATCH/OPTION/RESULT/WHILE LET.
- A7 TASKSCOPE/ATTACH/ADOPT/OUTCOME.
- A8 YIELD/STREAM ve değer üreten WHILE.
- A12 REQUIRES/ENSURES/INVARIANT/OLD.
- A13 TABLE.

Her özellikte sıra: lexer/parser → semantic contract → canonical MIR →
interpreter → JS/WASM → native x64 → pozitif/negatif/parity ölçümü → kılavuz.

2026-12-11 A1 ilerlemesi: `RATIONAL(n)` ve `RATIONAL(n,d)` kurucuları semantic/type
binding ve canonical MIR/provider katmanına alındı. Sonraki alt sıra: sıfır payda
negatif testi, ardından JS/WASM/native sağlayıcı parity'si; bu halka tamamlanmadan
A1 kapatılmayacak.

2026-12-11 ek kanıt: AST RATIONAL provider kaydı ve AST kesir aritmetiği eklendi;
AST/MIR `rational_mir_ops_value` eşleşmesi sağlandı. Sıradaki zorunlu halka JS,
WASM ve native x64 provider lowering/çalıştırma parity'sidir.

### Faz 4 — sınıf sistemi ve türetimler (4–8 gün)

- A9 PREFER/RENAME/EXCLUDE çoklu kalıtım.
- A10 DERIVE EQ/HASH/CLONE/TOSTRING/JSON.
- A11 UXClazz profilleri.

### Faz 5 — araçlar, FFI ve belge tamamlaması (3–6 gün)

- C2 FFI allowlist ve rapor/deny sözleşmesi.
- C4 AST/x64 performans eşikleri.
- C5 CODEPTR motor kapsamı.
- C7 CLI motor seçimi belgesi ve gerçek seçenek sözleşmesi.
- C8/C9 kaldırılmış sözdizimi izlerinin tüm belgelerden temizlenmesi.
- C10 yardımcı dosyalı preprocessor örnekleri.
- C11 V3 Bölüm 25–26 koşuları.

## Tahmini süre

Mevcut açık listenin tamamı için yaklaşık **19–38 etkin mühendislik günü**
öngörülüyor. Bu, tek bir kesintisiz takvim vaadi değildir; her yeni R2 kararı,
backend parity arızası veya kütüphane sağlayıcısı eksikliği aralığı uzatabilir.
İlk ölçülebilir ara hedef Faz 0–1'in 3–6 etkin gün içinde kapanmasıdır.

## Kapanış ölçütü

Bir madde ancak R2/D30/BDS sözleşmesi, kullanıcı belgesi, pozitif test, negatif
test ve desteklenen motorların gerçek yürütme çıktısı aynı kayıtta bulunduğunda
kapandı sayılır. Güvenlik sertleştirmesi ayrı sonraki fazdır; fail-open davranış
kanıtlanmadan özellik açılmaz.

### 2026-12-10 A2 ara ölçümü

Frontend ve legacy AST runtime dilimi tamamlandı: DATA/READ/RESTORE için parser
AST düğümleri, sıralı veri taşıyıcısı, label restore ve exhausted-read tanısı
ölçüldü. `tests/r2_data_read_restore/run_tests.ps1` pozitif AST çıktısını
`10,20`, exhausted READ negatifini `UXB_DATA_EXHAUSTED` olarak doğruluyor.
Canonical MIR lowering (şimdilik fail-closed), DATA-in-function semantiği ve
JS/WASM/native parity sonraki A2 kapılarıdır; bu nedenle A2 henüz kapanmadı.

2026-12-10 ek kapı: DATA-in-function parser semantic gate ile reddediliyor;
unknown RESTORE label AST runtime tanısı ölçüldü. Parser/runtime negatif
kanıtları tamamlandı, backend parity ve canonical MIR taşıyıcısı açık kaldı.

2026-12-11 A2 MIR ara kapısı: canonical MIR DATA/READ/RESTORE taşıyıcısı gerçek
MIR yürütmede `10,20` çıktısını veriyor; tek/çok-hedef exhausted ve
unknown-label tanıları çalışıyor. Çok-hedefli exhausted READ AV’si tek taşıyıcı
preflight ve doğrudan dispatch ile kapatıldı; JS/WASM/native parity hâlâ açık.

2026-12-11 JS ara kapısı: JS runtime DATA deposu, cursor ve label restore
uygulandı; emitter READ dönüşlerini hedef değişkenlere yazıyor. `jsw` + Node
pozitif `10,20`, exhausted ve unknown-label negatifleri kontrollü hata veriyor.
Native x64 custom CALL emitter ve gerçek WASM yürütmesi sonraki parity kapıları.
### 2026-12-11 A2 native x64 parity
- DATA/READ/RESTORE MIR taşıyıcıları native x64 runtime'a bağlandı.
- `__uxb_rt_data_append`, `__uxb_rt_data_read`, `__uxb_rt_data_restore` std DLL'e eklendi.
- Pozitif native yürütme: `10`, `20`, exit 0. Taşma ve bilinmeyen etiket tanıları runtime exit yolundan veriliyor.
- Kalan doğrulama: native negatif koşuların runner'a kalıcı eklenmesi ve WASM backend ölçümü.
### 2026-12-11 A2 backend gate closure
- Native runner üç vaka için PASS: pozitif `10,20`, exhausted multi-target exit 1, unknown RESTORE exit 1.
- WASM host-call IDs 160/161/162 ve browser bridge DATA stream eklendi.
- WABT `wat2wasm` + Node: pozitif `10,20`, exhausted `UXB_DATA_EXHAUSTED`, unknown `UXB_DATA_LABEL_UNKNOWN` PASS.
- Unlabeled DATA remains separately tracked for emitter-hardening; labeled negative fixture is used for stable cross-backend gate.
- Unlabeled DATA emitter hardening is now measured too: native and WASM multi-target exhaustion fixtures both PASS; A2 DATA backend gate has no known fixture-level gap.
### 2026-12-11 B3 closure
- `LEN(array)` WASM host-handle path corrected with host ID 86; string-op dispatch is reserved for text.
- Static, REDIM and multidimensional WASM cases now run through WABT + Node and PASS.
- `tests/r2_len_array/run_tests.ps1`: AST/MIR/x64/JS/WASM and negative scalar gates PASS; obsolete wat2wasm known-gap branch retained only for machines without WABT.
### 2026-12-11 B1 negative parity closure
- Native `ASC` empty-string path now calls the controlled runtime diagnostic used by AST/MIR.
- `tests/r2_string_edge/run_tests.ps1`: variable `ASC(MID(...))` 3/3 PASS and empty-string negative AST/MIR/x64 PASS.

### 2026-12-16 A1 JS provider progress
- JS `RATIONAL_REFERENCE` provider is registered and embedded runtime supports normalized `FROM_I64`, `FROM_PAIR`, arithmetic and comparisons.
- `run_rational_web_tests.ps1` 2/2 PASS; s499 target matrix 8/8 PASS. WASM/native x64 provider parity remains open.
### 2026-12-11 A12 sözleşmeler (Claude)
- REQUIRES / ENSURES / OLD / RESULT serbest SUB/FUNCTION için altı yolda çalışıyor (AST, MIR, eski AST-x64, MIR-x64, JS, WASM); `tests/r2_contracts` 102/102, olumlu + olumsuz.
- Açık (S-761): CLASS/TYPE metot sözleşmeleri ve INVARIANT, kalıtımda OR/AND birleşimi, OFF derleme profili, sözleşme ifadesinde yan etki sınıflandırması. Bu yüzden A12 henüz kapanmadı.
