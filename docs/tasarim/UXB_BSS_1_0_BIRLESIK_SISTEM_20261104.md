---
ai_uretimi: true
insan_dogrulamasi: "bekliyor"
olusturma_tarihi: "2026-11-04"
planlama_tarihi: "2026-11-04"
surum: "BSS-1.0-review"
compiler_imalati: "bu-teslimde-yapilmadi"
---

# uXBasic Birleşik Sistem Sözleşmesi — BSS 1.0

**DeepSeek hedefleri, V2'nin eski ana sistemi ve son kullanıcı kararları tek inceleme sözleşmesinde birleştirildi.** Bu belge compiler sürümü değildir; imalatı yönetecek tasarım teslimidir. 23 paradigma korunur; 88 özellik kartı, ortak standartlar, bellek/ömür modeli ve 9 uygulama paketi hazırlanmıştır. Eski 44 alanlı özet tek başına tam gereksinim sözleşmesi olarak kullanılmayacak.

Önce KARARLAR-VE-ONERILER okunur. K kayıtları önceki kullanıcı kararları; N ve dil bölümündeki DN kayıtları bu tasarımın somut inceleme önerileridir. Öneriler ilgili public imalat öncesinde onay kaydına bağlanır; önceki kararmış gibi uygulanmaz. Tasarım hazırlama yetkisi kullanıcının bu turdaki birleştirme talebidir.

## Değişmeden korunan kararlar

- BREAK döngüyü erken bitirir, ELSE çalışmaz; RETURN fonksiyon dönüşüdür.
- Değer-WHILE normal ve boş yolda açık ELSE sonucu ister; N01 YIELD/BREAK VALUE yazımı önerilir.
- Etiketli RESTORE ve hedef tipe göre (), [], {} ile veri girişi korunur.
- CALL(API), metin/regex, eski görev/PIPE, güçlü OOP, bilimsel tipler, ileri META ve bütün 23 başlık kapsamda kalır.
- Yeni özellik kapalıyken eski programa yeni heap, worker veya saat sorgusu yüklenmemesi ölçülecek standarttır; sıfır maliyet/hız garantisi uydurulmaz.
- Eski TASK dönüşü, raw PTR bayt aritmetiği, NULL/double DELETE, DECLARE isteğe bağlılığı ve eski fatal hata yolları sessiz yeniden yorumlanmaz.

## Mimari

```mermaid
flowchart TD
    Kaynak[Eski ve yeni BASIC kaynağı] --> PP[Tek ortak önişlemci]
    PP --> AST[Tipli AST ve lexical bağlam]
    AST --> Kontrol[Tip - sahiplik - etki - provider denetimi]
    Kontrol --> MIR[Yetkili MIR ve zorunlu doğrulama]
    MIR --> Hedef[Native - JS - WASM sağlayıcıları]
    Kontrol --> Referans[AST ve eski yürütme yollarının uyum kabulü]
    AST --> META[Revizyonlu META snapshot ve üretim]
    META --> PP
    Hedef --> Kanit[Değer - hata - cleanup - RAM - hız kabulü]
    Referans --> Kanit
```

Bu hedef şeması mevcut bütün yolların zaten MIRden çalıştığı iddiası değildir. Mevcut canonical bridge, runtime ve registryler tekrar kullanılır; ikinci tip/ömür sistemi açılmaz.

## Net uygulama sırası

| Paket | Teslim |
|---|---|
| P0 | Kaynak/karar/uyum tabanı; yeni public önerilerin kayıtlanması |
| P1 | Yetkili S-030 kaynak ömrü/görev/provider işleri; mevcut SLEEP/DATA/PALETTE alt kuyruğu |
| P2 | Iterator ortak temeli; MIR doğrulama ve bellek/kopya temel açıkları |
| P3 | Artan eski S işleri: sayılar, diziler, OOP, pointer, provider, koleksiyon ve FFI |
| P4 | Tek PP/MIR üzerine ileri META M0–M10 |
| P5 | Yeni tip/kontrol zemini, Option/Result, WHILE LET, MATCH, sonuçlu WHILE |
| P6 | Generic, tipli iteratorun public tamamlanması, lambda ve stream |
| P7 | Açık structured owner, FOR AWAIT ve hata modları |
| P8 | Anonim PIPE, kontrat, tablo, reaktif/etki ve bütünleşik kabul |

Bu paketler yetkili artan S sırasını değiştirmez. Gerekli bir tip/ABI temeli daha sonraki kartın parçasıysa gereken dar alt kabul mevcut ana işin bağımlılığı olarak yapılır; sonraki bütün özellik kapatılmış sayılmaz. Zaman tahmini yerine her paketin çıkış koşulu yazılmıştır.

## Okuma sırası

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/OZELLIK-DIZINI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/UYGULAMA-PLANI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KABUL-RAM-PERFORMANS]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DAVRANIS-ORNEKLERI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KAPSAM-VE-KAYNAK-ESLEMESI]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KAYNAKLAR-VE-KANIT]]

Bir U kartının kapanışı, yalnız söz diziminin kabulü değildir. Olumlu çıktı, hata/temizlik, eski davranış, gerçek sağlayıcı ve RAM/hız kanıtları birlikte gerekir. Tamamlanmamış alt kapsam listede kalır. Bu teslim bütün compiler'ın bittiği veya bug olmayacağı garantisi değildir; hangi davranışın nasıl kabul edileceğini somutlaştıran çalışma sözleşmesidir.


K11: V2de16Ekim seçilen gerçek çoklu kalıtım B hedefi de korunur. N15 ayrıntıları yukarıdaki tip/OOP sözleşmesinde incelenebilir.


# BSS 1.0 — korunan kararlar ve yeni somut öneriler

Bu belge yeni sistemi incelemeye hazırlar. N kodları bir sonraki compiler değişikliği için kendiliğinden kullanıcı onayı değildir. Kullanıcının mevcut ve bu turdaki birleştirme talebi kapsamı yetkilendirir; yeni sözdizimi ayrıntısının geçmişte seçilmiş olduğunu iddia etmeyiz. Uygulayıcı, ilgili N kararını kabul kaydına bağlamadan public yüzeyi kalıcılaştırmaz. Bu tasarım teslimi kararları gerekçeleri ve örnekleriyle somutlaştırır.

## Korunan kullanıcı kararları

| Kimlik | Bağlayıcı içerik |
|---|---|
| K01 | Eski V2 ana hedefi ve deneysel/tasarlanmış hedefler korunur; TUR17–19 eski sistemi iptal etmez. |
| K02 | BREAK erken bitirir ve ELSE çalışmaz. |
| K03 | Açık runtime limitleri faz/biriminde uygulanır; varsayılan genel 40.000 tur konmaz. |
| K04 | Değer-WHILE normal/boş yollarında açık ELSE sonucu zorunlu; RETURN fonksiyon dönüşü kalır. |
| K05 | Etiketli DATA/READ/RESTORE; etiketsiz RESTORE başa döner. |
| K06 | Hedef tipi bilinen yerde dizi/LIST/DICT/SET için (), [], {} kolaylığı; DICT anahtar:değer çiftleri. |
| K07 | WHERE kısıtsız genericte isteğe bağlı; FOR VALUE eklenmez; WHILE/WEND yaklaşımı. |
| K08 | Mevcut EVENT/PIPE/THREAD/PARALEL/SLOT/TRIGGER/TASK sistemi korunur; güçlü birleşebilirlik ve özyineleme hedefi sürer. |
| K09 | PIPE genişlemesi, kontrat ve tablo sorgusu hedefi kaynak kullanıcı mesajıyla kabul edilmiştir. Reaktif/etki hedefleri de kapsam envanterinde tutulur. |
| K10 | Eski S-030 ve artan açık ana sorun sırası korunur; dar kapanış bütün şemsiyeyi kapatmaz. |

## Yeni tasarımda önerilen seçimler

| Kod | Somut öneri | Gerekçe / eski sisteme etkisi |
|---|---|---|
| N01 | Değer-WHILE/anonim PIPE sonucu için contextual `YIELD ifade`; normal WHILE sonucu ELSE içinde. | RETURNün fonksiyon anlamını korur; yeni global reserved sözcük oluşturmaz. |
| N02 | Sürümleme: dil/şema/provider değişimi açık capability+sözleşme sürümüyle; eski varsayılan profil korunur. | Her küçük değişiklikte yeni derleyici motoru açmadan uyum kontrolü. Kesin CLI bayrak adı şimdilik mevcut profil sisteminden tahsis edilecek. |
| N03 | Contextual `TASKSCOPE g AS TASKGROUP ... END TASKSCOPE`; içeride en yakın g yeni SPAWNların ownerı. Yeni `ATTACH(inner)` ve `ADOPT(t)`; await-item `OUTCOME` ile Result taşır. | Eski alan dışında TASK dönüşü yasaklanmaz. ADD(TASK)/JOIN/RESULT ABI'si sessiz değişmez. Bu public yazım yeni öneridir; alt katman ABI önce gelir. |
| N04 | Yeni cleanup adaptörlerinde ilk hata birincil, diğerleri ek hata; edinme tersine tek bırakma. | İlk hatayı kaybetmez; eski fatal runtime kendiliğinden exceptiona dönüştürülmez. |
| N05 | Runtime stream tek tüketimli varsayılan; açık snapshot/replay kopyası çok tüketim sağlar. MAP/FILTER/TAKE/SKIP ertelenmiş; REDUCE terminal değer. | Tek seferlik kaynak ve dosya/iterator ömrü belirgin olur; yeniden tüketim sessiz boş sonuç vermez. |
| N06 | Yeni snapshot sığ eleman değerleri/handlelarını dondurur; deep clone ayrıca açık işlem. Canlı structural mutation ayrı generation ile takip edilir. | Mevcut FOR EACH davranışına fark edilmeyen derin kopya maliyeti yüklenmez. Koleksiyon içi nesnenin iç alan mutasyonu ile öğe ekleme ayrı. |
| N07 | Yeni kontrat ifadeleri saf; eski durum `OLD(expr)` ile girişte yakalanır; mutable nesne için alan snapshotı açık. Kontroller profil kapansa da program işi yapmaz. | Release/debug davranışı yan etkiler yüzünden ayrışmaz. Saflık doğrulanamayan dış çağrı kontratta reddedilir. |
| N08 | Yeni açık limit aynı faz/birimde birden fazla ise en sıkı geçerli sınır; farklı birimler birlikte. | Kullanıcının belirlediği üst sınırın sessiz genişlemesi önlenir; mevcut CLI precedence korunur. |
| N09 | Reaktif veri akışında varsayılan bounded FIFO; dolunca yayıcıya açık kapasite hatası; DROP/LATEST/BLOCK ayrıca seçilir. | Sınırsız RAM büyümesi ve gizli veri kaybı olmaz; bloklama callback/tek workerda deadlock riskiyle açıkça ele alınır. |
| N10 | Fonksiyon etkileri yerel gövdeden çıkarılır; public modül/FFI için ilan+kontrol; eski bildirim olmayan rutin UNKNOWN kabul edilir. | EFFECTS yeni çağrılarda sound yaklaşır; eski programları bir anda reddetmez. Host capability listesi etki çıkarımı yerine geçmez. |
| N11 | TABLE ataması eager/materialized snapshot üretir; tablo çekirdeği row/column schema+plan taşır; veri depolama provider üzerinden. WHERE yalnız TRUE satırı alır; yeni nullable hücreler TRUE/FALSE/UNKNOWN mantığı kullanır. Sıra garantisi yalnız ORDER BY ile; kararlı tie-break açık. | SQL benzeri yüzeye sahte uXBasic Boolean dönüşümü uygulanmaz; mevcut DICT/LIST sırası değiştirilmez. NULL yeni tablo yüzeyinde kalır. |
| N12 | Eski workloadlarda %5 medyan süre veya %5 kararlı RAM büyümesi inceleme kapısı; alt sınır kaynakta sıfır yeni heap/saat sorgusu hedefi ölçülür. | Bir performans vaadi değil; değişikliği değerlendirmek için somut öneri eşikleri. |
| N13 | Typed PTR fiziksel adres+eleman ölçeği; checked REF ayrı bounds/generation/lease modelidir. Legacy raw PTR+1 bayt olarak kalır. | Ölçekli pointerı güvenli REF sanmak veya eski raw adres davranışını sessiz değiştirmek engellenir. |
| N14 | Yeni tam eşleşen overload > güvenli promotion > açık dönüştürme gerektiren eşleşme; daraltma ve BYREF geçici otomatik seçilmez; eşit aday belirsizlik hatası. | Toplam 3/2/1 puanıyla tesadüfi seçimi önler; geçerli eski tek-aday çağrı korunur. |

Her N kararının örnek ve kabul koşulu ilgili dil/bellek/özellik kartındadır. Public yazım önerileri incelemeye hazırdır; uygulayıcı onları kendiliğinden geçmiş kullanıcı kararı saymaz veya farklı dil uydurmaz. Bu maddeler açık karar kapısıdır, uygulanmış özellik değildir.


## K11 / N15 — eski B kararı ve yeni elmas ayrıntısı

K11: V2 §11.12,16Ekim2026,S-555 gerçek çoklu kalıtım B kararıdır; kapsam durumsuz MIXINe daraltılmaz. N15: her base-path için ayrı durum kopyası, açık BASEVIEW/SUPER[Taban] path seçimi, sıralı kurulum/ters yıkım, base-viewdan kök DELETE ve belirsiz implicit cast reddi önerilir. [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] somut davranış/ABI/RAM/kabul standardıdır. Public ayrıntılar öneridir, B hedefinin kendisi eski kullanıcı kararıdır.


N07 tamamlaması: yeni kontratlar tüm profillerde varsayılan ON; OFF açık seçimdir ve build manifestinde görünür. Eski ASSERT ve bütün type/bounds/lifetime güvenlik kontrolleri korunur.


# BSS 1.0 — ortak davranış ve uyumluluk standardı

Bu, kullanıcının istediği birleşik sistem için hazırlanmış inceleme sürümüdür. Normatif kurallar hedef davranışı belirtir; bugünkü compiler'ın bunları gerçekleştirdiği iddia edilmez. Yeni sözdizimi/ABI seçimleri N kararlarıyla öneri olarak görünür. Mevcut davranış değişmeden genişletilir; bilinen sessiz yanlış sonuçların düzeltilmesi, aynı kapsamda eski yanlış sonucu sürdürme zorunluluğu doğurmaz.

## S01 — kaynak ve karar önceliği

En son doğrudan kullanıcı kararı > önceki açık kullanıcı kararı > sürümlü hedef sözleşmesi > tarihli mevcut kod/test kanıtı > AI önerisi. Çalışan kod hedefi kendiliğinden küçültmez; tasarım örneği de çalışan kod kanıtı olmaz. DeepSeek ve V2'nin ayrıntıları özellik kimliklerine bağlanır. Eski DD-024/DD-041 gibi yeniden kullanılmış kimlikler kaynak+sürüm+bölüm ile anılır. BSS özellik kimlikleri U001…U088 tekrar başka iş için kullanılmaz. Yeni sürüm eski kaydı silmez.

## S02 — kapsam ve birleşebilirlik

23 paradigmanın tamamı hedef kapsamındadır. Bilimsel/web gibi uygulama alanı ile klasik paradigma adının farklı sınıflandırılması kapsam iptaline gerekçe değildir. Her uygun gövde mevcut komut, fonksiyon, operatör ve veri yapısını kullanabilmelidir. İfadeler tipli değer; değer döndürmeyen işlemler içsel Unit üretir. Unit'in sayıya veya BOOLEAN'a sessiz dönüşümü yoktur; yeni genel kullanıcı tipi eklemek şart değildir. Bildirimlerin görünürlüğü lexical kapsamla belirlenir. Rutin bildirimi ile rutinin çalıştırılması farklıdır; nested routine için closure ve ömür sözleşmesi uygulanır. Veri olarak kod incelemek/üretmek runtime yürütme ile karışmaz; META'nın faz kuralları geçerlidir.

İşlev argümanları, işleç işlenenleri ve koleksiyon öğeleri soldan sağa, birer kez değerlendirilir. Mevcut kısa devre/koşullu dal davranışı korunur; seçilmeyen dalın yan etkisi oluşmaz. İşleç önceliği ve mevcut örtük dönüşümler uyum tabanından alınır; tasarım birleşti diye değiştirilemez. Yeniden sıralama ancak gözlenebilir sonuç/istisna/yan etki sırasının korunması kanıtlanırsa yapılır. Liste literalinde bir öğe başarısız olursa sonraki öğeler değerlendirilmez; kurulmuş geçiciler temizlenir.

## S03 — altı yürütme yolu ve sağlayıcılar

AST, MIR, MIR-x64, eski AST-x64, JS ve WASM ayrı kabul sütunlarıdır. Bunlara ek olarak host (Windows native / Node / browser / başka tanımlı runtime), sürüm ve yetenek profili kaydedilir. Bir sütunda açık ret, çalışan özellik kabulü değildir. Hedefin fiziksel ABI'si farklı olabilir; aynı özellik için değer, hata sınıfı, sıralı yan etkiler ve kaynak ömrü sözleşmesi aynı olmalıdır. Platforma özgü işlem yalnız ilan edilmiş sağlayıcısıyla çalışır. Host yeteneği yoksa mümkün olduğunca yürütme öncesi açık tanı; dinamik sağlayıcı kaybında açık runtime hatası verilir. Gizli fallback, numarayı daraltma veya yerel işlev çağrısını paralel worker gibi sunma yoktur.

Her U kartının test hedefleri önce doğal kapsamına göre ilan edilir: ortak dil semantiği için altı yol; yerel ABI/INLINE için açık hedef ve alternatif sağlayıcı; web işçisi için gerçekten Node/browser işçisi. Bir özellik “tam” ise ilan edilen hedef kümesinin tamamında gerçek olumlu davranış ve hata/temizlik ölçümü gerekir. Uygun olmayan hedef için doğru ret ayrıca ölçülür ve o hedefin çalışma açığı açık kalır. x86 gibi yürürlükten kaldırılmış kapsamlar yeni varsayımla geri getirilmez.

## S04 — bellek, sahiplik ve RAM standardı

Her değer türü için payload, hizalama, stride, ABI geçişi ve COPY/CLONE/RETAIN/DROP davranışı ayrı tanımlanır. Mevcut TypeABI/layout otoritesi kullanılır; evrensel 12/16 bayt nesne başlığı icat edilmez. Yeni başlık/descriptor sürümlenir ve eski dış ABI sessiz değiştirilmez. “Aynı dil davranışı” bütün hedeflerde aynı fiziksel adres veya byte uzunluğu demek değildir.

Bir kaynağın owner'ı, güçlü referansları ve borçlanmaları açıkça izlenir. BYREF bir alias'tır; kendiliğinden sahiplik taşımaz. RAW PTR adresi generation kanıtı değildir. Checked REF slot+generation/bounds/alan bilgisi taşır; her kullanımdan önce, kullanımın tamamını koruyan pin/lease ile doğrulanır. Aynı adrese yeni nesne yerleşmesi eski REF'i geçerli yapmaz. Nesil taşması güvenli yeniden kimliklendirme veya açık kapasite hatası gerektirir; eski kimlik tekrar canlı olmaz.

Paylaşılan nesneyi yalnız doğrulama anında kilitlemek yetmez; son kullanım bitene kadar erişim güvencesi sürer. Kilit/lease sahipliği göreve aktarılacaksa açık transfer politikası gerekir. FFI senkron borçlanması çağrı sonuna kadardır; pointerı saklayan callback/async ABI için açık retain/lease gerekir. DLL'in döndürdüğü bellek için hangi tarafın hangi allocator ile serbest bırakacağı sözleşmede yer alır. Ev sahibi bellek işaretçisi JS/WASM'a sayısal sahte adres olarak çevrilmez.

RAM raporu her özellik için şu ölçüleri taşır: kalıcı taban metadata, yaşayan nesne başına ek yük, geçici tepe, tutulan kaynak, sıra/buffer kapasitesi, kopya/boxing sayısı ve işlem sonunda kalan owner sayısı. Elde ölçüm yokken sabit MB veya “sıfır maliyet” iddia edilmez. İfade/guard gibi kapalı yeni özelliklerin eski programda yeni heap tahsisi, görev, saat sorgusu veya kullanıma orantılı sayaç üretmemesi kabul koşuludur. Bu hedef derlenmiş çıktı ve ölçümle doğrulanır.

## S05 — kaynak temizliği ve hata önceliği

Normal bitiş, BREAK, CONTINUE, EXIT, RETURN, THROW ve cancellation için aynı lexical çıkış planı oluşturulur. Yalnız terk edilen scope'lar temizlenir; CONTINUE tüm rutini temizlemez. İterator, dosya, subscription, kilit ve sahipli geçiciler edinmenin ters sırasıyla, tek kez bırakılır. Transfer edilmiş kaynak yeni owner'da kalır. Cleanup planı kontrol akışına indirilir; backend'in metadata'yı yok saymasına güvenilmez.

Yeni korumalı alanlarda birincil hata korunur; cleanup hatası ek hata olarak kaydedilir. Temizlikte hata oluştu diye diğer kaynakların bırakılması atlanmaz. Mevcut fatal/TRY davranışları topluca yeniden yorumlanmaz: eski runtime çağrıları mevcut sözleşmesiyle kalır, yeni yakalanabilir structured yollar sonuç/exception taşıyan adaptör kullanır. Hata sınıfını değiştiren her eski düzeltme migration kaydına ve davranış testine bağlanır. Process-fatal bellek bozulmasında güvenli cleanup garantisi verilmez.

Başarısız constructor, yalnız başarıyla kurulmuş taban ve alanları ters sırayla temizler; tamamlanmamış en türemiş destructor çağrılmaz. Nesne tam kurulmadan dışarıya yayınlanmaz. Destructor içindeki yetkili erişim ile dış alias erişimi ayrılır; dış alias DISPOSING/DEAD nesneyi okuyamaz. Mevcut DELETE NULL/double DELETE no-op kabulü korunur. Bu kural kaynakta zaten tamamlanmış sayılmaz.

## S06 — kontrol aktarımı ve sonuç

C01: BREAK döngüyü erken bitirir; o döngünün ELSE'i çalışmaz. CONTINUE sonraki iterasyona geçer. EXIT'in mevcut hedef kuralları ve EXIT SUB/FUNCTION davranışı korunur. Etiket varsa lexical bağlanır; yalnız ad eşitliği değil hedef yapı/scope kimliği kaydedilir. Biten döngü, kendi ELSE dalında tekrar transfer hedefi değildir; dışarıda yaşayan uygun hedef varsa ayrıca çözümlenir. RETURN her zaman içinde bulunulan fonksiyon/rutinin dönüşüdür; loop/PIPE sonucu yapılmaz.

C03: değer-WHILE hiç çalışmasa veya doğal bitse açık ELSE dalı sonuç üretir. Bütün normal dallarda sonuç zorunludur; örtük son ifade veya önceki iterasyon değeri yoktur. N01 yazımıyla BREAK VALUE ifade erken sonuç üretir ve ELSE'i atlar. Yeni N01 önerisinde YIELD ifade, en yakın değer bloğunu tamamlar. İç normal döngüdeki BREAK yanlışlıkla PIPE'a bağlanmaz. Hedefi belirsiz veya değer gerektiren hedefe değersiz transfer derleme hatasıdır. WHILE gövdesinde o WHILEı hedefleyen YIELD geçersizdir; erken sonuç BREAK VALUE ile verilir. İçte ayrı PIPEın YIELDı kendi bloğunu hedefleyebilir. YIELD adı yalnız yeni blok ifadesi deyim bağlamında tanınır; eski aynı adlı değişken/rutin korunur.

## S07 — zaman, limit ve performans

C02: varsayılan genel runtime 40.000 turla sınırlandırılmaz. Açık CLI/önişlemci limitleri kapsam, faz ve birimle taşınır. PP genişletme bütçesi runtime iterasyon/CPU süresi yerine kullanılamaz. Kaynak ve CLI aynı birim için üst sınır veriyorsa N08 önerisi min(geçerli sınırlar) politikasıdır; farklı birimler birbirini geçersiz kılmaz. Mevcut belgelenmiş precedence varsa uyum profili onu korur; bu yeni kaynak guardları için inceleme önerisidir.

MAX_ITER=N: gövde en çok N kez başlar; CONTINUE da bir gövde çalışmasıdır. MAX_SIZE öğe sayısıdır; iterasyon başındaki güncel kaynak büyüklüğüyle doğrulanır. MAX_MS monotonic geçen süredir; bir komutun/FFI çağrısının ortasında hard realtime kesme garantisi yoktur. Saat gözlem sıklığı, ölçülen en büyük gecikme ve cancellation noktaları bildirilir. N kez kontrol önerisi exact süre güvencesi gibi sunulmaz. Kapalı guardın sıcak yolda saat çağrısı yoktur.

Hız/bellek kabulü aynı compiler/host/iş yüküyle bağımsız baseline'a karşı yapılır. Sayı literali, dizi erişimi, nesne çağrısı, iterator, task, META ve web için ayrı workload gerekir. En az 7 tekrar/medyan ve dağılım; ısınma/derleme süresi ayrı; native worker için gerçek örtüşme ölçülür. N12 önerisi: eski tipik workloadlarda >%5 medyan yavaşlama veya >%5 kararlı RAM büyümesi inceleme kapısını açar; bu eşikler imkânsız mutlak söz değil, kabul değerlendirmesi önerisidir. Kullanıcının düşük maliyet hedefi ölçülür; sahte benchmark veya kapalı özellikte yeni işi gizleyen ortalama kullanılmaz.

## S08 — derleyici içi tek otorite

Tip/layout, provider yetenekleri, rutin imzası, lexical scope ve opcode sözleşmeleri tek yetkili kaynaktan türetilir. Mevcut registry/layout/canonical bridge yeniden kullanılacak; aynı görevi yapan üçüncü kayıt sistemi açılmayacak. Önerilen her alan için gerçek üretici ve tüketici kaydı gerekir. Typedef/etiket/descriptor adı bulunması uygulama kabulü değildir. Semantic MIR'den türetilen görünüm kaynağa/epoch'a bağlıdır; değişiklikte invalidation yapılır. Verify gerekli üretim/yürütme kapısında çalışır ve malformed modül yan etkiden önce reddedilir.

Typed META; kaynak → ortak PP → AST_TYPED/MIR snapshot → doğrulanan üretim/transaction → yeniden frontend şeklinde yürür. Çalışmış AST geriye dönük gizlice değiştirilmez. Cache anahtarı compiler/sözleşme sürümü, kaynak, import, type/provider ABI, hedef/profil, handler ve dependencies içerir. Yan etkili komutun etkisi manifestte yer alır. Cache hit çıktı dosyalarının ve gerekli yan etkilerin varlığını doğrular. Rollback yalnız compiler transactionını geri alır; dış dünyanın olmuş işlemlerini geri aldığı iddia edilmez.

## S09 — tanılar, görünürlük ve tamamlanma

Yeni tanı kodları mevcut ortak tanı şemasından tahsis edilir; bu tasarımın örnek adları çakışma denetimi yapılmadan yeni sabit olarak eklenmez. Tanı en az feature id, faz, hedef/host, kaynak aralığı ve hata nedenini taşır. Hatalı eski programı düzeltme amacıyla tanı değişiyorsa mapping yayımlanır. Uygun olmayan host için açık ret, test raporunda UNSUPPORTED olarak görünür ve olumlu özellik kabulüne eklenmez. Kayıp sağlayıcı sessiz 0/boş metin üretmez.

Bir özellik ancak olumlu değer/yan etki sonucu, sınır ve hata, bütün çıkışlarda temizlik, eşzamanlılık gerekiyorsa gerçek worker, eski korunacak örnekler ve RAM/hız kanıtları birlikte geçtiğinde ilan edilmiş kapsamda tamamlanır. Mevcut hata mesajı veya eski test beklentisi yanlışsa ölçüt değiştirme gerekçesi ve ham önceki sonuç korunur. İmalat raporu tasarım onayı, kayıt, lowering, runtime ve gerçek kabul aşamalarını ayrı tutar.


# BSS 1.0 — net uygulama planı ve teslim paketleri

Bu aşamalar bağımlılık gruplarıdır; yürürlükteki S-030 ve ardından artan açık ana S sırasının yerine geçen bağımsız bir takvim değildir. Yapılmış S kayıtları yeni paket adına tekrar açılmaz. Bir paketin bağımlı temel düzeltmesi gerekiyorsa ana S kaydının alt işi olarak açıklanır. Bir özelliğin tasarımını şimdi hazırlamak, o özelliğin imalatını sıranın önüne geçirmek değildir.

## Paket 0 — koruma tabanı ve tek gereksinim defteri

Çıktı: compiler33/runtime7 ve mevcut kaynak kimliği, seçili gerçek regresyonlar, bütün U kartları/karar/source eşlemesi, yeni tanı adlarının çakışma taraması, ilgili N kararlarının incelemesi. Eski corpus yürütülebilir durumda korunur. Yeni parser sözcüklerinin eski adlara etkisini ölçen bir uyum kümesi ayrılır. Bugün yapılan teslim bu paketin tasarım/dokümantasyon kısmıdır; bütün corpus tekrar koşuldu denmez.

Kabul: hiçbir 44 alan/35 komut ailesi/23 paradigma/26 V2 bölümünün eşlemesi boş değildir; bütün U kartları davranış, RAM/ömür, hata, uyum, kabul ve bağımlılık alanına sahiptir. Bu sayım tek başına semantik eksiksizlik kanıtı değildir; aile sözleşmeleri ve çapraz örnekler ayrıca incelenir. N kararları public uygulamaya alınmadan kayıtlanır.

## Paket 1 — S-030 gerçek kaynak ömrü ve görev temeli

Mevcut `uxb_runtime_task_v2.cpp`, sync, class heap ve STRING snapshot yolları kullanılır. STRING read-copy kilidinin son tüketime kadar ömür bağı; CLASS pin/generation ve alias; ctor rollback/dtor error cleanup; FFI pin/lease/callback; task cancel/join/hata gözlemi ve gerçek web worker alt dilimleri ayrı kabul edilir. Güncel S-030 panosunun A/B ve sağlayıcı sırası esas alınır. Yeni FOR AWAIT imalatı eski worker çekirdeğinin eksiklerini gizlemez.

S-030 panosundaki eski Paket1 A-3 `SLEEP`, A-4 `DATA/READ/RESTORE label`, ardından Paket2 `PALETTE/PAL` alt kuyruğu korunur. SLEEP gerçek OS/host beklemesi; DATA kaynak sıralı tablo ve conversion; PALETTE gerçek görüntü sağlayıcısıdır. AST-only veya boş işlem implementasyon tamamı sayılmaz. DATA/literal kodu ortak tip/ömür altyapısını yeniden kullanır.

Kabul: iki gerçek worker örtüşmesi, cancel tamamlanması, işin son kullanımıyla yarışan replace/delete, exception/cleanup ve FFI uzun çağrı; native/host hedefleri ayrı. Eski TASK döndüren fonksiyon aynı sonucu ve ömrü korur. S-030'un bütün ana kapanışı dar STRING kapanışıyla karıştırılmaz.

## Paket 2 — S-031 / S-034 / S-036 ve artan temel açıklar

