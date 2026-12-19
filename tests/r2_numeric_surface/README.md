# R2 sayı ve metin denetimi

Windows üzerinde ilk komut altı motoru çalıştırır. Linux üzerinde ikinci komut
aynı örneklere ELF64 ekler. Her çalıştırmaya yeni bir çıktı dizini verin.

```powershell
python tests/r2_numeric_surface/run_tests.py bin/uxb.exe build/r2-run
python tests/r2_numeric_surface/check_internal_val.py bin/uxb.exe build/r2-run
python tests/r2_wstring_each/run_tests.py bin/uxb.exe build/r2-run/wstring
python tests/r2_file_types/run_tests.py --compiler bin/uxb.exe --runtime-dir bin --out build/r2-run/filetypes
python tests/r2_file_types/check_tool_roles.py bin/uxb.exe build/r2-run/tool_roles bin
python tests/r2_numeric_surface/check_tool_coverage.py build/r2-run
python tests/r2_file_types/check_artifacts.py bin/uxb.exe build/r2-run/exports
python tests/r2_numeric_surface/check_declare.py bin/uxb.exe build/r2-run/declare
python tests/r2_numeric_surface/check_events.py bin/uxb.exe build/r2-run/events
python tests/r2_numeric_surface/check_shell.py bin/uxb.exe build/r2-run/shell
python tests/r2_numeric_surface/check_process.py bin/uxb.exe build/r2-run/process
python tests/r2_numeric_surface/check_stringx.py bin/uxb.exe build/r2-run/stringx
python tests/r2_numeric_surface/check_mixins.py bin/uxb.exe build/r2-run/mixins
python tests/r2_numeric_surface/check_effects.py bin/uxb.exe build/r2-run/effects
python tests/r2_numeric_surface/check_derive.py bin/uxb.exe build/r2-run/derive
python tests/r2_numeric_surface/check_invariant.py bin/uxb.exe build/r2-run/invariant
python tests/r2_numeric_surface/check_base.py bin/uxb.exe build/r2-run/base
python tests/r2_numeric_surface/check_decorator.py bin/uxb.exe build/r2-run/decorator
python tests/r2_numeric_surface/check_while_let.py bin/uxb.exe build/r2-run/while_let
python tests/r2_numeric_surface/check_stream.py bin/uxb.exe build/r2-run/stream
python tests/r2_numeric_surface/check_observable.py bin/uxb.exe build/r2-run/observable
python tests/r2_numeric_surface/check_code_addresses.py bin/uxb.exe build/r2-run/addresses
python tests/r2_numeric_surface/coverage.py build/r2-run
python tests/r2_numeric_surface/check_coverage.py build/r2-run
```

```bash
export UXB_NATIVE_RUNTIME_DIR=/path/to/win64-runtime
python3 tests/r2_numeric_surface/run_tests.py linux/run_uxb.sh build/r2-run --elf64
python3 tests/r2_numeric_surface/coverage.py build/r2-run
```

Linux komutu uXBasiC-Linux deposundaki derlenmiş derleyiciyi kullanır.
Full deposundan çalıştırırken linux/run_uxb.sh yerine o betiğin tam yolunu
verin. Node.js, wat2wasm, NASM, MinGW ve Wine gerekir. NASM, CCWIN ve WINE
ortam değişkenleri araçların yollarını seçer. Windows çalışma zamanı dizini
uxb_runtime.dll, libuxb_runtime.dll.a ve bağımlı DLL dosyalarını içermelidir.

Olumlu denetimler yalnız CRLF ile LF farkını yok sayar. Hatalı girdi
sıfırdan büyük çıkış kodu ve beklenen tanıyı gerektirir. results.json
tüm sonuçları, six_engines/results.json üretim ve çalıştırma adımlarını,
her olumsuz örneğin stage.json dosyası gerçek hata metnini saklar.

r2.tsv içindeki SAMPLE_PASS ilgili olumlu programın ve ilgili hatalı girdilerin
o motorda geçtiğini gösterir. INCOMPLETE eksik koşu, FAIL başarısız sonuç,
UNMAPPED bu pakette eşleme bulunmadığı anlamına gelir. R2 sırası başlık
hariç 1 ile başlar. HEX, OCT ve BIN matriste ayrı satırlar değildir.
STRING işlevinin testi STRING türünün tüm sözleşmesini kapsamaz.

Karekök için yalnız SQR geçerlidir. SQRT satırında REMOVED_PASS, eski adın
TIP-P6 tanısıyla reddedildiğini belirtir. Olumlu işlev sayısına eklenmez.

İkili işleçlerde sağ operandın eksikliği, işlevlerde eksik ve fazla
argüman sınanır. ^ bit düzeyinde XOR, ** üs alma işlemidir. Linux
üzerinde NAN ve INF için önce linux/build_runtime.sh çalıştırın.

