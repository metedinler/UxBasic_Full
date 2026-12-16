# uXBasic — Birleşik Dil Sözleşmesi ve Açık Tasarımların Tam Uzlaştırması

**Tarih:** 24 Kasım 2026  
**Sürüm:** 0.9 — konuşma sırası esas alınarak birleştirilmiş hedef tasarım  
**Kapsam:** Önceki görüşmelerdeki §19 başlıkları, çoklu kalıtım, `EACH`, Unicode/metin, koleksiyonlar, sayısal türler/TipN/yuvarlama/taşma, bellek, `TYPE`/`STRUCT`/`UNION`, operatörler, N01–N15, diğer ertelenen sistemler, motor mimarisi ve kabul ölçütleri.  
**Belge niteliği:** Karar uzlaştırma + uygulayıcıya yönelik hedef sözleşme. **Derlenmiş veya altı motorda doğrulanmış kod raporu değildir.**

> **Kaynak sınırı:** Yalnızca bu konuşmanın önceki mesajları ve kullanıcının bu turda sağladığı metin dosyaları birleştirilmiştir. Harici kaynak, yeni GitHub taraması veya mevcut çalışma ağacının testi kullanılmadı. Önceki metinlerde bir özelliğin çalıştığı iddiası, bu dosyada yeni doğrulanmış gerçek sayılmaz. Kaynakta bulunmayan ayrıntılar `T` (tamamlama önerisi) olarak görünür biçimde belirtilir; örtülü olarak kesin karar yapılmaz.

## 0. Okuma anahtarı, dayanaklar ve karar hiyerarşisi

| İşaret | Anlamı | Kullanım kuralı |
|---|---|---|
| **K** | Kullanıcının açıkça koruduğu veya sonradan netleştirdiği bağlayıcı karar | Daha eski taslakla çelişirse K geçerlidir |
| **B** | Eski hedef kılavuzunda/BSS'de belgelenmiş tasarım | Yeni K kararıyla değiştirilmediği sürece korunur; uygulanmış olduğu varsayılmaz |
| **R** | Önceki konuşmada raporlanmış uygulama/test davranışı | Kaynak ve test yeniden görülmeden doğrulanmış sayılmaz |
| **T** | Bu metinlerden çıkarılarak netleştirilen uygulama/sözleşme önerisi | Kullanıcıca ayrıca onaylanmadıkça yeni bağlayıcı karar değildir |
| **A** | Özellikle açık kalmış, çelişki içeren veya bağımlılık bekleyen konu | Sessiz varsayılan seçilmez; uygulanırsa açık tanı gerekir |
| **E** | Eski taslakta olup sonraki karar yüzünden elenen öneri | Aktif dile eklenmez |

**Kural sırası:** (1) Kullanıcının en son açık kararı; (2) çelişmeyen önceki kullanıcı kararı; (3) korunmuş karar envanteri ve hedef kılavuz; (4) sonraki teknik uzlaştırma; (5) uygulama raporu ve test kanıtı; (6) model önerisi. Buradaki uygulama kanıtı kategorisi, *tasarım niyetinin* yerine geçmez: gerçek çalışan kod ile hedef davranış farkı ayrıca raporlanır.

### 0.1. Kullanılan metinler ve kronolojik işlevleri

1. **`Yapıştırılan metin.txt`** — ilk §19 değerlendirmesi: tek elmas kopyası önerisi, canlı tek-iterator önerisi, Unicode `LEN` değişikliği, jenerikler, `PTR/REF`, `^` değiştirme, `STRUCT` kaldırma, N01–N15 ve mimari riskler. *Bunların önemli kısmı daha sonra reddedildi veya düzeltildi.*
2. **`Yapıştırılan metin(3).txt`** — eski karar envanterini karşılaştıran yanıt: `FOR EACH` snapshot / `DO EACH` live, `^=XOR`, `STRUCT` korunur, N01–N15 öneri statüsü, P0–P8.
3. **`Yapıştırılan metin (2)(1).txt`** — seçici miras alma ve `SUPER/BASE`, `RENAME/PREFER/EXCLUDE`, `LEN` seçicileri, `LIST OF T`, `TYPE/STRUCT/UNION` ve `VALUE` önerisi. Eski §11.9'un paylaşılan G modelini belgelediğini açıklıyor.
4. **`Yapıştırılan metin(1).txt` / `Yapıştırılan metin (3)(1).txt`** — içerikleri özdeş TipN/P2/P4 raporu: I/U-N sentinel aralıkları, 25/25 ve 18/18 test *iddiaları*, `CINT/CLNG`, VAL, 6101–6106. `F*N` ailesinin mevcut olmadığını açıkça belirtiyor.
5. **`Yapıştırılan metin (4)(1).txt`** — TipN değerlendirmesi: `T+TN` erken doygunluk tehlikesi, karışık tip işlem sırası, VAL/FFI, karşılaştırmalar. İçindeki `F*N` ekleme önerisi **sonraki açık kullanıcı kararıyla geri çekildi**.
6. **`Yapıştırılan metin (5).txt` / `Yapıştırılan metin (6).txt`** — içerikleri özdeş en yeni sayısal yuvarlama ve taşma taslağı: beş kip, `ROUND`, klasik dönüşümler, WRAP/CHECKED, TipN/IEEE ayrımı, BIGI'ye geçiş için açık dönüşüm gerekliliği.
7. **Bu konuşmadaki son kullanıcı kararları:** `F32N–F128N` **oluşturulmayacak**; `I128/U128` **çekirdeğe eklenmeyecek**; 64 bitin üzerindeki kesin tamsayı hesaplarında **BIGI/BIGINT** kullanılacak; önceki konuşmanın toplu kararları ve N01–N15 tek belgede toplanacak.
8. **30.11.2026 kullanıcı ekleri — K-01/K-MEMORY kesinleştirmesi:** `a2fec1c7...` (EACH sığ snapshot ayrıntısı), `7d76bbb8...` (EACH/STATIC kipleri), `b1fdfc97...` (raw memory sorumluluk sınırı). Üç metnin tam içerikleri tasarım arşivinde SHA-256 ile doğrulanmış birebir kopya olarak korunur; son karar ek 3 ile kesinleşir.

### 0.2. Kronolojik çelişki çözüm cetveli

| Konu | Önceki öneri | Sonraki uzlaştırma/karar | Sonuç |
|---|---|---|---|
| `FOR EACH` | Bazı eski taslaklarda canlı ve sabit uzunlukta oku | Son karar: sığ değer snapshot; `FOR EACH STATIC` no-copy; `DO EACH` live | **K:** üç ayrı çalışma kipi |
| Elmas kalıtım | N15'te iki G; başka belgede tek G | §11.9'da tek ortak G belgeli, son değerlendirme eski modele dönüyor | **B/T:** Tek G varsayılan; ayrı kopya otomatik kabul değil |
| `^` | Kuvvet olsun / `**` ile eşlensin | Eski K korunur: `^` ve `XOR` bit XOR; `**` kuvvet | **K:** Semantik değişmez |
| `STRUCT` | `TYPE` ile birleştir/kaldır | C ABI ve `PACK/ALIGN` ihtiyacı nedeniyle korunur | **K:** TYPE/STRUCT/UNION ayrı |
| `LEN` | Unicode kod noktası say; `CPLEN` kaldır | Sonraki seçim: `LEN(s)` eski UTF-8 bayt, `LEN(UTF8/UTF16/UTF32/CODEPOINT/GRAPHEME,s)` | **T:** Seçicili `LEN`; eski arayüz korunur |
| Koleksiyon bildirimi | `I32 OF LIST` alternatifi | `LIST OF I32`, `DICT OF K,V`, `SET OF T` tercih | **T:** `OF` generic biçimi |
| `BASEVIEW` | `BASEVIEW(d,A)` | `BASE(d,A)` ve `SUPER[A]`; elmas için `A.G` yolu | **T:** `BASE` önerisi |
| `YIELD` | Değer-WHILE'nin `ELSE` sonucu | Sonraki `VALUE x` önerisi; YIELD ileride generator için ayrılabilir | **A/T:** N01 yazımı ayrıca onay gerektirir |
| `ROUND` varsayılanı | `AWAY` önerisi | Sonraki taslak `EVEN` öneriyor | **T:** Varsayılan EVEN; henüz uygulanmış karar kanıtı yok |
| Klasik `CLNG`, `CSNG`, `CDBL` | Kaldırılsın | Eski BASIC kod uyumluluğu için korunsun | **K/T:** Kaldırılmaz; genişlik açıkça belgelenir |
| `F32N–F128N` | Bir ara genişletme önerildi | Kullanıcı bunun gereksiz olduğunu düzeltti | **E:** Eklenmez |
| `I128/U128` | Önce doğal genişleme önerildi | Kullanıcı büyük tamsayılar için `BIGI`'yi seçti | **E/K:** Sabit 128-bit çekirdek türü eklenmez |
| Taşma | Her türde tek model | Normal I/U, I/U-N ve F türleri ayrı; dönüşüm ve aritmetik ayrı | **T:** Ayrılmış politikalar |
| `T→TN` | Örtük doygunluk + uyarı | Erken doygunluğun yanlış matematik doğurduğu gösterildi | **A:** K-E mevcut rapor; checked geçiş önerisi onaysız |
| `ANY` öğe başına 16 bayt | Evrensel sabit gösterim | Layout/ABI bilinmeden garanti verilemez | **T:** Opaque temsil; bellek raporu |
| `REF` | Her yerde sabit 24 bayt | Owner/generation/lease gerekli; boyut ABI sonrasında sabitlenir | **T:** Sabit 24 bayt vaat edilmez |
| Yeni özellikler | Çekirdek 1.0 kapsamını daralt | Eski hedefler silinmez, P0–P8 ile aşamalandırılır | **K/B:** Özellik hedefi korunur, uygulama sırası ayrıdır |

### 0.3. Değişmez temel dil ilkeleri

- Çekirdek komut ve fonksiyonlarının kanonik adlarında `_` kullanılmaz; `$`, `%`, `#` tür soneki de kullanılmaz. Bu, `%` işlecinin veya önişlemci `%%` kanalının yasaklanması demek değildir.
- Komut ve fonksiyon adlarında büyük/küçük harf ayrımı yoktur.
- `BOOLEAN` kanonik tiptir; klasik `TRUE=-1`, `FALSE=0` korunur.
- `NAN`, `INF` ve işaretli `-INF` kaynakta tırnaksız özel değerlerdir. `"NAN"` ve `"INF"` ise sıradan metindir; yalnız ilgili VAL okuyucusu bunları ayrıştırabilir.
- `**` kuvvet; `^` ve `XOR` XOR; `^=` XOR bileşik atamadır.
- İfade bileşebilirliği, açık hata, ortak tanı, tek semantik kayıt ve kanonik MIR hedefleri korunur.
- Desteklenmeyen özellik için 0, boş STRING, sessiz no-op veya sahte F64 sonucu üretmek yasaktır.
- Yeni özelliği kullanmayan programa gizlice zorunlu yeni heap/worker/saat maliyeti bindirilmemeli; ihtiyaç duyulan tahsisler görünür/ölçülebilir/sahipli olmalıdır.
- Kaynak kod/test kanıtı olmadan hiçbir önerilen sözdizimi `çalışıyor` olarak etiketlenmez.

---

# I. Sınıf, kalıtım ve nesne kimliği

## 1. Sınıf bildirimi ve erişim modeli

**B — Eski hedef dil yüzeyi:**

```basic
[ABSTRACT|FINAL|SEALED] CLASS Ad [EXTENDS Taban1, Taban2, ...] [IMPLEMENTS Arayuz1, ...]
    PUBLIC
    PRIVATE
    PROTECTED
    RESTRICTED
    ' Alan, METHOD, CONSTRUCTOR, DESTRUCTOR, PROPERTY,
    ' OPERATOR, MAGIC, FRIEND, MIXIN, DECORATOR ...
END CLASS
```

`CLASS` veri ve davranış taşıyabilir. Gerçek çoklu kalıtım, yalnız arayüz veya Mixin'e indirgenemez. `IMPLEMENTS`, `MIXIN`, `DECORATOR` başka işlevlerdir; `EXTENDS` ile eşdeğer varsayılmaz. Sınıf başlığında `ABSTRACT`, `FINAL`, `SEALED` niteliklerinin tam etkisi, erişim denetimi ve virtüel çağrı sözleşmesine bağlanır. Eski metinlerde varsayılan erişimin PUBLIC/PRIVATE ayrımıyla ilgili çelişki olduğu için **varsayılan erişim derleyici gerçeklemesi görülmeden kesinleşmiş sayılmaz**; yeni örneklerde açık `PUBLIC` kullanılır.

### 1.1. Üye erişimi ve kalıtımda görünürlük

| Nitelik | Dış erişim | Alt sınıf erişimi | Yeniden adlandırma | Override ilişkisi |
|---|---|---|---|---|
| `PUBLIC` | İzinli | İzinli | Görünür arayüzde uygulanabilir | Yalnız VIRTUAL/ilgili sözleşme varsa |
| `PROTECTED` | Genel olarak kapalı | İzinli | Dışarıya sızdırmadan | VIRTUAL/FINAL kurallarına bağlı |
| `PRIVATE` | Kapalı | Normalde doğrudan erişilemez | PUBLIC'e yükseltilemez | Bu yolla koruma aşılamaz |
| `RESTRICTED` | Hedefe özgü yetki | Yetki sözleşmesine bağlı | Yetkiyi genişletemez | Ayrı tasarım denetimi |
| `FRIEND` | Belirlenmiş dostlara erişim | Dostluk kapsamında | Yetkiyi başkasına aktaramaz | Override hakkı vermez |

**T — Koruma kuralı:** `PREFER`, `RENAME`, `EXCLUDE` üyelerin görünür adlarını ve çözümlemesini değiştirir; asıl erişim düzeyini veya veri nesnesinin fiziksel ömrünü değiştirmez.

## 2. Seçici çoklu kalıtım: dört üye kararı

**B — Eski §11.9:** `PREFER`, `RENAME`, `EXCLUDE`, `OVERRIDE METHOD` açıkça anlatılmıştır.

| Yapı | Görevi | Kod biçimi | Çatışma sonucu |
|---|---|---|---|
| `PREFER` | Aynı isimli üyelerden taban yolunu seç | `PREFER A.Hesapla` | Seçileni çıplak ad altında çöz |
| `RENAME` | Gelen üyeyi yeniden adlandır | `RENAME B.Hesapla AS HesaplaB` | Yeni görünür ad üretir; veri kopyalamaz |
| `EXCLUDE` | Belirli gelen üyeyi D arayüzünden çıkar | `EXCLUDE B.Hesapla` | Fiziksel taban silinmez |
| `OVERRIDE METHOD` | D'de yeni uygulama oluştur | `OVERRIDE METHOD Hesapla() AS I32` | İlgili virtual dispatch kuralları uygulanır |

```basic
' B/T: Belgelenmiş seçici kalıtım + açıklayıcı hedef örnek
CLASS A
PUBLIC
    VIRTUAL METHOD Hesapla() AS I32
        RETURN 10
    END METHOD
END CLASS

CLASS B
PUBLIC
    VIRTUAL METHOD Hesapla() AS I32
        RETURN 20
    END METHOD
END CLASS

CLASS D EXTENDS A, B
PUBLIC
    PREFER A.Hesapla
    RENAME B.Hesapla AS HesaplaB

    METHOD Toplam() AS I32
        RETURN SUPER[A].Hesapla() + SUPER[B].Hesapla()
    END METHOD
END CLASS
```

**A:** Üyeyi `PREFER` ve `RENAME` ile aynı anda seçmeye izin verilip verilmediği, `FINAL` metodun `SUPER` ile doğrudan çağrılabilirliği ve gelen metotların virtual slot kimliği, AST/MIR/ABI için ayrıca doğrulanmalıdır. Belirsiz üye veya yola uydurma öncelik verilmez; derleme hatası (`UXB_AMBIGUOUS_MEMBER`, `UXB_AMBIGUOUS_SUPER` eski belgede örneklenmiştir).

## 3. SUPER, BASE ve ALIAS/RENAME

| Sözdizimi | Kapsam | Anlam | Durum |
|---|---|---|---|
| `SUPER[A].Metot()` | D sınıfının gövdesi | A'nın belirli taban uygulamasını çağırır | B |
| `SUPER[A](args)` | Yapıcı bağlamı | A taban kurucusu | B |
| `SUPER[A.G].Metot()` | D içi tam yol | A üzerinden G uygulaması | T |
| `BASE(d, A).Metot()` | Belirli `d` nesnesi | A taban görünümü | T: BASEVIEW yerine |
| `BASE(d, A.G).sayac` | Nesne + tam yol | G'ye A yolu üzerinden erişim | T |
| `RENAME A.G.sayac AS SayacA` | D sınıf bildirimi | Gelen alanın yeni erişim adı | T/B |
| `ALIAS UzunAd AS KisaAd` | Genel ad/simge katmanı | Genel alternatif isim | Konuşmada B/T; kalıtım seçimi yerine kullanılmaz |

`d.a.g` yazımında `a` ve `g` gerçek alan mı yoksa taban sınıf yolu mu belli değildir. Bu yüzden önerilen çözümde yol, sözdizimsel olarak nitelikli **tip yolu** olarak çözülür. `SUPER` sınıf bağlamında, `BASE` nesne görünümünde kullanılır. `BASEVIEW` daha önce önerilen addır; yeni yüzey için tek ad `BASE` önerilir, her ikisini eş zamanlı yerleşik yapmak şart değildir.

## 4. Elmas kalıtım: paylaşılan mı, yol başına ayrı mı?

```basic
CLASS G
PUBLIC
    sayac AS I32
END CLASS
CLASS A EXTENDS G
END CLASS
CLASS B EXTENDS G
END CLASS
CLASS D EXTENDS A, B
END CLASS
```

| Özellik | **Tek ortak G** — eski §11.9, sonraki tercih | **A.G ve B.G ayrı** — N15 önerisi |
|---|---|---|
| Fiziksel G kopyası | 1 | 2 |
| `BASE(d,A.G)` | Ortak G'ye yol | Ayrı A.G |
| `BASE(d,B.G)` | Aynı ortak G'ye yol | Ayrı B.G |
| İki yoldan sayaç yazmak | Son yazma her iki yolda görülür | Her yol kendi değerini korur |
| `D→G` görünümü | Tek nesneye gidebilir | Yol seçimi olmadan belirsiz |
| Kurucu | G bir kez | G iki kez |
| Bellek/ABI | Offset/yol çözümlemesi gerekli | İki alt nesneye yer ayrılır |
| Durum | **B/T öncelikli hedef** | **A — otomatik kabul edilmedi** |

```basic
' T — paylaşılan G için beklenen davranış
DIM d AS D = NEW D()
BASE(d, A.G).sayac = 10
BASE(d, B.G).sayac = 20
PRINT BASE(d, A.G).sayac   ' 20
PRINT BASE(d, B.G).sayac   ' 20
```

```basic
' Ayrı G modeli ileride ayrıca seçilirse — ŞU AN KABUL EDİLMİŞ DEĞİL
BASE(d, A.G).sayac = 10
BASE(d, B.G).sayac = 20
' Ayrı modelde sırasıyla 10,20 okunurdu.
```

**Kritik ayrım:** `RENAME`, `ALIAS`, `PREFER` veya `EXCLUDE` **nesne kimliği değiştirmez**. `SayacA` ve `SayacB` isimleri aynı paylaşılan G'yi gösteriyor olabilir. İki ayrı sayaç istendiğinde yalnız yeniden adlandırma yetmez; fiziksel taban modeli değiştirilmelidir. `DIM SHARED` görevler arası ortak veri anlamına gelebilir; bunu `SHARED BASE` kalıtım sözdizimi olarak geriye dönük kanıt sayamayız. `SHARED BASE` kesinleşmiş kullanıcı komutu değildir.

### 4.1. Kurucu, yıkıcı ve virtual dispatch sözleşmesi

**T — Eski tek-G tasarımını uygulamak için önerilen ayrıntılar:**

1. En türemiş sınıf D, paylaşılan G kurucu argümanının nihai otoritesi olmalı. Açık G kurucusu sağlanmamışsa ve geçerli parametresiz kurucu varsa o çağrılır; yoksa derleme hatası.
2. Paylaşılan G kurucusu D nesnesinde tam **bir** kez; G yıkıcısı tam **bir** kez çalışmalı. A/B üzerinden ikinci kez çağrı yapılmamalı.
3. Yapıcıların deterministik sırası, taban bildirim sırası ve paylaşılan ata sırasıyla kural olarak belgelensin; yıkıcı sırası bunun tersini izlesin. Çok katlı graph için kesin lineerleştirme algoritması henüz verilmiyor; bu madde **A**.
4. `SUPER[A]` çağrısı, yanlışlıkla G'nin yeni ikinci kopyasını kurmaz. Tek-G'de elmas yol çözümü tip kimliği ve offset bilgisiyle yapılır.
5. `DELETE` ve taban görünümünden yıkım; gerçek en türemiş nesnenin tek kez silinmesini ve her alt nesnenin tek kez temizlenmesini sağlamalı.
6. Aynı imzalı virtual metotların A ve B yollarındaki dispatch belirsizse açık `OVERRIDE`/`PREFER` istenir; sessizce ilk yol seçilmez.
7. G'nin paylaşılacağı kalıtım hiyerarşisi kullanıcı açısından tahmin edilebilir olmalıdır; `BASE` yalnız erişim/görünüm aracıdır, yeni nesne oluşturmaz.

