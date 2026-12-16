# U001–U088 kaynak ve kapsam indeksi

Kaynak: `docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md`. Arşivdeki **88 kartın tamamı** başlık, davranış maddeleri ve kartta işaret edilen kaynak dosyalarıyla indekslendi. D30 bağları kapsam eşleşmesidir; karttaki her fonksiyonun bağımsız canlı denetimden geçtiğini göstermez. Kaynak yolu bulundu işareti yalnız dosyanın arşivde varlığıdır. Kart metnindeki eski sonuçların yeni doğrulaması yoktur.

## U001 — Karar önceliği ve kaynak kimliği
BSS satır 1211–1263 · Karar bağlantısı: **D30-21/28/29/30**

- Son doğrudan kullanıcı kararı eski örnek ve öneriye üstündür; kaynak önceliği sürümlü tutulur.
- DD numarası belge+sürüm+bölüm olmadan tek karar sayılmaz.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- BREAK→ELSE eski kaydı C01 ile birlikte verildiğinde etkin sonuç ELSE yok olur.
- DD041 grammar ve DD041 PIPE farklı sürümlü kayıtlar olarak kalır.

## U002 — Geriye uyum ve eski program sözleşmesi
BSS satır 1264–1316 · Karar bağlantısı: **D30-21/28/29/30**

- Belgeli eski programların değer/stdout/exit ve yan etki sırası korunur.
- Yeni sözdizimi eski geçerli kimlikleri bağlam dışında yeniden yorumlamaz.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- data/read/restore adlı değişken ve Read metodu eski sonuçlarını verir.
- TASK döndüren eski FUNCTION yeni blanket escape hatasına dönüşmez.

## U003 — Ortak tanı ve hata kodları
BSS satır 1317–1371 · Karar bağlantısı: **D30-21/28/29/30**

- Tanı kararlı kod ve özgün kaynak konumu taşır; INCLUDE/PP/generator kökeni korunur.
- Birincil hata cleanup hatasıyla örtülmez; ikincil hata zincire eklenir.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- Tanımsız yordam bütün yollarda aynı UXB_UNDEFINED_ROUTINE ailesini ve çağrı yerini gösterir.
- THROW A ardından kapatma THROW B örneğinde A birincil, B ilişkili hata olarak görülür.

## U004 — CLI, build ve çıktı izolasyonu
BSS satır 1372–1425 · Karar bağlantısı: **D30-21/28/29/30**

- CLI bayrağı belirtilen fazda gerçek etki üretir; dosya oluşması tek başına başarı değildir.
- Derleyici/program/kanıt çıktıları out-root ile ayrılır; başka çalışmanın girdisi ezilmez.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- İki ayrı out-root aynı adlı programları birbirinden bağımsız üretir.
- sem komutu programı yürütmez ve sahte başarılı çalışma raporu doldurmaz.

## U005 — İndeks, derleme hızı ve ölçüm bütçeleri
BSS satır 1426–1479 · Karar bağlantısı: **D30-21/28/29/30**

- Sembol/ad indeksi yetkili AST/semantic revisiona bağlıdır.
- Lookup hızlandırması ad görünürlüğünü/arity seçimini/tanıyı değiştiremez.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- 1000 sorguluk program eski sonuç oracleını korur; süre ve peak RAM ayrıca raporlanır.
- INCLUDE veya yordam imzası değişince eski indeks geçersizleşir; stale sembol bulunmaz.

## U006 — Unicode adlar ve bağlamsal anahtar sözcükler
BSS satır 1480–1531 · Karar bağlantısı: **D30-21/28/29/30**

- Türkçe/Unicode adlar mevcut kanıtlanmış katlama kuralını korur; yeni normalization sessiz eklenmez.
- Yeni anahtar sözcükler yalnız doğru grammar bağlamında özeldir.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Türkçe adlı yordamın tanım/çağrı/namespace örnekleri aynı değeri verir.
- DIM data AS I32 ve METHOD Read() DATA/READ özelliği eklendikten sonra da çalışır.

## U007 — Skaler tipler, cast ve daraltma
BSS satır 1532–1591 · Karar bağlantısı: **D30-01–06**

- Tip adıyla integer dönüşümü keser; CINT, FIX ve INT mevcut ayrımlarını korur.
- Explicit genişlik/wrap ile örtük atama daraltması farklı denetlenir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- I32(3.9),I32(-3.9),CINT(3.5),CINT(2.5),FIX(-3.9),INT(-3.1) sonucu3,-3,4,2,-3,-4 olur.
- U8(300),I8(200),U8(-1),I16(70000),U32(-1) sonucu44,-56,255,4464,4294967295 olur.

## U008 — Kesin I64/U64 ve radix sayılar
BSS satır 1592–1653 · Karar bağlantısı: **D30-01–06**

- Literal türü ortak ayrıştırıcıda belirlenir; hex içindeki E float işareti sayılamaz.
- I64/U64 işlemi ve HEX hedefte tam bit genişliğini korur.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- U64 9007199254740993,+2,HEX sonuçları9007199254740993,9007199254740995,20000000000001 olur.
- 0xFE ve &HFE integer254 sayılır; U64 üst yarı CDBL dönüşümü pozitiftir.

## U009 — F80/F128 gerçek değer taşıma
BSS satır 1654–1716 · Karar bağlantısı: **D30-01–06**

- F80 payload/align/stride alanları ayrıdır; mevcut10/16/16 temeli korunur.
- Scalar/dizi/argüman/RETURN/FFI yolu geniş floatı Doublea sessiz indirmez.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Kesin girdiden kurulan F80 9007199254740993 scalar→array→yordam→sonuç yolunda tam kalır.
- İki F80 hücresi16byte stride ile bağımsızdır; sınır dışı erişim açık tanıdır.

## U010 — BIGINT/BIGF/BALL sayısal yaşamı
BSS satır 1717–1778 · Karar bağlantısı: **D30-01–06**

- BIGINT tam değer, BIGF/BIGD seçilen hassasiyet/yuvarlama, BALL kapsama semantiğini korur.
- Handle kopyası ile bağımsız sayısal kopya ayrılır; retain/drop dengelenir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- BIGINT 2^100+1 aritmetik/metin roundtripten tam döner.
- BYVAL büyük sayı kopyası değişince özgün etkilenmez; construct/copy/drop dengesi kapanışta sıfır ek kaynak bırakır.

## U011 — DIM/REDIM, alt sınır ve rank
BSS satır 1779–1840 · Karar bağlantısı: **D30-07/12**