S-809 gereği NXOR, EQV, EQA ve işleç IFF satırları da REMOVED_PASS
olarak izlenir. select.uxb IFF işlevinin iki dalını ve XNOR sonucunu
doğrular. flow_cases.py her hatalı örneğin beklenen tanısını ve
kapsadığı satırları belirtir. İşlev ve işleç satırlarının yanı sıra
flow.uxb için tanımlı satırlar da sonuç dizinine yazılır.

UXB_TEST_JOBS değişkeni olumsuz örneklerin aynı anda kaç ayrı dizinde
çalışabileceğini belirler. Varsayılan değer 1'dir.

R2 381 için `SQR` denetimleri `unary` ve `edges` programlarını, eksik ve
fazla argümanları ve metin argümanını kapsar. Negatif sayı için beklenen
F64 sonuç NaN'dır. `PRINT` bunu `NAN` olarak yazar ve `ISNAN` sonucu -1 olur.
R2 382 yalnızca kaldırılan `SQRT` yazımının TIP-P6 tanısını izler.

S-816 kayıt tablosunu derleyicinin ürettiği CSV ile ayrıca sınayın.
Windows'ta ilk komutta derleyicinin yolunu kullanın.

```bash
linux/run_uxb.sh run tests/r2_numeric_surface/unary.uxb --type-infer-report-csv-out builtin.csv
python3 tests/r2_numeric_surface/check_sqr_registry.py builtin.csv
```

Değişken, sonsuz ve eksi sıfır girdileri için ek sınama aşağıdadır.
Full üzerinde `ELF64` seçeneğini çıkarın.

```bash
python3 tests/support/run_six_engine_parity.py --compiler linux/run_uxb.sh \
  --suite tests/r2_sqr --out build/r2-sqr --exact-lines \
  --engines AST MIR AST-x64 MIR-x64 JS WASM ELF64
```

`types.uxb` bildirim ve çıktı örneklerini içerir. `flow_cases.py` içindeki
TYPES, her tür için geçersiz atamayı ve dört sabitin değişken adı olarak
reddini denetler. LOG için alan sınırları da edges programında sınanır.

`cplen.uxb` S-807 ve D-057 için iki ayrı sonucu sınar. `CPLEN(s)` Unicode
kod noktalarını sayar. `CPLEN(s, i)` sıfır tabanlı UTF-8 bayt konumundaki
kod noktasının bayt genişliğini verir. Devam baytları ve aralık dışı
konumlar için mevcut MIR sözleşmesindeki 1 değeri beklenir. R2 tablosunda
ayrı bir CPLEN satırı olmadığından bu test toplam satır sayısını artırmaz.

`each.uxb` metin sabitini, metin değişkenini ve virgülle ayrılan iki değeri
ayrı ayrı sınar. `static_each.uxb` sabit sınırlı diziye, `round.uxb`
yuvarlama kiplerine ve ifade sözdizimine ayrıldı. SYNTAX sözlüğünde her
madde için gerekli olumlu ve olumsuz örneklerin adları bulunur.

`lengths.uxb` varsayılan UTF-8 bayt uzunluğunu ve UTF8, BYTES, UTF16,
UTF32, CODEPOINT, ASCII seçicilerini dener. ASCII dışı sabit metin ve
bilinmeyen seçici derlemede reddedilir. Bir STRING değişkeninin içeriği
çalışma anında denetlenir. Dinamik hata sınaması derleyici hatasıyla
geçemez. Her hedefin çalışması, sıfırdan farklı çıkış ve beklenen hata
iletisi gerekir.

```bash
python3 tests/support/run_six_engine_parity.py --compiler bin/uxb.exe \
  --suite tests/r2_len_selectors --out build/ascii-runtime \
  --only negative_dynamic_ascii --runtime-errors tests/r2_len_selectors/runtime_errors.json \
  --exact-lines --engines AST MIR AST-x64 MIR-x64 JS WASM
```

`bounds.uxb` dinamik I32 dizisinin REDIM sonrası alt sınırını, üst
sınırını, uzunluğunu ve ilk elemanını kontrol eder. `find.uxb` INSTR
için iki ve üç argümanlı aramaları ve eşleşme bulunmamasını dener.

D-050 kapsamında `val.uxb` ve `valn.uxb` doğrudan tipli dönüşümleri
ve `VAL(OF T, ...)` biçimini sınar. Tipsiz VAL ve VALINT satırlarında
kaldırma tanısı beklenir. Olumlu satırlarda eksik ve fazla argüman ile
sayısal girdi de sınanır. `VAL(OF T,...)` için hatalı tip ve eksik
virgül ayrıca sınanır. Tipli işlevler için kayıt tablosunu doğrulamak
üzere aynı derlemeden alınmış CSV dosyasını kullanın.

```bash
python3 tests/r2_numeric_surface/check_parse_registry.py builtin.csv
```

`grapheme.uxb` birleşen işaretleri, emojileri, bayrak çiftlerini ve
gömülü U+0000 karakterini sınar. Unicode 17 dizilerinin tümü için
[üretim ve test adımlarına](../../tools/unicode/README.md) bakın.

