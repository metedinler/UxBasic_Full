# uXBasic Kullanma Kılavuzu

## Kısım 5 — Uygulamalı Projeler

Bu kısım, kitabın dört cildinde biriktirdiğiniz her şeyi tek bir yerde çalıştırır. Kısım 2'de dilin söz dağarcığını, Kısım 3'te kütüphane kataloğunu, Kısım 4'te derleyicinin fabrika katını öğrendiniz; şimdi bu bilgiyi gerçek programlara dönüştürüyoruz. Buradaki her proje, uçtan uca çalışan, diske dosya yazan, ekranda görüntü veren, ağa çıkan ya da yapay zekâ eğiten **tam bir programdır**: parça değil bütün, taslak değil bitmiş iş.

Projelerin seçiminde üç ölçüt kullandık. **Benzersizlik:** bu bölümdeki programların hiçbiri, klasik BASIC kitaplarının "sayı tahmin oyunu" düzeyinde bir örnek değildir; birbirine zincirlenmiş kütüphaneler, kilitlenmesiz paralel iş çalma, kriptografik dosya kasası, tek kaynaktan beş hedefe derleme gibi, uXBasic'in gerçekten güçlü olduğu noktalara basar. **Sınır zorlama:** her proje, kullandığı yüzeyin zorlandığı yere kadar gider — delta zamanlı fizik, karşılaştır-ve-değiştir döngüsü, iki katmanlı bütünlük denetimi, çoklu tur bağlam penceresi. **Yapılabilirlik:** buradaki her satır, bu kitabın önceki ciltlerinde birebir doğrulanmış komut, fonksiyon ve kütüphane çağrısıyla yazılmıştır; hiçbir örnek, kaynağında bulunmayan bir yüzeye dayanmaz. Bir projenin kodunu okurken takıldığınız her ad, kitabın ilgili bölümüne geri döner: proje, başvuru kitabının sınavıdır.

Bu kısımdaki bölümler şu düzende ilerler:

| Bölüm | Proje | Kullandığı dünya |
|---|---|---|
| 43 | Fraktal Stüdyosu: Mandelbrot/Julia Gezgini | çekirdek dil, konsol düzeni, dosya yazımı |
| 44 | Sinir Ağı Atölyesi: Spirali Öğrenen Zekâ | uxnn3, veri kümesi, model kalıcılığı |
| 45 | Kaya Kırıcı: Retro Arcade | uxraylib, ses, skor kalıcılığı |
| 46 | Paralel Atölye: İş Çalan Render | THREAD/PARALEL, SPAWN, ATOMIC, TASKGROUP |
| 47 | Şifreli Kasa: Kripto Dosya Kasası | uxcrypto, uxjson, uxfs, uxdatetime |
| 48 | Canlı Gözlem Panosu: HTTP → JSON → SQLite | uxhttp, uxjson, uxsqlite, uxlog |
| 49 | Yerel Zekâ Konsolu: GGUF Sohbet Terminali | uxllama, uxmathcore, uxconfig |
| 50 | Hibrit Web Panosu: Tek Kaynaktan Beş Hedefe | %%PP B, tarayıcı paketi, WASM modülü |

### Okuma kuralları

Her proje aynı iskeleti izler, çünkü proje okumak da başvuru okumak gibi bir disiplindir. Önce **proje kartı** gelir: kart, programın ne yaptığını, hangi kütüphaneleri kullandığını, hangi derleme komutuyla hangi hedefe gittiğini tek tabloda verir. Sonra **tasarım** bölümü gelir: problemi nasıl böldüğümüzü, hangi verinin nerede yaşadığını, akışın hangi noktadan geçtiğini anlatır. Sonra **program** gelir: kod, çalışan parçalar hâlinde verilir ve her parçanın ardından o parçanın ne yaptığına dair açık bir anlatım durur. Sonra **kullanılan yüzey** tablosu gelir: programda geçen her komut ve fonksiyon, sözdizimiyle ve o yüzeye özgü davranışıyla listelenir — bu tablolar, bölümün başvuru kitabına dönüşen kısmıdır. En sonda **derleme ve çalıştırma** ile **sınırı zorlayan eklentiler** vardır: ilki programı ayağa kaldırır, ikincisi programı sizin projenize dönüştürecek sonraki adımı gösterir.

Komut satırı yazımları Kısım 4'teki sözleşmeyle aynıdır: `uxbasic <fiil> [anahtarlar] <kaynak>`. Kod bloklarında `basic` uXBasic kaynak kodudur, `text` komut satırı ve çıktıdır. Kod listeleri içi boş satırsız verilir; bu, okuma ritmi için değil, kopyalarken hata kaynağı olmaması için bilinçli bir biçim kararıdır. Dikkat kutuları, projelerin yazımı sırasında gerçekten çarpılan pürüzleri taşır: bir kütüphane çağrısının tuzak tarafını burada bulursunuz, uydurma bir uyarıyı değil.

---

# Bölüm 43 — Fraktal Stüdyosu: Mandelbrot/Julia Gezgini

## 43.1 Proje kartı

İlk proje, kitabın ruhuyla birebir uyuşan bir seçimle açılıyor: hiçbir kütüphane kullanmadan, yalnızca çekirdek dille bir fraktal gezgini yazmak. Mandelbrot kümesi, tek bir formülün — z = z² + c — sonsuz bir incelik üretmesidir; uXBasic'in kayan nokta gücü, konsol renk düzeni ve dosya yazma kanalları bu formülü ekranınıza taşımak için fazlasıyla yeterlidir. Program klavyeyle gezinilen canlı bir görüntü verir, her kareyi `TIMER` ile ölçer ve bir tuşla görüntüyü, herhangi bir görüntüleyicinin açabildiği gerçek bir **P3 PPM** dosyasına kaydeder. Konsol programının bir resim dosyası üretmesi, bu bölümün "sınırı zorla" cümlesinin karşılığıdır: harici hiçbir araç olmadan, `PRINT #` kanalıyla diskte tanınmış bir sayısal görüntü biçimi kurulur.

| Konu | Değer |
|---|---|
| Amaç | klavyeyle gezilen Mandelbrot/Julia fraktal gezgini; PPM görüntü kaydı |
| Kullanılan yüzey | çekirdek dil (Bölüm 1-5), konsol komutları (6.6), dosya kanalı (6.3-6.4), yerleşik fonksiyonlar (Bölüm 9) |
| Kütüphane | yok — tek bağımlılık çekirdek dil |
| Hedef | yorumlayıcı (`run`) ve yerli EXE (`bld`) — program hedef bağımsızdır |
| Dosyalar | `fraktal.uxb` (kaynak), `fraktal.ppm` (programın ürettiği görüntü) |
| Derleme | `uxbasic run fraktal.uxb` / `uxbasic bld fraktal.uxb --build-x64-out bin` |
| Zorluk | orta |

## 43.2 Tasarım

Program dört parçaya bölünür ve her parça bir yordama oturur; bu ayrım aynı zamanda bölümün geri kalanındaki tüm projelerin mimari alışkanlığıdır.

**Döngü çekirdeği.** Mandelbrot kümesi, `c` karmaşık sayısı için `z = z² + c` yinelemesinin kaç adımda patladığını sayar; sayı tavana ulaşırsa nokta kümenin içindedir. Julia kümesi aynı yinelemedir, yalnız `c` sabittir ve ekran noktası `z`'nin başlangıç değeridir. İki küme iki ayrı fonksiyondur (`Dongu`, `JuliaDongu`) — aynı matematiksel çekirdeği paylaşseler de iki farklı `c` yerleşimi tek fonksiyonda gizlenmek istenmez; açık iki fonksiyon, hangi kümenin hangi adımlardan geçtiğini okurken gözünüzün önünde kalır.

**Görüntüleme.** Konsol hücresi, ekranda 1:2 oranında uzun bir dikdörtgendir; bu yüzden dikey adım, yatay adımın iki katı seçilir — bu tek katsayı, fraktalın "ezik" görünmemesinin tüm sırrıdır. Renk bantları `SELECT CASE` ile kurulur: yineleme sayısı arttıkça karakter koyulaşır, tavana ulaşan iç nokta tam dolu blok olur.

**Gezinme.** Merkez (`mx`, `my`), ölçek (`olcek`) ve küme modu (`julia`) programın üç gerçek durumu; her tuş bu üçlüyü değiştirir ve `Ciz`'i yeniden çağırır. Tuşlar `INKEY(1)` ile bloklamadan okunur — bu desen Kısım 2'nin 9.6'sında oyun döngüsünün klasik deseni olarak tanımlanmıştı.

**Kayıt.** `k` tuşu, aynı matematiği satır satır `PRINT #1` kanalına yazar: P3 biçimi, "her piksel üç onluk sayı (kırmızı, yeşil, mavi)" demektir ve başlığı üç metin satırından ibarettir. Sayıları kanala yazarken `STR` ile metne çevirip araya boşluk koyarız — kanal ayıracı `;` sayıları bitiştirdiği için boşluklarımızı kendimiz yazarız.

Programın tamamı şöyledir; önce sabitler, durum ve matematik:

```basic
CONST GEN AS I32 = 80
CONST YUK AS I32 = 40
CONST TAVAN AS I32 = 96
DIM mx AS F64
DIM my AS F64
DIM olcek AS F64
DIM julia AS I32
DIM jx AS F64
DIM jy AS F64
FUNCTION Dongu(cx AS F64, cy AS F64) AS I32
    DIM zx AS F64 = 0.0
    DIM zy AS F64 = 0.0
    DIM t AS F64 = 0.0
    DIM i AS I32 = 0
    WHILE i < TAVAN AND zx * zx + zy * zy <= 4.0
        t = zx * zx - zy * zy + cx
        zy = 2.0 * zx * zy + cy
        zx = t
        i = i + 1
    WEND
    RETURN i
END FUNCTION
FUNCTION JuliaDongu(zx AS F64, zy AS F64) AS I32
    DIM t AS F64 = 0.0
    DIM i AS I32 = 0
    WHILE i < TAVAN AND zx * zx + zy * zy <= 4.0
        t = zx * zx - zy * zy + jx
        zy = 2.0 * zx * zy + jy
        zx = t
        i = i + 1
    WEND
    RETURN i
END FUNCTION
```

`Dongu`'nun koşuluna dikkat edin: `i < TAVAN AND zx*zx + zy*zy <= 4.0`. İki koşulun bit düzeyi `AND`'i burada mantıksal VE olarak çalışır, çünkü karşılaştırma sonuçları 0/1 değerlerdir; kıskaç, "ya tavana vur ya da patla" demektir. `t` geçici değişkeninin döngüden **önce** bildirilmesi bilinçli bir disiplindir: gövde içinde yeniden bildirilen adlar, döngünün her turunda aynı adı tekrar tanıtmak zorunda kalmaz.

Sonra görüntüleme: renk bandı ve çizim.

```basic
SUB Kalem(i AS I32)
    SELECT CASE i
        CASE TAVAN
            COLOR 15, 15
            PRINT " ";
        CASE 20 TO TAVAN - 1
            COLOR 15, 1
            PRINT "#";
        CASE 12 TO 19
            COLOR 11, 1
            PRINT "+";
        CASE 7 TO 11
            COLOR 3, 0
            PRINT "*";
        CASE 3 TO 6
            COLOR 2, 0
            PRINT ".";
        CASE ELSE
            COLOR 8, 0
            PRINT " ";
    END SELECT
END SUB
SUB Ciz()
    DIM xAdim AS F64 = olcek / GEN
    DIM yAdim AS F64 = xAdim * 2.0
    DIM r AS I32
    DIM c AS I32
    DIM px AS F64
    DIM py AS F64
    DIM baslik AS STRING
    CLS
    IF julia = 0 THEN
        baslik = "FRAKTAL STUDYOSU  mod: MANDELBROT"
    ELSE
        baslik = "FRAKTAL STUDYOSU  mod: JULIA c=(" + STR(jx) + "," + STR(jy) + ")"
    END IF
    COLOR 14, 0
    PRINT baslik
    FOR r = 0 TO YUK - 1
        py = my + (r - YUK / 2) * yAdim
        FOR c = 0 TO GEN - 1
            px = mx + (c - GEN / 2) * xAdim
            IF julia = 0 THEN
                Kalem(Dongu(px, py))
            ELSE
                Kalem(JuliaDongu(px, py))
            END IF
        NEXT c
        PRINT
    NEXT r
    COLOR 7, 0
    LOCATE YUK + 2, 1
    PRINT "merkez: "; mx; "  olcek: "; olcek
    COLOR 14, 0
    LOCATE YUK + 3, 1
    PRINT "a/d/w/x: gez  +/-: zoom  j: julia  r: sifirla  k: kaydet  q: cik"
    COLOR 7, 0
END SUB
```

`Kalem`'in ilk `CASE`'i bölümün en küçük numaralarından biridir: tavana ulaşan iç noktayı `COLOR 15, 15` ile **boşluk karakteri ama dolu arka plan** olarak basar. Ön plan rengini değiştirmek karakter seçmek demektir; arka planı değiştirmek hücrenin kendisini doldurmak — iç küme bu yolla düzgün, boşluklu bir blok olarak görünür. `SELECT CASE`'in ilk eşleşen bloğu çalıştırıp durması (5.2) burada bant sıralamasının doğru olmasını garanti eder: aralıklar yukarıdan aşağıya koyulaşır ve örtüşen iki aralığın hangisinin kazanacağı tartışmasızdır.

Kayıt parçası: aynı matematiği dosyaya döker.

```basic
FUNCTION PikselR(i AS I32) AS I32
    IF i >= TAVAN THEN RETURN 25
    RETURN 20 + i * 2
END FUNCTION
FUNCTION PikselG(i AS I32) AS I32
    IF i >= TAVAN THEN RETURN 25
    RETURN 40 + i * 3
END FUNCTION
FUNCTION PikselB(i AS I32) AS I32
    IF i >= TAVAN THEN RETURN 66
    RETURN 90 + i * 4
END FUNCTION
SUB Kaydet(yol AS STRING)
    DIM xAdim AS F64 = olcek / GEN
    DIM yAdim AS F64 = xAdim * 2.0
    DIM r AS I32
    DIM c AS I32
    DIM px AS F64
    DIM py AS F64
    DIM i AS I32
    OPEN yol FOR OUTPUT AS #1
    PRINT #1, "P3"
    PRINT #1, STR(GEN) + " " + STR(YUK)
    PRINT #1, "255"
    FOR r = 0 TO YUK - 1
        py = my + (r - YUK / 2) * yAdim
        FOR c = 0 TO GEN - 1
            px = mx + (c - GEN / 2) * xAdim
            IF julia = 0 THEN
                i = Dongu(px, py)
            ELSE
                i = JuliaDongu(px, py)
            END IF
            PRINT #1, STR(PikselR(i)) + " " + STR(PikselG(i)) + " " + STR(PikselB(i))
        NEXT c
    NEXT r
    CLOSE #1
END SUB
```

P3 biçiminin sözleşmesi üç satırlık başlıktır: `P3` imzası, genişlik-yükseklik çifti ve azami renk değeri (255). Ardından her piksel için üç onluk sayı gelir; sayılar arasında boşluk zorunludur. Başlıktaki boyut çifti de piksel satırları gibi `STR` + boşluk birleştirmesiyle kurulur — `PRINT`'in `;` ayıracı öğeleri **bitiştirir** (6.1), kanala yazılan sayılar arasındaki boşluğu kimse sizin yerinize koymaz.

Son parça: program girişi ve tuş döngüsü.

