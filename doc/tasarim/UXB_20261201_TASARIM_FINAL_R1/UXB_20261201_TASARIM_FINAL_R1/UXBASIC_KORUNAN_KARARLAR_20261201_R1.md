<!-- R1: 2026-12-01; tarihsel ID korunur, yalnız aidiyet/çelişki satırları revize edilir. Ek bağlayıcı hükümler 00 ve 01/06 belgelerindedir. -->
# uXBasic — Korunan Karar Cümleleri (K listesi)

**Tarih:** 9 Kasım 2026  
**Kapsam:** Doğrudan kullanıcı kararları ve BSS 1.0 tarafından “korunan karar” olarak sınıflandırılan kısa cümleler. Bunlar uygulama/test PASS kanıtı değildir.

**Not:** Sadece K sınıfı; H hedefleri ve N/DN önerileri ayrı kapsamlı envanterdedir.


## A. Dilin kimliği, sözdizimi ve adlandırma

001. uXBasic, BASIC okunabilirliğini koruyan fakat sistem, nesne, görev, bilim, meta ve web programlamasına açılan çok paradigmalı bir dildir.
002. uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında alt çizgi (`_`) kullanılmaz.
003. uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında BASIC tipi sonekleri (`$`, `%`, `!`, `#` vb.) kullanılmaz.
004. uXBasic çekirdeğinde komut, fonksiyon ve tanımlayıcıların çözümlemesi büyük/küçük harfe duyarsızdır.
005. Kullanıcı değişken ve fonksiyon adlarında türü belirtmek için `$`, `%`, `#` tür sonekleri kullanılmaz; tip `AS` ve tip sistemiyle açıklanır.
006. Dil, yalın BASIC biçimini temel alır; ileri sistemin karmaşıklığı programcıya zorunlu tutulmaz.
007. Yeni alanlara özgü yüzlerce anahtar sözcük zorla çekirdeğe eklenmez; kütüphane, ad alanı ve modül yüzeyiyle genişletme tercih edilir.
008. `INCLUDE`, `IMPORT`, `USING`, `ALIAS`, `MODULE` ve `NAMESPACE` farklı ihtiyaçları karşılayan ayrı dil araçlarıdır.
009. Kullanıcının `.bas` dosyaları `INCLUDE` kapsamındadır; `.fbs` derleyicinin iç FreeBASIC modülleridir.
010. uXBasic için `.hx` başlık uzantısı benimsenmez.
011. Yerleşik fonksiyonla çakışan kullanıcı işlevi `SHADOW` bildirimiyle tanımlanabilir; yerleşiğe nitelikli adla erişim korunur.
012. `DECLARE FUNCTION`, `DECLARE SUB`, `DECLARE EVENT`, `DECLARE PIPE`, `DECLARE THREAD` ve `DECLARE PARALEL` ailesinde ön bildirim tercih edilir fakat genel olarak zorunlu değildir.
013. Dil adı, anahtar sözcük ve işlemci adlarında kanonik tek bir yazım korunur; yalnız biçimsel takma adlar varsa açıkça belirtilir.

## B. İfade, komut, işlem ve çağrı semantiği

014. Bir komutun veya fonksiyonun ürettiği değer ve yan etkiler başka komut ve fonksiyonların bileşimi içinde kullanılabilmelidir.
015. uXBasic doğrudan ve karşılıklı özyinelemeyi destekler; kullanıcı kararı olarak iç içe çağrı sınırı en fazla 255 düzeydir.
016. `SUB` sonuç döndürmeyen yordam, `FUNCTION` ise tipli sonuç döndüren işlevdir.
017. `RETURN` içinde bulunulan işlev veya yordamın dönüşüdür; yeni döngü/PIPE sonuç üretme mekanizmasına dönüşmez.
018. Önceden bildirilmeyen fakat gerçekten tanımlı bir yordam çağrılabilir; hiç tanımlanmamış çağrı açık hata vermelidir.
019. Kullanıcı ve yerleşik işlevlerin çağrıları başka ifadelerin içinde iç içe kullanılabilir.
020. Klasik BASIC bağlamında `=` atama ve eşitlik için ayrı dilbilgisi konumlarında kullanılabilir; `==` açık karşılaştırmadır.

## C. Akış, döngüler ve veriye erişim