### 4.2. Nesne miras alma ile fiziksel paylaşmanın sınırı

- `CLASS D EXTENDS A,B` kalıtım sözleşmesidir.
- `PREFER A.M`, `RENAME B.M AS X`, `EXCLUDE B.M` üye arayüzü sözleşmesidir.
- `SUPER[A].M()` ve `BASE(d,A).M()` erişim/görünüm sözleşmesidir.
- Tek G / iki G ayrımı nesne yerleşimi sözleşmesidir.
- PUBLIC/PRIVATE/PROTECTED erişim yetkisi sözleşmesidir.
- VIRTUAL/OVERRIDE/FINAL dispatch/değiştirilebilirlik sözleşmesidir.

Bu altı eksen farklıdır; birini diğerinin yerinde kullanmak ABI ve güvenlik hatası üretir.

---

# II. FOR EACH / DO EACH ve iterator altyapısı


### K-01 güncellemesi — 30 Kasım 2026

Kullanıcının kabul ettiği ayrıntılı karar ekleri bu belgenin ilgili konu başlıklarının sonuna birebir kopyalanmıştır; tam metinler döngü/iterasyon ve typed pointer/RAW PTR tasarım belgelerinde de arşivlidir. Bağlayıcı çalışma kipleri şöyledir:

| Yazım | Değer davranışı | Kopya ve sorumluluk |
|---|---|---|
| `FOR EACH` | Döngü başlamadan öğe değerlerinin sığ snapshot'ı | Nesne öğesi nesne referansı olarak tutulabilir; derin kopya otomatik değildir. |
| `FOR EACH STATIC` | Kaynak üzerinde kopyasız dolaşım | Değişmezlik garantisi programcıda; raw pointer/FFI yazıları için takip/copy-on-write zorunluluğu yoktur. |
| `DO EACH` | Canlı kaynak/öğe davranışı | Sağlayıcı mutasyon kuralları geçerlidir. |

`FOR EACH SNAPSHOT` isteğe bağlı açıklayıcı yazım olarak anılsa da gerekli/yeni ayrı sözdizimi değildir. ARRAY/collection mevcut uygulamasındaki farklılık hata/uygulama işi olarak S-135'te izlenir.

### CALL(API), CALL(DLL), ALIAS ve SHADOW ayrımı

`CALL(API, ...)` ve `CALL(DLL, ...)` ayrı FFI çağrı sınıflarıdır; API çağrı yüzeyini tasarım belgelerinden düşürmek doğru değildir. İkisi de harici fonksiyon çağrısıdır; ilk belirteç çağrı türünü seçer. Canlı runtime/native FFI yolunda API kütüphane adı uzantısızsa `.dll` eklenir. İki biçim de library ve symbol sabitleri, ortak typed signature ve ABI argüman sınırını kullanır; daha geniş platform farkı varsayılmaz. Örnek ve parser/semantic uygulaması korunmalı; typed dönüş değeri ve hata davranışı ortak çağrı sözleşmesinde belgelenmelidir. `CALL(API)` güncel yüzey envanterinde tutulacak ve parity takibine eklenecek.

İki `ALIAS` kullanımı da aynı değildir: önişlemci `ALIAS` kaynak genişletme/takma ad kuralıdır; normal uXBasic `ALIAS name AS target` sembolü alternatif adla bağlar. `SHADOW` ise ad çakışmasında yerleşik/dış adı gölgeleme politikasıdır; hedef simgeyi başka ada bağlamaz. Bu nedenle üçü ayrı katman ve amaçtır; tek komut ailesi gibi birleştirilmez. `SHADOW` için henüz onaylı gramer yoksa mevcut kaynak yüzeyi varmış gibi gösterilmez.

## 5. İki ayrı iterasyon semantiği

**K (30.11.2026):** `FOR EACH` öğe değerlerinin sığ snapshot'ını alır. `FOR EACH STATIC` kopyalamadan dolaşır; kaynak değişmezliği programcı garantisidir. Semantic analiz doğrudan görülen kaynak atamasını, REDIM ve bilinen collection mutator çağrılarını hata yapar. Dolaylı/kanıtlanamayan çağrı, raw PTR ve FFI yazıları programcı garantisindedir; güvenli container/REF ömrü ve erişim sözleşmeleri yine uygulanır. `DO EACH` canlı okur. Hiçbir kip diğerine indirgenmez.

```basic
DIM a AS I32 = 10
DIM b AS I32 = 20
DIM c AS I32 = 30
FOR EACH x IN a, b, c
    PRINT x
    b = 99
NEXT
' 10,20,30 — skaler ifade listesi girişte değerlendirilir.
```

```basic
DIM a AS I32 = 10
DIM b AS I32 = 20
DIM c AS I32 = 30
DO EACH x IN a, b, c
    PRINT x
    b = 99
LOOP
' 10,99,30 — canlı listedeki ifade sıra geldiğinde değerlendirilir.
```

### 5.1. Sözdizimi aileleri

| Şekil | Örnek | Statü |
|---|---|---|
| Skaler liste, snapshot | `FOR EACH x IN a,b,c,d,e` ... `NEXT` | K/B; kaynak sayısında 3 sınırı yok |
| Skaler liste, live | `DO EACH x IN a,b,c,d,e` ... `LOOP` | K/B |
| Tek iterable | `FOR EACH x IN liste` ... `NEXT` | K/B |
| Tek canlı iterable | `DO EACH x IN liste` ... `LOOP` | K/B |
| Anahtar ve değer | `FOR EACH k,v IN sozluk` ... `NEXT` | B/T; iki farklı tip mümkündür |
| Çok kaynağı art arda birleştir | `FOR EACH x IN CHAIN(a,b,c)` ... `NEXT` | T; kütüphane işleci |
| Birden çok iterable'ı virgülle ayır | `FOR EACH x IN liste1,liste2` | **A:** Eski kılavuzda ret; CHAIN önerilir |

### 5.2. “İstediğin kadar EACH değişkeni” ayrımı

- `IN` **sonrası skaler kaynak ifadeleri** (`a,b,c,d,...`) keyfî üç eleman sınırına tabi olmamalı. Ancak derleyicinin bellek/kaynak limitleri normal biçimde geçerlidir.
- `EACH` **sonrası bağlama değişkenlerinin sayısı** kaynağın öğe deseniyle ilgilidir: LIST öğesi 1; indeks+öğe için 2; DICT için anahtar+değer 2. İleri user-defined iterator daha çok bileşen sunabilir; bu yeni iterator ABI kararıdır.
- Bağlama değişkenlerinin **aynı tipte olması gerekmez**. `DICT OF STRING,F64` için `k AS STRING`, `v AS F64` doğrudur.
- Skaler virgüllü listede tek öğe tipi olmalı veya kayıpsız ortak tipe yükseltme yapılabilmeli. `10,"abc",30` varsayılan olarak sessiz ANY'ye dönüşmez. Heterojenlik gerekiyorsa `ANY` açıkça yazılır.

```basic
' T — tipli liste
DIM sayilar AS LIST OF I32
FOR EACH x IN 1, 2, 3, 4, 5, 6
    PRINT x
NEXT

DIM sozluk AS DICT OF STRING, F64
FOR EACH k, v IN sozluk
    PRINT k; v
NEXT
```

### 5.3. Her veri türünde aynı sözleşme, farklı sağlayıcı

| Kaynak | FOR EACH snapshot | DO EACH live | Ayrıntı |
|---|---|---|---|
| Skaler ifade listesi | Her ifade başta bir kez | Sırası geldiğinde tekrar değerlendir | Değerler dönüş tipine göre saklanır |
| Dizi | Sığ öğe değerleri girişte yakalanır | Güncel öğe okunur | STATIC kopyasızdır; değişmezlik garantisi programcıda |
| REDIM'li dizi | Snapshot tutarlı kalır | Yeniden boyutlama etkisi açık tanımlı | Ham adres geçersizliği yönetilir |
| LIST | Öğelerin sabitlenmiş görünümü | Eklenen/silinen öğeler sağlayıcı kuralıyla | Kapanış garantisi |
| DICT | Girişte anahtar/değer görünümü | Canlı ekleme/silme ve sıra değişimi | Ekleme sırası/iterator kuşağı |
| SET | Girişte üyelik görünümü | Canlı üyelik değişimleri | Öğenin benzersizliği |
| STRING | Metin değerinin girişteki görünümü | Sağlayıcı canlı metin değişimini destekliyorsa | UTF birimi/Kod noktası/grapheme ayrımı |
| CLASS nesnesi | Öğeler sığ yakalanır; nesne referansı korunur | Kullanıcı iterator protokolü | MAGIC/provider arayüzü |
| STREAM | Sonlu tam sığ snapshot mümkünse | Doğal canlı akış | Sonsuz kaynakta FOR EACH reddedilir |

**K (30.11.2026):** Snapshot sığ değer kopyasıdır. Skaler değer değişikliği sonraki öğe okumalarını değiştirmez; OBJECT/CLASS öğesi referansı kopyalanabilir, nesne alanları derin kopyalanmaz. Derin kopya açık kütüphane işlemidir. `FOR EACH STATIC` kaynağı kopyalamadan dolaşır ve değişmezlik garantisini programcıya bırakır; `DO EACH` canlıdır. Güvenli sağlayıcılar kendi güvenlik sözleşmelerini korur.

### 5.4. BREAK, EXIT, CONTINUE, RETURN, ELSE

| Komut | FOR EACH | DO EACH | Iterator `Close` |
|---|---|---|---|
| `BREAK` | Hemen çık | Hemen çık | Tam bir kez |
| `EXIT FOR` | FOR ailesinden çık | Bu ailede geçersiz | Tam bir kez |
| `EXIT DO` | Bu ailede geçersiz | DO ailesinden çık | Tam bir kez |
| `CONTINUE` | Sonraki sabit öğe | Canlı kaynaktan sonraki öğe | Döngü sürerken kapanmaz |
| `RETURN` | Dış fonksiyondan dön | Dış fonksiyondan dön | Çıkarken tam bir kez |
| Hata/iptal | Kontrol akışı dışarı çıkar | Kontrol akışı dışarı çıkar | Kapanış garantisi |
| `ELSE` | Normal tüketim halinde (varsa) | Normal tüketim halinde (varsa) | BREAK halinde çalışmaz |

`CONTINUE`, kaynak indeksini/iterator konumunu aynı öğede bırakıp sonsuz tekrar üretmemeli. `BREAK` nedeniyle `ELSE` çalışmaması önceki korunmuş döngü kararıdır.

### 5.5. Canlı yapısal değişiklik ve eşzamanlılık

- `DO EACH` içinde yeni öğe eklenmesi *yeni öğenin mutlaka bir kez görüleceği* garantisini kendiliğinden vermez. Sağlayıcı sıralama ve generation sözleşmesi yazılmalı.
- Liste silme/yeniden ekleme, DICT rehash, dizi `REDIM` ve eşzamanlı mutasyon için `next`/konum/başarısızlık semantiği belirtilmeli.
- Kullanıcı sonsuza kadar yeni öğe üretebilir. Genel 40.000 tur sınırı eklenmez; açık limitler kendi bağlamındadır.
- `FOR EACH` gerçek snapshot yaratamayan, sonsuz veya ileriye açık STREAM üzerinde derleme ya da çalışma zamanı açıklayıcı hata üretmelidir; live'a sessiz geçiş yoktur.

### 5.6. Iterator protokolü (T, BSS P2'yle uyumlu)

```text
Iterator.Create(source, mode, requestedItemType) -> handle
Iterator.Next(handle) -> {hasItem, item/tuple, status}
Iterator.Close(handle) -> status

mode = SNAPSHOT | LIVE
metadata = ItemType / TypeRef / owner / generation / capabilities
```

Bu bir **MIR/runtime iç sözleşmesidir**, uXBasic'te bu isimlerle public komutların zaten mevcut olduğu iddia edilmez. Sahiplik, sıralama, eşzamanlılık, ömür ve Close hatası N04 ile ilişkilidir.

### 5.7. Çok boyutlu ARRAY ve iterator kararı

Eski §10.4 `FOR EACH`'i yalnız 1 boyutlu diziyle sınırlıyor; sonraki kullanıcı isteği her iterable için aynı iki semantiği hedefliyor. Burada **iterable olma** ile **otomatik çok boyutlu düzleştirme** aynı şey değildir. Çok boyutlu dizide `FOR EACH` doğrudan kabulü kesinleşmiş değildir. `FLATTEN(a)`/satır-major görünüm bir **T** tasarım alternatifi; şimdilik eski kısıt korunur, çok boyut desteği ayrıca doğrulanır.

---

# III. STRING, LEN ve Unicode

## 6. LEN iki amaçlı seçicili aile

**B:** `LEN(s)` eski metinlerde UTF-8 bayt uzunluğudur. `CPLEN(s, konum)` ise belirli UTF-8 kod noktasının *kaç bayt tuttuğunu* gösterir; `CPLEN(s)` toplam karakter sayımı şeklinde eski kılavuza aykırıdır.

**T — Sonraki tercih edilen yeni tek-fonksiyon tasarımı:**

```basic
DIM s AS STRING = "çağ😀"
PRINT LEN(s)             ' 9: eski UTF-8 bayt hesabı
PRINT LEN(UTF8, s)       ' 9: UTF-8 kod birimi
PRINT LEN(UTF16, s)      ' 5: UTF-16 kod birimi
PRINT LEN(UTF32, s)      ' 4: UTF-32 kod birimi
PRINT LEN(CODEPOINT, s)  ' 4: Unicode kod noktası
PRINT LEN(GRAPHEME, s)   ' 4: algılanan karakter kümesi
PRINT LEN(ASCII, "Hello")' 5
' LEN(ASCII, "çağ") -> temsil edilememe hatası
```

| Biçim | Ölçü | Örnek sonuç | Açıklama |
|---|---|---:|---|
| `LEN(s)` | UTF-8 bayt | 9 | Eski davranış; geriye uyumluluk |
| `LEN(UTF8,s)` | UTF-8 kod birimi | 9 | 1 birim = 1 bayt |
| `LEN(UTF16,s)` | UTF-16 kod birimi | 5 | 1 birim = 2 bayt |
| `LEN(UTF32,s)` | UTF-32 kod birimi | 4 | 1 birim = 4 bayt |
| `LEN(CODEPOINT,s)` | Unicode scalar/kod noktası | 4 | Grapheme ile aynı olmak zorunda değil |
| `LEN(GRAPHEME,s)` | Extended grapheme kümesi | 4 | Unicode veri/sürüm sözleşmesi gerekli |
| `LEN(ASCII,s)` | ASCII temsil birimi | 7 (`"Merhaba"`) | ASCII dışı metin için sessiz kayıp yok |
| `CPLEN(s,konum)` | Belirli UTF-8 karakterinin bayt genişliği | 1–4 | Eski ayrı işlev; korunması önerilir |
| `LEN(BYTES,UTF16,s)` | Kodlanmış bayt hesabı | 10 | Üç parametreli ileri öneri; şart değil |

`"çağ😀"` UTF-8 9 bayt, UTF-16 5 kod birimi, UTF-32 4 kod birimi, 4 Unicode kod noktası ve 4 grapheme kümesinden oluşur. `"e" + birleşen akut aksan` örneği 2 kod noktası fakat tipik olarak 1 grapheme'dir.

### 6.1. Dönüşüm, indeksleme ve tampon sözleşmesi

- `LEN(UTF16,s)` sonucu **bayt sayısı değildir**. BOM ve NUL bitişi ayrıca belirtilmedikçe 5 kod birimi = 10 kodlanmış veri baytıdır.
- `WSTRING`, Windows ABI ile UTF-16 aktarımı için ayrı modeldir; `STRING` için NUL byte ilk göründüğü yerde otomatik bitiş kabul edilmez.
- `LEFT/RIGHT/MID/INSTR` eski indeksleme biçimini kendiliğinden değiştirmez; Unicode birimli yeni varyantlar ancak bütün altı motor eşitlendiğinde ve kod noktası sınırı güvenliği tanımlandığında eklenir.
- Geçersiz UTF-8 için politika (hata mı, replacement mı) ve normalleştirme/Unicode sürümü **A**.
- Her STRING'e 4 bayt zorunlu karakter sayacı ekleme fikri kabul edilmiş değildir; mutasyonda önbellek geçersizliği ve UTF-8'de rastgele erişim O(n) maliyeti vardır. İsteğe bağlı indeks/caching ayrı ölçülür.
- `BYTELEN(s)`, `GRAPHEMELEN(s)` gibi diğer isimler öneri olarak kalır; aynı işi yapan çoklu yerleşik isim yerine `LEN(mode,s)` tercih edilmiştir. `CPLEN(s,konum)` farklı görevli olduğu için otomatik kaldırılmaz.

---

# IV. Koleksiyonlar, ANY, OBJECT ve kapasite

## 7. Tipli koleksiyon bildirimleri

**T — Kanonik hedef yazımlar:**

```basic
DIM sayilar AS LIST OF I32
DIM etiketler AS SET OF STRING
DIM olcumler AS DICT OF STRING, F64
DIM nesneler AS LIST OF OBJECT
DIM karisik AS LIST OF ANY
```

`I32 OF LIST` veya `STRING,F64 OF DICT` seçeneği dilbilgisinde `AS`, çoklu parametre ve iç içe tipleri gereksiz karıştırır. Bu yüzden yeni yazım `LIST OF T`, `DICT OF K,V`, `SET OF T` olsun.

```basic
' T — iç içe generic, parser'ın tür parametrelerini gruplayabilmesi gerekir
DIM deneyler AS LIST OF DICT OF STRING, F64
DIM karma AS LIST OF ANY
```

| Tür | Tip parametreleri | Öğe/anahtar modeli | Not |
|---|---:|---|---|
| `LIST OF T` | 1 | T öğeleri, sıralı | Nesne de taşır |
| `DICT OF K,V` | 2 | K anahtar, V değer | Eski çekirdek DICT string anahtarlı |
| `SET OF T` | 1 | T benzersiz öğe | EQ/HASH sözleşmesi şart |
| `LIST OF OBJECT` | 1 | Nesne referansları | `OBJECT` ≠ `ANY` |
| `LIST OF ANY` | 1 | Tür etiketi + değer/başvuru | Evrensel 16 bayt garantisi yok |
| Eski `LIST` | 0 görünür | Eski handle/API | Otomatik `LIST OF ANY` eşlemesi onaylanmadı |

### 7.1. Çekirdek koleksiyon komut/fonksiyon envanteri

| LIST | DICT | SET |
|---|---|---|
| `LISTNEW()` | `DICTNEW()` | `SETNEW()` |
| `LISTLEN(l)` | `DICTLEN(d)` | `SETLEN(s)` |
| `LISTGET(l,i)` | `DICTGET(d,k)` | `SETHAS(s,x)` |
| `LISTSET(l,i,v)` | `DICTSET(d,k,v)` | `SETADD(s,x)` |
| `LISTADD(l,v)` | `DICTHAS(d,k)` | `SETREMOVE(s,x)` |
| `LISTREMOVE(l,i)` | `DICTCLEAR(d)` | `SETCLEAR(s)` |
| `LISTCLEAR(l)` | — | — |

> **Ad uyarlaması:** Önceki belgelerde `LIST_NEW` / `LISTNEW` ikisi de görüldü. Çekirdek komut adı içinde `_` kullanılmaması kuralıyla kanonik hedef `LISTNEW`/`DICTNEW`/`SETNEW`'dir; eski runtime/FFI sembol adı ayrıca kalabilir. Yukarıdaki tablo, doğrulanmış public API listesi değil **eski API ailesinin hedef tek ad listesi**dir.

```basic
' B/T — çekirdek işlevli liste
DIM l AS LIST OF I32 = LISTNEW()
LISTADD l, 5
LISTADD l, 8
PRINT LISTLEN(l)          ' 2
PRINT LISTGET(l, 0)       ' I32 5 olmalı
LISTSET l, 1, 9
LISTREMOVE l, 0
LISTCLEAR l
```

```basic
' T — nesne yönelimli kolaylık arayüzü (çekirdek zorunlu değil)
DIM l AS LIST OF I32
l.Add(5)
PRINT l(0)
l(0) = 6
```

`uxcollections` gibi daha geniş kütüphane; push/get/set, insert, extend, slice, sort/reverse, unique, clone, istatistik ve metin işlemleri sunabilir. Bunların hepsinin çekirdek keyword olması gerekmez. `U64` handle taşıyan FFI çağrısı gerçek generic `LIST OF T` ile otomatik eşitlenmez.

### 7.2. OBJECT, ANY, değer ve sahiplik

```basic
' T — OBJECT listesinde farklı nesne tipleri
DIM tum AS LIST OF OBJECT
tum.Add(NEW Balik())
tum.Add(NEW Motor())

' T — ANY listesinde nesneler ve skalerler
DIM veri AS LIST OF ANY
veri.Add(10)
veri.Add("Metin")
veri.Add(3.14)
```