```basic
MAIN
    mx = -0.6
    my = 0.0
    olcek = 2.6
    julia = 0
    jx = -0.7269
    jy = 0.1889
    DIM tus AS I32
    DIM adim AS F64
    DIM bas AS F64
    Ciz()
    DO
        tus = INKEY(1)
        IF tus <> 0 THEN
            adim = olcek * 0.125
            SELECT CASE tus
                CASE 113
                    EXIT DO
                CASE 97
                    mx = mx - adim
                    Ciz()
                CASE 100
                    mx = mx + adim
                    Ciz()
                CASE 119
                    my = my - adim
                    Ciz()
                CASE 120
                    my = my + adim
                    Ciz()
                CASE 43
                    olcek = olcek * 0.75
                    Ciz()
                CASE 45
                    olcek = olcek * 1.25
                    Ciz()
                CASE 106
                    IF julia = 0 THEN
                        julia = 1
                    ELSE
                        julia = 0
                    END IF
                    Ciz()
                CASE 114
                    mx = -0.6
                    my = 0.0
                    olcek = 2.6
                    Ciz()
                CASE 107
                    bas = TIMER("ms")
                    Kaydet("fraktal.ppm")
                    COLOR 10, 0
                    LOCATE YUK + 4, 1
                    PRINT "kaydedildi: fraktal.ppm  "; TIMER(bas, TIMER("ms"), "ms"); " ms"
                    COLOR 7, 0
                CASE ELSE
                    ' baska tuslar yok sayilir
            END SELECT
        END IF
    LOOP
END MAIN
```

Tuş kodları klavyenin ASCII değerleridir: `a`=97, `d`=100, `w`=119, `x`=120, `+`=43, `-`=45, `j`=106, `r`=114, `k`=107, `q`=113. Harf seçimi bilinçli bir karardır: ok tuşları konsolda çok baytlı kaçış dizileri gönderir; `INKEY`'in 0-255 sözleşmesinde harfler her terminalde aynı davranır, ok tuşları etmez. Gezinme adımının ölçekle orantılı olması (`adim = olcek * 0.125`) gezginin her yaklaştırmada aynı **ekran** payını kaydırmasını sağlar — uzaklaştıkça adım büyür, yaklaştıkça küçülür; bu, harita uygulamalarının da kuralıdır.

## 43.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `CLS` | `CLS` | her karede ekranı temizleyip imleci başa alır; fraktalın önceki karesinin izini bırakmaz |
| `COLOR` | `COLOR onplan, arkaplan` | bant renklerini kurar; iki değer de zorunludur — bu programda bant seçicinin tek görevi budur |
| `LOCATE` | `LOCATE satir, sutun` | 1 tabanlı konumlandırma; bilgi ve yardım satırlarını ızgaranın altına sabitler |
| `PRINT` | `PRINT a; b` | `;` öğeleri bitiştirir, `,` bölge atlar; sondaki `;` satır sonunu bastırır — ızgara hücreleri bununla yan yana dizilir |
| `INKEY` | `tus = INKEY(1)` | tuş kuyruğunu bloklamadan boşaltır; boşken 0 döner — animasyonun nefes almasını bu sağlar |
| `TIMER` | `TIMER("ms")`, `TIMER(bas, son, "ms")` | monotonik ölçüm; kayıt süresini milisaniye olarak ekrana yazar |
| `SELECT CASE` | `CASE a TO b`, `CASE ELSE` | ilk eşleşen blok çalışır, düşüş yoktur; renk bantlarının sırasını hukuki kılan budur |
| `WHILE/WEND` | `WHILE kosul ... WEND` | yineleme kıskaçı; koşuldaki `AND` iki karşılaştırmanın VE'si olarak çalışır |
| `FUNCTION/SUB` | `FUNCTION ad(p AS Tip) AS Tip` | dönüş tipi zorunlu; `RETURN` hem değeri taşır hem akışı bitirir |
| `OPEN/PRINT #/CLOSE` | `OPEN yol FOR OUTPUT AS #1` | metin kanalı; `PRINT #1, x` kanala satır yazar — PPM dosyasının tümü bu üç komutla kurulur |
| `STR` | `STR(x)` | sayıyı metne çevirir; gereksiz sıfır yazmaz — kanala boşluklu sayı yazmanın tek güvenli yolu |
| Modül düzeyi `DIM` | `DIM mx AS F64` | dosya düzeyi paylaşım; yordamların hepsi aynı üç gerçek durum (merkez, ölçek, mod) üzerinde çalışır |

## 43.4 Derleme ve çalıştırma

```text
uxbasic run fraktal.uxb
uxbasic bld fraktal.uxb --build-x64-out bin
```

İlk komut programı yorumlayıcıda koşturur; ikincisi yerli EXE üretir ve `bin` klasörüne bırakır. Program iki hedefte de aynı görüntüyü verir: bu program `RND` kullanmadığı için parite kuralı ekstra güçlüdür — kayan nokta yinelemesi `STR`'nin tek-kaynak biçim kuralıyla (9.10) her motorda aynı metni üretir. Yakınlaştıkça yineleme tavanının sınırlarını görürsünüz: kenarlarda renk bantları incelir; `TAVAN` sabitini 200'e çıkarmak ayrıntıyı artırır, kare süresini uzatır — bu iki sayı arasındaki takayı kendi gözünüzle ölçmeniz, `TIMER`'ın öğrettiği ölçüm disiplininin ilk sınavıdır.

## 43.5 Sınırı zorlayan eklentiler

1. **Kuşbakışı palet:** `Kalem`'i iki palet arasından seçen bir mod ekleyin; paletleri modül düzeyinde `DATA` bloklarıyla tanımlayıp `RESTORE` ile seçin — 4.9'daki derleme zamanı tabloları, çalışma anı koleksiyonundan bedavaya hızlıdır.
2. **Otomatik dalış:** `j` modundayken her karede `olcek`'i 0.98 ile çarpan bir "dalış" kipi ekleyin; `TIMER("ms")` ile kare süresini ölçüp 50 ms'i aşan karelerde çözünürlüğü düşürün — uyarlanabilir kalite, oyun motorlarının ayrıntı düzeyi fikrinin iki satırlık atasıdır.
3. **Paralel render:** bu programın satır bağımsızlığı (her satır kendi başına hesaplanır) sayesinde, Bölüm 46'nın iş-çalan deseni doğrudan buraya nakledilebilir; o bölümü bitirdiğinizde geri dönüp `Ciz`'i paralelleştirin.
4. **Arşiv adımı:** `fraktal.ppm` çıktısını `uxcompress.CompressFile` ile sıkıştırmak Kısım 3'ün 17.3'ünde tek çağrılık iştir; fraktal galerinizi sıkıştırılmış arşivde tutmak, aynı gezginin ikinci hayatıdır.

---

# Bölüm 44 — Sinir Ağı Atölyesi: Spirali Öğrenen Zekâ

## 44.1 Proje kartı

İkinci proje, Kısım 3'ün yapay zekâ merdiveninin üst basamağına çıkar: `uxnn3`, veri kümesini, eğitimini, değerlendirmesini ve model kalıcılığını tek ad alanında taşıyan yüksek düzey eğitim kütüphanesidir. Program iki kollu bir **spiral** üretir — sinir ağının klasik zorluk sorusu, çünkü iki kol doğrusal bir çizgiyle asla ayrılamaz — bu veriyle küçük bir ağı eğitir, doğruluğunu ölçer, modeli `spiral.uxn3` dosyasına kaydeder, dosyadan geri yükler ve en can alıcı adımı yapar: ağın öğrendiği karar sınırını **konsolda ASCII sanatı olarak çizer**. Bir sinir ağının beyninin içine bakmak — hangi hücreye hangi karar verildiğini renk renk görmek — bu bölümün imzasıdır ve tamamen doğrulanmış yüzey çağrılarıyla kurulur.

| Konu | Değer |
|---|---|
| Amaç | spiral veri üretimi, MLP eğitimi, değerlendirme, model kalıcılığı, ASCII karar sınırı |
| Kullanılan yüzey | uxnn3 (23.3), çekirdek dil, konsol düzeni (6.6), RND tohumlama (9.8) |
| Kütüphane | `uxnn3` |
| Hedef | yorumlayıcı ve yerli EXE |
| Dosyalar | `spiral.uxb` (kaynak), `spiral.uxn3` (programın ürettiği model dosyası) |
| Derleme | `uxbasic run spiral.uxb` / `uxbasic bld spiral.uxb --build-x64-out bin` |
| Zorluk | orta-yüksek |

## 44.2 Tasarım

Veri, programın kendi ürettiği şeydir: iki kol, her kol 120 nokta. Kolun eğrisi `açı = t + kol·π` biçiminde sarılır; yarıçap `t` ile büyür; her noktaya `RND`'den gelen ±0.07'lik gürültü eklenir. Etiketler **tek çıktılı değil, iki çıkışlı one-hot** biçimindedir: kol 0 için `(1, 0)`, kol 1 için `(0, 1)`. Bu seçimin sebebi teknik bir gerçektir ve `uxnn3`'ün davranış tablosundan okunur: `PredictArgMax`, çıkış vektörünün **en büyük elemanının indeksini** döndürür; tek çıkışlı bir ağda bu indeks daima 0'dır ve karar bilgisi taşımaz. İki çıkışlı one-hot düzen, argmax'ı doğrudan sınıf numarasına çevirir — kütüphanenin sözleşmesine uymanın yolu, problemi onun dilinde kurmaktır.

Ağ iki katmandır: 8 nöronlu `TANH` gizli katman ve 2 nöronlu `SIGMOID` çıkış katmanı. `MOMENTUM` optimize edicisiyle 600 epok eğitilir; her epokta veri `seed + ep` ile karıştırılır — bu, kütüphanenin `TrainDataset` sözleşmesinin kendi cümlesidir ve tekrarlanabilirliği korur: aynı tohum, aynı sonuç.

Programın akışı beş adımdır: veri kur → ağ kur ve eğit → ölç → kaydet/geri yükle → karar sınırını çiz ve etkileşimli sorguya aç. Kodun tamamı şöyledir:

```basic
INCLUDE "include/modules/uxnn3.uxmh"
CONST N AS I32 = 240
CONST YARI AS I32 = 120
DIM ds AS U64
DIM ds1 AS U64
DIM model AS U64
DIM m2 AS U64
SUB VeriKur()
    DIM k AS I32
    DIM kol AS I32
    DIM t AS F64
    DIM aci AS F64
    DIM r AS F64
    DIM atik AS F64
    atik = RND(-20260915)
    FOR kol = 0 TO 1
        FOR k = 0 TO YARI - 1
            t = (k / YARI) * 11.0
            aci = t + kol * 3.14159265358979
            r = 0.08 + 0.92 * (k / YARI)
            uxnn3.XSet(ds, kol * YARI + k, 0, r * COS(aci) + (RND - 0.5) * 0.14)
            uxnn3.XSet(ds, kol * YARI + k, 1, r * SIN(aci) + (RND - 0.5) * 0.14)
            uxnn3.YSet(ds, kol * YARI + k, kol, 1.0)
            uxnn3.YSet(ds, kol * YARI + k, 1 - kol, 0.0)
        NEXT k
    NEXT kol
END SUB
```

`atik = RND(-20260915)` satırı tohumlamadır: `RND`'nin negatif argüman sözleşmesi, üreteci bu sayıyla kurar ve sonraki `RND` çağrıları aynı diziyi verir. Program her çalıştığında aynı spiral üretilir; bu, eğitimin tekrarlanabilirliğini sağlayan tek satırdır ve Kısım 2'nin 9.8'indeki "aynı tohum aynı dizi" sözünün uygulamasıdır.

```basic
MAIN
    DIM r AS I32
    DIM p AS I32
    DIM gercek AS I32
    DIM dogru AS I32 = 0
    DIM kayip AS F64
    DIM mse AS F64
    DIM gx AS I32
    DIM gy AS I32
    DIM nx AS F64
    DIM ny AS F64
    DIM karar AS I32
    DIM satir AS STRING
    DIM bosluk AS I32
    DIM xs AS STRING
    DIM ys AS STRING
    ds = uxnn3.DatasetCreate(N, 2, 2)
    model = uxnn3.ModelCreate(2)
    VeriKur()
    uxnn3.AddDense(model, 8, uxnn3.ACT_TANH)
    uxnn3.AddDense(model, 2, uxnn3.ACT_SIGMOID)
    uxnn3.Init(model, 7, 0.0)
    uxnn3.SetOptimizer(model, uxnn3.OPT_MOMENTUM, 0.05, 0.9)
    kayip = uxnn3.TrainDataset(model, ds, 600, 16, 1, 7)
    mse = uxnn3.EvalMSE(model, ds)
    FOR r = 0 TO N - 1
        p = uxnn3.PredictArgMax(model, ds, r)
        IF uxnn3.YGet(ds, r, 1) > 0.5 THEN
            gercek = 1
        ELSE
            gercek = 0
        END IF
        IF p = gercek THEN
            dogru = dogru + 1
        END IF
    NEXT r
    PRINT "egitim bitti. son epok kaybi: "; kayip; "  MSE: "; mse
    PRINT "dogruluk: "; dogru; " / "; N; " nokta"
    uxnn3.Save(model, "spiral.uxn3")
    m2 = uxnn3.Load("spiral.uxn3")
    IF m2 <> 0 THEN
        PRINT "model dosyadan geri yuklendi; 0. noktaya karari: "; uxnn3.PredictArgMax(m2, ds, 0)
    END IF
```

Eğitim çağrısının altı parametresi kütüphane sözleşmesinin birebir karşılığıdır: model, veri kümesi, epok sayısı, yığın boyutu, karıştırma bayrağı ve tohum. Dönüş değeri son epoğun ortalama kaybıdır — eğitim eğrisinin son noktasını elinizde tutar; kaybın düşüp düşmediğini izlemek isterseniz ara epokları ayrı `TrainDataset` çağrılarına bölün, kütüphane kaldığı yerden sürdürür.

Son parça: ASCII karar sınırı ve etkileşimli sorgu.

```basic
    ds1 = uxnn3.DatasetCreate(1, 2, 2)
    CLS
    PRINT "ogrenilen karar siniri (koyu: kol 1, noktali: kol 0):"
    FOR gy = 0 TO 23
        FOR gx = 0 TO 31
            nx = -1.3 + 2.6 * gx / 31
            ny = -1.3 + 2.6 * gy / 23
            uxnn3.XSet(ds1, 0, 0, nx)
            uxnn3.XSet(ds1, 0, 1, ny)
            karar = uxnn3.PredictArgMax(model, ds1, 0)
            IF karar = 1 THEN
                COLOR 13, 0
                PRINT CHR(219); CHR(219);
            ELSE
                COLOR 9, 0
                PRINT CHR(250); CHR(250);
            END IF
        NEXT gx
        COLOR 7, 0
        PRINT
    NEXT gy
    DO
        PRINT
        INPUT "bir nokta gir (x y; bos satir cikis): ", satir
        IF TRIM(satir) = "" THEN EXIT DO
        bosluk = INSTR(satir, " ")
        IF bosluk < 2 THEN
            PRINT "bicim: x y (aralarinda bosluk)"
        ELSE
            xs = TRIM(LEFT(satir, bosluk - 1))
            ys = TRIM(MID(satir, bosluk + 1))
            uxnn3.XSet(ds1, 0, 0, VAL(xs))
            uxnn3.XSet(ds1, 0, 1, VAL(ys))
            karar = uxnn3.PredictArgMax(model, ds1, 0)
            PRINT "modelin karari: kol "; karar
        END IF
    LOOP
    uxnn3.ModelFree(m2)
    uxnn3.ModelFree(model)
    uxnn3.DatasetFree(ds1)
    uxnn3.DatasetFree(ds)
END MAIN
```

