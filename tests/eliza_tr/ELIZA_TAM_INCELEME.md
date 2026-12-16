# ELIZA 64 Doctor: Phil Spilsbury listesinin ve Türkçe uXBasic uyarlamasının tam incelemesi

**İncelenen sürümler:** Kullanıcının paylaştığı `ELIZA 64 DOCTOR 3.2 / COMMODORE 64 BASIC V2` ve bu depodaki `eliza_doktor.uxb`. **İnceleme tarihi:** 16 Kasım 2026. Özgün C64 listesinin yazarı, Mete'nin verdiği kaynak bilgisine göre **Phil Spilsbury**'dir. Türkçe uXBasic uyarlaması ayrı bir çalışmadır; Phil'in uXBasic kodu olarak sunulmaz.

**Okuma önerisi:** Önce 1–7. bölümleri oku. Sonra 8–14. bölümlerde teknik ayrıntılara geç. En sonda iki programın da satır satır açıklaması vardır. Kaynak incelemesinden çıkan sonuçlar ile gerçek çalıştırma kanıtı birbirinden ayrılmıştır. Önceki oturumda uXBasic derleyicileri Windows WinError 623 nedeniyle açılamadı; bu belge başarılı derleme veya çalıştırma raporu değildir.

## 1. Programı tek cümlede nasıl tarif ederiz?

Program, yazdığın cümlede önceden belirlenmiş sözleri bulup cümlenin bazı parçalarını hazır soruların içine yerleştiren küçük bir **kural tabanlı sohbet motorudur**.

Buradaki “motor”, kuralların uygulanmasını sağlayan ortak kod demektir. “Senaryo” ise hangi sözlerin aranacağını ve hangi yanıtların verileceğini belirleyen veri listesidir. Motor ile senaryo ayrıldığı için her yeni yanıt için yeni bir `IF` yazmak gerekmez. Verideki bir kalıbı veya yanıtı değiştirmek yeterli olabilir.

Örneğin insan `I FEEL SAD` yazar. Program `I FEEL` bölümünü tanır. Geri kalan `SAD` parçasını alır. `DO YOU OFTEN FEEL @?` şablonundaki `@` yerine koyar. Sonuç `DO YOU OFTEN FEEL SAD?` olur. “Sad” sözcüğünün üzüntü anlamına geldiğini bilmesi gerekmez. Aynı yuvaya anlamsız bir sözcük de yazılsa benzer işlem yapılabilir.

Bu nedenle programın iyi yanıt vermesi ile insan gibi anlaması aynı şey değildir. Gücü; sınırlı bir konuşma biçimini, az sayıda metin işlemiyle sürdürebilmesidir.

## 2. “30 kural”ı sıfırdan anlayalım

Bir kural dört bilgiden oluşur:

| Bilgi | Görevi | Özgün örnek |
|---|---|---|
| Kalıp | Girdide ne aranacağını belirtir | ` I FEEL #` |
| Öncelik sayısı | Amaçlanan önem sırasını kaydeder | `9` |
| Birinci yanıt | Kuralın ilk kullanımında seçilecek metin | `DO YOU OFTEN FEEL @?` |
| İkinci yanıt | Sonraki kullanımında seçilecek metin | `WHAT MAKES YOU FEEL @?` |

Kalıptaki baş ve son boşluklar gelişigüzel değildir. Sözcüğü başka bir sözcüğün içinde yanlışlıkla bulmamak için kullanılır. ` NO ` kalıbı ` KNOW ` içindeki `NO` harflerini seçmez.

### 2.1. Üç işaretin görevi

| İşaret | Nerede kullanılır? | Anlamı |
|---|---|---|
| `#` | Arama kalıbında | Buradaki metni kullanıcının cümlesinden al |
| `@` | Yanıt şablonunda | Alınan birinci parçayı buraya yerleştir |
| `%` | Yanıt şablonunda | Alınan ikinci parçayı buraya yerleştir |

`#` bir sözcükle sınırlı değildir. `I FEEL VERY TIRED TODAY` girdisinde `VERY TIRED TODAY` bir bütün olarak yakalanabilir. Bu, düzenli ifade motoru veya BASIC'in özel bir operatörü değildir. İşaretlere anlamı ELIZA'nın kendi kodu verir.

### 2.2. Sıfır yakalamalı kural

` MY MOTHER ` bulunduğunda hazır bir aile sorusu sorulur. Girdinin kalanını yanıta taşıma zorunluluğu yoktur. `MY MOTHER IS KIND` ile `MY MOTHER IS ANGRY` aynı ilk yanıtı üretebilir. Program bu iki sıfatı değerlendirerek seçim yapmaz.

### 2.3. Bir yakalamalı kural

` I FEEL #` kalıbında bir değişken alan vardır. Özgün kod bunu, `I FEEL` sözünden sonra satırın sonuna kadar olan bölüm olarak alır. `I FEEL SAD TODAY` için alınan bölüm `SAD TODAY` olur.

### 2.4. İki yakalamalı kural

` I FEEL # BECAUSE #` kalıbında iki değişken alan vardır. `I FEEL SAD BECAUSE I AM ALONE` girdisinde ilk parça `SAD`, ikinci parça `I AM ALONE` olur. Kişi yansıtma uygulanınca ikinci parça `YOU ARE ALONE` olur. İlk yanıtın `%` ile başlaması sayesinde neden önce, duygu sonra yazılabilir:

```text
DOES YOU ARE ALONE MAKE YOU FEEL SAD?
```

