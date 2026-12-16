<!-- R1: 2026-12-01; tarihsel ID korunur, yalnız aidiyet/çelişki satırları revize edilir. Ek bağlayıcı hükümler 00 ve 01/06 belgelerindedir. -->
# uXBasic — Kısa Karar ve İlke Cümleleri Envanteri

**Tarih:** 9 Kasım 2026  
**Nitellik:** Konuşma geçmişi ve erişilebilen tasarım belgelerinden derleme; **compiler test raporu değildir**.  
**Öncelik:** Son doğrudan kullanıcı kararı > eski kullanıcı kararı > sürümlü hedef belgesi > kod/test > yardımcı model önerisi.

**Durum anahtarı:** **K** = doğrudan kullanıcı kararı veya BSS'nin *korunan karar* olarak kaydettiği kural; **H** = V2/BSS hedef semantiği (uygulama tamamlandı demek değildir); **Ö** = henüz onaylanmamış öneri. 'K' etiketi de bugünkü kaynakta çalıştığı anlamına gelmez.


## A. Dilin kimliği, sözdizimi ve adlandırma

001. **[K]** uXBasic, BASIC okunabilirliğini koruyan fakat sistem, nesne, görev, bilim, meta ve web programlamasına açılan çok paradigmalı bir dildir.
002. **[K]** uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında alt çizgi (`_`) kullanılmaz.
003. **[K]** uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında BASIC tipi sonekleri (`$`, `%`, `!`, `#` vb.) kullanılmaz.
004. **[K]** uXBasic çekirdeğinde komut, fonksiyon ve tanımlayıcıların çözümlemesi büyük/küçük harfe duyarsızdır.
005. **[K]** Kullanıcı değişken ve fonksiyon adlarında türü belirtmek için `$`, `%`, `#` tür sonekleri kullanılmaz; tip `AS` ve tip sistemiyle açıklanır.
006. **[K]** Dil, yalın BASIC biçimini temel alır; ileri sistemin karmaşıklığı programcıya zorunlu tutulmaz.
007. **[K]** Yeni alanlara özgü yüzlerce anahtar sözcük zorla çekirdeğe eklenmez; kütüphane, ad alanı ve modül yüzeyiyle genişletme tercih edilir.
008. **[K]** `INCLUDE`, `IMPORT`, `USING`, `ALIAS`, `MODULE` ve `NAMESPACE` farklı ihtiyaçları karşılayan ayrı dil araçlarıdır.
009. **[K]** Kullanıcının `.bas` dosyaları `INCLUDE` kapsamındadır; `.fbs` derleyicinin iç FreeBASIC modülleridir.
010. **[K]** uXBasic için `.hx` başlık uzantısı benimsenmez.
011. **[K]** Yerleşik fonksiyonla çakışan kullanıcı işlevi `SHADOW` bildirimiyle tanımlanabilir; yerleşiğe nitelikli adla erişim korunur.
012. **[K]** `DECLARE FUNCTION`, `DECLARE SUB`, `DECLARE EVENT`, `DECLARE PIPE`, `DECLARE THREAD` ve `DECLARE PARALEL` ailesinde ön bildirim tercih edilir fakat genel olarak zorunlu değildir.
013. **[K]** Dil adı, anahtar sözcük ve işlemci adlarında kanonik tek bir yazım korunur; yalnız biçimsel takma adlar varsa açıkça belirtilir.
014. **[H]** Yeni anahtar sözcükler gerekli olduğunda bağlamsal olabilir; eskiden geçerli bir tanımlayıcı sessizce anahtar sözcüğe çevrilmez.
015. **[H]** Türkçe ve Unicode tanımlayıcılar mevcut desteklenen normalleştirme/harf katlama kurallarını korur; kanıtsız yeni normalizasyon eklenmez.

## B. İfade, komut, işlem ve çağrı semantiği