Karar sınırı çizimi, ağın kendisini bir **fonksiyon** gibi kullanır: 64×24'lük ekranda her hücrenin koordinatı hesaplanır, tek satırlık `ds1` kümesine yazılır ve `PredictArgMax`'a sorulur. Tek satırlık kümenin defalarca kullanılması bilinçli bir ekonomidir: sorgu başına küme açıp kapatmak yerine tek handle yenilenir; handle disiplini (14.3) bozulmaz, çünkü açan (MAIN) kapatandır. `CHR(219)` dolu blok, `CHR(250)` orta noktadır; iki karakter yan yana basılır çünkü konsol hücresi genişten uzunradır — Bölüm 43'teki 1:2 katsayısının aynısı.

## 44.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `DatasetCreate(rows, inDim, outDim)` | `uxnn3.DatasetCreate(N, 2, 2) AS U64` | X/Y matrisli veri kümesi açar; X 2 sütun (nokta), Y 2 sütun (one-hot etiket) |
| `XSet/YSet` | `uxnn3.XSet(ds, row, col, v) AS I32` | kümenin hücresine yazar; satır-başlı düzen `row * inputDim + col` hücresine gider |
| `YGet` | `uxnn3.YGet(ds, row, col) AS F64` | etiketi okur; doğruluk sayacında gerçek sınıfın kaynağıdır |
| `ModelCreate(inputDim)` | `uxnn3.ModelCreate(2) AS U64` | SGD varsayılanlı model açar; katmanlar `AddDense` ile sırayla eklenir |
| `AddDense` | `uxnn3.AddDense(model, out, act) AS I32` | yoğun katman ekler; zincirin boyut uyumu burada kurulur |
| `Init` | `uxnn3.Init(model, seed, scale) AS I32` | ağırlıkları tohumla ilklendirir; `scale ≤ 0` kütüphanenin otomatik ölçeğidir |
| `SetOptimizer` | `uxnn3.SetOptimizer(model, opt, lr, momentum) AS I32` | `OPT_MOMENTUM` seçer; uxnn3'ün sabit uzayı uxnn2'den farklıdır (23.3 uyarısı) |
| `TrainDataset` | `uxnn3.TrainDataset(model, ds, epok, yigin, karistir, tohum) AS F64` | toplu eğitim; dönüş son epoğun ortalama kaybı; karıştırma `seed + ep` ile |
| `EvalMSE` | `uxnn3.EvalMSE(model, ds) AS F64` | tüm kümede ortalama kare hatayı ölçer |
| `PredictArgMax` | `uxnn3.PredictArgMax(model, ds, row) AS I32` | çıkış vektörünün argmax'ı; iki çıkışta sınıf numarasıdır |
| `Save/Load` | `uxnn3.Save(model, yol) AS I32` / `uxnn3.Load(yol) AS U64` | `.uxn3` kalıcılığı; `Load` hata durumunda `0` döner — kontrol şarttır |
| `ModelFree/DatasetFree` | `uxnn3.ModelFree(h)` | açan kapatır kuralı; iki küme ve iki model dört ayrı kapanış ister |
| `RND(x<0)` | `atik = RND(-20260915)` | üreteci tohumlar; veri üretimi tekrarlanabilir olur |
| `VAL` | `VAL(xs)` | kullanıcı metnini sayıya çevirir; boş/geçersiz metin 0 verir |
| `INSTR/LEFT/MID/TRIM` | metin fonksiyonları | "x y" girdisini iki sayıya böler; `INSTR` 1 tabanlı konum döndürür, bulunamayınca 0 |
| `CHR` | `CHR(219)`, `CHR(250)` | 0-255 kodu karaktere çevirir; ASCII karar sınırının iki fırçası |

## 44.4 Derleme ve çalıştırma

```text
uxbasic run spiral.uxb
```

Çıktının ilk satırları eğitim bilançosudur; ardından karar sınırı ekranı dolar: iki kol, aralarında bükülmüş bir sınır şeridiyle renklenir. Sınırın kollara sarılması, tek katmanlı doğrusal modellerin başaramayacağı şeydir — `TANH` gizli katmanın işi tam olarak budur. Etkileşimli sorguda `-0.4 0.4` gibi sınır yakınındaki noktaları deneyin: modelin "emin olmadığı" şerit, ASCII görüntüdeki renk geçiş bölgesiyle aynı yerdedir. Eğitimi değiştirmek için üç vida vardır: katman genişliği (8), öğrenme oranı (0.05) ve epok sayısı (600); her birini ayrı ayrı değiştirip doğruluk sayacını okumak, bu bölümün gerçek laboratuvar egzersizidir.

## 44.5 Sınırı zorlayan eklentiler

1. **Üç kol:** `VeriKur`'ü üç kola ve `DatasetCreate(N, 2, 3)`'e taşıyın; one-hot düzen değişmez, argmax üç sınıfı ayırır — çok sınıflı sınıflandırmanın kapısı açılır.
2. **Ölçekleme adımı:** gürültüyü artırıp veriyi `uxdataset.ScalerFitStandard + ScalerTransform` ile standardize edin; iki kütüphane 22.3'teki veri hattı örüntüsüyle el sıkışır.
3. **Karışıklık matrisi:** her (gerçek, tahmin) çiftini bir `DICT`'te sayın; `DICTSET(d, "0-1", adet)` örüntüsüyle 2×2 matrisi yazdırın — değerlendirme, doğruluk sayısından matris okumaya yükselir.
4. **Model karşılaştırması:** aynı veriyle `ACT_RELU`'lu ikinci bir model eğitin; iki modelin `EvalMSE`'sini ve ASCII sınırlarını yan yana basın — mimari takasını gözle görülür kılan on satırlık bir deneydir.

---

# Bölüm 45 — Kaya Kırıcı: Retro Arcade

## 45.1 Proje kartı

Üçüncü proje kitabın sesi değişir: `uxraylib`, raylib 5.5'in tam oyun yüzeyidir ve bu bölüm onu gerçek bir oyunla sınar. Kaya Kırıcı, arcade tarihinin en sağlam iskeletidir — kürek, top, tuğla duvarı — ve uXBasic'te yüzden az satırla kurulur; ama bu bölüm örneği "yeterince iyi"de bırakmaz: fizik **delta zamanlıdır** (kare hızından bağımsız), sekme küreğin neresine vurduğunuza bağlıdır, tuğla kırdıkça **kombo** büyür, ekran darbe anında **sarsılır**, vuruşlar sesle ödüllendirilir ve rekor `kayakirici.skor` dosyasında yaşar. Retro bir oyun, modern mühendislik alışkanlıklarıyla yazılır — bu bölümün cümlesi budur.

| Konu | Değer |
|---|---|
| Amaç | delta zamanlı fizik, konum duyarlı sekme, kombo, ekran sarsıntısı, ses, kalıcı rekor |
| Kullanılan yüzey | uxraylib çekirdek/çizim/çarpışma/girdi/ses (26.1), uxfs metin dosyası (15.2), TRY/CATCH (5.9) |
| Kütüphane | `uxraylib`, `uxfs` |
| Hedef | yerli EXE (pencere ve ses açar) |
| Dosyalar | `kayakirici.uxb` (kaynak), `assets/vurus.wav` (opsiyonel ses), `kayakirici.skor` (program yazar) |
| Derleme | `uxbasic bld kayakirici.uxb --build-x64-out bin` |
| Zorluk | yüksek |

## 45.2 Tasarım

Programın üç gerçek durumu modül düzeyinde yaşar: tuğla dizisi `tuyla()`, kürek ve topun konum/hız dörtlüsü, skor üçlüsü (puan, can, kombo). `Kur` tümünü başlangıç değerine döndürür — oyun durumunun tek bir toparlama fonksiyonundan geçmesi, yeni tur eklemeyi tek satırlık iş yapar.

Fizik kalbi delta zamandır: `delta = FrameTime()` son kareden bu yana geçen saniyedir ve her hareket `hız × delta` ile çarpılır. Sabit adımlı hareket (`topX = topX + 4`) 60 FPS'te akıcı görünür ama 144 Hz monitörde üç kat hızlı oynanır; delta zaman bu hatayı kökten kapatır — hız birimleri "piksel/saniye" olur, "piksel/kare" değil.

Sekme fiziği tek cümlelik bir gözlemdir: **topun yatay hızı, küreğin neresine indiğine bağlıdır.** `topVx = (topX - (oyuncuX + 70)) * 3` — kürek merkezinden olan uzaklık, yeni yatay hızı kurar; oyuncu topu kenardan döndürerek açı kazınır, ortadan döndürerek düzeltir. Bu, arcade tarihinin kırk yıllık sekme kuralıdır ve tek satırla yazılır.

Kodun tamamı; önce kurulum ve tuğla çizimi:

```basic
INCLUDE "include/modules/uxraylib.uxmh"
INCLUDE "include/modules/uxfs.uxmh"
CONST SKOR_DOSYA AS STRING = "kayakirici.skor"
CONST SUTUN AS I32 = 10
CONST SIRA AS I32 = 4
CONST TUGLA_W AS F64 = 80.0
CONST TUGLA_H AS F64 = 24.0
DIM tuyla(SIRA * SUTUN) AS I32
DIM oyuncuX AS F64
DIM topX AS F64
DIM topY AS F64
DIM topVx AS F64
DIM topVy AS F64
DIM can AS I32
DIM puan AS I64
DIM kombo AS I32
SUB Kur()
    DIM i AS I32
    FOR i = 0 TO SIRA * SUTUN - 1
        tuyla(i) = 1
    NEXT i
    oyuncuX = 410.0
    topX = 480.0
    topY = 400.0
    topVx = 240.0
    topVy = -300.0
    can = 3
    puan = 0
    kombo = 1
END SUB
SUB CizTuylar(sx AS F64, sy AS F64)
    DIM i AS I32
    DIM bx AS F64
    DIM by AS F64
    FOR i = 0 TO SIRA * SUTUN - 1
        IF tuyla(i) = 1 THEN
            bx = 40.0 + (i MOD SUTUN) * 88.0
            by = 80.0 + INT(i / SUTUN) * 32.0
            SELECT CASE INT(i / SUTUN)
                CASE 0
                    uxraylib.DrawRectangle(bx + sx, by + sy, TUGLA_W, TUGLA_H, 231, 76, 60, 255)
                CASE 1
                    uxraylib.DrawRectangle(bx + sx, by + sy, TUGLA_W, TUGLA_H, 241, 196, 15, 255)
                CASE 2
                    uxraylib.DrawRectangle(bx + sx, by + sy, TUGLA_W, TUGLA_H, 46, 204, 113, 255)
                CASE ELSE
                    uxraylib.DrawRectangle(bx + sx, by + sy, TUGLA_W, TUGLA_H, 52, 152, 219, 255)
            END SELECT
        END IF
    NEXT i
END SUB
```

Tuğla konumu, indeksin aritmetiğidir: `(i MOD SUTUN)` sütunu, `INT(i / SUTUN)` satırı verir; tek boyutlu dizi çift boyutlu ızgara gibi yaşar. Satır numarası aynı zamanda renk seçicidir — `SELECT CASE`'in dört bloğu dört tuğla rengidir.

Ana döngü: girdi, fizik ve çarpışma.

```basic
MAIN
    DIM ses AS I32 = 0
    DIM enIyi AS I64 = 0
    DIM kalan AS I32
    DIM oyunBitti AS I32
    DIM sallanti AS F64 = 0.0
    DIM delta AS F64
    DIM sx AS F64
    DIM sy AS F64
    DIM i AS I32
    DIM bx AS F64
    DIM by AS F64
    uxraylib.InitWindow(960, 540, "Kaya Kirici - uXBasic")
    uxraylib.SetTargetFPS(60)
    uxraylib.InitAudio()
    ses = uxraylib.LoadSound("assets/vurus.wav")
    TRY
        enIyi = VAL(uxfs.ReadAllText(SKOR_DOSYA))
    CATCH h
        enIyi = 0
    END TRY
    Kur()
    kalan = SIRA * SUTUN
    oyunBitti = 0
    WHILE uxraylib.WindowShouldClose() = 0
```

Rekor okuması `TRY/CATCH` içindedir ve bunun sebebi gerçek bir pürüzdür: oyunun ilk çalışışında `kayakirici.skor` henüz yoktur. İlk çalışışta `CATCH` rekoru sıfırlar; oyun bittiğinde dosya yazılır ve ikinci çalışıştan itibaren okuma başarılıdır — dosyanın yokluğu bir hata değil, ilk turun doğal hâlidir ve dilin istisna düzeni bunu tek blokla çözümsüzleştirir.

```basic
        IF oyunBitti = 0 THEN
            delta = uxraylib.FrameTime()
            IF uxraylib.KeyDown(uxraylib.KEY_LEFT) THEN
                oyuncuX = oyuncuX - 420.0 * delta
            END IF
            IF uxraylib.KeyDown(uxraylib.KEY_RIGHT) THEN
                oyuncuX = oyuncuX + 420.0 * delta
            END IF
            IF oyuncuX < 10.0 THEN
                oyuncuX = 10.0
            END IF
            IF oyuncuX > 810.0 THEN
                oyuncuX = 810.0
            END IF
            topX = topX + topVx * delta
            topY = topY + topVy * delta
            IF topX < 8.0 THEN
                topX = 8.0
                topVx = ABS(topVx)
            END IF
            IF topX > 952.0 THEN
                topX = 952.0
                topVx = -ABS(topVx)
            END IF
            IF topY < 8.0 THEN
                topY = 8.0
                topVy = ABS(topVy)
            END IF
            IF topVy > 0 THEN
                IF uxraylib.RectCollision(topX, topY, 8, 8, oyuncuX, 500, 140, 16) = 1 THEN
                    topVy = -ABS(topVy)
                    topVx = (topX - (oyuncuX + 70.0)) * 3.0
                    IF ABS(topVx) < 40.0 THEN
                        IF topVx < 0 THEN
                            topVx = -40.0
                        ELSE
                            topVx = 40.0
                        END IF
                    END IF
                    kombo = 1
                    IF ses <> 0 THEN
                        uxraylib.PlaySound(ses)
                    END IF
                END IF
            END IF
```

Kürek sekmesindeki `IF ABS(topVx) < 40` bloğu bir alt sınırdır: merkez vuruşta yatay hız sıfıra yakınsar ve top dikey bir sütunda zıplayıp durabilir; 40 piksel/saniyelik taban, topu daima yanlara da itilmiş tutar. Oyun hissi, çoğu zaman böyle iki satırlık sigortalardan doğar.

```basic
            FOR i = 0 TO SIRA * SUTUN - 1
                IF tuyla(i) = 1 THEN
                    bx = 40.0 + (i MOD SUTUN) * 88.0
                    by = 80.0 + INT(i / SUTUN) * 32.0
                    IF uxraylib.RectCollision(topX - 4, topY - 4, 8, 8, bx, by, TUGLA_W, TUGLA_H) = 1 THEN
                        tuyla(i) = 0
                        kalan = kalan - 1
                        puan = puan + 10 * kombo
                        IF kombo < 9 THEN
                            kombo = kombo + 1
                        END IF
                        topVy = -topVy
                        sallanti = 0.25
                        IF ses <> 0 THEN
                            uxraylib.PlaySound(ses)
                        END IF
                        EXIT FOR
                    END IF
                END IF
            NEXT i
            IF topY > 540.0 THEN
                can = can - 1
                kombo = 1
                IF can = 0 THEN
                    oyunBitti = 1
                ELSE
                    topX = 480.0
                    topY = 400.0
                    topVx = 240.0
                    topVy = -300.0
                END IF
            END IF
            IF kalan = 0 THEN
                oyunBitti = 2
            END IF
            IF sallanti > 0.0 THEN
                sallanti = sallanti - delta
            END IF
            IF oyunBitti <> 0 AND puan > enIyi THEN
                enIyi = puan
                uxfs.WriteAllText(SKOR_DOSYA, STR(puan))
            END IF
        END IF
```

