# uXBasic — Kısa Karar ve İlke Defteri, DESIGN-FROZEN R2

**Tarih:** 01.12.2026. **Kapsam:** R1 ve çelişmeyen D30/F30 hedef hükümleri, bu oturumun uzantı kararları, koordinasyon defterinde bulunan tarihsel kararlar ve 30 Kasım kaynak görüntüsündeki seçili uygulama sınırları.

**Numaralama:** `0001 / A-001` = bütün belge boyunca artan genel sıra ve bölüm içinde yeniden 001'den başlayan sıra. Eski kısa karar numarası dayanak alanında korunur; eski korunan 064, kısa 096 ile aynı uXm aidiyet kaydıdır. Bu sıra numaraları görüntüleme/indekstir; normatif D30/F30/R1/R2/S kimliklerini değiştirmez.

**Durumlar:** K = önceki kullanıcı/korunan karar; K/R2 = bu oturumda açık kullanıcı kararı; H = dondurulmuş hedef veya burada açıkça belirtilen uyumluluk/imalat yorumu; U = kaynakta görülen uygulama değeri, kullanıcı tarafından verilmiş dil kararı değil; E = tarihsel, artık aktif değil. U satırları yeni semantik sınırlama veya PASS iddiası değildir. `R2-` referanslı H hükümleri için `01_R2_DOSYA_TURU_VE_GOC_SOZLESMESI.md` içindeki yorum sınırları geçerlidir.

**Okuma önceliği:** R2'nin yalnız uzantı kapsamındaki düzeltmeleri > R1 > F30 > D30 > çelişmeyen eski kullanıcı kararları. Kaynak bulgusu hedeften farklıysa kod uygulama işidir. Burada özetlenen ayrıntılı sözleşmeler asıl belgelerle birlikte okunur; eski belge ve test geçmişi silinmez.

| Bölüm | Kayıt |
|---|---:|
| A. Dilin kimliği, sözdizimi ve adlandırma | 31 |
| B. İfade, komut, işlem ve çağrı semantiği | 35 |
| C. Akış, döngüler ve veriye erişim | 40 |
| D. Tipler, sayılar, metinler ve koleksiyonlar | 90 |
| E. Bellek, adresler ve sistem programlama | 31 |
| F. Dış çağrı, çalışma zamanı ve kütüphane sınırları | 28 |
| G. OOP, sınıflar ve dinamik nesne sistemi | 33 |
| H. Olaylar, görevler ve eşzamanlılık | 26 |
| I. Önişlemci, META, derleyici ve hedef eşliği | 43 |
| J. Sınırlar, çalışma bütçeleri, kontratlar ve kaynak kapasiteleri | 36 |
| K. Karar yönetimi, kanıt ve tasarım kapanışı | 4 |
| **Toplam** | **397** |

## A. Dilin kimliği, sözdizimi ve adlandırma

- **0001 / A-001 [K]** uXBasic, BASIC okunabilirliğini koruyan fakat sistem, nesne, görev, bilim, meta ve web programlamasına açılan çok paradigmalı bir dildir. — *R1 eski 001*
- **0002 / A-002 [K]** uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında alt çizgi (`_`) kullanılmaz. — *R1 eski 002*
- **0003 / A-003 [K]** uXBasic çekirdeğindeki komut ve yerleşik fonksiyon adlarında BASIC tipi sonekleri (`$`, `%`, `!`, `#` vb.) kullanılmaz. — *R1 eski 003*
- **0004 / A-004 [K]** uXBasic çekirdeğinde komut, fonksiyon ve tanımlayıcıların çözümlemesi büyük/küçük harfe duyarsızdır. — *R1 eski 004*
- **0005 / A-005 [K]** Kullanıcı değişken ve fonksiyon adlarında türü belirtmek için `$`, `%`, `#` tür sonekleri kullanılmaz; tip `AS` ve tip sistemiyle açıklanır. — *R1 eski 005*
- **0006 / A-006 [K]** Dil, yalın BASIC biçimini temel alır; ileri sistemin karmaşıklığı programcıya zorunlu tutulmaz. — *R1 eski 006*
- **0007 / A-007 [K]** Yeni alanlara özgü yüzlerce anahtar sözcük zorla çekirdeğe eklenmez; kütüphane, ad alanı ve modül yüzeyiyle genişletme tercih edilir. — *R1 eski 007*
- **0008 / A-008 [K]** `INCLUDE`, `IMPORT`, `USING`, `ALIAS`, `MODULE` ve `NAMESPACE` farklı ihtiyaçları karşılayan ayrı dil araçlarıdır. — *R1 eski 008*
- **0009 / A-009 [K/R2]** `.bas` ve `.uxb` ana kaynak olabilir; INCLUDE bunları ve `.uxbh/.uxh` başlıklarını kabul eder. `.fbs` derleyicinin FreeBASIC iç modülüdür. — *R1 eski 009; R2-01/05/06*
- **0010 / A-010 [K/R2]** `.hx` aktif uXBasic başlık uzantısı değildir; bütün aktif uXBasic tüketicilerinden kaldırılır. — *R1 eski 010; R2-04*
- **0011 / A-011 [K]** Yerleşik fonksiyonla çakışan kullanıcı işlevi `SHADOW` bildirimiyle tanımlanabilir; yerleşiğe nitelikli adla erişim korunur. — *R1 eski 011*
- **0012 / A-012 [K]** `DECLARE FUNCTION`, `DECLARE SUB`, `DECLARE EVENT`, `DECLARE PIPE`, `DECLARE THREAD` ve `DECLARE PARALEL` ailesinde ön bildirim tercih edilir fakat genel olarak zorunlu değildir. — *R1 eski 012*
- **0013 / A-013 [K]** Dil adı, anahtar sözcük ve işlemci adlarında kanonik tek bir yazım korunur; yalnız biçimsel takma adlar varsa açıkça belirtilir. — *R1 eski 013*
- **0014 / A-014 [H]** Yeni anahtar sözcükler gerekli olduğunda bağlamsal olabilir; eskiden geçerli bir tanımlayıcı sessizce anahtar sözcüğe çevrilmez. — *R1 eski 014*
- **0015 / A-015 [H]** Türkçe ve Unicode tanımlayıcılar mevcut desteklenen normalleştirme/harf katlama kurallarını korur; kanıtsız yeni normalizasyon eklenmez. — *R1 eski 015*
- **0016 / A-016 [K/R2]** Doğrudan kaynak girişi yalnız `.uxb` ve `.bas` dosyalarıdır; uzantı denetimi büyük/küçük harfe duyarsızdır. — *R2-01*
- **0017 / A-017 [K/R2]** `.uxbasic` uXBasic aktif yüzey kayıtlarından çıkarılır. — *R2-02*
- **0018 / A-018 [K/R2]** `.uxm` ve `.uxmh` uXBasic kaynak/header uzantısı değildir; eski uXBasic içerikli `.uxm` → `.uxb`, `.uxmh` → `.uxbh` göçü yapılır. — *R2-03*
- **0019 / A-019 [K/R2]** `.hx` uXBasic aktif registry, CLI, parser ve hedef tablolarında bulunmaz; uXm'ye ait dosyalara dokunulmaz. — *R2-04*
- **0020 / A-020 [H]** `.uxbh` ve `.uxh` uXBasic başlık uzantılarıdır; iki uzantı aynı header semantiğini taşır, ayrı dil veya parser oluşturmaz. — *R2-05*
- **0021 / A-021 [H]** Normal INCLUDE `.uxb`, `.bas`, `.uxbh`, `.uxh` kabul eder; mevcut `.bi/.inc` uyumluluğu açık kaldırma kararı olmadığından korunur. — *R2-06*
- **0022 / A-022 [H]** Ham `%%INCLUDE` ve normal INCLUDE aynı yol/uzantı kayıtlarından yararlanır; mevcut faz ayrımı korunur, ham PP'de `.bas/.uxb` eklenmesi otomatik açılmaz. — *R2-07*
- **0023 / A-023 [H]** Header dosyasının doğrudan giriş olarak çalıştırılması reddedilir; başlık bildirimleri ile çalışma zamanı yan etkileri kaynak kökeni üzerinden ayrılır. — *S-492; D30-30; R2-05*
- **0024 / A-024 [H]** Eski modülün namespace, görünürlük ve başlatma semantiği uzantı değişince kaybolmaz; modül rolü bildirimi/bağlamından anlaşılır. — *R2-03; S-492*
- **0025 / A-025 [H]** Uzantı değişimi yalnız doğrulanmış uXBasic kaynaklarına uygulanır; gerçek uXm kaynakları, arşiv ve harici dil dosyaları dönüştürülmez. — *R2-08*
- **0026 / A-026 [H]** Dosya göçü INCLUDE, build script, CLI, IDE, manifest, test fixture ve kayıt referanslarıyla birlikte atomik yapılır; çakışan hedef dosya otomatik ezilmez. — *R2-08*
- **0027 / A-027 [H]** Tüm uzantı rolleri tek registry üzerinden doğrulanır; çıktı uzantısı kabulü kaynak girişi kabulü değildir. — *R2-09*
- **0028 / A-028 [K]** Türkçe ad çözümlemesinde ASCII I/i ve İ/i eşleşmesi korunur; noktasız ı ayrı harftir; işletim sistemi locale'i sembol kimliğini değiştirmez. — *F30-05; S-579*
- **0029 / A-029 [K]** Gerçek reserved anahtar sözcük değişken, parametre, alan veya yordam adı olamaz; bağlamsal sözcükler bu yasakla otomatik reserved yapılmaz. — *S-128; KARAR_VE_GOREV_DEFTERI 24.09*
- **0030 / A-030 [K]** Kanonik adlar `THREAD`, `PARALEL`, `MAGIC`tir; tarihsel yanlış yazımlar yeni public alias sayılmaz. — *F30-05*
- **0031 / A-031 [H]** Alt çizgi yasağı iç MIR opcode, C ABI sembolü, mevcut PP/META direktifleri veya satır devamını kaldırma gerekçesi değildir. — *F30-05; R1-01*

## B. İfade, komut, işlem ve çağrı semantiği