016. **[K]** Bir komutun veya fonksiyonun ürettiği değer ve yan etkiler başka komut ve fonksiyonların bileşimi içinde kullanılabilmelidir.
017. **[K]** uXBasic doğrudan ve karşılıklı özyinelemeyi destekler; kullanıcı kararı olarak iç içe çağrı sınırı en fazla 255 düzeydir.
018. **[K]** `SUB` sonuç döndürmeyen yordam, `FUNCTION` ise tipli sonuç döndüren işlevdir.
019. **[K]** `RETURN` içinde bulunulan işlev veya yordamın dönüşüdür; yeni döngü/PIPE sonuç üretme mekanizmasına dönüşmez.
020. **[K]** Önceden bildirilmeyen fakat gerçekten tanımlı bir yordam çağrılabilir; hiç tanımlanmamış çağrı açık hata vermelidir.
021. **[K]** Kullanıcı ve yerleşik işlevlerin çağrıları başka ifadelerin içinde iç içe kullanılabilir.
022. **[K]** Klasik BASIC bağlamında `=` atama ve eşitlik için ayrı dilbilgisi konumlarında kullanılabilir; `==` açık karşılaştırmadır.
023. **[H]** Öncelik kuralında çarpma toplamadan önce bağlanır; üs alma sağdan birleşir ve atama düşük önceliklidir.
024. **[H]** Üs alma `**` ile yapılır, `^` bit düzeyi XOR işlevini taşır.
025. **[H]** `SELECT CASE` ilk uyan kolu işletir; C tipi sonrakine düşme (fall-through) yoktur.
026. **[H]** `ANDALSO` ve `ORELSE` kısa devrelidir; değerlendirilmeyen dalın yan etkisi gerçekleşmez.
027. **[H]** İşlev parametreleri, işleç işlenenleri ve koleksiyon öğeleri soldan sağa ve birer kez değerlendirilmelidir.
028. **[H]** İşlem sırası değiştiren optimizasyon yalnız değer, hata, yan etki ve kaynak ömrü korunuyorsa geçerlidir.
029. **[H]** `IFF`/koşullu seçim yalnız seçilmiş dalı değerlendirir.
030. **[H]** `|>` boru işleci soldaki değeri sonraki işleme bir kez aktarır; adlandırılmış `PIPE` ile aynı yapı değildir.
031. **[H]** Atama hedefinin adresi ve sağ tarafı birer kez hesaplanmalı, dönüşüm ve yazma birer kez yapılmalıdır.
032. **[H]** `PRINT`, `INPUT`, atama ve `DECLARE` gibi işlemlerin hepsi kendiliğinden sayısal bir değer üretmez; değersiz/yan etkili işlem ayrı tip sözleşmesine ihtiyaç duyar.
033. **[H]** `VOID` veya içsel `Unit` sessizce sayı ya da `BOOLEAN` olarak kullanılamaz.

## C. Akış, döngüler ve veriye erişim

034. **[K]** `IF/ELSEIF/ELSE`, `SELECT CASE`, `FOR/NEXT`, `DO/LOOP`, `WHILE/WEND`, `GOTO/GOSUB` ve `EXIT` klasik dil yüzeyinde korunur.
035. **[K]** `FOR EACH` virgülle verilmiş ifadeleri girişte birer kez değerlendirir ve girişteki görünümle ilerler.
036. **[K]** `DO EACH` virgülle verilmiş ifadeleri sıra kendilerine geldiğinde yeniden hesaplar; canlı kaynak değişiklikleri izlemeyi etkileyebilir.
037. **[K]** `FOR EACH` için snapshot denilmesi her referans nesnenin derin kopyalanması demek değildir.
038. **[K]** `DO EACH` sırasında koleksiyona ekleme, silme veya büyütmeden kaynaklanan döngü ve indeks risklerini programcı ile sağlayıcı sözleşmesi yönetir.
039. **[K]** `BREAK`, döngüyü erken sonlandırır; bu döngünün `ELSE` kolu çalışmaz.
040. **[K]** `CONTINUE`, aynı döngünün sıradaki yinelemesine geçer; `RETURN`, çevreleyen işlevden döner.
041. **[K]** Sonuç üreten `WHILE` yapısında sıfır yineleme ve doğal bitiş yolları için açık `ELSE` sonucu gerekir; örtük son-ifadeden sonuç alınmaz.
042. **[K]** `FOR VALUE` adlı yeni bir döngü ailesi eklenmez; sonuç üreten döngü gereksinimi `WHILE/WEND` çizgisinde çözülür.
043. **[K]** Normal çalışmaya örtük, genel 40.000 adım sınırı eklenmez; açıkça verilen sınırlar kendi fazlarında uygulanır.
044. **[K]** Önişlemci genişletme limiti, çalışma zamanı döngü veya CPU süresi sınırıyla aynı şey değildir.
045. **[K]** `DATA` değerlerinin kaynağı etikete bağlanabilir; `RESTORE etiket` ilgili veri konumuna gider, etiketsiz `RESTORE` başlangıca döner.
046. **[K]** `READ`, hedefleri sırayla doldurur; veri bittiğinde veya geçersiz dönüşümde sessiz varsayılan değer yerine hata üretir.
047. **[K]** `DATA/READ/RESTORE` için mevcut geçerli tanımlayıcı adları korunur; sözcükler doğru bağlamda tanınır.
048. **[H]** Normal, hata, `BREAK`, `CONTINUE`, `RETURN` ve iptal çıkışları ilgili kapsamın kaynaklarını doğru sırada temizlemelidir.
049. **[H]** `STRING/WSTRING` üzerinde `FOR EACH` karakter dolaşımı Unicode kod noktalarını gözetmelidir; byte dizisiyle karıştırılmamalıdır.
050. **[H]** `LBOUND` ve `UBOUND` için boyut verilmezse varsayılan boyut 1'dir.
051. **[H]** Açık `MAIN ... END MAIN` bulunan dosyada bu blok dışındaki yürütülebilir üst düzey deyimler hata kabul edilir.