`OBJECT`: sınıf nesnesi/başvurusu. `ANY`: tip kimliği ve gerektiğinde sahiplik/boxing mekanizması gerektiren genel değer. `LIST OF Balik` türemiş uyumlu nesneleri kabul edebilir; tipli sayı listesi yanlış öğeyi derleme zamanında reddetmelidir. Çoklu kalıtımda nesne referansı taban görünümüne uyarlanırken doğru offset/vtable seçilmelidir. `ANY` için 16 bayt/öğe, `LIST OF I32` için kesintisiz 4 bayt/öğe gibi tekil yerleşim iddiaları ancak ilgili runtime sağlayıcıyla doğrulanınca garanti edilebilir.

### 7.3. Koleksiyonların sınırları ve çok boyutlu dizi

| Yapı | Sınır / hedef | Durum |
|---|---|---|
| `ARRAY` | Eski kılavuzda **en fazla 255 boyut** | B — kaynakta kanıtlanmadı |
| `DIM a(10)` | Alt sınır 0 kabulüyle 11 öğe | B |
| `DIM a(alt TO ust)` | Kullanıcı alt sınır seçer | B |
| ARRAY bellek düzeni | Row-major, son boyut bitişik | B |
| `LBOUND(a,d)`, `UBOUND(a,d)` | Boyut argümanı 1 tabanlı | B |
| `REDIM PRESERVE` | Dinamik bellek yeniden yerleşebilir | B/K |
| LIST öğe sayısı | Sağlayıcı/indeks ve bellek limitine bağlı | A |
| DICT/SET kapasitesi | Sağlayıcı/indeks ve bellek limitine bağlı | A |
| `MAXRANK` / `MAXCOUNT` | TYPEINFO üzerinden sorgulama önerisi | T; public API değil |

255 boyut, toplam eleman sınırı **değildir**. Tüm boyut uzunluklarının çarpımı hedef adres alanına sığmalıdır. `REDIM` ile ham adresin geçersizleşmesi ayrıca denetlenmelidir.

```basic
DIM m(2, 3) AS I32
PRINT LBOUND(m, 1)
PRINT UBOUND(m, 2)
' T: TYPEINFO(ARRAY).MAXRANK gibi runtime/derleyici sınır sorgusu
```

### 7.4. Anahtar eşitliği, hash, sıra ve NULL

- DICT'in eski çekirdek biçiminde STRING anahtar ve ekleme sırası korunur. Genel `DICT OF K,V` için hash/eşitlik/anahtar ömrü ve NaN gibi özel değerlerin kararlılığı gereklidir.
- `SET OF T` için `EQ` ve `HASH` birbirine uygun olmalıdır; eşit nesneler eşit hash vermeli.
- `LIST` üzerinde öğe sırası ekleme sırasıdır; `DICT` sağlayıcısında eski ekleme sırası kararını değiştirmek otomatik değildir.
- Eksik anahtar, boş değer, `OPTION OF V`, `RESULT` ve SQL NULL üç ayrı durumdur; sessizce `0` veya `""` yapılmamalı.

---
# V. Sayısal tipler, TipN, BIGI ve dönüşüm

## 8. Kanonik sayısal tür matrisi

### 8.1. Normal sabit genişlikli tamsayılar

| Tip | Bit | İşaret | Matematiksel aralık | Depolama |
|---|---:|---|---|---:|
| `I8` | 8 | İşaretli | -128 … 127 | 1 bayt |
| `U8` | 8 | İşaretsiz | 0 … 255 | 1 bayt |
| `I16` | 16 | İşaretli | -32768 … 32767 | 2 bayt |
| `U16` | 16 | İşaretsiz | 0 … 65535 | 2 bayt |
| `I32` | 32 | İşaretli | -2147483648 … 2147483647 | 4 bayt |
| `U32` | 32 | İşaretsiz | 0 … 4294967295 | 4 bayt |
| `I64` | 64 | İşaretli | -9223372036854775808 … 9223372036854775807 | 8 bayt |
| `U64` | 64 | İşaretsiz | 0 … 18446744073709551615 | 8 bayt |

```basic
DIM a AS I8 = -128
DIM b AS U32 = 4294967295
DIM c AS I64 = -100
DIM d AS U64 = 18446744073709551615
```

Tamsayı literal çözümlemesi, `U64` en üst sınırını `I64` üzerinden taşırarak okumamalı. Bağlam ve literal çözücü önce kayıpsız değeri belirlemeli. Derleme zamanı BIGI tabanlı sabit hesaplama **T** uygulama seçeneğidir.

### 8.2. Kayan nokta ve geniş tamsayılar

| Tip | Ana görev | Özel değer | Yerleşim/uyarı |
|---|---|---|---|
| `F32` | 32-bit ikili kayan nokta | NaN, +INF, -INF | 4 bayt |
| `F64` | 64-bit ikili kayan nokta | NaN, +INF, -INF | 8 bayt |
| `F80` | Genişletilmiş kayan nokta | NaN, ±INF | Eski hedef: 10 bayt payload, 16 bayt align/stride |
| `F128` | 128-bit kayan nokta | NaN, ±INF | Yazılım/uygun backend; F64'e sessiz indirme yok |
| `BIGI` / `BIGINT` | Keyfî büyüyebilen kesin tamsayı | Doğrudan TipN sentineli değil | Dinamik kaynak yönetimi |
| `BIGF` | Büyük hassasiyetli kayan nokta | Kendi runtime sözleşmesi | Kesin ayrıntılar A |
| `BIGD` | Büyük/ondalık sayı | Ondalık hassasiyet ve yuvarlama | Kesin ayrıntılar A |
| `BALL` | Aralık hesaplama | Aralık durumları | Kapsayıcı aşağı/yukarı yuvarlama gerekebilir |

**K/E — Sonradan kesinleşen dışlama:** `I128`, `U128`, `I128N`, `U128N` ve `F32N/F64N/F80N/F128N` **çekirdek tip olarak eklenmez**. `I128`/`U128` bir önceki geçici öneride yer almış olsa da kullanıcının son seçimi 64 bitin ötesinde **BIGI**'dir. Bu değişiklik ileride gerçek ihtiyaç doğarsa ayrıca yeniden tartışılabilir; şu an uygulanacak iş değildir.

### 8.3. N tamsayı ailesi ve sentinel tabloları

**B/R:** N tamsayılar normal türle aynı bayt sayısını kullanır, uç bit desenleri NaN/INF için ayrılır.

| Tip | NaN kodu | +INF kodu | -INF kodu | Sonlu sayı aralığı |
|---|---:|---:|---:|---|
| `I8N` | -128 | 127 | -127 | -126…126 |
| `I16N` | -32768 | 32767 | -32767 | -32766…32766 |
| `I32N` | -2147483648 | 2147483647 | -2147483647 | -2147483646…2147483646 |
| `I64N` | MIN | MAX | MIN+1 | MIN+2…MAX-1 |
| `U8N` | 255 | 254 | Yok | 0…253 |
| `U16N` | 65535 | 65534 | Yok | 0…65533 |
| `U32N` | 4294967295 | 4294967294 | Yok | 0…4294967293 |
| `U64N` | MAX | MAX-1 | Yok | 0…MAX-2 |

**Örnek / raporlanan hedef:**

```basic
DIM a AS I32N = 2147483000
DIM b AS I32N = 1000
PRINT a + b                      ' +INF
DIM z AS I32N = 0
PRINT I32N(5) \ z               ' +INF
PRINT z \ z                     ' NAN
DIM n AS I32N = NAN
PRINT n + I32N(1)                ' NAN
PRINT ISNAN(n)                  ' TRUE
```

Bit gösterimi matematiksel sıralama değildir: NaN, MIN bit desenini kullansa da gerçek `-INF`'den küçük sayılmaz. `U*N` negatif sonsuzluğu saklayamaz, aşağı yöndeki sonuç NaN olarak raporlanır. Ek bayt/flag gerekmemesi, her işlemde ek komut gerekmemesi anlamına gelmez; rapordaki yaklaşık I32N toplama 14 komut / I32 toplama 1 komut karşılaştırması **yeniden ölçülmemiştir**.

### 8.4. TipN özel değer işlemleri

| İşlem | İşaretli N sonucu | İşaretsiz N için not |
|---|---|---|
| `NAN + x` | NAN | NAN |
| `INF + 5` | +INF | +INF |
| `-INF + 5` | -INF | -INF yok |
| `INF + (-INF)` | NAN | -INF yok |
| `INF - INF` | NAN | NAN |
| `INF * 0` | NAN | NAN |
| `INF * (-2)` | -INF | Negatif matematiksel sonuç için NAN |
| `5 \ 0` | +INF | +INF |
| `-5 \ 0` | -INF | Girdi -5 işaretsizde zaten geçersiz |
| `0 \ 0` | NAN | NAN |
| `INF \ INF` | NAN | NAN |
| `x MOD 0` | NAN | NAN |
| `INF MOD 3` | NAN | NAN |
| Sonlu üst taşma | +INF | +INF |
| Sonlu alt taşma | -INF | NAN |

**T — İlgili operandların N türünde olduğu bağlamlarda bu sonuçlar geçerlidir.** Sıradan `I32(5) \ I32(0)` işlemi otomatik TipN'ye geçmez. Bir N operandıyla karışık işlemde `T+TN` bağlamı ve ortak sonuç tipi önceden belirlenir; yanlış erken doygunluk yapılmaz.

### 8.5. NaN, INF ve BOOLEAN karşılaştırmaları

| İfade | Sonuç |
|---|---|
| `NAN = NAN` / `NAN == NAN` | `FALSE` |
| `NAN <> NAN` | `TRUE` |
| `NAN < 0`, `NAN > 0`, `NAN <= 0`, `NAN >= 0` | `FALSE` |
| `ISNAN(NAN)` | `TRUE` |
| `ISINF(NAN)` | `FALSE` |
| `ISFINITE(NAN)` | `FALSE` |
| `-INF < -10` | `TRUE` |
| `INF > 10` | `TRUE` |
| `ISFINITE(5)` | `TRUE` |

`ISNAN`, `ISINF`, `ISFINITE` sınıflandırma işlevleridir. Eski rapordaki `ISANY` adı `ANY` türüyle çakışabilecek kadar belirsizdir; `ISNONFINITE(x)` daha açık bir **T** adıdır, ancak yeni komut eklenmiş sayılmaz. `IS.I32N(x)` tür sorgusu; NaN olup olmadığının testi değildir. NaN için dilin sıradan `EQ/HASH` sözleşmesi, DICT/SET anahtarları bağlamında ayrıca çözümlenmelidir.

### 8.6. N tiplerinin kapsamı

| Kullanım | Rapordaki durum | Hedefe ilişkin değerlendirme |
|---|---|---|
| Aritmetik ve karşılaştırma | Var | Korunur |
| `ISNAN/ISINF/ISFINITE` | Var / geniş tiplerde eksikler | Genişletilir |
| Bit ve mantık işleçleri | Reddedilir | Yasak korunur; ham bit erişimi ayrı |
| FOR sayacı | Reddedilir | Başlangıçta ret; ileride sonluluk denetimi ile olabilir |
| SELECT CASE | Reddedilir | Özel değer desenleri netleşmeden açılmaz |
| Dizi indeksi | Reddedilir | Ancak sonluluk + aralık denetimiyle ileride açılabilir |
| INPUT | Reddedilir | Tipli VAL/okuma bağı kurulduktan sonra |
| METHOD/FUNCTION parametresi | Reddedilir | **T:** Birinci sınıf tip olabilmesi için desteklenmeli |
| Fonksiyon dönüşü | Reddedilir | **T:** Desteklenmeli |
| LIST/ARRAY/TYPE alanı | Belirgin rapor kanıtı yok | **T:** TypeRef ve sahiplik sonrası desteklenmeli |
| FFI | Sentinel kontrolü raporlanmış | BYVAL/BYREF/STRUCT/callback ayrıca doğrulanmalı |

## 9. Tek tip işlem çözümleme sırası

**T — Bütün motorların izlemesi gereken kavramsal sıra:**

```text
Kaynak literal/operand türü
  -> tip ve işaret aralığı
  -> ortak işlem türü / geçerli overload
  -> özel değer denetimi (N türleri ve F ailesi)
  -> işlemi kayıpsız veya yeterli ara hassasiyetle değerlendir
  -> sonuç türündeki yuvarlama / taşma politikası
  -> atama varsa ayrı hedef tür dönüştürmesi
  -> hata / diagnostic / kaynak temizleme
```

`DIM z AS BIGI = a*b` yazımında `a*b` önce U64'te gerçekleştirilmişse BIGI sonradan kaybedilen bitleri düzeltemez. Kayıpsız hesap isteyen kullanıcı işlemin önünde `BIGI(a)*BIGI(b)` yapar.

### 9.1. Karma işaretli ve işaretsiz türler: değer aralığı kapsaması

| Operand çifti | Kayıpsız ortak **operand** türü adayı | Sonuç taşma garantisi? |
|---|---|---|
| `I8`, `U8` | `I16` | Hayır, örneğin iki uç değerin toplamı ayrıca taşabilir |
| `I16`, `U16` | `I32` | Hayır |
| `I32`, `U32` | `I64` | Hayır |
| `I64`, `U64` | Sabit genişlikli uygun tür **yok** | BIGI ancak **açıkça** seçilirse |
| `U64`, `U64` | U64 | Çarpım/toplam yine taşabilir |
| `I64`, `BIGI` | BIGI | Büyük sayı kaynak sınırı geçerlidir |

Bu tablo, daha önce tartışılan `I128`'i zorunlu kılmaz. `I64+U64` tüm girişlerde negatif veya büyük pozitif sonuç verebilir; 64-bit bir tür hepsini karşılayamaz. **Açık BIGI dönüştürmesi** bu problemi çözer; gizlice BIGI'ye terfi tercih edilmez.

```basic
DIM a AS I64 = -100
DIM b AS U64 = 18446744073709551615
' PRINT a + b  -> genel kayıpsız 64-bit çözüm yok: hata / açık tür seçimi gerekir
DIM sonuc AS BIGI = BIGI(a) + BIGI(b)
' 18446744073709551515
```

**A:** Küçük tamsayıların `I8+I8` gibi kendi genişliğinde mi yoksa önce I32'de mi hesaplandığı kaynak/test üzerinden ayrıca kesinleştirilmelidir. Bu yapılmadan `I8(127)+I8(1)` her motorda mutlaka -128 verir diye bağlayıcı iddia yapılamaz.

### 9.2. Karışık T ve TN aritmetiğinde erken doygunluk hatası

```basic
DIM a AS I8 = 127
DIM b AS I8N = -1
PRINT a + b                  ' Matematiksel sonuç 126; I8N içinde sonlu
```

**Yanlış:** `a` önce I8N'ye doygunlaşır (`+INF`), ardından + (-1) yine +INF olur. **Doğru T önerisi:** Özel değer olmayan iki girdiyi kesin/kapasiteli ara hesapla; **sonuç** I8N aralığına sığıyorsa 126 olarak kaydet. Tek başına `I8(127) -> I8N` dönüşümünün davranışı eski K-E raporunda `TIPN_SATURATE` uyarılı doygunluk iken, sonraki değerlendirme `6106` checked dönüştürme öneriyor. Bu iki davranış **çelişkidir; tek başına dönüşüm için nihai karar A'dır**. Karışık aritmetik için erken doygunluğun yanlış sonuç verdiği örnek reddedilemez.

### 9.3. BIGI kullanımının açıkça standartlaştırılması

```basic
DIM a AS U64 = 10000000000
DIM b AS U64 = 10000000000
DIM dogru AS BIGI = BIGI(a) * BIGI(b)
' 100000000000000000000

DIM riskli AS BIGI = a * b
' a*b önce U64'te yapılırsa taşma olabilir; öngörülen tek güvenli yazım değildir.
```

`BIGI` sıradan keyfî hassasiyetli tamsayıdır; `NAN`, `INF` depolayan `BIGIN` gibi yeni tip bu metinlerde kararlaştırılmamıştır. Bu nedenle `I64N + U64N` için hem tam değer hem N özel değer garantisi sunacak örtük BIGI dönüşümünden söz edilemez. Gerektiğinde önce `ISFINITE` ve açık dönüşüm uygula; özel değerleri ayrı hata/OPTION/RESULT yolunda işle.

### 9.4. Normal tamsayı, TipN ve IEEE ailesinin çakışmaması

| Boyut | Normal I/U | I/U-N | F32–F128 | BIGI |
|---|---|---|---|---|
| Fiziksel üst/alt taşma | Aritmetik politikasına bağlı | +INF/-INF veya NAN | IEEE benzeri özel değer | Yalnız kaynak/bellek sınırı |
| 0'a bölme | Hata | N özel değer | NaN/INF | Hata |
| NaN depolama | Hayır | Sentinel | IEEE | Hayır |
| İşlem hassasiyeti | Tam, taşmaya kadar | Tam, sonlu aralıkta | Sınırlı binary hassasiyet | Tam, kaynak sınırına kadar |
| Yuva/heap | Sabit | Sabit | Sabit/yazılım runtime | Yönetilen/dinamik |
| OVERFLOW seçeneği | Uygun | Etkilemez | Etkilemez | Etkilemez |

---

# VI. Yuvarlama: INT, FIX, CINT, CLNG ve ROUND

## 10. İşlem aileleri kesin ayrılır

1. **Parçalama:** `VALI32("12")` metni tam sayı olarak okur; kesirli metni otomatik yuvarlamaz.
2. **Matematiksel yuvarlama:** `ROUND(x,kip)` girişin türünde tam sayıya eşdeğer değer üretir.
3. **Klasik BASIC dönüşümü:** `INT`, `FIX`, `CINT`, `CLNG` **I32** döndürür (son P4 raporu).
4. **Açık tür dönüşümü:** `I8(x)…U64(x)` kesri sıfıra doğru keser ve hedef aralığı denetler.
5. **Kayan nokta hassasiyet dönüşümü:** `F32/F64/F80/F128`, `CSNG`, `CDBL` hedef hassasiyetinin yuvarlamasını yapar; her durumda kayıpsız değildir.
6. **Aritmetik taşma:** Dönüşüm aralık hatasından farklıdır; tip ve overflow politikası üzerinden çözülür.

## 11. Beş yuvarlama kipi

| Kip | Kesin tanım | `2.5` | `3.5` | `-2.5` | `-3.5` |
|---|---|---:|---:|---:|---:|
| `EVEN` | En yakına, tam eşit uzaklıkta **çift** | 2 | 4 | -2 | -4 |
| `AWAY` | En yakına, tam eşitlikte **sıfırdan uzağa** | 3 | 4 | -3 | -4 |
| `TRUNC` | Kesri sıfıra doğru at | 2 | 3 | -2 | -3 |
| `FLOOR` | Negatif sonsuza doğru | 2 | 3 | -3 | -4 |
| `CEIL` | Pozitif sonsuza doğru | 3 | 4 | -2 | -3 |

`AWAY` daima sıfırdan uzaklaştırma değildir: `ROUND(2.1,AWAY)` 2 olur; yalnız tam yarım durumunda uzağı seçer. `EVEN` bağımsız `EVEN(x)` fonksiyonu olarak tanımlanmaz; `ROUND` kipi olur. Kip adlarının bağlamsal çözümü, lexer'da global reserved word sayısını artırmamalıdır.

### 11.1. ROUND sözdizimi ve sonuç tipi

```basic
' T — yeni yuvarlama yüzeyi
ROUND(x)               ' varsayılan EVEN önerisi
ROUND(x, EVEN)
ROUND(x, AWAY)
ROUND(x, TRUNC)
ROUND(x, FLOOR)
ROUND(x, CEIL)
```

- `ROUND(F64)` -> F64; `ROUND(F32)` -> F32. Sayısal olarak tam sayı değer, fakat sonuç tipi kayan nokta kalır.
- `ROUND(I64)` -> I64, değişmeden; sıradan tamsayı üzerinde yuvarlama işlem yapmaz.
- `ROUND(BIGI)` -> BIGI, değişmeden (**T**, generic overload kabulüne bağlı).
- `ROUND(F64(3000000000.4))` sonucu F64 3000000000; `CINT(...)` I32'ye sığmadığından 6106.
- NaN -> NaN; INF -> INF; signed zero korunması önerilir.
- `ROUND(x,basamak,kip)` (ondalık hane) **bu çekirdek sözleşmesinin dışındadır**; `BIGD` ile karıştırılmamalıdır.

### 11.2. Tam örnek sonuç tablosu

| `x` | `INT(x)` | `FIX(x)` | `CINT(x)` | `CLNG(x)` | `ROUND(x,EVEN)` | `ROUND(x,AWAY)` | `ROUND(x,TRUNC)` | `ROUND(x,FLOOR)` | `ROUND(x,CEIL)` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 |
| 2.5 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 3 |
| 2.9 | 2 | 2 | 3 | 3 | 3 | 3 | 2 | 2 | 3 |
| 3.5 | 3 | 3 | 4 | 4 | 4 | 4 | 3 | 3 | 4 |
| -2.1 | -3 | -2 | -2 | -2 | -2 | -2 | -2 | -3 | -2 |
| -2.5 | -3 | -2 | -2 | -2 | -2 | -3 | -2 | -3 | -2 |
| -2.9 | -3 | -2 | -3 | -3 | -3 | -3 | -2 | -3 | -2 |
| -3.5 | -4 | -3 | -4 | -4 | -4 | -4 | -3 | -4 | -3 |