Iterator create/next/close ABI'si ItemType/TypeRef ile tanımlanır. Bu, generic public grammar çıkmadan da somut tipli iterator oluşturmayı sağlar; aynı ABI daha sonra generic somutlaştırmayı tüketir. Genelleştirilmiş foreach mevcut özel kaynak lowering'lerinin önüne yanlışlıkla geçmez. MIR type/operand/metadata/verify/import sözleşmeleri ortak otoriteye bağlanır; bellek boyutu/kopya/layout tüketicileri birleştirilir. Sonraki açık S kayıtları yetkili sırayla ilerler.

Kabul: kullanıcı iteratoru, boş/normal/break/error/cancel yollarında Close tek1; malformed MIR bütün gerekli kapılarda yan etkiden önce ret; SIZEOF/stride/array copy gerçek değer oracleları; mevcut EACH ifade listesi ve DICT key/value davranışı korunur.

## Paket 3 — tür, sayı, dizi, OOP ve kütüphane kalanları

Bu grup ilgili artan S kayıtlarına göre işlenir: TUR16 raw radix/unsigned dönüşüm dar yardımcıları, JS I64/U64 BigInt ve WASM i64, F80 gerçek taşıma, managed TYPE[]/BYVAL/RETURN; PTR TO ve checked REF; ortak overload/override yön imzası, nested layout; LIBTYPE v2 schema ve gerçek hedef sağlayıcıları. Mevcut RATIONAL MIR provider, TypeABI, ctor normalizasyonu, DELETE ve native ABI yeniden yazılmaz.

S-551 koleksiyon sabitleri, metin yardımcıları/regex/STRINGX, CALL(API)/DLL dağıtım ve ABI hedefleri kendi eski kayıtlarıyla kapanır. Doğal COMPLEX/MATRIX/POLYNOMIAL/TENSOR vb. tipler için DLL çağrısının varlığı değil, DIM+işleç+copy/drop+ABI kabulü gerekir. ACTOR ve çoklu bileşim gibi güçlü OOP hedefleri korunur; yalnız profil adı tamamlanma sayılmaz.

Kabul: 2^53±1 ve U64 uçları, signedness, F80 mantissa/array roundtrip; same-address generation, owner cleanup; klasik ve yeni overload; her providerda gerçek olumlu kütüphane tipi programı. Yanlış eski ret beklentileri gerekçeyle güncellenir; ilk ham çıktı saklanır.

## Paket 4 — tek PP, MIR ve programlanabilir META

MIR/PP'nin yapılmış kısımları korunur. İleri META M0–M10 için komut şeması+MetaSession+typed snapshot+QUERY; gerçek generator registry/source/unit/artifact; dependency/cache/invalidation; doğrulanan AST/MIR transaction/pass; test/target comparison ve bootstrap aşamaları uygulanır. Hepsi tek seferde değil, M kapılarıyla kanıtlanır. Derleyici içi QUERY ile runtime TABLE sorgusu ayrı faz/nesne/tanıya sahiptir.

Kabul: yalnız REM satırlarının yutulması değil, kaynak/artefakt üretimi ve compiler tüketimi; cache hit/cold eşdeğerliği; değişen ABI/profilde invalidation; başarısız patch rollback; yan etki manifesti ve tekrar üretilebilirlik. PP genişletme limiti runtime limiti olarak kullanılamaz.

## Paket 5 — yeni dilin ortak tip ve kontrol zemini

Option/Result tagged union ve sürümlü layout; kısıt/associated operation TypeRef zemini; tipli iterator bağlaması; block expression sonucu/lexical target/cleanup CFG; değer-WHILE ve ELSE LET; MATCH exhaustiveness. Rutin RETURN ve BREAK/ELSE son kararları korunur. Generic sınıfın public yazımı ile tip-parametre altyapısı farklı teslim dilimleridir; gerekli altyapı bu pakette hazır olur.

Kabul: Some/None/Ok/Err bütün durumlar, unknown/closed variant, hatalı kapsama, normal/boş/erken WHILE sonuçları, nested loop/PIPE transferleri, eski adlar, cleanup trace. Bir backendde yanlış 0/Unit dönüşü olmaz. Sonuç tokenı N01 inceleme kararıyla dondurulur.

## Paket 6 — generic, lambda ve stream

Generic binder/kısıt/body-check, provider şeması ve somutlaştırma; önce doğru referans implementasyonu, ardından mono/erasure/hybrid hedef stratejileri. Typed capture environment ve borrow/transfer analizi; MAP/FILTER/TAKE/SKIP lazy planı, REDUCE terminali, snapshot/replay ve buffer/owner yaşamı. C# benzeri görünüm kullandığı için runtime davranışının otomatik aynı olduğu varsayılmaz.

Kabul: kısıtsız ve kısıtlı generic, recursive specialization/cache/cycle, heap/BYREF closure kaçışı, boş/init REDUCE, TAKE0 ve yan etki sırası, bir kez Close; binary büyümesi/boxing/RAM ve pipeline performansı ölçülür. Genel generic tamamlanmadan generic iteratorun her public kullanımını destekliyor denmez.

## Paket 7 — FOR AWAIT ve güçlü görev kapsamları

Explicit yeni owner scope, mevcut TASKGROUP adaptörü, nesne sahipliğinin açık aktarımı, supervisor/fail-fast/collect hata toplama ve iptal; nested grup cycle analizi, completion ordering ve hata görünürlüğü. Mevcut TASKGROUP.ADD(TASK) ABI'sine TASKGROUP parametresi sessiz eklenmez. Mevcut fatal JOIN yerine yeni sonuç taşıyan adaptör gerekiyorsa yeni yüzey/sürüm üzerinden yapılır.

Kabul: break/return/throw/cancel ve sibling hatası sırasında join+cleanup; tamamlanma sırası/oracle önceden seçilir; iptal edilmeyen dış çağrı ve gözlenmeyen hata; eski EVENT/THREAD/PARALEL/TRIGGER davranışı bozulmaz. Native ve gerçek web worker ayrı kanıtlanır; tek doğru TASK sonucu eşzamanlılık kanıtı sayılmaz.

## Paket 8 — PIPE, kontrat, tablo, reaktif ve etki birleşimi

Adlandırılmış PIPE korunur; anonim değer bloğu, lexical INPUT/sonuç ve iç içe izinler N01 üzerinden eklenir. Saf REQUIRES/ENSURES/INVARIANT ve OLD; schema bağlı TABLE sorgu planı ve provider; bounded observable+subscription ömrü; local effect inference/public declaration/host capability bağlaması. Reaktif/etki hedefleri geciktirilirse kartları listede kalır; son iki paradigma silinmez.

Kabul: tek birleşik programda OOP+generic+stream+task+PIPE+kontrat+query; reaktif doluluk/unsubscribe/error; effect call-graph/callback ve eksik host erken tanı. Debug/release aynı program işi yan etkilerine sahiptir. Query sıralama/gruplama ve OLD snapshot oracles bağımsızdır. Geçersiz kaynakların diagnostic/cleanup davranışı da bütün uygun hedeflerde ölçülür.

## Her paketin teslim dosyaları ve kapanış kapısı

Kaynak değişikliği, hangi U/S/G/N kaydını kapattığı; gerçek modül çağrı yolu; compiler/runtime/host kimliği; olumlu/negatif/cleanup/uyum/RAM-hız kayıtları; güncellenmiş V2 kaynak şablonları ve kaynak izi; açık kalan alt kapsamlar birlikte teslim edilir. İmalat ilerlemesi kaynak→semantik→runtime→ölçüm diye ayrı görünür. Yalnız bir test paketi yeşil diye 23 paradigmanın tamamı veya S-030 bütünü kapanmaz.

İlk imalat emri somuttur: güncel S-030 panosunda gerçekten ilk açık alt işi belirle; karttaki mevcut yolları kullan; önce önceki davranışın oracleını kaydet; sonra tek dar kökü tüm gerekli sağlayıcılarıyla düzelt. Bu sözleşmeyi uygulama bahanesiyle compiler'ı baştan yazma veya eski kullanıcı programlarını yeni syntaxa zorla taşıma.


# Birleşik dil davranış sözleşmesi — dil alt taslağı

Tarih: 4 Kasım 2026. Bu belge uygulama veya kullanıcı onayı iddiası değildir. Mevcut kod ve kaynak kararlarından türetilen somut tasarım önerisidir. Compiler, kasa veya koordinasyon dosyaları değiştirilmedi.

## 1. Karar önceliği ve izlenebilirlik

**K:** Önceden açık kullanıcı kararı. **M:** Canlı kodda mevcut davranış. **N:** Bu birleşik tasarımın gerekçeli yeni önerisi; imalattan önce ana sözleşmedeki karar kapısıyla eşleştirilir. DeepSeek metnindeki kesin/onay simgesi tek başına yeni yetki değildir.

- K-C01: BREAK döngüyü erken bitirir; ELSE çalışmaz.
- K-C02: Normal runtime kendiliğinden 40.000 tura bağlanmaz. CLI/önişlemci yoluyla verilen açık limit, tanımlı faz ve birimde uygulanır. Önişlemci EXPANDLIMIT runtime adım sayacı değildir.
- K-C03: Değer üreten WHILE'ın bütün normal ve boş bitiş yollarında açık ELSE sonucu zorunludur; RETURN fonksiyon dönüşü anlamını korur.
- K-LIT: 15 Ekim S-550/S-551 kararı: etiketli RESTORE ve hedef tipi bilinen yerde (), [], {} ile dizi/LIST/DICT/SET yükleme.
- K-COMP: Dil yüzeyleri iç içe birleşebilmeli; bunu bağlam/type/ömür kurallarıyla gerçek yürütmeye çevirmek gerekir. Geçersiz kaçışı kabul ederek birleşebilirlik sağlanmaz.
- DN01: Yeni değer bloklarında sonucu `YIELD ifade` tamamlasın. YIELD yalnız yeni ifade bloğunda contextual deyimdir; global reserved kelime olmaz. Eski YIELD değişken/yordam adları korunur. Değer-WHILE erken sonucu `BREAK VALUE ifade`; normal sonucu ELSE içindeki YIELD verir. Bu yazım kaynakta kesinleşmiş değildir, öneridir.

Her kuralın kabul kaydı kaynak kimliği + bölüm/satır + compiler/runtime/host hash + program + bağımsız beklenen sonuç taşır. Bir komutun registry/lexer girdisi, davranış kabulü yerine geçmez.

## 2. Ortak değerlendirme ve bağlam standardı — DN02

Bir ifade; değer tipi, yan etki kümesi, ömür ve kaynak konumu taşır. Deyim; normal/transfer/hata/cancel çıkışlarıyla temsil edilir. Yeni expression-block, sıradan deyimleri ve yerel tanımları kapsar; normal tamamlanmada tek bir YIELD sonucu ister. Çıktı vermeyen PRINT/atama/DECLARE kendiliğinden sayısal değer üretmez. VARIANT/ANY'a sessiz yükseltme yapılmaz.

İfadelerin çağrı argümanları ve yeni literal öğeleri soldan sağa, tam bir kez değerlendirilir. Kısa devrede seçilmeyen dal çalışmaz. Lvalue adresi önce bir kez hesaplanır, RHS bir kez hesaplanır, hedef tipine dönüşüm bir kez uygulanır ve tek store yapılır. Mevcut kullanıcıca gözlenebilir değerlendirme sırası değiştirilmez; eski bir yolun ters sırası kusursa düzeltme ayrı ölçümle kaydedilir.

Bağlam yığını yordam, lambda, döngü, expression-block, TRY/FINALLY, görev ownerı ve hedef yeteneğini birlikte taşır. Yalnız tek enum veya aynı scope_id eşitliği yeterli değildir. BREAK ve CONTINUE lexical hedefe; RETURN en yakın yordam/lambda sınırına; YIELD en yakın yeni değer bloğuna bağlanır. WHILE sonucunu hedefleyen YIELD yalnız onun ELSE dalında geçerlidir; WHILE gövdesindeki erken değer çıkışı BREAK VALUE ile yapılır. İç döngünün BREAK'i dış PIPE'ı yanlışlıkla bitirmez.

RAM: Yerel geçiciler liveness analizine göre stack/SSA depoda; kaçan closure/env gibi ömür uzatan yapı gerçek owner deposunda. Her expression-block için koşulsuz heap nesnesi veya pipe_execute çağrısı üretmek yasak tasarım tercihidir: önce normal CFG/phi indirmesi seçilir. Araç bunun değişen tahsis sayısı ve tepe byte maliyetini raporlar.

Kabul: İç içe FUNCTION çağrısı, PIPE, IF, TRY ve döngü birleşimi; yan etkili iki argümanın sıra sayacı; kısa devre; dış isim gölgelemesi; hata sırasında seçilmeyen dalın çalışmaması; istemeden heap tahsisi eklenmemesi.

## 3. Klasik ve değer döngüleri

M: Klasik WHILE `DO_STMT`/`WHILE_WEND` olarak parser_stmt_flow.fbs:309–326 içinde vardır. CONTINUE hedef denetimi parser_stmt_dispatch.fbs:47–57 içinde FOR/DO/WHILE atalarını izler. Bunlar yeni yazımla tekrar yazılmaz.

DN01 hedef yazımı (bugün çalışan kod iddiası değildir):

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
' Beklenen: 20; ELSE çalışmaz
```

| Çıkış | ELSE | Değer durumu | Temizlik |
|---|---|---|---|
| Koşul ilk değerlendirmede false | Bir kez | ELSE YIELD zorunlu | Açılmış kaynaklar kapanır |
| Koşul iterasyonlardan sonra false | Bir kez | ELSE YIELD zorunlu | Açılmış kaynaklar kapanır |
| BREAK VALUE v | Çalışmaz | v bir kez değerlendirilir | Iterator/lock/FINALLY temizliği korunur |
| CONTINUE | Henüz çalışmaz | Döngü devam eder | Mevcut iterasyonun yerelleri temizlenir |
| RETURN v | Çalışmaz | Fonksiyon döner, blok sonucu beklenmez | Bütün çıkılan kapsamlar temizlenir |
| THROW / cancel | Çalışmaz | Değer üretilmez | Hata/iptal temizliği çalışır |
| EXIT | Çalışmaz | Yeni değer bloğunda sonuçsuz normal tamamlanma yasak | Mevcut EXIT anlamı korunur |

DN03: Değer-WHILE içinde sonuçsuz BREAK/EXIT, dış fonksiyona RETURN/THROW değilse statik `UXB_VALUE_PATH_MISSING` tanısı versin. Sıradan döngüde eski BREAK/EXIT anlamı değişmez. Loop RETURN veya son ifade ile sessiz sonuç üretmez. ELSE içinde bitmiş döngü hedef listesinden çıkarılır. Dış döngü varsa ona açık etiketli aktarım için hedef bağlama mümkün olmalı; ELSE içindeki bütün BREAK/CONTINUE ifadelerini bağlamdan bağımsız yasaklamak yerine geçerli lexical hedef aranır. Bu dış-hedef seçimi DN03 önerisidir; önceki DeepSeek genel yasağıyla çakıştığı için öneri olarak kaydedilir.

Tip sonucu: Her BREAK VALUE ve normal YIELD yolu açık hedef tipine mevcut güvenli atama kurallarıyla uymalıdır. Hedef tip biliniyorsa ona göre denetlenir; bilinmiyorsa tek deterministik ortak tip bulunur. I32 ve STRING karışımı otomatik ANY/VARIANT olmaz; `UXB_VALUE_TYPE_MISMATCH` verir. Değer eksik ELSE dalı `UXB_VALUE_PATH_MISSING`; yersiz YIELD `UXB_YIELD_OUTSIDE_VALUE_BLOCK`.

DN04 etiket yüzeyi önerisi: `BREAK etiket VALUE ifade`, `BREAK VALUE ifade`, `BREAK etiket`, `CONTINUE etiket`; VALUE contextual ayraçtır, tek bir adın etiket mi değişken değeri mi olduğu tahmin edilmez. FOR VALUE eklenmez. Mevcut NEXT/LOOP/WEND kapanışları korunur.

RAM: Döngü sonucu tek phi/typed slot; sayaca/guard'a gerek yoksa yeni heap veya gizli liste tahsisi yok. ELSE sonucu bir kez hesaplanır. Kabul: sıfır tur, bir/doğal bitiş, erken değer, üç düzey etiket, FINALLY+lock, sonuç tip hatası, dış RETURN ve bütün altı motor.

## 4. FOR EACH, DO EACH ve genel iterator

K/M: Virgüllü ifade listesinde FOR EACH bütün ifadeleri girişte bir kez hesaplar; DO EACH her ifadeyi sırası geldiğinde hesaplar. FOR için `10,15,30`, DO için gövdede a=100 sonrası `10,105,120` eski kabul örnekleri korunur. Snapshot sözcüğü otomatik derin clone anlamına gelmez.

DN05: Kaynak descriptorı element_type, size/rank/stride, owner ref, mutation epoch ve iterator capability taşır. Var olan `src/common/iterator_contract.fbs:4–14` ITER_CREATE/NEXT/CLOSE sözleşmesi genişletilir. Provider yoksa açık capability reddi; metot isimlerinin varlığı fallback değildir. Generic IIterator<T>, bu ortak descriptor üstüne tipli bağlama olur; aynı protokolün ikinci bağımsız engine'i oluşturulmaz.

- `Next`: item/end/error ayırır; Current yalnız başarılı Next sonrasında ve sonraki Next/Close'a kadar geçerlidir.
- Normal bitiş, BREAK, RETURN, THROW ve cancelda Close tam bir kez çağrılır. Close idempotent lifecycle koşuluna sahip olmalıdır.
- Birincil hata varken Close da hata verirse birincil hata korunur, cleanup hatası ek tanı zincirine eklenir. Normal çıkışta Close hatası birincil olur. Sessiz yutma yok.
- Snapshot koleksiyon eleman slotlarını sabitler; referans elemanların nesnelerini otomatik deep-clone etmez. Kaynak yapı değişiminden bağımsız iterasyon; nesne içi mutasyon mevcut referans anlamını korur. Derin kopya yalnız açık CLONE sağlayıcısıyla.
- Canlı iteratörde kaynağın mutation yeteneği provider sözleşmesiyle ilan edilir. Desteklenmeyen invalidation tam erişimde `UXB_ITER_INVALIDATED` hatasıdır; stale pointer kullanılmaz.

RAM: Snapshot n eleman için O(n*element_stride) ve sahiplik tutmaları; live iterator O(1) cursor/owner metadata, kaynağın kendi verisi hariç. İsim mevcut snapshotı bedava yapmaz. Kaynak ömrü tüketim ve Close tamamlanana kadar tutulur. `CHAIN`/`ZIP` genel protokol üstünde sağlayıcıdır. DN05 ZIP önerisi: varsayılan en kısa kaynağın sonunda biter; STRICT isteğinde uzunluk farkı hata. Üç sağlayıcının birincisi hata verirse açılmış diğerleri ters sırada kapanır.

Kabul: Boş kaynak, mutasyonlu LIST/DICT/SET, STRING kod noktası, array lower bound, özel iterator, Close error+body error, task cancel, CHAIN partial-open failure ve ZIP unequal/STRICT. Eski non-generic IIterator adını kaldırma; tipli kullanım eklendiğinde migration uyarısı gerekir.

## 5. OPTION / RESULT ve MATCH

Kapsam: DeepSeek DD-009–011, DD-024, DD-028–029; ürün hedefi. Mevcut genel parser/semantic desteği tamamlanmış değildir.

DN06: OPTION OF T = Some(T)|None, RESULT OF T,E = Ok(T)|Err(E). Tag closed finite variant kümesindedir. Payload T/E tipi aynı somutlaştırmada sabittir; None/Err sessiz default T değildir. Beklenen dönüş tipi olmadan belirsiz None/Err yapıcısı açık tip ister. Paket içinde checked access, MATCH, WHILE LET ve UnwrapOr tanımlanır; doğrudan payload erişimi guard olmadan ret.

Önerilen örnek:

```basic
DIM r AS RESULT OF I32, STRING = Ok(12)
MATCH r
    CASE Ok(v) THEN PRINT v
    CASE Err(e) THEN PRINT e
END MATCH
```

MATCH scrutinee bir kez hesaplanır. Kol değişkenleri yalnız kendi kolunda görünür. Guard false sonraki kola devam eder. Bir guardlı kol, bütün bir varyantı kapsıyor sayılmaz. Some/None ve Ok/Err kümesi T'nin sonsuz değerlerine rağmen sonludur; exhaustive denetim payloadın her değerini saymak değildir. Yeni variants metadata yalnız kapalı sum-type sağlayıcısında anlamlıdır. RATIONAL bir recordsa ona sahte Some/None variant eklenmez.

DN07: MATCH içinde sabit desen, aralık ve constructor desenleri ortak pattern node olabilir; SELECT CASE eski sabit/aralık yolu olarak değişmeden kalır. DeepSeek'in MATCH CASE 1 mutlak yasağı ürün hedefini gereksiz daraltır; birleşik tasarım için bu yasağı taşımamayı öneriyoruz. Kullanıcı kararı değil, DN07 seçimidir. Erişilemez kol uyarısı; eksik kapalı varyant derleme hatası; açık tipte ELSE zorunlu. Desen kolu tipi ve sonuçlu MATCH YIELD yolları değer bloğu standardına uyar.

WHILE LET: başarılı payload yalnız gövdede; başarısız payload yalnız ELSE LETte; WEND sonrasında ikisi görünmez. RESULT için Err kolu, Option için None/ELSE kolu açık olmalıdır. RETURN daima en yakın fonksiyona döner. İç içe dış hedef kuralları bölüm 3 ile aynı.

RAM/ABI: tag + max(payload boyutu) + padding; offset/align/stride ortak layout registryden gelir. `tag:u8` tek başına toplam boyut değildir. İnisyalize olmayan payload kopyalanmaz/destroy edilmez. Aktif varyantın nested managed alanları copy/drop alır. Döngü başına zorunlu heap allocation yok; kaçan payload mevcut owner sözleşmesiyle taşınır. UnwrapOr varsayılanın eager mı lazy mı olduğu DN06 önerisinde eager argüman değerlendirme; lazy alternatif ayrı thunk API olmalı.

Kabul: iki alternatif, nested Option<Result>, guardlı eksik kol, once-evaluation, T=I64/STRING/CLASS/managed LIBTYPE, inactive payload cleanup yok, Unknown variant schema ret, altı motor ve host gereksinimi. Tanılar: `UXB_MATCH_NOT_EXHAUSTIVE`, `UXB_MATCH_UNREACHABLE_CASE`, `UXB_UNWRAP_UNCHECKED`, `UXB_PATTERN_TYPE_MISMATCH` önerilen sabit aileler.

## 6. Generic, WHERE ve LIBTYPE

K: Son DeepSeek revizyonunda kısıtsız generic için WHERE zorunlu değil; FOR VALUE geri eklenmez. Genel generic imalatı henüz yok. Mevcut RATIONAL descriptorı generic kod üretiminin kanıtı değildir.

DN08 önerilen yazım:

```basic
CLASS Kuyruk<T>
END CLASS
FUNCTION Buyuk<T>(a AS T, b AS T) AS T WHERE T: IComparable
    IF a > b THEN RETURN a
    RETURN b
END FUNCTION
```

Yukarıdaki tek yüzey önerisidir; DeepSeek CLASS sonrası WHERE kullanımı korunacak grammar varyantıyla aynı AST constraint listesine bağlanır. Kısıt bildirilmeyen T üzerinde yalnız bütün Tler için geçerli kopya/ömür işlemleri yapılır. +, karşılaştırma, Hash veya Clone kullanmak bunlara ait açık yetenek gerektirir. Gizli ANY/dynamic dispatch ile gövde hatası runtimea ertelenmez.

Somutlaştırma anahtarı: canonical generic-id + sıralı argüman type-idleri + ABI/sürüm + hedef + seçilen strateji. Aynı örnek bir kez üretilir; recursive generic instantiation döngüsü/derinliği compile-time bütçesiyle açık tanı verir. Runtime recursion bütçesiyle birleştirilmez. Constraint satisfaction önce, codegen sonra. Aynı ad+sadece dönüş tipi farkı overload ayrımı değildir.

DN09: Doğruluk için önce value/reference/managed-copy ABI tamamlanır; varsayılan strateji kayıtlı hedef politikasıyla deterministik seçilir. Mono değer tipi, erasure başvuru tipi uygun adaydır; ABI/boxing gerekliliği ve benchmark sonucu bu seçimin gerekçesine yazılır. `%%GENERIC_MODE` varsa dosya/modül kapsamı açık olmalı; INCLUDE ile bütün proje sessizce değişmez; uygunsuz strateji explicit ret alır. Genel hibrit optimizasyon ürün hedefinden çıkarılmaz, doğruluğun önüne alınmaz.

INumeric bütün tiplerde MOD ve ** zorunlu sayılmamalıdır. DN08 yetenekleri küçük capability kümelerine böler (Add/Sub/Mul/Div/Integral/Compare gibi semantik gruplar; kullanıcıya sunulan nihai adlar karar kapısındadır). Tamsayı / işleminin sonuç tipi, overflow ve divide-zero mevcut tip standardını izler. Genel constraint adları runtime library adlarıyla çakışmaz.

LIBTYPE yeni şema sürümünde parametrik fields, constraints, layout resolver, capability/target provider, constructor/copy/drop ve variant closedness taşır. v1 descriptor string boyut formülünü size=0/align=1e sessiz düşürmez; yanlış alan türü ret. v1 sabit RATIONAL descriptor yükleyicisi çalışır kalır. Provider export adı, gerçek aktif sağlayıcı kabulü değildir. Kabul değeri actual target programıyla kanıtlanır.

RAM: Mono kod boyutu ve compile tepe RAM; erasure boxing/indirection ve call maliyeti ölçülür. Cache kaynak/type/provider revisionında invalid edilir; eski ABI ile yeni sağlayıcı karışmaz. ABI boyutları `type_abi.fbs:21–51` ortak tablosundan ve user layout sisteminden gelir. F80 payload10 align16 stride16 korunur; F80 değerini Double gibi taşımak hedef değildir. RATIONAL dahil managed generic payloadın bitcopy güvenli olup olmadığı layout+provider tarafından doğrulanır.

Kabul: aynı örneğin tekrar kullanımında bir üretim; farklı target/provider version ayrı üretim; kısıtsız geçerli gövde; eksik Compare reddi; F80/STRING/CLASS/LIBTYPE eleman dizisi; generic recursive iç içe bağımlılık; compile bütçesi ve binary/code-size raporu; hiçbir mevcut nominal tipe sessiz yeniden anlam verme yok.

## 7. Lambda, closure ve akışlar

DN10: `x => ifade`, `(a,b) => ifade`, `x => BEGIN ... END` önerilen yüzeyleri ortak FUNCTION/LAMBDA ownerına bağlanır. Closure oluşturulurken capturelar soldan sağa bir kez yapılır. Varsayılan BYVAL capture, mevcut tipin copy semantiğidir; referans nesneyi deep clone etmez. Dış değişken ataması BYREF ister; capture edilen nesnenin iç mutasyonu ayrı etki/borrow sözleşmesidir. BYSHARED yalnız gerçek paylaşılabilir owner ve senkronizasyon yeteneğiyle task sınırını geçebilir.

BYREF capture scope dışına kaçarsa güvenli biçimde pin/owner ömrü kanıtlanır; kanıt yoksa `UXB_CAPTURE_ESCAPES_SCOPE` derleme hatası. Stack adresini heap closureda tutmak yasaktır. Fonksiyon işaretçisi closure değildir: env+call adapter birlikte taşınır. Eski CODEPTR/FFI fonksiyon pointer ABIları değiştirilmez; callback adapterı ayrı.

DN11: Stream source ve op chain lazydir. MAP/FILTER/TAKE/SKIP yeni plan düğümü üretir; REDUCE terminal consumerdır ve accumulator sonucu döndürür. TO LIST/ARRAY/SET de terminal tüketimdir. Bu ayrım, DeepSeek'in her işlem STREAM döner cümlesini düzeltir. Kaynak ve capture ownerları tüketim/Close bitene kadar tutulur. Yeni STREAM varsayılan tek tüketimlidir; açık snapshot/replay nesnesi bağımsız cursorlar sunar ve capability type/provider metadatada ilan edilir; ikinci tüketim gizli yeniden fetch yapmaz, `UXB_STREAM_CONSUMED` verir. Tekrar gezilebilir kaynak explicit fresh iterator verir.

DN11 varsayılan live-source olduğunda her nextte provider epoch denetimi; desteklenmeyen mutasyonda invalidation hatası. `.SNAPSHOT()` eleman-slot görünümünü tüketimden önce sabitler; kaynak mutation epochu ile snapshot-id ayrı alanlardır. Snapshot oluşturulunca kaynağın generationını sahte artırmak kaynak yaşam kontrolü yerine geçmez.

Kod örneği (hedef):

```basic
DIM sonuc AS LIST
sonuc = liste.SNAPSHOT().MAP(x => x * 2).FILTER(x => x > 10).TO LIST
```

Hata lambdanın çalıştığı tüketim noktasında kaynak konumuyla yayılır. İteratörler kapanır; kısmi terminal sonuç dışarıya yayınlanmaz. İptal, devam eden consumerı durdurup cleanup çalıştırır. FILTER true demek yeni kopya değil; eleman sahipliği aynı descriptor standardındadır.

RAM: k işlem için O(k) plan/env, streaming consumerda O(1) geçici+state; snapshot O(n*stride); TO LIST/ARRAY O(n*stride) gerçek çıktı. FILTER/TAKE için eager geçici koleksiyon oluşturmak semantik olarak gerekmedikçe optimizasyon hedefiyle yasaktır. Sıra korunur; paralel map ayrı açık politika olmadan eleman sırasını veya yan etkileri değiştiremez. Sonsuz kaynağın REDUCE/TO LIST tüketimi sonlanmayabilir; guard/cancel açık araçtır, gizli 40.000 sınırı yoktur.

Kabul: closure BYVAL/BYREF farkı, escaping stack ret, captures+exception cleanup, MAP yan etki zamanlaması, FILTER sıra, TAKE upstream Close, ikinci tüketim, live mutation, snapshot ayrı owner, sonsuz kaynak cancel, REDUCE scalar sonuç ve peak RAM ölçümü.

## 8. PIPE birleşimi

M: Adlandırılmış `PIPE ... END PIPE` parser_stmt_event_pipe.fbs:266 içinde ParseNamedSlotHeader ile mevcut; onu anonim blokla yeniden anlamlandırma. Eski pipe/slot/trigger görev ilişkisi korunur.

DN12: Yeni anonim `sonuc = PIPE girdi ... END PIPE`, yalnız ifade bağlamında giriş değerini bir kez hesaplar. INPUT contextual yerel değerdir; kullanıcıya ait dış INPUT adı veya klasik INPUT deyimiyle global isim çakışması yaratmaz. OUTPUT için gizli sonuç, RETURN ve son ifade üçlüsü yerine DN01 YIELD tek kesin çıkış önerisidir. İç gövde normal DIM/IF/döngü/TRY/rutin çağrılarını, geçerli yerel bildirimleri ve iç PIPEı kapsar. Eski modül/rutin bildirimi nerede yasaksa sırf PIPE içinde diye yanlış scope'a taşınmaz; iç işlev closure kuralına bağlıdır.

```basic
DIM sonuc AS I32
sonuc = PIPE 7
    DIM y AS I32 = INPUT * 2
    IF y > 10 THEN
        YIELD y + 1
    ELSE
        YIELD 0
    END IF