Bu çıktı dilbilgisi bakımından sorunludur. Tam da bu örnek, motorun iki parçayı doğru yakalamasının iyi İngilizce üretmeye tek başına yetmediğini gösterir. Koddan çıkarılan bu örnek gerçek C64 yürütme kaydı değildir. Şablonun örneğin `IS THAT WHY YOU FEEL @: %?` biçiminde değiştirilmesi sorunu azaltabilir; bu belge özgün şablonu değiştirmez.

### 2.5. Otuz kural kaç yanıt eder?

30 kural × 2 yanıt = 60 kural yanıtı şablonu vardır. Bunlara altı genel yanıt, bir tekrar uyarısı, iki satırlık hatırlatma, karşılama ve veda eklenir. `#` ile alınan metinler değiştiği için ekranda kurulabilecek bütün cümlelerin sayısı 60 değildir. Buna rağmen program yeni bir düşünce üretmez; sınırlı şablonları doldurur.

## 3. Kuralların tamamı nasıl okunur?

Belgenin sonundaki **Ek A**, 30 kuralın her birini yan yana gösterir: özgün İngilizce kalıp, Türkçe uyarlamadaki kalıp, öncelik, özgün iki yanıt, Türkçe iki yanıt ve bir örnek girdi. Böylece hiçbir kural yalnız “benzeri” diye geçilmez.

Gruplar şöyle özetlenebilir:

| Kural numaraları | Konu | Önemli davranış |
|---|---|---|
| 1 | Duygu + neden | İki parçayı ayırır; en önce denenir |
| 2–6 | Anne, baba, aile, erkek/kız kardeş | Özel aile sözcükleri, genel `MY`/`BENIM` kuralını geçer |
| 7–10 | Duygu, yapamama, hatırlama | Bir metin parçası alınır |
| 11–15 | Kendini anlatma, istek, ihtiyaç, dilek | Değişken parçalı yanıtlar |
| 16–17 | Rüya/rüyalar | Tekil ve çoğul ayrı kurallardır |
| 18–20 | Neden, düşünce, inanç | Bir parça alınır; bazı yanıtlarda kullanılmaz |
| 21–23 | Özür ve bilgisayar | Hazır yanıtlar |
| 24 | Genel `MY` / `BENIM` | Bir parça alır ve tek konuluk belleği günceller |
| 25 | `YOU ARE` / `SEN` | Program hakkındaki ifadeye karşılık verir |
| 26–27 | Belki/galiba | Belirsizlik yanıtları |
| 28 | Genel `YOU` / `SANA` | Programa yöneltilen söze hazır yanıt |
| 29–30 | Evet/hayır | Onay veya ret yanıtı |

Türkçedeki 28. kuralın `SANA #` olarak seçilmiş olması, İngilizcedeki bütün `YOU #` kullanımlarını kapsamaz. Bu sürüm bire bir dilsel eşdeğerlik sağlamaz; sınırlı bir Türkçe senaryo uyarlamasıdır.

## 4. Bir konuşma turu baştan sona

Özgün programın yaptığı işlemler sırasıyla şöyledir:

1. Klavyeden bir satır alır. Enter'a basılana kadar karakterleri biriktirir.
2. Altı noktalama işaretini boşluğa çevirir. Art arda gelen boşlukları azaltır. Baştaki ve sondaki boşlukları keser.
3. Girdi boşsa yeniden bekler. Tam olarak `BYE` ise çıkar.
4. Düzenlenmiş girdi hemen önceki girdinin aynısıysa tekrar uyarısı verir.
5. Birinci kuraldan otuzuncuya kadar sırayla eşleştirme dener. İlk başarılı kuralda durur.
6. Gerekliyse bir veya iki metin parçası çıkarır. Bu parçalardaki bağımsız kişi sözcüklerini değiştirir.
7. Kazanan kural genel `MY` ise alınan parçayı tek konuluk belleğe yazar.
8. O kurala ait yanıt sırasını ilerletir: 1, 2, 1, 2…
9. Seçilen yanıt şablonuna parçaları yerleştirir; sonucu yazdırır.
10. Hiçbir kural uymadıysa rastgele altı seçimden birine gider. Bellek dolu ve seçim 1 ise eski konuyu hatırlatır; değilse genel soru sorar.
11. Yeni girdi bekler.

Burada 10. adım, başarılı eşleştirmeden sonra ayrıca çalışmaz. Bir turda normalde ya kural yanıtı ya genel/bellek yanıtı seçilir.

### 4.1. Yanıt sırası bütün program için ortak değildir

Örneğin önce anne kuralını, sonra baba kuralını çalıştırırsan ikisi de kendi birinci yanıtını verir. Anne kuralı ikinci kez kullanıldığında kendi ikinci yanıtına geçer. Babanın yanıt sayacı anneyi etkilemez.

Art arda bire bir aynı girdiyi yazmak sayaç ilerletmez; tekrar kontrolü kural taramasından önce yapılır. Araya farklı bir cümle koymak gerekir. Boş girdi önceki dolu girdiyi silmez; bir boş satırdan sonra aynı dolu cümleyi yazmak da tekrar sayılabilir.

### 4.2. Öncelik ile cümledeki sıra aynı şey değildir

`I WANT TO TALK ABOUT MY MOTHER` cümlesinde önce `I WANT` yazsa da anne kuralı daha önce denenir ve kazanır. Kural sırası, cümlede önce görünen sözcükten daha önemlidir. Aynı öncelikteki kurallarda da dosyada önceki olan kazanır; örneğin hem anne hem baba içeren cümlede anne kuralı babadan önce gelir.

## 5. Lexer ve parser gerçekten var mı?

“Lexer”, metni sözcük veya işaret gibi küçük birimlere ayıran bölümün adıdır. “Parser”, bu birimlerin hangi yapıya uyduğunu kontrol eden bölümün adıdır. Bir derleyicide bunlar büyük ve ayrı bileşenler olabilir. ELIZA listesindeki işlemler çok daha küçüktür.

