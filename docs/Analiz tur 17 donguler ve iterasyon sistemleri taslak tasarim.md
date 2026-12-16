# Analiz: TUR17'ye Ertelenen Bağımsız Dil Tasarımı — Kapsam Kilidi


> **Bağlayıcı K-01 kararı (30.11.2026):** `FOR EACH` öğe değerlerinin sığ snapshot'ını alır; `FOR EACH STATIC` aynı kaynağı kopyalamadan dolaşır ve değişmezlik garantisini programcıya bırakır; `DO EACH` canlı dolaşır. Nesne öğesi kopyalanınca nesnenin kendisi derin kopyalanmaz. Derin kopya açık kütüphane işlemi olmalıdır. Raw PTR/typed PTR/doğrudan FFI erişiminin bellek güvenliği sorumluluğu programcıdadır; güvenli container/REF sözleşmeleri yine uygulanır. `FOR EACH SNAPSHOT` zorunlu yeni yazım değildir.

Bu belge bir **tasarım spesifikasyonu değil**, bir **kapsam sözleşmesidir (scope lock)**. Amacı, 16. turda dile getirilen ama 17. tura ertelenen tasarım taleplerinin unutulmamasını ve 17. turda ele alınacak konuların sınırlarının netleşmesini sağlamak. Aşağıda belgeyi yapısal, teknik ve risk açısından analiz ediyorum.

---

## 1. Belgenin Doğası ve Amacı

| Özellik | Değerlendirme |
|---|---|
| Tür | Kapsam kilidi / hatırlatıcı not (design memo) |
| Kapsam | 17. turda yapılacak dil tasarımının **konu listesi** |
| Hariç tutulan | Grammar, AST/HIR/MIR, motor değişiklikleri, kod yaması |
| Bağlayıcılık | "Bu turda kod yaması YOK" — kesin bir sınır çiziyor |

Belge, kendisini açıkça "17. tur tasarımının kendisi değildir" diye konumlandırıyor. Bu, **yanlış kapsam genişlemesini (scope creep)** önleyen sağlıklı bir mühendislik pratiğidir: tasarım kararları ile kapsam taahhüdü ayrı tutuluyor.

---

## 2. Mevcut Temel Fark: `FOR EACH` vs `DO EACH`

Belgenin en somut ve olgunlaşmış kısmı bu. İki politika net biçimde ayrıştırılmış:

- **`FOR EACH`** → snapshot / anlık değer politikası
- **`DO EACH`** → canlı yeniden değerlendirme politikası

**Kritik ayrım (belgede doğru vurgulanmış):**
1. **Koleksiyonun derin nesne grafiğinin snapshot'ı** — yapısal anlık görüntü
2. **İfade listesinin değer snapshot'ı** — virgülle ayrılmış kaynaklarda değerlerin dondurulması

Bu iki kavramın karıştırılması, dil tasarımında sık yapılan bir hatadır. Belge bunu `Klavuzu_V2_TR.md` §7.5'e referansla belgelendirmiş.

**Sorumluluk modeli:** Canlı koleksiyona öğe ekleme/silme/indeks değişimi **programcının sorumluluğunda** bırakılıyor. Varsayılan olarak fail-fast veya sonsuz döngü koruması **eklenmiyor**. Bu, dilin "sihirli koruma" yerine **açık sözleşme** tercih ettiğini gösteriyor — performans ve öngörülebilirlik lehine bir karar, ama güvenlik açısından tartışmaya açık.

> ⚠️ **Risk notu:** Sonsuz döngü korumasının varsayılan olarak yokluğu, `DO EACH` içinde koleksiyona ekleme yapan kullanıcı kodunda debug edilmesi zor hatalara yol açabilir. 17. turda en azından **opsiyonel bir debug/guard modu** tartışılmalı.

---

## 3. Tasarım Taleplerinin Sınıflandırılması

Belgedeki maddeleri teknik olgunluk ve bağımlılık açısından gruplandırıyorum:

### A. Döngü ifadesi olarak değer döndürme (en temel)
- `DO...LOOP` / `WHILE...WEND` için **değer döndüren döngü ifadesi**
- `BREAK value`
- **Türetilen sonuç tipi** (type inference)
- Erken `EXIT`, doğal koşul bitişi, boş döngü alternatifleri

> Bu, dilin **ifade-yönelimli (expression-oriented)** olup olmayacağını belirleyen temel karar. Diğer tüm maddeler bunun üzerine inşa edilecek. `BREAK value` semantiği, `FOR ELSE` ve `RETURN/THROW` etkileşimiyle doğrudan bağlantılı.

### B. İsimlendirilmiş döngüler ve kontrol akışı
- `BREAK label` / `CONTINUE label` / `EXIT DO label` alternatifleri
- **TRY/CATCH/FINALLY içinden hedefe atlama** ve temizleme (cleanup) sözleşmesi

> Buradaki en zor kısım, **etiketli atlamanın finally bloklarıyla etkileşimi**. Java'nın etiketli break'i, C#'ın `goto` yasağı ve Rust'ın `'label: loop` modeli farklı çözümler sunar. "Temizleme sözleşmesi" ifadesi, dilin **deterministik yıkım (deterministic destruction)** veya **defer/scope guard** modeline sahip olup olmadığını gündeme getiriyor.

### C. Desen eşleme ile döngü
- `WHILE LET` / desen eşleme
- Option/Result/variant tasarımı
- Bağlanan değişkenin kapsamı
- Yanlış eşleşmedeki akış

> Bu madde, dilin **sum type / variant** altyapısına bağımlı. Eğer Option/Result henüz tasarlanmadıysa, `WHILE LET` bunun üzerine oturamaz → **bağımlılık sırası** kritik. Rust'ın `while let Some(x) = iter.next()` modeli referans alınabilir.

### D. Fonksiyonel koleksiyon işlemleri
- MAP / FILTER / REDUCE
- Sıradan kütüphane fonksiyonu mu, `GENERIC` / lambda / `FUNCTION PTR` protokolü mü?
- **Lazy vs eager** ve `DO EACH` canlı akışı farkı

> Burada iki mimari karar var: (1) MAP/FILTER/REDUCE dilin **çekirdeğinde mi kütüphanede mi** olacak; (2) **lazy** ise `DO EACH`'in canlı yeniden değerlendirmesiyle etkileşimi nasıl olacak. Lazy + canlı kaynak kombinasyonu, snapshot semantiğiyle çelişebilir → dikkatli bir **değerlendirme stratejisi** tablosu gerekli.

### E. Eşzamanlılık
- `FOR AWAIT`: `THREAD/PIPE/EVENT/PARALEL` ve `TASK` tipleriyle bekleme
- İptal (cancellation), hata (error), **owner yaşam döngüsü**

> En yüksek riskli madde. "Owner yaşam döngüsü" ifadesi, `FOR AWAIT` sırasında kaynağın sahipliğinin kimde olduğunu ve iptal/hata durumunda temizlenmesini kapsıyor. Bu, dilin **async modeli** (structured concurrency mi, serbest task mı) ile doğrudan bağlantılı ve muhtemelen **tek başına bir tur** hak ediyor.

### F. Döngü-else semantiği
- `FOR ELSE` / `WHILE ELSE`
- Yalnız **normal bitişte** ELSE; `BREAK` ile erken bitişte **çalışmaz**
- `RETURN` / `THROW` için ne olur → **ayrıca belirlenecek**

> Python'un `for...else` modeli referans. Belge doğru soruyu soruyor: `RETURN`/`THROW` durumunda ELSE çalışmalı mı? Python'da çalışmaz (çünkü döngü "tamamlanmadan" çıkılır). Bu, **BREAK value** ile birleşince türetilen sonuç tipini de etkiler.

---

## 4. Bağımlılık Grafiği ve Sıralama Önerisi

Maddeler arası bağımlılıkları çıkarırsak, 17. tur için mantıklı bir çalışma sırası:

```
1. Değer döndüren döngü + BREAK value + tip türetme   (temel)
        │
        ├──► 2. FOR ELSE / WHILE ELSE (RETURN/THROW etkileşimi)
        │
        ├──► 3. Etiketli döngüler + TRY/FINALLY cleanup
        │
        └──► 4. Option/Result/variant → WHILE LET
                    │
                    └──► 5. MAP/FILTER/REDUCE (lazy/eager, DO EACH etkileşimi)
                                │
                                └──► 6. FOR AWAIT (async model — ayrı tur önerisi)
```

**Öneri:** `FOR AWAIT`, diğer maddelerden bağımsız ve çok daha büyük bir yüzey alanına sahip. 17. turda **kapsam dışı bırakılıp 18. tura taşınması** değerlendirilmeli; aksi halde 17. tur "her şeyi biraz" yapan bir tur olma riski taşır.