`EXIT FOR`, tuğla döngüsünü ilk çarpışmadan sonra terk eder: tek karede iki tuğla kırılmaz ve topun hızı tek seferde ters döner — çift sekmenin yarattığı "top duvardan geçti" hatasının klasik panzehiri budur.

Çizim ve kapanış:

```basic
        IF sallanti > 0.0 THEN
            sx = uxraylib.GetRandomValue(-4, 4)
            sy = uxraylib.GetRandomValue(-4, 4)
        ELSE
            sx = 0.0
            sy = 0.0
        END IF
        uxraylib.BeginDrawing()
        uxraylib.ClearBackground(12, 16, 28, 255)
        CizTuylar(sx, sy)
        uxraylib.DrawRectangle(oyuncuX + sx, 500.0 + sy, 140.0, 16.0, 240, 240, 240, 255)
        uxraylib.DrawCircle(topX + sx, topY + sy, 6.0, 255, 209, 102, 255)
        uxraylib.DrawText("PUAN " + STR(puan), 16, 12, 20, 235, 235, 235, 255)
        uxraylib.DrawText("EN IYI " + STR(enIyi), 400, 12, 20, 150, 150, 150, 255)
        uxraylib.DrawText("KOMBO x" + STR(kombo), 600, 12, 20, 255, 209, 102, 255)
        uxraylib.DrawText("CAN " + STR(can), 880, 12, 20, 231, 76, 60, 255)
        IF oyunBitti = 1 THEN
            uxraylib.DrawText("OYUN BITTI", 380, 240, 36, 231, 76, 60, 255)
            uxraylib.DrawText("rekor dosyaya yazildi; ESC ya da pencere kapanir", 300, 300, 20, 200, 200, 200, 255)
        END IF
        IF oyunBitti = 2 THEN
            uxraylib.DrawText("TEBRIKLER - HEPSINI KIRDINIZ", 300, 240, 32, 46, 204, 113, 255)
        END IF
        uxraylib.EndDrawing()
    WEND
    IF ses <> 0 THEN
        uxraylib.UnloadSound(ses)
    END IF
    uxraylib.CloseAudio()
    uxraylib.CloseWindow()
END MAIN
```

Sarsıntı, çizim koordinatına eklenen geçici ofsetten ibarettir: `sallanti` sıfırdan büyükken tüm öğeler `(-4..4)` aralığında rastgele kaydırılır; 0.25 saniyelik sayaç biter, ekran oturur. Ses dosyası opsiyoneldir: `LoadSound` bulunamayan dosyada `0` döner ve tüm ses çağrıları `IF ses <> 0` sigortasını geçer — oyun, ses klasörü olmayan makinede sessiz ama sağlam çalışır.

## 45.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `InitWindow(w, h, baslik)` | `uxraylib.InitWindow(960, 540, "...")` | oyun penceresini kurar; döngünün ön şartıdır |
| `SetTargetFPS(60)` | `uxraylib.SetTargetFPS(60)` | kare hızını kelepçeler; delta zamanla birlikte hedef-bağımsız oyun hızı verir |
| `WindowShouldClose()` | `WHILE uxraylib.WindowShouldClose() = 0` | döngü şartı; pencere kapanışı ya da ESC isteği 1 döndürür |
| `BeginDrawing/EndDrawing` | çizim bloğu sınırları | karenin çizim bölümünü açar/kapatır; aradaki her çizim çağrısı bu çifti ister |
| `ClearBackground` | `uxraylib.ClearBackground(12, 16, 28, 255)` | kareyi tek renkle siler; gece göğü tonu buradan gelir |
| `DrawRectangle/DrawCircle` | şekil çifti | kürek, top ve tuğlalar; renk dört ayrı argümandır (r, g, b, a) |
| `DrawText` | `uxraylib.DrawText(metin, x, y, boy, r, g, b, a)` | HUD satırları ve bitiş panoları; boyut piksel cinsindendir |
| `KeyDown(KEY_*)` | `uxraylib.KeyDown(uxraylib.KEY_LEFT)` | tuş **basılıyken** 1 verir; hareket tuşunun doğru fonksiyonu budur |
| `KEY_LEFT/KEY_RIGHT` | 263 / 262 sabitleri | tuş kodları; sabit tablosu 26.1.1'de durur |
| `RectCollision` | `uxraylib.RectCollision(ax, ay, aw, ah, bx, by, bw, bh) AS I32` | AABB kesişim testi; top-tuğla ve top-kürek çarpışması tek fonksiyondur |
| `FrameTime()` | `delta = uxraylib.FrameTime() AS F64` | son karenin süresi; tüm hızlar bununla çarpılır |
| `GetRandomValue(min, max)` | `uxraylib.GetRandomValue(-4, 4) AS I32` | sarsıntı ofsetleri; iki uç dâhildir |
| `InitAudio/LoadSound/PlaySound` | ses üçlüsü | vuruş sesi; bulunamayan dosya `0` döndürür ve kod sessizce sesi atlar |
| `UnloadSound/CloseAudio/CloseWindow` | kapanış üçlüsü | açılan her kaynak, açılışın ters sırada kapatılır |
| `uxfs.ReadAllText/WriteAllText` | `uxfs.ReadAllText(yol) AS STRING` | rekor dosyası; ilk çalışışta yokluğu `TRY/CATCH` ile yakalanır |
| `VAL` | `VAL(uxfs.ReadAllText(...))` | dosyadaki metni sayıya çevirir; boş metin 0 verir |

## 45.4 Derleme ve çalıştırma

```text
uxbasic bld kayakirici.uxb --build-x64-out bin
bin\program.exe
```

Ses isterseniz `assets\vurus.wav` koyun; koymazsanız oyun sessiz koşar. Oynanış deneyinde üç ayarı değiştirmeyi deneyin: kürek hızı (420), taban yatay hız (40) ve kombo tavanı (9) — her biri oyunun "hissini" farklı yönde değiştirir ve his değişikliğini tek karede görürsünüz. Rekor dosyasını silmek oyunu sıfırlar; dosyayı elle düzenlemek, bir sonraki açılışta o sayının yeni rekor olduğunu size kanıtlar — kalıcılık, kullanıcıyla olan sessiz sözleşmenizdir.

## 45.5 Sınırı zorlayan eklentiler

1. **Sprite katmanı:** kürek ve topu `LoadTexture + DrawSprite` ile görselleştirin; 26.1.3'teki sprite sayfası (`SpriteFrame`) ile iki karelik animasyon tek ifadeyle kurulur.
2. **Müzik akışı:** `LoadMusicStream + UpdateMusicStream` çiftini döngüye ekleyin; müzik akışının her karede beslenme zorunluluğu (26.1.4) bu eklentinin tek disiplinidir.
3. **2D kamera:** `BeginMode2D` ile oyun dünyasını kaydırın; ikinci bölüm (yeni seviye) yukarıdan girsin.
4. **Rekor tablosu:** tek rekoru `uxsqlite` tablosuyla 10 satırlık tabloya çevirin — `Prepare/Bind/Step` ritmi 25.2'de hazır bekliyor.

---

# Bölüm 46 — Paralel Atölye: İş Çalan Render

## 46.1 Proje kartı

Dördüncü proje dilin en özgün katmanına girer: eşzamanlılık. uXBasic'in görev modeli — `THREAD`/`PARALEL` bildirimleri, `SPAWN` ifadesi, `TASKGROUP` kümesi ve `ATOMIC` değişkenler — Bölüm 43'teki fraktal render'ı **çok çekirdekli** hâline getirir. Projenin adındaki "iş çalma" (work stealing) tekniğinin karşılığıdır: işçilere önceden satır dağıtmak yerine, tek bir atomik sayaç açarız ve her işçi bitirdiği an sıradaki satırı **kendisi kapar**. Hızlı işçi çok satır alır, yavaş işçi az alır; dengesiz yük, dengesizliğin kendisini dağıtan bir sayaca devredilir. Program ayrıca aynı görüntüyü seri hesaplar ve iki süreyi yan yana basar — ivme ölçümü, bu bölümün bilimsel düzlüğüdür.

| Konu | Değer |
|---|---|
| Amaç | lock-free iş çalan paralel fraktal render; seri/paralel ivme ölçümü |
| Kullanılan yüzey | PARALEL/SPAWN/TASK (8.1, 8.4), TASKGROUP (8.4), ATOMIC (8.6), uxsystem.CpuCount (15.1) |
| Kütüphane | `uxsystem` |
| Hedef | yerli EXE — görev modeli yerli hedefin yüzeyidir (Bölüm 34 hedef destek matrisi) |
| Dosyalar | `paralel.uxb` (kaynak) |
| Derleme | `uxbasic bld paralel.uxb --build-x64-out bin` |
| Zorluk | yüksek |

## 46.2 Tasarım

Paylaşılan durum iki adettir ve ikisi de bilinçli olarak sade seçilmiştir. Birincisi sonuç tuvali `tuval()`: her işçi **yalnız kendi kapattığı satıra** yazar; iki işçinin asla aynı hücreye yazmaması tasarım garantisi olduğu için tuval üzerinde kilit gerekmez. İkincisi iş sayacı `sira`: `DIM ATOMIC sira AS I64` bildirimi değişkene `LOAD/STORE/ADD/SUB/EXCHANGE/CAS` üye fonksiyonlarını bağlar (8.6). İş çalma döngüsü bu üyelerin üçlü anlaşmasıyla kurulur: işçi `LOAD` ile sıradaki satırı okur, `CAS(eski, eski+1)` ile yazmayı dener; `CAS` yalnız sayaç hâlâ `eski` değerini taşıyorsa 1 döndürür ve satırı kapatan tek işçi olur. Yarışı kaybeden işçi döngüye geri döner — başarısızlık, burada yeniden denemenin adıdır.

`PARALEL` bildirimi, `THREAD` ile aynı imza kuralını taşır (8.1): görev gövdesi bir bloktur ve `SPAWN Isci()` ifadesiyle doğar. Görevler `TASKGROUP`'a `g.ADD(...)` ile toplanır ve `g.JOINALL()` ile toplu beklenir — ana akış, tüm işçiler satır bulamayıp döngüden çıkana kadar orada durur.

Programın tamamı; önce matematik ve işçi:

```basic
INCLUDE "include/modules/uxsystem.uxmh"
CONST GEN AS I32 = 96
CONST YUK AS I32 = 48
CONST TAVAN AS I32 = 150
DIM tuval(GEN * YUK) AS I32
DIM ATOMIC sira AS I64 = 0
FUNCTION Kacis(cx AS F64, cy AS F64) AS I32
    DIM zx AS F64 = 0.0
    DIM zy AS F64 = 0.0
    DIM t AS F64 = 0.0
    DIM i AS I32 = 0
    WHILE i < TAVAN AND zx * zx + zy * zy <= 4.0
        t = zx * zx - zy * zy + cx
        zy = 2.0 * zx * zy + cy
        zx = t
        i = i + 1
    WEND
    RETURN i
END FUNCTION
PARALEL Isci()
    DIM satir AS I64 = 0
    DIM eski AS I64 = 0
    DIM c AS I32
    DIM px AS F64
    DIM py AS F64
    DO
        satir = -1
        eski = sira.LOAD()
        IF eski < YUK THEN
            IF sira.CAS(eski, eski + 1) = 1 THEN
                satir = eski
            END IF
        END IF
        IF satir = -1 THEN
            EXIT DO
        END IF
        py = -1.2 + 2.4 * satir / (YUK - 1)
        FOR c = 0 TO GEN - 1
            px = -2.1 + 2.8 * c / (GEN - 1)
            tuval(satir * GEN + c) = Kacis(px, py)
        NEXT c
    LOOP
END PARALEL
```

İşçi döngüsünün anatomisi dört adımdır: sayacı oku (`LOAD`), sahiplenmeyi dene (`CAS`), kazanamadıysan yeniden dene, satırı kapattıysan hesapla ve başa dön. Sayaç `YUK`'a ulaştığında `satir = -1` kalır ve `EXIT DO` işçiyi emekliye ayırır — işçinin çıkışı, "kalan iş yok" bilgisinin tek yazımıdır.

Seri karşılaştırma, görüntü ve program girişi:

```basic
SUB SeriHesapla()
    DIM r AS I32
    DIM c AS I32
    DIM px AS F64
    DIM py AS F64
    FOR r = 0 TO YUK - 1
        py = -1.2 + 2.4 * r / (YUK - 1)
        FOR c = 0 TO GEN - 1
            px = -2.1 + 2.8 * c / (GEN - 1)
            tuval(r * GEN + c) = Kacis(px, py)
        NEXT c
    NEXT r
END SUB
SUB IzgaraYaz()
    DIM r AS I32
    DIM c AS I32
    DIM i AS I32
    CLS
    FOR r = 0 TO YUK - 1
        FOR c = 0 TO GEN - 1
            i = tuval(r * GEN + c)
            SELECT CASE i
                CASE TAVAN
                    COLOR 15, 15
                    PRINT " ";
                CASE 30 TO TAVAN - 1
                    COLOR 15, 1
                    PRINT "#";
                CASE 15 TO 29
                    COLOR 11, 0
                    PRINT "+";
                CASE 6 TO 14
                    COLOR 3, 0
                    PRINT "*";
                CASE ELSE
                    COLOR 8, 0
                    PRINT ".";
            END SELECT
        NEXT c
        PRINT
    NEXT r
    COLOR 7, 0
END SUB
MAIN
    DIM isciSayisi AS I32
    DIM seriSure AS F64
    DIM parSure AS F64
    DIM bas AS F64
    DIM oran AS F64
    DIM i AS I32
    DIM g AS TASKGROUP
    isciSayisi = uxsystem.CpuCount()
    IF isciSayisi < 1 THEN
        isciSayisi = 1
    END IF
    IF isciSayisi > 16 THEN
        isciSayisi = 16
    END IF
    PRINT "isci sayisi: "; isciSayisi
    PRINT "seri render hesaplaniyor..."
    bas = TIMER("ms")
    SeriHesapla()
    seriSure = TIMER(bas, TIMER("ms"), "ms")
    sira.STORE(0)
    bas = TIMER("ms")
    FOR i = 1 TO isciSayisi
        g.ADD(SPAWN Isci())
    NEXT i
    g.JOINALL()
    parSure = TIMER(bas, TIMER("ms"), "ms")
    IzgaraYaz()
    PRINT "seri sure:   "; seriSure; " ms"
    PRINT "paralel sure: "; parSure; " ms"
    IF parSure > 0.0 THEN
        oran = seriSure / parSure
        PRINT "ivme: "; oran; "x ("; isciSayisi; " isci)"
    END IF
END MAIN
```

`sira.STORE(0)` satırı ikinci ölçümün sigortasıdır: seri tur sayacı kullanmamış olsa da, paralel turun sıfırdan başlaması tek bir yerden garantilenir — görev başlatmadan önceki tek hazırlık budur. İvme oranı, `TASKGROUP`'un `JOINALL`'ı döndürdüğü anda hesaplanır; işçiler o noktada bıraktıkları tuvalin sahibidirler ve `IzgaraYaz` tam görüntüyü okur.