## D. Tipler, sayılar, metinler ve koleksiyonlar

052. **[K]** Mantıksal tipin kanonik adı `BOOLEAN`dır; `BOOL` adı asıl isim değildir.
053. **[K]** Klasik BASIC mantık değerleri `TRUE=-1` ve `FALSE=0` olarak korunur.
054. **[K]** `NAN` ve `INF`, sayıların özel anlamlı tırnaksız kaynak öğeleridir; `"nan"` ve `"inf"` metin literalidir.
055. **[K]** `VAL("abc")` geçersiz metin için geçerli sayı olan sıfırı değil, `NaN`/geçersiz sonuç durumunu üretmelidir.
056. **[K]** `VALINT` adlı ayrı bir yerleşik işlev eklenmesi kabul edilmiş karar değildir.
057. **[K]** İşaretli tam sayılar `I8/I16/I32/I64`, işaretsizler `U8/U16/U32/U64` ailesiyle açıkça adlandırılır.
058. **[K]** `BIGI` ve `BIGINT` aynı büyük tamsayı tipini ifade eder; büyük sayı ailesinde `BIGF`, `BIGD` ve `BALL` ayrıdır.
059. **[K]** `U32` ile `U32` aritmetiğinde işaretsiz 32 bit sonuç ve mod 2^32 davranışı korunur.
060. **[H]** `F80` tipinde sayısal yük 10 bayt, hizalama 16 bayt ve dizi eleman adımı 16 bayt olarak ayrı tanımlanır.
061. **[H]** `F80` ve `F128` yalnız ad değişikliğiyle `F64`e indirilmemelidir; aritmetik ve aktarım hassasiyeti korunmalıdır.
062. **[H]** Açık tür dönüşümü ile örtük daraltma aynı kabul edilmez; işaret, taşma ve hassasiyet kaybı kurallıdır.
063. **[H]** `BOOLEAN(0)` yanlıştır; sıfır dışı sayısal değerlerin `BOOLEAN` dönüşümü doğrudur ve `TRUE` sayı sınırında -1'dir.
064. **[H]** Diziler alt/üst indis, sıralama ve eleman adımını taşıyan bir descriptor ve tek gerçek veri deposuyla temsil edilir.
065. **[K]** `REDIM`, veri deposunu taşıyabilir; bu durumda önceden alınmış ham işaretçilerin geçerliliği garanti edilmez.
066. **[K]** `TYPE`, `STRUCT` ve `UNION` birbirinin tam eş adı değildir; veri yerleşimi ve ABI davranışları ayrıdır.
067. **[K]** `TYPE` alanları başka `TYPE`ları ve geçerli özyinelemeli veri yapılarını içerebilir.
068. **[K]** `LIST`, sıra ve tekrarı; `DICT`, anahtar-değer ilişkisini; `SET`, tekilliği korur.
069. **[K]** Hedef tip açıkken `()`, `[]` ve `{}` sözdizimleri dizi/LIST/DICT/SET yüklemek için uygun bağlamlarda kullanılabilir.
070. **[K]** `DICT` sabitleri anahtar-değer çiftlerini açıkça gösterir; veri sabitlerinin ayraç anlamı beklenen hedef tipçe çözülür.
071. **[H]** Koleksiyon sabiti öğeleri soldan sağa bir kez çalışır; kurulum başarısızsa yarım nesne hedefe yayımlanmaz.
072. **[H]** `STRING` uzunluğu C dizgesinin ilk NUL baytında otomatik son bulma kuralı değildir; metin türü yönetilen uzunluk taşır.
073. **[H]** Yerleşik `LEN`, `MID`, `INSTR` mevcut indeksleme sözleşmelerini korur; yeni Unicode yardımcıları byte/kod noktası/grapheme ayrımını açık yapar.