021. `IF/ELSEIF/ELSE`, `SELECT CASE`, `FOR/NEXT`, `DO/LOOP`, `WHILE/WEND`, `GOTO/GOSUB` ve `EXIT` klasik dil yüzeyinde korunur.
022. `FOR EACH` virgülle verilmiş ifadeleri girişte birer kez değerlendirir ve girişteki görünümle ilerler.
023. `DO EACH` virgülle verilmiş ifadeleri sıra kendilerine geldiğinde yeniden hesaplar; canlı kaynak değişiklikleri izlemeyi etkileyebilir.
024. `FOR EACH` için snapshot denilmesi her referans nesnenin derin kopyalanması demek değildir.
025. `DO EACH` sırasında koleksiyona ekleme, silme veya büyütmeden kaynaklanan döngü ve indeks risklerini programcı ile sağlayıcı sözleşmesi yönetir.
026. `BREAK`, döngüyü erken sonlandırır; bu döngünün `ELSE` kolu çalışmaz.
027. `CONTINUE`, aynı döngünün sıradaki yinelemesine geçer; `RETURN`, çevreleyen işlevden döner.
028. Sonuç üreten `WHILE` yapısında sıfır yineleme ve doğal bitiş yolları için açık `ELSE` sonucu gerekir; örtük son-ifadeden sonuç alınmaz.
029. `FOR VALUE` adlı yeni bir döngü ailesi eklenmez; sonuç üreten döngü gereksinimi `WHILE/WEND` çizgisinde çözülür.
030. Normal çalışmaya örtük, genel 40.000 adım sınırı eklenmez; açıkça verilen sınırlar kendi fazlarında uygulanır.
031. Önişlemci genişletme limiti, çalışma zamanı döngü veya CPU süresi sınırıyla aynı şey değildir.
032. `DATA` değerlerinin kaynağı etikete bağlanabilir; `RESTORE etiket` ilgili veri konumuna gider, etiketsiz `RESTORE` başlangıca döner.
033. `READ`, hedefleri sırayla doldurur; veri bittiğinde veya geçersiz dönüşümde sessiz varsayılan değer yerine hata üretir.
034. `DATA/READ/RESTORE` için mevcut geçerli tanımlayıcı adları korunur; sözcükler doğru bağlamda tanınır.

## D. Tipler, sayılar, metinler ve koleksiyonlar

035. Mantıksal tipin kanonik adı `BOOLEAN`dır; `BOOL` adı asıl isim değildir.
036. Klasik BASIC mantık değerleri `TRUE=-1` ve `FALSE=0` olarak korunur.
037. `NAN` ve `INF`, sayıların özel anlamlı tırnaksız kaynak öğeleridir; `"nan"` ve `"inf"` metin literalidir.
038. `VAL("abc")` geçersiz metin için geçerli sayı olan sıfırı değil, `NaN`/geçersiz sonuç durumunu üretmelidir.
039. `VALINT` adlı ayrı bir yerleşik işlev eklenmesi kabul edilmiş karar değildir.
040. İşaretli tam sayılar `I8/I16/I32/I64`, işaretsizler `U8/U16/U32/U64` ailesiyle açıkça adlandırılır.
041. `BIGI` ve `BIGINT` aynı büyük tamsayı tipini ifade eder; büyük sayı ailesinde `BIGF`, `BIGD` ve `BALL` ayrıdır.
042. `U32` ile `U32` aritmetiğinde işaretsiz 32 bit sonuç ve mod 2^32 davranışı korunur.
043. `REDIM`, veri deposunu taşıyabilir; bu durumda önceden alınmış ham işaretçilerin geçerliliği garanti edilmez.
044. `TYPE`, `STRUCT` ve `UNION` birbirinin tam eş adı değildir; veri yerleşimi ve ABI davranışları ayrıdır.
045. `TYPE` alanları başka `TYPE`ları ve geçerli özyinelemeli veri yapılarını içerebilir.
046. `LIST`, sıra ve tekrarı; `DICT`, anahtar-değer ilişkisini; `SET`, tekilliği korur.
047. Hedef tip açıkken `()`, `[]` ve `{}` sözdizimleri dizi/LIST/DICT/SET yüklemek için uygun bağlamlarda kullanılabilir.
048. `DICT` sabitleri anahtar-değer çiftlerini açıkça gösterir; veri sabitlerinin ayraç anlamı beklenen hedef tipçe çözülür.

## E. Bellek, adresler ve sistem programlama