END PIPE
' Beklenen: 15
```

YIELD PIPE'ın sonucunu verir. PIPE içindeki RETURN enclosing fonksiyonu bitirir. İç FORdaki BREAK iç FORu bitirir; PIPE sonucunu belirsiz biçimde vermez. Erken PIPE sonucu için YIELD kullanılır. DN12 bu nedenle PIPE için BREAK VALUE çok anlamlılığını taşımaz; değer-WHILE BREAK VALUE kuralı ayrı kalır.

RAM/indirme: Normal CFG+typed sonucu kullan; her pipe için heap pipeline nesnesi zorunlu değildir. Gerçek lazy stream içinde kullanılırsa stream op policy devreye girer. Kabul: iç içe pipe, named PIPE çağrısı, gövde içinde bütün geçerli deyim aileleri, nested return/break, INPUT isim gölgelemesi, actual old tasks ve exception cleanup. “Her şey birleşir” kabulü için 23 paradigma × bağlam/yetenek matrisi gerekir; tek örnek genel kanıt sayılmaz.

## 9. Kontrat standardı

K: REQUIRES/ENSURES/INVARIANT kapsamı DeepSeek içindeki kullanıcı kabulüyle hedefte kalır. DN13 davranış ayrıntısı: REQUIRES callee girişinde argüman bağlandıktan sonra, gövde başlamadan; ENSURES başarılı dönüş sonucu hesaplandıktan ve normal yerel cleanup planı tamamlandıktan sonra, caller sonucu almadan denetlenir. THROW/cancel yolları ENSURES normal-sonuç koşulu değildir. Exception postcondition farklı açık özellik olmadan varsayılmaz.

INVARIANT yalnız tam kurulmuş nesnede public boundary giriş/çıkışında ve en türemiş constructor başarıyla bittikten sonra denetlenir. Kısmen kurulmuş nesnede sanal invariant çağrısı yapılmaz. Destructor sırasında nesne tekrar normal kullanım nesnesi sayılmaz. Private helper'ın geçici ara durumunu her alan atamasında invariantla kesme. Virtual dispatchte override ön koşulu güçlendirilemez; son koşul zayıflatılamaz; aynı sözleşme node identitysiyle değerlendirilir.

DN13: Kontrat ifadeleri saf/yan etkisiz olmalıdır: I/O, global yazma, mutating call, task spawn, rastgele değer üretimi ret. BOOL sonuç zorunludur. Sonsuz saf hesap da mümkün olduğundan ayrı açık kontrat değerlendirme bütçesi tanımlanır; bütçe hatası sessiz atlama olmaz. `OLD(expr)` method entryde bir kez alınan değer anlık görüntüsüdür; referans nesnenin bütün grafını kendiliğinden deep clone etmez. Gerekli alan değerleri tipli copy semantiğiyle tutulur. RESULT yalnız ENSURES içinde bağlanır.

Hedef örnek:

```basic
METHOD Cek(miktar AS I32) AS BOOLEAN
    REQUIRES miktar > 0
    ENSURES RESULT = (OLD(bakiye) >= miktar)
    ENSURES bakiye = IFF(RESULT, OLD(bakiye) - miktar, OLD(bakiye))
    IF bakiye < miktar THEN RETURN FALSE
    bakiye -= miktar
    RETURN TRUE
END METHOD
```

İ32 aralık/taşma koşulu gerçek örnek fixtureında ayrıca sağlanır. F64 için `RESULT*b=a` kesin eşitliği genel doğruluk kuralı değildir; tolerans veya algoritmanın gerçek matematiksel sözleşmesi kullanılır.

DN14 profil önerisi: Yeni kontrat paketi için varsayılan ON; mevcut DEBUG/RELEASE davranışı sessizce yeni kontrat side-effect üretmez. OFF seçimi build manifestinde görünür, sözdizimi/tip/sağlık kontrolleri yine çalışır, runtime değerlendirmesi üretilmez. ON/OFF farklı binary davranış profilleridir; her ikisi ayrı test edilir. DeepSeek RELEASE varsayılan OFF cümlesi yerine bu seçimi öneriyoruz; kullanıcı onayı değildir. ASSERT'in eski açılma/kapanma kuralları değişmez.

RAM: OLD gereken scalar/alanlar kadar O(capture_bytes); bütün nesne graph kopyası yok. OFFta OLD payload tahsisi yok. İhlal sabit `UXB_CONTRACT_PRE/POST/INVARIANT` tanısı ve kaynak contract-idyle gider; kısmi mutation transaction rollback garantisi yaratmaz. Metot gövdesi beklenmedik exception verince önceki alan değişimleri otomatik geri alınmış sayılmaz.

Kabul: Başarılı/başarısız Cek örneği (100,60→true/40;40,60→false/40), saf olmayan koşul ret, override compatibility, constructor partial-fail, OLD referans/snapshot ayrımı, debug/release profili, sıfır runtime maliyetinin assembly/allocation kanıtı ve exception önceliği.

## 10. TABLE ve sorgu standardı

K: Tablo dili kapsamda kalır; uxdataframe kütüphanesi kaldırılmaz. DN15: TABLE dilde nominal, şemalı managed reference tipidir; provider storage ayrıntısını soyutlar. Tip kimliği/ownership frontendde, fiziksel kolon deposu capability sağlayıcısında; aynı veri için ikinci bağımsız dataframe heap oluşturmak zorunlu değildir. Backendler farklı temsil kullansa da görünen schema/row/order/null anlamı aynı olmalıdır.

Önerilen temel yazım:

```basic
sonuc = FROM olcum AS o
    WHERE o.ph >= 6.5 ANDALSO o.ph <= 8.5
    GROUP BY o.tank_id
    SELECT o.tank_id AS tank, AVG(o.sicaklik) AS ort
    ORDER BY tank ASC
```

Kaynak bir kez hesaplanır ve sorgu bitene kadar owner tutulur. WHERE her satır için tipli Boolean koşuldur. Sütun adları lexical değişkenlerden ayrı schema bağlamında çözülür; alias çakışması açık tanı. Selectte gruplama varsa her scalar sütun group key olmalı veya aggregate içinde olmalıdır. “GROUP BY varsa aggregate zorunlu” genel yasağı getirilmez; yalnız group key seçimleri geçerlidir.

DN15 varsayılan: sorgu sonucunun TABLE olarak atanması eager/materialized ve kaynak görünümü başlangıçta sabittir. Lazy sorgu ileride açık QUERY/STREAM adapterıyla farklı tiptir; `FROM` yazımına gizli runtime I/O/yinelenen kaynak okuması eklenmez. ORDER BY yoksa çıktı sırası garanti edilmez. ORDER BY kararlı sorttur; eşit anahtarlar yakalanmış giriş sırasını korur. Unordered providerda deterministik bağ sırası için açık benzersiz ikincil anahtar gerekir.

NULL: çekirdek Option ile kolon nullable bitini temsil eder; SQL benzeri üç değerli mantık ancak açık query predicate nodeunda tanımlanır. DN15 önerisi WHERE yalnız TRUE olanları alır, FALSE/UNKNOWN eler; doğrudan uXBasic Boolean ifadesine UNKNOWN sızmaz. COUNT(*) bütün satırları, COUNT(kolon) dolu değerleri sayar. SUM/AVG boş/dolu olmayan grupta Option.None; COUNT 0; integer SUM geniş accumulator ve explicit overflow hatası, JS Number'a sessiz daraltma yok. AVG geçerli veri tipine göre deterministik dönüş tipidir. F64 toplama sırasını değiştiren paralel optimizasyon açık hız/sonuç politikası ister.

JOIN: INNER/LEFT/RIGHT; eşleşmeyen taraf kolonları nullable; NULL anahtarların eşitliğiyle join yapılmaz. Aynı kaynak satırı çok eşleşiyorsa kaynak-sol sonra kaynak-sağ deterministik sıra. Kolon adı çakışmasında alias qualification zorunlu. Cross join/işlem maliyeti tahmini plan raporunda; otomatik RAM taşması/sessiz kesme yok.

RAM: streaming WHERE/SELECT pipeline materializationa kadar O(row_width) geçici; materialized sonuç O(rows*column_storage+null_bitmap); hash join/group O(key/aggregate_state+build_side); ORDER BY O(result_rows*sort_refs) veya açık spill-provider. Spill yoksa budget aşımında `UXB_QUERY_MEMORY_LIMIT` ve kısmi sonuç yayınlanmaması. Bir tablo sorgusu otomatik transactional veri güncelleme değildir; plan read-only olduğu için kaynak mutasyonu yan etkili ifade içinde ret.

Kabul: bilinmeyen sütun, alias çakışması, nullable filter, boş aggregate, group key-only select, invalid mixed group, çoklu join duplicate/order, kaynak değişimi, yeniden çalıştırma, deterministic float policy, memory budget/partial cleanup, mevcut dataframe fonksiyonlarıyla aynı fixture sonucu.

## 11. DATA/READ/RESTORE ve koleksiyon sabitleri

K: S550/S551 §3.2 D1–D12 ile §4.2 L1–L12 kaynak sözleşmesi korunur; 15 Ekimdeki eski motor sınırları bugünkü uygulama gerçeği değildir. DATA yalnız modül düzeyinde; CONST katlanabilir öğeler; tüm öğeler kaynak sırasıyla tek akış; etiket giriş konumu; READ lvalue başına bir öğe; RESTORE etiketsiz başa, etiketli ilk sonraki öğeye; görevde ilk aşama READ/RESTORE ret; INCLUDE expansion sırası; ayrı modül tablosu modüle özel. Etiketin sonraki verisinin başka etikete ait olması okumanın durduğu anlamına gelmez.

DATA öğe dönüşümü genel castten daha katıdır: ondalık→integer ve metin→sayı ret; aralık dışı integer ret; TRUE/FALSE -1/0; veri bittiğinde hata, boş değer değil. D9 contextual anahtar sözcük davranışı; data/read/restore adlı değişken/parametre/metotlar korunur.

Koleksiyon sabitleri hedef bilindiğinde üç ayraçla aynı hedefi kurar. İç öğede ayraç: [] LIST, {k:v} DICT, {a,b} SET, {} boş DICT; () TUPLE yüzeyi TUPLE altyapısı gelmeden açık ret. Tekli (5) ifade, (5,) seri. Dizi eleman sayısı şekille aynı; çok boyutlu son indis en hızlı. Öğeler soldan sağa bir kez; yeni koleksiyon handleı kurulur, eski aliasın içeriği değiştirilmez. Sabit duplicate DICT key derleme hatası; SET tekrarları birleşir.

DN16 tamamlayıcı öneriler: Dinamik DICT literalında tekrar eden anahtar runtime `UXB_LITERAL_DUPLICATE_KEY` olsun; çünkü DICTSETin son-yazar semantiği literal yanlışlığını gizlememeli. Kısmi koleksiyon kurulum hatasında geçiciler/drop çalışır ve hedef eski değerini korur. Ayraç içi newline desteği final hedefte vardır; yalnız _ devamı nihai tam kabul sayılmaz. Skaler dizi initializerı `DIM a(2) AS I32=7` açık ret olsun (kaynak L13 önerisi), bütün eski çalışan programlara sessiz farklı doldurma kuralı verilmesin. Bunu uyumluluk kusur düzeltmesi olarak sürüm notuyla duyur.

RAM: DATA sabit tablosu modül başına bir kez; pointer O(1); READ STRING kopyası mevcut owned string kuralında. Üç ayraç aynı hedef allocation/owner sonucuna indirgenir, gizli Python runtimeı gerekmez. Kısmi literal hatasında hedefe strong exception guarantee önerilir: kaynak yan etkiler geri alınmaz ama yeni collection hedefe yayınlanmaz.

Kabul: 15 Ekim §3.6 ve §4.5in her maddesi ayrı fixture; contextual eski adlar, etiketten öbür etikete devam, boş/unknown label, READ range/type/exhausted, nested ve karışık literal, üç ayraç eşliği, tekli parantez, big-number {} çakışması, PP placeholder korunması, hata sırasında target alias değişmemesi, RAM tahsis/drop sayısı.

## 12. Guard, tanı, bellek ve tamamlanma standardı

DN17: MAX_ITER gövdeye giriş sayısını sayar; n=0 hiçbir gövde çalışmaz: koşul false ise doğal ELSE yolu, koşul true olup ilk gövdeye girilmek istenirse guard hatası oluşur; n geçersiz/negatif derleme veya runtime bağımsız tanı verir. CONTINUE yeni gövde girişini sayar. LIMIT aşımı, bir sonraki gövde çalışmadan görünür. MAX_SIZE next girişinde provider current sizeı denetler. MAX_MS monotonic geçen süredir; bloğun bloklayan dış çağrısı preempt edilemez. Saat kontrolü amortize edilirse maksimum gözlem gecikmesi politika/manifestte görünür; exact deadline gibi sunulmaz. Zaman ve iterasyon bütçeleri birbirinin yerine geçmez. Kapalı guardda sayaç/saat çağrısı yoktur; generated code bunu kanıtlar.

Tüm özelliklerde hedef yeteneği önce frontend/semantic gate tarafından bulunur. Eksik JS/WASM provider sessiz fallback, boş dönüş, yorum veya başarı diye kaydedilmez. Başarı testinin çıktısı kadar cleanup/owner/yan etkisi de oraclea bağlanır. Her feature için en az normal/boş/boundary/hata/erken çıkış/cancel/iç içelik/uyum motor matrisi ve bellek yüksek su seviyesi gerekir. Byte/RAM maliyeti yalnız ölçülen target ABI için sayısal verilir; karmaşık nesneler için matematiksel formül ve sayaç verilir. Kanıt yokken sıfır maliyet veya yüzde hız iddiası yoktur.

Kaynak tekrar kullanım haritası:

| Görev | Mevcut temel | Canlı konum |
|---|---|---|
| WHILE/WEND | DO_STMT, WHILE_WEND | src/parser/parser/parser_stmt_flow.fbs:309 |
| CONTINUE lexical hedef | Atalar içindeki FOR/DO/WHILE | src/parser/parser/parser_stmt_dispatch.fbs:47 |
| Adlandırılmış PIPE | ParseNamedSlotHeader | src/parser/parser/parser_stmt_event_pipe.fbs:266 |
| Iterator protokol | ITER_CREATE/NEXT/CLOSE | src/common/iterator_contract.fbs:4 |
| Temel layout | payload/align/stride | src/common/type_abi.fbs:21 |
| ABI F80 | payload10 align16 stride16 | src/common/type_abi.fbs:35 |
| LIBTYPE target gate | Aktif provider/capability doğrulama | src/semantic/library_type_contract.fbs:652 |
| Ortak MIR görünümü | canonicalBridgeReady | src/main_program_entry.fbs:1057 ve1132 |
| Mevcut özel kaynak loweringleri | Tek gerçek tüketiciyle entegrasyon | src/semantic/mir_lower_stmt.fbs ve mir_lower_expr.fbs |

Kaynak yer belirteçleri:

- DeepSeek görünür metin: outputs/DeepSeek-Iki-Plan-20261104/DeepSeek-20261104-Gorunen-Metin.txt; ilk DD003 satır79; DD003 REV630; WHILE LET REV643; Stream struct741; DD041 eski grammar kimliği880, son PIPE1139; kontrat1241; tablo1307; 23 paradigma1364. Aynı DD kimliği sürüm ve bölümle birlikte kullanılmalıdır.
- V2: docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md §1.2 (252–318), §4 (1596 sonrası), §6 (2399 sonrası), §7 (2850 sonrası), §10, §17–21. Eski cache/uygulama durumu ayrı tutulur.
- Onaylı veri sözleşmesi: docs/tasarim/UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md §0, §3.2 D1–D12, §4.2 L1–L13; L13 ve bazı uygulama yolları kaynakta öneri olarak yazılmıştır, doğrudan kullanıcı kararı değildir.

Bu taslakta DN01–DN17 somut seçeneklerdir; kaynak geçmişindeki farklı önerilerin kesinmiş gibi üst üste eklenmesi önlenir. Root ana pakette IDleri tek öneri defterine eşlemeli; tekrar numaralar kaynak DD kimliklerini değiştirmemeli.


## Birleşim kararı

DN01–DN17 bu dil bölümünün yerel ayrıntı önerileridir; ana N01–N15 ile aynı numara alanı değildir. Effective override önkoşulu inherited ve local alternatiflerin ORu, postconditionların ANDidir; local override koşulu daha dar diye tek başına ret verilmez. Gövde effective kabul kümesinin tamamında doğru çalışmalıdır. TABLE ataması materialized snapshot; ORDER BY yokken sıra garantisiz; kontratlar varsayılan ON, explicit OFF manifestli; stream varsayılan tek tüketimlidir. Bu seçimler ana sözleşmeyle aynıdır.


# Bellek, ömür, görev ve hedef sağlayıcı sözleşmesi — 4 Kasım taslağı

Durum: kaynakta doğrulanan temel + birleşik sistem için normatif öneriler. Bu metin yeni public API onayı veya uygulanmış compiler özelliği değildir. Eski davranışların kaynağı aşağıdaki canlı dosyalardır; yeni davranış eski çalışma yollarına sessizce uygulanmaz. Bu görevde compiler/test/vault/koordinasyon dosyası değiştirilmedi; yeni yürütme testi yapılmadı.

## 1. Doğrulanan canlı temel

Aktif kök `C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb`.

| Kaynak | Doğrulanan durum | Tasarım sonucu |
|---|---|---|
| `src/common/type_abi.fbs:21` | payload, align ve array stride ayrı; F80 10/16/16; BIG* handle payload8/align8 ama array stride16 | Evrensel fiziksel nesne boyutu uydurulmaz; mevcut tablo temel alınır |
| `src/runtime/exec/exec_state_value_utils.fbs:725` ve `:755` | F80/EXTENDED ham dizi okuma/yazma halen Double Ptr dalında | ABI tablosu doğru diye F80 hassasiyetinin tamamlandığı söylenmez |
| `src/common/memory_ref.fbs:64` | Geometrik büyüyen kayıt, owner/generation, tombstone, overflow/overlap sınırı var; yeni allocation örtüşen tombstone'u emekliye ayırır | Ham adres tek başına eski generation'ı taşımaz; aynı adresin yeniden kullanımı checked REF ile çözülmeli |
| `src/interpreter/mir/mir_interp.fbs:331` | NEW gerçek ctor çağrısını yapar, mevcut semantic SUPER normalizasyonunu kullanır | Base ctor tekrar ayrı bir zincirle çağrılmamalı |
| `src/interpreter/mir/mir_interp.fbs:430` | Normal DELETE gerçek sınıftan base'e dtor zinciri çalıştırır; NULL/dead/reentrant DELETE no-op; destroying bayrağı var | NULL/double DELETE'yi birden hata yapmak uyum değişikliğidir |
| Aynı DELETE gövdesi | dtorResult hata ise active=0 ve destroying=0 son adımlarından önce döner | Hata anında nesne son durumunu kesinleştiren cleanup kabulü gerekir; normal silme yeniden yazılmamalı |
| `native/uxb_runtime/uxb_runtime_text.h:6` | STRING sınırında açık uzunluk, persistent registry yalnız süreç sonuna kadar immutable/alive kalan depolar için | Geçici ring/strlen yaklaşımıyla NUL ve ömür güvencesi kurulmaz |
| `native/uxb_runtime/uxb_runtime_mir.cpp:53` | Owned text mutex ve ortak kayıt var | S-719 dar onarımı korunur; son tüketim/retention ayrı |
| `native/uxb_runtime/uxb_runtime_task_v2.cpp:90` | Task kayıtları argTexts/resultText/errorText ve cooperative cancel bayrağı taşır | Görev başına sahipli metin ve hata depoları yeniden kullanılmalı |
| Aynı dosya `:521` civarı | JOIN/RESULT error veya cancelled durumda runtime_fatal; STATUS/ERRORTEXT hata gözlendi işaretler | Eski JOIN/RESULT davranışı yeni yakalanabilir sonuç modeline sessiz dönüştürülmez |
| Aynı dosya `:560` | TASKGROUP.ADD yalnız TASK kabul eder; üyeler eklenme sırasıyla tutulur | ADD(group) mevcut ABIye sessiz eklenmez; yeni ATTACH adaptörü önerilir |
| Aynı dosya `:591` | Normal program kapanışı görevleri bekler; anormal kapanış cancel isteyip bekler; gözlenmemiş ERROR raporlanır | Eski program ömrü kuralı explicit structured kapsam dışında korunur |
| `native/uxb_runtime/uxb_runtime_sync.cpp:1` | Model D depo başına sıralı kilit, task kimliği sahipliği; auto reentrant, açık tekrar SELF_DEADLOCK; wait-cycle LOCK_DEADLOCK | Tek global kilit veya OS thread kimliğiyle yeniden tasarlama yok |
| Aynı dosya `:12` ve `:65` | Deadlock tanıları fatal süreç çıkışı; TRY ile yakalanmaz | Yeni hata nesnesi standardı eski fatal tanıları onaysız dönüştürmez |
| `src/semantic/semantic_task_isolation.fbs:654` ve `:892` | Task result type/cross-thread transfer ve shared global BYREF için gerçek kapılar var | Yeni capture/managed transfer bu kapıları tek owner sözleşmesiyle genişletmeli |
| `src/semantic/library_type_contract.fbs:456` ve `:667` | Storage/copy/drop lifecycle denetimi ve aktif hedef provider kapıları var | Manifest ismi, çalışan hedef sağlayıcısı sayılmaz |
| `src/runtime/exec/exec_ffi_bridge10.fbs:8` | FFI kind tablosu, version131, en çok10arg sözleşmesi | Yeni imza/ownership metadata mevcut ABI10 üstünde sürümlü olmalı |

## 2. Ortak değer ve bellek sözleşmesi

Her tip kaydı şu semantik alanları taşır: nominal kimlik; değer/reference ayrımı; payload/align/stride; copy/clone/retain/drop işlemi; taşınabilir temsil; FFI ve görev transfer yeteneği; hedef sağlayıcısı. Bunlar bir manifestte ad olarak bulunmakla uygulanmış sayılmaz.

Değer atamasında hedefin eski sahipli değeri yalnız yeni değer başarıyla üretildikten sonra bırakılır. RHS bir kez değerlendirilir; başarısız COPY/CLONE eski hedefi bozmaz. İç içe managed TYPE alanları bildirimin tersi sırada temizlenir. Ham bitcopy yalnız alanların tamamı trivially-copyable ve ABI doğrulanmışsa kullanılır. ARRAY descriptorı her çağrıya ait rank/lower/upper/stride bilgisini korur; eski descriptor boyutu sürüm değişmeden değiştirilmez.

BYREF bir erişim borcudur: çağrı süresince adreslenebilir gerçek storage'a bağlanır, geçici ifadeye bağlanmaz, yanlış türde hedefe otomatik kopya yaratılarak taklit edilmez. Yeni güvenli APIde borç çağrıdan uzun yaşayamaz; mevcut raw-pointer/FFI yolları ayrı unsafe sınırıdır. Eski programlar yeni borrow kuralıyla topluca reddedilmez; ilgili yeni özellik için yeni binding metadata gerekir.

RAM sözleşmesi sabit bir byte sayısı vaadi değil, temsil ve büyüme sınırıdır: scalar O(1), managed aggregate alan sayısı kadar metadata, ARRAY O(rank)+n*stride, STRING uzunluk+terminator ve sahiplik metadata, task O(arg/result/error)+stack+queue kaydı. Her sağlayıcı ölçülen byte/alloc/peak/live değerini raporlar. Mevcut persistent task kayıtlarının süreç sonuna kadar birikimi gizlenmez; yeni retire/reclaim davranışı stale handle veya API lookup semantiğini bozmadan ayrıca tasarlanır.

## 3. Checked reference, raw pointer ve generation

Raw PTR bugünkü byte adresleme ve dış adres kullanımını korur. Typed `PTR TO T` için p+1 hedef T'nin stride'ı kadar ilerler; tek-past-end adres hesaplanabilir fakat dereference yasaktır. Overflow aritmetik aşamasında yakalanır. ARRAY VARPTR ve FFI tokenını aynı fiziksel adres sanan kod otomatik düzeltilemez; tanı/provenance bilgisi gerekir.

Yeni checked reference önerisi mantıksal olarak `{ownerId,generation,offset,extent,accessMode}` taşır. Her erişimde generation ve state birlikte, eşzamanlılık altında atomik bir pin/borrow edinimiyle doğrulanır. Nesil taşmasında slot tekrar kullanılmaz veya açık hata oluşur; eski referansın yeniden canlı sayılması yasaktır. Raw pointerdan yalnız adresle checked reference üretmek güvenlik ispatı değildir; açık unsafe/adopt provider şartı gerekir.

Fiziksel layout x64/WASM/JS arasında aynı olmak zorunda değildir. Aynı kaynak aynı gözlenebilir anlamı üretmelidir; pointer değerinin sayısal eşliği veya handle boyutu taşınabilir oracle olamaz. JS Number ile i64 hassasiyeti, WASM i32 içine i64 literal basılması ve F80'i Double'a indirgeme açık reddedilmeli veya gerçek temsil sağlanmalı.

Kabul: aynı adres yeniden tahsis edilince eski REF reddedilir, yeni REF çalışır; offset+extent overflow, zero-size allocation, one-past-end, stale FFI callback ve eşzamanlı release/pin sınanır. Raw PTR için eski program kabulü korunur, checked güvence raw'a yakıştırılmaz.

## 4. Nesne kurulumu/yıkımı ve hatada temizlik

Normatif öneri: `ALLOCATED -> CONSTRUCTING -> LIVE -> DISPOSING -> DEAD`. Bu yeni internal durumlar public syntax değildir. Constructor argümanları ve taban başlatma sırası mevcut semantic SUPER yolunda kalır. Başarıyla tamamlanan alt parçalar ledger'a girer; kurucu hata verirse yalnız tamamlanan parçalar ters sırada temizlenir. Başarısız nesne LIVE olarak yayınlanmaz.

DELETE normalde gerçek runtime sınıftan tabana doğru dtorları bir kez çalıştırır. NULL, zaten dead ve aynı nesnenin kendi dtorundan reentrant DELETE mevcut no-op davranışını korur. DISPOSING sırasında dtorun kendi THIS erişimi izinlidir; yeni dış alias erişimi engellenir. Paylaşılan nesnede aktif pinler bitmeden storage geri verilmez. New generation ancak yeni tahsis kimliğiyle oluşur.

Birincil hata korunur; cleanup sırasında oluşan ek hatalar ek hata listesine girer. Yeni structured hata adaptöründe önerilen politika budur; eski fatal yollar değiştirilmez. Final state DEAD ve pin/kilit/alan temizliği, dtor hata verse bile tamamlanır. Kullanıcı dtorunun sonsuz döngüsü veya bloklanan dış çağrı için anında bitiş garantisi verilmez.

Kabul oracle: ctor logunda tamamlanan taban/alanların tam ters cleanup sırası; hiç kurulmamış alan için DROP sayısı0; normal/delete/double-delete'de her dtor1; dtor THROW sonrası alias erişimi reddi; birincil+ikincil hataların korunması; nested TRY/FINALLY/RETURN/BREAK/cancel üzerinde kaynak sayacı başlangıca döner.

## 5. FFI ve LIBTYPE

CALL(API/DLL) imza standardı ad/değer listesinden ayrılmaz: dönüş ve arg türleri, çağrı kuralı, en çok argüman, sahiplik, nullability, uzunluk/stride, callback ve thread-affinity metadata taşır. Eski ABI10 imzası v1 olarak okunur. Yeni capability bilinmiyorsa unsafe legacy çağrı sınıfı açıkça izlenir; unknown bilgisi güvenli kabul edilmez.

Borrowed STRING/buffer yalnız çağrı süresince geçerlidir. Dış kütüphane tutacaksa owned clone veya explicit pin/release çifti gerekir. UTF-8/UTF-16/NUL-terminated sınırı sözleşmede yazılır; iç STRING'in NUL desteklemesi C strlen sınırını değiştirmez. C tarafından yazılan buffer ve immutable STRPTR kopyası ayrıdır. Callback kapanışında callback iptali, in-flight çağrıların bitişi ve owner release sırası tanımlanır.

LIBTYPE v1 string alanlarına generic formül/söz dizimi eklenip parserın sessiz defaultuna bırakılmaz. Yeni major/sürüm ayrımı, zorunlu alan doğrulaması, unknown required-field reddi gerekir. `size_bytes` tamsayı alanına ifade metni gelirse size0/align1 başarı kabul edilmez. Native/JS/WASM/MIR sağlayıcı kaydı ve her operator/copy/drop çalışması pozitif oracle ile doğrulanır. Descriptorın wasm_policy adının olması sağlayıcı kanıtı değildir.

## 6. Eski TASK ile yeni structured kapsamın birlikte yaşaması

Eski serbest TASK-returning FUNCTION, TASK handle ataması ve TASKGROUP.ADD(TASK) davranışı korunur. Yeni public öneri: `TASKSCOPE g AS TASKGROUP ... END TASKSCOPE` explicit lexical owner alanı açar. Bu alan içindeki SPAWN en yakın lexical g'ye bağlanır; alan dışında mevcut yaşam modeli devam eder. Aynı scopeId eşitliği tek başına kaçış kontrolü değildir; kapsayan owner ömrü, transfer ve borrow süreleri birlikte denetlenir.

Yeni önerilen yöntemler: `g.ADOPT(t)` yalnız ömrü/tek sahipliği kanıtlanan taskın sahipliğini devreder; `g.ATTACH(inner)` grup çocukluğu kurar. Mevcut `g.ADD(t)`nin kimlik ve ABI anlamı değişmez. ATTACH self-edge ve dolaylı döngüyü reddeder; hata halinde önceki graph değişmez. Eski serbest TASK otomatik ve gizli ADOPT edilmez. Bu tokenlar öneri; kullanıcı onayı alınmış public sözleşme olarak yazılmamalı.

Yeni `FOR AWAIT` adaptöründeki item, eski TASK handle RESULT/JOIN fatal yolundan ayrı bir OUTCOME değeri sunar. OUTCOME, RESULT OF T,TASK_ERROR değeridir: DONE için Ok(T), ERROR ve CANCELLED için ayrıştırılabilir hata etiketi taşıyan Err(TASK_ERROR). Eski TASK.STATUS durumları ayrı korunur. Kullanıcı task.STATUS okumazsa bile structured scope kapanışında gözlenmemiş hata terminal sonuçtan kaçamaz. Eski STATUS/ERRORTEXT'in errorObserved davranışı devam eder; yeni adaptör ayrı observation ledger tutabilir.

SUPERVISOR: tüm çocuklar beklenir, kardeşler ilk hatada iptal edilmez; scope sonucu gözlenmeyen hatayı taşır. FAIL_FAST: ilk failure cancel-request üretir, bütün çocukların gerçekten bitmesi beklenir; rollback garantisi yoktur. COLLECT_ERRORS: bütün çocukların terminal sonuçları toplanır ve deterministik kayıt/eklenme sırasıyla sunulur. Modun topladığı exception nesneleri orijinal taskId/source/causal-chain bilgisini korur.

BREAK döngü iterasyonunu bitirir ve ELSE çalışmaz; owner kapsam kapanışı yine gerekir. RETURN ve THROW de cleanup/join zincirini atlamaz. Deadline dolması, çalışan native DLL çağrısının öldürülmesini haklı çıkarmaz: timeout sonucu kaynakları canlı worker kullanırken serbest bırakamaz. Canlı dış iş varsa bloklama ya da açık provider-defined detached/extern policy gerekir; sessiz detach yoktur. Kapsam içinde zorunlu joinin sonsuz bekleme ihtimali kullanıcıya tanı/trace ile görünür olur.

## 7. Model D, açık kilit ve atomikler

Mevcut per-storage lockOrderId ve task sahipliği standardın temelidir. Lock acquisition ascending, release reverse order. Otomatik statement kilidi aynı task için yeniden girilebilir; açık LOCK'un aynı sahibiyle ikinci edinimi mevcut SELF_DEADLOCKtur. Bekleme grafiği task->lock ve task->task kenarlarını kapsar. Eski deadlock fatal tanıları TRY-catch'e sessiz dönüştürülmez.

Kaynak-slot mutexini bırakmak son tüketim güvenliği değildir. STRING snapshot veya CLASS pin, kaynak kilidi altında edinilir; gerçek tüketim bitince finally/cancel unwind ile bırakılır. Paylaşılan BYREF'in kaynak kilidinden kaçıp kilitsiz yazması reddedilir veya sözleşmesi açık borrow tokenıyla desteklenir; yalnız callee adını bilmek yeterli değildir.

ATOMIC için yalnız desteklenen tip/genişlik/hizalama ve gerçek memory-order belirtilir. Varsayılanı “en hızlı” diye keyfi gevşetme yoktur. Koleksiyon/nesne bütünlüğü tek alan atomikliğiyle sağlanmış sayılmaz. JS worker/SharedArrayBuffer/Atomics sağlayıcısının bulunması ayrı capabilitydir; sıradan JS fonksiyon çağrısı native worker eşliği değildir.

## 8. Reaktif ve EFFECTS önerileri

Reaktif abonelik owner'a bağlı kapatılabilir kaynaktır. Yeni öneri N09: bounded FIFO; kapasite dolunca açık kapasite hatası. Sessiz drop yok. Alternatif drop-oldest/latest veya bekleme ancak açık politika seçimiyle. Aynı subscription callbackleri seri; farklı subscriptionlar provider açıkça izin veriyorsa paralel. Sıra, teslimatın scheduler garantisi ve tekrar giriş ayrı tanımlanır. Tek threadde bekleyen callbacke producerın kilit tutarak beklemesi yasaktır. dispose bir kez etkilidir; kendi callbackinden dispose yeniden giriş güvenli olmalı; in-flight callback için join/quiescence tamamlanmadan capture belleği serbest kalamaz.

Reaktif RAM üst sınırı `capacity * eventStride + subscription/capture/control` ile ölçülür; stream zinciri sınırsız buffering yaratmaz. Sink hata politikası terminal hata ve unsubscribe olur; retry açık seçimdir. EVENT/SLOT mevcut single-shot davranışı bu yeni policyyle yeniden yazılmaz.

N10 EFFECTS önerisi: yerel saf fonksiyonlardan etki kümeleri çıkarılır; çağrı grafiği fixed-point ile yayılır; dış FFI/host için ilan gerekir; legacy bilinmeyen çağrı UNKNOWN taşır. PURE kontrat/generator içine UNKNOWN etki kabul edilmez. Normal eski programların bilinmeyen FFI çağrısı yeni EFFECTS yüzünden topluca reddedilmez; yeni strict/effect-requested contextte açık tanı üretilir. Capability yetkisi ile effect ilanı farklıdır: FILE_READ yazmak izin vermek veya sandbox sağlamaz. Dynamic dispatch hedef kümesi/sanal override üst sözleşmesi korunur; override daha geniş etki getiremez.

## 9. Altı yürütme yolu ve maliyet standardı

Her özellik için AST, canonical MIR interpreter, MIR-x64, AST-x64, JS ve WASM ayrı kayıt alır. AST/MIR senkron referans sağlayıcı olabilir; gerçek concurrency kabulü ayrıca OS-worker/overlap/cancel/visibility kanıtıdır. JS Node ve browser; WASM Node/Wasmtime/browser ayrı host profilleri sayılır. Host-bridge OOP ile hostsuz linear-memory OOP aynı kabul değildir. ABI ve exception taşıyıcısı hedefe göre değişebilir; dil sonucu, eval sırası, ömür ve hata kategorisi korunur.

Provider yoksa derleme/başlatma aşamasında açık capability hatası; yanlış tamsayı, sahte join veya sessiz no-op yok. Eski programları unsupported'a çevirmek geriye uyum başarısı değildir. Kayıt yok/yükleme hatası/yanlış sonuç/başarılı kaynak reddi/çalışan pozitif özellik ayrı tutulur.

RAM için zorunlu ölçüler: canlı/tepe byte, alloc/free sayısı, retained task/string/closure sayısı, queue derinliği, stack high-water, provider host harici belleği. Zaman için median+p95, warmup, compiler/source/runtime/host hash, veri boyutu ve iş yükü. Sabit yüzde/hız garantisi bu taslakta yok. Kapalı yeni guard/contract/effect izlemesi eski sıcak yola sayaç eklememeli; eklenirse ölçülen fark ve gerekçe gerekir. ABI ve safety metadata'nın gerçek maliyeti sıfır diye sunulmaz.

## 10. Kabul paketleri ve oraclelar

| Paket | Pozitif oracle | Hata/kenar oracle | Uyumluluk koşulu |
|---|---|---|---|
| OWN-01 | Managed assignment/return/field/array doğru bağımsız değer | COPY hata hedefi değiştirmez; DROP tam bir kez | Eski bitcopy primitive sonuçları aynı |
| REF-01 | Yeni ref yeni generation ile erişir | Aynı adres reuse'da eski ref reddi; OOB/overflow | Raw PTR byte aritmetiği korunur |
| CTOR-01 | SUPER argüman sırası ve loglar | Kısmi kurulum ters cleanup; alias yayın yok | Mevcut normal ctor/dtor kabulü aynı |
| DTOR-01 | Normal ve double DELETE sayacı | Dtor THROW+ikincil DROP hatası, stale alias, pin | NULL/dead/reentrant no-op korunur |
| FFI-01 | API PID>0, strlen7/4, mixed signatures | Eksik export/yanlış arg/buffer lifetime | ABI10 ve eski çağrı biçimleri aynı |
| LIB-01 | Her providerda operator/copy/drop gerçek değer | Hatalı descriptor alanı/unknown required key | v1 doğru manifestler yüklenir |
| TASK-01 | Eski TASK döndüren FUNCTION ve ADD(TASK) | ErrorObserved/fatal JOIN eski davranışı | Yeni scope yokken sonuç/çıkış aynı |
| SCOPE-01 | Nested explicit scope, adopt/attach, tüm çocuklar terminal | Dolaylı cycle, kaçış, cancel+blocking FFI | Eski serbest handle yasaklanmaz |
| SYNC-01 | Model D ortak toplam ve native gerçek overlap | SELF_DEADLOCK/LOCK_DEADLOCK ayrı subprocess fatal | Eski tanı/çıkış aynı |
| REACT-01 | FIFO sıra, bounded kapasite, owner dispose | Overflow açık hata; callback self-dispose | Eski EVENT/SLOT değişmez |
| EFFECT-01 | Pure çağrı grafiği etkisiz; ilan edilmiş I/O taşınır | UNKNOWN pure-context reddi, override genişleme | Normal legacy FFI kabulü korunur |

Tüm cleanup oracleları canlı kaynak sayacı başlangıç değerine dönmeli; süreç-sonu persistent tasarımın bilinen retentionı ayrı baseline olarak raporlanmalı. Oracleı uygulamadan kopyalayan test yapılmaz; dıştan gözlenebilir sonuç, sıralı event log ve bağımsız sayaç/host gözlemi gerekir.

## 11. Uygulama dilimleri

1. Kaynak ve davranış baseline; eski fatal/senkron/persistent sınırlarını sabitle.
2. STRING read-copy son tüketim ve CLASS pin/generation S-030; ctor/dtor unwind ledgerı.
3. Managed TYPE/LIBTYPE/FFI/borç metadatası ve ARRAY/F80 değer yolu.
4. Aynı semantik metadata üstünde explicit TASKSCOPE adaptörü, outcome ve nested group; eski ABI ayrımı.
5. Gerçek JS/WASM worker sağlayıcıları ve host yaşam protokolü.
6. Iterator/closure ömrü tamamlandıktan sonra bounded reaktif; effect bilgisi kontrat/META bağlarına taşınır.

Bu bağımlılık sırası ana S-030 ve kullanıcı tarafından korunan sayısal kuyruğu iptal etmez. Özelliğin public token/şema tasarımı ayrı karar kaydına, kaynak modülü ve davranış kabulü ayrı uygulama kaydına bağlanır. Mevcut monolitik parçaların tamamen yeniden yazımı önkoşul yapılmaz.


## Birleşik yeni alan ayrıntısı

Yeni TASKSCOPE adaptörü SPAWNı önce ownera kaydeder; aynı scope içinde aynı task için ADD tekrar kayıt yapmaz. Bu yeni alanın kuralıdır, dışındaki eski ADD/üyelik ABI davranışını sessiz değiştirmez. FOR AWAIT öğeleri completion sırasındadır; COLLECT_ERRORS hata listesi yakalanmış INDEX sırasıyla raporlanır. Kamuya açık tokenlar ana N03 önerisidir.


[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KABUL-RAM-PERFORMANS]]


# BSS 1.0 — yeni alanların somut davranış modeli

Bu seçimler N01/N03/N05–N11 önerilerini somutlaştırır. Bugünkü parser/runtime kabulleri veya geçmiş onay olarak sunulmaz. Public yüzey kalıcılaştırılmadan karar kaydı incelenir.

## Structured görev alanı, completion ve hata

```basic
' N03 hedef yazımı
TASKSCOPE g AS TASKGROUP
    g.ADD(SPAWN Worker(1))
    g.ADD(SPAWN Worker(2))
    FOR AWAIT item IN g SUPERVISOR
        MATCH item.OUTCOME
            CASE Ok(v) THEN PRINT v
            CASE Err(e) THEN PRINT e
        END MATCH
    NEXT