---

## 5. Belgenin Güçlü Yönleri

1. **Net kapsam sınırı:** "Kod yaması YOK" ifadesi belirsizliği ortadan kaldırıyor.
2. **Kavram ayrımı:** Snapshot (derin grafik) vs değer snapshot'ı ayrımı belgelenmiş.
3. **Sorumluluk modeli:** Fail-fast'in varsayılan olmadığı açıkça yazılmış — sürpriz yok.
4. **Alternatif listeleme:** Her maddede "A / B alternatifi" formatı kullanılmış (ör. `BREAK label` / `CONTINUE label` / `EXIT DO label`), bu 17. turda karar verilecek seçenekleri önceden çerçeveliyor.
5. **Açık uçlu sorular:** "RETURN/THROW için ne olur ayrıca belirlenecek" gibi ifadeler, gizli varsayım bırakmıyor.

## 6. Zayıf Yönler / İyileştirme Önerileri

| Sorun | Öneri |
|---|---|
| Öncelik sırası yok | Maddeler **P0/P1/P2** veya bağımlılık sırasına göre etiketlenmeli |
| Bağımlılıklar örtük | Option/Result → WHILE LET → MAP/FILTER zinciri açıkça yazılmalı |
| `FOR AWAIT` kapsamı belirsiz | Ayrı tur önerisi olarak işaretlenmeli veya "17. turda yalnız semantik taslak" diye sınırlanmalı |
| Kabul kriteri yok | Her madde için "17. tur sonunda ne teslim edilecek" (ör. "karar belgesi", "grammar taslağı") tanımlanmalı |
| Performans notu yok | Lazy/eager kararı ve snapshot maliyeti için kısa bir performans notu eklenmeli |
| Geri uyumluluk | Mevcut `FOR EACH`/`DO EACH` kodunun bozulmaması şartı açıkça yazılmalı |

---

## 7. Sonuç

Belge, **iyi bir mühendislik hijyeni örneği**: tasarım kararlarını kapsam taahhüdünden ayırıyor, ertelenen işleri kaybetmiyor ve 17. turun sınırlarını net çiziyor. Teknik içerik olarak olgun; özellikle snapshot/live ayrımı ve `FOR ELSE` semantiği doğru soruları soruyor.

**En kritik iki risk:**
1. `FOR AWAIT` maddesinin 17. turu ele geçirmesi → ayrı tura izole edilmeli.
2. `BREAK value` + türetilen sonuç tipi + `FOR ELSE` + `RETURN/THROW` etkileşiminin **tek bir tutarlı semantik tabloda** çözülmemesi → bu dört madde birlikte tasarlanmalı, ayrı ayrı değil.

**Somut sonraki adım önerisi:** 17. tur başlamadan önce, yukarıdaki bağımlılık grafiğine göre sıralanmış ve her maddede "karar / alternatif / kabul kriteri" kolonlarını içeren bir **tasarım matrisi** taslağı hazırlanması.



---

## Ek: Kullanıcının kabul ettiği tasarım metni 1 (birebir kopya)

Kaynak SHA-256: `b51b68fe0d0272b9f4fa3e3c3efb0d0d4e659e8da13108a055ae12c90cc82231`. Aşağıdaki ek, kullanıcı ekindeki içeriktir; karar özeti üst bölümlerde ayrıca işlenmiştir.

# **uXBasic K-01: FOR EACH ve DO EACH — Snapshot sözleşmesinin kesinleştirilmesi**

Burada gerçekten bir tasarım uyumsuzluğu var. Ancak sorunun kaynağı `FOR EACH` ve `DO EACH` olmak üzere iki ayrı iterasyon yapısı oluşturmamız değil, **snapshot kavramının hangi bilgileri sabitleyeceğini yeterince açık tanımlamamış olmamızdır.**

Önceki kararımız iki farklı kullanım amacı taşıyordu:

- `FOR EACH`**:** Başlangıçtaki veri görünümüne göre ilerle.
- `DO EACH`**:** Verideki güncel değişikliklere göre ilerle.

Bu ayrımı korumamız gerektiğini düşünüyorum. Fakat snapshot içerisinde üyelik, sıra, değer, referans ve nesnenin iç durumu birbirinden ayrılmalı.

## **1. Sorunun en basit örneği**

Üç elemanlı bir dizimiz olsun:

```
DIM a(0 TO 2) AS I32

a(0) = 10
a(1) = 20
a(2) = 30

FOR EACH x IN a

    PRINT x

    IF x = 10 THEN
        a(1) = 99
    END IF

NEXT
```

Bu programın iki olası sonucu var.

**Değer snapshot'ı**

Döngü başında yakalanan değerler

## **10**

## **20**

## **30**

Program çıktısı

10\
20\
30

**Üyelik ve sıra snapshot'ı**

Döngü sırasında okunan değerler

## **10**

## **99**

## **30**

Program çıktısı

10\
99\
30

Birinci modelde dizi değişmiştir, fakat döngü başlangıçta gördüğü değerleri kullanmaya devam eder.

İkinci modelde dizinin eleman sayısı ve dolaşım sırası sabitlenmiştir, fakat eleman değerleri sırası geldiğinde canlı olarak okunur.

Eski ARRAY uygulamasında raporlanan davranış ikinci modele karşılık geliyor. K-01'de ifade edilen tasarım amacımız ise birinci modele daha yakın.

Bu iki davranışın aynı isim altında tanımsız bırakılması, aynı uXBasic programının farklı veri yapılarında veya farklı motorlarda farklı sonuç üretmesine neden olabilir.

## **2. Snapshot aslında dört farklı seviyede olabilir**

Snapshot denildiğinde mutlaka bütün nesnenin fiziksel olarak kopyalanması gerekmiyor.

| Snapshot seviyesi         | Eleman sayısı sabit | Sıra sabit        | Değer sabit | Nesnenin iç durumu sabit |
| ------------------------- | ------------------- | ----------------- | ----------- | ------------------------ |
| Üyelik snapshot'ı         | Evet                | Hayır             | Hayır       | Hayır                    |
| Üyelik ve sıra snapshot'ı | Evet                | Evet              | Hayır       | Hayır                    |
| Sığ değer snapshot'ı      | Evet                | Evet              | Evet        | Hayır                    |
| Derin snapshot            | Evet                | Evet              | Evet        | Evet                     |
| Canlı dolaşım             | Hayır               | Sağlayıcıya bağlı | Hayır       | Hayır                    |

uXBasic açısından bu beş davranışın tamamını ayrı döngü komutlarıyla karşılamamız gerektiğini düşünmüyorum. Bu, gereksiz dil genişlemesi olur.

**Varsayılan&#x20;**`FOR EACH`**&#x20;için sığ değer snapshot'ını,&#x20;**`DO EACH`**&#x20;için canlı dolaşımı öneriyorum.**

Ancak sığ değer snapshot'ının tam olarak ne anlama geldiğini bütün tipler için tanımlamalıyız.

## **3. Üç farklı sistem tasarlayabiliriz**

### **Seçenek A — FOR EACH yalnız üyeliği ve sırayı sabitler**

Bu yaklaşım eski ARRAY uygulamasına daha yakın.

```
DIM a(0 TO 2) AS I32

a(0) = 10
a(1) = 20
a(2) = 30

FOR EACH x IN a
    a(2) = 100
    PRINT x
NEXT
```

Çıktı:

```
10
20
100
```

Döngünün kaç eleman dolaşacağı baştan bellidir fakat değerleri canlı okur.

**Avantajları:**

- Dizi elemanlarının tamamının kopyalanmasına gerek kalmaz.
- Büyük dizilerde daha az bellek kullanılır.
- Eski ARRAY davranışını koruyabilir.
- Sabit boyutlu dizilerde uygulanması kolaydır.

**Dezavantajları:**

- `FOR EACH` ile `DO EACH` arasındaki fark sabit boyutlu dizilerde büyük ölçüde ortadan kalkar.
- Virgüllü skaler ifade listeleriyle dizi davranışı farklılaşabilir.
- Döngü içerisinde yapılan değişiklikler sonraki sonuçları etkiler.
- Kullanıcının snapshot kavramından beklediği davranış karşılanmayabilir.

Bu nedenle bunu varsayılan sistem olarak önermiyorum.

### **Seçenek B — FOR EACH bütün veriyi derin kopyalar**

```
FOR EACH x IN nesneler
    PRINT x.Deger
NEXT
```

Burada yalnız nesne referansları değil, nesnelerin bütün alanları, içlerindeki diziler, listeler ve diğer nesneler de kopyalanır.