**Sonuç tipi farkı:** İlk dört eski fonksiyon I32; ROUND sonucu girişin sayısal tipidir. Büyük sayılarda ikisi aynı dönüşüme indirgenemez.

### 11.3. Fonksiyon / tür karşılıkları, tarihsel BASIC uyumluluğu

| Yazım | uXBasic sonucu | Kural | Durum |
|---|---|---|---|
| `INT(x)` | I32 | FLOOR | R/P4 korunur |
| `FIX(x)` | I32 | TRUNC | R/P4 korunur |
| `CINT(x)` | I32 | EVEN | R/P4 korunur |
| `CLNG(x)` | I32 | EVEN | R/P4 korunur; ad korunur |
| `CSNG(x)` | F32 | Hedef F32 hassasiyeti | B/R |
| `CDBL(x)` | F64 | Hedef F64 hassasiyeti | B/R |
| `I8(x)` | I8 | TRUNC + aralık | B/R |
| `U8(x)` | U8 | TRUNC + aralık | B/R |
| `I16/I32/I64(x)` | İlgili I | TRUNC + aralık | B/R |
| `U16/U32/U64(x)` | İlgili U | TRUNC + aralık | B/R |
| `I8N…U64N(x)` | İlgili N | N özel durum/dönüşüm | B/R; T→TN tekil çatışması A |
| `F32/F64/F80/F128(x)` | İlgili F | Hedef binary hassasiyet | B/T; F80/F128 bazı motorlarda eksik |
| `ROUND(x)` | Girdinin sayısal tipi | EVEN | T — en yeni teklif |
| `ROUND(x,kip)` | Girdinin sayısal tipi | Seçilen beş kip | T |
| `CBYT(x)` | Yok | Yeni işlev eklenmez; I8/U8 açık | E/T |
| `CSGN(x)` | Yok | Belgeye göre muhtemelen `CSNG` yazım karışıklığı | E/T |
| `SGN(x)` | I32 | İşaret sınıflandırması, yuvarlama değil | B |

`LONG`, `SINGLE` gibi adlar uXBasic'in kanonik tip adı değildir. `CLNG`'nin `LONG` kökenli olması I64 dönmesini zorunlu kılmaz; son P4 raporu I32 dönüş tipini yazıyor. Yeni kodda genişlik açık tip adıyla seçilir.

### 11.4. Sıfır, NaN, INF ve çok büyük sayılar

| Girdi | INT/FIX/CINT/CLNG | ROUND(F türü) |
|---|---|---|
| +0.0 | I32 0 | +0.0 korunur (T) |
| -0.0 | I32 0 | -0.0 korunur (T) |
| NAN | 6104 | NAN |
| +INF | 6104 | +INF |
| -INF | 6104 | -INF |
| Sayı yuvarlandıktan sonra I32 dışında | 6106 | Geçerli sonlu F olabilir |

`FIX/I32(x)` gibi işlemler `-0.9` için sıfır üretir. `U8(-0.9)=0` matematiksel olarak geçerlidir, çünkü **önce kesme, sonra aralık** uygulanır. Buna karşılık `U8(-1.0)` 6106 üretir. `INT(-0.9)=-1` verir.

### 11.5. En büyük sınırda yarım değerin doğruluğu

| İfade | Beklenen sonuç |
|---|---|
| `CINT(2147483647.4)` | 2147483647 (kaynak gerçekten bu değeri temsil ediyorsa) |
| `CINT(2147483647.5)` | 6106 |
| `CINT(-2147483648.5)` | -2147483648 |
| `INT(-2147483648.5)` | 6106 |
| `FIX(-2147483648.9)` | -2147483648 |
| `I8(127.9)` | 127 |
| `I8(128.0)` | 6106 |
| `U8(-0.9)` | 0 |
| `U8(-1.0)` | 6106 |

**T:** Önce matematiksel yuvarlanmış tam sonucu hesapla, sonra tam aralıkla karşılaştır. I64/U64 sınırlarında F64 `lo±0.5`/`hi±0.5` hesabı aralık ayrımı için güvenilir değildir. Yüksek hassasiyetli kaynak değerini F64'e indirmeden aralık denetle.

## 12. Tamsayı bölmesi, MOD, kuvvet ve uç değerler

| İfade | Beklenen değer | Açıklama |
|---|---:|---|
| `7 \ 2` | 3 | Bölüm TRUNC |
| `-7 \ 2` | -3 | Sıfıra doğru |
| `7 \ -2` | -3 | Sıfıra doğru |
| `-7 \ -2` | 3 | Sıfıra doğru |
| `7 MOD 2` | 1 | Kalan |
| `-7 MOD 2` | -1 | Bölünenin işaretini izler |
| `7 MOD -2` | 1 | Bölünenin işaretini izler |
| `-7 MOD -2` | -1 | Bölünenin işaretini izler |
| `0 \ 0` normal I/U | Hata | TipN davranışı değil |

İnvariant: `a = (a \ b)*b + (a MOD b)`, `b ≠ 0` ve işlemler yeterli ara aralıkta değerlendirilir. Normal I/U `MIN / -1` matematiksel taşması, sıfıra bölmeden ayrı hata/mod olayına bağlanır. `/` gerçek bölme ve `\` tamsayı bölmesi ayrımı korunur; `/` sonucunun kesin tip çözümü mevcut operatör envanteriyle çapraz doğrulanmadan değiştirilmez.

---

# VII. Aritmetik taşma, dönüşüm ve hassasiyet sözleşmesi

## 13. WRAP, CHECKED ve SATURATE seçenekleri

| Politika | Anlamı | I8 türünde 120+20 işlemi **I8 genişliğinde** yapılırsa |
|---|---|---|
| `WRAP` | Mod 2^N; signed için ikiye tümleyen yorum | -116 |
| `CHECKED` | Aralık dışı aritmetik sonucu hata | Hata |
| `SATURATE` | Sonlu sınırda tut | 127 |

**B:** `U32` ile `U32` aritmetiğinde mod 2^32 kuralı korunmuş karardır. **T:** İşaretli normal tipler için WRAP varsayılanı ve alternatif CHECKED önerilmiş; kaynak/motor doğrulanmadan yeni K kararı sayılmaz. SATURATE ilk aşamada zorunlu değildir ve kullanıcı onayı olmadan sessiz varsayılan yapılmaz.

```basic
' T — önerilen derleyici seçeneği, henüz uygulanmış sözdizimi değil
OPTION OVERFLOW WRAP
OPTION OVERFLOW CHECKED
' OPTION OVERFLOW SATURATE  ' ileriye bırakılmış alternatif
```

**Sınır:** OPTION OVERFLOW yalnız normal sabit genişlikli tamsayı aritmetiğini etkiler. Şunları **etkilemez:** `I32(x)`/`CINT(x)` dönüşüm denetimi, TipN sentinel kuralları, F32/F64 IEEE davranışı, BIGI hesaplamaları veya bitwise semantik. Seçenek derleme zamanında kaynak/modül kapsamına bağlı olmalı, başka modüldeki fonksiyon davranışını sessiz değiştirmemeli.

### 13.1. İşlem türü ile atama türünü ayır

```basic
DIM a AS I8 = 120
DIM b AS I8 = 20
DIM x AS I32 = a + b
' Eğer ortak işlem türü I32 ise x=140.

DIM y AS I8 = I8(a + b)
' Hesap I32'deyse I8(140) -> 6106.
```

Bir önceki taslaktaki `I8: 127+1 -> -128` anlatımı, **işlem gerçekten I8'de gerçekleşiyorsa** doğrudur; bütün küçük tamsayı ifadeleri için otomatik sonuç değildir. Önce ortak aritmetik türü, sonra aritmetik overflow, sonra hedefe dönüşüm denetimi gelir.

### 13.2. Bir türün en küçük değerinde -1 ile bölme, ABS ve tekil eksi

| Olay | WRAP | CHECKED | SATURATE (ileri) |
|---|---|---|---|
| I32 MIN / -1 | I32 MIN | Aritmetik taşma | I32 MAX |
| `-I32_MIN` | I32 MIN | Aritmetik taşma | I32 MAX |
| `ABS(I32_MIN)` | Genişlik/sonuç tipine bağlı | Hata veya genişletme | I32 MAX |

**A:** ABS'nin sonuç türü ve küçük tamsayı otomatik yükseltmesi ayrıca test edilmeli. C/JS target varsayılanlarının farklılığı doğrudan uXBasic semantiği olarak kabul edilemez.

### 13.3. Dönüştürme için WRAP uygulanmaz

```basic
DIM a AS U8 = U8(255)
PRINT U8(256)            ' ERROR 6106, OPTION WRAP olsa bile
PRINT CINT(2147483647.5) ' ERROR 6106
```

Böylece programcı `U8(256)` yazınca değer sessizce 0 olmaz. Bilerek modüler bit görünümü isteyen kod, normal aritmetiği/bit desenini açık biçimde kullanır. TipN'nin sınır aşımı ise kendi N sözleşmesinde ±INF/NAN olabilir.

### 13.4. F32/F64/F80/F128 hassasiyet dönüşümleri

| Kaynak → hedef | Beklenen yaklaşım | Önemli sınır |
|---|---|---|
| `I8 → I32` | Kayıpsız | — |
| `I64 → I32` | Açık dönüşüm + 6106 denetimi | Aralık |
| `I64 → F64` | En yakın F64 | Hassasiyet kaybı olabilir |
| `U64 → F64` | En yakın F64 | En yüksek sayılar tek tek temsil edilemez |
| `F32 → F64` | Sonlu değer tam korunur | — |
| `F64 → F32` | Doğru F32 yuvarlaması | Range + inexact olabilir |
| `F128 → F64` | Doğru hedef yuvarlaması | F128→F64 sessiz exact varsayımı yok |
| `F64 → I32` | TRUNC/EVEN/FLOOR seçimine göre | 6104 / 6106 |

```basic
DIM buyuk AS I64 = 9007199254740993
DIM yakin AS F64 = F64(buyuk)
' En yakına-çift: 9007199254740992; veri hassasiyeti kaybolur.
```

**Yanlış eski iddia:** `CDBL` bütün U64 tamsayılarını kayıpsız taşıyamaz. Hedef F32/F64 dönüşümü farklı bir `INEXACT` olayını raporlayabilir, fakat her normal IEEE yuvarlaması runtime hatasına çevrilmemelidir. `VALF32` metni önce F64 sonra F32'ye çevirmemeli; tek doğru hedef yuvarlaması yapılmalıdır.

### 13.5. Tek iç dönüşüm hizmeti

```text
NUMCONV(
    SourceType, TargetType,
    RoundingMode, OverflowPolicy,
    SpecialValuePolicy, PrecisionPolicy,
    SourceValue
) -> {Value, Status, ErrorCode, Inexact, Overflow, Invalid}
```

`NUMCONV` **uygulama içi örnek isimdir**; yeni kullanıcı komutu değildir. `CINT`, `CLNG`, `INT`, `FIX`, açık tip dönüşümü ve VAL'nin aralık denetimi aynı mantığı kullanır; VAL'nin **metin ayrıştırma işlemi ayrı** tutulur. Sabit katlama, MIR runtime, x64, JS ve WASM aynı sonuç ve hata koşuluna bağlı kalmalıdır.

---

# VIII. VAL, STR ve sayısal ayrıştırma

## 14. Tipli VAL sözleşmesi

**R — P2/P4 raporu:** Tipsiz `VAL(s)` kaldırılmış, tipli `VALI8…VALU64`, `VALF32/VALF64`, `VALI8N…VALU64N`, `VAL(OF T,s)` önerilmiş/uygulandığı raporlanmıştır. Eski K kararı `VAL("abc")=0` olmamalıdır; eski tipsiz çağrı varsa geriye uyumluluk ve yeni sözleşme **ayrı** uyuşturulmalıdır. `VALINT` kesin korunmuş yerleşik değildir.

| Girdi | Hedef sonuç | Hata/özel durum |
|---|---|---|
| `VALI32("42")` | 42 | — |
| `VALI32(" 42 ")` | 42 | Uç boşluklar serbest |
| `VALI32("2.7")` | — | 6102 |
| `VALI32("1e3")` | — | 6102; kesir/üstel metin tamsayı parser'a girmez |
| `VALI8("300")` | — | 6103 |
| `VALU8("-1")` | — | 6103 |
| `VALI8("&HFF")` | -1 | Hedef genişlikte bit deseni |
| `VALI32("")` | — | 6101 |
| `VALI32("12abc")` | — | 6102 |
| `VALI32("12abc",LAX)` | 12 | Önek okuma açık seçili |
| `VALI64("9007199254740993")` | Tam değer | F64 ara dönüşümü yasak |
| `VALF64("0.1")` | En yakın F64 | Doğru yuvarlama |
| `VALF32("0.1")` | En yakın F32 | Çift yuvarlama yok |
| `VALI32N("NAN")` | I32N NAN | N tipi özel okuma |
| `VALI32N("INF")` | I32N +INF | N tipi özel okuma |
| `VALI32N("-INF")` | I32N -INF | N tipi özel okuma |
| `VALU32N("-INF")` | — | Temsil edilemiyor; 6103 önerisi |
| `VALF64("inf")` | — | Mevcut sıkı P2 raporunda 6102 |
| `VALI8N("&H80")` | — | T: sentinel'i yanlışlıkla üretmemek için 6103 önerisi |

### 14.1. VAL'nin üç çağrı biçimi

```basic
DIM x AS I32 = VALI32(s)           ' Başarısızsa hata fırlatır
DIM r AS I32
IF VALI32(s, r) THEN PRINT r       ' BOOLEAN; başarısızlıkta r değişmez
DIM e AS I32
DIM ok AS BOOLEAN
ok = VALI32(s, r, e)               ' e: başarıda 0, hatada 61xx
```

`VAL(OF I32, s)` aynı tipli ayrıştırıcı kurallarıyla çalışır. Farklı başlatma/çıktı overload'ları kendi başına ikinci ayrıştırıcı olmamalı. `CINT("12")`, `FIX("12")`, `F64("12")` gibi çağrılar S-738 kapsamında **tip hatasıdır**; önce `VAL...` yazılır.

### 14.2. Metinden sayı ve sayıdan sayı farklıdır

```basic
DIM a AS I32 = VALI32("42")
' VALI32("2.5")  -> 6102
DIM b AS I32 = CINT(VALF64("2.5"))   ' 2
DIM c AS I32 = INT(VALF64("-2.5"))   ' -3
DIM d AS I32 = I32(VALF64("2.9"))   ' 2
```

Sayı metni içindeki `"NAN"` kaynağın kendisi için sayı anahtar kelimesi değildir. `NAN` tırnaksız kaynak literal; `"NAN"` metin; tipli N okuyucusu bunu isteğe uygun olarak özel değere ayırabilir.

### 14.3. STR ve geri dönüş

| Sayı türü/değeri | STR biçimi | Geri okuma |
|---|---|---|
| Sonlu I/U | Ondalık tamsayı tam değeri | Uygun VALI/VALU |
| N tamsayı NAN | `NAN` | `VALI32N("NAN")` |
| N tamsayı +INF | `INF` | `VALI32N("INF")` |
| N tamsayı -INF | `-INF` | `VALI32N("-INF")` |
| F32/F64 sonlu | Round-trip yeterli ondalık basamak | VALF32/VALF64 |
| F80/F128 | Gerçek hedef hassasiyetine uygun yazım | F64'e sahte indirgeme yok |

### 14.4. N tipi FFI geçişi

Bir `I32N` +INF'nin bit deseni `2147483647` ise C'nin `int32_t` fonksiyonu bunu INF değil tamsayı 2147483647 görür. Bu nedenle normal C tamsayı ABI'sine yalnız **sonlu ve hedefe uygun** TipN değerleri açık/denetimli aktarılır. BYVAL kadar BYREF, pointer, STRUCT alanı, dizi tamponu, callback, C tarafından yazılan OUT parametresi de kapsam içindedir. TipN iç temsili doğrudan dışarı sızdırılmaz. F32/F64 NaN/INF'leri IEEE FFI kapsamıyla ayrı ele alınır.

### 14.5. Tanı kodları

| Kod | Ad | Bağlam |
|---|---|---|
| 6101 | `PARSE_EMPTY` | Boş sayı metni |
| 6102 | `PARSE_SYNTAX` | Geçersiz tamsayı/kayan nokta metni |
| 6103 | `PARSE_RANGE` | Metinsel değer hedef türde temsil edilemez |
| 6104 | `CONV_NAN` *(daha açık ad `CONV_NONFINITE` önerisi)* | NaN/±INF normal tamsayıya aktarılamaz |
| 6106 | `CONV_RANGE` | Yuvarlama/dönüşüm sonrası hedef sayı aralığı aşılır |
| Ayrı kod gerekli | Aritmetik taşma | `OPTION OVERFLOW CHECKED` ile `CONV_RANGE` karıştırılmaz |
| Ayrı kod gerekli | Normal tamsayı sıfıra bölme | 6104/6106'ya rastgele bağlanmaz |
| `TIPN_SATURATE` | Uyarı adı | Eski tekil `T→TN` doygunluğu; revizyon onayı bekler |

6105 için gönderilen metinlerde kesin anlam yoktur; boşluğu doldurmak adına uydurma yeni hata kodu atanmaz.

---

# IX. Operatörler, öncelik ve anlam eşitliği

## 15. Temel operatör sözleşmesi

| İşleç | İş | Örnek | Beklenen |
|---|---|---|---|
| `+`, `-`, `*` | Aritmetik | `7*3` | 21 |
| `/` | Gerçek bölme | `7/2` | Sonuç tipine bağlı, kesilme olmamalı |
| `\` | Tamsayı bölmesi | `7\2` | 3 |
| `MOD` | Tamsayı kalan | `-7 MOD 2` | -1 |
| `**` | Kuvvet | `2**3` | 8 |
| `^` | Bit XOR | `6^3` | 5 |
| `XOR` | XOR | `6 XOR 3` | 5 |
| `^=` | XOR bileşik ataması | `x ^= 3` | `x = x XOR 3` |
| `**=` | Kuvvet bileşik ataması | `x **= 2` | `x = x ** 2` |
| `AND`, `OR`, `NOT` | Tip sözleşmeli mantık/bit işlemleri | `TRUE XOR FALSE` | BOOLEAN kuralı |
| `ANDALSO`, `ORELSE` | Kısa devre | `a ANDALSO b` | Gerekirse b değerlendirilmez |
| `SHL`, `SHR`, `ROL`, `ROR` | Bit hareketleri | `x SHL 1` | Genişlik/işaret kuralı gerekir |

**B/K:** `^` ve `XOR` aynı operand sınıflarında aynı precedence ve anlamı taşımalıdır. Önceki metinde 70 ve 45 gibi ayrı seviyeler nedeniyle `6 ^ 3 + 1` ile `6 XOR 3 + 1` farklı sonuç vermişti; bu **hata** olarak ele alınır. Son öneri XOR'u toplamadan sonra bağlamaksa her iki biçim de `6 XOR (3+1)=2` üretir; kesin precedence tablolarının başka işleçlerle uyumu ayrıca denetlenir.

### 15.1. Kuvvet, tekli eksi ve sonuç türü

```basic
PRINT -2 ** 2       ' -4, önerilen matematiksel bağlanma
PRINT (-2) ** 2     '  4
PRINT 2 ** -1       '  0.5; tamsayı sıfıra kesilmez
PRINT 2 ** 3 ** 2   '  512; sağdan birleşme
```

`**` tekli eksiden kuvvet tabanında daha güçlü bağlanır; negatif üs yazımı mümkündür. İki tamsayıyla kuvvet almanın negatif üste F türüne yükselmesi veya tam `RATIONAL` kullanması ayrı sonuç tipi tablosuyla tanımlanır; burada örnek F sonucu hedeflenmiştir. `^` asla kuvvetin ikinci adı olmaz. `BOOLEAN` XOR ile bitwise XOR'un ortak ad kullanması, operand türüne göre aşırı yükleme ile çözülmelidir.

### 15.2. Kanonik öncelik uzlaştırma şartı

Bu metinlerde tam bütün operatör öncelik listesi yoktur. Dolayısıyla `**`, tekli `-`, `* / \ MOD`, `+ -`, kaydırma, kıyaslama, AND/XOR/OR ve kısa devre bağlarını tek numaralı tam tablo olarak **kaynak icat etmeden** vermek mümkün değildir. Zorunlu ve dayanaklı alt ilişkiler:

1. `**` tekli `-`'nin bağlandığı tabandan önce çözümlenir; sağa birleşir.
2. `^` ile `XOR` aynı öncelikte ve aynı semantikte çözülür.
3. Aynı işlev farklı yazımla farklı AST/MIR üretmemeli.
4. İşleçlerin birleşme ve yan etki sıralaması her motorda tek sözleşmeye bağlanır.
5. Kaynak tam öncelik tablosuyla karşılaştırma yapılmadan sayısal precedence sabitleri yerinde değiştirilmez.

---
# X. TYPE, STRUCT, UNION, DERIVE ve ham/güvenli bellek

## 16. TYPE — uXBasic'in yönetilen zengin kayıt tipi

**K/B:** `TYPE`, `STRUCT` ve `UNION` ayrı yapılardır. `TYPE`, uXBasic'in `ABI UX` yerleşimli kayıt modelidir; `CLASS` ile aynı şey değildir. Tipli iç içe değerler ve yönetilen koleksiyonlar taşıyabilir.

```basic
' B/T — veri alanları; generic tipler T aşamasında
TYPE Olcum
    ph AS F64
    sicaklik AS F64