- **0032 / B-001 [K]** Bir komutun veya fonksiyonun ürettiği değer ve yan etkiler başka komut ve fonksiyonların bileşimi içinde kullanılabilmelidir. — *R1 eski 016*
- **0033 / B-002 [K]** Doğrudan ve karşılıklı özyineleme dahil en çok 255 etkin iç içe kullanıcı rutin aktivasyonu; fiziksel stack ve diğer limitler ayrıdır. — *R1 eski 017; D30-07; R1-09*
- **0034 / B-003 [K]** `SUB` sonuç döndürmeyen yordam, `FUNCTION` ise tipli sonuç döndüren işlevdir. — *R1 eski 018*
- **0035 / B-004 [K]** `RETURN` içinde bulunulan işlev veya yordamın dönüşüdür; yeni döngü/PIPE sonuç üretme mekanizmasına dönüşmez. — *R1 eski 019*
- **0036 / B-005 [K]** Önceden bildirilmeyen fakat gerçekten tanımlı bir yordam çağrılabilir; hiç tanımlanmamış çağrı açık hata vermelidir. — *R1 eski 020*
- **0037 / B-006 [K]** Kullanıcı ve yerleşik işlevlerin çağrıları başka ifadelerin içinde iç içe kullanılabilir. — *R1 eski 021*
- **0038 / B-007 [K]** Klasik BASIC bağlamında `=` atama ve eşitlik için ayrı dilbilgisi konumlarında kullanılabilir; `==` açık karşılaştırmadır. — *R1 eski 022*
- **0039 / B-008 [H]** Öncelik kuralında çarpma toplamadan önce bağlanır; üs alma sağdan birleşir ve atama düşük önceliklidir. — *R1 eski 023*
- **0040 / B-009 [H]** Üs alma `**` ile yapılır, `^` bit düzeyi XOR işlevini taşır. — *R1 eski 024*
- **0041 / B-010 [H]** `SELECT CASE` ilk uyan kolu işletir; C tipi sonrakine düşme (fall-through) yoktur. — *R1 eski 025*
- **0042 / B-011 [H]** `ANDALSO` ve `ORELSE` kısa devrelidir; değerlendirilmeyen dalın yan etkisi gerçekleşmez. — *R1 eski 026*
- **0043 / B-012 [H]** İşlev parametreleri, işleç işlenenleri ve koleksiyon öğeleri soldan sağa ve birer kez değerlendirilmelidir. — *R1 eski 027*
- **0044 / B-013 [H]** İşlem sırası değiştiren optimizasyon yalnız değer, hata, yan etki ve kaynak ömrü korunuyorsa geçerlidir. — *R1 eski 028*
- **0045 / B-014 [H]** Üç argümanlı `IFF` koşullu seçimde yalnız seçilen dalı değerlendirir; ikili XNOR biçimi ayrı bağlamdır. — *R1 eski 029; F30-05; S-185*
- **0046 / B-015 [H]** `|>` boru işleci soldaki değeri sonraki işleme bir kez aktarır; adlandırılmış `PIPE` ile aynı yapı değildir. — *R1 eski 030*
- **0047 / B-016 [H]** Atama hedefinin adresi ve sağ tarafı birer kez hesaplanmalı, dönüşüm ve yazma birer kez yapılmalıdır. — *R1 eski 031*
- **0048 / B-017 [H]** `PRINT`, `INPUT`, atama ve `DECLARE` gibi işlemlerin hepsi kendiliğinden sayısal bir değer üretmez; değersiz/yan etkili işlem ayrı tip sözleşmesine ihtiyaç duyar. — *R1 eski 032*
- **0049 / B-018 [H]** `VOID` veya içsel `Unit` sessizce sayı ya da `BOOLEAN` olarak kullanılamaz. — *R1 eski 033*
- **0050 / B-019 [K]** DECLARE yokken gerçek tanım ileri çağrılabilir; tanımsız çağrı ve uyumsuz bildirimin tanısı ortak derleme hatasıdır. — *KARAR_VE_GOREV_DEFTERI 28.10; S-329*
- **0051 / B-020 [K]** EXIT FUNCTION değersiz RETURN gibidir; yordam adına atanmış sonuç varsa o, yoksa ilgili tipin belgeli varsayılanı döner; yanlış gövde/bağlam hata. — *KARAR_VE_GOREV_DEFTERI 28.10*
- **0052 / B-021 [H]** RESULT OF gibi varsayılanı olmayan tipte örtük Ok(0) yaratılmaz; definite assignment/başlangıç sözleşmesi geçerlidir. — *D30-20*
- **0053 / B-022 [H]** `OF SHADOW` yerleşik adın bilinçli gölgelenmesidir; `BUILTIN.ad(...)` yerleşiğe açık erişimdir. — *D30-29*
- **0054 / B-023 [H]** USING ile iki namespace aynı niteliksiz adı getirirse ambiguity; overload ranking ad çakışmasını gizlemez. — *D30-29*
- **0055 / B-024 [H]** Overload önce arity/kind/BYREF eligibility, sonra exact > kayıpsız genişleme > base/interface > generic > kayıtlı ANY fallback sırasıyla çözülür. — *D30-29*
- **0056 / B-025 [H]** Adaylar argüman bazlı Pareto karşılaştırılır; eşit derecede uygun birden fazla aday açık ambiguity üretir. — *D30-29*
- **0057 / B-026 [H]** BYREF tam TypeId ve uygun lvalue gerektirir; daraltılmış geçici kopya BYREF değildir. — *D30-29*
- **0058 / B-027 [H]** Sadece dönüş türü farklı olan overload ayrımı geçerli değildir; aynı imza iki kez tanımlanmaz. — *D30-29*
- **0059 / B-028 [H]** Literalin tam sığdığı tür bağlamla çözülebilir; varsayılan tamsayı I32 önceliği korunur, belirsizlik açık cast ile çözülür. — *D30-29*
- **0060 / B-029 [K]** `a IFF b` XNOR; `IFF(kosul,a,b)` tembel koşullu seçimdir; iki kullanım ayrı bağlamdadır. — *F30-05; S-185*
- **0061 / B-030 [H]** `^` ve XOR aynı bitwise semantiği/önceliği; `^=` XOR ataması, `**` sağdan birleşen üs, `**=` kuvvet atamasıdır. — *D30-08*
- **0062 / B-031 [H]** `-2**2=-4`, `(-2)**2=4`; float veya TipN üzerinde bitwise XOR geçersizdir. — *D30-08*
- **0063 / B-032 [H]** `VALUE` en yakın değer üreten blok, `YIELD` generator, `RETURN` en yakın yordam/lambda dönüşüdür. — *D30-19*
- **0064 / B-033 [H]** Lambda gövdesi oluşturulurken çalışmaz; capture ve parametreler belirtilen sırada birer kez değerlendirilir. — *D30-24*
- **0065 / B-034 [H]** Closure varsayılan BYVAL capture; BYREF/BYSHARED açık, kaçan stack borrow owner kanıtı olmadan reddedilir. — *D30-24*
- **0066 / B-035 [H]** Ham CODEPTR, closure environment ve FFI callback bridge ayrı ABI kavramlarıdır. — *D30-24*

## C. Akış, döngüler ve veriye erişim

- **0067 / C-001 [K]** `IF/ELSEIF/ELSE`, `SELECT CASE`, `FOR/NEXT`, `DO/LOOP`, `WHILE/WEND`, `GOTO/GOSUB` ve `EXIT` klasik dil yüzeyinde korunur. — *R1 eski 034*
- **0068 / C-002 [K]** FOR EACH virgülle verilmiş skaler ifadeleri girişte birer kez değerlendirir; koleksiyonlarda bağımsız sığ snapshot kullanır. — *R1 eski 035; K-01; D30-09*
- **0069 / C-003 [K]** DO EACH skaler ifade listesini sıra geldikçe bir kez değerlendirir; koleksiyonlarda canlı okur, mutasyon provider sözleşmesine bağlıdır. — *R1 eski 036; K-01; D30-09*
- **0070 / C-004 [K]** `FOR EACH` için snapshot denilmesi her referans nesnenin derin kopyalanması demek değildir. — *R1 eski 037*
- **0071 / C-005 [K]** `DO EACH` sırasında koleksiyona ekleme, silme veya büyütmeden kaynaklanan döngü ve indeks risklerini programcı ile sağlayıcı sözleşmesi yönetir. — *R1 eski 038*
- **0072 / C-006 [K]** `BREAK`, döngüyü erken sonlandırır; bu döngünün `ELSE` kolu çalışmaz. — *R1 eski 039*
- **0073 / C-007 [K]** `CONTINUE`, aynı döngünün sıradaki yinelemesine geçer; `RETURN`, çevreleyen işlevden döner. — *R1 eski 040*
- **0074 / C-008 [K]** Sonuç üreten `WHILE` yapısında sıfır yineleme ve doğal bitiş yolları için açık `ELSE` sonucu gerekir; örtük son-ifadeden sonuç alınmaz. — *R1 eski 041*
- **0075 / C-009 [K]** `FOR VALUE` adlı yeni bir döngü ailesi eklenmez; sonuç üreten döngü gereksinimi `WHILE/WEND` çizgisinde çözülür. — *R1 eski 042*
- **0076 / C-010 [K]** Normal çalışmaya örtük, genel 40.000 adım sınırı eklenmez; açıkça verilen sınırlar kendi fazlarında uygulanır. — *R1 eski 043*
- **0077 / C-011 [K]** Önişlemci genişletme limiti, çalışma zamanı döngü veya CPU süresi sınırıyla aynı şey değildir. — *R1 eski 044*
- **0078 / C-012 [K]** `DATA` değerlerinin kaynağı etikete bağlanabilir; `RESTORE etiket` ilgili veri konumuna gider, etiketsiz `RESTORE` başlangıca döner. — *R1 eski 045*
- **0079 / C-013 [K]** `READ`, hedefleri sırayla doldurur; veri bittiğinde veya geçersiz dönüşümde sessiz varsayılan değer yerine hata üretir. — *R1 eski 046*
- **0080 / C-014 [K]** `DATA/READ/RESTORE` için mevcut geçerli tanımlayıcı adları korunur; sözcükler doğru bağlamda tanınır. — *R1 eski 047*
- **0081 / C-015 [H]** Normal, hata, `BREAK`, `CONTINUE`, `RETURN` ve iptal çıkışları ilgili kapsamın kaynaklarını doğru sırada temizlemelidir. — *R1 eski 048*
- **0082 / C-016 [H]** `STRING/WSTRING` üzerinde `FOR EACH` karakter dolaşımı Unicode kod noktalarını gözetmelidir; byte dizisiyle karıştırılmamalıdır. — *R1 eski 049*
- **0083 / C-017 [H]** `LBOUND` ve `UBOUND` için boyut verilmezse varsayılan boyut 1'dir. — *R1 eski 050*
- **0084 / C-018 [H]** Açık `MAIN ... END MAIN` bulunan dosyada bu blok dışındaki yürütülebilir üst düzey deyimler hata kabul edilir. — *R1 eski 051*
- **0085 / C-019 [K]** `FOR EACH` girişte tam bağımsız sığ değer snapshot alır; sonradan kaynak elemanı, sıra veya üyelik değişimi snapshot'ı etkilemez. — *K-01; F30-08*
- **0086 / C-020 [K]** `FOR EACH STATIC` kaynak depolamayı kopyalamaz; değer, sıra, üyelik ve ömür değişmezliği programcının garantisidir. — *K-01-STATIC; F30-08*
- **0087 / C-021 [K]** `DO EACH` başlangıçta seçilen owner üzerinde canlı okur; değişkenin başka nesneye atanması iteratoru yeni owner'a geçirmez. — *K-01; D30-09*
- **0088 / C-022 [H]** STATIC scalar listeye uygulanmaz; stabil depolama capability olmayan kaynak açık ret alır. — *D30-09*
- **0089 / C-023 [H]** DO EACH yapısal mutasyonu provider yeteneğine bağlıdır; stabil cursor yoksa açık invalidation, sessiz öğe atlama yoktur. — *D30-09*
- **0090 / C-024 [H]** Iterator Next hasValue/value ayrımı yapar; 0, boş metin ve NONE bitiş işareti değildir; Close idempotenttir. — *D30-09; S-031*
- **0091 / C-025 [H]** BREAK, EXIT, RETURN, THROW, CANCEL ve normal bitiş iterator owner ve geçicilerini bir kez temizler. — *D30-09; S-031*
- **0092 / C-026 [H]** ARRAY tek binding öğe; 1D ikinci binding gerçek indis; çok boyutlu ikinci binding row-major linear ordinal; son boyut en hızlıdır. — *D30-09*
- **0093 / C-027 [H]** LIST/STRING/SET ikinci binding 0 tabanlı ordinal; DICT iki binding key/value, sınırsız yeni binding grammar yoktur. — *D30-09*
- **0094 / C-028 [K]** Virgülle birden çok skaler kaynak kabul edilir; birden çok iterable doğrudan EACH kaynağı olmaz, CHAIN/ZIP açık kütüphane yoludur. — *S-107; D30-10*
- **0095 / C-029 [H]** CHAIN sırayla açar; ZIP kısa kaynakta biter, STRICT uzunluk farkını reddeder; açılan owner'lar temizlenir. — *D30-10*
- **0096 / C-030 [H]** Sonsuz/belirsiz STREAM FOR EACH snapshot olmaz; açık sonlu Take/materialize ya da DO EACH kullanılır. — *D30-10*
- **0097 / C-031 [K]** FOR başlangıç, bitiş, STEP soldan sağa birer kez hesaplanır; bitiş/adım gövde değişiklikleriyle yeniden okunmaz. — *S-295; D30-07*
- **0098 / C-032 [H]** STEP 0 tanı; adım işareti yönü belirler; son sayaç taşması wrap ile yeni sonsuz döngü üretmez. — *D30-07*
- **0099 / C-033 [H]** Değer WHILE `WEND`, değer DO EACH `LOOP` ile kapanır; doğal bitiş/boş kaynakta ELSE VALUE, erken çıkışta BREAK VALUE kullanılır. — *D30-19*
- **0100 / C-034 [H]** Değer döngüsünde sonuçsuz BREAK/EXIT statik ret; normal deyim döngüsünde BREAK VALUE ret. — *D30-19*
- **0101 / C-035 [H]** Etiketli BREAK/CONTINUE yalnız aktif lexical döngüyü hedefler; iç yordam dış döngüye atlayamaz; gerekli FINALLY/cleanup yürür. — *D30-19*
- **0102 / C-036 [H]** Anonim `PIPE ifade ... END PIPE` girişini bir kez değerlendirir; INPUT giriş, VALUE sonuç, RETURN dış yordamdır; named PIPE değişmez. — *D30-19*
- **0103 / C-037 [K]** Ayrılmamış dinamik dizide LBOUND=0, UBOUND=-1; boyut argümanı yoksa 1. — *S-101; 20.09 karar defteri*
- **0104 / C-038 [K]** MAIN yoksa üst düzey yürütülebilir deyimler örtük programdır; MAIN varsa tek program gövdesi ve dışarıda yalnız geçerli bildirimler. — *S-104; 20.09 karar defteri*
- **0105 / C-039 [H]** DATA modül başına kaynak sıralı CONST akışı; READ soldan sağa, başarısız öğe cursor'u ilerletmez; önceki başarılar kalır. — *D30-12; S-550*
- **0106 / C-040 [H]** DATA/READ float→integer veya string→number örtük çevirmez; görevde READ/RESTORE ilk kapsamda açık ret. — *D30-12*