Bu yöntem başlangıç durumunu daha kapsamlı biçimde korur. Ancak sınıflar arasında döngüsel referanslar, paylaşılan nesneler, dosya tutamaçları, bağlantılar, thread'ler ve dış kaynaklar bulunabilir.

Örneğin bir nesnenin içerisinde açık bir veri tabanı bağlantısı varsa, bunun derin kopyalanmasının anlamı nedir?

Böyle bir kopyalamanın her nesne için otomatik ve güvenli biçimde yapılması mümkün değildir.

**Bu seçeneği varsayılan FOR EACH davranışı olarak kesinlikle önermiyorum.**

### **Seçenek C — FOR EACH sığ değer snapshot'ı, DO EACH canlı**

Bu seçenek hem önceki tasarım amacımıza hem de uXBasic'in farklı veri tiplerini ortak kurallarla işleme hedefine en uygun sistemdir.

- Skaler değerler başlangıçtaki değerleriyle yakalanır.
- Nesne referansları başlangıçtaki kimlikleriyle yakalanır.
- Eleman sayısı ve dolaşım sırası sabitlenir.
- Nesnelerin iç durumları otomatik derin kopyalanmaz.
- `DO EACH` ise sağlayıcının canlı iterasyon sözleşmesine göre çalışır.

**Benim tavsiyem C seçeneğidir.**

# **4. Önerilen sistemin veri tiplerine göre davranışı**

## **4.1. Skaler değişkenler**

```
DIM a AS I32 = 10
DIM b AS I32 = 20
DIM c AS I32 = 30

FOR EACH x IN a, b, c

    b = 100
    c = 200

    PRINT x

NEXT
```

Çıktı:

```
10
20
30
```

Aynı program `DO EACH` ile:

```
DIM a AS I32 = 10
DIM b AS I32 = 20
DIM c AS I32 = 30

DO EACH x IN a, b, c

    b = 100
    c = 200

    PRINT x

LOOP
```

Çıktı:

```
10
100
200
```

Bu, ilk iterasyon tasarımımızla tamamen uyumludur.

## **4.2. Fonksiyonlardan elde edilen değerler**

uXBasic'te komut ve fonksiyon sonuçlarının başka ifadelerde kullanılabilmesi önemli bir tasarım ilkemiz.

Bu nedenle EACH yalnız değişkenlerle değil, ifadelerle de çalışabilmelidir.

```
DIM a AS I32 = 10

FOR EACH x IN a, a * 2, a * 3, a * 4

    PRINT x
    a += 10

NEXT
```

Beklenen çıktı:

```
10
20
30
40
```

Çünkü kaynak ifadeler girişte bir kez, soldan sağa değerlendirilmiştir.

```
DIM a AS I32 = 10

DO EACH x IN a, a * 2, a * 3, a * 4

    PRINT x
    a += 10

LOOP
```

Beklenen çıktı:

```
10
40
90
160
```

Bu sistem fonksiyon çağrılarına da uygulanabilir.

```
FOR EACH x IN Oku(1), Oku(2), Oku(3)
    PRINT x
NEXT
```

`FOR EACH` üç fonksiyonu da ilk iterasyondan önce çağırır.

`DO EACH` ise her fonksiyonu sırası geldiğinde çağırır.

Burada yan etkilerin değerlendirilme sırası da tanımlanmış olur.

## **4.3. ARRAY — Tek ve çok boyutlu diziler**

```
DIM a(0 TO 2) AS I32

a(0) = 10
a(1) = 20
a(2) = 30

FOR EACH x IN a
    a(2) = 999
    PRINT x
NEXT
```

Önerilen sonuç:

```
10
20
30
```

`DO EACH` kullanıldığında:

```
10
20
999
```

Bu davranış yalnız `I32` için değil, diğer tüm skaler sayısal tipler, TipN ailesi, BOOLEAN ve değer semantiğine sahip diğer tipler için de geçerli olmalıdır.

Çok boyutlu diziler de aynı sisteme katılabilir.

```
' ÖNERİLEN HEDEF TASARIM

DIM a(0 TO 1, 0 TO 2) AS I32

a(0, 0) = 10
a(0, 1) = 20
a(0, 2) = 30

a(1, 0) = 40
a(1, 1) = 50
a(1, 2) = 60

FOR EACH x IN a
    PRINT x
NEXT
```

Önerilen row-major dolaşım: 10 → 20 → 30 → 40 → 50 → 60

Eski tasarımımızdaki 255 boyutlu dizi hedefiyle çelişmez. Bununla birlikte çok boyutlu ARRAY üzerinde doğrudan EACH desteği eski kılavuzdaki tek boyut sınırının genişletilmesi olacaktır; mevcut derleyicinin bunu desteklediğini varsaymıyorum.

## **4.4. LIST — Ekleme, silme ve değiştirme**

```
' Tipli LIST hedef sözdizimi

DIM l AS LIST OF I32

LISTADD l, 10
LISTADD l, 20
LISTADD l, 30

FOR EACH x IN l

    PRINT x

    IF x = 10 THEN
        LISTADD l, 40
        LISTSET l, 1, 99
    END IF

NEXT
```

Döngü başlangıcında

### **10**

### **20**

### **30**

Döngü içinde gerçek listenin yeni durumu

### **10**

### **99**

### **30**

### **40**

FOR EACH tarafından korunan başlangıç görünümü

### **10**

### **20**

### **30**

Gerçek liste değişir. Ancak `FOR EACH` başlangıçtaki 10, 20 ve 30 değerlerini dolaşmaya devam eder.

`DO EACH` için önerilen canlı LIST sözleşmesinde ise çıktı:

```
10
99
30
40
```

olur.

Burada üç farklı değişiklik söz konusudur.

| Döngü sırasında işlem    | FOR EACH                     | DO EACH için öneri                                 |
| ------------------------ | ---------------------------- | -------------------------------------------------- |
| `LISTADD`                | Yeni öğe görülmez            | Yeni öğe dolaşıma katılabilir                      |
| `LISTSET`                | Başlangıç değeri korunur     | Henüz ziyaret edilmemiş öğenin yeni değeri görülür |
| `LISTREMOVE`             | Snapshot öğesi korunur       | Silinen, henüz ziyaret edilmemiş öğe atlanır       |
| `LISTCLEAR`              | Snapshot dolaşımı devam eder | Kaynak tükenirse döngü biter                       |
| Listenin sıralanması     | Eski sıra korunur            | Canlı yeniden sıralama için özel kural gerekir     |
| Listenin yeniden tahsisi | Snapshot korunur             | Iterator yeni depolama alanına güvenli erişir      |

### **Canlı listede önemli bir sorun**

```
DO EACH x IN l
    LISTADD l, x
LOOP
```

Bu program yeni öğeler üretmeye devam ettiği için hiç bitmeyebilir.

Ancak bu tek başına bir dil hatası değildir. Şu program da hiç bitmez:

```
DO
    PRINT "Devam"
LOOP
```

Dolayısıyla genel bir zorunlu iterasyon sınırı koymaya gerek yok. Programcı `BREAK`, `EXIT DO` veya açık çalışma sınırı kullanabilir.

## **4.5. DICT — Anahtar ve değerlerin birlikte korunması**

```
DIM d AS DICT OF STRING, I32

DICTSET d, "A", 10
DICTSET d, "B", 20
DICTSET d, "C", 30

FOR EACH k, v IN d

    PRINT k; v

    IF k = "A" THEN
        DICTSET d, "B", 999
        DICTSET d, "D", 40
    END IF

NEXT
```

Başlangıçtaki ekleme sırasının korunduğu varsayımıyla `FOR EACH` çıktısı:

```
A 10
B 20
C 30
```

`DO EACH` için önerilen canlı DICT çıktısı:

```
A 10
B 999
C 30
D 40
```

Burada snapshot yalnız anahtar listesini kopyalarsa fakat değerleri sonradan okursa yine aynı çelişkiye düşeriz.

**DICT snapshot'ı anahtar-değer çiftlerini birlikte sabitlemelidir.**

Ayrıca DICT büyümesi sırasında hash tablosu yeniden düzenlenebilir. Canlı iterator, fiziksel hash yuvalarını doğrudan takip etmek yerine kararlı öğe kimliği veya ekleme sırası üzerinden ilerlemelidir. Aksi takdirde bazı öğeler iki kez ziyaret edilebilir veya hiç ziyaret edilmeyebilir.

## **4.6. SET**

SET için temel fark üyeliğin benzersiz olmasıdır.