## E. Bellek, adresler ve sistem programlama

074. **[K]** uXBasic bellekte gerçek süreç adreslerine `PTR`, `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve ilgili işlemlerle doğrudan erişebilir.
075. **[K]** Güvenli çalışma için isteğe bağlı bir `VIRTUAL` bellek alanı da sunulur; bütün bellek işlemleri zorunlu tek sanal alana kilitlenmez.
076. **[K]** Temel adres sınıfları `NATIVE` ve `VIRTUAL`dır; `EXTERNAL` ayrı bellek sınıfı değil adresin dış kaynaktan gelişidir.
077. **[K]** `AUTO`, adresin kökenine göre bellek sınıfını seçer; sırf sayısal eşik aşımıyla `NATIVE` varsayılmaz.
078. **[K]** Ham `PTR` üzerindeki `+1` aritmetiği bir bayt ilerler; tipli `PTR TO T` ayrı eleman-adımı kuralına ihtiyaç duyar.
079. **[K]** `PTR + PTR` geçerli bir adres aritmetiği değildir; iki işaretçi farkı bayt uzaklığıdır.
080. **[K]** `PEEK/POKE` ailesi B/W/D/Q genişliklerini ve metin için eşlenik `PEEKS/POKES` işlevlerini kapsar.
081. **[K]** `MEMCOPY` ve `MEMFILL` aileleri ham bellek, dizi ve uygun tamponlara erişir; yönetilen koleksiyon başlıkları ham blok gibi kopyalanmaz.
082. **[K]** `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve doğrudan dizi erişimi ikinci kopyaya değil aynı gerçek dizi veri alanına yönelir.
083. **[H]** `BYREF` aynı veri konumuna takma başvurudur; `BYVAL` ilgili tipin kopyalama sözleşmesini uygular.
084. **[H]** `STRPTR` gibi FFI metin işaretçileri sahipliği belirtilmemiş kalıcı nesne işaretçileri sayılmaz.
085. **[H]** `MemoryRef`, bellek sınıfı, kaynak, uzunluk, izin, owner, nesil ve ömür bilgilerini birlikte izler.
086. **[H]** Serbest bırakılmış veya yeniden ayrılmış adresin eski güvenli referansı, aynı ham adrese denk gelse de yeniden geçerli sayılamaz.
087. **[H]** `NEW` nesne kurar; nesne ömrü, yıkıcı ve `DELETE` semantiği bütün motorlarda eşdeğer olmalıdır.
088. **[H]** Mevcut belgeli `DELETE NULL` ve çift `DELETE` davranışı yeni düzenlemede sessizce değiştirilmez.
089. **[H]** Paylaşılan bellekte kilit yalnız kontrol anında değil erişimin tamamı boyunca doğru ömür güvencesini sağlamalıdır.

## F. Dış çağrı, çalışma zamanı ve kütüphane sınırları

