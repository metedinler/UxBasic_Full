# uXBasic Son Dil Sözleşmesi ve Eleştirel Tasarım Denetimi

**Tarih:** 16 Kasım 2026  
**Kapsam:** Lexer ve dil yüzeyi, önişlemci, deyimler, işlevler, işleçler, veri tipleri ve dönüşümler, veri yapıları, yineleme, OOP, görevler, birinci sınıf kütüphane tipleri, adresleme, JS/WASM ve native hedefler.

Bu belge uXBasic'in dil kurallarını yalın ve tek bir sözleşme biçiminde anlatır. Dilin kuralı ile bugün kaynakta görülen durum ayrı bölümlerde tutulur. Bir özelliğin lexer veya parser tarafından tanınması, her hedefte çalıştığını kanıtlamaz.

Ortak hedef ilkesi şudur: aynı program AST, canonical MIR, native x64, eski AST-x64, JavaScript ve WASM yollarında aynı dil anlamını verir. Kaynak hatası varsa aynı hata sınıfı ve kararlı hata kodu kullanılır. Bir hedef özelliği sağlayamıyorsa sessizce yanlış değer üretmez; ortak hedef-yetenek hatası verir. Runtime’da ortaya çıkabilecek hata derleme zamanı hatası gibi gösterilmez; fakat iki hata da ortak hata ailesine bağlanır.

## 1. Dilin çalışma yolu

Kaynak şu sırayla anlam kazanır:

1. **Lexer:** Harf, sayı, dizgi, işleç ve deyim başı sözcüklerini tanır.
2. **Önişlemci:** INCLUDE, sabit, koşullu derleme ve derleme zamanı yönergelerini işler.
3. **Parser:** Kaynağı AST ağacına çevirir.
4. **Tip ve anlam denetimi:** Ad, tip, dönüşüm, çağrı, akış ve sahiplik kurallarını doğrular.
5. **Canonical MIR:** Tüm hedeflerin paylaşacağı ortak ara komutları üretir. Kütüphane işlemleri çözülmüş işlem kimliği taşır.
6. **Hedef yürütücüsü:** AST/MIR yorumlayıcısı, native x64, JavaScript veya WASM aynı MIR anlamını uygular.
7. **Runtime ve host sağlayıcısı:** Dosya, konsol, ağ, bellek, görev ve kütüphane kaynaklarını yönetir.

Bir işleç veya deyim, yalnız lexer’da tanındığı için tamamlanmış sayılmaz. Parser, semantic, MIR, her hedef, runtime ve tanı yolu aynı sözleşmeyi taşır.

## 2. Eleştirel inceleme: karar gerektiren uyuşmazlıklar

| Bulgu | Neden sorun | Düzgün yön |
|---|---|---|
| 10 Kasım başlangıcında scalar EACH değerleri AST'de Integer olarak saklanıyordu; 17 Kasım P11/P12 dar düzeltmesi ölçüldü | Ondalık/metin kaybı üç sessiz yanlış hücre oluşturuyordu. Typed ExecValue ve legacy typed snapshot ile bu üç hücre düzeldi; aynı taban 43/48 oldu. | Tam model regresyonu ve I64/U64 web taşıyıcı kapıları açık kalır; güncel durum P11/P12 uygulama/kanıt raporundadır. |
| FOR EACH ve DO EACH snapshot kuralı kaynak türüne göre değişiyor | LIST/DICT/SET snapshot alırken dizi elemanları canlı okunuyor; metin kaynağı başta alınıyor. 10 Kasım denetimi özellikle dizi için genel snapshot kararı olmadığını söylüyor; her diziye O(n) kopya yüklemek RAM gerilemesi olabilir. | Dizi snapshot/live kuralı ayrı karara bağlanmalı. Iterator descriptor kaynak başına bound, mutation ve snapshot capability taşır; mevcut doğru array davranışı karar verilmeden değiştirilmez. |
| SET üyeleri metinken sayısal loop değişkeni otomatik VAL ile dolduruluyor | Bu, S-738 “metin sayıya örtük dönüşmez” kararıyla çelişir; bozuk metin önek olarak okunabilir. | Döngü bağlayıcısı üyeyi otomatik sayıya çevirmemeli. Kullanıcı açık VAL(member) yazar veya SET<T> üyesiyle aynı statik tipi kullanır. |
| Generic koleksiyon hedefi ile canlı registry imzaları ayrışıyor | SETHAS/SETADD/SETREMOVE yalnız STRING alıyor; LISTGET/DICTGET OBJECT veriyor. LIST<T>/DICT<K,V>/SET<T> tipi bu imzalarla statik tipini kaybeder. | Tip bağlama katmanı generic T/K/V’yi bilir; canonical MIR provider’a çözülmüş tip aktarır. Legacy handle çağrıları uyumluluk wrapper’ı olur. |
| ^ ile XOR aynı işleme kanonikleşiyor ama öncelikleri farklı | ^ önceliği 70, XOR 45. Aynı işlem farklı yazıldığında ifade ağacı değişir. | ^, XOR’un gerçek aliasıysa aynı öncelikte bağlanır; kuvvet ** ile kalır. |
| Tekil eksi kuvvetten daha sıkı bağlanıyor | -2 ** 2 bugünkü kuralla 4 olur. Matematikte yaygın okuma -4’tür. | Kuvvet tekil eksi işaretinden önce çalışır: -(2 ** 2)=-4; (-2) ** 2=4. |
| Çoklu kalıtımın elmas kuralı iki belgede ters | S-555 ortak G tabanını bir kez saklar; BSS N15 iki yol için iki ayrı G alt nesnesi öneriyor. Alan, kurucu, yıkım, RTTI ve ABI değişir. | S-555’teki “ortak taban bir kez” kararı korunacaksa N15’in iki kopyalı modeli onaylanmış karar sayılamaz. |
| TypeDescriptor tek kategori alanına farklı eksenleri koyuyor | SCALAR/RECORD/CLASS temsil sınıfı; LIBRARY kodun kaynağı; MANAGED yaşam; ITERABLE yetenek. Aynı listede eşdeğer kavramlar değiller. | Temsil sınıfı, yetenekler, lifecycle ve provider kaynağı ayrı alanlar olur. RATIONAL kütüphane sağlayıcılı bir value/numeric tip olabilir. |
| LIBTYPE sanki BASIC kaynak komutuymuş gibi gösteriliyor | 14 Ekim tasarımı library type’ı manifest ve operation registry ile kaydediyor; kaynakta sıradan tip adı kullanılıyor. Gereksiz bir reserved word parser yüzeyini büyütür. | LIBTYPE manifest/SDK sözleşmesi olarak kalır. Kullanıcı RATIONAL/MATRIX gibi adı kullanır; yeni bir BASIC komutu ancak gerçekten kaynakta ihtiyaç varsa tanımlanır. |
| TYPE ve STRUCT aynı layout anlamını taşıyor | İki ad aynı alan kaydıysa kullanıcı için iki benzer bildirim öğrenme yükü doğar; farklıysa ABI/packing farkı belirsiz kalır. | STRUCT yalnız uyumluluk aliasıysa bunu açıkça yaz; farklı C yerleşimi varsa ayrı yerleşim/ABI niteliğiyle göster, ikinci type modeline dönüştürme. |
| NONE hem dilde hem manifestte kullanılıyor | Kaynak dilinde yokluk, manifestte “DROP sağlayıcısı yok” anlamına geliyor. Aynı kelime iki ayrı sözleşme taşıyor. | Manifest metadata’sında NO_PROVIDER/UNMANAGED gibi ayrı değer kullanılır. Kaynak NONE yalnız yokluk değeridir. |
| NAN sayısal özel değer ile parse hatası sonucu birbirine karışıyor | NAN bir F64 sayısıdır; parse başarısızlığı VAL sonucu NAN yapılırsa VAL("abc") ile metinde geçerli NAN yazımı aynı gözlemlenebilir sonuca düşebilir. | VAL’ın gevşek uyumluluk davranışı ve tam denetimli Parse<T> ayrı olmalı. Parse hata nedenini RESULT/ERROR ile taşır; NAN sayısal değer olarak kalır. |
| OPTION, RESULT, ERROR, TASK ve OUTCOME üst üste biniyor | Yokluk, beklenen başarısızlık, istisna ve asenkron sonuç tek kavram gibi büyüyebilir. RESULT varken OUTCOME ikinci zarf yaratır. | OPTION<T> yokluğu, RESULT<T,E> beklenen hatayı, ERROR atılan hatayı, TASK<T> işi temsil eder. OUTCOME ancak RESULT’i karşılamadığı gösterilirse eklenir. |
| CINT ve CLNG aynı I32 sonucunu ve aynı yuvarlamayı taşıyor | Adlar farklı genişlik izlenimi verir, registry ikisini de I32 ve ties-to-even yapar. | Ya CLNG ayrı genişlik kazanır, ya açık uyumluluk aliası olur. Genişlik isteyen I64(x) yazar. |
| PTR TO T iki ayrı tasarımda farklı güvenlik anlamı taşıyor | BSS N13 bunu adres+ölçek pointer’ı, checked REF’i ise bounds/generation/lease referansı sayıyor; 14 Ekim metni tipli PTR için provenance da söylüyor. | PTR TO T yalnız tip ve stride garantisi mi, provenance/ömür de mi taşır açıkça kararlaştırılmalı. Bounds güvenliği isteniyorsa ayrı REF adında kalır; native pointer, WASM offset ve 6502 ADDR16 birbirine çevrilmez. |
| 124 önişlemci adı ile 37 META komutu aynı public yüzey gibi duruyor | AST/MIR yama, compiler bootstrap ve pass kayıtları BASIC uygulama diline gereksiz araç yüzeyi taşır. | Dil yalnız gerekli derleme zamanı deyimlerini içerir; compiler geliştirme işlemleri CLI/SDK aracı olur. |
| Ham PTR ile 6502 sanal adresi aynı tür sanılabilir | PTR native süreç adresidir; WASM adresi linear-memory offset, 6502 adresi 16 bit emüle alan olabilir. | PTR host adresidir; PTR TO T tipli adrestir. 6502 için gerekiyorsa ayrı emüle MemorySpace/ADDR16 kullanılır. |
| S-107 string kod noktası hedeflerde farklı iç birimlerle ilerliyor | UTF-8’de 1–4 bayt, JS’de 1–2 UTF-16 birimi gerekir. WASM’da CPLEN için doğrudan kaynak eşlemesi bulunmadı. | Dil Unicode scalar değerini tanımlar; hedef adaptörü UTF-8/UTF-16 iç adımını gizler. |
| VALINT son karar yönüyle çelişiyor | Registry ve undefined-call listesi adı tanıyor; çalışan uygulama yolu yok. Yeni özellik olarak eklenmesi istenmiyor. | Kullanıcı fonksiyonu gibi belgelenmez; eski registry girişi temizlenir veya açık unsupported olur. |
| Iterator yorumları kendi içinde eski bilgi taşıyor | MIREachSingleListInfo yorumu DICT/SET desteği yok derken aynı dosyada bu türler için lowerer bulunuyor. | Kod yorumları ve durum defteri güncel davranışa göre düzenlenir. |
| DERIVE iki ayrı iş gibi kullanılıyor | META kataloğunda compiler generator talimatı; tip tasarımında ise olası otomatik trait/MAGIC üretimi anlamına gelebilir. | Compiler kaynak üretme komutu ile kullanıcı tipi için DERIVE EQ/HASH aynı sözcük ve güvenlik modeli olmamalı; birinin adı ve kapsamı kararlaştırılmalı. |

### Sağlam ve korunması gereken yönler

- Her veri tipi için derleyici çekirdeğine ayrı IF yığını eklememek doğrudur.
- Tip kimliği, fiziksel yerleşim, sahiplik, işlemler, ABI ve sağlayıcı bilgisini descriptor’da taşımak doğrudur.
- Tip çözümünü MIR’de bir kez yapmak ve backend’lere yeniden isim çözümletmemek doğrudur.
- Raw PTR’nin bayt aritmetiğini typed pointer’dan ayırmak doğrudur.
- 6502’nin her işlem kodunu BASIC’e eklemek yerine adres hesaplarını PEEK/POKE ve normal aritmetikle kurmak doğrudur.

## 3. Deyim yüzeyi

### Bildirimler ve modüller