## 46.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `PARALEL` | `PARALEL ad[(paramlar)] [AS tip]` gövde `END PARALEL` | paralel hedef bildirimi; gövdesi `SPAWN` ile doğan görevin işidir |
| `SPAWN` | `g.ADD(SPAWN Isci())` | görevi başlatıp `TASK` tutamacı döndürür; burada tutamaç doğrudan gruba teslim edilir |
| `TASKGROUP` | `DIM g AS TASKGROUP` | tutamaç kümesi; `.ADD` toplar, `.JOINALL` tümünü bekler |
| `ATOMIC` | `DIM ATOMIC sira AS I64` | değişkene atomik üye fonksiyonları bağlar; tek işlem güvenliği LOCK'suz sağlanır |
| `ATOMIC.LOAD` | `eski = sira.LOAD()` | sayacın anlık değerini okur; iş çalmanın ilk adımı |
| `ATOMIC.CAS` | `sira.CAS(eski, eski + 1) = 1` | karşılaştır-ve-değiştir; yalnız sayaç `eski` ise yazar ve 1 döndürür — satırın tek sahibini bu belirler |
| `ATOMIC.STORE` | `sira.STORE(0)` | sayacı sıfırlar; ikinci ölçümün başlangıç noktası |
| `LOCK` | (alternatif) `LOCK hedef ... END LOCK` | bölge kilidi; bu program onu gerektirmez çünkü yazma alanları ayrıktır — hangi aracın ne zaman yeterli olacağı, bölümün öğrettiği karardır |
| `uxsystem.CpuCount()` | `uxsystem.CpuCount() AS I32` | işçi sayısını donanımdan okur; 1-16 aralığına kırpılır |
| `TIMER` | `TIMER("ms")`, `TIMER(bas, son, "ms")` | iki ölçümün ortak kuralı; monotonik saat geri gitmez |
| `EXIT DO` | `EXIT DO` | işçinin emeklilik kapısı; koşulsuz döngünün tek çıkışı |

## 46.4 Derleme ve çalıştırma

```text
uxbasic bld paralel.uxb --build-x64-out bin
bin\program.exe
```

Dört çekirdekli bir makinede ivme 2.5x-3.5x bandına düşer; sekiz çekirdekte artış sürer ama doğrusallığını yitirir — fraktalın satırları eşit maliyetli değildir, kenar satırları iç satırlardan pahalıdır ve tam da bu dengesizlik, iş çalmanın statik dağıtıma karşı kazandığı yerdir. Deneyi iki kez tekrarlayın: `TAVAN`'ı 400'e çıkarın (maliyet artar, ivme iyileşir) ve işçi sayısını elle 1'e sabitleyin (ivme 1x'e yaklaşır) — eşzamanlılığın iki ucunu tek programda görmüş olursunuz.

## 46.5 Sınırı zorlayan eklentiler

1. **Bölüm 43 ile birleşme:** `IzgaraYaz`'ı Bölüm 43'ün gezginine nakledin; her tuşta paralel render koşsun — canlı fraktal gezgini artık çok çekirdeklidir.
2. **Yığın ölçekleme:** `PIPE Sayac() AS I32` bildirimiyle satır üreticisi yazın ve `|>` boru hattıyla işçiye bağlayın (D.7.1) — veri üretiminin ve tüketiminin ayrı görevlerde yaşadığı akış mimarisi.
3. **Sonuç taşıma:** `PARALEL Ozet() AS I64` bildirimiyle her işçinin kapattığı satır sayısını `t.RESULT` ile toplayın; iş dağılımının adalet raporunu basın.
4. **ATOMİK istatistik:** `DIM ATOMIC kaplanan AS I64` sayaç ekleyin; işçiler her satırda `kaplanan.ADD(1)` ile katkı bildirsin — ilerleme çubuğu, atomik sayacın okunmasından ibarettir.

---

# Bölüm 47 — Şifreli Kasa: Kripto Dosya Kasası

## 47.1 Proje kartı

Beşinci proje güvenliğin kitabıdır: parola korumalı, şifreli, bütünlük denetimli bir not kasası. `uxcrypto`, libsodium'un uXBasic yüzeyidir ve bu program kütüphanenin dört gücünü gerçek bir üründe birleştirir: Argon2id parola karması (giriş kapısı), güvenli rastgelelik (anahtar üretimi), anahtarlı simetrik şifre (içerik koruması) ve SHA-256 özeti (bütünlük bandı). Kasa dosyası üç kayıttan kurulur — parola karması, şifreli içerik, özet — ve her yazım üç kaydın birlikte yenilenmesidir. Program, yanlış parolada üç deneme hakkı verir, doğrulama düşerse veriyi hiç açmaz; şifre çözme ya da özet uyuşmazlığı anında güvenli çıkıştır. Kriptografide hata bedeli yüksek olduğu için bu bölüm, kitabın en katı dikkat kutularını taşır.

| Konu | Değer |
|---|---|
| Amaç | parola kapılı, şifreli, bütünlük denetimli not kasası |
| Kullanılan yüzey | uxcrypto (18), uxjson (17.1), uxfs.FileExists (15.2), uxdatetime (15.6), LIST (10.5), BINARY kanal (6.3-6.4) |
| Kütüphane | `uxcrypto`, `uxjson`, `uxfs`, `uxdatetime` |
| Hedef | yerli EXE |
| Dosyalar | `kasa.uxb` (kaynak), `kasa.uxb` kasası ve `kasa.anahtar` anahtar dosyası (program yazar) |
| Derleme | `uxbasic bld kasa.uxb --build-x64-out bin` |
| Zorluk | yüksek |

## 47.2 Tasarım

Üç tasarım kararı, bölümün tüm güvenlik mühendisliğidir ve üçü de kütüphanenin gerçek sözleşmelerine dayanır.

**Anahtar modeli.** Simetrik şifre tam 32 baytlık anahtar ister (`SecretboxEncrypt` sözleşmesi) ve dilin kripto yüzeyi paroladan anahtar türeten bir fonksiyon taşımaz; yalansızlık ilkesi gereği bunu gizlemek yerine, program **anahtar dosyası** modelini kurar: ilk çalışışta `RandomBlob(32)` ile 32 güvenli bayt üretilir, `kasa.anahtar` dosyasına yazılır ve sonraki tüm çalışışlarda oradan okunur. Parola ise **saklama** tarafındadır: `PasswordHash`'in Argon2id karması kasaya yazılır, `PasswordVerify` her girişte karşılaştırır. İki mekanizmanın görevi ayrıdır: anahtar veriyi çözer, parola kapıyı açar.

**Dosya düzeni.** Kasa üç **uzunluk önekli kayıttan** oluşur: `[8 bayt uzunluk][kayıt]` üç kez. BINARY kanalın `PUT/GET` yazımları 1 tabanlı konumla çalışır; `I64` uzunluk alanı 8 bayttır ve okuma tarafı aynı düzeni birebir çözer. Kayıtlar sırasıyla parola karması, şifreli içerik ve düz metnin SHA-256 özetidir.

**İki katmanlı bütünlük.** Şifre çözmenin kendisi zaten doğrulamalıdır: `SecretboxDecrypt` MAC doğrulaması düşerse `0` döndürür. Üstüne program, çözülen düz metnin özetini üçüncü kayıtla karşılaştırır — ikinci katman, şifre katmanının rapor etmediği bir bozulmayı da yakalar. İki denetim de düşerse program veriyi görüntülemez, çıkar.

Kodun tamamı; önce yardımcılar:

```basic
INCLUDE "include/modules/uxcrypto.uxmh"
INCLUDE "include/modules/uxjson.uxmh"
INCLUDE "include/modules/uxfs.uxmh"
INCLUDE "include/modules/uxdatetime.uxmh"
CONST KASA_DOSYA AS STRING = "kasa.uxb"
CONST ANAHTAR_DOSYA AS STRING = "kasa.anahtar"
CONST DENEME_HAKKI AS I32 = 3
DIM basliklar AS LIST = LIST_NEW()
DIM metinler AS LIST = LIST_NEW()
DIM zamanlar AS LIST = LIST_NEW()
DIM anahtar AS STRING = ""
FUNCTION Jkacis(s AS STRING) AS STRING
    DIM cikti AS STRING = ""
    DIM i AS I32
    DIM c AS STRING
    FOR i = 1 TO LEN(s)
        c = MID(s, i, 1)
        IF c = CHR(92) THEN
            cikti = cikti + CHR(92) + CHR(92)
        ELSEIF c = CHR(34) THEN
            cikti = cikti + CHR(92) + CHR(34)
        ELSEIF c = CHR(13) OR c = CHR(10) THEN
            cikti = cikti + " "
        ELSE
            cikti = cikti + c
        END IF
    NEXT i
    RETURN cikti
END FUNCTION
FUNCTION NotlarJson() AS STRING
    DIM s AS STRING = "{""notlar"":["
    DIM i AS I32
    FOR i = 0 TO LISTLEN(basliklar) - 1
        IF i > 0 THEN
            s = s + ","
        END IF
        s = s + "{""baslik"":""" + Jkacis(LISTGET(basliklar, i)) + """,""metin"":""" + Jkacis(LISTGET(metinler, i)) + """,""zaman"":""" + Jkacis(LISTGET(zamanlar, i)) + """}"
    NEXT i
    RETURN s + "]}"
END FUNCTION
```

`Jkacis` JSON kaçışçısıdır: ters eğik çizgi ve tırnağı çiftler, satır sonlarını boşluğa çevirir. Notlar bellekte üç paralel `LIST`'te yaşar; `NotlarJson` onları elle JSON'a diker. JSON'u elle kurmak, `uxjson`'un yüzeyinin yalnız **okuma ve yazma** (ayrıştırılmış dokümanı metne dökme) sunduğu gerçeğinin doğal sonucudur: ekleme, listenin eklenmesi ve dokümanın yeniden dokunmasıdır — kütüphane dokümanı okur, program dokümanı yazar.

Kanal ve kripto katmanı:

```basic
FUNCTION KayitYaz(pos AS I64, veri AS STRING) AS I64
    DIM n AS I64 = LEN(veri)
    PUT #1, pos, 8, n
    PUT #1, pos + 8, n, veri
    RETURN pos + 8 + n
END FUNCTION
FUNCTION KayitOku(pos AS I64) AS STRING
    DIM n AS I64 = 0
    DIM veri AS STRING
    GET #1, pos, 8, n
    IF n <= 0 THEN
        RETURN ""
    END IF
    GET #1, pos + 8, n, veri
    RETURN veri
END FUNCTION
SUB AnahtarHazirla()
    DIM blob AS U64
    DIM okunan AS STRING
    IF uxfs.FileExists(ANAHTAR_DOSYA) = 0 THEN
        blob = uxcrypto.RandomBlob(32)
        anahtar = PEEKS(uxcrypto.BlobData(blob), uxcrypto.BlobSize(blob))
        uxcrypto.BlobFree(blob)
        OPEN ANAHTAR_DOSYA FOR BINARY AS #1
        PUT #1, 1, 32, anahtar
        CLOSE #1
        PRINT "yeni anahtar dosyasi olusturuldu: "; ANAHTAR_DOSYA
    ELSE
        OPEN ANAHTAR_DOSYA FOR BINARY AS #1
        GET #1, 1, 32, okunan
        CLOSE #1
        anahtar = okunan
    END IF
END SUB
SUB KasayiYaz(hash AS STRING)
    DIM metin AS STRING
    DIM ozet AS STRING
    DIM sifre AS U64
    DIM veri AS STRING
    DIM pos AS I64
    metin = NotlarJson()
    ozet = uxcrypto.Sha256Hex(SADD(metin), LEN(metin))
    sifre = uxcrypto.SecretboxEncrypt(SADD(metin), LEN(metin), SADD(anahtar), 32)
    veri = PEEKS(uxcrypto.BlobData(sifre), uxcrypto.BlobSize(sifre))
    uxcrypto.BlobFree(sifre)
    OPEN KASA_DOSYA FOR BINARY AS #1
    pos = KayitYaz(1, hash)
    pos = KayitYaz(pos, veri)
    pos = KayitYaz(pos, ozet)
    CLOSE #1
END SUB
FUNCTION KasaYukle(hash AS STRING) AS I32
    DIM hashMetin AS STRING
    DIM sifreli AS STRING
    DIM ozet AS STRING
    DIM sb AS U64
    DIM metin AS STRING
    DIM hesap AS STRING
    DIM doc AS U64
    DIM dizi AS U64
    DIM oge AS U64
    DIM adet AS U64
    DIM i AS I32
    OPEN KASA_DOSYA FOR BINARY AS #1
    hashMetin = KayitOku(1)
    sifreli = KayitOku(9 + LEN(hashMetin))
    ozet = KayitOku(9 + LEN(hashMetin) + 8 + LEN(sifreli))
    CLOSE #1
    IF hashMetin <> hash THEN
        RETURN -1
    END IF
    sb = uxcrypto.SecretboxDecrypt(SADD(sifreli), LEN(sifreli), SADD(anahtar), 32)
    IF sb = 0 THEN
        RETURN -1
    END IF
    metin = PEEKS(uxcrypto.BlobData(sb), uxcrypto.BlobSize(sb))
    uxcrypto.BlobFree(sb)
    hesap = uxcrypto.Sha256Hex(SADD(metin), LEN(metin))
    IF hesap <> ozet THEN
        RETURN -2
    END IF
    doc = uxjson.Parse(metin)
    IF doc = 0 THEN
        RETURN -1
    END IF
    dizi = uxjson.ObjectGet(uxjson.Root(doc), "notlar")
    adet = uxjson.ArraySize(dizi)
    FOR i = 0 TO adet - 1
        oge = uxjson.ArrayGet(dizi, i)
        LISTADD(basliklar, uxjson.GetString(uxjson.ObjectGet(oge, "baslik")))
        LISTADD(metinler, uxjson.GetString(uxjson.ObjectGet(oge, "metin")))
        LISTADD(zamanlar, uxjson.GetString(uxjson.ObjectGet(oge, "zaman")))
    NEXT i
    uxjson.Free(doc)
    RETURN 0
END FUNCTION
```

`PEEKS` bu programın köprü fonksiyonudur: blob dünyasının (adres + boyut) ham baytlarını STRING dünyasına taşır; ters yönde `SADD(metin)` metnin sabitlenmiş veri adresini kripto fonksiyonlarına verir. İki dünyanın köprüsü iki yönde de aynı kuraldan geçer: adres işaretçidir, uzunluk `LEN`'dir. `BlobFree`'nin içeriği sıfırlayarak bırakması (18.3) burada sadece bir temizlik değil, tasarımın parçasıdır: düz metin ve şifreli veri, blob havuzunda kaldıkları süre boyunca kütüphanenin güvenli belleğinde yaşar.

Program girişi ve menü:

```basic
FUNCTION SakliHashOku() AS STRING
    DIM h AS STRING
    OPEN KASA_DOSYA FOR BINARY AS #1
    h = KayitOku(1)
    CLOSE #1
    RETURN h
END FUNCTION
MAIN
    DIM parola AS STRING
    DIM karma AS STRING
    DIM i AS I32
    DIM kabul AS I32 = 0
    DIM komut AS STRING
    DIM no AS I32
    DIM sonuc AS I32
    DIM yBaslik AS STRING
    DIM yMetin AS STRING
    uxcrypto.Initialize()
    AnahtarHazirla()
    IF uxfs.FileExists(KASA_DOSYA) = 1 THEN
        karma = SakliHashOku()
        FOR i = 1 TO DENEME_HAKKI
            INPUT "master parola: ", parola
            IF uxcrypto.PasswordVerify(karma, parola) = 1 THEN
                kabul = 1
                EXIT FOR
            END IF
            PRINT "yanlis parola; kalan hak: "; DENEME_HAKKI - i
        NEXT i
        IF kabul = 0 THEN
            PRINT "kasa kilitli kaldi; cikiliyor."
            END
        END IF
        sonuc = KasaYukle(karma)
        IF sonuc = -2 THEN
            PRINT "butunluk denetimi dustu (kod -2); guvenli cikis."
            END
        END IF
        IF sonuc <> 0 THEN
            PRINT "kasa acilamadi (kod: "; sonuc; "); guvenli cikis."
            END
        END IF
        PRINT "kasa acildi; "; LISTLEN(basliklar); " not yuklendi."
    ELSE
        INPUT "yeni kasa; master parola secin: ", parola
        WHILE LEN(parola) < 8
            INPUT "parola en az 8 karakter: ", parola
        WEND
        karma = uxcrypto.PasswordHash(parola)
        KasayiYaz(karma)
        PRINT "kasa olusturuldu: "; KASA_DOSYA
    END IF
    DO
        PRINT
        PRINT "komutlar: liste | ekle | oku | sil | cik"
        INPUT "kasa> ", komut
        SELECT CASE komut
            CASE "liste"
                FOR i = 0 TO LISTLEN(basliklar) - 1
                    PRINT i + 1; ". "; LISTGET(basliklar, i); "  ("; LISTGET(zamanlar, i); ")"
                NEXT i
                IF LISTLEN(basliklar) = 0 THEN
                    PRINT "kasa bos."
                END IF
            CASE "ekle"
                INPUT "baslik: ", yBaslik
                INPUT "metin : ", yMetin
                LISTADD(basliklar, yBaslik)
                LISTADD(metinler, yMetin)
                LISTADD(zamanlar, uxdatetime.FormatLocal(uxdatetime.UnixMillisecondsUtc()))
                KasayiYaz(karma)
                PRINT "not eklendi ve sifrelendi."
            CASE "oku"
                INPUT "not numarasi: ", no
                IF no < 1 OR no > LISTLEN(basliklar) THEN
                    PRINT "boyle bir not yok."
                ELSE
                    PRINT "baslik: "; LISTGET(basliklar, no - 1)
                    PRINT "zaman : "; LISTGET(zamanlar, no - 1)
                    PRINT "metin : "; LISTGET(metinler, no - 1)
                END IF
            CASE "sil"
                INPUT "silinecek not numarasi: ", no
                IF no >= 1 AND no <= LISTLEN(basliklar) THEN
                    LISTREMOVE(basliklar, no - 1)
                    LISTREMOVE(metinler, no - 1)
                    LISTREMOVE(zamanlar, no - 1)
                    KasayiYaz(karma)
                    PRINT "not silindi; kasa yeniden sifrelendi."
                ELSE
                    PRINT "boyle bir not yok."
                END IF
            CASE "cik"
                EXIT DO
            CASE ELSE
                PRINT "bilinmeyen komut."
        END SELECT
    LOOP
    PRINT "kasa kapandi."
END MAIN
```

Her yazım işlemi `KasayiYaz`'a akar: JSON dokunulur, özetlenir, şifrelenir, üç kayıt baştan yazılır. Kasa dosyası hiçbir an **yarım** bırakılmaz — tek kanal bloğu içinde üç kaydın yazılması, elektrik kesintisi senaryosunda bile dosyanın ya eski ya yeni hâlinde durmasını sağlar; "tutarlılık penceresi" tek `OPEN...CLOSE` aralığıdır.

**Dikkat:** anahtar dosyası, bu tasarımın bilinçli takasıdır. `kasa.anahtar` ve `kasa.uxb` aynı klasörde durur; ikisini birlikte taşırsanız kasayı da taşımış olursunuz. Üretim kullanımında anahtar dosyasının izinlerini kısıtlayın ve ikisini ayrı ortamlarda saklayın — parola kapıyı açar, anahtar veriyi çözer; iki sırrın ayrı yerde durması, modelin gereğidir.

**Dikkat:** `KayitYaz/KayitOku` düzeni `I64`'ün 8 baytlık makine yazımına dayanır; kasa dosyası `uxnn2` model dosyası kuralının aynısıdır — aynı makinede taşınır, mimariler arası garanti verilmez.

## 47.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `uxcrypto.Initialize()` | `uxcrypto.Initialize() AS I32` | kripto motorunu başlatır; idempotenttir ve açılışta çağrılması iyi alışkanlıktır |
| `uxcrypto.RandomBlob(32)` | `uxcrypto.RandomBlob(size AS U64) AS U64` | 32 güvenli bayt üretip blob handle'ı döndürür; anahtarın doğduğu tek yer |
| `BlobData/BlobSize/BlobFree` | `uxcrypto.BlobData(b) AS U64` | blob'un adresi/boyutu/bırakılması; `BlobFree` önce içeriği sıfırlar |
| `Sha256Hex` | `uxcrypto.Sha256Hex(ptr, size) AS STRING` | 64 karakterlik küçük-harf özet; üçüncü kaydın içeriği |
| `PasswordHash` | `uxcrypto.PasswordHash(s) AS STRING` | Argon2id, tuz içeren saklanabilir karma; birinci kaydın içeriği |
| `PasswordVerify` | `uxcrypto.PasswordVerify(karma, deneme) AS I32` | `1` doğru `0` yanlış; giriş kapısının tek yargıcı |
| `SecretboxEncrypt/Decrypt` | `uxcrypto.SecretboxEncrypt(msgPtr, msgSize, keyPtr, keySize) AS U64` | çıkış `[24 nonce][16 MAC][veri]`; anahtar tam 32 bayt; doğrulama düşerse `0` |
| `PEEKS/SADD` | `PEEKS(adres, uzun)`, `SADD(metin)` | bayt dünyası ile STRING dünyasının iki yönlü köprüsü |
| `uxjson.Parse/Root/ObjectGet/ArrayGet/ArraySize/GetString/Free` | okuma ailesi | kasadaki JSON'u not listesine döker; `ArrayGet` 0 tabanlıdır |
| `OPEN ... FOR BINARY` | `OPEN yol FOR BINARY AS #1` | konumlu okuma/yazma kanalı; `SEEK`'in serbest olduğu tek modlardan |
| `PUT/GET #1, konum, bayt, deger` | üç argümanlı yazım | uzunluk önekli kayıt düzeni; konum 1 tabanlıdır |
| `LIST_NEW/LISTADD/LISTGET/LISTREMOVE/LISTLEN` | çekirdek koleksiyon | üç paralel liste: başlık, metin, zaman |
| `uxdatetime.FormatLocal(UnixMillisecondsUtc())` | zaman çifti | notun damgası; duvar saati gösterim içindir (15.6) |
| `END` | `END` | programı anında bitirir; kilitli kalan kasada veriye dokunulmadan çıkılır |

## 47.4 Derleme ve çalıştırma

```text
uxbasic bld kasa.uxb --build-x64-out bin
bin\program.exe
```

İlk çalışış iki dosya üretir: `kasa.anahtar` ve `kasa.uxb`. Not ekleyip çıkın, programı kapatıp yeniden açın — parolanız sorulacak, notlarınız özet denetiminden geçerek yüklenecek. Güvenlik davranışını kendi gözünle sına: `kasa.uxb`'in bir baytını elle boz ve açmayı dene; `SecretboxDecrypt` MAC doğrulaması ya da SHA-256 karşılaştırması düşecek ve program veriyi göstermeden çıkacaktır — iki katmanlı bütünlük, sözünün arkasındadır. Parolayı üç kez yanlış yazmak kasayı kilitleyip programı bitirir; kasa dosyası yerinde durur, veri hiç açılmamıştır.

## 47.5 Sınırı zorlayan eklentiler

1. **Kayıt başına şifreleme:** her notu ayrı blob olarak şifreleyin ve `DICT` ile indeksleyin; tek notun okunması tüm kasayı çözmek yerine kendi kaydını çözer — ölçeklenen kasaya ilk adım.
2. **Kasa arşivi:** `uxcompress.CompressFile` ile eski kasaları `kasa-2026.uzb.zip`'e sıkıştırın; `uxarchive.EntryCount` ile arşiv envanterini yazdırın.
3. **Oturum günlüğü:** `uxlog` ile her açılış/ekle/sil işlemini damgalı satır olarak günlüğe yazın; kripto olayları günlükte **içerik** değil **olay** taşır — kuralı 15.7'den hatırlayın.
4. **Anahtar rotasyonu:** `RandomBlob(32)` ile yeni anahtar üretip tüm notları yeniden şifreleyen `/anahtar-yenile` komutu ekleyin; eski anahtar dosyasını `BlobFree` disipliniyle bırakın.

---

# Bölüm 48 — Canlı Gözlem Panosu: HTTP → JSON → SQLite

## 48.1 Proje kartı

Altıncı proje, modern istemci yazılımının omurgasını tek programda kurar: ağdan veri çek, biçimi çöz, kalıcı depoya yaz, sorgulayıp raporla. `uxhttp` (libcurl istemcisi), `uxjson` (yyjson çözümleyici), `uxsqlite` (SQLite bağlayıcısı) ve `uxlog` (damgalı günlük) dörtlüsü, Kısım 3'ün 25.3'ünde "veri akışı örüntüsü" olarak tanıtılan zincirin tam kuruluşudur; bu bölüm o örüntüyü **üretime taşıyan** parçalarla büyütür: yeniden deneme döngüsü, zaman damgalı kayıt, SQL toplama sorgusu ve üç handle'ın ters sırada kapatılan disiplinli yaşam döngüsü. Program, bir deponun GitHub göstergelerini (yıldız, çatal, açık iş) üç tur boyunca gözlemler, her turu `gozlem.db`'ye yazar ve sonunda tek SQL cümlesiyle özet raporu basar.

| Konu | Değer |
|---|---|
| Amaç | HTTP → JSON → SQLite veri hattı; yeniden deneme, günlük, SQL raporu |
| Kullanılan yüzey | uxhttp (25.1), uxjson (17.1), uxsqlite (25.2), uxdatetime (15.6), uxlog (15.7) |
| Kütüphane | `uxhttp`, `uxjson`, `uxsqlite`, `uxdatetime`, `uxlog` |
| Hedef | yerli EXE (ağ ve dosya sistemi açar) |
| Dosyalar | `pano.uxb` (kaynak), `gozlem.db` ve `pano.log` (program yazar) |
| Derleme | `uxbasic bld pano.uxb --build-x64-out bin` |
| Zorluk | orta-yüksek |

## 48.2 Tasarım

Zincirin dört halkası vardır ve her halkanın kendi hata dili konuşulur: ağ hataları libcurl dönüş kodu + hata metnidir (`Perform` sıfırdan farklıysa `ErrorText`), biçim hatası çözümleyicinin `0` handle'idir (`Parse` başarısızlıkta 0 döner), depo hatası SQLite dönüş kodudur (`SQLITE_OK`/`SQLITE_ROW`/`SQLITE_DONE`) ve tüm olaylar günlüğe `uxlog` damgasıyla düşer. Programın disiplini üç ilkeyle yazılmıştır:

**Yeniden deneme, ağın asıl müşterisidir.** Ağ çağrısı üç kez denenir; denemeler arası 1.5 saniye beklenir. Başarı şartı iki koşulludur: `Perform` sıfır (taşıma sorunsuz) **ve** `Status` 200 (sunucu onayladı) — taşımanın sağlam ama HTTP'nin hatalı olduğu durum, tek koşullu denetimde gözden kaçardı.

**Kayıt zamanla birlikte yaşar.** Her tur bir satır ekler: unix milisaniyesi ve üç gösterge. Deponun gücü tam burada belirir — beşinci turdan sonra rapor `SELECT` ile üretildiği için program ne kadar uzun koşarsa rapor o kadar değerli olur; kodda değişen tek şey veridir.

**Kapatma sırası açılışın aynadır.** Açılış günlük → veritabanı → (tur içinde) HTTP → JSON; kapanış JSON → HTTP → (sonda) veritabanı → günlük. Bu ters-sıra kuralı Kısım 3'ün 25.3'ünde üç handle'lı örüntünün disiplini olarak yazılmıştı; burada beş handle'a genişler ve aynı cümleyle yaşar.

Kodun tamamı:

```basic
INCLUDE "include/modules/uxhttp.uxmh"
INCLUDE "include/modules/uxjson.uxmh"
INCLUDE "include/modules/uxsqlite.uxmh"
INCLUDE "include/modules/uxdatetime.uxmh"
INCLUDE "include/modules/uxlog.uxmh"
CONST URL AS STRING = "https://api.github.com/repos/metedinler/uXBasic"
CONST TUR AS I32 = 3
CONST DB_DOSYA AS STRING = "gozlem.db"
MAIN
    DIM h AS U64
    DIM db AS U64
    DIM stmt AS U64
    DIM doc AS U64
    DIM logger AS U64
    DIM govde AS STRING
    DIM yildiz AS I64
    DIM dal AS I64
    DIM acik AS I64
    DIM ts AS I64
    DIM sayi AS I64
    DIM ortalama AS F64
    DIM deneme AS I32
    DIM tur AS I32
    DIM basarili AS I32
    logger = uxlog.Open("pano.log", 2, 1048576)
    db = uxsqlite.Open(DB_DOSYA)
    uxsqlite.Exec(db, "CREATE TABLE IF NOT EXISTS gozlem(ts INTEGER, yildiz INTEGER, dal INTEGER, acik INTEGER)")
    FOR tur = 1 TO TUR
        basarili = 0
        doc = 0
        h = uxhttp.Open()
        uxhttp.SetUrl(h, URL)
        uxhttp.SetMethod(h, "GET")
        uxhttp.SetTimeout(h, 10000)
        FOR deneme = 1 TO 3
            IF uxhttp.Perform(h) = 0 AND uxhttp.Status(h) = 200 THEN
                basarili = 1
                EXIT FOR
            END IF
            PRINT "deneme "; deneme; " basarisiz; durum: "; uxhttp.Status(h); "  "; uxhttp.ErrorText(h)
            IF deneme < 3 THEN
                uxdatetime.SleepMilliseconds(1500)
            END IF
        NEXT deneme
        IF basarili = 1 THEN
            govde = uxhttp.ResponseText(h)
            doc = uxjson.Parse(govde)
            IF doc <> 0 THEN
                yildiz = uxjson.GetI64(uxjson.PointerGet(doc, "/stargazers_count"))
                dal = uxjson.GetI64(uxjson.PointerGet(doc, "/forks_count"))
                acik = uxjson.GetI64(uxjson.PointerGet(doc, "/open_issues_count"))
                ts = uxdatetime.UnixMillisecondsUtc()
                stmt = uxsqlite.Prepare(db, "INSERT INTO gozlem(ts, yildiz, dal, acik) VALUES(?, ?, ?, ?)")
                uxsqlite.BindI64(stmt, 1, ts)
                uxsqlite.BindI64(stmt, 2, yildiz)
                uxsqlite.BindI64(stmt, 3, dal)
                uxsqlite.BindI64(stmt, 4, acik)
                uxsqlite.Step(stmt)
                uxsqlite.Finalize(stmt)
                uxlog.Info(logger, "gozlem yazildi: yildiz=" + STR(yildiz) + " dal=" + STR(dal))
                PRINT "gozlem "; tur; ": yildiz="; yildiz; " dal="; dal; " acik="; acik
                uxjson.Free(doc)
            ELSE
                uxlog.Error(logger, "json cozumleme basarisiz")
                PRINT "yanit JSON'a cevrilemedi."
            END IF
        ELSE
            uxlog.Error(logger, "http denemeleri tukendi")
        END IF
        uxhttp.Close(h)
        IF tur < TUR THEN
            uxdatetime.SleepMilliseconds(3000)
        END IF
    NEXT tur
    stmt = uxsqlite.Prepare(db, "SELECT COUNT(*), MIN(yildiz), MAX(yildiz), AVG(yildiz) FROM gozlem")
    IF uxsqlite.Step(stmt) = uxsqlite.SQLITE_ROW THEN
        sayi = uxsqlite.ColumnI64(stmt, 0)
        PRINT
        PRINT "=== rapor ==="
        PRINT "gozlem sayisi: "; sayi
        PRINT "yildiz min/max: "; uxsqlite.ColumnI64(stmt, 1); " / "; uxsqlite.ColumnI64(stmt, 2)
        ortalama = uxsqlite.ColumnF64(stmt, 3)
        PRINT "yildiz ortalamasi: "; ortalama
    END IF
    uxsqlite.Finalize(stmt)
    uxsqlite.Close(db)
    uxlog.Close(logger)
END MAIN
```

