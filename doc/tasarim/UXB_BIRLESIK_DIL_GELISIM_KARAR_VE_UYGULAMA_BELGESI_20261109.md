---
baslik: "uXBasic — dönüşüm, döngü, META ve terminal gelişmelerinin birleşik belgesi"
tarih: "2026-11-09"
surum: "1.0"
durum: "Kaynaklı tarihçe, hedef sözleşme ve uygulama farkı"
ai_uretimi: true
insan_dogrulamasi: "bekliyor"
aktif_kod_koku: "C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb"
uygulama_iddiasi: "Bu belge derlemesi üretim kodu değiştirmedi; tarihli testler yeniden koşulmuş sayılmaz."
---

# uXBasic — dönüşüm, döngü, META ve terminal gelişmelerinin birleşik belgesi

**9 Kasım 2026.** Bu belgenin amacı, farklı sohbetlere ve çalışma dosyalarına dağılmış dil tasarımını aynı yerde okunabilir hâle getirmektir. Eski V2 hedefi, ilk 16 çözüm turu, DeepSeek’in TUR17–19 genişlemesi, Qwen’in eleştirileri, BSS birleşimi, terminal yamaları ve son parse/hata/tip kararları birlikte ele alınmıştır. Yeni tasarımın anlaşılması için eski tasarımın kaybolması gerekmiyor. Bir komutun hedefte bulunması, bugünkü derleyicide tamamlandığı anlamına da gelmiyor.

Bu belge dört ana konuyu ayrıntılı anlatır: **tip dönüşümleri; döngü ve yineleyiciler; önişlemci/META; terminal ve renk sistemi.** Bu konuları birbirine bağlayan hata nesnesi, bellek ömrü, görevler, kütüphane sağlayıcıları, MIR ve AST-x64 düzeni de kapsam içindedir. Örneklerin yanında mevcut davranış mı, hedef mi, ayrıntısı açık öneri mi olduğu belirtilir. Hedef örneğini bugünkü compiler’a kopyalayıp çalışır kabul etmeyin.

## İçindekiler