`list`, `dict`, `set` ve `typed_*` örnekleri genel ve tipli koleksiyon
bildirimlerini ayrı ayrı çalıştırır. `conditional` döngü hedefini,
`steps` artırma ve azaltmayı, `labels` GOSUB dönüşünü ve GOTO atlamasını
denetler. UXB_TEST_JOBS varsayılan olarak 1 çalışandır. Birden büyük
olduğunda olumlu paket ile bağımsız hata denetimleri eşzamanlı yürür.

Başarılı çalıştırmanın ardından raporun her motor için eksik sonuçları
ve başarısız denetimleri ayırt ettiğini sınamak için aşağıdaki komutları
kullanın. İkinci komut deneme raporlarını geçici dizinde oluşturur.

```bash
python3 tests/r2_numeric_surface/coverage.py build/r2-run
python3 tests/r2_numeric_surface/check_coverage.py build/r2-run
```

`catch_*` programları iki CATCH yazımını, iç içe yakalamayı, kod aralığını
ve FINALLY yürütmesini sınar. S-732 uyumluluğunda tek kısa yakalayıcıda
`PRINT problem` bayrağı, `PRINT problem.Code` hata kodunu verir.
S-805 alanları aynı anlamsal geçişte çözümlenir.

### Büyük tamsayılar ve yeni R2 örnekleri

S-808 kapsamında kaynakta büyük tamsayı tipi `BIGI` olarak yazılır.
`BIGINT` tür adı olarak veya BIGINIT'in tür argümanında reddedilir.
Sıradan bir metinde eski yazıma izin verilir. Derleyicinin iç tür
etiketi TYPE_BIGINT olarak kalır.

Windows x64 çalıştırmaları için [büyük sayı çalışma zamanını](../../runtime_ext/bigfp/build_bigfp_dll.bat)
derleyin. Yorumlayıcılar için uxb_bigfp.dll, GMP ve MPFR DLL'leri ile
bağımlılıkları derleyicinin yanında bulunmalıdır. Wine ve MinGW ile
sınarken UXB_NATIVE_RUNTIME_DIR içinde bu dosyalarla birlikte
libuxb_bigfp.dll.a ve normal Win64 çalışma zamanı bulunmalıdır.
Koşucu bu içe aktarma kitaplığını bulduğunda iki yerel hedefe de
bağlar ve sonuçlarda DLL ile kitaplığın SHA-256 özetlerini kaydeder.

`bigi_ops` aritmetik ve karşılaştırmaları, `bigi_boundary` negatif sayıları
ve 2^53 üzerindeki bir tamsayıyla toplamayı sınar. Sıfıra doğru kesilen
tamsayı bölümü ve negatif olmayan GMP kalanı ayrı ayrı doğrulanır.
`bigi_initializer` sayı, metin ve hassasiyet argümanını dener.
`bigi_zero` sıfırın metin gösterimini kontrol eder.

`layout` ABI C alan ofsetlerini, UNION örtüşmesini, PACK 1 ve ALIGN 16
boyutlarını denetler. `records` TYPE alanlarını okur ve yazar.
`optional` NONE ile başlayan OPTION ve RESULT değerlerini, `assertions`
yakalanan ASSERT hatasını, `rotations` ROL ve ROR ile bileşik atamalarını
sınar. Her eşlenmiş satırın beklenen hata örnekleri flow_cases.py içindedir.

Geniş kayan nokta deneylerinde aynı dizine uxb_fp80.dll ve
libuxb_fp80.dll.a ya da uxb_fp128.dll ve libuxb_fp128.dll.a eklenebilir.
Koşucu her bulunan içe aktarma kitaplığı için eşleşen DLL'yi arar ve
ikisini de sonuç dosyasında SHA-256 ile tanımlar.

`f80` ve `f128` skaler örnekleri için yukarıdaki iki DLL ve içe aktarma
kitaplıkları gereklidir. F128 kitaplığını uxb_f128_neg içeren güncel
kaynaktan derleyin. Kesirler, iç içe işlemler, kendine atama ve işaret
değişimi için seçilen sayılar ikilik sistemde tam temsil edilir. Bu
örnekler F64 ötesinde hassasiyet ölçmez. `contracts` giriş ve çıkış
koşullarını, OLD ile değişiklik öncesi değeri ve RESULT değerini kullanır.

`brackets` ve `literal_nested` boş, iç içe ve doğrudan çağrıya verilen
listeleri, `literal_dict` boş ve dolu sözlükleri, `literal_set` yinelenen
öğeleri kapsar. Eksik ve fazla kapatma ayraçlarını ayrı ayrı reddeder.
`rational` kılavuzdaki 1/3 örneğini, `rational_sign` negatif payda,
sıfır, tek parametre ve işlem içeren parametreleri sınar. En küçük I64
değerinin sadeleştirme sınırları tests/compiler_consolidation/rational_normalize.bas
içinde çalışma zamanı yardımcı işlevi düzeyinde doğrulanır.