| Aile | Sözcükler | Görev |
|---|---|---|
| Değişken/sabit | DIM, STATIC, CONST, REDIM, PRESERVE | Saklama alanı, tip, başlangıç ve yeniden boyutlandırma. |
| Tip | TYPE, STRUCT, UNION, ENUM, TYPEDEF | Kayıt, yerleşimli yapı, ortak depolu alanlar, sabit kümesi ve tip eş adı. |
| Nesne | CLASS, ABSTRACT, FINAL, SEALED, INTERFACE | Nesne, erişim ve davranış sözleşmesi. |
| Yordam | DECLARE, SUB, FUNCTION | Ön bildirim, değer döndürmeyen yordam ve değer döndüren yordam. |
| Varsayılan tip | DEFINT, DEFLNG, DEFSNG, DEFDBL, DEFEXT, DEFSTR, DEFBYT | Açık tip verilmemiş adlar için varsayılan tür. |
| Metin | SETSTRINGSIZE | Eski varsayılan/sabit metin depolamasının boyutu. |
| Modül | INCLUDE, IMPORT, MODULE, NAMESPACE, USING, ALIAS, MAIN | Dosya ve modül bağlama, ad alanı ve giriş noktası. |
| Kütüphane tipi | RATIONAL, MATRIX gibi tip adları | Paket manifesti descriptor/provider sözleşmesini yükler; sıradan BASIC programında bu adlar normal tip gibi kullanılır. |

TYPE/STRUCT aynı kayıt yerleşimini paylaşabilir; UNION alanları aynı başlangıç adresini paylaşır. CLASS, C ABI kaydı veya POD değildir.

### Akış ve hata

| Deyim | Görev |
|---|---|
| IF / ELSEIF / ELSE / END IF | Koşullu seçim. |
| SELECT CASE / CASE / CASE ELSE / END SELECT | Değer, aralık ve karşılaştırma seçimi; ilk eşleşme çalışır, fall-through yoktur. |
| FOR / TO / STEP / NEXT | Sayısal sayaç döngüsü. STEP sıfır olamaz. |
| WHILE / WEND | Başta koşulu sınanan döngü. |
| DO / LOOP / UNTIL | Başta/sonda koşul sınanan veya koşulsuz döngü. |
| FOR EACH / DO EACH | Değer listesi veya tanımlı iterator üzerinde dolaşma. |
| EXIT / CONTINUE | En yakın uygun döngü/akış bloğundan çıkma veya sonraki tura geçme. |
| GOTO / GOSUB / RETURN | Etiket geçişi ve yordam dönüşü; RETURN bağlama göre işlev değeri veya GOSUB dönüşüdür. |
| TRY / CATCH / FINALLY / THROW | Hata yakalama, temizlik ve hata yükseltme. |
| ASSERT / CHECK | Koşul ve invariant denetimi. META CHECK ile runtime CHECK farklıdır. |
| DELETE | Nesne/kaynağın yaşam döngüsünü kapatma. |
| LOCK / END LOCK | Paylaşılan kaynağı koruma. |
| UNSAFE / END UNSAFE | Denetlenmeyen bellek/ABI işlemlerinin açık sınırı. |

### Konsol, dosya, bellek, görev

- Konsol: PRINT, INPUT, LOCATE, COLOR, CLS.
- Dosya: OPEN, CLOSE, GET, PUT, SEEK, PRINT #, INPUT #, EOF, LOF.
- Bellek: PEEK/PEEKB/PEEKW/PEEKD/PEEKQ/PEEKS; POKE/POKEB/POKEW/POKED/POKEQ; MEMCOPYB/W/D/Q; MEMFILLB/W/D/Q; VIRTUAL, SETNEWOFFSET.
- Adresler: VARPTR, SADD, STRPTR, WSTRPTR, LPTR, CODEPTR, CASTPTR.
- Görev: EVENT, PIPE, THREAD, PARALEL, SLOT, ON, OFF, TRIGGER, SPAWN, TASK, TASKGROUP, MUTEX.
- Basit değişim: INC, DEC, ++, --, RANDOMIZE.
- INLINE gömülü hedef kodudur; taşınabilir BASIC deyimi değildir.

Bir sözcüğün parser handler’ı olması, tüm hedeflerde uygulandığını göstermez. Eksik hedef yolu açık tanı üretir.

### Konsol ve zaman için eski uzantı tasarımları

PALETTE planındaki olası yazımlar:

- PALETTE index, red, green, blue: palet girişini üç 0–255 kanalla değiştirir.
- PALETTE index, packedRGB: eski planın packed değeri düşük byte R, sonra G, sonra B düzenindedir.
- PAL(index): seçili palet değerini okur.
- RGB(r,g,b): aynı paket düzeninde packed değer verir. RGB(255,0,0)=255; RGB(0,255,0)=65280.
- QBCOLOR(6): klasik palet kahverengisi (170,85,0), paket değeri 21930.
- PALETTE USING colors: önceki metinde önişlemci/makro uyarlaması; gerçek çekirdek komutu olup olmadığı karara açık.

Eski öneride 256 giriş vardır: 0–15 EGA, 16–231 renk küpü, 232–255 gri ton. Bu PALETTE çekirdek komutu, PAL okuması ve host etkisi canlı kaynakta tamamlanmış değildir. COLOR text foreground/background davranışı ile grafik kütüphanesinin RGBA32 rengi aynı kodlama sayılmamalıdır. Sınır dışı kanal/indeks sessizce maskelenmemeli; host bu yeteneği vermiyorsa ortak capability tanısı verilmelidir. ANSI kaçış kodu basmak PAL tablosu değildir.

SLEEP n eski terminal paketinde saniye yönünde yazılmıştır; milliseconds kullanan OS API’si doğrudan aynı anlama gelmez. SLEEP 0’ın yield mi, hemen dönüş mü olduğu; negatif/NaN/büyük süre, iptal, CPU tüketimi, JS event loop ve WASM host import davranışı karara açık. TIMER döngüsüyle busy-wait yapmak gerçek OS sleep değildir. Bu yüzden söz dizimi SLEEP 0.25 olsa bile birim ve sonuç sözleşmesi onaylanmadan kullanıcıya tamamlanmış komut diye yazılmaz.

## 4. Önişlemci ve META

Önişlemci derleme zamanında çalışır. Kayıtlı her yönerge ad/alias, argüman şeması, faz, girdi/çıktı, yan etki, hedef yeteneği, kaynak kökeni, hata kodu ve sınır bütçesi taşır.

Faz sırası: yapılandırma ve hedef → koşullu derleme/include → makro ve sabitler → AST/sembol → tiplenmiş AST → MIR → çıktı/artifact → karşılaştırma/rapor. Bir yönerge daha sonraki faz verisini göremez. Dosya üretimi izinli kökün dışına çıkamaz. Patch önizleme, doğrulama ve uygulama adımlarına ayrılır; derleyici kendini sessizce değiştirmez.

9 Kasım katalogunda 124 raw önişlemci adı sayılıyor. Katalog, aynı davranışın tüm hedeflerde çalıştığı anlamına gelmez:

- Temel koşul/ad: DEFINE, MACRO, UNDEF, IF, IFN, IFC, ELIF, ELSE, ENDIF, INCLUDE, ALIAS, SET, EVAL.
- Yapılandırma: PROFILE, CONFIG_FILE, PATH_ALIAS, LOCK_META, DUMP_META, SOURCE_MAP, EMITNOTE, ENV, DEPRECATED.
- Şablon/döngü: TEMPLATE, TEMPLATE_BEGIN, TEMPLATE_END, TEMPLATE_USE, FOR, FOREACH, ENDFOR, ENDFOREACH, NEXTMETA, REPEAT, ENDREPEAT, UNTILMETA.
- Akış: BREAK, CONTINUE, EXPANDLIMIT, ASSERT_META, WARN_META.
- Hedef/ortam: TARGET, PLATFORM, DESTOS, NOZEROVARS, SECSTACK, REQUIRE_HOST_BINDING, SAFE_PATHS, CAPABILITY.
- Varlık/dosya: MINIFY, FINGERPRINT_ASSETS, HASHFILE, COPY_DIR, EMBEDTEXT, EMBEDBASE64, LICENSEFILE, ASSET_ROOT, ASSET_COPY, ASSET_FILE, ASSET_IMAGE, ASSET_AUDIO, ASSET_REQUIRE, REQUIRE_ASSET.
- Web/çıktı: HTMLIMAGE, HTMLAUDIO, CSS_RULE, CSS_IMPORT, MD_SAFE, MD_CSS, JS_LINE, HTML_LINE, CSS_LINE, JSON_SET, SECTION, ENDSECTION.
- Bloklar: JS_BEGIN/END, WAT_BEGIN/END, WAT_FUNC_BEGIN/END, WASM_HOST_JS_BEGIN/END, HTML_BEGIN/END, CSS_BEGIN/END, JSON_BEGIN/END, JSON_ARRAY_BEGIN/END, MD_BEGIN/END, ENDCOMP, ERRORENDCOMP.
- Manifest/paket: MANIFEST_SET, MANIFEST_REQUIRE, WAT_IMPORT, WAT_EXPORT, BUNDLE_NAME, BUNDLE_VERSION, BUNDLE_ID, AUTHOR, LICENSE, BUILD_ID, SANDBOX_ROOT, BROWSER_ENTRY, SCRIPT_ENTRY, STYLE_ENTRY, DATA_JSON, CSP, SECURITY_NOTE, EXPORT_BASIC, API_ENDPOINT, ROUTE, HOST_IMPORT.
- Üretim/test kaydı: GEN_FILE, FEATURE, TEST_EXPECT, DOC, GEN_BLOCK, GEN_END, INFOMETA, ALLOW_RAW_JS, ALLOW_RAW_WAT.

37 META önerisi şu kümelerdedir: META/ATTR/MIR/PP_RUN; LET/META_FUNCTION/META_RETURN/CALL_META; META_IMPORT/META_EXPORT; COMMAND_REGISTER/COMMAND_ALIAS; GENERATOR_REGISTER/GENERATE/DERIVE; QUERY/VALIDATE_META; EMIT_SOURCE/EMIT_UNIT/EMIT_ARTIFACT; STAGE_AST_PATCH/STAGE_MIR_PATCH/CHECK_PATCH/COMMIT_PATCH; REGISTER_PASS/RUN_PASS/INVALIDATE_META; DEPENDS_ON/CACHE_KEY/TRACE_META/EXPLAIN_META; REGISTER_CHECK/RUN_CHECK/COMPARE_TARGETS; PROPOSE_PATCH/BOOTSTRAP_CHECK.

AST/MIR transaction, compiler patch ve bootstrap, compiler geliştirici araçlarıdır. Dilde kalmaları için BASIC programcısının hangi program sorununda kullanacağı ve çalışma güvenliği gösterilmelidir.

### Katalogdaki 124 ham önişlemci adının tamamı

Bu adlar 9 Kasım katalogunda sayılan adlardır; her biri her hedefte tamamlanmış dil özelliği değildir.

DEFINE, MACRO, UNDEF, IF, IFN, IFC, ELIF, ELSE, ENDIF, INCLUDE, ALIAS, SET, EVAL, PROFILE, CONFIG_FILE, PATH_ALIAS, LOCK_META, DUMP_META, SOURCE_MAP, EMITNOTE, ENV, DEPRECATED, TEMPLATE, TEMPLATE_BEGIN, TEMPLATE_END, TEMPLATE_USE, MINIFY, FINGERPRINT_ASSETS, HASHFILE, COPY_DIR, EMBEDTEXT, EMBEDBASE64, LICENSEFILE, HTMLIMAGE, HTMLAUDIO, CSS_RULE, CSS_IMPORT, MD_SAFE, MD_CSS, BREAK, CONTINUE, INFOMETA, ALLOW_RAW_JS, ALLOW_RAW_WAT, SAFE_PATHS, REQUIRE_HOST_BINDING, ASSERT_META, WARN_META, TARGET, OUTDIR, ASSET_ROOT, EXPANDLIMIT, ASSET_COPY, ASSET_FILE, ASSET_IMAGE, ASSET_AUDIO, ASSET_REQUIRE, MANIFEST_SET, MANIFEST_REQUIRE, WAT_IMPORT, WAT_EXPORT, JS_LINE, HTML_LINE, CSS_LINE, JSON_SET, SECTION, ENDSECTION, JS_BEGIN, JS_END, WAT_BEGIN, WAT_END, WAT_FUNC_BEGIN, WAT_FUNC_END, WASM_HOST_JS_BEGIN, WASM_HOST_JS_END, HTML_BEGIN, HTML_END, CSS_BEGIN, CSS_END, JSON_BEGIN, JSON_END, JSON_ARRAY_BEGIN, JSON_ARRAY_END, MD_BEGIN, MD_END, FOR, FOREACH, ENDFOR, ENDFOREACH, NEXTMETA, REPEAT, ENDREPEAT, UNTILMETA, PLATFORM, DESTOS, NOZEROVARS, SECSTACK, ENDCOMP, ERRORENDCOMP, BUNDLE_NAME, BUNDLE_VERSION, BUNDLE_ID, AUTHOR, LICENSE, BUILD_ID, SANDBOX_ROOT, BROWSER_ENTRY, SCRIPT_ENTRY, STYLE_ENTRY, DATA_JSON, CSP, SECURITY_NOTE, CAPABILITY, EXPORT_BASIC, API_ENDPOINT, ROUTE, REQUIRE_ASSET, HOST_IMPORT, GEN_FILE, FEATURE, TEST_EXPECT, DOC, GEN_BLOCK, GEN_END.