END TYPE

TYPE Deney
    numara AS I32
    adi AS STRING
    deger AS Olcum
    okumalar AS LIST OF F64
    notlar AS DICT OF STRING, STRING
    sorumlu AS OBJECT
END TYPE
```

`TYPE` içine başka TYPE, dizi, metin ve yönetilen koleksiyon alınması hedeflenir. CLASS'ın fiziksel gövdesini gömmek yerine, gerekirse **CLASS'a OBJECT referansı** saklanır. Yönetilen alanlar için COPY/CLONE/DROP ve hata halinde cleanup sözleşmesi gerekir; `TYPE` kaydı kör bit kopyası yapmak her zaman güvenli olmayabilir.

## 17. STRUCT — denetlenebilir yerleşim ve dış ABI

**K/B — STRUCT kaldırılmaz.** Eski belgelerde `STRUCT Ad [ABI C] [PACK n] [ALIGN n] ... END STRUCT` var. PACK/ALIGN listesi eski kılavuzda 1,2,4,8,16,32,64 olarak verilmiş.

```basic
STRUCT Baslik ABI C PACK 1 ALIGN 1
    tur AS U8
    boy AS U16
    kod AS U32
END STRUCT
```

| Alan | Boyut | PACK 1 ofseti |
|---|---:|---:|
| `tur` | 1 | 0 |
| `boy` | 2 | 1 |
| `kod` | 4 | 3 |
| Toplam | 7 | Ofset 0–6 |

**Dikkat:** Bu yalnız packed kaydın örnek yerleşimidir. C ABI, compiler seçenekleri, çağrı ABI'si, hedef hizalama ve dizideki stride ile birlikte doğrulanır. Hizasız adreslerin her hedefte tek native yüklemede güvenli olduğuna dair garanti yoktur.

### 17.1. STRUCT'ta layout ve byte order farklıdır

| Terim | Anlamı | Örnek |
|---|---|---|
| `ABI C` | C uyumlu native kayıt/çağrı sözleşmesi | DLL yapıları |
| `PACK n` | Alan hizalaması için paketleme üst sınırı | PACK 1 |
| `ALIGN n` | Kayıt taban hizası | ALIGN 8 |
| `ENDIAN LITTLE/BIG` | Çok baytlı değerlerin bayt dizilişi | İkili dosya/ağ |
| `LSB0/MSB0` | Bit indeksleme yönü | Bit alanı |
| `OFFSETOF` | Alan ofseti | `OFFSETOF(Baslik,"boy")` |
| `SIZEOF` | Byte cinsinden layout boyu | `SIZEOF(Baslik)` |

`ENDIAN` bir C ABI nitelik garantisi değildir. C struct gibi başka işlemcide bellek görüntüsü okumak, otomatik platformlar arası ikili protokol oluşturmaz. Bu nedenle önerilen ikili dosya yapısı native C yapısından ayrı ifade edilebilir:

```basic
' T — yeni ABI BINARY/ENDIAN sözdizimi HENÜZ kararlaştırılmış değil
STRUCT Paket ABI BINARY PACK 1 ENDIAN BIG
    uzunluk AS U16
    kimlik AS U32
END STRUCT
```

`STRUCT` içinde hangi managed tiplerin doğrudan alan olabileceği **A**: C uyumlu kayıt olarak yazıldığında STRING/LIST/OBJECT fiziksel payload değil, açık ve ABI-uyumlu tutamaç/pointer olarak geçirilmeli. İç içe `STRUCT` C ABI düzeni sürdürebilir. `TYPE`'ın tüm yönetilen yeteneklerini doğrudan `ABI C` içine gömmek dış uyumluluk garantisi vermez.

### 17.2. Bit alanları

```basic
' T — yalnız kavramsal örnek; sözdizimi henüz doğrulanmadı
STRUCT Durum ABI BINARY PACK 1 BITORDER LSB0
    durum AS U8 BITS 3
    kod AS U8 BITS 5
END STRUCT
```

Sol/sağ yaslama yerine, `LSB0` ve `MSB0` bit numaralandırması, fiziksel byte order, toplam depolama grubu, taşma, imzalama ve padding ayrı belirtilmelidir. Bunlar doğrulanmadan `ABI C` bitfield'larının bütün derleyicilerde aynı olduğuna dair iddia konmaz.

## 18. UNION — aynı veriye örtüşen görünümler

```basic
UNION Anahtar ABI C
    b AS U8
    w AS U16
    d AS U32
END UNION
```

UNION alanları sıfır ofsetinden başlar, kaydın toplam boyutu en geniş üye ve hizalama kurallarından etkilenir. UNION, TYPE/STRUCT'un eş anlamlısı değildir; ham cihaz register'ı, protokol ve reinterpretation için kullanılır. Alanlar arasında yorumlama farklılığına izin verme konusu dilin kendi bellek sözleşmesidir; C/C++'ın tüm union type-punning yollarının taşınabilir olduğu varsayılmaz. Değişen alanları yönetilen TYPE alanı gibi otomatik sahiplenmek/destroy etmek tehlikelidir.

## 19. DERIVE — gerçek davranış gövdesi üretimi

**B/K:** `DERIVE` yalnız tipin metadata etiketini takmaz; gerçek metot veya MAGIC uyarlaması üretmeyi hedefler.

```basic
TYPE Nokta DERIVE EQ, HASH, CLONE, TOSTRING, JSON
    x AS F64
    y AS F64
END TYPE
```

| DERIVE hedefi | Üretilen davranış | Zorunlu güvenlik |
|---|---|---|
| `EQ` | Alan bazlı eşitlik | NaN, -0.0, nesne kimliği kuralları |
| `HASH` | Karma değeri | EQ eşit ise hash eşit olmalı |
| `CLONE` | Açık kopya/clone | Managed alanların ömür, döngü, paylaşım kuralı |
| `TOSTRING` | Okunur metin | Sıra, format, özel değerler |
| `JSON` | Serileştirme/geri okuma için gerçek gövde | Şema, sürüm, alan/kaçış kuralları |

NaN için `x=x` FALSE olabileceğinden EQ/HASH kombinasyonu sıradan IEEE kıyasını otomatik hash anahtarı sözleşmesi sayamaz. `TOSTRING` ve `JSON` da aynı işlev değildir. DERIVE META kanalındaki üretim sözcüğüyle çakışıyorsa bağlamsal namespace/kod üretim kanalı ayrılmalı; global yeni anahtarlarla ikisi çoğaltılmamalıdır.

## 20. Ham PTR, tipli PTR ve güvenli REF

| Yapı | Arttırma birimi | Güvenlik/sahiplik | Kullanım | Statü |
|---|---|---|---|---|
| `PTR` | Bayt | Ham adres; genel sınır/ömür denetimi yok | FFI, cihaz, bellek | K/B |
| `PTR TO T` | `elementStride(T)` | Tip/adım, fakat sınır/ömür otomatik güvenliği yok | Tipli native erişim | B/T |
| `REF TO T` | Tipli görünüm | Sınır + owner + generation + lease/lifetime | Güvenli dizi/nesne erişimi | T |

```basic
DIM a(0 TO 9) AS I32
DIM p AS PTR = VARPTR(a(0))
p = p + 1                       ' Bir bayt ilerler.

DIM q AS PTR TO I32 = VARPTR(a(0))
q = q + 1                       ' 4 baytlık I32 eleman adımı.
```

`elementStride(T)`, bütün hizalanmış tiplerde `SIZEOF(payload)` ile aynı varsayılmaz. Özellikle F80 eski hedefte 10 bayt payload, 16 bayt stride'dır. `PTR TO T` yüzey tipi nesne ömrünü kurtarmaz:

```basic
DIM a(0 TO 3) AS I32
DIM p AS PTR TO I32 = VARPTR(a(0))
REDIM a(0 TO 100)
' p hâlâ eski adrese işaret edebilir: veri erişimi güvenli değil.
```

```basic
' T — REF public yazımı; derlenme kanıtı yok
DIM a(0 TO 3) AS I32
DIM r AS REF TO I32 = REF(a)
PRINT r(2)
REDIM a(0 TO 100)
PRINT r(2)                      ' Geçersiz referans / kuşak hatası hedefi.
```

REF yalnız taban/uzunluk/kuşak üçlüsünü kontrol etmekle yetinmez; paralel erişimde kontrol ile veri kullanımı arasında ömür bitmeyecek şekilde sahiplik/lease/borrow veya eşdeğer garanti gerekir. Her REF sabit 24 bayttır varsayılmaz. Native/Virtual/AUTO adres alanı kararları korunur; güvenli REF ham PTR'ın yerini alıp onu yok etmez.

### 20.1. Sahiplik ve ömür kabul maddeleri

- `VARPTR` ham adresdir; açık ham erişim programcının sorumluluğudur.
- `REDIM` eski ham işaretçileri geçersiz kılabilir; zorunlu olarak anlık kopya çıkartılmaz.
- `REF` geçersiz owner/generation durumunda çöp veri üretmeden tanı vermelidir.
- `REF` üzerindeki başarılı check, eşzamanlı free karşısında kullanılacak veri boyunca geçerli kalmalıdır.
- `RETURN`, `BREAK`, hata, iptal ve `DELETE`, yönetilen kaynakları doğru sırada kapatmalıdır.
- `SIZEOF`, `OFFSETOF`, alignment ve FFI yerleşimi bütün codegen yollarında eşdeğer olmalıdır.

---

# XI. N01–N15 — ertelenmiş sistemlerin tam sözleşme analizi

**Dikkat:** N01–N15, 4 Kasım BSS'de ayrı onay isteyen **N önerileri** olarak anlatılmıştır. Sonraki konuşma bütün hedeflerin tek anda uygulanmasına onay verilmiş olduğu anlamına gelmez. Aşağıdaki her N maddesi için: kaynak dayanağı, kamusal yazım, yürütüm anlamı, hata/sınır, bağımlılık ve test kapısı belirtilmiştir. Kaynağın kesinleştirmediği yerler `T/A` olarak etiketlenmiştir.

## N01 — Sonuç üreten WHILE/WEND; BREAK VALUE, VALUE, RETURN, YIELD

**B:** Değer üreten `WHILE` normal tamamlanma/sıfır yineleme için açık `ELSE` sonucu gerektirir. Erken sonuç `BREAK VALUE` ile; fonksiyondan dönüş `RETURN` ile. İlk BSS metni `ELSE YIELD` kullanıyordu. Sonraki tartışmada `YIELD` generator/STREAM'e ayrılabilir diye `VALUE` önerildi; bu son yazım **T**, kesin kabul edilmiş K değildir.

```basic
' B — ilk BSS çözümü
DIM i AS I32 = 0
DIM ilk AS I32 = WHILE i < n
    IF a(i) > 10 THEN BREAK VALUE a(i)
    i += 1
ELSE
    YIELD -1
END WHILE
```

```basic
' T — son sadeleştirme: YIELD yerine VALUE
DIM i AS I32 = 0
DIM ilk AS I32 = WHILE i < n
    IF a(i) > 10 THEN BREAK VALUE a(i)
    i += 1
ELSE
    VALUE -1
END WHILE
```

| Komut | Bağlam | Anlam | N01 hedefi |
|---|---|---|---|
| `RETURN x` | FUNCTION/METHOD | İşlevden çıkıp x döndür | Değişmez |
| `BREAK` | Normal veya değerli döngü | Erken çıkış; varsa ELSE çalışmaz | Korunur |
| `BREAK VALUE x` | Değerli WHILE | Erken çıkıp döngü ifadesinin sonucu x olur | B |
| `BREAK VALUE = x` | BASIC'e yakın alternatif | Aynı erken sonuç | A: eşittir yazımı kabul edilmedi |
| `YIELD x` | İlk BSS'de ELSE | Normal bitiş sonucu | B fakat son öneriyle çatışıyor |
| `VALUE x` | Son taslak ELSE | Normal bitiş sonucu | T; tercih edilen yeni biçim |
| `VALUE = x` | Alternatif | VALUE sonucuna atama | A: değişken/özel sonuç hedefi çatışması |

**Semantik:** Sıfır kez çalışan WHILE ve `BREAK` olmayan doğal çıkış `ELSE` sonucunu üretir. `BREAK VALUE` dışında erkenden çıksa ve değer eksik kalsa açık hata gereklidir. `RETURN` fonksiyon sınırını aşar; `VALUE` yalnız değerli blok sonucudur; `YIELD` generator anlamında kullanılacaksa yürütümü sürdürme protokolü gerekir. Döngünün sonucu tek bir ortak tip/overload ile denetlenir; `VALUE` veya `BREAK VALUE` yan etkileri yalnız bir kez çalışır; `FOR VALUE` adlı yeni aile eklenmez.

**Kabul testleri:** Sıfır yineleme, normal bitiş, erken BREAK VALUE, çoklu iç içe döngü, dış `RETURN`, hata/cleanup, farklı sonuç tipi, ELSE'nin tam bir kez çalışması, `YIELD` çakışması, altı motor eşitliği. **A:** `VALUE` lehine son onay ve `WHILE/WEND` ile `END WHILE` kapanışlarından hangilerinin grammar'da kanonik olacağı.

## N02 — Dil sözleşmesi sürümü ve capability doğrulaması

**B/T:** Bir kullanıcı veya yapay zekâ ajanı hangi derleyici hedefinin hangi komutu gerçekten desteklediğini görebilmeli. Yeni bir sözdizimi eklemeden registry/manifest tabanlı çözüm önerilmiştir.

**İç manifest örneği (public komut değil):**

```text
ContractVersion: UXB/BSS/<version>
Frontend: <parser/semantic revision>
MIRVersion: <canonical revision>
RuntimeABI: <revision>
Capabilities:
  MULTI_INHERITANCE: parsed / lowered / tested
  TIPN: parsed / executed / tested
  FOR_EACH_SNAPSHOT: supported / unsupported
  F128: supported / unsupported
Targets: AST, MIR, X64, JS, WASM, AST-X64
```

**Davranış:** Derleme sırasında desteklenmeyen capability için semantik tanı veya hedef tanısı üret; eksik özelliği `0`, `F64` veya no-op ile taklit etme. Manifest testlerden ve koddan üretilsin; kullanıcının el yazısıyla `destekleniyor` demesi kabul kanıtı değildir. **A:** Manifestin CLI/API şeması ve kanonik sürüm biçimi.

## N03 — TASKSCOPE, ATTACH, ADOPT, OUTCOME

**B:** Mevcut TASK/TASKGROUP/SPAWN/JOIN/CANCEL hattı korunur. İlk taslakta `TASKSCOPE`, `ATTACH`, `ADOPT`, `OUTCOME` vardı; sonraki tartışma `TASKSCOPE`'u önce yapmayı, diğerlerini ertelemeyi veya RESULT ile ilişkilerini netleştirmeyi önerdi.

```basic
' T — önceki taslakta geçen TASKSCOPE yüzeyi
TASKSCOPE g AS TASKGROUP
    g.ADD SPAWN Isle(1)
    g.ADD SPAWN Isle(2)
END TASKSCOPE
```

| Komut | İşlev | Aşama |
|---|---|---|
| `SPAWN routine(args)` | Görevi oluştur | Mevcut hat, doğrulama gerekli |
| `TASKGROUP` | Grup/owner | Mevcut hat |
| `JOIN` | Görevin bitişini/sistem kaynaklarını bekle | Mevcut hat |
| `CANCEL` | İptal isteği | Mevcut hat |
| `TASKSCOPE...END TASKSCOPE` | Scope sonunda bütün çocukları tüket/iptal et | T, P7 |
| `ATTACH` | Görevi kapsam sahibiyle ilişkilendir | A/erteli |
| `ADOPT` | Sahiplik aktarımı | A/erteli |
| `OUTCOME` | Hata+başarı+iptal sonucu | A; `RESULT` ile yinelenme incelensin |

**Hedef:** Scope dışına orphan task sızmasın; hata/iptal altında çocuklar tamamlanmış veya açıkça iptal edilmiş olsun. `JOIN` hataları N04 birincil/suppressed kuralıyla toplanır. Gerçek paralellik, worker ömrü, görev sahipliği ve iptal mekanizması doğrulanmadan `TASKSCOPE` yalnız sözdizimsel dekor olarak eklenmez. **A:** ATTACH/ADOPT/OUTCOME'nun kesin grammeri ve sonuç/iptal priority politikası.

## N04 — Birincil hata ve temizleme sırasında oluşan ikincil hatalar

**B/T:** Bir işlemin asıl hatası kaynak temizlerken ikinci bir hata çıktı diye kaybolmamalı. `primaryError` ve `suppressed`/cleanup-error zinciri korunur. İlk taslak gizli tahsisi azaltmak için örneğin dört önceden ayrılmış ek hata yuvasını önerdi; bu sayı bağlayıcı değil.

```text
OperationFailed -> primaryError = E1
Cleanup(ResourceA) -> suppressed += E2
Cleanup(ResourceB) -> suppressed += E3
Raise/Return primaryError E1 together with E2,E3
```

**T — Sistem sözleşmesi:** İlk hata birincil olarak korunur; cleanup hataları sıralı eklerdir; hata yoksa cleanup hatası birincil olabilir. Ek hata alanı dolduğunda hatalar **sessizce düşürülmez**: truncation sayacı/flag veya açık limit tanısı gerekir. Programın normal başarılı yoluna zorunlu büyük tahsis konmaması hedeflenir. `RETURN`, `BREAK`, iterator.Close, task.Cancel/Join ve REF owner drop N04'ün test kapsamındadır.

**A:** Hata nesnesinin public alanları ve suppressed boyutu/raporu kesinleşmemiştir. Dil yüzeyine keyfî `SUPPRESSED()` builtini eklenmiş sayılmaz.

## N05 — STREAM ve akış/iterator ilişkisi

**B/T:** STREAM hedefi silinmez; closure, buffer, sahiplik ve geri basınç olmadan çok sayıda yeni keyword olarak çekirdeğe sokulmaz. STREAM `DO EACH` live ile doğal uyumludur. Tam bir snapshot yapamayan sonsuz/gelecek verili STREAM, `FOR EACH` için sessizce anlık canlı yürütüm yapmaz.

```basic
' T — kütüphane/sağlayıcı kavramsal yüzeyi
DIM akim AS STREAM OF I32
DO EACH x IN akim
    PRINT x
    IF x > 100 THEN BREAK
LOOP

' T — açık materyalizasyon
DIM l AS LIST OF I32 = akim.TOLIST()
FOR EACH x IN l
    PRINT x
NEXT
```

**Hedef sözleşme:** TypeRef, Create/Next/Close; sonlu/sonsuz capability; iptal; sahiplik; tek tüketim/çok tüketim; buffer ve maksimum kapasite; `TO LIST` gibi açık materyalizasyon maliyeti; akış hatası/Close; gerekirse FOR AWAIT (P7). Kullanıcı kütüphanesindeki STREAM, çekirdek/sağlayıcı protokolüne bağlanabilir; yeni ayrı bir tam yürütme motoru zorunlu değildir. **A:** Kesin `STREAM OF T` public sözdizimi ve generator üretim grameri.

## N06 — Snapshot sığlığının ve yaşam ömrünün tanımı

**K/B:** `FOR EACH` snapshot hedefi değişmez. İlk değerlendirmede her şeyi live yapma önerisi reddedilmiştir. Snapshot skaler değerde değer yakalama, nesne referansında referans yakalama olabilir; otomatik derin nesne kopyası yoktur.

| Kaynak | Snapshot asgari görünüm | Değişim sonrası |
|---|---|---|
| Skaler kaynak `a,b,c` | Başlangıç değerleri | Sonradan değişim döngüyü etkilemez |
| LIST OF I32 | Başlangıç öğe değerleri (T) | `LISTSET` sonraki çıktıyı etkilemez |
| LIST OF OBJECT | Başlangıç nesne referansları | Aynı nesnenin iç alanı değişebilir |
| DICT | Başlangıç anahtar/değer çiftleri | Yeni anahtar otomatik eklenmez |
| STRING | Birimlere göre giriş görünümü | İçerik değişiminde iterator kararlı kalmalı |
| STREAM | Sadece provider gerçekten snapshot sunarsa | Sonsuz kaynak reddedilir |

**Maliyet:** Gerçek snapshot için heap/inline/pin/copy-on-write olabilir; `gizli ayırma hiç yok` şartı nedeniyle sahte snapshot yapılmaz. Tip/owner metadata tahsisi ve yaşam ömrü N13/N04 ile bağlanır. **A:** Her sağlayıcının snapshot stratejisi ve mutasyon güvenliği.

## N07 — REQUIRES, ENSURES, INVARIANT, OLD: kontrat sözleşmesi

**B/T:** Önceki taslak `REQUIRES`, `ENSURES`, `INVARIANT`, `OLD` öngördü. `OLD` keyfî nesne derin kopyasına dönüşmesin; eski metinde yalnız skalerle başlama önerildi.

```basic
' T — kontrat sözdizimi örneği; kesin grammar değil
FUNCTION Oran(a AS F64, b AS F64) AS F64
    REQUIRES b <> 0
    RETURN a / b