- Descriptor veri/rank/alt-üst sınır/stride taşır; boş ve unallocated durumları ayırır.
- REDIM doğrulama bitmeden eski descriptorü bozmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Alt sınır5 olan2hücrede a(5)/a(6) doğru, a(4)/a(7) sınır hatasıdır.
- Başarısız REDIM sonrası eski veri/rank/bounds aynıdır; boş erişim çökmez.

## U012 — TYPE/STRUCT/UNION, PACK ve aggregate ABI
BSS satır 1841–1903 · Karar bağlantısı: **D30-13/14/16**

- TYPE/STRUCT/UNION alan ofseti ve PACK tek layout sözleşmesinden çıkar.
- TYPE[] argüman descriptorü çağrı frameine aittir; recursion statik descriptor paylaşmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- 4/12byte layoutlu TYPE dizilerinde ikinci elemanın alanı doğru okunur.
- Recursive TYPE[] forwarding caller bounds/aliası korur; UNION overlay beklenen offseti izler.

## U013 — Sahipli alan içeren TYPE kopya ve kapanışı
BSS satır 1904–1968 · Karar bağlantısı: **D30-13/14/16**

- Managed alanlı TYPE için bitcopy yeterli değildir; alan COPY/RETAIN/CLONE/DROP kuralı uygulanır.
- Yarım kurulum yalnız kurulmuş alanları ters sırada kapatır; hedef erken yayınlanmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- İkinci alan kurucusu hata verirse birinci alan destructorü1kez, kurulmamış alanınki0kez çalışır.
- BYVAL/RETURN aggregate ömrü sonunda owned allocation sayacı baselinea döner.

## U014 — Nominal ENUM ve taban genişliği
BSS satır 1969–2028 · Karar bağlantısı: **D30-13/14/16**

- ENUM nominal tip ve underlying genişliğini korur.
- Farklı enumlar aynı sayısal değerden ötürü örtük aynı tipe dönüşmez.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Enum değişkeni SELECT CASEte doğru kola girer; namespace member çözümü tutarlıdır.
- Yanlış enum örtük ataması/aralık dışı sabiti açık tanılanır; sessiz taşma olmaz.

## U015 — LIST/DICT/SET sahiplik ve yöntem sözleşmesi
BSS satır 2029–2091 · Karar bağlantısı: **D30-12**

- LIST sıra/tekrar, SET tekillik, DICT anahtar→değer bağını equality/hash sözleşmesiyle korur.
- TUPLE ve DATAFRAME ayrı açık alt kapsamdır; koleksiyon kabulü bunları tamamlamaz.
- TUPLE ve DATAFRAME eski veri modeli hedefleri açık alt kapsamdır; LIST/DICT/SET kabulü bunları kapanmış saymaz. TUPLE kendi layout/immutable değer/kopya/erişim kabulüyle sürümlü eklenir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- LISTe1,1 eklenince2öğe, SETe1,1 eklenince1üye; DICT güncellemesi eski owned değeri doğru kapatır.
- Clone/iterasyon/mutasyon örnekleri seçilmiş alias/snapshot kuralına uyar; elemanlar tam bir kez kapanır.

## U016 — Hedef tipli (), [], {} veri sabitleri
BSS satır 2092–2154 · Karar bağlantısı: **D30-12**

- Hedef tipi bilinen yerde (),[],{} aynı hedef değeri kurar; DICT öğeleri k:v çiftidir.
- Öğeler soldan sağa tek kez değerlendirilir; yarım koleksiyon hata halinde yayınlanmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Üç ayraç eşdeğer hedef sonucu ve yan etki sırası üretir.
- Ortada hata olursa eski hedef aynı kalır; geçiciler kapanır; eski scalar parantezli ifade bozulmaz.

## U017 — Etiketli DATA/READ/RESTORE
BSS satır 2155–2217 · Karar bağlantısı: **D30-12**

- RESTORE etiket etiketin ilk DATA öğesine, etiketsiz RESTORE ilk veriye gider.
- READ sıra/tip/aralık/bitme denetimi yapar; eski data/read kimlikleri korunur.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- A/B etiketleri arasında geçiş ve reset beklenen sayıları üretir; koleksiyon yükleme doğru içerikle biter.
- Veri bitmesi/type/range hataları açıktır; eski Read metodu etkilenmez.

## U018 — Gerçek SLEEP sağlayıcısı
BSS satır 2218–2274 · Karar bağlantısı: **BSS kartı korunur; bu tur ayrı uygulama denetimi yok**

- SLEEP paketteki saniye sözleşmesini kullanır; CPU döngüsüyle taklit edilmez.
- Sıfır/negatif/iptal/uyandırma davranışı açıkça tanımlanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- SLEEP1 monotonic ölçümde en az1saniye ve toleranslı üst gözlemle bekler; CPU spin profilinden düşüktür.
- İptal edilen beklemede timer/wait kaynağı kalmaz; dil saniyesi WinAPI milisaniyesine doğru çevrilir.

## U019 — PALETTE/PAL ve konsol rengi
BSS satır 2275–2331 · Karar bağlantısı: **BSS kartı korunur; bu tur ayrı uygulama denetimi yok**

- PALETTE/PAL renk ve indeks modeli gerçek hedef sağlayıcıya bağlanır.
- Mantıksal konsol rengi ile grafik palette yeteneği ayrıdır; eski COLOR korunur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- İndeks0 değişince yalnız o palette slotu beklenen rengi taşır.
- Aralık dışı indeks/kanal tanılanır; yeteneği olmayan host açık unsupported verir.

## U020 — İşleçler ve typed aritmetik
BSS satır 2332–2388 · Karar bağlantısı: **D30-02/03/08/19**

- İşlem operandın işaret/genişliğine göre seçilir; unsigned signed yola zorlanmaz.
- MAGIC ve operatör operandları tek kez belirlenen sırada değerlendirilir.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- U64 üst yarı karşılaştırma/bölme/mod tam integer oracleını izler.
- U32 ROR sonucu3221225472 unsigned yazılır; yan etkili iki operandın sayacı birer kez artar.

## U021 — Kısa devre, IFF ve pipe operatörü
BSS satır 2389–2447 · Karar bağlantısı: **D30-02/03/08/19**

- Kısa devre ve IFF/ternary yalnız seçilen dalı değerlendirir.
- Pipe operatörü soldaki değeri sıradaki çağrıya bir kez aktarır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- False ANDALSO Hata() ve true ORELSE Hata() Hata işlevini0kez çağırır.
- 3 pipe Kare pipe Kare sonucu81 ve çağrı sayısı2olur.