| İşlem                     | FOR EACH          | DO EACH                               |
| ------------------------- | ----------------- | ------------------------------------- |
| Yeni öğe ekleme           | Görülmez          | Henüz ziyaret edilmediyse görülebilir |
| Öğeyi silme               | Snapshot'ta kalır | Henüz ziyaret edilmediyse atlanır     |
| Aynı öğeyi yeniden ekleme | Etkilemez         | Öğe kimliği politikası uygulanır      |
| SETCLEAR                  | Etkilemez         | Canlı kaynak boşalır                  |

SET'in dolaşım sırasının ekleme sırası mı yoksa sağlayıcıya özgü bir sıra mı olacağı ayrı bir koleksiyon sözleşmesidir.

Ancak `FOR EACH`, başlangıçta hangi sıra kullanılmışsa o sırayı korumalıdır.

# **5. OBJECT ve CLASS nesneleri için snapshot nasıl çalışmalı?**

Bu konu çok önemli. Çünkü burada skaler değer kopyalamak ile nesne kopyalamak aynı şey değildir.

```
CLASS Balik
PUBLIC
    agirlik AS F64
END CLASS
```

```
DIM b1 AS Balik = NEW Balik()
DIM b2 AS Balik = NEW Balik()

b1.agirlik = 100.0
b2.agirlik = 200.0

DIM l AS LIST OF Balik

LISTADD l, b1
LISTADD l, b2

FOR EACH b IN l

    PRINT b.agirlik
    b2.agirlik = 999.0

NEXT
```

Önerdiğim sığ snapshot sisteminde çıktı:

```
100
999
```

Peki neden 200 değil?

Çünkü `FOR EACH` burada `b1` ve `b2` nesnelerinin başlangıçtaki referanslarını saklamıştır. Nesnelerin bütün alanlarını derin kopyalamamıştır.

Eğer programcı gerçekten nesnelerin de tamamen kopyalanmasını istiyorsa, mevcut `DERIVE CLONE` tasarımımızdan yararlanabiliriz.

```
' Kavramsal kütüphane kullanımı
' Henüz kabul edilmiş public API değildir.

FOR EACH b IN CLONE(l, DEEP)
    PRINT b.agirlik
NEXT
```

Bunun için üçüncü bir iterasyon komutu icat etmeye gerek yok.

### **Değer türleri ve referans türleri**

| Veri tipi                      | Snapshot'ta korunan                         |
| ------------------------------ | ------------------------------------------- |
| `I8–I64`, `U8–U64`             | Sayısal değer                               |
| `I8N–I64N`, `U8N–U64N`         | Sayısal veya özel değer                     |
| `F32–F128`                     | Kayan nokta değeri                          |
| `BOOLEAN`                      | Mantıksal değer                             |
| `BIGI`, `BIGF`, `BIGD`, `BALL` | Türün değer semantiğine uygun değer         |
| `STRING`                       | Başlangıçtaki metin değeri                  |
| `TYPE`                         | Alanların sığ değer kopyası                 |
| `STRUCT`                       | Alan değerleri/uygun bellek görünümü        |
| `UNION`                        | Başlangıçtaki depolama görünümü             |
| `OBJECT`, `CLASS`              | Nesne kimliği ve referansı                  |
| `PTR`                          | Adres değeri; gösterdiği bellek kopyalanmaz |
| `REF`                          | Güvenli referans ve ömür sözleşmesi         |
| `ANY`                          | İçerdiği gerçek tipin snapshot davranışı    |
| `LIST`, `DICT`, `SET`          | Başlangıçtaki öğe görünümü                  |

Bu tablo sayesinde yeni veri tipleri eklediğimizde her tip için ayrı EACH sözdizimi tasarlamayız.

# **6. Snapshot bellek maliyeti: Asıl mimari sorun burada**

Örneğin bir F64 dizimiz olsun.

```
DIM veri(0 TO 9999999) AS F64
```

Bu dizi 10 milyon eleman içerir. Bir F64 değeri 8 bayttır. Dizinin veri yükü 80 MB'dir.

Eğer `FOR EACH` başlarken dizinin tamamını fiziksel olarak kopyalarsak ilave 80 MB bellek gerekir.

### **Snapshot bellek maliyeti hesaplayıcısı**

Eleman sayısı

Eleman tipiI64 / F64 — 8 bayt

Orijinal dizi

80 MB

Tam kopyalı snapshot ile toplam

160 MB

Ek snapshot belleği

# **80 MB**

Değer kopyalama çarpanı

# **2×**

Yalnız ham veri yükü hesaplanır. Yönetim metadata'sı, hizalama ve allocator maliyetleri dahil değildir.

Ancak bu maliyeti her FOR EACH işleminde ödemek zorunda değiliz.

## **7. Fiziksel kopyalama yapmadan snapshot sağlayabilir miyiz?**

Evet. Burada dilin görünür davranışı ile derleyicinin uygulama yöntemini ayırmamız gerekiyor.

Dört farklı uygulama yöntemimiz olabilir.

### **7.1. Tam kopyalama — Eager snapshot**

Döngü başında bütün öğeler kopyalanır.

Orijinal dizi

10

20

30

40

50

Tam kopyalama

Snapshot dizisi

10

20

30

40

50

En basit ve güvenilir yöntemdir. Ancak O(n) başlangıç süresi ve O(n) ek bellek gerektirir.

İlk uygulama ve referans testleri için uygundur.

### **7.2. Statik analiz ile kopyalamayı kaldırma**

Şu programı düşünelim:

```
FOR EACH x IN veri
    PRINT x
NEXT
```

Derleyici döngünün kaynak diziyi değiştirmediğini ve başka bir yol üzerinden değişiklik olamayacağını kesin olarak kanıtlayabiliyorsa fiziksel kopya gereksizdir.

Dizi doğrudan okunabilir.

Programın görünür davranışı snapshot ile aynı olduğu sürece bu geçerli bir optimizasyondur.

Fakat aşağıdaki örnek daha karmaşıktır:

```
FOR EACH x IN veri
    Hesapla(x)
NEXT
```

`Hesapla()` fonksiyonu global bir değişken, PTR, nesne referansı veya dış DLL üzerinden `veri` dizisini değiştirebilir.

Derleyici bunu dışlayamıyorsa snapshot optimizasyonunu güvenli biçimde uygulayamaz.

Burada daha önce tasarladığımız **N10 EFFECTS yan etki analizi** doğrudan yarar sağlayabilir.

### **7.3. Copy-on-write — Yazma gerçekleştiğinde kopyalama**

Döngü başında dizi ile snapshot aynı depolama alanını kullanır.

Gerçek dizi değiştirilmek istendiğinde depolama alanı ayrılır.

**Copy-on-write simülasyonu**

a(1) = 99

Dizi ile snapshot aynı depolamayı paylaşır. Yazma olmadıkça tam kopya gerekmez.

Bu yöntem güçlüdür fakat uXBasic'in ham PTR erişimi nedeniyle önemli bir sınırı vardır.

Eğer kullanıcı bir dizinin belleğine ham işaretçi veya DLL üzerinden doğrudan yazıyorsa, runtime bu yazma işlemini her zaman yakalayamaz.

Dolayısıyla Copy-on-write yalnız bütün değişiklik yolları denetlenebildiğinde güvenlidir.

### **7.4. Değişiklik günlüğü — Delta snapshot**

Bütün diziyi kopyalamak yerine yalnız değiştirilen öğelerin eski değerlerini saklayabiliriz.

Örneğin:

```
FOR EACH x IN veri

    veri(5000) = 99
    veri(8000) = 75

    PRINT x

NEXT
```

Eğer yalnız iki eleman değiştirildiyse başlangıçtaki iki değeri saklamak yeterli olabilir.

Ancak bunun için yazma işlemlerinin izlenmesi, iç içe snapshot'ların yönetilmesi, hash veya indeks yapıları ve ömür denetimi gerekir. Ham PTR üzerinden yazma sorunu burada da geçerlidir.

Bu nedenle ilk aşamada bu yöntemi önermiyorum.

### **Uygulama yöntemlerinin karşılaştırılması**

| Yöntem         | Başlangıç maliyeti | Ek bellek      | Karmaşıklık | Önerilen aşama     |
| -------------- | ------------------ | -------------- | ----------- | ------------------ |
| Tam kopyalama  | O(n)               | O(n)           | Düşük       | İlk uygulama       |
| Statik analiz  | Güvenliyse O(1)    | Çok düşük      | Orta        | İkinci aşama       |
| Copy-on-write  | Genellikle O(1)    | Yazmaya bağlı  | Yüksek      | İleri optimizasyon |
| Delta snapshot | Düşük olabilir     | Değişime bağlı | Çok yüksek  | İhtiyaç halinde    |