### 37 META adayının sınırı

META, ATTR, MIR ve PP_RUN; LET, META_FUNCTION, END_META_FUNCTION, META_RETURN ve CALL_META; META_IMPORT ve META_EXPORT; COMMAND_REGISTER ve COMMAND_ALIAS; GENERATOR_REGISTER, GENERATE ve DERIVE; QUERY ve VALIDATE_META; EMIT_SOURCE, EMIT_UNIT ve EMIT_ARTIFACT; STAGE_AST_PATCH, STAGE_MIR_PATCH, CHECK_PATCH ve COMMIT_PATCH; REGISTER_PASS, RUN_PASS ve INVALIDATE_META; DEPENDS_ON, CACHE_KEY, TRACE_META ve EXPLAIN_META; REGISTER_CHECK, RUN_CHECK ve COMPARE_TARGETS; PROPOSE_PATCH ve BOOTSTRAP_CHECK.

Bu 37 ad compiler-meta taslağıdır. Yazım ve etki şemaları 9 Kasım katalogundaki 18.2 başlıklarında tanımlanmıştır; uygulama dili yüzeyine otomatik eklenmiş sayılmaz. Kaynak üretimi, AST/MIR yaması, pass kaydı ve bootstrap karşılaştırması compiler SDK/CLI işi olarak kalırsa normal BASIC programı güvenilmeyen kendi derleyici yamalarını çalıştırmaz. META programcının gerçek runtime sorununu çözen küçük bir özellik olarak kalmadıkça 124+37 adın tamamını public sözcük yapmak gereksiz dil yüküdür.

## 5. İşlevler ve beklenen sonuçlar

İşlev adları harf duyarsızdır. Tip çıkarımı sonucu kaynak ifadeye bağlanır; aynı kaynak için hedefe göre değişmez.

### Matematik ve dönüşüm

| İşlev | Girdi ve sonuç | Anlam |
|---|---|---|
| ABS(x) | sayı → mutlak değer | İşareti kaldırır. |
| SGN(x) | sayı → I32 | Negatif -1, sıfır 0, pozitif 1. |
| SIN/COS/TAN/ATN | sayı → F64 | Açı radyandır. |
| LOG(x) | sayı → F64 | Doğal logaritma; x<=0 alan hatası. |
| EXP(x) | sayı → F64 | e üzeri x. |
| SQR(x) | sayı → F64 | Karekök; negatif değer hata. SQRT kaldırıldı (TIP-P6, 2026-11-22). |
| POW(x,y), x ** y | sayı×sayı → sayı | Kuvvet; negatif üs/aralık kuralı ortaktır. |
| INT(x) | sayı → I32 | Aşağı yuvarlar; INT(-2.1)=-3. |
| FIX(x) | sayı → I32 | Sıfıra doğru keser; FIX(-2.1)=-2. |
| CINT/CLNG(x) | sayı → I32 (canlı registry) | En yakın tamsayı; yarımda çifte: 2.5→2, 3.5→4. İki adın ayrı genişlik olduğu varsayılmaz. |
| CSNG(x) | sayı → F32 | F32’ye yuvarlar. 16777217, F32’de 16777216 olur. |
| CDBL(x) | sayı → F64 | F64’e çevirir. |
| I8/U8/I16/U16/I32/U32/I64/U64(x) | sayı → seçilen tamsayı | Açık cast; overflow/NaN/sign davranışı ortak. |
| F32/F64/F80/F128(x) | sayı → float | Açık duyarlık dönüşümü. |
| BIGINT/BIGF/BIGD/BALL(x) | sayı → wide type | Sağlayıcı, hassasiyet ve yaşam döngüsü korunur; F64 ara değeri hassasiyeti bozmaz. |
| VALI8..VALU64, VALF32, VALF64(s [, out [, LAX]]) | metin → T | Katı okuma; hata 6101/6102/6103 (P2). VAL ve VAL(OF T, ..) kaldırıldı (TIP-P6). |
| STR(x) | değer → STRING | Yerel ayardan bağımsız tanımlı yazım üretir. |
| HEX/OCT/BIN(x) | integer → STRING | Genişlik ve negatif bit görünümü hedeflerden bağımsızdır. |
| RND([seed]) | seed/boş → F64 | Seed ve çağrı sırası belirlenmiş sonuç dizisi üretir. |
| TIMER | zaman → F64 | Saniye veya açık birim; monotonic süre mutlak saatle karışmaz. |

Integer cast yuvarlama değildir: I32(2.9)=2, CINT(2.9)=3, INT(-2.1)=-3, FIX(-2.1)=-2. STRING’den sayıya yalnız VAL veya tipli parse ile geçilir; CDBL("12") ve FIX("12") tür hatasıdır.

### Metin

| İşlev | İmza | Anlam |
|---|---|---|
| LEN(s) | STRING/WSTRING → uzunluk | Tasarım hedefi Unicode scalar sayısıdır; BYTELEN(s) gerçek depolama byte sayısını verir. UTF-16 birimi kullanıcı ölçüsü değildir. |
| BYTELEN(s) | STRING/WSTRING → byte uzunluğu | UTF-8 STRING için gerçek byte sayısı; bu işlevin tüm hedeflerdeki provider’ı ayrıca gerekir. |
| CPLEN(s,pos) | metin+konum → iç kod birimi genişliği | Iterator/runtime yardımcısıdır; kullanıcıya byte index diye sunulmaz. |
| LEFT/RIGHT(s,n) | metin ve adet → metin | Karakter birimine göre uçtan alır. |
| MID(s,start[,count]) | metin → metin | Çağrı konumu kaynak kılavuzdaki 1 tabanlı kuralı korur. |
| MID(s,start,count)=v | parça ataması | Okuma işlevinden ayrı yazma yolu. |
| INSTR([start,]s,needle) | metinler → konum | Bulunamazsa 0; başlangıç/sonuç tabanı sabit. |
| ASC(s), CHR(n) | karakter ↔ kod | İlk UTF-8 byte ile Unicode scalar birbirine karıştırılmaz; geçersiz kod için ortak hata. |
| UCASE/LCASE | metin → metin | Unicode case mapping sürümü tanımlıdır. |
| TRIM/LTRIM/RTRIM | metin → metin | Kesilen boşluk kümesi belgelenir. |
| SPACE(n) | adet → metin | Negatif adet hata; ortak üst sınır. |
| STRING(n,ch) | adet+karakter → metin | Öğeler Unicode scalar’dır; tek byte varsayımı yoktur. |

### Tip, bellek, dosya, koleksiyon

- TYPEOF(x) → tip adı; değeri değiştirmez.
- SIZEOF(type) → payload boyutu; dizi stride’ı ayrı layout bilgisi.
- OFFSETOF(type,path) → alan byte ofseti.
- LBOUND/UBOUND(array[,dimension]) → sınırlar; dimension 1 tabanlı.
- VARPTR(variable) → storage adresi; dizi stride bilgisi silinmez.
- STRPTR/WSTRPTR/SADD → string bellek adapter’ı; encoding ve ömür açık.
- CODEPTR/LPTR → kod adresi/handle; data address değildir.
- PEEKB/W/D/Q → U8/U16/U32/U64 okur; PEEK, PEEKD aliasıdır.
- PEEKS(address,length) → belirtilen encoding’le bellek aralığını metne çevirir.
- EOF/LOF, GETKEY/INKEY, CSRLIN/POS → dosya/klavye/konsol sorgusu; host yoksa capability hatası.
- LISTNEW/DICTNEW/SETNEW yeni handle oluşturur (TIP-P6; LIST_NEW/DICT_NEW/SET_NEW kaldırıldı). LISTLEN/GET/SET/ADD/REMOVE/CLEAR, DICTLEN/HAS/GET/SET/CLEAR, SETLEN/HAS/ADD/REMOVE/CLEAR değer, uzunluk veya başarı sonucu verir.
- LISTGET/DICTGET geçersiz index/key için sessiz 0/boş dönmez; ortak koleksiyon hatası üretir.

### FFI ve kütüphane API

CALL(DLL/API,...) her parametrenin ABI tipi, yönü ve sahipliğini taşır. STRING, PTR, BYREF, BYVAL ve function pointer adapter’dan geçer. Sembol bulunmadı diye 0 döndürülmez.

Noktalı kütüphane çağrısı uxmatrix.Create(...), uxjson.Parse(...) gibi görünür. Handle döndüren her çağrının açık sahibi ve Free/Close eşi vardır. Çıktı buffer’ını çağıranın açtığı API bunu imzada belirtir. Modül başlığı gerçek imzayı tanımlar.

### Canlı tip kayıt defterindeki 82 çağrı kuralı

Bu tablo kaynakta bulunan 82 tip-bağlama kaydını verir. Bu sayı dildeki bütün çağrı biçimlerinin sayısı değildir: PRINT, READ, PEEK/POKE deyimleri ve bazı operatörler ayrı parser/MIR yollarındadır. “Kayıt var” hedeflerde çalıştığını kanıtlamaz. İmza sütunu kaynak registry politikasını özetler; her hedefin gerçek sonuç türü ve tanısı aynı kalmalıdır.