REF örnekleri için ayrıca tests/r2_ref_views/run_tests.py çalıştırılır.
RND ve RANDOMIZE örneklerinde sabit tohumlardan üretilen ardışık
değerler ve yeniden tohumlama denetlenir. TIMER için tests/timer_tanimi
paketi saat değerini sabitlemeden bağımsız koşulur.

DEF ailesinde basit üst düzey atamalar, açık DIM, birden fazla aralık,
varsayılanın değiştirilmesi ve geçersiz aralıklar sınanır. rng_high
örneği, 2^53 ve 2^53+1 tohumlarını ayrı ayrı kullanır.

check_internal_val.py aynı çalıştırmanın val.uxb girdisini kullanır.
On bir yardımcı çağrının üretilmiş AST ve MIR içinde bulunduğunu denetler.
Altı motorun her birinde aynı adların kullanıcı kodundan çağrılmasını
sınar. Kapsam raporu ilgili satırı geçirmek için hem val programının
başarısını hem de doğrudan çağrının reddini arar. Bu ek denetim ELF64
için kanıt üretmez.

Bağımsız tamsayı hesabıyla iki çalışma zamanında 53 bitlik sonuçların
tamamını karşılaştırmak ve dört büyük tohum için altı motorun çıktılarını
sınamak üzere aşağıdaki komutları çalıştırın. Programlar her tohumun
ilk üç sonucunun milyonda bir basamaklarını yazdırır.

```powershell
python tests/r2_numeric_surface/check_rng.py --suite build/rng-wide
python tests/support/run_six_engine_parity.py --compiler bin/uxb.exe --suite build/rng-wide --out build/rng-wide-run --exact-lines --engines AST MIR AST-x64 MIR-x64 JS WASM
```

Konsol örnekleri imleç konumunu, renk değiştirirken konumun korunmasını
ve Unicode metinden sonra sütun hesabını sınar. Aşağıdaki komut üretilen
WASM dosyasını iki kez çalıştırarak konak çağrılarını ve terminalin
ANSI dizilerini denetler.

```powershell
node tests/r2_numeric_surface/check_console.cjs build/r2-run
```

UXB_PARITY_JOBS ortam değişkeni eşzamanlı çalıştırılan program sayısını
belirler. Varsayılan 1'dir. Her programın motorları sırayla çalışır.

Dosya örnekleri tests/file_services/channel.uxb ve tests/wasm_file_provider
altındaki binary_seek ile random_records programlarıdır. Her motorun
oluşturduğu dosya file_bytes.json içinde beklenen ve gözlenen baytlarla
kaydedilir. İkili örneklerde iki konumun arasındaki boş kayıt da dahil
tüm baytlar aynı olmalıdır. Metin kanalında Windows programları CRLF,
Node kendi platformunun satır sonunu kullanır. Girdi denetimi bu pakette
INPUT # ile sınırlıdır. Bir dosya eksik veya farklıysa örnek başarısızdır.

`python tests/r2_numeric_surface/check_sqr_tokens.py bin/uxb.exe build/r2-sqr-tokens`
komutu büyük ve karışık harflerle SQR ve SQRT için altı motorun sözcük
çıktısını inceler. Yalnızca SQR anahtar sözcüktür. SQRT bir işlev
olarak çağrıldığında TIP-P6 hatası beklenir.

B-015 için pipe_order.uxb önce 9, ardından 4 yazmalıdır. İki çağrının
sonuçları aynı sırada Difference yordamına gider. AST ve MIR dışa
aktarımlarında bu ilişkiyi aşağıdaki komutlarla denetleyebilirsiniz.

```powershell
bin/uxb.exe run tests/r2_numeric_surface/pipe_order.uxb --ast-json-out build/pipe_ast.json --mir-json-out build/pipe_mir.json
python tests/r2_numeric_surface/check_pipe_ir.py build/pipe_ast.json build/pipe_mir.json
```

ONE ve ZERO için operators_codex2/aliases.uxb, CHECK ve END CHECK için
tip_p5_check_20261121 içindeki dört program ve cases.json kullanılır.

`oop_cases.py` sınıf ve ad çözümleme örneklerini eski paketlerden alır.
Bu paketlerde motor kısıtı olsa bile R2 koşusu her örneği altı motorda
çalıştırır. FINAL ve SEALED için hem geçerli örnek hem de kalıtım reddi
sınanır. Sınıf değiştiricisi ile birleşik sınıf bildirimi aynı kanıtı
paylaşır. ALIAS denetimi düz ALIAS ifadesi içindir. Makro biçimi olan
%%ALIAS ayrı bir ön işlemci özelliğidir.

Dosya türü paketi kendi girdilerini çıktı dizininde üretir. INCLUDE
satırında altı farklı uzantıdan ve büyük harfli UXBH dosyasından sabit
okunur. Ayrıca desteklenmeyen TXT dosyası reddedilmelidir. Başlık
satırları için hem INCLUDE hem %%INCLUDE programları 42 yazmalı ve
başlık doğrudan program olarak çalıştırıldığında beklenen hata alınmalıdır.
Rapor, doğrudan başlatmayı ve dosya eklemeyi farklı işlemler olarak sınar.