1. [Kaynaklar, inceleme sınırı ve karar önceliği](#1-kaynaklar-inceleme-sınırı-ve-karar-önceliği)
2. [Eylül’den Kasım’a tasarımın gelişmesi](#2-eylülden-kasıma-tasarımın-gelişmesi)
3. [Bütün aileleri bağlayan dil ve bellek standardı](#3-bütün-aileleri-bağlayan-dil-ve-bellek-standardı)
4. [Tip dönüşümleri: mevcut komutların tamamlayıcı haritası](#4-tip-dönüşümleri-mevcut-komutların-tamamlayıcı-haritası)
5. [Yeni parse, NAN, NONE, ANY, ERROR ve CHECK yönü](#5-yeni-parse-nan-none-any-error-ve-check-yönü)
6. [Klasik döngüler ve yeni değer döngüsü](#6-klasik-döngüler-ve-yeni-değer-döngüsü)
7. [FOR EACH, DO EACH ve ortak yineleyici](#7-for-each-do-each-ve-ortak-yineleyici)
8. [Döngüleri tamamlayan yeni sistemler](#8-döngüleri-tamamlayan-yeni-sistemler)
9. [Tek önişlemci ve META sistemi](#9-tek-önişlemci-ve-meta-sistemi)
10. [Terminal, COLOR, PALETTE, PAL ve diğer ihtiyaçlar](#10-terminal-color-palette-pal-ve-diğer-ihtiyaçlar)
11. [DATA, READ, RESTORE ve veri sabitleri](#11-data-read-restore-ve-veri-sabitleri)
12. [AST-x64, MIR ve bütün motorlara uygulama](#12-ast-x64-mir-ve-bütün-motorlara-uygulama)
13. [Gerçekte ne yapıldı, ne açık?](#13-gerçekte-ne-yapıldı-ne-açık)
14. [Kök nedenlere göre uygulama ve kabul planı](#14-kök-nedenlere-göre-uygulama-ve-kabul-planı)
15. [Çelişkiler, iptal edilenler ve karar bekleyen ayrıntılar](#15-çelişkiler-iptal-edilenler-ve-karar-bekleyen-ayrıntılar)
16. [Kaynak ve kanıt dizini](#16-kaynak-ve-kanıt-dizini)
17. [RAG, eğitim ve belge bakımı](#17-rag-eğitim-ve-belge-bakımı)
18. [META katalog ekleri](#18-meta-katalog-ekleri)
19. [Eski terminal paketinin karşılaştırma dizini](#19-eski-terminal-paketinin-karşılaştırma-dizini)

## 1. Kaynaklar, inceleme sınırı ve karar önceliği

### 1.1 Bu derlemede kullanılan kaynak grupları

**Sohbetler:** Bu konuşmanın sağlanan geçmişi; son ChatGPT ve Claude paylaşımlarının görünen metinleri; uygulamanın sohbet okuma aracıyla erişilen ilgili ChatGPT konuşmaları; yerel Codex ve Claude çalışma günlükleri. Son iki paylaşım özellikle parse, yokluk, hata ve tip adlarının son yönünü belirler:

- [ChatGPT: paylaşılan tasarım tartışması](https://chatgpt.com/share/6af1a920-2380-83ed-8a5c-3482faa529e7). Uygulamadaki ilgili konuşma başlığı **Tasarımı İnceleme**.
- [Claude: parse, yokluk ve hata tartışması](https://claude.ai/share/dd3ad2d1-1cfa-480f-9170-cb3e97952018).
- [DeepSeek: TUR17–19 ve birleşebilir dil tasarımı](https://chat.deepseek.com/share/wo66a5i6tapmziq2nr). Bu derlemede 4 Kasım’da alınmış görünen metin ve ona bağlı inceleme kullanıldı; 9 Kasım’da sayfaya yeni ek yapılmadığı ayrıca doğrulanmış değildir.

**Son iki metin eki de kapsama alındı:** “Birleşik dil davranış sözleşmesi — dil alt taslağı” ve eski AST-x64 codegen eleştirisi. Bu ikisi, son iki sohbet bağlantısından farklı kaynaklardır. Böylece “son iki belge” ifadesinin iki olası karşılığı da kayda girmiştir.

**Proje belgeleri:** V2 hedeflenen sistem ve kullanım kılavuzu; 24 Eylül bellek/çoklu iş ve META tasarımları; 15 Ekim DATA/READ/RESTORE ve veri sabitleri; 20–21 Ekim ortak PP/MIR planları; 4 Kasım BSS 1.0; 6 Kasım dönüşüm ve kütüphane denetimleri; 9 Kasım parse incelemesi; güncel koordinasyon ve sorun kayıtları. Özgün terminal Yama Paketi 1 ve PALETTE içeren Yama Paketi 2 ayrıca bulundu.

**Canlı kaynak:** `src/type_binding`, `src/common`, parser, seçili semantic/MIR, AST/MIR yorumlayıcıları, JS/WASM/native yolları, `native/uxb_runtime`, `libsx`, `runtime_ext` ve üretim LIBTYPE sözleşmeleri. Her kaynak dosyasının her satırının bu belge için tekrar incelendiği iddia edilmez; ilgili aileler ve geçmişteki denetim bulguları birlikte kullanılmıştır.

### 1.2 Günlük taramasının sayıları ve doğru anlamı

Yerel araç 144 Codex günlük dosyasını aday olarak ele aldı; proje yolu ve ilgili oturum kimliğiyle **97 proje oturumunu** seçti. Bu oturumlarda 1.279 kullanıcı rolündeki ve 7.118 son yanıt niteliğindeki asistan mesajı tarandı. Ayrıca proje adıyla eşleşen **11 Claude günlük dosyası** tarandı. Claude dosyalarında görülen 30.407 kullanıcı ve 55.309 asistan kayıt sayısı, benzersiz insan mesajı sayısı değildir: araç, tekrar ve araç-etkileşim kayıtları içeren fiziksel günlük girdilerini sayar.

Dört konu için **2.280 ilgili mesaj kaydı** ayrıldı. Bunların **679’u otomatik devam/inceleme bağlamı** olarak işaretlendi; doğrudan yeni kullanıcı kararı sayılmaz. Kalan kullanıcı rolündeki metinlerde de kullanıcının yapıştırdığı AI yanıtları vardır. Dolayısıyla “kullanıcı rolünde bulundu” ile “Mete bunu onayladı” aynı şey değildir. Tam kayıtlar yol, satır, zaman, oturum kimliği ve metin SHA-256 bilgisiyle saklandı. Tarama sırasında tarihsel günlüklerdeki komutlar çalıştırılmadı; ayrıştırma hatası raporlanmadı.

Bu otomatik taramaya ek olarak ilgili konuşmalar ve belgelerdeki karar bölümleri okundu. Bütün 2.280 mesajın bağımsız, satır satır uzman incelemesinin tamamlandığı söylenmez. Sohbet aracıyla alınan bazı uzun asistan mesajları 20.000 karakter sınırında kesilmişti; görünmeyen eklerin içeriği varsayılmadı. Bu belge erişilebilir kaynakların konu odaklı sentezidir; hesabın bütün özel/ulaşılamayan konuşmalarının eksiksiz arşivi değildir.

### 1.3 Bu belgede kullanılan durum etiketleri

| Etiket | Anlamı |
|---|---|
| **KARAR** | İlgili konuda doğrudan kullanıcı beyanıyla belirlenen yön |
| **HEDEF** | Kabul edilmiş tasarım kapsamı; bütün ayrıntılar uygulanmış değildir |
| **MEVCUT** | Kaynakta bulunan veya tarihli yürütme kanıtı olan davranış |
| **ÖNERİ** | Teknik çözüm/ayrıntı; ayrıca kesinleştirilmesi gerekir |
| **TARİHSEL** | Önceki tasarım veya eski uygulama; sonraki kayıtla değişmiş olabilir |
| **AÇIK** | Uygulama, karar veya kabul kanıtı eksik |

Doğrudan en son kullanıcı kararı, aynı konudaki eski kararı değiştirir. AI’nın “kesin”, “kusursuz” veya “tamamlandı” demesi tek başına bu gücü taşımaz. Kaynak ise tasarımın yerine geçmez: kod eskiyse yeni hedef iptal olmuş sayılmaz. Buna karşılık hedef belgesi de henüz yazılmamış kodu var edemez.

Örnek: 6 Kasım’daki `VAL("nan") = 0` kabulü tarihli gerçek bir karardır ve o günkü düzeltmeyi açıklar. Sonraki konuşmada sayısal başarısızlığın `NAN` ile ayrılması istenmiştir. Birleşik hedef son yönü gösterir; mevcut kaynak ve eski test beklenenleri ayrıca işaretlenir. Bu iki kaydı tek, tarihsiz doğruluk cümlesinde birleştirmek yanlış olur.

## 2. Eylül’den Kasım’a tasarımın gelişmesi

### 2.1 Planın soy ağacı

```text
Önceki dil ve kütüphane hedefleri
  → Eylül V2 / bellek / görev / META tasarımı
  → sorunları ortak köke göre kapatan TUR1–16
  → TUR16 sırasında EACH ve değer döngüsü soruları
  → DeepSeek TUR17–18 kararları ve TUR19 uygulama taslağı
  → Qwen eleştirileri + kaynakla karşılaştırma
  → 4 Kasım BSS: önceki hedefleri koruyarak birleşim
  → S030 sahiplik/FINALLY imalatı ve dönüşüm düzeltmeleri
  → 6–9 Kasım parse / NONE / NAN / ANY / ERROR ek yönü
```

Bu bir sıra değiştirme yetkisi değildir. TUR17, önceki 16 turun yerine yazılmış yeni başlangıç planı değildir. V2, bütün dilin eski ana hedefini taşır; BSS ise V2’yi, kalan işleri ve yeni kararları birlikte ele alır. S030’un alt maddelerinin kapanması, genel S030’un veya V2’nin tamamlandığını göstermez.

### 2.2 Tarihli gelişmeler

| Tarih/dönem | Konu | Birleşik belgede korunacak sonuç |
|---|---|---|
| Temmuz–Ağustos kaynakları | Tipli EVENT/PIPE/THREAD/PARALEL ve terminal kütüphanesi | Görev gövdesi küçültülmüş özel dil değil; normal uXBasic gövdesi hedefi. Terminal FFI ayrı bir katman |
| Eylül, özellikle 24 Eylül | V2, bellek/çoklu iş, META/PP/MIR tasarımı | Ham bellek, kaynak sahipliği, model D, ortak metadata, derleme zamanı üretim hedefleri silinmez |
| 15 Ekim | Etiketli DATA/READ/RESTORE ve veri sabitleri | BASIC program içi verisi ile Python benzeri ayraçlar için açık sözleşme |
| 20 Ekim | META genişletmesi ve 37 yeni komut adayı | Katalog bir uygulama bildirimi değildir; aynı PP işleyicisi tekrar kullanılacak |
| 20–21 Ekim | PP A/B ayrımının kaldırılması, canonical MIR paylaşımı | Seçiciler kaldırıldı; bütün MIR yapılarının birleşmesi ve REM META hâlâ açık |
| 22 Ekim | ASSIGN/INCDEC ve hedefe saklanan tip | Tek lvalue hesabı ve ortak CAST kullanımı; kaynak değerlendirmesi tekrarlanmasın |
| 27–29 Ekim | Terminal yama paketleri ve imleç kararı | CSRLIN/POS son LOCATE’ı değil, 1’den başlayan güncel mantıksal konumu gösterecek |
| TUR16 → TUR17–19 | Snapshot/live EACH, değer-WHILE, label, Option/Result, generic, async | Eski sorun düzeltme planına ek dil genişlemesi; kapsam kaybı yok |
| 2–4 Kasım | Üç kaynak/kod karşılaştırması ve BSS | Dağılmış uygulamalar aranacak; descriptor ile çalışan özellik karıştırılmayacak |
| 5–6 Kasım | S030 cleanup, numeric array, iptal FINALLY, exception snapshot | Ölçülen dar sahiplik açıkları kapandı; genel yaşam süresi paketi açık |
| 6–8 Kasım | CSNG, Boolean→float, metin retleri, SGN | Bazı gerçek motor farkları giderildi; aralık/encoding/WASM farkları sürüyor |
| Son iki paylaşım, 9 Kasım incelemesi | Parse, NAN/NONE, ANY, ERROR, CHECK, IS, SORT | Yeni hedef sözleşmesi; eski kodun tamamı henüz buna taşınmadı |

Dosya oluşturma/kopyalama saati tasarımın yapıldığı tarih kabul edilmez. Özellikle indirilen aynı isimli `(1)` ve `(2)` dosyalar yeni revizyon olmayabilir. Üç `UXB_PARSE_STANDARDI_20261106` kopyasının aynı SHA-256 taşıması bunun somut örneğidir.

### 2.3 DeepSeek, Qwen ve BSS hangi işi yapıyor?

DeepSeek kapsamı genişletir: değer döngüsü, örüntülü açma, sonuç tipleri, generic, lambda, akış, async ve tablo/kontrat birleşimini tarif eder. Qwen bu tasarımın parser, performans ve scope risklerini tartışır. BSS bu iki anlatımı eski V2 ve mevcut kodla ilişkilendirip davranış, bellek, tanı ve kabul kapıları ekler.

Qwen’in “bu tasarım hata ayıklama maliyetini %80–90 düşürür” veya “64 turda bir saat bakmak performansı %99 kurtarır” gibi sayıları ölçülmüş uXBasic sonucu değildir. `rational.library_type.json` içinde WASM provider adının bulunmasını “WASM OOP tamam” diye yorumlaması da doğru değildir. Descriptor, kaydedilmiş sağlayıcı, lowering, runtime ve gerçek çalışma ayrı ayrı gerekir.

DeepSeek’in kendi metninde de revizyon vardır: önceki `FOR VALUE` iptal edilip değer üretme WHILE’a taşınır; `END WHILE` yerine `WEND` seçilir. Aynı DD kimliği bir sürümde başka başlığa işaret edebildiğinden yalnız `DD-041` yazmak yetmez; kaynak sürümü ve bölüm adıyla birlikte kullanılmalıdır. Son bölümde TUR19a/b/c ayrımı vardır; yalnız önceki a/b ayrımını aktarmak planın PIPE/kontrat/TABLE son kısmını kaybettirir.

### 2.4 Yirmi üç paradigma neden korunuyor?

Burada paradigma, ayrı 23 runtime yazmak anlamına gelmez. Aynı tip, scope, çağrı, hata ve sahiplik altyapısını farklı programlama biçimlerinde kullanma hedefidir.

| # | Başlık | Somut karşılığı / tamamlanma ölçütü |
|---:|---|---|
| 1 | Prosedürel | SUB/FUNCTION ve açık parametre/sonuç |
| 2 | Yapısal | IF/SELECT/döngüler, belirli scope ve çıkış |
| 3 | Özyinelemeli | Her çağrıda doğru yerel çerçeve ve cleanup |
| 4 | Nesne yönelimli | TYPE/CLASS/INTERFACE, layout, dispatch, yaşam döngüsü |
| 5 | Olay güdümlü | EVENT, SLOT, TRIGGER ve payload |
| 6 | Eşzamanlı | THREAD/PARALEL, paylaşım ve senkronizasyon |
| 7 | Veri akışı | PIPE ve bağlantılı işlemler |
| 8 | Sistem programlama | Pointer/MemoryRef, PEEK/POKE, FFI |
| 9 | Bilimsel | Sayı aileleri, büyük sayılar ve kütüphaneler |
| 10 | Veri odaklı | Diziler, koleksiyonlar, şemalı veriler |
| 11 | Meta programlama | Tek PP, metadata ve kontrollü üretim |
| 12 | Modüler | IMPORT/INCLUDE, modül kimliği ve ABI |
| 13 | Web/host | JS/WASM ve açık host yetenekleri |
| 14 | Fonksiyonel | Lambda, MAP/FILTER/FOLD, değerlendirme sırası |
| 15 | Hata güvenli | OPTION/RESULT/MATCH, ERROR, cleanup |
| 16 | Jenerik | Parametrik tipler ve kısıtlar |
| 17 | Asenkron | TASK/AWAIT/FOR AWAIT ve runtime protokolü |
| 18 | Kapsam güvenli eşzamanlılık | Owner scope, join/cancel, kaçış denetimi |
| 19 | Reaktif | Abonelik ve olay ömrü; ilk DeepSeek listesinde bekleyen öneri |
| 20 | Kontrat tabanlı | REQUIRES/ENSURES/INVARIANT |
| 21 | Tablo programlama | FROM/WHERE/GROUP/SELECT/SORT yönü |
| 22 | Etki/yetenek | I/O, host, task ve mutasyon yeteneği; ilk listede öneri |
| 23 | Pipeline blok | PIPE içinde normal dil yüzeyinin birleşimi |

DeepSeek listesinde 21 başlık kesinleşmiş, iki başlık öneri olarak gösterilmişti. Sonraki BSS kapsam kabulü bu geniş hedefi korur; listedeki onay işaretleri bugünkü altı motorun 23 başlığının da tamam olduğu anlamına çevrilemez. Eksiltme yapılmayacak; uygulama durumu ayrıca ölçülecek.

## 3. Bütün aileleri bağlayan dil ve bellek standardı

### 3.1 Bir dönüşüm ile bir gösterim aynı şey değildir

`31`, `&H1F`, `0x1F` sayısal değer yazımlarıdır. `HEX(31)` ise `"1F"` metnidir. `I32(x)` sayısal temsil değiştirir; `VAL(s)` metin tarar; `STR(x)` yazı üretir; `CASTPTR` adres temsilini ele alır. Bunları tek “çevirme” komutu altında anlamı belirsiz bırakmak hem kullanıcıyı hem backend’i yanıltır.

Yeni tasarımda da aynı ayrım sürer: `Tip.Parse` metin ayrıştırmadır; normal cast mevcut sayıyı başka numeric tipe taşır; dinamik ANY açma tip etiketi denetler; pointer reinterpret sayının metnini okumaz. Ortak altyapı kullanılabilir, fakat farklı işlemlere aynı hata ve yan etki atanmamalıdır.

### 3.2 Değerlendirme sırası

Hedef ortak kural, ifadeleri soldan sağa ve bir kez değerlendirmektir. `a(F()) += G()` işleminde `F()` iki kez çağrılmamalı, hedef adresi bir kez bulunmalıdır. `ANDALSO` ve `ORELSE` kısa devrelidir; seçilmeyen dalın parse işlemi, dosya açması veya task üretmesi gerçekleşmez. Snapshot/live EACH farkı bu ortak kurala ek, açık zamanlama kuralıdır.

Model D senkronizasyonu bazı çağrıları kilit bölgesinden dışarı taşımak istiyorsa bu da sıranın anlamını etkileyebilir. “Optimizasyon” sözü kullanılarak kaynak programın görünür okuma/yazma sırası değiştirilemez. Etki analizi, ortak okuma, çağrı ve kilit kesitini aynı sözleşmeyle açıklamalıdır.

### 3.3 Sahip olunan ve ödünç alınan değer

Bir I32 geçicisiyle STRING geçicisi aynı temizlik işlemini gerektirmez. I32 çoğunlukla register veya stack yuvasıdır. STRING’in karakter tamponunun sahibi vardır; kopya, dönüş, hata veya iptal sırasında bu sahibin ne zaman bırakılacağı belirli olmalıdır. ARRAY/TYPE içinde STRING varsa yalnız dış bloğu bırakmak yetmez; aktif hücrelerin iç tamponları da bırakılır. Ödünç parametre ise çağrılan yordam tarafından sahipmiş gibi silinmez.

Bu nedenle S030 yalnız “GC ekleyelim” işi değildir. Bugünkü düzeltmeler sahiplik kayıtları, frame cleanup, dizi blokları ve hata snapshot’larının ömrü üzerindedir. Bu belge bunlara yeni tracing garbage collector eklenmiş gibi isim vermiyor. Döngüye yeni `BREAK VALUE`, iterator veya ERROR eklendiğinde mevcut cleanup yolları genişletilmeli; ikinci, bağımsız temizlik sistemi kurulmamalıdır.

### 3.4 Normal bitiş ve ani çıkış

Normal sonuç üreten bütün yollar değere bağlanmalıdır. RETURN/THROW/cancel ise içinde bulunulan ifadeyi sonuçsuz bırakıp başka bir denetim hedefine gidebilir. Bu yolların cleanup çalıştırması gerekir; her birine zorla sahte `0` sonuç atamak doğru değildir. FINALLY bir kez çalışır; önceki kontrol hedefi yanlışlıkla kaybolmaz.

Temizlik sırasında ikinci hata çıkarsa asıl hata korunur. Yeni hata ERROR’un ek bağlamına bağlanabilir; ilk hata sessizce değiştirilmez. Kullanıcı FINALLY’sindeki bilinçli THROW/RETURN önceliği ise dil sözleşmesinde ayrıca açık olmalıdır. Her cleanup kusurunu “zaten program bitiyor” diyerek yok saymak S030’un amacına aykırıdır.

### 3.5 Motor eşliği ve RAM iddiaları

Karşılaştırılan altı ana yol: AST, MIR yorumlama, MIR-x64 native, eski AST-x64 native, JS ve WASM. Bunların aynı nesne dosyasını veya aynı heap temsilini kullanması gerekmez; kullanıcıya görünen değer, tür, yan etki, hata ve yaşam süresi eşdeğer olmalıdır. Windows native FFI ile tarayıcının aynı DLL’i açması beklenmez; eksik yetenek açık tanıyla bildirilir.

Sabit numeric cast genellikle O(1); parse girdi uzunluğuna göre O(n); metin formatı çıktı kadar yer ayırır; snapshot koleksiyon büyüklüğüyle, canlı iterator durumuyla maliyet üretir. OPTION/RESULT veya ERROR temsilinin kesin baytı ABI ve alanlara bağlıdır. Ölçüm olmadan “sıfır RAM”, “her işlem +1 komut”, “%99 hız” garantisi verilmez.

## 4. Tip dönüşümleri: mevcut komutların tamamlayıcı haritası

### 4.1 Ailelerin toplu görünümü

| Aile | Kaynakta görülen adlar | Yaptığı iş |
|---|---|---|
| Yuvarlayarak integer | CINT, CLNG | En yakın, yarıda çifte yuvarlama |
| Kesir kaldırma | FIX, INT | Sıfıra doğru kesme / aşağı yuvarlama |
| Float genişliği | CSNG, CDBL | F32 / F64 sonucu |
| Tip adıyla scalar cast | I8/U8/I16/U16/I32/U32/I64/U64/F32/F64, BOOL/BOOLEAN, PTR | Genişlik, işaret ve temsil |
| Metinden sayı | VAL; eski hayalet VALINT kaydı | Metnin sayısal öneki; yeni hedef ayrı |
| Sayıdan yazı | STR; katmanlarda STR$ aliası | Decimal metin üretimi |
| Taban yazısı | HEX/HEX$, OCT/OCT$, BIN/BIN$ | STRING sonuç |
| Karakter/kod | ASC, CHR/CHR$ | Byte/kod noktası politikası henüz birleşik değil |
| Metin/adres | STRING/WSTRING, STRPTR/WSTRPTR, SADD, VARPTR | Encoding ile adres ayrı |
| Kod/FFI | PTR, CASTPTR, CODEPTR, LPTR, CALL/API dönüş imzaları | Adres, imza ve yaşam süresi |
| Dinamik/nesne | ANY/ANYREF, VARIANT/VAR, OBJECT, CLASS/INTERFACE | Etiketli değer / nesne uyumu |
| Özel sayılar | F80/F128, BIGI/BIGINT/BIGINIT, BIGF/BIGD/BALL/EXTFP, RATIONAL | Sağlayıcıya bağlı numeric aileler |
| Kütüphane projeksiyonu | ComplexCreate/Real/Imaginary, ColorRGBA/GetColor, buffer cast, Split/Join/ToList | Her API’nin ayrı sözleşmesi |
| Bilgi sorgusu | TYPEOF, SIZEOF, OFFSETOF | Değeri dönüştürmez |

Bu tablo yalnız örnek verilen iki tipi anlatmaz; dönüşümle karıştırılabilecek bütün ana aileleri ayırır. ABS/SGN ve trigonometrik işlevler komşu matematik ailesidir, parse API’si değildir. Registry’de 82 builtin satırı bulunması bütün dilin veya bütün kütüphanelerin 82 işlevden oluştuğu anlamına gelmez.

### 4.2 CINT, CLNG, FIX, INT ve I32 neden farklı?

| x | CINT/CLNG | FIX | INT | I32 |
|---:|---:|---:|---:|---:|
| 2.5 | 2 | 2 | 2 | 2 |
| 3.5 | 4 | 3 | 3 | 3 |
| -2.5 | -2 | -2 | -3 | -2 |
| -3.5 | -4 | -3 | -4 | -3 |
| -2.9 | -3 | -2 | -3 | -2 |

**MEVCUT, olağan aralık örneği:**

```basic
PRINT CINT(3.5)       ' 4
PRINT FIX(-2.9)       ' -2
PRINT INT(-2.9)       ' -3
PRINT I32(-2.9)       ' -2
```

CINT/CLNG en yakını seçer; tam yarıda çift sayıyı seçer. FIX kesri atar ve sıfıra yaklaşır. INT aşağıdaki tamsayıya iner; bu yüzden negatiflerde FIX ile aynı değildir. I32 sayısal cast’inin float→integer yolu kesmedir. “Hepsi tamsayı yapıyor” deyip tek yardımcıya bağlamak bu farkları kaybettirir.

**AÇIK aralık sorunu:** registry INT/FIX/CINT/CLNG sonucunu I32 olarak bildiriyor. Önceki sınır ölçümünde bazı motorlar 3.000.000.000 değerini 64-bit taşıyıcıyla yazdırırken eski AST-x64 ve WASM farklı daralma/taşma davranışı verdi. CLNG adından otomatik I64 standardı çıkarılamaz. Normal aralıktaki tabloyu doğrulamak, bütün taşma davranışını doğrulamaz. DON-04 bu nedenle açık kalır.

Native en-yakın dönüşümünün makine yuvarlama ortamıyla ilişkisi de sınanmalıdır; FFI bir çağrıda yuvarlama modunu değiştirirse compiler’ın beklediği sonuç korunuyor mu? Ortak dil standardı başka bir kütüphanenin rastgele bıraktığı ortama bağlı olmamalıdır.

### 4.3 CSNG ve CDBL

CSNG sonucu gerçek F32 hassasiyetine inmelidir; yalnız tip etiketini değiştirmek yetmez. F32’nin yaklaşık 24, F64’ün yaklaşık 53 bit integer hassasiyeti vardır.

```basic
DIM x AS F64 = 16777217
PRINT F64(CSNG(x)) - x   ' -1 olmalı
PRINT CDBL(x) - x        ' 0
```

Bu program, sayıyı aynı basamak sayısıyla yazdırmak yerine kaybolan birimi ölçer. Eski MIR/JS sonucu ilk satırda 0 idi. MIR’de declared-type F32 uygulaması, JS’te `Math.fround` bağlandı. Compiler58 kabulünde altı motor 6/6 geçti. CDBL sonradan bu kayıp biti geri üretemez; `F64(F32(x))` eski x’in birebir kopyası değildir.

### 4.4 Tip adıyla dönüşüm ve bütün scalar aile

| Aile | Canonical adlar | Yaygın bildirim aliasları |
|---|---|---|
| Signed | I8, I16, I32, I64 | BYTE/SBYTE, SHORT, INTEGER/LONG/INT, LONGINT/LONGLONG |
| Unsigned | U8, U16, U32, U64 | UBYTE, USHORT, UINTEGER/UINT/ULONG, ULONGINT/ULONGLONG |
| Binary float | F32, F64 | SINGLE/FLOAT, DOUBLE/DBL |
| Geniş float | F80, F128 | EXTENDED/EXT, FLOAT128/QUAD |
| Büyük numeric | BIGI/BIGINT, BIGF, BIGD, BALL | Sağlayıcıya göre ek aliaslar |
| Mantık | BOOLEAN; eski BOOL aliası | Son kamu adı BOOLEAN yönünde |
| Adres | PTR ve özel pointer/handle rolleri | POINTER/PVOID vb. |

Aliasın bildirimde kabul edilmesi, aynı aliasın `Ad(x)` constructor biçiminin her parser yolunda çalıştığını kanıtlamaz. Açık canonical yazımları esas almak gerekir.

**MEVCUT genişlik örnekleri:**

```basic
PRINT I8(255)     ' -1: düşük 8 bit signed yorumlanır
PRINT U8(-2)      ' 254
PRINT I32(2.9)    ' 2
PRINT CINT(2.9)   ' 3
```

Bu scalar daraltma yolunda maskeleme/işaret genişletme vardır. Float→integer yardımcı yolu önce keser; bazı geçersiz/büyük değerleri kontrol eder. Bütün backend’lerde NaN/Inf ve sınır dışı değerlerin aynı tanıyla karşılandığı henüz kanıtlanmış değildir. Mevcut wrapping cast’i, yeni CHECK veya N ailesinin bütün aralık politikasını önceden belirlemez.

### 4.5 Örtük atama ile açık cast

| Kaynak → hedef | Mevcut temel politika | Dikkat |
|---|---|---|
| Aynı tip | Örtük | Copy/drop yine tipe bağlı |
| Küçük integer → büyük integer | Genellikle örtük | Signed/unsigned değer aralıkları ayrıca gerekir |
| Büyük integer → küçük integer | Açık | Bit kaybı / wrapping politikası |
| Integer → float | Örtük | I64/U64→F64 yüksek değerlerde hassasiyet kaybı |
| F64→F32 | Örtük | Yuvarlama/kayıp var |
| Float→integer | Açık | I32 keser, CINT yuvarlar |
| BOOLEAN→integer | Örtük | TRUE=-1; unsigned hedefte tüm bitler |
| Integer→BOOLEAN | Açık | Sıfır false, diğerleri true |
| Enum↔numeric / başka enum | Açık | Nominal kimlik korunmalı |

`UXBStep3TypeCanCoerce` ile `UXBStep3RequireImplicitAssignment` birlikte okunur. “Bu iki tip arasında bir dönüşüm yapılabilir” bilgisi, bu atamanın sessiz yapılabileceği anlamına gelmez. Mevcut aynı-genişlik signed/unsigned izni de kayıpsızlık garantisi değildir.

İşlem yükseltmesi ayrı tablodur. Mevcut öncelik F128→F80→F64→F32→BALL→BIGD→BIGF→BIGINT→U64→I64→U32→I32 yönünde raporlanmıştır; küçük integer işlemleri I32’ye yükselir. F64’ün BIGINT/BIGD önünde yer alması büyük sayının hassasiyetinin otomatik korunacağını göstermez. Ortak numeric standardı bu karışık işlemleri de kapsamalıdır.

```basic
DIM a AS I32 = 12
DIM b AS F64 = a
DIM c AS I8 = I8(a)
DIM d AS I32 = I32(b)
DIM e AS I32 = CINT(b)
```

Bu örnekte d ve e aynı girdi tam sayı olduğu için eşittir. `b=12.8` olduğunda d=12, e=13 olur. İki yazımın gerekli olmasının nedeni budur.

### 4.6 Metin hangi numeric işlevlere verilebilir?

**Güncel kaynak ve 6–8 Kasım kabulü:** CINT/CLNG/CSNG/CDBL/FIX metin almıyor; INT de metni reddediyor. ABS/SIN/COS/TAN/ATN/LOG/EXP/SQR/SQRT/SGN için ortak metin reddi eklendi. Metinden sayı okumak için mevcut VAL veya yeni hedefteki açık parse ailesi kullanılır.

```basic
PRINT CDBL("12.7")       ' MEVCUT: anlamsal hata
PRINT CDBL(VAL("12.7"))  ' MEVCUT: açık metin okuma, sonra dönüşüm
PRINT SQR("9")          ' MEVCUT: anlamsal hata
PRINT SQR(VAL("9"))     ' MEVCUT: 3
```

Eski kusurda bazı yorumlayıcılar `FIX("2.9")` için 2 üretirken native metin adresini, WASM metin tanıtıcısını sayı sanıyordu. Kök, registry’de yazan numeric ilkenin gerçekten uygulanmamasıydı. Ortak type-infer kapısı ve DIM/REDIM sınırındaki muaf bağlam düzeltildi; altı ayrı backend’e altı ayrı “metni parse et” yaması yazılmadı.

`argPolicy` alanındaki bütün kuralların uygulanmış olduğu sanılmamalı. Son Claude kaydı özellikle NOTTEXT:1 ve NUMONLY:1’in uygulandığını, STRING:1/ANY:1/INT:1 gibi diğer kayıtların bazılarının hâlâ yalnız rapor niteliğinde olduğunu söylüyor. Bu, registry/gerçek uygulama denetiminin neden gerekli olduğunu gösterir.

### 4.7 VAL’ın bugünkü davranışı ve yeni hedefi

**MEVCUT eski standart:** VAL F64 döndürür; baştaki boşlukları ve sayısal öneki okur. Uygun olmayan ilk karakterde durur. Tam metnin sayı olması zorunlu değildir.

| Metin | 6 Kasım kabulündeki sonuç |
|---|---:|
| `"12.75kg"` | 12.75 |
| `"12abc"` | 12 |
| `"abc"`, `""` | 0 |
| `"1e2"`, `"1d2"` | 100 |
| `"&H1F"`, `"&O37"`, `"&B11111"` | 31 |
| `"0x1F"` | 0 |
| `"inf"`, `"nan"` | 0: o tarihteki K9 kararı |
| `"&HFFFFFFFFFFFFFFFF"` | -1’in F64 karşılığı; U64 parser değil |

Yeni hedef, başarısız sayısal sonuçla gerçek sıfırı ayırmak istiyor: `VAL("abc")` ile `VAL("0")` aynı olmamalı. Son kullanıcı yönünde sayısal başarısızlık NAN’dır. Ancak esnek önek okuma, yeni radix yazımları ve açık tipli parse imzaları son ayrıntılarıyla henüz üretim kaynağına taşınmadı. Bu nedenle eski tablodaki 0’ları belgeye sessizce NAN diye değiştirip “artık çalışıyor” demek doğru olmaz.

VALINT eski registry’de var, fakat önceki altı motor ölçümünde gerçek kamu işlevi çalışmadı. Son kullanıcı yeni sistemde gereksiz olduğunu belirtti. Native `__uxb_rt_val_i64` yardımcısının bulunması, VALINT adlı kamu fonksiyonunu otomatik var etmez. CASTPTR ise gerekli görüldü; VALINT ile aynı temizlik işleminde kaldırılmamalıdır.

### 4.8 HEX, OCT, BIN, DEC ve sayısal literal

```basic
DIM a AS I32 = &H1F
DIM b AS I32 = 0x1F
DIM c AS I32 = &O37
DIM d AS I32 = 0o37
DIM e AS I32 = &B11111
DIM f AS I32 = 0b11111
DIM g AS I32 = %b11111
PRINT a + 1      ' 32
PRINT HEX(a)     ' "1F"
PRINT OCT(a)     ' "37"
PRINT BIN(a)     ' "11111"
PRINT STR(a)     ' "31"
```

Bu yazımlarda HEX/OCT/BIN ayrı veri tipi değildir; aynı sayının gösterimleridir. HEX’in sonucu STRING olduğu için `I32(HEX(31))` doğrudan numeric cast değildir. Küçük pozitif örnekte `VAL("&H" + HEX(31))` işe yarar, fakat F64 ara sonucu bütün U64 alanını kayıpsız taşıyamaz.

Genel DEC builtin’i bu denetimde bulunmadı. Ondalık sayı literal’i, ondalık metin gösterimi ve BIGD/decimal sayı modeli üç ayrı konudur. Negatif HEX/OCT/BIN yazımı da açık: yorumlayıcı/native bit deseni, JS eksi işaretli gösterim verebiliyor. WASM HEX bağının eksikliği önceki ölçümde açık hata verdi; tek bir HEX başarısızlığından aynı programın sonraki OCT/BIN satırları çalıştı sonucu çıkarılmaz.

### 4.9 BOOLEAN, STRING, WSTRING, ANY ve OBJECT

BOOLEAN’ın kullanıcıya görünen sayısal değeri TRUE=-1, FALSE=0’dır. İç dallanma 0/1 taşıyabilir; numeric dönüşümde dil standardına normalleştirilmelidir. MIR CDBL/CSNG(TRUE) için +1 üretiyordu; compiler58 ile -1 oldu. JS’nin kendi `true` değerini veya C++ `bool` alanını olduğu gibi sayıya çevirmek aynı standardı garanti etmez.

STRING↔WSTRING bir encoding işlemidir. UTF-8, UTF-16, bozuk girdi, NUL ve byte/kod noktası uzunluğu açık olmalıdır. Pointer’ı başka adla etiketlemek encoding dönüşümü yapmaz. Aynı şekilde `STRPTR` metnin içindeki sayıyı okumaz; buffer adresini temsil eder.

ANY/VARIANT ve OBJECT için kaynakta geniş coerce izinleri bulunması tamamlanmış checked boxing/unboxing anlamına gelmez. Son hedef ANY adı altında birleşimdir. Dinamik etiketi I32 olan değeri açmak ile STRING `"12"` değerini parse etmek farklı işlemdir. CLASS→base/INTERFACE uyumu ayrı type-check ile çözülür; OBJECT→derived dönüşümünün çalışma anında uygun sınıfı denetlemesi gerekir. `INSTANCEOF` testi tek başına cast değildir.

TASK, MUTEX, FILE, DLL veya collection handle’ı keyfî sayıdan yaratılmaz. I32 taşıyıcı kullanılması, her I32’nin geçerli FILEHANDLE olduğu anlamına gelmez. Geçerlilik, generation, sahiplik ve kapatılmış kaynak durumu da vardır. TYPE/UNION alanlarının aynı byte sayısında olması da iki tipi anlamsal olarak eşitlemez.

### 4.10 ASC, CHR ve binary/encoding sınırı

ASC("A")=65 ve CHR(65)="A" olağan örneği uyumluydu. CHR(256) ise bazı yollarda range error, bazılarında düşük byte, JS’te UTF-16 code unit oldu. Bu yüzden bütün Unicode desteği tamam denemez. CHR’nin byte mı kod noktası mı üreteceği, geçersiz kod, surrogate, NUL ve UTF-8 saklama ayrı standart ister.

Başka BASIC’lerdeki CVI/CVS/CVD/MKI/MKS/MKD adları bu çekirdek denetimde bulunmadı. ASC/CHR veya PTR bunların otomatik karşılığı değildir. Binary pack/unpack gerekiyorsa endian, boyut ve sahipliği açık API gerekir. Aynı şekilde CBOOL/CSTR/CDEC/CVAR veya ROUND/FLOOR/CEIL/TRUNC adlarını başka dilde var diye mevcut uXBasic komutu gibi yazmamak gerekir.

### 4.11 Büyük sayılar ve kütüphane tipleri

| Aile | Bulunan gerçek temel | Açık/kanıtlanmamış taraf |
|---|---|---|
| RATIONAL | I64 pay/payda, normalleştirme, FROM_I64 ve MIR TOSTRING yolu | Generic RATIONAL<T>, tüm hedef sağlayıcıları, FROM_STRING/F64 |
| BIGI/BIGINT/BIGINIT | GMP metinden tabanlı okuma/yazma; köprüde base10 | Her numeric çiftine doğrudan ve kayıpsız cast |
| BIGF | MPFR metin/handle, bit hassasiyeti | Bütün motorlar ve tek tam parse standardı |
| BIGD | MPFR üzerinde decimal hassasiyet politikası | Sabit ölçekli finansal DECIMAL olduğu sonucu |
| BALL | Midpoint/radius; tek sayı parse radius=0 | `mid +/- radius` çıktısını aynı girişle geri okuyabilme |
| F80/FP80 | Extended/long double sağlayıcısı, string girdi/çıktı | Tam girdi/range ve hedef ABI eşliği |
| F128/FP128 | __float128/libquadmath yolu | Eksiksiz kamu dönüşüm matrisi |
| COMPLEX | Create(real,imag), Real, Imaginary, Abs | Sessiz scalar cast yerine açık projeksiyon |
| COLOR kütüphanesi | ColorRGBA ve GetColor ile packed U32 | Konsol PALETTE veya nominal COLOR dil tipiyle aynı oluşu |
| Math buffer | On scalar buffer tipi için cast | I64/U64’ü double ara değerle kayıpsız taşıma |
| Collections | Split/Join, Stack/Queue/Deque/Dict/Set→List | Genel recursive generic cast |

`rational.library_type.json` içindeki `storage_model:value`, `wasm_policy:wasm_linear_memory` veya provider adı gerçek tasarım verisidir; fakat provider registry/emit/runtime testi yerine geçmez. Üretim örneğinin `package_search_test` durumu da dikkate alınmalıdır. Qwen’in buradan NEW/FIELD_LOAD/DELETE ve WASM OOP’nin tamamlandığını çıkarması kanıtı aşar.

Önerilen generic JSON’a `size_bytes:"2*sizeof(T)"` yazmak yeterli değildir. Mevcut şema bu ifadeyi değerlendirmiyor olabilir; BIGINT’in handle/payload/copy/drop modeli I64 ile aynı değildir. RATIONAL<BIGINT> yalnız iki alan adını değiştirmekle 16 byte değer tipi olmaz. Layout değerlendirme, kısıt, provider, aritmetik ve yaşam döngüsü birlikte gerekir.

Kaynak denetiminde ayrıca MPFR header/implementation dönüş tipi uyuşmazlığı, küçük format buffer’ında kesme, F80/F128 tam metin doğrulama açığı, BALL format/parse ayrılığı ve geçersiz collection handle’ın boş sonuç gibi görünmesi kaydedildi. Bunlar bu belge turunda DLL çalıştırılarak kapatılmış değildir.

### 4.12 JS ve WASM’a gerçek eşleme

| Dil değeri | JS’nin mevcut yolları | WASM’ın mevcut yolları / sınır |
|---|---|---|
| I8/I16/I32/U8/U16/U32 | Number, maske; bazı cast’lerde BigInt.asIntN/asUintN | i32, maske ve işaret genişletme |
| I64/U64 | Bazı yollarda tekrar Number; 2^53 üstü kayıp riski | i64 haritası var; etkin carrier’ın birçok tipi i32 yapması açık |
| F32 | Math.fround gerekli | f32, promote/demote |
| F64 | Number | f64 |
| BOOLEAN | Dil sınırında -1/0 normalleştirme | i32 normalleştirme |
| STRING/WSTRING | JS string ve host köprüsü | i32 handle/descriptor, linear memory verisi |
| Nesne/dizi/koleksiyon | JS/runtime nesne kimliği | Handle/provider/linear memory sözleşmesi |
| Native PTR/DLL/özel sayı | Hedef adaptörü gerekir | Host capability/provider gerekir |

WASM platformunda i64 bulunması, uXBasic’in her ilgili yolunun i64 ürettiğini kanıtlamaz. `UXBWasmType` ile etkin `UXBWasmCarrier` aynı harita değildir. Önceki U32(-1) testinin WASM’da -1 yazması, numeric değerin signed çıktı yoluna yanlış verilmesinin örneğidir. JS’de BigInt ara işleminden sonra Number’a dönmek de tam I64 çözümü değildir.

WASM’ın numeric convert opcode’u metin parser’ı değildir. C parser’ın JS’te kullanılabilmesi için Wasm modülü/host bağlama veya aynı sözleşmeli JS uygulaması gerekir. Ortak standart aynı sonuç ve tanıdır; her hedefin aynı makine kodunu çalıştırması değildir.

## 5. Yeni parse, NAN, NONE, ANY, ERROR ve CHECK yönü

### 5.1 Son iki konuşmanın asıl değişikliği

Yeni yön yalnız birkaç parse fonksiyonu eklemek değil; geçersiz sayı, olmayan değer ve gerçek hata kavramlarını ayırmaktır. Kullanıcı son paylaşımda sayısal olmayan sonuç için NAN, diğer yokluklar için NONE, dinamik tip için ANY ve hata için nesne temelli ortak ERROR yönünü belirledi. BOOLEAN kamu adı, FUNCPTR/DLLHANDLE, IS ailesi, SORT ve CHECK … END CHECK de bu yönün parçalarıdır.

| Konu | Son yön | Otomatik olarak kesinleşmeyen ayrıntı |
|---|---|---|
| Geçersiz sayı | NAN, gerçek 0’dan ayrı | Her metin parser’ının `nan` sözcüğünü kabul etmesi |
| Diğer yokluk | NONE | Bütün türlerin aynı bit desenini kullanması |
| Dinamik değer | ANY; VARIANT ile birleşim | ABI, boxing ve copy/drop düzeni |
| Mantıksal tip | BOOLEAN | C/FB iç bool alanlarının topluca yeniden adlandırılması |
| Hata nesnesi | ERROR yönü | Her catch filtre yazımının onaylanması |
| Denetimli blok | CHECK … END CHECK | Taşma/range/ilk-hata/sonuç ayrıntısının tamamı |
| Tipli parse | Tip.Parse ailesi | Bütün ek alias/imzalar, ParseAt/ParseBase/Format/Bits |
| Sorgular | ISNONE, ISNAN; ISANY/ISTYPE/IS.TipAdı yönü | ISANY’nin tam anlamı |
| İç tipler | Gerekli tipler kamuya açılacak | Her backend taşıyıcısının yeni bir kullanıcı tipi olması |
| Adlar | Kamu adlarında alt çizgiyi kaldırma yönü | Dış DLL sembolü, dosya, JSON ve META adlarına otomatik yasak |

Kullanıcının “eror” yazımı Claude tarafından ERROR olarak normalize edilmişti; bu, burada farklı üçüncü bir hata tipi icat etmek için kullanılmıyor. Aynı biçimde CHECK istenirken AI’nın CHECKED adını seçmesi kullanıcı kararı sayılmaz.

### 5.2 NAN, NONE ve sıfırın farkını bir örnekle anlamak

Bir sıcaklık dosyasında üç durum düşünelim:

1. `"0"`: gerçek ölçüm sıfırdır.
2. `"bozuk"`: sayısal okuma başarısızdır; yeni yön NAN’dır.
3. Sıcaklık alanı hiç yoktur: bu, sayısal parse denemesinden önce veri yokluğudur; NONE veya alanın Option durumudur.

Bu üçüne de 0 yazmak sonraki ortalamayı bozabilir. Buna karşılık her NAN’ı mutlaka fırlatılan exception yapmak da son kullanıcı yönünden kendiliğinden çıkmaz. Değerle taşınan geçersizlik, parse sonucu ve THROW birbirine nasıl bağlanacaksa açık olmalıdır. ERROR gerçek arıza/ihlal bilgisini taşır; NAN sayısal durumdur; NONE değer yokluğudur.

**HEDEF anlatım örneği, imza ve atama ayrıntısı tamamlanacak:**

```basic
DIM x AS F64 = F64.Parse("bozuk")
IF ISNAN(x) THEN
    PRINT "Sayısal veri okunamadı"
END IF
```

Bu kod bugünkü compiler desteğinin kanıtı değildir. `F64.Parse` gibi tip üyesi yüzeyi, durum/ERROR üretimi ve NAN’ın CHECK ile ilişkisi birlikte uygulanmalıdır. Özellikle integer hedefte başarısız parse’ın nereye sığacağı N temsil kararıyla bağlantılıdır.

### 5.3 Esnek VAL ve tipli parse niçin iki ayrı sözleşme?

Esnek okuma `"12kg"` içinden 12’yi alabilir. Katı okuma tüm metnin I32/F64 dilbilgisine uygun olmasını ister. Aynı çekirdek lexer, radix ve range yardımcıları paylaşılabilir; fakat birinin “sondaki harfi kabul et” kuralı ötekinin doğrulama kuralı değildir.

Tipli integer parse I64/U64 için F64 ara değer kullanmamalıdır. Örneğin 9007199254740993 önce F64’e giderse birim kaybolur; daha sonra I64 yapmak özgün sayıyı geri getirmez. Integer parser rakamları hedef aralığına göre biriktirmeli; çarpma/toplama öncesi sınırı kontrol etmelidir. F32 parse’ın da doğrudan hedef yuvarlama standardı olmalı; F64 ara dönüşümün bütün uç örneklerde aynı olduğu varsayılmamalıdır.

Parse sözleşmesinde en az şu alanlar kesinleşmelidir: kabul edilen boşluklar, işaret, radix öneki, üs biçimi, decimal ayraç/locale, tam tüketim veya önek, taşma/alt taşma, özel sayı sözcükleri, uzunluk bütçesi ve hata konumu. `0x` kaynağın lexer’ında destekleniyor diye VAL metin dilbilgisi otomatik genişlemez.

### 5.4 İndirilen referans parser neden doğrudan üretime alınmadı?

Downloads altında `uxb_parse.c`, `.bi`, `.h`, `test_parse.bas`, `vectors.tsv` ve üç aynı Markdown kopyası bulundu. Üç MD aynı ilk revizyondur; dosyada **63 vektör** var. Sohbette sözü geçen R2/69 vektörün burada bulunduğu veya çalıştırıldığı söylenmez.

| Somut bulgu | Sonuç |
|---|---|
| `uxb_val` katı F64 parser’ını çağırıyor | `VAL("12abc")` önek12 yerine başarısız oluyor |
| Float parser radix bilmiyor | `VAL("&H1F")` uyumluluğu kayboluyor |
| `inf/infinity/nan` OK kabul ediliyor | Sözcük kabulü ile NAN durum politikası karışıyor |
| C localeconv, FB nokta temelli hazırlama kullanıyor | Aynı metin iki uygulamada farklı sonuç verebilir |
| Trim yalnız space/tab | Eski CR/LF/VT/FF davranışı korunmuyor |
| 1023 karakter üstü RANGE | Kaynak bütçesi ile numeric aralık aynı hata oluyor |
| BOOL ve eski adlar var | Son BOOLEAN/ANY/NONE hedefiyle uyarlama gerekiyor |

Bu dosyalar referans olarak değerlidir; ama “bir C dosyası var, dönüşüm sistemi bitti” sonucu çıkmaz. Aktif compiler’a bağlama, semantik kapı, her backend runtime’ı, tanı/JSON ve yaşam süresi gerekir. Dosyalar inceleme sırasında körlemesine çalıştırılmadı; bu belge turunda yeni parser yürütme testi yapılmadı.

### 5.5 N ailesinde çözülmesi gereken matematiksel sınır

I32’nin 2^32 ayrı bit deseni ve aynı sayıda normal integer değeri vardır. Aynı 32 bit içinde NAN, +INF ve -INF için üç desen ayırırsanız üç normal değeri kaybedersiniz. `-2147483648`, `-2147483647`, `2147483647` özel duruma ayrılırsa “normal I32’den I32N’e her zaman kayıpsız geçiş” denemez.

Üç seçenek vardır: azaltılmış aralıklı sentinel; ayrı durum bilgisi; daha geniş etiketli temsil. Bunların hiçbiri bu belge tarafından kullanıcı yerine kesinleştirilmez. Tam integer aralığı korunacaksa ek bilgi kaçınılmazdır. I32N’in küçük bir örneğinin F64’e sığması, I64N/U64N ailesinin tamamı için kayıpsızlık kanıtı değildir.

Gölge bitmap teknik olarak mümkündür. Fakat dizi, alan, BYREF alias, görev paylaşımı, raw bellek ve FFI yazması da o bilgiyi güncellemelidir. x64 register’ın üst bitleri kalıcı tip deposu değildir; 32-bit yazma üst 32 biti sıfırlayabilir. `4 byte değer + 1 byte etiket` bir struct’ta hizalama nedeniyle 8 byte olabilir; ayrı bitmap başka maliyet taşır. Ölçmeden “tam +1 byte ve +1 instruction” yazılamaz.

### 5.6 CHECK ve taşma

CHECK bir runtime denetim bloğu olarak istenmiştir; META’daki bir doğrulama komutuyla aynı yürütme zamanı değildir. İçinde hangi numeric ihlallerin birikeceği, ilk hatada durulup durulmayacağı, iç içe blok, fonksiyon çağrısı ve task sınırı kesinleşmelidir. Mantıksal bir bloktan çıkarken cleanup/FINALLY yine çalışır.

**ÖNERİ niteliğindeki assembly açıklaması:** yalnız `SETO` yazmak kalıcı “bir yerde taşma oldu” durumu sağlamaz. Sonraki taşmasız işlem bayrağı/sonuç byte’ını değiştirebilir. Birikim isteniyorsa önceki durumla OR veya ilk ihlalde dallanma gerekir. Unsigned carry ile signed overflow ayrı koşullardır. Bu, bütün işlemlere aynı kontrolü eklemeden önce doğru ortak numeric operation tablosunun gerekli olduğunu gösterir.

CHECK kapalı profilde ek sayaç/branch üretilmediği assembly ile; açık profilde doğru hata ve kabul edilen maliyet ölçümle gösterilmelidir. Blok sonundaki tek kontrol, daha önce taşmış ara sonucun belleğe/FFI’ye kaçmasını kendiliğinden engellemez.

### 5.7 ANY, IS ailesi ve nominal tipler

ANY tek kamu adı yönü VARIANT’ın etiketli taşıyıcı yetenekleriyle birleşmelidir. Tip etiketi, payload, copy/clone/drop ve NONE/NAN ayrımı tek sözleşmeye bağlanır. “ANY her şeydir” cümlesi bir nesnenin pointer’ını STRING gibi açma yetkisi vermez.

ISNONE ve ISNAN farklı testlerdir. ISTYPE veya `IS.TipAdı` bir BOOLEAN üretir; statik tip, dinamik tip ve kalıtım uyumu ayrıntısı açıklanmalıdır. ISANY ise hâlâ belirsiz: değerin tipi ANY mi, ANY içinde herhangi bir değer var mı? Birini sessizce seçmek yerine açık soru olarak korunuyor.

FUNCPTR imza/çağrı kuralı ve DLLHANDLE kaynak ömrüyle birlikte görünür olmalıdır. Salt PTR/U64 aliası yapmak yanlış imzalı çağrıyı veya kapanmış DLL’e çağrıyı önlemez. Kullanıcının “iç tipler yüzeye çıksın” isteği, gerekli işlemleri açık kullanılabilir yapmak içindir; backend’in her geçici taşıyıcısını yeni dil tipi diye çoğaltma izni değildir.

### 5.8 ERROR nesnesi ve S030 ilişkisi

ERROR’un amacı yalnız bir metin tutmak değildir. Kimlik/kod, ileti, kaynak konumu, görev/çağrı bağlamı, neden ve cleanup sırasında eklenen hatalar anlaşılabilir olmalıdır. Alanların tam ad ve ABI listesi son sözleşmede sabitlenmelidir; bu belge örnek alan adlarını yeni kesin kamu standardı ilan etmez.

Yakalanan hata sonraki THROW’dan bağımsız bir snapshot olmalıdır. Eski `__ERR` alanlarına canlı pencere verilirse ikinci hata birincinin bilgisini değiştirebilir. STRING payload ve ek hata zincirinin sahibi de belirli olmalıdır. İç FINALLY sırasında bekletilen önceki hata, yeni THROW/cancel yolunda doğru korunup sonunda bırakılmalıdır.

**MEVCUT akış biçimi:**

```basic
TRY
    THROW "Deneme hatası"
CATCH
    PRINT "Hata yakalandı"
FINALLY
    PRINT "Temizlik"
END TRY
```

Yeni nesne temelli ERROR bunun mevcut kontrol ve cleanup altyapısına bağlanmalıdır. Ayrı bağımsız CATCH komutu istenmiyor. `CATCH e AS ERROR WHEN ...` gibi genişlemeler bir AI önerisinde geçmesiyle kesinleşmiş sayılmaz. THROW ve ASSERT’in bağımsız kullanılabilmesi, CATCH’in TRY dışında kullanılabileceği anlamına gelmez.

### 5.9 Sıralama, NAN ve karşılaştırma

IEEE yönünde NAN=NAN false, NAN<1 false, fakat NAN<>NAN true’dur. “NAN ile bütün karşılaştırmalar false” doğru değildir. SORT, sözlük anahtarı, eşitlik ve hash için bu durum ayrıca tanımlanmalıdır; aksi hâlde aynı veri sıralanamaz veya bulunamaz davranışına dönüşebilir.

SORT adı kabul edilmiştir. Koleksiyonun yerinde sıralanması ile tablo sorgusu sonucunun sıralanması farklı yan etkidir. Kararlılık, karşılaştırıcı, NONE/NAN konumu ve locale açık olmalıdır. Eski ORDER BY hedefi bununla ilişkilendirilir; iki adın aynı anda mı yaşayacağı veya tek kamu adının ne olacağı otomatik seçilmez.

## 6. Klasik döngüler ve yeni değer döngüsü

### 6.1 Klasik aile korunuyor

| Biçim | Koşul | Sıfır tur mümkün mü? |
|---|---|---|
| FOR … TO … STEP … NEXT | Sayaç/sınır | Evet |
| WHILE … WEND | Başta | Evet |
| DO WHILE … LOOP | Başta | Evet |
| DO UNTIL … LOOP | Başta, ters koşul | Evet |
| DO … LOOP WHILE | Sonda | Hayır |
| DO … LOOP UNTIL | Sonda, ters koşul | Hayır |
| DO … LOOP | Açık çıkış | En az ilk gövdeye girer |

Bu aile değer-WHILE geldi diye kaldırılmıyor. FOR VALUE önceki DeepSeek revizyonunda iptal edilmiştir; yeni bir FOR VALUE yüzeyi bu belgede geri eklenmiyor. Döngünün baş/son koşulu, sayaç güncellemesi ve CONTINUE hedefi birbirine karıştırılmamalı: FOR’da CONTINUE güncelleme/sonraki sınamaya, WHILE’da koşula, son koşullu DO’da son koşul sınamasına gitmelidir.

```basic
DIM i AS I32
FOR i = 1 TO 5 STEP 2
    PRINT i
NEXT i
' Beklenen: 1, 3, 5

DIM k AS I32 = 0
DO
    k += 1
LOOP WHILE k > 5
PRINT k
' Son koşul ilk turdan sonra yanlış: 1
```

V2’deki motor işaretleri o kılavuzun üretildiği tarihin durumudur. Eski “WASM ◌” işareti bugünün kanıtı diye aktarılmadı; yeni karşılaştırma doğru aday/runtime kimliğiyle yapılmalıdır.

### 6.2 BREAK, CONTINUE, EXIT ve RETURN

**KARAR:** BREAK döngüyü erken bitirir; ELSE çalışmaz. Bu, kullanıcının 1,2,3 örneğinde 2’de BREAK için verdiği açık yanıttır. CONTINUE sonraki iterasyona geçer. RETURN en yakın FUNCTION/lambda/rutin sonucunu belirler; yeni değer döngüsünün “normal sonuç” komutu yapılmaz.

EXIT’in mevcut hedefli biçimleri korunur; EXIT SUB/FUNCTION ve FINALLY etkileşimi ayrı tarihli geliştirmelerin konusudur. Yeni belgelerde BREAK ile EXIT’in tüm eski ayrıntılarını aynı şey saymak veya EXIT’i otomatik ELSE çalıştıran yeni bir çıkışa çevirmek doğru değildir. Değer bloğunda sonuç bırakmadan çıkışın anlamsal sınıfı açık olmalıdır.

| Olay | Kontrol sonucu | Döngü ELSE’i |
|---|---|---|
| Başlangıç koşulu false | Normal bitiş | Çalışır |
| Koşul tur sonunda doğal false | Normal bitiş | Çalışır |
| CONTINUE | Bir sonraki tur/koşul | Henüz çalışmaz; sonra doğal bitiş olabilir |
| BREAK | Erken döngü çıkışı | Çalışmaz |
| BREAK VALUE v | Erken değerli çıkış | Çalışmaz |
| RETURN | Rutin dışına aktarım | Çalışmaz; cleanup yürür |
| THROW/cancel | Hata/iptal aktarımı | Normal ELSE sonucu sayılmaz |

### 6.3 Değer üreten WHILE’ın çalışma hikâyesi

**HEDEF BSS yazımı:**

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
```

Program ilk koşulda i=0 ile girer, i=1 olur. İkinci turda i=2 olur ve 20’yi döngünün sonucuna aktarır. ELSE çalışmaz; çıktı 20’dir. BREAK satırı kaldırılırsa i üçe ulaşıp koşul doğal biter; ELSE içindeki YIELD 0 normal sonucu verir. İlk koşul zaten false ise yine ELSE 0 verir.

Buradaki YIELD, bu bağlamda ifade bloğunun normal sonucudur. STREAM üreticisinin her öğeyi yield etmesiyle aynı kontrol hedefi değildir; ortak sözcük kullanılacaksa AST bağlamı ve parser kuralı açık ayrılmalıdır. Değer-WHILE bir coroutine’e dönüştürülmez.

Sonuç tipi bütün normal değer yollarından hesaplanır. Bir yol I32, diğeri STRING ise gizli ANY yapıp geçmek yerine açık uyumsuzluk tanısı gerekir. Salt `BREAK` veya `EXIT` değeri gereken bloktan normal sonuca dönüyorsa `UXB_VALUE_PATH_MISSING` türü hedef tanı doğar. RETURN/THROW gibi gerçekten dışa giden yol ise döngü sonucunu kullanan yere geri gelmediği için bu hatayla karıştırılmaz.

### 6.4 Etiketli kontrol aktarımı

HEDEF gramer seçenekleri: `BREAK VALUE ifade`, `BREAK etiket`, `BREAK etiket VALUE ifade`, `CONTINUE etiket`. VALUE bağlama duyarlı anahtar olarak ele alınır. Etiket hedefinin canlı bir kapsayıcı döngü olup olmadığı semantik geçişte çözülür; isim metnini runtime’da rastgele aramak yerine hedef kimliği taşınır.

Eski DeepSeek metni ELSE LET içinde BREAK/CONTINUE’yu toptan yasaklıyordu. BSS taslağındaki N03 ise bitmiş iç döngünün artık hedef olmadığı, gerçekten canlı dış döngüye açık etiketli aktarımın ayrı ele alınabileceği önerisini içerir. Bu fark silinmemelidir.

Bir değer-WHILE içinden dıştaki değer üretmeyen döngüye `BREAK dış` yapılırsa bu **dışa ani aktarım**dır. İç değer normal sonuca dönmediği için sahte sonuç veya otomatik `UXB_VALUE_PATH_MISSING` gerekmemelidir. Hedefin dış döngü olması, aradaki yerel/iterator/FINALLY cleanup’larını atlama izni vermez. Bu ayrıntı son sözleşmede açık kabul edilmeden bütün etiketli yazımlar uygulanmış gibi gösterilmez.

### 6.5 Parser ve MIR’de nasıl kurulmalı?

WHILE deyimi ile WHILE ifadesi AST’de bağlamıyla ayrılmalıdır. Atamanın sağında ifade beklenmesi zaten parser’a bilgi verir; Qwen’in “mutlaka LET veya parantez ekleyin” önerisi tek zorunlu çözüm değildir. Lookahead ve satır sonu grameri belirlenmeden yeni LET şartı getirmek gereksiz yüzey değişikliği olabilir.

MIR’de koşul başlığı, gövde, normal ELSE, değerli çıkış ve devam bloğu ayrılır. Sonuç, geçerli çıkışların birleştiği yerde tipli phi veya mevcut IR’nin eşdeğer sonuç yuvasıyla taşınır. SSA phi tek başına ownership çözmez; STRING sonucu yerel cleanup’tan önce doğru hedefe taşınmalıdır. Hata ve RETURN kenarları sonuç birleşimine zorla bağlanmaz.

Kabul yalnız `sonuc=20` değildir: başlangıç false, doğal false, nested değer döngüsü, yanlış tip, eksik sonuç, dışa RETURN, THROW, cancel, etiket, STRING/NUL ve cleanup sayaçları birlikte sınanmalıdır.

### 6.6 Guard ve limitlerin doğru anlamı

**KARAR:** CLI veya preprocessor üzerinden bir iş için limit girilmişse uygulanmalıdır. Eski S-110’daki 40.000 döngü turu ile yorumlayıcının talimat bütçesi aynı ölçü değildir. Gizli sabit bir sınır bütün döngülere standartmış gibi eklenmez.

| Guard | Neyi ölçer? | Sınır |
|---|---|---|
| MAX_ITER | Gövdeye giriş sayısı | Bir sonraki gövde çalışmadan ihlal |
| MAX_MS | Monotonic geçen süre | Bloklayan dış çağrıyı kendiliğinden kesmez |
| MAX_SIZE | Provider’ın o adımdaki boyutu | Kaynak büyümesi/kapasite politikası gerekir |
| Instruction budget | VM talimat sayısı | Bir iterasyonda çok talimat olabilir |

MAX_ITER=0 için koşulfalse ise doğal ELSE yolu mümkündür; koşultrue ve ilk gövdeye giriş deneniyorsa limit hatası olur. CONTINUE yeni gövde girişini sayar. Negatif/geçersiz limit ayrı açık tanıdır.

Saat kontrolünü her 64 turda bir yapmak kontrol maliyetini azaltabilir, fakat “kesin 5000 ms’de durur” garantisi vermez. Gövdede tek uzun FFI çağrısı bile bütçeyi aşabilir. Amortize politika varsa maksimum gözlem gecikmesi ve kontrol noktaları görünür olmalıdır. Guard kapalıyken sayaç/saat çağrısı eklenmediği üretilen kodla gösterilmelidir. Limit ihlalini sessiz BREAK yapıp başarılı kısmi sonuç vermek fail-close hedefini bozar.

## 7. FOR EACH, DO EACH ve ortak yineleyici

### 7.1 Şu anda anlamı açık olan snapshot/live ayrımı

V2’de virgüllü scalar ifade listesi için açık fark vardır:

```basic
DIM a AS I32 = 10
DIM x AS I32
FOR EACH x IN a, a + 5, a + 20
    PRINT x
    a = 100
NEXT
' 10, 15, 30: üç değer gövdeden önce hesaplanır
```

```basic
DIM a AS I32 = 10
DIM x AS I32
DO EACH x IN a, a + 5, a + 20
    PRINT x
    a = 100
LOOP
' 10, 105, 120: her ifade sırası gelince hesaplanır
```

Bu örnek sadece performans farkı değildir; dilin görünür anlamıdır. “İkisi de aynı FOR EACH lowering’ini kullansın” diyerek ikinciyi snapshot yapmak kullanıcı kararını bozar. Snapshot nesne grafının deep clone’u da değildir; değer/başvuru kopyalama kuralı tipe bağlıdır.

Virgüllü liste scalar ifadelerdir. `a,b` iki diziyse otomatik CHAIN değildir. Kaynağın dizi, LIST, SET, DICT, STRING veya provider olması ayrı capability ile çözülmelidir. V2’de DICT dolaşımının anahtar verdiği, ek sıra değişkeninin0’dan başladığı ve STRING değişkeninin karakter dolaşımıyla metin sabitinin tek scalar kabulünün ayrıldığı tarihsel davranışlar kayıtlıdır. Yeni iterator bunları bilinçli standarda taşımalıdır.

### 7.2 Canlı koleksiyon demek her mutasyonun güvenli olması demek değil

DO EACH canlı kaynakta sonraki öğeyi o andaki durumdan alabilir. Gövdede sürekli eleman eklenirse bitmeyebilir. Silme, yeniden boyutlandırma veya hash tablosunun yer değiştirmesi de sırayı ve ödünç öğe adresini etkiler. Bu tehlikeler nedeniyle DO EACH tamamen yasaklanmayacak; provider’ın mutasyon yeteneği, geçerlilik süresi ve epoch kuralı açıklanacaktır.

FOR EACH snapshot için de neyin sabitlendiği belirtilmelidir: başlangıç öğe değerleri mi, yalnız üyelik/sıra mı, nesne başvuruları mı? Snapshot içinde aynı nesneye başvuru varsa nesnenin alanı değişebilir. Bu “snapshot çalışmıyor” değildir; deep clone vaat edilmemiştir. Koleksiyon büyüklüğünün patlamasını engelleyen üyelik görüntüsüyle bütün nesne ağacının değişmezliği farklıdır.

### 7.3 Ortak iterator sözleşmesi

`src/common/iterator_contract.fbs` içindeki ITER_CREATE/NEXT/CLOSE temeli tekrar kullanılmalıdır. Yeni bir ikinci dolaşım runtime’ı yazmak yerine bu sözleşme tamamlanır. Descriptor en az element type, rank, stride, alt/üst sınırlar, owner/pin, mutation epoch ve desteklenen yetenekleri taşımalıdır.

| İşlem | Görünür sonuç | Yaşam süresi |
|---|---|---|
| Create | Geçerli iterator veya açık hata | Kaynağın gerekli owner’ını tutar |
| Next | Öğeye ulaşıldı / bitti / hata | Hata ile normal son aynı değil |
| Current | Son başarılı Next’in öğesi | Sonraki Next/Close’a kadar veya provider kuralı |
| Close | Kaynakları bırakır | Her çıkış yolunda tam bir kez |

Öğe değeri ile öğeye ödünç başvuru ayrı yetenektir. ARRAY alt sınırını yok sayıp indeksi0’dan data adresine eklemek keyfi sınırları bozar. Kod noktası gezilen STRING’de byte offset ile sıra numarası da aynı değildir. Geçersiz handle’ı “boş iterator” saymak gerçek arızayı gizler.

### 7.4 CHAIN, ZIP ve kullanıcı iterator’ü

**HEDEF:** `CHAIN(a,b)` kaynakları sırayla gezer; ikinci kaynağı gereksiz erken açmamak kaynak ömrünü kısaltır. `ZIP(a,b)` çiftleri birlikte üretir ve kısa kaynak bittiğinde normal biter. STRICT varyant varsa uzunluk farkı açık hatadır. Tam kamu imzası/adlandırma son sözleşmeyle sabitlenir.

```basic
' HEDEF: bugünkü bütün motorlarda çalışır örnek değildir
FOR EACH x IN CHAIN(birinci, ikinci)
    PRINT x
NEXT
```

V2’nin tarihli denetimi CHAIN çağrısının AST/MIR/native yollarında çalışmadığını ve `MAGIC ITER` kabulünün gerçek bağ oluşturmadığını kaydetmişti. Bir parser’ın MAGIC başlığını hata vermeden yemesi özelliğin tamamlandığı anlamına gelmez. Kullanıcı iterator’ünde Create/Next/Close veya eşdeğer protokolü gerçekten bağlanmalı; yanlış element type ve eksik yetenek reddedilmelidir.

ZIP sağ kaynağı açarken hata alırsa daha önce açılmış sol kaynak kapatılır. CHAIN’de daha sonra açılacak kaynak hiç kullanılmadıysa ona ait gereksiz kaynak kurulmaz. BREAK, RETURN, THROW ve cancel yollarında bütün açılmış iterator’ler doğru ters sırayla bırakılır. Close hatası asıl Next hatasını yok etmez.

### 7.5 Mevcut kusurların yeni planla ilişkisi

V2 bazı `FOR EACH` kaynak ifadelerini güvenli düz koleksiyon değişkeniyle sınırlı olarak raporlamıştı: işlev sonucu veya nesne alanı bazen collection yerine handle’ı tek öğe gibi geziyordu; eski native yolda çökme de görüldü. Bu sorun yeni CHAIN eklemeden önce ortak source binding/ownership kökünde çözülmelidir.

Eski S-031/S-034/S-036 hattı ve S030’un kaçan değer/pin ömrü iterator için bağımlılıktır. “Yeni komut” ekleyip aynı yanlış source binding’i kopyalamak hızlı görünür ama bütün aileye yeni hata yayar. Karşılaştırma kaynağın bir kez değerlendirilmesi, doğru tür/owner tutulması, alt sınır/stride, mutasyon ve erken çıkış temizliğini birlikte kapsamalıdır.

## 8. Döngüleri tamamlayan yeni sistemler

### 8.1 OPTION, RESULT, WHILE LET ve MATCH

HEDEF: OPTION OF T değer-var/değer-yok ayrımı; RESULT OF T,E başarı/hata payload ayrımı yapar. Eski kaynaklarda `Some/None`, `Ok/Err` yazımları geçer. Son kullanıcı NONE ortak kamu yokluk yönünü verdiği için bu yazımların final yüzey eşlemesi açıkça güncellenecektir; eski örneği silmeden adı değişen yüzey belirtilmelidir.

```basic
' HEDEF, eski tasarım yazımı; son NONE adıyla eşleme gerektirir
WHILE LET Ok(v) = Oku()
    Isle(v)
ELSE LET Err(e)
    Kaydet(e)
WEND
```

v yalnız başarı gövdesinde, e yalnız ELSE LET içinde görünür. WEND sonrasında ikisi de görünmez. Result için hata yolu açık olmalı; Option için yokluk yolu açık olmalıdır. Sessizce döngüyü bitirip hatayı “normal EOF” saymak istenmiyor. Gerçek dosya sonu ile I/O hatası provider’ın iki ayrı sonucudur.

MATCH kapalı varyantlar üzerinde eksiksiz olmalıdır. Guard bulunan bir dal tüm tag’in kapsandığını otomatik göstermez; guardfalse olabilir. Tekrarlanan/erişilemeyen dal, yanlış payload bağlama ve kapsam taşması açık tanıdır. Açık dünya LIBTYPE’ın gelecekte gelebilecek tag’leri için exhaustive iddiası otomatik kurulamaz.

Temsil tag + en büyük aktif payload + padding olabilir; kesin layout kararı type ABI’den gelir. Yalnız aktif dal copy/drop edilir. Her Option açma veya MATCH iterasyonunda gereksiz heap kutusu oluşturmak zorunlu değildir. Fakat managed payload kaçıyorsa owner devri gerekir; bunu “tag küçücük, RAM bedava” diye atlamak yanlıştır.

### 8.2 Generic ve INumeric

DeepSeek’in hibrit hedefi değer tiplerinde monomorphization, bazı reference/target yollarında erasure seçeneğidir. Bu bir strateji çerçevesidir; yalnız `storage_model:value` görünce generic sistem uygulanmış sayılmaz. Tip parametresi/kısıt çözme, instance cache anahtarı, provider, ABI ve codegen birlikte gerekir.

INumeric bütün numeric türlere MOD veya integer bölme zorunluluğu getirmemelidir. FLOAT, RATIONAL, COMPLEX, BALL ve büyük sayının desteklediği işlemler aynı değildir. Operatör yetenekleri küçük, açık sözleşmelerle ifade edilmelidir. Bir generic fonksiyon yalnız gerçekten kullandığı operasyonları isteyebilmelidir.

RAM etkisi: monomorphization daha çok kod örneği üretir, runtime kutulamayı azaltabilir; erasure ortak kod kullanır fakat descriptor/dispatch/kutu maliyeti doğurabilir. Hedefe göre seçim davranışı değiştirmemeli. Aynı generic algoritmanın JS’te F64’e sessiz daraltılması “hedef stratejisi” değildir.

### 8.3 Lambda ve capture

Hedef, dış değişken yakalamanın değer kopyası mı başvuru mu olduğunun açık olmasıdır. `[BYREF toplam]` gibi yazımlar eski taslakta var; kamu sözdiziminin bütün ayrıntısı ayrı sabitlenmelidir. Varsayılan scalar BYVAL, değişiklik için açık BYREF önerisi anlaşılırdır; ama reference nesnenin kendisini kopyalamak nesne grafını clone etmek değildir.

Closure yerel scope dışına kaçacaksa stack adresi yaşamaya devam edemez. Escape analysis, owner/pin veya açık ret gerekir. FOLD/MAP/FILTER içine verilmiş lambda’nın hata ve capture cleanup’ı da normal çağrı sözleşmesine bağlıdır. Yalnız syntax örneği yazıp BYREF ömrünü sonraya bırakmak S030’u yeniden üretir.

### 8.4 STREAM ve lazy/eager işlem

STREAM lazy üretim hedefidir; MAP/FILTER zinciri her kaynak öğesinde çalışabilir. Eager LIST sonucu ise bütün sonucu materialize eder. Kullanıcıya bu fark açık olmalıdır: aynı kaynağa ikinci dolaşımda I/O tekrar olur mu, iterator yeniden açılabilir mi, kaynak tüketildi mi? Tek geçişli akışı gizlice tekrar başlatmak yanlış olabilir.

Stream descriptor veri kaynağını ve transform zincirini tutabilir; bütün öğeleri baştan kopyalamak zorunlu değildir. İlk hata, BREAK veya consumer iptalinde üretici kaynakları kapanır. Lambda veya ERROR payload zincir üzerinde gereksiz tutulup bellek büyütmemelidir. Basit filtre O(1) geçici durumla ilerleyebilir; SORT/GROUP gibi işlem ise bellek/materialization gerektirir.

### 8.5 TASKGROUP, FOR AWAIT ve owner scope

Mevcut EVENT/PIPE/THREAD/PARALEL/SLOT/TRIGGER hedefi korunur. Bunların gövdesi normal uXBasic dilidir; INPUT/OUTPUT özel adları tek parametre/sonuç yolu olmamalıdır. Tipli yerel parametreler ve isimle sonuç atama/RETURN gibi yollar eski hedefle ilişkilidir.

```basic
' Tarihsel tipli görev tasarımının örneği
PIPE Normalize(value AS I32) AS I32
    Normalize = I32(value)
END PIPE
```

Yeni FOR AWAIT ve TASKGROUP owner scope oluşturur. Scope bitince görevlerin yaşam süresi açık biçimde tamamlanır; join unutulmaz. SUPERVISOR’da kardeş hata otomatik bütün kardeşleri iptal etmeyebilir; FAIL_FAST cancel+join uygular; COLLECT_ERRORS hataları toplar. BREAK’in ELSE çalıştırmaması, owner scope’un join sorumluluğunu kaldırmaz.

Scope kimliği denetimi yalnız sayısal `scope_id` eşitliğiyle bitmez: alt kapsamda oluşan görevün üst kapsama taşınması, açık sahiplik devri, dönen closure ve collection içinde saklama birlikte incelenir. Enclosing owner zinciri/lifetime ilişkisi gerekir. Qwen’in “id farklıysa hata” önerisi gerekli analiz yönünü gösterir, tek başına bütün geçerli programları doğru sınıflandırmaz.

### 8.6 PIPE, kontrat ve TABLE

MP-001 “her şey iç içe” hedefi, uygun scope/type/capability içinde normal uXBasic gövdesinin kullanılabilmesidir. Parser’ın her sözcüğü her yere koşulsuz kabul etmesi değildir. Örneğin task içinde END’in anlamı, RETURN hedefi, saf kontratta I/O ve kaynak ömrü sınırlamaları yine açık kurallardır.

REQUIRES argüman bağlandıktan sonra gövdeden önce; ENSURES başarılı sonuç ve cleanup düzenine göre caller tesliminden önce; INVARIANT tam kurulmuş nesnenin sınırlarında düşünülür. Kısmen kurulmuş nesne üzerinde sanal invariant çağrısı yapılmamalıdır. OLD gerekli alanları yakalar, bütün grafı kendiliğinden deep clone etmez. Kontrat ihlali otomatik transaction rollback değildir.

TABLE şemalı managed veri hedefidir; uxdataframe kütüphanesi atılmaz. FROM kaynağı bir kez alınır, WHERE/SELECT tiplenir. GROUP BY varsa seçilen ham sütun group key olmalı veya aggregate içinde bulunmalıdır; yalnız group key seçmek geçerlidir. `UXB_INVALID_GROUP_BY_PROJECTION` benzeri tanı önerisi bunu somutlaştırır. SUM/AVG boş grup, NONE, integer accumulator taşması ve float işlem sırası ayrıca belirlenir.

Eski örneklerde ORDER BY bulunur; son kullanıcı SORT adını kabul etti. Bu, eski sorgu hedefine bir adlandırma güncellemesidir, sorgu ile yerinde collection sort’un aynı yan etkiye sahip olduğu anlamına gelmez. Hash group/join ve sort maliyeti belleğe sığmıyorsa açık limit/spill politikası gerekir; sessiz kısmi tablo döndürülmez.

## 9. Tek önişlemci ve META sistemi

### 9.1 Önişlemci, metadata ve runtime üç ayrı zaman

Önişlemci kaynak metni derlemeden önce açar: koşullu bölüm, makro, INCLUDE veya varlık bildirimi gibi. Metadata bir tipe, yordam veya düğüme iliştirilmiş bilgidir; gerçek tüketicisi varsa anlam taşır. Runtime ise üretilen program çalışırken gerçekleşir. `REM %%...` yazımının yorum satırına benzemesi bu zamanları birleştirmez.

META hedefi bu araçları tek, fazı belirli derleme zamanı arayüzünde toplar. Kullanıcının asıl ihtiyacı compiler’ın kendisi için de tablo, wrapper, test ve belge üretebilmesidir. Sınırsız herhangi Python/SHELL kodunu kaynak dosyasından çalıştırmak veya compiler’ın belleğini doğrudan değiştirmek bu ihtiyacın zorunlu karşılığı değildir.

### 9.2 PP A/B konusunda son karar ve gerçekleşen kısım

20 Ekim’in son kararı, `%%PP A/B`, `--pp`, `--preprocessor` seçicilerini uyumluluk/no-op bırakmadan kaldırmaktır. Önceki no-op geçiş fikri iptal edilmiştir. 21 Ekim plan kaydı bunun uygulandığını, beş mükerrer ham blok tarayıcısının ortak tablo tarayıcısına taşındığını ve kapalı IF bölümlerinin yan etkisiz tüketildiğini bildirir.

Bu kısmı hâlâ baştan yapılacak iş gibi anlatmak yanlış olur. Fakat “tek PP” demek mevcut124 başlığın bütün vaatlerinin tamamlanması veya37 yeni META komutunun uygulanması değildir. Browser bundle ad/sürümünün gerçek manifestte görünmemesi gibi tüketici açıkları aynı kayıt içinde bulunmuştur.

Tarihsel sayım125’ti; kaldırılan PP başlığından sonra mevcut raw komut hedefi124’tür. Bu yüzden “125 komutun tamamı çalışıyor” cümlesi hem sayı hem uygulama anlamında hatalıdır. Tam ad listesi §18’de korunmuştur.

### 9.3 Tek komut kaydı ve MetaSession

HEDEF ortak registry her komut için kimlik, ad/alias, argüman şeması, geçerli faz, etki türü, gerekli capability, sonuç tipi, source-origin ve doğrulama kuralı taşımalıdır. `%%DEFINE` ile açık META bağlamında karşılığı aynı işleyiciyi kullanır. İkinci bir IF, FOREACH veya TEMPLATE motoru yazılmaz.

MetaSession bir derleme oturumunun makro kapsamını, tipli değişkenlerini, target’ını, phase’ini, registry sürümünü, kaynak köklerini, bütçelerini ve bağımlılıklarını tutar. Başka derlemenin global değişkenleri bu oturuma sızmaz. Paralel iki modülün META çalışması birbirinin OUTDIR veya ENV sonucunu değiştirememelidir.

`PP_RUN` hedefte yalnız bir metin döndürmez. Expanded source, üretilen source unit’ler, manifest, asset’ler, diagnostics ve origin/dependency bilgisi içeren tipli PPResult gerekir. İkinci kez preprocessing yapılıp etkilerin iki kez uygulanması engellenir. Kaldırılmış PP komutu PP_RUN içinden arka kapıyla tekrar çalıştırılmaz.

### 9.4 Fazlar ve yetkileri

| Faz | Görebildiği temel bilgi | Sınır |
|---|---|---|
| CONFIG | Hedef, profil, yapılandırma, izinli girdiler | Henüz AST/type bilgisi yok |
| PRE | Token/kaynak açılımı ve bağımlılıklar | Sonraki semantic bilgiyi var sayamaz |
| AST | Parse edilmiş düğüm yapısı | Her adın tipi çözülmüş sayılmaz |
| AST_TYPED | Çözülmüş tip/sembol/layout | Geçiş sonrası invalidation gerekir |
| MIR | Tipli/denetlenmiş IR görünümü | Keyfî CFG/ABI bozma yok |
| POST | Artifact/manifest/rapor | Kaynak semantiğini gizlice değiştiremez |

Bir ATTR yalnız isim olarak parser’a eklenince özellik tamamlanmaz. Örneğin serializer alanı gerçekten okunup çıktı üretmelidir. MIR policy adı da hedefte uygulanmıyorsa açık tanı vermelidir. Bilinmeyen aktif META adı veya yanlış faz sessiz yorum/başarı olarak geçmemelidir. Öte yandan sıradan REM metni META bloğu dışındayken eski yorum davranışını korumalı; bir STRING içindeki `%%` yürütülmemelidir.

### 9.5 Kaynak ve artifact üretimi

`EMIT_SOURCE`, `EMIT_UNIT`, `EMIT_ARTIFACT`, GENERATE/DERIVE hedefi kontrollü üretimdir. Üretilen kaynak normal lexer/parser/semantic hattından geçer. Üretici “ben bunu ürettim” diye tür/hata denetimini atlayamaz. GeneratedUnit kaynak kimliği, origin zinciri ve hangi derleme turuna katılacağını taşır.

CURRENT turda üretimle NEXT_BUILD için çıktı farklıdır. Kaynak üretimi tekrar generator çalıştırıyorsa cycle, derinlik, toplam adım, üretilen byte ve tur sayısı bütçeleri gerekir. Hata olduğunda yarım artifact son çıktı diye yayımlanmaz. Kullanıcı dosyası üzerine yazma ve output-root dışına çıkma açık capability/host build-driver kuralına bağlı olmalıdır.

**Tasarım örneği, çalışır kamu syntax’ı ilanı değil:** “Bir LIBTYPE descriptor’ından target wrapper’ları ve ayrı test iskeleti üret.” Girdi descriptor hash’i ve şema sürümüdür; çıktı normal kaynak unit’leri, manifest ve origin’dir. Test bekleneni yalnız generator’ın kendi hesabından kopyalanırsa aynı yanlışlık kendini doğrulayabilir; bağımsız oracle gerekir.

### 9.6 AST/MIR sorgu ve transaction

QUERY snapshot üzerinden tipli seçim yapmalıdır. Node referansı yalnız array index değil, snapshot/revision kimliğiyle doğrulanır. Bir pass düğüm ekledikten sonra eski index’in hâlâ aynı düğüm olduğu sanılmamalıdır.

Planlanan sıra: **STAGE → CHECK → COMMIT**. AST/MIR patch önce geçici transaction’da hazırlanır. Tip, scope, CFG, dominance, ABI, ownership ve target verifier’ları geçmeden commit edilmez. Hata halinde eski snapshot değişmez. Birden çok patch aynı düğüm/alanı değiştiriyorsa conflict görünür olur.

REGISTER_PASS / RUN_PASS için reads, writes, requires, invalidates bilgisi gerekir. Bir tip değişince layout/overload/ownership cache’leri geçersiz olmalıdır. Sadece AST metnini değiştirip MIR cache’ini aynı bırakmak sessiz yanlış üretime yol açar. Cache key compiler sürümü, target/ABI, profil, tüm input/dependency hash’leri, izinli ENV ve registry sürümünü içermelidir.

Dil davranışını değiştiren kaynak/AST dönüşümü bütün motorların önünde uygulanmalıdır. Yalnız MIR backend’ine yapılan değişikliği AST yorumlayıcının da uygulamış olduğu varsayılamaz. MIR optimizasyonu ise ya anlam korumalıdır ya da açık target lowering olarak tanımlanmalıdır.

### 9.7 Kontrol, karşılaştırma ve compiler patch hedefi

REGISTER_CHECK / RUN_CHECK / COMPARE_TARGETS gerçek çıktı, hata, yan etki ve cleanup ölçebilmelidir. Yalnız emitter’ın dosya yazması veya verifier’ın kabul etmesi programın çalıştığını göstermez. SKIPPED, timeout ve beklenen ret normal özellik başarısı diye sayılmaz.

PROPOSE_PATCH compiler kaynakları için incelenebilir öneri üretir; otomatik kendini değiştiren ve hatasını kendi onaylayan düzen hedef değildir. BOOTSTRAP_CHECK ayrı compiler adayları, tam/normalize artifact hash’leri ve davranış karşılaştırmasıyla yapılır. Karşılaştırma normalizasyonu ABI, opcode veya çalışma farkını gizlememelidir.

Planlanan `uxb meta list/describe/explain/trace/graph/preview/check` arayüzü doküman/IDE hedefidir; bugünkü CLI’da çalışır komut diye sunulmaz. Public alt çizgi yasağının kapsamı netleşmeden37 tarihsel ad sessizce yeni adlara çevrilmeyecek; internal command_id ile kamu adı ayrılacaktır.

### 9.8 META imalat sırası ve gerçek durum

| Milestone | İş | 9 Kasım derlemesindeki durum |
|---|---|---|
| M0 |124 başlığın argüman/faz/etki ve pozitif oracle matrisi | Açık; tanınma sayısı tek başına yeterli değil |
| M1 | Tek selector/handler ve ortak görünüm | PP seçicileri kaldırıldı; bütün etkiler açık |
| M2 | MetaSession, PP_RUN, modül/scope | Tasarım |
| M3 | Tipli AST/MIR sorguları | Tasarım |
| M4 | Kontrollü source/unit/artifact üretim | Tasarım/ayrı mevcut parçalar |
| M5 | Dependency/cache/origin | Tam birleşik sistem açık |
| M6 | Transaction ve pass altyapısı | Tasarım |
| M7 | Gerçek check/target compare | Tasarım; mevcut test araçlarıyla bağ gerekir |
| M8 | Patch/bootstrap | İleri hedef |
| M9 | Serializer/FFI/domain tüketicileri | Tüketici başına kanıt gerekir |
| M10 | CLI/IDE/help/kılavuz | Hedef yüzey, tamamlanmış değil |

37 yeni katalog girdisinin `implementation_ref` alanı null ve durumu PLAN-NOT-IMPLEMENTED’dır. Bu açık bilgiyi silmek yerine belgeye aynen taşıyoruz. Buna rağmen hedef silinmiyor: S030 ve ortak köklerin sırası içinde somut, doğrulanabilir dilimler hâlinde uygulanacaktır.

## 10. Terminal, COLOR, PALETTE, PAL ve diğer ihtiyaçlar

### 10.1 Üç renk kavramı birbirinden ayrılmalı

| Kavram | İşlev | Diğerinden farkı |
|---|---|---|
| Konsol COLOR | Bundan sonraki yazının foreground/background seçimi | Palette tablosunu tanımlamaz |
| PALETTE/PAL hedefi | İndeks→RGB tablosunu değiştirme/okuma | Host renk yeteneğine bağlanmalı |
| Grafik kütüphane COLOR/RGBA | Pixel/çizim rengi, packed U32 veya kütüphane tipi | Terminal indeks numarası değildir |

`COLOR 2,4` konsoldaki iki renk seçimini anlatır. `ColorRGBA(2,4,0,255)` ise grafik kütüphanesinde başka bir değerdir. Aynı kelimeye yakın adlar olması bütün API’leri aynı belleğe veya aynı sınıra bağlamaz. TYPE/LIBTYPE COLOR tasarımı da yalnız bu iki eski mekanizmanın adı değiştirilerek uygulanamaz.

### 10.2 Bugün kaynakta bulunan çekirdek terminal yüzeyi

Parser’ın `parser_stmt_io.fbs` ve statement registry dosyalarında PRINT/INPUT, LOCATE, COLOR, CLS yolları vardır. Builtin registry INPUT, INKEY, CSRLIN ve POS girdilerini taşır. Native runtime ve yorumlayıcı konsol durumu ayrıca bulunur. Bu, bütün host’larda kusursuz fiziksel terminal davranışı kanıtı değildir.

```basic
' MEVCUT çekirdek yazımlar
CLS
COLOR 2, 4
LOCATE 3, 10
PRINT "uXBasic"
COLOR 7, 0
```

Bu programda LOCATE’ın sırası satır,sütundur. Host’un gerçek renk yeteneği ve stdout yönlendirmesi ayrıca değerlendirilir. Bir test yalnız çıktıyı yakalayıp “uXBasic” gördüyse renk/konumun doğru olduğunu ayrıca kanıtlamaz. Native console attribute, sanal olay izi ve browser görünümü ayrı gözlemlerdir.

PRINT `;` ile devam ettirme, satır sonu ve çıktı yönlendirme kuralı imleçle tutarlı olmalıdır. PRINT # bir dosya çıktısıdır; ekran imlecini hareket ettirmemelidir. Parser’da ayrı PRINT_FILE sözcüğü bulunmaması dosya yazmanın yokluğu değildir: mevcut yollardan biri PRINT_STMT ve FILE op üzerinden çözülür.

### 10.3 CSRLIN/POS: en önemli eski düzeltme

28 Ekim yerel karar kaydında kullanıcı **“Güncel konumu uygula”** seçti: PRINT, LOCATE, CLS ve yazdırma bölgelerini hesaba katan **1’den başlayan** satır/sütun. Son LOCATE değerini saklayıp her sorguda onu döndürmek yetersizdir.

Bir örnekle: LOCATE3,10 sonrası sütun10’dur. Beş karakter sonuna satır sonu koymadan yazılırsa mantıksal sütun15 olmalıdır. Satır sonu yazılırsa sonraki satırın başlangıcı görülmelidir. CR, LF, CRLF, TAB, BS ve NUL davranışı tanımlanmalıdır; aynı CRLF iki satır sayılmamalıdır.

Tarihsel compiler31/runtime6 kaydında35/35 imleç kontrolü ve6/6 satır içi sorgu kabulü vardır. Bu kayıt bu tur tekrar koşulmadı; bazı eski `reports/workspace_maintenance` dosyaları artık eski yollarında bulunamadığı için ölçümün kaynağı koordinasyon/günlük kaydı olarak belirtilir.

Mantıksal sütun ile ekrandaki fiziksel hücre genişliği aynı değildir. Unicode birleşen işaret, geniş CJK karakter, terminal satır sarma, haricî DLL’in doğrudan stdout yazması veya ANSI cursor escape’leri mantıksal sayaçtan ayrılabilir. Mevcut code-point temelli takibin bu fiziksel olayların hepsini çözdüğü söylenmez. Hedef sözleşmede logical/physical capability ayrımı açık tutulmalıdır.

S-717 gibi test koşucusu hataları da önemlidir: text-mode CRLF normalizasyonu gerçek byte farkını gizleyebilir. Terminal testi gerektiğinde ham byte yakalamalı; çıktı normalizasyonu yanlış cursor hesabını düzeltmiş gibi göstermemelidir.

### 10.4 Özgün PALETTE/PAL yamasındaki tasarım

Downloads’taki **uXBasic_Yama_Paketi_2_Palet_ve_QB7_VB_Karsilastirmali_Katalog.md** eski 27 Ekim snapshot’ına göre hazırlanmış öneri/yama metnidir. Katman A derleyici değişikliği, Katman B önişlemci makrolarıdır. Belgedeki “yama sonrası” örnekler uygulanmış canlı kaynak sanılmamalıdır.

Önerilen yüzeyler:

```basic
' HEDEF / tarihsel terminal paketi
PALETTE 1, 255, 0, 0
PALETTE 2, 65280
PALETTE USING renkler
PRINT PAL(1)
PRINT RGB(255, 0, 0)
PRINT QBCOLOR(6)
```

İlk biçim index,r,g,b; ikinci biçim index,packedRGB’dir. PALETTE USING eski pakette makro uyarlaması olarak sunulmuştu; gerçek dil komutu ve bütün hedef implementasyonu otomatik var değildir. PAL(index) okuma yüzeyidir. RGB paket üretir; QBCOLOR klasik 16 renk paletinden RGB değeri verir.

Eski paketleme `r + g*256 + b*65536`, yani düşük byte kırmızıdır. Örnek RGB(255,0,0)=255, RGB(0,255,0)=65280. QBCOLOR6 kahverengi (170,85,0) seçer. Bu, grafik kütüphanesinin `GetColor(0xRRGGBBAA)` giriş sözleşmesiyle aynı değildir; iç packedU32 düzeninin farklı olması normaldir ama açık adapter gerekir.

Tarihsel öneride 256 giriş: 0–15 EGA, 16–231 renk küpü,232–255 gri basamaklar vardır. Bu 256 RGB tablo en az 768 byte ham renk payload’ıdır; I32 girişli temsil 1024 byte olur; host ve metadata ekleri ayrıdır. Bunlar seçilecek temsile göre formüldür, bugünkü runtime’da böyle allocation yapıldığı ölçümü değildir.

### 10.5 Eski palet yamalarının eleştirel düzeltmesi

Eski yama bazı RGB kanallarını0..255’e clamp ediyor, QBCOLOR indeksini maskeleyebiliyor. Son BSS U019 ise sınır dışı indeks/kanalda açık tanı ve gerçek host etkisi istiyor. Yeni birleşimde “sessiz hata yok” ilkesi esas alınmalı; wrapping/clamp özellikle istenecekse ayrı ad/politika ve belgeli davranış olmalı. Eski kod bloğu körlemesine yapıştırılmamalıdır.

Eski animasyon örneğinde `170-t` için t 210’a çıkabilir; kanal negatif olur. Böyle bir programı yeni range-error standardında başarılı palet demosu diye kullanmak yanlış olur. Düzeltme yalnız compiler’da değildir; fixture verisi de geçerli aralıkta olmalıdır.

**HEDEF, sınırlar korunmuş örnek:**

```basic
DIM adim AS I32
DIM t AS I32
FOR adim = 0 TO 5
    t = adim * 42
    PALETTE 1, t, 0, 255 - t
    COLOR 1, 0
    LOCATE 3, 10
    PRINT "PRIZMA"
NEXT adim
```

Bu örnekte t 0..210, son kanal 255..45’tir. Beklenen her adımda giriş 1’in değişmesidir. Ama daha önce çizilmiş hücreler de yeniden boyanacak mı, yalnız sonraki PRINT mi yeni rengi kullanacak? Gerçek palette-index framebuffer ile anlık RGB terminal escape aynı davranmaz. BSS’nin host sözleşmesi bunu açıkça ayırmalıdır; bütün terminallerde geçmiş hücreleri sihirli değiştirme vaadi verilemez.

### 10.6 Canlı kaynakta PALETTE/PAL ne durumda?

Bu derlemede `src`, `native`, `include`, `libsx` altında PALETTE/PAL adlarıyla çekirdek uygulama zinciri bulunmadı. Eski yama metni ve BSS U019 hedefi var; **bugünkü bütün motorlarda çalışıyor denemez**. Aynı adın farklı dosyada saklı olup olmadığını araştırmak gerekir, fakat renk kütüphanesindeki genel packedcolor işlemi PALETTE komutunun alternatif implementasyonu sayılmaz.

U019 kabulü yalnız tabloyu okumak değildir: giriş0’ın sadece o girişi değiştirmesi, indeks255 sınırı, yanlış indeks/kanalın tanısı, renk seçiminin gerçek çıktıya bağlanması, desteksiz host’un açık raporu, reset/restore ve görev/console context ömrü gerekir. Her PRINT’te bütün tablo kopyalanmaz. Host değişikliği başarısızsa durumun yarısı güncellenip başarı verilmez.

WASM’daki eski COLOR unbound gözlemi veya PALETTE için parser hatası tarihli probdur; yeni bir host provider yazılmadan “WASM destekli” diye registry’ye ALL eklemek yeterli değildir. Native de virtual-console kaydı tutmakla fiziksel palet etkisini aynı başarı türünde birleştirmemelidir.

### 10.7 ANSI makroları gerçek PALETTE değildir

Eski Katman B’de QCLR, QCBG, QRGB, QCSR/QPOS, QSLEEP, QSWAP, QDATA/QREAD ve benzeri yardımcı fikirler vardır. Makro normal kaynak üretir; mevcut compiler’ın kurallarını atlayamaz. Örneğin ANSI renk escape’i yazdırabilir ama 256 girişli ortak runtime tablosu, PAL okuması ve bütün host eşliği kendiliğinden oluşmaz.

QSLEEP’in TIMER üzerinde busy-wait döngüsü olması gerçek OS sleep ile aynı CPU tüketimi değildir. QCSR yalnız son bilinen konumu saklıyorsa güncel CSRLIN/POS standardını karşılamaz. QDATA/QREAD makrosu da etiketli modül veri akışı ve range/type tanılarını kendiliğinden sağlamaz. Geçici yardımcılar adlarıyla ve sınırlarıyla korunur; kalıcı dil özelliğinin tamamlandığına kanıt sayılmaz.

### 10.8 uxterminal kütüphanesi gerçekten neler içeriyor?

`libsx/uxterminal/uxterminal.bas` FFI facade’ı ve `runtime_ext/uxterminal/uxterminal.c` Windows uygulaması bulunuyor. Ana işlevler:

| Aile | API |
|---|---|
| Kurulum/temizlik | Version, EnableAnsi, Clear |
| İmleç | HideCursor, ShowCursor |
| Kamera | SetScroll |
| Çizim | DrawText, DrawSprite, DrawCell, DrawHLine, DrawVLine, DrawBox |
| Boyut | GetWidth, GetHeight |
| Klavye | KeyHit, GetKey |
| Basit çarpışma | RectCollision |

**Kütüphane kullanım örneği; bu tur DLL yürütme testi yapılmadı:**

```basic
INCLUDE "include/modules/uxterminal.uxmh"
uxterminal.EnableAnsi()
uxterminal.Clear()
uxterminal.HideCursor()
uxterminal.SetScroll(0, 0)
uxterminal.DrawText(2, 1, 15, 0, "Skor: 100")
uxterminal.DrawBox(1, 0, 24, 5, 15, 0)
uxterminal.ShowCursor()
```

Canlı C gövdesi Win32 stdout’a ANSI escape yazar; world koordinatından scroll’u çıkarır ve terminal1-based koordinata çevirir. fg/bg `&255` ile maskelenir; bu, yeni PALETTE range-error politikasının aynısı değildir. GetKey extended tuşu 1000+scan byte biçimine çevirir; çekirdek INKEY ile aynı sözleşme olduğu varsayılmaz.

DrawSprite satır başına 2048 byte buffer kullanıp uzun satırı keser; DrawHLine 4096 byte buffer sınırına keser. Bu kaynak bulguları sessiz kesme politikasının yeniden ele alınmasını gerektirir. Win32/global scroll durumu görev başına konsol izolasyonu sağlamaz. WriteFile sonuç hatasının kullanıcıya taşınması, çok byte Unicode hücresi ve DLL yaşamı ayrıca incelenmelidir. Kaynak gövdesi var; Linux/JS/WASM eşliği veya yüklenen DLL sürümünün doğruluğu bu okumadan çıkmaz.

### 10.9 Terminalin tamamlanması için kalan aileler

| İhtiyaç | Eski belgede geçen araçlar | Birleşik yaklaşım |
|---|---|---|
| Gerçek bekleme | SLEEP, TIMER, QSLEEP | Birim,0/negatif,iptal,CPU ve monotonic saat açık |
| Yazdırma bölgesi | VIEW PRINT, WIDTH, ekran/page işlemleri | Host capability; mantıksal cursor ile tutarlı |
| Biçimli çıktı | FORMAT, PRINT USING, TAB, SPC | Locale/desen/Unicode/hata; USING namespace deyimiyle karıştırılmaz |
| Ses | BEEP, SOUND, PLAY | BEEP terminal BEL’i olabilir; SOUND/provider ayrı; PLAY mini dil ileri öneri |
| Klavye | INKEY, KeyHit/GetKey, olaylar | Blocking/nonblocking, extended/Unicode, görev ve iptal sözleşmesi |
| Takvim | DATE, TIME, NOW, DateSerial/Value, Year/Month/Day/Hour/Minute/Second/Weekday | TIMER’dan farklı; timezone/format/clock etkisi açık |
| Dosya | FREEFILE, LOC/SEEK sorgu, EOF/LOF, PRINT#/INPUT# | I32 handle kimliği, resource ömrü ve hata |
| Ortam/CLI | ENVIRON, COMMAND, cwd/args | Host/capability, encoding ve veri gizliliği |
| Dosya sistemi | KILL/NAME/MKDIR/RMDIR/CHDIR/FILES/FileCopy fikirleri | Kütüphane/runtime hizmeti; SHELL metniyle geçici taklit eşdeğer değil |
| Metin | INSTRREV, SPLIT/JOIN, MID atama, SWAP | Mevcut kütüphane yolları aranır; yeni builtin şart değil |
| Grafik | SCREEN/PSET/PRESET/LINE/CIRCLE/PAINT/DRAW/POINT/WINDOW/VIEW/PCOPY/GET/PUT | Konsol çekirdeğine yığmak yerine yüzey/provider kütüphanesi |

Bunlar eski terminal karşılaştırmasında öneri olarak bulunan ihtiyaçlardır; tamamı doğrudan son kullanıcı tarafından tek tek onaylanmış yeni dil komutları değildir. Eski IIf önerisi de güncel uXBasic IFF/koşullu ifade ve kısa devre kurallarıyla karşılaştırılmadan kopyalanmamalıdır. Başka dildeki eager IIf’in iki dalını çalıştırması gizli yan etki yaratabilir.

ON ERROR GOTO’yu mevcut TRY/CATCH’in yanına ikinci hata sistemi diye ekleme önerilmemişti. ON TIMER/ON KEY ihtiyaçları mevcut EVENT modeliyle karşılanabilir. WITH ve CURRENCY için eski değerlendirmeler ayrı öneridir; BIGD’nin sabit ölçekli Currency olduğu kanıtlanmamıştır. Eski “VARIANT eklenmesin” yorumu son ANY/VARIANT birleşimi kararının yerine geçmez.

### 10.10 SLEEP’in kabulü niçin ayrı bir iştir?

Eski pakette SLEEP saniye yönünde yazılmıştı; FreeBASIC veya host API’sinin milisaniye beklemesi otomatik aynı anlam değildir. SLEEP 0’ın yield mi, tuş bekleme mi, hemen dönme mi olduğu belirlenmelidir; başka BASIC’in davranışı kendiliğinden taşınmaz. Negatif, NaN, çok büyük süre ve float dönüşümü de açık olmalıdır.

Gerçek OS wait CPU’yu boşaltır; busy-wait ise çekirdeği meşgul eder. Task cancel sırasında bekleyen görevin FINALLY’si ve kaynak cleanup’ı yürümelidir. JS event loop ve tarayıcı ana thread’inde senkron bekleme farklı yetenek ister; WASM host import’u yoksa açık tanı gerekir. Bu yüzden “TIMER döngüsü yazdık, SLEEP tamam” yeterli değildir. Genel S030 kapanmadan unutulmayacak eski alt kuyrukta SLEEP → DATA/READ/RESTORE → PALETTE/PAL sırası korunur.

## 11. DATA, READ, RESTORE ve veri sabitleri

### 11.1 Etiketli program içi veri

**KARAR/HEDEF:** DATA yalnız modül düzeyindeki sabit veri tablosudur. Bütün DATA öğeleri kaynak sırasıyla tek akış oluşturur. Etiket bir bölümün sonu değil, giriş noktasıdır. RESTORE etiketsiz başa; etiketliyse etiketten sonraki ilk veri öğesine gider. Bilinmeyen veya verisiz etiket derleme hatasıdır.

```basic
' HEDEF: 15 Ekim sözleşmesinin örneği
Baslangic:
DATA 10, 20
Sonraki:
DATA 30

DIM a AS I32
DIM b AS I32
DIM c AS I32
RESTORE Baslangic
READ a, b, c
PRINT a; ","; b; ","; c
' 10,20,30: ikinci etikete gelince okuma durmaz
RESTORE Sonraki
READ a
' a=30
```

READ hedefi basit değişken, dizi elemanı veya alan olabilir. Her hedef için bir öğe tüketilir. Veri biterse `UXB_DATA_EXHAUSTED`, tür uyuşmazsa `UXB_DATA_TYPE_MISMATCH`, aralık dışıysa `UXB_DATA_RANGE` hedef tanıları gerekir; boş/0 değeriyle devam edilmez. Birden fazla hedefte ortadaki hata sonrası pointer/hedeflerin kısmi değişim standardı ayrıca tutarlı olmalıdır.

### 11.2 DATA dönüşümü genel cast’ten daha katı

| Veri | Hedef | Hedef davranış |
|---|---|---|
| Integer | Integer | Aralık uygunsa; sessiz wrapping yok |
| Integer/float | Float | Tip standardına uygun |
| Float | Integer | Ret; örtük kesme yok |
| STRING | STRING | Tipli copy/owner |
| STRING | Numeric/BOOLEAN | Ret; gizli VAL yok |
| Numeric | STRING | Ret; gizli STR yok |
| TRUE/FALSE | BOOLEAN/integer | -1/0 standardı |

Bu tablo I8(255)’in mevcut wrapping davranışıyla çelişki değildir: biri açık numeric cast, öteki sabit veri yüklemesidir. Sözleşmeleri ayrı tutulur. DATA sabitleri module başına bir kez; okuma konumu O(1) durumdur. STRING READ kopyasının yaşamı mevcut sahipliğe bağlanır.

DATA/read/restore adında mevcut değişken, parametre ve metotlar korunmalıdır. Bağlama duyarlı deyim başı çözümlemesi gerekir; her konumda rezervasyon eski API’leri kırabilir. INCLUDE sonrası sıra, modüller arası etiket sınırı ve task pointer paylaşımı açıktır. Eski D10 görevde READ/RESTORE’yu ilk aşamada reddeder; bütün görev yüzeyinin nihai açık olması ilkesiyle ilişkisi future task-local cursor tasarımıyla çözülmeli, bu geçici kısıt unutulup kalıcı dil sınırı yapılmamalıdır.

### 11.3 Python benzeri ayraçlar

HEDEF, hedef tip bilindiğinde farklı ayraçlarla ARRAY/LIST/DICT/SET verisi kurabilmektir. İç içe öğede `[]` liste, `{k:v}` sözlük, `{a,b}` küme, `{}` boş sözlük yönü taşır. `()` tuple yüzeyidir; tek `(5)` ifade, `(5,)` tek öğeli seri ayrımı gerektirir. TUPLE altyapısı yoksa tuple yazımı açık ret vermelidir.

```basic
' HEDEF: bugünkü tam parser desteği iddiası değil
DIM sayilar AS LIST = [10, 20, 30]
DIM adlar AS DICT = {"bir": 1, "iki": 2}
DIM tekiller AS SET = {1, 1, 2}
```

Öğeler soldan sağa bir kez hesaplanır. Yeni collection önce geçici owner’da kurulur; bütün öğeler başarılı olunca hedefe atanır. Ortada hata varsa geçiciler bırakılır ve hedefin önceki değeri korunur; kaynak ifadelerin dış yan etkilerinin transaction gibi geri alınması vaat edilmez.

Sabit duplicate DICT key derleme hatası, dinamik duplicate için açık runtime hata önerisi vardır; SET tekrarları birleşir. Çok boyutlu array shape/eleman sayısı ve son indisin en hızlı ilerlemesi açık olmalıdır. `DIM a(2) AS I32=7` gibi scalar initializer’ın motorlara göre ilk öğe/yok sayma davranışı kusurdur; otomatik yeni “hepsini doldur” standardı icat edilmez. Ayraç içinde newline desteği hedefte olmalıdır; yalnız `_` ile devamı bütün literal tasarımı tamamlamaz.

## 12. AST-x64, MIR ve bütün motorlara uygulama

### 12.1 AST-x64 eleştirisinin haklı tarafı

Son ekli eleştiri, string tabanlı node/op/type kontrollerini, codegen içine dağılmış semantik kapıları ve global son-düğüm durumunu işaret ediyor. Bunlar gerçek bakım riskleridir. Numeric node/op/type kimlikleri, merkezî tablolar ve context içinde taşınan tanı durumu uzun vadede daha tutarlı olabilir. Kullanıcının AST-x64’ü hemen emekli etmek yerine düzenleme isteği korunmalıdır.

Fakat ekin bazı cümleleri kanıtı aşıyor. UCase/Trim kullanımından ölçmeden “dramatik performans kaybı” sonucu çıkmaz. `firstChild/nextSibling` taraması AST sözleşmesi doğrudan TYPE_REF çocuğu garanti ediyorsa doğru olabilir; rastgele recursive arama yapmak başka alt bildirimin tipini bulup daha yanlış sonuç verebilir. Önce gerçek parser şekli ve symbol/type binding incelenmelidir.

Desteksiz yapıyı açık tanıyla reddeden gate de tek başına kötü değildir; sessiz bozuk binary üretmekten korur. Sorun, bu retin kalıcı tamamlanmış özellik gibi yazılması ve doğru destek geliştirilmemesidir. S159L/S160L gibi ret testinin geçmesi “özellik çalışıyor” sayılmaz.

### 12.2 Include ve global konusundaki ayrım

FreeBASIC’te dosya sonundaki implementation include, önceki declare/type bağımlılığı nedeniyle bilinçli olabilir. Bütün include’ları başa taşımak otomatik mimari iyileştirme değildir. Döngüsel bağımlılık ve prototype düzeni incelenmelidir.

`gX64LastEmitNode` gibi global değişken, aynı process içindeki paralel/reentrant derlemeyi zorlaştırır; bu, ayrı compiler process’leriyle paralel derlemenin imkânsız olduğu anlamına gelmez. Context’e taşımak doğru adaydır; yalnız bu değişkeni taşımak diğer bütün global compiler state’ini thread-safe yapmaz.

### 12.3 Önerilen refaktörün güvenli sınırları

1. Node/op/type/service için tek kimlik/şema tablosu ve eski metin→kimlik doğrulamalı adapter kurulur.
2. Semantic kararlar ortak frontend’de; hedef capability doğrulaması emission öncesinde; emitter yalnız doğrulanmış yapıyı üretir.
3. Codegen context kaynak düğümü, target ABI, frame cleanup ve tanı bağlamını taşır; başka yordam globali yanlışlıkla değiştirmez.
4. AST ve MIR kimliklerinin aynı integer olması zorunlu değildir. Aynı anlama ait ortak metadata şeması olabilir; iki temsilin farklı yapıları zorla tek enum’a sıkıştırılmaz.
5. JSON/debug/help çıktısı sabit adları ve sürümlü kimlikleri kullanır; internal enum sırası dış ABI diye yayımlanmaz.
6. Bölüm bölüm geçilir: mevcut normal ve olumsuz programların çıktısı, hata konumu, owner ve assembly farkı ölçülür.

Bu refaktör yeni değer-WHILE ve parse sistemini yazmayı kolaylaştırabilir; fakat S030 sızıntısının kendisini yalnız string karşılaştırmasını enum’a çevirerek çözmez. Kaynak ediniminden bütün çıkışlara ulaşan ownership/cleanup grafiği gerekir. Yeni özellik eklemeden önce uygun ortak yardımcıları merkezîleştirmek, tüm eski backend’i tek seferde yıkmaktan daha ölçülebilir bir yoldur.

### 12.4 MIR birleşmesinde yapılmış ve yapılmamış olan

21 Ekim’de doğrulanmış canonical örneğin JSON ve yorumlayıcıda paylaşılması kabul edilmişti. 22 Ekim ASSIGN/INCDEC diliminde tek lvalue ve ortak CAST kullanıldı. Bunlar gerçek yapısal kazanımlardır. Semantic MIR, canonical görünüm, importer/exporter ve bütün backend veri yapılarının tek sisteme tamamen geçtiği iddia edilmez; M2/M3 açık kalmıştır.

Birleşim sırasında source-origin, exception edge, owned/borrowed bilgisi, task scope, ABI ve layout kaybolmamalıdır. “Tek IR olsun” diye yalnız opcode listesini tutup yan metadata’yı atmak S030 ve META’yı zayıflatır. Her üretim hedefi aynı doğrulanmış sözleşmeden beslenmeli; eski AST yolu da aynı type/capability kararlarını kullanmalıdır.

### 12.5 Tanı ve JSON sözleşmesi

Hata yalnız insan metni değildir: kararlı kod/sınıf, kaynak dosya/unit, satır/sütun, faz, target, ilgili sembol ve mümkünse origin zinciri gerekir. Runtime ERROR ile compile diagnostic aynı nesne olmak zorunda değil; aralarında anlamlı eşleme gerekir. Host hata kodu yardımcı bağlamdır; ortak UXB hata sınıfının yerine geçmez.

WASM trap, JS exception veya native sentinel aynı hatayı farklı biçimde saklamamalıdır. Cast range ihlali ortak kodla görünmeli; desteksiz provider derleme/bağlama kapısında bildirilmeli; hataJSON’u programın stdout verisini bozmadan raporlanmalıdır. Parser’ın yanlış sözdizimini kabul edip backend’de “bilinmeyen operand” vermesi geç tanıdır; uygun ortak katmanda erkene alınmalıdır.

Özellikle `DIM a(CINT("3"))` gibi muaf bağlamların kapatılması, bütün ifade yüzeyinin denetlenmesi gerektiğini gösterdi. CONST, arraybound/index, default parametre, dönüş, IF/IFF, looplimit, kontrat, META argümanı ve literal öğesi ayrı kontrol istisnalarına dönüşmemelidir.

### 12.6 Unutulmayacak eski hedefler: CALL(API), regex ve ham bellek

Kullanıcının önceki itirazı haklıydı: yalnız yeni döngüleri anlatan bir özet, CALL(API), regex/metin yardımcıları, bilimsel tipler ve eski META’yı kaybettiriyordu. BSS bu kapsamı açıkça korur. Burada da bunlar “önemsiz eski ayrıntı” sayılmıyor.

CALL(API/DLL) için sonuç/argüman tipi, çağrı kuralı, argüman sayısı, nullability, buffer uzunluğu/stride, sahiplik, callback ve thread-affinity birlikte bilinmelidir. Eski ABI10 imzası v1 olarak izlenir. Dönüş STRPTR ise yönetilen STRING adaptörüyle, PTR ise adres taşıyıcıyla ilişkilidir; aynı dönüş değildir. STRING kopyasını kimin bırakacağı ve DLL kapanınca callback/FUNCPTR’nin ne olacağı S030/FFI kapanışına dahildir. Bu belgede eksik kesin imzayı tamamlanmış kod örneği gibi uydurmak yerine sözleşme alanları kaydedildi.

Metin ailesi yalnız REGEXMATCH değildir: arama/konum, düz replace, split/join, starts/ends/contains, tekrar/ters çevirme ve format hedefleri birlikte korunur. Düz metin replace’in desenini gizlice regex yapmak eski programın anlamını değiştirir. Regex offset byte ise LEN/MID indeks birimine adapter gerekir. Zero-length eşleşmede ilerleme, NUL, grup ömrü, hatalı desen konumu ve sınırlı pattern cache açık olmalıdır. Compile’ın legacy 0 dönüşü yeni checked Result/ERROR adaptörüyle karıştırılmamalıdır.

Somut mevcut kütüphane yüzeyi de bulundu: `libsx/uxregex/uxregex.bas` içinde Version, Compile, Free, Match, IsMatch, GroupCount, GroupStart, GroupEnd, GroupText ve ErrorText var. `runtime_ext/uxregex/uxregex.c` sağlayıcısı ayrı dosyadır. Facade’ın gerçek bir satırı şöyledir; bu tur DLL çalıştırma testi yapılmadı:

```basic
RETURN CALL(DLL, "uxregex.dll", "uxregex_compile", PTR, CDECL, "STRPTR,U32", pattern, options)
```

Bu örnek hem CALL(DLL) yüzeyinin eski kapsamda durduğunu hem de regex’in bütün işlevlerinin global builtin olmak zorunda olmadığını gösterir. Compile U64/PTR handle döndürüyor; Free ile yaşamı kapatılıyor. GroupText sonucu STRPTR üzerinden STRING’e uyarlanıyor. Handle ömrü, hata bilgisi ve grup metninin sahipliği gerçek provider kaynak/ABI’sinde doğrulanmalıdır. `uxregex_easy.bas` kopya/facade varlığı ayrı yeni regex motorunun kanıtı değildir.

Eski ham bellek tartışmasında isteğe bağlı sanal alan ile doğrudan raw pointer erişimi ayrılmıştı. Tek bir sabit1MiB alan dilin bütün belleği değildir. PTR, typed pointer ve checked MemoryRef ayrı güvenlik/ABI sözleşmeleridir. Dizinin gerçek veri deposu ile PEEK/POKE/MEMCOPY’nin baktığı ayrı sanal kopya birbirinden koparsa değişiklikler görünmez; S036’nın kökü yalnız eksik bir builtin adı değildir. Yeni iterator ve conversion raw buffer yolları bu eski ayrışmayı yeniden üretmemelidir.

## 13. Gerçekte ne yapıldı, ne açık?

### 13.1 Bu belge turunda yapılan iş

Bu tur öncelikli iş tasarım ve geçmiş birleştirmesidir. Üretim compiler/runtime kaynağı değiştirilmedi, yeni dil tasarımı kullanıcı adına kesinleştirilmedi, eski regresyonlar yeniden çalıştırılmadı. Yerel geçmiş toplayıcısı ve belge/kanıt çıktıları hazırlandı; kaynak/koordinasyon ve tarihli test logları okundu. Aşağıdaki sayılar **önceki tarihli uygulama kanıtlarıdır**.

### 13.2 Dönüşüm ailesi durumu

| Kimlik | Kök neden / değişiklik | Güncel değerlendirme |
|---|---|---|
| DON-01 | CSNG’de F32 yuvarlama eksik | KAPANDI: compiler58 MIR/JS düzeltmesi,6/6 ve float regresyonu |
| DON-02 | MIR BOOLEAN→float +1 üretiyor | KAPANDI: compiler58,-1 standardı,6/6 |
| DON-03 / S738 | FIX ve CINT ailesinde metin/adres karışması | KAPANDI: Claude s738d ortak NOTTEXT; eski 6 Kasım açık satırı tarihsel |
| DON-04 | INT/FIX/CINT/CLNG dönüş genişliği/range | AÇIK; registry I32 ile fiilî taşıyıcı farkı |
| DON-05 | Hayalet VALINT kaydı | AÇIK taşıma işi; yeni hedefte gereksiz, geri eklenmeyecek |
| DON-06 | Negatif radix formatı ve WASM bağları | AÇIK |
| DON-07 | WASM signed/unsigned ve geniş carrier | AÇIK |
| DON-08 | CHR/ASC Unicode/range farkı | AÇIK |
| DON-09 | WASM STR(text) handle yazdırma | AÇIK |
| DON-10 | ANY/VARIANT/OBJECT checked cast ve owner | AÇIK; son ANY birleşimiyle birlikte |
| DON-11 | Library parse/format/buffer/ABI | Kaynak bulguları; DLL kabulü açık |
| S739 | Matematik ailesinde metin argümanı | KAPANDI: Claude s739b NUMONLY ortak kapı |
| S741 | SGN float ifade/F32’de ham bitlerin integer sanılması | KAPANDI: iki native emitter’da float karşılaştırma |
| S740 | Float değerli DIM sınırında altı motor farkı | KARAR BEKLİYOR; kesme önerisi uygulanmış sayılmaz |
| Yeni parse/NONE/NAN/CHECK | Son hedefin bütün katmanlara taşınması | AÇIK; referans dosya varlığı uygulama değil |

### 13.3 Testlerin kimliği ve sayıları

| Tarih/adayı | Kapsam | Kayıtlı sonuç | Ne kanıtlamaz? |
|---|---|---|---|
|6 Kasım compiler58/runtime15 | CSNG,BOOLEAN,numeric,float,VAL |68/68 motor hücresi | Bütün numeric pair/range matrisi |
|6 Kasım compiler58/runtime15 | Snapshot2,CATCH15,cancel/ownership6 |23/23; CATCH içinde 6 beklenen uncaught hata | Genel S030 kapanışı |
| Aynı aday toplamı | Önceki iki satır |91/91:85 normal + 6 beklenen hata |91 ayrı özellik değildir |
| Aynı runtime | Özel exception ABI |7/7 ayrı | Her DLL ABI’sinin doğruluğu |
| compiler58 | CINT/CLNG/CSNG/CDBL text ret |24/24 beklenen ret | Metin dönüşüm özelliğinin çalışması |
|6 Kasım Claude s738d/runtime codex15 | Dönüşüm metin reddi |90/90; VAL18/18; CATCH65/65 | Yeni Tip.Parse/N ailesi |
|8 Kasım Claude s739b/runtime codex15 | Tam model paketleri |4705/4705,72/72 paket | Açık DON testlerini veya S030’un bütün hedeflerini kapsama |
| Aynı s739b | Math text ret / SGN float |102/102 ve36/36 | Bütün NaN/range/yuvarlama ortamı |

`build/claude_reports/s739b_pack.log` sonu bu tur okundu;4705/4705 sonucu8 Kasım koşusudur. Model paketlerinde olmayan `type_conversion_edges`22/30 kaldığı da aynı ortak kayıtta yazıyor. Tam model paketinin temiz olması bütün bilinen sorunların bittiği anlamına gelmez. Önceki compiler57 geniş CATCH64/65 ve MIR `gorev_esz` zaman aşımı eski kanıttır;58’in seçili15hücresiyle “tam 65 tekrar geçti” diye birleştirilmez. Claude’un sonraki65/65 kendi adayının ayrı sonucudur.

### 13.4 Genel S030 neden hâlâ açık?

S030 büyük bir üst iş: kaynakların, görevlerin ve yönetilen değerlerin normal/hata/iptal sırasında doğru ömrü. S728/729/730, S734/735 gibi alt köklerin kapanması bu üst kapsamı azaltır; otomatik bütünü bitirmez. Güncel kayıtlar kaçan/imported MIR yaşamı, CLASS owner/pin/generation, constructor/destructor, FFI, webworker ve S227 gibi kalan kapıları açık tutuyor.

S734’te pending exception snapshot ömrü düzenlendi: aynı owner slot’un tekrar kullanımı, function mark/discard ve task sınırı cleanup. Canlı en eski 512 snapshot’ı rastgele silmek doğru çözüm değildir; hâlâ kullanılan hata bilgisini yok eder. Geçersiz handle/mark veya aşırı nesting açık fatal tanıyla görünmelidir. Compiler58’in özel runtime15 ABI’si gerekir; compiler’ı eski DLL ile eşlemek link/çalışma hatası üretir.

S735 dar iptal/FINALLY kabulünde iptal CATCH’i atlayıp içten dışa FINALLY çalıştırır; FINALLY içindeki helper çağrısı yarıda kesilmez; çıkıştaki kilitler bırakılır. Normal FINALLY bittikten sonra iptal mekanizması hâlâ işler. Bu kabul yeni bir genel GC veya bütün motorlarda bütün task cancellation biçimlerinin tamamlandığı anlamına gelmez.

### 13.5 Sayısal dizi sızıntısı nasıl ortaya çıktı?

Önce STRING tampon sayacıyla ölçüm yapılıyordu. Metin içermeyen numeric dizinin dış bloğu bu sayaçta görünmez. Rutin doğru42döndürebilir; sonuç doğru olsa da her çağrıda 1 KiB blok kalabilir. Bu yüzden yalnız konsol çıktısı sızıntıyı yakalamaz.

Eski compiler51 ölçüm kaydı normal çağrıda201 blok/105728 byte, THROW yolunda100 blok/102400 byte kalan depo bildirdi. Kök, native epilogun dizi release işini STRING hücre sayısına bağlamasıydı: STRING olmayan dizide hücre sayısı 0 olunca dış numeric blok da bırakılmıyordu. İki native codegen epilogunda owned dış blok, string hücresi 0 olsa da mevcut runtime release yoluna bağlandı. Borrowed parametreler bırakılmadı. Compiler52 kabulünde ölçülen blok/byte farkı0/0 oldu.

Bu FreeBASIC düzeltmesinin kavramsal farkı şudur; aşağıdaki kod gerçek kaynak satırının kopyası değildir:

```text
ESKİ HATALI KOŞUL:
  eğer string-hücresi-varsa:
      iç stringleri bırak
      dış dizi bloğunu bırak

DOĞRU SAHİPLİK AYRIMI:
  eğer bu çerçeve dış bloğun sahibiyse:
      varsa iç managed hücreleri bırak
      dış dizi bloğunu bırak
```

Ölçülen metrik registry payload/blok sayısıdır; process RSS veya bütün allocator’ların sıfır sızıntısı kanıtı değildir. Bu ayrımı söylemek kapanışı küçültmez; hangi sızıntının nereden geldiğini ve neyin giderildiğini anlaşılır yapar.

### 13.6 Pair örneği neyi kanıtlar, neyi kanıtlamaz?

Pair kullanıcı tanımlı TYPE örneğidir; yeni builtin tip değildir. İki I32 alanı bir TYPE içinde kullanmak, TYPE dizilerinde indeks/layout/frame davranışını sınar. `records(2 TO 5)` dört öğedir; ilk öğenin gerçek indisinin 2 olması offset hesabını yakalar. 100 kez 42 dönen yordam 4200 üretir; F64 örneği 1.75 üretir.

Fakat doğru 4200 ve 1.75 çıktısından “diziler kesin stack’te, heap yok, sızıntı yok” sonucu tek başına çıkmaz. Hedefleme/codegen gerçekten stack ayırıyor mu assembly’den; depo bırakılıyor mu owner/block sayaçlarından; alignment doğru mu layout ve hedef erişiminden görülmelidir. Kullanıcının sunduğu açıklama tarzı anlaşılırdır; son cümledeki ölçülmemiş garanti ölçüme bağlanmalıdır.

## 14. Kök nedenlere göre uygulama ve kabul planı

### 14.1 İlerleme nereden izlenecek?

Ana uygulama sırası V2 → TUR1–16 kalanları → BSS/TUR17 sonrası birleşimi içinde sürer. Güncel genel durum `ai_koordinasyon/DURUM.md`, özgün sorun `SORUN_TAKIP.md`, karar `SORULAR_CEVAPLAR.md` ve `KARAR_VE_GOREV_DEFTERI.md` dosyalarındadır. S030 ayrıntılı kapanış matrisi ve kasadaki CANLI-ILERLEME panosu kapsamı gösterir. Bu belge bu kayıtların yerine ikinci, bağımsız issue numarası sistemi kurmaz.

Her kapanış aynı özgün maddede işaretlenmelidir. Bu belgenin 13.2 tablosu mevcut kimliklerin birleştirilmiş görünümüdür. Tek raporda “düzeldi” yazıp ana sorun kaydını açık bırakmak, bir ay sonra aynı işin tekrar yapılmasına yol açar. DON-03’ün S738 ile kapandığı güncelleme buna örnektir.

### 14.2 Üst paketler ve eski alt kuyruk

| BSS paketi | İçerik | Bağımlılık / korunacak sıra |
|---|---|---|
|0 | Koruma tabanı ve tek gereksinim defteri | Kaynak/aday/runtime kimliği |
|1 | S030 gerçek kaynak ömrü ve görev temeli | Önce kalan cleanup/kaçış/FFI; eski SLEEP→DATA→PALETTE kuyruğu unutulmaz |
|2 | S031/S034/S036 ve temel açıklar | Iterator/bellek deposu kökleri |
|3 | Tip/numeric/dizi/OOP/library | Ortak dönüşüm ve ABI |
|4 | Tek PP/MIR ve META | Yapılmış PP kaldırma tekrarlanmaz; kalan matris/etki tamamlanır |
|5 | Yeni tip ve kontrol zemini | Option/Result/MATCH/değerWHILE |
|6 | Generic/lambda/stream | Tip/capture/iterator ömrü |
|7 | FOR AWAIT ve owner scope | Task join/cancel ve kaçış |
|8 | PIPE/kontrat/TABLE/reaktif/etki | Önceki ailelerin gerçek birleşimi |

Eski “Yama Paketi2=PALETTE” ile BSS “Paket2=S031/S034/S036” aynı numaralama değildir. Tarih ve plan adı olmadan “Paket2bitti” yazılmamalı. Bu, planlardan uzaklaşılıyor hissinin nedenlerinden biridir.

### 14.3 Ortak kök grupları

| Grup | Birlikte çözülmesi gereken işler | Tek otorite |
|---|---|---|
| Kök A — Tip/temsil | Numeric cast, parse, N, BOOLEAN, ANY, DIM sınırı | Canonical type/layout + conversion policy |
| Kök B — Ömür/cleanup | STRING/array/TYPE, ERROR snapshot, iterator, capture, task, FFI | Owner/frame/cleanup graph |
| Kök C — Kontrol sonucu | BREAK/CONTINUE/EXIT/RETURN, değerWHILE, FINALLY/cancel | Control target ve completion kind |
| Kök D — Provider/capability | WASM/JS numeric, library type, terminal, raw memory | Target capability ve ABI kaydı |
| Kök E — Komut/metadata | PP/META, node/op/type ID, help/JSON | Sürümlü registry ve gerçek tüketici |
| Kök F — Kanıt/belge | Eski karar, yeni karar, test, RAG | Tarihli kaynak + aday/runtime + ölçüm |

Küçükten büyüğe sorun numarasıyla ilerlemek kök düzeltmeyi engellemez: S738 düzeltmesi FIX’le birlikte başka çağrı bağlamını da kapatır. Fakat ilişkisiz yeni tasarım ekleyip S030’u sürekli ertelemek de toplu çözüm değildir. Her dilim hangi eski sorunu, hangi yeni bağımlılığı kapattığını açık yazmalıdır.

### 14.4 Uygulayıcı LLM için net görev dizisi

1. Canlı kaynak, son karar ve aday/runtime eşleşmesini dondur; başka ajanın sürmekte olan değişikliğini kendi testinmiş gibi sahiplenme.
2. S030 kalan kökü için küçük tekrarlanabilir program ve doğru owner/block/snapshot metriğini seç. Başarısız eski sonucu koru.
3. Ortak semantic/type/lifetime helper’da çöz; backend özel kod yalnız hedef temsil farkı için kalsın. Normal, hata, cancel, nested ve borrowed yolları birlikte değiştir.
4. Dönüşüm standardında son NAN/NONE/ANY yönü ile eski kod arasındaki geçiş listesini tamamla. N bit/ABI kararı açıkken rastgele sentinel yayımlama.
5. Iterator kaynak bağlamını ve Close protokolünü düzelt; sonra CHAIN/ZIP/MAGICITER. Mevcut snapshot/live ayrımını bozma.
6. DeğerWHILE/MATCH/WHILELET’i ortak control-flow ve cleanup’a indir; yeni RETURN anlamı üretme.
7. Terminalde önce gerçek SLEEP ve veri akışı bağımlılıklarını, sonra PALETTE/PAL’ı gerçek host oracle’ıyla tamamla. RGB/GRAPHIC renkleriyle çakışma çözülmeden global ad ekleme.
8. META’da124başlığın gerçek etkisini ölç; ardından37adayın şeması/fazı/etkisi ve gereken tüketiciyi dilimle. Geniş hedefi silme, stub’ı tamam sayma.
9. Kullanım kılavuzu, programcı kılavuzu, help/JSON ve RAG kayıtlarına aynı sürüm/tanım geçir; özgün sorun maddesinde kapanış kanıtını yaz.

### 14.5 Kabul matrisinin zorunlu boyutları

| Aile | Olumlu örnek | Zorunlu olumsuz/ömür örnekleri |
|---|---|---|
| Numeric cast | Olağan signed/unsigned/float | Min/max±1,NaN/Inf,-0,F32midpoint,FFIrounding |
| Parse | Tam integer,radix,float,boşluk | Son harf,boş,hatalı önek,uzun girdi,locale,overflow,embeddedNUL |
| ANY/ERROR | Copy,return,nestedcatch | Yanlış tag,sonrakiTHROW,task,cancel,cleanupikincihata |
| DeğerWHILE | BREAKVALUE,ELSE0 | Sıfırtur,eksiksonuç,yanlıştür,dışRETURN,label,ownedSTRING |
| EACH/iterator | Array/list/string/provider | Kaynakçağrısı1 kez,altindis,mutasyon,Close1 kez,partialcreatefail |
| Guard | MAX_ITER/MAX_MS |0,negatif,sınır,CONTINUE,blockingcall,kapalıprofilmaliyeti |
| PALETTE | Index0/255,RGB/PAL | -1/256,kanalrange,desteksizhost,reset,görev,gerçekrenketkisi |
| META | Gerçek source/artifact/manifest etkisi | Yanlışfaz,cycle,budget,stalesnapshot,rollback,invalidation |
| FFI/library | Doğru imza ve değer | YanlışABI,closedhandle,null,length,callback,ownertransfer |

Bu tablo bu tur çalıştırılmış test listesi değildir; uygulamanın kabul standardıdır. Her hücre test kaynağı, komut, aday/runtime hash’i, exit, stdout/stderr, tanıJSON’u ve varsa cleanup metriğiyle bağlanmalıdır. Beklenen hatayı normal özellik başarısından ayırmak zorunludur.

## 15. Çelişkiler, iptal edilenler ve karar bekleyen ayrıntılar

### 15.1 Kaynaklar arasında çözülmüş farklar

| Eski anlatım | Son birleşik kayıt |
|---|---|
| FOR VALUE | İptal; değer üretme WHILE/WEND hedefinde |
| WHILE’ın sonucu için RETURN | RETURN rutin hedefini korur; normal değer ELSE/YIELD taslağında |
| BREAK sonraki öğeye geçer gibi yorum | Kullanıcı: erken biter,ELSE çalışmaz |
| END WHILE | DeepSeek revizyonunda WEND |
| PP A/B no-op uyum | İptal; seçiciler/CLI kaldırıldı |
| NONEeklenmesin | Son Claude kullanıcı yönü NONEolsun |
| BOOL kamu adı | Son yön BOOLEAN |
| VARIANTeklenmesin | Son yön ANYilebirleşim |
| VALINT “zaten kayıtlı,bitirelim” | Son yönde gereksiz; hayalet kayıt giderilecek |
| FIX metin açığı hâlâ açık | S738 ile kapandı; eski rapor tarihi korunur |
| Descriptor varsa WASM/OOP bitti | Yanlış çıkarım;provider + codegen + runtime + test gerekir |
| Bütün BSS kapsamı onaylandıysa kod da tamam | Yanlış; hedef kabulü ile imalat ayrı |

### 15.2 Henüz kesinleştirilmeyecek noktalar

- N ailesinin tam aralık/özel değer/ABI temsili ve bütün tip çiftleri.
- Yeni VAL dilbilgisinin ayrıntısı; strict parse sonucunun integer hedefteki durum modeli.
- NONE taşıyan STRING ile boş STRING; Option ve ANY ilişkisi.
- ISANY’nin anlamı; ISTYPE/kalıtım/ANY etiketi ilişkisi.
- CHECK kapsamı, iç içelik, ilk/son hata ve task geçişi.
- ERROR alanlarının kesin kamu adları/layout’ı; catch filtre syntax’ı ve eski THROW uyumu.
- Alt çizgi yasağının META ve kullanıcı adları dahil sınırı; dış ABI sembolleri ayrımı.
- S740floatDIMsınırında kesme mi ret mi; öneri karara dönüşmüş sayılmaz.
- Etiketli dış BREAK’in ELSE LET/valueblock içinden izin ayrıntısı.
- SORT’un sorgu adı/yerinde mutasyon yüzeyi; NONE/NAN toplam sıralama politikası.
- Terminal RGB’nin clamp/wrap/error ayrımı; mevcut renkli hücrelerin palette değişiminden etkilenmesi.
- SLEEP birimi ve0anlamı; host’lar arası blocking/asyncprofili.
- Eski FILEHANDLE I32 standardının doğrulama/generation ve kamu tip adıyla ilişkisi.
- Kısıtlı TYPEALIAS/RANGE ihtiyacı: fonksiyon kontratıyla eşdeğer kabul edilmez.

Bu ayrıntılar silinmiş kapsam değildir. Gerekli karar ve ölçüm olmadan yanlış bir standardı compiler’ın bütün katmanlarına yaymayı önleyen açık iş listesidir. İstenen davranış için somut seçenek ve etkisi hazırlanmalı; kullanıcının bilmediği bir değişikliğe yalnız “devam” demesinden tasarım onayı çıkarılmamalıdır.

### 15.3 Aşırı kesin AI değerlendirmelerinin düzeltilmesi

Ek metindeki “kusursuz, hiçbir çelişki yok” değerlendirmesi güvence sayılmaz. Kullanıcının verdiği belgeye saygılı olmak, teknik açığı görmezden gelmek değildir. Örneğin TABLO’nun eski NULL anlatımı son NONE kararıyla güncellenmeli; normal değer yolu ile ani dışa atlama ayrılmalı; generic descriptor’ın çalışır provider sanılması önlenmeli; FREEFILE/FORMAT gibi terminal önerileri mevcut implemente edilmiş komutlarla karıştırılmamalıdır.

Eski terminal kataloğundaki “üç katmanda ad yoksa eksiktir” yöntemi de sınırlıdır. Builtin anahtar sözcük olmadan çağrı üzerinden çözülebilir; PRINT# başka ASTopüzerinden var olabilir; özelliğin adı başka modülde farklı olabilir. Doğru inceleme ad→parser→type→lowering→service/provider→runtime→test zincirini izler. Ters yönde de bir adın registry’de bulunması çalıştığını kanıtlamaz.

Qwen’in “üç kritik dosya hiçbir pakette yok” kaydı da dosyaların uXBasic’te hiç yazılmadığını göstermiyordu. 9 Kasım canlı ağaçta `src/common/memory_ref_limits.fbs`, `src/common/type_storage_contract.fbs` ve `src/semantic/library_type_contract.fbs` gerçekten bulunuyor. Bir sohbetin Knowledge Base çıktısının boş gelmesi, paketin eksik alınması veya eski snapshot başka şeydir; kaynak dosyasının yokluğu başka şeydir. Buradaki varlık kontrolü yalnız dosyanın mevcut olduğunu doğrular; içindeki her hedefin tamamlandığı anlamına gelmez. Yeni inceleme dosyayı doğrudan açıp çağıran/tüketen modüller ve kabul programlarıyla ilerlemelidir.

## 16. Kaynak ve kanıt dizini

### 16.1 Ana belgeler

Dosyalar aktif kod köküne göre verilmiştir; aynı adın kasadaki kopyası veya ZIP içindeki eski sürümü canlı kaynak sayılmaz.

| Kaynak kimliği | Dosya / yer | Bu belgede kullanıldığı konu |
|---|---|---|
| V2 | `docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md` | Eski ana hedef; §4 tipler, §6 işlemler, §7 döngüler, §17–21 ileri sistemler |
| V2-24E | `docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24 (1).md` | Önceki hedefin tarihli izi |
| BELLEK24 | `docs/tasarim/uxbasic bellek tasarimi  ve coklu is modeli yeni gelistirmeler 24.09.26.md` | Bellek/görev/Model D ve META kökeni |
| META24 | `docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md` | §16–25 geniş tasarım, §25.2 son PP kararı, §26 uygulama önceliği |
| META20 | `ai_koordinasyon/META_BIRLESIK_IMALAT_PLANI_20261020.md` | M0–M10 ve 37 adayın durumu |
| METACAT | `docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json` |124 eski+37 yeniad,şema/faz/çıktı |
| MIRPP20 | `ai_koordinasyon/MIR_PP_SADELESTIRME_GOREV_PLANI_20261020.md` | Yapılan tekPP/canonicalMIRişi ve açıklar |
| DATA15 | `docs/tasarim/UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md` | D1–D12, L sözleşmeleri |
| HANDLE15 | `docs/tasarim/UXB_S544_S549_S564_DECLARE_DOSYA_TUTAMACI_NULL_20261015_TR.md` | DECLARE/FILE handle/eski yokluk kararları |
| BSS04 | `docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md` | Bütünleşik sistem, S01–S09, U001–U088; U019 palet, U023 metin |
| CONV06 | `docs/control/TIP_DONUSUM_AILELERI_20261106.md` | Kaynak/ölçüm dönüşüm haritası; tarihli eski FIX satırı sonraki kayıtla güncellenir |
| LIB06 | `reports/type_conversion_20261106/LIBRARY_AUDIT.md` | Kütüphane kaynak/ABI bulguları |
| PROOF06 | `reports/type_conversion_20261106/SON_KANIT.md`, `manifest.json` | Compiler58/runtime15 kimliği ve test kapsamı |
| PARSE09 | `docs/control/PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md` | Sonikiso hbetinkararları,eleştirelT1–T8 |
| TERM29 | `docs/UXB_SPRITE_TERMINAL_LUA_PROLOG_FUZZY_20260729_TR.md` | uxterminal kütüphane tasarımı |
| LIVE | `ai_koordinasyon/DURUM.md`, `SORULAR_CEVAPLAR.md`, `SORUN_TAKIP.md`, `KARAR_VE_GOREV_DEFTERI.md` | Son karar/uygulama/kapanış |
| COORD | `ai_koordinasyon/CODEX_CLAUDE_S030_CANLI_20261105.md` | Ajan koordinasyonu, runtime ABI ve alan ayrımı |
| LOG739 | `build/claude_reports/s739b_pack.log` |8 Kasım 4705/4705 log sonu |

Tablodaki kısaltmalar yeni özellik kimlikleri değildir; bu belgenin kaynak adresleridir. Kılavuzda eski uygulama matrisleri tarihleriyle okunmalıdır.

### 16.2 Dışarıda bulunan özgün metinler

| Kaynak | Konum / kimlik |
|---|---|
| DeepSeek görünen metin | `C:/Users/mete/Documents/Codex/2026-11-01/referenced-chatgpt-conversation-this-is-an-2/outputs/DeepSeek-Iki-Plan-20261104/DeepSeek-20261104-Gorunen-Metin.txt` |
| DeepSeek yer belirteçleri | DD003 rev. 630, WHILE LET 643, scope 652 sonrası, 23 paradigma 1364, TUR19a/b/c 1414 sonrası; satırlar 4 Kasım metnine ait |
| Terminal Paket1 | `C:/Users/mete/Downloads/uXBasic_Yama_Paketi_1.md` |
| Terminal Paket2 | `C:/Users/mete/Downloads/uXBasic_Yama_Paketi_2_Palet_ve_QB7_VB_Karsilastirmali_Katalog.md` |
| Dil alt taslağı | `C:/Users/mete/.codex/attachments/276ee9c7-5b8b-426e-b618-8a2e81ec23b5/Yapıştırılan metin.txt` |
| AST-x64 eleştirisi | `C:/Users/mete/.codex/attachments/d7132a92-55a3-4bda-ae1c-1046b9761f86/Yapıştırılan metin.txt` |
| Parse referansları | Downloads/UXB_PARSE_STANDARDI_20261106.md ve(1),(2);uxb_parse.c/.bi/.h;vectors.tsv;test_parse.bas |

Paylaşımlardaki gizli dosyalar bu yerel referans dosyalarıyla otomatik aynı sayılmaz. Hash eşitliği bulunan üç MD’nin yeni revizyon sanılmaması özellikle kaydedildi. Bu dosyaların hiçbirindeki komut/yama körlemesine çalıştırılmadı.

### 16.3 Sohbet başlıkları ve kapsamı

Uygulamanın okuma aracıyla ilgili konuşmaların mesajları alındı; yalnız başlık özetinden sonuç çıkarılmadı:

| Gerçek konuşma başlığı | Thread kimliği | İlgili içerik |
|---|---|---|
| Tasarımı İnceleme | `6aef6838-4880-83eb-831a-b6ba67111aea` | Son parse/tip/hata incelemesi |
| İşlev Ad Çakışması Analizi | `6ae0f188-8f94-83eb-84f7-2d31d3ab16a3` | TUR12–16, EACH snapshot/live, değer döngüsüne geçiş |
| uXBasic Önişlemci Karşılaştırması | `6ab14cb9-8258-83ed-a0e7-9b92f0266814` | META kökeni, üretim, PP→AST attr→MIR hedefi |
| uXBasic Komutları Hazırlama | `6ab4f992-b570-83ed-8447-59258391afb4` | Komut yüzeyi ve önceki çalışmalar; uzun bazı yanıtlar kesik |
| Konuşmayı incele | `6abbbb9b-ee0c-83eb-a247-603e2afb606b` | Önceki bağlam incelemesi; ilgili kısımlar kaynak adayı |
| uXBasic INPUT komutu | `6a6839f2-e530-83eb-bfbd-eba41b7d4577` | Tipli görev parametreleri, INPUT/OUTPUT zorunlu olmaması |
| UXBasic Bellek Tasarımı | `6aa6feb9-47cc-83eb-8ab5-95e9dacfe74d` | Görev kısıtları, Model D ve terminal/FFI etkileri |
| Dizi Bellek Tasarımı | `6aa6ce59-4dac-83ed-ac06-cd08a967747e` | Ayrı depolar, VARPTR/MEMCOPY, isteğe bağlı sanal alan |
| uXBasic Dil Yapısı | `6a78a05a-e38c-83ed-9baa-e0c830650926` | Eski arşiv/sürüm belirsizliği; gizli ZIP varsayılmadı |
| uXBasic Değerlendirmesi | `6addc522-603c-83eb-90e2-16024f637462` | Genel ürün/kütüphane bağlamı; başlıktan teknik karar çıkarılmadı |

**Yanlış eşleşmeler elendi:** “Terminal komutlarını görme” konuşması uygulamadaki komut kayıtlarının görünmesiyle ilgili; uXBasic terminal dili kararı değil. Benzer biçimde “Kodu incele ve geliştir” başlığı tek başına proje kanıtı değildir; alakasız içerikler dil standardına katılmadı. UXM adresleme konusu ayrı proje kapsamıdır.

Yerel Codex’te “Türkçe ad testlerinde motor uyumunu”, “Tip işlemlerini MIR’e indir”, “UXBasic compilerini tamamla”, “Locate UxBasic geliştirmeleri” ve bu Mete-Beyin oturumunun ilgili mesajları tarandı. Çok büyük bazı Codex turn’leri bağlantı aracıyla okunamadığı için yerel `.jsonl`/`.jsonl.zst` arşivleri kullanıldı. Otomatik approval/compaction bağlamı insan kararı sayılmadı.

### 16.4 Canlı kaynak konumları

| Konu | Başlangıç dosyaları |
|---|---|
| Canonical tip/cast | `src/type_binding/type_rules.fbs`, `type_infer_expr.fbs`, `type_builtin_registry.fbs` |
| Float→integer | `src/common/float_integer_conversion.fbs`, `src/interpreter/common/interp_value.fbs` |
| VAL | `src/common/uxb_val_text.fbs`, `native/uxb_runtime/uxb_runtime_mir.cpp`,JS/WASM runtime kaynakları |
| Ortak bağlam kapısı | `src/semantic/semantic_step3_gate.fbs` |
| Klasik döngü/parser | `src/parser/parser/parser_stmt_flow.fbs`, `parser_stmt_dispatch.fbs` |
| Iterator | `src/common/iterator_contract.fbs` |
| ABI/layout | `src/common/type_abi.fbs`,MemoryRef/storage contract dosyaları |
| LIBTYPE | `src/semantic/library_type_contract.fbs`, `src/interpreter/mir/mir_interp_library_type.fbs`, `manifests/library_types` |
| MIR lowering | `src/semantic/mir_lower_expr.fbs`, `mir_lower_stmt.fbs` |
| Native iki yol | `src/codegen/x64/code_generator.fbs`, `mir_x64_builtins.fbs`, `mir_x64_arrays.fbs`,emit helper’lar |
| JS/WASM | `src/codegen/js/js_stmt_emit.fbs`, `js_expr_emit.fbs`, `src/codegen/wasm/wasm_value_types.fbs` |
| PP | `src/preprocessor/preprocess_parser.fbs`, `preprocess_engine.fbs` |
| Terminal çekirdeği | `src/parser/parser/parser_stmt_io.fbs`, `parser_stmt_registry.fbs`, `src/runtime/console_output.fbs`,native console yardımcıları |
| Terminal kütüphanesi | `libsx/uxterminal/uxterminal.bas`, `runtime_ext/uxterminal/uxterminal.c` |
| Renk kütüphanesi | `libsx/uxraylib/uxraylib.bas`, `runtime_ext/uxraylib/uxraylib_adapter.c` |
| Haricî sayılar | `runtime_ext/bigfp`, `runtime_ext/fp80`,F128 sağlayıcıları |

Canlı satır numaraları değişebilir; sembol adıyla yeniden bulunmalıdır. Dosyadaki bir FreeBASIC CInt/Val çağrısı, uXBasic kamu dilinde aynı adlı işlevin aynı biçimde desteklendiğini tek başına göstermez.

## 17. RAG, eğitim ve belge bakımı

### 17.1 Hedef tasarımı çalışır kod diye eğitmemek

Kullanıcının isteği yeni hedeflerin RAG’da kaybolmamasıdır. Bunu gerçekleştirmek için hedef kayıtları da tutulmalıdır; fakat `target_design` ile `verified_implementation` etiketleri ayrılır. Aksi hâlde model PALETTE veya I32.Parse bugün var sanıp yanlış test/örnek üretir. Testler yeni hedef için hazırlanabilir; sonuçları baştan PASS varsayılmaz.

Her eğitim/indeks kaydı en az kaynak yolu/hash’i, tarih, durum, karar/öneri ayrımı, ilgili sorun ve kanıtı taşımalıdır. İstenen davranış, gözlenen eski davranış ve kalan açık aynı kayıtta ayrılır. AI yazısı authoritative değildir; doğrudan kullanıcı kararı kaynak kimliğiyle aktarılır. Gizli API anahtarı/oturum verisi kayıt içine alınmaz.

Bu belgenin yanındaki makine kanıtları `reports/tek_belge_derleme_20261109` altındadır: geçmiş envanteri, kaynak mesajlar, otomatik bağlam sınıflandırması, sohbet araç çıktıları, kaynak hash manifesti, belge doğrulaması ve eğitim kayıtları. Bunlar ikinci bir tasarım belgesi değildir; bu tek metnin incelenebilir dayanağıdır.

### 17.2 Bekçi ve bilgi araçlarının gözlenen durumu

9 Kasım okumasında `reports/knowledge_watch/state.json`,6 Kasım son kalp atışıyla **failed** durumundaydı; `mapping.log: exit 1`, RAG **partial** ve değişmiş kaynak kaydı vardı. Bu belgeyi yazmak bekçinin düzeldiği veya modelin yeniden eğitildiği anlamına gelmez. 6 Kasım’da gerçekten çalıştığına dair eski kayıtlar tarihsel olarak korunur.

GitNexus MCP bu tur çağrıldı; uxb için indeks tarihi 6 Kasım,1179 dosya / 12479 düğüm / 32879 kenar gösterdi. 8 Kasım kaynak değişikliklerini içerdiği varsayılamaz. Eski açık MCP bağlantısının stale gövde döndürmesi de önceki raporda bulunuyor. Graph ve RAG yön bulma aracıdır; bugünkü kaynak incelemesinin yerine geçmez. Bu oturumda OpenViking aracı bulunmadığından yeni canlı sorgu iddiası yapılmadı; önceki CLI sağlık/semantic find kanıtı yalnız tarihli kayıttır.

Bu derlemede öncelik belge birleştirmesidir. Yeni notun context index’e alınması, eğitim JSONL’ının doğrulanması ve kasada erişilebilir kopyası somut teslimdir. GPU fine-tuning, Chroma tam tazeleme veya gece model işçisinin yeniden çalışması bu teslimden otomatik çıkarılamaz. Ayrı eğitim veri paketi eski orijinaller korunarak güncellenmelidir; geçmiş planlar kaynak olarak kalır.

### 17.3 Bundan sonra belge nasıl güncellenecek?

Yeni karar geldiğinde aynı özelliğin ilgili bölümünde tarihli değişiklik yazılır; eski karar tarihçeden silinmez. Uygulama tamamlanınca13.bölümdeki özgün madde durum/aday/kanıtla güncellenir. Planlanan örnekler gerçekten çalışınca etiketi HEDEF’ten MEVCUT’a ancak test kimliğiyle çevrilir. Bu belgenin kaynak manifesti ve kasadaki kopya hash’i birlikte yenilenir.

Kullanım kılavuzu programcının ne yazacağını, compiler geliştirici kılavuzu bunun hangi AST/type/MIR/runtime sözleşmesine ineceğini anlatmalıdır. Help/JSON ve RAG aynı komut şemasından beslenebilir; fakat bozuk tabloyu otomatik çoğaltmak doğruluk üretmez. Son kapı gerçek program, gerçek tanı ve gerçek cleanup ölçümüdür.

## 18. META katalog ekleri

Bu ek, 20 Ekim kataloğundaki bütün adları aynı belgede tutar. Tarihsel adların alt çizgileri burada değiştirilmedi. Son kamu adlandırma yönüyle eşleme ayrıca yapılacak; bu liste 37 yeni komutun uygulanmış olduğu anlamına gelmez. 124 eski ad için de tanınma ile gerçek etki ayrı tutulur.


### 18.1 Tanınan124 raw PP adı

Bu liste katalogdan aktarılmıştır; bütün etki ve target desteğinin tamamlandığı iddiası değildir.

`DEFINE`, `MACRO`, `UNDEF`, `IF`, `IFN`, `IFC`, `ELIF`, `ELSE`

`ENDIF`, `INCLUDE`, `ALIAS`, `SET`, `EVAL`, `PROFILE`, `CONFIG_FILE`, `PATH_ALIAS`

`LOCK_META`, `DUMP_META`, `SOURCE_MAP`, `EMITNOTE`, `ENV`, `DEPRECATED`, `TEMPLATE`, `TEMPLATE_BEGIN`

`TEMPLATE_END`, `TEMPLATE_USE`, `MINIFY`, `FINGERPRINT_ASSETS`, `HASHFILE`, `COPY_DIR`, `EMBEDTEXT`, `EMBEDBASE64`

`LICENSEFILE`, `HTMLIMAGE`, `HTMLAUDIO`, `CSS_RULE`, `CSS_IMPORT`, `MD_SAFE`, `MD_CSS`, `BREAK`

`CONTINUE`, `INFOMETA`, `ALLOW_RAW_JS`, `ALLOW_RAW_WAT`, `SAFE_PATHS`, `REQUIRE_HOST_BINDING`, `ASSERT_META`, `WARN_META`

`TARGET`, `OUTDIR`, `ASSET_ROOT`, `EXPANDLIMIT`, `ASSET_COPY`, `ASSET_FILE`, `ASSET_IMAGE`, `ASSET_AUDIO`

`ASSET_REQUIRE`, `MANIFEST_SET`, `MANIFEST_REQUIRE`, `WAT_IMPORT`, `WAT_EXPORT`, `JS_LINE`, `HTML_LINE`, `CSS_LINE`

`JSON_SET`, `SECTION`, `ENDSECTION`, `JS_BEGIN`, `JS_END`, `WAT_BEGIN`, `WAT_END`, `WAT_FUNC_BEGIN`

`WAT_FUNC_END`, `WASM_HOST_JS_BEGIN`, `WASM_HOST_JS_END`, `HTML_BEGIN`, `HTML_END`, `CSS_BEGIN`, `CSS_END`, `JSON_BEGIN`

`JSON_END`, `JSON_ARRAY_BEGIN`, `JSON_ARRAY_END`, `MD_BEGIN`, `MD_END`, `FOR`, `FOREACH`, `ENDFOR`

`ENDFOREACH`, `NEXTMETA`, `REPEAT`, `ENDREPEAT`, `UNTILMETA`, `PLATFORM`, `DESTOS`, `NOZEROVARS`

`SECSTACK`, `ENDCOMP`, `ERRORENDCOMP`, `BUNDLE_NAME`, `BUNDLE_VERSION`, `BUNDLE_ID`, `AUTHOR`, `LICENSE`

`BUILD_ID`, `SANDBOX_ROOT`, `BROWSER_ENTRY`, `SCRIPT_ENTRY`, `STYLE_ENTRY`, `DATA_JSON`, `CSP`, `SECURITY_NOTE`

`CAPABILITY`, `EXPORT_BASIC`, `API_ENDPOINT`, `ROUTE`, `REQUIRE_ASSET`, `HOST_IMPORT`, `GEN_FILE`, `FEATURE`

`TEST_EXPECT`, `DOC`, `GEN_BLOCK`, `GEN_END`

### 18.2 Önerilen37 yeni komutun ayrıntıları

Her kayıt için ortak zorunlular: argüman şeması, faz capability’si, giriş/çıkış, source-origin, invalidation/dependency, olumlu etki oracle’ı ve olumsuz tanı oracle’ı. Aşağıdaki syntax katalog taslağıdır, çalışır dil referansı değildir.

#### 18.2.1 META

- Kimlik: `meta.meta`; aile: `surface`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `BEGIN faz NAME ad ... / END`.
- Çıktı/etki: Eşleşen blok ve planlanan yürütme oturumu.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.2 ATTR

- Kimlik: `meta.attr`; aile: `surface`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ad argümanlar`.
- Çıktı/etki: Sonraki bildirim/ifade veya açık sembole bağlı tipli öznitelik.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.3 MIR

- Kimlik: `meta.mir`; aile: `surface`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `politika argümanlar`.
- Çıktı/etki: Kayıtlı gerçek MIR tüketicisine bağlı politika.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.4 PP_RUN

- Kimlik: `meta.pp_run`; aile: `surface`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `TEXT ifade veya FILE yol, BASE origin, INTO sonuç`.
- Çıktı/etki: Ortak125 işleyiciden elde edilmiş tipli PPResult; yan etkiler staged.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.5 LET

- Kimlik: `meta.let`; aile: `values_routines`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ad [AS tip] = ifade`.
- Çıktı/etki: Tipli yerel meta değeri; metin makrosundan ayrı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.6 META_FUNCTION

- Kimlik: `meta.meta_function`; aile: `values_routines`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ad(parametreler) AS tip`.
- Çıktı/etki: Saf/tipli metarutin bildirimi.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.7 END_META_FUNCTION

- Kimlik: `meta.end_meta_function`; aile: `values_routines`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `—`.
- Çıktı/etki: Eşleşen metarutin sonu.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.8 META_RETURN

- Kimlik: `meta.meta_return`; aile: `values_routines`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ifade`.
- Çıktı/etki: Bildirilen dönüş tipinde sonuç.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.9 CALL_META

- Kimlik: `meta.call_meta`; aile: `values_routines`; imalat: **M2**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `rutin(argümanlar) [INTO ad]`.
- Çıktı/etki: Gerçek rutin çağrısı; doğru argüman/sonuç bağlama.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.10 META_IMPORT

- Kimlik: `meta.meta_import`; aile: `modules`; imalat: **M2**.
- Fazlar: CONFIG.
- Taslak yazım: `modül VERSION sürüm [AS alan]`.
- Çıktı/etki: Sürümü çözümlenmiş komut/üretici modülü.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.11 META_EXPORT

- Kimlik: `meta.meta_export`; aile: `modules`; imalat: **M2**.
- Fazlar: CONFIG.
- Taslak yazım: `tanım [AS genel_ad]`.
- Çıktı/etki: Modülün açık dış sözleşmesi.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.12 COMMAND_REGISTER

- Kimlik: `meta.command_register`; aile: `commands`; imalat: **M2**.
- Fazlar: CONFIG.
- Taslak yazım: `ad SCHEMA şema HANDLER rutin PHASES fazlar`.
- Çıktı/etki: Gerçek işleyici ve etki şemasıyla komut kaydı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.13 COMMAND_ALIAS

- Kimlik: `meta.command_alias`; aile: `commands`; imalat: **M2**.
- Fazlar: CONFIG.
- Taslak yazım: `alias FOR kayıtlı_ad`.
- Çıktı/etki: Aynı işleyiciye çakışmasız takma ad.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.14 GENERATOR_REGISTER

- Kimlik: `meta.generator_register`; aile: `generators`; imalat: **M4**.
- Fazlar: CONFIG.
- Taslak yazım: `ad INPUT şema HANDLER rutin TARGETS hedefler`.
- Çıktı/etki: Tipli girişli gerçek üretici kaydı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.15 GENERATE

- Kimlik: `meta.generate`; aile: `generators`; imalat: **M4**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `üretici FOR hedef [WITH değerler]`.
- Çıktı/etki: Kaynak/birim/artifact/metadata delta'sı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.16 DERIVE

- Kimlik: `meta.derive`; aile: `generators`; imalat: **M4**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `yetenekler FOR tip_veya_sembol`.
- Çıktı/etki: EQ/HASH/JSON vb. kayıtlı üretici çağrısı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.17 QUERY

- Kimlik: `meta.query`; aile: `reflection`; imalat: **M3**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `koleksiyon [WHERE/SELECT/JOIN/GROUP/SORT]`.
- Çıktı/etki: Revizyon bağlı immutable tipli sonuç.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.18 VALIDATE_META

- Kimlik: `meta.validate_meta`; aile: `reflection`; imalat: **M3**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `değer AGAINST şema [MESSAGE metin]`.
- Çıktı/etki: Alan/ABI/hedef/üretim şemasına göre gerçek doğrulama.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.19 EMIT_SOURCE

- Kimlik: `meta.emit_source`; aile: `outputs`; imalat: **M4**.
- Fazlar: PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `metin ORIGIN origin MODE CURRENT veya NEXT_BUILD`.
- Çıktı/etki: Kaynak izi olan ve uygun turda derlenecek parça.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.20 EMIT_UNIT

- Kimlik: `meta.emit_unit`; aile: `outputs`; imalat: **M4**.
- Fazlar: PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ad SOURCE metin [DEPENDENCIES liste]`.
- Çıktı/etki: Kimlikli normal uXBasic birimi; sembol çakışma kontrolü.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.21 EMIT_ARTIFACT

- Kimlik: `meta.emit_artifact`; aile: `outputs`; imalat: **M4**.
- Fazlar: PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `mantıksal_yol CONTENT içerik TYPE tür`.
- Çıktı/etki: out-root altında transaction ile dosya.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.22 STAGE_AST_PATCH

- Kimlik: `meta.stage_ast_patch`; aile: `transactions`; imalat: **M6**.
- Fazlar: AST, AST_TYPED.
- Taslak yazım: `hedef EXPECT revizyon PATCH işlemler`.
- Çıktı/etki: Tipli AST patch önerisi; doğrudan canlı yazma yok.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.23 STAGE_MIR_PATCH

- Kimlik: `meta.stage_mir_patch`; aile: `transactions`; imalat: **M6**.
- Fazlar: MIR.
- Taslak yazım: `hedef EXPECT revizyon PATCH işlemler`.
- Çıktı/etki: Gerçek opcode/tiplerle MIR patch önerisi.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.24 CHECK_PATCH

- Kimlik: `meta.check_patch`; aile: `transactions`; imalat: **M6**.
- Fazlar: AST, AST_TYPED, MIR.
- Taslak yazım: `transaction`.
- Çıktı/etki: Yeniden analiz + verifier sonucu ve tanılar.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.25 COMMIT_PATCH

- Kimlik: `meta.commit_patch`; aile: `transactions`; imalat: **M6**.
- Fazlar: AST, AST_TYPED, MIR.
- Taslak yazım: `doğrulanmış_transaction`.
- Çıktı/etki: Güncel ön koşullar da tutuyorsa atomik yeni snapshot.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.26 REGISTER_PASS

- Kimlik: `meta.register_pass`; aile: `passes`; imalat: **M6**.
- Fazlar: CONFIG.
- Taslak yazım: `ad HANDLER rutin READS/WRITES/REQUIRES/INVALIDATES`.
- Çıktı/etki: Bağımlılık grafiğine kayıt; bu kümeler zorunlu kayıt şemasıdır.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.27 RUN_PASS

- Kimlik: `meta.run_pass`; aile: `passes`; imalat: **M6**.
- Fazlar: CONFIG, AST, AST_TYPED, MIR.
- Taslak yazım: `kayıtlı_ad ON snapshot`.
- Çıktı/etki: İlan edilmiş etkiyle gerçek geçiş çalışması.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.28 INVALIDATE_META

- Kimlik: `meta.invalidate_meta`; aile: `passes`; imalat: **M6**.
- Fazlar: CONFIG, AST, AST_TYPED, MIR.
- Taslak yazım: `analizler ON hedef`.
- Çıktı/etki: Otomatik invalidation'a ek kapsam; doğrulamayı atlatamaz.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.29 DEPENDS_ON

- Kimlik: `meta.depends_on`; aile: `dependencies_trace`; imalat: **M5**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `dosya/modül/sembol/pass_kimlikleri`.
- Çıktı/etki: Açık build bağımlılık kenarları.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.30 CACHE_KEY

- Kimlik: `meta.cache_key`; aile: `dependencies_trace`; imalat: **M5**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `ek_bağımlılık_veya_etiket`.
- Çıktı/etki: Zorunlu girdileri koruyan ek cache girdisi.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.31 TRACE_META

- Kimlik: `meta.trace_meta`; aile: `dependencies_trace`; imalat: **M5**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `olay [WITH veri]`.
- Çıktı/etki: Invocation/origin/faz içeren iz kaydı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.32 EXPLAIN_META

- Kimlik: `meta.explain_meta`; aile: `dependencies_trace`; imalat: **M5**.
- Fazlar: CONFIG, PRE, AST, AST_TYPED, MIR, POST.
- Taslak yazım: `komut/sembol/üretim/transaction`.
- Çıktı/etki: Faz, bağlama ve hedef kararının açıklaması.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.33 REGISTER_CHECK

- Kimlik: `meta.register_check`; aile: `checks`; imalat: **M7**.
- Fazlar: CONFIG.
- Taslak yazım: `ad HANDLER rutin EXPECT şema`.
- Çıktı/etki: Gerçek tasarım/ABI/çıktı kontrolü kaydı.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.34 RUN_CHECK

- Kimlik: `meta.run_check`; aile: `checks`; imalat: **M7**.
- Fazlar: CONFIG, AST_TYPED, MIR, POST.
- Taslak yazım: `kayıtlı_ad ON veri`.
- Çıktı/etki: Ölçülmüş PASS/FAIL/SKIPPED ve kanıt; SKIPPED başarı değildir.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.35 COMPARE_TARGETS

- Kimlik: `meta.compare_targets`; aile: `checks`; imalat: **M7**.
- Fazlar: CONFIG, AST_TYPED, MIR, POST.
- Taslak yazım: `program TARGETS liste ORACLE sözleşme`.
- Çıktı/etki: Gerçek AST/MIR/native/legacy/JS/WASM çıktıları ve ayrışma.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.36 PROPOSE_PATCH

- Kimlik: `meta.propose_patch`; aile: `compiler_development`; imalat: **M8**.
- Fazlar: POST.
- Taslak yazım: `mantıksal_hedef DIFF patch ORIGIN origin`.
- Çıktı/etki: Geliştirme sürücüsü için patch artifact'i; canlı binary'yi değiştirmez.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

#### 18.2.37 BOOTSTRAP_CHECK

- Kimlik: `meta.bootstrap_check`; aile: `compiler_development`; imalat: **M8**.
- Fazlar: POST.
- Taslak yazım: `başlangıç_derleyicisi SOURCE kaynak PROFILE profil`.
- Çıktı/etki: Geliştirme sürücüsüne doğrulama isteği; gerçek aday/yeniden derleme sonucu gelmeden PASS yok.
- Durum: **PLAN-NOT-IMPLEMENTED**, implementation_ref=null.

Katalogdaki PP_RUN çıktı cümlesinde kalan “125 işleyici” eski sayımdır; §9.2’deki son kaldırma kararından sonra 124 esas alınır. Tarihsel ifadeyi burada yeni bir125’inci komut varmış gibi yorumlamıyoruz.

### 18.3 META için uygulayıcı kontrol listesi

Bir komutun tamamlanması için yalnız bu listeye girmesi yetmez: gerçek işleyici, doğru fazda doğrulanmış argüman, yan etki/çıktı, rollback, source-origin, cache invalidation, target capability ve olumlu/olumsuz test gerekir. Bir alias yeni bağımsız engine değildir. REM biçimindeki eski yorumlar, aktif blok dışındayken kod gibi yürütülmez.

## 19. Eski terminal paketinin karşılaştırma dizini

Bu isim dizini Paket 2’nin §6 karşılaştırma tablolarındaki bütün satır başlıklarını korur. **Bunlar QB/VB referansları dahil tarihsel karşılaştırma adlarıdır; uXBasic komut listesi veya hepsini ekleme kararı değildir.** Örneğin ^ ve & referans dillerde farklı anlam taşır; uXBasic’te üs **, XOR ^ ve STRING birleştirme + yönü korunur. $ sonekli eski adların kamu adlandırması ayrıca değerlendirilir.

Her ad için kaynaktaki eski VAR/YOK etiketi bugüne taşınmadı: son kod ve karar denetimi gerekir. Bu ek, kullanıcının unuttuğu ailelerin kaybolmaması ve yeni kılavuz/özellik matrisi hazırlanırken her satırın karşılığının bulunması içindir.

### 19.1 Komutlar (Deyimler)

CALL; CALL ABSOLUTE; CHAIN; CHDIR; CIRCLE; CLEAR; CLOSE; CLS.

COLOR; COM / ON COM; COMMON; CONST; DATA; DECLARE; DEF FN; DEF SEG.

DEFDBL..DEFSTR; DIM; DO..LOOP; DRAW; END; ENVIRON; ERASE; ERROR.

EXIT; FIELD; FILES; FOR..NEXT; GET (dosya); GET (grafik); GOSUB/RETURN; GOTO.

IF (tek satır/blok); INPUT / INPUT #; IOCTL; KEY / ON KEY; KILL; LET; LINE (grafik); LINE INPUT (#).

LOCATE; LOCK/UNLOCK (dosya); LPRINT; LSET/RSET; MKDIR / RMDIR; NAME; ON ERROR; ON TIMER/UEVENT.

OPEN; OPTION BASE; OUT/WAIT/INP; PAINT; PALETTE / PALETTE USING; PCOPY; PEEK/POKE; PEN/STICK/STRIG.

PLAY/SOUND/BEEP; PMAP/POINT/WINDOW/VIEW; PRESET/PSET; PRINT; PRINT #; PRINT USING; PUT (dosya); PUT (grafik).

RANDOMIZE; READ / RESTORE; REDIM; REM; RESET; RESUME; RUN; SCREEN (mod).

SEEK; SELECT CASE (+CASE IS); SHARED; SHELL; SLEEP; STATIC; STOP; SWAP.

SYSTEM; TIME$/DATE$ (deyim); TIMER (deyim); TYPE..END TYPE; UEVENT; VIEW; WHILE..WEND; WIDTH.

WINDOW; WITH..END WITH; FOR EACH..NEXT; Beep; DoEvents; SendKeys; FileCopy/SetAttr/GetAttr; Load/Unload.

MsgBox / InputBox; SavePicture/LoadPicture.


### 19.2 Fonksiyonlar

ABS; ASC; ATN; CDBL / CSNG; CINT / CLNG; CVI/CVL/CVS/CVD; CVSMBF/CVDMBF; DATE$.

ENVIRON$; EOF; ERDEV/ERDEV$; ERL / ERR; EXP; FILEATTR; FIX; FRE.

FREEFILE; HEX$; INKEY$; INP; INPUT$; INSTR (2/3-arg); INT; LBOUND/UBOUND.

LCASE$/UCASE$; LEFT$/RIGHT$; LEN; LOC; LOF; LOG; LPOS; LTRIM$/RTRIM$.

MID$ (fonksiyon); MID$ (atama deyimi); MKI$/MKL$/MKS$/MKD$; OCT$; PEEK; PLAY(n); PMAP/POINT; POS.

QBColor; RGB; RIGHT$; RND; SADD; SCREEN (fonksiyon); SEEK (fonksiyon); SETMEM.

SGN; SIN/COS/TAN; SPACE$; SPC; SQR; STR$; STRING$; TAB.

TIME$; TIMER; TRIM; VAL; VARPTR; VARPTR$; VARSEG; IIf.

Choose / Switch; IsArray/IsDate/IsNumeric/IsObject...; StrComp / StrConv; Format; Dir; FileDateTime / FileLen; Command; CurDir.

Date/Time/Now/DateSerial/DateValue/TimeSerial/TimeValue; Day/Month/Year/Hour/Minute/Second/Weekday; DateAdd/DateDiff/DatePart; TypeName / VarType; Array(); Collection.


### 19.3 Operatörler

+ - * /; \ (tam sayı bölme); %; MOD; ^ (üs); & (birleştirme); NOT AND OR XOR; EQV / IMP.

ANDALSO / ORELSE; SHL/SHR/ROL/ROR; NAND/NOR/XNOR/NXOR/EQA/IFF/CIMP/NIMP/NCIMP/IDA/IDB/NOTA/NOTB; = <> < > <= >=; += -= *= /= \= %= &=; LIKE (VB); IS (nesne özdeşliği).


### 19.4 Veri Tipleri ve Veri Yapıları

INTEGER/LONG; SINGLE/DOUBLE; STRING / STRING*n; CURRENCY; BOOLEAN; BYTE; VARIANT; OBJECT.

Date (tip); TYPE..END TYPE; UNION; Sınıf (class); Collection; Pointer; ARRAY (dinamik); Sabit uzunluklu dizi.

Bu tarihsel referansların bir bölümü mevcut güçlü görev/hata/kütüphane sistemiyle karşılanabilir, bir bölümü bilinçli dil farkıdır, bir bölümü açık ihtiyaçtır. Listeye alınmaları onay veya imalat değildir. Özellikle ERROR, IS, VARIANT, SORT ve tip adları için son kullanıcı kararları §5 ve §15’te önceliklidir.
