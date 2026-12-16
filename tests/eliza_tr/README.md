# ELIZA — Türkçe uXBasic uyarlaması

**Özgün Commodore BASIC listesinin yazarı: Phil Spilsbury.** Mete'nin verdiği kaynak: Facebook'taki [BASIC Programming Language grubu](https://www.facebook.com/groups/2057165187928233/), [Phil Spilsbury'nin grup profili](https://www.facebook.com/groups/2057165187928233/user/100000807409357/). Paylaşım başlığı: **ELIZA 64 DOCTOR 3.2**. Bu bağlantılar grup ve profil bağlantılarıdır; paylaşımın tekil bağlantısı verilmedi. Yazar atfı Mete'nin kaynak bilgisine dayanır. Özgün liste ve Türkçe uXBasic uyarlaması farklı dosyalardır. Uyarlama Phil'in kendi yazdığı veya onayladığı bir uXBasic sürümü olarak sunulmaz.

Bu kılavuz, programı daha önce kullanmamış biri için hazırlanmıştır. Önce kullanımını okuyabilirsin; kod bilmen gerekmez. [ELIZA_TAM_INCELEME.md](ELIZA_TAM_INCELEME.md) dosyasında özgün programın ve uyarlamanın satır açıklamaları, algoritması ve kusurları vardır. Aynı incelemenin gezinme menülü sürümü: [ELIZA_TAM_INCELEME.html](ELIZA_TAM_INCELEME.html).

## 1. Bu program ne yapıyor?

Sen bir cümle yazıyorsun. Program, cümlenin içinde önceden tanımlanmış sözleri arıyor. Uygun bir söz bulursa ona bağlı yanıtı ekrana yazıyor. Sonra yeni cümleni bekliyor. Bu işlem sen çıkış yazana kadar sürüyor.

Örneğin sen `Annem beni aradı.` yazarsan program `ANNEM` sözcüğünü bulur. Bu sözcüğe bağlanmış ilk yanıtı verir: `Bana annenden biraz daha söz et.` Anneni tanıdığı için söylemez. Programı yazan kişi, `ANNEM` sözcüğü bulununca bu yanıtın verilmesini önceden belirlemiştir.

Program internetten bilgi aramaz. Kendi kendine yeni bilgiler öğrenmez. Sorulan her soruyu cevaplamaz. Matematik sorusu, hava durumu veya tarih sorusu için hazırlanmış değildir. Sohbetin sürmesini sağlayan sorular üretir.

**Şu anki çalıştırma durumu:** önceki denemede bilgisayardaki uXBasic derleyicileri Windows'un “Geçersiz Sistem DLL Konum Değişikliği” hatasıyla açılmadı. Aşağıdaki adımlar normal kullanım yolunu anlatır. Bu hata devam ediyorsa sohbet ekranı henüz açılmaz; bunu senin yanlış yazman olarak yorumlamamak gerekir. Programın uXBasic'te çalıştığı henüz doğrulanmış değildir.

## 2. “30 kural” ne demek?

Buradaki **kural**, “şunu görürsen şöyle cevap ver” biçimindeki bir yönergedir. Bir kuralın dört parçası vardır:

| Parça | Sade açıklama | Örnek |
|---|---|---|
| Arama kalıbı | Senin cümlende ne aranacak? | `KENDIMI # HISSEDIYORUM` |
| Öncelik | Başka kurallar da uyarsa hangisi önce düşünülecek? | `9`; fakat kod sayıyı karşılaştırmaz, dosyadaki sıra uygulanır |
| Birinci yanıt | Bu kural ilk kullanıldığında ne söylenecek? | `Sık sık @ hisseder misin?` |
| İkinci yanıt | Aynı kural bir sonraki kez kullanıldığında ne söylenecek? | `Sana @ hissettiren nedir?` |

`#`, programın senin cümlenden alacağı parçanın yerini gösterir. `@`, alınan ilk parçanın yanıt içinde nereye konacağını gösterir. İkinci bir parça varsa `%` onun yanıt içindeki yeridir. Bunları normal sohbet sırasında sen yazmayacaksın.

Şimdi aynı örneği adım adım izleyelim:

1. Sen `Kendimi üzgün hissediyorum.` yazarsın.
2. Program bunu eşleştirmek için `KENDIMI UZGUN HISSEDIYORUM` biçimine getirir.
3. `KENDIMI # HISSEDIYORUM` kalıbıyla karşılaştırır.
4. `#` olan yere senin cümlendeki `UZGUN` parçasının denk geldiğini bulur.
5. `Sık sık @ hisseder misin?` yanıtındaki `@` yerine `UZGUN` koyar.
6. Ekranda `Sık sık UZGUN hisseder misin?` görünmesi beklenir.

**30 kural, toplam 30 yanıt demek değildir.** Her kurala iki yanıt bağlanmıştır: 30 × 2 = **60 yanıt şablonu**. Bunlara senin sözcüklerin yerleştirildiği için görülebilecek cümleler 60 ile sınırlı değildir. Ayrıca hiçbir kural bulunamazsa kullanılan altı genel yanıt, tekrar uyarısı, hatırlatma ve veda vardır.

## 3. Dosyaların hangisini açacağım?

| Dosya | Ne işe yarıyor? | Kullanıcı olarak ne yapmalısın? |
|---|---|---|
| `eliza_doktor.uxb` | Türkçe uXBasic programı | uXBasic ile bu dosyayı çalıştır |
| `eliza64_phil_spilsbury.bas` | Paylaştığın özgün İngilizce Commodore BASIC listesi | C64/emülatör incelemesi içindir; Türkçe program bu değildir |
| `README.md` | Bu kullanım kılavuzu | Önce bunu oku |
| `ELIZA_TAM_INCELEME.md` | Ayrıntılı teknik açıklama | Programın nasıl çalıştığını incelemek için oku |
| `ELIZA_TAM_INCELEME.html` | Aynı incelemenin tarayıcıda açılan biçimi | Çift tıkla; içerik menüsünden bölümlere git |
| `ornek_girdiler.txt` | Programa yazılabilecek örnek cümleler | Her satırı sohbet girdisi olarak kullanabilirsin |
| `KAYNAK_DENETIMI.json` | Önceki kaynak kontrolünün kaydı | Program değildir; çalıştırılmaz |
| `INCELEME_DOGRULAMA.json` | Bu incelemenin kapsama ve referans kontrol kaydı | Program değildir; çalıştırılmaz |

Dosyayı çift tıklamak her bilgisayarda programı başlatmaz. Bir metin düzenleyicisinde açılması normaldir. Aşağıdaki terminal komutunu kullanacağız.

## 4. Windows'ta tek tek nasıl başlatırım?

### Adım 1 — Terminali aç

Windows tuşuna bas. Arama alanına `PowerShell` yaz. Çıkan PowerShell uygulamasını aç. Komut yazılabilen bir pencere görmelisin. Yönetici olarak açman gerekmez.

### Adım 2 — uXBasic klasörüne geç

Aşağıdaki satırın tamamını kopyalayıp PowerShell penceresine yapıştır. Sonra **Enter** tuşuna bas:

```powershell
Set-Location -LiteralPath 'C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb'
```

Bu komut programı çalıştırmaz. Yalnız PowerShell'in bulunduğu klasörü değiştirir. Kitap okumadan önce doğru klasörü açmak gibi düşünebilirsin. Dosyaları başka yere taşıdıysan bu yolun da o konuma göre değiştirilmesi gerekir.

### Adım 3 — Gerekli iki dosya orada mı kontrol et

Şu komutları ayrı ayrı çalıştır:

```powershell
Test-Path .\bin\uxb.exe
```

```powershell
Test-Path .\tests\eliza_tr\eliza_doktor.uxb
```

İkisinin de `True` yazması dosyaların bulunduğunu gösterir. `False`, o yolun altında dosyanın bulunmadığı anlamına gelir. `True` olması ise programın çalıştığının kanıtı değildir.

### Adım 4 — Programı başlat

Şu satırı kopyala, yapıştır ve Enter'a bas:

```powershell
.\bin\uxb.exe run .\tests\eliza_tr\eliza_doktor.uxb
```

Komutun parçaları şöyledir:

| Parça | Anlamı |
|---|---|
| `.\` | Şu anda bulunduğumuz klasörün içinden başla |
| `bin\uxb.exe` | uXBasic'i aç |
| `run` | Vereceğim kaynak dosyasını çalıştır |
| `tests\eliza_tr\eliza_doktor.uxb` | Çalıştırılacak dosyanın bulunduğu yol |

Normal başlangıçta şu yazıların görünmesi amaçlanmıştır; bu kutu gerçek çalıştırma kaydı değildir:

```text
*** ELIZA - TÜRKÇE SOHBET ***
Merhaba. Seni düşündüren bir konuyu anlat.
Bitirmek için GÜLE GÜLE, ÇIKIŞ veya BYE yaz.

>
```

`>` işareti “şimdi sen yazabilirsin” demektir. Bu işareti kendin yazma. `INPUT` uygulamasına bağlı olarak yanında ayrıca bir soru işareti görünebilir; gerçek görüntü henüz doğrulanmadı.

### Adım 5 — İlk cümleni yaz

Yalnız şu cümleyi yaz ve Enter'a bas:

```text
Annem beni aradı.
```

Yeni başlatılmış programın bu kurala ilk yanıtı şu olmalıdır:

```text
Bana annenden biraz daha söz et.
```

Program tekrar girdi bekler. Bu kez şunu yaz:

```text
Annem bugün geldi.
```

Bu aynı `ANNEM` kuralını ikinci kez çalıştırır. Beklenen ikinci yanıt:

```text
Onunla aran nasıl?
```

İlk cümlenin aynısını art arda yazarsan ikinci yanıt yerine `Aynı şeyi tekrar söylüyorsun.` uyarısı gelir. Bu nedenle yukarıdaki iki denemede cümleler farklıdır.

### Adım 6 — Başka bir konuyu dene

```text
Kendimi üzgün hissediyorum çünkü yalnızım.
```

Program bu örnekte iki ayrı parçayı yakalamaya çalışır: `UZGUN` ve `YALNIZIM`. İki alanlı kural bu amaçla yazılmıştır. Nokta koyman zorunlu değildir. Türkçe karakter yerine `Kendimi uzgun hissediyorum cunku yalnizim` yazman da aynı eşleştirme sonucunu vermelidir.

### Adım 7 — Çık

```text
Güle güle
```

Enter'a bas. Veda cümlesinden sonra PowerShell'e dönmesi beklenir. `Çıkış`, `cikis` veya `BYE` de kullanılabilir. `Tamam görüşürüz` özel bir çıkış sözü değildir; program sohbeti sürdürür. Program yanıt vermiyorsa terminalde **Ctrl+C** ile durdurmayı deneyebilirsin.

## 5. Otuz kuralın tamamı: ne yazabilirim?

Her satır bağımsız bir deneme örneğidir. Başka bir cümle daha önce aynı kuralı çalıştırmışsa birinci değil ikinci yanıtı görebilirsin. Aşağıdaki `#` işaretleri yalnız açıklama içindir.

| No | Programın aradığı kalıp | Senin yazabileceğin örnek | Program neyi ele alır? |
|---|---|---|---|
| 1 | `KENDIMI # HISSEDIYORUM CUNKU #` | Kendimi üzgün hissediyorum çünkü yalnızım. | Duygu ile nedeni ayrı alır |
| 2 | `ANNEM` | Annem beni aradı. | Anne konusu |
| 3 | `BABAM` | Babam evde. | Baba konusu |
| 4 | `AILEM` | Ailem yanımda. | Aile konusu |
| 5 | `ERKEK KARDESIM` | Erkek kardeşim geldi. | Erkek kardeş konusu |
| 6 | `KIZ KARDESIM` | Kız kardeşim geldi. | Kız kardeş konusu |
| 7 | `KENDIMI # HISSEDIYORUM` | Kendimi iyi hissediyorum. | `IYI` parçası |
| 8 | `# YAPAMIYORUM` | Bunu yapamıyorum. | `BUNU` parçası |
| 9 | `# YAPAMAM` | Bunu yapamam. | `BUNU` parçası |
| 10 | `HATIRLIYORUM #` | Hatırlıyorum okul günlerimi. | `OKUL GUNLERIMI` parçası |
| 11 | `# DURUMDAYIM` | Zor bir durumdayım. | `ZOR BIR` parçası |
| 12 | `BEN # BIRIYIM` | Ben sessiz biriyim. | `SESSIZ` parçası |
| 13 | `# ISTIYORUM` | Bir tatil istiyorum. | `BIR TATIL` parçası |
| 14 | `IHTIYACIM #` | İhtiyacım biraz dinlenmek. | `BIRAZ DINLENMEK` parçası |
| 15 | `KESKE #` | Keşke zamanım olsa. | `ZAMANIM OLSA` parçası |
| 16 | `RUYA` | Rüya gördüm. | Tekil rüya sözcüğü |
| 17 | `RUYALAR` | Rüyalar beni düşündürüyor. | Çoğul rüya sözcüğü |
| 18 | `CUNKU #` | Çünkü yoruldum. | Neden bildirme |
| 19 | `BENCE #` | Bence her şey düzelecek. | `HER SEY DUZELECEK` parçası |
| 20 | `INANIYORUM #` | İnanıyorum başaracağıma. | `BASARACAGIMA` parçası |
| 21 | `OZUR DILERIM` | Özür dilerim. | Özür dileme |
| 22 | `BILGISAYAR` | Bilgisayar ilgimi çekiyor. | Tekil bilgisayar sözcüğü |
| 23 | `BILGISAYARLAR` | Bilgisayarlar ilgimi çekiyor. | Çoğul bilgisayar sözcüğü |
| 24 | `BENIM #` | Benim köpeğim beni seviyor. | `KOPEGIM BENI SEVIYOR` alınır; kişi yansıtılır |
| 25 | `SEN #` | Sen sabırlısın. | Program hakkındaki niteleme |
| 26 | `BELKI` | Belki yarın. | Belirsizlik sözcüğü |
| 27 | `GALIBA` | Galiba yarın. | Belirsizlik sözcüğü |
| 28 | `SANA #` | Sana bir sorum var. | Programa yönelme |
| 29 | `EVET` | Evet. | Onay sözcüğü |
| 30 | `HAYIR` | Hayır. | Ret sözcüğü |

Bu tablo, her anlamın bütün söylenişlerini tanıdığı anlamına gelmez. Örneğin `Hatırlıyorum okul günlerimi` tanımlıdır; daha doğal olabilen `Okul günlerimi hatırlıyorum` için bu sürümde ayrı kural yoktur. `Annem` tanımlıdır ama `annemin` veya `anneme` otomatik olarak aynı kabul edilmez. Bu uyarlamanın kısıtıdır.

## 6. Yanıtlar neden bazen beklediğim gibi değil?

| Karşılaştığın durum | Açıklaması |
|---|---|
| `Merhaba` yazdım, genel bir soru sordu | `MERHABA` için özel kural yok; altı genel yanıttan biri seçilir |
| Aynı cümlede hem annem hem istek var; annemi sordu | Anne kuralı istek kuralından önce gelir |
| İkinci denemede farklı yanıt verdi | Her kuralın yanıt sırası ayrı ayrı 1, 2, 1, 2 biçiminde ilerler |
| Aynısını yazınca beni uyardı | Yalnız hemen önceki dolu girdiyle karşılaştırır; bütün konuşma geçmişini aramaz |
| Yazdığım Türkçe sözler yanıtta `UZGUN` oldu | Arama öncesinde harfler sadeleştirilir; yakalanan parça da bu biçimde kalır |
| Eski konuyu hemen hatırlatmadı | Yalnız `BENIM #` kuralı bellek doldurur; hatırlatma yalnız hiçbir kural bulunamayan turda, rastgele seçim 1 olursa gelir |
| Birden fazla eski konuyu hatırlamadı | Bellek tek konuluktur; yenisi eskisinin üstüne yazılır |
| `İstemiyorum` yazdım, `istiyorum` kuralına girmedi | Sözcükler aynı değildir; program olumsuzluk ekini çözümlemez |
| `False` gördüm veya dosya bulunamadı | Başlatma klasörü veya dosya yolu yanlıştır; 4. bölüme dön |
| `Geçersiz Sistem DLL Konum Değişikliği` çıktı | Derleyici açılma engelidir; mevcut denemede sohbet koduna ulaşılamamıştır |

## 7. Kod bilmeden örnek cümleleri nasıl kullanırım?

Önce programı 4. bölümdeki komutla aç. Sonra `ornek_girdiler.txt` dosyasını bir metin düzenleyicisinde aç. Bir satırını kopyala. Sohbetin girdi beklediği yere yapıştır ve Enter'a bas. Her seferinde bir satırla başlamak sonucu anlamayı kolaylaştırır. Son satırdaki `Güle güle.` programdan çıkış içindir.

Bir `.uxb` dosyasını sohbet girdisi yerine yapıştırma. Komut penceresinde PowerShell komutu, program başladıktan sonra ise sohbet cümlesi yazılır. Bunlar iki farklı aşamadır.

## 8. Şimdilik bilmen gerekmeyen teknik seçenek

`--interpreter-backend MIR`, aynı programı uXBasic'in başka yürütme yoluyla denemek içindir. Normal kullanım için ilk komut yeterlidir. Gerçek AST/MIR çalışması henüz doğrulanmadığı için burada motorların aynı sonucu verdiği iddia edilmiyor.

---

## Ek — Özgün paylaşımın çevirisi ve önceki teknik notlar

## Paylaşımın Türkçe çevirisi

### Commodore BASIC ile ELIZA 64 Doctor

💻🗨️ Commodore 64 bilgisayarım için ELIZA tarzında bir sohbet programı geliştiriyorum.

İlk kez 1966'da yayımlanan ELIZA, bilgisayarla sohbetin erken örneklerinden biridir. En bilinen senaryosu, yazdıklarınızı sorulara ve yanıtlara dönüştürmek için örüntü eşleştirme ve kurallar kullanıyordu. Böylece şaşırtıcı derecede inandırıcı bir sohbet hissi oluşturuyordu.

Yaklaşık dört yıl önce, özgün belgelere dayanarak bir web sürümü hazırlamıştım. Özenle kurulmuş dil kurallarıyla ne kadar çok şey yapılabileceğini görmek açısından büyüleyici bir deneyimdi.

Şimdi aynı fikri Commodore BASIC ile yeniden araştırıyorum. Programın tam listesini aşağıda paylaştım; şu ana kadar geldiğim nokta bu. Bir emülatörde çalışıyor. Bitirdiğimde gerçek Commodore 64 bilgisayarıma aktaracağım. 🕹️

Bu uğraşın ayrı bir keyfi var. İlk C64 bilgisayarımı 1982'de aldığımda metin maceralarını çok sever, kendim de küçük sohbet programları denerdim. Bir bilgisayarla konuşabilme olasılığı o zaman da beni büyülüyordu.

Kırk dört yıl sonra, çok daha fazla programlama deneyimiyle ve aynı merakla yeniden bununla uğraşıyorum.

Programı denemek isterseniz aşağıdaki tarayıcı tabanlı C64 emülatörüne yapıştırabilirsiniz:

[Commodore BASIC emülatörü](https://stigc.dk/c64/basic/)

Program hâlâ geliştirme aşamasında; bu nedenle zaman zaman tuhaf yanıtlarla karşılaşabilirsiniz. Bir bilgisayarın sohbet etmesini sağlamak zaten hiçbir zaman tamamen kolay olmayacaktı. 🙂

İlk bilgisayarınızda siz de buna benzer bir şey yazmış mıydınız?

**ŞU ANA KADARKİ PROGRAM LİSTESİ:**

Kaynak paylaşım bu başlık altında Commodore BASIC listesini veriyordu. Bunun Türkçe uXBasic uyarlaması aynı klasördeki [eliza_doktor.uxb](eliza_doktor.uxb) dosyasındadır. Bu `.uxb` dosyası yukarıdaki C64 emülatöründe çalıştırılmaz; uXBasic gerektirir.

## Uyarlamada neler değişti?

- Satır numaraları yerine etiketler, açık tür bildirimleri ve küçük işlevler kullanıldı. `REM` yorumlarının tamamı Türkçedir; komutlar uXBasic adlarıyla kalır.
- Commodore'a özgü `CHR$(147)` ekran temizleme ve `GET` tuş döngüsü kaldırıldı. Girdi `INPUT` ile satır olarak alınır. 70 karakterlik C64 sınırı taşınmadı; satır uzunluğu ortamın `INPUT` desteğine bağlıdır.
- `$` değişken son ekleri kullanılmadı. `LEFT`, `MID`, `RIGHT`, `CHR` ve `UCASE` uXBasic yazımıyla kullanıldı.
- 30 kural, kural başına dönüşümlü iki yanıt, öncelik sırası, art arda aynı girdiyi tanıma, tek konuluk bellek ve altı genel yanıt korundu. Sayısal öncelikler okunur fakat özgün program gibi yeniden sıralama yapılmaz; `DATA` sırası belirleyicidir.
- Kullanıcının yazdığı bir `@` veya `%`, yanıt içine yerleştirildikten sonra yeniden yorumlanmaz.
- Türkçe yüklemin sonda bulunabilmesi için tek `#` içeren kalıplara son ek eşleştirmesi eklendi. Örneğin ` KENDIMI # HISSEDIYORUM `, `Kendimi iyi hissediyorum` girdisinden `IYI` yakalar. Son ekten sonra ek sözcük varsa o kural kabul edilmez.
- İki alanlı kural ` KENDIMI # HISSEDIYORUM CUNKU #` biçimindedir. İki yakalama da boş olmamalıdır. Boşluk kırpıldıktan sonra tek harfli yakalamalar geçerlidir.
- Eşleştirme öncesinde büyük/küçük harf, Türkçe harf ve temel noktalama normalleştirilir. `ç/Ç→C`, `ğ/Ğ→G`, `ı/İ→I`, `ö/Ö→O`, `ş/Ş→S`, `ü/Ü→U`; diğer harfler `UCASE` ile büyütülür. Bu nedenle `Çünkü` ve `cunku` aynı kurala gider.
- Sabit yanıtlar Türkçe karakterlidir. Yakalanan parçalar sadeleştirilmiş büyük harflerle gösterilir: `üzgün` → `UZGUN`. Bu tercih eşleştirmeyi kolaylaştırır; kullanıcının özgün yazımı korunmaz. Kaynak UTF-8 kaydedilmiştir; terminalin UTF-8 göstermesi gerekir.
- İngilizce kişi yansıtma tablosu Türkçe bağımsız sözcüklere uyarlandı: `BEN↔SEN`, `BENIM↔SENIN`, `BANA↔SANA`, `BENI↔SENI`, `BENIMLE↔SENINLE`, ayrıca `KENDIM→KENDIN`, `KENDIMI→KENDINI`.

Bu bir dil modeli değildir; yalnız yazılı kuralları uygular. Türkçenin kişi ve iyelik eklerini çözümlemez: örneğin `annem`, `annemin`, `anneme` birbirinin otomatik eşdeğeri değildir. Her doğal Türkçe cümle için uygun yanıt üretemez. `ANNEM` bir tam sözcük olarak tanınır; `ANNEMİN` aynı kuralı tetiklemez. Özgün programdaki gibi yüksek öncelikli aile kuralı daha düşük öncelikli istek kuralını geçebilir.

## Kullanım

PowerShell'de **uxb klasöründen**, mevcut günlük derleyiciyle:

```powershell
.\bin\uxb.exe run .\tests\eliza_tr\eliza_doktor.uxb
```

MIR yorumlayıcısı ayrıca denenmek istenirse:

```powershell
.\bin\uxb.exe run .\tests\eliza_tr\eliza_doktor.uxb --interpreter-backend MIR
```

İlk komut AST yorumlayıcısını, ikinci komut MIR yorumlayıcısını seçer. Komutlar kullanım içindir; bu oturumda başarılı çalıştırılmış komutlar olarak sunulmamıştır. Çıkmak için `GÜLE GÜLE`, `ÇIKIŞ` veya `BYE` yazılır. Yönlendirilmiş girdinin sonunda mutlaka bir çıkış satırı bulunmalıdır; EOF davranışı bu uyarlamada ayrıca ele alınmamıştır.

[ornek_girdiler.txt](ornek_girdiler.txt) ilk 30 satırında sırayla 30 kuralı hedefler. Sonraki satırlar yanıt dönüşümünü ve noktalama farkına rağmen tekrar tanımayı örnekler. Girdi dosyası emülatöre yapıştırılacak program kodu değildir.

## Beklenen örnek konuşma — yürütme kaydı değildir

```text
> Kendimi üzgün hissediyorum çünkü yalnızım.
YALNIZIM nedeniyle UZGUN hissettiğini söylüyorsun. Biraz açar mısın?

> Annem beni aradı.
Bana annenden biraz daha söz et.

> Kendimi iyi hissediyorum.
Sık sık IYI hisseder misin?

> Kendimi iyi hissediyorum!
Aynı şeyi tekrar söylüyorsun.

> Benim köpeğim beni seviyor.
Şunun hakkında biraz daha anlatır mısın: KOPEGIM SENI SEVIYOR?

> Güle güle.
Hoşça kal. Benimle konuştuğun için teşekkür ederim.
```

## Doğrulama ve açık kalan kontrol

16 Kasım 2026: `bin/uxb.exe` ve daha yeni `bin/uxb_claude_s739b.exe` başlatılmaya çalışıldı. İkisi de programı okuyamadan Windows **Geçersiz Sistem DLL Konum Değişikliği** hatası verdi. Python `subprocess` ile ayrı deneme de **WinError 623** döndürdü. Bu durum programın derleyiciden geçtiğine veya çalıştığına dair kanıt sağlamaz.

Bu nedenle AST, MIR, native x64, JS ve WASM üzerinde çalışma/parite iddiası yoktur. Kaynak düzeyindeki denetim ve ayrı bir Python referans hesabı, uXBasic yürütmesinin yerine geçmez. Ölçülmüş derleme veya çalışma süresi verilmemiştir. Kalan iş: derleyicinin açılabildiği bir ortamda önce AST ve MIR girdilerini çalıştırmak; sonra istenirse diğer hedefleri ayrıca doğrulamak. Derleyici ve sistem DLL dosyaları değiştirilmemiştir.