## U022 — STRING, Unicode, NUL ve MID ataması
BSS satır 2448–2508 · Karar bağlantısı: **D30-11**

- STRING uzunluğu/NUL/Unicode birimi belgeli kuralla korunur; C-string sonu dil uzunluğu değildir.
- MID hedef/indeks/kaynak tek kez değerlendirilir; shared metin son tüketimden önce serbest kalmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- NUL içeren metnin yaz/oku/kopya turunda byte ve mantıksal uzunluğu korunur.
- Yan etkili MID parametreleri doğru metin ve birer değerlendirme üretir; Unicode sınırı belgeli birime uyar.

## U023 — Metin yardımcıları, uxregex ve STRINGX
BSS satır 2509–2570 · Karar bağlantısı: **D30-11**

- Metin yerleşiği, dilde yazılmış uyarlama, STRINGX ve uxregex işlevi ayrı kaydedilir.
- Regex derlenmiş desen/grup workspace ömrü gerçek providerla yürür.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Günlük regex örneği beklenen tarih/düzey/grupları çıkarır; REPLACE/SPLIT uyarlamaları boş ayraç uçlarını tanımlı işler.
- Geçersiz desen veya serbest handle açık hata verir; Compile/Free döngüsünde kaynak artışı birikmez.

## U024 — SUB/FUNCTION ve özyineleme
BSS satır 2571–2630 · Karar bağlantısı: **D30-07/29/24**

- SUB yordam ve FUNCTION sonuç semantiği korunur; recursion lexical bağlanır.
- EXIT SUB/FUNCTION mevcut RETURN cleanup yolunu kullanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Karşılıklı recursion doğru son değeri verir; iki framein yerelleri bağımsızdır.
- EXIT FUNCTION fonksiyon adına atanmış sonucu, atanmamışsa tip varsayılanını döndürür; FINALLY çalışır.

## U025 — BYREF/BYVAL, aggregate parametre ve RETURN
BSS satır 2631–2690 · Karar bağlantısı: **D30-07/29/24**

- BYREF gerçek alias, BYVAL tipin kopya sözleşmesidir; RETURN fonksiyondan döner.
- BYREF lvalue/ömür denetimi aggregate parametre/sonuç taşımasına da uygulanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Caller değişkeni BYREF değişir; BYVAL managed kopya özgünü etkilemez.
- Recursive aggregate RETURN ve namespace çağrısı normal/hata çıkışında doğru değer ve kapanış verir.

## U026 — STATIC yerel depo ve bir kez başlangıç
BSS satır 2691–2748 · Karar bağlantısı: **D30-07/29/24**

- STATIC yordam kimliğine bağlı kalıcı hücredir; ilk başarılı başlangıç bir kez olur.
- Eşzamanlı ilk kullanım yarım başlangıç görmez; initializer hata politikası açık tutulur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Say yordamı iki çağrıda1ve2yazar; recursion aynı STATICi görür.
- İki worker ilk erişiminde initializer sayacı1olur; hata sonrası kilit kalmaz.

## U027 — Overload, imza ve çözümleme
BSS satır 2749–2806 · Karar bağlantısı: **D30-07/29/24**

- Overload çözümü ad/arity/tip/yön/ABIyi tek kuralda değerlendirir; dönüş tipi tek başına ayrım değildir.
- Tam eşleşme/promosyon/BYREF lvalue ve ambiguity sabit belirsiz puandan ayrı tanımlanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- I32/F64 adaylarına doğru argümanla doğru aday seçilir; eşit iki aday açık ambiguitydir.
- INTERFACE BYREF ile implementasyon BYVAL uyumsuzluğu reddedilir.

## U028 — Lexical kapsam ve iç içe yordam bağları
BSS satır 2807–2864 · Karar bağlantısı: **D30-07/29/24**

- Yerel adlar lexical kapsama göre görünür; capture dış framei tanımlı ömürle kullanır.
- İç içe bildirimler ve transfer hedefleri bağlam yığınında çözülür.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- İç blokta gölgelenen değişken dış değeri değiştirmez; izinli capture doğru hücreyi görür.
- Ömrü biten framee BYREF capture kaçışı tanılanır veya seçilmiş owned-box kuralıyla güvenli taşınır.

## U029 — CLASS, THIS/ME/SUPER, PROPERTY ve MAGIC
BSS satır 2865–2923 · Karar bağlantısı: **D30-13/15/16/23**

- THIS lexical/statik, ME sanal, SUPER taban ayrımını korur.
- PROPERTY/MAGIC ve normal DELETE yetkili nesne/dispatch metadata yolunu kullanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Taban değişkenindeki alt nesne ME ile override, THIS ile lexical, SUPER ile taban gövdeyi çağırır.
- Normal DELETE sonrası alias seçilmiş dead-object tanısı verir; eski PROPERTY/MAGIC oracleları korunur.

## U030 — Arayüz, kalıtım ve erişim
BSS satır 2924–2989 · Karar bağlantısı: **D30-13/15/16/23**

- Interface sözleşmesi tip/yön/görünürlük ve slot kimliğini denetler.
- Çoklu kalıtım için elmas/alan/kurucu/SUPER çözümü ayrı belirlenir; tek taban temeli korunur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Üç seviyeli parametreli SUPER zinciri taban→ara→alt doğru sırada çalışır.
- Yanlış BYREF/return/görünürlük interface implementasyonu ortak semantic tanı alır.

## U031 — MIXIN, çoklu davranış ve çakışma kuralları
BSS satır 2990–3054 · Karar bağlantısı: **D30-13/15/16/23**

- MIXIN davranışı, state inheritance ve USES içermesi farklı yeteneklerdir.
- İsim/alan çatışması explicit çözülür; sessiz son-yazan kazanır kuralı yoktur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- İki mixinde aynı adlı metot conflict veya seçilmiş açık yönlendirme gerektirir.
- Eski tek MIXIN/USES örneği yeni bileşim eklenince aynı değeri ve ömrü korur.

## U032 — UXClazz profilleri, DERIVE ve USES
BSS satır 3055–3113 · Karar bağlantısı: **D30-13/15/16/23**

- UXClazz profili gerçek alan/accessor/DERIVE/USES çıktısıyla kanıtlanır.
- ACTOR profil etiketi tek başına actor değildir; mailbox/seri işleme/izolasyon/kapanış gerekir.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- USES parçası getter/setterı doğru kaynağa yönlendirir ve üretilen kaynak frontendden geçer.
- İki actor mesajı state yarışına girmeden tanımlı sırayla işlenir; kapatmada kuyruk boşaltılır/iptal edilir.