Yanıt dosyası denetiminde her motor .bas ve .uxb kaynaklarını ayrı
.uxcli dosyalarıyla çalıştırır. Beklenen iki farklı sayı, ön işlenmiş
metin, belirteç listesi, AST ve MIR içindeki PRINT girdisiyle eşleşmelidir.
Hatalı kaynaklar, eksik yanıt dosyası ve üretilen çıktıların doğrudan
kaynak olarak açılması ayrıca sınanır. Kapsam denetimi exports içindeki
72 dosyanın özetini doğrular. Bozulma denemeleri geçici kopyalarda yapılır.

## Sanal bellek

`MEMCOPY hedef, kaynak, adet` ve `MEMFILL hedef, değer, adet` bayt sayar.
B, W, D, Q ekleri sırasıyla 1, 2, 4, 8 baytlık elemanları sayar. Ek
almayan PEEK ve POKE ise mevcut 4 baytlık davranışlarını korur.
`virtual_block` komşu baytın korunmasını, `virtual_saved` okunan metnin
kaynak alan değişince sabit kalmasını ve `virtual_q` 53 bitin üzerindeki
değerin kayıpsız taşınmasını sınar. Sınır denemeleri sanal alandadır.

```powershell
python tests/r2_s061/run_tests.py bin/uxb.exe build/r2-s061
```

Bu komut dört genişliğin en büyük işaretsiz değerlerini altı motorda
çalıştırır. İşaretçi kullanan örnek için dört yerel motorun çıktısını,
JS ve WASM derleyicilerinin NATIVE reddini ve eksik argüman tanısını
ayrı kaydeder.

## İşaretçi adımı ve tip sorguları

```powershell
python tests/r2_numeric_surface/check_pointer_ir.py bin/uxb.exe build/r2-pointer-ir
```

R2 E-005 ve E-006 uyarınca ham PTR adımı bir bayt, PTR TO T adımı
yerleşim tablosundaki eleman aralığıdır. İki adresin farkı işaretli
bayt uzaklığıdır. Örneğin PTR TO I32 için `(p + 3) - p` sonucu 12,
`p - (p + 3)` sonucu −12 olur. Örnekler adresleri okumadan aritmetiği
sınar. IR testi ayrıca AST ve MIR içinde çarpanları sayar. F80 hücresi
16 bayt, üç I32 içeren Triple kaydı 12 bayttır. ptr_eval.uxb sayaçla
ofset ifadesinin yalnız bir kez değerlendirildiğini doğrular.

CASE IS ile IS.T ayrı örneklerle sınanır. ISANY için NONE, NaN,
sonsuzluk, sıfır, boş metin ve TipN örnekleri TIP-P6 paketinden gelir.
OBJECT örneğinde bir sınıf örneği atanır, varlığı sınanır ve referans
NONE ile temizlenir.

Çapraz derlemede `UXB_TEST_LINK_RUNTIME=1` her çıktı ağacında DLL'lerin
birer salt okunur kopyasını oluşturur. Program dizinleri bu kopyaları
sabit bağlantıyla paylaşır. Varsayılan davranış ayrı kopyalardır.

### FILE_HANDLE

17 Aralık R2 kılavuzuna göre kanal numarası bir tamsayıda saklanabilse de
`FILE_HANDLE` üzerinde aritmetik yapılamaz. Eski F8 örneğindeki `g + 1`
ifadesi negatif teste taşındı. Atanan kanalın değeri doğrudan okunur.
Dört program kanal seçimini, yeniden kullanımı, dosyaya yazmayı ve geri
okumayı sınar. `fh_rw.txt` baytları da karşılaştırılır. Windows için CRLF,
Node için çalıştığı sistemin satır sonu beklenir.

Dokuz aritmetik örneği `UXB_FILE_HANDLE_ARITHMETIC` tanısını, dizi elemanını
`OPEN` hedefi yapan örnek ise `UXB_FILE_HANDLE_TARGET` tanısını gerektirir.

### VOID ve değer döndürmeyen çağrılar

B-018 örneği `SUB` bildirimini hem `CALL` ile hem de bağımsız bir çağrı
olarak yürütür. Bir `FUNCTION` sonucunun aritmetikte kullanılabildiğini
de doğrular. Aynı `SUB` çağrısının sayı, koşul, çıktı, argüman ve atama
değeri olarak kullanımı `UXB_VOID_VALUE` vermelidir. `DIM n AS VOID`
için ayrıca bilinmeyen tür tanısı aranır. Bu satır içsel değer yokluğunu
test eder. `VOID` bir değişken türü olarak açılmadı.

### EVENT, SLOT, TRIGGER, ON ve OFF