Kodun iki satırı, bölümün başvuru disiplinini özetler. `uxjson.PointerGet(doc, "/stargazers_count")` RFC 6901 JSON Pointer'dır: kök nesneden tek ifadeyle alana iner; `ObjectGet(Root(doc), ...)` zincirinin kısaltmasıdır ve üç alan için üç kez kullanılır. `Prepare → Bind → Step → Finalize` dörtlüsü ise kullanıcı verisinin SQL'e gömülmenin **tek doğru yolu**dur: değerler bağlanır, metne dizilmez; bu, hem tırnak kaçışı sorunlarını hem enjeksiyon riskini kökten kapatır (25.2).

## 48.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `uxhttp.Open/Close` | `h = uxhttp.Open() AS U64` | libcurl oturumu; her turda bir oturum açılır, tur sonunda kapatılır |
| `SetUrl/SetMethod/SetTimeout` | `uxhttp.SetTimeout(h, 10000) AS I32` | isteğin üç temel ayarı; zaman aşımı milisaniyedir |
| `Perform` | `uxhttp.Perform(h) AS I32` | isteği koşturur; `0` başarı, ötesi CURLcode'dur |
| `Status/ResponseText/ErrorText` | sonuç üçlüsü | HTTP kodu, yanıt gövdesi, hata metni; ikili içerik asla `ResponseText`'ten okunmaz |
| `uxjson.Parse/Free` | `doc = uxjson.Parse(govde) AS U64` | metni dokümana çözer; başarısızlık `0` + konumlu hata metni |
| `PointerGet` | `uxjson.PointerGet(doc, "/yol") AS U64` | RFC 6901 JSON Pointer; kökten tek adımda alana iner |
| `GetI64` | `uxjson.GetI64(v) AS I64` | tipli okuma; tip uyuşmazlığında çökmez, 0 döner |
| `uxsqlite.Open/Close` | `db = uxsqlite.Open(yol) AS U64` | `READWRITE|CREATE|FULLMUTEX` anlaşmasıyla dosya tabanlı bağlantı |
| `Exec` | `uxsqlite.Exec(db, sql) AS I32` | şemasız sonuç üreten SQL; `SQLITE_OK` başarı |
| `Prepare/BindI64/Step/Finalize` | bağlama dörtlüsü | parametreli INSERT; bağlama indeksleri 1 tabanlıdır |
| `ColumnI64/ColumnF64` | `uxsqlite.ColumnI64(stmt, col) AS I64` | sütun okuma; sütun indeksleri 0 tabanlıdır — asimetri bilinçlidir |
| `SQLITE_ROW` sabiti | `uxsqlite.SQLITE_ROW = 100` | okunacak satır var; rapor sorgusunun beklenti değeri |
| `uxlog.Open/Info/Error/Close` | `uxlog.Open(yol, 2, 1048576) AS U64` | INFO eşiğinden itibaren damgalı günlük; 1 MB'de rotasyon |
| `uxdatetime.UnixMillisecondsUtc/SleepMilliseconds` | zaman ikilisi | kayıt damgası ve bekleme; duvar saati damga içindir (15.6) |
| `STR` | `STR(yildiz)` | günlük satırını kurarken sayıyı metne çevirir |

## 48.4 Derleme ve çalıştırma

```text
uxbasic bld pano.uxb --build-x64-out bin
bin\program.exe
type pano.log
```

Program üç tur koşar; her tur arası 3 saniye bekler ve raporu basar. Ağ hattınızı sınamak isterseniz `URL` sabitini erişilemez bir adrese çevirin: üç denemenin düşüşünü, `ErrorText` metinlerini ve günlüğe yazılan `http denemeleri tukendi` kaydını görürsünüz — veri hattının en değerli testi, başarı hattı değil başarısızlık hattıdır. `gozlem.db` kalıcıdır: programı ertesi gün yeniden koşturduğunuzda rapor iki günün ortalamasını verir; zaman serisinin değeri, dosyanın kalıcılığından doğar.

## 48.5 Sınırı zorlayan eklentiler

1. **Zaman serisi penceresi:** rapora `WHERE ts > ?` filtresi ekleyin ve `BindI64` ile son 24 saatin damgasını bağlayın — `UnixMillisecondsUtc() - 86400000` ifadesi pencereyi tek satırda kurar.
2. **CSV ihracı:** `uxdataframe.OpenMemory + Exec + ToCSV` üçlüsüyle `gozlem` tablosunu `rapor.csv`'ye dökün; DuckDB hattı 22.1'de hazır bekliyor.
3. **Uyarı eşiği:** yıldız sayısı önceki turdan azalırsa `uxlog.Warning` basan karşılaştırma ekleyin; önceki değeri `SELECT MAX(ts)` ile okumak, tek satırlık bir sorgudur.
4. **Sohbet amaçlı API:** `uxhttp.SetMethod(h, "POST")` + `AddHeader` + `SetBody` üçlüsüyle kayıtları bir JSON API'ye iletin; POST gövde örüntüsü 25.1'in son cümlesidir.

---

# Bölüm 49 — Yerel Zekâ Konsolu: GGUF Sohbet Terminali

## 49.1 Proje kartı

Yedinci proje dilin en güncel kütüphanesini günlük bir araca dönüştürür: `uxllama`, llama.cpp'nin `llama-cli` aracını alt süreç olarak çalıştıran GGUF metin tamamlama köprüsüdür. Program onu dört katmanla **konsol sohbet uygulamasına** çevirir: `uxconfig` tabanlı ayar dosyası (model yolu, sıcaklık, yanıt uzunluğu), `uxmathcore` U8 tamponuyla çıktı yakalama, `LIST` tabanlı **çoklu tur bağlam penceresi** (model her istemde son altı konuşmayı hatırlar) ve `uxfs` tabanlı sohbet kaydı. Model dosyası bulunamadığında program çökmez: kütüphanenin `ModelExists`/`LastError`/`LastCommand` üçlüsü hatayı okunur bir teşhise çevirir — bu bölümün asıl dersi, harici bir motorla konuşan programın hata yollarını motorun kendisi kadar özenle yazmasıdır.

| Konu | Değer |
|---|---|
| Amaç | çoklu tur sohbet, ayar dosyası, çıktı tamponlama, sohbet kaydı, canlı parametre |
| Kullanılan yüzey | uxllama (23.7), uxmathcore U8 tamponu (20.2), uxconfig (15.5), uxfs (15.2), LIST (10.5) |
| Kütüphane | `uxllama`, `uxmathcore`, `uxconfig`, `uxfs` |
| Hedef | yerli EXE |
| Dosyalar | `zeka.uxb` (kaynak), `zeka.ini` (ayarlar), `sohbet.txt` (program yazar) |
| Derleme | `uxbasic bld zeka.uxb --build-x64-out bin` |
| Zorluk | orta-yüksek |

## 49.2 Tasarım

Üç katman sırayla kurulur. **Ayar katmanı:** `uxconfig.Open("zeka.ini")` dosyası yoksa ilk yazıda doğar; okuma fonksiyonları anahtar yoksa varsayılanı döndürdüğü için program, ayarı olmayan makinede varsayılanlarla koşar — yapılandırmanın boşluğu hata değil, varsayılandır (15.5).

**Tampon katmanı.** `Prompt(h, istem, outBuffer, outBytes)` çıktıyı **sizin** tamponunuza yazar; tampon ham bellek adresiyle temsil edilir. Program bunu `uxmathcore`'un U8 tamponuyla kurar: `UXMC_BufferCreate(UXMC_TYPE_U8(), 16384)` handle açar, `UXMC_BufferDataPtr` adresi verir, okuma `PEEKS(tp, n)` ile metne döner, kapanış `UXMC_BufferFree`'dir. Aynı tampon üç amaca hizmet eder: yanıt, hata metni (`LastError`) ve üretilen komut (`LastCommand`) — üç tanı fonksiyonu aynı tampon örüntüsünü kullanır (23.7).

**Bağlam katmanı.** Sohbet hafızası bir `LIST`'tir: her turda kullanıcı satırı ve model yanıtı listeye eklenir; yeni istem kurulurken yalnız **son altı** öğe (`PENCERE = 6`) isteme katılır. Bu, küçük bağlam pencereli yerel modellerin klasik dengelesidir: hafıza büyüdükçe istem büyür, istem büyüdükçe üretim yavaşlar; pencere kesimi, hafızayı sonsuz yerine **taze** tutar. `/sifirla` listeyi boşaltır, `/kaydet` tüm listeyi `sohbet.txt`'e döker.

Ayar dosyasının biçimi:

```text
[model]
yol=modellerim/sohbet.gguf
cli=llama-cli.exe
sicaklik=0.7
uzunluk=128
```

Kodun tamamı:

```basic
INCLUDE "include/modules/uxllama.uxmh"
INCLUDE "include/modules/uxmathcore.uxmh"
INCLUDE "include/modules/uxconfig.uxmh"
INCLUDE "include/modules/uxfs.uxmh"
CONST TAMPON_BOY AS I32 = 16384
CONST PENCERE AS I32 = 6
DIM gecmis AS LIST = LIST_NEW()
MAIN
    DIM cfg AS U64
    DIM model AS STRING
    DIM cliYolu AS STRING
    DIM sicaklik AS F64
    DIM uzunluk AS I32
    DIM h AS U64
    DIM tampon AS U64
    DIM tp AS U64
    DIM satir AS STRING
    DIM istem AS STRING
    DIM cevap AS STRING
    DIM dokuman AS STRING
    DIM rc AS I32
    DIM n AS I32
    DIM i AS I32
    DIM bas AS I32
    cfg = uxconfig.Open("zeka.ini")
    model = uxconfig.GetString(cfg, "model", "yol", "")
    cliYolu = uxconfig.GetString(cfg, "model", "cli", "llama-cli.exe")
    sicaklik = uxconfig.GetF64(cfg, "model", "sicaklik", 0.7)
    uzunluk = CLNG(uxconfig.GetI64(cfg, "model", "uzunluk", 128))
    uxconfig.Close(cfg)
    IF model = "" THEN
        PRINT "zeka.ini icinde [model] yol= ayari yok."
        END
    END IF
    h = uxllama.Create()
    IF h = 0 THEN
        PRINT "llama nesnesi olusmadi."
        END
    END IF
    uxllama.SetCliPath(h, cliYolu)
    uxllama.SetModelPath(h, model)
    uxllama.SetTemperature(h, sicaklik)
    uxllama.SetPredict(h, uzunluk)
    IF uxllama.ModelExists(h) = 0 THEN
        PRINT "model ya da llama-cli bulunamadi: "; model
        tampon = UXMC_BufferCreate(UXMC_TYPE_U8(), TAMPON_BOY)
        tp = UXMC_BufferDataPtr(tampon)
        n = uxllama.LastCommand(h, tp, TAMPON_BOY)
        IF n > 0 THEN
            PRINT "uretilen komut: "; PEEKS(tp, n)
        END IF
        UXMC_BufferFree(tampon)
        uxllama.Free(h)
        END
    END IF
    PRINT "yerel zeka konsolu hazir: "; model
    PRINT "komutlar: /sicaklik 0.9 | /uzunluk 256 | /sifirla | /kaydet | /cik"
    tampon = UXMC_BufferCreate(UXMC_TYPE_U8(), TAMPON_BOY)
    tp = UXMC_BufferDataPtr(tampon)
    DO
        PRINT
        INPUT "sen> ", satir
        IF satir = "/cik" THEN
            EXIT DO
        ELSEIF satir = "/sifirla" THEN
            LISTCLEAR(gecmis)
            PRINT "sohbet hafizasi temizlendi."
        ELSEIF satir = "/kaydet" THEN
            dokuman = ""
            FOR i = 0 TO LISTLEN(gecmis) - 1
                dokuman = dokuman + LISTGET(gecmis, i) + CHR(13) + CHR(10)
            NEXT i
            uxfs.WriteAllText("sohbet.txt", dokuman)
            PRINT "sohbet.txt yazildi."
        ELSEIF LEFT(satir, 10) = "/sicaklik " THEN
            sicaklik = VAL(MID(satir, 11))
            uxllama.SetTemperature(h, sicaklik)
            PRINT "sicaklik: "; sicaklik
        ELSEIF LEFT(satir, 9) = "/uzunluk " THEN
            uzunluk = CLNG(VAL(MID(satir, 10)))
            uxllama.SetPredict(h, uzunluk)
            PRINT "yanit uzunlugu: "; uzunluk
        ELSE
            bas = LISTLEN(gecmis) - PENCERE
            IF bas < 0 THEN
                bas = 0
            END IF
            istem = ""
            FOR i = bas TO LISTLEN(gecmis) - 1
                istem = istem + LISTGET(gecmis, i) + CHR(10)
            NEXT i
            istem = istem + "sen: " + satir + CHR(10) + "asistan:"
            rc = uxllama.Prompt(h, istem, tp, TAMPON_BOY)
            IF rc > 0 THEN
                cevap = PEEKS(tp, rc)
                LISTADD(gecmis, "sen: " + satir)
                LISTADD(gecmis, "asistan: " + cevap)
                PRINT
                PRINT cevap
            ELSE
                n = uxllama.LastError(h, tp, TAMPON_BOY)
                IF n > 0 THEN
                    PRINT "hata: "; PEEKS(tp, n)
                ELSE
                    PRINT "istem gonderilemedi (Prompt = 0)."
                END IF
            END IF
        END IF
    LOOP
    UXMC_BufferFree(tampon)
    uxllama.Free(h)
    PRINT "gorusuruz."
END MAIN
```

İstem kurma döngüsü, bölümün kalbidir: pencere başlangıcı `LISTLEN(gecmis) - PENCERE` ile hesaplanır, negatifse sıfıra kırpılır ve liste pencereden bugüne `CHR(10)` satır sonlarıyla tek metne diker. İstem `sen: ... asistan:` kalıbıyla kapanır — modelin yanıtı tam da bu kalıbın devamıdır; metin tamamlama modeliyle sohbet etmek, konuşma sırasını **doğru biçimde yazmak** demektir.

**Dikkat:** `uxllama` sarmalayıcısında `Prompt` ve `PromptFile` fonksiyonlarının parametre adları, fonksiyon adlarıyla aynıdır; AST yorumlayıcısı bu adları işlev olarak görür ve çağrı `CALL(DLL) STRPTR requires string argument` hatası verebilir. Bu program bu yüzden MIR ve x64 motorlarıyla koşturulur: `uxbasic run zeka.uxb --interpreter-backend MIR` ya da yerli `bld`. Bu, kütüphane köprüleriyle çalışırken motorun seçilmesinin neden bazen zorunlu olduğunun canlı örneğidir — motor seçimi, Kısım 4'ün 34. bölümünün pratik kararıdır.