| Ad | Girdi → sonuç | Beklenen iş |
|---|---|---|
| LEN | STRING → I32 | Metin uzunluğunu verir; byte mı Unicode scalar mı olduğu tek ortak kural olmalı. |
| VAL | STRING → F64 | Sayı metnini okur; geçersiz metnin, önek okumanın, boş metnin ve nan/inf yazımlarının sonucu açık karar ister. |
| VALINT | -- | Kaldırıldı (TIP-P6); yerine VALI32. |
| STR | ANY → STRING | Değerin kültürden bağımsız yazımını verir; her tip kendi biçim sağlayıcısını tanımlar. |
| LEFT / RIGHT | STRING, I32 → STRING | Soldan/sağdan istenen sayıda metin birimi verir; Unicode sayım kuralı belirlenir. |
| MID | STRING, I32 [, I32] → STRING | Başlangıç konumundan metin parçası verir; konum tabanı 1’dir. |
| INSTR | STRING, STRING → I32 | Aranan metnin başlangıç konumunu, yoksa 0 verir; başlangıç tabanı ortak olmalıdır. |
| ASC | STRING → I32 | İlk Unicode scalar’ın sayısal değerini verir; ilk UTF-8 byte’ı değildir. |
| CHR | I32 → STRING | Geçerli Unicode scalar’ı metne çevirir; geçersiz değer ortak aralık hatasıdır. |
| ABS | Sayı → F64 | Mutlak değer verir; metin argümanı ortak derleme hatasıdır. |
| SIN / COS / TAN / ATN | Sayı → F64 | Trigonometrik sonuç verir; açı birimi radyandır. |
| LOG | Sayı → F64 | Doğal logaritma; sıfır ve negatif alanı ortak hata/özel sayı kararına bağlıdır. |
| EXP | Sayı → F64 | e üzeri x sonucunu verir; taşma davranışı hedeflerden bağımsızdır. |
| SQR | Sayı → F64 | Kareköktür; negatif girdi tanı üretir. SQRT kaldırıldı. |
| RND | İsteğe bağlı seed → F64 | 0 ≤ sonuç < 1; seed ve çağrı sırası aynı diziyi üretir. |
| TIMER | Girdi yok → F64 | Monoton süre verir; mutlak takvim saati değildir. Birimi saniye olarak sabitlenmelidir. |
| SGN | Sayı → I32 | Negatifte -1, sıfırda 0, pozitifte 1. |
| INT | Sayı → I32 | Aşağı yuvarlar; INT(-2.1) sonucu -3’tür. |
| CINT / CLNG | Sayı → I32 | En yakına, yarımda çift sayıya yuvarlar; 2.5→2 ve 3.5→4. İki ad genişlik farkı göstermez. |
| CSNG | Sayı → F32 | IEEE F32’ye yuvarlar; 16777217 sonucu 16777216 olur. |
| CDBL | Sayı → F64 | Sayıyı F64’e çevirir; metin argümanı tür hatasıdır. |
| LCASE / UCASE | STRING → STRING | Büyük/küçük harf dönüşümü; Unicode tablo sürümü sabit olmalıdır. |
| TRIM / LTRIM / RTRIM | STRING → STRING | İki uçtan, soldan veya sağdan belgeli boşluk kümesini siler. |
| INPUT | İsteğe bağlı prompt → STRING | Konsoldan bir satır okur; konsolsuz hedef capability hatası verir. |
| STRPTR | STRING → STRPTR | String içeriğine native adapter adresi verir; ömür/encoding sınırı taşır. |
| WSTRPTR | WSTRING → WSTRPTR | Geniş metin adresi verir; yalnız native runtime. |
| PTR | ANY → PTR | Değeri ham adrese dönüştürür; güvenli tipli pointer işlemi değildir. |
| CASTPTR | Tür, değer → PTR | Açık pointer cast’i; tür ve hedef ABI doğrulanır. |
| VARPTR | Değişken → PTR | Değişken saklama adresini verir; temporary kabul edilmez. |
| SADD | STRING → PTR | String depolama adresini native ABI ile verir. |
| BIGINIT | Harici başlatma bilgisi → BIGFLOAT | Geniş sayı runtime’ını başlatır. |
| F80 / F128 | Sayı veya sağlayıcı girdisi → F80 / F128 | Gerçek payload/ABI’yi koruyan değer kurucularıdır. |
| BIGF / BIGD / BALL | Sağlayıcı girdisi → ilgili tip | Sağlayıcı hassasiyetli sayı kurar; BIGD sabit ölçekli para demek değildir. |
| SIZEOF | Tür → I32 | Payload boyutunu verir; dizi stride’ı değildir. |
| OFFSETOF | Tür, alan yolu → I32 | Alanın byte ofsetini verir; hatalı alan yolu tanıdır. |
| PEEK | PTR → I32 | Kaynakta genel PEEK adı. Genişlik anlamı ile PEEKD aliası tek belgede kesinleştirilmeli. |
| PEEKB / PEEKW / PEEKD / PEEKQ | PTR → U8 / U16 / U32 / U64 | Adreste sırasıyla 1, 2, 4, 8 byte okur; yalnız desteklenen native bellek alanında. |
| LISTLEN | LIST → I32 | Öğe sayısı. |
| LISTGET | LIST, I32 → OBJECT | 0 tabanlı öğeyi verir; tipli LIST<T> bağlanırsa T döndürmelidir. |
| LISTSET | LIST, I32, ANY → BOOLEAN | Öğeyi değiştirir; sınır/tip uyuşmazlığı tanıdır. |
| LISTADD | LIST, ANY → BOOLEAN | Sona öğe ekler. |
| LISTREMOVE | LIST, I32 → BOOLEAN | İndeksteki öğeyi kaldırır. |
| LISTCLEAR | LIST → BOOLEAN | Bütün öğeleri ve sahipliklerini bırakır. |
| DICTLEN | DICT → I32 | Anahtar sayısı. |
| DICTHAS | DICT, STRING → BOOLEAN | Anahtar varlığını bildirir. |
| DICTGET | DICT, STRING → OBJECT | Değeri verir; olmayan anahtar sessiz sıfır değil, ortak hata. |
| DICTSET | DICT, STRING, ANY → BOOLEAN | Anahtara değer yazar; key/value generic tipiyle denetlenir. |
| DICTCLEAR | DICT → BOOLEAN | Bütün key/value sahipliklerini bırakır. |
| SETLEN | SET → I32 | Üye sayısı. |
| SETHAS | SET, STRING → BOOLEAN | Metin üyesi arar; genel SET<T> ile canlı imza uyuşmazlığı vardır. |
| SETADD | SET, STRING → BOOLEAN | Metin üyesi ekler; eşit üye ikinci kez çoğalmaz. |
| SETREMOVE | SET, STRING → BOOLEAN | Üyeyi kaldırır; yoksa sonucu bütün hedeflerde aynıdır. |
| SETCLEAR | SET → BOOLEAN | Üyeleri ve sahipliklerini bırakır. |
| CODEPTR / LPTR | Yordam kimliği → PTR | Kod adresi veya legacy code handle; veri adresi değildir. |
| LISTNEW / DICTNEW / SETNEW | Girdi yok → koleksiyon handle’ı | Boş dinamik collection oluşturur; sahibin Free/Drop sorumluluğu vardır. |
| EOF / LOF | I32 dosya handle’ı → I32 | Dosya sonu/uzunluğu sorgusu; kapalı handle tanıdır. |
| LBOUND / UBOUND | ARRAY [, dimension] → I32 | Alt/üst sınır; dimension 1 tabanlıdır. |
| FIX | Sayı → I32 | Sıfıra doğru keser; FIX(-2.1) sonucu -2’dir. |
| GETKEY | Girdi yok → I32 | Konsol tuş kodu; host desteği yoksa ortak capability hatası. |
| INKEY | Flags [, state] → I32 | Klavye sorgusu; tuş kodu ve state protokolü başlıkta kesin olmalıdır. |
| CSRLIN / POS | Girdi yok → I32 | Mantıksal satır/sütun konumu; PRINT/LOCATE/CLS ile ortak 1 tabanlı durum. |

Bu kayıt dizisi beş açık uyuşmazlığı gösterir: VALINT ghost kaydı; CINT/CLNG aynı I32; PEEK genişliği; SET’in yalnız STRING kabul etmesi; LISTGET/DICTGET’in OBJECT sonucu. Generic collection tasarımı bunları düzeltecekse eski FFI/handle ABI’sini bozmadan tipli overload/provider bağlamalıdır.

## 6. Operatörler

= deyim bağlamında atama, ifade/koşul içinde eşitliktir. == eşitlik, != <> eşdeğeri, && ANDALSO, || ORELSE aliasıdır. Kuvvet ** ile yapılır. ^ XOR ise aynı önceliğe sahip gerçek alias olmalıdır.

Önerilen sıra büyük sayı daha sıkı bağ demektir:

| Sıra | İşleçler | Örnek |
|---|---|---|
| 1 | . üye, çağrı, indeks, sonradan ++/-- | obj.Value, f(x), a(i) |
| 2 | ** kuvvet, sağ birleşir | 2 ** 3 ** 2 = 2 ** 9 |
| 3 | tekil +, -, NOT, ~, @, ön ++/-- | -(2 ** 2)=-4 |
| 4 | *, /, \\, %, MOD | çarpma/bölme |
| 5 | +, - | toplama/çıkarma |
| 6 | <<, >>, SHL, SHR, ROL, ROR | kaydırma/döndürme |
| 7 | =, <>, <, <=, >, >= | karşılaştırma |
| 8 | bit AND | bit düzeyi |
| 9 | XOR/^, XNOR/EQV/EQA/IFF/NXOR | aynı işlem aynı bağ |
| 10 | bit OR | bit düzeyi |
| 11 | ANDALSO, ORELSE | kısa devre |
| 12 | NAND, NOR, IMP, CIMP, NIMP, NCIMP, IDA, IDB, NOTA, NOTB | mantık formülleri |
| 13 | |> | PIPE değer iletimi |
| 14 | ?: | koşullu ifade |
| 15 | atamalar ve bileşik atamalar | sağdan birleşir |

Bit işlemleri ile mantık işlemleri aynı sözcükte karışmamalıdır. ANDALSO/ORELSE kısa devre yapar; AND/OR bit düzeyi işlem yapar. Tekil NOT ve bitwise NOT ayrışmıyorsa BNOT gibi ayrı ad gerekir.

Bileşik atama hedefini bir kez hesaplar. a(F()) += G() örneğinde F() iki kez çağrılmaz. MID parça ataması ve PIPE OUTPUT ataması ayrı AST/MIR biçimidir.

Örnek: -2 ** 2 işlemi kuvvet önce geldiği için -(2 ** 2) = -4; (-2) ** 2 = 4 olur. 2 ** 3 ** 2 sağdan birleşirse 512 verir. XOR ve ^ gerçek alias ise A XOR B ile A ^ B aynı ağaç ve sonucu üretmelidir. AND/OR bit işlemleridir; ANDALSO/ORELSE kısa devre yapar.

## 7. Veri tipleri ve dönüşüm

Bir tip adı tek başına tip sözleşmesi değildir. Her tipin kaynak yazımı, payload/alignment/stride’ı, ownership/copy/drop modeli, operator/conversion seti, ABI, canonical MIR sağlayıcısı, target provider’ları ve eksik yetenek tanısı vardır.

| Aile | Tipler | Anlam |
|---|---|---|
| Integer | I8/U8, I16/U16, I32/U32, I64/U64 | Genişlik ve signedness açık. |
| Binary float | F32, F64 | F32 gerçek F32 duyarlığıyla hesaplanır. |
| Wide number | F80, F128, BIGINT, BIGF, BIGD, BALL | Her birinin ayrı aralık, precision, provider ve ABI’si bulunur. BIGD sabit ölçekli finansal sayı değildir. |
| Mantık | BOOLEAN (BOOL takma adı kaldırıldı, TIP-P6) | TRUE=-1/FALSE=0 sözleşmesi korunacaksa her hedef aynı canonical değeri taşır. |
| Metin | STRING, WSTRING | Değer tipi; pointer veya byte array değildir. |
| Raw address | PTR | Tip bilgisi olmayan host/süreç adresi. |
| Typed address | PTR TO T | T öğesine adres; +n, elementStride(T) kadar ilerler. |
| Dizi | ARRAY OF T | Rank, bound, layout ve stride taşır. |
| Kayıt | TYPE/STRUCT | Alan offset, alignment, padding taşır. |
| Birlik | UNION | Alanlar aynı storage’ı kullanır; tag politikası açık. |
| Enum | ENUM | Sembol kimliği temel integer’dan ayrıdır. |
| Nesne | CLASS/INTERFACE | Object lifecycle ve dispatch/interface sözleşmesi. |
| Dinamik | ANY, OBJECT | ANY tagged value; OBJECT nesne referansı. VARIANT yeni public eş anlamı değildir. |
| Görev | TASK, TASK OF T, TASKGROUP, MUTEX | İş, statik sonuç ve senkronizasyon türleri. |
| Harici handle | FILE/DLL/JS/WASM/function handle | Kaynak türü, ABI ve close/drop kuralı. |
| Library type | RATIONAL, COMPLEX, MATRIX, TENSOR vb. | Kullanıcı paketi sağlar; çekirdek özel matematiği bilmez. |

Aliaslar tek canonical tipe çözülür: INTEGER/LONG/INT→I32; SINGLE/FLOAT→F32; DOUBLE/DBL→F64; LONGINT→I64; ULONGINT→U64; UBYTE→U8; BYTE/SBYTE→I8; BOOL takma adı yoktur (TIP-P6); yalnız BOOLEAN. Alias adı storage değiştirmez.

### Dönüşüm kuralları

1. Aynı tipe atama doğrudandır.
2. Kaybı olmayan sayısal genişletme örtük olabilir.
3. Daraltma, float→integer ve signedness değişimi açık cast ister.
4. STRING/WSTRING’den sayıya gizli dönüşüm yoktur. Metin okuma açıktır: VALT(s) ailesi (TIP-P2/P6).
5. VAL eski BASIC önek okumasını koruyorsa 12abc→12 olabilir; tam girdiyi denetleyen Parse<T> ailesi ayrıca tanımlanır. Parse’in tam kaynak imzası ve hata türü karara açıktır.
6. NAN sayısal durumdur; NONE değer yokluğudur. Biri diğerine çevrilmez.
7. Örtük taşma hedefe göre wrapping/trap seçmez. Açık wrapping cast ve checked cast ayrı davranır.
8. CINT yuvarlar; I32(x) keser; INT aşağı yuvarlar; FIX sıfıra doğru keser.
9. Parse/format round-trip yalnız belirli eşdeğerlik için garanti edilir. NaN payload, signed zero ve BALL radius bit eşitliği ayrıca ele alınır.
10. F32/F64 ve BIG sayı geçişi hassasiyet kaybını gizlemez.

### STRING/WSTRING ve WASM belleği

Metnin dildeki değeri, hedefin fiziksel adresi değildir. Ortak MIR metin descriptor’ı dataRef, byteLength, capacity, encoding, ownership flags ve generation taşır. Native taraf bunu pointer/descriptor, JS tarafını runtime value/handle, WASM tarafını linear-memory offset olarak temsil eder. Eski WASM belgesindeki 16 byte, dört I32 alanlı layout bir ilk örnektir; WASM zorunluluğu veya bütün backend’lerin sabit ABI’si değildir.

WASM STRING verisi UTF-8 olarak linear memory’de tutulur. Bu alanı metin başına memory.grow ile büyütmeyiz; runtime allocator blok ayırır. memory.grow olunca JS’in Uint8Array/DataView görünümü yenilenir; WASM içindeki offset aynı kalabilir ama eski JS view kullanılamaz. NUL byte metin uzunluğunu belirlemez; byteLength açık alan olarak taşınır. Host’a verilen text ya sahipli kopyadır ya da bitiş zamanı açık borrowed view’dır.