| Bölüm | Özgün C64 satırları | uXBasic satırları | Ne yapar? | Doğru teknik adlandırma |
|---|---|---|---|---|
| Girdi toplama | 230–320 | 175–178 | Klavyeden metin alır | Girdi katmanı |
| Noktalama/boşluk temizliği | 330–440, 1400–1460 | 25–56, 179, 182 | Eşleştirmeye uygun metin hazırlar | Normalleştirme; tek başına lexer değildir |
| Kural yükleme | 70–180 | 139–168 | `#` sayar, sabit parçaları ayırır | Küçük ve kısıtlı bir kalıp ayrıştırıcısı |
| Kural yürütme | 490–700 | 188–192, 225–264 | Sabit parçaları sırayla arar, metin dilimlerini alır | Örüntü eşleştirici / parçalara ayırma |
| Sözcüklere bölme | 1000–1140 | 58–92 | Boşluklara göre bağımsız sözcük çıkarır | Basit tokenleştirme; lexer benzeri en açık bölüm |
| Kişi sözcüğü dönüştürme | 1200–1300 | 70–83 | `I→YOU` veya `BEN→SEN` yapar | Sözlüksel yeniden yazım |
| Yanıt şablonu okuma | 1500–1590 | 94–109 | `@` ve `%` işaretlerini bulur | Küçük şablon yorumlayıcısı |
| Doğal dil dilbilgisi | Yok | Yok | Özne, yüklem, zaman veya olumsuzluk ağacı kurmaz | Tam doğal dil parser'ı yok |
| AST / MIR oluşturma | Yok | Yok | Sohbetin kendisi sözdizim ağacı veya ara temsil üretmez | uXBasic derleyicisiyle karıştırılmamalı |
| Anlam çözümleme | Yok | Yok | Söylenenin doğru/yanlış olduğunu veya gerçek anlamını değerlendirmez | Semantik anlama yok |

`READ`, `DATA` satırlarını BASIC dilinin kendi mekanizmasıyla okur. Bu satırları okuyabilmesi, ELIZA'nın içinde BASIC derleyicisi bulunduğu anlamına gelmez. uXBasic sürümünü çalıştıran uXBasic'in kendi lexer/parser/AST/MIR bileşenleri de sohbet programının parçası değildir.

### 5.1. Küçük kalıp dilinin kabul ettiği biçimler

Özgün C64 kodundaki güvenilir kullanım, eldeki veri kümesinin kullandığı şu üç biçimle sınırlıdır:

```text
SABIT_METIN
SABIT_METIN#
SABIT_METIN#ARA_METIN#
```

İkinci biçimde `#` sonrasında kalan `D$` okunmasına rağmen eşleştirici bunu kullanmaz. Üçüncü biçimde son karakterin `#` olduğu varsayılır; `175` son karakteri koşulsuz keser. `#` işaretini dilediğin yere koyabilen genel bir kalıp dili yoktur. Hatalı kalıp için açıklayıcı denetim de yoktur.

uXBasic uyarlaması tek alan için `SABIT_METIN#SON_METIN` biçimini de ele alır. Türkçe `KENDIMI # HISSEDIYORUM` bunun içindir. Son metinden sonra yalnız boşluk kalmasını ister. Buna rağmen üç veya daha fazla yakalama, kaçış işareti ve iki alanlı kalıbın ardından ayrı bir son metin desteklenmez.

## 6. Alt programlar ve işlevler

### 6.1. Özgün C64 programındaki alt programlar

C64 sürümünde adlandırılmış `FUNCTION` yoktur. `GOSUB 1400` gibi çağrılar, numaralı satıra gidip `RETURN` ile geri döner. Girdi ve sonuçlar ortak değişkenlerde taşınır.

| Alt program | Girdi | Çıktı | Değiştirdiği ortak geçiciler | Neden var? |
|---|---|---|---|---|
| 1000–1140: sözcüklere ayır ve yansıt | `T$` | Yansıtılmış `T$` | `O$`, `SP`, `J`, `W$`, `T$` | Parçadaki bütün bağımsız sözcükleri tek tek dönüştürür |
| 1200–1300: bir sözcüğü yansıt | `W$` | Değişmiş veya aynı `W$` | `W$` | Küçük bir dönüşüm tablosu uygular; 1000 tarafından çağrılır |
| 1400–1460: kenar boşluklarını kes | `T$` | Kırpılmış `T$` | `T$` | Hem bütün girdi hem yakalamalar için aynı iş kullanılır |
| 1500–1590: yanıtı birleştir | `S$`, `BX$`, `BY$` | `O$` | `O$`, `SP`, `J`, `C$` | Şablonun sabit metni ile yakalanan metinleri birleştirir |

Ortak değişkenler hafif bir çözüm sunar ama bağımlılıkları gizler. Örneğin 1000 çağrısı `O$`'yi değiştirir; çağıran kod onu saklanmış bir eski sonuç sanmamalıdır. Eldeki akışta `N` korunur ve doğru kurala ait yanıt seçilebilir. Sırf değişkenler ortak diye mevcut kodda mutlaka bir bozulma bulunduğu söylenemez.

### 6.2. uXBasic işlevleri ve etiketli bölümleri