090. **[K]** uXBasic dış kodlarla `CALL(DLL)` ve `CALL(API)` yüzeyinden, bildirilen ABI ve tiplerle konuşur.
091. **[K]** Dış işlevler `DECLARE ... LIB ... ALIAS ...` ile bağlanabilir; bildirimin zorunlu olup olmaması genel uXBasic yordam ön bildirimiyle karıştırılmaz.
092. **[K]** `IMPORT`, C/C++/ASM kaynaklarını alma/derleme yoludur; DLL dosyasını `IMPORT` ile modül sanmak kanonik dış çağrı yöntemi değildir.
093. **[K]** `INCLUDE`, öncelikle uXBasic `.bas` başlık/kaynak içeriği için kullanılır; `.fbs` derleyici içi kaynaktır.
094. **[K]** DLL ABI geliştirme hedefinde Win64 üzerinden on adede kadar parametreli dış çağrılar kapsamdadır.
095. **[K]** Kütüphane yazmak için mevcut C/C++ ve dış DLL/API işlevleri mümkün olduğunca sarmalanır; aynı iş çekirdekte yeniden icat edilmez.
096. **[E/R1]** uXm kararına ait altı sayısal servis çağrısı `@N`, `@!N`, `@#`, `@!#`, `@(ADDR)`, `@!(ADDR)` uXBasic çekirdek kapsamından çıkarılmış aidiyet kaydıdır. Başka belgeli @ kullanımları bu hükümden etkilenmez.
097. **[K]** Sistem süreç işletme yüzeyinde `SHELL` ile birlikte gelişmiş `EXEC/RUN` yolları dönemsel olarak tasarlanmış ve ele alınmıştır; en son sözleşme geriye uyumla denetlenir.
098. **[H]** Yerel süreç ve dosya işlemleri hedef hostun gerçek sağlayıcılarıyla çalışır; browserda yerel OS özelliği varmış gibi yapılmaz.
099. **[H]** `LIBTYPE`, kütüphane türünün layout, yaşam, yöntem, ABI ve hedef yeteneklerini birlikte tanımlar.
100. **[H]** Dış sağlayıcı olmadan yalnız bildirim veya wrapper görünmesi, işlevin çalıştığı kanıtı değildir.

## G. OOP, sınıflar ve dinamik nesne sistemi

101. **[K]** uXBasic `CLASS`, `INTERFACE`, `EXTENDS`, `IMPLEMENTS`, `NEW`, `DELETE`, `CONSTRUCTOR` ve `DESTRUCTOR` bileşenlerini hedefler.
102. **[K]** `VIRTUAL` ve `OVERRIDE` gerçek sanal çağrı/hiyerarşi sözleşmesine bağlanmalıdır; yalnız sözdizimi yeterli değildir.
103. **[K]** `THIS`, `ME` ve `SUPER` aynı şey değildir: lexical/doğrudan nesne, sanal dispatch ve taban erişimi ayrımı korunur.
104. **[K]** `MAGIC` ve `OPERATOR` kullanıcı tanımlı işlem davranışını sınıfın gerçek metotlarına bağlar.
105. **[K]** Gerçek, veri taşıyan çoklu kalıtım kullanıcı tarafından B seçeneğiyle hedeflenmiştir; yalnız `MIXIN` veya composition ile değiştirilmez.
106. **[K]** `MIXIN`, `USES` ve gerçek durum kalıtımı farklı yeteneklerdir; birbirinin yerine gizlice geçirilmez.
107. **[K]** `UXClazz` için `VALUE`, `DATA`, `ENTITY`, `ACTOR`, `COMPONENT`, `NATIVE` gibi modüler nesne profilleri hedeflenmiştir.
108. **[K]** `DERIVE EQ/HASH/CLONE/TOSTRING/JSON` gibi türetmeler sözcük değil gerçek metot/şema üretimi olmalıdır.
109. **[H]** `CLASS` bildirimiyle değişken oluşturmak tek başına heap nesnesi kurmaz; başlangıç `NULL`, gerçek nesne üretimi `NEW` ile yapılır.
110. **[H]** `CLASS` ve `INTERFACE` için yeni üyelerin varsayılan erişimi güncel hedefte `PUBLIC` olarak anılmıştır; yaşayan kaynakla uyuşması ayrıca sınanmalıdır.
111. **[H]** Gerçek vtable, object layout ve slot kimliği bilinmeden x64 sanal çağrı üretimi tamamlanmış sayılmaz.
112. **[H]** Birden fazla taban sınıfın alan/metot adı çakışmasında sessiz son-yazan kazanır çözümü uygulanmaz.
113. **[H]** Constructor başarısızlığı kısmen kurulmuş alanları ters sırayla temizler; tamamlanmamış nesne dışarı yayınlanmaz.
114. **[H]** UXClazz kod üretici profili ile runtime `uxclz` handle evreni aynı nesne deposu kabul edilmez; köprü açık sözleşme gerektirir.