## D. Tipler, sayılar, metinler ve koleksiyonlar

- **0107 / D-001 [K]** Mantıksal tipin kanonik adı `BOOLEAN`dır; `BOOL` adı asıl isim değildir. — *R1 eski 052*
- **0108 / D-002 [K]** Klasik BASIC mantık değerleri `TRUE=-1` ve `FALSE=0` olarak korunur. — *R1 eski 053*
- **0109 / D-003 [K]** `NAN` ve `INF`, sayıların özel anlamlı tırnaksız kaynak öğeleridir; `"nan"` ve `"inf"` metin literalidir. — *R1 eski 054*
- **0110 / D-004 [E]** Eski tipsiz VAL("abc") için NaN talebi tarihsel kayıttır; tipsiz VAL kaldırılmış, geçersiz typed parse 6101–6103 veya Boolean out hata sözleşmesine bağlanmıştır. — *R1 eski 055; D30-06; F30-07*
- **0111 / D-005 [K]** `VALINT` adlı ayrı bir yerleşik işlev eklenmesi kabul edilmiş karar değildir. — *R1 eski 056*
- **0112 / D-006 [K]** İşaretli tam sayılar `I8/I16/I32/I64`, işaretsizler `U8/U16/U32/U64` ailesiyle açıkça adlandırılır. — *R1 eski 057*
- **0113 / D-007 [K]** `BIGI` ve `BIGINT` aynı büyük tamsayı tipini ifade eder; büyük sayı ailesinde `BIGF`, `BIGD` ve `BALL` ayrıdır. — *R1 eski 058*
- **0114 / D-008 [K]** `U32` ile `U32` aritmetiğinde işaretsiz 32 bit sonuç ve mod 2^32 davranışı korunur. — *R1 eski 059*
- **0115 / D-009 [H]** `F80` tipinde sayısal yük 10 bayt, hizalama 16 bayt ve dizi eleman adımı 16 bayt olarak ayrı tanımlanır. — *R1 eski 060*
- **0116 / D-010 [H]** `F80` ve `F128` yalnız ad değişikliğiyle `F64`e indirilmemelidir; aritmetik ve aktarım hassasiyeti korunmalıdır. — *R1 eski 061*
- **0117 / D-011 [H]** Açık tür dönüşümü ile örtük daraltma aynı kabul edilmez; işaret, taşma ve hassasiyet kaybı kurallıdır. — *R1 eski 062*
- **0118 / D-012 [H]** `BOOLEAN(0)` yanlıştır; sıfır dışı sayısal değerlerin `BOOLEAN` dönüşümü doğrudur ve `TRUE` sayı sınırında -1'dir. — *R1 eski 063*
- **0119 / D-013 [H]** Diziler alt/üst indis, sıralama ve eleman adımını taşıyan bir descriptor ve tek gerçek veri deposuyla temsil edilir. — *R1 eski 064*
- **0120 / D-014 [K]** `REDIM`, veri deposunu taşıyabilir; bu durumda önceden alınmış ham işaretçilerin geçerliliği garanti edilmez. — *R1 eski 065*
- **0121 / D-015 [K]** `TYPE`, `STRUCT` ve `UNION` birbirinin tam eş adı değildir; veri yerleşimi ve ABI davranışları ayrıdır. — *R1 eski 066*
- **0122 / D-016 [K]** `TYPE` alanları başka `TYPE`ları ve geçerli özyinelemeli veri yapılarını içerebilir. — *R1 eski 067*
- **0123 / D-017 [K]** `LIST`, sıra ve tekrarı; `DICT`, anahtar-değer ilişkisini; `SET`, tekilliği korur. — *R1 eski 068*
- **0124 / D-018 [K]** Hedef tip açıkken `()`, `[]` ve `{}` sözdizimleri dizi/LIST/DICT/SET yüklemek için uygun bağlamlarda kullanılabilir. — *R1 eski 069*
- **0125 / D-019 [K]** `DICT` sabitleri anahtar-değer çiftlerini açıkça gösterir; veri sabitlerinin ayraç anlamı beklenen hedef tipçe çözülür. — *R1 eski 070*
- **0126 / D-020 [H]** Koleksiyon sabiti öğeleri soldan sağa bir kez çalışır; kurulum başarısızsa yarım nesne hedefe yayımlanmaz. — *R1 eski 071*
- **0127 / D-021 [H]** `STRING` uzunluğu C dizgesinin ilk NUL baytında otomatik son bulma kuralı değildir; metin türü yönetilen uzunluk taşır. — *R1 eski 072*
- **0128 / D-022 [H]** LEN(s) UTF-8 byte; seçicili LEN ve CPLEN ayrımı korunur, MID/INSTR eski indeks sözleşmesi değişmez. — *R1 eski 073; D30-11*
- **0129 / D-023 [H]** I/U8…64, I/U-N ve F32/F64/F80/F128 sabit genişlik aileleri; 64 bit üstü açık BIGI; I128/U128 ve F*N eklenmez. — *D30-01*
- **0130 / D-024 [H]** Normal float IEEE özel değer taşır; F80/F128 ISNAN/ISINF/ISFINITE ve hassasiyet provider ile korunur. — *D30-01*
- **0131 / D-025 [K]** Normal küçük tamsayı aritmetik sonucu en az I32; U32+U32 U32, U64+U64 U64. — *S-088; D30-02*
- **0132 / D-026 [H]** Karışık signed/unsigned işlem ortak tipi iki operandın bütün değer aralığını kapsar; I32/U32→I64, signed/U64 için açık BIGI veya cast. — *D30-02*
- **0133 / D-027 [H]** Signed/unsigned karşılaştırma ortak sabit aritmetik tipi olmasa da kayıpsız yapılır; otomatik heap BIGI tahsisi gerekmez. — *D30-02*
- **0134 / D-028 [H]** 64 bit tamsayı literal ve radix metni kesin ayrıştırılır; 2^53 üstü değer Double ara temsiline düşmez. — *D30-02*
- **0135 / D-029 [H]** Normal sabit tamsayı işlemleri modüler sarar; CHECK aynı işlem tipinde ilk overflow'u 6105 ile bildirir. — *D30-03*
- **0136 / D-030 [H]** CHECK lexical kapsamlıdır; çağrılan yordamın dışarıdaki gövdesine otomatik taşınmaz; yeni OPTION OVERFLOW sistemi yoktur. — *D30-03*
- **0137 / D-031 [H]** MIN \ -1 normal kipte MIN, CHECK'te 6105; MIN MOD -1 = 0; tamsayı sıfıra bölme hedef tanısı 6110. — *D30-03*
- **0138 / D-032 [H]** TipN ve IEEE float özel aritmetiği CHECK tarafından normal tamsayı aritmetiğine çevrilmez. — *D30-03*
- **0139 / D-033 [K]** BOOLEAN +, -, * işlemlerinde örtük sayıya çevrilmez; açık CINT/CLNG veya uygun dönüşüm gerekir. — *CL-07; 18.11 karar defteri*
- **0140 / D-034 [H]** INT I32 FLOOR; FIX I32 TRUNC; CINT/CLNG I32 EVEN; CSNG F32, CDBL F64. — *D30-04*
- **0141 / D-035 [H]** ROUND(x) EVEN, ROUND(x,kip) giriş türünü korur; kipler EVEN/AWAY/TRUNC/FLOOR/CEIL, AWAY nearest ties away anlamındadır. — *D30-04*
- **0142 / D-036 [H]** I8…U64 açık dönüşümü TRUNC ardından tam aralık denetimi; float→integer özel değer 6104, aralık 6106; CHECK integer daraltması 6105. — *D30-04*
- **0143 / D-037 [H]** F32/F64/F80/F128 dönüşümü hedef hassasiyete doğrudan yuvarlanır; çift yuvarlama ve sessiz F64 fallback yok. — *D30-04*
- **0144 / D-038 [H]** CBYT/CSGN, ROUNDEVEN ve CINT64 yeni public komut olarak eklenmez; 64 bit için I64 kullanılır. — *D30-04*
- **0145 / D-039 [H]** Signed TipN: MIN=NAN, MAX=+INF, MIN+1=-INF; sonlu MIN+2…MAX-1; unsigned MAX=NAN, MAX-1=+INF, -INF yok. — *D30-05*
- **0146 / D-040 [H]** TipN normal tamsayıdan atama/açık dönüşüm K-E sonlu clamp ve gerektiğinde TIPN_SATURATE uyarısı; aritmetikte operand önce clamp edilmez. — *D30-05*
- **0147 / D-041 [H]** TipN işlemi kesin operand değerleriyle yapılır; sonuç en son sonlu aralık/INF/NAN olarak sınıflanır. — *D30-05*
- **0148 / D-042 [H]** Unsigned TipN underflow NAN; 0\0, INF-INF, INF*0, INF\INF, x MOD 0 NAN; sonlu nonzero\0 uygun INF. — *D30-05*
- **0149 / D-043 [H]** Sonlu\INF=0, sonlu MOD INF=sonlu değer; NAN eşitlik false, farklılık true, sıralı kıyas false. — *D30-05*
- **0150 / D-044 [H]** TipN ortak tipi N aralığını korur; normal integer operand tam değeriyle katılır; F ile işlem float türüne çıkar; ortak N yoksa açık dönüşüm. — *D30-05*
- **0151 / D-045 [H]** TipN default 0; indeks/FOR sayacı için açık sonlu integer dönüşümü, bitwise işlem yok; metot/RETURN/TYPE/ARRAY/LIST hedefte desteklenir. — *D30-05*
- **0152 / D-046 [H]** TipN sentinel normal C integer ABI'ye sayı olarak geçmez; sonlu değer kontrolü gerekir. — *D30-05*
- **0153 / D-047 [H]** NONE yokluk, NAN sayısal özel değer, boş STRING ve 0 mevcut değerdir; ISANY ne NONE ne NAN demektir, ANY tip testi değildir. — *D30-06*
- **0154 / D-048 [H]** ISTYPE/IS.T statik type query veya uygun dinamik içerik/instance sorgusu; ISANY, ISNONE, ISNAN değer sorgusu ayrı işlevdir. — *D30-06*
- **0155 / D-049 [H]** Statik tip sorgusu unevaluated olabilir; değer sorgusu ve dinamik type query argümanını bir kez değerlendirir. — *D30-06*
- **0156 / D-050 [H]** Tipli `VALI32`, `VAL(OF T,s)`, `T.Parse` aynı parse altyapısıdır; tipsiz VAL ve VALINT geri gelmez. — *D30-06; F30-07*
- **0157 / D-051 [H]** Parse strict varsayılan, LAX açık önek; tamsayı metninde kesir/üstel yok, radix bit deseni tür genişliğine göre okunur. — *D30-06*
- **0158 / D-052 [H]** Parse hata 6101 boş, 6102 syntax, 6103 range; out sadece başarıda, errorCode her durumda yazılır; alias çakışması geçersiz. — *D30-06*
- **0159 / D-053 [H]** Typed float parser açık NAN/INF/+INF/-INF metinlerini kabul edecek; sıradan aralık dışı metin 6103; unsigned TipN -INF ret. — *D30-06*
- **0160 / D-054 [H]** TipN radix sentinel metin sayı olarak özel değer üretmez; örneğin VALI8N("&H80") 6103. — *D30-06*
- **0161 / D-055 [H]** STR/PRINT sonlu float için tip hassasiyetinde geri-okunabilir kısa gösterim; signed zero ve açık NAN/INF korunur; gereksiz sıfır yok. — *D30-06; S-142b*
- **0162 / D-056 [H]** LEN(s) ve LEN(UTF8,s) byte; UTF16 code unit, UTF32/CODEPOINT scalar, GRAPHEME grapheme; ASCII yalnız temsil edilebilir metinde. — *D30-11*
- **0163 / D-057 [H]** CPLEN(s,i) ilgili UTF-8 kod noktasının byte genişliği; LEN/MID/LEFT/RIGHT eski indeks sözleşmesi korunur. — *D30-11*
- **0164 / D-058 [H]** BOM/sonlandırıcı uzunluğa katılmaz, içerideki U+0000 sayılır; Unicode seçiciler geçersiz UTF-8'de tanı, grapheme sürümü sabitlenir. — *D30-11*
- **0165 / D-059 [H]** Sonlu float DIM/REDIM sınırı TRUNC ile indeks tipine çevrilir; NAN/INF 6104, aralık 6106; normal array erişimi tamsayı indeks ister. — *D30-07; S-740*
- **0166 / D-060 [H]** ARRAY rank 1…255 hedef; boyut uzunlukları ve stride çarpımı allocation öncesi taşma denetimli; 255 toplam eleman sayısı değildir. — *D30-07/12*
- **0167 / D-061 [H]** REDIM/PRESERVE yeni depolama başarılı olunca commit; hata eski owner ve bounds'ı korur; rank ve shape uyumu korunur. — *D30-07/12*
- **0168 / D-062 [H]** LIST OF T, DICT OF K,V, SET OF T, OPTION/RESULT/TASK/STREAM/TABLE OF ortak TypeRef parametre sistemi kullanır. — *D30-12*
- **0169 / D-063 [H]** LIST indeks 0 tabanlı; handle ataması owner paylaşır; eleman normal copy, açık CLONE bağımsız kopya. — *D30-12*
- **0170 / D-064 [H]** DICT/SET insertion order; mevcut key güncellemesi sıra değiştirmez; SET eşdeğer ekleme no-op. — *D30-12*
- **0171 / D-065 [H]** Generic mutable container invariant; LIST OF D, LIST OF C'nin örtük ikamesi değildir; CLASS öğesi uyumlu alt nesne alabilir. — *D30-12*
- **0172 / D-066 [H]** OBJECT nesne referansı; ANY TypeId ve payload/owner taşıyan heterojen değer; evrensel sabit 16 byte ANY sözü yok. — *D30-12*
- **0173 / D-067 [H]** Literal hedef tip ve shape ile çözülür; (5) grouping, (5,) seri; boş {} hedef SET değilse DICT; duplicate DICT literal key hata. — *D30-12; S-550/551*
- **0174 / D-068 [H]** Koleksiyon öğeleri bir kez soldan sağa; kısmi kurulum dışarı yayınlanmaz; shape uyuşmazlığı ret, örtük scalar broadcast yok. — *D30-12*
- **0175 / D-069 [H]** TYPE yönetilen value record, STRUCT ABI uyumlu düz record, UNION overlay; fiziksel recursive self-field geçersiz, referans aracılı recursion geçerli. — *D30-13*
- **0176 / D-070 [H]** TYPE içinde inline CLASS gövdesi değil CLASS/OBJECT referansı ve diğer geçerli veri yapıları olabilir; normal field copy/retain/drop. — *D30-13*
- **0177 / D-071 [H]** Sabit alan initializer korunur; dynamic init çağrısı ve UNION field default ilk sözleşmede ret; destek sınırları ayrı kabul ile genişler. — *D30-13; S-742*
- **0178 / D-072 [H]** ENUM nominal, taban I/U aralığı denetlenir; aynı width iki enum aynı tip değildir. — *D30-13*
- **0179 / D-073 [H]** PACK alan hizalamasını sınırlar, ALIGN kayıt hizalamasını belirler; geçerli 1,2,4,8,16,32,64; SIZEOF, stride, OFFSETOF ayrıdır. — *D30-13*
- **0180 / D-074 [H]** ABI BINARY ayrı wire codec; default PACK1 ALIGN1 little endian LSB0; native ABI C'ye zorla endian veya C++ vtable uyumu atfedilmez. — *D30-14*
- **0181 / D-075 [H]** Binary bitfield ilk kapsam unsigned storage, width 1…bitwidth; komşu bit korunur, aralık hatası, endian ve bitorder ayrı. — *D30-14*
- **0182 / D-076 [H]** Binary record raw byte buffer olarak taşınır; managed/PTR/F80 alanları otomatik wire'a çevrilmez. — *D30-14*
- **0183 / D-077 [H]** OPTION Some/NONE; RESULT Ok/Err, aktif payload copy/drop; RESULT otomatik Ok(0) değildir. — *D30-20*
- **0184 / D-078 [H]** MATCH scrutinee bir kez; kapalı varyant exhaustive, açık domain ELSE, WHEN guard tek başına varyantı kapatmaz. — *D30-20*
- **0185 / D-079 [H]** WHILE LET başarısız sonucu ELSE LET'e taşır, source'u tekrar çağırmaz; binding lexical kapsamda kalır. — *D30-20*
- **0186 / D-080 [H]** Generic declaration `<T>` ve collection OF farklı bağlamlar; constraint ve instantiation kimliği TypeId/target/ABI/provider revision ile çözülür. — *D30-24*
- **0187 / D-081 [H]** Generic specialization default value; runtime erasure ancak eşdeğer ABI/yaşam kanıtıyla; compile instantiation derinliği 255 runtime çağrı değildir. — *D30-24*
- **0188 / D-082 [H]** STREAM generator body ilk Next'te çalışır, YIELD suspend; normal handle döndüren rutin RETURN kullanabilir; generator payload RETURN vermez. — *D30-24*
- **0189 / D-083 [H]** STREAM varsayılan tek tüketim; map/filter lazy, Take bounded, Reduce seed kuralı açık; CLOSE asılı FINALLY/drop'u çalıştırır. — *D30-24*
- **0190 / D-084 [H]** TABLE typed schema/provider; query sırası FROM/JOIN/WHERE/GROUP BY/SELECT/ORDER BY; kaynaktan logical snapshot ve materialized sonuç. — *D30-27*
- **0191 / D-085 [H]** ORDER BY yoksa sıra garanti değil; dış JOIN nullable alan, NONE query missing, NAN normal numeric NAN; WHERE yalnız TRUE seçer. — *D30-27*
- **0192 / D-086 [H]** COUNT(*) satır, COUNT(col) mevcut değer; boş SUM/AVG/MIN/MAX NONE, COUNT 0; hassasiyet ve overflow provider sözleşmesine bağlı. — *D30-27*
- **0193 / D-087 [H]** UNION tüm alanlar offset 0, boyut max storage rounded alignment; yönetilen alanlar default ret; bit yorumlama raw sorumluluk. — *D30-13*
- **0194 / D-088 [K]** SBYTE=I8 bildirime uygun tarihsel alias; SBYTE(x) ayrı cast değildir, kanonik I8(x) kullanılır. — *11.09 karar defteri*
- **0195 / D-089 [H]** BIGI/BIGF/BIGD/BALL native handle ABI ve heap payload ayrı; JS/WASM kendi provider temsilini kullanır. — *D30-01*
- **0196 / D-090 [H]** NOT/ROL/ROR doğal bit genişliğini korur; küçük sayı aritmetik yükseltmesi rotate genişliğini otomatik değiştirmez. — *D30-02; S-219*