`check_events.py` altı motor için 24 program ve 12 hatalı örnek çalıştırır.
İç içe tetiklemede TASKIN değerinin geri yüklenmesini, açma ve kapamayı,
aynı numarada değiştirmeyi, etkin olmayan olayları ve sınır kimliklerini
sınar. Negatif örnekler bilinmeyen hedef, eski takma ad, kesirli kimlik,
yanlış argüman sayısı ve belirsiz olay bağlantısını kapsar.

`check_declare.py` ile ortak doğrulama kodu, aynı derleyicinin ve çalışma
zamanının kullanıldığını kontrol eder. Kaynak özeti, beklenen çıktı,
gerçek çıktı ve her negatif komutun tanısı ayrı doğrulanır. İlgili
çalıştırma eksik olduğunda matris satırı başarılı sayılmaz.

### SADD

Ana paket yedi metin adresi programını ve iki tür reddini çalıştırır.
Web sınır ve yazma denetimleri için `tests/r2_address/README.md` içindeki
ayrı komutu da çalıştırın.

### STRPTR

`STRPTR(s)` bir STRING değişkeni veya metin sabiti kabul eder. Sonuç
TYPE_STRPTR türündedir. Genel işaretçiye atama için `PTR(STRPTR(s))`
gerekir. Tür denetiminden sonra SADD ile aynı metin adresi kullanılır.
`strptr.uxb` değişkenin adresini, UTF-8 baytlarını, sonlandırıcıyı ve
sabit metni altı motorda sınar. Sayı, sayısal değişken, geçici ifade,
eksik ve fazla argüman ile örtük PTR ataması ayrı ayrı reddedilir.

### CASTPTR

`CASTPTR(I32, VARPTR(x))` ilk argümanın bellek yerleşimini doğrular
ve ikinci argümanı genel PTR değerine dönüştürür. Kılavuzun TYPE_PTR
sonucu gereği bu işlem işaretçi aritmetiğinin adımını değiştirmez.
`castptr.uxb` adres kimliğini, çift yönlü erişimi, yeniden dönüşümü ve
sıfır adresini sınar. Tür yerine sayı, değişken veya tanımsız ad, eksik
ve fazla argüman, kayan noktalı ve metin adresleri reddedilir.

### SETSTRINGSIZE

Boyut ifadesi komut çalıştırıldığında bir defa değerlendirilir. Modül
ayarının başlangıç değeri 255'tir. Sıfır sabiti reddedilir. Çalışma
anında pozitif olmayan bir değer ASSERT hatası üretir. Doğrulama
başarılı olduğunda yeni değer kaydedilir. Bu ayar metinleri kesmez.

```powershell
python tests/r2_numeric_surface/check_string_size.py build/r2/six_engines
```

Betik `sizeonce` örneğinin AST ve MIR çıktısındaki çağrı sayısını,
ilklendirme ve saklama işlemlerini ve sıfırla karşılaştırmayı denetler.
`sizeroutine` kullanıcı değişkeni ile ad çakışmasını, `sizetry` hatanın
yakalanmasını sınar.

### SETNEWOFFSET

İlk bağlama modül veya rutin gövdesinde koşulsuz yapılır. Bu işlem değişkene
sanal ofset değerini yazar. Aynı kapsamdaki sonraki ifadelerde aynı değişkenin
`VARPTR(x)` ve `@x` adresleri bu ofseti kullanır. Değişkene yeni değer
atamak ofseti değiştirmez. Döngü veya koşul içinde yeniden bağlama,
önceki ofsetten hareket etme, iki bağımsız değişken ve adres ifadesini
tek defa değerlendirme ayrı test edilir. `offset_memory` açık VIRTUAL
kipini, `offset_auto` adres tipine göre seçilen kipi kullanır. İlk
bağlamanın koşul içinde yapılması henüz desteklenmez. Rutinlerde
ofset her çağrıya özeldir. `offset_recursive` üç çağrının her birinden
dönerken saklanan ofseti, `offset_routine` aynı adlı modül değişkeninin
korunmasını, `offset_local_memory` iki ayrı adrese yazmayı denetler.

### BREAK ve döngü ELSE kolu

`BREAK` en yakın döngüden çıkar. `ELSE` kolu kapanıştan önce yazılır.
Sıfır yinelemede ve doğal bitişte çalışır. `BREAK` ile erken çıkışta
atlanır. İç döngünün kesilmesi dış döngünün doğal bitişini etkilemez.
`CONTINUE` erken çıkış sayılmaz. Beş program FOR, WHILE, DO, FOR EACH
ve DO EACH davranışını denetler. Deyim döngüsünde `BREAK VALUE`,
`BREAK FOR` ve döngü dışındaki `BREAK` ayrı testlerle sınanır.
Sonuç üreten döngüler R2-84 kapsamında ayrıca ele alınır.

### BREAK VALUE

`value_while` bir DIM başlangıç değeri ve önceden tanımlı değişkene
atama kullanır. `value_each` bir metni ve boş kaynağı, `value_inner`
en yakın normal döngüden çıkmayı sınar. Örneğin

```basic
DIM i AS I32 = 0
DIM hit AS I32 = WHILE i < 5
    i += 1
    IF i = 3 THEN BREAK VALUE i
ELSE
    VALUE -1
WEND
PRINT hit
```