Tasarım belgelerindeki kullanıcı yüzeyi LEN("ÇİP") = 3, BYTELEN("ÇİP") = 5, LEFT("ÇİP", 1) = "Ç" biçimindedir. Bu Unicode scalar sayar; görsel grapheme saymaz. Birleşik e + aksan iki scalar olabilir. STRING’de bozuk UTF-8, NUL ve çok satırlı metin aynı kuralı bütün hedeflerde izler. WSTRING’in içeride UTF-16 mı yoksa platform wide-char mı temsil edildiği ve STRING dönüşüm noktası ayrıca sabitlenmelidir. Bugünkü koddaki ölçüm, bu hedef sözleşmesinin yerine geçmez.

LEFT/MID/RIGHT sonucu yeni owned text mi yoksa borrowed slice mı, MIR ownership alanında bellidir. İki anlamı aynı gizli string handle altında birleştirmeyiz. String değişip yeniden ayrılırsa VARPTR’nin gösterdiği dataRef geçersiz olabilir; kalıcı byte alanı isteyen kullanıcı açık MEMORY_REF/byte buffer alır. Metin descriptor’ı PEEK/POKE için ham adresmiş gibi kullanılamaz.

### NONE, NULL, OPTION, RESULT, ERROR

- NONE: belirli tipte bir değer bulunmaması; boş STRING değildir.
- NONE: tek yokluk adı (TIP-P6, 2026-11-22). NULL/NOTHING/NIL kaldırıldı; pointer/nesne referansının boşu NONE'dur (S-574 DELETE sonrası boş referans = NONE).
- OPTION OF T: SOME(T) veya NONE.
- RESULT OF T,E: OK(T) veya ERR(E).
- ERROR: hata kodu, kaynak konumu, sebep ve ek cleanup hataları taşıyan yapı.
- THROW: hata akışını yükseltir; TRY/CATCH/FINALLY yakalama ve temizlik sınırını belirler.
- ANY runtime type tag taşır. NAN, sayısal F32/F64 değeridir; NONE yokluk seçeneği, ERROR hata nesnesidir.
- ISNONE(x), ISTYPE(x, T), IS.T(x) uygulandı (TIP-P6; BOOLEAN). ISANY, ANY taşıyıcısıyla birlikte gelir; adı ve anlamı karara açıktır. ISANY, ANY taşıyıcısı mı yoksa herhangi bir değer mi demektir netleşmelidir.

## 8. Veri yapıları

### Dizi

- DIM a(5) AS I32 ve DIM a(1 TO 5) AS I32 alt/üst sınır yazımlarını kullanır.
- Çok boyutlu dizi satır-major düz depodur; en son boyut en hızlı ilerler.
- REDIM sınırları değiştirir. PRESERVE mevcut ortak bölgeyi korur.
- payload, alignment ve elementStride ayrı ölçülerdir; SIZEOF(T) her zaman ARRAYSTRIDE(T) değildir.
- LBOUND/UBOUND dimension numarası 1’den başlar.

### LIST, DICT, SET

Genel tip tasarımı LIST<T>, DICT<K,V>, SET<T> bilgisini tip sistemine taşır. Son kaynak yazımı seçilmelidir; eski unparameterized LIST, LIST<ANY> gibi açık bir compatibility anlamı alır; eski DICT için STRING key/ANY value tanımlanabilir.

- LIST sıralıdır, tekrar eden öğe kabul eder; index 0 tabanlıdır.
- DICT anahtardan değere gider; key equality/hash provider’ı vardır; ekleme sırası korunuyorsa bu sözleşmededir.
- SET yinelenmeyen öğedir; equality/hash açık.
- Her handle bir oluşturucu ve kapatıcıyla eşleşir.
- GET başarısız index/key için sessiz 0 dönmez.
- Mutasyon sırasında görünürlük FOR EACH/DO EACH kuralına bağlıdır.

| Aile | İşlemler | Beklenen sonuç |
|---|---|---|
| LIST | NEW/LEN/GET/SET/ADD/REMOVE/CLEAR | Boyut, öğe veya Boolean; yanlış index ortak hata. |
| DICT | NEW/LEN/HAS/GET/SET/CLEAR/KEYS/VALUES | Anahtar, değer veya Boolean; olmayan key GET hatası. |
| SET | NEW/LEN/HAS/ADD/REMOVE/CLEAR | Yinelenen ADD çoğaltmaz; olmayan REMOVE başarılı etkisiz işlem olabilir. |

### Kayıt, union, enum, class

- TYPE/STRUCT alanları offset, alignment, pack ve toplam boyutla tanımlıdır.
- UNION alanları aynı başlangıç ofsetini paylaşır. Aktif kolu tutan tagged union’da tag storage’ı ayrıca tanımlıdır.
- ENUM değerleri temel integer ile otomatik birbirine karışmaz.
- CLASS heap/handle, alan, method, property, virtual dispatch ve lifecycle taşır.
- INTERFACE imza/sözleşmedir; nesne storage’ı değildir.
- TYPE ve CLASS kopyalama/atama kuralları farklı olabilir.

## 9. FOR EACH ve DO EACH

FOR EACH x IN 10,20,30 bir değer listesidir; x sırasıyla bu üç değeri alır. Virgül, koleksiyonları birleştirmez.

FOR EACH x,i IN source biçiminde ikinci değişken türüne göre index/key value/ordinal bağlar:

| Kaynak | İlk değişken | İkinci değişken | FOR EACH | DO EACH |
|---|---|---|---|---|
| Scalar ifade listesi | Her ifadenin değeri | 0 tabanlı ifade sırası | Bütün ifadeler gövde başlamadan bir kez değerlendirilir. | Her ifade kendi turunda değerlendirilir. |
| ARRAY | Eleman | Gerçek dizi indeksi; alt sınır korunur | Canlı lowering öğeyi okur; array mutation kararı kapanmadı, snapshot varsayılmaz. | Başlangıç bound/cursor ile değer okuma; REDIM, çok boyutlu rank ve mutation kuralı ayrıca tanımlanmalı. |
| STRING/WSTRING değişkeni | Tek Unicode scalar | 0 tabanlı karakter sırası | Kaynak metin bir kez alınır; code point sırası dolaşılır. | Başlangıç metin değeri sabit kalır; code point sırası dolaşılır. |
| LIST<T> | T öğesi | 0 tabanlı sıra | Mevcut lowerer sıralı öğe/değer snapshot’ı alır; derin clone yok. | Başlangıç tur sayısı, öğeler canlı okunur. |
| DICT<K,V> | K anahtarı | V değeri | Mevcut lowerer key/value çiftlerini sığ snapshot alır. | Başlangıç tur sayısı, key/value canlı okunur. |
| SET<T> | T üyesi | 0 tabanlı sıra | Mevcut lowerer üyeleri snapshot alır. Sayısal binder’a gizli VAL eklenmesi katı dönüşümle çelişir. | Başlangıç tur sayısı, üyeler canlı okunur; dönüşüm açık olmalıdır. |
| Kullanıcı iterator’ı | İmzadaki T öğesi | Yalnız provider ek değer verirse | ITER capability ve close/lifecycle provider sözleşmesi gerekir; yalnız MAGIC adı yeterli değildir. | Aynı provider sözleşmesi; unsupported yol ortak capability hatası verir. |
| TYPE/STRUCT/CLASS/ANY | Varsayılan olarak iterable değil | Yok | Kullanıcı tipi ancak gerçek ITER provider’ı sunarsa dolaşılır; field’ları rastgele gezmek yoktur. | Aynı provider kuralı; static T ve cleanup bilgisi gerekir. |
| OPTION<T>/RESULT<T,E> | Iterable değil | Yok | İçeriği SOME/OK/ERR durumuna göre MATCH/guard ile açılır. | FOR EACH ile hatayı veya boşluğu gizlice atlamaz. |
| TASK OF T / STREAM<T> | Sıradan EACH değil | Yok | TASK sonucu JOIN ile alınır. Asenkron öğe dolaşımı FOR AWAIT önerisidir; STREAM için NEXT/Close protokolü gerekir. | Scheduler/iterator provider yoksa ortak capability tanısı. |

FOR EACH x IN a,b,c üç scalar ifade item’ı taşır. a,b,c koleksiyonlarını birleştirmez. Bu, eski S-107’de reddedilen “birden çok collection kaynağı” biçiminden ayrıdır. Kullanıcının son kararı korunur: virgüllü scalar değer listesi kalır; çok kaynaklı collection birleştirme CHAIN/ZIP gibi açık iterator API’sidir.

16 Kasım uygulama netleştirmesi: yukarıdaki metin dolaşımı değişken özel yoludur. Skaler ifade listesindeki STRING sabiti (`FOR EACH x IN "ab"`) tarihsel olarak tek `"ab"` değerini bağlar; P11 düzeltmesi bu değerin tipini korur, karakter iterator'ına dönüştürmez. Eski 9 Kasım §7.2'deki koleksiyona ekleme ile DO'nun sınırsız uzaması anlatımı, canlı başlangıç tur sayısı davranışını yansıtmaz. [Uygulama ve kanıt kaydı](UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md) bu farkı tarihli izler.

```basic
FOR EACH value, ordinal IN 10, 20, 30
    PRINT ordinal; ":"; value
NEXT
' Beklenen: 0:10, 1:20, 2:30

FOR EACH key, value IN prices
    PRINT key; "="; value
NEXT
' DICT icin ikinci baglayici degerdir.
```

FOR EACH ve DO EACH’in scalar listede farklı çalışması:

```basic
DIM a AS I32 = 10
DIM x AS I32
FOR EACH x IN a, a + 5, a + 20
    PRINT x
    a = 100
NEXT
' 10, 15, 30: bütün scalar ifadeler girişte hesaplanır.

a = 10
DO EACH x IN a, a + 5, a + 20
    PRINT x
    a = 100
LOOP
' 10, 105, 120: her ifade kendi turunda hesaplanır.
```

ARRAY ikinci bağlayıcısı gerçek indis verir; alt sınır korunur:

```basic
DIM a(5 TO 7) AS I32
a(5) = 10
a(6) = 20
a(7) = 30
FOR EACH value, actualIndex IN a
    PRINT actualIndex; ":"; value
NEXT
' 5:10, 6:20, 7:30
```

İkinci değişkenin anlamı ARRAY’de gerçek indeks, LIST/SET’te sıra, DICT’te değer olduğundan index adı yanıltıcı olabilir. Mevcut syntax korunurken kılavuz bu farkı açıkça yazar.

STRING örneği: metin aü🙂 ise value sırasıyla a, ü, 🙂; ordinal sırasıyla 0, 1, 2 olur. Byte indexi veya UTF-16 code unit sayısı kullanıcıya verilmez. Çok boyutlu ARRAY’nin düz row-major dolaşıp dolaşmayacağı, dynamic/REDIM kaynağın değişince ne olacağı ve ARRAY FOR EACH snapshot maliyeti karara açıktır. Number gibi scalar tipler kendi başına iterable değildir; scalar ifade listesi ayrı dil biçimidir. CLASS/ANY/library değerleri ancak gerçek ITER provider’ı varsa dolaşılır. Görevlerin asenkron dolaşımı FOR AWAIT önerisinin konusudur.

## 10. OOP

- CLASS tek tabanlı yazımı korur; gerçek çoklu kalıtım kararı B’dir.
- Sınıf veri ve davranışı devralır; MIXIN/trait ayrı davranış bileşimidir.
- INTERFACE yalnız sözleşme taşır.
- PROPERTY, MAGIC, overload ve operator provider’a çözülür.
- Belirsiz üye include sırasına göre rastgele seçilmez; qualification veya ortak ambiguity tanısı gerekir.
- Constructor tabanları belirli sırada kurar. Kısmi kurulum hatasında kurulmuş parçalar ters sırayla temizlenir.
- Destructor aynı yaşam ağacının tersini izler.
- Override imza, dönüş, görünürlük ve ABI ile doğrulanır.
- Elmas kuralı S-555’teki ortak tabanın tek depolanmasıdır. Bu karar korunuyorsa ortak G durumu nesnede bir kez bulunur.
- DELETE sonrası referansın otomatik NONE olması ayrı alias/ownership kararıdır; ham pointer aliasları sessizce güvenli hale gelmez.
- OOP dispatch ve tanı AST, MIR, eski AST-x64, native x64, JS ve WASM’da aynı anlamı taşır.

## 11. TASK ve eşzamanlılık

TASK işi, TASK OF T iş sonucunun statik tipini taşır. Tipsiz TASK uyumluluk için kalabilir; bilinmeyen sonuç OBJECT olur ve açık kontrol ister.