**Dört yöntemin de programcıya aynı sonucu vermesi gerekir.** Programcının kullandığı FOR EACH sözleşmesi optimizasyon seviyesine göre değişmemelidir.

# **8. Üçüncü bir iterasyon komutuna ihtiyacımız var mı?**

Örneğin şöyle yeni bir sistem oluşturabiliriz:

```
FOR EACH SNAPSHOT x IN a
FOR EACH LIVE x IN a
FOR EACH SHALLOW x IN a
FOR EACH DEEP x IN a
```

Ancak bence bu aşırı mühendislik olur.

Zaten iki ayrı yapımız var:

```
FOR EACH x IN kaynak
    ...
NEXT
```

```
DO EACH x IN kaynak
    ...
LOOP
```

Bunlar yeterli.

İleride kütüphaneler üzerinden farklı veri görünümleri sağlanabilir.

```
' Yalnız gelecekteki kütüphane tasarım örnekleri

FOR EACH x IN CLONE(kaynak, DEEP)
    PRINT x
NEXT
```

```
DO EACH x IN CHAIN(liste1, liste2, liste3)
    PRINT x
LOOP
```

```
DO EACH x IN FILTER(liste, Kosul)
    PRINT x
LOOP
```

Böylece çekirdek dil büyümeden kullanıcı ve kütüphane geliştiricileri daha zengin iterator sistemleri kurabilir.

# **9. DO EACH için canlı dolaşım kurallarını da kesinleştirmeliyiz**

`FOR EACH` snapshot davranışını tanımlamak tek başına yeterli değil. Canlı LIST üzerinde şu örneğe bakalım:

```
DIM l AS LIST OF I32

LISTADD l, 10
LISTADD l, 20
LISTADD l, 30
LISTADD l, 40

DO EACH x IN l

    PRINT x

    IF x = 10 THEN
        LISTREMOVE l, 0
    END IF

LOOP
```

İlk öğeyi sildikten sonra liste şöyle olur:

```
20, 30, 40
```

Iterator basitçe indeksini 0'dan 1'e artırırsa sonraki öğe olarak 30'u okur. Böylece 20'yi atlamış olur.

Bu, canlı iteratorun doğru tasarlanmamasından kaynaklanan bir sorundur.

## **Önerdiğim canlı iterator kuralları**

| Değişiklik                             | Beklenen davranış                                |
| -------------------------------------- | ------------------------------------------------ |
| Mevcut öğe değiştirilirse              | Önceden okunan skaler `x` kendiliğinden değişmez |
| Henüz okunmamış öğe değiştirilirse     | Yeni değer görülür                               |
| Mevcut öğe silinirse                   | Mantıksal olarak sonraki öğeden devam edilir     |
| Henüz okunmamış öğe silinirse          | Silinen öğe atlanır                              |
| Yeni öğe sona eklenirse                | Kaynak tükenmeden önce dolaşıma katılır          |
| Iteratorun gerisine öğe eklenirse      | Tekrar geriye dönülmez                           |
| Kaynak temizlenirse                    | Dolaşım normal olarak sona erer                  |
| Kaynak yok edilirse                    | Güvenli iterator tanısı veya sahiplik garantisi  |
| Kaynak yeniden sıralanırsa             | İlk uygulamada açık değişiklik hatası önerilir   |
| Başka THREAD tarafından değiştirilirse | Eşzamanlı erişim sözleşmesi uygulanır            |

Özellikle sıralama sırasında canlı iteratorun nasıl davranacağı karmaşıktır. İlk uygulamada desteklenmeyen yapısal mutasyonları açık hatayla reddetmek, yanlış dolaşım yapmaktan daha iyidir.

# **10. STREAM ve gelecekteki kullanıcı tanımlı veri tipleri**

İlk tasarımında özellikle ileride eklenecek yeni veri tiplerinin de EACH kullanmasını istemiştin.

Bunu sağlayabilmek için FOR EACH ve DO EACH'in veri tiplerini tek tek tanıması yerine ortak iterator altyapısına bağlanması daha doğru olur.

**FOR EACH**

SNAPSHOT

**DO EACH**

LIVE

**Ortak Iterator Protokolü**

Create · Next · Close

ARRAY

LIST

DICT

SET

STRING

TYPE

CLASS

STREAM

TABLE

ANY

Kullanıcı tipi

Kütüphane tipi

Bu mimari önceki BSS P2 Iterator ABI planıyla uyumludur.

### **Iterator iç sözleşmesi**

Bunlar yeni kullanıcı komutları değil, derleyici ve runtime arasındaki önerilen iç işlemlerdir.

```
IteratorCreate
IteratorNext
IteratorClose
```

Iteratorun taşıyacağı bilgiler:

| Alan           | Görevi                             |
| -------------- | ---------------------------------- |
| `SourceType`   | Kaynak veri tipi                   |
| `ItemType`     | Dolaşılan öğenin tipi              |
| `Mode`         | SNAPSHOT veya LIVE                 |
| `Position`     | Güncel dolaşım konumu              |
| `Owner`        | Kaynağın sahibi                    |
| `Generation`   | Yapısal değişiklik kuşağı          |
| `Capabilities` | Sağlayıcının desteklediği işlemler |
| `Closed`       | Iteratorun kapatılıp kapatılmadığı |
| `State`        | Sağlayıcıya özgü yürütme durumu    |

Bir kullanıcı kütüphanesi gelecekte yeni bir veri tipi tanımladığında bu protokolü gerçekleştirerek FOR EACH ve DO EACH desteği sağlayabilir.

### **Sonsuz STREAM sorunu**

```
DIM s AS STREAM OF I32

DO EACH x IN s

    PRINT x

    IF x > 100 THEN BREAK

LOOP
```

Bu kullanım uygundur.

Ancak sonsuz veya henüz üretilecek öğelere sahip bir STREAM için:

```
FOR EACH x IN s
    PRINT x
NEXT
```

girişte bütün değerlerin snapshot'ını almak mümkün değildir.

Bu durumda üç yöntem düşünülebilir: sağlayıcının gerçekten sonlu snapshot sunması, programcının önce sonlu bir kısmı materyalize etmesi veya açık bir desteklenmeyen işlem hatası verilmesi.

FOR EACH'in sessizce DO EACH gibi çalışması ise yasaklanmalıdır.

# **11. BREAK, CONTINUE, EXIT ve kaynak temizleme**

Bu iki iterasyon yapısı ortak kontrol akışı sözleşmesine sahip olmalıdır.

| Komut             | FOR EACH                                  | DO EACH                                    |
| ----------------- | ----------------------------------------- | ------------------------------------------ |
| `BREAK`           | Döngüden çıkar                            | Döngüden çıkar                             |
| `CONTINUE`        | Sonraki snapshot öğesine geçer            | Sonraki canlı öğeye geçer                  |
| `EXIT FOR`        | FOR döngüsünden çıkar                     | İlgili dış FOR varsa onun kurallarına göre |
| `EXIT DO`         | İlgili dış DO varsa onun kurallarına göre | DO döngüsünden çıkar                       |
| `RETURN`          | Fonksiyondan çıkar                        | Fonksiyondan çıkar                         |
| Hata              | Iterator temizlenir                       | Iterator temizlenir                        |
| İptal             | Iterator temizlenir                       | Iterator temizlenir                        |
| Normal tamamlanma | Snapshot serbest bırakılır                | Iterator kapatılır                         |

Her çıkış yolunda `IteratorClose` tam bir kez çağrılmalıdır. Bu, N04 birincil hata/temizleme hatası sözleşmesiyle birlikte uygulanabilir.

# **12. Eski ARRAY davranışına ne yapacağız?**

Üç farklı uyumluluk seçeneğimiz var.

| Seçenek                          | Sonuç                                                        | Tavsiyem       |
| -------------------------------- | ------------------------------------------------------------ | -------------- |
| Eski ARRAY davranışını koru      | ARRAY FOR EACH canlı değer okur, diğerleri snapshot olabilir | Reddediyorum   |
| Bütün FOR EACH'i canlı yap       | Eski ARRAY ile uyumlu, K-01 amacını kaybederiz               | Reddediyorum   |
| ARRAY uygulamasını K-01'e uyarla | FOR EACH bütün veri tiplerinde snapshot olur                 | **Öneriyorum** |

Ancak üçüncü seçenek de mevcut ARRAY programlarının bazılarının davranışını değiştirebilir.

Örneğin eski program, `FOR EACH` sırasında değiştirdiği dizi değerlerinin okunmasına güveniyorsa artık aynı çıktıyı üretmez.