END FUNCTION
```

| Terim | Anlamı | Sınır |
|---|---|---|
| `REQUIRES` | Rutin giriş önkoşulu | Yan etkisi olmayan doğrulanabilir ifade tercih |
| `ENSURES` | Rutin çıkış sonkoşulu | RETURN/ERROR ayrımı gerekir |
| `INVARIANT` | Sınıf/döngü değişmezi | Ne zaman çalışacağı açıkça belirtilmeli |
| `OLD(expr)` | Girişteki değerin önceki sürümü | Başlangıçta yalnız skaler, gizli büyük clone yok |

**A:** Kontrat ihlali hata kodu, release/debug açma-kapama politikasının semantiği, ENSURES'in bütün çıkışlarda çalışması, exception durumunda sözleşme ve yan etki sınıflandırması. Desteği yokken kontrat satırını sessizce atlamak kabul edilmez.

## N08 — Limitlerin en sıkı değeri ve kapsamı

**B/T:** Aynı faz ve aynı kaynak üzerinde açık birden çok sınır varsa daha sıkı olan uygulanabilir. Ancak preprocessor genişleme, döngü sayısı, CPU süresi, bellek limiti, rekürsiyon ve stream buffer sınırı **farklı türde limitlerdir**; körlemesine sayısal `MIN` uygulanmaz.

| Limit | Kapsam | Birleştirme |
|---|---|---|
| Preprocessor genişleme | PP fazı | Aynı birimde en sıkı |
| Rekürsiyon | Çağrı yığını; önceki 255 kat sınır kararı | Yeni başka birimle karışmaz |
| Iterator tur sınırı | Açıkça verilirse çalışma zamanı | Genel otomatik 40.000 yok |
| Worker sayısı | TASK runtime | Kapsam/owner esaslı |
| Bellek/RAM | Süreç/sağlayıcı | Toplam ve anlık tahsis ayrı |
| STREAM buffer | Akış/abonelik | Sağlayıcı kapasitesi |
| Süre/time-out | Görev/süreç zamanı | Açık deadline/kapsam ile |

**A:** Limitlerin tam public sözdizimi, hangi yapı altında kalıtım yapacağı, uyarı mı hata mı olduğu, aşımda temizleme garantisi. Hedef herhangi bir açık sınırın sessiz yok sayılmamasıdır.

---
## N09 — OBSERVABLE, EVENT ve abonelik sistemi

**B/T:** `EVENT/SLOT` ve OBSERVABLE aynı şey değildir. EVENT belirli olay bildirimidir; OBSERVABLE zaman içinde birden çok değer, abonelik ömrü, kayıp/backpressure ve iptal sözleşmesi taşır. Hedef silinmez; P8'de provider tabanlı uygulanır.

```basic
' T — kavramsal sağlayıcı arayüzü, yerleşik grammar iddiası değil
DIM sensor AS OBSERVABLE OF F64
DIM abonelik AS OBJECT = sensor.Subscribe(Handler)
' ...
abonelik.Close()
```

| Kavram | Zorunlu sözleşme | Neden |
|---|---|---|
| `SUBSCRIBE` | İmza/tür, owner/ödünç alma | Listener kaçağı önlenir |
| `UNSUBSCRIBE`/`Close` | Idempotent, tam kapanış | Kaynak ömrü |
| Notification queue | Kapasite/sıra/FIFO | Belirlenebilirlik |
| Backpressure | Drop/block/error stratejisi açık | Sonsuz RAM büyümesi engellenir |
| Cancellation | Görev/abonelik sonlandırılır | Orphan worker önlenir |
| Error channel | Hata, tamamlanma ve değer ayrı | Hata 0 değere çevrilmez |

İlk taslakta belirli bounded FIFO yaklaşımı öngörülmüştü; kesin kuyruk boyutu belirtilmedi. Aynı türden gözlem akışında `DO EACH` mümkün olabilecekse akış/iterator uyumu N05 üzerinden kurulmalıdır. **A:** Kesin public `OBSERVABLE OF T` ve Subscribe adlarının sözleşmesi, publish sırasında yeniden abonelik/silme semantiği.

## N10 — EFFECTS: yan etki çözümlemesi

**B/T:** Derleyici rutinlerin dosya, bellek, FFI, ağ, worker, global durum, exception ve diğer yan etkilerini anlamlı biçimde sınıflandırabilmeli. Yeni kapsamı bir anda her `FUNCTION` için katı annotation zorunluluğuna çevirmek eski kaynakları bozabilir. Önce inference + raporlama, sonra isteğe bağlı kontrat biçimi önerilir.

```text
T — iç etkiler kümesi örneği
PURE
MEMORY_READ
MEMORY_WRITE
IO
FFI
SPAWN
THROW
NONDETERMINISTIC
```

```basic
' T — olası public nitelik, şimdi kabul edilmiş komut değil
FUNCTION Topla(a AS I32, b AS I32) AS I32 EFFECTS PURE
    RETURN a + b
END FUNCTION
```

Etki birleştirme çağrı grafiğinden taşınmalı; FFI bilinmiyorsa `PURE` sayılmaz. `REQUIRES/ENSURES` koşullarında yan etki sınırlaması N07'ye bağlanır; `FOR EACH` sığ snapshot tahsisi, `FOR EACH STATIC` ve STREAM zincirleri kaynak/heap etkisi bildirebilir. **A:** Gerçek effect sözdizimi, saf fonksiyon tanımı, exceptions kapsamı, capability denetimi, async ve runtime I/O modelleri. P8 aşamasına bırakılır.

## N11 — TABLE, FROM/WHERE/SELECT ve provider tabanlı sorgu

**B/T:** TABLE hedefi, yalnız var olan DuckDB/`uxdataframe` kütüphanesine havale edilerek *hedef dil tasarımından* silinmez; aynı zamanda her sorgunun çekirdekte ayrı SQL motoru yazılmasını gerektirmez. Çekirdek: tipli ifade, satır şeması, AST/MIR semantiği. Provider: veri erişimi, materializasyon, yürütüm/optimizasyon.

```basic
' T — kaynaklarda adları geçen fakat kesin tam grammar verilmeyen yüzey
' TABLE sonuc = FROM giris WHERE kosul SELECT alan1, alan2
' Bu satır KANONİK ÇALIŞAN SÖZDİZİMİ DEĞİLDİR.
```

| Katman | Sorumluluk |
|---|---|
| `TABLE OF RowType` | Satır/alan türleri, schema |
| `FROM` | Kaynak/provider ve kaynak lifetime |
| `WHERE` | Boolean filtre, NULL/eksik değer sözleşmesi |
| `SELECT` | Sonuç alanları ve tipli projection |
| Provider | DuckDB/DataFrame/özel tablo yürütmesi |
| Sonuç | Açık sahiplik ve eager/lazy tercihi |
| Hata | Provider, veri tipi, sorgu ve iptal ayrı |

**A:** Kaynaklarda SQL NULL için üç değerli mantık ve sonuç materializasyonunun eager olması gerektiği önerilmiş, ama bunun her TABLE sağlayıcısı için bağlayıcı olduğu doğrulanmadı. SQL NULL ≠ `OPTION NONE` ≠ `NAN` ≠ TipN NAN. `FROM/WHERE/SELECT` mevcut kaynakta yalnız hedef isimler olarak görüldüğü için ayrıntılı parser grameri bu belgeden icat edilmez. P8'de provider sözleşmesiyle tamamlanır.

## N12 — Performans, RAM ve regresyon kabul eşikleri

**B/T:** Bu bir **dil komutu değil**, kalite kapısıdır. Önceki taslaklar performans ve bellek eşiklerini süreç kuralı yapmayı, eski işlevlerin maliyetini sebepsiz yükseltmemeyi önermiştir.

| Ölçüm | Örnek gösterge | Kabul yaklaşımı |
|---|---|---|
| Derleme süresi | Kaynak başına ms | Aynı benchmark/hardware |
| Runtime süresi | İşlem/op başına ns/ms | Sıcak-soğuk koşul ayrımı |
| Peak RSS | Bayt | Runtime ve dış süreç ayrımı |
| Tahsis sayısı | allocate/free adet | Özellik bazlı alloc-report |
| Binary boyutu | Bayt | Hedef/motor bazlı |
| TipN maliyeti | Raporlanan ~14 komut vs 1 | Native komut/gerçek süre yeniden ölçülür |
| Test eşliği | Girdi/çıktı/hata | Tüm desteklenen motorlar |

Önceki görüşmelerde yüzde bazlı bir regresyon eşiği önerilmiş olsa bile metinlerin tümünde tek kesin sayısal kapı belirlenmediği için evrensel %5 garantisi diye yazılmaz. Benchmark gürültüsü, ölçüm ortamı, küçük örnek ve varyans hesapları dahil edilmelidir. `--alloc-report` önerisi CLI tasarımıdır; mevcut çalışan seçenek kabul edilmez.

## N13 — PTR TO T ve ayrı REF

**B/T:** §20 ile aynı tasarımın N kaydıdır. `PTR` byte adresi, `PTR TO T` eleman adımı, `REF TO T` ömür+sınır+owner+generation/lifetime sözleşmesi. Büyük ABI kararı yeni tipleri her yerde 24 bayta sabitlemek değildir.

```basic
' T — genel hedef
DIM p AS PTR TO I32 = VARPTR(a(0))
p = p + 1
DIM r AS REF TO I32 = REF(a)
PRINT r(2)
```

**Kabul kapısı:** REDIM sonrası invalid REF, taşınmış/giderilmiş owner, concurrent free ile erişim, NULL pointer, F80 stride, nested TYPE alanı, FFI byref, her motorun aynı tanısı, ham pointer performansının korunması. P3 öncesi TypeRef/owner P2'nin tamamlanması gerekebilir.

## N14 — Overload seçim sırası

**B/T:** İlk taslak “tam eşleşme → güvenli genişletme → açık dönüşüm” sırasını önerdi. Bu sıra **açık dönüşümün implicit overload seçimine dönüşmesi** anlamına gelmemeli. Daha doğru yorum:

| Öncelik | Kural | Örnek |
|---:|---|---|
| 1 | Tam tip/parametre eşleşmesi | `F(I32)` için I32 argüman |
| 2 | Kayıpsız, izin verilmiş implicit widening | `I8 → I32` |
| 3 | Diğer adaylarda eşleşme yok | Açık cast yazılmadan otomatik daraltma yok |
| — | Eşit derecede iyi iki aday | Derleme zamanı belirsizlik hatası |
| — | `ANY`/OBJECT generic fallback | Düşük öncelikli yalnız açık kayıt ve type safety ile |

```basic
DECLARE FUNCTION F(x AS I32) AS STRING
DECLARE FUNCTION F(x AS F64) AS STRING

DIM a AS I32 = 10
PRINT F(a)                 ' I32 overload seçilmeli
' F("10")                  ' Sayıya örtük metin parse ederek seçim YASAK
```

Overload, `I64+U64` için sessiz kayıplı U64 seçmemeli, TipN'ye kendiliğinden saturate etmemeli, LONG/SINGLE uyumluluk adlarıyla gerçek imza türünü karıştırmamalı. `OF` jenerikleri için generic overload, inheritance taban offsetleri ve `MAGIC` yöntemleri ayrı çözümleme kuralları ister. **A:** Tam puanlama, varargs/optional/generic sırası, null, byref ve const kısıtlarının bütün matrisi.

## N15 — Elmas kalıtım kimliği, taban yolu ve ctor/dtor

**B/N çelişkisi:** İlk N15 ayrı A.G/B.G kopyalarını öneriyordu. Eski §11.9'daki tek ortak G tasarımının bulunması ve sonraki değerlendirme **bu öneriyi otomatik varsayılan olarak benimsememiştir**. Gerçek durum taşıyan çoklu kalıtım hedefi korunur.

```basic
' T — SONRAKİ TERCİH: Tek G ve yol taban görünümü
CLASS G
PUBLIC
    sayac AS I32
END CLASS
CLASS A EXTENDS G
END CLASS
CLASS B EXTENDS G
END CLASS
CLASS D EXTENDS A, B
END CLASS
DIM d AS D = NEW D()
BASE(d, A.G).sayac = 10
BASE(d, B.G).sayac = 20
' İki okuma da 20.
```

**Zorunlu kurallar:** Tek G kimliği ve tek ctor/dtor; tek ve açık taban yolu; `PREFER/RENAME/EXCLUDE/OVERRIDE` ile çakışma çözümü; `SUPER[A.G]` ve `BASE(d,A.G)` için type path resolution; `D→G` dönüşümünün açık statüsü; doğru vtable/offset ve DELETE. Ayrı kopya modu ileride gerçekten istenirse ayrı `shared/independent` layout sözleşmesi ve ABI sürümü gerekir, aynı `RENAME` ile oluşturulamaz. `SHARED BASE` kanonik kabul edilmiş sözdizimi değildir.

### 21. N01–N15 hızlı durum ve bağımlılık cetveli

| N | Durum | Temel bağımlılık | Public syntax kesin mi? |
|---|---|---|---|
| N01 | Hedef korunur; VALUE/YIELD çatışması açık | P5, değer WHILE semantiği | Hayır |
| N02 | Hedef desteklenir | P0 manifest, registry | Hayır; öncelik iç API |
| N03 | TASKSCOPE aşamalı; ATTACH/ADOPT/OUTCOME açık | P1/P7, RESULT, N04 | Hayır |
| N04 | Asıl/suppressed hata hedefi | P1 kaynak ömrü | İç sözleşme; public alanlar açık |
| N05 | STREAM korunur, ertelenmiş | P2/P6, N06, owner | Hayır |
| N06 | Snapshot sığlık/kopyalama hedefi | P2 iterator | Temel EACH evet; strateji açık |
| N07 | Kontrat hedefi | P8, N10 effects | Kısmen örnek, tam değil |
| N08 | Faz-tipli limit birleştirme | P0/P1 | Hayır |
| N09 | OBSERVABLE korunur, erteli | P8, EVENT, N05 | Hayır |
| N10 | EFFECTS korunur, erteli | P8, call graph | Hayır |
| N11 | TABLE ve provider korunur | P8, generic, NULL | Hayır |
| N12 | Kalite/test süreci | P0, otomatik benchmark | CLI/rapor tasarım |
| N13 | PTR/REF hedefi | P2/P3, lifetime | PTR bilinir, REF hedef |
| N14 | Overload kararlılığı hedefi | Tip matrisi, registry | Kısmen |
| N15 | Gerçek çoklu kalıtım korunur; tek-G tercih | P3 OOP, ABI, ctor/dtor | SUPER belgeli, BASE öneri |

---

# XII. Ertelenen diğer dil sistemleri ve aralarındaki ilişkiler

## 22. OPTION OF T, RESULT OF T,E ve MATCH

**B/T:** Önceki taslaklarda N01–N15 dışında yer alan ve P5'e bağlanan temel hata/opsiyon modeli.

```basic
' T — henüz tek kesin parser grameri yok
DIM deger AS OPTION OF I32
DIM islem AS RESULT OF I32, ERROR
' MATCH islem ... END MATCH  ' Sözdizimi kesinleşmedi.
```

| Tür/yapı | Çözdüğü problem | Karıştırılmaması gereken |
|---|---|---|
| `OPTION OF T` | Değer var/yok | NaN, INF veya normal 0 |
| `RESULT OF T,E` | Başarı veya belirli hata değeri | Sıradan çıktı ve exception |
| `MATCH` | Pattern ayrıştırma; tüm durumları kontrol | SELECT CASE ile birebir aynı değil |
| `NAN` | Sayısal özel değer | NULL/OPTION NONE değil |
| `NULL` | TABLE veya pointer bağlamlı boşluk | Uygun sağlayıcı semantiği |

`OUTCOME` N03 içinde RESULT ile yineleniyorsa gereksiz yeni tip yapılmamalı. `MATCH` eksiksiz durum analizi, tür çıkarımı ve değer taşıyan alternatifler için kullanılabilir. `OPTION` ve `RESULT` kapsamı generic TypeRef, MIR variant/tag ve hata/cleanup N04 sonrası doğrulanmalıdır.

## 23. Lambda, closure, generator ve FOR AWAIT

**B/T:** Eski plan P6 lambda/closure/STREAM; P7 `FOR AWAIT` öngörür. Bu hedeflerin ertelenmesi “dil artık lambda desteklemeyecek” anlamına gelmez.

| Konu | Kaynakta belirlenen amaç | Kesinleşmemiş ayrıntı |
|---|---|---|
| Lambda | Kısa anonim yordam/değer | Yazım, capture, tür çıkarımı |
| Closure | Dış değişkeni yakalama | BYVALUE/BYREF, owner ve escaping yaşamı |
| Generator `YIELD` | Değer üretip duraklama/sürdürme | N01 VALUE ile isim çakışması |
| STREAM | Tipli canlı kaynak | Sahiplik, buffer, Close |
| FOR AWAIT | Async kaynak üzerinde güvenli yineleme | Await/cancel, backpressure, hata |

Closure environment gerekiyorsa saklandığı yer, boyut ve cleanup görünür olmalı. `YIELD` N01 değeri için keyfî ikinci anlamda kullanılırsa generator yüzeyi belirsizleşir; son taslaktaki `VALUE` önerisi bu yüzden doğdu. Çalışan dil grameri bulunmadığı için `LAMBDA (...) => ...` gibi yeni sentaks burada kesin hüküm olarak yazılmaz.

## 24. PIPE, THREAD, PARALEL, EVENT, TASK ve sahibi olan yürütüm

**B:** Önceki dil tartışmalarında `PIPE/THREAD/PARALEL`, görev rutinleri, `INPUT/OUTPUT/RETURN` ve `EVENT` sistemleri bulunur. N03/09/10 bunların yerine konacak mükerrer motorlar değil, yaşam/abonelik/etki sözleşmelerini tamamlayan katmanlardır.

```text
B — sözdizimi ailesi envanteri (tam parser grameri bu kaynaklarda yok):
DECLARE FUNCTION / DECLARE SUB
DECLARE EVENT / DECLARE PIPE / DECLARE THREAD / DECLARE PARALEL
SPAWN / JOIN / CANCEL / TASKGROUP
PIPE / THREAD / PARALEL
EVENT / [abonelik-protokolü]
```

İşlev ve modül isim gölgelemesinde daha önce önerilmiş `SHADOW` sözcüğü, yerleşik aynı adlı kullanıcı fonksiyonuna açık yetki verebilir; bu ayrı, BSS dışındaki tasarım hedefidir. `DECLARE` tercih, geçmiş karar gereği şimdilik zorunlu koşul değildir. `SHADOW` işlevleriyle yerleşik `S.Left` gibi ad alanından erişimin grameri ayrıca doğrulanmalı; bu dosya yeni zorunlu syntax dayatmıyor.

## 25. TYPE bilgi kaydı, capability ve sınırlar

Tüm tipler için aynı alanlar gereklidir:

```text
TypeId, Name, Family, StorageSize, Alignment, ElementStride,
MinFinite, MaxFinite, SpecialValues, ValueSemantics, OwnerSemantics,
GenericArity, MaxRank, MaxCount, SupportedOps, ConversionEdges,
FFIABI, EngineCapability, DiagnosticPolicy
```

**T — örnek sorgu yüzeyi:**

```basic
PRINT TYPEINFO(I32).SIZE
PRINT TYPEINFO(F80).ALIGN
PRINT TYPEINFO(ARRAY).MAXRANK
PRINT TYPEINFO(LIST).MAXCOUNT
```

Bu isimler mevcut çalışan API garantisi değildir. Fayda: parser, diagnostics, MIR, IDE, kütüphaneler ve test altyapısı aynı sınır ve tür kararını kullanır. `MAXCOUNT` çoğu koleksiyonda çalışma zamanı bellek durumuna bağlı olabilir; sabit sayıymış gibi raporlanmamalıdır.

---

# XIII. Mimari denetim: önceki 11. madde ve sonrası

## 26. Tek dil semantiği ve çok hedefli yürütüm

**K/B:** `23 paradigma`, `6 motor`, `46 kütüphane` sayıları önceki değerlendirmede kapsamı anlatan rapor değerleridir; bugün otomatik doğrulanmış envanter sayılmaz. Bir yeni özellik için 6 ayrı birbirinden bağımsız anlam motoru yazmak hedef değildir. Kanonik MIR ile ortak tip ve davranış bir kez çözümlenir.

```text
uXBasic Kaynak
     |
Önişlemci + Lexer + Parser
     |
Semantic / Registry / TypeRef / Diagnostics
     |