## U033 — uxclz dinamik tür/handle köprüsü
BSS satır 3114–3172 · Karar bağlantısı: **D30-13/15/16/23**

- uxclz handle evreni compiler CLASS heapiyle otomatik aynı sayılmaz; köprü explicit kimlik/ownership ister.
- Slot+generation eski tutamacın yeni slot nesnesini görmesini engeller.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Slot yeniden kullanıldığında eski handle reddedilir; yeni handle doğru nesneyi okur.
- CLASS↔uxclz köprüsü retain/deleteyi seçilmiş sayıda uygular; çift free olmaz.

## U034 — Constructor başarısızlığında rollback
BSS satır 3173–3232 · Karar bağlantısı: **D30-13/15/16/23**

- Nesne tam kurulumdan sonra yayınlanır; başarısız kurucu kurulmuş parçaları ters kapatır.
- Kurucu hatası birincil kalır; rollback hatası ilişkili kaydedilir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- BASE_CTOR→CHILD_THROW izinde BASE_DTOR1kez görülür ve alias yayınlanmaz.
- İkinci alan kurucusu hata verirse ilk alan kapanır; hiç kurulmamış alan destructorü çağrılmaz.

## U035 — Destructor, hata yayılımı ve FINALLY temizliği
BSS satır 3233–3294 · Karar bağlantısı: **D30-13/15/16/23**

- FINALLY/kilit/destructor kapanışı normal/BREAK/RETURN/THROW/cancel yollarında yürür.
- DELETE NULL/double DELETE belgeli davranışı korunur; destructor iç erişimi dış aliasdan ayrılır.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- TRY içinden RETURN örneğinde FINALLY ve release izi tamamlanır; kilit sonraki görevce alınır.
- Destructor THROW sonrası dış alias nesneyi okuyamaz; kalan taban/alan kapanışı tanımlı sırada biter.

## U036 — NATIVE/VIRTUAL/AUTO adres alanları
BSS satır 3295–3354 · Karar bağlantısı: **D30-17/18**

- NATIVE/VIRTUAL/AUTO alan kimliği bellek işlemine kadar korunur.
- VIRTUAL yeniden başlatma eski mappingi kapatır; native dış kaynak FFI ownership kuralındadır.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- VIRTUAL yaz/oku/MEMCOPY/reset örneği111,222,111,0oracleını korur.
- Aynı sayısal native adres ve virtual offset karışmaz; alan dışı erişim doğru sınır tanısı verir.

## U037 — MemoryRef sınır, generation ve bayat erişim
BSS satır 3355–3414 · Karar bağlantısı: **D30-17/18**

- MemoryRef alan/span/offset+width overflow/izin/generation denetler.
- Raw numeric adres tek başına güvenli provenance kanıtı değildir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- Son bytea1byte erişim doğru,2byte erişim sınır hatası; aritmetik overflow erişimden önce reddedilir.
- Aynı adreste yeni allocation oluşunca eski checked ref reddedilir, yenisi kabul edilir.

## U038 — PTR TO T tipli stride ve checked REF
BSS satır 3415–3475 · Karar bağlantısı: **D30-17/18**

- PTR TO T gerçek type node/binder olur; p+1 stride(T), raw PTR+1 bayttır.
- TO/T tokenları sessiz ayrı ifadelere düşemez; checked REF ayrıca ömür/bounds denetler.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- I32 pointerı için (p+1)=(rawbase+4)true; raw PTRda+1bir byte farktır.
- Yanlış type/pointer ataması açık tanıdır; ASTde sahipsiz TO/I32 EXPR_STMT kalmaz.

## U039 — Raw PTR ve dış adres kökeni
BSS satır 3476–3537 · Karar bağlantısı: **D30-17/18**

- Raw PTR mevcut bayt aritmetiğiyle kalır; güvenli referans taahhüdü diye sunulmaz.
- FFI handle tokenı/native adres/virtual offset dönüşümü explicit kayıt ve ownership ister.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- Raw PTR örneği yerel11/22sonuçlarını korur; +4ikinci I32hücresine gider.
- Borrowed dış pointer owner kapanınca checked köprüde reddedilir; owned pointer doğru free ile1kez kapanır.

## U040 — CALL(API), CALL(DLL), ABI ve bağımlı yükleme
BSS satır 3538–3598 · Karar bağlantısı: **D30-17/18**

- CALL(API)/CALL(DLL) tür/arity/çağrı kuralını ortak ABIyle doğrular.
- Yükleme hatası ile dil semantiği ayrıdır; STRPTR geçici kopya ve borrowed/owned dönüş ömrü açıktır.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- PID>0ve iki strlen programı dört yerel seçimde-1,7,4verir; web API yoksa açık ret görülür.
- Yanlış type-list sayısı/türü açık tanıdır; doğru DLL bağımlılığıyla regex/graf aynı oracleı verir.

## U041 — LIBTYPE değer/kopya/yaşam sözleşmesi
BSS satır 3599–3659 · Karar bağlantısı: **D30-17/18**

- LIBTYPE layout/işleç/copy/lifecycle/ABI/target yeteneğini birlikte tanımlar.
- Şema bilinmeyen tür veya boyut formülünü sessiz0/1e indirmez.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- RATIONAL6/4 MIRde3/2; üç1/3toplamı1/1olur; desteksiz provider açık ret verir.
- size_bytesa beklenmeyen string/formül açık doğrulama hatasıdır, sahte sıfır layout değildir.

## U042 — Hedef başına gerçek type provider
BSS satır 3660–3720 · Karar bağlantısı: **D30-17/18**