END TASKSCOPE
```

1. Sıradan `DIM g AS TASKGROUP` mevcut davranışıyla kalır. TASKSCOPE lexical owner sınırı açar. İçte SPAWN önce en yakın aktif structured owner'a kaydolur; eski `g.ADD(t)` bu ownerda idempotent üyelik doğrulaması yapar, başka ownera sessiz taşımaz. Kayıt ile başlatma atomik yayın protokolü kullanır; hatada yarım kayıt/kaçak worker oluşmaz.
2. Birden çok grup varsa owner lexical TASKSCOPE'tur; aynı adlı sıradan değişkenin varlığı yeni owner seçmez. `outer.ATTACH(inner)` bir alt grubu tek parenta bağlar; dolaylı döngü de reddedilir. Eski `ADD(TASK)` ABI'si başka parametre türüne dönüştürülmez. `ADOPT(t)` yalnız canlı, henüz kapanmamış yeni ownera tek sahiplik transferidir; çıkılmış/kapanan scope, etkin join veya kaçak borçlanma varsa açık hata. Kök legacyden transfer runtime owner tablosunda tek defa yapılır; salt handle kopyası sahiplik transferi değildir.
3. FOR AWAIT girişte üyelik kümesini dondurur; sonraki yeni üye bu iterasyonun sonucu olmaz, ancak scope kapanışı yine tüm çocukları bekler. Yineleme completion sırasındadır; `item.INDEX` yakalanan giriş sırasını taşır, aynı anda bitenlerin sırası garanti edilmez. Giriş sıralı tüketim gerekiyorsa açık toplama/sıralama yapılır; eski sıra anlamı değiştirilmez. Yeni await-item genel TASK değildir; `OUTCOME` tipli Result, `TASK` gözlem handleı, `INDEX` giriş sırası taşır.
4. SUPERVISOR kardeş işi iptal etmez; bütün seçili işler için sonuç/hata üretir. FAIL_FAST ilk gözlenen hata ile seçili kümenin kalanlarına iptal isteği verir, gerçek sonlanmayı bekler. COLLECT_ERRORS seçili kümenin hatalarını toplar; bağlı ELSE LET tek defa çalışır. CANCELLED normal başarı gibi Ok üretemez. Boş giriş kümesi boş normal sonuçtur.
5. RETURN/THROW veya BREAK ile çıkan FOR AWAIT'te iterator kayıtları bırakılır. Scope kapanışı bütün sahipli çocukları iptal politikasına göre ele alır ve sonlanmalarını bekler. Döngüden erken çıkıp henüz tüketilmemiş hatalar scope hata deposunda kalır. Yeni structured alanda OUTCOME tüketimi veya açık gözlem işlemiyle gözlenmeyen hata, scope kapanışında toplu hata üretir. Eski STATUS okumasının observation davranışı legacy alanda korunur.
6. İptal bir istek durumudur; `RUNNING → CANCEL_REQUESTED → CANCELLED` yalnız sağlayıcı işi gerçekten durdurduğunda tamamlanır. İptal edilmeyen FFI çağrısında join bekler. Timeout bekleyen tarafa süre aşımı bildirir; worker ve kaynakların bittiğini söylemez. Canlı kaynaklar sahipsiz kalmaz. İşlenmemiş hata ve cleanup hataları ayrı kayıtta korunur.
7. RAM: group başına üyelik/owner metadata, task başına handle+sonuç veya hata, worker başına stack ve scheduler state; tamamlanan sonuç gözlenene kadar tutulabilir. Sınırsız sonuç biriktirme varsayılan değildir: runtime kapasite politikası açık; aşım kayıt/başlatma öncesi hata verir. Farklı hedeflerde worker stack boyutu aynı varsayılmaz.

## Kontratların giriş/çıkış ve profil standardı

REQUIRES argümanlar bir defa bağlandıktan ve dispatch hedefi belirlendikten sonra, rutin işi başlamadan kontrol edilir. OLD saf ifadeleri girişte yakalar; scalar değer kopyalanır, mutable nesnede çıplak handle geçmiş durum sayılmaz. ENSURES yalnız başarılı normal/RETURN sonucunda çalışır; THROW/cancel için normal başarı koşulu kullanılmaz. INVARIANT constructor tamamen başarılı olduğunda, dış public girişte ve başarılı dış public çıkışta kontrol edilir; constructorun ortasında veya yetkili destructor temizliğinde yanlışlıkla tetiklenmez. Yeniden giriş depth'i aynı nesne için izlenir; dış alias erişimi ömür korumasıyla ayrıca denetlenir.

Miras sözleşmesi yeni public davranışı sessiz güçlendirmez: sınıf içindeki REQUIRES maddeleri AND; inherited ve override alternatif önkoşulları OR ile kabul alanını genişletir; inherited+local son koşullar AND. Gövde, etkin önkoşulun kabul ettiği tüm değerlerde doğru davranmakla yükümlüdür. Class invariantlar kalıtımla AND edilir. Bu runtime kuralı bir theorem prover veya otomatik doğruluk kanıtı değildir. Eski kontratsız override imzasının kabul kuralı değişmez.

Kontrat ifadeleri saf ve sonlanan işlem sınıfında olmalıdır; bilinmeyen/dış yan etkili çağrı doğrudan kabul edilmez. OLD snapshotı yalnız gerekli alanlar için oluşturulur; kontratlar kapalı profilde snapshot metadata'sı runtime tahsisine dönüşmez. Yeni kontratlar debug/release dahil bütün profillerde varsayılan ON; OFF yalnız açık seçimdir ve build manifestinde görünür. Eski ASSERT açma/kapatma davranışı korunur. Güvenlik/type/bounds/lifetime kontrolleri opsiyonel kontrat diye kapanmaz. Kontrol kapalı diye optimizer doğrulanmamış koşulu doğru varsayıp programı değiştiremez.

## Tablo sorgusu, veri tipi ve RAM

TABLE çekirdeği schema+ownerlı plan/değer kimliği taşır; veri depolama provider ile bağlanır. Bu, bütün veriyi derleyici çekirdeğinde yeni bir biçime kopyalama zorunluluğu değildir. Provider, kolon tipleri, nullable alanlar, ömür, snapshot/mutation ve işlemleri açık ilan eder; mevcut dataframe handleına sahte TABLE etiketi koymak yeterli olmaz.

`FROM t AS r` row alanı açar. Kolon ile dış değişken adı veya iki kaynaktaki ad çakışırsa nitelikli ad gerekir; sessiz rastgele seçim yoktur. WHERE yeni nullable tablo alanlarında TRUE/FALSE/UNKNOWN kullanır ve yalnız TRUE olan satırı tutar; klasik BASIC BOOLEAN davranışı değişmez. Aggregate ile aggregate olmayan kolonlar karıştığında seçilen kolonlar grup anahtarına bağlı olmalıdır. GROUP BY aggregate olmadan da anahtar grupları üretir; her GROUP BY için aggregate zorunlu denmez. Boş kümede COUNT=0; SUM/AVG/MIN/MAX sonucu nullable boş değerdir. Dönüşüm/overflow ve NaN işlemleri provider ortak tip kuralına bağlıdır.

ORDER BY yoksa sıralı sonuç garantisi verilmez; ORDER BY kararlı sıralar: eşit anahtarların yakalanmış giriş sırası korunur. Girişi unordered providerda makineler arası deterministik bağ sırası isteniyorsa açık benzersiz ikincil anahtar gerekir; sırf stable sort bunu garanti etmez. TABLE ataması tamamlanmadan kaynak tüketilir ve eager/materialized sonuç oluşur; sonraki kaynak mutasyonu bu sonucu değiştirmez. WHERE/SELECT içeride streaming pipeline ile hesaplanabilir; bu kullanıcıya lazy TABLE sunmak değildir; GROUP/SORT/JOIN gerektiği kadar buffer kullanır ve bu RAM maliyeti gizlenmez. Hedef memory budget aşılırsa açık kaynak sınırı hatası; disk spill ancak FILE etkisi/provider ile açıkça etkinse kullanılır. Materialized TABLE bağımsız cursorlarla yeniden gezilebilir; source-replay gerektirmez. Gelecekte açık QUERY/STREAM adapterı ayrı tek-tüketim sözleşmesine sahip olabilir. Bir sorguda runtime function çağrısı varsa effect/lifetime bilgisi planın parçasıdır; derleme-zamanı META QUERY ile aynı executor değildir.

## Reaktif akış, abonelik ve kapasite

```basic
' N09 hedef yazımı; subscription ownerı kapsamla taşınır
DIM sensor AS OBSERVABLE OF F64
DIM sub AS SUBSCRIPTION = sensor.SUBSCRIBE(x => PRINT x)
sensor.EMIT(32.5)
sub.DISPOSE()
```

Yeni varsayılan önerisi subscription başına kapasitesi 256 öğe olan bounded FIFO'dur; kapasite kaynak/profilde açıkça değiştirilebilir. Dolu kuyruğa senkron EMIT açık kapasite hatası üretir. DROP_OLDEST/LATEST/BLOCK politikaları programcı tarafından seçilir; varsayılan sessiz düşürme veya sınırsız büyüme yoktur. Tek subscription içinde teslim sırası FIFO; farklı subscriptionlar/workerlar için toplam sıra garantisi yoktur. Varsayılan callback dispatch aynı yürütme bağlamındadır; host scheduler seçimi açık alternatif olur. Kullanıcı callbacki kuyruk kilidi tutulurken çağrılmaz.

SUBSCRIBE sahipli handle döndürür. Handle bir alana atanırsa o alanın ömrüne, structured kapsamda tutulursa o kapsamın cleanupına bağlanır; sahipliği olmayan kalıcı subscription sessiz bırakılmaz. DISPOSE idempotenttir; yeni callback başlamasını engeller. O anda callback çalışıyorsa kalan süre lease korur; callback kendi subscriptionını dispose ettiğinde kendini bekleyip deadlock olmaz, son bırakma callback dönüşünde yapılır. COMPLETED veya ERROR terminal durumu bir defa yayımlanır; terminalden sonra EMIT açık hata. Dış C callbackine exception sızdırılmaz; bridge error state'e kaydeder ve dil tarafında gözlenebilir hale getirir.

RAM üst sınırı yaklaşık kapasite×tutulan öğe payloadı + node/owner metadata + canlı callback environmenttır. Sığ handle ile büyük nesne tutuluyorsa retained object graph ayrıca raporlanır. Callback iptal/dispose ve kuyruk boşaltmada managed öğeler tek kez bırakılır. Tüketim hızına göre veri kaybı veya bloklama kendiliğinden seçilmez.

## Effect çıkarımı ve eski programlar

EFFECTS yeni public fonksiyon sözleşmesidir; FILE_READ/FILE_WRITE/NETWORK/HOST/NATIVE_MEMORY/SPAWN vb. effect kimlikleri capability registry'den sürümlü kaydedilir, aynı isimler serbest metin etiketleri olarak kalmaz. Saflık boş effect kümesi demektir. Yerel call graph, recursion SCC ve function/closure parametrelerinin effect kümeleri birleşimle sabit noktaya çözümlenir. FFI/host sağlayıcısı effect ve borçlanma sözleşmesi ilan eder; bilinmeyen extern UNKNOWN'dur ve PURE diye kabul edilmez.

Eski imzasında EFFECTS olmayan rutin legacy profilde UNKNOWN olarak çalışır, kendiliğinden reddedilmez. Yeni saf kontrat veya kısıtlı host alanında UNKNOWN çağrı açık tanı gerektirir; kullanıcı imza/provider sözleşmesiyle netleştirir. Callback effecti çağıranın olası etkisine dahildir. Effect sistemi tüm dış dünyayı matematiksel olarak kanıtladığı iddiası taşımaz; native/unsafe/unknown sınırı açık görünür. Host capability reddi gerekli bağımlılık modülü ve kaynak konumuyla yürütme öncesi verilir; dinamik yükleme kaybı runtime hatasıdır.


# BSS 1.0 — tip, koleksiyon, kütüphane ve güçlü OOP ayrıntıları

Bu bölüm U007–U043 kartlarının ortak ayrıntısıdır. Yeni genişletmeler davranış önerisidir; mevcut compiler kabulü gibi okunmaz. Mevcut ABI, metin birimi veya kopya semantiği yalnız birleştirme nedeniyle değiştirilmez.

## Sayılar ve dönüşümler

I8/U8… I64/U64 nominal genişlik ve signedness taşır. Sabit ayrıştırma radix+işaret+tam bit örüntüsünü float üzerinden geçirmeden taşır. Explicit tip adıyla wrap/daraltma ve örtük atama denetimi mevcut TypeRules sözleşmesini izler. JS I64/U64 tam tamsayıyı Number'a sessiz indirmez; BigInt veya eşdeğer tam temsil kullanır. WASM lowering i64 değerini i32.consta yazamaz. Floata açık dönüşüm yuvarlayabilir; tamsayı tipi içinde taşınan değer için bit kaybı kabul edilmez. HEX çıktısı signed decimal gösteriminden bağımsız bit genişliğine bağlıdır.

F80 payload10/alignment16/stride16 şu anki ortak tablonun değeridir; hedef gerçek 80bit roundtrip ve arithmetic desteğini korumaktır. Payloadı Double olarak okumak veya yalnız sizeof testini geçirmek yeterli değil. F128/BIGINT/BIGF/BALL gerçek precision/provider ve copy/drop sözleşmesine bağlanır. Değişken precision heap bufferı, küçük handleın boyutundan ayrı ölçülür. Precision/rounding bağlamı gizli global paylaşımlı değişken olamaz; görevler arası bağlam taşınması ve thread-safe provider kabulü gerekir.

Kabul: 2^53±1, signed min/max, U64 üst yarı, radixte E içeren hex, her dönüşüm sınırı; F80de Double mantissasının ayıramadığı iki değerin ayrı kalması; array/TYPE/parametre/RETURN roundtrip. Bilimsel tip için yalnız PRINTin makul ondalık yazması doğruluk kanıtı değildir.

## Dizi, TYPE ve tuple

ARRAY descriptorı data, rank, bounds, stride ve owner taşır; sürümü belirtilmemiş eski 24byte tanımlayıcı in-place büyütülmez. Yeni ek metadata uyumlu yan tablo veya sürümlü ABI ile gelir. DIM boş/unallocated/allocated ayrımı; REDIM başarısızsa eski veri/bounds/rank koruması; alias/import/forwarding aynı fiziksel ownerı izleme koşulları açık. Çok boyutta son indis en hızlı ilerleyen mevcut düzen korunur. Boyut×stride overflowu allocationdan önce reddedilir.

TYPE/STRUCT/UNION/PACK ofsetleri ortak layout otoritesindedir; hedef ABIye göre padding açık. UNIONda aktif olmayan managed alanı destroy etmemek için discriminant veya explicit unmanaged kısıt gerekir. Sahipli TYPE kopyası önce yeni alanları güvenle kurar, sonra hedefi değiştirir; copy ortasında hata eski hedefi bozmaz. BYVAL bağımsız değer, BYREF gerçek alias olmalıdır; aynı adlı ayrı native code path farklılıkları oraclela izlenir.

TUPLE eski hedef olarak korunur: sabit uzunluklu heterojen tipli değer; element_type listesi tip kimliğine dahildir. `(5,)` tek öğeli tuple önerisi, `(5)` normal ifadedir; hedef tipe göre dizi/LIST ayraç kolaylığı ile karıştırılmaz. Tuple alanları readonly değer görünümü taşır; referans elemanının nesnesi kendiliğinden immutable olmaz. Atama/call/RETURN eleman COPY/DROP semantiğini ve hizalamayı izler. Pozisyon erişimi için yeni öneri `t(0)` sabit indexidir; sonuç tipi öğe listesinden statik belirlenir. Yanlış veya dinamik tuple indexi derleme hatasıdır; heterojen tupledan sessiz ANY üretilmez. Dinamik dolaşım için açık LIST/VARIANT adaptörü kendi capabilitysiyle gerekir. Bu ek hedef tamamlanmadan yalnız parserın parantez kabulü TUPLE desteği diye sunulmaz.

## LIST, DICT ve SET

LIST sıra ve öğe değerlerini, DICT anahtar→değer bağını, SET tekillik özelliğini korur. Containerın sahipliği ile öğenin sahipliği ayrıdır. Yöntemler mutable container üzerinde shared owner/ModelD veya açık senkronizasyon kuralını izler. Silinen öğenin son güçlü referansı kalmadığında drop olur; iteratörün ödünç Current değeri, öğe yok olduktan sonra geçerli sayılmaz. Kapasite büyütme, kopya ve allocation failure state değişimini atomik yayın protokolüyle uygular.

Anahtar eşitliği ve hash birlikte tanımlanır: eşit sayılan iki anahtar aynı hash sınıfında olmalıdır. String case/normalization mevcut sözleşmeye göre; yeni dil sürümü gizli Unicode normalizasyonu yapmaz. Desteklenmeyen managed/NaN/key tipi açık ret veya ilan edilmiş provider kuralı ister; pointer bit örüntüsüyle rastgele değer eşitliği kurulmaz. Yeni literalda yinelenen sabit ve dinamik anahtar açık hata önerisi DN16dır; mevcut DICTSET overwrite davranışı aynen kalır. SET tekrarları tek üyeye iner. Literal yeni container kurar ve ancak bütün öğeler başarıyla hazırsa hedefe bağlar.

Typed koleksiyon ve nested TYPE öğeleri, kaynak metinde belirtilmiş açık geliştirme hedefleridir. Legacy mixed container v1 davranışı yeni typed container yüzünden topluca reddedilmez; yeni containerın ItemType/copy/drop capabilitysi açıkça seçilir. DATAFRAME, bu yapıların yalnız başka adı değildir; kolon schema/nullable alan/depo ownerı/row-index taşır ve TABLE köprüsüne bağlanır.

## Metin yardımcıları ve regex

U023 için yalnız “regex var” kabulü yeterli değildir. Aynı kapsam en az arama/konum, düz metin değiştirme, bölme, birleştirme, başlangıç/son/alt metin sorgusu, tekrar/ters çevirme ve biçimlendirme işlemlerinin bağımsız sözleşmesini kapsar. Bunların mevcut çekirdek adları, kaynakta yazılmış yardımcı karşılıkları ve kütüphane exportları ayrı kalır; yeni API adı registry incelemesi yapılmadan global builtin diye eklenmez.

Önerilen davranış ayrımı: düz metin replace/split deseni regex olarak yorumlamaz; regex işlemi açık regex handleı/işlemi ister. Replace soldan sağa, çakışmayan eşleşmelerle tek geçiş yapar; üretilen replacement yeniden desen aramasına sokulmaz. Split boş öğeleri koruma/çıkarma ve en çok parça sayısını açık parametre/politikayla belirler; varsayılan kaynakta mevcut yardımcıyı korur, yeni yüzey için öneri boş öğeleri korumaktır. Join öğeleri sırayla, araya tek ayraç koyarak birleştirir; örtük sayısal string dönüşümü mevcut format kuralına bağlıdır. Boş desenin ilerlemesi tanımlı değilse sonsuz döngü yerine açık hata gerekir. FORMAT locale/timezone varsayımlarını hosttan gizlice almaz; deterministik profil kullanır.

Mevcut LEN/MID/INSTR birimleri değiştirilmez. Yeni Unicode işlemleri byte/codepoint/grapheme seçimini açık sözleşmeyle taşır. Regex provider offset birimi (örneğin byte) ile dilin metin indeks birimi dönüştürülür veya etiketli açıklanır; farklı birimler aynı sayı gibi kullanılmaz. Desen Compile başarısızlığında yeni checked adaptör asıl hata/konumu Result veya tanı olarak korur; legacy Compileın 0 dönüşü arayüzü sessiz değiştirilmez. Grup metni kopya veya ownerlı slice sözleşmesine sahiptir; provider tamponu yeniden kullanıldığında eski sonuç sarkan pointer olmaz. Capture ve pattern cache kapasitesi sınırlı; girilen her farklı desen sonsuz tutulmaz.

Kabul: boş metin/desen, baş/son ayraç, bitişik ayraç, zero-length regex match, çok baytlı metin, NUL, çok grup, geçersiz desenin doğru hata konumu, eski metin yardımcılarıyla eşdeğer düz sonuç. Büyük metinde replacementı her eşleşmede tam kopyalama gibi O(n²) maliyetler ölçülür; regex kullanan küçük örneğin PASSı bütün STRINGX hedeflerini kapatmaz.

## Doğal kütüphane tipleri ve bilimsel sağlayıcılar

RATIONAL/COMPLEX/MATRIX/VECTOR/QUATERNION/TENSOR/UNIT/POLYNOMIAL vb aileler tek bir keyfi temel tip haline getirilmez. Her biri TypeId, layout/shape, işleç imzaları/sonuç türleri, conversion, equality/hash, clone/copy/drop ve hedef provider capability taşır. Matrix çarpımı scalar çarpımıyla aynı shape kuralı değildir; birim taşıyan değerlerde boyut analizi tip sözleşmesine girer. Sıfır payda, shape uyumsuzluğu, taşma veya device failure sessiz sonuç üretmez. RATIONALın v1 sabit MIR sağlayıcısı korunur; generic veya WASM providerı descriptor metnindeki isimden var sayılmaz.

Harici GSL/raylib/SDL/AI/tensor wrapperı doğal tip yüzeyiyle aynı özellik değildir. Wrapper bildirimi → export → bağımlılık yükleme → çağrı/yan etki → hata/cleanup → hedef host zinciri ayrı kabul edilir. GPU belleği, model ağırlıkları, OS handleları ve provider cacheleri yalnız dildeki 8byte handle maliyeti diye raporlanmaz. Provider version ve allocator çiftleri açık; host/backend değişimi serialize/transfer formatı gerektirir.

## Güçlü OOP ve profiller

Mevcut lexical THIS, sanal ME, taban SUPER, PROPERTY/MAGIC ve normal DELETE yolları yeniden yazılmaz. Overload/override çözümü parametre yönü, tip, ABI ve görünürlüğü birlikte denetler; dönüş tipi tek başına overload ayrımı değildir. Çoklu arayüz ve MIXIN/bileşim hedefi için aynı alan/metot adı çatışması ya açık nitelendirme/forwarding ile çözülür ya derleme hatasıdır; include sırasıyla rastgele seçim olmaz. Her physical state parçası bir kez kurulur/yıkılır; diamond durumunda layout/base kimliği kayıtta açık tutulur. Constructor sırası ve kopya/alias ömrü ortak sözleşmeden türetilir. Bu kurallar tek mixin kabulünün bütün çoklu davranışı tamamladığı anlamına gelmez.

UXClazz generatorı, compiler CLASS heap'i ve uxclz handle runtimeı ayrı kökenlerdir. Bir profil adı veya generation alanı eklenmesi bunları aynı heap haline getirmez. Geçişte açık TypeId/provider/handle adaptörü ve lifecycle gerekir. ACTOR hedefi: ownerlı durum, tipli mesaj, bounded mailbox, tek aktör içinde seri handler, açık hata/iptal ve shutdown davranışıdır. THREAD üzerinde bir fonksiyon çağırmak ACTOR kabulü değildir. Mailbox doluluk/yeniden giriş/çocuk görevi ve FFI kuralları reaktif+TASK modelini devralır; dış shared mutable alan doğrudan sızmaz. Data-parallel profil için gerçek iş bölme/birleştirme ve deterministik sonuç politikası; OWNED/BORROWED profili için gerçek transfer/borrow denetimi gerekir. Yeni profil adı ile sahte başarı üretilmez.

## K11 ve N15 — gerçek çoklu kalıtım hedefi ve elmas standardı

**K11 eski kullanıcı kararıdır:** V2 §11.12, 16 Ekim ve S-555 kaydı B seçeneğini, yani verileri ve metotlarıyla gerçek çoklu kalıtımı seçiyor. Bu hedef durumsuz MIXIN veya composition ile değiştirilmez. C aşamalı önerisi B kararının yerine konmaz. Kaynak kılavuzun bu bölümünde yazım örneklerinin açıklayıcı olduğu da belirtilir; aşağıdaki elmas/ABI ayrıntıları **N15 yeni somut önerisidir**.

Önerilen yüzey `CLASS C EXTENDS A, B`; mevcut tek tabanlı yazım ve layout korunur. Varsayılan elmas modelinde her farklı taban yolu ayrı alt nesnedir. A ve B aynı G'den türemişse C içinde G'nin iki ayrı durum kopyası bulunur; sessiz shared/virtual-base birleşimi yapılmaz. Tabanlar bildirim sırasıyla, her yol kendi atalarını önce kuracak şekilde oluşturulur; alanlar kendi sınıf bildirim sırasındadır. Yıkım tamamlanmış parçaların tam tersidir. Constructor argümanları her taban için açık bağlanır; eksik/çift taban çağrısı veya yanlış sıra ortak semantic tanı alır.

Çakışan alan/metot niteliksiz erişimde hata olur. Taban-yolu görünümü için önerilen public yazım `BASEVIEW(nesne, A)` ve taban çağrısı `SUPER[A].Metot(...)`tur; tekrarlanan G için tam path seçilir. Bu adlar capability/symbol incelemesi yapılmadan global reserved kelime olarak eklenmez. Tek ve belirsiz olmayan tabana mevcut nominal conversion korunur; iki farklı G yolu varsa implicit conversion ret, açık path gerekir. Bu iki yeni helper yüzeyi N15 inceleme önerisidir.

Her base-path dispatch slotu gerçek receiver kök kimliği + ayarlanmış taban görünümü taşır. En türemiş sınıfta aynı uyumlu imzaya sahip açık override iki parent slotuna bağlanabilir; farklı return/BYREF/ABI sözleşmeleri tek rastgele metoda birleştirilemez. Çatışmada ayrı nitelikli override gerekir; unqualified lookup ile geliş sırası seçilmez. `DELETE` hangi base-viewdan verilirse verilsin kök nesnenin gerçek en türemiş yıkımını tam bir kez yapar. Başarısız constructor ledgerı her base-path parçasını ayırır. `THIS/ME/SUPER` lexical/virtual/base anlamı bu path metadatasını tüketir.

RAM formülü: her distinct state-bearing base-path layoutu + kendi alanları + ABI hizalama/padding + paylaşılan type/path/dispatch metadata. Tek tabanlı eski nesneye gereksiz çoklu kalıtım path tablosu kopyası yüklenmez. Native x64 pointer adjustment ile JS/WASM host görünümü aynı fiziksel adres olmak zorunda değildir; alan/dispatch/ömür anlamı aynı olmalıdır. `IS/AS/INSTANCEOF` nominal type ve açık path belirsizliğini birlikte ele alır.

Kabul: iki veri taşıyan taban, aynı G'li elmasın bağımsız iki alanı, belirsiz niteliksiz erişim reddi, her path üzerinden virtual çağrı, base-view DELETE, ikinci taban kurucusunda hata ve ters rollback. U030/U031 ancak bu değer/ömür oracleları ilgili altı hedef/hostta geçince B kapsamı tamamlandı sayılır. Saf MIXIN örneğinin geçmesi bu kabulün yerine geçmez.


# BSS 1.0 — kabul, RAM, performans ve geriye uyum ölçüm modeli

Bu teslimde yeni compiler imalatı veya bu hedeflerin çalışma testi yapılmadı. Aşağıdaki kayıtlar uygulanacak kabul planıdır. Önceki hash'li ölçümler yalnız kendi tarih/kapsamlarıyla temel sağlar.

## Her özellik için kayıt şeması

```json
{
  "feature_id": "Uxxx",
  "contract_version": "BSS-1.0-review",
  "decision_refs": ["Kxx", "Nxx"],
  "baseline": {"source_sha256": "...", "compiler_sha256": "...", "runtime_sha256": "..."},
  "environment": {"engine": "AST|MIR|MIR-x64|AST-x64|JS|WASM", "host": "...", "capabilities": []},
  "case_kind": "positive|negative|cleanup|compatibility|resource|concurrency",
  "oracle": {"value": "...", "side_effect_trace": [], "error_class": null},
  "observed": {"exit": 0, "value": "...", "side_effect_trace": [], "error_class": null},
  "resources": {"allocations": 0, "peak_bytes": null, "live_owner_delta": null, "copies": 0},
  "timing": {"unit": "ns", "samples": [], "baseline_samples": [], "median_ratio": null},
  "result": "PASS|FAIL|UNSUPPORTED|NOT_RUN"
}
```

`null` ölçülmedi demektir; sıfır kabul edilmez. Oracles uygulamanın kendi döndürdüğü sayılardan kopyalanmaz. Karşılaştırılan sayı, metin, float toleransı, sıra ve hata önceden belirlenir. Fatal süreç çıkışı ile yakalanan dil hatası aynı kabul değildir. False/TRUE uXBasic karşılığı, tipli dönüş ve unsigned gösterim açık oraclea yazılır.

## Zorunlu örnek sınıfları

| Alan | En az davranışlar |
|---|---|
| Kontrol/ifade | 0/1/çok tur, normal/erken bitiş, tüm dallarda sonuç, iç içe etiket, kısa devre, yan etkinin tek değerlendirilmesi |
| Hata ve cleanup | Her edinme noktasında hata, constructor yarım kurulum, destructor ikincil hata, RETURN/BREAK/CONTINUE/EXIT/THROW/cancel ile çıkış |
| Tür/ABI | En küçük/en büyük değer, sign/range, alignment/stride, BYVAL bağımsızlık/BYREF alias, F80 gerçek mantissa, JS 2^53 sınırı ve WASM i64 |
| Koleksiyon/literal/DATA | boş/tek/çok, hedef tip, aynı anahtar/çift, yan etki sırası, nested literal, yanlış tür, etiket kapsamı, veri sonu, kısmi READ politikası |
| Iterator/stream | normal/break/hata/cancelde Close tam1, tekrarlı tüketim, mutation, retained source, REDUCE init/empty, TAKE0 |
| Task/Model D | Gerçek iki worker örtüşmesi, yarış senaryosu, aynı kaynak son tüketimi, pin/delete, iptal edilmez FFI, gruplar arası aktarım, gözlenmeyen hata |
| Kontrat/query | OLD snapshot, saflık, debug/release aynı iş yan etkileri; NULL ve schema, aggregate/empty/group/order, provider hata/ömrü |
| Reaktif/etki | bounded doluluk, unsubscribe sırasında callback, completion/error, tekrarlı disposal; effect call graph, recursion, callback, bilinmeyen FFI ve host reddi |
| META/derleyici | cache cold/hit/invalidate, generator gerçek çıktısı, malformed patch rollback, verifier zorunluluğu, include/profil etkisi, deterministic artifact |
| FFI/dosya/host | ABI type-list, bağımlılık, borçlanılmış/saklanmış pointer, allocator çiftleri, fd/handle kapanışı, eksik hostta yan etki öncesi tanı |

## Eski sistemin korunması

Mevcut kitap örnekleri, ilgili gerçek regresyon paketleri ve etkilenmiş bütün çağrı yolları baseline ile karşılaştırılır. Eski testin ret beklentisini “özellik tamamlandı” göstermek için korumak yanlış; yeni olumlu çıktı gerekir. Eski geçerli kullanıcı örneğini yalnız test filtresinden çıkararak sonuç yeşile çevirmek de yanlış. Bilinçli hata düzeltmeleri ve yeni stricter guardlar önce/sonra gerekçesiyle değişiklik kaydına işlenir.

Mevcut `TASK` döndüren FUNCTION, NULL/double DELETE, raw PTR bayt aritmetiği, snapshot/canlı ifade listesi, DECLARE isteğe bağlılığı, namespace çözümü, mevcut limit varsayılanları, EXIT/RETURN ve PROFILE davranışı doğrudan koruma örnekleridir. Geçerli adlar yeni contextual keywordlerle bozulmamalı: DATA/READ/RESTORE/YIELD/MATCH/WHERE/EFFECTS adlı değişken, rutin veya metot örnekleri testlenir.

## RAM ve hız iş yükleri

| Tür | Girdi ölçeği / ölçü |
|---|---|
| Literal ve DATA | 0/1/10³/10⁵ öğe: parse süresi, oluşturma tepe belleği, kopya, ilk hatada cleanup |
| Pointer/array/F80 | ardışık/rastgele erişim ve 0/nonzero lower: byte hesapları, mantissa korunumu, tahsis/erişim maliyeti |
| Class/generic | 1/10³ tip örneği ve 1/10⁶ nesne: artifact boyutu, type metadata paylaşımı, çağrı/boxing, canlı owner |
| Stream/query | tüketilen küçük prefix ve bütün kaynak: gerçekten lazy çalışma, O(1) zincir state veya açık buffer maliyeti, sort/group tepe |
| Task/reactive | boş/uzun iş, 1/2/çok worker, bounded kuyruk: gerçek örtüşme, p50/p95 latency, tepe ve iptal sonrası kaynak |
| META/MIR | cold/hit/tek dosya değişimi: compiler tepe belleği, invalidation kapsamı, cache doğru yeniden üretim |

Ölçekler örnek workload önerisidir; makinenin kapasitesine uygun üst sınır manifestte yazılır. RAM toplamı provider/JIT/worker baseline'ından ayrılır. İş bitiminde yüksek process RSS tek başına sızıntı kanıtı değildir; canlı sahiplik/FD/handle farkı ve tekrar koşu büyümesi birlikte değerlendirilir. Ölçüm aracı etkisi kaydedilir. Güvenlik kontrolü kaldırılarak hız kazanımı kabul edilmez.

## İmalat kapısı

Bir U kartı için PLAN → KONTRAT-GÖZDEN-GEÇİRİLDİ → PARSER/BINDER → LOWERING/VERIFY → PROVIDER → OLUMLU-KABUL → HATA/ÖMÜR → GERİYE-UYUM → RAM/HIZ → HEDEF-KAPSAMI-TAM aşamaları kayıtlanır. Her aşama ayrı kanıt ister; bütün alan aynı anda yeşil yapılmaz. Kısmi feature hedef listesinde kalır ve tamamlandı diye sunulmaz.


# BSS 1.0 — davranış örnekleri ve beklenen sonuçlar

Bu sayfa hedef sözleşmesinin örnekleridir. Yeni sözdizimi örnekleri mevcut compiler'da çalıştırılmış kabul değildir. YIELD/OLD ve yeni tipler N kararlarının inceleme önerisidir. Eski kullanıcı kararları ayrıca belirtilir.

## 1 — onaylı etiketli DATA/READ/RESTORE hedefi

```basic
Sayilar:
    DATA 10, 20, 30