Erken çıkış sonucu 3'tür. Doğal bitişte ve sıfır yinelemede ELSE
sonucu kullanılır. WHILE, WEND ile kapanır. DO EACH, LOOP ile kapanır.
Sonuçsuz BREAK veya EXIT, eksik ELSE, eksik sonuç ve yanlış sonuç
türü reddedilir. Bu testler genel ifade konumlarını kapsamaz.

`value_nested` içteki VALUE sonucunun dış döngü hedefini değiştirmediğini
sınar. `value_paths` ise yalnız seçilen dalda sonuç ifadesinin bir kez
değerlendirildiğini çıktı üzerinden denetler. R2-453 için bu örneklerin
kapsamı sonuç üreten döngülerdir.

### Anonim PIPE

C-036 için bir değişkene atanan veya açık tipli DIM içinde kullanılan
`PIPE ifade ... END PIPE` örnekleri çalıştırılır. INPUT aynı giriş
değerini tekrar kullanır. VALUE etkin dalın sonucunu kaydeder ve o bloktan
çıkar. RETURN dış işlevi sonlandırır. İç içe blokların girişleri ayrıdır.
Bir normal yol sonuçsuz kalırsa `UXB_VALUE_PATH_MISSING` beklenir.
Bu örnekler adlandırılmış PIPE, eşzamanlılık veya bütün temizleme
yollarını kapsamaz.

`pipe_loop` ve `pipe_multiloop` iç döngülerden sonra çalışan bir
deyimin sonucu ezmediğini sınar. `pipe_finally` ise erken sonuçtan sonra
FINALLY gövdesinin bir kez çalıştığını doğrular.

R2 249 için match_once, match_text ve match_guard açık değer kümelerinde
sıralı CASE, dahilî sınırlar, tek değerlendirme ve koşullu WHEN çağrısını
sınar. flow_cases.py beş geçersiz örneğin beklenen tanılarını içerir.

Sınıf erişimi için field_modes ve field_scope ile doğrudan alanlar,
friend_call ile adı verilen işlev, restricted_inside ile aynı sınıf,
inside_module ve inside_namespace ile kapsayıcılar denenir. Olumsuz
örnekler ad öneklerine ve farklı modüllere erişim verilmediğini sınar.

G-NESNE-15 için operator_add, operator_sub ve operator_mul, sınıf
döndüren OPERATOR gövdelerini gerçek değerlerle çağırır. Aynı işleç
MAGIC ile iki farklı sırada yeniden bildirilirse, iki kez OPERATOR
olarak yazılırsa veya gövde kapanmazsa derleme reddedilmelidir.

R2 180 ve 207 için Windows x64 çapraz derleme ortamında run_tests.py
sonrasında, coverage.py öncesinde aynı derleyici ve çıktı diziniyle
`bash tests/r2_numeric_surface/check_keyboard.sh DERLEYİCİ ÇIKTI` çalıştırın.
Wine sarmalayıcısı derleyiciyi $WINE ile mutlak yoldan çağırmalıdır.
MinGW derleyicisi CCWIN ile seçilir. Her Windows çalıştırması ayrı bir
sanal terminalde WriteConsoleInputW ile A ve B tuşlarını alır. Node
sınamasında queue.cjs aynı sırayı ve INKEY bayraklarını denetler.
Web uygulaması globalThis.uxbKeyInput nesnesinde eşzamanlı inkey(flags)
ve getkey() sağlar. Kuyruk boşsa inkey sıfır döndürür. getkey bir tuş
gelene kadar beklemelidir. Sağlayıcı yoksa GETKEY çalışma hatası verir.

### SHELL ve Node izni

`check_shell.py` yalnız güvenilen testler için çalıştırılmalıdır. Node alt
süreçlerine `runtime/js/node/uxb_shell.cjs` sağlayıcısını yükleyerek işletim
sistemi komutlarına izin verir. JS ve WASM varsayılan olarak bu yetkiye
sahip değildir. Sağlayıcı eşzamanlı çalışır, NOWAIT isteğini reddeder.
Her çalıştırmada boş bir sonuç dizini kullanın. Altı motorun her birinde
SHELL ve EXECS çıktıları ile hatalı çağrıların tanıları denetlenir. TIMEOUT
örneği süre içinde tamamlanmayı kapsar. Ayrıca
`python tests/r2_shell_win64/check_options.py DERLEYICI YENI_DIZIN`
ile süre aşımının 124 verdiği ve sonraki çağrının bağımsız olduğu
doğrulanır. Bu sınama alt süreç ağacının sonlandırılmasını kapsamaz.

### DECLARE ve dış yordam denetimi

`check_declare.py` beş yerel örneği ve iki hatalı bildirimi altı motorda
sınar. `Calibrate` ve `PrintAlias` adlarının içindeki harfler bağlantı
niteliği sayılmaz. Ayrıca JS ve WASM için gerçek LIB, ALIAS ve birlikte
kullanıldıkları bildirimlerde DECLARE_EXTERNAL tanısı aranır.