```basic
THREAD Double(x AS I32) AS I32
    RETURN x * 2
END THREAD

DIM t AS TASK OF I32 = SPAWN Double(21)
DIM answer AS I32
answer = t.JOIN()
PRINT answer
' Beklenen: 42
```

- SPAWN yalnız THREAD/PARALEL hedefini başlatır ve TASK/TASK OF T döndürür.
- WAIT/JOIN işi bekler; JOIN sonucu T’dir.
- RESULT hazır değer, hazır değil durumu ve hata ayrımını açık imzada taşır.
- STATUS görev durumudur.
- ERROR/ERRORTEXT görev hatasını bildirir.
- CANCEL iptal isteğidir; isteğin gönderilmesi bitiş garantisi değildir.
- TASKGROUP.ADD handle’ı gruba bağlar; JOIN hepsini bekler.
- MUTEX/LOCK paylaşılan durumu korur.
- Library type görev sınırında COPY/MOVE/RETAIN/SHARE ve threadSafety sözleşmesi bildirir.

OPTION, RESULT ve TASK hatası birleştirilmez. BSS TASKSCOPE/ATTACH/ADOPT/OUTCOME önerileri temel TASK OF T ABI’siyle çakışmadan karara bağlanır.

## 12. Birinci sınıf kütüphane tipi

Kütüphane tipi çekirdeğe her tür için özel compiler switch eklemeden dilin doğal tipi gibi davranır. Derleyici RATIONAL matematiğini değil, descriptor ve operator provider’ı bilir.

| Kavram | Sorumluluk |
|---|---|
| TYPE / STRUCT | Alan adları ve value layout. Aynıysa biri uyumluluk aliası; C ABI farkı varsa layout niteliğiyle açıkça belirtilir. |
| CLASS / INTERFACE | Heap nesnesi, yöntem/dispatch ve davranış sözleşmesi. Record layout yerine geçmez. |
| MODULE / NAMESPACE | Tip ve işlev adlarını paketler; veri yerleşimi veya operator kuralı değildir. |
| LIBTYPE manifesti | Paketin tip kimliği, sürümü, layout, lifecycle, ABI, MIR ve target provider’larını kaydeder. Normal kaynakta ayrıca LIBTYPE komutu yazılmaz. |
| MAGIC | ADD, CMP, TOSTRING, CLONE gibi ortak operation slot’una sağlayıcı bağlar. |
| DERIVE | Yalnızca tanımlı kurallardan çıkarılabilen HASH/EQ/serialization gibi gövde üretir; MAGIC’in ikinci dispatch sistemi olmaz. Kullanıcı tipi DERIVE ile META generator komutunun aynı sözcüğü kullanması açık tasarım çelişkisidir. |

Örnek: TYPE Point yalnız X/Y alanlarını ve layout’u bildirir. CLASS Point ise nesne kimliği ve yöntem dispatch’i taşır. RATIONAL bir normal tip adı olarak bildirilir; manifest sağlayıcılarını tanımlar. a + b önce MAGIC/operation registry’de tek çözüme bağlanır, sonra MIR’e çağrı olarak iner. Backend tekrar “RATIONAL mı?” diye dallanmaz.

### Descriptor alanları

- package/namespace/type identity, version, ABI revision;
- semantic representation: scalar/value/record/handle/class/collection;
- element/result/generic parameter bilgisi;
- payload, alignment, field layout, element stride;
- ownership ve copy modeli;
- ADD/SUB/MUL/DIV/EQ/CMP/INDEX/ITER/TOSTRING/PARSE/HASH/SERIALIZE/DESERIALIZE/DEBUG yetenekleri;
- CLONE/RETAIN/MOVE/DROP lifecycle provider’ları;
- ABI, canonical MIR provider, native/JS/WASM/WAT provider’ları;
- task transfer ve thread safety;
- eksik target capability için ortak tanı kimliği.

Bir tipi yalnız LIBRARY kategorisine koymayız. RATIONAL kütüphane sağlayıcılı sayı value’su olabilir; MATRIX managed handle olabilir. İkisinin storage ve lifecycle’ı farklıdır.

### Operatör çözümü

```basic
DIM a AS RATIONAL = RATIONAL(1, 3)
DIM b AS RATIONAL = RATIONAL(1, 6)
DIM c AS RATIONAL
c = a + b
PRINT c
' Beklenen: 1/2
```

Yürütme yolu:

```
uXBasic kaynak a + b
→ tip baglama: a:RATIONAL, b:RATIONAL
→ RATIONAL.ADD cozumu
→ canonical MIR CALL_PROVIDER rational.add(a,b)
→ portable MIR veya ayni sonucu veren target provider
→ native x64 / JS / WASM
```

Backend RATIONAL adını tekrar çözmez. MAGIC.ADD provider bildirmenin bir yoludur; OPERATOR ADD ikinci bağımsız dispatcher olmaz. Provider yoksa hedef sessiz fallback yapmaz.

BITCOPY yalnız POD/pointer-free layout içindir. Managed tipi clone/retain/move/drop provider’ı yönetir. Portable MIR provider varsa native hızlandırma aynı gözlenen sonucu üretir. RATIONAL, COMPLEX, MATRIX, TENSOR, UNIT ve POLYNOMIAL aynı tip sistemiyle gelir.

## 13. PTR ve 6502 adresleme düşüncesi

Raw PTR bayt adresidir:

```basic
DIM raw AS PTR
raw = VARPTR(buffer)
raw = raw + 1
' Bir bayt ilerler.
```

Typed pointer ayrı tiptir:

```basic
DIM p AS PTR TO I32
p = VARPTR(values)
p = p + 1
' elementStride(I32) kadar ilerler.
```

F80 payload 10 byte ve alignment/stride 16 byte ise PTR TO F80 + 1, 16 byte ilerler. Dizi stride’ı SIZEOF(T) ile aynı olmak zorunda değildir.

6502 adresleme kalıplarının çoğu yeni komut istemez:

```basic
DIM base AS PTR
DIM x AS I32
DIM value AS U8
value = PEEKB(base + x)
' Mutlak + indis

DIM table AS PTR
DIM nextAddress AS PTR
nextAddress = PTR(PEEKQ(table))
value = PEEKB(nextAddress + x)
' Dolayli adresi oku, sonra indis ekle
```

Bu, native pointer kullanıldığında 6502 emülatör adresi değildir. Gerçek $0000-$FFFF alanı ve Zero Page için 16 bit emüle adres ve MemorySpace gerekir. Yeni [base+index*scale+displacement] operatörü gerekmez; normal aritmetik/PEEK/POKE yeterlidir.

## 14. Kütüphane envanteri

Canlı kaynakta 46 libsx klasörü, 49 include/modules forwarding başlığı ve 2,245 ham FUNCTION/SUB bildirimi sayıldı. Sayım 16 Kasım 2026’da doğrudan libsx altındaki .bas dosyalarından alındı; aynı adın alias/uyumluluk kopyaları olabilir, bu yüzden sayı benzersiz DLL export sayısı değildir. Başlık veya işlev gövdesi her target’ta çalışan provider olduğu anlamına gelmez.

| Modül | Ham bildirim | Getirdiği alan ve örnek API |
|---|---:|---|
| uxaimath | 46 | AI/matematik: Backend, Seed, Sigmoid, ReLU, LeakyReLU. |
| uxarchive | 8 | Arşiv: EntryCount, ExtractAll, ErrorText. |
| uxcapi | 108 | C ABI, struct/union/type ve sembol köprüsü: SymbolAddress, TypeStructNew, TypeUnionNew. |
| uxclazz | 5 | Hash ve JSON yardımcıları: HashString, HashCombine, EscapeJson. |
| uxclz | 43 | Class runtime: TypeRegister, TypeAddInterface, TypeName, TypeIsA. |
| uxcollections | 210 | LIST/stack/queue/deque/map/set yaşam döngüsü ve eleman işlemleri: ListNew, ListPushI64, ListGetI64. |
| uxcompress | 20 | Metin/blob/dosya sıkıştırma: Compress, Decompress, BlobFree. |
| uxconfig | 16 | Yapılandırma: Open, GetString, GetI64, GetBoolean, SetString. |
| uxcrypto | 26 | Rastgele blob, SHA-256 ve parola işlemleri: RandomBlob, Sha256Hex, PasswordVerify. |
| uxdataframe | 31 | DuckDB dataframe/database/query: OpenMemory, LoadCSV, Exec. |
| uxdataset | 34 | Dataset ve CSV: Create, Clone, LoadCSV, SaveCSV. |
| uxdatetime | 12 | UTC/yerel/monotonic zaman: UnixMillisecondsUtc, FormatUtc, ParseUtc. |
| uxfs | 23 | Dosya ve dizin: Exists, CreateDirectories, CopyFile, Move. |
| uxgraph | 30 | Graph vertex/edge ve ölçümleri: AddVertex, AddEdge, VCount, Degree. |
| uxgsl | 59 | GSL bilimsel hesaplama: Available, SelfTest, BesselJ0. |
| uxhttp | 30 | HTTP istek/yanıt: SetUrl, AddHeader, SetBody, Perform. |
| uxjson | 32 | JSON parse ve erişim: Parse, ObjectGet, ArrayGet, GetString. |
| uxjsruntime | 25 | Embedded QuickJS/script/module runtime: JsRuntimeCreate, JsRuntimeFree. |
| uxllama | 17 | LLM model/context/üretim ayarları: SetModelPath, SetThreads, SetPredict. |
| uxllamax | 18 | uxllama için typed wrapper: Create, SetModelPath, SetTemperature. |
| uxlog | 13 | Log açma ve seviyeler: Open, Trace, Info, Warning, Error. |
| uxlogic | 19 | Lua runtime/script: LuaLoad, LuaDoString, LuaGetNumber. |
| uxmath | 42 | Vektör ve polinom hesabı: UXMATH_VecCreate, UXMATH_VecGet, UXMATH_PolyEval. |
| uxmathcore | 51 | Typed scalar buffer ve cast: UXMC_TYPE_I8, UXMC_TYPE_F64 ve scalar işlemleri. |
| uxmatrix | 34 | Matris oluşturma/erişim/çarpma: Create, Rows, Set, Get, Mul, Free. |
| uxnn | 33 | Nöron ve ağ: NeuronCreate, NeuronSetWeight, NeuronForwardPtr. |
| uxnn2 | 23 | Dense katmanlı ağ: NetworkCreate, AddDense, Init. |
| uxnn3 | 33 | Dataset ve eğitim: DatasetCreate, LoadCSV, XGet. |
| uxonnx | 21 | ONNX session ve tensör girdisi: SessionCreate, InputName, TensorCreate1D. |
| uxonnx2 | 42 | ONNX provider ve gelişmiş session: ProviderAvailable, SessionCreateAdvanced. |
| uxpath | 14 | Yol birleştirme/normalleştirme: Join, Full, Normalize, IsAbsolute. |
| uxprocess | 12 | Process başlatma/bekleme/kapatma: Start, Wait, ExitCode, Kill. |
| uxpython | 20 | Embedded Python: PythonOpen, PythonAddPath, PythonError. |
| uxraylib | 350 | Grafik/pencere/renk/girdi/GUI: InitWindow, SetTargetFPS, FrameTime. |
| uxraylib_s100 | 100 | Raylib API alt yüzeyi S100. |
| uxraylib_s60 | 60 | Raylib API alt yüzeyi S60. |
| uxregex | 20 | Regex compile/match/groups: Compile, Match, GroupText. |
| uxscalar_module | 3 | Örnek native scalar module ABI: uxscalar_init/add/shutdown. |
| uxsdl3 | 334 | SDL3 pencere/renderer/event/input: CreateWindow, SetWindowTitle. |
| uxsqlite | 40 | SQLite bağlantı/sorgu: Open, Prepare, BindText, Exec. |
| uxstats | 83 | Vektör/istatistik: VecCreate, Sum, Mean ve dağılım hesapları. |
| uxsystem | 25 | Makine/kullanıcı/dizin/env bilgisi: ComputerName, TempDirectory. |
| uxtensor | 38 | Çok boyutlu tensor/backend: Create1D–Create4D, Clone, SliceAxis0. |
| uxterminal | 17 | ANSI/cursor/ekran/scroll/klavye: Clear, DrawText, GetKey. |
| uxuuid | 9 | UUID oluşturma/doğrulama: NewUuid, IsValid, Normalize. |
| uxwasmrt | 16 | WASM runtime/provider: WasmValidateFile, WasmOpenFile, WasmCallI32_0. |