## 49.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu programda ne yapar |
|---|---|---|
| `uxllama.Create/Free` | `h = uxllama.Create() AS U64` | sohbet nesnesi; varsayılan profille doğar, ayarlayıcılarla kişiselleşir |
| `SetCliPath/SetModelPath` | `uxllama.SetModelPath(h, yol) AS I32` | alt sürecin iki ön koşulu; `ModelExists` bu ikisini denetler |
| `SetTemperature/SetPredict` | `uxllama.SetTemperature(h, 0.9) AS I32` | üretim parametreleri; aralık dışı değer kırpılır, `/sicaklik` ve `/uzunluk` komutları canlı bağlanır |
| `ModelExists` | `uxllama.ModelExists(h) AS I32` | model ve cli varlık denetimi; 0 ise program teşhisle çıkar |
| `Prompt` | `uxllama.Prompt(h, istem, tampon, boy) AS I32` | engelleyici çıkarım; dönüş yakalanan bayt sayısı, 0 hatadır |
| `LastError/LastCommand` | `uxllama.LastError(h, tp, boy) AS I32` | aynı tampon örüntüsüyle hata metni / komut satırı döker |
| `UXMC_BufferCreate(UXMC_TYPE_U8(), n)` | `UXMC_BufferCreate(...) AS U64` | 16384 baytlık ham tampon; çıktı yakalamanın ev sahibi |
| `UXMC_BufferDataPtr/BufferFree` | `tp = UXMC_BufferDataPtr(tampon) AS U64` | adres verir / tamponu bırakır; açan kapatır kuralı |
| `PEEKS` | `PEEKS(tp, n) AS STRING` | tampondan n baytı metne okur; yanıt, hata ve komut aynı köprüyle taşınır |
| `uxconfig.Open/GetString/GetF64/GetI64/Close` | ayar ailesi | `zeka.ini` okuması; eksik anahtar varsayılanla döner, dosya ilk yazıda doğar |
| `uxfs.WriteAllText` | `uxfs.WriteAllText("sohbet.txt", d) AS I32` | sohbet kaydının diskteki hedefi |
| `LIST_NEW/LISTADD/LISTGET/LISTCLEAR/LISTLEN` | çekirdek koleksiyon | bağlam penceresi ve sohbet kaydının bellek hâli |
| `CLNG` | `CLNG(x)` | çift'e yuvarla kuralıyla I32'ye çevirir; config'den gelen I64'ü ayarlayıcıya hazırlar |
| `LEFT/MID/VAL` | metin üçlüsü | `/komut deger` biçimini çözer; `MID` 1 tabanlıdır |

## 49.4 Derleme ve çalıştırma

```text
uxbasic bld zeka.uxb --build-x64-out bin
bin\program.exe
```

İlk çalışışta `zeka.ini` yoksa program "yol= ayari yok" der ve biter — ayar dosyasını bölüm başındaki biçimle oluşturun, GGUF modelinizi ve `llama-cli`'yi yollarına koyun. Model bulunduğunda konsol `sen>` istemiyle açılır; `/sicaklik 0.3` üretimi tutarlı, `/sicaklik 1.1` yaratıcı yapar — sıcaklık, modelin kelime dağılımının keskinliğidir ve canlı değişebilir. Sohbet 12 öğeyi geçtiğinde istem yalnız son altısını taşır: `/kaydet` ile tümünü diske alıp `/sifirla` ile hafızayı boşaltmak, uzun oturumların temiz desensidir.

## 49.5 Sınırı zorlayan eklentiler

1. **Profil komutu:** `/profil dusuk` ile `uxllama.LowMemoryProfile(h, 1)` çağırın; `PROFILE_TINY/LOW/NORMAL` üçlüsü (23.7) düşük donanımda oturum açmanın hazır tuşlarıdır.
2. **Sistem istemi:** `zeka.ini`'ye `sistem=` anahtarı ekleyin ve istemin başına katın — modelin kimliğini ayar dosyasından yönetmek, kodu değiştirmeden kişilik değiştirmektir.
3. **Rol etiketleri:** pencereyi `"sen:"/"asistan:"` sabitleri yerine ayarlanabilir etiketlerle kurun; bazı modeller `Kullanıcı/Asistan` kalıbını daha iyi tanır.
4. **Çoklu oturum:** `uxuuid.NewUuid()` ile oturum kimliği üretip `sohbet-<kimlik>.txt`'e kaydedin; `uxfs.EnumOpen/EnumNext` ile eski oturumları listeleyen `/oturumlar` komutu ekleyin.

---

# Bölüm 50 — Hibrit Web Panosu: Tek Kaynaktan Beş Hedefe

## 50.1 Proje kartı

Sekizinci ve son proje, kitabın tamamının vitrinidir: **tek bir kaynak ağacından beş hedef** (x64, JS, WAT, WASM, tarayıcı) çıkarır. Proje iki dosyalık bir pakettir: `pano.uxb`, %%PP B ön işlemci kümesiyle manifest tanımlayan, tarayıcı host çağrılarıyla (ekran, kutu, metin) canvas panosu çizen ve `%%EXPORT_BASIC` ile fonksiyonlarını sayfanın kendi JavaScript'ine ihraç eden ana programdır; `skor.uxm`, MAIN'siz saf fonksiyon modülüdür ve ayrı olarak WAT/WASM'a derlenir. Aynı pano `bld` ile yerli EXE olarak da koşar — konsol çıktısı yerli tarafta, canvas yüzeyi tarayıcıdadır ve iki dünya aynı kaynak cümlelerden doğar. Bölüm 4'ün "beş kapı, altı motor" mimarisi, burada gerçek bir ürüne bürünür.

| Konu | Değer |
|---|---|
| Amaç | %%PP B manifest + tarayıcı host çağrıları + ihraç edilen fonksiyonlar + saf WASM modülü |
| Kullanılan yüzey | %%PP B kümesi (39.2), tarayıcı paketi (39.3), host CALL yüzeyi, WAT/WASM hattı (Bölüm 38) |
| Kütüphane | yok — hedef yüzeyleri |
| Hedef | tarayıcı paketi (JS+HTML) ve WAT/WASM; ayrıca x64 EXE |
| Dosyalar | `pano.uxb`, `skor.uxm` (kaynaklar); `web/` klasörü (üretim) |
| Derleme | `uxbasic jsw pano.uxb --emit-browser` + `uxbasic wat skor.uxm --wat-out web\skor.wat` |
| Zorluk | yüksek |

## 50.2 Tasarım

Paketin mimarisi iki soruya cevaptır: **hangi kod nerede yaşar** ve **iki dünya nasıl el sıkışır**.

İlk dosya `pano.uxb` üç katman taşır. Manifest katmanı (`%%PP B` yönergeleri) paketin kimliğini kurar: ad, sürüm, yetenek ve ihraç sözleşmesi. HTML/JS katmanı (`%%HTML_BEGIN/%%HTML_END`, `%%JS_BEGIN/%%JS_END` blokları) sayfanın gövdesine başlık ve konsola bir yükleme izi yazar. BASIC katmanı skor fonksiyonlarını ve `MAIN`'i taşır; `MAIN` içindeki `CALL SCREEN(...)`, `CALL FILLRECT(...)`, `CALL TEXT(...)` çağrıları tarayıcı host yüzeyinin canvas emirleridir — Kısım 4'ün 39. bölümünde yükleme sırasını okuduğunuz paketin görsel yarısı budur.

İkinci dosya `skor.uxm` bilinçli olarak **MAIN'sizdir**: yalnız saf fonksiyon tanımlar. Bu, WASM hedefinin doğal besinidir — MIR doğrulanır, WAT'a iner, `wat2wasm` ikiliye çevirir ve tarayıcı `WebAssembly.instantiate` ile yükler (39.3'ün dördüncü adımı). Panonun sayısal çekirdeği (kargo skor formülü) burada yaşar; JS dünyasındaki pano, aynı formülün BASIC'ini kendi fonksiyonlarından çağırır — tek matematik, iki dünya.

`pano.uxb` dosyasının tamamı:

```basic
%%PP B
%%TARGET WEB
%%BUNDLE_NAME kargo-panosu
%%BUNDLE_VERSION 1.0.0
%%AUTHOR metedinler
%%CAPABILITY console ON
%%EXPORT_BASIC TeslimSkoru AS "I32(I32,I32)"
%%EXPORT_BASIC GecikmeCezasi AS "I32(I32)"
%%HTML_BEGIN
<h1>uXBasic Kargo Panosu</h1>
%%HTML_END
%%JS_BEGIN
console.log("pano yukleniyor");
%%JS_END
FUNCTION TeslimSkoru(teslim AS I32, gecikme AS I32) AS I32
    RETURN teslim * 10 - gecikme * 3
END FUNCTION
FUNCTION GecikmeCezasi(gecikme AS I32) AS I32
    RETURN gecikme * 3
END FUNCTION
MAIN
    DIM teslim AS I32 = 18
    DIM gecikme AS I32 = 4
    DIM hasar AS I32 = 2
    DIM toplam AS I32
    toplam = TeslimSkoru(teslim, gecikme) - GecikmeCezasi(hasar)
    CALL SCREEN(960, 540)
    CLS
    CALL FILLRECT(24, 24, 912, 72)
    CALL TEXT(48, 68, "uXBasic Kargo Operasyon Panosu")
    CALL FILLRECT(24, 120, 280, 160)
    CALL FILLRECT(340, 120, 280, 160)
    CALL FILLRECT(656, 120, 280, 160)
    CALL TEXT(48, 168, "Teslim: " + STR(teslim))
    CALL TEXT(364, 168, "Gecikme: " + STR(gecikme))
    CALL TEXT(680, 168, "Hasar: " + STR(hasar))
    CALL FILLRECT(24, 320, 912, 160)
    CALL TEXT(48, 360, "Toplam skor: " + STR(toplam))
    CALL TEXT(48, 400, "Teslim puanini degistirmek icin sayfanin konsolunu kullanin:")
    CALL TEXT(48, 430, "uxb.exports.TeslimSkoru(20, 2)")
    PRINT "PANO_HAZIR"
END MAIN
```

`skor.uxm` dosyasının tamamı:

```basic
FUNCTION KargoSkoru(teslim AS I32, gecikme AS I32) AS I32
    RETURN teslim * 10 - gecikme * 3
END FUNCTION
FUNCTION CezaKatsayisi(dal AS I32) AS I32
    IF dal > 50 THEN
        RETURN 5
    END IF
    RETURN 3
END FUNCTION
```

## 50.3 Kullanılan yüzey

| Üye | Sözdizimi | Bu pakette ne yapar |
|---|---|---|
| `%%PP B` | ilk satır | B kümesi ön işlemcisini seçer; web manifest yüzeyinin kapısı |
| `%%TARGET WEB` | `%%TARGET WEB` | paketin hedefini bildirir; üretilen manifest'ta `target` alanını besler |
| `%%BUNDLE_NAME/VERSION` | `%%BUNDLE_NAME kargo-panosu` | paket kimliği; manifest `bundle.name/version` alanlarına iner |
| `%%CAPABILITY console ON` | `%%CAPABILITY ad ON/OFF` | konsol yeteneğini açar; `capabilities.console` kaydı üretilir |
| `%%EXPORT_BASIC` | `%%EXPORT_BASIC Fn AS "I32(I32,I32)"` | BASIC fonksiyonunu `uxb.exports`'a yazar; sayfanın kendi JS'i `uxb.exports.TeslimSkoru(20, 2)` ile çağırır |
| `%%HTML_BEGIN/END` | HTML bloğu | gövdeye `<h1>` yazar; blok hedefi HEAD/BODY bölümüne yerleşir |
| `%%JS_BEGIN/END` | JS bloğu | satır içi script; yükleme sırasının beşinci adımında koşar |
| `CALL SCREEN(w, h)` | `CALL SCREEN(960, 540)` | tarayıcı host yüzeyinin canvas'ını kurar |
| `CALL FILLRECT/CALL TEXT` | host çizim emirleri | kutu ve metin çizer; hibrit panonun görsel sözcükleri |
| `CLS` | `CLS` | host'un `CLS` emri; canvas temizleme |
| `STR` | `STR(toplam)` | sayıyı metne çevirip `CALL TEXT`'e hazırlar; tek-kaynak biçim kuralı geçerlidir |
| `FUNCTION` (MAIN'siz modül) | `skor.uxm` | saf fonksiyon dosyası; WAT/WASM hattının girdisi |
| `--emit-browser` | derleme anahtarı | HTML + program JS + runtime dosyaları + manifest üretir |
| `--wat-out` / `--emit-wasm` | WAT/WASM anahtarları | saf modülü metin/ikili WebAssembly'e indirir; ikili için `wat2wasm` zorunludur |

## 50.4 Derleme ve çalıştırma

```text
uxbasic jsw pano.uxb --emit-browser
uxbasic wat skor.uxm --wat-out web\skor.wat
uxbasic jsw skor.uxm --emit-wasm
uxbasic bld pano.uxb --build-x64-out bin
```

İlk komut tarayıcı paketini üretir: `index.html`, program JS'i ve runtime dosyaları — paketi taşırken klasör yapısını birlikte taşıyın (39.4'ün kuralı). İkinci komut saf modülü WAT metnine indirir; üçüncüsü ikili WASM ister ve `wat2wasm`'i arar — araç PATH'te ya da `--wat2wasm` ile gösterilir. Dördüncü komut aynı panoyu yerli EXE yapar; `PRINT "PANO_HAZIR"` yerli tarafta konsola düşer, tarayıcıda `<pre id="uxb-console">` elemanına — iki hedef, iki sunum, tek kaynak. Tarayıcıda sayfayı açın, geliştirici konsolunda `uxb.exports.TeslimSkoru(20, 2)` yazın: BASIC fonksiyonunuz JS dünyasından yanıtlar — `%%EXPORT_BASIC` sözleşmesinin canlı kanıtı.

## 50.5 Sınırı zorlayan eklentiler

1. **HOST_IMPORT hattı:** `%%HOST_IMPORT env.print_i32 AS host_print SIG "I32(I32)"` ekleyip WASM modülünün host'a çağrı yapmasını sağlayın; `ux.host_call4` import yolu 38. bölümde belgelenmiştir.
2. **Girdi:** `CALL KEYDOWN(256)`/`CALL MOUSEX` host yüzeyiyle panoya etkileşim ekleyin; tarayıcı girdi köprüsü `ux_input.js`'te yaşar.
3. **Rota ve API:** `%%ROUTE` ve `%%API_ENDPOINT` yönergeleriyle panoya sunucu tarafı yolları bildirin; manifest'in `routes/apiEndpoints` bölümleri bunları taşır.
4. **Yayınlama:** `--manifest-out web\manifest.json` çıktısını sürüm arşivinizde tutun; paketin kimliği, sürümü ve yetenekleri tek JSON'da — dağıtımın imzası budur.

---

# Kısım 5'i kapatırken

Sekiz proje, sekiz farklı sorunun cevabıydı ve hepsi aynı kitabın sayfalarından beslendi. Bölüm 43 hiçbir kütüphane olmadan resim dosyası üretti; 44 yapay zekâyı eğitti ve karar sınırını gözünüzün önüne serdi; 45 arcade hissini delta zamanla modernleştirdi; 46 eşzamanlılığı kilitlenmesiz iş çalma ile dengeli dağıttı; 47 kriptografiyi bir dosya kurasına dönüştürdü; 48 ağ, biçim ve depoyu tek hatta dizdi; 49 harici bir model motorunu hatayolları sağlam bir konsol aracına çevirdi; 50 tek kaynak ağacından beş hedef çıkardı. Bu sekiz programın toplam satırı, bu kitabın dört başvuru cildinin tek sayfasında özetlenebilirdi — ama çalıştırılabilirdiği ve söylediklerinin kanıtlanabildiği için değerlidir; kod, başvurunun sınavıdır.

Bu kısım aynı zamanda kitabın dengesini kurar: **Kısım 6** sorun giderme rehberidir — Kısım 4'ün çıkış kodları, tanı katmanları ve günlük dosyaları, orada soruşturma yönteminin araçlarına dönüşür; bir projenin derlemesi durduğunda ilk bakacağınız yer o bölüm olacak. **Ekler** ise tamamlayıcı başvuru tablolarını taşır: anahtar kelime özeti, kütüphane kataloğu, CLI kaydı ve terminoloji sözlüğü. Kısım 5'in size bıraktığı alışkanlık tek cümledir: uXBasic'te bir fikri çalıştırmak için dilin sınırlarını öğrenmeniz gerekmez; kütüphanelerin el sıkışmasını, hata yollarının dürüstlüğünü ve her hedefin sözleşmesini bilmek yeterlidir — gerisi, burada gördüğünüz gibi, sabırla satır satır kurulur.

---
