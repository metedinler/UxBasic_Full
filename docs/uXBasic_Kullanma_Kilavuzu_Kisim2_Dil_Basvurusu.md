# uXBasic Kullanma Kılavuzu

## Kısım 2 — Dil Başvurusu

(Bu belge, docx sürümünün yapısal .md karşılığıdır.)


## İçindekiler (Bu Cilt)

- [Bölüm 1 — Dilin Yazım Kuralları ve Program Yapısı](#bölüm-1--dilin-yazım-kuralları-ve-program-yapısı)
- [Bölüm 2 — Veri Tipleri](#bölüm-2--veri-tipleri)
- [Bölüm 3 — İşleçler](#bölüm-3--işleçler)
- [Bölüm 4 — Komutlar I: Bildirimler](#bölüm-4--komutlar-i-bildirimler)
- [Bölüm 5 — Komutlar II: Akış Denetimi](#bölüm-5--komutlar-ii-akış-denetimi)
- [Bölüm 6 — Komutlar III: Konsol, Dosya ve Süreç](#bölüm-6--komutlar-iii-konsol-dosya-ve-süreç)
- [Bölüm 7 — Komutlar IV: Bellek ve Makine Dünyası](#bölüm-7--komutlar-iv-bellek-ve-makine-dünyası)
- [Bölüm 8 — Komutlar V: Eşzamanlılık](#bölüm-8--komutlar-v-eşzamanlılık)
- [Bölüm 9 — Yerleşik Fonksiyonlar](#bölüm-9--yerleşik-fonksiyonlar)
- [Bölüm 10 — Veri Yapıları](#bölüm-10--veri-yapıları)
- [Bölüm 11 — Nesne Yönelimli Programlama ve Kütüphane Tipleri](#bölüm-11--nesne-yönelimli-programlama-ve-kütüphane-tipleri)
- [Bölüm 12 — Ön İşlemci: Kaynağı Yazan Dil](#bölüm-12--ön-işlemci-kaynağı-yazan-dil)
- [Bölüm 13 — Standart Kütüphaneler (libsx)](#bölüm-13--standart-kütüphaneler-libsx)

---

# Bölüm 1 — Dilin Yazım Kuralları ve Program Yapısı

uXBasic, tek kaynaktan birden çok hedefe çevrilen bir BASIC'tir: aynı program AST yorumlayıcıda, MIR yorumlayıcıda, x64 yerel koda, JavaScript'e ve WebAssembly'ye derlenir. Bu çoklu hedef fikri dilin her kuralını şekillendirir: bir yazım biçimi yalnızca bir motor üzerinde değil, beşinde de aynı anlama gelmek zorundadır. Bu yüzden uXBasic eski BASIC'lerin serbestliğinden bilinçli olarak vazgeçmiştir; satır numaraları, değişken sonekleri (%$, !&) ve örtük tip dönüştirmeleri yerine açık yazım vardır. Kural budur: **tek anlam, çok hedef**. Bir program derlendiğinde ne yapıyorsa, beş hedefin her birinde de aynısını yapar.

Bu bölümde dilin yazım katmanını kuracağız: dosya türleri, program iskeleti, satır ve ayraç kuralları, yorumlar, adlar, sabitler ve harf aralığıyla varsayılan tip seçimi. Sonraki bölümler bu temel üzerine kurulur; komutlar (Bölüm 4-8), yerleşik fonksiyonlar (Bölüm 9), veri yapıları (Bölüm 10) ve kütüphaneler (Bölüm 13) sırayla işlenir.

## 1.1 Dosya Türleri ve Program İskeleti

Kaynak dosyalar `.bas` uzantılıdır; INCLUDE ile eklenen başlık dosyaları `.uxb`, `.uxbh`, `.bi` veya `.inc` uzantısı alabilir. Bir uXBasic programının iskeleti üç katmandan oluşur: en üstte kütüphane başlıkları (INCLUDE satırları), onların altında tip, sınıf ve rutin bildirimleri, en altta `MAIN ... END MAIN` program gövdesi. MAIN yalnızca bir kez yazılabilir, iç içe giremez ve ad alanı ya da modül içinde bulunamaz; birden çok MAIN derleme hatasıdır. Programın çalışması MAIN bloğundan başlar; MAIN dışındaki rutinler yalnız çağrıldıklarında çalışır.

```basic
INCLUDE "include/modules/uxsystem.uxmh"
CONST Genislik AS I32 = 80
FUNCTION Kare(ByVal n AS I32) AS I32
    RETURN n * n
END FUNCTION
MAIN
    PRINT "Kare(9) = "; Kare(9)
    PRINT "Ekran genisligi: "; Genislik
END MAIN
```

Rutin gövdeleri `SUB ... END SUB` ve `FUNCTION ... END FUNCTION` bloklarıdır. FUNCTION'ın dönüş tipi zorunludur ve başlıkta `AS` ile bildirilir; fonksiyon içinde `RETURN ifade` değeri döndürür. Rutin adları en üst düzeyde anahtar kelime ya da yerleşik fonksiyon adı olamaz; buna karşılık NAMESPACE veya MODULE içinde ad seçimi serbesttir, çünkü ad nitelenmiş olarak kullanılır.

**Not —** Anahtar kelimeler ve adlar büyük-küçük harf duyarsızdır: DIM, Dim ve dim aynı komuttur; buna karşılık iki adın yalnız harf boyutuyla ayrılması okunurluğu bozar. Kılavuz boyunca komutlar BÜYÜK HARFLE, değişkenler küçük harfle yazılır; bu bir zorunluluk değil, kitap boyunca izlenen bir üslup sözleşmesidir.

## 1.2 Satır, Ayraç ve Yorum Kuralları

uXBasic satır temelli bir dildir: bir deyim bir satırdadır ve satır sonuna deyim ayıracı yazılmaz. Bir satırda birden çok deyim yalnızca IF'in tek satırlı biçimi gibi dilin açıkça izin verdiği durumlarda iki nokta ile ayrılarak yazılır. Uzun bir deyimi satırlara bölmek gerekmez; dilin kompozit yapısı (blok IF, blok DO, fonksiyon zincirleri) genellikle bölmeye ihtiyaç bırakmaz. Satır başında ya da bir deyimin sonunda gelen kesme işareti (') o satırın kalanını yorum yapar:

```basic
' Bu satır tamamen yorumdur.
DIM ad AS STRING = "Ayse"   ' deyimden sonra gelen kisim yorumdur
PRINT ad                     ' cikti: Ayse
```

Etiketler satır başında yazılan bir ad ya da sayıdan ve iki noktadan oluşur (örneğin `tekrar:` veya `100:`). Etiketler yalnız GOTO ve GOSUB için kullanılır; program akışını düzenlemenin birincil aracı değildir, yapısal komutlar (IF, FOR, DO, TRY) her durumda tercih edilmelidir. Etiket adları GOTO etiketleriyle aynı ad alanını paylaşır.

## 1.3 Adlar ve Anahtar Kelimeler

Tanıtıcı (ad) harf ya da alt çizgiyle başlar; harfler, rakamlar ve alt çizgiyle sürer. Adlar harf duyarsız kıyaslanır: `Toplam` ile `toplam` aynı değişkendir. Dilin resmî yüzeyi 234 anahtar kelimeden oluşur ve bu kelimeler deyim başı, tip adı ya da işleç olarak kullanıldıklarında ad olamazlar. Bununla birlikte bir kural pragmatik tutulmuştur: nokta ile üye erişiminde anahtar kelime benzeri adlar serbesttir. Yani `nesne.then` ya da `ns.print` geçerlidir; çünkü noktadan sonra gelen sözcük her zaman üye adıdır. Aynı nedenden DECLARE, AS, BYVAL, BYREF gibi imza kelimelerinden sonra gelen sözcük daima tanıtıcıdır: `DECLARE FUNCTION left` gibi bir satırda left fonksiyon adıdır.

DIM ile bildirilen her değişken `AS` ister; uXBasic'te tipi örtük kalan değişken yoktur. Tipi belirsiz bir ad, derleyici tanısıyla hemen yakalanır. Bu sertlik kastenlidir: hedef değişince tip kararlarının da değişmemesi gerekir ve bunu yalnızca açık bildirim garanti eder.

## 1.4 Sabitler: Sayı, Metin ve Boole Hazır Bilgileri

Sayılar dört tabanla yazılabilir. Onaltılı için `&H` ya da `0x`, sekizli için `&O` ya da `0o`, ikili için `&B`, `0b` ya da `%B` öneki kullanılır; bu önekli biçimler daima tam sayıdır. Ondalık sayı ise ya nokta içerir ya da E/e üs işareti taşır: bir hazır bilgi nokta ya da üs içeriyorsa kayan nokta sayılır, içermiyorsa tam sayıdır. Bu karar tek bir kaynaktan verilir; bu yüzden `&HFE` onaltılı biçimde yazılmış olsa bile üsli sayı sanılmaz.

**Tablo 1.1 — Sayı hazır bilgi biçimleri**

| Yazım | Değer | Açıklama |
|---|---|---|
| `42` | 42 | Onluk tamsayı (I64; I64 üstü değer U64 olarak taşınır) |
| `3.14` | 3.14 | Nokta içerdiği için kayan nokta (F64) |
| `1.5E3` | 1500 | Üslü yazım; E sonrası 10'un kuvveti |
| `&HFF` | 255 | Onaltılı; 0xFF aynı değer |
| `&O17` | 15 | Sekizli; 0o17 aynı değer |
| `&B1010` | 10 | İkili; 0b1010 ve %B1010 aynı değer |

Boole hazır bilgileri TRUE ve FALSE'tur; eş anlamlıları ONE ve ZERO'dur. Boole değerinin sayısal karşılığı çoklukla önemsizdir ama bazı yerlerde görünür: karşılaştırma işleçlerinin sonucu ve mantık formülleri TRUE için -1, FALSE için 0 üretir. Bu, eski BASIC geleneğindeki "tümüyle dolu bit kalıbı" kuralıdır ve bit düzeyi işleçlerle Boole işleçlerinin aynı genişlikte çalışmasını sağlar.

Metin hazır bilgileri çift tırnakla yazılır: `"merhaba"`. String'ler UTF-8 kodlanır; LEN fonksiyonu uzunluğu bayt cinsinden, CPLEN ise tek bir kod noktasının bayt genişliğini verir. `CHR` 0-255 arası bir kodu bayta, `ASC` bir metnin ilk baytını sayıya çevirir. Kod noktası düzeyinde gezmek isteyen program FOR EACH'in string yürüyüşünü kullanır (Bölüm 5.5).

## 1.5 Harf Aralığıyla Varsayılan Tip: DEF Komutları

DEFINT, DEFLNG, DEFSNG, DEFDBL, DEFEXT, DEFSTR ve DEFBYT komutları, baş harfine göre bildirilen değişkenlerin varsayılan tipini belirler. Örneğin `DEFINT a-f` yazıldığında a, b, c, d, e, f harfleriyle başlayan adlar tamsayı sınıfına girer; `DEFSTR s` ile s harfli adlar string sınıfına girer. Komutlar virgülle ayrılmış birden çok aralık alabilir ve hangi komutun hangi tipi getirdiği sabittir: DEFINT tamsayı (I32 sınıfı), DEFLNG long (yine I32 sınıfı), DEFSNG tek duyarlıklı (F32), DEFDBL çift duyarlıklı (F64), DEFEXT genişletilmiş (F80), DEFSTR string, DEFBYT ise I8 bayt tipini getirir.

```basic
DEFINT i-n          ' i..n harfleriyle baslayan adlar tamsayi
DEFSTR s            ' s harfli adlar string
DIM indeks AS I32   ' kural geregi zaten acik tip yaziyoruz
siradaki = 7        ' DEFINT sayesinde tamsayi sinifinda degerlendirilir
```

**Üslup önerisi —** DEF komutları eski BASIC programlarının taşınması için vardır. Yeni yazılan kodda DIM + AS ile her değişkenin tipini açıkça yazmak okunurluğu ve beş hedef arasında eşliği korur; DEF kuralını yalnızca tüm dosyaya tek satırla karakter sınıfı atamak gibi kasıtlı bir karar için kullanın.

## 1.6 SETSTRINGSIZE ve String Boyutu

`SETSTRINGSIZE n` deyimi, programın varsayılan string ayırma boyutunu değiştirir; n pozitif olmak zorundadır ve çalışma anı durumundaki stringSize değerini günceller. Bu boyut, sabit boyutlu string alanlarının ayırma çerçevesini belirler. SETSTRINGSIZE bildirimlerden önce, program başında yazılır:

```basic
SETSTRINGSIZE 1024
DIM tampon AS STRING
PRINT LEN(tampon)
```

Modern uXBasic programcısı için string'ler uzunluğu kendi yöneten değerlerdir; SETSTRINGSIZE, sabit uzunluklu kayıt düzenleriyle çalışan eski kodların ve bellek düzeyi formatların uyumu için tutulmuştur. Bölüm 10'daki TYPE/STRUCT anlatımı, string alanlarının kayıtlarda nasıl yerleştiğini tamamlar.

# Bölüm 2 — Veri Tipleri

uXBasic'in tip sistemi üç katmandan oluşur: çekirdek tipler (derleyicinin doğuştan bildiği sayısal, metin ve referans tipler), kayıt tipleri (TYPE/STRUCT/UNION ile sizin tanımladıklarınız) ve kütüphane tipleri (LIBTYPE ile dile eklenen, kütüphane tarafından desteklenen tipler). Bu bölüm çekirdek katmanı tablo tablo anlatır; kayıt tipleri Bölüm 10'da, kütüphane tipleri Bölüm 11.9'da işlenir.

## 2.1 Çekirdek Tip Tablosu

**Tablo 2.1 — Çekirdek tipler: boyut, hizalama ve kullanım**

| Tip | Bayt | Yerleşim | Amaç |
|---|---|---|---|
| `I8 / U8` | 1 | 1 / 1 | İşaretli / işaretsiz 8 bitlik tam sayı (-128..127 / 0..255) |
| `I16 / U16` | 2 | 2 / 2 | İşaretli / işaretsiz 16 bitlik tam sayı |
| `I32 / U32` | 4 | 4 / 4 | İşaretli / işaretsiz 32 bitlik tam sayı; aritmetiğin varsayılan tamsayı sınıfı |
| `I64 / U64` | 8 | 8 / 8 | 64 bitlik tam sayı; sayaçlar ve büyük değerler |
| `F32` | 4 | 4 | Tek duyarlıklı kayan nokta |
| `F64` | 8 | 8 | Çift duyarlıklı kayan nokta; sayısal fonksiyonların dönüş sınıfı |
| `F80` | 10 | 16 | x87 genişletilmiş hassasiyet; dizi hücresi 16 baytlık hücrede tutulur |
| `F128` | 16 | 16 | 128 bitlik dört duyarlıklı kayan nokta |
| `BIGF` | 8* | 16 | Keyfi hassasiyetli ikili kayan nokta; * değişkende 8 baytlık tutamaç, dizi hücresi 16 bayt |
| `BIGD` | 8* | 16 | Keyfi hassasiyetli ondalık kayan nokta |
| `BALL` | 8* | 16 | Hem ikili hem ondalık davranışa girebilen kapsayıcı büyük sayı tipi |
| `BIGINT` | 8* | 16 | Sınırsız tamsayı |
| `BOOLEAN` | 1 | 1 | Mantık tipi; TRUE=-1, FALSE=0 |
| `STRING / WSTRING` | 8 | 8 | UTF-8 / geniş metin referansı; değişkende 8 baytlık tutamaç |
| `PTR / STRPTR / WSTRPTR` | 8 | 8 | Ham bayt adresi / metin adresi / geniş metin adresi |
| `OBJECT` | 8 | 8 | Sınıf örneği referansı |
| `ARRAY` | 8 | 8 | Dizi referansı |
| `LIST / DICT / SET` | 8 | 8 | Koleksiyon referansları (Bölüm 10.4) |
| `TASK / TASKGROUP` | 8 | 8 | Görev tutamacı ve görev kümesi (Bölüm 8) |
| `MUTEX` | 8 | 8 | Kilit nesnesi (LOCK bölümü, Bölüm 8.7) |
| `VOID` | 0 | - | Yalnız dönüş tipi olarak: değer döndürmeyen yordam |

Tüm referans tipleri (STRING, OBJECT, ARRAY, LIST, TASK, PTR ve benzerleri) değişkende 8 baytlık bir tutamaç olarak yaşar; gerçek veri çalışma zamanının deposundadır. Bu düzen sayesinde koleksiyonlara ve nesnelere atama, kopyalama ve parametre geçirme her tipte aynı maliyeti taşır: taşınan şey tutamaçtır. F80'in 10 baytlık yükünü 16 baytlık hücreye koyması gibi ayrıntılar, dizilerde eleman hizalamasını bozmamak için bilinçli seçilmiştir.

## 2.2 Tip Takma Adları

BASIC mirasından gelen klasik adlar çekirdek tiplere eşlenir ve bu eşleme sabittir. Aşağıdaki tabloyu ezberlemek, eski kaynak okurken tip karışıklığını önler. En sık düşülen tuzak Long'tur: uXBasic'te LONG 4 baytlık I32'dir; 8 baytlık tamsayı için LONGINT yazılır.

**Tablo 2.2 — Klasik adların çekirdek tiplere eşlenmesi**

| Klasik ad | Çekirdek tip | Klasik ad | Çekirdek tip |
|---|---|---|---|
| `BYTE, SBYTE` | `I8` | `UBYTE` | `U8` |
| `SHORT` | `I16` | `USHORT` | `U16` |
| `INTEGER, LONG, INT` | `I32` | `UINTEGER, ULONG, UINT` | `U32` |
| `LONGINT, LONGLONG` | `I64` | `ULONGINT, ULONGLONG` | `U64` |
| `SINGLE, FLOAT` | `F32` | `DOUBLE, DBL` | `F64` |
| `EXTENDED, EXT` | `F80` | `FLOAT128, QUAD` | `F128` |
| `BOOLEAN` | `BOOL` | `VARIANT, VAR` | `ANY sınıfı` |
| `POINTER, PVOID` | `PTR` | `ZSTRING` | `STRING` |

## 2.3 BOOLEAN: İki Değer, Bir Bayt

BOOLEAN bellekte tek bayttır ve iki değer alır: TRUE (-1) ve FALSE (0). Tamsayıdan Boole'a gidiş örtükken, Boole'dan tamsayıya gidiş de serbesttir; bu yüzden `IF bayrak THEN` yazımı ile `bayrak = TRUE` karşılaştırması aynı anda kullanılabilir. Mantık ailesindeki uzun operatör listesinin (Bölüm 3.4) hepsi bu -1/0 kuralının üzerinde tanımlıdır: tüm mantık formülleri işlenenlerinin tam genişliğinde çalışır ve sonuçta da tam genişlikli bir bit kalıbı üretir. Bu yüzden TRUE'nun -1 olması yalnız estetik değil, fonksiyonel bir karardır.

## 2.4 STRING: UTF-8 Referans Modeli

String, UTF-8 kodlu bayt dizisi üzerinde 8 baytlık bir referanstır. İki sonuç doğar. Birincisi, atama ve parametre geçirme ucuzdur: kopyalanan şey metnin kendisi değil referanstır. İkincisi, uzunluk ölçüsü iki farklı birim olabilir: bayt ve kod noktası. LEN bir metnin bayt uzunluğunu verir; çok baytlı Türkçe ve Unicode karakterler bir kod noktası için birden çok bayt kaplayabilir. CPLEN(s, konum) ise verilen bayt konumundaki kod noktasının kaç bayt sürdüğünü söyler (1-4) ve UTF-8'in başıboş devam baytını 1 sayar.

Metin birleştirme işleci `+`'tır: string işlenen gördüğünde toplama metne döner; karışık string + sayı ifadelerinde sayı metne çevrilir. Bileşik atama `+=` da metin birleştirir. Dört köşeli karşılaştırma sözlükbilimseldir: `<`, `<=`, `>`, `>=` iki metni bayt bayt kıyaslar; `=` ve `<>` ise değer eşitliğini sınar. `&` işaretinin metin birleştirme OLMADIĞINI unutmayın: uXBasic'te & bit düzeyi AND'dir (Bölüm 3.4).

```basic
DIM selam AS STRING = "Merhaba"
DIM hedef AS STRING = selam + ", " + "dunya"
hedef += "!"
PRINT hedef               ' Merhaba, dunya!
PRINT LEN(hedef)          ' bayt uzunlugu
PRINT CPLEN(hedef, 0)     ' M harfinin genisligi: 1
```

## 2.5 Sayısal Terfi ve Daraltma Kuralları

İki sayı aynı işlemde karşılaştığında geniş tip kazanır. Terfi merdiveni yukarı doğru şöyledir: U8/U16 → I32 → U32 → I64 → U64 → BIGF → BIGD → BALL → F32 → F64 → F80 → F128. Bu dizinin pratik sonuçları üç maddede özetlenebilir. Bir: U8, U16 ve I32 karışımında işlem I32'de yapılır. İki: U32 ile U32'nin çarpımı U32'de kalır ve taşabilir; sarmalanmayan sonuç istiyorsanız işlenenlerden birini I64 veya U64'e çevirin. Üç: U64 katan her işlem U64'te kalır; bu, sayaç kodunun 2^31 sınırında takılmaması için tasarlanmış bir kuraldır.

Daraltma (kayıp olasılığı olan dönüşüm) bilinçli isteme ister: float'tan tamsayıya dönüşüm her zaman açık yazım ister; I64'ten I32'ye inmek gibi tamsayıdan tamsayıya daralmalar da açık dönüştürme çağrısıyla yapılır. Tamsayıdan float'a gidiş ise örtük olarak serbesttir çünkü kayıp beklenmez. PTR ile STRPTR/WSTRPTR arası geçiş açık PTR(x) çağrısıyla yapılır. Bu politika bir cümleyle özetlenir: **sessiz kayıp yok**; derleyici daraltmayı görmezden gelmez, siz açıkça istemezseniz ilerlemez.

## 2.6 Üç Yuvarlama Kuralı: INT, FIX, CINT/CLNG

Ondalık sayıyı tamsayıya çevirmenin üç ayrı anlamlısı vardır ve karıştırmak klasik hata kaynağıdır. INT aşağı yuvarlar: INT(-3.7) → -4, INT(3.7) → 3. FIX sıfıra doğru keser: FIX(-3.7) → -3, FIX(3.7) → 3. CINT ve CLNG en yakın tamsayıya yuvarlar; .5 durumlarında çift tarafa gider (banker's yuvarlaması): CINT(2.5) → 2, CINT(3.5) → 4. CINT 32 bitlik hedefe, CLNG 64 bitlik hedefe yuvarlar.

**Tablo 2.3 — Aynı girdi, üç davranış**

| Girdi | INT | FIX | CINT/CLNG |
|---|---|---|---|
| `3.7` | 3 | 3 | 4 |
| `-3.7` | -4 | -3 | -4 |
| `2.5` | 2 | 2 | 2  (çift tarafa) |
| `3.5` | 3 | 3 | 4  (çift tarafa) |

**Not —** Değeri bir tip çağrısıyla (örneğin I64(x)) tamsayıya çevirmek FIX ile aynı anlama gelir: kesme. Yuvarlama istiyorsanız önce CINT/CLNG ya da INT kullanın, sonra tip çağrısı yapın. Bu ayrım, aralık kontrolü yapan algoritmalarda tamsayı hatalarının tek başına hangi fonksiyondan geldiğini bulmayı kolaylaştırır.

## 2.7 PTR: Ham Bayt Adresi ve Aritmetiği

PTR, tipli bir işaretçi değildir; ham bayt adresidir. Bu kararın üç sonucu vardır. Bir: PTR aritmetiği bayt tabanlıdır — p + n adresi n bayt ilerletir, genişliğe göre ölçeklenmez; dizi elemanları arasında gezmek için çarpanı siz yazarsınız (`p + i * 8` gibi; dizi eleman genişliği Bölüm 10'daki yerleşim tablolarından okunur). İki: p - p iki adres arasındaki bayt sayısını I64 olarak verir; p + p ise anlamsızdır ve hata sayılır. Üç: PEEK/POKE ailesi adresin işaret ettiği baytları okuyup yazar (Bölüm 7); genişlik işaretçi tipinden değil, kullanılan fonksiyondan gelir.

Adresleyici fonksiyonlar ailesi dört üyedir: VARPTR(değişken) değişkenin bellek adresini verir; SADD(metin) string'in verisinin sabitlenmiş adresini verir; LPTR(etiket) ve CODEPTR(rutin) kod adresini verir ve yalnız yerel x64 hedefte gerçek adrese çözülür. Adresler NATIVE belleğe konuşur; sanal bellek (VIRTUAL, Bölüm 7.1) ile karıştırmamak için adres önekli ifadelerin otomatik NATIVE seçtiği kurala güvenin.

## 2.8 Büyük Sayı Tipleri: BIGF, BIGD, BALL, BIGINT

F80 ve F128'den daha geniş aralık ve hassasiyet gerektiğinde büyük sayı ailesi devreye girer. BIGF ikili kayan noktadır ve isteğe bağlı hassasiyet alır: `BIGF(x)` varsayılan 256 bit, `BIGF(x, 512)` 512 bit üretir. BIGD ondalık kayan noktadır ve varsayılan 80 hane çalışır. BALL, iki dünya arasında seçim yapabilen kapsayıcı tiptir. BIGINT sınırsız tamsayıdır ve hassasiyet almaz. Tümü `EXTERNAL_BIG` tutamacı olarak yaşar ve aritmetik çalışma anının büyük sayı motoruna gider; sayısal işlemler, aynı türden iki tutamaç arasında tanımlıdır ve sonucun hassasiyeti işlenenlerin en büyüğüdür.

Kurucu ailesi dört isimle çalışır: BIGINIT(kind, değer[, hassasiyet]) genel kurucudur ve kind olarak BIGI, BIGF, BIGD, BALL adlarını alır; BIGF/BIGD/BALL ise doğrudan tek-iki argümanlı kısa kuruculardır. EXTFP(x) ve FP80(x) 80 bitlik BIGF, FP128(x) 128 bitlik BIGF üretir. Aritmetik operatörler (+, -, *, /, \, MOD) ve karşılaştırmalar büyük sayı tutamaçlarında da çalışır; tüketim sonrası kaynak yönetimi Bölüm 9.9'da anlatılır.

```basic
DIM a AS BIGF = BIGF("1.5", 256)
DIM b AS BIGF = BIGF("2.25", 256)
PRINT a * b          ' 3.375 (256 bit ikili hassasiyetle)
DIM n AS BIGINT = BIGINIT("BIGI", "123456789012345678901234567890")
PRINT n * n          ' sinirsiz tamsayi karesi
```

## 2.9 Tutamaç Tipleri: TASK, MUTEX, Dosya ve DLL

Bazı değerler sistemin iç kaynaklarını temsil eder ve opak tutamaçlardır: TASK ve TASKGROUP eşzamanlı yürütme birimlerini (Bölüm 8), MUTEX kilit nesnelerini (Bölüm 8.7), FILE_HANDLE açık dosya kanallarını, DLL_HANDLE yüklü kütüphaneleri temsil eder. Bunlar sayı değildir: aritmetik yapamaz, başka tipe çevrilemez, şans eseri geçerli bir kaynakla çakışamaz. Hata modeli de bu yüzden nettir: ERROR durumuna düşmüş bir TASK'ın sonucunu okumak hatayı çağıran yere taşır; geçersiz bir kanal numarası dosya fonksiyonlarının hepsinde tutarlı biçimde reddedilir.

# Bölüm 3 — İşleçler

uXBasic'in işleç seti iki dünyayı birleştirir: BASIC'ten gelen sözcük işleçleri (MOD, AND, OR, NOT, XOR) ve C'den gelen simge işleçleri (&&, ||, !=, <<=). İkisi bir arada yaşar ama eşleme sabittir: && ANDALSO'ya, || ORELSE'ye, == eşittir'e, != farklıdır'a düşer. Bu bölüm işleçleri öncelik sırasına göre anlatır; tablo 3.1 tüm kitabın başvuru tablosudur. Karar mekanizması basittir: yüksek öncelikli işleç önce bağlanır. Atama (=) bağlam içinde çift yüzlüdür: deyim başında atama, ifade içinde karşılaştırmadır.

## 3.1 İşleç Önceliği

**Tablo 3.1 — Öncelik tablosu (yüksekten düşüğe; büyük sayı daha sıkı bağlar)**

| Seviye | İşleçler | Anlam |
|---|---|---|
| 150 | `.  çağrı  ()  POST++ POST--` | Üye erişimi, fonksiyon/metot çağrısı, dizi indeksi, son ek artırım/azaltım |
| 145 | `++ --  +x -x  @ ! ~ NOT` | Tekliler: ön artırım/azaltım, işaret, adres alma, mantıksal değil, bit değil |
| 140 | `` | Kuvvet; sağa ilişkili; negatif üs hata |
| 120 | `*  /  \  %  MOD` | Çarpma, bölme (float), tam bölme, kalan |
| 110 | `+  -` | Toplama; string işlenenle metin birleştirme; çıkarma |
| 100 | `<< >> SHL SHR ROL ROR` | Kaydırma ve döndürme |
| 90 | `= <> < <= > >=  (karşılaştırma)` | Eşitlik ve sıralama; == → =, != → <> |
| 80 | `&` | Bit düzeyi AND |
| 70 | `^` | Bit düzeyi XOR |
| 60 | `\|` | Bit düzeyi OR |
| 50 | `AND ANDALSO && NAND NIMP NCIMP` | AND ailesi (ANDALSO kısa devre) |
| 45 | `XOR XNOR NXOR EQV EQA IFF` | XOR/EQV ailesi |
| 40 | `OR ORELSE \|\| NOR IMP CIMP IDA IDB NOTA NOTB` | OR ailesi (ORELSE kısa devre) |
| 30 | `\|>` | Boru: sol değeri sağdaki tek-argümanlı çağrıya verir |
| 20 | `?:` | Üçlü koşul; sağa ilişkili |
| 10 | `= += -= *= /= \= %= &= \|= ^= <<= >>= = ROL= ROR= =+ =-` | Atama ve bileşik atamalar; sağa ilişkili |

**Not —** -2 ** 2 uXBasic'te (-2)**2 = 4'tür; üs işleci tekliden daha düşük önceliktedir. C alışkanlığıyla -2**2'yi -(2**2) = -4 bekleyenler bu tabloyu not alsın. Kaydırma/döndürme (100) çarpma/bölmeye (120) daha gevşek bağlıdır; bu yüzden a << 1 + 2 ifadesi a << 3 değil, (a << 1) + 2'dir.

## 3.2 Aritmetik İşleçler

Dört işlem klasiktir; iki işlecin BASIC'e özgü davranışı vardır. Ters eğik çizgi (\) tamsayı bölmedir: `7 \ 2` = 3. MOD ve % aynı işi yapar: kalan `7 MOD 2` = 1. Eğik çizgi (/) her zaman kayan nokta bölme yapar: `7 / 2` = 3.5. ** kuvvettir, sağa ilişkilidir ve negatif üs kabul etmez; tamsayı çiftinde hızlı kuvvet yolu, float çiftinde kayan nokta yolu kullanılır. Üçlü mantık yoktur; MOD'un hem sözcük hem simge yazımı, QBasic ve C tarzı kaynakların aynı dosyada yaşaması içindir.**

+ işleci işlenenlerinden biri STRING olduğunda metin birleştirir; bu tek tuzak noktasıdır. "5" + 3 ifadesi 8 değil "53" üretir, çünkü + string gördüğünde metne döner. Sayısal birikim yapmak için işlenenleri açıkça sayıya çevirin (VAL, Bölüm 9.3) ya da değişkenlerin tipini baştan sayı seçin.

```basic
PRINT 7 \ 2        ' 3
PRINT 7 MOD 2      ' 1
PRINT 7 % 2        ' 1 (MOD ile ayni)
PRINT 7 / 2        ' 3.5
PRINT 2 ** 10      ' 1024
PRINT "a" + 1      ' a1  (+ metne doner)
PRINT "5" + 3      ' 53  (dikkat!)
```

## 3.3 Karşılaştırma İşleçleri

Altı karşılaştırma işleci vardır: =, <>, <, <=, >, >=. C alışkanlıkları için == eşittir'e, != farklıdır'a eşlenmiştir. Sonuç Boole'dur: TRUE=-1, FALSE=0. Sayısal karşılaştırma işlenenlerin terfisi yapıldıktan sonra yapılır (2.5); metin karşılaştırması sözlükbilimseldir: iki metin bayt bayt kıyaslanır, kısa metin uzunun önekiyse kısa önce gelir. Boole karşılaştırması değer üstündedir: TRUE = TRUE doğrudur.

```basic
IF skor >= 50 THEN PRINT "gecti"
IF ad = "Ayse" OR ad = "ayse" THEN PRINT "bulundu"   ' harf duyarsiz dilde ayni ad
PRINT 3 < 3.5          ' -1 (TRUE)
PRINT "abc" < "abd"    ' -1 (sozlukbilimsel)
```

## 3.4 Mantık ve Bit Ailesi (Logic16)

uXBasic'in mantık ailesi olağan BASIC'ten büyüktür ve aynı ilkeye oturur: **bit düzeyi formüller tam genişlikte çalışır, kısa devre yapmaz**. AND, OR, XOR, NOT dörtlüsü bit düzeyidir; iki işlenenli formüller işlenenlerin tüm genişliğini işler ve TRUE=-1 kuralıyla uyumlu sonuç verir. Kısa devre isteyen iki işleç vardır: ANDALSO (&&) sol işlenen yeterliyse sağa hiç bakmaz; ORELSE (||) sol doğruysa sağa hiç girmez. Yan etkisi olan çağrılarla (fonksiyon çağrısı, dizi erişimi) çalışan koşullarda bu ayrım hayati önemdedir.

Ailenin geri kalanı, iki değişkenli Boole fonksiyonlarının 16 girişli kümesinin tamamına isim verir. Tablo 3.2 formülleriyle listeler; bunlar okunurluk için vardır, hepsi AND/OR/XOR/NOT kombinasyonlarıyla aynı işi yapar.

**Tablo 3.2 — Mantık ailesi formülleri (A ve B işlenenler; Not = bit değil)**

| İşleç | Formül | Cümle |
|---|---|---|
| `AND, &` | A ve B | Her ikisi de 1 olan bitler |
| `OR, \|` | A veya B | En az biri 1 olan bitler |
| `XOR, ^` | A farklı B | Farklı bitler |
| `NAND` | Not(A And B) | AND'ın tersi |
| `NOR` | Not(A Or B) | OR'ın tersi |
| `XNOR / NXOR / EQV / EQA / IFF` | Not(A Xor B) | Eşit bitler (aynı işlem beş isim) |
| `IMP` | Not A Or B | A→B doğurma (implikasyon) |
| `CIMP` | A Or Not B | ters implikasyon |
| `NIMP` | A And Not B | imp'nin tersi |
| `NCIMP` | Not A And B | cimp'nin tersi |
| `IDA` | A | yalnız sol işlenen |
| `IDB` | B | yalnız sağ işlenen |
| `NOTA` | Not A | solun tersi |
| `NOTB` | Not B | sağın tersi |

Bu ailenin üç pratik kuralı vardır. Bir: `&` metin birleştirici değildir, bit düzeyi AND'dir — VB alışkanlığı burada kırılır. İki: NOT bit düzeyi değil alma işlecidir; mantıksal koşul tersine çevirmek için `x = 0` gibi bir karşılaştırma ya da `NOT koşul` kullanabilirsiniz ama NOT'un -1/0 kalıbı üzerinde değil, işlenenin tüm bitleri üzerinde çalıştığını bilin. Üç: ANDALSO/ORELSE dışındaki hiçbir mantık işleci kısa devre yapmaz; yan etkili ifadeler koşulun sağında bırakılmamalıdır.

## 3.5 Kaydırma ve Döndürme

SHL (<<) ve SHR (>>) bitleri sola/sağa kaydırır; ROL ve ROR döndürür: çıkan bit diğer uçtan girer. Kaydırma 32 bitlik pencerede çalışır; SHR işaretli aritmetik sağa kaydırma (SAR) olarak yayılır, yani işaret biti korunur. ROL/ROR ise işlenenin bildirilen tipinin genişliğinde döndürür (8/16/32/64); sayaç, genişliğe göre maskelenir, bu yüzden 100 kez döndürme 100 mod genişlik adımına iner. Bileşik atamalar `ROL=` ve `ROR=` tek belirteç olarak yazılır.

```basic
DIM x AS U32 = &B0001
PRINT x SHL 3        ' 8
PRINT ROL(&H80000001, 1)  ' 00000003 -> bit baskasi tarafa gecti
DIM y AS U32 = 16
y ROL= 1             ' y = 32
```

## 3.6 Atama ve Bileşik Atamalar

Atama işleci = 'dir; bileşik biçimler işleneni hesaplayıp hedefe yazar: +=, -=, *=, /=, \=, %=, &=, |=, ^=, <<=, >>=, **= ve ROL=/ROR=. String hedefli += metin birleştirir. Ters yazım =+ ve =- de kabul edilir; bunlar eski kaynak uyumu içindir. Hedef değişken, dizi elemanı veya alan olabilir; UNION alanlarına bileşik atama, alanın genişliğine göre oku-değiştir-yaz düzeniyle iner. Atamalar sağa ilişkilidir: `a = b = c` gibi zincir yazımı atama bağlamında karışık sonuç verir; zincirleme atamayı ayrı satırlarda yapın.**

```basic
DIM toplam AS I64 = 0
toplam += 10
toplam *= 3
DIM metin AS STRING = "sayi: "
metin += STR(toplam)     ' "sayi: 30"
```

## 3.7 Üçlü Koşul ve Boru İşleci

Üçlü seçim `koşul ? a : b` biçiminde yazılır ve sağa ilişkilidir; koşul doğruysa a, değilse b değerlendirilir. Bu, tek satırda değer seçmenin en kısa yoludur ve IF'ın tek satırlı biçimiyle (Bölüm 5.1) karıştırmayın: ?: bir ifadedir, deyim değildir; PRINT'in içine, fonksiyon argümanına, atamanın sağ tarafına girer.

Boru işleci `|>` sol tarafındaki değeri sağ tarafındaki tek argümanlı çağrıya besler: `x |> Mutlak` ifadesi `Mutlak(x)` ile aynıdır. Küçük dönüşüm zincirlerini soldan sağa okunur biçimde yazmak içindir:

```basic
DIM s AS STRING = "  buyuk  "
PRINT s |> TRIM |> UCASE     ' BUYUK
DIM n AS F64 = -4.5
PRINT n |> ABS |> SQR        ' 2.121...
```

## 3.8 Tekliler ve Son Ek Artırım

Tekli işleçler önekle yazılır: -x ve +x işaret, NOT ve ~ bit değil, ! mantıksal değil, @ adres alma (VARPTR kısaltması). Son ek ++ ve -- değişkeni bir artırıp azaltır: `i++` deyimi `INC i` ile aynı anlama gelir ve deyim konumunda kullanılır (Bölüm 7.4'teki INC/DEC ile aynı çalışma yolu). Son ek biçimin bir ifade değeri yoktur; yalnız deyim olarak yazılır. Bu sınır, öncelik tartışmalarını kökten çözer: i++ ifadesi yoktur, deyim vardır.

## 3.9 Alışkanlıkların Farkları

**Tablo 3.3 — C/VB/QBasic alışkanlıklarının uXBasic karşılığı**

| Alışkanlık | uXBasic'te durum | Ne yapmalı |
|---|---|---|
| & metin birleştirme (VB) | & bit düzeyi AND'dir | Metin için + veya += kullanın |
| i++ ifade değeri (C) | yalnız deyim; değer yok | Değere ihtiyaç varsa ayrı satırda artırın |
| \|\| && her yerde (C) | ORELSE/ANDALSO kısa devre, OR/AND bit düzeyi | Koşul için ANDALSO/ORELSE seçin |
| % kalan / MOD ayrı (C) | % ≡ MOD | Hangisini isterseniz yazın |
| -22 = -4 (C) | (-2)2 = 4 | Şüphede parantez kullanın |
| sonekle tip seçimi (5!, 3#) | yok | Tipi DIM ... AS ile açık yazın |
| == != C yazımı | = <> ile aynı işlem | İkisi de geçerli; kitap BASIC yazımını kullanır |

# Bölüm 4 — Komutlar I: Bildirimler

Bildirim komutları, programın ne kullandığını derleyiciye tanıtır: değişkenler (DIM, REDIM), sabitler (CONST), yordamlar (SUB, FUNCTION, DECLARE), program girişi (MAIN), ad alanları (NAMESPACE, MODULE, USING, ALIAS), kaynak katma (INCLUDE, IMPORT) ve kütüphane tipleri (LIBTYPE). Bu bölümün komutları tüm diğer bölümlerin altyapısıdır; akış komutları Bölüm 5'te başlar.

## 4.1 DIM: Değişken ve Dizi Bildirimi

```text
DIM [ATOMIC] ad[(sinir)[, ...]] AS Tip [= ilkdeger] [, ad2[(...)] AS Tip2 ...]
sinir:  ifade   |   alt TO ust
```

DIM her değişkeni tipiyle birlikte bildirir; tip `AS`'ten sonra gelir ve DIM'de atlanamaz. Tek boyutlu sınır tek sayı yazılarak verilir: `DIM a(10) AS I32` onbir elemanlı bir dizi açar çünkü tek sınır yazımı alt=0 demektir (diziler 0 tabanlıdır). Aralıklı yazım `alt TO üst` alt sınırı istediğiniz gibi seçmenizi sağlar: `DIM t(1 TO 12) AS F64` t(1)'den t(12)'ye oniki eleman açar. Çok boyutlu bildirim virgülle ayrılır: `DIM m(3, 4) AS F64`.

İlk değer atamaları üç biçimde yazılır: skaler için `= ifade`, dizi için küme parantezli dizi `DIM a(2) AS I32 = {1, 2, 3}`, koleksiyonlar için köşeli/süslü ayrıntılı yazım `DIM l AS LIST = [1, "iki", 3.5]`, `DIM d AS DICT = {"a": 1}` ve `DIM s AS SET = {1, 2}`. Hedef tip bilindiği için ayraç esnektir; iç içe öğelerde ayraç belirleyicidir: köşeli parantez LIST, anahtar-değer süslü DICT, düz süslü SET, parantezli grup ise demet isteğidir. ATOMIC, değişkeni atomik bellek sınıfına sokar: `DIM ATOMIC sayac AS I64` gibi yazılır ve LOAD/STORE/ADD/EXCHANGE üye fonksiyonlarıyla güvenli artırım sağlar (Bölüm 8.7'nin ortak veri bölümü).

```basic
DIM i AS I32 = 0
DIM f AS F64 = 2.5
DIM ad AS STRING = "deneme"
DIM a(4) AS I32 = {10, 20, 30, 40, 50}     ' a(0)..a(4)
DIM t(1 TO 3) AS F64 = {1.5, 2.5, 3.5}
DIM m(1, 2) AS I32
DIM l AS LIST = ["ayse", "bora", "can"]
DIM d AS DICT = {"elma": 3, "armut": 5}
DIM k AS SET = {"okundu", "yazildi"}
DIM ATOMIC tik AS I64 = 0
```

**Not —** DIM'in hedefi bir koleksiyon değişkeni (LIST/DICT/SET) olduğunda değişken boş bir tutamaç olarak doğar; LIST_NEW/DICT_NEW/SET_NEW ile içerik açılır (Bölüm 10.4). Küme parantezli başlangıç yazımı bu iki adımı tek satıra indirir: hem tutamaç açılır hem öğeler girilir.

## 4.2 REDIM: Diziyi Yeniden Boyutlama

```text
REDIM [PRESERVE] ad[(sinir)[, ...]] AS Tip
```

REDIM, bildirilmiş bir dizinin depolamasını yeniden boyutlar. PRESERVE anahtar kelimesi, mevcut içerik korunarak büyütme/küçültme yapılmasını ister; PRESERVE'siz REDIM içerik garantisini bırakır. Sınır ifadeleri DIM'dekiyle aynı dilbilgisini kullanır. REDIM, sınırı çalışma anında öğrenilen döngü ve veri yükleme kodlarının standart desendir:

```basic
DIM n AS I32 = INPUT_SAYI()
REDIM veri(n) AS F64
FOR i = 0 TO n - 1
    veri(i) = i * 1.5
NEXT i
REDIM PRESERVE veri(n + 10) AS F64   ' 10 yedek hucre eklendi, icerik korundu
```

## 4.3 CONST: Sabit Bildirimi

```text
CONST ad [AS Tip] = ifade [, ad2 [AS Tip] = ifade2 ...]
```

CONST, derleme zamanında bilinen bir değere ad verir. Tip isteğe bağlıdır; verilirse değerin o tipe uyması istenir, verilmezse tip ifadeden çıkar. Sabite program içinden yazma denendiğinde derleyici tanı verir; sabitler yalnız okunur. Sabit ifadeleri diğer sabitleri ve sabit katlanabilir hesapları kapsayabilir; bu yüzden tablo sınırları, dizi boyutları ve ENUM değerleri CONST üstüne kurulur.

```basic
CONST PI AS F64 = 3.14159265358979
CONST GENISLIK AS I32 = 80
CONST YARIM AS F64 = PI / 2
DIM tuval(GENISLIK) AS I32
```

## 4.4 SUB, FUNCTION ve RETURN

```text
SUB ad [(parametre listesi)]
  ...
END SUB
FUNCTION ad [(parametre listesi)] AS DonusTipi
  ...
  RETURN ifade
END FUNCTION
parametre: [BYVAL | BYREF] ad [AS Tip[]]
```

SUB değer döndürmeyen yordam, FUNCTION değer döndüren fonksiyondur. Parametre listesinde her parametre BYVAL (değerle) ya da BYREF (adresle) geçebilir; varsayılan BYVAL'dır. Dizi parametresi tip sonekine köşeli parantez eklenerek bildirilir: `a AS STRING[]`. Fonksiyonun dönüş tipi zorunludur ve `AS` ile başlıkta yazılır; RETURN hem akışı bitirir hem değeri taşır. Özyineleme serbesttir: bir fonksiyon kendini çağırabilir; sayı hesaplarında ve ağaç gezmede standart araçtır.

```basic
FUNCTION Faktoriyel(n AS I64) AS I64
    IF n <= 1 THEN RETURN 1
    RETURN n * Faktoriyel(n - 1)
END FUNCTION
SUB Baslik(ByVal metin AS STRING)
    PRINT "=== "; metin; " ==="
END SUB
```

## 4.5 DECLARE: Dış Fonksiyon Bildirimi

```text
DECLARE SUB|FUNCTION ad [(parametreler)] [AS Tip] [CDECL|STDCALL] [LIB "dosya"] [ALIAS "ad"]
```

DECLARE, gövdesi DLL'de yaşayan fonksiyonu programa tanıtır. Üç nitelik sırasız yazılabilir: CDECL veya STDCALL çağrı düzeni; LIB, DLL dosyası adı; ALIAS, DLL içindeki gerçek sembol adı. Bu tanımdan sonra fonksiyon adıyla doğrudan çağrılır; içeride CALL(DLL, ...) düzenine iner (Bölüm 7.6). Dizi parametresi STRING[] gibi yazılmaya devam eder; parametre adı anahtar kelime olamaz.

```basic
DECLARE FUNCTION puts CDECL LIB "msvcrt.dll" ALIAS "puts" (BYVAL s AS STRPTR) AS I32
MAIN
    DIM m AS STRING = "selam dunya"
    puts(SADD(m))     ' DLL'deki puts'u dogrudan cagir
END MAIN
```

## 4.6 MAIN: Program Girişi

```text
MAIN
  ...
END MAIN
```

MAIN programın başlangıç noktasıdır: argüman almaz, değer döndürmez, bir kez yazılır. Kütüphane modullerinde MAIN yazılmaz; o dosyalar yalnız bildirimden ibarettir ve program dosyası INCLUDE ederek kullanır. MAIN içinde bildirilen değişkenler yalnız MAIN gövdesinde yaşar; dosya düzeyi paylaşım için NAMESPACE/MODULE değişkenleri (4.7) ya da sabitler kullanılır.

## 4.7 NAMESPACE, MODULE, USING ve ALIAS

```text
NAMESPACE NitelenmisAd ... END NAMESPACE
MODULE NitelenmisAd ... END MODULE
USING NitelenmisAd [, NitelenmisAd ...]
ALIAS ad = hedef-metin
```

NAMESPACE, ad alanı içinde bildirilen her şeyi önekli bir düzleme yerleştirir: `NAMESPACE Grafik` içindeki `DIM kalem AS I32` dışarıdan `Grafik.kalem` olarak görünür. MODULE de aynı yapıyı kurar; ikisinin farkı kullanım niyetidir: modül kendi başına derlenebilir bir dosya birimi, ad alanı ise ad düzenleme aracıdır. İçinde birkaç ad alanı kullanan dosyalarda USING, önek yazma yükünü kaldırır: `USING Grafik` dedikten sonra kalem doğrudan görünür. Aynı önek çakışan iki USING'te tanı verir; adları nitelendirmek güvenli yoldur. ALIAS ise uzun nitelenmiş adlara kısa ad verir: `ALIAS ekran = Grafik.Tuval` gibi.

```basic
NAMESPACE Mat
    DIM hata AS I32 = 0
    FUNCTION Topla(a AS I32, b AS I32) AS I32
        RETURN a + b
    END FUNCTION
END NAMESPACE
MAIN
    PRINT Mat.Topla(2, 3)     ' 5
    USING Mat
    PRINT Topla(10, 20)       ' 30
    PRINT Mat.hata            ' 0
END MAIN
```

## 4.8 INCLUDE, IMPORT ve LIBTYPE

```text
INCLUDE "yol/dosya.uxbh"
IMPORT(C, "dosya.c")   |  IMPORT(CPP, "dosya.cpp")  |  IMPORT(ASM, "dosya.asm")
LIBTYPE "yol/tip.library_type.json"
```

INCLUDE, başlık dosyasını kaynak metne katma; standart kütüphane başlıkları `include/modules/<ad>.uxmh` düzleminde yaşar ve derleyici yolu proje kökünden çözer. Yol güvenliği serttir: göreli yol zorunludur, sürücü harfi ve ../ kaçışı kabul edilmez; INCLUDE derinliği sınırlıdır. IMPORT, derleyiciye yerel dil dosyası tanıtır: C, C++ ve ASM dosyaları x64 hedefte bağlanır ve web hedeflerinde bilinçli olarak reddedilir — kural açık başarısızlıktır. LIBTYPE, kütüphane tipi manifestini dile kaydeder: manifestteki tip adı, yerleşik tipleri gölgeleyemez; tipin operatörleri ve dönüşümleri kütüphanenin sağlayıcılarıyla çalışır (Bölüm 11.9).

```basic
INCLUDE "include/modules/uxjson.uxmh"     ' kutuphane basligi
IMPORT(C, "native/uzayli.c")              ' yerel C dosyasi (x64 hedef)
LIBTYPE "types/rational.library_type.json" ' kütüphane tipi manifesti
```

## 4.9 DATA, READ ve RESTORE

```text
DATA sabit[, sabit ...]      (yalniz modul duzeyinde)
READ hedef[, hedef ...]
RESTORE [etiket]
```

DATA, program metninin içine gömülü sabit veri tablosudur: yalnız modül düzeyinde (rutin, sınıf veya MAIN gövdesi dışında) yazılır ve tüm öğeleri kaynak sırasıyla tek bir akışa katılır. Öğeler sayı, tırnaklı metin, TRUE/FALSE, CONST adı ya da sabit ifadedir; tırnaksız metin öğe olamaz. READ, akıştan sıradaki öğeleri alıp hedef değişkenlere yazar; hedef basit değişken, dizi elemanı veya alan olabilir. Dönüşümler daraltıcı değildir: tamsayı hedefe tamsayı öğesi aralık denetimle girer, ondalık öğe tamsayı hedefe hata sayılır, metin STRING hedefe serbest girer; akış tükenirse tanı kodu üretilir. RESTORE okuma işaretçisini başa ya da etiketle belirtilen DATA kümesine alır; etiket derleme zamanında çözülür, bilinmeyen etiket tanı verir.

```basic
' modul duzeyi
DATA 10, 20, 30
DATA "A", "B", "C"
MAIN
    DIM a AS I32
    DIM b AS I32
    DIM c AS I32
    DIM s AS STRING
    READ a, b, c
    READ s
    RESTORE
    READ a
    PRINT a; b; c; s
END MAIN
```

**Kullanım alanı —** DATA/READ kalıcı veri tabloları için esnek ama basit bir araçtır: soru bankaları, harf frekansları, başlangıç menüleri. Koleksiyonların (Bölüm 10.4) aksine DATA derleme zamanında bilinir, çalışma anında hiçbir ayırma maliyeti ödemez; bu yüzden sabit tablolar için DATA, değişken tablolar için LIST/DICT seçilir.

# Bölüm 5 — Komutlar II: Akış Denetimi

Akış komutları programın karar ve tekrar yapısını kurar: koşul (IF), çoklu seçim (SELECT CASE), sayaçlı döngü (FOR), koşullu döngü (WHILE, DO), koleksiyon dolaşımı (FOR EACH, DO EACH), akış atlama (GOTO, GOSUB), blok terki (EXIT, CONTINUE), durdurma (END) ve istisna yönetimi (TRY, CATCH, FINALLY, THROW, ASSERT). Her komutun blok ve tek satır biçimleri ayrıdır; blok biçimler iç içe girer ve END kelimesiyle kapanır.

## 5.1 IF: Koşul

```text
IF kosul THEN
  deyimler
[ELSEIF kosul2 THEN
  deyimler]
[ELSE
  deyimler]
END IF
IF kosul THEN deyim [ELSE deyim]     ' tek satir
```

IF blok biçiminde koşulu sınar, doğruysa THEN'den sonraki bloğu çalıştırır; ELSEIF zinciri sırayla denenir ve ilk doğru blok kazanır; hiçbiri değilse ELSE bloğu çalışır. Tek satır biçimi THEN'den sonra deyim ister: `IF x > 0 THEN PRINT "pozitif"`. Tek satırdan bloğa geçiş yalnız satır sonuna bağlıdır: THEN'den sonra satır sonuna kadar deyim varsa tek satır IF'tir. EXIT IF yalnız IF bloğu içinde geçerlidir ve bloktan çıkış yapar; IF dışında yazılan EXIT IF derleme hatasıdır.

```basic
IF puan = 100 THEN
    PRINT "tam puan"
ELSEIF puan >= 50 THEN
    PRINT "gecti"
ELSE
    PRINT "kaldi"
END IF
IF puan >= 90 THEN PRINT "pek iyi"
```

## 5.2 SELECT CASE: Çoklu Seçim

```text
SELECT CASE ifade
  CASE deger [, deger | alt TO ust | IS op ifade ...]
    deyimler
  [CASE ELSE
    deyimler]
END SELECT
```

SELECT CASE seçici ifadeyi bir kez değerlendirir ve CASE bloklarını sırayla sınar; ilk eşleşen blok çalışır ve diğerlerine hiç bakılmaz; hiçbiri eşleşmezse CASE ELSE çalışır. Bir CASE satırı üç karşılaştırma biçimi karıştırabilir: düz değer (virgülle çoklu), `alt TO üst` kapalı aralığı, ve `IS işleç ifade` ilişkisel sınaması; IS biçiminde virgülden sonra IS yeniden yazılabilir. Seçici string olabilir; string karşılaştırması sözlükbilimseldir (Bölüm 2.4).

```basic
SELECT CASE puan
    CASE 100
        PRINT "tam"
    CASE 85 TO 99
        PRINT "yuksek"
    CASE IS >= 50
        PRINT "gecti"
    CASE ELSE
        PRINT "kaldi"
END SELECT
```

## 5.3 FOR / NEXT: Sayaçlı Döngü

```text
FOR degisken = baslangic TO son [STEP adim]
  deyimler
NEXT [degisken]
```

FOR, sayacı başlangıç değerine kurar, her turun sonunda adım kadar ilerletir ve son değerini aşınca durur: pozitif adımda sayaç sondan büyük olunca, negatif adımda küçük olunca döngü biter. STEP verilmezse adım 1'dir; STEP 0 tanı hatasıdır. NEXT'ten sonra yazılan ad, FOR'un değişkeniyle harf duyarsız eşleşmek zorundadır; bu denetim, iç içe döngülerde NEXT'lerin yanlış çiftleşmesini derleme zamanında yakalar. Sayaç değişkeni döngü bittikten sonra son değeri korur.

```basic
FOR i = 1 TO 5
    PRINT i; " ";
NEXT i
PRINT
FOR i = 10 TO 1 STEP -2
    PRINT i; " ";
NEXT i
```

## 5.4 WHILE / WEND ve DO / LOOP

```text
WHILE kosul ... WEND
DO ... LOOP                         ' sonsuz
DO WHILE kosul ... LOOP            ' on kosullu
DO UNTIL kosul ... LOOP            ' on kosullu (ters)
DO ... LOOP WHILE kosul            ' arka kosullu
DO ... LOOP UNTIL kosul            ' arka kosullu (ters)
```

WHILE bloğu koşul doğruyken gövdeyi çalıştırır; kanonik temsili DO'dur, yani içinde EXIT ve CONTINUE kullanılabilir. DO/LOOP ailesinin beş biçimi iki noktadan seçim yapar: koşul giriş mi çıkış mı denensin (DO WHILE gövdeye hiç girmeyebilir; LOOP WHILE gövdeyi en az bir kez çalıştırır) ve doğru mu yanlış mı döndürsün (UNTIL koşulun tersiyle çalışır). Argümansız DO ... LOOP sonsuz döngüdür ve çıkış yolu yalnız EXIT, GOTO ya da program sonudur.

```basic
DIM sayac AS I32 = 0
DO WHILE sayac < 3
    sayac++
    PRINT sayac
LOOP
DO
    PRINT "en az bir kez"
LOOP UNTIL sayac >= 3
```

## 5.5 FOR EACH ve DO EACH: Koleksiyon Dolaşımı

```text
FOR EACH ogel [, indeks] IN kaynak
  deyimler
NEXT [ogel]
DO EACH ogel [, ikinci] IN kaynak[, ...]
  deyimler
LOOP
```

EACH dolaşımı kaynağın türüne göre kendini uyarlar ve bu uyarlamayı dilin çekirdeği yapar: dizide öğe; string/WSTRING'de Unicode kod noktası (ikinci değişken 0 tabanlı karakter sırası verir); LIST'te öğe ve 0 tabanlı sıra; DICT'te anahtar ve değer; SET'te üye. İkinci değişken sıra/anahtar tutar. Virgüllü ifade listesi yalnız skaler değer listesi olabilir: `FOR EACH v IN 1, 2, 3` üç değer üzerinde yineler; iterable kaynak adlarının virgüllü listede kullanımı derleme hatasıdır.

İki EACH komutunun farkı görünürlük anlaşmasıdır: FOR EACH döngüye girmeden önce kaynağın anlık görüntüsünü alır; gövdede koleksiyona ekleme/çıkarma yapılsa bile döngü görüntüden çalışır. DO EACH her yinelemede kaynağı canlı okur; gövde koleksiyonu değiştirdiyse sonraki yineleme değişikliği görür. Kural basittir: güvenli gezme FOR EACH, eşzamanlı değişiklikli gezme DO EACH.

```basic
DIM l AS LIST = ["ayse", "bora", "can"]
FOR EACH ad, i IN l
    PRINT i; ": "; ad
NEXT ad
DIM d AS DICT = {"elma": 3, "armut": 5}
FOR EACH anahtar, deger IN d
    PRINT anahtar; " -> "; deger
NEXT anahtar
FOR EACH harf, sira IN "abc"
    PRINT sira; harf
NEXT harf
```

## 5.6 GOTO, GOSUB ve Etiketler

```text
GOTO etiket
GOSUB etiket
etiket:      ' ya da sayi etiket: 100:
```

GOTO akışı etikete taşır; GOSUB etikete gidip RETURN'de geri döner ve eski BASIC'in alt yordam biçimidir. Etiket ad ya da sayıdır ve satır başında iki nokta ile yazılır. GOTO, yapısal akışın kapsayamadığı durum makinesi ve eski kaynak uyumu için vardır; modern kodda döngüden çıkmak EXIT, yordamdan çıkmak RETURN ile yapılır. GOSUB'un çağrı yığını üzerinde gerçek fonksiyon çağrısından farkı yoktur ama ad kapsamı kurmaz: parametre geçemez, yerel değişken açamaz.

## 5.7 EXIT ve CONTINUE

```text
EXIT [FOR | DO | WHILE | IF]
CONTINUE [FOR | DO | WHILE]
```

EXIT bulunduğu bloğu terk eder; hangi bloğu terk edeceği kelimeyle seçilir (EXIT FOR, EXIT DO, EXIT WHILE, EXIT IF) ya da argümansız yazılırsa en yakın döngüden çıkar. CONTINUE döngünün kalan gövdesini atlayıp sonraki yinelemeye atlar; FOR'da sayaç yine de ilerler. CONTINUE eşleşen döngü dışında derleme hatasıdır. EXIT IF yalnız IF bloğu içinde geçerlidir; bu ikili, iç içe bloklarda hangi bloğa söylendiğinin açık yazıldığı net bir dilbilgisi kurar.

```basic
FOR i = 1 TO 100
    IF i > 10 THEN EXIT FOR
    IF i MOD 2 = 0 THEN CONTINUE FOR
    PRINT i; " ";
NEXT i
```

## 5.8 END: Programı Durdurma

END deyimsiz yazılır ve programı anında bitirir; açık dosyalar, görevler ve konsol çalışma anının kapanış düzenine bırakılır. Blok kapanış kelimeleri (END IF, END SUB, END SELECT ...) ayrı komutlardır; tek başına END daima program sonudur.

## 5.9 TRY, CATCH, FINALLY, THROW ve ASSERT

```text
TRY
  deyimler
[CATCH hata
  deyimler]
[FINALLY
  deyimler]
END TRY
THROW ifade
ASSERT kosul [, ileti]
```

TRY gövdesinde fırlatılan hata CATCH'e düşer; CATCH'e bir değişken adı yazılabilir ve hata anında sistem hata alanlarını doldurur: __ERR_THROWN, __ERR_CODE, __ERR_LINE, __ERR_COL, __ERR_VALUE, __ERR_IS_STRING, __ERR_KIND, __ERR_MESSAGE, __ERR_ROUTINE, __ERR_VALUE_TYPE ve __ERR_VALUE_TEXT. Bu alanlar catch gövdesinde sorgulanır; CATCH değişkeni "hata yakalandı" bayrağını (1) taşır, hata kodu `__ERR_CODE` içindedir (tasarım ve altı motorda doğrulama: Kısım 4 §41, `tests/catch_ozel_degisken`). FINALLY bloğu, EXIT/GOTO isteği ya da bekleyen hata olsa bile sonuna kadar çalıştırılır; temizlik (dosya kapatma, kilit bırakma, tutamaç boşaltma) FINALLY'nin işidir. En az bir CATCH ya da FINALLY yazılmak zorundadır; yalnız TRY ... END TRY geçersizdir.

THROW bir hata fırlatır: değer sayıysa hata kodu olarak, metinse hata ileti olarak taşınır. ASSERT koşulu sınar; koşul yanlışsa "ASSERT failed" iletisi ve isteğe bağlı metinle hata fırlatır ve TRY bloklarında yakalanabilir. ASSERT, sözleşme denetimi için vardır: fonksiyonun girdi varsayımlarını ve döngü değişmezlerini kodun içine yazmayı sağlar. Ölümcül kilit tanıları (SELF_DEADLOCK, LOCK_DEADLOCK, TASK_WAIT_CYCLE) TRY ile yakalanmaz; bunlar kilit sisteminin kendi güvenlik kapanışıdır ve programı bilinçli olarak durdurur.

```basic
FUNCTION GuvenliBol(a AS F64, b AS F64) AS F64
    ASSERT b <> 0, "sifira bolme"
    RETURN a / b
END FUNCTION
TRY
    PRINT GuvenliBol(10, 0)
CATCH h
    PRINT "hata yakalandi: kod="; __ERR_CODE; " satir="; __ERR_LINE
FINALLY
    PRINT "temizlik kesin calisir"
END TRY
```

# Bölüm 6 — Komutlar III: Konsol, Dosya ve Süreç

Bu bölümün komutları programın dış dünyayla konuşan yüzüdür: konsola yazmak ve okumak (PRINT, INPUT, CLS, COLOR, LOCATE), dosya kanallarıyla çalışmak (OPEN, CLOSE, GET, PUT, SEEK) ve dış komut çalıştırmak (SHELL). Kanal modeli klasik BASIC'ten gelir: her açık dosya 1 ile 255 arası bir kanal numarasıyla temsil edilir ve tüm dosya komutları bu numaraya konuşur.

## 6.1 PRINT: Çıktı

```text
PRINT [ifade [{;|,} ifade]... [{;|,}]]
PRINT #kanal, ifade[{;|,} ifade]...
```

PRINT öğe listesini soldan sağa yazar. Ayraç davranışı ikili bir kuraldır: noktalı virgül (;) öğeleri bitişik yazar, virgül (,) öğeyi bir sonraki yazım bölgesine atlar; bölge genişliği 14 sütundur. Satır sonuna ayraç yazılırsa imleç yeni satıra geçmez ve bir sonraki PRINT aynı satırı sürdürür; ayraç yazılmazsa satır biter. Argümansız PRINT yalnız yeni satır basar.

Dosya biçimi `PRINT #kanal, ...` metni açık bir kanala yazar: virgül ayracı dosyaya TAB karakteri yazar (ekran bölgesi değil), sondaki ayraç satır sonu yazımını bastırır. Kanal numarası 1 ile 255 arasında olmalı ve OPEN ile açılmış olmalıdır. String ve sayı karışık yazılabilir; sayılar STR kurallarıyla metne çevrilir (Bölüm 9.10).

```basic
PRINT "Toplam: "; 3; "+"; 4
PRINT "sutun1", "sutun2"       ' ikinci ogel 14. sutuna atlanir
PRINT "satir sonu yok: ";
PRINT "ayni satirda devamm"
OPEN "rapor.txt" FOR OUTPUT AS #1
PRINT #1, "satir 1"
PRINT #1, "devam ";
PRINT #1, "ayni satir"
CLOSE #1
```

## 6.2 INPUT: Girdi

```text
INPUT [istem{;|,}] hedef[, hedef ...]
INPUT #kanal, hedef[, hedef ...]
INPUTF #kanal, hedef[, hedef ...]
```

INPUT kullanıcıdan satır okur. İlk ifade noktalı virgül ya da virgül izlerse istem olur ve ekrana yazılır; kalan hedefler okunan satırdan doldurulur. Her hedef bir değişken adıdır; STRING hedef satırı olduğu gibi alır, sayısal hedefler metni VAL/VALINT kurallarıyla sayıya çevirir. INPUT'un dosya biçimi #kanal'dan okur ve her hedef için bir satır çeker; INPUTF bu biçimin eş adıdır ve aynı yolu çalıştırır. Bu "hedef başına bir satır" kuralı, satır satır metin dosyası okumanın standart desenidir.

```basic
INPUT "adiniz: ", ad
INPUT "yasiniz: ", yas
PRINT ad; " "; yas
OPEN "isimler.txt" FOR INPUT AS #2
WHILE EOF(2) = 0
    INPUT #2, satir
    PRINT satir
WEND
CLOSE #2
```

## 6.3 OPEN ve CLOSE: Kanal Açma

```text
OPEN dosya-ifadesi FOR mod AS [#]kanal-ifadesi [LEN = ifade]
CLOSE [ [#]kanal[, [#]kanal ...] ]
```

**Tablo 6.1 — OPEN modları**

| Mod | Kısaltma | Davranış |
|---|---|---|
| `INPUT` | `IN, I` | yalnız okuma; dosya yoksa hata |
| `OUTPUT` | `OUT, O` | yalnız yazma; dosya sıfırdan kurulur |
| `APPEND` | `A` | yalnız yazma; dosya sonuna eklenir |
| `BINARY` | `BIN, B` | konumlu okuma/yazma; SEEK serbest |
| `RANDOM` | `RAND, R` | sabit kayıt uzunluklu okuma/yazma; LEN kullanılır (varsayılan 4) |

OPEN dosyayı seçilen modda açar ve kanala bağlar. Kanal yazımındaki # işareti isteğe bağlıdır. LEN yalnız RANDOM modda anlamlıdır: kayıt uzunluğunu belirler ve verilmezse 4 bayt seçilir. Mod dosyanın yetkisini de kesinleştirir: INPUT kanalı yalnız okur, OUTPUT/APPEND yalnız yazar, SEEK konumu yalnız BINARY ve RANDOM'da değiştirilebilir. Açık bir kanala ikinci OPEN tanı hatasıdır. Argümansız CLOSE bütün açık kanalları kapatır; kanal listeli CLOSE yalnız yazılanları kapatır. Program sonunda açık kalan kanallar çalışma anının kapanış düzenine bırakılır; yine de CLOSE'u açıkça yazmak okunur kodun alışkanlığıdır.

```basic
OPEN "veri.dat" FOR BINARY AS #3
SEEK #3, 1
PUT #3, 1, 42
CLOSE #3
OPEN "kayitlar.dat" FOR RANDOM AS #4 LEN = 16
PUT #4, 2, 777
GET #4, 2, okunan
CLOSE #4
```

## 6.4 GET ve PUT: Konumlu Okuma/Yazma

```text
GET [#]kanal[, konum][, bayt], hedef
PUT [#]kanal[, konum][, bayt], deger
```

GET kanaldan değer okur, PUT yazar. Üç yazım biçimi vardır: kanal+hedef (akım konumundan), kanal+konum+hedef (1 tabanlı konumdan) ve kanal+konum+bayt+hedef (bayan sayısıyla). Kanaldan sonra en çok üç argüman yazılabilir; fazlası derleyici tanısıdır. Konum 1 tabanlıdır: ilk bayt konum 1'dir. RANDOM modda bayt alanına 0 yazmak kayıt uzunluğu anlamına gelir; BINARY'de bayt sayısı okunacak/yazılacak uzunluktur. Hedef değişken adıdır ve okunan değer o tipe göre yorumlanır.

## 6.5 SEEK, LOF ve EOF

```text
SEEK [#]kanal[, konum]
LOF(kanal)   ' dosya uzunlugu (bayt)
EOF(kanal)   ' dosya sonu: -1, degilse 0
```

SEEK kanalın okuma/yazma konumunu değiştirir ya da konum verilmezse akım konumu durumunu güncelleyip sorgulama için hazırlar. Konum 1 tabanlıdır; 1'den küçük konum aralık hatasıdır. SEEK yalnız BINARY ve RANDOM modlarında izinlidir; INPUT/OUTPUT/APPEND kanallarında aralık dışı davranış tanı koduyla reddedilir — kural, metin modlarında konumun dosya sisteminin elinde olduğu, bayt konumlu modlarda ise programın elinde olduğudur. LOF kanalın açık dosyasının bayt uzunluğunu, EOF dosya sonuna gelinip gelinmediğini verir; EOF dosya sonunda -1, değilse 0 döndürür ve WHILE EOF(k)=0 deseninin temelidir.

## 6.6 CLS, COLOR ve LOCATE: Konsol Düzeni

```text
CLS
COLOR onplan, arkaplan
LOCATE satir, sutun
```

CLS ekranı temizler ve imleci başa alır; argüman almaz. COLOR yazım rengini kurar: ilk değer ön plan, ikinci arka plan renk indeksidir; iki ifade zorunludur. LOCATE imleci konumlandırır: önce satır, sonra sütun; her ikisi 1 tabanlıdır ve virgül zorunludur. Üçlü birlikte, metin tabanlı arayüzlerin klasik yazımını kurar: CLS ile temizle, LOCATE ile yerleş, COLOR ile vurgula, PRINT ile yaz.

```basic
CLS
COLOR 15, 1
LOCATE 1, 1
PRINT "uXBasic konsol paneli"
COLOR 11, 0
LOCATE 3, 1
PRINT "durum: hazir"
```

## 6.7 SHELL: Dış Komut Çalıştırma

```text
SHELL komut-ifadesi [NOWAIT] [TIMEOUT ifade] [RUNPATH ifade]
     [OUTPATH ifade] [ERRPATH ifade] [OUTVAR ad] [ERRVAR ad] [CODEVAR ad]
```

**Tablo 6.2 — SHELL seçenekleri**

| Seçenek | Alır | Etki |
|---|---|---|
| `NOWAIT` | yok | komutu arka planda başlatır, beklemaz |
| `TIMEOUT` | ifade | sınırı aşan komut 124 çıkış koduyla durdurulur |
| `RUNPATH` | ifade | komutu bu dizinde çalıştırır |
| `OUTPATH` | ifade | standart çıktıyı dosyaya yazar |
| `ERRPATH` | ifade | hata akışını dosyaya yazar |
| `OUTVAR` | değişken | standart çıktıyı değişkene atar |
| `ERRVAR` | değişken | hata akışını değişkene atar |
| `CODEVAR` | değişken | çıkış kodunu değişkene atar |

SHELL işletim sisteminin komut yorumlayıcısını çağırır. Çıktı yakalama iki yoldan gelir: dosyalara yazdırma (OUTPATH/ERRPATH) veya doğrudan değişkenlere alma (OUTVAR/ERRVAR); OUTVAR ve ERRVAR değişken adı alır, ifade değil. TIMEOUT verilen süre dolunca süreci durdurur ve çıkış kodu 124 olur; bu, komutun kendi çıkış kodlarından ayrılmıştır. RUNPATH komutun çalışma dizinini değiştirir. NOWAIT süreci başlatıp kontrolü hemen döndürür; uzun derlemeler ve sunucu benzeri süreçler için tasarlanmıştır.

```basic
DIM cikti AS STRING
DIM kod AS I32
SHELL "git status --short" OUTVAR cikti CODEVAR kod
PRINT "cikis kodu: "; kod
PRINT cikti
SHELL "uzun-islem --yarla" TIMEOUT 5 CODEVAR kod
IF kod = 124 THEN PRINT "zaman asimi"
```

# Bölüm 7 — Komutlar IV: Bellek ve Makine Dünyası

uXBasic'in bellek katmanı, klasik BASIC'te yok olan iki kavramı dile getirir: **iki bellek** ve **makine kapıları**. İki bellek kuralı şudur: VIRTUAL ön ekli erişimler derleyicinin sanal bellek kum havuzunda (sandbox) yaşar; NATIVE ön ekli erişimler gerçek süreç belleğinde yaşar. Makine kapıları (PEEK/POKE ailesi, MEMCOPY/MEMFILL, INLINE, CALL(DLL)) ise iki belleğin üzerinden bayt ve blok işlemleri yürütür. Katmanın bütün kararları tek bir otomatik kurala oturur: adres işaretçi tipli bir değerden geliyorsa NATIVE seçilir; adres düz sayıysa VIRTUAL seçilir.

## 7.1 VIRTUAL: Sanal Bellek Sandığı

```text
VIRTUAL ramBoyutu[, diskBoyutu]
```

VIRTUAL deyimi, programın sanal bellek sandığını kurar ya da yeniden kurar. Boyutlar tek sayı yazımıyla verilir ve K/M/G(/T) ekleri 1024 tabanlıdır: `VIRTUAL 2M, 16G` iki megabayt RAM ve on altı gigabayt disk yedekli genişleme açar. RAM boyutu 64K ile 2G aralığında olmalıdır; disk boyutu isteğe bağlıdır ve verildiğinde, RAM dolduğunda sayfalar diske taşınır. PEEK/POKE ön eksiz yazıldığında bu sandığa konuşur; adres hesapları 6502 tarzı dolaylı erişim desenleriyle (PEEKB(PTR(PEEKQ(p + x))) zincirleri) çalışır.

```basic
VIRTUAL 1M, 8G
POKE 4096, 7
PRINT PEEK(4096)          ' 7 (sanal bellekten)
DIM p AS PTR = VARPTR(a)
POKE NATIVE VARPTR(a), 5   ' gercek surec bellek
```

## 7.2 PEEK ve POKE Ailesi

```text
PEEK(addr) / PEEKB / PEEKW / PEEKD / PEEKQ        ' fonksiyon: 1/1/2/4/8 bayt oku
POKE addr, deger   |  POKEB|POKEW|POKED|POKEQ addr, deger   ' deyim
POKES addr, metin[, uzunluk]      ' metin yazar
PEEKS(addr, uzunluk)              ' metin okur
[NATIVE|VIRTUAL] oneki tum ailede gecerli
```

Aile adındaki genişlik harfi okunan/yazılan boyuttur: B bir bayt, W iki, D dört (PEEK/POKE dört baytlık öntanımlıdır), Q sekiz. Dönüş tipleri işaretsizdir: PEEKB U8, PEEKW U16, PEEKD U32, PEEKQ U64 üretir. NATIVE ya da VIRTUAL ön eki belleği seçer; ön ek yazılmazsa otomatik kural devrededir: adres PTR tipli ise NATIVE, düz sayı ise VIRTUAL. PEEKS/POKES metin bloklarıyla çalışır: POKES verilen adresten itibaren metni yazar, PEEKS verilen uzunlukta metin okur.

```basic
VIRTUAL 64K
POKEB 100, &HFF
PRINT PEEKB(100)          ' 255
POKEQ 200, 1234567890123
PRINT PEEKQ(200)
POKES 300, "uxbasic"
PRINT PEEKS(300, 7)       ' uxbasic
```

## 7.3 MEMCOPY ve MEMFILL: Blok İşlemleri

```text
MEMCOPYB|MEMCOPYW|MEMCOPYD|MEMCOPYQ hedef, kaynak, adet
MEMFILLB|MEMFILLW|MEMFILLD|MEMFILLQ adres, deger, adet
```

MEMCOPY ailesi kaynak bloğundan hedef bloğa genişlik başına kopyalar; adet, eleman sayısıdır (bayt değil). MEMFILL ailesi verilen adresten itibaren adet elemanı değere doldurur; negatif uzunluk tanı hatasıdır. Dizi adları doğrudan hedef/kaynak yazılabilir: düz dizi adı verilirse çalışma anı dizinin veri adresine çözülür ve işlem NATIVE belleğe zorlanır; çünkü dizilerin deposu daima gerçek bellektedir. Bu desen, büyük tabloları döngüsüz doldurmanın ve kopyalamanın kısa yoludur.

```basic
DIM a(9) AS I64
MEMFILLQ a, 7, 10          ' a(0)..a(9) = 7
DIM b(9) AS I64
MEMCOPYQ b, a, 10          ' tum diziyi kopyala
PRINT b(4)                 ' 7
```

## 7.4 SETNEWOFFSET, INC/DEC ve DELETE

```text
SETNEWOFFSET hedef, yeniAdres
INC ad  |  DEC ad  |  ad++  |  ad--
DELETE nesne
```

SETNEWOFFSET bir değişkenin adresini ve değerini yeni adrese taşır; düşük düzey bellek desenlerinde (tampon takas, başıboş hücre döşeme) kullanılır. INC/DEC ve ++/-- aynı yolu çalıştırır: değişkeni, dizi elemanını veya alanı bir artırır/azaltır; tamsayı sınıfı değerlerde 64 bit toplama yolu kullanılır, bu yüzden U64/I64 sayaçlar 2^31 sınırında takılmaz. DELETE bir sınıf örneğini yok eder: yıkıcı zinciri çağırır, değişkenin değerini ve adresini sıfıra çeker; DELETE'in hedefi sınıf ya da OBJECT tipli olmalıdır — başka tipe DELETE yazmak derleyici tanısıdır.

```basic
DIM tik AS I64 = 0
FOR i = 1 TO 1000000
    tik++                 ' 64 bit yol: tasma yok
NEXT i
DIM o AS nesne = NEW nesne(5)
DELETE o                   ' yikici zinciri calisir
```

## 7.5 INLINE: Yerel Kod Gövdesi

```text
INLINE (baslik) ... END INLINE
x64 ornegi: INLINE(x64, nasm, ABI=WIN64)
```

INLINE bloğu, x64 hedefte bloğuna ham makine dili gövdesi katar: başlık hedefi ve ABI politika dizesini taşır, gövde derleyicinin yan dosya (.asm) olarak yazdığı yerel bloğa iner. Çağrı düzeni sabittir: bloğa girişte rcx paylaşılan bellek adresini (BYREF), rdx boyutunu (BYVAL) taşır; politika dizesi ABI=WIN64, PRESERVE (korunacak yazmaç listesi), STACK ve SHADOW değerlerini içerebilir. INLINE x64 hedefe özgüdür: JS ve WASM hedeflerinde kapalı başarısızlıkla reddedilir ve yorumlayıcıda yerel yürütme bilinçli olarak çalıştırılmaz. Bu, tek kaynak çoklu hedef ilkesinin doğal sonucudur: ham makine kodu ancak makine hedefinde anlam taşır.

```basic
INLINE(x64, nasm, ABI=WIN64;PRESERVE=rbx,rsi,rdi;STACK=16;SHADOW=32)
    ' ham nasm govdesi: paylasilan 64K bellek uzerinde calisir
END INLINE
```

## 7.6 CALL ve CALL(DLL)/CALL(API): Dış Dünya Kapısı

```text
CALL ad[(arg...)]                    ' rutin cagrisi
CALL(DLL, "lib.dll", "sembol" [, konvansiyon] [, arg...])
CALL(DLL, "lib.dll", "sembol", "<donus>", [konvansiyon], ["<tip listesi>",] arg...)
CALL(API, "sembol", ...)             ' .dll eki otomatik eklenir
konvansiyon: CDECL | STDCALL
donus: VOID I32 U32 I64 U64 F64 PTR STRPTR BYREF BYVAL
```

CALL iki dünyanın kapısıdır. İlk biçimi program içi rutinleri çağırır. DLL/API biçimleri yerel kütüphane çağırır: kitaplık dosyası, sembol ve imza zorunludur; dönüş belirteçleri sekizlilikten işaretçiye kadar listede sayılır; tip listesi stringi ("I32,I32" gibi) gerçek argüman sayısıyla uyuşmak zorundadır; çalışma anına en çok on argüman taşınır. BYREF imza girdisi adreslenebilir bir değişken ister — DLL'in yazacağı sonuç o değişkene iner. CDECL varsayılan çağrı düzenidir; STDCALL Windows API'sinin yazımıdır. API yazımı, uzantısız sembol adlarına .dll eki ekleyerek kısa yazım sağlar. İmza stringi "STRPTR->I32" gibi ok-yaz biçiminde de yazılabilir.

```basic
' yuksek duzey: DECLARE ile
DECLARE FUNCTION BeepW CDECL LIB "kernel32.dll" ALIAS "Beep" (BYVAL f AS U32, BYVAL d AS U32) AS I32
' dusuk duzey: CALL(DLL) ile dogrudan
DIM r AS I32
r = CALL(DLL, "kernel32.dll", "Beep", I32, CDECL, "U32,U32", 800, 300)
IF r <> 0 THEN PRINT "bip caldi"
```

## 7.7 RANDOMIZE: Rastgele Tohum

```text
RANDOMIZE [tohum]
```

RANDOMIZE rastgele sayı üretecinin tohumunu kurar. Tohum verilirse üretici o değerle başlar; verilmezse zaman tohumu kullanılır. Rastgele motoru tüm hedeflerde aynı üreteçle (xoshiro256**, SplitMix64 tohumlama) çalışır: aynı tohum aynı diziyi verir ve bir programın rastgele akışı hedefler arası tekrarlanabilirdir. Tohum verilmeden çalıştırılan program her çalıştırmada aynı diziyi üretir — testlerin deterministik kalması için bilinçli bir tercihtir. SPAWN ile açılan her görev, ebeveynin üreticisinin sıradaki değeriyle tohumlanır; böylece görevler arasında dizilerin çakışması engellenir (Bölüm 8.6).**

```basic
RANDOMIZE 42
FOR i = 1 TO 3
    PRINT RND          ' her calistirmada ayni uc deger
NEXT i
RANDOMIZE              ' zaman tohumu: her calistirma farkli
```

# Bölüm 8 — Komutlar V: Eşzamanlılık

uXBasic'in eşzamanlılık katmanı dört görev türü, bir slot tablosu ve bir görev tutamacı tipi üzerine kurulur: EVENT, PIPE, THREAD ve PARALEL tanım blokları iş birimlerini bildirir; SLOT tablosu (0..255) tetikleme noktalarını bağlar; SPAWN görevi başlatır ve TASK tutamacı döndürür; LOCK/UNSAFE paylaşılan veriyi korur. Katmanın büyük resmi şudur: TRIGGER THREAD Worker(i) yazmak on bin işletim sistemi is parçacigi acmaz; tanımlar görev tablolarına yazılır ve çalışma, tablolardaki bağlara göre düzenlenir.

## 8.1 Görev Tanım Blokları: EVENT, PIPE, THREAD, PARALEL

```text
EVENT ad[(param...)] [, slot-id]  ... END EVENT
PIPE  ad[(param...)] [AS DonusTipi] [, slot-id] ... END PIPE
THREAD ad[(param...)] [AS DonusTipi] ... END THREAD
PARALEL ad[(param...)] [AS DonusTipi] ... END PARALEL
```

Dört tanım bloğu aynı biçimi paylaşır; fark anlamsal rollerindedir. EVENT sonuç üretmeyen eşzamansız bildirimdir: tetiklendiğinde çalışır, değer döndürmez. PIPE değer üreten görevdir: `AS` ile bildirilen dönüş tipi FUNCTION'daki gibi çalışır ve RETURN değeri PIPE'ın sonucu olur. THREAD ve PARALEL, SPAWN ile eşzamansız başlatılabilen yürütme birimleridir; PARALEL adı Türkçe dilin katkısıdır ve paralel işletim niyetini başlıktan okunur yapar. Başlıkta birden çok slot kimliği verilebilir; ilk başlık argümanı slot kimliği olarak okunur. Görev gövdeleri iç içe tanımlanabilir ve özyinelemeli tetiklenebilir.

```basic
THREAD Hesapla(n AS I32) AS I64
    DIM t AS I64 = 0
    FOR i = 1 TO n
        t += i
    NEXT i
    RETURN t
END THREAD
PIPE Adlandir(s AS STRING) AS STRING
    RETURN "sayin " + s
END PIPE
```

## 8.2 SLOT: Bağlantı Tablosu

```text
SLOT tur adet                 ' kapasite: SLOT EVENT 4, SLOT THREAD <U8 8>
SLOT                          ' tablo baslangici
  slot-ad kimlik ON|OFF [tur] hedef
END SLOT
SLOT ad ON|OFF                ' tek slot ac/kapa
```

SLOT, tetikleme noktalarının evrensel tablosudur ve 0..255 numaralı sabit bağlama hücrelerinden oluşur. Kapasite biçimi tür başına kaç hücre ayırılacağını bildirir; <U8 8> yazımı sekiz bitlik kimlik boyutuyla birlikte sayı verir. Tablo biçimi satır satır bağ yazar: her satırda slot adı, kimlik, aç/kapa durumu ve hedef görev türüyle adı bulunur. Tek slot biçimi bir hücreyi açar ya da kapatır. SLOT sayısı görev sayısı değildir; SLOT bir yönlendirme noktasıdır — aynı hedefe birden çok slot, aynı slota birden çok aç/kapa turu bağlanabilir.

```basic
SLOT EVENT 4
SLOT THREAD <U8 8>
SLOT
  giris 1 ON EVENT  GirdiIsle
  timer 2 ON THREAD ZamanBas
  cikis 3 OFF PIPE  CiktiYaz
END SLOT
```

## 8.3 ON, OFF ve TRIGGER

```text
ON  tur hedef-ifade [SLOT [<I8|U8>] deger]
OFF tur hedef-ifade [SLOT [<I8|U8>] deger]
TRIGGER hedef[, veri...]        ' kisa bicim
TRIGGER tur hedef[, veri...]    ' acik bicim
```

ON bir slot girişini etkinleştirir, OFF pasifleştirir; tur olarak EVENT, PIPE, THREAD veya PARALEL yazılır ve SLOT eki hedef hücreyi seçer: `ON THREAD Worker SLOT <U8 0>`. TRIGGER görevi tetikler: kısa biçimde hedef slot tablosundan çözülür, açık biçimde türle birlikte yazılır; veri argümanları hedefin parametrelerine iner. Üç komut birlikte olay güdümlü yapıyı kurar: SLOT tablosu yerleşimi, ON/OFF açma kapanmayı, TRIGGER akışı başlatır.

```basic
ON THREAD Hesapla SLOT <U8 0>
TRIGGER THREAD Hesapla, 100
OFF THREAD Hesapla SLOT <U8 0>
```

## 8.4 SPAWN, TASK ve TASKGROUP

```text
DIM t AS TASK OF DonusTipi = SPAWN GorevAdi(arg...)
DIM g AS TASKGROUP
```

SPAWN, adlandırılmış bir THREAD ya da PARALEL görevini eşzamansız başlatır ve TASK tutamacı döndürür; SPAWN'un hedefi metot/nokta çağrısı olamaz — görev adı düz bir tanım adıdır. TASK OF tip yazımı, tutamacın sonuç tipini bildirir ve SPAWN'ın dönüşü o tipe çevrilir. TASK bir sayı değildir: aritmetik yapamaz, başka tipe çevrilemez; durumları PENDING, RUNNING, DONE, ERROR ve CANCELLED'tir.

**Tablo 8.1 — TASK ve TASKGROUP üyeleri**

| Üye | Anlam |
|---|---|
| `t.STATUS` | görevin durumu: PENDING / RUNNING / DONE / ERROR / CANCELLED |
| `t.WAIT()` | görevin bitmesini bekler |
| `t.RESULT` | görevin dönüş değeri; ERROR/CANCELLED durumunda okumak hatayı çağıran yere taşır |
| `t.JOIN()` | bekler ve sonucu döndürür |
| `t.CANCEL()` | görevi iptal eder |
| `t.ERRORTEXT` | hata durumunda ileti metni |
| `g.ADD(t)` | görevi kümeye ekler |
| `g.JOIN()` | kümedeki bir görevi bekler |
| `g.JOINALL()` | kümenin tamamını bekler |

```basic
DIM t AS TASK OF I64 = SPAWN Hesapla(100000)
DIM g AS TASKGROUP
' ... baska gorevler baslatilir ve g.ADD ile eklenir ...
PRINT t.STATUS            ' RUNNING
PRINT t.JOIN()            ' sonuc: 5000050000
TASKGROUP Koşu
    Koşu.ADD(SPAWN Hesapla(100))
    Koşu.ADD(SPAWN Hesapla(200))
    Koşu.JOINALL()
END TASKGROUP
```

**Not —** Bir görevin sonucunu ERROR veya CANCELLED durumundayken okumak, hatayı SPAWN çağıran akışa taşır: görev içinde fırlatılan TRY yakalanabilir hatalar kaybolmaz, JOIN/RESULT noktasında yeniden fırlatılır. Görevler arasında bekleme çevrimleri tanı koduyla (TASK_WAIT_CYCLE) bildirilir ve ölümcül sayılır.

## 8.5 LOCK ve UNSAFE: Paylaşılan Veri

```text
LOCK hedef[, hedef ...]
  deyimler
END LOCK
UNSAFE
  deyimler
END UNSAFE
```

LOCK bloğu, gövdesini seçilen hedeflerin kilidiyle çalıştırır: hedef değişken adı, MUTEX tutamacı ya da ayrılmış CONSOLE kimliği olabilir. Kilider sıralı alınır (lockOrder) ve tekilleştirilir; her çıkış yolunda (RETURN, EXIT, GOTO, hata, THROW) bırakılırlar — bloktan çıkışın her olasılığı kilsiz bırakmaz. Aynı görev ikinci kez aynı kilidi almak isterse SELF_DEADLOCK, iki görev çapraz beklerse LOCK_DEADLOCK tanısı üretilir; bunlar TRY ile yakalanmaz. Gövde deyimleri başka görevin kilitli verisine değiyorsa otomatik deyim kilidi devreye girer. Son kilit bırakıldığında kilidi bekleyen ertelenmiş görevler boşaltılır. UNSAFE bloğu, korumasız erişimi bilinçli beyan eder: gövdeyi kilitsiz çalıştırır ve yazar, optimizasyonu kendi üstlenir.

```basic
DIM bakiye AS I64 = 100
DIM kilit AS MUTEX
THREAD Havale(tutar AS I64)
    LOCK bakiye
        bakiye -= tutar
    END LOCK
END THREAD
UNSAFE
    PRINT bakiye          ' tek okuma: kilit gereksiz bilincli secim
END UNSAFE
```

## 8.6 Ortak Veri ve ATOMIC

Görevler arasında veri paylaşımının üç yolu vardır ve artan koruma sırasıyla sıralanır: UNSAFE bloklarla korumasız erişim; LOCK bloklarıyla bölge kilitleme; ve ATOMIC değişkenlerle tekil işlem güvenliği. `DIM ATOMIC sayac AS I64` bildirimi, değişkene LOAD, STORE, ADD, SUB, EXCHANGE ve CAS üye fonksiyonlarını bağlar: `sayac.ADD(1)` tek işlemde artırır, `sayac.CAS(eski, yeni)` karşılaştır-ve-değiştir yapar ve başarıyı I32 olarak döndürür. Sayaçların çoğu için ATOMIC, LOCK'tan hem kısa hem güvenlidir; birden çok değişkenin tutarlılığını korumak gerekirse LOCK bölgesi doğru araçtır.

```basic
DIM ATOMIC tik AS I64 = 0
THREAD SayacIs()
    FOR i = 1 TO 1000
        tik.ADD(1)        ' atomik artirma
    NEXT i
END THREAD
```

# Bölüm 9 — Yerleşik Fonksiyonlar

Bu bölüm dilin çekirdeğinde gelen yerleşik fonksiyonları kategorisi kategorisi listeler. Her girdi imza ve davranış verir; davranış açıklamaları kaynaktaki gerçek kurallardır ve üç yuvarlama kuralı, metin ölçüleri ve aralık kontrolleri burada yazılıdır. Kütüphane fonksiyonları bu bölümde değildir: onlar Bölüm 13'te kütüphane başlıklarıyla birlikte anlatılır.

## 9.1 Matematik Fonksiyonları

**Tablo 9.1 — Matematik**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `ABS(n)` | işlenene göre | mutlak değer; float işlende float, tamsayı işlende tamsayı döner |
| `SGN(n)` | I32 | işaret: -1, 0, +1 |
| `SQR(n) / SQRT(n)` | F64 | karekök; SQRT eş adıdır; negatif argüman tanı hatası |
| `SIN(n), COS(n), TAN(n)` | F64 | trigonometri; açılar radyan |
| `ATN(n)` | F64 | arctanjant |
| `EXP(n)` | F64 | e üzeri n |
| `LOG(n)` | F64 | doğal logaritma; n <= 0 tanı hatası |

```basic
PRINT SQR(16)          ' 4
PRINT SIN(0)           ' 0
PRINT LOG(EXP(1))      ' 1
PRINT ABS(-2.5)        ' 2.5
PRINT SGN(-9)          ' -1
```

## 9.2 Sayı Dönüşümü ve Yuvarlama

**Tablo 9.2 — Dönüşüm**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `INT(n)` | I32 | aşağı yuvarla (floor): INT(-3.7) = -4 |
| `FIX(n)` | I32 | sıfıra doğru kes: FIX(-3.7) = -3 |
| `CINT(n)` | I32 | en yakına yuvarla, .5'te çift tarafa (banker's): CINT(2.5)=2, CINT(3.5)=4 |
| `CLNG(n)` | I32 sınıfı | CINT ile aynı kural, 64 bitlik ara yuvarlama |
| `CDBL(n)` | F64 | çift duyarlıklıya çevir; tam değer korunur |
| `CSNG(n)` | F32 | tek duyarlıklıya çevir; F32 hassasiyetine yuvarlanır |
| `VAL(s)` | F64 | metnin başındaki sayıyı okur (S-737, altı motorda aynı kural): baştaki boşluklar atlanır; `&H1F`, `&O17`, `&B101` önekleri 64 bitte işaretli okunur (`&HFFFFFFFFFFFFFFFF` = −1, `&HFFFFFFFF` = 4294967295); aksi halde `[+-]rakam[.rakam][e\|E\|d\|D[+-]rakam]` (`"1d2"` = 100); okunacak sayı yoksa 0 (`"ic"`, `"0x1F"` → 0, `"12abc"` → 12). `"inf"`/`"nan"` (büyük/küçük harf fark etmez, öncesinde boşluk ya da işaret olsa da) sayı değildir → 0, altı motorda aynı (Mete kararı K9, `tests/val_taban_oneki/val_sonsuz`); `"1.#INF"` gibi basamakla başlayan metin basamaktan sonra kesilir (→ 1); tam sayı değeri ve \|x\| < 9e18 ise tamsayı olarak taşınır |
| `I8..F64, PTR(x)` | bildirilen tip | açık tip dönüşümü: değer hedef tipe daraltılır/genişletilir; float→int kesme |

Tip dönüşümü çağrıları (I64(x), F64(x) ...) tek bir ortak tablo üzerinden çalışır: hangi yazımı seçerseniz seçin aynı yola iner. Genel değer→tamsayı dönüşümü kesmedir; yuvarlamak isteyen önce CINT/CLNG/INT kullanır. Bu üçlü ayırımın (Bölüm 2.6) fonksiyonlarla tip çağrılarından ayrı tutulması, dönüşüm davranışını çağrı başına okunur kılar.

`CINT`, `CLNG`, `CSNG`, `CDBL` ve `FIX` sayı dönüştürür, metin okumaz (S-738, Mete kararı 2026-11-06; `INT` zaten bir tip adı gibi çalıştığı için metni baştan reddediyordu, `FIX` onun kardeşi olarak aynı kurala bağlandı): metin türünde (STRING / WSTRING) bir argüman altı motorda aynı derleme hatasıdır (`type: CDBL converts numbers, not text (the operand must be numeric, Boolean or a pointer); use VAL(text) to read a number from a string`). Aynı kural `DIM a(CINT("3"))` ve `REDIM` sınırlarında da geçerlidir. Sayısal işlevler de metin almaz (S-739, Mete kararı 2026-11-08): `ABS`, `SIN`, `COS`, `TAN`, `ATN`, `LOG`, `EXP`, `SQR`, `SQRT` ve `SGN` metin türünde bir argümanı aynı biçimde derleme zamanında reddeder (`type: SQR takes a number, not text ...`; `SQRT` ayrıştırıcıda `SQR`'nin takma adına çevrildiği için `SQRT` iletisinde de `SQR` yazar). Metinden sayı okumak için yine `VAL` kullanılır: `SQR(VAL(s))`, `ABS(VAL("-4.5"))`. Bu on ad ayrılmış anahtar sözcüktür; değişken, dizi ya da işlev adı olarak tanımlanamaz (`tests/matematik_metin_reddi`). Hata hiç çalışmayan bir dalda ya da hiç çağrılmayan bir SUB içinde de derleme zamanında verilir. Metinden sayı okumanın tek yolu `VAL`'dır: `CDBL(VAL(s))`, `CINT(VAL("&H1F"))`. Sayı, Boolean, işaretçi ve türü belirsiz (OBJECT) argümanlar değişmeden çalışır (`tests/donusum_metin_reddi`).

## 9.3 Metin Fonksiyonları

**Tablo 9.3 — Metin**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `LEN(s)` | I32 | bayt uzunluğu (UTF-8) |
| `CPLEN(s, konum)` | I32 | konumdaki UTF-8 kod noktasının bayt genişliği (1-4) |
| `LEFT(s, n) / RIGHT(s, n)` | STRING | sol/sağdan n bayt; n < 0 sıfır sayılır |
| `MID(s, bas[, uzun])` | STRING | 1 tabanlı başlangıç; baş < 1 hata; uzun eksikse sonuna kadar |
| `INSTR([bas,] saman, igne)` | I32 | eşleşme konumu (1 tabanlı); bulunamazsa 0; 2 argümanda baş=1; baş < 1 → 1 |
| `UCASE(s) / LCASE(s)` | STRING | ASCII büyük/küçük dönüşümü |
| `LTRIM / RTRIM / TRIM(s)` | STRING | boşluk kırpar |
| `SPACE(n)` | STRING | n boşluk; n < 0 hata |
| `STRING(n, kod \| metin)` | STRING | kod (0-255) ya da verilen metnin ilk karakterinden n kopya |
| `CHR(kod)` | STRING | 0-255 kodu bayta çevirir; aralık dışı tanı hatası |
| `ASC(s)` | I32 | ilk baytın kodu; boş metin tanı hatası |
| `HEX(n) / OCT(n) / BIN(n)` | STRING | taban dönüşümü; negatif sayı 64 bit ikiye tümleyen gösterim: HEX(-1) = "FFFFFFFFFFFFFFFF" |

```basic
PRINT LEFT("uXBasic", 2)        ' uX
PRINT MID("uXBasic", 3, 3)      ' Bas
PRINT INSTR("uXBasic", "Basic") ' 3
PRINT HEX(255)                  ' FF
PRINT BIN(5)                    ' 101
PRINT TRIM("  bos ") + "|"     ' bos|  (birlestirme + ile yapilir)
```

## 9.4 Bellek ve İşaretçi Fonksiyonları

**Tablo 9.4 — Bellek/işaretçi**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `VARPTR(değişken)` | PTR | değişkenin gerçek adresi; ad bir tanıtıcı olmalıdır |
| `SADD(metin)` | PTR | string'in sabitlenmiş veri adresi; STRING dışı argüman hata |
| `LPTR(etiket) / CODEPTR(rutin)` | PTR | kod adresi; yerel x64 hedefte gerçek kod adresine çözülür |
| `SIZEOF(tip \| dizi)` | I32 | tipin ya da dizinin toplam bayt boyutu; sabit sınırı olmayan dizide derleyici tanısı |
| `OFFSETOF(tip, "alan yolu")` | I32 | kayıt alanının ofseti; noktalı yol iç içe alanlara iner |
| `PEEK(addr) / PEEKB/W/D/Q` | U8..U64 | Bölüm 7.2'deki genişlik kuralı; dönüş işaretsizdir |
| `PEEKS(addr, uzun)` | STRING | adresten uzun bayt metin okur |

```basic
DIM n AS I32 = 42
DIM p AS PTR = VARPTR(n)
PRINT PEEKD(p)             ' 42
PRINT SIZEOF(F64)          ' 8
TYPE Nokta
    x AS F64
    y AS F64
END TYPE
PRINT SIZEOF(Nokta)        ' 16
PRINT OFFSETOF(Nokta, "y") ' 8
```

## 9.5 Koleksiyon ve Nesne Fonksiyonları

**Tablo 9.5 — Koleksiyon/nesne**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `LIST_NEW()` | LIST | boş liste açar |
| `LISTLEN(l)` | I32 | öğe sayısı |
| `LISTGET(l, i)` | değer | i konumundaki öğe; sınır dışı tanı hatası |
| `LISTSET(l, i, v)` | BOOL | i konumuna yazar |
| `LISTADD(l, v)` | BOOL | sona ekler |
| `LISTREMOVE(l, i)` | BOOL | i konumundakini çıkarır |
| `LISTCLEAR(l)` | BOOL | listeyi boşaltır |
| `DICT_NEW() / DICTLEN / DICTHAS / DICTGET / DICTSET / DICTCLEAR` | — | sözlük fonksiyonları; anahtar STRING; ekleme sırası korunur |
| `SET_NEW() / SETLEN / SETHAS / SETADD / SETREMOVE / SETCLEAR` | — | küme fonksiyonları; üye STRING; SETADD tekrar üyeyi sessizce es geçer |
| `INSTANCEOF(o, sınıf)` | BOOL | nesne verilen sınıftan ya da ondan türeyen sınıftan mı |
| `LBOUND(d[, boyut]) / UBOUND(d[, boyut])` | I32 | dizi alt/üst sınırı; boyut 1 tabanlı, varsayılan 1 |

```basic
DIM l AS LIST = LIST_NEW()
LISTADD(l, "a")
LISTADD(l, "b")
PRINT LISTLEN(l)           ' 2
PRINT LISTGET(l, 1)        ' b
DIM s AS SET = SET_NEW()
SETADD(s, "x")
SETADD(s, "x")             ' tekrar: es gecilir
PRINT SETLEN(s)            ' 1
```

## 9.6 Konsol Girişi: INKEY ve GETKEY

INKEY tuş kuyruğundan tuşu beklemeksizin çeker ve kodunu (0-255) döndürür; kuyruk boşsa 0 döner. İkinci argüman değişken adı olmalıdır ve tuş varsa 1, yoksa 0 yazılır: `tus = INKEY(1, var)`. GETKEY argümansızdır ve bir tuş kuyruğu bekleyerek okur: yerel x64 hedefte konsol engelleyici modda çalışır. İkisinin ayırımı oyun döngülerinin klasik desenidir: GETKEY menüde ve metin girişinde, INKEY her karede kuyruğu boşaltarak animasyonun akışını korur.

```basic
' oyun dongusu deseni
DO
    DIM t AS I32 = INKEY(1)
    IF t = 27 THEN EXIT DO        ' ESC
    ' kare cizimi...
LOOP
```

## 9.7 Dosya Fonksiyonları

LOF(kanal) açık kanalın dosyasının bayt uzunluğunu verir; kanal 1-255 aralığında ve açık olmalıdır, değilse tanı hatasıdır. EOF(kanal) dosya sonunda -1, değilse 0 döndürür. İkisi birlikte "boyutu bilinmeyen dosyayı sonuna kadar oku" desenini kurar (Bölüm 6.2'deki INPUT # deseni). SEEK fonksiyon/durum biçimi Bölüm 6.5'te anlatılmıştır: 1 tabanlı konum ve BINARY/RANDOM sınırı oradaki kurallarla çalışır.

## 9.8 Zaman ve Rastgele

**Tablo 9.6 — Zaman/rastgele**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `TIMER` | F64 | gece yarısından itibaren saniye (klasik BASIC anlamı) |
| `TIMER(birim)` | F64 | birim ölçeğinde süreyi ölçer: ns, us, ms, s, min, h, day, year |
| `TIMER(bas, son, birim)` | F64 | (son - bas) × birim katsayısı |
| `RND` | F64 | [0,1) aralığında yeni değer; üretici xoshiro256, tüm hedeflerde aynı |
| `RND(x) x<0` | F64 | x ile yeniden tohumlayıp yeni değer |
| `RND(x) x=0` | F64 | son değeri tekrarlar |
| `RND(x) x>0` | F64 | yeni değer (klasik QBasic anlamı) |

RND'nin tekrarlanabilirlik sözleşmesi Bölüm 7.7'de verilmişti: aynı tohum aynı dizi; tohum verilmeyen program da aynı diziyle başlar. Bu, bir simülasyonun ya da prosedürel üretimin hedefler arasında birebir aynı sonucu vermesini sağlar — motorlar arası eşliğin (parity) sayısal bir garantisi olarak tasarlanmıştır. RANDOMIZE'ın görev başına tohumlama kuralı, SPAWN ile açılan her görevin kendi dizisini kurmasını sağlar.

```basic
DIM bas AS F64 = TIMER("ms")
' ... is ...
PRINT "gecen sure: "; TIMER(bas, TIMER("ms"), "ms"); " ms"
```

## 9.9 Büyük Sayı Fonksiyonları

**Tablo 9.7 — Büyük sayı**

| Fonksiyon | Dönüş | Davranış |
|---|---|---|
| `BIGINIT(kind, değer[, hass])` | EXTERNAL_BIG | genel kurucu; kind: BIGI, BIGF, BIGD, BALL; hassasiyet BIGI'da gerekmez, diğerlerinde > 0 olmalı |
| `BIGF(değer[, hass])` | EXTERNAL_BIG | ikili kayan nokta; varsayılan 256 bit |
| `BIGD(değer[, hass])` | EXTERNAL_BIG | ondalık; varsayılan 80 hane |
| `BALL(değer[, hass])` | EXTERNAL_BIG | kapsayıcı tip; varsayılan 256 bit |
| `EXTFP(x) / FP80(x)` | EXTERNAL_BIG | 80 bitlik BIGF kurar |
| `FP128(x)` | EXTERNAL_BIG | 128 bitlik BIGF kurar |
| `BIGI / BIGINT` | EXTERNAL_BIG | sınırsız tamsayı |

Büyük sayı aritmetiği operatörlerle yazılır: +, -, *, /, \, MOD ve karşılaştırmalar EXTERNAL_BIG tutamaçlarında çalışır. Kural ikisidir: iki tutamacın kind'ı aynı olmalıdır (BIGF ile BIGD karışamaz) ve sonucun hassasiyeti işlenenlerin en büyüğüdür. BIGINIT çalışma anının büyük sayı motorunu (GMP/MPFR tabanlı yerel kütüphane) yükler; değerler metne STR ile yazdırılır ve karşılaştırma tek bir orta yol üzerinden kıyaslanır. Bellek yönetimi motorun sorumluluğudur; programcı tutamaçları diğer değerler gibi atar, kopyalar ve döndürür.

```basic
DIM pi AS BIGD = BIGD("3.14159265358979323846264338327950288", 80)
DIM r AS BIGD = BIGD("1e30", 80)
PRINT pi * r * 2          ' cember cevresi, 80 hane hassasiyetle
DIM f AS BIGINT = BIGINIT("BIGI", "20")
PRINT f * 19 * 18 * 17 * 16 * 15 * 14 * 13 * 12 * 11 * 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1
```

## 9.10 Sayı→Metin Kuralları: STR

STR sayıyı metne çevirir ve biçimi tek bir kaynaktan gelir: kayan nokta için %%16g (F32 için %%7g) anlamlı basamak yazımı; gereksiz sıfır yazılmaz ("100.0" → "100"); üs varsa en az iki hane; sonsuz, NaN ve -0 için ayrı yazımlar tanımlıdır. PRINT'in içinde sayılar aynı kurala iner. Bu tek-kaynak kural, aynı sayının konsolda, dosyada ve web hedefinde aynı görünmesini garanti eder — çıktı eşliğinin (output parity) temelidir.

# Bölüm 10 — Veri Yapıları

Veri yapısı, birden çok değerin tek bir düzen altında yaşamasıdır. uXBasic'in bu katmanında beş araç vardır ve her biri farklı bir sorunun cevabıdır: TYPE, kendi tipinizi tanımlar; STRUCT ve UNION, bellek düzeni C düzeyinde belli kayıtlar kurar; ENUM, adlandırılmış sabit kümesi verir; ARRAY, aynı tipten eleman sırası; LIST/DICT/SET, büyüyen koleksiyonlar. Bu bölümün sonunda hangi aracın hangi iş için seçileceği tablosu (10.6) tüm kararları tek bakışta özetler.

## 10.1 TYPE: Kayıt

```text
TYPE Ad
    alan[(sinir...)] AS Tip
    ...
END TYPE
```

TYPE, alanlarından oluşan bir kayıt tipi tanımlar. Alan bildirimi DIM'in tek-bildirimci biçimidir: ad, isteğe bağlı dizi sınırı ve AS Tip. TYPE, dilin yerleşik düzeni (ABI UX) ile yerleşir: alanlar bildirim sırasına dizilir, her alan kendi tipinin hizasına yuvarlanır, kayıt boyutu en büyük hizaya yuvarlanır. TYPE içinde kayıt alanı (başka bir TYPE) olabilir; dizi alanı olabilir. Değerler atamayla alan alan kopyalanır; kayıt, değer tipidir.

```basic
TYPE Nokta
    x AS F64
    y AS F64
END TYPE
DIM p AS Nokta
p.x = 3.0
p.y = 4.0
PRINT SQR(p.x * p.x + p.y * p.y)   ' 5
PRINT SIZEOF(Nokta)                 ' 16
```

## 10.2 STRUCT ve UNION: Bellek Düzeni Belli Kayıtlar

```text
STRUCT Ad [ABI C] [PACK n] [ALIGN n] ... END STRUCT
UNION  Ad [ABI C] [PACK n] [ALIGN n] ... END UNION
```

STRUCT, TYPE'ın bellek düzeni sözleşmeli biçimidir: ABI C yazımı, alanların C derleyicisinin kurallarına göre dizileceğini söylemektedir; PACK alanlar arasındaki boşluğu kaldırır ya da küçültür; ALIGN kaydın taban hizasını kurar. PACK ve ALIGN değerleri 1, 2, 4, 8, 16, 32, 64'ten seçilir. UNION ise ortak bellek kaydıdır: tüm alanlar ofset 0'dan başlar ve kaydın boyutu en büyük alanın boyutudur; bir alana yazmak diğer alanın baytlarını yeniden yorumlatır — bu, aynı bayt dizisinin hem bayt hem 16-bit hem 32-bit görünmesini sağlayan klasik donanım yazım deseni olarak kullanılır.

```basic
STRUCT Kelime ABI C PACK 1
    dusuk AS U8
    yuksek AS U8
END STRUCT
UNION Anahtar ABI C
    b AS U8
    w AS U16
    d AS U32
END UNION
DIM u AS Anahtar
u.d = 258
PRINT u.b          ' 2  (258 = 2 + 256; dusuk bayt)
PRINT u.w          ' 258
PRINT SIZEOF(Anahtar)   ' 4 (en buyuk alan)
```

**Not —** UNION'un davranışı MIR düzeyinde alan yükleme/yazma işlemlerine iner: bileşik atama ve INC/DEC union alanlarında oku-değiştir-yaz düzeniyle çalışır ve alan genişliğine uyar. Bu, `u.w += 1` gibi yazımların her hedefte aynı bayt sonucunu vermesi demektir.

## 10.3 ENUM: Adlandırılmış Sabitler

```text
ENUM Ad [AS TabanTip]
    ogel [= sabit-ifade]
    ...
END ENUM
```

ENUM, birbirinden ayrılan tamsayı sabitlere ad verir. Öğeler virgülle ya da satır sonuyla ayrılır; değer verilmezse sıradaki tamsayı atanır, verilen değer kendisi kullanılır. Taban tip isteğe bağlıdır ve örneğin I32 yazılarak öğelerin taşıyıcısı belli edilir. ENUM sabitleri her yerde sabit gibi kullanılır: SELECT CASE'te, dizi boyutlarında, CONST ifadelerinde.

```basic
ENUM Renk AS I32
    Kirmizi = 1
    Yesil,        ' 2
    Mavi = 4
    Beyaz = Kirmizi + Yesil + Mavi   ' 7
END ENUM
SELECT CASE piksel
    CASE Renk.Kirmizi
        PRINT "kirmizi piksel"
END SELECT
```

## 10.4 ARRAY: Dizinin Kesin Kuralları

Dizinin altı kesin kuralı vardır. Bir: tek sayı sınır alt=0 demektir; `DIM a(10)` onbir elemandır. İki: aralık yazımı `alt TO üst` alt sınırı seçer; alt 0 olmak zorunda değildir. Üç: çok boyutlu diziler satır-major yerleşir — son boyut komşu elemanlar; bu, MEMCOPY ile tek satır kopyalamayı mümkün kılar. Dört: boyut üst sınırı 255 boyuttur (tampon sınırı, eleman sayısı sınırı değildir). Beş: LBOUND/UBOUND dizinin güncel sınırlarını verir; boyut argümanı 1 tabanlıdır ve REDIM'den sonra güncel değeri döndürür. Altı: FOR EACH yalnız tek boyutlu dizide çalışır; çok boyutlu diziye EACH yazmak tanıdır — iç içe FOR kullanılır.

```basic
DIM m(2, 3) AS I32
FOR r = 0 TO 2
    FOR c = 0 TO 3
        m(r, c) = r * 10 + c
    NEXT c
NEXT r
PRINT UBOUND(m, 1); " "; UBOUND(m, 2)    ' 2 3
PRINT LBOUND(m, 1)                        ' 0
```

## 10.5 LIST, DICT ve SET: Büyüyen Koleksiyonlar

Üç koleksiyon tipi aynı yaşam desenini izler: bildirim boş tutamaç açar, LIST_NEW/DICT_NEW/SET_NEW içerik kurar, fonksiyonlar içeriği büyütür/küçültür/okur. LIST sıralı öğe dizisidir (sıra, ekleme sırası); DICT anahtar-değer eşlemesidir ve anahtar STRING'dir, ekleme sırası korunur; SET tekrarsız üye kümesidir ve üye STRING'dir, SETADD'in tekrar üyeyi es geçmesi doğal davranışıdır. Üçünde de fonksiyon biçimli üye çağrısı kullanılır.

**Tablo 10.1 — Koleksiyon fonksiyonları**

| Yapı | Fonksiyonlar |
|---|---|
| `LIST` | LIST_NEW, LISTLEN, LISTGET(l,i), LISTSET(l,i,v), LISTADD(l,v), LISTREMOVE(l,i), LISTCLEAR(l) |
| `DICT` | DICT_NEW, DICTLEN, DICTHAS(d,k), DICTGET(d,k), DICTSET(d,k,v), DICTCLEAR(d) |
| `SET` | SET_NEW, SETLEN, SETHAS(s,m), SETADD(s,m), SETREMOVE(s,m), SETCLEAR(s) |

```basic
DIM stok AS DICT = DICT_NEW()
DICTSET(stok, "elma", 30)
DICTSET(stok, "armut", 12)
IF DICTHAS(stok, "elma") THEN PRINT DICTGET(stok, "elma")
PRINT DICTLEN(stok)      ' 2
FOR EACH k, v IN stok
    PRINT k; "="; v
NEXT k
```

## 10.6 Seçim Rehberi

**Tablo 10.2 — Hangi yapı, hangi iş için**

| İş | Doğru yapı | Neden |
|---|---|---|
| Sabit tablo (soru bankası, menü) | DATA + READ | derleme zamanında bilinir; çalışma maliyeti sıfır |
| Sabit boyutlu sayısal matris | ARRAY (çok boyutlu) | satır-major düzen; MEMCOPY ile hızlı kopyalama |
| Boyutu sonra belli olan vektör | ARRAY + REDIM PRESERVE | sınırlar çalışma anında kurup korunur |
| Ad → değer araması | DICT | string anahtarla O(1) benzeri erişim; ekleme sırası korunur |
| Tekrarsız etiket kümesi | SET | SETADD tekrarı es geçer; SETHAS üyelik sorgusu |
| Sıralı kuyruk/iş listesi | LIST | LISTADD/LISTREMOVE ile uçtan işleme |
| Donanım kayıt görünümü | UNION | aynı baytların farklı genişlikte okunması |
| C DLL'e geçilecek kayıt | STRUCT ABI C PACK | bellek düzeni C kurallarıyla birebir |
| Karmaşık koleksiyonlar (deque, yığın, ağaç) | uxcollections kütüphanesi | Bölüm 13.4.4'te 210 fonksiyonluk set |

# Bölüm 11 — Nesne Yönelimli Programlama ve Kütüphane Tipleri

uXBasic'in OOP katmanı sınıf, arayüz, özellik ve operatör aşırı yükleme sağlar; kalıtım tek ve çok tabanlı biçimde yazılabilir. Katmanın tasarım ilkeleri Bölüm 1'in ilkeleriyle aynıdır: her şey açık (erişim bölümleri, override sözleşmesi, çakışma kararları), sessiz hata yok (eksik kurucu zinciri, belirsiz üye tanılarla yakalanır) ve bileşilebilirlik önce gelir (MAGIC kancaları operatörlerin ve arayüzlerin ortak dilidir).

## 11.1 CLASS: Sınıf Bildirimi

```text
[ABSTRACT|FINAL|SEALED] CLASS Ad [EXTENDS Taban] [IMPLEMENTS Arayuz[, ...]]
  [PUBLIC|PRIVATE|PROTECTED|RESTRICTED]
  alan / METHOD / CONSTRUCTOR / DESTRUCTOR / PROPERTY / OPERATOR / MAGIC
  FRIEND ad-listesi
  MIXIN sinif-listesi
  DECORATOR ad[(arg...)]
END CLASS
```

CLASS başlığı üç nitelik alabilir: ABSTRACT sınıfın doğrudan örneklendirilemeyeceğini, FINAL alt sınıf açılamayacağını, SEALED benzeri kapanış anlamını beyan eder. EXTENDS taban sınıfı, IMPLEMENTS arayüzleri bağlar. Gövde, erişim bölümü satırlarıyla bölmelenir: PUBLIC, PRIVATE, PROTECTED, RESTRICTED; bölümü belirtilmemiş üye PUBLIC'tir — açık yazım kuralının istisnası değil, kuralın kendisidir: erişim yazılmadıysa üyenin herkese açık olduğu beyan edilmiş sayılır. FRIEND, seçtiği nitelenmiş adlara özel bölümleri görme izni verir; MIXIN başka sınıfın üyelerini gövdeye katkı olarak ekler; DECORATOR üye bildirimine derleme zamanı etiketi takar.

```basic
CLASS Hesap
    PRIVATE
        bakiye AS I64
        sahip AS STRING
    PUBLIC
        CONSTRUCTOR(s AS STRING, b AS I64)
            sahip = s
            bakiye = b
        END CONSTRUCTOR
        FUNCTION GetBakiye() AS I64
            RETURN bakiye
        END FUNCTION
END CLASS
```

## 11.2 Alanlar ve Erişim

```text
[STATIC] [READONLY|MUTABLE|IMMUTABLE] [DIM] ad[(sinir...)] AS Tip
```

Alan bildirimi DIM'in sınıf biçimidir: STATIC alani sınıf düzeyine indirir (tüm örnekler tek değeri paylaşır); READONLY/MUTABLE/IMMUTABLE yazım yetkisini kurar. Alanlara içinden erişim çıplak addır: derleyici çıplak alan/metot adlarını THIS'e bağlar; THIS doğrudan alıcı, ME sanal gönderici, SUPER taban yönlü erişim sağlar. Nesne örneği NEW ile açılır ve DELETE ile kapatılır (Bölüm 7.4): DELETE yıkıcı zincirini çağırır ve referansı sıfırlar.

## 11.3 METHOD: VIRTUAL ve OVERRIDE Sözleşmesi

```text
[VIRTUAL|OVERRIDE|STATIC] METHOD|FUNCTION|SUB|MAGIC ad(param...) [AS Tip]
  ...
END METHOD|FUNCTION|SUB|MAGIC
```

Metot bildirimi dört anahtarla yazılabilir; OVERRIDE iki sözleşmeyi dayatır: taban sınıfta aynı adın VIRTUAL (ya da OVERRIDE) olarak bildirilmiş olması ve imzanın birebir aynı olması. VIRTUAL ile OVERRIDE birleşmez; STATIC de VIRTUAL/OVERRIDE ile birleşmez. FUNCTION başlıklı metodun dönüş tipi AS ile zorunludur. Bu birebir-imza kuralı, çok biçimlilik (polymorphism) sözleşmesinin dil düzeyindeki adıdır: hangi implementasyonun çalışacağı örnek tipine göre seçilir ve imza değişse bu seçim derleme zamanında kırılır.

```basic
CLASS Sekil
    FUNCTION Alan() AS F64
        RETURN 0
    END FUNCTION
END CLASS
CLASS Kare EXTENDS Sekil
    PRIVATE kenar AS F64
    CONSTRUCTOR(k AS F64)
        kenar = k
    END CONSTRUCTOR
    FUNCTION Alan() AS F64
        RETURN kenar * kenar
    END FUNCTION
END CLASS
DIM s AS Sekil = NEW Kare(3)
PRINT s.Alan()          ' 9: implementasyon ornek tipine gore secilir
```

## 11.4 CONSTRUCTOR ve DESTRUCTOR

```text
CONSTRUCTOR(param...) ... END CONSTRUCTOR
DESTRUCTOR ... END DESTRUCTOR
```

CONSTRUCTOR ad ve dönüş tipi almaz; sınıf başına tek kopya yazılır ve NEW çağrısının argümanlarıyla çalışır. DESTRUCTOR parametre almaz, adı sınıf adıyla uyuşur ve DELETE'de ya da örneğin kapsamdan çıkışında zincir olarak çağrılır: türeyen sınıfın yıkıcısı önce, tabanın sonran çalışır — kurucu zincirin ayna görüntüsü. Bu zincir, kaynak sahipliği (dosya, tutamaç, kilit) sınıf tasarımının çekirdeğidir: elde eden kurucu, bırakan yıkıcı.

## 11.5 PROPERTY: Özellik

```text
PROPERTY ad AS Tip [GET|SET]
  GET ... END GET
  SET ... END SET
```

PROPERTY, alan gibi görünen hesaplanmış üyedir: okuma GET gövdesinden, yazma SET gövdesinden geçer. GET/SET gövdeleri isteğe bağlıdır; yalnız GET yazılan özellik salt-okunur davranır. Özellik, alan erişimiyle aynı sözdizimini kullanır: `hesap.bakiye` alan da özellik de olsa derleyici doğru gövdeyi seçer. Bu, sınıfın iç düzenini değiştirmeden dış arabirimini sabit tutmanın aracıdır.

## 11.6 OPERATOR: Operatör Aşırı Yükleme

```text
OPERATOR op(param...) [AS Tip] ... END OPERATOR
```

OPERATOR, sınıfa dilin operatörlerini öğretir: +, -, *, /, karşılaştırmalar ve mantık ailesi OPERATOR gövdesiyle tanımlanabilir. OPERATOR'un adı işlecik, parametreleri işlenenler, dönüş tipi işlemin sonucudur. OPERATOR gövdeleri derleyicinin operatör çözümlemesine girer: a + b ifadesi, a'nın sınıfında OPERATOR + varsa o gövdeye çağrıya iner.

## 11.7 MAGIC: Standart Kancalar

MAGIC, sınıfın dilin standart operasyon slotlarına sağlayıcı vermesidir. Kancaların adları sabittir: GET, SET, CALL, TOSTRING ve aritmetik/karşılaştırma ailesi ADD, SUB, MUL, DIV, IDIV, MOD, AND, OR, XOR, SHL, SHR, ROL, ROR, EQ, NE, LT, LE, GT, GE. MAGIC tanımı bilinmeyen adla yazıldığında ad kanonik kancaya çevrilir; bilinen kanca dışı ad ise genel MAGIC bloğu olarak kalır. MAGIC'lerin ikinci bir rolü vardır: kütüphane tipleri (11.9) operatörlerini MAGIC sağlayıcılarıyla bağlar — `a + b` ifadesi kütüphane tipinde TYPE_OP_ADD slotunun MAGIC_ADD sağlayıcısına gider. Bu, OOP'in ve tip genişletmenin aynı kapıdan geçtiği noktadır.

```basic
CLASS Kesir
    PUBLIC pay AS I64
    PUBLIC payda AS I64
    MAGIC TOSTRING() AS STRING
        RETURN STR(pay) + "/" + STR(payda)
    END MAGIC
    MAGIC ADD(o AS Kesir) AS Kesir
        DIM k AS Kesir = NEW Kesir()
        k.pay = pay * o.payda + o.pay * payda
        k.payda = payda * o.payda
        RETURN k
    END MAGIC
END CLASS
```

## 11.8 INTERFACE ve INSTANCEOF

```text
INTERFACE Ad
    METHOD ad(param...) [AS Tip]
    ...
END INTERFACE
```

INTERFACE, sınıfların uymayı taahhüt ettiği imza kümesidir; gövdesi yalnız METHOD bildirimi kabul eder — alan, kurucu, gövde yoktur. Sınıf IMPLEMENTS ile bir ya da birkaç arayüz uygular; derleyici eksik metodu tanı olarak işaretler. INSTANCEOF(nesne, sınıf) çalışma anı tip sorgusudur: nesne verilen sınıftan ya da türevlerinden biriyse doğru döner; kalıtım zinciri üstünde yürüyerek türemiş sınıfı da tanır.

```basic
INTERFACE Cizilebilir
    METHOD Ciz() AS I32
END INTERFACE
DIM o AS OBJECT = NEW Kare(2)
IF INSTANCEOF(o, Kare) THEN PRINT "kare"
```

## 11.9 Çoklu Kalıtım: EXTENDS A, B ve Çakışma Kararları

EXTENDS birden çok taban alabilir: `CLASS C EXTENDS A, B` hem davranışı hem durumu miras alır. İki taban aynı üyeyi tanımladığında dil sessiz birleştirme yapmaz; çakışma dört karar cümlesinden biriyle çözülür ve bunlar sınıf gövdesinde açıkça yazılır: OVERRIDE METHOD (bu sınıf kendi üyesiyle çözer), PREFER Taban.Uye (hangi tabanın kazandığını söyle), RENAME Taban.Uye AS Ad (çakışan üyeyi yeni adla tut), EXCLUDE Taban.Uye (üyeyi at). Elmas deseni (iki tabanın ortak atası) tek depolama ile çözülür: ortak atanın alanı bir kez yaşar. Tabanın kurucusu `SUPER[Taban](args)` ile, tabanın metodu `SUPER[Taban].Metot()` ile çağrılır; belirsiz üye ve belirsiz SUPER çağrıları tanı kodlarıyla (UXB_AMBIGUOUS_MEMBER, UXB_AMBIGUOUS_SUPER) derleme zamanında yakalanır.

```basic
CLASS A
    METHOD Ad() AS STRING
        RETURN "A"
    END METHOD
END CLASS
CLASS B
    METHOD Ad() AS STRING
        RETURN "B"
    END METHOD
END CLASS
CLASS C EXTENDS A, B
    OVERRIDE METHOD Ad() AS STRING
        RETURN "C(" + SUPER[A].Ad() + "/" + SUPER[B].Ad() + ")"
    END METHOD
END CLASS
```

## 11.10 Kütüphane Tipleri: LIBTYPE ile Dile Tip Eklemek

```text
LIBTYPE "yol/tip.library_type.json"
```

Kütüphane tipi, derleyicinin çekirdeğini değiştirmeden dile yeni tip ekleme düzenidir. Üç katmanlı model şöyle çalışır: çekirdek tipler (Bölüm 2) derleyicinin doğuştan bildikleri tiptir; kütüphane tipleri bir manifestte beyan edilir ve LIBTYPE ile dile kaydedilir; manifest veri yerleşimini, operatör slotlarını, MAGIC sağlayıcılarını, dönüşümleri ve yaşam döngüsü modelini (kütüphane tabanlı / çekirdek tabanlı) tanımlar. Tip adı yerleşik bir tipi gölgeleyemez: RATIONAL tanımlamak serbest, STRING'i yeniden tanımlamak tanıdır.

Kayıtlı kütüphane tipi, çekirdek tip gibi yaşar: `DIM a AS RATIONAL` bildirimi manifestin yerleşimini kullanır, `a / b` operasyonu tipin operatör slotuna gider ve slotun sağlayıcısı (kütüphane tipinin MAGIC sağlayıcısı ya da çekirdek tabanlı gerçekleme) çalışır; c.TOSTRING() TOSTRING slotundandır. Sağlayıcı zincirinin bir halkası yoksa ya da tip uyuşmazsa tanı kodları okunur biçimde üretilir: UXB_LIBTYPE_PROVIDER_UNAVAILABLE, UXB_LIBTYPE_PROVIDER_MISSING, UXB_LIBTYPE_PROVIDER_TYPE_MISMATCH, UXB_LIBTYPE_PROVIDER_OPERATION_UNAVAILABLE. Bu kodlar, eksik sağlayıcının hangi tipin hangi slotunda olduğunu söylemek zorundadır — kapalı başarısızlık ilkesinin tip genişletmesindeki yüzüdür.

```basic
LIBTYPE "types/rational.library_type.json"
DIM a AS RATIONAL = 1
DIM b AS RATIONAL = 3
DIM c AS RATIONAL = a / b     ' 1/3: operatör slotu kütuphane saglayicisina iner
PRINT c.TOSTRING()            ' 1/3
```

# Bölüm 12 — Ön İşlemci: Kaynağı Yazan Dil

Ön işlemci, derlemeden önce kaynak metni yazan ikinci bir dildir: yönergeleri %% önekiyle yazılır ve lexer'ın anahtar kelime dünyasına hiç karışmadan metni dönüştürür. Küme seçimi kaynağın ilk 80 satırındaki %%PP A ya da %%PP B ile yapılır; A kümesi tüm hedefler için ortak araçları, B kümesi web/paket üretiminin yönergelerini taşır; küme seçilmezse A geçerlidir. Yönergelerin tam listesi iki tabloda verilmiştir (12.1-12.2); kapanışta kapılar (12.5) ve derleme sonlandırma yönergeleri (12.6) anlatılır.

## 12.1 A Kümesi: Tam Yönerge Listesi

**Tablo 12.1 — %%PP A yönergeleri (gruplara göre)**

| Grup | Yönergeler |
|---|---|
| Küme | `PP` |
| Makro/koşul | `DEFINE MACRO UNDEF IF IFN IFC ELIF ELSE ENDIF` |
| Dosya/tanımlama | `INCLUDE ALIAS SET EVAL PROFILE CONFIG_FILE PATH_ALIAS` |
| Meta denetimi | `LOCK_META DUMP_META SOURCE_MAP EMITNOTE ENV DEPRECATED` |
| Şablon | `TEMPLATE TEMPLATE_BEGIN TEMPLATE_END TEMPLATE_USE` |
| Çıktı | `MINIFY FINGERPRINT_ASSETS HASHFILE COPY_DIR` |
| Gömme | `EMBEDTEXT LICENSEFILE HTMLIMAGE HTMLAUDIO` |
| Web/kural | `CSS_RULE CSS_IMPORT MD_SAFE MD_CSS BREAK CONTINUE INFOMETA` |
| Güvenlik kapıları | `ALLOW_RAW_JS ALLOW_RAW_WAT SAFE_PATHS REQUIRE_HOST_BINDING ASSERT_META WARN_META` |
| Derleme çıkışı | `TARGET OUTDIR ASSET_ROOT EXPANDLIMIT ASSET_COPY ASSET_FILE ASSET_IMAGE ASSET_AUDIO ASSET_REQUIRE` |
| Manifest | `MANIFEST_SET MANIFEST_REQUIRE` |
| Satır yazımı | `WAT_IMPORT WAT_EXPORT JS_LINE HTML_LINE CSS_LINE JSON_SET` |
| Blok | `SECTION ENDSECTION JS_BEGIN JS_END WAT_BEGIN WAT_END WAT_FUNC_BEGIN WAT_FUNC_END WASM_HOST_JS_BEGIN WASM_HOST_JS_END HTML_BEGIN HTML_END CSS_BEGIN CSS_END JSON_BEGIN JSON_END JSON_ARRAY_BEGIN JSON_ARRAY_END MD_BEGIN MD_END` |
| Döngü | `FOR FOREACH ENDFOR ENDFOREACH NEXTMETA REPEAT ENDREPEAT UNTILMETA` |
| Ana | `PLATFORM DESTOS NOZEROVARS SECSTACK ENDCOMP ERRORENDCOMP` |

## 12.2 B Kümesi: Web ve Paket Yönergeleri

**Tablo 12.2 — %%PP B yönergeleri (yalnız B kümesinde)**

| Grup | Yönergeler |
|---|---|
| Paket kimliği | `BUNDLE_NAME BUNDLE_VERSION BUNDLE_ID AUTHOR LICENSE BUILD_ID` |
| Güvenlik/giriş | `SANDBOX_ROOT BROWSER_ENTRY SCRIPT_ENTRY STYLE_ENTRY DATA_JSON CSP SECURITY_NOTE CAPABILITY` |
| Çıktı/rota | `EXPORT_BASIC API_ENDPOINT ROUTE REQUIRE_ASSET HOST_IMPORT GEN_FILE FEATURE TEST_EXPECT DOC GEN_BLOCK GEN_END` |

Eski adların bir bölümü bilinçli olarak kapalıdır: WARNING, ERROR, ASSERT, INJECT_JS, INJECT_ASM, LINK_DLL, LINK_WASM, NO_MANGLE, INLINE, EXTENSION gibi adlar kanonik kümenin dışıdır ve yazıldıklarında açık tanı verir; kural, iki isimlilik yerine tek kanonik kümedir. EMBEDBASE64, GEN_BLOCK ve GEN_END yönergeleri kanonik listede yer alır ama uygulanmamış kümenin bir parçasıdır ve yazıldıklarında META_NOT_IMPLEMENTED tanısı verir — yönerge sesli başarısız olur, sessizce es geçilmez.

## 12.3 Makro ve Koşullu Derleme

```basic
%%DEFINE SURE 60
%%DEFINE AYAR "gelisme"
%%MACRO BANNER(m) PRINT "== "; m; " =="
%%IF DEBUG
PRINT "hata ayiklama kipi"
%%ELIF SURE > 30
PRINT "uzun sure"
%%ELSE
PRINT "standart"
%%ENDIF
%%UNDEF SURE
```

%%DEFINE sabit tanımlar; %%MACRO parametreli makro; %%UNDEF siler. Koşul bloğu üç sınav biçimini destekler: %%IF makro-adı (tanımlı mı), %%IFN (tanımsız mı), %%IFC sabit ifade (değer sınaması); %%ELIF/%%ELSE/%%ENDIF zincir kapanışıdır. Genişleme bütçesi %%EXPANDLIMIT n ile ayarlanır (varsayılan 10000): sonsuz makro genişlemesi tanıya düşer. %%ALIAS {eski} AS {yeni} süslü parantezli yer tutucu ad değiştirir ve döngü kuran eşlemeler tanıya düşer; değiştirme yalnız yönerge satırında çalışır, kod bloklarındaki { } süslülerine dokunmaz.

## 12.4 Dosya, Değer ve Meta Yönergeleri

```basic
%%INCLUDE "ortak/uyari.uxbh"
%%ENV CI
%%PROFILE yayin
%%CONFIG_FILE "ayarlar.ini"
%%PATH_ALIAS src "kaynak"
%%TARGET WEB
%%OUTDIR "dist/web"
%%ASSET_ROOT "assets"
%%LOCK_META surum
%%DUMP_META "reports/onda.json"
%%SOURCE_MAP "harita"
%%EMITNOTE "bu dosya otomatik uretilmistir"
```

%%INCLUDE dosya katma; %%ENV ve %%PROFILE yerleşik makroları kurar; %%CONFIG_FILE ayar dosyası okur; %%PATH_ALIAS yol kısaltması tanımlar. Çıktı yönergeleri hedefi ve dizinleri kurar (%%TARGET, %%OUTDIR, %%ASSET_ROOT) ve varlık kayıtlarını yazar: %%ASSET_COPY/ASSET_FILE/ASSET_IMAGE/ASSET_AUDIO/ASSET_REQUIRE; SAFE_PATHS kapısı açıkken yol yazımlarındaki .. kaçışı reddedilir. Meta yönergeleri derleme kaydını yönetir: %%LOCK_META anahtarı kilitlemeyi, %%DUMP_META ön işlemci sonucunu JSON'a yazmayı, %%SOURCE_MAP kaynağın izini, %%EMITNOTE tanı notunu, %%DEPRECATED eskiyazım uyarısını, %%ASSERT_META yanlışsa derlemeyi düşüren sözleşmeyi, %%WARN_META ve %%INFOMETA ise tanı kaydı eklemeyi sağlar.

## 12.5 Kod Üretimi: Şablon ve Döngüler

```basic
%%FOR i = 1 TO 3
PRINT "durum "; %i%
%%ENDFOR
%%FOREACH ad IN ["ayse","bora"]
PRINT MERHABA(%ad%)
%%ENDFOREACH
%%REPEAT 2
%%REPEATEND 2
%%ENDREPEAT
```

Ön işlemcinin döngü ailesi kaynak metni üretir: %%FOR/%%FOREACH sayı ve liste yürüyüşü, %%REPEAT tekrar; kapanışları %%ENDFOR/%%ENDFOREACH/%%NEXTMETA/%%ENDREPEAT/%%UNTILMETA'dır. %%BREAK ve %%CONTINUE döngüyü keser/atlar; döngü dışında yazılmaları tanıdır. Döngü bloğu tarayıcı tarafından tüketilir: kaybedilen kapanış yönergeleri ayrı tanılarla bildirilir. %%TEMPLATE/%%TEMPLATE_BEGIN/%%TEMPLATE_END/%%TEMPLATE_USE dörtlüsü, adlandırılmış şablon bloğu kurup parametreyle kullanmanın yolu; web üretiminin kalıp yazımı için tasarlanmıştır.

## 12.6 Bloklar, Satır Yazımı ve Web Kapıları

```basic
%%JS_BEGIN RUNTIME
window.addEventListener("load", function(){ UXB.boot(); });
%%JS_END
%%WAT_IMPORT "env" "log_i32"
%%WAT_EXPORT "topla"
%%HTML_BEGIN HEAD
<meta charset="utf-8">
%%HTML_END
%%CSS_LINE "body { font-family: monospace }"
%%JSON_SET "surum" "2"
```

Blok yönergeleri hedef dosyanın bölümlerine metin yazar: JS_BEGIN/JS_END, WAT_BEGIN/WAT_END ve WAT_FUNC ikilileri, HTML/CSS/JSON/MD blokları; bölümler HEAD, BODY, RUNTIME, IMPORTS, MAIN_PRE, RAW, DEFAULT'tır. Satır yönergeleri tek satır ekler: %%JS_LINE, %%HTML_LINE, %%CSS_LINE, %%JSON_SET; %%WAT_IMPORT/%%WAT_EXPORT WAT bölümlerine bağlantı yaz ve REQUIRE_HOST_BINDING kapısı açıkken bilinen host bağlamasını zorunlu kılar. Ham dil kapıları iki yönergeyle yönetilir: %%ALLOW_RAW_JS ON|OFF ve %%ALLOW_RAW_WAT ON|OFF; kapalıyken kontrollü blok biçimine (%%TARGET WEB/BROWSER/JS ve RUNTIME|GATED etiketi taşıyan JS_BEGIN bloğu) izin verilir, dışı RAW payload tanısıyla reddedilir. %%SAFE_PATHS (varsayılan açık) yol kaçışlarını, %%REQUIRE_HOST_BINDING (varsayılan açık) host bağlamayı denetler — kapalı başarısızlık ilkesinin ön işlemci yüzü.

## 12.7 Derlemeyi Bitiren Yönergeler

```basic
%%ENDCOMP
%%ERRORENDCOMP "bu dal desteklenmiyor"
```

%%ENDCOMP ön işlemeyi o satırda bitirir: sonrasındaki kaynak metin derlemeye girmez; %%ERRORENDCOMP [ileti] ise ön işlemeyi verilen iletiyle hata olarak bitirir ve desteklenmeyen dalın derlemeyi açıkça kesmesidir. %%PLATFORM ve %%DESTOS yerleşik makroları kurar (başta otomatik atanırlar); %%NOZEROVARS sıfır değerli değişken davranışını, %%SECSTACK güvenli yığın kipini derlemeye bildirir. Bu üçlü, derleme boru hattının baştaki ayar katmanını yönerge düzeyinde yazılabilecek biçimde dile indirir.

# Bölüm 13 — Standart Kütüphaneler (libsx)

Standart kütüphane üç parçadır: işi yapan yerel DLL, onu uXBasic fonksiyonlarına saran sarmalayıcı ve tek satırla eklenen başlık. Sarmalayıcı `libsx/<ad>/<ad>.bas` dosyasıdır ve içinde CALL(DLL, ...) çağrıları vardır; başlık `include/modules/<ad>.uxmh` dosyasıdır ve programınız yalnız bunu INCLUDE eder. Kullanım deseni üç adımdır: (1) başlığı ekleyin, (2) işlevi `ad_alani.Islev(...)` biçiminde çağırın — bazı kütüphaneler ad alanı yerine önek kullanır (UXMATH_, UXSTATS2_ ...), (3) dönüş değerini denetleyin: sayı döndüren işlevlerde 1 çoğu kez başarılı, 0 başarısız demektir; SQLite ve ONNX gibi ham motor sarmalayan kütüphanelerde ise dönüş motorun kendi sonuç kodudur ve kütüphanenin bölümünde belirtilir.

## 13.1 Kütüphane Dizini

Standart dizin 49 başlık ve 2500'ü aşkın sarmalayıcı fonksiyon taşır; dokuz kategoriye ayrılır. Aşağıdaki tablolar kategorisi kategorisi her kütüphanenin başlığını, ad alanını/önekini, işlev sayısını ve dayandığı yazılımı verir; işlev listeleri kütüphanenin en temel yüzüdür ve tam imzalar sarmalayıcı kaynak dosyasında (libsx) yazar.

**Tablo 13.1 — Kütüphane dizini: kategori özeti**

| Kategori | Başlık | İşlev |
|---|---|---|
| Veri biçimleri ve metin | 6 | 78 |
| Dosya, sistem ve süreç | 7 | 99 |
| Ağ | 1 | 15 |
| Veri tabanı ve çözümleme | 6 | 325 |
| Sayısal hesap | 7 | 307 |
| Yapay zekâ | 8 | 233 |
| Mantık ve betik köprüleri | 4 | 80 |
| Nesne altyapısı ve yardımcılar | 5 | 159 |
| Grafik, oyun ve konsol | 5 | 1206 |

## 13.2 Veri Biçimleri ve Metin

**Tablo 13.2 — Veri biçimleri ve metin kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxjson` | `uxjson.` | 16 | yyjson | JSON ayrıştırma (Parse), gezinme (Root, ObjectGet, ArrayGet, PointerGet), değer okuma (GetString, GetI64, GetF64, GetBoolean), yazma (Write) |
| `uxregex` | `uxregex.` | 10 | PCRE2 | desen derleme (Compile), eşleştirme (Match, IsMatch), grup sayısı ve konumları |
| `uxconfig` | `uxconfig.` | 16 | uxconfig.dll | INI okuma/yazma: GetString/GetI64/GetF64/GetBoolean ve Set karşılıkları, anahtar/bölüm silme |
| `uxlog` | `uxlog.` | 13 | uxlog.dll | düzeyli günlük: Trace..Fatal, zaman damgası, SetLevel ile süzme |
| `uxuuid` | `uxuuid.` | 9 | uxuuid.dll | NewUuid, IsValid, Equal, Normalize, WithoutBraces, IsNil |
| `uxpath` | `uxpath.` | 14 | uxpath.dll | yol birleştirme (Join, Combine3), normalleştirme, ad/uzantı ayırma, IsInside |

```basic
INCLUDE "include/modules/uxjson.uxmh"
MAIN
    DIM h AS U64 = uxjson.Parse("{\"ad\":\"Ayse\",\"yas\":30}")
    DIM ad AS STRING = uxjson.GetString(h, "ad")
    DIM yas AS I64 = uxjson.GetI64(h, "yas")
    PRINT ad; " / "; yas
    uxjson.Free(h)
END MAIN
```

## 13.3 Dosya, Sistem ve Süreç

**Tablo 13.3 — Dosya/sistem/süreç kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxfs` | `uxfs.` | 23 | uxfs.dll | Exists, FileSize, CopyFile, Move, ReadAllText, WriteAllText, AppendText, CreateDirectories, klasör gezme (EnumOpen/EnumNext/EnumName) |
| `uxsystem` | `uxsystem.` | 25 | Windows API | CpuCount, Is64Bit, MemoryLoadPercent, EnvironmentGet/Set, UserName, TempDirectory, ScreenWidth/Height |
| `uxprocess` | `uxprocess.` | 12 | Windows API | Start, Wait, Kill, ExitCode, ProcessId, RunWait, ShellOpen |
| `uxarchive` | `uxarchive.` | 4 | libarchive | EntryCount, ExtractAll, ErrorText, Version; zip-slip reddi |
| `uxcompress` | `uxcompress.` | 10 | zstd | Compress/Decompress, CompressFile/DecompressFile; sonuç blob tutamacı (BlobData/BlobSize/BlobFree) |
| `uxcrypto` | `uxcrypto.` | 13 | libsodium | Sha256Text/Sha256Hex, RandomBlob, PasswordHash/PasswordVerify, SecretboxEncrypt/SecretboxDecrypt |
| `uxdatetime` | `uxdatetime.` | 12 | uxdatetime.dll | UnixMillisecondsUtc, ParseUtc/FormatUtc, AddMilliseconds, DifferenceMilliseconds, SleepMilliseconds, MonotonicTicks |

## 13.4 Ağ

**Tablo 13.4 — Ağ**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxhttp` | `uxhttp.` | 15 | libcurl | SetUrl/SetMethod/AddHeader/SetBody/SetTimeout/SetBody, FollowRedirects, Perform, Status, ResponseText, SaveResponse, Close |

## 13.5 Veri Tabanı ve Çözümleme

**Tablo 13.5 — Veri tabanı ve çözümleme kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxsqlite` | `uxsqlite.` | 20 | SQLite | Open/OpenMemory, Exec, Prepare/BindI64/BindF64/BindText, Step, ColumnI64/F64/Text/Type, Changes, LastInsertRowId |
| `uxdataframe` | `uxdataframe.` | 31 | DuckDB | LoadCSV/LoadParquet, Query/Exec, Filter/OrderBy/GroupMean/JoinInner, Head/Describe, ToCSV/ToParquet |
| `uxdataset` | `uxdataset.` | 34 | uxdataset.dll | LoadCSV/SaveCSV, Shuffle, SplitTrain/SplitTest, ScalerFitStandard/MinMax, BatchCreate/Next/Reset |
| `uxcollections` | `uxcollections.` | 210 | GLib | liste (54), sözlük (37), çift uçlu kuyruk (33), yığın (21), kuyruk (21), küme (21), ağaç (13) koleksiyonları; sayı/metin tutar, özet verir |
| `uxcollections_aliases` | `—` | — | — | uxcollections için kısa LISTADD tarzı adlar; ALIAS INCLUDE sınırını aşmaz, aynı dosyada yazılır |
| `uxgraph` | `uxgraph.` | 30 | uxgraph.dll | AddVertex/AddEdge, Degree, Components, ShortestDistance, PathExists, BFSDistances, TriangleCount |

## 13.6 Sayısal Hesap

**Tablo 13.6 — Sayısal hesap kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxmath` | `UXMATH_` | 42 | uxmath.dll | polinom (eval/türev/integral/kök: bisection, Newton), Euler/RK4 çözücüler, etkinleştirme fonksiyonları, vektör/matris |
| `uxmathcore` | `UXMC_` | 51 | uxmathcore.dll | tipli tamponlar (I8..F64): BufferCreate/Cast/Slice, F64 vektör aritmetiği (dot, norm, axpy) |
| `uxmatrix` | `uxmatrix.` | 34 | OpenBLAS | MatMul, Transpose, Det, Inverse, Trace, normlar, Solve, QR, SVD, EigenSymmetric |
| `uxtensor` | `uxtensor.` | 38 | OpenBLAS | 1-4 boyutlu F64 tensörler: Create1D..4D, Get2D/Set3D, SliceAxis0, MatMul/MatVec, Norm2, Mean |
| `uxstats` | `UXSTATS_` | 27 | uxstats.dll | ortalama, ortanca, varyans, yüzdelik, korelasyon, doğrusal regresyon |
| `uxstats2` | `UXSTATS2_` | 56 | uxstats2.dll | t/z/F testleri, ki-kare, ANOVA ve post hoc (Bonferroni, Tukey, Scheffé), Durbin-Watson, ADF |
| `uxgsl` | `uxgsl.` | 59 | GNU Scientific Library 2.8 | Gamma/Erf/Bessel, RNG, karmaşık sayı, QAG integrali, bisection kök (CODEPTR geri çağrısıyla; yalnız x64) |

## 13.7 Yapay Zekâ

**Tablo 13.7 — Yapay zekâ kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxaimath` | `uxaimath.` | 46 | uxaimath.dll | sigmoid/ReLU/GELU/Swish, Softmax, MSE/MAE/Huber/çeşitli çapraz entropi, SGDUpdate/MomentumUpdate, ağırlık başlatma, DenseForward |
| `uxnn` | `uxnn.` | 33 | uxnn.dll | Neuron/Layer/Network nesneleri, NetworkForwardPtr, NetworkTrainMSESGDPtr, NetworkPredictArgmaxPtr |
| `uxnn2` | `uxnn2.` | 23 | uxnn2.dll | AddDense ile ağ kurma, SetOptimizer (SGD/momentum/Adam), TrainArrayMSEPtr, Save/Load |
| `uxnn3` | `uxnn3.` | 33 | uxnn3.dll | DatasetCreate, LoadCSV/SaveCSV, MinMax/Standardize, TrainDataset, EvalMSE/EvalBinaryAccuracy |
| `uxonnx` | `uxonnx.` | 21 | ONNX Runtime | SessionCreate, TensorCreate1D..4D, Run1 |
| `uxonnx2` | `uxonnx2.` | 42 | ONNX Runtime | RunCreate/RunExecute, giriş/çıkış tipi ve boyut sorguları, TensorGetF64/GetI64/GetString |
| `uxllama` | `uxllama.` | 17 | llama (komut satırı) | SetModelPath/SetContext/SetTemperature/SetTopP/SetTopK/SetSeed, Prompt/PromptFile |
| `uxllamax` | `uxllamax.` | 18 | llama (komut satırı) | uxllama'nın sürümlü genişlemesi (Version işlevi eklidir) |

**Not —** uxnn2 ve uxnn3'teki en iyileyici sabitleri farklıdır (OPT_SGD ve OPT_MOMENTUM uxnn2'de 0 ve 1, uxnn3'te 1 ve 2). Sabiti her zaman ad alanıyla yazın: uxnn2.OPT_ADAM gibi. Bu, kütüphaneler arasında sabit değer taşımamanın yazılı kuralıdır.

## 13.8 Mantık ve Betik Köprüleri

**Tablo 13.8 — Mantık ve betik köprüleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxlogic` | `uxlogic.` | 19 | Lua 5.4 | LuaNew/LuaDoString/LuaDoFile, LuaGetNumber/LuaGetString/LuaSetNumber; Prolog sorgusu; bulanık mantık (Triangle, Trapezoid, FuzzyAnd/Or/Not, Weighted) |
| `uxpython` | `Python*` | 20 | Python (makinede kurulu) | PythonOpen/PythonImport/PythonCall, PythonInt/Float/String/Json, PythonClose; Python'u kendisi getirmez, makinedekini yükler |
| `uxjsruntime` | `Js*` | 25 | QuickJS | JsRuntimeCreate, JsEval/JsEvalFile, JsCall/JsCallAwait, bellek/yığın/süre sınırı, JsPumpJobs, JsBootstrapUxb ile sonuç alma |
| `uxwasmrt` | `Wasm*` | 16 | wasmtime | WasmOpenFile, WasmValidateFile, WasmCallI32_0..4, WasmHasExport, WasmLastError |

## 13.9 Nesne Altyapısı ve Yardımcılar

**Tablo 13.9 — Nesne altyapısı**

| Başlık | Ad alanı | İşlev | Kapsam |
|---|---|---|---|
| `uxclazz` | `uxclazz_support.` | 5 | HashCombine/HashString/HashI64, EscapeJson, BoolJson — sınıf altyapısının küçük yardımcıları |
| `uxclz` | `uxclz.` | 43 | bağımsız nesne kayıt defteri: TypeRegister/TypeIsA, ObjectWrap/ObjectRetain/ObjectRelease, MethodRegister, MultimethodRegister/Invoke |
| `uxclz_object` | `—` | 0 + 1 sınıf | UxClzObject sınıfı: Attach/IsValid/Retain/QueryInterface/Close; yıkıcı sahip olduğu tutamacı bırakır — kütüphane düzeyinde sınıf sunan tek başlık |
| `uxscalar_module` | `uxscalar_module.` | 3 | uxscalar_init/uxscalar_add/uxscalar_shutdown — en küçük örnek kütüphane; kendi kütüphaneniz için şablon |
| `uxcapi` | `uxcapi.` | 108 | genel C çağrı arayüzü: Arg*/ArgsAdd*/CallNew/Invoke, MemoryAlloc/Read*/Write*, CallbackNew/Build |

## 13.10 Grafik, Oyun ve Konsol

**Tablo 13.10 — Grafik/oyun/konsol kütüphaneleri**

| Başlık | Ad alanı | İşlev | Taban | Kapsam |
|---|---|---|---|---|
| `uxsdl3` | `uxsdl3.` | 334 + 387 sabit | SDL3 | pencere, çizim, olay, ses, girdi; CreateWindow/CreateRenderer/CreateTexture, gamepad/joystick, zamanlayıcılar |
| `uxraylib` | `uxraylib.` | 175 | raylib + raygui | pencere, 2B çizim, doku, yazı tipi, ses, GUI bileşenleri, çarpışma fonksiyonları |
| `uxraylib_3d` | `uxraylib.` | 350 | raylib | uxraylib üstüne 3B: CameraCreate/CameraUpdatePro/CameraMatrix, küre ve kutu çarpışmaları |
| `uxraylib_math` | `uxraylib.` | 330 | raylib | uxraylib üstüne vektör/matris matematiği: Clamp/Lerp/MatrixMultiply/MatrixPerspective/MatrixInvert |
| `uxterminal` | `uxterminal.` | 17 | uxterminal.dll | ANSI renkli konsol: DrawText/DrawBox/DrawHLine/DrawVLine/DrawCell/DrawSprite, GetKey/KeyHit, RectCollision |

## 13.11 Kütüphane Veri Tipleri ve Tutamaç Modeli

Standart kütüphanelerin veri modeli iki tip sözleşmesinden oluşur. İlk sözleşme **tutamaç (handle) modelidir**: kütüphane nesnesi açtığında U64 tutamaç döndürür, tüm işlemler bu tutamaçla yapılır ve kütüphane tabanlı kaynağın sahipliği Free/Close ile biter: `h = uxjson.Parse(...)` → işlemler → `uxjson.Free(h)`. Blob döndüren kütüphanelerde (uxcompress, uxcrypto) üçlü aynıdır: BlobData/BlobSize ile oku, BlobFree ile bırak. Kütüphanenin kendi içindeki liste/sözlük (uxcollections) de aynı düzeni izler: DequeNew/DictNew ..., ...Free. İkinci sözleşme **sınıf sunan başlıklardır**: uxclz_object UxClzObject sınıfı verir ve yıkıcısı sahip olduğu tutamacı bırakır; böylece kütüphane kaynağının ömrü sınıf örneğinin ömrüne bağlanır.

Bu iki sözleşmenin üzerine üçüncü katman, Bölüm 11.10'daki LIBTYPE sistemidir: kütüphane tipi manifesti, kütüphanenin operasyonlarını tip slotlarına bağlar ve RATIONAL gibi tiplerin `a + b` yazımıyla kullanılmasını sağlar. Üç katman birlikte tek bir okuma verir: tutamaç modeli işlev düzeyinde API, sınıf sunumu nesne düzeyinde API, kütüphane tipi dil düzeyinde API'dir; programcı ihtiyacına göre katman seçer.

## 13.12 Kütüphanelerde Ortak Kalıplar

**Tablo 13.11 — Her kütüphanede geçen kalıplar**

| Kalıp | Anlam |
|---|---|
| `Version()` | kütüphane sürüm dizgisi/sayısı |
| `LastError() / ErrorText()` | son hatanın kodu/metni; dönüş denetiminin ikinci kaynağı |
| `Backend / RuntimeVersion` | kütüphanenin hangi alt motorla çalıştığını okunur kılar |
| `Free / Close / BlobFree` | tutamaç sahipliğinin sonu; açık tutamaç bırakmak kaynak sızıntısıdır |
| `1 = başarı, 0 = başarısız` | sayı döndüren geniş kurallar; ham motor sarmalayanlar (SQLite, ONNX, WASM) kendi sonuç kodunu taşır |
| `Ptr sonekli işlevler (DenseForwardPtr ...)` | dizinin/tamponun ham adresiyle çalışan veri yolu; dizi adı + VARPTR deseniyle beslenir |

## 13.13 Kaynak Düzeni ve Kendi Kütüphanenizi Yazmak

**Tablo 13.12 — Kütüphane sisteminin kaynak düzeni**

| İçerik | Klasör |
|---|---|
| Derleyici kaynağı | `src\` |
| Yerel C/C++ kütüphane kaynağı ve C başlığı | `runtime_ext\<modul>\` |
| uXBasic sarmalayıcıları | `libsx\<modul>\*.bas` |
| Kullanıcıya açık başlıklar | `include\modules\*.uxmh (tümünü ekleyen: include\libs.uxmh)` |
| Kütüphane testleri | `tests\libraries\` |
| Birinci taraf dağıtım DLL'leri | `dist\libraries\bin\` |
| Üçüncü taraf bağımlılıklar | `dist\libraries\deps\` |
| Çalışma zamanı DLL kopyaları | `bin\ (uxb.exe ile aynı klasör)` |

Kendi kütüphanenizi yazmak dört adımdır. Bir: yerel işi C/C++ olarak yazın ve runtime_ext/<modül> altına koyun; C başlığını (.h) yazın. İki: sarmalayıcıyı libsx/<modül>/<modül>.bas olarak yazın — her dışa aktarım için FUNCTION/SUB gövdesinde CALL(DLL, "<modül>.dll", "sembol", imza, ...) çağrısı; işlev adları modül öneki ya da ad alanı ile başlasın. Üç: başlığı include/modules/<modül>.uxmh olarak üretin; INCLUDE dosyası sarmalayıcıyı katmakla görevlidir. Dört: modül testini tests/libraries altına yazın. Bir modülün hazır sayılması için beş koşul bir aradadır: C/C++ kaynak ve .h prototipi; ona birebir uyan sarmalayıcı; .uxmh başlığı; başarılı x64 DLL üretimi ve dışa aktarım denetimi; bin kopyası. Sarmalayıcı imzası ile C prototipi uyuşmuyorsa DLL üretimi başlatılmaz — imza denetimi kapıdır, rapor değil.

```basic
' libsx/benimkutu/benimkutu.bas sablonu
FUNCTION BenimKutu_Version() AS I32
    RETURN CALL(DLL, "benimkutu.dll", "benimkutu_version", I32, CDECL)
END FUNCTION
FUNCTION BenimKutu_Topla(a AS I32, b AS I32) AS I32
    RETURN CALL(DLL, "benimkutu.dll", "benimkutu_topla", I32, CDECL, "I32,I32", a, b)
END FUNCTION
' include/modules/benimkutu.uxmh:
INCLUDE "libsx/benimkutu/benimkutu.bas"
```