| Birim | Konum | Girdi → çıktı | Ayrıntılı görev |
|---|---|---|---|
| `MetinDegistir` | 5–23 | Üç metin → metin | Eşleşen alt dizeleri soldan sağa değiştirir; boş arama verilirse kaynak metni döndürür |
| `Sadelesmis` | 25–56 | Bir metin → metin | Türkçe harfleri ASCII karşılığına çevirir; büyütür; noktalama ve boşlukları düzenler |
| `Yansit` | 58–92 | Bir metin → metin | Boşluklarla ayrılmış tam sözcükleri `SELECT CASE` tablosuna göre dönüştürür |
| `YanitKur` | 94–109 | Şablon + iki parça → metin | Yalnız şablonu tarar; her `@`/`%` için ilgili parçayı ekler |
| Başlangıç bölümü | 111–173 | `DATA` → diziler | Kuralları yükler, işaretleri sayar, sabit parçaları hazırlar |
| `Sohbet` | 175–219 | Kullanıcı girdisi + durum → yanıt + yeni durum | Tekrar, kural seçimi, yanıt sırası, bellek ve genel yanıtlara karar verir |
| `Bitis` | 221–223 | Çıkış isteği → sonlandırma | Veda yazdırıp `END` ile programı bitirir |
| `EslesmeAra` | 225–264 | Ortak `girdi`, `kural`, diziler → `bulundu`, iki parça | Bir kural için girdi üzerinde arama yapar; `GOSUB` ile çağrılır |

İlk dört işlev parametre ve dönüş değeri kullanır. `EslesmeAra` hâlâ ortak değişkenler kullanan bir alt programdır; bu sürüm tamamen bağımsız işlevlerden oluşmaz. `Sohbet` ve `Bitis` etiketleri de işlev değildir.

### 6.3. `MetinDegistir` neden kendisine verdiğimiz yeni metni tekrar aramıyor?

Kaynağı soldan sağa okur ve sonucu ayrı bir metne yazar. Örneğin `A→AA` dönüşümünde eklediği iki `A` üzerinde tekrar işlem yapmaz. Kaynakta tüketilen `A` kadar ilerler. Bu tasarım hem aynı turda yeniden değişimi hem sonsuz genişlemeyi önler. Boş arama için erken dönüş de ilerleme miktarının sıfır olmasını engeller.

Bu yardımcı uXBasic çekirdeğinde hazır karşılık bulunmadığının kanıtı olarak yazılmadı. Mevcut kütüphanelerin bütününü tarayan bir envanter yapılmadan “uXBasic'te değiştirme işlevi yok” sonucu çıkarılmamalıdır.

## 7. Değişkenler: hangi kutuda ne tutuluyor?

| C64 adı | Türkçe uyarlamadaki karşılığı | Anlamı ve ömrü |
|---|---|---|
| `K$(N)` | `kalip(kural)` / `onEk(kural)` | C64'te yüklemeden sonra yalnız ilk `#` öncesi kalır; uyarlamada özgün kalıp ayrıca saklanır |
| `D$(N)` | `araEk(kural)` | İki yakalama arasındaki ayraç; uyarlamada tek yakalamanın son eki de olabilir |
| `R$(...)` | `yanitBir`, `yanitIki` | Yanıt şablonları; oturum boyunca sabit |
| `V(N)` | `oncelik(kural)` | Okunur fakat seçimde karşılaştırılmaz |
| `H(N)` | `yuvaSayisi(kural)` | Kaç `#` bulunduğu |
| `Q(N)` | `yanitSirasi(kural)` | Kural başına 0 başlangıcı, sonra 1/2 dönüşümü |
| `A$` | `girdi` | Ham giriş, sonra temizlenmiş ve kenarlarına boşluk eklenmiş giriş |
| `B$` | `Sadelesmis` içindeki `sonuc` | Temizleme sırasında üretilen ara metin |
| `P$` | `onceki` | Önceki dolu ve normalleştirilmiş girdi; yalnız bir tane |
| `M$` | `bellek` | Son genel sahiplik konusu; yalnız bir tane |
| `BX$` | `ilkParca` | İlk yakalama; sonra kişi sözcükleri yansıtılmış hâli |
| `BY$` | `ikinciParca` | İkinci yakalama; sonra yansıtılmış hâli |
| `T$` | İşlev parametreleri/sonuçları | Alt programlar arasında taşınan çalışma metni |
| `S$` | `secilenYanit` | Bu tur seçilmiş şablon |
| `O$` | İşlevlerdeki `sonuc` | Üretilen son veya ara metin |
| `C$` | `harf` | O an okunan tek karakter/bayt parçası |
| `W$` | `sozcuk` | O an dönüştürülen bağımsız sözcük |
| `N` | `kural` | Denenen/kazanan kuralın numarası |
| `J` | İşleve göre yerel `konum` | Metinde dolaşma sayacı |
| `I` | `Sadelesmis` yerel `konum` | Girdi temizleme sayacı |
| `Z` | `tarama` | Sabit ön parçanın girdide aranacağı başlangıç |
| `Y` | `ayirac` | İç ayıracın girdide aranacağı konum |
| `SP` | `ilkIsaret`, `yakalama`, `baslangic` | C64'te farklı aşamalarda tekrar kullanılan başlangıç konumu |
| `L`, `D` | `LEN(onEk(...))`, `LEN(araEk(...))` | Sabit parçaların uzunlukları |
| `F` | Boşluk kontrolü | Önceki eklenen karakterin boşluk olup olmadığını tutar |
| `X` | `secim` | Genel yanıt/bellek seçimi için 1–6 sayısı |
| Yok | `bulundu` | Uyarlamada eşleştirme sonucunu taşıyan açık bayrak |

C64'te `$` metin türünü gösterir; uXBasic'te bunun yerine `AS STRING` yazıldı. C64'te `DIM K$(30)` üst sınırı 30 olan bir dizi açar; bu program yalnız 1–30 indislerini kullanır. Her kuralın iki yanıtı C64'te `2N−1` ve `2N` konumlarındadır. Örneğin kural 7'nin yanıtları 13 ve 14'tür. uXBasic uyarlaması bunları ayrı iki dizide saklayarak bu aritmetiği azaltır.