049. uXBasic bellekte gerçek süreç adreslerine `PTR`, `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve ilgili işlemlerle doğrudan erişebilir.
050. Güvenli çalışma için isteğe bağlı bir `VIRTUAL` bellek alanı da sunulur; bütün bellek işlemleri zorunlu tek sanal alana kilitlenmez.
051. Temel adres sınıfları `NATIVE` ve `VIRTUAL`dır; `EXTERNAL` ayrı bellek sınıfı değil adresin dış kaynaktan gelişidir.
052. `AUTO`, adresin kökenine göre bellek sınıfını seçer; sırf sayısal eşik aşımıyla `NATIVE` varsayılmaz.
053. Ham `PTR` üzerindeki `+1` aritmetiği bir bayt ilerler; tipli `PTR TO T` ayrı eleman-adımı kuralına ihtiyaç duyar.
054. `PTR + PTR` geçerli bir adres aritmetiği değildir; iki işaretçi farkı bayt uzaklığıdır.
055. `PEEK/POKE` ailesi B/W/D/Q genişliklerini ve metin için eşlenik `PEEKS/POKES` işlevlerini kapsar.
056. `MEMCOPY` ve `MEMFILL` aileleri ham bellek, dizi ve uygun tamponlara erişir; yönetilen koleksiyon başlıkları ham blok gibi kopyalanmaz.
057. `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve doğrudan dizi erişimi ikinci kopyaya değil aynı gerçek dizi veri alanına yönelir.

## F. Dış çağrı, çalışma zamanı ve kütüphane sınırları

058. uXBasic dış kodlarla `CALL(DLL)` ve `CALL(API)` yüzeyinden, bildirilen ABI ve tiplerle konuşur.
059. Dış işlevler `DECLARE ... LIB ... ALIAS ...` ile bağlanabilir; bildirimin zorunlu olup olmaması genel uXBasic yordam ön bildirimiyle karıştırılmaz.
060. `IMPORT`, C/C++/ASM kaynaklarını alma/derleme yoludur; DLL dosyasını `IMPORT` ile modül sanmak kanonik dış çağrı yöntemi değildir.
061. `INCLUDE`, öncelikle uXBasic `.bas` başlık/kaynak içeriği için kullanılır; `.fbs` derleyici içi kaynaktır.
062. DLL ABI geliştirme hedefinde Win64 üzerinden on adede kadar parametreli dış çağrılar kapsamdadır.
063. Kütüphane yazmak için mevcut C/C++ ve dış DLL/API işlevleri mümkün olduğunca sarmalanır; aynı iş çekirdekte yeniden icat edilmez.
064. [E/R1] uXm servis çağrısı aidiyet kaydı: `@N`, `@!N`, `@#`, `@!#`, `@(ADDR)`, `@!(ADDR)` uXBasic çekirdeği değildir.
065. Sistem süreç işletme yüzeyinde `SHELL` ile birlikte gelişmiş `EXEC/RUN` yolları dönemsel olarak tasarlanmış ve ele alınmıştır; en son sözleşme geriye uyumla denetlenir.

## G. OOP, sınıflar ve dinamik nesne sistemi

066. uXBasic `CLASS`, `INTERFACE`, `EXTENDS`, `IMPLEMENTS`, `NEW`, `DELETE`, `CONSTRUCTOR` ve `DESTRUCTOR` bileşenlerini hedefler.
067. `VIRTUAL` ve `OVERRIDE` gerçek sanal çağrı/hiyerarşi sözleşmesine bağlanmalıdır; yalnız sözdizimi yeterli değildir.
068. `THIS`, `ME` ve `SUPER` aynı şey değildir: lexical/doğrudan nesne, sanal dispatch ve taban erişimi ayrımı korunur.
069. `MAGIC` ve `OPERATOR` kullanıcı tanımlı işlem davranışını sınıfın gerçek metotlarına bağlar.
070. Gerçek, veri taşıyan çoklu kalıtım kullanıcı tarafından B seçeneğiyle hedeflenmiştir; yalnız `MIXIN` veya composition ile değiştirilmez.
071. `MIXIN`, `USES` ve gerçek durum kalıtımı farklı yeteneklerdir; birbirinin yerine gizlice geçirilmez.
072. `UXClazz` için `VALUE`, `DATA`, `ENTITY`, `ACTOR`, `COMPONENT`, `NATIVE` gibi modüler nesne profilleri hedeflenmiştir.
073. `DERIVE EQ/HASH/CLONE/TOSTRING/JSON` gibi türetmeler sözcük değil gerçek metot/şema üretimi olmalıdır.

## H. Olaylar, görevler ve eşzamanlılık