## E. Bellek, adresler ve sistem programlama

- **0197 / E-001 [K]** uXBasic bellekte gerçek süreç adreslerine `PTR`, `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve ilgili işlemlerle doğrudan erişebilir. — *R1 eski 074*
- **0198 / E-002 [K]** Güvenli çalışma için isteğe bağlı bir `VIRTUAL` bellek alanı da sunulur; bütün bellek işlemleri zorunlu tek sanal alana kilitlenmez. — *R1 eski 075*
- **0199 / E-003 [K]** Temel adres sınıfları `NATIVE` ve `VIRTUAL`dır; `EXTERNAL` ayrı bellek sınıfı değil adresin dış kaynaktan gelişidir. — *R1 eski 076*
- **0200 / E-004 [K]** `AUTO`, adresin kökenine göre bellek sınıfını seçer; sırf sayısal eşik aşımıyla `NATIVE` varsayılmaz. — *R1 eski 077*
- **0201 / E-005 [K]** Ham PTR +1 bir byte; typed PTR TO T +1 ilgili TypeLayout stride kadar ilerler. — *R1 eski 078; D30-17*
- **0202 / E-006 [K]** `PTR + PTR` geçerli bir adres aritmetiği değildir; iki işaretçi farkı bayt uzaklığıdır. — *R1 eski 079*
- **0203 / E-007 [K]** `PEEK/POKE` ailesi B/W/D/Q genişliklerini ve metin için eşlenik `PEEKS/POKES` işlevlerini kapsar. — *R1 eski 080*
- **0204 / E-008 [K]** `MEMCOPY` ve `MEMFILL` aileleri ham bellek, dizi ve uygun tamponlara erişir; yönetilen koleksiyon başlıkları ham blok gibi kopyalanmaz. — *R1 eski 081*
- **0205 / E-009 [K]** `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` ve doğrudan dizi erişimi ikinci kopyaya değil aynı gerçek dizi veri alanına yönelir. — *R1 eski 082*
- **0206 / E-010 [H]** `BYREF` aynı veri konumuna takma başvurudur; `BYVAL` ilgili tipin kopyalama sözleşmesini uygular. — *R1 eski 083*
- **0207 / E-011 [H]** `STRPTR` gibi FFI metin işaretçileri sahipliği belirtilmemiş kalıcı nesne işaretçileri sayılmaz. — *R1 eski 084*
- **0208 / E-012 [H]** `MemoryRef`, bellek sınıfı, kaynak, uzunluk, izin, owner, nesil ve ömür bilgilerini birlikte izler. — *R1 eski 085*
- **0209 / E-013 [H]** Serbest bırakılmış veya yeniden ayrılmış adresin eski güvenli referansı, aynı ham adrese denk gelse de yeniden geçerli sayılamaz. — *R1 eski 086*
- **0210 / E-014 [H]** `NEW` nesne kurar; nesne ömrü, yıkıcı ve `DELETE` semantiği bütün motorlarda eşdeğer olmalıdır. — *R1 eski 087*
- **0211 / E-015 [H]** DELETE NONE ve çift DELETE ilgili object/owner sözleşmesiyle denetlenir; eski NULL yazımı yeni public alias olarak geri gelmez. — *R1 eski 088; D30-06; D30-15*
- **0212 / E-016 [H]** Paylaşılan bellekte kilit yalnız kontrol anında değil erişimin tamamı boyunca doğru ömür güvencesini sağlamalıdır. — *R1 eski 089*
- **0213 / E-017 [K]** Ham PTR, typed PTR ve doğrudan FFI bellek erişiminde programcı sorumludur; zorunlu raw-write tracking, COW veya deep copy yoktur. — *K-MEMORY; F30-08*
- **0214 / E-018 [H]** REF TO T owner/view/range/generation/lease taşır; fiziksel sabit ABI boyutu varsayılmaz. — *D30-17*
- **0215 / E-019 [H]** REF(a) sıfır tabanlı view offset; REDIM eski generation'ı geçersizleştirir; erişim güvenli tanı verir. — *D30-17*
- **0216 / E-020 [H]** Opaque foreign handle gerçek adres değildir; pointer arithmetic/equality adres domain ve provenance ile çözülür; JS/WASM sahte native adres üretmez. — *D30-17*
- **0217 / E-021 [H]** count*stride ve base+size taşması erişim/ayırma öncesi sınanır; bir-past-end erişim ve tombstone eski safe ref geçersizdir. — *S-036/056/094; D30-13*
- **0218 / E-022 [H]** Aggregate TYPE RETURN iç ABI caller-allocated gizli sonuç yuvası kullanır; callee frame yok olmadan sonuç ownership commit, C ABI değişmez. — *S-227; D30-13*
- **0219 / E-023 [H]** Managed temporary STRING, aggregate, BIG ve closure/task capture owner transfer/drop tüm normal ve hata yollarında bir kez gerçekleşir. — *S-030; D30-23*
- **0220 / E-024 [H]** STRING geçici halkasındaki pointer uzun ömür garantisi değildir; kaynak kilidi bırakılmadan gereken bağımsız sahipli snapshot oluşturulur. — *S-030*
- **0221 / E-025 [K]** Boş uXBasic STRING gerçek boş C metnidir; NONE/PTR 0 ayrı, boş metin otomatik null olmaz. — *S-145; 24.09 karar defteri*
- **0222 / E-026 [H]** STRPTR/SADD/WSTRPTR/LPTR/CODEPTR sonuç domaini ve ömrü ayrı; geçici FFI tamponu çağrı süresince geçerli. — *S-076; D30-17*
- **0223 / E-027 [H]** İlk gövde hatası primary, unwind/close/dtor/join/FINALLY hataları suppressed; başarılı gövdede ilk cleanup hatası primary. — *D30-23*
- **0224 / E-028 [H]** Cleanup hatası normal RETURN/BREAK sonucundan önceliklidir; suppressed kayıt OOM nedeniyle asıl hatayı yok etmez; omitted count raporlanır. — *D30-23*
- **0225 / E-029 [H]** ERROR graph cycle olmaz; C callback sınırına dil exception'ı taşmaz, provider hata köprüsü kullanılır. — *D30-23*
- **0226 / E-030 [H]** USING kaynak bloğu normal/RETURN/BREAK/THROW/CANCEL çıkışında owner'ı bir kez bırakır; namespace USING ayrı sözdizimi bağlamıdır. — *F30-04; S-589*
- **0227 / E-031 [H]** BORROWED çağrı boyu ödünç; kaçış/DELETE/transfer yasak; OWNED açık MOVE ile devralır, callee temizler. — *F30-04; S-593*

## F. Dış çağrı, çalışma zamanı ve kütüphane sınırları

- **0228 / F-001 [K]** uXBasic dış kodlarla `CALL(DLL)` ve `CALL(API)` yüzeyinden, bildirilen ABI ve tiplerle konuşur. — *R1 eski 090*
- **0229 / F-002 [K]** Dış işlevler `DECLARE ... LIB ... ALIAS ...` ile bağlanabilir; bildirimin zorunlu olup olmaması genel uXBasic yordam ön bildirimiyle karıştırılmaz. — *R1 eski 091*
- **0230 / F-003 [K]** `IMPORT`, C/C++/ASM kaynaklarını alma/derleme yoludur; DLL dosyasını `IMPORT` ile modül sanmak kanonik dış çağrı yöntemi değildir. — *R1 eski 092*
- **0231 / F-004 [K/R2]** INCLUDE kaynak/başlık rollerini ortak kayıt üzerinden işler; ham PP, normal INCLUDE ve IMPORT aynı işlem değildir. — *R1 eski 093; R2-06/07*
- **0232 / F-005 [K]** DLL ABI geliştirme hedefinde Win64 üzerinden on adede kadar parametreli dış çağrılar kapsamdadır. — *R1 eski 094*
- **0233 / F-006 [K]** Kütüphane yazmak için mevcut C/C++ ve dış DLL/API işlevleri mümkün olduğunca sarmalanır; aynı iş çekirdekte yeniden icat edilmez. — *R1 eski 095*
- **0234 / F-007 [E]** uXm altı sayısal servis çağrısı `@N`, `@!N`, `@#`, `@!#`, `@(ADDR)`, `@!(ADDR)` uXBasic hedefinden çıkarılmış aidiyet kaydıdır; başka belgeli @ kullanımları etkilenmez. — *R1 eski 096; R1-05*
- **0235 / F-008 [K]** Sistem süreç işletme yüzeyinde `SHELL` ile birlikte gelişmiş `EXEC/RUN` yolları dönemsel olarak tasarlanmış ve ele alınmıştır; en son sözleşme geriye uyumla denetlenir. — *R1 eski 097*
- **0236 / F-009 [H]** Yerel süreç ve dosya işlemleri hedef hostun gerçek sağlayıcılarıyla çalışır; browserda yerel OS özelliği varmış gibi yapılmaz. — *R1 eski 098*
- **0237 / F-010 [H]** `LIBTYPE`, kütüphane türünün layout, yaşam, yöntem, ABI ve hedef yeteneklerini birlikte tanımlar. — *R1 eski 099*
- **0238 / F-011 [H]** Dış sağlayıcı olmadan yalnız bildirim veya wrapper görünmesi, işlevin çalıştığı kanıtı değildir. — *R1 eski 100*
- **0239 / F-012 [H]** Win64 ABI10 dış çağrı sınırı 10 argüman; normal uXBasic yordam parametresi sayısının sınırı değildir. — *D30-17; S-491*
- **0240 / F-013 [H]** C/C++ dış ABI, SysV, Win64 ve WASM host imzaları ayrı; raw C integer sentinel ve managed owner açık adaptasyon ister. — *D30-17*
- **0241 / F-014 [H]** LIBTYPE v1 mevcut layout/lifecycle şeması korunur; generic/layout resolver gibi v2 yetenekleri açık sürümle. — *D30-18; F30-09/10*
- **0242 / F-015 [H]** LIBTYPE gate hedef/provider→type→operation; ilan edilen ama olmayan işlem `UXB_LIBTYPE_PROVIDER_OPERATION_UNAVAILABLE`, sahte numeric fallback yok. — *F30-09/10*
- **0243 / F-016 [H]** Paket bağımlılıkları exact semver, package@version ve hash lock; latest, otomatik ağ indirme ve kendiliğinden runtime sürüm seçimi yok. — *F30-09/10*
- **0244 / F-017 [H]** RATIONAL ilk provider: I64 num/den, den pozitif, gcd normalize, 0/1, exact ara hesap, den=0 veya sonuç aralık hatası. — *D30-18*
- **0245 / F-018 [H]** Var olan kütüphane handle API'leri generic LIST OF T diye yeniden etiketlenmez; adapter ortak TypeRef/ownership kullanır. — *F30-09/10*
- **0246 / F-019 [H]** libs registry, libsx kaynak ve runtime_ext provider farklı rollerdir; kütüphane adı/export varlığı işlevin çalıştığı kanıtı değildir. — *F30-09/10*
- **0247 / F-020 [K]** Yerleşik LIST/DICT/SET ve açık UXCollections kütüphanesi ayrı seçilebilir yüzeylerdir; native builtin koleksiyon dar C ABI ile çalışabilir. — *11.09 karar defteri*
- **0248 / F-021 [H]** GETKEY gerçek tuşu bekleyip tüketir; INKEY(0/1[,state]) beklemeden tüketir, boşsa 0; state I32 1/0, BOOLEAN temsili ayrı. — *F30-12*
- **0249 / F-022 [H]** INKEY 0/1 dışı tanı; GETKEY sahte 0 ile beklemiş sayılmaz; host capability ve iptal gerçek olmalıdır. — *F30-12*
- **0250 / F-023 [K]** CSRLIN()/POS() PRINT/LOCATE/CLS ve bölgelerden güncellenen 1 tabanlı mantıksal konsol konumunu döndürür; son LOCATE izi değildir. — *29.10 karar defteri*
- **0251 / F-024 [H]** SHELL/EXEC/RUN, dosya, FFI ve gerçek native bellek yalnız ilgili host izin/yetenekleriyle gerçekleştirilir; browser için sahte OS davranışı yoktur. — *R1-07*
- **0252 / F-025 [H]** INLINE...END INLINE ham native x64 blok; `REM %%MIR INLINE` farklı fonksiyon optimizasyon politikasıdır. — *R1-07; R1-03*
- **0253 / F-026 [K/R2]** Native assembly çıktı yolu `.asm` ve `.nasm` kabul eder; ikisi aynı NASM çıktı rolüdür. — *R2-10*
- **0254 / F-027 [H]** ASM/NASM kaynak IMPORT tüketicileri `.asm`, `.s`, `.nasm` uzantılarını aynı dil rolünde kabul edecek; gerçek assembler desteği ayrı test edilir. — *R2-10*
- **0255 / F-028 [K]** Public PARALEL ile C ABI uxb_parallel_run adı aynı olmak zorunda değildir; eşleme kayıt üzerinden korunur. — *S-029; 20.09 karar defteri*