## 8. Zekice düşünülmüş çözümler ve sınırları

| Çözüm | Özgün satırlar | Neden iyi? | Sınırı |
|---|---|---|---|
| Kuralları `DATA` içinde tutma | 90, 2010–2302 | Motoru her yanıt için değiştirmeden içerik düzenlenebilir | 30 kural sayısı ve iki yanıt varsayımı sabittir |
| Yüklerken `#` parçalama | 100–175 | Aynı kalıbı her turda tekrar çözümleme işini azaltır | Genel veya doğrulanan bir kalıp derleyicisi değildir |
| Baş/son boşluklarla sınır koruma | 440 ve veri kalıpları | Sözcük içi yanlış eşleşmeleri azaltır | Ek almış Türkçe sözcükleri tanımaz |
| Özel kuralları öne koyma | 480–490 ve veri sırası | `MY MOTHER`, genel `MY` tarafından yutulmaz | Sıra bozulursa `V` bunu düzeltmez |
| İlk başarılı kuralda durma | 710 | Kararın anlaşılması kolaydır; gereksiz kalan tarama yapılmaz | Bir turda birden fazla konuyu birleştirmez |
| İki yakalamayı ayrı saklama | 640–650 | “Duygu + neden” ilişkisini yanıtta farklı sıraya koyabilir | Bağın doğruluğunu anlamaz; iki yuvayla sınırlıdır |
| Tam sözcük yansıtma | 1000–1300 | `I` harfini her sözcüğün içinde bozmaz | Zamir durumu ve fiil çekimi bağlama göre çözülmez |
| Dönüşümden hemen sonra `RETURN` | 1200–1280 | `I→YOU→I` gibi aynı geçişte geri dönüşü önler | Seçilen tek dönüşümün dilbilgisel doğruluğu garanti değildir |
| Kural başına dönen yanıtlar | 760–770 | Aynı konu her seferinde tek cümleyle karşılanmaz | İki tur sonra döngü kolay fark edilir |
| Tek konuluk bellek | 750, 810, 840–844 | Kullanıcıya eski konuya dönüldüğü hissini verir | Yalnız son genel `MY` konusu kalır; aile kuralları bunu doldurmaz |
| Belleği yalnız eşleşme yokken kullanma | 700–844 | Uygun bir anlık kurala rağmen eski konuyla araya girmez | Ne zaman döneceği anlam üzerinden seçilmez |
| Kullanılmış belleği temizleme | 844 | Aynı eski konunun her rastgele seçimde dönmesini önler | Daha eski konulara dönülemez |
| Şablonu ayrı tarayıp çıktı üretme | 1500–1590 | Kullanıcıdan gelen `@`/`%` tekrar yorumlanmaz | İşareti sabit metin olarak yazmak için kaçış biçimi yoktur |
| Son sözcük için ek boşluk | 1020 | Son sözcük için ayrı bir sonlandırma kodu gerekmez | Sözcük ayırıcı yalnız normal boşluktur |
| 70 karakterlik girdi sınırı | 280 | C64'ün sınırlı metin ortamında işi sınırlar | Bu bir dilsel sınırlama değildir; uzun cümleyi keser |

Bu fikirlerin ELIZA tarihindeki bütün sürümlere göre özgün icatlar olduğu iddia edilmiyor. İncelenen liste içinde iyi çalışan tasarım tercihleri olarak değerlendiriliyor.

## 9. Neden gördüğün bazı ELIZA örneklerinden farklı duruyor?

En kısa BASIC örneklerinde bir anahtar sözcük bulunur, onun ardından gelen bölüm alınır ve tek bir hazır soru sorulur. Bu liste ise iki alanlı kalıp, ayrı kural önceliği düzeni, her kurala ait yanıt sayacı, önceki girdi denetimi, tam sözcük yansıtma ve gecikmeli hatırlatma kullanıyor. Bu özelliklerin birlikte bulunması kısa bir “anahtar sözcük → cevap” örneğinden daha gelişmiş görünmesini açıklar. Senin daha önce gördüğün bütün sürümlerin kaynakları elimizde olmadığı için “hepsinden daha gelişmiş” sonucu çıkaramayız.