- Her type/operation/target capability gerçek provider ve çağrı yoluyla kanıtlanır.
- Fallback hassasiyet/anlamı sessiz değiştiremez; desteğin fazı görünürdür.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/runtime/exec/exec_state_value_utils.fbs` — arşivde var
- `src/common/memory_ref.fbs` — arşivde var

Kartın kabul kapısı:
- Etkin RATIONAL providerları tam kesir oracleını verir; etkin olmayanlar kararlı ret üretir.
- Eksik operation capability kapısında tanılanır; ortada sessiz0/NaN üretilmez.

## U043 — Bilim, grafik, veri ve AI kütüphane yüzeyi
BSS satır 3721–3782 · Karar bağlantısı: **D30-18/23/28**

- Kütüphane declaration/export/yükleme/gerçek çağrı katmanları ayrı kabul edilir.
- COMPLEX/MATRIX/TENSOR/UNIT/POLYNOMIAL doğal tipleri ve TUPLE/DATAFRAME ayrı açık alt kapsam olarak korunur.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Regex/graf bağımsız beklenen sonuçları, küçük matris çarpımı elle hesaplanan sonucu üretir.
- Her wrapper export/type-list eşleşmesi doğrulanır; doğal DIM/infix kullanım ayrıca geçmeden tamam denmez.

## U044 — Dosya, konsol, SHELL ve kaynak kapanışı
BSS satır 3783–3842 · Karar bağlantısı: **D30-18/23/28**

- Dosya/çocuk süreç kaynakları normal/END/THROW/cancel çıkışında kapanır.
- CSRLIN/POS mevcut1-based mantıksal konumu korur; Node dosyası browser yeteneğiyle karıştırılmaz.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Dosya yaz/kapat/aç/oku roundtrip aynı metni verir; THROW sonrası tekrar açılır ve FD sızmaz.
- PRINT/LOCATE/CLS ve Unicode/CR/TAB/BS/NUL oracleları konumu korur; SHELL exit/stdout ayrılır.

## U045 — INCLUDE/NAMESPACE/USING/ALIAS/DECLARE
BSS satır 3843–3895 · Karar bağlantısı: **D30-29/30**

- DECLARE isteğe bağlı kalır; gerçekten tanımlanmamış çağrı hiçbir dal çalışmadan ortak semantic tanı verir.
- USING ile gelen belirsiz ad niteliksiz seçilmez; NAMESPACE/ALIAS adı lexical çözülür.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Tanımsız çağrının önündeki PRINT basılmadan ret; iki USING aynı adı getirince hata, nitelikli çağrı doğru işlevi seçer.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U046 — Tek önişlemci ve eski A/B seçici geçişi
BSS satır 3896–3951 · Karar bağlantısı: **D30-31**

- Tek ortak önişlemci kullanılır; kaldırılmış A/B seçicisi yeni uyum motoru olarak geri getirilmez.
- INCLUDE origin ve koşul/macro kapsamı aynı faz sözleşmesini izler.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Eski seçici açık ret; aynı macro/include farklı CLI köklerinde aynı kaynak izi ve genişletilmiş çıktı üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U047 — Makro, template ve generator çıktıları
BSS satır 3952–4007 · Karar bağlantısı: **D30-31**

- Macro/template çıktısı normal frontendden geçer; dosya/manifest/asset etkileri mantıksal out-root altında gerçek artifact üretir.
- Üretici kaydı yalnız isim değil sürüm, girdi ve handler taşır.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- FOREACH tip üretimi üç gerçek işlev ve doğru değer üretir; üretilen invalid kaynak kendi origin konumuyla reddedilir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U048 — META oturumu, typed AST/MIR binding ve QUERY
BSS satır 4008–4065 · Karar bağlantısı: **D30-31**

- META oturumu açık fazda immutable AST_TYPED/MIR snapshotını sorgular.
- QUERY derleyici verisi içindir; runtime TABLE verisi veya metin regexi aynı yürütme yolu değildir.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Bir EXPORT imzasından doğru iki wrapper üret; tip değişince sorgu sonucu ve üretilen imza değişsin.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U049 — META transaction ve pass manager
BSS satır 4066–4122 · Karar bağlantısı: **D30-31**

- AST/MIR patch önce staged transactiondır; CHECK yeniden analiz+verify yapar, COMMIT yalnız aynı beklenen revizyonda atomik uygulanır.
- Başarısız patch eski sağlam modülü değiştirmez.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Malformed opcode patchi ret; commit öncesi kaynak değişirse revision conflict; sağlam eski program aynı çıktı verir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U050 — META dependency, cache, invalidation ve trace
BSS satır 4123–4179 · Karar bağlantısı: **D30-31**

- Cache anahtarı kaynak/import/type/provider/target/profil/handler revizyonlarını içerir.
- READS/WRITES/INVALIDATES gerçek dependency grafına bağlanır; cache hit gerekli artifact ve yan etki manifestini doğrular.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Cold ve hit artifact hashleri eşit; yalnız provider ABI değişince etkilenen örnekler yeniden üretilir, ilgisiz modül korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U051 — META komut/generator registry ve bootstrap
BSS satır 4180–4237 · Karar bağlantısı: **D30-31**

- Komut/generator handlerı faz ve şemayla kayıtlanır; aynı kimliğe çelişen registration ret.
- BOOTSTRAP_CHECK gerçekten aday derleyiciyi ve yeniden derleme sonucunu ölçmeden PASS üretemez.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Bilinmeyen handler veya schema ret; küçük kaynak iki aşamalı bootstrapta aynı kabul değerlerini üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U052 — Tek yetkili MIR, import/export ve verifier
BSS satır 4238–4295 · Karar bağlantısı: **D30-21/28**

- Semantic MIR yetkili model, düz görünüm ondan revizyonlu türevdir; opcode/type/operand metadata tek şemayla doğrulanır.
- Import malformed modülü yürütmeye veya codegene ulaşmadan reddeder.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/semantic/semantic_to_canonical_mir_bridge.fbs` — arşivde var
- `src/preprocessor/preprocess_parser.fbs` — arşivde var
- `src/preprocessor/preprocess_engine.fbs` — arşivde var
- `src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs` — arşivde var

Kartın kabul kapısı:
- Eksik operand ve yanlış type-tag her gerekli kapıda aynı hata sınıfını verir; bridge aynı epochta tekrar kurulmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U053 — AST/MIR/native/legacy/JS/WASM anlam eşliği
BSS satır 4296–4349 · Karar bağlantısı: **D30-21/28**

- Altı yürütme seçimi aynı ilan edilmiş değer/hata/yan etki sözleşmesine uyar.
- Host sağlayıcısı gereken işlemde provider yoksa görünür UNSUPPORTED olur; sessiz 0 veya nativeymiş gibi senkron taklit yoktur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- U64/string/closure örneği uygun her hedefte aynı anlam; eksik web API ilk yan etkiden önce tanı veya açık dinamik provider hatası.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U054 — Native worker ve görev sağlayıcısı
BSS satır 4350–4406 · Karar bağlantısı: **D30-22/23**

- Native SPAWN gerçekten scheduler/OS worker üzerinde iş başlatır.
- Parametre capture, sonuç yayını ve cancellation state geçişi data-race yaratmadan gerçekleşir.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- İki bariyerli iş aynı anda RUNNING görülür; yalnız JOIN sonucunun doğru olması yeterli sayılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U055 — TASK handle, dönüş değeri ve TASKGROUP
BSS satır 4407–4464 · Karar bağlantısı: **D30-22/23**