## H. Olaylar, görevler ve eşzamanlılık

115. **[K]** `EVENT`, `PIPE`, `THREAD`, `PARALEL`, `SLOT`, `TRIGGER` ve `TASK` aileleri korunur ve yeni görev modeli bunları iptal etmez.
116. **[K]** `EVENT/PIPE/THREAD/PARALEL` gövdeleri uXBasic kodu taşıyabilir; tipli parametreler ve iç içe görevler kapsam içindedir.
117. **[K]** Görev gövdelerinde `INPUT`, `OUTPUT` ve `RETURN` bildirimi kullanılabilir ama her gövdeye zorunlu tutulmaz.
118. **[K]** `SLOT` kimlik uzayı 0–255 aralığında tasarlanmıştır; bu, özyineleme derinliğiyle ayrı bir sınırdır.
119. **[K]** Aynı `SLOT` kimliğine yeni kayıt gelirse son kayıt öncekini ezer; tetikleme yalnız kayıtlı hedefi çalıştırır.
120. **[K]** `TRIGGER`, kayıtlı olmayan slot/hedef için sessiz başarı değil tanı üretir.
121. **[K]** `ON` ve `OFF`, kayıt/etkinleşme davranışını yönetir; kod ve hedef işlevi slot tablosu üzerinden çözülür.
122. **[K]** `SPAWN/TASK/TASKGROUP` belirli yürütme örneklerini izleyen tamamlayıcı görev sistemidir; eski görev/slot sistemi kaldırılmaz.
123. **[H]** `TASK` tutamacı ve `TASKGROUP`, sonuç/hata/bekleme ve yaşamı açık durumlarla taşır.
124. **[H]** `SHARED`, `ATOMIC` ve `MUTEX` aynı anda çalışan görevlerin paylaşılan veri davranışını açıklaştırır.
125. **[H]** Gerçek native paralellik veya browser/Node worker iddiası, gerçekten çalışan worker ve ölçülen yürütmeyle kanıtlanmalıdır.
126. **[H]** `CANCEL` isteği ile görevin gerçekten bitişi ayrıdır; timeout otomatik tamamlanma sayılmaz.

## I. Önişlemci, META, derleyici ve hedef eşliği

127. **[K]** `%%` önişlemcisi lexer önünde tek ortak kaynak üretim mekanizmasıdır; eski A/B ayrımı ayrı yeni motor olarak yaşatılmaz.
128. **[K/R1]** `%%FOREACH` içinde ortak yönergeler çalışır; `%%PP A/B`, `--pp`, `--preprocessor` kaldırılmıştır; no-op alias yok (F30-02).
129. **[K/R1]** `REM %%` META kanalı, `REM %%ATTR` ve `REM %%MIR` tek öğeye bağlanır. Tarihsel `REM @[...]` bağımsız sözleşmesi doğrulanmadığından yeni ikinci bağlama kanalı olarak zorunlu değildir; R1 bağlama hükümleri uygulanır.
130. **[K]** Üretilen uXBasic kaynak kodu da normal lexer/parser/semantic/MIR zincirinden geçer.
131. **[K]** Kanonik MIR hedefler arası ortak semantik otoritesidir; JS/WASM ikincil süs çıktılar değildir.
132. **[K]** AST yorumlayıcı, MIR yorumlayıcı, MIR tabanlı x64, eski AST-x64, JavaScript ve WebAssembly ayrı doğrulama sütunlarıdır.
133. **[K]** Derleyici ve hedefler desteklenmeyen yapıyı sessizce atlayamaz veya sahte sıfır döndüremez; açık tanı zorunludur.
134. **[K]** Kaynakta tanınan her gerçek dil öğesinin parser, anlamsal çözümleme, alt gösterim ve gerekli hedeflerde izlenebilir yaşam döngüsü olmalıdır.
135. **[K]** Tip, layout, tanı, opcode ve kütüphane sağlayıcı tanımları için tek yetkili kayıt/matris benimsenir; aynı iş için rakip kayıt sistemi çoğaltılmaz.
136. **[K]** Doğrulanmamış MIR yürütülmez veya yerel kod üretimine geçirilmez; malformed girdi açık ret alır.
137. **[K]** Compiler kaynakları `.fbs` FreeBASIC modülleriyle yürütülür; dilin kendi kaynak dosyaları ile derleyici modülleri karıştırılmaz.
138. **[K]** Yeni kütüphane ve derleyici yetenekleri olumlu test kadar negatif test, hata temizliği, bellek ve hedef eşliğiyle kabul edilir.
139. **[K]** Yeni özellik eski programın gözlenebilir davranışını gerekçesiz değiştiremez; gerekli hata düzeltmesi ayrıca sürüm/test kanıtı taşır.
140. **[H]** Altı motorun fiziksel temsilleri farklı olsa da değer, hata sınıfı, sıralı yan etki ve kaynak ömrü aynı dil sözleşmesine uymalıdır.
141. **[H]** Derleyici belgelerinde `IMPLEMENTED`, `PARTIAL` ve `PLANNED` durumları ayrı gösterilmelidir; yalnız lexer girdisi gerçekleşmiş özellik değildir.
142. **[H]** JS çalışma zamanının Windows/Node/browser/WASM host sağlayıcıları açıkça ayrılır; ortak host sözleşmesi hedefte yeniden kullanılır.