Diger:
    DATA 40

DIM a AS I32
DIM b AS I32
RESTORE Sayilar
READ a, b
PRINT a; " "; b
READ a
READ b
PRINT a; " "; b
RESTORE
READ a
PRINT a
```

Beklenen sıralı değerler: `10 20`, `30 40`, `10`. Etiket bitince veri akışı durmaz; sıradaki etiketin verilerine devam eder. Bir sonraki öğe tükendiğinde açık hata vardır. Dizi ve koleksiyon doldurma READ+mevcut LISTADD/DICTSET/SETADD ile yapılır; ayrı bir veri motoru kurulmaz. Yanlış etiket derleme hatası; başka modülün etiketine geçiş yoktur. İlk hedefte görevde READ/RESTORE açık ret; bu gelecek task-local cursor genişlemesini iptal etmez.

## 2 — onaylı üç ayraç ve hedef tipi

```basic
DIM l1 AS LIST = [1, 2, 3]
DIM l2 AS LIST = (1, 2, 3)
DIM l3 AS LIST = {1, 2, 3}
DIM s AS SET = {1, 1, 2}
DIM d AS DICT = {"a": 10, "b": 20}
DIM a(2) AS I32 = {10, 20, 30}
```

Üç LIST de aynı öğe değerlerini taşır, farklı koleksiyon kimliğine sahiptir. SET iki üyeli; DICT iki anahtarlıdır. Diziye yalnız boyut/tip uyumlu üç öğe yazılır. Başka bir değişken eski `l1`i gösteriyorsa `l1=[4]` o eski koleksiyonu değiştirmez; l1 yeni nesneye bağlanır.

```basic
' Geçersiz hedef: sayı dizi değildir
DIM a(2) AS I32 = {10, 20}
' Sabit anahtar tekrarı açık hata
DIM d AS DICT = {"a": 1, "a": 2}
```

Parantezli `(5)` mevcut skaler ifadedir; tek öğeli seri `(5,)` olarak ayrılır. İç literal hedefi bilinmiyorsa kaynak S-551'in nested ayraç kuralları kullanılır; hedefi olmayan üst düzey literal için otomatik yeni TUPLE uydurulmaz. TUPLE kendi kartıyla sonradan gerçek tip/lifecycle kazanır. Çok satır ve scalar array fill kararları yeni seçim olarak kaynakta açıkça ayrılır.

## 3 — mevcut EACH davranışı korunur

```basic
DIM a AS I32 = 10
DIM x AS I32
FOR EACH x IN a, a + 5, a + 20
    PRINT x
    a = 100
NEXT
```

Mevcut beklenen değerler `10, 15, 30`. Aynı gövde `DO EACH ... LOOP` olduğunda `10, 105, 120`. Bu ayrım eski kullanıcı örneğini değiştirmeden generic iterator/stream üzerine taşınır. Buradaki snapshot “her nesnenin bütün içeriği deep clone” anlamına gelmez.

## 4 — değer-WHILE; N01 YIELD önerisi

```basic
DIM i AS I32 = 0
DIM sonuc AS I32
sonuc = WHILE i < 3
    i = i + 1
    IF i = 2 THEN BREAK VALUE 20
ELSE
    YIELD 0
WEND
PRINT sonuc
```

Hedef çıktı `20`; ELSE çalışmaz. Erken BREAK kaldırılırsa normal bitiş sonucu `0`; koşul en başta yanlışsa da `0`. ELSE'de normal biten her dal sonuç üretir. ELSE'den RETURN kullanılırsa fonksiyon terk edilir; bu yol loop sonucu oluşturmak zorunda değildir. Değer gerektiren BREAK değersizse açık derleme hatasıdır. Atlanmış ELSE veya ELSE'nin bir normal dalında eksik YIELD açık tanıdır.

## 5 — anonim PIPE; N01 önerisi

```basic
DIM girdi AS I32 = 4
DIM sonuc AS I32
sonuc = PIPE girdi
    DIM x AS I32 = INPUT
    IF x < 0 THEN YIELD 0
    YIELD x * 2
END PIPE
PRINT sonuc
```

Hedef çıktı `8`. N01 YIELD yalnız en yakın değer bloğunu tamamlar; RETURN fonksiyonu tamamlar. İçte normal döngüdeki BREAK o döngüyü hedefler. Mevcut adlandırılmış `PIPE F(...) ... END PIPE` ve `|>` çağrı davranışı korunur. INPUT'ın console INPUT deyimiyle karışmaması contextual binding ile çözülür; tek global isim yasağıyla mevcut program bozulmaz.

## 6 — Option/Result ve MATCH hedefi

```basic
DIM r AS RESULT OF I32, STRING
r = Ok(42)
MATCH r
    CASE Ok(v) THEN PRINT v
    CASE Err(e) THEN PRINT e
END MATCH
```

Hedef çıktı `42`; yalnız seçilen kol çalışır. Err kolu yok ve kapsayıcı varsayılan desen de yoksa exhaustiveness hatası. Başarısız pattern değişkenleri dışarıya sızmaz. Resultın payloadı kontrolsüz doğrudan okunamaz. V1 record biçimli RATIONAL'ın generic/match desteği yalnız descriptor adı eklenerek tamamlanmaz.

## 7 — stream terminali ve yan etki sırası; N05/N06

```basic
' Hedef program parçası; sayilar LIST/iterator kaynağıdır
DIM toplam AS I32
toplam = sayilar.MAP(x => x * 2).FILTER(x => x > 4).REDUCE(0, (a,b) => a+b)
```

Kaynak `1,2,3,4` ise hedef değer `14`. MAP/FILTER tüketimden önce çalışmaz; REDUCE bir I32 sonuç üretir, stream döndürmez. Kaynak boşsa init `0` sonuçtur. TAKE0 kaynaktan öğe talep etmez; kaynak edinildiyse ömrü sözleşmeye göre kapanır. BYREF capture kaynak ömrünü aşarsa reddedilir veya açık ownerlı modele taşınır; otomatik dangling pointer oluşmaz.

## 8 — kontrat, OLD ve saf koşullar; N07

```basic
' Hedef METHOD gövdesi; bakiye I64 sınıf alanı ve invariant bakiye>=0
METHOD Cek(miktar AS I64) AS BOOLEAN
    REQUIRES miktar > 0
    ENSURES RESULT = (OLD(bakiye) >= miktar)
    ENSURES bakiye = OLD(bakiye) - IFF(RESULT, miktar, 0)
    IF bakiye < miktar THEN RETURN FALSE
    bakiye = bakiye - miktar
    RETURN TRUE