- Mevcut TASK değeri fonksiyondan döndürülebilir; eski handle aliası yalnız scope numarası farklı diye reddedilmez.
- STATUS/RESULT/JOIN/ERRORTEXT davranışı legacy profilde korunur; yeni OUTCOME adaptörü ayrı yüzeydir.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- TASK döndüren FUNCTION eski 105/DONE/107 oracleını korur; eski hata çıkışı yeni sessiz başarıya dönüşmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U056 — Model D otomatik paylaşım
BSS satır 4465–4519 · Karar bağlantısı: **D30-22/23**

- Model D aynı shared veri üzerindeki otomatik deyim kilidini korur; seçilmeyen kısa devre dalı veri dokunuşu sayılmaz.
- Validated STRING/CLASS kaynağı son kullanım bitene kadar lease/pin ile korunur.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Shared toplam 5050; iki worker replace/read ve delete/use yarışında geçersiz adres erişimi oluşmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U057 — LOCK/MUTEX/ATOMIC ve kilit sırası
BSS satır 4520–4573 · Karar bağlantısı: **D30-22/23**

- LOCK/MUTEX sahibi ve yeniden giriş politikası mevcut kuralla sürer; bütün lexical çıkışlarda doğru sayıda bırakılır.
- ATOMIC aynı tip/genişlikte bölünmez işlem sunar; memory ordering providerda belgelenir.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- ATOMIC dört görev toplamı10000; ters kilit sırası ve self-deadlock mevcut tanı/fatal davranışını korur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U058 — Görev iptali, JOIN ve cleanup
BSS satır 4574–4631 · Karar bağlantısı: **D30-22/23**

- Cancel istek ile gerçek tamamlanma ayrı durumdur; JOIN canlı iş bitmeden güvenli kaynakları bırakmaz.
- Cleanup ilk hatayı korur; bekleme timeoutu worker tamamlandı anlamına gelmez.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Uzun FFI işi cancel sonrası anında bitmiş görünmez; dönüşte bütün fd/lock/temp ownerları kapanır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U059 — Gerçek JS/WASM worker ve host
BSS satır 4632–4689 · Karar bağlantısı: **D30-22/23**

- JS/WASM görevleri ilan edilen hostta gerçek workerla çalışır; message/transfer/shared-memory yolu açık capability taşır.
- Browser ve Node aynı OS dosya/API yetenekleri varsayılmaz.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Node/browser worker örtüşmesi ve gerçek cancel/hata gözlemi; host binding eksikliğinde açık ret, sahte doğru çıktı yok.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U060 — EVENT/SLOT/TRIGGER ve bağlama
BSS satır 4690–4745 · Karar bağlantısı: **D30-22/23**

- Mevcut EVENT/SLOT/TRIGGER bağlama ve dispatch sırası korunur.
- Yeni async adaptör eski event handlerını her çağrıda zorunlu scope-join ile sessiz bloklamaz; yeni sahiplik açık alanla gelir.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Kayıtlı/kapalı/bilinmeyen slot ayrımı ve eski event zinciri aynı trace; cancel sırasında handler ömrü korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U061 — Adlandırılmış PIPE ve görev zinciri
BSS satır 4746–4802 · Karar bağlantısı: **D30-22/23**

- Adlandırılmış PIPE mevcut rutin/akış çağrısıdır; parametre ve RETURN anlamı eski gibi kalır.
- Yeni anonim PIPE expressionı bu entrypointi veya |> operand geçişini yeniden yorumlamaz.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Mevcut named PIPE ve |> zinciri önceki sonuçları verir; yeni blok örneği kapalı profilde eski kaynakları etkilemez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U062 — Klasik kontrol akışı ve EXIT
BSS satır 4803–4857 · Karar bağlantısı: **D30-07/19**

- Klasik IF/SELECT/FOR/DO/WHILE/GOTO/GOSUB ve EXIT SUB/FUNCTION mevcut hedeflere bağlanır.
- Yeni ELSE/sonuç modeli sıradan döngüye gizli sonuç veya yeni varsayılan limit getirmez.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Klasik boş ve nested döngü, GOSUB dönüşü, EXIT implicit result ve FINALLY trace aynı kalır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U063 — FOR EACH snapshot / DO EACH canlı kaynak
BSS satır 4858–4911 · Karar bağlantısı: **D30-09/10**

- FOR EACH virgüllü ifadeleri girişte, DO EACH sırayla canlı değerlendirir.
- Snapshot slot değerlerini tutar; referans nesnelerin içini otomatik derin kopyalamaz.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- a10→100 örneğinde FOR10/15/30 ve DO10/105/120; iç nesne değişimi ile koleksiyon structural mutation ayrı oracle.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U064 — IIterator<T>, create/next/current/close
BSS satır 4912–4967 · Karar bağlantısı: **D30-09/10**

- Typed iterator her Next sonucunda item/end/error ayrımı taşır; Current yalnız başarılı Next sonrası geçerlidir.
- Close bütün normal/transfer/hata/cancel çıkışlarında tam bir kez çağrılır; generic yüzey aynı ItemType ABIyi kullanır.
- P2de concrete ItemType ABI alt işi; public IIterator<T> kartı P6da U072 temeliyle tamamlanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Özel iterator üç öğe; erken BREAKte Next sayısı ve tek Close; body+Close hatasında ilk hata korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U065 — CHAIN/ZIP ve birleşik iterator
BSS satır 4968–5019 · Karar bağlantısı: **D30-09/10**

- CHAIN kaynakları soldan sağa ardışık tüketir.
- Yeni ZIP önerisi en kısa kaynağın sonunda biter; STRICT uzunluk farkını hata yapar, bütün açılmış kaynaklar kapanır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- 2+3 öğeli CHAIN5 sonuç; ZIP2/3 iki çift, STRICT uzunluk hatası ve her kaynakta tek Close.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U066 — Option/Result ve tagged union
BSS satır 5020–5077 · Karar bağlantısı: **D30-20**

- Option Some/None, Result Ok/Err sonlu kapalı variant kümesidir; aktif payload tipli ve doğru lifecycle taşır.
- Kontrolsüz unwrap ret; UnwrapOr normal argüman değerlendirmesiyle eagerdır, lazy thunk ayrı API olur.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Some/None ve Ok/Err nested managed payloadda doğru copy/drop; inactive payloada destructor çağrılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U067 — WHILE LET, ELSE LET ve desen kapsamı
BSS satır 5078–5132 · Karar bağlantısı: **D30-20**