Bu nedenle bunu sıradan bir optimizasyon veya görünmez hata düzeltmesi olarak uygulamamalıyız. **Belgelenmiş semantik düzeltme ve uyumluluk geçişi** olarak ele almalıyız.

N02 kapsamında planlanan dil sözleşmesi sürümü burada kullanılabilir. Eski sözleşmeye göre yazılmış programlar belirlenebilir, yeni sözleşmede canlı davranış isteyen kodlar DO EACH'e taşınabilir.

# **13. K-01 için önerdiğim yeni bağlayıcı karar metni**

Aşağıdaki metni birleşik dil sözleşmesindeki K-01 maddesinin genişletilmiş biçimi olarak öneriyorum.

# K-01 — Birleşik Snapshot ve Canlı Iterasyon Sözleşmesi

## K-01.1 — Temel iterasyon yapıları

uXBasic, yinelenebilir veri kaynaklarının dolaşılması için FOR EACH ve DO EACH olmak üzere iki temel iterasyon yapısı sağlar.

FOR EACH, kaynağın başlangıçtaki sığ değer snapshot'ı üzerinde ilerler.

DO EACH, kaynağın güncel durumunu okuyarak canlı iterasyon gerçekleştirir.

## K-01.2 — FOR EACH snapshot semantiği

FOR EACH başlangıcında kaynağın üyeliği, dolaşım sırası ve öğe değerleri sabitlenir.

Değer semantiğine sahip öğelerin başlangıç değerleri korunur. Referans semantiğine sahip öğelerin nesne kimlikleri ve referansları korunur.

Referans verilen nesnelerin iç durumları otomatik olarak derin kopyalanmaz.

Döngü sırasında kaynakta yapılan ekleme, silme, yeniden sıralama ve skaler değer değişiklikleri başlangıç snapshot'ını değiştirmez.

Virgülle verilen kaynak ifadeleri döngü başlangıcında, soldan sağa ve birer kez değerlendirilir.

## K-01.3 — DO EACH canlı semantiği

DO EACH, her öğeyi sırası geldiğinde kaynağın güncel durumundan okur.

Kaynağa yapılan değişiklikler, ilgili veri sağlayıcısının belgelenmiş canlı iterasyon kuralları kapsamında sonraki iterasyonları etkileyebilir.

Virgülle verilen kaynak ifadeleri sıraları geldiğinde birer kez değerlendirilir.

Yapısal değişiklikler sırasında öğelerin hatalı biçimde atlanması, tekrar ziyaret edilmesi veya geçersiz bellek erişimi oluşturulması yasaktır.

Desteklenmeyen değişiklikler açık tanıyla reddedilir.

## K-01.4 — Veri tiplerinin kapsamı

Her iki iterasyon yapısı ortak iterator protokolünü destekleyen yerleşik, yönetilen, kullanıcı tanımlı ve kütüphane tarafından sağlanan veri tiplerinde aynı üst düzey semantiği kullanır.

Bir kaynağın ilgili iterasyon biçimini desteklememesi durumunda derleyici veya runtime açık hata üretir.

FOR EACH, snapshot desteklenmediğinde sessizce canlı iterasyona dönüştürülemez.

## K-01.5 — Bellek ve optimizasyon

Snapshot fiziksel olarak tam veri kopyası oluşturmak zorunda değildir.

Derleyici ve runtime; tam kopyalama, güvenli doğrudan okuma, copy-on-write veya eşdeğer yöntemler kullanabilir.

Optimizasyonlar programın görünür değerlerini, tiplerini, değerlendirme sırasını, kaynak ömrünü ve hata davranışını değiştiremez.

Ham işaretçiler, dış çağrılar ve eşzamanlı yazmalar nedeniyle snapshot bütünlüğü garanti edilemiyorsa güvenli bir yöntem seçilmelidir.

## K-01.6 — Kontrol akışı ve kaynak ömrü

BREAK, CONTINUE, EXIT ve RETURN işlemleri ilgili kontrol akışı sözleşmesine uygun çalışır.

Normal bitiş, erken çıkış, hata ve iptal durumlarında iterator kaynakları güvenli biçimde ve tam bir kez kapatılır.

## K-01.7 — Motorlar arası eşdeğerlik

FOR EACH ve DO EACH semantiği ortak tip çözümleme, iterator ABI ve kanonik MIR üzerinden tanımlanır.

Destekleyen bütün yürütme motorları aynı kaynak program için eşdeğer değer, tip, yan etki ve hata davranışı üretmek zorundadır.

Eski ARRAY FOR EACH canlı değer okuma davranışı, bu sözleşmeye geçiş sırasında belgelenmiş semantik uyumluluk düzeltmesi olarak ele alınır.

## **14. Uygulamaya geçmeden önce hazırlanması gereken testler**

| Test                         | FOR EACH beklenen           | DO EACH beklenen           |
| ---------------------------- | --------------------------- | -------------------------- |
| Skaler değişken listesi      | Başlangıç değerleri         | Güncel değerler            |
| Fonksiyonlu kaynak ifadeleri | Başlangıçta çağrılır        | Sırası geldiğinde çağrılır |
| I32 ARRAY değer değişimi     | Eski değerler               | Yeni değerler              |
| F64 ARRAY değer değişimi     | Eski değerler               | Yeni değerler              |
| TipN ARRAY                   | Özel değerler korunur       | Güncel özel değerler       |
| REDIM genişletme             | Başlangıç öğeleri           | Canlı sağlayıcı kuralı     |
| LISTADD                      | Yeni öğe görülmez           | Yeni öğe görülebilir       |
| LISTSET                      | Eski değer                  | Yeni değer                 |
| LISTREMOVE                   | Snapshot korunur            | Silinen öğe atlanır        |
| LISTCLEAR                    | Snapshot tamamlanır         | Döngü biter                |
| DICTSET                      | Eski anahtar-değer çiftleri | Güncel çiftler             |
| SETADD                       | Başlangıç üyeliği           | Canlı üyelik               |
| OBJECT alan değişimi         | Referans sabit, alan canlı  | Referans ve alan canlı     |
| Nesne referansı değiştirme   | Eski referans               | Yeni referans              |
| Çok boyutlu ARRAY            | Başlangıç görünümü          | Canlı görünüm              |
| Sonsuz STREAM                | Açık snapshot hatası        | Desteklenir                |
| BREAK                        | Kaynak temizlenir           | Kaynak temizlenir          |
| CONTINUE                     | Sonraki öğe                 | Sonraki öğe                |
| RETURN                       | Kaynak temizlenir           | Kaynak temizlenir          |
| İç içe iterasyon             | Bağımsız snapshot'lar       | Bağımsız iteratorlar       |
| PTR üzerinden değişiklik     | Snapshot bütünlüğü          | Güncel veri                |
| Motor eşdeğerliği            | Aynı semantik               | Aynı semantik              |

## **15. Nihai değerlendirmem**

Önceki kararlarımızın büyük kısmını değiştirmeden bu problemi çözebiliriz.

| Tasarım konusu              | Önerdiğim kesin yön                    |
| --------------------------- | -------------------------------------- |
| FOR EACH                    | Sığ değer snapshot'ı                   |
| DO EACH                     | Canlı iterasyon                        |
| ARRAY                       | Diğer iterable tiplerle aynı semantik  |
| Skalerler                   | Değer yakalama                         |
| OBJECT / CLASS              | Referans yakalama                      |
| Derin kopya                 | Yalnız açık istekle                    |
| Yeni iterasyon komutu       | Gerekli değil                          |
| Yeni zorunlu anahtar kelime | Gerekli değil                          |
| Fiziksel snapshot yöntemi   | Derleyici optimizasyonuna bırakılır    |
| Ortak altyapı               | Iterator Create/Next/Close             |
| Sonsuz STREAM               | DO EACH; FOR EACH için açık ret        |
| Eski ARRAY davranışı        | Belgelenmiş uyumluluk geçişi           |
| Performans optimizasyonu    | Önce doğruluk, sonra kopyalama azaltma |

Benim özellikle savunduğum ilke şu:

**Snapshot, bir bellek kopyalama yöntemi değil, programın hangi değerleri göreceğine ilişkin bir dil garantisidir.**

Bu ayrımı yaparsak FOR EACH ve DO EACH tasarımımız hem güçlü hem sade kalır. İleride EFFECTS, STREAM, TABLE, kullanıcı tanımlı iteratorlar, jenerik koleksiyonlar ve yeni veri tipleri eklendiğinde çekirdek iterasyon sistemini yeniden tasarlamak zorunda kalmayız.

Bu incelemede önceki konuşmamızdaki K-01, N05, N06, N10, N13 ve P2 tasarım kararlarını esas aldım. Mevcut ARRAY uygulamasının kaynak kodunu ve motor testlerini yeniden çalıştırmadım. Kod örnekleri önerilen sözleşmenin beklenen davranışlarını göstermektedir.