END METHOD
```

Önce bakiye 100, miktar 60: sonuç TRUE, yeni bakiye 40; bütün son koşullar doğru. Miktar 160: sonuç FALSE ve bakiye 100. Koşullarda PRINT/ağ/dosya/mutable yan etki yoktur. Kontroller kapalı profilde bu nedenle program işi değişmez. NaN/float eşitliği gereken başka sözleşmelerde tolerans veya kesin sayısal tip açıkça seçilir.

## 9 — hata ve iptal kabul örneği

```text
Kaynak edinme izi: dosya aç → iterator oluştur → kilit edin → işlem
RETURN/BREAK/THROW/cancel çıkış izi: kilit bırak → iterator Close → dosya kapat
Beklenen: her kaynak tam bir kez bırakıldı; birincil hata korundu.
Close ikinci hata üretiyorsa dosya yine kapanır ve Close hatası ek hata kaydına girer.
```

Bu yeni structured davranış mevcut fatal Model D hatalarının TRY tarafından yakalanacağı garantisi değildir. Eski fatal yol korunur; yeni adaptör ayrı kabul edilir. İptal isteği dış FFI çağrısını hemen kesemez; join gerçek tamamlanmayı bekler. Gerekliyse timeout yalnız beklemeyi bildirir, canlı kaynak sahipliğini ortadan kaldırmaz.

## 10 — typed PTR ile raw PTR ayrımı; N13

```basic
' Hedef typed pointer; mevcut parserda henüz doğru bağlanmıyor
DIM a(1) AS I32
DIM p AS PTR TO I32
p = VARPTR(a)
PRINT (p + 1) = (VARPTR(a) + 4)
```

Hedef `-1`; ham `PTR+1` yine bir bayt ilerler. PTR TO tanımı element scale sağlar, otomatik bounds/generation güvenliği sağlamaz. Checked REF başka bir modeldir. Eski sayısal PTR'yi REF gibi kabul edip aynı adrese yeni nesne yerleştiğinde eski nesneye erişim verilmez.

## 11 — FFI mevcut davranışı ve yeni ömür standardı

```basic
DIM pid AS U32
pid = CALL(API, "kernel32", "GetCurrentProcessId", U32)
PRINT pid > 0
```

Bu program mevcut önceki kabulde dört yerel yolda `-1` üretmiştir; bu teslimde yeniden koşuldu denmez. JS/WASM aynı OS APIye sağlayıcısız erişemez. Yeni FFI ömür kuralı, senkron çağrı süresince borçlanan pointer ile daha sonra callbackte saklanan pointerı ayırır. Global güvenlik modunu gevşetmek bir dil/provider düzeltmesi sayılmaz.


# Kaynak kapsamı ve eksilmeme denetimi

44 alan,35 komut ailesi,23 paradigma ve26 V2 bölümü U kartlarına bağlandı. Bu mekanik kapsama ek olarak ayrıntılı sözleşmeler ve çapraz örnekler incelenir; sayı formal semantik eksiksizlik kanıtı değildir.

| Küme | Kaynak | Açıklama | Kartlar |
|---|---|---|---|
| v2_44 | V2-01 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]] |
| v2_44 | V2-02 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U005]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U088]] |
| v2_44 | V2-03 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U006]] |
| v2_44 | V2-04 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007]] |
| v2_44 | V2-05 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U008]] |
| v2_44 | V2-06 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U010]] |
| v2_44 | V2-07 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U011]] |
| v2_44 | V2-08 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025]] |
| v2_44 | V2-09 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U020]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U021]] |
| v2_44 | V2-10 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U022]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U023]] |
| v2_44 | V2-11 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]] |
| v2_44 | V2-12 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063]] |
| v2_44 | V2-13 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U065]] |
| v2_44 | V2-14 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028]] |
| v2_44 | V2-15 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U027]] |
| v2_44 | V2-16 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U026]] |
| v2_44 | V2-17 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U014]] |
| v2_44 | V2-18 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]] |
| v2_44 | V2-19 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U016]] |
| v2_44 | V2-20 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029]] |
| v2_44 | V2-21 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U034]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]] |
| v2_44 | V2-22 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U030]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U031]] |
| v2_44 | V2-23 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U032]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U033]] |
| v2_44 | V2-24 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]] |
| v2_44 | V2-25 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U037]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U039]] |
| v2_44 | V2-26 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U038]] |
| v2_44 | V2-27 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061]] |
| v2_44 | V2-28 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U056]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057]] |
| v2_44 | V2-29 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]] |
| v2_44 | V2-30 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U045]] |
| v2_44 | V2-31 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U039]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040]] |
| v2_44 | V2-32 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U046]] |
| v2_44 | V2-33 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U047]] |
| v2_44 | V2-34 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U049]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U050]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U051]] |
| v2_44 | V2-35 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052]] |
| v2_44 | V2-36 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041]] |
| v2_44 | V2-37 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U074]] |
| v2_44 | V2-38 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U043]] |
| v2_44 | V2-39 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U044]] |
| v2_44 | V2-40 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U017]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U018]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U019]] |
| v2_44 | V2-41 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U008]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]] |
| v2_44 | V2-42 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U085]] |
| v2_44 | V2-43 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U067]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U068]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U071]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U073]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U074]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U077]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U083]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U084]] |
| v2_44 | V2-44 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U005]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U086]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U087]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U088]] |
| commands_35 | CMD-01 | FOR EACH / DO EACH | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063]] |
| commands_35 | CMD-02 | CONTINUE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]] |
| commands_35 | CMD-03 | BREAK / EXIT / ELSE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]] |
| commands_35 | CMD-04 | Değer-WHILE / WEND | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069]] |
| commands_35 | CMD-05 | Etiketli BREAK/CONTINUE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]] |
| commands_35 | CMD-06 | IIterator<T> / Close | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064]] |
| commands_35 | CMD-07 | OPTION OF / RESULT OF | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066]] |
| commands_35 | CMD-08 | WHILE LET / ELSE LET | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U067]] |
| commands_35 | CMD-09 | MATCH / CASE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U068]] |
| commands_35 | CMD-10 | STREAM / SNAPSHOT / TO LIST | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076]] |
| commands_35 | CMD-11 | MAP / FILTER / REDUCE / TAKE / SKIP | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U077]] |
| commands_35 | CMD-12 | Lambda => / captures | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075]] |
| commands_35 | CMD-13 | WITH GUARD / MAX_ITER/MAX_MS/MAX_SIZE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U071]] |
| commands_35 | CMD-14 | CLASS<T> / WHERE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072]] |
| commands_35 | CMD-15 | %%GENERIC_MODE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U073]] |
| commands_35 | CMD-16 | RATIONAL<T> / generic LIBTYPE / variants | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U074]] |
| commands_35 | CMD-17 | FOR AWAIT | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]] |
| commands_35 | CMD-18 | SUPERVISOR / FAIL_FAST / COLLECT_ERRORS | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]] |
| commands_35 | CMD-19 | TASKGROUP / ADD / JOIN / CANCEL | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]] |
| commands_35 | CMD-20 | EVENT / PIPE / THREAD / PARALEL / SLOT / TRIGGER | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061]] |
| commands_35 | CMD-21 | Adlandırılmış PIPE / \|> | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U021]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061]] |
| commands_35 | CMD-22 | Anonim PIPE ifadesi / INPUT / OUTPUT | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080]] |
| commands_35 | CMD-23 | ASSERT / TRY / THROW / FINALLY | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]] |
| commands_35 | CMD-24 | REQUIRES / ENSURES / INVARIANT / RESULT | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]] |
| commands_35 | CMD-25 | %%CONTRACTS / %%PROFILE | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]] |
| commands_35 | CMD-26 | TABLE / FROM / WHERE / SELECT / JOIN / GROUP / ORDER | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082]] |
| commands_35 | CMD-27 | OBSERVABLE / SUBSCRIBE / EMIT | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U083]] |
| commands_35 | CMD-28 | EFFECTS | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U084]] |
| commands_35 | CMD-29 | DATA / READ / RESTORE label | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U017]] |
| commands_35 | CMD-30 | LIST/DICT/SET için (), [], {} | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U016]] |
| commands_35 | CMD-31 | CALL(API, ...) / CALL(DLL, ...) | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040]] |
| commands_35 | CMD-32 | String / uxregex / STRINGX | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U022]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U023]] |
| commands_35 | CMD-33 | Programlanabilir META / typed QUERY | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U049]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U050]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U051]] |
| commands_35 | CMD-34 | Tek MIR / tüm hedeflerde aynı anlam | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]] |
| commands_35 | CMD-35 | TYPE/ARRAY/MemoryRef/PTR/F80 | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U011]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U037]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U038]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U039]] |
| paradigms_23 | 1 | Prosedürel | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025]] |
| paradigms_23 | 2 | Yapısal | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]] |
| paradigms_23 | 3 | Özyinelemeli | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024]] |
| paradigms_23 | 4 | Nesne yönelimli | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U030]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U031]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U032]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U033]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U034]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]] |
| paradigms_23 | 5 | Olay güdümlü | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060]] |
| paradigms_23 | 6 | Eşzamanlı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U056]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]] |
| paradigms_23 | 7 | Veri akışı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U021]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080]] |
| paradigms_23 | 8 | Sistem programlama | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U037]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U038]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U039]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040]] |
| paradigms_23 | 9 | Bilimsel | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U010]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U043]] |
| paradigms_23 | 10 | Veri odaklı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U011]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U016]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U017]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082]] |
| paradigms_23 | 11 | Meta programlama | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U046]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U047]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U049]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U050]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U051]] |
| paradigms_23 | 12 | Modüler | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U045]] |
| paradigms_23 | 13 | Web/host | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]] |
| paradigms_23 | 14 | Fonksiyonel | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U077]] |
| paradigms_23 | 15 | Hata-güvenli | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U067]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U068]] |
| paradigms_23 | 16 | Jenerik | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U073]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U074]] |
| paradigms_23 | 17 | Asenkron | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]] |
| paradigms_23 | 18 | Kapsam-güvenli eşzamanlılık | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]] |
| paradigms_23 | 19 | Reaktif | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U083]] |
| paradigms_23 | 20 | Kontrat tabanlı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]] |
| paradigms_23 | 21 | Tablo programlama | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082]] |
| paradigms_23 | 22 | Etki/yetenek | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U084]] |
| paradigms_23 | 23 | Pipeline blok | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080]] |
| chapters_26 | 0 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U085]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U087]] |
| chapters_26 | 1 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]] |
| chapters_26 | 2 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U005]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U088]] |
| chapters_26 | 3 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U006]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U045]] |
| chapters_26 | 4 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U008]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U010]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U014]] |
| chapters_26 | 5 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U011]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U026]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028]] |
| chapters_26 | 6 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U020]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U021]] |
| chapters_26 | 7 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U065]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U071]] |
| chapters_26 | 8 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U026]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U027]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028]] |
| chapters_26 | 9 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U022]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U023]] |
| chapters_26 | 10 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U011]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U014]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U016]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U017]] |
| chapters_26 | 11 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U030]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U031]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U032]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U033]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U034]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]] |
| chapters_26 | 12 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]] |
| chapters_26 | 13 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U017]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U018]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U019]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U044]] |
| chapters_26 | 14 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U037]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U038]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U039]] |
| chapters_26 | 15 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U056]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]] |
| chapters_26 | 16 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U045]] |
| chapters_26 | 17 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U046]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U047]] |
| chapters_26 | 18 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U049]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U050]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U051]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052]] |
| chapters_26 | 19 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U074]] |
| chapters_26 | 20 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U010]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U023]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U033]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U043]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U044]] |
| chapters_26 | 21 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U008]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U059]] |
| chapters_26 | 22 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U067]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U068]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U077]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U079]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U083]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U084]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U085]] |
| chapters_26 | 23 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U085]] |
| chapters_26 | 24 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U085]] |
| chapters_26 | 25 | V2 kaynak bölümü/alanı | [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U086]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U087]], [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U088]] |


# Kaynak, sürüm ve test durumu

Bu teslim bir tasarım ve uygulama standardıdır. Compiler kodu değişmedi; yeni dil örnekleri bu teslimde çalıştırılmadı. 3–4 Kasım tarihli ölçümler yalnız kendi kapsamlarıyla kullanılır.

| Kaynak | SHA-256 | Korunan kopya |
|---|---|---|
| [uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md>) | f2a26b85d1ff035c6c58bca7da5a241d67cd4599b2f611a99dafbb9062a6135c | [f2a26b85d1ff-uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/f2a26b85d1ff-uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md>) |
| [UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/docs/tasarim/UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md>) | 1f340f735e21231de9dda21e14d39c8ad25b5fcca77bdf3adcf66ce6c70c4dae | [1f340f735e21-UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/1f340f735e21-UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md>) |
| [S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/ai_koordinasyon/S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md>) | 726756836ed2862b349281be6750e08f6464e01b9c2420e1acba2edacba233b0 | [726756836ed2-S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/726756836ed2-S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md>) |
| [UXB_META_KOMUT_KATALOGU_PLAN_20261020.json](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json>) | 8b9571019fee8c3da37132905606ce92f855398a58f9a10e23eddd99e01a6bce | [8b9571019fee-UXB_META_KOMUT_KATALOGU_PLAN_20261020.json](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/8b9571019fee-UXB_META_KOMUT_KATALOGU_PLAN_20261020.json>) |
| [DeepSeek-20261104-Gorunen-Metin.txt](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/DeepSeek-Iki-Plan-20261104/DeepSeek-20261104-Gorunen-Metin.txt>) | cf865d10eacbfaf22cb8e06f4889aeffcdf3ed77be874353f8995e1ee966ce91 | [cf865d10eacb-DeepSeek-20261104-Gorunen-Metin.txt](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/cf865d10eacb-DeepSeek-20261104-Gorunen-Metin.txt>) |
| [TUM-SISTEM-KARSILASTIRMA.json](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/V2-TUR1-19-Tam-Sistem-20261103/TUM-SISTEM-KARSILASTIRMA.json>) | 154dcde280718038532c7ab13c7c70a78676437bdfdbcfdfa4dfcbbeb852d320 | [154dcde28071-TUM-SISTEM-KARSILASTIRMA.json](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/154dcde28071-TUM-SISTEM-KARSILASTIRMA.json>) |
| [KOMUT-MATRISI.json](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/DeepSeek-Iki-Plan-20261104/KOMUT-MATRISI.json>) | e7414bfdc886b0f11e509e5c0bc2318947c61543fcca9753740d41b310ae6fc2 | [e7414bfdc886-KOMUT-MATRISI.json](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/e7414bfdc886-KOMUT-MATRISI.json>) |
| [PARADIGMA-23.json](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/DeepSeek-Iki-Plan-20261104/PARADIGMA-23.json>) | 2b16e2c46945763c735f0faa9a78e46794afc03770cfefac8beddb41c16e7e4e | [2b16e2c46945-PARADIGMA-23.json](<C:/Users/mete/Downloads/mete-beyin/60-Kaynak-Dosyalar/uXBasic/Birlesik-Sistem-20261104/2b16e2c46945-PARADIGMA-23.json>) |


Canlı kod için önceki [CANLI-KOD-KANITLARI.json](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/V2-TUR1-19-Tam-Sistem-20261103/CANLI-KOD-KANITLARI.json>) ve [DOGRULAMA.json](<C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/DeepSeek-Iki-Plan-20261104/DOGRULAMA.json>) kullanıldı. Protected kaynakların yeni hash denetimi DOGRULAMA.json içinde sonuçlanır. Taslak dil ve bellek çalışmaları ayrı inceleme ile birleştirildi; ortak karar önceliği ve son kullanıcı C01–C03 kuralları üstün.

DD-001–043 revizyon izi: [[10-Projeler/uxbasic/40-Tasarimlar/20261104-DeepSeek-Iki-Plan/KARAR-IZI-DD001-043]].

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KAPSAM-VE-KAYNAK-ESLEMESI]]


# Ayrıntılı özellik kartları

# U001 — Karar önceliği ve kaynak kimliği

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Son doğrudan kullanıcı kararı eski örnek ve öneriye üstündür; kaynak önceliği sürümlü tutulur.
- DD numarası belge+sürüm+bölüm olmadan tek karar sayılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Çalışan geniş dil var; açık ret çalışan özellik sayılmaz.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Karar izleri compiler/proje metadatasıdır; her runtime nesnesine karar alanı eklenmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- BREAK→ELSE eski kaydı C01 ile birlikte verildiğinde etkin sonuç ELSE yok olur.
- DD041 grammar ve DD041 PIPE farklı sürümlü kayıtlar olarak kalır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

Bağımlı yeni U kartı yok; mevcut koruma tabanı gerekir.

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-01", "v2_section": "0–1", "issue_refs": "S-030/S-118/S-136"}


# U002 — Geriye uyum ve eski program sözleşmesi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Belgeli eski programların değer/stdout/exit ve yan etki sırası korunur.
- Yeni sözdizimi eski geçerli kimlikleri bağlam dışında yeniden yorumlamaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Çalışan geniş dil var; açık ret çalışan özellik sayılmaz.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kapalı yeni özellik eski runtime yoluna zorunlu heap/capture/queue tahsisi eklemez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- data/read/restore adlı değişken ve Read metodu eski sonuçlarını verir.
- TASK döndüren eski FUNCTION yeni blanket escape hatasına dönüşmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001 | U001]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-01", "v2_section": "0–1", "issue_refs": "S-030/S-118/S-136"}


# U003 — Ortak tanı ve hata kodları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Tanı kararlı kod ve özgün kaynak konumu taşır; INCLUDE/PP/generator kökeni korunur.
- Birincil hata cleanup hatasıyla örtülmez; ikincil hata zincire eklenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Çalışan geniş dil var; açık ret çalışan özellik sayılmaz. / Rutin THROW AST/MIR/native/JSde yakalanıyor; legacy ve numeric WASM ret.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Hata metni/origin zinciri yalnız gerektiğinde kurulur; owned hata son gözlemci bitmeden kapanmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Tanımsız yordam bütün yollarda aynı UXB_UNDEFINED_ROUTINE ailesini ve çağrı yerini gösterir.
- THROW A ardından kapatma THROW B örneğinde A birincil, B ilişkili hata olarak görülür.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001 | U001]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-01", "v2_section": "0–1", "issue_refs": "S-030/S-118/S-136"}
- {"matrix_id": "V2-24", "v2_section": "12", "issue_refs": "S-160/S-193/S-444"}
- {"command_family": 23}


# U004 — CLI, build ve çıktı izolasyonu

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- CLI bayrağı belirtilen fazda gerçek etki üretir; dosya oluşması tek başına başarı değildir.
- Derleyici/program/kanıt çıktıları out-root ile ayrılır; başka çalışmanın girdisi ezilmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

uxb.cmd33/runtime7, --out-root, rapor ve derleme araçları var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Scratch, derlenmiş kod ve bağımlı DLL maliyetleri ayrı sayılır; her program için gereksiz büyük DLL çoğaltması zorunlu değildir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İki ayrı out-root aynı adlı programları birbirinden bağımsız üretir.
- sem komutu programı yürütmez ve sahte başarılı çalışma raporu doldurmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001 | U001]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-02", "v2_section": "2", "issue_refs": "S-024/S-027/S-028/S-072/S-117"}


# U005 — İndeks, derleme hızı ve ölçüm bütçeleri

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Sembol/ad indeksi yetkili AST/semantic revisiona bağlıdır.
- Lookup hızlandırması ad görünürlüğünü/arity seçimini/tanıyı değiştiremez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

uxb.cmd33/runtime7, --out-root, rapor ve derleme araçları var. / Yerel araçlar var; doküman198 cache eski14/25Ekim sonuçlarından üretiliyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

O(sembol) indeks hedeflenir; eski revisionlar sınırsız cachete birikmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 1000 sorguluk program eski sonuç oracleını korur; süre ve peak RAM ayrıca raporlanır.
- INCLUDE veya yordam imzası değişince eski indeks geçersizleşir; stale sembol bulunmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004 | U004]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-02", "v2_section": "2", "issue_refs": "S-024/S-027/S-028/S-072/S-117"}
- {"matrix_id": "V2-44", "v2_section": "Geliştirme araçları", "issue_refs": "S-072/S-117/S-118/S-703"}


# U006 — Unicode adlar ve bağlamsal anahtar sözcükler

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Türkçe/Unicode adlar mevcut kanıtlanmış katlama kuralını korur; yeni normalization sessiz eklenmez.
- Yeni anahtar sözcükler yalnız doğru grammar bağlamında özeldir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ekim Türkçe ad/undefined-call düzeltmeleri ve namespace binder var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Normalize ad ve özgün yazım compilerda paylaşılabilir; runtime locale tablosu zorunlu değildir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Türkçe adlı yordamın tanım/çağrı/namespace örnekleri aynı değeri verir.
- DIM data AS I32 ve METHOD Read() DATA/READ özelliği eklendikten sonra da çalışır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002 | U002]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-03", "v2_section": "3", "issue_refs": "S-329/S-579"}


# U007 — Skaler tipler, cast ve daraltma

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Tip adıyla integer dönüşümü keser; CINT, FIX ve INT mevcut ayrımlarını korur.
- Explicit genişlik/wrap ile örtük atama daraltması farklı denetlenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Temel dönüşüm programı AST/MIR/native/JSde doğru.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Primitive dönüşüm boxing gerektirmez; geniş/managed dönüşüm ilgili provider ömrünü izler.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- I32(3.9),I32(-3.9),CINT(3.5),CINT(2.5),FIX(-3.9),INT(-3.1) sonucu3,-3,4,2,-3,-4 olur.
- U8(300),I8(200),U8(-1),I16(70000),U32(-1) sonucu44,-56,255,4464,4294967295 olur.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002 | U002]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-04", "v2_section": "4", "issue_refs": "S-077/S-088/S-176/S-506"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U008 — Kesin I64/U64 ve radix sayılar

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Literal türü ortak ayrıştırıcıda belirlenir; hex içindeki E float işareti sayılamaz.
- I64/U64 işlemi ve HEX hedefte tam bit genişliğini korur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

AST/MIR/iki native seçimde örnek doğru; JS Number kaybı, WASM i32 literal hatası var. / WASM F32/F64/STRING ve host OOP var; geniş integer ve bazı hizmetler açık.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Yerel8byte temel ile JS BigInt/WASM i64 taşıma ek maliyeti ayrı ölçülür; bit kaybı tasarruf sayılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- U64 9007199254740993,+2,HEX sonuçları9007199254740993,9007199254740995,20000000000001 olur.
- 0xFE ve &HFE integer254 sayılır; U64 üst yarı CDBL dönüşümü pozitiftir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U020 | U020]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-05", "v2_section": "4,6,21; TUR16-A", "issue_refs": "S-078/S-085/S-089"}
- {"matrix_id": "V2-41", "v2_section": "21", "issue_refs": "S-030/S-078/S-085/S-089/S-630"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U009 — F80/F128 gerçek değer taşıma

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- F80 payload/align/stride alanları ayrıdır; mevcut10/16/16 temeli korunur.
- Scalar/dizi/argüman/RETURN/FFI yolu geniş floatı Doublea sessiz indirmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Harici sayısal runtime/ABI var; F80 payload10/align16/stride16. AST raw array yolu F80i Double okuyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

10byte değer ve16byte hücre ayrıdır; F12816byte payload ABIye uyar; ara Double hassasiyet kaybı yaratamaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Kesin girdiden kurulan F80 9007199254740993 scalar→array→yordam→sonuç yolunda tam kalır.
- İki F80 hücresi16byte stride ile bağımsızdır; sınır dışı erişim açık tanıdır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-06", "v2_section": "4,14,20", "issue_refs": "S-079/S-091/S-092/S-112"}
- {"command_family": 35}
- {"paradigm_id": 9}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U010 — BIGINT/BIGF/BALL sayısal yaşamı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- BIGINT tam değer, BIGF/BIGD seçilen hassasiyet/yuvarlama, BALL kapsama semantiğini korur.
- Handle kopyası ile bağımsız sayısal kopya ayrılır; retain/drop dengelenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Harici sayısal runtime/ABI var; F80 payload10/align16/stride16. AST raw array yolu F80i Double okuyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Handle boyutu tüm sayısal payload değildir; provider allocation ve precision kapasitesi peak RAMe eklenir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- BIGINT 2^100+1 aritmetik/metin roundtripten tam döner.
- BYVAL büyük sayı kopyası değişince özgün etkilenmez; construct/copy/drop dengesi kapanışta sıfır ek kaynak bırakır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U009 | U009]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041 | U041]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-06", "v2_section": "4,14,20", "issue_refs": "S-079/S-091/S-092/S-112"}
- {"paradigm_id": 9}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U011 — DIM/REDIM, alt sınır ve rank

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Descriptor veri/rank/alt-üst sınır/stride taşır; boş ve unallocated durumları ayırır.
- REDIM doğrulama bitmeden eski descriptorü bozmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

TUR5–12 birçok scalar/TYPE[] ve JS shape kökünü düzeltmiş.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Başlık+rank metadata+capacity*stride hesaplanır; boyut çarpımı overflowu tahsisten önce yakalanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Alt sınır5 olan2hücrede a(5)/a(6) doğru, a(4)/a(7) sınır hatasıdır.
- Başarısız REDIM sonrası eski veri/rank/bounds aynıdır; boş erişim çökmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-07", "v2_section": "5,10; TUR1–12", "issue_refs": "S-097/S-101/S-103/S-720/S-721"}
- {"command_family": 35}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U012 — TYPE/STRUCT/UNION, PACK ve aggregate ABI

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- TYPE/STRUCT/UNION alan ofseti ve PACK tek layout sözleşmesinden çıkar.
- TYPE[] argüman descriptorü çağrı frameine aittir; recursion statik descriptor paylaşmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ortak TypeLayoutStrideOfGlobal ve iki native tüketicisi var. / STRUCT/UNION boyut/ofset örneği6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Padding dahil stride layouttan gelir; scalar-only çağrıya gereksiz aggregate descriptor alanı eklenmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 4/12byte layoutlu TYPE dizilerinde ikinci elemanın alanı doğru okunur.
- Recursive TYPE[] forwarding caller bounds/aliası korur; UNION overlay beklenen offseti izler.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-08", "v2_section": "8,10; TUR6–8", "issue_refs": "S-097/S-103/S-134"}
- {"matrix_id": "V2-18", "v2_section": "10", "issue_refs": "S-103/S-134/S-442"}
- {"command_family": 35}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U013 — Sahipli alan içeren TYPE kopya ve kapanışı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Managed alanlı TYPE için bitcopy yeterli değildir; alan COPY/RETAIN/CLONE/DROP kuralı uygulanır.
- Yarım kurulum yalnız kurulmuş alanları ters sırada kapatır; hedef erken yayınlanmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ortak TypeLayoutStrideOfGlobal ve iki native tüketicisi var. / STRUCT/UNION boyut/ofset örneği6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Owned alanların sahiplik kenarları izlenir; copy boyunca kaynak tutulur; nested graph double free üretmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İkinci alan kurucusu hata verirse birinci alan destructorü1kez, kurulmamış alanınki0kez çalışır.
- BYVAL/RETURN aggregate ömrü sonunda owned allocation sayacı baselinea döner.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041 | U041]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-08", "v2_section": "8,10; TUR6–8", "issue_refs": "S-097/S-103/S-134"}
- {"matrix_id": "V2-18", "v2_section": "10", "issue_refs": "S-103/S-134/S-442"}
- {"command_family": 35}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U014 — Nominal ENUM ve taban genişliği

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- ENUM nominal tip ve underlying genişliğini korur.
- Farklı enumlar aynı sayısal değerden ötürü örtük aynı tipe dönüşmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Enum tipli değişken/SELECT örneği6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Underlying payload/align layouttan; nominal kimlik compiler metadatasıdır, hücre başına type-object zorunlu değildir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Enum değişkeni SELECT CASEte doğru kola girer; namespace member çözümü tutarlıdır.
- Yanlış enum örtük ataması/aralık dışı sabiti açık tanılanır; sessiz taşma olmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-17", "v2_section": "10", "issue_refs": "S-189"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U015 — LIST/DICT/SET sahiplik ve yöntem sözleşmesi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- LIST sıra/tekrar, SET tekillik, DICT anahtar→değer bağını equality/hash sözleşmesiyle korur.
- TUPLE ve DATAFRAME ayrı açık alt kapsamdır; koleksiyon kabulü bunları tamamlamaz.
- TUPLE ve DATAFRAME eski veri modeli hedefleri açık alt kapsamdır; LIST/DICT/SET kabulü bunları kapanmış saymaz. TUPLE kendi layout/immutable değer/kopya/erişim kabulüyle sürümlü eklenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Runtime/kütüphane koleksiyonları var; graf ve regex örnekleri bunlarla birlikte çalıştı.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Capacity/bucket/eleman payload ayrıdır; TUPLE immutable temsil ve DATAFRAME kolon ömrü ayrıca tasarlanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- LISTe1,1 eklenince2öğe, SETe1,1 eklenince1üye; DICT güncellemesi eski owned değeri doğru kapatır.
- Clone/iterasyon/mutasyon örnekleri seçilmiş alias/snapshot kuralına uyar; elemanlar tam bir kez kapanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U013 | U013]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-19", "v2_section": "10", "issue_refs": "S-031/S-112/S-135"}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U016 — Hedef tipli (), [], {} veri sabitleri

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Hedef tipi bilinen yerde (),[],{} aynı hedef değeri kurar; DICT öğeleri k:v çiftidir.
- Öğeler soldan sağa tek kez değerlendirilir; yarım koleksiyon hata halinde yayınlanmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Runtime/kütüphane koleksiyonları var; graf ve regex örnekleri bunlarla birlikte çalıştı.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

O(n) yapım ve container maliyeti; rollback yalnız kurulan öğeleri kapatır; gizli çift kopya ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Üç ayraç eşdeğer hedef sonucu ve yan etki sırası üretir.
- Ortada hata olursa eski hedef aynı kalır; geçiciler kapanır; eski scalar parantezli ifade bozulmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015 | U015]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-19", "v2_section": "10", "issue_refs": "S-031/S-112/S-135"}
- {"command_family": 30}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U017 — Etiketli DATA/READ/RESTORE

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- RESTORE etiket etiketin ilk DATA öğesine, etiketsiz RESTORE ilk veriye gider.
- READ sıra/tip/aralık/bitme denetimi yapar; eski data/read kimlikleri korunur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Gönderilen statement biçimleri parse reddi; S030 paket panosunda hâlâ sırada.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Tipli veri havuzu+okuma imleci; sayı READ başına heap tahsisi gerekmez, metin kopyasının sahibi belirlenir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- A/B etiketleri arasında geçiş ve reset beklenen sayıları üretir; koleksiyon yükleme doğru içerikle biter.
- Veri bitmesi/type/range hataları açıktır; eski Read metodu etkilenmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015 | U015]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-40", "v2_section": "13 ve yama paketleri", "issue_refs": "S-550/S-551 ve Paket1 A3/A4/Paket2"}
- {"command_family": 29}
- {"paradigm_id": 10}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U018 — Gerçek SLEEP sağlayıcısı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- SLEEP paketteki saniye sözleşmesini kullanır; CPU döngüsüyle taklit edilmez.
- Sıfır/negatif/iptal/uyandırma davranışı açıkça tanımlanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Gönderilen statement biçimleri parse reddi; S030 paket panosunda hâlâ sırada.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Bekleme kaydı süre boyunca canlı; her ölçümde yeni sınırsız kuyruk veya spin buffer oluşmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- SLEEP1 monotonic ölçümde en az1saniye ve toleranslı üst gözlemle bekler; CPU spin profilinden düşüktür.
- İptal edilen beklemede timer/wait kaynağı kalmaz; dil saniyesi WinAPI milisaniyesine doğru çevrilir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-40", "v2_section": "13 ve yama paketleri", "issue_refs": "S-550/S-551 ve Paket1 A3/A4/Paket2"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U019 — PALETTE/PAL ve konsol rengi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- PALETTE/PAL renk ve indeks modeli gerçek hedef sağlayıcıya bağlanır.
- Mantıksal konsol rengi ile grafik palette yeteneği ayrıdır; eski COLOR korunur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Gönderilen statement biçimleri parse reddi; S030 paket panosunda hâlâ sırada.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Sınırlı palette tablosu ve host kaynakları; her PRINTte tam tablo kopyalanmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İndeks0 değişince yalnız o palette slotu beklenen rengi taşır.
- Aralık dışı indeks/kanal tanılanır; yeteneği olmayan host açık unsupported verir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U044 | U044]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-40", "v2_section": "13 ve yama paketleri", "issue_refs": "S-550/S-551 ve Paket1 A3/A4/Paket2"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U020 — İşleçler ve typed aritmetik

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- İşlem operandın işaret/genişliğine göre seçilir; unsigned signed yola zorlanmaz.
- MAGIC ve operatör operandları tek kez belirlenen sırada değerlendirilir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ternary/pipe/IFF ve MAGIC örnekleri6/6; rotate WASM gösteriminde fark.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Primitive register/stack taşıması mümkün; managed/MAGIC ara sonuç sahibi çağrı sonuna dek tutulur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- U64 üst yarı karşılaştırma/bölme/mod tam integer oracleını izler.
- U32 ROR sonucu3221225472 unsigned yazılır; yan etkili iki operandın sayacı birer kez artar.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-09", "v2_section": "6", "issue_refs": "S-078/S-185/S-219/S-443"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U021 — Kısa devre, IFF ve pipe operatörü

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Kısa devre ve IFF/ternary yalnız seçilen dalı değerlendirir.
- Pipe operatörü soldaki değeri sıradaki çağrıya bir kez aktarır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ternary/pipe/IFF ve MAGIC örnekleri6/6; rotate WASM gösteriminde fark.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Seçilmeyen dal managed geçici oluşturmaz; pipe zinciri zorunlu ara koleksiyon biriktirmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- False ANDALSO Hata() ve true ORELSE Hata() Hata işlevini0kez çağırır.
- 3 pipe Kare pipe Kare sonucu81 ve çağrı sayısı2olur.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U020 | U020]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-09", "v2_section": "6", "issue_refs": "S-078/S-185/S-219/S-443"}
- {"command_family": 21}
- {"paradigm_id": 7}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U022 — STRING, Unicode, NUL ve MID ataması

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- STRING uzunluğu/NUL/Unicode birimi belgeli kuralla korunur; C-string sonu dil uzunluğu değildir.
- MID hedef/indeks/kaynak tek kez değerlendirilir; shared metin son tüketimden önce serbest kalmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

MID atama6/6; NUL/owned snapshot için Ekim runtime7 imalatı var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Buffer/length/capacity ayrı; ring büyütmek ömür çözümü değildir; snapshot/copy pin ve mutex maliyeti ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- NUL içeren metnin yaz/oku/kopya turunda byte ve mantıksal uzunluğu korunur.
- Yan etkili MID parametreleri doğru metin ve birer değerlendirme üretir; Unicode sınırı belgeli birime uyar.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-10", "v2_section": "9", "issue_refs": "S-157/S-182/S-630/S-719"}
- {"command_family": 32}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U023 — Metin yardımcıları, uxregex ve STRINGX

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Metin yerleşiği, dilde yazılmış uyarlama, STRINGX ve uxregex işlevi ayrı kaydedilir.
- Regex derlenmiş desen/grup workspace ömrü gerçek providerla yürür.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

MID atama6/6; NUL/owned snapshot için Ekim runtime7 imalatı var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Desen ve match workspace ayrı owned kaynak; cache kapasitesi sınırlı; string sonuç payloadları RAMe eklenir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Günlük regex örneği beklenen tarih/düzey/grupları çıkarır; REPLACE/SPLIT uyarlamaları boş ayraç uçlarını tanımlı işler.
- Geçersiz desen veya serbest handle açık hata verir; Compile/Free döngüsünde kaynak artışı birikmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U022 | U022]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040 | U040]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-10", "v2_section": "9", "issue_refs": "S-157/S-182/S-630/S-719"}
- {"command_family": 32}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U024 — SUB/FUNCTION ve özyineleme

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- SUB yordam ve FUNCTION sonuç semantiği korunur; recursion lexical bağlanır.
- EXIT SUB/FUNCTION mevcut RETURN cleanup yolunu kullanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

BYREF örneği AST/MIR/native/JSde doğru; legacy ve WASM açık ret.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Her çağrı kendi frameini taşır; managed yerel çıkışta kapanır; ölçülmemiş tail-call garantisi verilmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Karşılıklı recursion doğru son değeri verir; iki framein yerelleri bağımsızdır.
- EXIT FUNCTION fonksiyon adına atanmış sonucu, atanmamışsa tip varsayılanını döndürür; FINALLY çalışır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U002 | U002]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U006 | U006]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-14", "v2_section": "8", "issue_refs": "S-166/S-167/S-168"}
- {"paradigm_id": 1}
- {"paradigm_id": 3}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U025 — BYREF/BYVAL, aggregate parametre ve RETURN

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- BYREF gerçek alias, BYVAL tipin kopya sözleşmesidir; RETURN fonksiyondan döner.
- BYREF lvalue/ömür denetimi aggregate parametre/sonuç taşımasına da uygulanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ortak TypeLayoutStrideOfGlobal ve iki native tüketicisi var. / BYREF örneği AST/MIR/native/JSde doğru; legacy ve WASM açık ret.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

BYREF owner en az çağrı boyunca canlıdır; dönen owned sonucun tek sahiplik transferi vardır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Caller değişkeni BYREF değişir; BYVAL managed kopya özgünü etkilemez.
- Recursive aggregate RETURN ve namespace çağrısı normal/hata çıkışında doğru değer ve kapanış verir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-08", "v2_section": "8,10; TUR6–8", "issue_refs": "S-097/S-103/S-134"}
- {"matrix_id": "V2-14", "v2_section": "8", "issue_refs": "S-166/S-167/S-168"}
- {"paradigm_id": 1}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U026 — STATIC yerel depo ve bir kez başlangıç

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- STATIC yordam kimliğine bağlı kalıcı hücredir; ilk başarılı başlangıç bir kez olur.
- Eşzamanlı ilk kullanım yarım başlangıç görmez; initializer hata politikası açık tutulur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

AST/MIR/native örneği çalışıyor; JS/WASM LOCK_ENTER yok.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Hücre modül/runtime ömrü kadar canlıdır; unload/program kapanışında owned değer kapanır; çağrı başına tekrar tahsis yoktur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Say yordamı iki çağrıda1ve2yazar; recursion aynı STATICi görür.
- İki worker ilk erişiminde initializer sayacı1olur; hata sonrası kilit kalmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057 | U057]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-16", "v2_section": "8", "issue_refs": "S-186/S-245/S-346"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U027 — Overload, imza ve çözümleme

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Overload çözümü ad/arity/tip/yön/ABIyi tek kuralda değerlendirir; dönüş tipi tek başına ayrım değildir.
- Tam eşleşme/promosyon/BYREF lvalue ve ambiguity sabit belirsiz puandan ayrı tanımlanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Global arity overload var; aynı adlı CLASS üyeleri engelli, yön imzasında boşluk var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Aday ve resolved-call cache compiler metadatasıdır; gerekli değilse runtime aday listesi taşınmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- I32/F64 adaylarına doğru argümanla doğru aday seçilir; eşit iki aday açık ambiguitydir.
- INTERFACE BYREF ile implementasyon BYVAL uyumsuzluğu reddedilir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-15", "v2_section": "8,11", "issue_refs": "S-105/S-134/K-04/K-11"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U028 — Lexical kapsam ve iç içe yordam bağları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Yerel adlar lexical kapsama göre görünür; capture dış framei tanımlı ömürle kullanır.
- İç içe bildirimler ve transfer hedefleri bağlam yığınında çözülür.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

BYREF örneği AST/MIR/native/JSde doğru; legacy ve WASM açık ret. / İç içe ifade/pipe/ternary örneği6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Capture gerekmeyen eski yordam closure ortamı tahsis etmez; heap ortam yalnız gerektiğinde kurulur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İç blokta gölgelenen değişken dış değeri değiştirmez; izinli capture doğru hücreyi görür.
- Ömrü biten framee BYREF capture kaçışı tanılanır veya seçilmiş owned-box kuralıyla güvenli taşınır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-14", "v2_section": "8", "issue_refs": "S-166/S-167/S-168"}
- {"matrix_id": "V2-42", "v2_section": "22,24", "issue_refs": "S-030/S-031/S-118"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U029 — CLASS, THIS/ME/SUPER, PROPERTY ve MAGIC

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- THIS lexical/statik, ME sanal, SUPER taban ayrımını korur.
- PROPERTY/MAGIC ve normal DELETE yetkili nesne/dispatch metadata yolunu kullanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Eylül hedeflerinin çoğu Ekimde uygulanmış; polimorfizm/property/MAGIC6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Header/alan/vtable layouttan; her çağrıda nesne veya metadata kopyası kurulmaz; alias ortak yaşam kaydına bakar.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Taban değişkenindeki alt nesne ME ile override, THIS ile lexical, SUPER ile taban gövdeyi çağırır.
- Normal DELETE sonrası alias seçilmiş dead-object tanısı verir; eski PROPERTY/MAGIC oracleları korunur.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-20", "v2_section": "11", "issue_refs": "S-037/S-484/S-485/S-487"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U030 — Arayüz, kalıtım ve erişim

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Interface sözleşmesi tip/yön/görünürlük ve slot kimliğini denetler.
- Çoklu kalıtım için elmas/alan/kurucu/SUPER çözümü ayrı belirlenir; tek taban temeli korunur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Tek taban/arayüz ve birçok guard var; tek MIXIN sınırı korunuyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Alt-nesne ofsetleri ve interface tabloları layout kimliğiyle hesaplanır; sabit header/alan byte sayısı uydurulmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Üç seviyeli parametreli SUPER zinciri taban→ara→alt doğru sırada çalışır.
- Yanlış BYREF/return/görünürlük interface implementasyonu ortak semantic tanı alır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U027 | U027]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-22", "v2_section": "11", "issue_refs": "S-105/S-555"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


## K11 / N15 gerçek çoklu kalıtım

K11: V2 §11.12,16Ekim,S-555 B gerçek çoklu kalıtım hedefi korunur; N15 elmas/base-path/constructor/dispatch/DELETE önerisi bu kartın kabulüne dahildir.

İki veri taşıyan taban, elmasın ayrı G alt nesneleri, belirsiz erişim ret, base-view DELETE ve ikinci tabanda ctor failure için ters cleanup oracleları.


# U031 — MIXIN, çoklu davranış ve çakışma kuralları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- MIXIN davranışı, state inheritance ve USES içermesi farklı yeteneklerdir.
- İsim/alan çatışması explicit çözülür; sessiz son-yazan kazanır kuralı yoktur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Tek taban/arayüz ve birçok guard var; tek MIXIN sınırı korunuyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Paylaşılan davranış metadatası ile nesne başına state ayrı; elmas alan çoğaltma/paylaşma byte hesabında görünürdür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İki mixinde aynı adlı metot conflict veya seçilmiş açık yönlendirme gerektirir.
- Eski tek MIXIN/USES örneği yeni bileşim eklenince aynı değeri ve ömrü korur.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U030 | U030]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-22", "v2_section": "11", "issue_refs": "S-105/S-555"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


## K11 / N15 gerçek çoklu kalıtım

K11: V2 §11.12,16Ekim,S-555 B gerçek çoklu kalıtım hedefi korunur; N15 elmas/base-path/constructor/dispatch/DELETE önerisi bu kartın kabulüne dahildir.

İki veri taşıyan taban, elmasın ayrı G alt nesneleri, belirsiz erişim ret, base-view DELETE ve ikinci tabanda ctor failure için ters cleanup oracleları.


# U032 — UXClazz profilleri, DERIVE ve USES

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- UXClazz profili gerçek alan/accessor/DERIVE/USES çıktısıyla kanıtlanır.
- ACTOR profil etiketi tek başına actor değildir; mailbox/seri işleme/izolasyon/kapanış gerekir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Generator gerçek alan/DERIVE/USES üretir; ACTOR etiketi mailbox değildir; uxclz ayrı runtime.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Generated code boyutu ile actor mailbox maliyeti ayrı; actor kullanmayan profilde queue zorunlu değildir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- USES parçası getter/setterı doğru kaynağa yönlendirir ve üretilen kaynak frontendden geçer.
- İki actor mesajı state yarışına girmeden tanımlı sırayla işlenir; kapatmada kuyruk boşaltılır/iptal edilir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U047 | U047]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-23", "v2_section": "11,20", "issue_refs": "S-555/K-08/K-09"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U033 — uxclz dinamik tür/handle köprüsü

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- uxclz handle evreni compiler CLASS heapiyle otomatik aynı sayılmaz; köprü explicit kimlik/ownership ister.
- Slot+generation eski tutamacın yeni slot nesnesini görmesini engeller.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Generator gerçek alan/DERIVE/USES üretir; ACTOR etiketi mailbox değildir; uxclz ayrı runtime.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Slot tablosu kapasitesi ve payload ayrı; iki heap sessiz birleştirilmez, ownerlar birbirini örtük kapatmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Slot yeniden kullanıldığında eski handle reddedilir; yeni handle doğru nesneyi okur.
- CLASS↔uxclz köprüsü retain/deleteyi seçilmiş sayıda uygular; çift free olmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041 | U041]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-23", "v2_section": "11,20", "issue_refs": "S-555/K-08/K-09"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U034 — Constructor başarısızlığında rollback

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Nesne tam kurulumdan sonra yayınlanır; başarısız kurucu kurulmuş parçaları ters kapatır.
- Kurucu hatası birincil kalır; rollback hatası ilişkili kaydedilir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Normal DELETE çalışıyor; hata yollarında AST/MIR/JS davranış farkları var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kurulmuş parça listesi/bitmap kurulum süresince tutulur; rollback sonrası tahsisler baselinea döner.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- BASE_CTOR→CHILD_THROW izinde BASE_DTOR1kez görülür ve alias yayınlanmaz.
- İkinci alan kurucusu hata verirse ilk alan kapanır; hiç kurulmamış alan destructorü çağrılmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-21", "v2_section": "11,12", "issue_refs": "S-030/S-134/K-10"}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U035 — Destructor, hata yayılımı ve FINALLY temizliği

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- FINALLY/kilit/destructor kapanışı normal/BREAK/RETURN/THROW/cancel yollarında yürür.
- DELETE NULL/double DELETE belgeli davranışı korunur; destructor iç erişimi dış aliasdan ayrılır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Normal DELETE çalışıyor; hata yollarında AST/MIR/JS davranış farkları var. / Rutin THROW AST/MIR/native/JSde yakalanıyor; legacy ve numeric WASM ret.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Disposing/dead durumu ortak nesne kimliğinde; tüm aliasları tek tek tarama zorunluluğu yoktur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- TRY içinden RETURN örneğinde FINALLY ve release izi tamamlanır; kilit sonraki görevce alınır.
- Destructor THROW sonrası dış alias nesneyi okuyamaz; kalan taban/alan kapanışı tanımlı sırada biter.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-21", "v2_section": "11,12", "issue_refs": "S-030/S-134/K-10"}
- {"matrix_id": "V2-24", "v2_section": "12", "issue_refs": "S-160/S-193/S-444"}
- {"command_family": 23}
- {"paradigm_id": 4}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U036 — NATIVE/VIRTUAL/AUTO adres alanları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- NATIVE/VIRTUAL/AUTO alan kimliği bellek işlemine kadar korunur.
- VIRTUAL yeniden başlatma eski mappingi kapatır; native dış kaynak FFI ownership kuralındadır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Raw pointer örneği dört yerel yolda11/22; MemoryRef sınır/tombstone var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

RAM mappingi, disk backing ve handle/view ayrı sayılır; reset eski kaynak sızdırmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- VIRTUAL yaz/oku/MEMCOPY/reset örneği111,222,111,0oracleını korur.
- Aynı sayısal native adres ve virtual offset karışmaz; alan dışı erişim doğru sınır tanısı verir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-25", "v2_section": "14", "issue_refs": "S-056/S-075/S-094"}
- {"command_family": 35}
- {"paradigm_id": 8}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U037 — MemoryRef sınır, generation ve bayat erişim

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- MemoryRef alan/span/offset+width overflow/izin/generation denetler.
- Raw numeric adres tek başına güvenli provenance kanıtı değildir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Raw pointer örneği dört yerel yolda11/22; MemoryRef sınır/tombstone var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Descriptor owner/generation/span taşır; tombstone kapasitesi ve lookup maliyeti ölçülür, sınırsız geçmiş tutma varsayılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Son bytea1byte erişim doğru,2byte erişim sınır hatası; aritmetik overflow erişimden önce reddedilir.
- Aynı adreste yeni allocation oluşunca eski checked ref reddedilir, yenisi kabul edilir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036 | U036]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-25", "v2_section": "14", "issue_refs": "S-056/S-075/S-094"}
- {"command_family": 35}
- {"paradigm_id": 8}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U038 — PTR TO T tipli stride ve checked REF

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- PTR TO T gerçek type node/binder olur; p+1 stride(T), raw PTR+1 bayttır.
- TO/T tokenları sessiz ayrı ifadelere düşemez; checked REF ayrıca ömür/bounds denetler.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

PTR TO I32 semde kabul edildi ama ASTde TO/I32 ayrı EXPR_STMT; p+1 raw davranıyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Stride compile-time biliniyorsa runtime descriptor zorunlu değildir; checked REF metadata ek maliyeti ayrı gösterilir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- I32 pointerı için (p+1)=(rawbase+4)true; raw PTRda+1bir byte farktır.
- Yanlış type/pointer ataması açık tanıdır; ASTde sahipsiz TO/I32 EXPR_STMT kalmaz.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U037 | U037]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-26", "v2_section": "14; T03/TUR16-C", "issue_refs": "S-075/S-113/S-094"}
- {"command_family": 35}
- {"paradigm_id": 8}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U039 — Raw PTR ve dış adres kökeni

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Raw PTR mevcut bayt aritmetiğiyle kalır; güvenli referans taahhüdü diye sunulmaz.
- FFI handle tokenı/native adres/virtual offset dönüşümü explicit kayıt ve ownership ister.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Raw pointer örneği dört yerel yolda11/22; MemoryRef sınır/tombstone var. / Regex/graf native çalıştı; AST/MIR izole DLL yolu verilince aynı oracleı verdi.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Adres kaydı ve pinler owner/çağrı ömrüne bağlı; stale numeric-adres cachei yeni allocationa taşınmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Raw PTR örneği yerel11/22sonuçlarını korur; +4ikinci I32hücresine gider.
- Borrowed dış pointer owner kapanınca checked köprüde reddedilir; owned pointer doğru free ile1kez kapanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U036 | U036]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040 | U040]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-25", "v2_section": "14", "issue_refs": "S-056/S-075/S-094"}
- {"matrix_id": "V2-31", "v2_section": "16,20", "issue_refs": "S-030/S-114/S-115/S-685"}
- {"command_family": 35}
- {"paradigm_id": 8}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U040 — CALL(API), CALL(DLL), ABI ve bağımlı yükleme

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- CALL(API)/CALL(DLL) tür/arity/çağrı kuralını ortak ABIyle doğrular.
- Yükleme hatası ile dil semantiği ayrıdır; STRPTR geçici kopya ve borrowed/owned dönüş ömrü açıktır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Regex/graf native çalıştı; AST/MIR izole DLL yolu verilince aynı oracleı verdi.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

ABI argüman alanı, STRPTR geçicileri, modül cachei ve dış handlelar ayrı ölçülür; borrowed tampon çağrı sonrasına kaçamaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- PID>0ve iki strlen programı dört yerel seçimde-1,7,4verir; web API yoksa açık ret görülür.
- Yanlış type-list sayısı/türü açık tanıdır; doğru DLL bağımlılığıyla regex/graf aynı oracleı verir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-31", "v2_section": "16,20", "issue_refs": "S-030/S-114/S-115/S-685"}
- {"command_family": 31}
- {"paradigm_id": 8}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U041 — LIBTYPE değer/kopya/yaşam sözleşmesi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- LIBTYPE layout/işleç/copy/lifecycle/ABI/target yeteneğini birlikte tanımlar.
- Şema bilinmeyen tür veya boyut formülünü sessiz0/1e indirmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Manifest/registry/value ve bazı managed copy/drop yolları var; RATIONAL MIRde doğru.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Value payload ile provider context ayrıdır; managed tipte COPY/RETAIN/DROP, yalnız uygun tipte bitcopy uygulanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- RATIONAL6/4 MIRde3/2; üç1/3toplamı1/1olur; desteksiz provider açık ret verir.
- size_bytesa beklenmeyen string/formül açık doğrulama hatasıdır, sahte sıfır layout değildir.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-36", "v2_section": "19", "issue_refs": "S-112/S-134"}
- {"command_family": 16}
- {"paradigm_id": 9}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U042 — Hedef başına gerçek type provider

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Her type/operation/target capability gerçek provider ve çağrı yoluyla kanıtlanır.
- Fallback hassasiyet/anlamı sessiz değiştiremez; desteğin fazı görünürdür.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

RATIONAL AST/native/JS/WAT için provider unavailable açık ret.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [exec_state_value_utils.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/runtime/exec/exec_state_value_utils.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [memory_ref.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/memory_ref.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Provider yükleme/cache maliyeti type payloadtan ayrıdır; her type değeri için DLL yeniden yüklenmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Etkin RATIONAL providerları tam kesir oracleını verir; etkin olmayanlar kararlı ret üretir.
- Eksik operation capability kapısında tanılanır; ortada sessiz0/NaN üretilmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041 | U041]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053 | U053]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-37", "v2_section": "19,21", "issue_refs": "S-114/S-115/S-403/S-499"}
- {"command_family": 16}
- {"paradigm_id": 9}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U043 — Bilim, grafik, veri ve AI kütüphane yüzeyi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Kütüphane declaration/export/yükleme/gerçek çağrı katmanları ayrı kabul edilir.
- COMPLEX/MATRIX/TENSOR/UNIT/POLYNOMIAL doğal tipleri ve TUPLE/DATAFRAME ayrı açık alt kapsam olarak korunur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

2174 isimli library declaration envanteri; regex/graf pozitif yerel çağrı kanıtı var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Büyük array/tensor/model bufferları boyut/device/ownerla sayılır; accelerator ve cache RAMi yalnız handle boyutuna indirgenmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Regex/graf bağımsız beklenen sonuçları, küçük matris çarpımı elle hesaplanan sonucu üretir.
- Her wrapper export/type-list eşleşmesi doğrulanır; doğal DIM/infix kullanım ayrıca geçmeden tamam denmez.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U040 | U040]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042 | U042]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-38", "v2_section": "20", "issue_refs": "S-112/S-114/S-115/S-118"}
- {"paradigm_id": 9}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U044 — Dosya, konsol, SHELL ve kaynak kapanışı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Dosya/çocuk süreç kaynakları normal/END/THROW/cancel çıkışında kapanır.
- CSRLIN/POS mevcut1-based mantıksal konumu korur; Node dosyası browser yeteneğiyle karıştırılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

OPEN PRINT INPUT CLOSE örneği AST/MIR/iki native/WASMde doğru; JS OPEN eksik.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

FD/process/pipe buffer ve konsol durumu ownera bağlıdır; büyük stdout biriktirme maliyeti explicit sınır/stream politikasıyla ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Dosya yaz/kapat/aç/oku roundtrip aynı metni verir; THROW sonrası tekrar açılır ve FD sızmaz.
- PRINT/LOCATE/CLS ve Unicode/CR/TAB/BS/NUL oracleları konumu korur; SHELL exit/stdout ayrılır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-39", "v2_section": "13", "issue_refs": "S-304/S-548/S-549/S-655/S-716"}


## İlave tam model

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/TIP-KUTUPHANE-VE-OOP-STANDARTLARI]] bu kartın sayı, veri, metin, kütüphane veya OOP alt kapsamını tamamlar.


# U045 — INCLUDE/NAMESPACE/USING/ALIAS/DECLARE

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- DECLARE isteğe bağlı kalır; gerçekten tanımlanmamış çağrı hiçbir dal çalışmadan ortak semantic tanı verir.
- USING ile gelen belirsiz ad niteliksiz seçilmez; NAMESPACE/ALIAS adı lexical çözülür.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Namespace+ALIAS+USING örneği6/6; undefined routine semantic kapısı var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Modül/symbol tabloları derleme ömründedir; import aynı kimlik/ABI için tek kez bağlanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Tanımsız çağrının önündeki PRINT basılmadan ret; iki USING aynı adı getirince hata, nitelikli çağrı doğru işlevi seçer.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U006 | U006]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-30", "v2_section": "16", "issue_refs": "S-223/S-288/S-329/S-705/S-714/S-715"}
- {"paradigm_id": 12}


# U046 — Tek önişlemci ve eski A/B seçici geçişi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Tek ortak önişlemci kullanılır; kaldırılmış A/B seçicisi yeni uyum motoru olarak geri getirilmez.
- INCLUDE origin ve koşul/macro kapsamı aynı faz sözleşmesini izler.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Ortak124 isim, eski klasör adı ayrı çalışan B motorunun kanıtı değil.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Genişletilmiş kaynak ve origin map derleme belleğinde; açık genişleme bütçesi ve cycle denetimi vardır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Eski seçici açık ret; aynı macro/include farklı CLI köklerinde aynı kaynak izi ve genişletilmiş çıktı üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U006 | U006]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-32", "v2_section": "17", "issue_refs": "S-136/S-321"}
- {"paradigm_id": 11}


# U047 — Makro, template ve generator çıktıları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Macro/template çıktısı normal frontendden geçer; dosya/manifest/asset etkileri mantıksal out-root altında gerçek artifact üretir.
- Üretici kaydı yalnız isim değil sürüm, girdi ve handler taşır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

FOREACH/FOR/REPEAT/TEMPLATE_USE örnekleri6şar hedefte çalıştı; Ekim64 etki işi var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kaynak üretimi boyutu ve geçici AST ölçülür; aynı template örneği gereksiz tekrarlanmaz, stale cache kullanılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- FOREACH tip üretimi üç gerçek işlev ve doğru değer üretir; üretilen invalid kaynak kendi origin konumuyla reddedilir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U046 | U046]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-33", "v2_section": "17,18", "issue_refs": "S-283/S-405/S-672"}
- {"paradigm_id": 11}


# U048 — META oturumu, typed AST/MIR binding ve QUERY

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- META oturumu açık fazda immutable AST_TYPED/MIR snapshotını sorgular.
- QUERY derleyici verisi içindir; runtime TABLE verisi veya metin regexi aynı yürütme yolu değildir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

37 adayın implementation_ref=null; REM ATTR/MIR örneği6 yolda yorum olarak geçiyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Snapshot revizyona bağlı tutulur; geçersiz handle eski compiler tablosunu okuyamaz, oturum kapanınca kaynak bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Bir EXPORT imzasından doğru iki wrapper üret; tip değişince sorgu sonucu ve üretilen imza değişsin.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U046 | U046]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052 | U052]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-34", "v2_section": "18", "issue_refs": "S-136/S-286/S-405"}
- {"command_family": 33}
- {"paradigm_id": 11}


# U049 — META transaction ve pass manager

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- AST/MIR patch önce staged transactiondır; CHECK yeniden analiz+verify yapar, COMMIT yalnız aynı beklenen revizyonda atomik uygulanır.
- Başarısız patch eski sağlam modülü değiştirmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

37 adayın implementation_ref=null; REM ATTR/MIR örneği6 yolda yorum olarak geçiyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Patch delta ve eski/yeni snapshot tepe maliyeti raporlanır; rollbackten sonra geçici ownerlar bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Malformed opcode patchi ret; commit öncesi kaynak değişirse revision conflict; sağlam eski program aynı çıktı verir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048 | U048]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-34", "v2_section": "18", "issue_refs": "S-136/S-286/S-405"}
- {"command_family": 33}
- {"paradigm_id": 11}


# U050 — META dependency, cache, invalidation ve trace

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Cache anahtarı kaynak/import/type/provider/target/profil/handler revizyonlarını içerir.
- READS/WRITES/INVALIDATES gerçek dependency grafına bağlanır; cache hit gerekli artifact ve yan etki manifestini doğrular.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

37 adayın implementation_ref=null; REM ATTR/MIR örneği6 yolda yorum olarak geçiyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Cache kapasitesi ve disk/RAM ayrımı açık; transaction referanslarının tuttuğu eski snapshotlar görünür raporlanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Cold ve hit artifact hashleri eşit; yalnız provider ABI değişince etkilenen örnekler yeniden üretilir, ilgisiz modül korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U048 | U048]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-34", "v2_section": "18", "issue_refs": "S-136/S-286/S-405"}
- {"command_family": 33}
- {"paradigm_id": 11}


# U051 — META komut/generator registry ve bootstrap

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Komut/generator handlerı faz ve şemayla kayıtlanır; aynı kimliğe çelişen registration ret.
- BOOTSTRAP_CHECK gerçekten aday derleyiciyi ve yeniden derleme sonucunu ölçmeden PASS üretemez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

37 adayın implementation_ref=null; REM ATTR/MIR örneği6 yolda yorum olarak geçiyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Handler yükleme/oturum ömrü sınırlı; build/host süreçleri bittiğinde sahipli geçiciler bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Bilinmeyen handler veya schema ret; küçük kaynak iki aşamalı bootstrapta aynı kabul değerlerini üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P4. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U049 | U049]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U050 | U050]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-34", "v2_section": "18", "issue_refs": "S-136/S-286/S-405"}
- {"command_family": 33}
- {"paradigm_id": 11}


# U052 — Tek yetkili MIR, import/export ve verifier

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Semantic MIR yetkili model, düz görünüm ondan revizyonlu türevdir; opcode/type/operand metadata tek şemayla doğrulanır.
- Import malformed modülü yürütmeye veya codegene ulaşmadan reddeder.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Hiyerarşik MIR ve düz canonical view var; tek kez bridge+verify ve reuse yapılmış.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [semantic_to_canonical_mir_bridge.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/semantic_to_canonical_mir_bridge.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_parser.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_parser.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_engine.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/preprocess_engine.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [preprocess_block_scanner.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/preprocessor/PreproesssorB/preprocess_block_scanner.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Bridge kopya sayısı ve retained modül boyutu ölçülür; epoch değişimi stale view kullanımını engeller.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Eksik operand ve yanlış type-tag her gerekli kapıda aynı hata sınıfını verir; bridge aynı epochta tekrar kurulmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P2. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-35", "v2_section": "18,21; Ekim sadeleştirme", "issue_refs": "S-034/S-136"}
- {"command_family": 34}


# U053 — AST/MIR/native/legacy/JS/WASM anlam eşliği

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Altı yürütme seçimi aynı ilan edilmiş değer/hata/yan etki sözleşmesine uyar.
- Host sağlayıcısı gereken işlemde provider yoksa görünür UNSUPPORTED olur; sessiz 0 veya nativeymiş gibi senkron taklit yoktur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

WASM F32/F64/STRING ve host OOP var; geniş integer ve bazı hizmetler açık.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

JIT/host/worker başlangıcı program payloadından ayrı ölçülür; fiziksel byte eşitliği zorunlu tutulmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- U64/string/closure örneği uygun her hedefte aynı anlam; eksik web API ilk yan etkiden önce tanı veya açık dinamik provider hatası.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052 | U052]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-41", "v2_section": "21", "issue_refs": "S-030/S-078/S-085/S-089/S-630"}
- {"command_family": 34}
- {"paradigm_id": 13}


# U054 — Native worker ve görev sağlayıcısı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Native SPAWN gerçekten scheduler/OS worker üzerinde iş başlatır.
- Parametre capture, sonuç yayını ve cancellation state geçişi data-race yaratmadan gerçekleşir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

TASK OF I32+JOIN dört yerel seçimde42; gerçek native worker havuzu var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Worker stack, task descriptor ve kuyruk kapasitesi ayrı; biten iş stack/handle ömrü owner politikasına göre biter.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- İki bariyerli iş aynı anda RUNNING görülür; yalnız JOIN sonucunun doğru olması yeterli sayılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055 | U055]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057 | U057]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-27", "v2_section": "15", "issue_refs": "S-030/S-147/S-149"}
- {"command_family": 20}
- {"paradigm_id": 6}


# U055 — TASK handle, dönüş değeri ve TASKGROUP

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Mevcut TASK değeri fonksiyondan döndürülebilir; eski handle aliası yalnız scope numarası farklı diye reddedilmez.
- STATUS/RESULT/JOIN/ERRORTEXT davranışı legacy profilde korunur; yeni OUTCOME adaptörü ayrı yüzeydir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

TASK OF I32+JOIN dört yerel seçimde42; gerçek native worker havuzu var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Sonuç, hata ve handle referansları son tüketiciye kadar canlı; yalnız görev tamamlandı diye sonuç deposu serbest bırakılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- TASK döndüren FUNCTION eski 105/DONE/107 oracleını korur; eski hata çıkışı yeni sessiz başarıya dönüşmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-27", "v2_section": "15", "issue_refs": "S-030/S-147/S-149"}
- {"command_family": 19}
- {"command_family": 20}
- {"paradigm_id": 6}
- {"paradigm_id": 18}


# U056 — Model D otomatik paylaşım

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Model D aynı shared veri üzerindeki otomatik deyim kilidini korur; seçilmeyen kısa devre dalı veri dokunuşu sayılmaz.
- Validated STRING/CLASS kaynağı son kullanım bitene kadar lease/pin ile korunur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

5050 shared toplam ve10000 ATOMIC dört yerel yolda doğru.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kilit metadata yalnız dokunulan kaynaklara; snapshot/pin sayısı ve contention maliyeti ayrı ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Shared toplam 5050; iki worker replace/read ve delete/use yarışında geçersiz adres erişimi oluşmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055 | U055]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057 | U057]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-28", "v2_section": "15", "issue_refs": "S-030/S-146"}
- {"paradigm_id": 6}


# U057 — LOCK/MUTEX/ATOMIC ve kilit sırası

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- LOCK/MUTEX sahibi ve yeniden giriş politikası mevcut kuralla sürer; bütün lexical çıkışlarda doğru sayıda bırakılır.
- ATOMIC aynı tip/genişlikte bölünmez işlem sunar; memory ordering providerda belgelenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

5050 shared toplam ve10000 ATOMIC dört yerel yolda doğru.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kilit tablosu/atomik depo kapasitesi açık; kullanıcı callbacki tutulmuş küresel kuyruk kilidi altında çağrılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- ATOMIC dört görev toplamı10000; ters kilit sırası ve self-deadlock mevcut tanı/fatal davranışını korur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-28", "v2_section": "15", "issue_refs": "S-030/S-146"}
- {"paradigm_id": 6}


# U058 — Görev iptali, JOIN ve cleanup

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Cancel istek ile gerçek tamamlanma ayrı durumdur; JOIN canlı iş bitmeden güvenli kaynakları bırakmaz.
- Cleanup ilk hatayı korur; bekleme timeoutu worker tamamlandı anlamına gelmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

SPAWN örneği webde SLOT_DEF eksik; normal çağrı paralel iş diye sunulmaz.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kapanan scope işçiler ve sonuçlar bitene kadar owner kalır; timeoutta kaynaklar sahipsiz bırakılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Uzun FFI işi cancel sonrası anında bitmiş görünmez; dönüşte bütün fd/lock/temp ownerları kapanır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054 | U054]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U057 | U057]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-29", "v2_section": "15,21", "issue_refs": "S-030"}
- {"command_family": 19}
- {"paradigm_id": 6}
- {"paradigm_id": 18}


# U059 — Gerçek JS/WASM worker ve host

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- JS/WASM görevleri ilan edilen hostta gerçek workerla çalışır; message/transfer/shared-memory yolu açık capability taşır.
- Browser ve Node aynı OS dosya/API yetenekleri varsayılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

SPAWN örneği webde SLOT_DEF eksik; normal çağrı paralel iş diye sunulmaz. / WASM F32/F64/STRING ve host OOP var; geniş integer ve bazı hizmetler açık.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Worker ayrı heap/stack ve transfer kopyaları ölçülür; borrowed raw pointer farklı adres alanına sayı olarak gönderilmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Node/browser worker örtüşmesi ve gerçek cancel/hata gözlemi; host binding eksikliğinde açık ret, sahte doğru çıktı yok.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U054 | U054]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058 | U058]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053 | U053]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-29", "v2_section": "15,21", "issue_refs": "S-030"}
- {"matrix_id": "V2-41", "v2_section": "21", "issue_refs": "S-030/S-078/S-085/S-089/S-630"}
- {"paradigm_id": 6}
- {"paradigm_id": 13}


# U060 — EVENT/SLOT/TRIGGER ve bağlama

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Mevcut EVENT/SLOT/TRIGGER bağlama ve dispatch sırası korunur.
- Yeni async adaptör eski event handlerını her çağrıda zorunlu scope-join ile sessiz bloklamaz; yeni sahiplik açık alanla gelir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

TASK OF I32+JOIN dört yerel seçimde42; gerçek native worker havuzu var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Slot/handler registry ve capture ownerı kayıt ömrü taşır; unbind sırasında çalışan handler lease ile tamamlanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Kayıtlı/kapalı/bilinmeyen slot ayrımı ve eski event zinciri aynı trace; cancel sırasında handler ömrü korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055 | U055]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058 | U058]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-27", "v2_section": "15", "issue_refs": "S-030/S-147/S-149"}
- {"command_family": 20}
- {"paradigm_id": 5}


# U061 — Adlandırılmış PIPE ve görev zinciri

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/BELLEK-GOREV-VE-SAGLAYICILAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Adlandırılmış PIPE mevcut rutin/akış çağrısıdır; parametre ve RETURN anlamı eski gibi kalır.
- Yeni anonim PIPE expressionı bu entrypointi veya |> operand geçişini yeniden yorumlamaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

TASK OF I32+JOIN dört yerel seçimde42; gerçek native worker havuzu var.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Normal PIPE çağrısına gereksiz heap pipeline nesnesi eklenmez; livenessa göre geçiciler bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Mevcut named PIPE ve |> zinciri önceki sonuçları verir; yeni blok örneği kapalı profilde eski kaynakları etkilemez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P1. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060 | U060]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-27", "v2_section": "15", "issue_refs": "S-030/S-147/S-149"}
- {"command_family": 20}
- {"command_family": 21}
- {"paradigm_id": 7}


# U062 — Klasik kontrol akışı ve EXIT

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Klasik IF/SELECT/FOR/DO/WHILE/GOTO/GOSUB ve EXIT SUB/FUNCTION mevcut hedeflere bağlanır.
- Yeni ELSE/sonuç modeli sıradan döngüye gizli sonuç veya yeni varsayılan limit getirmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

CONTINUE6/6; EXIT SUB/FUNCTION ve GOSUB Ekimde ölçülmüş.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Sonuç gerekmeyen kontrol akışı ek collector/liste tahsis etmez; çıkılan scope yerelleri livenessa göre kapanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Klasik boş ve nested döngü, GOSUB dönüşü, EXIT implicit result ve FINALLY trace aynı kalır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P3. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-11", "v2_section": "7", "issue_refs": "S-174/S-532/S-710/S-712"}
- {"command_family": 2}
- {"paradigm_id": 2}


# U063 — FOR EACH snapshot / DO EACH canlı kaynak

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- FOR EACH virgüllü ifadeleri girişte, DO EACH sırayla canlı değerlendirir.
- Snapshot slot değerlerini tutar; referans nesnelerin içini otomatik derin kopyalamaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Virgüllü ifade listesi korunmuş; iki örnek6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Snapshot maliyeti O(n×slotstride) ve retained ownerlar; canlı cursor O(1) ek state, kaynak hariç.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- a10→100 örneğinde FOR10/15/30 ve DO10/105/120; iç nesne değişimi ile koleksiyon structural mutation ayrı oracle.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P2. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062 | U062]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-12", "v2_section": "7.5", "issue_refs": "S-031/S-135"}
- {"command_family": 1}
- {"paradigm_id": 2}


# U064 — IIterator<T>, create/next/current/close

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Typed iterator her Next sonucunda item/end/error ayrımı taşır; Current yalnız başarılı Next sonrası geçerlidir.
- Close bütün normal/transfer/hata/cancel çıkışlarında tam bir kez çağrılır; generic yüzey aynı ItemType ABIyi kullanır.
- P2de concrete ItemType ABI alt işi; public IIterator<T> kartı P6da U072 temeliyle tamamlanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Özel kaynak loweringleri ve contract isimleri var; CHAIN probu undefined-routine.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Cursor/current ve kaynak lease ömrü tüketim sonuna kadar; kopya veya current borrow açık provider kuralına bağlıdır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Özel iterator üç öğe; erken BREAKte Next sayısı ve tek Close; body+Close hatasında ilk hata korunur.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U063 | U063]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072 | U072]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-13", "v2_section": "7,10; T04", "issue_refs": "S-031/S-135"}
- {"command_family": 6}


# U065 — CHAIN/ZIP ve birleşik iterator

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- CHAIN kaynakları soldan sağa ardışık tüketir.
- Yeni ZIP önerisi en kısa kaynağın sonunda biter; STRICT uzunluk farkını hata yapar, bütün açılmış kaynaklar kapanır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Özel kaynak loweringleri ve contract isimleri var; CHAIN probu undefined-routine.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Bütün kaynaklar gereksiz materialize edilmez; zincir/zip cursorları ve o anda tutulan öğeler kadar ek state.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 2+3 öğeli CHAIN5 sonuç; ZIP2/3 iki çift, STRICT uzunluk hatası ve her kaynakta tek Close.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P2. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064 | U064]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-13", "v2_section": "7,10; T04", "issue_refs": "S-031/S-135"}


# U066 — Option/Result ve tagged union

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Option Some/None, Result Ok/Err sonlu kapalı variant kümesidir; aktif payload tipli ve doğru lifecycle taşır.
- Kontrolsüz unwrap ret; UnwrapOr normal argüman değerlendirmesiyle eagerdır, lazy thunk ayrı API olur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Tag+maxpayload+alignment registryden hesaplanır; her Option için zorunlu heap allocation gerekmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Some/None ve Ok/Err nested managed payloadda doğru copy/drop; inactive payloada destructor çağrılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U012 | U012]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 7}
- {"paradigm_id": 15}


# U067 — WHILE LET, ELSE LET ve desen kapsamı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- WHILE LET her adımın sonucunu bir kez değerlendirir; başarılı payload gövdede, hata/boş payload ELSE dalında görünür.
- WENDden sonra ikisi de scope dışıdır; biten döngü ELSE içinde transfer hedefi değildir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Her adımın önceki payload ownerı çıkışta kapanır; sonraki okumaya stale borrow taşınmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Ok42 sonra Errson örneğinde42 bir kez işlenir, Err dalı bir kez; payload adları dışarıda reddedilir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066 | U066]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062 | U062]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 8}
- {"paradigm_id": 15}


# U068 — MATCH ve kapsama kontrolü

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- MATCH scrutinee bir kez alınır; guard false sonraki kola gider ve kapsama kanıtı sayılmaz.
- Kapalı variantlarda eksik kol ret; sabit/aralık/desen karışımı yeni DN07 önerisiyle açıkça tiplenir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Case payload borrow/owned binding ayrılır; yalnız seçilen kolda gerekli geçiciler kurulur ve kapanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Some guardlı kol+None tek başına tam kapsama sayılmaz; unreachable kol tanısı, eski SELECT CASE aynı kalır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066 | U066]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 9}
- {"paradigm_id": 15}


# U069 — Değer üreten WHILE ve açık normal sonuç

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Değer-WHILE normal/boş yolda açık ELSE YIELD sonucu ister; erken BREAK VALUE ELSEyi atlar.
- RETURN fonksiyona gider; tüm sonuç yolları ortak açık tipe uyar, örtük son ifade yoktur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Sonuç tek typed slot/phi; normal loopa yeni heap veya sayaç eklenmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 0turda ELSE0, doğal bitişteELSE0, erkenBREAK20; sonuçsuz normal dal ret ve FINALLY trace doğru.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062 | U062]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 4}


# U070 — BREAK/CONTINUE/EXIT, etiket ve ELSE

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- BREAK/CONTINUE/EXIT lexical hedef ve cleanup scope listesine bağlanır.
- Yeni etiket/değer ayrımı BREAK etiket VALUE ifade önerisiyle deterministik olur; C01 BREAKte ELSE yok kuralı üstün.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

CONTINUE6/6; EXIT SUB/FUNCTION ve GOSUB Ekimde ölçülmüş. / Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Transfer hedefi compile-time metadata; çıktı CFGde belirlenmişse runtime scope taraması veya string label lookup yok.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Üç nested loopta dış etiketle transfer yalnız terk edilen kaynakları kapatır; geçersiz hedef derleme hatası.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062 | U062]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-11", "v2_section": "7", "issue_refs": "S-174/S-532/S-710/S-712"}
- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 2}
- {"command_family": 3}
- {"command_family": 5}
- {"paradigm_id": 2}


# U071 — WITH GUARD ve faz/birimli limitler

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Açık limit faz ve birim taşır; MAX_ITER gövde girişini sayar, MAX_SIZE güncel büyüklüğü, MAX_MS monotonic zamanı denetler.
- Kapalı guard saat sorgusu üretmez; FFI ortasında hard realtime preemption vaadi yoktur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Sayaç/deadline yalnız etkin guardda; saat kontrol sıklığı ve en büyük gözlem gecikmesi ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- N2 sınırında iki gövde, üçüncüden önce hata; CONTINUE sayılır; PP genişleme limiti runtime adımını değiştirmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P5. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U062 | U062]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 13}


# U072 — Generic tür/rutin ve WHERE constraints

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Kısıtsız genericte WHERE zorunlu değildir; gövde yalnız ilan edilmiş yeteneklerle tiplenir.
- Constraint çözülmeden backend üretimi yok; mevcut CLASS ve isim çözümü aynı kalır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Type arg metadata ve specialization cache paylaşılır; derleme tepe RAM ve binary büyümesi ayrıca ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Kuyruk<I32>/STRING aynı sözleşme, INumeric olmadan T+T ret; iki somutlaştırma yanlış ortak depo paylaşmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U007 | U007]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U027 | U027]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 14}
- {"paradigm_id": 16}


# U073 — Generic somutlaştırma ve GENERIC_MODE

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Mono/erasure/hybrid seçimi canonical type+ABI+target+policy anahtarına bağlı deterministiktir.
- Erasure kopya/boxing ve mono kod çoğaltması gerçek semantiği korumalıdır; GENERIC_MODE kapsamı dosya/modül olarak kaydedilir.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Mono artifact boyutu, erasure boxing/call ve cache RAM maliyeti ayrı; hız üstünlüğü önceden ilan edilmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Aynı örnek tekrar kullanıldığında tek specialization; yanlış ABI/policy kombinasyonu ret, mono/erasure sonuçları aynı.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072 | U072]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053 | U053]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 15}
- {"paradigm_id": 16}


# U074 — Generic LIBTYPE ve varyant şeması

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Generic LIBTYPE yeni sürümlü parametrik schema, layout resolver ve gerçek target provider ister.
- Variants yalnız sum-type kapalı kümeyi ilan eder; record RATIONALa sahte Some/None eklenmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

RATIONAL AST/native/JS/WAT için provider unavailable açık ret. / Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [number_literal.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/number_literal.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_interp_arith.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/interpreter/mir/mir_interp_arith.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Parametreli layout boyutu/align/stride registryden; nested managed copy/drop ve provider cache ömrü hesaplanır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- V1 RATIONAL MIR kabulü sürer; size formülü stringinin size0a düşmesi ret; generic provider programı gerçek sonuç verir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072 | U072]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U041 | U041]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U042 | U042]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-37", "v2_section": "19,21", "issue_refs": "S-114/S-115/S-403/S-499"}
- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 16}
- {"paradigm_id": 16}


# U075 — Lambda capture, closure ve kaçış

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Capture BYVAL kopya, BYREF borrow, BYSHARED senkronize paylaşım sözleşmesidir.
- Closure çağrısı ile oluşturma anı ayrılır; env kaçarsa ownerlı depoya taşınır, sarkan yerel referans ret.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Yalnız kaçan env heap ister; capture ettiği büyük owner grafı retained RAMa dahil, son closure bırakınca drop.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Lambda yaratıldıktan sonra BYVAL değişkeni değişince eski kopya görülür; BYREF mutation izinli ömürde doğru, kaçışta ret.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U028 | U028]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U025 | U025]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 12}
- {"paradigm_id": 14}


# U076 — STREAM, SNAPSHOT, MAP/FILTER/TAKE/SKIP

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- MAP/FILTER/TAKE/SKIP lazy plan düğümü üretir; kaynak tüketilene kadar kullanıcı işlevi çalışmaz.
- Varsayılan tek tüketim, açık snapshot/replay çok tüketim; mutation epoch ile snapshot-id ayrıdır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Opchain O(k), snapshot/replay açık O(n); captured source son Closea kadar korunur, filtrelenen managed öğe bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- TAKE0 kaynak Next çağırmaz; 1..4 map×2 filter>4 zinciri6/8; ikinci tek-tüketim kullanımı açık hata.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064 | U064]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075 | U075]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 10}
- {"command_family": 11}
- {"paradigm_id": 14}


# U077 — REDUCE ve terminal tüketim

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- REDUCE terminal tüketicidir ve accumulator döndürür.
- Init kaynak boşken sonuç olur; her accepted item bir kez accumulatora katılır; gövde hatası kaynak cleanupını tetikler.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Accumulator type copy/drop sözleşmesi taşır; tüm öğeleri ara listeye toplamak zorunlu değildir.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 1..4 map×2 filter>4 reduce0→14; boş→0; hata öğesinden sonraki yan etkiler oluşmaz ve Close tek1.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P6. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076 | U076]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 11}
- {"paradigm_id": 14}


# U078 — FOR AWAIT ve açık owner scope

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- N03 yeni TASKSCOPE açık owner sınırıdır; SPAWN bu lexical ownerda doğar, legacy TASK dönüşü korunur.
- FOR AWAIT giriş üyeliğini dondurur; completion sırası ve INDEX giriş sırası ayrıdır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Scope kayıtları son çocuk ve cleanup bitene kadar; sonuçların ne kadar tutulduğu kapasite politikasında görünür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Birden çok g arasında owner rastgele seçilmez; yeni scope dışına task kaçışı/ADOPT kapanan hedef ret, eski fonksiyon geçer.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P7. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U055 | U055]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058 | U058]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064 | U064]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 17}
- {"command_family": 19}
- {"paradigm_id": 17}
- {"paradigm_id": 18}


# U079 — SUPERVISOR/FAIL_FAST/COLLECT_ERRORS

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- SUPERVISOR kardeşleri sürdürür; FAIL_FAST iptal ister ve gerçekten biteni bekler; COLLECT_ERRORS tüm seçili hataları toplar.
- Yeni OUTCOME hata tüketimi ile eski RESULT/JOIN fatal APIleri ayrıdır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Toplu hata/sonuç deposu O(t); sahipliği kapatılan payloadlar drop, bitmeyen işte kaynak erken bırakılmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Bir hata+iki uzun iş üç modda ilan edilmiş trace üretir; cancel isteği completed sanılmaz, gözlenmeyen hata scope kapanışında görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P7. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078 | U078]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 18}
- {"paradigm_id": 17}
- {"paradigm_id": 18}


# U080 — Anonim değer üreten PIPE bloğu

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Anonim PIPE girişi bir kez bağlar ve YIELD typed sonuç verir.
- İç DIM/IF/TRY/döngü ve nested fonksiyonlar lexical/type/ömür kurallarıyla birleşir; RETURN dış fonksiyonadır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Önce CFG/phi indirmesi; her blok için zorunlu runtime pipeline heap nesnesi yoktur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- INPUT4→YIELD8; negatif→erken0; iç FOR BREAKi PIPEı bitirmez; eski named PIPE corpus aynı.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069 | U069]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U070 | U070]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075 | U075]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U061 | U061]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 22}
- {"paradigm_id": 7}
- {"paradigm_id": 23}


# U081 — REQUIRES/ENSURES/INVARIANT ve OLD

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Saf REQUIRES giriş, OLD snapshot giriş, ENSURES başarılı çıkış, INVARIANT dış public sınırda uygulanır.
- Yeni kontratlar varsayılanON; OFF açık manifestli; safety kontrolleri asla kontrat diye kapatılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Yalnız gerekli OLD alanları tutulur; kapalı kontratta runtime snapshot tahsisi yok, postcondition başarısız dönüşte sonuç ownerı bırakılır.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Bakiye100 çek60→true/40; çek160→false/100; kontratta yan etkili çağrı ret; OFF programın iş yan etkilerini değiştirmez.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U029 | U029]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U035 | U035]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 24}
- {"command_family": 25}
- {"paradigm_id": 20}


# U082 — TABLE/FROM/WHERE/SELECT/JOIN/GROUP/ORDER

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/DIL-VE-VERI-SOZLESMESI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- TABLE ataması eager materialized snapshot; storage provider ile paylaşılabilir.
- Query WHERE yalnız TRUE, grouping şema/tipli, aggregate empty kuralları açıktır; ORDER BY olmadan sıra taahhüdü yoktur.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [type_abi.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/type_abi.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [type_kinds.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/type_binding/type_kinds.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/iterator_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [iterator_lowering.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/iterator_lowering.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [library_type_contract.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/library_type_contract.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Materialization O(n), group/hash/sort maliyeti plan metadatasında; budget aşımı açık hata, spill FILE yetkisi ister.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- NULL predicate satırı atar; boş COUNT0/SUMNone; invalid kolon ve ungrouped projection ret; aynı ORDERBY bağı stabletie üretir.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U015 | U015]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064 | U064]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076 | U076]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 26}
- {"paradigm_id": 10}
- {"paradigm_id": 21}


# U083 — OBSERVABLE/SUBSCRIBE ve reaktif yaşam

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Observable subscription ownerlıdır; varsayılan boundedFIFO256, taşmada açık hata.
- Callback kuyruk kilidi dışında; DISPOSE idempotent, self-dispose çalışan callbacki kendi üstünde bekletmez.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [uxb_runtime_task_v2.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_task_v2.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_x64_task_v2.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/codegen/x64/mir_x64_task_v2.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [uxb_runtime_sync.cpp](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/native/uxb_runtime/uxb_runtime_sync.cpp>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Kapasite×öğe+queue/env metadata ve retained nesne grafı ölçülür; yavaş tüketici sınırsız büyüme yaratmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 256kapasite dolulukta sessiz drop yok; unsubscribe sonrası yeni callback yok; terminalERROR/COMPLETE tek1 ve kaynaklar bırakılır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U060 | U060]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U076 | U076]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U058 | U058]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 27}
- {"paradigm_id": 19}


# U084 — EFFECTS ve yetenek analizi

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/YENI-ALAN-MODELLERI]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Yerel effectler callgraph/SCC ile çıkarılır; public/FFI imzası registry effectleri ilan eder.
- Legacy imza UNKNOWN kalır; yeni saf/kısıtlı alanda UNKNOWN açıkça çözülmeden çalışmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Son taslak; V2 öncesi hedeflerin yerine geçmez.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Effect set/graph analizi compiler RAMındadır; tek başına runtime object/timer oluşturmaz.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Recursive saf çağrılar boş effect; callbackFILE_WRITE üst çağrıya yayılır; eksik host ön tanı, eski program kendiliğinden ret olmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U024 | U024]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U045 | U045]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-43", "v2_section": "V2 sonrası ek", "issue_refs": "TUR17/TUR18/TUR19"}
- {"command_family": 28}
- {"paradigm_id": 22}


# U085 — 23 paradigmanın iç içe birlikte kullanımı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- 23 alanın hiçbiri tasarım birleşti diye düşürülmez.
- Her uygun gövde typed kontrol/işlev/veri bileşimlerini çalıştırır; geçersiz lexical transferi kabul etmek birleşebilirlik sayılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

İç içe ifade/pipe/ternary örneği6/6.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [mir_lower_expr.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_expr.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [mir_lower_stmt_core_split.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/semantic/mir_lower_stmt_core_split.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Birleşimde ara veri kopyaları ve tutulmuş owner grafı toplamı ölçülür; tek tek hızlı parçalar toplam belleği gizlemez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- OOP+generic+lambda+stream+task+PIPE+kontrat+query tek program ve hata/cancel varyantı; her hedef/host sonucu ve cleanup görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P8. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U053 | U053]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U064 | U064]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U066 | U066]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U069 | U069]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U072 | U072]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U075 | U075]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U078 | U078]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U080 | U080]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U081 | U081]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U082 | U082]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U083 | U083]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U084 | U084]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-42", "v2_section": "22,24", "issue_refs": "S-030/S-031/S-118"}


# U086 — Kaynak izi, debugger ve IDE tanıları

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Tanı/debug source map yeni genişletilmiş kaynak/META origin ve async scope kimliğini taşır.
- Hatalı debugger metadata program yürütmesini değiştirmez; unavailable değer uydurma0 olmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Yerel araçlar var; doküman198 cache eski14/25Ekim sonuçlarından üretiliyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Debug metadata artifact ve runtime iz tamponu ayrı; release trace kapalıyken sınırsız event buffer yoktur.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Template içi hata özgün satıra, task içi hata worker+scopea bağlanır; optimize edilmiş yok değer açık unavailable görünür.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U003 | U003]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U052 | U052]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-44", "v2_section": "Geliştirme araçları", "issue_refs": "S-072/S-117/S-118/S-703"}


# U087 — V2 kitap, RAG ve koordinasyon kaydı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- V2 ana kitap kaynak şablonlarından ve hashli güncel sonuçlardan üretilir.
- RAG/indeks tarihli kaynak ve statüye döner; kaynak sayısı veya eski cache başarı sayılmaz.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

Yerel araçlar var; doküman198 cache eski14/25Ekim sonuçlarından üretiliyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

İndeks/cache disk ve RAM bütçesi compiler çalışma maliyetinden ayrı; tutulan eski sürüm kaynakları silinmez.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- Değişen komut açıklaması kaynağı+güncel test kimliğiyle kitapta görünür; özetlenen eski karar geri açılabilir bağlantı taşır.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U001 | U001]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004 | U004]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-44", "v2_section": "Geliştirme araçları", "issue_refs": "S-072/S-117/S-118/S-703"}


# U088 — Paketleyici, kütüphane kaynakları ve kanıt dağıtımı

Durum: tasarım/hedef veya korunacak temel; tamamlanmış uygulama iddiası değildir.

[[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/ORTAK-STANDARTLAR]] · [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/KARARLAR-VE-ONERILER]]

## Davranış sözleşmesi

- Paketleyici modül/kütüphane köklerini izinli kapsamda birer kez toplar; byte sınırı gerçek UTF8 boyutuyla uygulanır.
- Her parça kaynak/hash/başlık ve yeniden kurma manifesti taşır.

Bu maddeler aile sözleşmesinin bütün ilgili kurallarını devralır; kart tek başına eski kaynağın yerine geçmez.

## Mevcut kod ve dönüşecek temel

uxb.cmd33/runtime7, --out-root, rapor ve derleme araçları var. / Yerel araçlar var; doküman198 cache eski14/25Ekim sonuçlarından üretiliyor.

3–4 Kasım kaynak/test karşılaştırmasından aktarım; bu taslakta yeni compiler testi yapılmadı.

- [main_program_entry.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/main_program_entry.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [diagnostic_schema_data.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/common/diagnostic_schema_data.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.
- [cli_registry_adim41.fbs](<C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb/src/cli/cli_registry_adim41.fbs>) — canlı kaynak giriş noktası; nihai çağrı yolu imalatta yeniden izlenir.

## RAM, sahiplik ve ömür

Streaming paketleme giriş boyutuyla orantısız tam kopya gerektirmez; tepe RAM ve output byte ölçülür.

Ek olarak S04/S05: kaynak edinimi/transferi/bırakılması, tepe/RSS/canlı owner farkı ve hedef ABI ayrı kaydedilir. Ölçülmeyen byte/MB sayısı uydurulmaz.

## Eski sistemi koruma

Mevcut geçerli kaynakların stdout/exit/yan etki sırası ve belgeli ABI davranışı korunur; yeni anlam eski tokenları sessiz yeniden yorumlamaz. Desteksiz yeni özellik açık ret verir; ret çalışma kabulü sayılmaz.

## Kabul ve hata ölçütleri

- 2MiB hedefte her parça sınırda, eksik/çift/bozuk modül0; kütüphaneler manifestte ayrı görülür, KB boş yükleme kod yok sanılmaz.
- Aynı oracle uygun altı motor/host profilinde; normal/transfer/hata/cancel sonrası owner ve kaynak sayısı bağımsız doğrulanır.

Olumlu değer/yan etki + hata/cleanup + eski corpus + ilan edilmiş hedef/host + RAM/hız kanıtı; ret olumlu çalışma sayılmaz.

## İmalat ve bağımlılıklar

Paket: P0. Ana S sırasına göre ilgili açık kapsam seçilir; paket etiketi eski önceliği değiştirmez.

- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U004 | U004]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U043 | U043]]
- [[10-Projeler/uxbasic/40-Tasarimlar/20261104-Birlesik-Sistem-BSS10/Ozellikler/U087 | U087]]

Daha ileri paketteki bağımlılık, gereken mevcut temel/ABI alt kabulünü belirtir; bütün ileri özelliğin bitmiş olduğunu varsaymaz. Yeni public öneri kendi N/DN karar kaydına bağlanır.

## Kaynak izi

- {"matrix_id": "V2-02", "v2_section": "2", "issue_refs": "S-024/S-027/S-028/S-072/S-117"}
- {"matrix_id": "V2-44", "v2_section": "Geliştirme araçları", "issue_refs": "S-072/S-117/S-118/S-703"}



## 2026-11-04 — Codex BSS17/S030-A ilk kod teslimi: doğrulandı

Mete plan modundan çıkıp uygulama istedi; eski16 sonrası sıra korunarak runtime imalatı başladı. __uxb_rt_str_store yeni sahiplik kaydını eski tampon bırakılmadan kurar; snapshot ve registry bad_alloc yolları mevcut fatal runtime tanısıyla exit1 verir. Gerçek allocator enjeksiyonu HEAD önce iki uncaught/exit9, sonra iki kontrollü exit1 ve eski sahipliğin korunması; beklenen fatal ret program başarısı sayılmaz. Son runtime8 auto(std/libuv/TBB), compiler33 aynı: ABI20/20, native C++128NUL ve iki OS thread8192işlem, altı motor olağan program36/36. Günlük runtime7/launcher korunur. RAM/throughput ölçümü veya genel shared-slot/CLASS/FFI/S030 kapanışı iddia edilmez. CLAIM bu dar kökte tamamlandı. Kanıt reports/bss17_s030/SONUC.md ve manifest.json; kasa IMALAT-17-S030-STRING. Sıradaki STRING kaynak-slot kilidi→son tüketim/cleanup, sonra CLASS pin/generation; eski SLEEP/DATA/PALETTE alt kuyruğu korunur.

İlk kod tesliminin tam raporu: [SONUC.md](../../reports/bss17_s030/SONUC.md). Önceki tasarım tabanı değiştirilmez; değişim manifest.json içinde ayrıca kaydedilir.


## 2026-11-04 — Codex SONUC S-722 / S-030-A DIM STRING tüketicisi

Mete sonraki adımı istedi. X64EmitDimStmt raw initializer yerine mevcut X64SyncEmitArgument + owned call-text slotu STRING başlangıcına bağlandı. Başlangıç33: dim_shared_order3/4, storage_wait1/2; iki gerçek OS işçisinde AST-x64 eski21byte, MIR-x64 doğru17byte. Yeni34/runtime8: expression30/30 (29olumlu+1eski S-160-L ret);snapshot54/54,storage40/40,NUL36/36,exception20/20. Index2kez/toplam2,4NUL/komşu42-17 ve260geçici doğrulandı. Koşullu dal seçimi korunur. Yeni runtime/ABI/opcode yok. Hata sonrası devam AST/MIR/MIR-x64 olumlu; legacy S-160-L eski33'te de reddedilir, kapı kaldırılmadı. İlk geçersiz test RETURN'ü ve eski ret beklentisiyle alınmış ham FAIL raporları korundu; son kabul ayrı expression_acceptance. Yeni34 ayrıdır;33/günlük runtime7/launcher ve runtime8 korunur. Kaynak/test kimlikleri reports/bss17_s030_next/manifest.json; ayrıntı SONUC.md ve kasa IMALAT-17-S722-DIM-STRING. S-722 bu dar kapsamda YAPILDI-DOGRULANDI; CLAIM bitti. Genel faulting ifade, bütün THROW/cancel geçici cleanup, CLASS pin/generation ve FFI ömrü açık. Yeni tüketici geçici kopya/frame slotu kullanır; RAM/hız benchmark'ı yapılmadı. Sonraki ana iş STRING normal/THROW/cancel cleanup kabulü; eski alt kuyruk korunur.

[İkinci kod teslimi ve açık sınırlar](../../reports/bss17_s030_next/SONUC.md).


## 2026-11-05 — Codex SONUC S723/S724/S725, S030 genel açık

S723 ortak kök: legacy scalar STRING owner slotları prologda1kez başlar; normal/hata/cancel epilogda release, dönüşSTRING/F64 korunur, cleanup→SECSTACK. S723.1–4 kapandı; tekrarlıDIM99kayıt/405702byte kaybı gerçek testte0/0 oldu. S724 ortak JSONescape0x00..1F kayıpsız; S725 eskiPASS post-CLI girişimde RUNNING ile yenilenir, interpreter hataları terminalFAIL; yazılamayanreport açıkerror+nonzero. Parse/PP/source erkençıkışları incomplete/RUNNINGdir, başarı sayılmaz; tamterminalveexternalruntimejournal açık. Soncompiler37/runtim8; probeayrıtestDLL. Finalnative14/14(13olumlu+1S160Lret),altımotorSTRING42/42(41olumlu+1S159Lret),NUL36/36; JSONbyte69/69,lifecycle69/69kontrol. Ara35 OOP282/282 veexpression30/30 ayrı kimliklerdir, son37de tekrarlanmış sayılmaz. Gerçekworkerkanıtı Windowsx64; AST/MIRsıralı,webworkerlar açık. HamFAILlerkorundu;ilkprobeMAINmetadataölçümyan etkisihelperscope ile ayrıldı. Son37 SHA1ab92ceaf44593db970c4228a7030f397a8c9d34b87e16f35ac75df05ca32480; eski34/33 ve üretimruntime8/7 korundu, launcher değişmedi. Kaynak+kanıthashleri reports/bss17_s030_cleanup/manifest.json; rapor SONUC.md; ana takip S030_KAPANIS_MATRISI_20261105.md. Altajan uyarıları karşılandı; CATCHcanlıyerellerierkenbırakılmadı, THROWpayload korunmadanfree yok. GenelS030 aggregate/ifadeunwind,CLASS pin/generation,ctor/dtor/FFI,JS/WASMworker ve fullreportlifecycle açık. TUR16nümerikyardımcıları/BSS17bağımlılıkları,SLEEP→DATA/RESTORElabel→PALETTEaltkuyruğuve artanS sırası korunur. Bu paket CLAIM tamamlandı; genel S030 tamamlandı değil.

Standart/kapanış matrisi: [S030_KAPANIS_MATRISI](../../ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md). [Ayrıntılı imalat](../../reports/bss17_s030_cleanup/SONUC.md). Hedef tasarım kapsamı daraltılmadı; scalar frame kabulü bütün managed aggregate/görev sağlayıcısı kabulü değildir.


## 2026-11-05 — S-728/S-729 STRING dizi ve TYPE alt kabulü

S-030/A3 içinde kalındı. Mevcut layout/store/release/temp ile owned STRING dizisi ve nested TYPE alanları bırakılıyor; borrowed parametre/hidden ABI slotları korunuyor. Tekrarlı DIM önce drop eder. REDIM PRESERVE owner hücre adresini yeni blokta aynı mantıksal indis/alan konumuna taşır; daraltma/non-preserve/boş DIM eski sahipliği bırakır. Dizi bloğunu ayıran runtime modülü bırakır. Yeni tracingGC veya dil yüzeyi yok. Son compiler49/runtime12: sahiplik38/38 (34olumlu+4eski S160Lret), depo40/40, altı motor ömür42/42 (41olumlu+1S159Lret), dizi parametre67/67 (olumlu+beklenen hata), runtime span20/20. Önceki JSON46=69/69 ve OOP44=282/282 tarihsel kimliklerdir;49da tekrarlanmış sayılmaz. Başlangıç owned local native3/18 ve6/36, tekrarlı DIM198/1188 ve297/1782, REDIM4/28, boş DIM198/1386 kayıt/bayt farkları son49da0/0. Bu registry payload+NUL metriğidir; toplam RAM/hız ölçümü değildir. S728.1–3 ve S729.1–3 dar kapıları doğrulandı; genelS030 açık. Kaçan/dizi dönüşü/kopya ömrü, cancel kullanıcıFINALLY, importedMIR kesin yaşam, CLASS/UNION/FFI/webworker ve S727 açık. Günlük launcher33/runtime7 korunur;49/runtime12 ayrı aday ve birlikte seçilmelidir. Kaynak snapshotı son49 ile aynı; hashler ve gerçek komut/çıktı/exit kanıtları reports/bss17_s030_aggregate/manifest.json. Ayrıntı reports/bss17_s030_aggregate/SONUC.md; canlı pano S030_KAPANIS_MATRISI_20261105.md. S031e geçilmedi; V2→TUR16→BSS17 ve eski alt sıra korunur.

[İmalat raporu](../../reports/bss17_s030_aggregate/SONUC.md).


## 2026-11-05 — Son51: S-030/A3 kabulü ve S-227 açık ret koruması

Son izole aday compiler51/runtime12. Owned STRING dizi/TYPE ve tekrar DIM/REDIM temizliği son adayda38/38 kontrol geçti:34 gerçek çalışma,4 mevcut legacy ret. S-728.1–3 ve S-729.1–3 dar kapıları doğrulandı. Eski V2 S-227, kaçan kayıt sonucu incelemesinde aynı sessiz sıfırlarla yeniden üretildi; yeni issue açılmadı. Gerçek kayıt dönüşü desteği açık kalırken ortak semantic ret uygulandı. Ayrı kapı12/12:altı gerçek skaler sonuç programı ve altı açık ret. Ana model koşucusuna record_return_gate eklendi ve12/12 geçti; aynı kontrollerdir. Strict JSON semantic hatası source5:26/known=true verir; LIBTYPE, CLASS reference ve dışABI örnekleri üç olumlu semantic kabul aldı. Bu üçü runtime yürütmesi sayılmaz.

Önceki49 depo40/40, ömür42/42 ve dizi parametresi67/67 ayrı tarihsel kanıtlardır. Compiler50 ömür ilk41/42de MIR60s timeout, tek hücre180s tekrar1/1 doğru; ham hata ve çıktı korundu, performans nedeni kesin sınıflandırılmadı. Aynı50 sahiplik38/38 geçti. Son51 kaynak snapshotı değişmedi. Günlük launcher33/runtime7 korunur; aday51 ile runtime12 birlikte açıkça seçilir. Genel S-030, gerçek kayıt/kaçan dizi dönüşü, cancel kullanıcı FINALLY, CLASS/UNION/FFI/webworker ve S727 açıktır. S031e geçilmedi. Kanıt reports/bss17_s030_aggregate/SONUC.md, S227_EK.md ve manifest.json; canlı pano S030_KAPANIS_MATRISI_20261105.md.

[Son rapor](../../reports/bss17_s030_aggregate/SONUC.md) · [S-227 ayrıntısı](../../reports/bss17_s030_aggregate/S227_EK.md).


## 2026-11-05 — S-030/A3 sayısal dizi blokları doğrulandı (compiler52)

BSS17→S030→A3 sayısal dizi bloğu temizliği son52 ile doğrulandı. Hedef dil tasarımı değiştirilmedi; gerçek kayıt dönüşüne veya yeni dil özelliğine girilmedi. [Kod, önce/sonra ve sınırlar](../../reports/bss17_s030_frame_arrays/SONUC.md).


## 5 Kasım2026 — S030/A3 iptal FINALLY imalat bağlantısı

Eski16 sonrası BSS17/S030/A3 imalatında S735.1–5 native kapıları son56/runtime14 ile doğrulandı. İptal CATCH'i atlayıp içten dışa FINALLY çalıştırır; sonlu helper, NUL, I64/F64, kilit bırakma ve etiketli FINALLY kabulü vardır. Aynı kaynak TRY için tek FINALLY gövdesi kullanılır; eski etiket kullanımı iptal yüzünden reddedilmez. Yeni lexer/parser yüzeyi veya dil tipi eklenmedi. Kalan S030/S734/CLASS/FFI/webworker hedefleri ve bu belgenin öneri statüleri korunur.

[Davranış standardı ve çalıştırılabilir örnek](../control/S030_IPTAL_FINALLY_20261105.md) · [Gerçek kabul ve sınırlar](../../reports/s030_handoff_20261105/SONUC.md) · [Canlı kapanış matrisi](../../ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md).