## G. OOP, sınıflar ve dinamik nesne sistemi

- **0256 / G-001 [K]** uXBasic `CLASS`, `INTERFACE`, `EXTENDS`, `IMPLEMENTS`, `NEW`, `DELETE`, `CONSTRUCTOR` ve `DESTRUCTOR` bileşenlerini hedefler. — *R1 eski 101*
- **0257 / G-002 [K]** `VIRTUAL` ve `OVERRIDE` gerçek sanal çağrı/hiyerarşi sözleşmesine bağlanmalıdır; yalnız sözdizimi yeterli değildir. — *R1 eski 102*
- **0258 / G-003 [K]** `THIS`, `ME` ve `SUPER` aynı şey değildir: lexical/doğrudan nesne, sanal dispatch ve taban erişimi ayrımı korunur. — *R1 eski 103*
- **0259 / G-004 [K]** `MAGIC` ve `OPERATOR` kullanıcı tanımlı işlem davranışını sınıfın gerçek metotlarına bağlar. — *R1 eski 104*
- **0260 / G-005 [K]** Gerçek, veri taşıyan çoklu kalıtım kullanıcı tarafından B seçeneğiyle hedeflenmiştir; yalnız `MIXIN` veya composition ile değiştirilmez. — *R1 eski 105*
- **0261 / G-006 [K]** `MIXIN`, `USES` ve gerçek durum kalıtımı farklı yeteneklerdir; birbirinin yerine gizlice geçirilmez. — *R1 eski 106*
- **0262 / G-007 [K]** `UXClazz` için `VALUE`, `DATA`, `ENTITY`, `ACTOR`, `COMPONENT`, `NATIVE` gibi modüler nesne profilleri hedeflenmiştir. — *R1 eski 107*
- **0263 / G-008 [K]** `DERIVE EQ/HASH/CLONE/TOSTRING/JSON` gibi türetmeler sözcük değil gerçek metot/şema üretimi olmalıdır. — *R1 eski 108*
- **0264 / G-009 [K]** CLASS değişken bildirimi başlangıç NONE referansı oluşturur; gerçek nesne NEW ile kurulur. — *R1 eski 109; S-108; D30-06*
- **0265 / G-010 [K]** CLASS varsayılan erişimi PUBLIC, INTERFACE PUBLIC; explicit erişim değişmez. — *R1 eski 110; S-105; 20.09 karar defteri*
- **0266 / G-011 [H]** Gerçek vtable, object layout ve slot kimliği bilinmeden x64 sanal çağrı üretimi tamamlanmış sayılmaz. — *R1 eski 111*
- **0267 / G-012 [H]** Birden fazla taban sınıfın alan/metot adı çakışmasında sessiz son-yazan kazanır çözümü uygulanmaz. — *R1 eski 112*
- **0268 / G-013 [H]** Constructor başarısızlığı kısmen kurulmuş alanları ters sırayla temizler; tamamlanmamış nesne dışarı yayınlanmaz. — *R1 eski 113*
- **0269 / G-014 [H]** UXClazz kod üretici profili ile runtime `uxclz` handle evreni aynı nesne deposu kabul edilmez; köprü açık sözleşme gerektirir. — *R1 eski 114*
- **0270 / G-015 [K]** CLASS üyesi varsayılan PUBLIC, INTERFACE üyesi her zaman PUBLIC; explicit PRIVATE/PROTECTED/RESTRICTED korunur. — *S-105; 20.09 karar defteri*
- **0271 / G-016 [H]** CLASS DIM nesne ayırmaz, başlangıç NONE; NEW gerçek nesne, geçersiz receiver çağrısı hata. — *D30-06; S-108*
- **0272 / G-017 [H]** Elmas kalıtım ortak G'yi tek fiziksel alt nesne olarak taşır; G constructor/destructor bir kez; separate-base varsayılanı yok. — *D30-15; S-555*
- **0273 / G-018 [H]** PREFER görünür çakışmaya yol seçer, RENAME ad değiştirir, EXCLUDE derived lookup'tan çıkarır; fiziksel base state silinmez. — *D30-15*
- **0274 / G-019 [H]** SUPER[A.G] lexical doğrudan yol; BASE(d,A.G) base view; THIS direct, ME ve niteliksiz metot sanal; ctor/dtor kuralları ayrı. — *D30-15*
- **0275 / G-020 [H]** Inheritance graph acyclic; çift parent ve unresolved slot conflict hata; erişim kuralları alias/PREFER ile yükseltilmez. — *D30-15*
- **0276 / G-021 [H]** Ctor unique postorder G,A/B,D; ortak G argüman çakışması explicit çözüm; destructor ters sıra, kısmi kurulum rollback. — *D30-15*
- **0277 / G-022 [H]** Base view root owner taşır, alt görünüm raw free olmaz; vtable/offset/thunk hedef ABI'ye göre ölçülür. — *D30-15*
- **0278 / G-023 [H]** DERIVE EQ/HASH/CLONE/TOSTRING/JSON mevcut kullanıcı üyesini ezmez; yalnız eksik davranışı üretir, custom EQ/HASH uyumu gerekir. — *D30-16*
- **0279 / G-024 [H]** Normal IEEE NAN=NAN false; hash-key equivalence ayrı, NAN payloadları tek key sınıfı; +0 ve -0 aynı key hash. — *D30-16*
- **0280 / G-025 [H]** VALUE/DATA alan eşitliği; ENTITY/ACTOR/COMPONENT/NATIVE varsayılan identity; clone normal copy, deep clone açık provider. — *D30-16*
- **0281 / G-026 [H]** TOSTRING declaration order, döngüsel graph güvenli; JSON strict default NAN/INF hata, raw pointer/handle sessiz serialize edilmez. — *D30-16*
- **0282 / G-027 [H]** IS instance testi, AS başarısız cast tanısı, SELECT CASE IS typed pattern; NONE için instance testi false. — *F30-04; S-587/588*
- **0283 / G-028 [H]** Yapısal interface eşleşmesi tüm PUBLIC instance metotlarının tam imzasıyla mümkündür; explicit IMPLEMENTS nominal kalır, kimlik değişmez. — *F30-04; S-590*
- **0284 / G-029 [H]** CLASS DATA_PARALLEL dizisi field-wise SoA; eleman view owner/index/generation; AoS FFI açık paketleme, sahte bitişik VARPTR yok. — *F30-04; S-592*
- **0285 / G-030 [H]** ACTOR CLASS tek tüketici mailbox, dış alan erişimi yok, dış method mesaj ve yanıt; THIS iç doğrudan, aynı gönderen FIFO. — *F30-04; S-591*
- **0286 / G-031 [H]** Actor varsayılan queue 256 öğe, dolu cooperative bekleme/iptal; mutable borrow sınırı geçmez, MOVE/value copy; stop join sonrası dtor. — *F30-04; S-591*
- **0287 / G-032 [H]** MIXIN ... END MIXIN ve USES mevcut member/layout/çakışma modelini kullanır; tek fiziksel taban gibi gizlice çevrilmez. — *F30-04; S-594*
- **0288 / G-033 [H]** UXClazz VALUE/DATA/ENTITY/ACTOR/COMPONENT/NATIVE ayrı davranış profilleri, sırf metadata üretimi ile davranış gerçekleşmiş sayılmaz. — *D30-16*