Weizenbaum'un 1966 makalesinde motor ile konuşma senaryosu ayrımı, anahtar sözcük sırası, parçalama ve yeniden birleştirme anlatılır. Özgün sistemde bir anahtara birden fazla parçalama ve yanıt listesi bağlanabilir; kalıp gösterimi bu C64 listesindeki iki `#` biçiminden daha geniştir. Makaledeki bellek de tek değişkenlik bu uygulamadan daha kapsamlıdır. Dolayısıyla Phil'in listesi, ELIZA yaklaşımının küçük bir C64 uygulaması olarak görülmelidir; 1966 sisteminin bütün özelliklerini eksiksiz taşımış sayılmaz. Kaynak: [Weizenbaum, 1966, özgün makale PDF'si](https://courses.cs.umbc.edu/undergraduate/CMSC471/papers/weizenbaum.eliza.1966.pdf).

| Karşılaştırma | Çok kısa anahtar sözcük örneği | Phil'in listesi | Bu Türkçe uyarlama |
|---|---|---|---|
| Motor/veri ayrımı | Örneğe göre değişir | `DATA` tabanlı | `DATA` tabanlı |
| Birden fazla yakalama | Çoğu basit örneğin ötesinde bir ihtiyaç | İki ayrı alan | İki ayrı alan |
| Öncelik | Örneğe göre değişir | Dosya sırası | Dosya sırası |
| Önceki cümleyi tanıma | Örneğe göre değişir | Tek önceki girdi | Tek önceki girdi |
| Konu belleği | Örneğe göre değişir | Tek `MY` konusu | Tek `BENIM` konusu |
| Kişi yansıtma | Basit değiştirme veya hiç yok | Tam sözcük tablosu | Türkçe tam sözcük tablosu |
| Tek yakalamadan sonra sabit son metin | Örneğe göre değişir | Eşleştirmede kullanılmaz | Desteklenir |
| Türkçe ek çözümleme | Genellikle bu örneklerin konusu değildir | Yok | Yok |

## 10. Kusurlar, eksikler ve somut karşı örnekler

### 10.1. Öncelik sayıları davranışa katılmıyor

`V(N)` yalnız 90. satırda doldurulur. Seçim döngüsünde kullanılmaz. Veride `MY` kuralını `MY MOTHER` kuralının önüne taşırsan, `MY` düşük sayı taşısa bile önce kazanabilir. Türkçe sürümde `oncelik` için de aynı durum vardır. Bu, mevcut sıralı veriyle yanlış seçim yapıldığı anlamına gelmez; sayıların otomatik güvence sağlamadığı anlamına gelir.

### 10.2. Özgün kod küçük harfi büyütmüyor

Girdide harf dönüştüren bir komut yoktur. Kalıplar büyük harflidir. Normal metin karşılaştırmasında küçük harfler aynı kabul edilmez. C64'ün karakter/klavye modu hangi karakter kodlarının üretileceğini etkiler; bu nedenle “her durumda her küçük harfli giriş çalışır” denemez. Uyarlama `Sadelesmis` ile açık dönüşüm yapar.

### 10.3. İki alanlı kuralda ilk tek harf reddediliyor

660. satır `LEN(BX$)>1` ister. `I FEEL X BECAUSE Y` girdisinde ilk alanın ham metni `X` olduğundan uzunluğu 1'dir. Birinci kural başarısız olur; daha sonra genel `I FEEL #` kuralı bütün `X BECAUSE Y` bölümünü alabilir. İkinci alanda ise girdiye eklenen son boşluk uzunluğa katılabildiği için `Y ` iki karakter sayılır. Bu asimetri, “iki alan da en az bir harf olsun” niyetiyle aynı değildir. Uyarlama önce kırpıp boş olmamayı kontrol eder.

Tek alanlı özgün kuraldaki 580. satırın durumu farklıdır: `X ` uzunluk 2 olduğu için tek harfli yakalamayı kabul edebilir. Önceki genel açıklamayı “özgün sürüm bütün tek harfleri reddeder” diye okumamak gerekir.

### 10.4. Kişi yansıtma dilbilgisini bilmez

`I THINK YOU LIKE ME` için genel yansıtma `I LIKE YOU` parçasını verebilir; yanıt şablonuna göre uygun ya da uygunsuz sonuç oluşur. Daha açık bir örnek `I AM AFRAID OF YOU` girdisidir: yakalanan `AFRAID OF YOU`, `AFRAID OF I` olur. `YOU` sözcüğünün burada nesne durumunda olması gerektiği çözülmez. Türkçede de `üzgünüm`, `annem`, `bana`, `benim` aynı türden öğeler değildir; bağımsız sözcük tablosu çekim eklerini dönüştürmez.

### 10.5. Olumsuzluk ve çoklu cümle anlamı yok

`I DO NOT WANT TO DISCUSS MY MOTHER` cümlesi yine anne kuralına girebilir. Program “annemden söz etmek istemiyorum” isteğini anlayıp konuyu kapatmaz. `I AM HAPPY. NO, I AM SAD` girdisindeki noktalar boşluk olduğu için iki ayrı cümle tek bir arama alanına dönüşür. Sonraki metin bir yakalamanın içine karışabilir.

### 10.6. Bellek bütün konuşma geçmişi değildir

`MY DOG` konusu kaydedilir. Sonra genel `MY JOB` kuralı çalışırsa eski köpek konusu silinip iş konusu kalır. `MY MOTHER` özel aile kuralı tarafından karşılandığı için aynı turda genel `MY` belleği doldurulmaz. Kural eşleşmeyen her turda hatırlatma zorunlu da değildir: 1–6 rastgele seçiminde yalnız 1 bunu açar. Bellek varsa ve seçimlerin eşit dağıldığı varsayılırsa koşullu olasılık yaklaşık 1/6'dır; bütün konuşma turları için sabit 1/6 değildir.

### 10.7. Özgün biçim tek yakalamadan sonraki sabiti kontrol etmiyor

Veriye ` I FEEL # TODAY ` eklemek, motorun `TODAY` sözcüğünü zorunlu araması anlamına gelmez. `D$` dolsa da H=1 eşleştirme yolu onu kullanmaz. Mevcut özgün 30 kuralın tek alanlıları sonda `#` kullandığı için bu kısıt veriyle uyumludur; sorun yeni kalıp tasarlarken ortaya çıkar.

### 10.8. Kaynak yorumundaki “en çok iki ekleme” tam doğru değil

1500. satırdaki yorum iki eklemeden söz eder. Gerçekte 1520–1580 döngüsü şablondaki bütün `@` ve `%` karakterlerini değiştirir. Sınır iki **farklı parça**dır; aynı parça şablonda üç kere kullanılsa üç kere eklenebilir. Uyarlamadaki `YanitKur` da aynı iki parçayı birden fazla yere koyabilir.

### 10.9. C64 giriş süzgeci bütün kontrol karakterlerini elemez

280. satır yalnız kodu 32'den küçük olan karakterleri atar. Programın kendisinin ekran temizlemek için kullandığı 147 gibi daha büyük kodlar bu koşuldan geçebilir. Bu tür bir karakter girilebilirse 290. satırdaki `PRINT` görünümü etkileyebilir. Bu, olağan harflerle yazarken mutlaka yaşanan bir hata olarak sunulmaz; süzgecin “yalnız görünen harfleri kabul et” koşuluna eşdeğer olmadığını gösterir.

### 10.10. Türkçe uyarlama özgün cümle biçimlerinin tamamını karşılamıyor

`HATIRLIYORUM #` kalıbı `Hatırlıyorum okul günlerimi` biçimini kabul eder; `Okul günlerimi hatırlıyorum` için son fiilli ek kalıp yoktur. `İhtiyacım biraz dinlenmek` örneği de birçok kullanıcının tercih edeceği `Biraz dinlenmeye ihtiyacım var` cümlesinin eşdeğer yakalaması değildir. `İnanıyorum başaracağıma` kalıbında da benzer söz dizimi kısıtı vardır. Bunlar Türkçeleştirmenin henüz sınırlı olduğunu gösterir.

### 10.11. Bazı şablonlar parçaya eklenen söz yüzünden bozuk durabilir

Türkçe birinci kuralın `YALNIZIM nedeniyle UZGUN hissettiğini…` sonucu doğal bir cümle değildir. Bu, iki alanın bulunduğunu gösterir ama iyi Türkçe üretmez. Daha uygun bir senaryo yanıtı, `Duygunu “@”, nedenini “%” diye anlattın. Bu bağlantıyı açar mısın?` gibi parçaları doğrudan alıntılayan bir biçim olabilir. Bu incelemede davranış değişikliğine gidilmedi; öneri olarak kaydedildi.

### 10.12. UTF-8 ve özgün yazımı koruma

Uyarlama, Türkçe UTF-8 harflerin bilinen bayt dizilerini ASCII harflere çevirir. Daha sonra sözcük yakaladığı için kullanıcı sözleri yanıtta sadeleştirilmiş büyük harflerle görünür. Görsel olarak aynı harfi birleşen işaretlerle kodlayan Unicode biçimleri için genel normalleştirme yoktur. Ayrıca terminalin sabit Türkçe yanıtları doğru göstermesi ortamın kodlama desteğine bağlıdır.

### 10.13. Uzunluk, rastgelelik ve EOF

Özgün giriş 70 karakterle sınırlıdır. Uyarlamada bu sınır kaldırılmıştır; gerçek sınır ve satır okuma davranışı `INPUT` uygulamasına bağlıdır. Uzun metin, art arda metin birleştirmeleri ve iç içe aramalar nedeniyle pahalılaşabilir. Kodda açık rastgele tohum kurulumu yoktur; bu yüzden yeniden başlatmalar arasında bağımsız rastgele diziler sağlandığı iddia edilmez. Uyarlamadaki standart girdinin bitişi, yani EOF için özel çıkış yolu yoktur; örnek girdi dosyası çıkış cümlesiyle biter.

### 10.14. uXBasic uyumluluğu hâlâ açık bir kabul maddesi

Kaynağın görünüşte dil sözdizimine uygun olması, bütün kullanılan komutların ve `GOSUB`/döngü etkileşimlerinin motorlarda doğru çalıştığını kanıtlamaz. Derleyici başlatma engeli yüzünden gerçek kontrol yapılamadı. Kaynak incelemesi veya Python'daki benzer bir hesap, bu açığı kapatmaz.

## 11. Algoritmanın maliyeti ve C64 için tasarım yorumu

Kural sayısına `R`, girdi uzunluğuna `n`, en uzun sabit arama parçasına `p`, şablon uzunluğuna `s` diyelim. Özgün programda R=30 ve giriş n≤70 olarak sınırlandırılmıştır.

| İş | Kabaca yapılan çalışma | Açıklama |
|---|---|---|
| Başlangıçta kalıp parçalama | Bütün kalıp uzunluklarının toplamı | Bir kez yapılır |
| Sıfır/bir alanlı kuralları tarama | En kötü durumda yaklaşık `R × n × p` karşılaştırma maliyeti | Dil çalışma zamanındaki metin kopyalama maliyeti ayrıca vardır |
| İki alanlı kural | Ön eşleşmeler çoksa yaklaşık `n² × p` karşılaştırma davranışı oluşabilir | Bu veri kümesinde yalnız bir iki alanlı kural vardır |
| Sözcük yansıtma | Karakter taraması ve sözcük başına küçük sabit tablo | Sözlük büyüklüğü burada sabittir |
| Şablon tarama | `s` karakter ziyareti ve eklenen parçalar | Birleştirmelerin bellek davranışı sonucu etkiler |
| Saklanan konuşma durumu | Önceki bir girdi, tek konu, 30 sayaç | Bütün geçmiş birikmez |

Bu tablo gerçek hız ölçümü değildir. Metinleri her karakterde yeniden birleştiren uygulamalarda kopyalama maliyeti doğrusal taramayı karesel maliyete yaklaştırabilir. C64'te çöp toplama ve BASIC yorumlama maliyeti de vardır. Gerçek gecikme, RAM kullanımı ve uXBasic karşılaştırması çalıştırılarak ölçülmelidir; bu belgede ölçülmüş sayı uydurulmadı.

Kısa girdiler ve 30 sabit kural için basit ardışık arama anlaşılır bir tercihtir. Buraya sırf modern görünsün diye büyük bir ayrıştırıcı veya sinir ağı eklemek mevcut örneğin öğretici değerini kendiliğinden artırmaz.

## 12. İnceleme sırasında önerilen geliştirme sırası

| Sıra | Somut iş | Beklenen yarar | Bu turdaki durum |
|---|---|---|---|
| 1 | Derleyicinin açılmasını sağlayan ortamda mevcut kaynağı AST/MIR çalıştır | Gerçek sözdizimi ve davranış hataları görülür | Engelli; tamamlandı sayılmadı |
| 2 | 30 kuralı, tekrar/bellek/çıkış yollarını aynı girdilerle doğrula | Çalışan temeli kanıtlar | Kaynak/referans düzeyinde incelendi |
| 3 | Yakalanan metni özgün yazımıyla ayrıca tut | `UZGUN` yerine kullanıcının `üzgün` yazısı gösterilebilir | Öneri; Unicode konum eşlemesi gerekir |
| 4 | Türkçe son fiilli hatırlama/ihtiyaç/inanç kalıpları ekle | Günlük Türkçe daha az zorlanır | Öneri; 30 sabiti de güncellenmeli |
| 5 | Yanıtları alıntılayan ve dilbilgisine daha az bağımlı şablonlarla düzenle | Yakalama doğruyken bozuk cümle oluşması azalır | Öneri |
| 6 | Kuralları yüklerken işaret sayısını ve biçimini denetle | Yanlış `DATA` açık hata verir | Öneri |
| 7 | Sayısal önceliği gerçekten uygula veya sıralama gereğini açık sözleşme yap | Veri düzenlenirken sessiz öncelik değişimi azalır | Öneri; mevcut davranış korunuyor |
| 8 | Birden çok konu için sınırlı kuyruk düşün | Eski konuların hemen kaybolması azalır | Öneri; özgün örneğe zorunlu değil |

Bu işler uXBasic diline yeni sözdizimi ekleme kararı değildir. Çoğu, ELIZA uygulamasının veri ve kod düzenlemesidir. Kullanıcının isteği inceleme olduğu için bu turda konuşma davranışı değiştirilmedi; kaynak başlığına yazar atfı eklendi.

## 13. Bu belgede ne kanıtlandı, ne kanıtlanmadı?

| Sonuç türü | Dayanak | Güven sınırı |
|---|---|---|
| Kodun hangi sırayla işlem yaptığı | Özgün liste ve canlı uyarlamanın satırları | Kaynak okuması |
| 30 kural, 60 yanıt, öncelik sayısının kullanılmaması | `DATA` kayıtları ve kod başvuruları | Yapısal kaynak denetimi |
| Bir örneğin hangi kalıba uyduğu | Ayrı Python referans hesabı | C64 veya uXBasic çalıştırması değildir |
| Satır açıklamalarının kapsaması | Her kaynak satırının tabloyla eşleştirilmesi | Açıklamanın kapsamını kanıtlar; derleme doğruluğunu değil |
| Özgün programın C64'te gerçek sonucu | Bu turda emülatörde yürütme yapılmadı | Kanıt yok |
| Uyarlamanın AST/MIR/native/JS/WASM sonucu | Önceki başlatma WinError 623 ile engellendi | Kanıt yok |
| Performans üstünlüğü | Zaman veya RAM ölçülmedi | İddia yok |
| Facebook yazar atfı | Mete'nin verdiği grup ve profil bilgisi | Gönderinin tekil bağlantısı sağlanmadı; bağımsız gönderi doğrulaması yok |

Kaynak açıklamalarında “verir”, “alır”, “gider” sözcükleri algoritmanın kaynakta tarif edilen davranışını anlatır. Bunları gerçek cihazda gözlenmiş terminal kaydı olarak okumamak gerekir.

## 14. Kaynaklar ve atıf ayrımı

1. **Phil Spilsbury**, `ELIZA 64 DOCTOR 3.2 / COMMODORE 64 BASIC V2`: kullanıcı tarafından bu konuşmaya yapıştırılan tam liste. Yazar bilgisi son mesajda kullanıcı tarafından verildi. Grup: [BASIC Programming Language](https://www.facebook.com/groups/2057165187928233/). [Grup profili](https://www.facebook.com/groups/2057165187928233/user/100000807409357/). Bunlar tekil paylaşım bağlantısı değildir.
2. **Joseph Weizenbaum (1966)**, *ELIZA—A Computer Program for the Study of Natural Language Communication Between Man and Machine*, Communications of the ACM, 9(1), 36–45. [DOI](https://doi.org/10.1145/365153.365168), [özgün makalenin PDF kopyası](https://courses.cs.umbc.edu/undergraduate/CMSC471/papers/weizenbaum.eliza.1966.pdf). Yalnız tarihsel sistemle sınırlı karşılaştırma için kullanıldı.
3. **Commodore 64 Programmer's Reference Guide**, BASIC Programming Rules, s. 7. [Üretici kılavuzunun sayfa aktarımı](https://www.devili.iki.fi/Computers/Commodore/C64/Programmers_Reference/Chapter_1/page_007.html). C64 BASIC'te metin/sayı değişkenleri ve adlandırma hakkında başvuru. Bu liste kısa adlar kullanır; uzun uXBasic adlarını doğrudan C64'e taşımak aynı sonucu vermez, çünkü C64 BASIC adlarda yalnız ilk iki karakteri ayırt eder.
4. Bu depodaki `tests/eliza_tr/eliza_doktor.uxb`, `ornek_girdiler.txt`, önceki `KAYNAK_DENETIMI.json`. Özgün C64 listesinin dosya kopyası: `eliza64_phil_spilsbury.bas`.

---

<!-- SATIR_EKLERI: inceleme_belgesi.py bu işaretten sonrasını kaynakla eşleyerek üretir. -->