074. `EVENT`, `PIPE`, `THREAD`, `PARALEL`, `SLOT`, `TRIGGER` ve `TASK` aileleri korunur ve yeni görev modeli bunları iptal etmez.
075. `EVENT/PIPE/THREAD/PARALEL` gövdeleri uXBasic kodu taşıyabilir; tipli parametreler ve iç içe görevler kapsam içindedir.
076. Görev gövdelerinde `INPUT`, `OUTPUT` ve `RETURN` bildirimi kullanılabilir ama her gövdeye zorunlu tutulmaz.
077. `SLOT` kimlik uzayı 0–255 aralığında tasarlanmıştır; bu, özyineleme derinliğiyle ayrı bir sınırdır.
078. Aynı `SLOT` kimliğine yeni kayıt gelirse son kayıt öncekini ezer; tetikleme yalnız kayıtlı hedefi çalıştırır.
079. `TRIGGER`, kayıtlı olmayan slot/hedef için sessiz başarı değil tanı üretir.
080. `ON` ve `OFF`, kayıt/etkinleşme davranışını yönetir; kod ve hedef işlevi slot tablosu üzerinden çözülür.
081. `SPAWN/TASK/TASKGROUP` belirli yürütme örneklerini izleyen tamamlayıcı görev sistemidir; eski görev/slot sistemi kaldırılmaz.

## I. Önişlemci, META, derleyici ve hedef eşliği

082. `%%` önişlemcisi lexer önünde tek ortak kaynak üretim mekanizmasıdır; eski A/B ayrımı ayrı yeni motor olarak yaşatılmaz.
083. [K/R1] `%%FOREACH` bütün ortak PP yönergelerini kullanır; `%%PP A/B` ve ilgili CLI seçicileri kaldırılmıştır; no-op yok.
084. [K/R1] `REM %%ATTR` ve `REM %%MIR` tek uygun AST öğesine bağlı META kayıtlarıdır; `REM @[...]` tarihsel belirsiz kayıt, ikinci bağımsız zorunlu kanal değildir.
085. Üretilen uXBasic kaynak kodu da normal lexer/parser/semantic/MIR zincirinden geçer.
086. Kanonik MIR hedefler arası ortak semantik otoritesidir; JS/WASM ikincil süs çıktılar değildir.
087. AST yorumlayıcı, MIR yorumlayıcı, MIR tabanlı x64, eski AST-x64, JavaScript ve WebAssembly ayrı doğrulama sütunlarıdır.
088. Derleyici ve hedefler desteklenmeyen yapıyı sessizce atlayamaz veya sahte sıfır döndüremez; açık tanı zorunludur.
089. Kaynakta tanınan her gerçek dil öğesinin parser, anlamsal çözümleme, alt gösterim ve gerekli hedeflerde izlenebilir yaşam döngüsü olmalıdır.
090. Tip, layout, tanı, opcode ve kütüphane sağlayıcı tanımları için tek yetkili kayıt/matris benimsenir; aynı iş için rakip kayıt sistemi çoğaltılmaz.
091. Doğrulanmamış MIR yürütülmez veya yerel kod üretimine geçirilmez; malformed girdi açık ret alır.
092. Compiler kaynakları `.fbs` FreeBASIC modülleriyle yürütülür; dilin kendi kaynak dosyaları ile derleyici modülleri karıştırılmaz.
093. Yeni kütüphane ve derleyici yetenekleri olumlu test kadar negatif test, hata temizliği, bellek ve hedef eşliğiyle kabul edilir.
094. Yeni özellik eski programın gözlenebilir davranışını gerekçesiz değiştiremez; gerekli hata düzeltmesi ayrıca sürüm/test kanıtı taşır.

## Belirsizlik / karar çakışması uyarısı

Bu liste eski ve yeni tarihli kullanıcı kararlarını kapsar; nihai öncelik her zaman en son doğrudan kullanıcı kararındadır. 1 MiB sanal alan, RUN/EXEC/SHELL, ZERO/ONE eşdeğerliği, parametre olabilen yan etkili komutlar, PUBLIC/PRIVATE varsayımı ve VAL("nan") ayrıntıları için kapsamlı belgedeki çakışma incelemesine bakılmalıdır.

## Kaynaklar

UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md (K01–K11), uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24_v2.md ve 2025–2026 uXBasic konuşma kararları.

## 1 Aralık R1 ek hükümleri

R1-01…R1-12: `00_R1_TASARIM_DONDURMA.md`, `01_META_INLINE_ATTR_SOZLESMESI.md` ve `06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` normatif eklerdir. F30 ve D30 çelişmeyen kararları aynen geçerlidir.