## H. Olaylar, görevler ve eşzamanlılık

- **0289 / H-001 [K]** `EVENT`, `PIPE`, `THREAD`, `PARALEL`, `SLOT`, `TRIGGER` ve `TASK` aileleri korunur ve yeni görev modeli bunları iptal etmez. — *R1 eski 115*
- **0290 / H-002 [K]** `EVENT/PIPE/THREAD/PARALEL` gövdeleri uXBasic kodu taşıyabilir; tipli parametreler ve iç içe görevler kapsam içindedir. — *R1 eski 116*
- **0291 / H-003 [K]** Görev gövdelerinde `INPUT`, `OUTPUT` ve `RETURN` bildirimi kullanılabilir ama her gövdeye zorunlu tutulmaz. — *R1 eski 117*
- **0292 / H-004 [K]** `SLOT` kimlik uzayı 0–255 aralığında tasarlanmıştır; bu, özyineleme derinliğiyle ayrı bir sınırdır. — *R1 eski 118*
- **0293 / H-005 [K]** Aynı `SLOT` kimliğine yeni kayıt gelirse son kayıt öncekini ezer; tetikleme yalnız kayıtlı hedefi çalıştırır. — *R1 eski 119*
- **0294 / H-006 [K]** `TRIGGER`, kayıtlı olmayan slot/hedef için sessiz başarı değil tanı üretir. — *R1 eski 120*
- **0295 / H-007 [K]** `ON` ve `OFF`, kayıt/etkinleşme davranışını yönetir; kod ve hedef işlevi slot tablosu üzerinden çözülür. — *R1 eski 121*
- **0296 / H-008 [K]** `SPAWN/TASK/TASKGROUP` belirli yürütme örneklerini izleyen tamamlayıcı görev sistemidir; eski görev/slot sistemi kaldırılmaz. — *R1 eski 122*
- **0297 / H-009 [H]** `TASK` tutamacı ve `TASKGROUP`, sonuç/hata/bekleme ve yaşamı açık durumlarla taşır. — *R1 eski 123*
- **0298 / H-010 [K]** Global/STATIC paylaşımı normaldir; otomatik per-storage sync, açık ATOMIC/MUTEX/LOCK/UNSAFE; SHARED zorunlu bildirim değil. — *R1 eski 124; S-146 Model D; D30-22*
- **0299 / H-011 [H]** Gerçek native paralellik veya browser/Node worker iddiası, gerçekten çalışan worker ve ölçülen yürütmeyle kanıtlanmalıdır. — *R1 eski 125*
- **0300 / H-012 [H]** `CANCEL` isteği ile görevin gerçekten bitişi ayrıdır; timeout otomatik tamamlanma sayılmaz. — *R1 eski 126*
- **0301 / H-013 [K]** Model D: normal global/STATIC değişkenler görevde otomatik deyim düzeyi per-storage sync; SHARED zorunlu değildir. — *S-146; 26.09 karar defteri; D30-22*
- **0302 / H-014 [H]** Kullanıcı CALL önce, statement lock sonra; LOCK çok-deyimli bölge, ATOMIC/MUTEX/UNSAFE açık; global tek lock zorunlu değil. — *D30-22*
- **0303 / H-015 [K]** EVENT/PIPE senkron deterministik; THREAD/PARALEL gerçek async/parallel; sahte senkron taklit native/host paralellik PASS değildir. — *S-030; 20.09 karar defteri*
- **0304 / H-016 [K]** PARALEL sonuçları başlatma sırasıyla; FOR AWAIT ise ayrı completion-order semantiği taşır. — *S-030; 20.09 karar defteri*
- **0305 / H-017 [K]** Her tek PRINT çağrısı atomik, görevler arası satır sırası garantisizdir. — *S-030; 20.09 karar defteri*
- **0306 / H-018 [H]** TASKSCOPE en yakın owner'a spawn öncesi kayıt; aynı task ADD idempotent; ATTACH acyclic single parent, ADOPT explicit transfer. — *D30-22*
- **0307 / H-019 [H]** Normal TASKSCOPE bitişi tüm çocukları bekler; RETURN/BREAK dışa/THROW/CANCEL canlı çocuklara cooperative cancel ve join; zorla DLL kill yok. — *D30-22*
- **0308 / H-020 [H]** FOR AWAIT girişte sabit üyelik, completion order, eşzamanlı bitiş sırası garantisiz; OUTCOME RESULT OF T,TASKERROR. — *D30-22*
- **0309 / H-021 [H]** SUPERVISOR default, FAILFAST kardeşlere cancel isteği, COLLECTERRORS kayıt sırasıyla error collection; await iterator close ayrı owner close. — *D30-22*
- **0310 / H-022 [H]** Timeout görevi tamamlamaz, bekleyen tarafa hata; stack BYREF owner/lease olmadan görevden kaçmaz; gözlenmemiş child error scope çıkışında raporlanır. — *D30-22*
- **0311 / H-023 [H]** OBSERVABLE `.Subscribe`, `.Emit`, SUBSCRIPTION `.Dispose`; EVENT/SLOT üzerine ikinci event engine yok. — *D30-26*
- **0312 / H-024 [H]** Subscription default bounded FIFO 256 öğe, full ERROR; DROPOLDEST/LATEST/BLOCK açık provider kipi, sessiz drop yok. — *D30-26*
- **0313 / H-025 [H]** Default synchronous dispatch, async açık scheduler; callback queue lock altında çalışmaz, terminal COMPLETE/ERROR bir kez. — *D30-26*
- **0314 / H-026 [H]** TASKGROUP.JOINALL hedefi LIST sonuçlarıdır; typed koleksiyon/result sözleşmesi sağlanmadan sahte sonuç üretilmez. — *S-147; D30-22*