## Önceki kararla karıştırılmaması gereken yeni BSS önerileri

Aşağıdakiler **BSS 1.0 N/DN önerileri**dir; kendiliğinden kesinleşmiş kullanıcı kararı değildir:

- **[Ö]** Sonuç üreten döngü/anonim PIPE için bağlamsal `YIELD`, erken çıkış için `BREAK VALUE` yazımı.
- **[Ö]** `TASKSCOPE`, `ATTACH`, `ADOPT`, `OUTCOME` ile yeni structured-concurrency kapsamı.
- **[Ö]** Streamlerin varsayılan tek tüketimi; `MAP/FILTER/TAKE/SKIP` lazy, `REDUCE` terminal olarak tanımlanması.
- **[Ö]** `OPTION/RESULT`, `MATCH`, `WHILE LET`, generic `WHERE`, lambda ve closure için ayrıntılı yeni yüzey.
- **[Ö]** Yeni kontratların varsayılan ON, kapalı profilin açık manifestli olması.
- **[Ö]** `TABLE` sorgusunun eager/materialized olması ve nullable koşulda yalnız TRUE satırların seçilmesi.
- **[Ö]** Reaktif veri akışlarında sınırlı FIFO, overflow ve explicit abonelik/ömür modeli.
- **[Ö]** Gerçek çoklu kalıtımın elmas çözümü için `BASEVIEW` ve `SUPER[Taban]` yazımı.
- **[Ö]** `PTR TO T` ölçekli işaretçi ve ayrıca checked `REF` tipinin ayrıntılı public yüzeyi.
- **[Ö]** Overload seçiminde tam eşleşme > güvenli yükseltme > explicit dönüşüm isteme öncelik puanları.

## Mutlaka birleştirilmesi gereken karar çakışmaları / açık sınırlar