- WHILE LET her adımın sonucunu bir kez değerlendirir; başarılı payload gövdede, hata/boş payload ELSE dalında görünür.
- WENDden sonra ikisi de scope dışıdır; biten döngü ELSE içinde transfer hedefi değildir.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Ok42 sonra Errson örneğinde42 bir kez işlenir, Err dalı bir kez; payload adları dışarıda reddedilir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U068 — MATCH ve kapsama kontrolü
BSS satır 5133–5190 · Karar bağlantısı: **D30-20**

- MATCH scrutinee bir kez alınır; guard false sonraki kola gider ve kapsama kanıtı sayılmaz.
- Kapalı variantlarda eksik kol ret; sabit/aralık/desen karışımı yeni DN07 önerisiyle açıkça tiplenir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Some guardlı kol+None tek başına tam kapsama sayılmaz; unreachable kol tanısı, eski SELECT CASE aynı kalır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U069 — Değer üreten WHILE ve açık normal sonuç
BSS satır 5191–5244 · Karar bağlantısı: **D30-19**

- Değer-WHILE normal/boş yolda açık ELSE YIELD sonucu ister; erken BREAK VALUE ELSEyi atlar.
- RETURN fonksiyona gider; tüm sonuç yolları ortak açık tipe uyar, örtük son ifade yoktur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- 0turda ELSE0, doğal bitişteELSE0, erkenBREAK20; sonuçsuz normal dal ret ve FINALLY trace doğru.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U070 — BREAK/CONTINUE/EXIT, etiket ve ELSE
BSS satır 5245–5302 · Karar bağlantısı: **D30-19**

- BREAK/CONTINUE/EXIT lexical hedef ve cleanup scope listesine bağlanır.
- Yeni etiket/değer ayrımı BREAK etiket VALUE ifade önerisiyle deterministik olur; C01 BREAKte ELSE yok kuralı üstün.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Üç nested loopta dış etiketle transfer yalnız terk edilen kaynakları kapatır; geçersiz hedef derleme hatası.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U071 — WITH GUARD ve faz/birimli limitler
BSS satır 5303–5356 · Karar bağlantısı: **D30-25**

- Açık limit faz ve birim taşır; MAX_ITER gövde girişini sayar, MAX_SIZE güncel büyüklüğü, MAX_MS monotonic zamanı denetler.
- Kapalı guard saat sorgusu üretmez; FFI ortasında hard realtime preemption vaadi yoktur.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- N2 sınırında iki gövde, üçüncüden önce hata; CONTINUE sayılır; PP genişleme limiti runtime adımını değiştirmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U072 — Generic tür/rutin ve WHERE constraints
BSS satır 5357–5414 · Karar bağlantısı: **D30-18/24**

- Kısıtsız genericte WHERE zorunlu değildir; gövde yalnız ilan edilmiş yeteneklerle tiplenir.
- Constraint çözülmeden backend üretimi yok; mevcut CLASS ve isim çözümü aynı kalır.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Kuyruk<I32>/STRING aynı sözleşme, INumeric olmadan T+T ret; iki somutlaştırma yanlış ortak depo paylaşmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U073 — Generic somutlaştırma ve GENERIC_MODE
BSS satır 5415–5472 · Karar bağlantısı: **D30-18/24**

- Mono/erasure/hybrid seçimi canonical type+ABI+target+policy anahtarına bağlı deterministiktir.
- Erasure kopya/boxing ve mono kod çoğaltması gerçek semantiği korumalıdır; GENERIC_MODE kapsamı dosya/modül olarak kaydedilir.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- Aynı örnek tekrar kullanıldığında tek specialization; yanlış ABI/policy kombinasyonu ret, mono/erasure sonuçları aynı.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U074 — Generic LIBTYPE ve varyant şeması
BSS satır 5473–5532 · Karar bağlantısı: **D30-18/24**

- Generic LIBTYPE yeni sürümlü parametrik schema, layout resolver ve gerçek target provider ister.
- Variants yalnız sum-type kapalı kümeyi ilan eder; record RATIONALa sahte Some/None eklenmez.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/common/number_literal.fbs` — arşivde var
- `src/interpreter/mir/mir_interp_arith.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- V1 RATIONAL MIR kabulü sürer; size formülü stringinin size0a düşmesi ret; generic provider programı gerçek sonuç verir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U075 — Lambda capture, closure ve kaçış
BSS satır 5533–5588 · Karar bağlantısı: **D30-18/24**

- Capture BYVAL kopya, BYREF borrow, BYSHARED senkronize paylaşım sözleşmesidir.
- Closure çağrısı ile oluşturma anı ayrılır; env kaçarsa ownerlı depoya taşınır, sarkan yerel referans ret.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Lambda yaratıldıktan sonra BYVAL değişkeni değişince eski kopya görülür; BYREF mutation izinli ömürde doğru, kaçışta ret.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U076 — STREAM, SNAPSHOT, MAP/FILTER/TAKE/SKIP
BSS satır 5589–5644 · Karar bağlantısı: **D30-18/24**

- MAP/FILTER/TAKE/SKIP lazy plan düğümü üretir; kaynak tüketilene kadar kullanıcı işlevi çalışmaz.
- Varsayılan tek tüketim, açık snapshot/replay çok tüketim; mutation epoch ile snapshot-id ayrıdır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- TAKE0 kaynak Next çağırmaz; 1..4 map×2 filter>4 zinciri6/8; ikinci tek-tüketim kullanımı açık hata.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U077 — REDUCE ve terminal tüketim
BSS satır 5645–5698 · Karar bağlantısı: **D30-18/24**

- REDUCE terminal tüketicidir ve accumulator döndürür.
- Init kaynak boşken sonuç olur; her accepted item bir kez accumulatora katılır; gövde hatası kaynak cleanupını tetikler.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- 1..4 map×2 filter>4 reduce0→14; boş→0; hata öğesinden sonraki yan etkiler oluşmaz ve Close tek1.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U078 — FOR AWAIT ve açık owner scope
BSS satır 5699–5757 · Karar bağlantısı: **D30-22**

- N03 yeni TASKSCOPE açık owner sınırıdır; SPAWN bu lexical ownerda doğar, legacy TASK dönüşü korunur.
- FOR AWAIT giriş üyeliğini dondurur; completion sırası ve INDEX giriş sırası ayrıdır.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Birden çok g arasında owner rastgele seçilmez; yeni scope dışına task kaçışı/ADOPT kapanan hedef ret, eski fonksiyon geçer.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U079 — SUPERVISOR/FAIL_FAST/COLLECT_ERRORS
BSS satır 5758–5813 · Karar bağlantısı: **D30-22**