## I. Önişlemci, META, derleyici ve hedef eşliği

- **0315 / I-001 [K]** `%%` önişlemcisi lexer önünde tek ortak kaynak üretim mekanizmasıdır; eski A/B ayrımı ayrı yeni motor olarak yaşatılmaz. — *R1 eski 127*
- **0316 / I-002 [K]** %%FOREACH ortak PP komutlarını çalıştırır; %%PP A/B, --pp, --preprocessor hedef kapsamdan kaldırılır; no-op alias yok. — *R1 eski 128; F30-02; R1-01*
- **0317 / I-003 [K]** REM %%ATTR ve REM %%MIR tek uygun öğeye bağlanır; doğrulanmamış REM @[...] ikinci zorunlu kanonik kanal değildir. — *R1 eski 129; R1-02*
- **0318 / I-004 [K]** Üretilen uXBasic kaynak kodu da normal lexer/parser/semantic/MIR zincirinden geçer. — *R1 eski 130*
- **0319 / I-005 [K]** Kanonik MIR hedefler arası ortak semantik otoritesidir; JS/WASM ikincil süs çıktılar değildir. — *R1 eski 131*
- **0320 / I-006 [K]** AST yorumlayıcı, MIR yorumlayıcı, MIR tabanlı x64, eski AST-x64, JavaScript ve WebAssembly ayrı doğrulama sütunlarıdır. — *R1 eski 132*
- **0321 / I-007 [K]** Derleyici ve hedefler desteklenmeyen yapıyı sessizce atlayamaz veya sahte sıfır döndüremez; açık tanı zorunludur. — *R1 eski 133*
- **0322 / I-008 [K]** Kaynakta tanınan her gerçek dil öğesinin parser, anlamsal çözümleme, alt gösterim ve gerekli hedeflerde izlenebilir yaşam döngüsü olmalıdır. — *R1 eski 134*
- **0323 / I-009 [K]** Tip, layout, tanı, opcode ve kütüphane sağlayıcı tanımları için tek yetkili kayıt/matris benimsenir; aynı iş için rakip kayıt sistemi çoğaltılmaz. — *R1 eski 135*
- **0324 / I-010 [K]** Doğrulanmamış MIR yürütülmez veya yerel kod üretimine geçirilmez; malformed girdi açık ret alır. — *R1 eski 136*
- **0325 / I-011 [K]** Compiler kaynakları `.fbs` FreeBASIC modülleriyle yürütülür; dilin kendi kaynak dosyaları ile derleyici modülleri karıştırılmaz. — *R1 eski 137*
- **0326 / I-012 [K]** Yeni kütüphane ve derleyici yetenekleri olumlu test kadar negatif test, hata temizliği, bellek ve hedef eşliğiyle kabul edilir. — *R1 eski 138*
- **0327 / I-013 [K]** Yeni özellik eski programın gözlenebilir davranışını gerekçesiz değiştiremez; gerekli hata düzeltmesi ayrıca sürüm/test kanıtı taşır. — *R1 eski 139*
- **0328 / I-014 [H]** Altı motorun fiziksel temsilleri farklı olsa da değer, hata sınıfı, sıralı yan etki ve kaynak ömrü aynı dil sözleşmesine uymalıdır. — *R1 eski 140*
- **0329 / I-015 [H]** Derleyici belgelerinde `IMPLEMENTED`, `PARTIAL` ve `PLANNED` durumları ayrı gösterilmelidir; yalnız lexer girdisi gerçekleşmiş özellik değildir. — *R1 eski 141*
- **0330 / I-016 [H]** JS çalışma zamanının Windows/Node/browser/WASM host sağlayıcıları açıkça ayrılır; ortak host sözleşmesi hedefte yeniden kullanılır. — *R1 eski 142*
- **0331 / I-017 [K]** 124 mevcut PP ve 37 ileri META başlığı tek ortak komut kayıt/handler sisteminde hedef kapsamdır; A/B ve --pp kaldırılır. — *R1-01*
- **0332 / I-018 [K]** REM %%ATTR ve REM %%MIR prefix öznitelikleri sonraki uygun öğeye bir kez bağlanır; END ATTR yok, sahipsiz/uyumsuz öznitelik tanı. — *R1-02*
- **0333 / I-019 [H]** CONFIG/PRE/AST/AST_TYPED/MIR/POST fazları, erişilebilir bilgi ve izinli etkiler ayrı; geç fazda yeni kaynak yeniden frontend doğrulamasına girer. — *R1-04*
- **0334 / I-020 [H]** QUERY sonuçları tipli değişmez revisioned AST/MIR görüntüleri; SymbolRef/TypeRef/AstRef/MirRef ham adres değildir. — *R1-04*
- **0335 / I-021 [H]** STAGE_AST_PATCH/STAGE_MIR_PATCH önce değişiklik önerisi; CHECK_PATCH doğrulama; COMMIT_PATCH doğrulanmış revizyon; reddedilen öneri canlı IR'ı bozmaz. — *R1-04*
- **0336 / I-022 [H]** PP_RUN mevcut ortak motoru çağırır, expanded source/manifest/dependency/diagnostics sonucu; ikinci PP sistemi yok. — *R1-01/04*
- **0337 / I-023 [H]** GENERATOR_REGISTER/GENERATE/DERIVE ortak typed üretici; EMIT_SOURCE/UNIT normal frontend, ARTIFACT doğru çıktı doğrulayıcısı. — *R1-04*
- **0338 / I-024 [H]** REGISTER_PASS/RUN_PASS/INVALIDATE_META tek pass manager; stale analiz/metadata kullanılamaz, verifier gate zorunlu. — *R1-04*
- **0339 / I-025 [H]** CACHE_KEY zorunlu kaynak/provider/type/ABI/target bağımlılıklarını kaldıramaz; TRACE/EXPLAIN üretim kökeni verir. — *R1-04*
- **0340 / I-026 [H]** COMPARE_TARGETS motor sonuçları yanında bağımsız expected oracle ile doğrular; yalnız motorların birbirine eşitliği yeterli değil. — *R1-11*
- **0341 / I-027 [H]** PROPOSE_PATCH öneri artifact'i, BOOTSTRAP_CHECK gerçek aday/test işlemi; derleyici kaynaklarını sessizce değiştirme veya test taklidi yok. — *R1-04*
- **0342 / I-028 [H]** Altı yol AST, MIR, AST-x64, MIR-x64, JS, WAT/WASM korunur; WAT metin ve WASM binary aynı hedef ailesinde ayrıca doğrulanır. — *R1-06/07*
- **0343 / I-029 [H]** Taşınabilir yüzey önce DIRECT/PORTABLE_RUNTIME, gerektiğinde TARGET_RUNTIME/HOST_PROVIDER/EMULATED; mümkün değilse açık ret, ret PASS değildir. — *R1-07*
- **0344 / I-030 [H]** MIR opcode/operand/type/width/CFG/call/lifetime/target doğrulaması tek registry ve mandatory gate; JSON import ve normal derleme aynı kurallarda. — *S-034; D30-21*
- **0345 / I-031 [H]** Literal metinde TYPE_UNKNOWN benzeri kelime bulunması gerçek tanı değildir; operand-kind-aware doğrulama yapılır. — *S-034*
- **0346 / I-032 [H]** CLI/IDE/help/route/output registry ortak; 172 kaynak kayıt eski envanterdir, her public seçenek gerçek etki ve uygun tanı taşır. — *R1-08*
- **0347 / I-033 [H]** uxb info --contract ve --capabilities --json hedef sorguları; manifest language/MIR/ABI/build/host/provider/test kimliklerini ayırır. — *D30-21*
- **0348 / I-034 [K/R2]** `.uxcli` CLI response file rolüdür; registry/help/IDE'de yer alır, kaynak programa dönüşmez; doğrudan ve @file yolları korunur. — *R2-11*
- **0349 / I-035 [K/R2]** `--preprocessed-out` `.txt`, `.bas`, `.uxb`, `.uxbh` kabul eder; bu bir kaynak dökümüdür, başlık rolü ancak sonraki INCLUDE doğrulamasında kazanılır; `.uxh` çıktı listesine kendiliğinden eklenmez. — *R2-12*
- **0350 / I-036 [H]** --source-kind eski uxm/uxmh değerleri kaldırılır; hedef auto|bas|uxb|uxbh|uxh rol seçimi (header doğrudan execute yetkisi vermez). — *R2-13*
- **0351 / I-037 [H]** --include-path ve --emit-header-surface-json-out aynı dosya rol sözleşmesini kullanır; belgesiz no-op seçenek olmaz. — *D30-30; R2-09*
- **0352 / I-038 [H]** Derleme çıktıları run/build kimliğiyle ayrılır; kaynak klasörüne üretilmiş native artifact karıştırılmaz; araç başarısızlığı gerçek exit status olur. — *D30-30*
- **0353 / I-039 [H]** JSON tanı stable code/span/severity, Türkçe UTF-8 message/hint; locale hata kodunu değiştirmez. — *D30-30; S-501*
- **0354 / I-040 [H]** Dondurulmuş UXOTCC Stage-0 hash korunur, güncel port ayrı sürüm/artifact; frozen kaynak üzerine yama yapılmaz. — *D30-30; S-620*
- **0355 / I-041 [H]** Gerçek test ancak aynı compiler/runtime/host/profile ve input hash'i ile PASS; tarihsel rapor, hedef ve yeni test ayrıdır. — *R1-11; D30-28*
- **0356 / I-042 [H]** Performans sabit yüzde vaadi değil ölçüm; aynı workload/hardware/warmup, median/p95, RSS/alloc/binary size; kullanılmayan özellik maliyeti eklenmez. — *D30-28*
- **0357 / I-043 [H]** P0–P8 ve M0–M10 mevcut imalat sırası korunur; uygulama açığı tasarım yeniden açma gerekçesi değildir. — *R1-12*