1. **Komutların parametre olması:** Kullanıcının birleşebilirlik ilkesi korunmuştur; ancak `PRINT` ve atama gibi değer döndürmeyen komutun *yan etkisinin parametre olması*, birinci sınıf etki / deyim ifadesi / `Unit` düzeyinde ayrıca tanımlanmalıdır. Bu durum her komutun sayı döndürdüğü anlamına gelmez.
2. **255 özyineleme sınırı:** Kullanıcının seçtiği üst sınırdır; fonksiyon çağrı yığını, sözdizimsel iç içelik ve SLOT kimlik sınırlarından hangilerinde uygulanacağı mevcut runtime testinden doğrulanmış değildir.
3. **`_` yasağının kapsamı:** Çekirdek *komut ve fonksiyon adları* için net; derleyici iç semboller, `%%` direktif adları ve satır devam karakteri ayrı alanlardır. 24 Eylül V2 örneklerinde alt çizgiyle satır devamı bulunduğundan bütün dil yüzeyine otomatik genellenmemelidir.
4. **`$`/`%` yasağının kapsamı:** Bu karakterler komut/fonksiyon adları ve tip soneklerinde kullanılmaz; ancak `%` aritmetik işleç, `$` metin içeriği veya `%%` önişlemci işareti aynı kuralın ihlali değildir.
5. **`VAL` ve özel sayı metinleri:** `VAL("abc")` için NaN/özel geçersiz sonuç hedefi kesin; tırnaksız `NAN/INF` özel öğelerdir. `VAL("nan")` veya `VAL("inf")` metinlerinin nasıl ayrıştırılacağı ayrıca karara bağlanmış sayılmaz.
6. **`ZERO`/`ONE` ile `TRUE` ilişkisi:** `TRUE=-1` ile `ONE=1` eşanlamlı sayı olamaz; eski 'ONE=TRUE alias' anlatımı son Boolean kararıyla birlikte doğrulanmalıdır.
7. **1 MiB `VIRTUAL` alan:** Geçmişte 'zorunlu 1 MiB alan iptal' ve '1 MiB sanal alan korunur' anlatımları farklı dönemlerde kullanıldı. Doğru ortak ifade: gerçek bellek doğrudan erişilebilir, seçilebilir sanal alan vardır; alanın varsayılan/başlangıç boyutu ve konfigürasyonu ayrı karardır.
8. **`RUN/EXEC` ile `SHELL`:** 6 Haziran'daki yalnız-SHELL kararı ile daha sonraki RUN/EXEC/EXECS hedefi birbiriyle karışmıştır; güncel kaynağın/son sözleşmenin ayrımına bakılmadan 'yok' denemez.
9. **Sınıf varsayılan erişimi:** Eylül hedef metninde PUBLIC varsayılmıştır; 2026 kaynak incelemelerinde PRIVATE gözlemlenmiştir. Kesin son kullanıcı kararı ve compiler davranışı ayrı doğrulanmalıdır.
10. **`GOSUB RETURN` ile işlev `RETURN`:** Klasik GOSUB dönüşü ve işlev RETURN'ü aynı sözcüğün bağlama bağlı ayrı kullanım alanlarıdır; yeni değer döngüsünün RETURNü ele geçirmemesi gerekir.
11. **`IMPORT DLL` / `IMPORT "uxforms"`:** DLL çağrısı ile uXBasic kütüphane/modülü içeri alma ayrı kavramlardır; modül importu bir DLL ABI çağrısının yerine geçmez.
12. **`BOOLEAN`, `BOOL` ve `BYTE`:** Kanonik tip adı `BOOLEAN`, sayısal genişlikler I8/U8'dır; tarihsel uyumluluk takma adlarının kabulü çekirdek kanonik ad ilkesiyle birlikte belgelenmelidir.

## Kaynaklar ve kanıt sınırı

- **Doğrudan kullanıcı konuşmaları:** 2025–2026 uXBasic kısa kuralları; özellikle 3 Haziran 2026 çekirdek sözdizimi, 31 Mayıs 2026 Logic16/uyum, 24 Eylül 2026 tasarım ve meta kararları, 15–16 Ekim 2026 OOP/BSS kapsamı, 25–29 Ekim 2026 SHADOW/iterator ve 7 Kasım 2026 BOOLEAN/VAL son kararı.
- **`UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md`:** K01–K11, S01–S09, K-C01–K-COMP ve U001–U088; doküman üst bilgisinde `insan_dogrulamasi: bekliyor`, `compiler_imalati: bu-teslimde-yapilmadi` yazmaktadır. N/DN alanları **öneridir**.
- **`uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24_v2.md`:** Tipler, akış, OOP, görev, bellek, FFI ve hedefler; belge bilinçli olarak *hedeflenen nihai sistemi* anlatır, kaynakta tamamen çalıştığını kanıtlamaz.
- Bu envanter önceki tüm sohbetlerin tam metin ihracı değildir; erişilebilir konuşma bağlamı ve ilgili kılavuzlardan çıkarılmış, birbirini tekrarlayan ifadeleri birleştiren **ilk derlemedir**.

## 1 Aralık R1 ek hükümleri

R1-01…R1-12: `00_R1_TASARIM_DONDURMA.md`, `01_META_INLINE_ATTR_SOZLESMESI.md` ve `06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` normatif eklerdir. F30 ve D30 çelişmeyen kararları aynen geçerlidir.