Kanonik MIR + MIR Verifier
     |
     +---- MIR Interpreter
     +---- Native x64 codegen / runtime
     +---- JavaScript codegen / runtime
     +---- WebAssembly codegen / runtime
     +---- C/C++ hedefi (ayrı olası genişletme)

AST Interpreter (tanı/deneme karşılaştırma yolu)
Legacy AST-x64 (yeni özelliklerden kontrollü ayrıştırma adayı)
```

**Önemli:** Bu çizim hedef mimariyi anlatır. “Altı motor” ifadesinin kesin bileşimi ve her birinin tamamlanmışlığı ayrıca envantere bağlanmalıdır. C/C++ codegen hedefinin mevcut altı motorun kanıtlı üyesi olduğu varsayılmaz.

### 26.1. Motor bazında kapatılacak doğrulama alanları

| Test kriteri | AST yorumlayıcı | MIR yorumlayıcı | x64 | JS | WASM | Eski AST-x64 |
|---|---|---|---|---|---|---|
| Tip/operand sonucu | Karşılaştır | Referans | Uymalı | Uymalı | Uymalı | Uymalı veya açık UNSUPPORTED |
| Yuvarlama/tam sınır | Karşılaştır | Referans | Uymalı | Uymalı | Uymalı | Açık tanı |
| `FOR EACH` snapshot | Karşılaştır | Referans | Uymalı | Uymalı | Uymalı | Açık tanı |
| Kaynak ömrü/cleanup | Karşılaştır | Referans | Uymalı | Uymalı | Uymalı | Açık tanı |
| Çoklu kalıtım offset | Karşılaştır | Referans | Uymalı | Uymalı | Uymalı | Açık tanı |
| F80/F128 | Capability doğrula | Capability doğrula | Doğru destek veya ret | Doğru destek veya ret | Doğru destek veya ret | Açık tanı |
| Unsupported özellik | Açık tanı | Açık tanı | Açık tanı | Açık tanı | Açık tanı | Açık tanı |

AST-x64'in yeni özellik almasını durdurmak **T** bakım önerisidir; eski bağımlılık ve kullanıcı programları incelenmeden tamamen silinmez. AST interpreter hızlı tanı amaçlı korunabilir. MIR interpreter normatif semantik referans hedefidir; bu da gerçek kodun otomatik doğru olduğu anlamına gelmez.

## 27. Sessiz yanlış sonuç riskleri

Önceki metinlerde **323 açık sorun, 89 SESSİZ kayıt** raporlanmış. Bunlar güncel SORUN_TAKIP dosyasından yeniden sayılmış rakamlar **değildir**. Ancak sınıfın önceliği açıktır: derleyicinin desteklenmeyen özelliği doğruymuş gibi sonuçlandırması kabul edilemez.

**Yasak anti-pattern'ler:**

```basic
' İSTENMEYEN / KAVRAMSAL
FUNCTION Kok(x AS F64) AS F64
    ' Henüz uygulama yok
    RETURN 0           ' Yasak: destek yokken 0 üretme
END FUNCTION
```

```text
Unsupported feature -> explicit semantic/target diagnostic
Invalid conversion -> conversion error
Missing resource/INCLUDE -> primary source-location diagnostic
FFI mismatch -> ABI diagnostic
Unimplemented F128 -> error, NEVER silently F64
```

Eksik INCLUDE dosyasının sessiz boş okunması, hatanın bambaşka kaynak satırında bilinmeyen simgeye dönüşmesine yol açabilir; kaynak okuma hatasının **ilk neden** olarak korunması gerekir. `On Error` gibi genel yakalama hataları gizlememeli. Regresyon testleri negatif/hata çıktılarını da karşılaştırmalıdır.

## 28. Lexer/keyword, geri uyumluluk ve SHADOW

**K:** Çekirdek adlarında `_` ve özel tür sonekleri yok; case insensitive; kullanıcı tanımlayıcılarını gereksiz yere yeni reserved wordlerle kırmamak gerekir. `NAN`/`INF` açık özel kaynak öğeleridir; `VALUE`, `YIELD`, `EVEN`, `STREAM`, `TABLE`, `EFFECTS` gibi yeni yüzeyler mümkünse **bağlam içinde** tanınır.

| Sözcük | Tercih edilen bağlam | Global reserved olmalı mı? |
|---|---|---|
| `EVEN` / `AWAY` / `TRUNC` / `FLOOR` / `CEIL` | `ROUND(x,kip)` | Gerekli değil (T) |
| `VALUE` | Değer-WHILE `ELSE` | Bağlamsal önerilir |
| `YIELD` | Gelecek generator/STREAM | Çakışma için karar gerek |
| `DERIVE` | TYPE/CLASS nitelik bölümü | Bağlamsal |
| `SHADOW` | Kullanıcının yerleşik ad gölgelemesi | Önceki ayrı tasarım hedefi |
| `TABLE`/`STREAM`/`OBSERVABLE` | Tip/provider kaydı | Ayrı global motor zorunlu değil |
| `RENAME` / `PREFER` / `EXCLUDE` | CLASS gövdesi | Sınıf bağlamında |

**Örnek hedef:** `DECLARE FUNCTION Left(...) OF SHADOW` gibi önceki kullanıcı önerisinin varlığı korunur, ancak bu dosyadaki kaynaklar SHADOW ailesinin bütün ayrıntılı sözdizimini sağlamadığı için yeni kesin gramer çıkartılmaz.

## 29. Gizli bellek, allocation raporu ve kaynak güvenliği

Önceki yanlış öneri “dilde hiçbir gizli bellek ayırma olamaz” gibi mutlak bir ifadeydi. `STRING`, LIST, closure ve STREAM gibi yönetilen yapılar gerektiğinde heap kullanabilir. Korunması gereken ilke: **yeni özelliği kullanmayan eski programın zorunlu maliyeti artmasın; kullanan programda tahsis sebebi, sahibi ve başarısızlık yolu tanımlı olsun.**

| Özellik | Olası maliyet | Kabul yaklaşımı |
|---|---|---|
| FOR EACH snapshot | Öğe görünümü/kopya | Gerçek snapshot; alloc-report |
| DO EACH | Generation/konum | Canlı değişiklik kuralları |
| LIST OF ANY | Tip kimliği/boxing | 16 bayt sabit vaadi yok |
| REF | Owner, lifetime/generation | Sabit 24 bayt vaadi yok |
| Closure | Capture environment | Escaping yaşam ve cleanup |
| STREAM | Buffer/materializasyon | Açık kapasite/sahiplik |
| TASKSCOPE | Worker/group sahipliği | Görev temizliği |
| TABLE | Result materialization | Provider sahibi |
| OBSERVABLE | Abone listesi/kuyruk | Bounded queue/backpressure |

**T — Önerilen CLI:** `uxb chk --alloc-report` veya mevcut CLI biçimine uyumlu eşdeğer komut. Görülecek alanlar: dosya/satır, allocation nedeni, statik/dinamik sayısı, owner, release, peak RSS, potansiyel leak, aktarılan ownership. Mevcut `uxb` CLI bunu destekliyor diye iddia edilmez.

## 30. Eski P0–P8 planının korunması

| Paket | Daha önce hazırlanan bağımlılık grubu | Buradaki ilişkisi |
|---|---|---|
| **P0** | Karar/uygulama/test envanteri | K/B/R/T çatışma kapısı, capability manifest |
| **P1** | S-030 ömür ve TASK temeli | N03/N04; güvenli cleanup |
| **P2** | Iterator ABI, MIR verifier, tip/layout | FOR/DO EACH, N06, N13 tabanı |
| **P3** | Sayılar, PTR/REF, OOP, koleksiyonlar, kütüphaneler | TipN, BIGI, dönüşüm, N14/N15 |
| **P4** | Önişlemci/META, kanonik MIR | Aynı semantik ve tanı |
| **P5** | OPTION, RESULT, MATCH, değer WHILE | N01 ve hata modeli |
| **P6** | Generic, lambda, closure, STREAM | `LIST OF T`, N05 |
| **P7** | TASKSCOPE, FOR AWAIT, görev sahipliği | N03, N05/N09 async |
| **P8** | PIPE, kontrat, TABLE, OBSERVABLE, EFFECTS | N07/N09/N10/N11 |

**Paket sırası, S-001–S-713 gibi sorun kayıtlarının gerçek öncelik, regresyon ve kapatma sırasını iptal etmez.** Paket, bağımlılık kümelenmesidir; tamamlanmış kod listesi değildir. Yeni ve ikinci bir kopuk yol haritası üretmek yerine bu sıraya karar uzlaştırma/test kapıları eklenir.

---
# XIV. Komut, işlev, tip ve sözdizimi kataloğu

Bu dizin, **bu konuşma ve sağlanan dosyalarda anılan** yüzeyleri toplar. uXBasic'in bütün tarihsel komutlarının eksiksiz ansiklopedik listesi değildir. Bir satırın bulunması, derleyicide çalıştığının kanıtı değildir. `K/B` korunmuş/önceden belgelenmiş; `T` yeni öneri; `A` çözülmemiş; `R` yalnız raporlanan uygulamadır.

## 31. Bildirim, kontrol akışı ve nesne komutları

| Komut/yapı | Kanonik/örnek yazım | Anlam | Statü |
|---|---|---|---|
| `DIM` | `DIM x AS I32 = 10` | Bildirim | B |
| `CONST` | `CONST PI AS F64 = ...` | Sabit | B |
| `REDIM` | `REDIM a(0 TO 100)` | Dizi yeniden boyutlama | B |
| `REDIM PRESERVE` | `REDIM PRESERVE a(...)` | İçerik koruyarak genişleme | B |
| `FOR EACH` | `FOR EACH x IN kaynak ... NEXT` | Snapshot iterasyon | K |
| `DO EACH` | `DO EACH x IN kaynak ... LOOP` | Live iterasyon | K |
| `BREAK` | `BREAK` | Döngüden çık | K/B |
| `CONTINUE` | `CONTINUE` | Sonraki iterasyon | K/B |
| `EXIT FOR` | `EXIT FOR` | FOR ailesinden çık | B |
| `EXIT DO` | `EXIT DO` | DO ailesinden çık | B |
| `RETURN` | `RETURN ifade` | Fonksiyon/metottan çık | K |
| `WHILE` | `WHILE kosul ... WEND` veya `END WHILE` | Döngü | B; iki kapanışın grammar durumu A |
| `BREAK VALUE` | `BREAK VALUE ifade` | Değerli WHILE'den erken sonuç | B/T |
| `VALUE` | `VALUE ifade` | Değerli WHILE ELSE sonucu | T; N01 açık |
| `YIELD` | `YIELD ifade` | BSS'de ELSE sonucu, ileri generator | A — çakışma |
| `IF/THEN/ELSE` | `IF kosul THEN ... ELSE ... END IF` | Koşul | B |
| `SELECT CASE` | `SELECT CASE x ... END SELECT` | Değer seçimi | B; TipN kapsamı A |
| `TRY/CATCH` | `TRY ... CATCH e AS ERROR(...) ... END TRY` | Hata işleme | B/R |
| `CLASS` | `CLASS D EXTENDS A,B ... END CLASS` | Sınıf ve kalıtım | B/T |
| `INTERFACE` | `INTERFACE I ... END INTERFACE` | Arayüz | B, tam sözdizimi verilmedi |
| `IMPLEMENTS` | `CLASS C IMPLEMENTS I` | Arayüz yükümlülüğü | B |
| `ABSTRACT` | `ABSTRACT CLASS C` | Soyut sınıf | B |
| `FINAL` | `FINAL CLASS C` | Daha fazla türetme yasağı hedefi | B |
| `SEALED` | `SEALED CLASS C` | Kapalı sınıf niteliği | B; FINAL farkı A |
| `PUBLIC` | `PUBLIC` / `PUBLIC:` | Açık üye bölümü | B; kanonik noktalama A |
| `PRIVATE` | `PRIVATE` | Özel üye bölümü | B |
| `PROTECTED` | `PROTECTED` | Alt sınıf erişimi | B |
| `RESTRICTED` | `RESTRICTED` | Kısıtlı üye | B; erişim ayrıntısı A |
| `FRIEND` | `FRIEND ad` | Dost erişim | B |
| `MIXIN` | `MIXIN C` | Davranış katkısı | B; ayrıntı A |
| `DECORATOR` | `DECORATOR Ad(args)` | Derleme zamanı etiket | B; ayrıntı A |
| `METHOD` | `METHOD Ad(...) AS T ... END METHOD` | Sınıf metodu | B |
| `OVERRIDE METHOD` | `OVERRIDE METHOD Ad(...) AS T` | Taban implementasyonunu değiştir | B |
| `VIRTUAL` | `VIRTUAL METHOD ...` | Dinamik dispatch | B |
| `PROPERTY` | `PROPERTY ...` | Özellik | B; gramer A |
| `OPERATOR` | `OPERATOR ...` | Operatör overload | B; gramer A |
| `MAGIC` | `MAGIC_*` ailesi | Özelleşmiş operatör/lifecycle hook | B; ayrıntı A |
| `CONSTRUCTOR` | `CONSTRUCTOR(...)` | Nesne kurucusu | B; örnekler `SUB NEW` de kullanır |
| `DESTRUCTOR` | `DESTRUCTOR ...` | Kaynak yıkımı | B; kesin yazım A |
| `NEW` | `NEW Sinif()` | Nesne oluşturma | B |
| `DELETE` | `DELETE x` | Nesne sonlandırma | B; çoklu kalıtımda doğrulanacak |
| `PREFER` | `PREFER A.Hesapla` | Kalıtım üye tercihi | B |
| `RENAME` | `RENAME A.M AS YeniAd` | Kalıtım üyesini yeniden adlandır | B |
| `EXCLUDE` | `EXCLUDE B.M` | Görünür taban üyesini dışla | B |
| `SUPER` | `SUPER[A].M()` / `SUPER[A](args)` | Sınıf içi taban çağrısı | B |
| `BASE` | `BASE(d,A.G).M()` | Nesneden taban yol görünümü | T |
| `BASEVIEW` | `BASEVIEW(d,A)` | BASE'in eski öneri adı | E/T; kanonik seçim BASE |
| `ALIAS` | `ALIAS UzunAd AS KisaAd` | Genel alternatif ad | B/T, tam grammar A |
| `DERIVE` | `TYPE T DERIVE EQ,HASH,...` | Gerçek gövde üret | B/T |
| `DECLARE` | `DECLARE FUNCTION...` / `DECLARE SUB...` | İleri bildirim | B; zorunlu değil |
| `SHADOW` | `DECLARE FUNCTION Left(...) OF SHADOW` | Yerleşik ad gölgeleme | Önceki öneri, gramer A |

## 32. Tip, koleksiyon, veri ve bellek sözdizimleri

| Yapı | Yazım | Açıklama | Statü |
|---|---|---|---|
| `I8/I16/I32/I64` | `DIM n AS I64` | İşaretli tamsayı | K |
| `U8/U16/U32/U64` | `DIM n AS U64` | İşaretsiz tamsayı | K |
| `I8N/.../I64N` | `DIM n AS I32N` | Sentinel NaN/INF | R/B |
| `U8N/.../U64N` | `DIM n AS U32N` | Sentinel NaN/+INF | R/B |
| `F32/F64/F80/F128` | `DIM f AS F128` | Kayan nokta | B |
| `BIGI`/`BIGINT` | `DIM n AS BIGI` | 64 bit üstü kesin tamsayı | K |
| `BIGF/BIGD/BALL` | `DIM v AS BIGD` | Büyük sayı/aralık | B |
| `BOOLEAN` | `DIM ok AS BOOLEAN` | TRUE=-1, FALSE=0 | K |
| `STRING` | `DIM s AS STRING` | UTF-8 mevcut davranış | B |
| `WSTRING` | `DIM w AS WSTRING` | Windows UTF-16 bağlamı | B |
| `OBJECT` | `DIM x AS OBJECT` | Nesne referansı | B/T |
| `ANY` | `DIM x AS ANY` | Dinamik değer/tip | T |
| `TYPE` | `TYPE A ... END TYPE` | Yönetilen UX kayıt | K/B |
| `STRUCT` | `STRUCT A ABI C PACK 1 ALIGN 1` | Dış layout | K/B |
| `UNION` | `UNION A ABI C ... END UNION` | Örtüşen alanlar | K/B |
| `ENUM` | `ENUM Ad AS I32 ... END ENUM` | Adlandırılmış tamsayı sabitleri | B |
| Dizi | `DIM a(0 TO 10) AS I32` | Tek/çok boyutlu | B |
| `LIST` | `DIM l AS LIST OF I32` | Tipli sıralı koleksiyon | T |
| `DICT` | `DIM d AS DICT OF STRING,F64` | Tipli eşleme | T |
| `SET` | `DIM s AS SET OF I32` | Tipli benzersiz küme | T |
| `PTR` | `DIM p AS PTR` | Ham byte adres | K/B |
| `PTR TO T` | `DIM p AS PTR TO I32` | Tipli adres/stride | T |
| `REF TO T` | `DIM r AS REF TO I32` | Owner/generation/sınır | T |
| `OPTION OF T` | `DIM x AS OPTION OF I32` | Var/yok | B/T |
| `RESULT OF T,E` | `DIM x AS RESULT OF I32,ERROR` | Başarı/hata | B/T |
| `TASK OF T` | `DIM t AS TASK OF I32` | Tipli görev sonucu | B/T |
| `STREAM OF T` | `DIM s AS STREAM OF I32` | Akış | T |
| `OBSERVABLE OF T` | `DIM o AS OBSERVABLE OF F64` | Tepkisel değer akışı | T |
| `TABLE` | `TABLE` / `FROM/WHERE/SELECT` | Provider sorgu | T, grammar açık |

## 33. Sayısal işlevler ve metin dönüştürme

| İşlev | Örnek yazım | Sonuç/iş | Statü |
|---|---|---|---|
| `INT` | `INT(-2.1)` | I32 -3 | R/B |
| `FIX` | `FIX(-2.9)` | I32 -2 | R/B |
| `CINT` | `CINT(2.5)` | I32 2 (EVEN) | R/B |
| `CLNG` | `CLNG(2.5)` | I32 2 (EVEN) | R/B |
| `CSNG` | `CSNG(x)` | F32 | R/B |
| `CDBL` | `CDBL(x)` | F64 | R/B |
| `I32` | `I32(2.9)` | I32 2, aralık denetimli | R/B |
| `I64` | `I64(ROUND(x))` | I64, açık dönüşüm | T/B |
| `F64` | `F64(x)` | F64'e hedef yuvarlama | B |
| `BIGI` | `BIGI(x)` | Kayıpsız geniş tamsayıya geç | K/T |
| `ROUND` | `ROUND(3.5,EVEN)` | Giriş tipinde 4 | T |
| `ROUND` | `ROUND(2.5,AWAY)` | Giriş tipinde 3 | T |
| `SGN` | `SGN(-9)` | I32 -1 | B |
| `ABS` | `ABS(x)` | Mutlak değer; MIN sınırı denetim | B/A |
| `ISNAN` | `ISNAN(x)` | BOOLEAN | R/B |
| `ISINF` | `ISINF(x)` | BOOLEAN | R/B |
| `ISFINITE` | `ISFINITE(x)` | BOOLEAN | R/B |
| `ISNONFINITE` | `ISNONFINITE(x)` | NAN veya INF? | T |
| `VALI32` | `VALI32("42")` | I32; 61xx hata | R |
| `VALU64` | `VALU64(s)` | U64; kayıpsız ayrıştırma | R |
| `VALI32N` | `VALI32N("NAN")` | I32N sentinel | R |
| `VALF32`/`VALF64` | `VALF64("0.1")` | İkili kayan nokta | R |
| `VAL(OF T,s)` | `VAL(OF I32, s)` | Tipli parser | R/T |
| `STR` | `STR(n)` | Sayısal metin/roundtrip | B |
| `LEN` | `LEN(s)` | UTF-8 bayt | B |
| `LEN` | `LEN(UTF16,s)` | UTF-16 birimi | T |
| `LEN` | `LEN(GRAPHEME,s)` | Grapheme kümesi | T |
| `CPLEN` | `CPLEN(s,konum)` | Konumdaki UTF-8 kod noktasının byte genişliği | B |
| `SIZEOF` | `SIZEOF(Tip)` | Layout boyutu | B |
| `OFFSETOF` | `OFFSETOF(Tip,"alan")` | Alan ofseti | B |
| `LBOUND` | `LBOUND(a,1)` | Alt sınır | B |
| `UBOUND` | `UBOUND(a,1)` | Üst sınır | B |
| `TYPEINFO` | `TYPEINFO(F80).ALIGN` | Tip descriptor sorgusu | T |

## 34. Sayısal ve koleksiyon runtime hata yüzeyi

| Aile | Komut | İlgili hata türleri |
|---|---|---|
| Tipli text parser | `VALI32/VALF64/VAL(OF T,...)` | 6101,6102,6103 |
| Float/sentinel → normal integer | `CINT`, `FIX`, `I32` | 6104 |
| Sayısal aralık dönüşümü | `I8/U8/CINT/CLNG` | 6106 |
| `CHECKED` aritmetik | `+,-,*,\,MIN/-1,ABS` | Ayrı aritmetik taşma tanısı **A** |
| Normal integer / 0 | `\`, `MOD` | Ayrı bölme tanısı **A** |
| Hatalı EACH | FOR/DO, nesil/iterator | Provider/iterasyon tanısı **A** |
| Geçersiz REF | REF erişimi | Lifetime/bounds tanısı **A** |
| Belirsiz çoklu kalıtım | SUPER/BASE/çıplak üye | `UXB_AMBIGUOUS_MEMBER`, `UXB_AMBIGUOUS_SUPER` (B) |
| Desteklenmeyen hedef | F128, CLASS, STREAM vb. | Açık capability tanısı |

## 35. Meta, fonksiyon ve görev yüzeyi

| Yüzey | Kanıtlanan biçim | Dikkat |
|---|---|---|
| `DECLARE FUNCTION` | `DECLARE FUNCTION Ad(...) AS T` | Ön bildirim isteğe bağlı |
| `DECLARE SUB` | `DECLARE SUB Ad(...)` | Ön bildirim isteğe bağlı |
| `DECLARE EVENT` | Aile olarak önceki konuşmada var | Parametre grameri kaynaksız kesinleşmez |
| `DECLARE PIPE` | Aile olarak önceki konuşmada var | Parametre grameri kaynaksız kesinleşmez |
| `DECLARE THREAD` | Aile olarak önceki konuşmada var | Parametre grameri kaynaksız kesinleşmez |
| `DECLARE PARALEL` | Aile olarak önceki konuşmada var | Parametre grameri kaynaksız kesinleşmez |
| `FUNCTION/END FUNCTION` | `FUNCTION F(x AS I32) AS I32 ... END FUNCTION` | Tipli sonuç |
| `SUB/END SUB` | `SUB S() ... END SUB` | Değersiz yordam |
| `EVENT` | Olay | OBSERVABLE ile eşit değil |
| `PIPE` | Tipli üretim/tüketim | P8 owner kontratı |
| `THREAD` | Eşzamanlı iş | P1/P7 cleanup |
| `PARALEL` | Görev ailesi | P1/P7 cleanup |
| `TASKGROUP` | Grup tutamacı | Orphan task engeli |
| `SPAWN` | Yeni görev | Worker/resource |
| `JOIN` | Tamamlanma bekle | Birincil/ikincil hata |
| `CANCEL` | İptal talebi | İptal düzeni |
| `TASKSCOPE` | `TASKSCOPE g AS TASKGROUP ... END TASKSCOPE` | T, açık concurrency |
| `MATCH` | Desen eşleme | T, kesin grammar yok |
| `REQUIRES` | Önkoşul | T |
| `ENSURES` | Sonkoşul | T |
| `INVARIANT` | Değişmez | T |
| `OLD` | `OLD(expr)` | Başlangıçta skaler önerisi |
| `EFFECTS` | PURE/IO vb. annotation/inference | T |

**İleri not:** Konuşma metinlerinde geçen `OPTION OVERFLOW CHECKED`, `ROUND(x,EVEN)`, `BASE(...)`, `VALUE`, `STREAM OF`, `OBSERVABLE OF`, `TYPEINFO` ve `ABI BINARY` bir tasarımdır. Bunları çalışan hazır komut olarak toplu API listelerine taşımak doğru olmaz.

---

# XV. Hedef test matrisi ve uygulanabilir denetim yönergesi

## 36. Sayısal alt sistem için sınır ve regresyon örnekleri

```basic
' Hedef test örnekleri; mevcut derleyicide çalıştıkları bağımsız doğrulanmadı.