## J. Sınırlar, çalışma bütçeleri, kontratlar ve kaynak kapasiteleri

- **0358 / J-001 [K]** Normal çalışma 40.000 tur, 250.000 MIR adımı veya 1.000.000 AST turunda kendiliğinden durmaz; gerçek sonsuz DO LOOP sürebilir. — *S-110; C02 02.11*
- **0359 / J-002 [K]** `--max-steps 0` sınırsız; pozitif N isteğe bağlı AST/MIR yürütme bütçesi; dil döngü semantiği veya native süre limiti değildir. — *S-110; C02 02.11*
- **0360 / J-003 [K]** MIR aynı instruction konumunda 10.000 tekrar koruması yalnız --max-steps açıkken etkin; genel boş döngü tespiti değildir. — *S-110; 20.09 karar defteri*
- **0361 / J-004 [K]** `%%EXPANDLIMIT` varsayılan 100.000, izinli aralık 1…10.000.000; derleme zamanı loop expansion bütçesi, runtime değildir. — *C02 02.11*
- **0362 / J-005 [H]** WITH GUARD MAXITER/MAXMS/MAXSIZE açık guard; MAXITER döngü gövdesi girişlerini sayar, N+1 öncesi hata. — *D30-25; N08*
- **0363 / J-006 [H]** MAXMS monotonic deadline safe-point, blocking FFI zorla kesilmez; MAXSIZE provider byte kapasitesi; farklı birimler birbirine dönüştürülmez. — *D30-25*
- **0364 / J-007 [H]** Aynı faz/birim/hedefte iç içe guard min; bağımsız döngü sayaçları birleştirilmez; kapalı guard ek saat/sayaç/heap getirmez. — *D30-25*
- **0365 / J-008 [K]** 255 etkin kullanıcı rutin aktivasyonu tavanı; recursive/mutual/lambda dahil, iç helper/FFI trampoline sayılmaz. — *D30-07; R1-09*
- **0366 / J-009 [H]** Fiziksel yığın yetersizliği ayrı kaynak hatası olabilir; AST/MIR mevcut 1000 uygulama tavanı 255 hedefi yerine geçmez. — *D30-07*
- **0367 / J-010 [H]** Dizi rank hedefi 1–255; toplam eleman kapasitesi, TYPE nesting ve SLOT ayrı sınırdır. — *D30-07/12*
- **0368 / J-011 [K]** SLOT kimlikleri 0…255 (256 kayıt); çağrı, döngü ve task sayısı sınırı değildir. — *R1 eski 118; src/runtime/exec/exec_slot_manager.fbs:637*
- **0369 / J-012 [H]** REQUIRES girişte, OLD gereken değerleri bir kez yakalar, ENSURES normal dönüşlerde; INVARIANT public owner sınırında. — *D30-25*
- **0370 / J-013 [H]** Contract OFF explicit build profile; normal memory/cast/bounds güvenliği kapanmaz, optimizer kapalı koşulu doğru varsaymaz. — *D30-25*
- **0371 / J-014 [H]** EFFECTS PURE/READ/WRITE/IO/FFI/ALLOC/SPAWN/THROW/NONDETERMINISTIC contextual; unknown extern UNKNOWN; capability permission değildir. — *D30-26*
- **0372 / J-015 [U]** Güncel AST/MIR call cap 1000 ve host stack hesabı; frozen 255 ile uyuşmazlık, kod işi. — *src/runtime/exec/exec_types.fbs:7-18; src/interpreter/mir/mir_interp_state.fbs:58-63*
- **0373 / J-016 [U]** Legacy x64 IF ve döngü iç içeliği 255 üstünde ret; tüm dilin normatif nesting sınırı olduğu doğrulanmadı. — *src/codegen/x64/stmt_emitters/x64_codegen_stmt_flow_core.fbs:25-29,127-132*
- **0374 / J-017 [U]** PP block scanner 64 iç içe loop, recursive preprocess çağrısı depth>16 ret; bunlar iki ayrı uygulama koruması. — *src/preprocessor/preprocess_engine.fbs:2754-2760,3054-3057*
- **0375 / J-018 [U]** TYPE kopyalama MIR'de depth>8, initializer/copy semantic'te >32; ortak generic/TYPE dil tavanı değildir, derin kayıt paritesi denetlenmeli. — *src/semantic/mir_lower_stmt.fbs:1291; src/semantic/semantic_field_init.fbs:141,165; src/semantic/semantic_value_copy.fbs:284,362*
- **0376 / J-019 [U]** Layout/owner aramalarında depth>64 koruması; fiziksel recursive value yasağından ve referans zinciri ömründen ayrı. — *src/semantic/layout/layout_string_owners.fbs:8; src/runtime/exec/exec_class_layout_helpers.fbs:321*
- **0377 / J-020 [U]** AST ve MIR rank constant 255 bulundu; backend desteği 255 boyut PASS demek değildir. — *src/runtime/exec/exec_array_dim.fbs:67-89; src/semantic/mir_lower_array_dim.fbs:21*
- **0378 / J-021 [U]** GOSUB stack limit yolları farklı: legacy exec call-depth hesabı, canonical AST/MIR 4096; 255 kullanıcı yordam kararıyla özdeş sayılmaz. — *src/runtime/memory_exec.fbs:5132-5138; src/interpreter/mir/mir_interp_dispatch.fbs:31; src/interpreter/ast/ast_interp_control.fbs:69*
- **0379 / J-022 [U]** MemoryRef başlangıç 4096, büyüyen tavan 65536 kayıt; dolunca bilinmeyen native adresi korumasız bırakmama sözleşmesi. — *src/common/memory_ref_limits.fbs:3-4; src/common/memory_ref.fbs:87-99,173*
- **0380 / J-023 [U]** AST değişken deposu 8192; genel dil değişken sayısı değil uygulama kapasitesi, taşmada açık hata. — *src/runtime/exec/exec_types.fbs:14; src/runtime/exec/exec_state_value_utils.fbs:481*
- **0381 / J-024 [U]** CLI iç kapasitesi 512 argüman, 256 flag, 256 value; response file depth>8 ret; yordam arity sınırı değildir. — *src/cli/cli_args.fbs:4-6; src/cli/cli_response_file.fbs:60*
- **0382 / J-025 [U]** Parser tanı toplama üst sınırı 64; programda 64 sözdizimsel öğe sınırı değildir. — *src/parser/parser/parser_adim08_error_recovery.fbs:5*
- **0383 / J-026 [U]** Trace 2048 event/96 layer; hata katalog 300 ve log 60 KiB uygulama kapasitesi; trace dolumu program adım sınırı değildir. — *src/runtime/hook_trace.fbs:21-22; src/common/error_system_adim45.fbs:6-7*
- **0384 / J-027 [U]** PP statik modelde 2048 blok, 1024 asset/manifest vb., 513 WAT import yuvası, 128 template/deprecated, 16 section stack; public sınırsızlık kanıtı değil. — *src/preprocessor/preprocess_meta_model.fbs:58-105*
- **0385 / J-028 [U]** STRING pin 8192, FFI registry 1024, library route 512 iç kapasite; eksik kayıt sessizce başarılı sayılmaz. — *src/common/string_pin.fbs:16; src/runtime/ffi_registry.fbs:6; src/runtime/services/runtime_library_registry_adim15.fbs:12*
- **0386 / J-029 [U]** Legacy x64 STRING frame/local kapasitesi 2048, type count 4095 sınama; normal program semantiği değil, açık backend kapasitesi. — *src/codegen/x64/cg_context.fbs; src/codegen/x64/code_generator.fbs:8233-8237*
- **0387 / J-030 [U]** MIR SLOT lane task argCount>15 reddi; Win64 FFI 10 ve normal yordam arity ayrı, tüm görev yüzeyinin 15 üst sınırı olduğu kanıtlanmadı. — *src/semantic/mir_lower_slot_lane.fbs:369*
- **0388 / J-031 [U]** Native MIR ve WAT VIRTUAL size başlangıç değeri 1048576; zorunlu 1 MiB genel bellek modeli değildir. — *src/codegen/x64/mir_x64_context.fbs:447; src/codegen/wasm/wat/wat_memory.fbs:20*
- **0389 / J-032 [U]** Include aramada 0…16 ancestor ve ayrı 32 deneme fallback, cycle ve include-once kontrolü var; depth ve arama adımı ayrı. — *src/preprocessor/preprocess_engine.fbs:1404-1440,1450-1457*
- **0390 / J-033 [U]** Turn-by-turn FOR/REPEAT EXPANDLIMIT uygular; FOREACH dalında aynı check görünmüyor; bütün PP loop'larının eşit sınır davranışı test edilmeden iddia edilmez. — *src/preprocessor/preprocess_engine.fbs:3008-3039*
- **0391 / J-034 [H]** REQUIRES/ENSURES/INVARIANT default ON, OFF açık profil; OLD ilk kapsam scalar/value field; hata/iptalde normal postcondition uygulanmaz. — *D30-25*
- **0392 / J-035 [U]** HIR scope depth 256 ve scope symbol count 256 uygulama tabloları; dil genel lexical derinlik/isim sayısı kuralı değil. — *src/semantic/hir.fbs:82,453*
- **0393 / J-036 [U]** AST yardımcı traversal depth 256/400 korumaları var; kullanıcı yordam derinliği ile birleştirilmez. — *src/runtime/exec/exec_call_dispatch_helpers.fbs:675; src/parser/parser/parser_namespace_vars.fbs:34,48*

## K. Karar yönetimi, kanıt ve tasarım kapanışı

- **0394 / K-001 [H]** Kısa karar kimliği bölüm-local ve genel sıra taşır; eski 9 Kasım ID ve D30/F30/R1/R2/S dayanağı kaybolmaz. — *R1-12; R2-14*
- **0395 / K-002 [H]** Kaynak sabitleri ve önceki öneriler otomatik kullanıcı kararı olmaz; K/H/U/E statüleri ayrıdır. — *R1-12; R2-14*
- **0396 / K-003 [H]** Karar çelişkisi son açık kullanıcı hükmü ile çözülür; eski kayıt tarihsel saklanır, imalat kaydı gerçek test olmadan kapanmaz. — *R1-12*
- **0397 / K-004 [H]** S-issue numarası birden çok başlıkta kullanılmışsa niteleyici/source ile ayır, eski geçmişi silme. — *R1-11*

## Kanıt sınırı ve erişim

Bu defter 30 Kasım üç ZIP arşivinden çıkarılan metin dosyalarında yapılan sözcüksel tarama, kritik kaynak yordamlarının okunması ve R1/D30/F30 ile tarihli karar defterlerinin uzlaştırılmasıdır. Bütün tarihsel metinlerin bütün paragrafları bağımsız insan düzeyinde değerlendirilmiş değildir. Aday satırlar `06_KAYNAK_KARAR_ADAYLARI.tsv` ve `07_BELGE_TARAMA_ADAYLARI.tsv` dosyalarında ayrıdır; bunlar otomatik karar değil izlenebilir inceleme girdisidir. 715 S kaydının yeniden çalıştırılması veya bütün backend'lerde sınır testleri yapılmamıştır. `include/`, `tools/`, testler ve mevcut binary/log arşivleri yüklenen görüntüde bulunmadığından o dosyaların fiilen değiştirilmesi/doğrulanması mümkün değildir. Kaynak kod değiştirilmemiştir.