- SUPERVISOR kardeşleri sürdürür; FAIL_FAST iptal ister ve gerçekten biteni bekler; COLLECT_ERRORS tüm seçili hataları toplar.
- Yeni OUTCOME hata tüketimi ile eski RESULT/JOIN fatal APIleri ayrıdır.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- Bir hata+iki uzun iş üç modda ilan edilmiş trace üretir; cancel isteği completed sanılmaz, gözlenmeyen hata scope kapanışında görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U080 — Anonim değer üreten PIPE bloğu
BSS satır 5814–5871 · Karar bağlantısı: **D30-19**

- Anonim PIPE girişi bir kez bağlar ve YIELD typed sonuç verir.
- İç DIM/IF/TRY/döngü ve nested fonksiyonlar lexical/type/ömür kurallarıyla birleşir; RETURN dış fonksiyonadır.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- INPUT4→YIELD8; negatif→erken0; iç FOR BREAKi PIPEı bitirmez; eski named PIPE corpus aynı.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U081 — REQUIRES/ENSURES/INVARIANT ve OLD
BSS satır 5872–5927 · Karar bağlantısı: **D30-25**

- Saf REQUIRES giriş, OLD snapshot giriş, ENSURES başarılı çıkış, INVARIANT dış public sınırda uygulanır.
- Yeni kontratlar varsayılanON; OFF açık manifestli; safety kontrolleri asla kontrat diye kapatılmaz.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Bakiye100 çek60→true/40; çek160→false/100; kontratta yan etkili çağrı ret; OFF programın iş yan etkilerini değiştirmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U082 — TABLE/FROM/WHERE/SELECT/JOIN/GROUP/ORDER
BSS satır 5928–5987 · Karar bağlantısı: **D30-27**

- TABLE ataması eager materialized snapshot; storage provider ile paylaşılabilir.
- Query WHERE yalnız TRUE, grouping şema/tipli, aggregate empty kuralları açıktır; ORDER BY olmadan sıra taahhüdü yoktur.

Kart kaynak yolları:
- `src/common/type_abi.fbs` — arşivde var
- `src/type_binding/type_kinds.fbs` — arşivde var
- `src/common/iterator_contract.fbs` — arşivde var
- `src/semantic/iterator_lowering.fbs` — arşivde var
- `src/semantic/library_type_contract.fbs` — arşivde var

Kartın kabul kapısı:
- NULL predicate satırı atar; boş COUNT0/SUMNone; invalid kolon ve ungrouped projection ret; aynı ORDERBY bağı stabletie üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U083 — OBSERVABLE/SUBSCRIBE ve reaktif yaşam
BSS satır 5988–6044 · Karar bağlantısı: **D30-26**

- Observable subscription ownerlıdır; varsayılan boundedFIFO256, taşmada açık hata.
- Callback kuyruk kilidi dışında; DISPOSE idempotent, self-dispose çalışan callbacki kendi üstünde bekletmez.

Kart kaynak yolları:
- `native/uxb_runtime/uxb_runtime_task_v2.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir
- `src/codegen/x64/mir_x64_task_v2.fbs` — arşivde var
- `native/uxb_runtime/uxb_runtime_sync.cpp` — bu çıkarılmış metin ağacında yok / ikili veya harici olabilir

Kartın kabul kapısı:
- 256kapasite dolulukta sessiz drop yok; unsubscribe sonrası yeni callback yok; terminalERROR/COMPLETE tek1 ve kaynaklar bırakılır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U084 — EFFECTS ve yetenek analizi
BSS satır 6045–6099 · Karar bağlantısı: **D30-26**

- Yerel effectler callgraph/SCC ile çıkarılır; public/FFI imzası registry effectleri ilan eder.
- Legacy imza UNKNOWN kalır; yeni saf/kısıtlı alanda UNKNOWN açıkça çözülmeden çalışmaz.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- Recursive saf çağrılar boş effect; callbackFILE_WRITE üst çağrıya yayılır; eksik host ön tanı, eski program kendiliğinden ret olmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U085 — 23 paradigmanın iç içe birlikte kullanımı
BSS satır 6100–6162 · Karar bağlantısı: **D30-21/28/30/31**

- 23 alanın hiçbiri tasarım birleşti diye düşürülmez.
- Her uygun gövde typed kontrol/işlev/veri bileşimlerini çalıştırır; geçersiz lexical transferi kabul etmek birleşebilirlik sayılmaz.

Kart kaynak yolları:
- `src/semantic/mir_lower_expr.fbs` — arşivde var
- `src/semantic/mir_lower_stmt_core_split.fbs` — arşivde var

Kartın kabul kapısı:
- OOP+generic+lambda+stream+task+PIPE+kontrat+query tek program ve hata/cancel varyantı; her hedef/host sonucu ve cleanup görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U086 — Kaynak izi, debugger ve IDE tanıları
BSS satır 6163–6216 · Karar bağlantısı: **D30-21/28/30/31**

- Tanı/debug source map yeni genişletilmiş kaynak/META origin ve async scope kimliğini taşır.
- Hatalı debugger metadata program yürütmesini değiştirmez; unavailable değer uydurma0 olmaz.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- Template içi hata özgün satıra, task içi hata worker+scopea bağlanır; optimize edilmiş yok değer açık unavailable görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U087 — V2 kitap, RAG ve koordinasyon kaydı
BSS satır 6217–6270 · Karar bağlantısı: **D30-21/28/30/31**

- V2 ana kitap kaynak şablonlarından ve hashli güncel sonuçlardan üretilir.
- RAG/indeks tarihli kaynak ve statüye döner; kaynak sayısı veya eski cache başarı sayılmaz.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- Değişen komut açıklaması kaynağı+güncel test kimliğiyle kitapta görünür; özetlenen eski karar geri açılabilir bağlantı taşır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

## U088 — Paketleyici, kütüphane kaynakları ve kanıt dağıtımı
BSS satır 6271–6327 · Karar bağlantısı: **D30-21/28/30/31**

- Paketleyici modül/kütüphane köklerini izinli kapsamda birer kez toplar; byte sınırı gerçek UTF8 boyutuyla uygulanır.
- Her parça kaynak/hash/başlık ve yeniden kurma manifesti taşır.

Kart kaynak yolları:
- `src/main_program_entry.fbs` — arşivde var
- `src/common/diagnostic_schema_data.fbs` — arşivde var
- `src/cli/cli_registry_adim41.fbs` — arşivde var

Kartın kabul kapısı:
- 2MiB hedefte her parça sınırda, eksik/çift/bozuk modül0; kütüphaneler manifestte ayrı görülür, KB boş yükleme kod yok sanılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