49 başlığın 46 klasöre bire bir denk gelmemesinin sebebi beş forwarding/uyumluluk başlığıdır: uxclz_object, uxcollections_aliases, uxraylib_3d, uxraylib_math ve uxstats2. Raylib S100/S60 klasörlerinin ayrıca aynı adlı forwarding başlığı yoktur. Tam imza ve DLL bağları libsx/<modül>/*.bas dosyalarındadır. Bu tablo amaç/örnek katmanıdır; 2,245 yordamın tek tek API referansı değildir. Programcı kılavuzunda her API için imza, sahiplik, hata, hedef desteği ve örnek sonuç tablosu oluşturulması bu nedenle açık dokümantasyon işidir.

Handle döndüren uxmatrix.Create yeni sahiplik verir ve Free ister. uxgsl.MatrixMultiply ise çağıranın önceden açtığı sonuç matrisini doldurabilir. Bu iki sahiplik biçimi imzada açık kalır.

## 15. JavaScript, WASM ve native

| Kaynak tipi | Native x64 | JavaScript | WASM |
|---|---|---|---|
| I8..U32 | Signed/unsigned sabit genişlik | Number + açık normalize | i32 + maske/sign extension |
| I64/U64 | 64 bit değer | BigInt/kayıpsız taşıyıcı; Number’a sessiz dönüş yok | i64 veya tanımlı handle; i32’ye daraltma yok |
| F32/F64 | F32/F64 | Math.fround/Number | f32/f64 |
| STRING/WSTRING | runtime descriptor | JS string + host adapter | linear memory offset/descriptor |
| PTR | süreç adresi | host handle; native pointer değildir | offset/handle |
| Managed library type | native provider | JS provider/handle | WASM provider/linear memory |
| TASK OF T | native scheduler ABI | event/worker provider | host scheduler veya ortak unsupported tanısı |

Derleme hatası tip/isim/provider çözümlemesidir. Runtime hatası bölme sıfır, index, I/O veya iptaldir. Aynı durumun yakalanabileceği en erken ortak faz kullanılır. Runtime veri hatası compile-time gibi sunulmaz. Hata kodu ortaktır; satır/kolon ve host ayrıntısı metadata’dır.

## 16. Önceki ve tutarlı yeni örnekler

### Başlangıç değeri tipi

```basic
DIM count AS I32 = 42
DIM bad AS I32 = "text"
DIM badText AS STRING = 42
```

İlki kabul edilir. Diğer iki bildirim de bütün hedeflerde aynı tür uyuşmazlığı hatası verir; S-148 başlangıç değerinin sonradan atamayla aynı tip kapısından geçmesini şart koşar.

### Görev sonucu

```basic
THREAD MakeValue() AS I32
    RETURN 7
END THREAD
DIM t AS TASK OF I32 = SPAWN MakeValue()
DIM x AS I32 = t.JOIN()
```

x 7 olur. Tipsiz TASK, TASK OF I32’e gizlice bağlanmaz.

### Kütüphane tipi

```basic
DIM r AS RATIONAL
r = RATIONAL(1, 3) + RATIONAL(1, 6)
PRINT r
```

Sonuç 1/2’dir. Derleyiciye özel RATIONAL opcode eklenmez; ADD sağlayıcısı bulunur ve MIR provider çağrısı taşır.

### Metin dönüşümü

```basic
DIM text AS STRING = "12.5"
DIM x AS F64
x = VALF64(text)
PRINT x
```

Çıktı 12.5’tir. CDBL(text) tür hatasıdır; cast metni gizlice parse etmez.

## 17. Canlı kaynak ile dil sözleşmesi

| Alan | 16 Kasım kaynak incelemesi |
|---|---|
| S-148 DIM başlangıç tipi | SORUN_TAKIP düzeltmenin yapıldığını ve test edildiğini kaydediyor. Bu tur test yeniden çalıştırılmadı. |
| S-149 TASK OF T | Parser ve semantic denetimi var; TASK OF sonucunun JOIN/RESULT türü kaynakta tanımlı. Bu tur hedeflerin hepsi yeniden çalıştırılmadı. |
| Library type | Manifest/registry, MIR operation/provider ve lifecycle parçaları var. Genel CLONE/RETAIN/DROP ve bütün hedef parity’si bitmiş sayılmaz. |
| Dönüşüm | Registry’de 82 çağrı kuralı var. VALINT hâlâ kayıtta; son kullanıcı yönüyle uyuşmuyor. NAN/NONE/ANY/ERROR/Tip.Parse ailesi tamamlanmış değil. |
| Operator | Canlı parser ^’ü XOR’a çeviriyor ama önceliğini 70’de bırakıyor; unary 145, ** 140. Önerilen sözleşmeyle farklı. |
| Scalar EACH | Parser expression list kuruyor. AST yorumlayıcısı değerleri Integer dizisine yazıyor; F64/STRING kayıp riski canlı kodda görünüyor. 10 Kasım P12 bunu bilinen düzeltme olarak planlıyor. |
| ARRAY EACH | Statik tek boyutlu bounds dolaşılıyor; ikinci bağlayıcı gerçek index. REDIM/dinamik ve çok boyutlu iterator ayrı ABI ister. |
| STRING EACH | MIR CPLEN/MID kullanır; AST ayrı UTF-8 adımı, JS UTF-16 surrogate width kullanır. S-107 kısmi kayıtlıdır; WASM’da doğrudan CPLEN uygulaması kaynak taramasında bulunmadı. WASM metin dilimleri byte temellidir; bu Unicode karakter sınırını güvenceye almaz. |
| WASM STRING (S-481/S-482) | Metin çalışma zamanı ve bazı WAT indirmeleri vardır: `wasm_string_runtime_generated.fbs` üretir ayırıcı, birleştirme, karşılaştırma ve byte dilimleme yordamlarını; `wasm_typed_instructions.fbs` bunların bir kısmını MIR işlemlerine bağlar; `wasm_emitter.fbs` çalışma zamanını çıktıya ekler. Gerçek tanımlayıcı dört `i32` alanıdır (`ptr`, byte uzunluğu, kapasite, bayrak); ayırma monoton bir arena kullanır. `LEN` byte sayar; `LEFT`/`MID`/`RIGHT` byte kesebilir. Kaynakta `BYTELEN`, `CPLEN` veya serbest bırakma lowering’i yok. Bu nedenle 13 Ekim’deki “hiç indirgeme/ayırıcı yok” kaydı eskimiştir; özellik kısmen vardır, tasarlanan ortak Unicode/sahiplik sözleşmesi tamamlanmamıştır. Bu turda motor çıktısı yeniden çalıştırılmadı. |
| Collection EACH | MIR’de LIST/DICT/SET özel lowerer var. S-038 SET metin üyesine sayısal binder için VAL/CLNG eklemiş; sonraki S-738 metin→sayıyı açık VAL’a bırakıyor. Bu eski uyumluluk yolu yeni dönüşüm kararıyla uzlaştırılmalı. |
| Genel iterator | Kullanıcı iterator protokolü, CHAIN/ZIP ve MAGIC ITER açık iştir. Virgüllü değer listesiyle karıştırılmaz. |
| OOP diamond | S-555 ortak base tek kopya der; BSS N15 iki kopya önerir. Aynı anda ikisi uygulanamaz. |
| Typed pointer | PTR TO T/stride tasarım belgelerinde var; canlı type/parser katmanında genel özellik olarak kapanış kanıtı yok. |
| 6502 | PEEK/POKE ve aritmetik adresleme kalıplarını ifade eder; 6502 CPU veya gerçek 16-bit memory space değildir. |
| Önişlemci | 124 adlı katalog var; isim tanıma tam davranış/target kanıtı değildir. 37 META yeni komut önerisidir. |
| Kütüphane | 46 libsx klasörü, 49 forwarding başlığı ve 2,245 ham kaynak yordam bildirimi var. Her yordamın her hedefte provider’ı veya tam user-guide açıklaması olduğu sonucu çıkmaz. |
| Kılavuz | Derin başvuru geniş ama lexical count, A/B PP ve bazı EACH/Unicode sözleri yeni kod/kararlarla çelişebilir. |

## 18. Birleşik plan kararları ve henüz onaylanmayan öneriler

9 Kasım birleşik belge ve 4 Kasım BSS aynı bağlayıcılıkta değildir. K maddeleri daha önce kullanıcı tarafından seçilmiş yönleri korur. N maddeleri ayrıntılı ve uygulanabilir önerilerdir; Mete adına onaylanmış karar değildir. Kodlama planı N maddesini sessizce karara çeviremez.

### Korunan K kararları

| Kod | Korunan karar | Dil üzerinde anlamı |
|---|---|---|
| K01 | V2 eski ana hedeftir; deneysel hedefler eski sistemi iptal etmez. | Eski BASIC programları ve mevcut ABI ayrı geriye uyum kabulüne girer. |
| K02 | BREAK erken bitirir; döngünün ELSE bölümü çalışmaz. | Normal bitiş ile erken çıkış farklıdır. |
| K03 | Limit açık faz ve birim taşır; genel 40.000 tur varsayılanı yoktur. | Kaynak derleme limiti, döngü girişi, bellek ve süre limitleri birbirine karışmaz. |
| K04 | Değer döndüren WHILE normal ve boş bitiş yolunda açık ELSE sonucu ister; RETURN işlevi bitirir. | Değerli döngü normal loop’tan ayrı sonuçlu ifadedir. YIELD biçimi N01 önerisidir. |
| K05 | DATA/READ/RESTORE etiketlidir; etiketsiz RESTORE başa döner. | Veri tablo akışı modül kaynak sırasına göre okunur. |
| K06 | Bilinen hedef tipte ()/[]/{} koleksiyon kolaylıkları ve DICT key:value yazımı vardır. | Liste, set, sözlük ve dizi hedefi ayrıdır; TUPLE altyapısı olmadan tuple sessizce yaratılmaz. |
| K07 | WHERE generic kısıtı opsiyoneldir; FOR VALUE eklenmez. | Kısıtsız T yalnız genel olarak güvenli işlemleri kullanır. |
| K08 | EVENT/PIPE/THREAD/PARALEL/SLOT/TRIGGER/TASK sistemi korunur. | Yeni görev kapsamı eski TASK/ABI’yi sessizce değiştirmez. |
| K09 | PIPE genişlemesi, kontrat ve tablo sorgusu hedef kapsamındadır; reaktif/etki alanları da envanterden düşmez. | Hedef kapsam kabulü her yeni yazım ve ayrıntı kuralının onaylandığı anlamına gelmez. |
| K10 | S-030 ve artan temel sorun sırası korunur. | Dar bir sorun kapanışı bütün derleyici ve yaşam döngüsü işini kapatmaz. |
| K11 | V2’deki gerçek çoklu kalıtım B kararı korunur. | BSS N15’in her yol için ayrı base state önerisi bu kararın ayrıntılarını çelişkiye sokar. |

### N01–N15: ayrıntısı onay bekleyen taslaklar

| Kod | Önerilen davranış ve yazım | Eleştirel not |
|---|---|---|
| N01 | Değer-WHILE ve anonim PIPE içinde YIELD ifade. | YIELD yalnız en yakın değer bloğunu bitirir; RETURN fonksiyona döner. Yeni global RETURN alternatifi değildir. |
| N02 | Dil, şema ve provider sözleşmelerini sürüm/capability ile doğrulama. | Sürümleme gerekir; kesin CLI/profile adı mevcut sistemden alınmalı. |
| N03 | TASKSCOPE g AS TASKGROUP ... END TASKSCOPE; ATTACH(inner), ADOPT(task), OUTCOME. | OUTCOME’un RESULT’e kattığı fark gösterilmeden ikinci sonuç zarfı yapılmamalı. |
| N04 | Birincil hata korunur; cleanup hataları ek hata olarak eklenir. | Bu, eski fatal runtime hatalarını otomatik yakalanabilir exception’a çevirmez. |
| N05 | STREAM tek tüketimli; MAP/FILTER/TAKE/SKIP ertelenmiş, REDUCE/TO LIST terminaldir. | Iterator ve kaynak kapanışı, ikinci tüketim ve cancel sözleşmesi şarttır. |
| N06 | Snapshot sığ öğe/handle görünümünü sabitler; deep clone açık işlemdir. | Dizi için snapshot kararı verilmiş değildir; tüm ARRAY’lere O(n) snapshot uygulama. |
| N07 | REQUIRES/ENSURES/INVARIANT saf koşul; OLD giriş anı değeridir. | Kontrat ON/OFF profili, dış çağrı etkisi ve yanlış koşul tanısı netleşmelidir. |
| N08 | Aynı faz/birimde limitler içinde en sıkı geçerli değer uygulanır. | Farklı birimler birlikte işler; önce mevcut CLI precedence ile çakışma denetlenir. |
| N09 | OBSERVABLE/SUBSCRIBE bounded FIFO; kapasite dolarsa açık hata. | DROP/LATEST/BLOCK açık seçenektir; callback kilit altında çalışmamalı. |
| N10 | EFFECTS çağrı grafiğinden çıkarılır; FFI etkisini ilan eder, bilinmeyen çağrı UNKNOWN’dur. | Capability izin verir; effect yalnız ne yaptığını bildirir. İkisi aynı şey değildir. |
| N11 | FROM/WHERE/GROUP BY/SELECT/ORDER BY sonucu TABLE eager snapshot’tır. | SQL UNKNOWN yalnız sorgu filtresinde kalır; sıradan BOOLEAN’a sızmaz. |
| N12 | Performans ve RAM artışları için inceleme eşikleri önerilir. | %5 öneri eşiği ürün performans garantisi değildir; gerçek ölçümle raporlanır. |
| N13 | PTR TO T adres+eleman stride; checked REF ayrı bounds/generation/lease modeli. | 14 Ekim belgesindeki provenance ifadesiyle bu ayrıntı uzlaştırılmalı. |
| N14 | Overload sırası: tam eşleşme, güvenli promotion, açık dönüşüm; eşit aday belirsizdir. | Gizli daraltma ve BYREF geçici seçilmez; mevcut çağrılarla uyumluluk gerekir. |
| N15 | Çoklu kalıtımda her base-path ayrı state; BASEVIEW/SUPER[Base]. | S-555 ortak tabanı tek depoluyor. N15 bu nedenle sıradan ek özellik değil, ABI/veri modeli kararıdır. |
| DN06/DN07, U066–U068 | OPTION OF T, RESULT OF T,E, Some/None/Ok/Err ve MATCH; kapalı varyantta eksiksiz kol denetimi. | N01–N15 listesinde olmaması bunu otomatik onay yapmaz; genel parser/semantic ve managed payload ömrü henüz tamam değil. |
| DN08–DN09, U072–U074 | TYPE/CLASS/FUNCTION generic parametreleri, opsiyonel WHERE yetenek kısıtı ve LIBTYPE<T>. | Generic kopyalama, layout/ABI, provider sürümü ve somutlaştırma cache’i önce çözülmeli. |
| DN10–DN11, U075–U077 | Lambda x => ifade, closure capture, lazy STREAM MAP/FILTER/TAKE/SKIP ve terminal REDUCE. | Closure BYVAL/BYREF, tek tüketim, sıra, close ve owner ömrü tek sözleşme ister. |
| U078–U080 | FOR AWAIT, TASKGROUP gözetimi ve değer üreten anonim PIPE. | Mevcut TASK/PIPE biçimleri korunur; worker ve iptal provider’ı olmadan sözdizimi tamam sayılmaz. |
| DN13–DN17, U081–U084 | REQUIRES/ENSURES/INVARIANT/OLD; TABLE sorgusu; bounded OBSERVABLE; EFFECTS. | Kontrat, sorgu, reaktif kuyruk ve etki sistemi ayrı sağlayıcı/hata/performans yüzeyleridir; tek genel META özelliği değildir. |

### Yeni yazımların nasıl çalıştığına dair örnekler

DN06/07 ile beklenen başarısızlık değeri exception’dan ayrılır; MATCH bir kez hesaplanmış sonucu yalnız uygun kola verir:

```basic
DIM r AS RESULT OF I32, STRING = Ok(42)
MATCH r
    CASE Ok(v) THEN PRINT v
    CASE Err(e) THEN PRINT e
END MATCH
' 42; yalnız Ok kolu çalışır.
```

DN08 generic bildirimi T’nin işlemlerini kısıt listesine bağlar; her T üzerinde rastgele operator çağrısı yapılamaz:

```basic
CLASS Kuyruk<T>
END CLASS

FUNCTION Buyuk<T>(a AS T, b AS T) AS T WHERE T: IComparable
    IF a > b THEN RETURN a
    RETURN b
END FUNCTION
```

N01 değerli döngüde her normal bitiş yolu YIELD üretir; erken BREAK VALUE sonucu seçer:

```basic
DIM i AS I32 = 0
DIM sonuc AS I32
sonuc = WHILE i < 3
    i += 1
    IF i = 2 THEN BREAK VALUE 20
ELSE
    YIELD 0
WEND
PRINT sonuc
' 20; ELSE bu çalışmada atlanır.
```

N05 lazy akışta MAP/FILTER öğe başına çalışır; REDUCE tek sayısal sonuç verir:

```basic
DIM sayilar AS LIST = [1, 2, 3, 4]
DIM toplam AS I32
toplam = sayilar.MAP(x => x * 2).FILTER(x => x > 4).REDUCE(0, (a, b) => a + b)
PRINT toplam
' 14
```

N07 sözleşmede REQUIRES girişte, ENSURES başarılı dönüşte denetlenir. OLD(bakiye) giriş değeridir; nesne grafını derin kopyalamaz:

```basic
METHOD Cek(miktar AS I64) AS BOOLEAN
    REQUIRES miktar > 0
    ENSURES bakiye = OLD(bakiye) - IFF(RESULT, miktar, 0)
    IF bakiye < miktar THEN RETURN FALSE
    bakiye -= miktar
    RETURN TRUE
END METHOD
' bakiye=100, miktar=60 ise TRUE ve bakiye=40.
```

N11 sorgu sonucu satır ve sütun şemalı TABLE’dır; eşleşmeyen satırlar WHERE aşamasında elenir, sıra yalnız ORDER BY ile garanti edilir:

```basic
sonuc = FROM olcum AS o
    WHERE o.ph >= 6.5 ANDALSO o.ph <= 8.5
    GROUP BY o.tank_id
    SELECT o.tank_id AS tank, AVG(o.sicaklik) AS ort
    ORDER BY tank ASC
```

N03 görev kapsamı, yalnız o kapsamda başlatılan işlerin sahibidir; eski TASK JOIN sonucu değişmez:

```basic
TASKSCOPE workers AS TASKGROUP
    DIM t AS TASK OF I32 = SPAWN IkiKat(21)
    workers.ADD(t)
END TASKSCOPE
' Kapsam JOIN noktasına kadar işleri toplar; hata/iptal politikası N03 kararına bağlıdır.
```

N09 abonelik handle’ı DISPOSE ile kapatılır; bounded FIFO dolarsa açık kapasite tanısı verir:

```basic
DIM sensor AS OBSERVABLE OF F64
DIM sub AS SUBSCRIPTION = sensor.SUBSCRIBE(x => PRINT x)
sensor.EMIT(32.5)
sub.DISPOSE()
' Callback bir kez 32.5 görür; kapasite ve worker sırası bildirilmiş olmalıdır.
```

Bu örnekler N maddelerinin yazım ve çalışma anlamını tartışmak içindir; N satırları karara çevrilmeden parser’a yeni reserved word eklenmez. DATA/READ, koleksiyon sabitleri, RATIONAL ve TASK OF T örnekleri bu belgenin ilgili bölümlerinde ayrı ayrı açıklanmıştır.

## 19. Tartışma için karar gereken başlıklar

1. **Elmas kalıtım:** S-555 ortak tabanı nesnede bir kez tutma kararı mı bağlayıcı? Önerim evet; N15 çift kopya önerisi bunu ve ABI’yi değiştiriyor.
2. **Dizi EACH:** FOR EACH’te dizi öğeleri gövde içi değişiklikten sonra canlı mı okunur, yoksa snapshot mı? 10 Kasım denetimi genelleştirilmiş O(n) kopyayı reddediyor. Önerim mevcut doğru canlı-array davranışını korumak; snapshot isteyen açık işlem/provider seçsin. REDIM ve çok boyutlu dizi için de açık karar gerekir.
3. **STRING:** LEN Unicode scalar, BYTELEN UTF-8 byte, LEFT/MID/RIGHT scalar-safe olsun mu? 14 Ekim metin tasarımı bunu öneriyor; diğer motorların gerçek LEN sonucu ve WSTRING iç kodlaması doğrulanmalı.
4. **VAL ve Parse:** VAL("abc") sonucu NAN mı, hata mı; VAL("nan") geçerli NAN mı yoksa eski karar gibi 0 mı; 12abc önek okuması korunacak mı? Önerim VAL’ı eski önek okuyucu bırakmak, NAN/Inf/boş/overflow kurallarını açıkça yazmak ve tam metin doğrulamasını tipli Parse/RESULT ailesine vermek. Parse’in kaynak yazımı henüz seçilmedi.
5. **Koleksiyon tipleri:** LIST<T>/DICT<K,V>/SET<T> public statik tipleri ne zaman bağlayıcı olacak; unparameterized eski handle’lar ANY mi? SETHAS STRING imzası ve OBJECT dönen GET nasıl geçiş yapacak? Önerim eski API’yi uyumluluk katmanında korumak, yeni MIR operation provider’larını generic tipe göre çözmek.
6. **PTR TO T:** Tip+stride ile sınırlı raw pointer mı, yoksa provenance/ömür de taşıyan referans mı? Önerim scale bilgisini PTR TO T’de, bounds/generation/lease garantisini ayrı checked REF’te tutmak; fakat 14 Ekim tasarımındaki provenance cümlesini önce uzlaştırmak.
7. **İşleç ve dönüşüm:** ^ ile XOR aynı AST/öncelik mi; tekil eksi ve ** matematikteki sırada mı; CINT/CLNG ikisi de I32 aliası mı? Önerim aynı alias aynı öncelik, kuvvetin tekil eksiden önce hesaplanması, genişlik isteyenin I64 yazması.
8. **TYPE/STRUCT ve DERIVE:** STRUCT, TYPE’ın uyumluluk adı mı yoksa ayrı C layout’u mu? Kullanıcı tipi DERIVE ile META generator DERIVE ayrılacak mı? Önerim kaynak dilinde bir veri modeli ve ayrı, açık ABI özellikleri; compiler kaynak üretme araçları normal BASIC yüzeyine taşınmamalı.
9. **META ve N taslakları:** 37 compiler-meta adının hangi küçük alt kümesi normal BASIC programcısına gerçek değer sağlar? TASKSCOPE/OUTCOME, STREAM, contract profile, TABLE, OBSERVABLE, EFFECTS ve overload kurallarının hangileri bağlayıcı karar? Önerim N satırlarını tek tek kabul/ret etmeden yeni sözcükleri lexer’a eklememek.

Diğer alanlarda kaynaklarda ortak kalan kuralı kullanmak yeterlidir: typed MIR bir kez çözülür, her hedef aynı sonucu veya aynı hata ailesini üretir; unsupported sağlayıcı sessiz değer döndürmez.

## 20. Kaynaklar

- [9 Kasım birleşik dil gelişimi](../../docs/tasarim/UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md)
- [BSS 1.0](../../docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md)
- [Genel veri tipi ve birinci sınıf kütüphane tipi tasarımı](../../docs/tasarim/UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md)
- [Dönüşüm aileleri denetimi](../../docs/control/TIP_DONUSUM_AILELERI_20261106.md)
- [Parse/NAN/NONE/ANY/ERROR incelemesi](../../docs/control/PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md)
- [Typed pointer ve raw PTR tasarımı](../../docs/tasarim/UXB_TASARIM_TYPED_POINTER_VE_RAW_PTR_20260920_TR.md)
- [Pointer aritmetiği ve array stride](../../docs/tasarim/UXB_TASARIM_PTR_BYTE_ARITMETIGI_VE_ARRAY_STRIDE_20260920_TR.md)
- [6502 adresleme incelemesi](../../docs/tasarim/UXB_TASARIM_6502_ADRESLEME_VE_PTR_ARITMETIGI_20260920_TR.md)
- [S-555 çoklu kalıtım kararı](../../docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md)
- [Canlı EACH parser](../../src/parser/parser/parser_stmt_flow.fbs#L338)
- [Canlı EACH lowerer](../../src/semantic/iterator_lowering.fbs#L1)
- [Canlı EACH yorumlayıcısı](../../src/runtime/exec/exec_stmt_flow.fbs#L833)
- [Canlı operator sözleşmesi](../../src/parser/parser/parser_adim08_operator_contract.fbs#L1)
- [Builtin registry](../../src/type_binding/type_builtin_registry.fbs#L1)
- [Tip kayıtları](../../src/type_binding/type_kinds.fbs#L1)
- [TASK OF T semantic kuralı](../../src/semantic/semantic_pass_tail.fbs#L1320)
- [Sorun takip defteri](../../ai_koordinasyon/SORUN_TAKIP.md)

Bu tur compiler/runtime kaynağı değiştirilmedi; test veya build çalıştırılmadı. Canlı kaynak tablosu statik dosya ve koordinasyon kaydı incelemesidir; yeni çalışma kanıtı değildir.