---

## Ek: Kullanıcının kabul ettiği tasarım metni 2 (birebir kopya)

Kaynak SHA-256: `e86032a2cea7aa20893030440e03ef9bb22f38d0eff355f3cd12f7fb69f3998c`. Aşağıdaki ek, kullanıcı ekindeki içeriktir; karar özeti üst bölümlerde ayrıca işlenmiştir.

Evet, olur. Hatta bu yaklaşım uXBasic'in programcıya kontrol verme felsefesine oldukça uygun. Derleyicinin her durumda karmaşık yan etki analizleri yapmasına, Copy-on-write sistemleri kurmasına veya değişiklik günlükleri tutmasına gerek kalmaz.

Ancak **programcının verdiği garanti ile derleyicinin verdiği garanti birbirinden ayrılmalıdır.** Bu ayrımı doğru kurarsak hem performans hem güvenlik sağlanabilir.

## **1. Önerdiğim sözdizimi**

Mevcut `FOR EACH` yapısını iki çalışma biçimiyle genişletelim.

```
FOR EACH x IN a
    PRINT x
NEXT
```

```
FOR EACH SNAPSHOT x IN a
    PRINT x
NEXT
```

```
FOR EACH STATIC x IN a
    PRINT x
NEXT
```

```
DO EACH x IN a
    PRINT x
LOOP
```

Burada `SNAPSHOT` ve `STATIC` mevcut komut oldukları iddiasıyla değil, yeni bağlamsal belirteç önerileri olarak kullanılıyor.

| Sözdizimi           | Davranış                          | Fiziksel kopyalama           | Sorumluluk           |
| ------------------- | --------------------------------- | ---------------------------- | -------------------- |
| `FOR EACH`          | Güvenli snapshot                  | Gerektiğinde                 | Derleyici            |
| `FOR EACH SNAPSHOT` | Zorunlu sığ snapshot              | Evet, bağımsız veri görünümü | Sistem               |
| `FOR EACH STATIC`   | Orijinal bellek üzerinden dolaşım | Hayır                        | Programcı            |
| `DO EACH`           | Canlı dolaşım                     | Hayır, snapshot oluşturulmaz | Iterator sağlayıcısı |

Böylece dört ayrı komut icat etmiyoruz. İki mevcut iterasyon yapısını koruyor, yalnızca `FOR EACH` için çalışma politikası belirliyoruz.

## **2. FOR EACH STATIC — Programcı değişmezlik garantisi veriyor**

```
DIM a(0 TO 9999999) AS F64

DIM toplam AS F64 = 0

FOR EACH STATIC x IN a
    toplam += x
NEXT

PRINT toplam
```

Programcı burada sisteme şunu söylüyor:

> Bu iterasyon devam ettiği sürece kaynak koleksiyonun üyeliğinin, sırasının, değerlerinin ve bellek ömrünün değişmeyeceğini garanti ediyorum. Snapshot için ikinci bir veri kopyası oluşturma.

Derleyici doğrudan mevcut belleği kullanır.

Orijinal ARRAY belleği

### **10**

### **20**

### **30**

### **40**

### **50**

**FOR EACH STATIC iterator**

Mevcut belleğe doğrudan erişim

İkinci bir veri tamponu oluşturulmaz.

Bu yaklaşım özellikle bilimsel hesaplamalarda, büyük matrislerde, istatistiksel analizlerde, görüntü işlemede ve yapay zekâ kütüphanelerinde oldukça yararlı olabilir.

## **3. FOR EACH SNAPSHOT — Programcı değişmezliği garanti edemiyor**

```
DIM a(0 TO 2) AS I32

a(0) = 10
a(1) = 20
a(2) = 30

FOR EACH SNAPSHOT x IN a

    PRINT x
    a(1) = 999

NEXT
```

Çıktı:

```
10
20
30
```

Orijinal ARRAY belleği — değişiklik sonrasında

### **10**

### **999**

### **30**

Bağımsız snapshot belleği

### **10**

### **20**

### **30**

**FOR EACH SNAPSHOT iterator**

Programcı kaynak üzerinde değişiklik olabileceğini bildiği için kopyalama maliyetini bilinçli olarak kabul eder.

Buradaki tam kopyalama, koleksiyon öğelerinin bağımsız sığ değer kopyasıdır. CLASS nesnelerinin tamamının derin kopyalanması anlamına gelmez.

## **4. STATIC garantisi ihlal edilirse ne olacak?**

Tasarımının en kritik noktası budur.

```
FOR EACH STATIC x IN a

    PRINT x

    a(1) = 999

NEXT
```

Programcı önce dizinin değişmeyeceğini garanti ediyor, ardından diziyi değiştiriyor.

Bunun sessizce kabul edilmesini önermiyorum.

| Garanti ihlali                                  | Önerilen davranış                         |
| ----------------------------------------------- | ----------------------------------------- |
| Döngü içinde doğrudan ARRAY değerini değiştirme | Derleme zamanı hata                       |
| `LISTADD`, `LISTREMOVE`, `LISTSET`              | Tespit edilebiliyorsa derleme zamanı hata |
| `REDIM`                                         | Derleme veya çalışma zamanı hata          |
| `LISTCLEAR`                                     | Derleme veya çalışma zamanı hata          |
| Başka fonksiyon üzerinden değiştirme            | Kanıtlanabiliyorsa hata                   |
| Başka THREAD üzerinden değiştirme               | Eşzamanlı erişim sözleşmesine bağlı       |
| Ham PTR üzerinden değiştirme                    | Programcı garantisi ihlal edilmiş olur    |
| DLL üzerinden değiştirme                        | Programcı garantisi ihlal edilmiş olur    |
| Kaynağın silinmesi veya serbest bırakılması     | Engellenmeli veya güvenli hata üretilmeli |

Ham PTR ve FFI üzerinden gerçekleşen bütün değişikliklerin derleyici tarafından tespit edilmesi mümkün değildir. Bu nedenle STATIC, programcının açıkça sorumluluk aldığı bir sözleşmedir.

Bununla birlikte programcının verdiği garanti, sistemin geçersiz bellek erişimine izin vermesi için gerekçe olmamalıdır. Yönetilen koleksiyonlarda kaynak ömrü ve yapısal değişiklik kontrolleri korunmalıdır.

## **5. STATIC yalnız koleksiyonun kendisini kapsamalı**

Şu örnek geçerli olmalıdır:

```
FOR EACH STATIC x IN a

    toplam += x

    b(0) = 999

    sonuc = Hesapla(x)

NEXT
```

`a` değişmediği sürece diğer değişkenler, diziler ve koleksiyonlar değişebilir.

STATIC bütün programı dondurmaz. Yalnız iterasyon kaynağı üzerinde değişmezlik garantisi oluşturur.

Ayrıca:

```
FOR EACH STATIC balik IN baliklar
    balik.agirlik += 10
NEXT
```

`baliklar` bir nesne referansı listesi ise bu işlem sığ snapshot sözleşmesi kapsamında geçerli olabilir. Listenin üyeleri ve referansları değişmemektedir; referans verilen nesnenin iç durumu değişmektedir.

## **6. Veri tiplerine göre davranış tablosu**

| Veri kaynağı          | `FOR EACH SNAPSHOT`                 | `FOR EACH STATIC`                         | `DO EACH`                     |
| --------------------- | ----------------------------------- | ----------------------------------------- | ----------------------------- |
| Skaler ifade listesi  | Başlangıç değerleri                 | Sınırlı fayda; normal snapshot            | Sırası geldiğinde değerlendir |
| ARRAY                 | Öğe değerlerini kopyala             | Mevcut bellek                             | Güncel değerleri oku          |
| Çok boyutlu ARRAY     | Öğe değerlerini kopyala             | Mevcut bellek                             | Canlı dolaş                   |
| LIST                  | Bağımsız öğe görünümü               | Mevcut depolama                           | Canlı dolaş                   |
| DICT                  | Anahtar-değer çiftlerini kopyala    | Mevcut depolama                           | Canlı dolaş                   |
| SET                   | Üyeleri kopyala                     | Mevcut depolama                           | Canlı dolaş                   |
| STRING                | Başlangıç metnini koru              | Mevcut metin tamponu                      | Güncel metin                  |
| TYPE                  | Iteratorun sunduğu değerleri yakala | Değişmez kaynak                           | Sağlayıcıya bağlı             |
| CLASS / OBJECT        | Nesne referanslarını koru           | Mevcut referanslar                        | Güncel referanslar            |
| TABLE                 | Başlangıç satır görünümü            | Değişmez tablo görünümü                   | Canlı sağlayıcı               |
| STREAM                | Sonlu snapshot mümkünse             | Değişmez ve dolaşılabilir sağlayıcı varsa | Canlı akış                    |
| Kullanıcı tanımlı tip | Snapshot protokolü                  | STATIC protokolü                          | Live protokolü                |