### EXECS

`EXECS(komut)` tek bir metin alır ve komutun standart çıktısını STRING
olarak döndürür. Standart hata akışı bu metne eklenmez. Çıkış kodu ve
zaman sınırı için SHELL seçeneklerini kullanın. Komut işletim sisteminin
kabuğuna iletildiği için güvenilmeyen girdileri komut olarak vermeyin.

`check_shell.py` JS ve WASM çıktılarını sağlayıcı kaldırıldıktan sonra
yeniden çalıştırır. Her ikisinde de UXB_SHELL_HOST_REQUIRED beklenir.
Yeni raporlar Node sağlayıcısının SHA256 özetini de içerir.

Bağımsız koşunun ardından aynı derleyici kurulu iken
`python tests/r2_numeric_surface/check_shell_coverage.py build/r2-run/shell`
komutu yalnızca ölçülen satırları `shell_delta.tsv` içine yazar. Her
kanıt sırayla eksik ve başarısız kabul edilerek etkilenen satırlar
kontrol edilir. Genel kapsam tablosu bu komutla değiştirilmez.

`shell_tasks` açık S-146 sınırlarını ayrıca üretir. Güvenilen testlerle
Node sağlayıcısı etkin durumdayken aşağıdaki komut kullanılabilir.

```bash
D=/workspace/scratch/uxbasic
NODE_OPTIONS="--require=$PWD/runtime/js/node/uxb_shell.cjs" UXB_TASK_WORKERS=2 \
  python3 -B tests/support/run_six_engine_parity.py \
  --compiler "$D/compiler" --suite tests/r2_numeric_surface/shell_tasks \
  --out "$D/shell-tasks" --exact-lines --timeout 15
```

`thread_identity` komut çalıştırmadan STRING görev imzasını sınar.
`thread_capture` aynı imzayla EXECS çağırır. `thread_numeric` tamsayı
imzası kullanıp metin sonucunu görev içinde denetler. Bu üç örneğin
web hedeflerindeki hataları başarı olarak kabul edilmez.

### Araç dosyaları ve NATIVE

TOOL_PASS bir araç rolünün olumlu derleme, bağlama ve çalıştırma
kanıtını ve ilgili motorun o uzantıyı ana kaynak olarak reddettiğini
gösterir. JS veya WASM'nin NASM çalıştırdığı anlamına gelmez. Wine ile
sarmalayıcı kullanılıyorsa UXB_COMPILER_EXE gerçek uxb.exe yoludur.
Çalıştırılabilir dosya özeti, araç aşamaları ve IMPORT günlüğü eşleşmelidir.

typed_native örneği kendi I32 değişkenini NATIVE ve VARPTR ile okur,
yazar ve yeni değeri denetler. Web hedeflerinde bu erişim derleyicinin
çözebildiği değişkenle sınırlıdır.

### CODEPTR ve LPTR

Bu iki satırda SAMPLE_PASS gerçek Windows x64 kodu üzerinden doğrulanan
adres kimliği veya etiket adresi anlamına gelir. NATIVE_REQUIRED, gerçek
kod adresi sağlayamayan hedefin bunu bildirdiğini ve hatalı argümanı
ayrıca reddettiğini gösterir. Yorumlayıcıda x64 gereksinimi, web hedefinde
üretim sırasında ilgili yüzeyin adı ve hedefe özgü tanı aranır.

### KAPSAM-192 ve 71 satırın ölçülen bölümü

`python tests/r2_numeric_surface/check_full_delta.py DERLEYICI YENI_DIZIN`
komutu yalnız güvenilen depo örnekleriyle çalıştırılmalıdır. SHELL için
Node sağlayıcısını test alt sürecine yükler ve yerel x64 testlerini yürütür.
Wine sarmalayıcısı kullanılırsa UXB_COMPILER_EXE ve UXB_NATIVE_RUNTIME_DIR
gerçek Win64 derleyicisini ve çalışma zamanı dizinini göstermelidir.
Sonuç dizinindeki delta.tsv yalnız denetlenen satırları içerir.

INLINE için iki x64 çıktısında çağrı, yordam gövdesi ve programın çıktısı
denetlenir. Yorumlayıcılar ve web hedefleri gerçek bir yerel köprü olmadan
bloğu çalıştırmaz. Eksik END INLINE tüm hedeflerde ayrıştırma hatasıdır.

KAPSAM-193 ile aynı komut uxmath paketindeki RATIONAL sağlayıcısının
manifestini de hazırlar. Kesirlerde dört işlem, karşılaştırma, sıralama,
örtük dönüşüm ve iç içe ifade sınanır. MATH satırındaki bu örnekler
uxmath.dll vektör ve matris API'lerini kapsamaz.

KAPSAM-195 ile tam koşu [EXEC ve RUN](../r2_process/README.md)
örneklerini, başlatma hatasını ve süreç kimliği karşılaştırmasını içerir.