' 1. ROUND kipleri
PRINT ROUND(F64(2.5), EVEN)            ' 2
PRINT ROUND(F64(2.5), AWAY)            ' 3
PRINT ROUND(F64(-2.5), EVEN)           ' -2
PRINT ROUND(F64(-2.5), AWAY)           ' -3
PRINT ROUND(F64(-2.9), FLOOR)          ' -3
PRINT ROUND(F64(-2.9), TRUNC)          ' -2
PRINT ROUND(F64(-2.9), CEIL)           ' -2

' 2. I32 dönüşüm farkları
PRINT INT(-2.9)                        ' -3
PRINT FIX(-2.9)                        ' -2
PRINT CINT(3.5)                        '  4
PRINT CLNG(3.5)                        '  4
PRINT I32(3.5)                         '  3

' 3. TipN aralığı ve özel değer
DIM t AS I8N = 126
PRINT t + I8N(1)                       ' INF
DIM n AS I8N = NAN
PRINT ISNAN(n)                          ' TRUE

' 4. BIGI açıklığı
DIM u AS U64 = 10000000000
DIM kesin AS BIGI = BIGI(u) * BIGI(u)
PRINT kesin                             ' 100000000000000000000

' 5. Kuvvet ve XOR
PRINT -2 ** 2                         ' -4
PRINT (-2) ** 2                       ' 4
PRINT 6 ^ 3                           ' 5
PRINT 6 XOR 3                         ' 5
```

### 36.1. Yanlış/negatif testler

```basic
' Hedef negatif test vakaları; 0 dönüp geçilmemeli.
' VALI32("2.7")     -> 6102
' VALI8("300")     -> 6103
' CINT(NAN)        -> 6104
' I8(128)          -> 6106
' U8(-1.0)         -> 6106
' CINT("12")       -> S-738 tip hatası
' BASE(d, Bilinmeyen) -> yersiz taban yolu diagnostic
' FOR EACH x IN sonsuzStream -> snapshot capability diagnostic
' REF, REDIM sonrası -> invalid reference diagnostic
' F128 desteklenmeyen backend -> açık UNSUPPORTED
' I64 + U64, kayıpsız tür yoksa -> açık cast/BIGI isteği diagnostic
```

### 36.2. Öğelerin ve altı hedefin doğrulama şeması

| Boyut | Her testte kaydedilecek |
|---|---|
| Girdi | Kaynak kod, literal bit/desen, derleyici argümanları |
| Derleme | PASS/FAIL, tanı kodu, kaynak konumu, MIR doğrulama |
| Statik semantik | İfade sonucu TypeId/overload/overflow mode |
| Runtime | Değer, bit deseni, BOOLEAN işareti, NaN/INF sınıfı |
| İstisna | Birincil/suppressed hata, hedef eşitliği |
| Kaynak ömrü | Iterator.Close, task cleanup, REF generation |
| Performans | Compile time/runtime, peak RSS, alloc count |
| Hedef | AST, MIR, x64, JS, WASM, legacy AST-x64 capability |
| Test kanıtı | Kaynak SHA, compiler build ID, test tarihi, gerçek terminal çıktısı |

### 36.3. Eski test raporlarının doğru statüsü

| Rapor | Önceki metindeki iddia | Bu belgede kabul edilen kanıt statüsü |
|---|---|---|
| `tests/tipn_p3_20261119` | 25/25, altı motor | **R**; testler bu turda çalıştırılmadı |
| `tests/tip_p4_conv_20261121` | 18/18 | **R**; testler bu turda çalıştırılmadı |
| `semantic_tipn.fbs` | TipN semantic uygulaması | Dosya adı R, kod içeriği bu turda görülmedi |
| `semantic_conv_check.fbs` | R/F/T dönüşüm denetimi | Dosya adı R, kod içeriği bu turda görülmedi |
| `type_builtin_registry.fbs` | Yerleşik dönüş tipi | Dosya adı R, registry yeniden incelenmedi |
| `323 açık / 89 SESSİZ` | Sorun sayısı | R; güncel sorun defterinden yeniden sayılmadı |

Kapanış ölçütü yalnız “test PASS” değildir; negatif test, kaynak/motor eşliği, bellek/ömür, ABI, derleme zamanı sabit hesap ve regresyon da istenir.

---

# XVI. Kullanıcı kararları, eksik sözleşmeler ve önerilen kesinleştirme sırası

## 37. Bu konuşmanın sonunda bağlayıcı biçimde korunacaklar

| Kimlik | Hüküm | Niteliği |
|---|---|---|
| K-01 | `FOR EACH` sığ değer snapshot; `FOR EACH STATIC` kopyasız + programcı garantisi; `DO EACH` canlı | 30.11.2026 kullanıcı kararı |
| K-02 | Virülle verilen kaynak ifadeleri için üçlü keyfî sınır yok; aynı öğe türü ilkesi; tuple bağlama tipleri farklı olabilir | Kullanıcı amacı + teknik ayrım |
| K-03 | `^` XOR; `**` kuvvet | Kullanıcı korunan kararı |
| K-04 | `TYPE`, `STRUCT`, `UNION` ayrı; STRUCT'ta ABI C/PACK/ALIGN korunur | Kullanıcı kararı |
| K-05 | Gerçek data-bearing multiple inheritance, seçici miras alma hedefi korunur | Kullanıcı hedefi |
| K-06 | Ham PTR kaldırılmaz; güvenli REF yanına eklenir | Korunan bellek ilkesi |
| K-07 | `BOOLEAN`, `TRUE=-1/FALSE=0`, tırnaksız özel `NAN/INF` korunur | Korunan ilke |
| K-08 | TipN yalnız I/U ailesindedir; `F32N–F128N` eklenmez | Son kullanıcı düzeltmesi |
| K-09 | Sabit genişlikli I/U 64 bitin üzerinde yeni `I128/U128` çekirdek tipi eklenmez; `BIGI/BIGINT` kullanılır | **En son kullanıcı tercihi** |
| K-10 | Geçmiş BASIC kaynakları açısından `CLNG`, `CSNG`, `CDBL` gibi dönüşüm adları sebepsiz kaldırılmaz | Kullanıcı isteği ve uzlaştırma |
| K-11 | Çekirdek adlarında `_`, tür soneklerinde `$/%/#` kullanılmaz; case insensitive | Korunan ilke |
| K-12 | Kanonik MIR, ortak tip/diagnostic ve sessiz yanlış sonuç üretmeme hedefi sürer | Korunan mimari ilke |

**Not:** `K-01...K-12` bu dokümanın okunabilir sıralama kimlikleridir. Önceki BSS'nin gerçek `K01...` kayıt numaralarıyla *aynı resmî kayıt* olarak kullanılmamalı; kayıt dosyasına işlerken mevcut ID envanteriyle eşleştirilmelidir.

## 38. Uzlaştırılmış fakat kaynak/kullanıcı onayı bekleyen kararlar

| Kimlik | Önerilen değer | Hâlâ açık neden |
|---|---|---|
| A-01 | Elmas kalıtımda **tek ortak G** varsayılan | Eski §11.9 var; N15 iki kopya; layout/ABI doğrulaması gerek |
| A-02 | `BASE(d,A.G)` ve `SUPER[A.G]` | Sonraki öneri, kabul edilmiş compiler grammar değil |
| A-03 | `VALUE x` N01 normal bitiş sonucu; `BREAK VALUE x` erken sonuç | `ELSE YIELD` eski BSS ile çelişir |
| A-04 | `LEN(s)` UTF-8 bayt; `LEN(UTF8/UTF16/UTF32/CODEPOINT/GRAPHEME,s)` | Yeni seçicilerin parser/Unicode davranışı henüz yok |
| A-05 | `LIST/DICT/SET OF` generics | ABI, TypeRef, untyped LIST geçişi eksik |
| A-06 | `ROUND(x)` varsayılan `EVEN` ve beş kip | Son turda önerildi, kullanıcı onayı/test gerekli |
| A-07 | Normal işaretli I/U aritmetik için WRAP, opsiyonel CHECKED | İşaretli motorlar ve tip yükseltmesi doğrulanmadı |
| A-08 | SATURATE ilk sürümde yok, ileride açık seçime bağlı | İhtiyaç/kullanıcı kararı açık |
| A-09 | Tek başına `T→TN` dönüşümde eski SATURATE yerine CHECKED | K-E raporuyla doğrudan çelişir |
| A-10 | N14 overload tam eşleşme/kayıpsız genişleme | İmza/method/ANY/generic ranking tam değil |
| A-11 | REF owner/generation/lease, boyutu ABI sonrası | Kamu ABI ve eşzamanlı yaşam tamam değil |
| A-12 | STRUCT'ta ENDIAN/bitfield ek sözleşmesi | C ABI ile binary layout ayrılmalı |
| A-13 | Multi-dimensional EACH ve CHAIN | Eski tek boyut kısıtı, yeni genel iterasyon hedefi |
| A-14 | TABLE/OBSERVABLE/EFFECTS public grammar | Provider/registry henüz doğrulanmadı |
| A-15 | Hata kodları: aritmetik overflow ve integer divide-by-zero | Eldeki kaynaklar kesin kod vermiyor |
| A-16 | F80/F128 ve N tiplerinin bütün motorları | Kimi kaynaklarda unsupported olarak raporlanıyor |
| A-17 | U8/I8 gibi küçük türlerin ortak işlem tipi | Dönüşüm ve overflow sonucunu kökten etkiler |
| A-18 | `INT/FIX` I32 dönüşünün 64-bit/Big türlere genişletilmesi | P4 raporunu sessiz değiştirmemek gerekir |
| A-19 | N03 TASKSCOPE ile ATTACH/ADOPT/OUTCOME ilişkisi | TASKGROUP/RESULT/cleanup denetimi gerekir |
| A-20 | `OLD`, closure ve snapshot gizli tahsislerinin sınırı | Sahiplik/heap görünürlüğü gerekir |

Bu tablo eksiklikleri **saklamaz**. Bir aşamanın hedef semantiği önerilmişse, o aşamanın uygulanmadığı veya henüz kararlaştırılmadığı ayrı kaydedilir. Bu dosya, kullanıcının eski kararlarını yeni model önerileriyle kendiliğinden değiştirme yetkisi kullanmaz.

## 39. Uygulayıcı geliştirici veya yapay zekâ için emredici denetim dizisi

1. **Kaynağı bul:** Mevcut `src`, `tests`, `docs`, karar/sorun defteri sürümlerini ve SHA/build kimliğini envantere al. Bu dosyanın örneğini çalışan test sanma.
2. **Karar eşle:** Her yeni işlem için korunmuş K, eski BSS K/N, son kullanıcı K, R uygulama ve T öneri kartını çıkar. Çelişkiyi açık kaydet.
3. **Registry ve TypeRef'i doğrula:** Tip ID, signed/unsigned/N, BIGI, I/O ve F tiplerini yanlışlıkla eşleştirme. `I128`/`F*N` tiplerini yeni kullanıcı kararı olmadan ekleme.
4. **Sözleşme testini önce yaz:** ROUND ve CINT sınırları, U32 overflow, BIGI geçişi, EACH snapshot/live, BASE tek G, Unicode LEN örnekleri, REF lifetime, FFI.
5. **Tek semantik yol kur:** Parser -> semantic -> canonical MIR -> verifier; backend'de ayrı dil anlamı icat etme. Legacy yol desteklemiyorsa açıklayıcı diagnostic üret.
6. **Tanı ve hata kapısını koru:** 6101/6102/6103/6104/6106 ayrımını bozma. Arith overflow ve divide-by-zero için kod envanterine bak; rastgele kod verme.
7. **Kaynak temizle:** RETURN/BREAK/CANCEL/throw/Close/DELETE'de owner ve suppressed hata davranışını doğrula.
8. **Bütün motorları kıyasla:** Aynı değer, sonuç türü, signed zero/NaN sınıfı, hata kodu ve yan etki sırası.
9. **Sıfır/boş fallback taraması yap:** Silent failure ve yanlış başarıları engelle.
10. **Performansı ölç:** Tahsis sayısı, peak RAM, runtime, binary, derleme süresi ve eski karşılaştırma dosyasına göre değişim.
11. **Uyumluluk geçişini yönet:** Klasik işlevleri kaldırma; çekirdek adlarında `_`/sonek yasağını koru; yeni `VALUE/EVEN` gibi sözcükleri gerekiyorsa bağlamsal çöz.
12. **Gerçek kanıtla kapat:** Kaynak diff + test komutları + gerçek stdout/stderr + negatif test + MIR/ABI kanıtı + karar değişikliği notu olmadan “tamamlandı” yazma.

## 40. Korunacak kapsam ve özellik teslim sırası

1. **Mevcut sorun kapatma kapısı:** Önce sessiz yanlış sonuçlar ve yanlış ABI/ömrü; S numaralı sorun öncelikleriyle uyum.
2. **P0–P2:** Kaynak/karar envanteri; kaynak sahipliği; iterator Create/Next/Close; MIR verifier.
3. **P3:** N tamsayı aralıkları, R/F/T dönüşümleri, `ROUND` kipleri, BIGI açık yükseltme, OOP/BASE/REF, tipli koleksiyon temel API.
4. **P4:** Tek registry + PP/MIR META uzlaştırması, `^`/`XOR` öncelik ve `**` bağlanma.
5. **P5:** N01 `VALUE`/`YIELD` kararı, `OPTION/RESULT/MATCH`.
6. **P6:** `OF` generic instantiation, closure lifetime, STREAM.
7. **P7:** TASKSCOPE/async FOR AWAIT/cancellation.
8. **P8:** Kontrat, TABLE provider, OBSERVABLE/EVENT farkı, EFFECTS, PIPE entegrasyonu.

Bu sıra yeni bağımsız yol haritası değildir; önceki P0–P8 planının bu görüşmede konuşulan karar uzlaştırma ve test görevleriyle açıklanmış biçimidir.

---

# XVII. Net sonuç ve nihai başvuru özeti

**Bu görüşmenin son geçerli kararları:**

1. **Sabit 128-bit tamsayı eklenmez.** `I128/U128` önerisi geçersizleşmiştir; 64 bit üstü kesin tamsayı için `BIGI` açıkça kullanılır. Bunun sonucu `I64+U64` gibi işlemlerde genel kayıpsız 64-bit ortak tip olmadığı unutulmaz.
2. **Kayan nokta N tipleri eklenmez.** `F32/F64/F80/F128` NaN/INF taşır; `I/U-N` yalnız sentinel tamsayı ailesidir.
3. **Yuvarlama ve dönüşüm ayrıdır.** `INT=FLOOR`, `FIX=TRUNC`, `CINT=EVEN`, `CLNG=EVEN`, `I/U(x)=TRUNC+RANGE`, `ROUND(mode)` yeni genel yuvarlama yüzeyi olarak önerilir. `ROUND` default `EVEN` **son öneridir, henüz doğrulanmış K değildir**.
4. **Overflow tür ailelerine göre ayrılır.** Normal integer aritmetiği için WRAP/CHECKED tartışması, N için INF/NAN, F için IEEE, BIGI için kaynak sınırı. Dönüşümler overflow seçeneğinden ayrı **checked** kalır.
5. **Kalıtım seçicidir.** `PREFER`, `RENAME`, `EXCLUDE`, `OVERRIDE`, `SUPER` eski hedefi korunur. `BASE` yeni öneridir; tek ortak G modeline dönülmüştür, fakat yapıcı, ABI ve default-onay konusu hâlâ açık belirtilmiştir.
6. **EACH üç kipli sözleşmedir.** `FOR EACH` sığ değer snapshot, `FOR EACH STATIC` no-copy ve programcı garantisi, `DO EACH` live. Derin kopya örtük yapılmaz; raw PTR/FFI bellek güvenliği K-MEMORY kararına tabidir.
7. **LEN tek aile olarak genişletilebilir.** Eski `LEN(s)` UTF-8 bayt kalır, seçiciler Unicode ölçülerini ayrıştırır; `CPLEN(s,konum)` eski farklı anlamıyla korunur.
8. **`LIST OF T`, `DICT OF K,V`, `SET OF T` hedefi açıktır.** `ANY` ve OBJECT farklıdır; fiziksel layout/koleksiyon sınırları uydurulmaz.
9. **TYPE/STRUCT/UNION üç ayrı yapıdır.** ABI C/PACK/ALIGN, yönetilen TYPE ve UNION overlay amaçları birleştirilmez. DERIVE gerçek gövde üretir.
10. **N01–N15 silinmemiştir.** Her biri üstte durum, sözdizimi, kural, engel ve kabul testiyle tanımlanmıştır. Birçoğunun tam public grammar'ı kaynak metinlerde bulunmadığı için uygulanmış varsayılmaz.
11. **Mimari kanonik MIR etrafında sürer.** Hedef motorlar aynı değer ve hatayı vermek zorundadır; unsupported özelliğin sessizce hesap yapıyor gibi davranması yasaktır.
12. **Bu belge kabul/uygulama ayrımını korur.** Açık kararlar A cetvelinde, kaynak doğrulama eksikleri R cetvelinde durur. User onayı/test olmadan yeni özellik “kesinleşmiş ve çalışıyor” diye raporlanmaz.

**Son cümle:** uXBasic'in sonraki tasarım çalışması için ilke “yeni bir sözcük/tip eklemekten önce mevcut sistemlerin anlamını, sahipliğini, dönüşümünü ve hedef motorlarda eşdeğerliğini kesinleştirmek” olmalıdır. Böylece dilin yetenekleri küçülmez, ama karar ve uygulama çelişkileri büyümez.

---

*Belge sonu — Bu sürüm yalnız sağlanan konuşma/metin kapsamından derlenmiştir.*