STATIC desteklemeyen veri sağlayıcıları açık hata üretmelidir.

## **7. Bellek ve performans kazancı**

### **ARRAY iterasyon maliyeti karşılaştırması**

Eleman sayısı: 10.000.000

Eleman tipiI64 / F64 — 8 bayt

FOR EACH SNAPSHOT

160 MB

FOR EACH STATIC

80 MB

DO EACH

80 MB

STATIC ile önlenen ek veri kopyası

# **80 MB**

Teorik ham veri belleği hesabıdır. Iterator metadata'sı, allocator ve yönetilen tip maliyetleri hariçtir.

| Özellik                  | SNAPSHOT          | STATIC                      | LIVE                        |
| ------------------------ | ----------------- | --------------------------- | --------------------------- |
| Başlangıç hazırlığı      | O(n)              | Genellikle O(1)             | Genellikle O(1)             |
| Ek öğe belleği           | O(n)              | O(1) iterator durumu        | Sağlayıcıya bağlı           |
| Kaynak değer değişikliği | İzinli            | Yasak                       | İzinli                      |
| Yapısal değişiklik       | İzinli            | Yasak                       | Sağlayıcı kurallarına bağlı |
| Derin nesne kopyalama    | Hayır             | Hayır                       | Hayır                       |
| Snapshot garantisi       | Sistem tarafından | Programcı garantisine bağlı | Yok                         |

## **8. Daha sade bir alternatif**

Aslında dört yazıma bile ihtiyacımız olmayabilir.

```
FOR EACH x IN a
    PRINT x
NEXT
```

Varsayılan olarak tam sığ snapshot alır.

```
FOR EACH STATIC x IN a
    PRINT x
NEXT
```

Kopyalama yapmaz. Programcı değişmezlik garantisi verir.

```
DO EACH x IN a
    PRINT x
LOOP
```

Canlı dolaşım gerçekleştirir.

**Ben bu üç yazımlı sistemi daha fazla tercih ediyorum.**

Çünkü programcının performansı açıkça yönetmesini sağlarken gereksiz `SNAPSHOT`, `DEEP`, `SHALLOW`, `COPYONWRITE`, `NOCOPY`, `AUTO` gibi yeni seçenekler üretmemiş oluruz.

`FOR EACH SNAPSHOT` yazımı istenirse varsayılan `FOR EACH` davranışının açık karşılığı olarak kabul edilebilir; ancak zorunlu değildir.

## **9. Önceki tasarımlarımızla uyumluluk**

| Önceki karar                   | Yeni sistemle ilişkisi                                     |
| ------------------------------ | ---------------------------------------------------------- |
| K-01: Snapshot ve live ayrımı  | Tamamen korunuyor                                          |
| N05: STREAM                    | Korunuyor                                                  |
| N06: Snapshot sığlığı          | Kesinleştiriliyor                                          |
| N10: EFFECTS                   | STATIC garantisi ihlallerini tespit etmekte kullanılabilir |
| N12: Performans ve RAM         | Programcıya açık kontrol sağlanıyor                        |
| N13: PTR ve REF                | Ömür ve ham bellek riskleri korunuyor                      |
| P2: Iterator ABI               | Yalnız çalışma modu genişletiliyor                         |
| Gizli bellek tahsisini azaltma | Doğrudan destekleniyor                                     |
| Çekirdeğin gereksiz büyümemesi | Tek bağlamsal belirteç yeterli                             |
| Kanonik MIR                    | Korunuyor                                                  |

Ortak iterator altyapısı da önemli ölçüde sade kalır.

```
IteratorCreate(source, mode)
IteratorNext(handle)
IteratorClose(handle)

mode:
    SNAPSHOT
    STATIC
    LIVE
```

Bunlar iç MIR/runtime çalışma kipleridir. Üç ayrı iterator motoru yazılması gerekmez.

## **10. Önerdiğim yeni K-01 karar metni**

# K-01 — Snapshot, Static ve Live Iterasyon Sözleşmesi

### K-01.1 — FOR EACH

FOR EACH, veri kaynağının başlangıçtaki üyeliğini, dolaşım sırasını ve sığ öğe değerlerini koruyan bağımsız snapshot oluşturur.

Kaynak üzerinde sonradan yapılan değişiklikler iterasyonun başlangıç görünümünü değiştirmez.

Snapshot oluşturmanın bellek ve işlem maliyeti bu çalışma biçiminin doğal maliyetidir.

### K-01.2 — FOR EACH STATIC

FOR EACH STATIC, programcının açık değişmezlik garantisi altında kaynak verinin mevcut depolama alanı üzerinde doğrudan iterasyon gerçekleştirir.

Sistem ikinci bir snapshot veri kopyası oluşturmaz.

Programcı, iterasyon devam ettiği sürece kaynak öğelerinin değerlerinin, üyeliğinin, sırasının ve geçerli bellek ömrünün korunacağını garanti eder.

Derleyici ve runtime, tespit edilebilir garanti ihlallerini açık tanılarla bildirir.

STATIC garantisi, kaynak dışındaki değişkenlerin değiştirilmesini engellemez.

### K-01.3 — DO EACH

DO EACH, veri kaynağının güncel durumunu okuyarak canlı iterasyon gerçekleştirir.

Kaynak değerlerinin ve yapısal değişikliklerinin sonraki iterasyonlara etkisi ilgili veri sağlayıcısının sözleşmesine göre belirlenir.

### K-01.4 — Veri tipi bağımsızlığı

Üç çalışma biçimi ortak iterator protokolü üzerinden bütün uygun yerleşik, kullanıcı tanımlı ve kütüphane tabanlı veri yapılarında kullanılabilir.

Desteklenmeyen çalışma biçimi açık hata üretir.

### K-01.5 — Bellek yönetimi

FOR EACH bağımsız sığ snapshot garantisi verir.

FOR EACH STATIC mevcut depolamayı kullanır; öğelerin ikinci bir fiziksel kopyasını oluşturmaz.

DO EACH canlı iterator durumunu kullanır.

Derin nesne kopyalama hiçbir çalışma biçiminde örtük olarak gerçekleştirilmez.

### K-01.6 — Kontrol akışı

BREAK, CONTINUE, EXIT, RETURN ve uygun değer döndürme mekanizmaları bütün iterasyon biçimlerinde ortak kontrol akışı sözleşmesine tabidir.

Normal bitiş, erken çıkış, hata ve iptal durumlarında iterator kaynakları güvenli biçimde kapatılır.

### K-01.7 — Motor eşdeğerliği

Bütün yürütme motorları SNAPSHOT, STATIC ve LIVE çalışma biçimlerinin değer, tip, bellek ömrü, yan etki ve hata davranışlarını aynı kanonik MIR sözleşmesi üzerinden gerçekleştirir.

## **11. Nihai değerlendirmem**

Senin önerin, önceki karmaşık Copy-on-write ve delta snapshot sistemlerine göre daha sade bir çözüm sunuyor.

| Çalışma biçimi                     | Karar önerim                           |
| ---------------------------------- | -------------------------------------- |
| `FOR EACH`                         | Güvenli, bağımsız sığ snapshot         |
| `FOR EACH STATIC`                  | Programcı garantisiyle kopyasız erişim |
| `DO EACH`                          | Canlı erişim                           |
| Copy-on-write altyapısı            | Şimdilik gerekli değil                 |
| Delta snapshot                     | Gerekli değil                          |
| Karmaşık otomatik yan etki analizi | Zorunlu değil                          |
| Derin snapshot                     | Kütüphane seviyesinde açık işlem       |
| Yeni bağlamsal belirteç            | Yalnız `STATIC`                        |

Önceki önerimi bu doğrultuda revize ediyorum. Derleyicinin her şeyi tahmin etmeye çalışması yerine programcıya açık seçim hakkı vermek daha uygun.

**Güvenlik istiyorsan&#x20;**`FOR EACH`**, performans için değişmezliği garanti ediyorsan&#x20;**`FOR EACH STATIC`**, değişiklikleri canlı takip etmek istiyorsan&#x20;**`DO EACH`**.**

Bu tasarımın sözdizimi henüz öneridir; `STATIC` belirtecinin mevcut gramerle çakışması ve iterator ABI uygulaması kaynak kod üzerinden doğrulanmalıdır.