# uXBasic Kullanma Kılavuzu

## Kısım 3 — Kütüphane Başvurusu

Bu kısım, Kısım 2'de tanıdığınız dilin üzerine binen geniş kütüphane dünyasının eksiksiz başvuru kitabıdır. Kısım 2'nin 13. bölümünde kütüphaneleri bir katalog olarak görmüştünüz; şimdi her birini tek tek masaya yatırıyor, her fonksiyonun imzasını, her sabitin değerini, her handle'ın yaşam döngüsünü ve her kütüphanenin davranış kurallarını kaynak kodla birebir uyumlu biçimde veriyoruz. Amacımız şudur: bu bölümü okuyan biri, kütüphanenin hangi fonksiyonunu hangi sırayla, hangi argümanlarla çağıracağını ve beklenmedik bir durumda neyle karşılaşacağını tahmin etmek yerine **bilmelidir**.

Kütüphaneler, uXBasic'in "küçük çekirdek, geniş çevre" felsefesinin ürünüdür. Dilin kendisi yalnızca temel ifadeleri, akış denetimini ve bellek modelini bilir; INI okuma, JSON çözümleme, tensör çarpımı, sinir ağı eğitimi, HTTP isteği, SQL sorgusu, oyun penceresi gibi her şey kütüphanelerdedir. Bu mimarinin iki kazanımı vardır: dil küçük ve öğrenilebilir kalır; kütüphaneler ise bağımsız gelişir, bağımsız test edilir ve dilin sürümünden bağımsız olarak genişler. Siz programınızda yalnızca ihtiyacınız olan kütüphaneyi dahil edersiniz; hiçbir şey bedava yüklenmez.

Bu kısımdaki bölümler şu düzende ilerler:

| Bölüm | Konu |
|---|---|
| 14 | Kütüphane Sistemi: Kurallar ve Desenler |
| 15 | Sistem ve Dosya Kütüphaneleri |
| 16 | Koleksiyonlar: uxcollections |
| 17 | Metin ve Veri Biçimleri: uxjson, uxregex, uxcompress, uxarchive |
| 18 | Kriptografi: uxcrypto |
| 19 | Genel C Çağrı Motoru: uxcapi |
| 20 | Matematik Çekirdeği: uxmath, uxmathcore, uxmatrix, uxtensor |
| 21 | İstatistik ve Bilimsel Hesap: uxstats, uxstats2, uxgraph, uxgsl, büyük sayı çalışma anı |
| 22 | Veri Bilimi: uxdataframe, uxdataset |
| 23 | Yapay Zekâ Yığını: uxnn, uxnn2, uxnn3, uxaimath, uxonnx, uxonnx2, uxllama, uxllamax |
| 24 | Gömülü Dil Motorları: uxpython, uxjsruntime, uxwasmrt |
| 25 | Ağ ve Veritabanı: uxhttp, uxsqlite |
| 26 | Grafik, Oyun, Ses ve Terminal: uxraylib, uxsdl3, uxterminal |
| 27 | Mantık Köprüleri, Nesne Kayıt Defteri ve Küçük Modüller |
| 28 | Kendi Kütüphanenizi Yazın |

### Okuma kuralları

Fonksiyon imzaları kitap boyunca şu biçimde yazılır:

```basic
FUNCTION GetString(handle AS U64, section AS STRING, key AS STRING, defaultValue AS STRING) AS STRING
```

Buradaki adlar ve tipler, kütüphane yüzey dosyasındaki bildirimlerin birebir karşılığıdır. `handle AS U64` gördüğünüz her yerde kural aynıdır: sıfır, geçersiz handle demektir; her açan fonksiyonun bir kapatıcısı vardır ve bu çifti birlikte kullanmak sizin sorumluluğunuzdur. Dönüşü `I32` olan yardımcı fonksiyonların çoğu `1` başarı, `0` başarısızlık anlaşmasıyla çalışır; istisnalar her bölümde açıkça belirtilir. Kod örnekleri, deponun `tests/` ve `examples/` ağacında yaşayan gerçek programlardan alınmış, gerektiğinde kısaltılmıştır; kısaltma yapılan yerlerde örnek bütünlüğü korunmuştur.

---

# Bölüm 14 — Kütüphane Sistemi: Kurallar ve Desenler

## 14.1 Kütüphane programınıza nasıl girer

Bir kütüphaneyi kullanmanın yolu tektir: modül başlık dosyasını dahil edin. `include/modules/` dizini altındaki her `uxX.uxmh` dosyası, ilgili yüzey dosyasını işaret eden tek satırlık bir yönlendirmedir:

```basic
INCLUDE "include/modules/uxjson.uxmh"
```

Bu satır, `libsx/uxjson/uxjson.bas` dosyasını programınıza ekler. Yüzey dosyasındaki tüm fonksiyonlar bir `NAMESPACE` bloğu içinde yaşar; dolayısıyla çağrılar ad alanı önekiyle yapılır:

```basic
doc = uxjson.Parse("{""ad"":""Zeynep""}")
```

Ad alanı, aynı isimli fonksiyonların farklı kütüphanelerde çakışmasını imkânsız kılar. `uxconfig.Open` ile `uxlog.Open` aynı programda yan yana yaşayabilir, çünkü biri `uxconfig` ad alanında, öteki `uxlog` ad alanındadır. İstisnai olarak bazı eski modüller (`uxmath`'in `UXMATH_` öneki gibi) ad alanı yerine önekli serbest fonksiyonlar kullanır; hangi kütüphanenin hangisini kullandığını o bölümün başında belirtiyoruz.

Bazı kütüphanelerde aynı dosyanın `_easy` uzantılı bir kopyası daha vardır: `uxjson_easy.bas`, `uxregex_easy.bas`, `uxcrypto_easy.bas`, `uxcompress_easy.bas`, `uxarchive_easy.bas`, `uxhttp_easy.bas`, `uxsqlite_easy.bas`. Bu kopyaların içerikleri, taban dosyalarla birebir aynıdır; ayrı bir "kolaylaştırılmış katman" içermezler. Tek bir `INCLUDE` yeterlidir; ikisini birden dahil etmenin bir kazanımı yoktur.

## 14.2 CALL(DLL) anatomisi: her kütüphane fonksiyonunun iskeleti

Kütüphane yüzey dosyalarını açtığınızda göreceğiniz kalıp şudur:

```basic
NAMESPACE uxconfig
    CONST DLL_NAME = "uxconfig.dll"
    FUNCTION Open(path AS STRING) AS U64
        RETURN CALL(DLL, DLL_NAME, "uxconfig_open", U64, CDECL, "S", path)
    END FUNCTION
END NAMESPACE
```

Bu kalıbı okumayı öğrenin, çünkü tüm kitap boyunca karşınıza çıkacaktır. `CALL(DLL)` derleyicinin yerleşik yabancı çağrı mekanizmasıdır: birinci argüman çağrının bir DLL çağrısı olduğunu, ikincisi hedef kütüphane dosyasını, üçüncüsü C sembol adını, dördüncüsü dönüş tipini, `CDECL` çağrı kuralını, beşincisi argüman imzasını belirtir. İmza dizgisi harf harf tipleri kodlar; `S` bir `STRING`, sayılar karşılık gelen tam sayı/kayan tipi temsil eder. Bu düzen sayesinde kütüphane fonksiyonları, sizin gözünüzde sıradan uXBasic fonksiyonları gibi davranır: tip denetimi derleme anında yapılır, argümanlar çalışma anında C yığınına doğru düzende yerleştirilir.

Bu tasarımın dil açısından önemli bir sonucu vardır: kütüphaneler **dile yeni anahtar kelime eklemez**. Tüm `uxnn` ailesi, tüm grafik ailesi, tüm veri bilimi ailesi — hepsi yalnızca `INCLUDE` + `NAMESPACE` + `CALL(DLL)` üçlüsüyle kurulur. Kısım 2'de öğrendiğiniz dil, burada değişmez.

## 14.3 Handle modeli: bir sayı, bir sahiplik sözleşmesi

Kütüphanelerin çoğu, bellekteki karmaşık yapıları (bağlantılar, ağlar, matrisler, oturumlar) size ham işaretçi olarak göstermez. Onun yerine bir **handle** verir: `U64` tipinde, sıfır olmayan bir kimlik numarası. Handle'ın kendisi veri değildir; kütüphanenin iç tablosundaki bir kayda işaret eder.

Handle kuralları tüm kütüphanelerde aynıdır:

1. **Açan fonksiyon** (`Open`, `Create`, `Parse`, `Compile` gibi) sıfırdan farklı bir handle döndürür; başarısızlıkta `0` döndürür.
2. **Kapatan fonksiyon** (`Close`, `Free`, `Finalize`, `BlobFree` gibi) handle'ı yok eder. Kapatılmış bir handle'ı yeniden kullanmak tanımsızdır.
3. **Geçersiz handle** verilen her çağrı güvenli nötr bir değerle döner (`0`, `""`, `-1`, `NAN`); program çökmez. Ama bu güvene dayanarak hata yapmamak sizin görevinizdir: kütüphanelerin çoğu geçersiz handle'ı sessizce yutar ve hata metni bırakmaz.
4. Handle'lar `U64` taşınır. İki istisna vardır: `uxjsruntime` ve `uxwasmrt` `I32` tabanlı üretim numaralı token kullanır; F80 ve F128 tipleri ise handle bile değildir — 16 baytlık değersel depolamadır ve derleyici tarafından doğrudan yönetilir (bkz. 21.6).

Birkaç kütüphane, dönüşü `SUB` olan ve değer döndürmeyen çizim/ayar fonksiyonlarıyla bu modeli tamamlar. Kural basittir: değer üreten çağrılar `FUNCTION`, sonuç üretmeyen çağrılar `SUB` biçimindedir.

### 14.3.1 Model örneklerle

Dört kısa örnek, modelin omurgayı tutan dört halkayı gösterir. Tam set (12 örnek, hata desenleriyle) Kısım 2 Devam'ın D.12 bölümündedir; buradaki kodlar da test ağacından alınmıştır.

**En yalın çift — uxconfig:** `Open`/`Close` ikilisi ve varsayılan değerle çalışan okuma:

```basic
INCLUDE "include/modules/uxconfig.uxmh"
MAIN
    DIM cfg AS U64
    cfg = uxconfig.Open("build\ffi_final_roundtrip.ini")
    ASSERT cfg <> 0
    ASSERT uxconfig.SetString(cfg, "main", "name", "uXBasic") = 1
    ASSERT uxconfig.GetString(cfg, "main", "name", "missing") = "uXBasic"
    uxconfig.Close(cfg)
END MAIN
```

**İki katmanlı handle — uxsqlite:** bağlantı (db) içinde deyim (stmt) yaşar; kapanış terstir — önce `Finalize`, sonra `Close`:

```basic
INCLUDE "include/modules/uxsqlite.uxmh"
MAIN
    DIM db AS U64
    DIM stmt AS U64
    db = uxsqlite.OpenMemory()
    ASSERT db <> 0
    stmt = uxsqlite.Prepare(db, "SELECT SUM(x) FROM t")
    ASSERT stmt <> 0
    ASSERT uxsqlite.Step(stmt) = uxsqlite.SQLITE_ROW
    ASSERT uxsqlite.ColumnI64(stmt, 0) = 6
    uxsqlite.Finalize(stmt)
    uxsqlite.Close(db)
END MAIN
```

**Desen B — uxmatrix:** `Create` açar, `Mul(a, b)` **yeni** handle döndürür, her handle için tam olarak bir `Free`:

```basic
INCLUDE "include/modules/uxmatrix.uxmh"
DIM A AS U64
DIM B AS U64
DIM C AS U64
A = uxmatrix.Create(2, 2)
B = uxmatrix.Create(2, 2)
uxmatrix.Set(A, 0, 0, 1.0)
uxmatrix.Set(B, 0, 0, 5.0)
C = uxmatrix.Mul(A, B)
PRINT uxmatrix.Get(C, 0, 0)
uxmatrix.Free(A)
uxmatrix.Free(B)
uxmatrix.Free(C)
```

**Devir — uxnn:** `DenseLayerCreate` ile açtığınız katman `NetworkAddLayer` ile ağın malı olur; tek kapanış `NetworkFree`'dir, `LayerFree` çağrılmaz:

```basic
INCLUDE "include/modules/uxnn.uxmh"
DIM net AS U64
DIM l1 AS U64
DIM l2 AS U64
uxnn.Seed(1234)
net = uxnn.NetworkCreate()
l1 = uxnn.DenseLayerCreate(2, 4, uxnn.ACT_RELU)
l2 = uxnn.DenseLayerCreate(4, 1, uxnn.ACT_SIGMOID)
uxnn.NetworkAddLayer(net, l1)
uxnn.NetworkAddLayer(net, l2)
PRINT uxnn.NetworkLayerCount(net)
uxnn.NetworkFree(net)
```

## 14.4 Sahiplik desenleri: kimi öder?

Handle'lı kütüphanelerde en kritik soru şudur: **bir işlemin sonucu olan belleği kim açtı ve kim kapatacak?** Kaynak koddan çıkan iki desen vardır ve her kütüphane bunlardan birine bağlıdır.

**Desen A — "Çıktıyı sen aç":** Fonksiyon sonuçlarını önceden açtığınız hedef handle'lara yazar. `uxmath` bu desene bağlıdır: `MatAdd(a, b, output)` çağrısında `output`'u siz `MatCreate` ile açmış olmalısınız; kütüphane yalnızca içini doldurur. `uxstats`, `uxstats2`, `uxmathcore` ve `uxaimath`'in işaretçi tabanlı fonksiyonları da bu desendir. Açtığınız her nesneyi siz kapatırsınız; kütüphane sizin adınıza bellek ayırmaz.

**Desen B — "Sonuç yeni handle":** Fonksiyon sonucu yeni bir handle olarak döner ve sahipliği size devreder. `uxmatrix` bu desene bağlıdır: `Mul(a, b)` yeni bir matris handle'ı üretir, `Transpose(a)` öyle, `Solve(a, b)` ve `Inverse(a)` öyle. Bu handle'ları siz `Free` ile kapatırsınız. `uxtensor`, `uxdataframe`, `uxgraph`, `uxgsl` ve JSON/regex dokümanları da aynı desendir.

Desen A'nın tembel kullanıcısı gereksiz bellek biriktirir; Desen B'nin tembel kullanıcısı sızdırır. Her iki desende de altın kural aynıdır: **her `Create` için tam olarak bir `Free`.**

Bir kütüphane her iki deseni birden taşır: `uxgsl` matrisleri size aittir (`MatrixCreate` açar, `MatrixFree` kapatır) ama `MatrixMultiply(a, b, output)` sonucu **sizin açtığınız** `output` handle'ına yazar — yani Desen B üretim, Desen A işlem. Aynı çift desen `uxaimath`'in tensor fonksiyonlarında da görülür: `TensorSoftmax(src, dst)` çıktıyı önceden açtığınız `dst`'ye yazar. Kütüphane bölümünde her fonksiyon hangi handle'ı açtığını, hangi handle'a yazdığını açıkça belirtir; kuralı her çağrı için yeniden okumak, modeli ezberden kullanmaktan daha güvenlidir.

Bunun ince bir istisnası vardır ve bol kazalı bir bölgedir: ödünç (borrowed) referanslar. `uxonnx2.ResultTensor(res, i)` döndürdüğü tensor'ı size vermez, ödünç verir; o tensor `ResultFree` çağrısıyla birlikte yok olur. Ona `TensorFree` uygularsanız çift serbest bırakma yapmış olursunuz. Ödünç referanslar her bölümde açıkça işaretlenir.

Ayrıca sahipliğin devri söz konusu olabilir: `uxnn.NetworkAddLayer` çağrısıyla ağa eklediğiniz katman **ağın malı olur**; `NetworkFree` onu zaten kapatır. Siz ikinci kez `LayerFree` çağırırsanız aynı handle'ı iki kez kapatmış olursunuz. Devir işlemleri bölüm içinde kalın harfle belirtilmiştir.

## 14.5 Hata bildirim desenleri

Kütüphaneler hataları bildirmek için dört deseni kullanır; hangi kütüphanenin hangisini kullandığını o bölümde açıkça yazıyoruz.

**Desen 1 — Kütüphane başına hata metni:** En yaygın desen. Modülde ya `ErrorText()` (parametresiz, son hatayı verir) ya da `LastError()` (aynı anlam) fonksiyonu bulunur. Hata tamponu thread-local'dır: farklı iş parçacıkları birbirinin hata metnini görmez. Başarılı çağrı tamponu temizler.

**Desen 2 — Çağrı başına hata metni:** `uxcapi`'nin `CallError(callHandle)` fonksiyonu gibi, hatanın tekil bir nesneye bağlı olduğu desen. `Invoke` 0 dönerse sebebi oraya bakarsınız; küresel `LastError()` ise kurulum düzeyi hataları taşır.

**Desen 3 — Dönüş kodu:** Hata metni yok, anlamlı sayı var. `uxprocess.Wait` 1/0/-1 üçlüsü döner; `uxnn` ailesi sessizce `0`, `-1` veya `NAN` döner; `uxwasmrt` ayrıca `WasmLastErrorCode` ile numaralı hata kümesi verir. Bu kütüphanelerde "sessizlik" bir hata sinyalidir: sıfır dönen bir `Create`, başarısızlıktır.

**Desen 4 — NAN + durum:** `uxgsl`'in incelikli anlaşması: kayan değer döndüren yüzey fonksiyonları bir yüzey hatasında `NAN` döndürür, siz de `LastStatus()` ile numaralı nedeni okursunuz. Durum kümesi 0'dan 9'a numaralıdır ve `StatusText(status)` metne çevirir.

Bazı kütüphaneler hata bildirmez: `uxcollections` ve `uxterminal` hata metni üretmez; geçersiz girdi güvenli nötr değerle döner. Bu bir eksiklik değil, bir tasarım kararıdır: bu kütüphaneler oyun döngüsü ve koleksiyon trafiği gibi "hata eklemez, akışa devam et" bölgelerine hizmet eder.

## 14.6 Sürüm fonksiyonları

Her kütüphane sürümünü raporlamak için bir `Version` fonksiyonu taşır; ancak dönüş biçimi üç türlüdür ve programlarınızda bunu ayırt etmeniz gerekir:

| Biçim | Örnek | Anlamı |
|---|---|---|
| Metin sürüm | `uxconfig.Version() AS STRING` → `"1.0.0"` | Kütüphanenin kendi sürümü |
| Altta yatan motor | `uxjson.Version()` → yyjson sürümü | Sarmalanan C kütüphanesinin sürümü |
| Sayısal ABI | `uxterminal.Version()` → `100`, `uxcapi.Version()` → `200` | Arabirim sözleşmesinin numarası |

`uxmathcore`, `uxstats2` gibi modüllerde sürüm değeri modülün kuşağını kodlar (`1100`, `2`); `uxgsl.ApiVersion()` ise yüzeyin büyümesini izler. Ayrıca `uxtensor.Backend()`, `uxnn.Backend()`, `uxdataset.Backend()` gibi fonksiyonlar, kütüphanenin hangi aritmetik çekirdekle derlendiğini raporlar (`"openblas-cblas"` ya da `"fallback-c"` gibi). Performansa duyarlı programlarda bu değeri açılışta okuyup günlüğe yazmak iyi bir alışkanlıktır.

## 14.7 Sabitler ve kütüphane veri tipleri

uXBasic kütüphanelerinin tip anlayışı bilinçli olarak skalerdir: yüzeyde neredeyse hiç `TYPE`/`STRUCT` tanımı yoktur. Bunun yerine üç veri taşıyıcısı kullanılır:

1. **Handle'lar** (U64/I32): karmaşık nesnelerin kimlikleri (14.3).
2. **Düzleştirilmiş argümanlar**: C tarafındaki `struct`'lar (renk, vektör, dikdörtgen) uXBasic yüzeyinde ayrı ayrı sayısal argümanlara açılır. `uxraylib`'in `ClearBackground(r, g, b, a)` imzası bu yolla doğar; 10'dan fazla argüman gerektiren durumlar için raylib ailesi **slot** mekanizması sunar (26. bölüm).
3. **Paketli sayılar**: RGBA renk `U32` içine `r | g << 8 | b << 16 | a << 24` düzeniyle paketlenir; `uxsdl3`'ün `PackRGBA`/`UnpackR`/`UnpackG`/`UnpackB`/`UnpackA` yardımcıları bu paketi açar.

Bununla birlikte bazı kütüphaneler, C tarafındaki değer kümelerini sabit aileleriyle tanımlar. Siz bu kitapta şunlarla karşılaşacaksınız: `uxcollections`'ın `UXVKind` değer kodları (`0=NULL, 1=I64, 2=F64, 3=STR, 4=PTR`) ve koleksiyon tür kodları; `uxcapi`'nin `KIND_VOID`'tan `KIND_UNION`'a uzanan 17 tip kodu; `uxonnx2`'nin `DTYPE_F32`…`DTYPE_STRING` kümesi ve `PROVIDER_CPU/DIRECTML/CUDA/AUTO` kümesi; `uxnn` ailesinin `ACT_*` ve `INIT_*` kümeleri; `uxmathcore`'un `UXMC_TYPE_I8`'ten `UXMC_TYPE_F64`'e on tip kodu.

Yüzeyde tanımlı gerçek sınıf tipi yalnızca bir tanedir: `libsx/uxclz/uxclz_object.bas` içindeki `CLASS UxClzObject`, yerel nesne kayıt defteri handle'larını bir uXBasic sınıfı gibi kullanmanızı sağlar (27. bölüm). Buna karşılık dilin kendi `F80` ve `F128` tipleri, kütüphane olmadan dil düzeyinde 16 baytlık geniş kayan değerler taşır ve bölüm 21.6'daki çalışma anı DLL'leriyle desteklenir.

## 14.8 Kütüphane listesi

Deponun resmî kütüphane yüzeyi envanteri (`docs/kitaplar/_ortak/kutuphane_yuzeyi.md`), 46 kütüphane ve 2422 yüzey fonksiyonu sayar. Bu kitabın üçüncü kısmı şu aileleri kaplar:

| Aile | Kütüphaneler | Bölüm |
|---|---|---|
| Sistem ve dosya | uxsystem, uxfs, uxpath, uxprocess, uxconfig, uxdatetime, uxlog, uxuuid | 15 |
| Koleksiyonlar | uxcollections | 16 |
| Metin ve biçim | uxjson, uxregex, uxcompress, uxarchive | 17 |
| Güvenlik | uxcrypto | 18 |
| Çağrı motoru | uxcapi | 19 |
| Matematik çekirdeği | uxmath, uxmathcore, uxmatrix, uxtensor | 20 |
| Bilim | uxstats, uxstats2, uxgraph, uxgsl | 21 |
| Veri bilimi | uxdataframe, uxdataset | 22 |
| Yapay zekâ | uxnn, uxnn2, uxnn3, uxaimath, uxonnx, uxonnx2, uxllama, uxllamax | 23 |
| Dil motorları | uxpython, uxjsruntime, uxwasmrt | 24 |
| Ağ ve veri | uxhttp, uxsqlite | 25 |
| Grafik ve ses | uxraylib (+ math, 3d_cpu, s100, s60), uxsdl3, uxterminal | 26 |
| Mantık ve kayıt defteri | uxlogic, uxclz, uxclazz_support, uxscalar_module | 27 |
| Geliştirme | büyük sayı çalışma anı (bigfp, fp80, fp128), cbase_common, fb_common | 21.6 ve 28 |

Bir kütüphaneyi kullanmaya başlamadan önce o bölümdeki "yaşam döngüsü" paragrafını bir kez okuyun: çağrı sırası yanlış kurulduğunda kütüphanelerin çoğu sessizce bozulur, ve sessiz bozulma, çığlık atan bozulmadan çok daha pahalıdır.

---
# Bölüm 15 — Sistem ve Dosya Kütüphaneleri

Bu bölümdeki sekiz kütüphane, programınızın işletim sistemine uzanan elleridir: dosya sistemi, yol kuralları, dış süreçler, ayar dosyaları, saat, günlük, kimlik ve makine bilgisi. Hepsi FreeBASIC tabanlı gerçeklemeler üzerine kurulu `Win32` çağrılarıdır ve ortak bir üslup taşır: `U64` handle, `1/0` başarı kodu, kütüphane başına `ErrorText()`.

## 15.1 uxsystem — makine, kullanıcı ve ortam

**Amaç.** Programınızın içinde çalıştığı dünya hakkında yanıt verir: makine kim kimdir, hangi dizinlerdeyiz, kaç işlemci var, bellek ne durumda, ortam değişkenleri nelerdir. 25 fonksiyonlu bu kütüphane handle kullanmaz; tüm fonksiyonlar doğrudan sorgudur.

**Fonksiyonlar (25):**

| Grup | Fonksiyonlar |
|---|---|
| Kimlik | `ComputerName() AS STRING`, `UserName() AS STRING`, `ProcessId() AS U32`, `ThreadId() AS U32`, `IsAdministrator() AS I32`, `Is64Bit() AS I32` |
| Dizinler | `WindowsDirectory()`, `SystemDirectory()`, `TempDirectory()`, `CurrentDirectory()` — hepsi `AS STRING`; `SetCurrentDirectory(path AS STRING) AS I32`; `ExecutablePath() AS STRING` |
| Ortam | `EnvironmentGet(name AS STRING) AS STRING`, `EnvironmentSet(name AS STRING, value AS STRING) AS I32`, `EnvironmentDelete(name AS STRING) AS I32` |
| Donanım | `CpuCount() AS I32`, `Architecture() AS I32`, `MemoryTotal() AS U64`, `MemoryAvailable() AS U64`, `MemoryLoadPercent() AS I32`, `ScreenWidth() AS I32`, `ScreenHeight() AS I32` |
| Zaman | `TickCountMs() AS U64` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `TempDirectory` sırayla `TEMP`, sonra `TMP` ortam değişkenine bakar; ikisi de yoksa `C:\Windows\Temp` sabitini döndürür. `EnvironmentDelete` bir ortam değişkenini `NULL` değere ayarlayarak yok eder. `Architecture`, Win32 işlemci mimari numarasını raporlar: `0` x86, `9` x64, `12` ARM64. `MemoryLoadPercent` başarısızlıkta `-1` döndürür — bu, `0..100` aralığından ayırt edilebilmesi için bilinçli seçilmiş tek hata değeridir. `CpuCount`, sistemin gördüğü işlemci sayısını verir. Sorgu fonksiyonları başarısızlıkta boş metin döndürür ve `ErrorText` doldurur; sayısal sorgular `0` döndürür.

**Örnek** (`tests/libraries/freebasic_a_group/freebasic_a_group_smoke.uxb`'den):

```basic
base = uxsystem.TempDirectory() & "uxb_fb_a_group_test"
ASSERT uxfs.CreateDirectories(base) = 1
ASSERT uxsystem.CpuCount() > 0
```

## 15.2 uxfs — dosya sistemi işlemleri

**Amaç.** Varlık denetimi, klasör ve dosya oluşturma, silme, kopyalama, taşıma, boyut ve öznitelik okuma, tüm-metin oku/yaz/ekle ve joker karakterli (wildcard) numaralandırma. 23 fonksiyon; numaralandırıcı bir `U64` handle taşır, geri kalan her şey handle'sızdır.

**Fonksiyonlar (23):**

| Grup | Fonksiyonlar |
|---|---|
| Varlık | `Exists(path AS STRING) AS I32`, `FileExists(path AS STRING) AS I32`, `DirectoryExists(path AS STRING) AS I32` |
| Oluşturma | `CreateDirectory(path AS STRING) AS I32`, `CreateDirectories(path AS STRING) AS I32` |
| Silme | `DeleteFile(path AS STRING) AS I32`, `RemoveDirectory(path AS STRING) AS I32` |
| Kopyala/Taşı | `CopyFile(source AS STRING, target AS STRING, overwrite AS I32) AS I32`, `Move(source AS STRING, target AS STRING, overwrite AS I32) AS I32` |
| Bilgi | `FileSize(path AS STRING) AS I64`, `GetAttributes(path AS STRING) AS U32`, `SetAttributes(path AS STRING, attributes AS U32) AS I32` |
| Tüm metin | `ReadAllText(path AS STRING) AS STRING`, `WriteAllText(path AS STRING, text AS STRING) AS I32`, `AppendText(path AS STRING, text AS STRING) AS I32` |
| Numaralandır | `EnumOpen(pattern AS STRING) AS U64`, `EnumNext(handle AS U64) AS I32`, `EnumName(handle AS U64) AS STRING`, `EnumIsDirectory(handle AS U64) AS I32`, `EnumSize(handle AS U64) AS U64`, `EnumClose(handle AS U64)` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `CreateDirectory` idempotenttir: klasör zaten varsa yine `1` döndürür. `CreateDirectories` üst klasörleri özyinelemeli açar — `"C:\uyg\v1\veri"` yolunun hiçbiri yoksa hepsini kurar. `CopyFile` hedefin üst klasörünü kendisi oluşturur; `overwrite <> 0` verilmemişse var olan hedefi ezmez. `Move`, kopyalama yedekli taşıma yapar; `overwrite` verildiğinde var olan hedefin üzerine yazar. `FileSize` başarısızlıkta `-1`, `GetAttributes` başarısızlıkta `0xFFFFFFFF` döndürür; ikisi de geçerli değer aralığından bilinçli olarak dışarıdadır. `ReadAllText` ikili kipte ham bayt okur, dönüşüm yapmaz — metin dışı dosyalarda dikkat.

Numaralandırıcının ritmi öğrenilmelidir: `EnumOpen` ilk kaydı hazır getirir, **ilk** `EnumNext` çağrısı bu ilk kaydı rapor eder; sonraki çağrılar sırayla ilerler. `"."` ve `".."` girdileri hiç rapor edilmez. `EnumName` geçerli kaydın adını, `EnumIsDirectory` klasör mü olduğunu, `EnumSize` bayt cinsinden boyutu verir. İşiniz bitince `EnumClose` çağırın.

**Örnek** (`freebasic_a_group_smoke.uxb`'den):

```basic
base = uxsystem.TempDirectory() & "uxb_fb_a_group_test"
ASSERT uxfs.CreateDirectories(base) = 1
f = uxpath.Join(base, "sample.txt")
ASSERT uxfs.WriteAllText(f, "uXBasic") = 1
ASSERT uxfs.FileExists(f) = 1
ASSERT uxfs.ReadAllText(f) = "uXBasic"
```

## 15.3 uxpath — yol kurallama ve ayrıştırma

**Amaç.** Yolları birleştirmek, tam yola çözümlemek, dosya adı/uzantı/kök adı ayırmak ve bir yolun başka bir yolun içinde olup olmadığını denetlemek. 14 fonksiyon; tümü handle'sız, tüm çıktılar ters eğik çizgi (`\`) ile normalize edilir.

**Fonksiyonlar (14):**

| Grup | Fonksiyonlar |
|---|---|
| Birleştirme | `Join(a AS STRING, b AS STRING) AS STRING`, `Combine3(a AS STRING, b AS STRING, c AS STRING) AS STRING` |
| Çözümleme | `Full(path AS STRING) AS STRING`, `Normalize(path AS STRING) AS STRING`, `IsAbsolute(path AS STRING) AS I32` |
| Ayrıştırma | `FileName(path AS STRING) AS STRING`, `DirectoryName(path AS STRING) AS STRING`, `Extension(path AS STRING) AS STRING`, `Stem(path AS STRING) AS STRING`, `ChangeExtension(path AS STRING, ext AS STRING) AS STRING`, `HasExtension(path AS STRING, ext AS STRING) AS I32` |
| Güvenlik | `IsInside(rootPath AS STRING, childPath AS STRING) AS I32` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `Join`, ilk yolun sonuna ayraç yoksa ekler, ikinci yolun başındaki ayraçları söker; boş parçaları sessizce atlar — `uxpath.Join(base, "sample.txt")` örüntüsü bu kitapta defalarca göreceğiniz deyimdir. `Full` ve `Normalize` aynı işi yapar: göreli yolları çalışma dizinine göre tam yola çözer. `IsAbsolute`, `X:\` sürücü formu veya `\\` ile başlayan UNC yolunu tanır. `Extension` nokta **dahil** döner (`".txt"`); `ChangeExtension`'e uzantıyı noktasız verirseniz noktayı kendisi ekler. `HasExtension` büyük/küçük harf duyarsızdır. `IsInside`, iki yolu da tam yola çözüp küçük harfe çevirerek kök önekini arar; klasör güvenliği gerektiren programlarda (örneğin bir arşivin yalnız belirli klasöre açılması) bu denetimi her zaman kendiniz yapmadan önce `IsInside` ile kurun.

## 15.4 uxprocess — dış süreç yönetimi

**Amaç.** Başka bir programı başlatmak, beklemek, çıkış kodunu okumak, gerektiğinde sonlandırmak ve belge/URL'yi sistem varsayılan uygulamasıyla açmak. 11 fonksiyon; süreç bir `U64` handle'dır.

**Fonksiyonlar (11):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam döngüsü | `Start(command AS STRING, cwd AS STRING, hidden AS I32) AS U64`, `Wait(handle AS U64, timeoutMs AS U32) AS I32`, `Kill(handle AS U64, exitCode AS U32) AS I32`, `Close(handle AS U64)` |
| Durum | `IsRunning(handle AS U64) AS I32`, `ExitCode(handle AS U64) AS I32`, `ProcessId(handle AS U64) AS U32` |
| Kolaylık | `RunWait(command AS STRING, cwd AS STRING, hidden AS I32, timeoutMs AS U32) AS I32`, `ShellOpen(target AS STRING, parameters AS STRING, cwd AS STRING, showCommand AS I32) AS I32`, `CurrentProcessId() AS U32` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `Start`, komutu verilen çalışma dizininde başlatır; `hidden <> 0` pencereyi gizler. Başarısızlık `0` handle'dır. `Wait` üçlü anlaşma döndürür: `1` süreç bu beklemede bitti, `0` süreç hâlâ çalışıyor (zaman aşımı), `-1` bekleme hatası. `ExitCode`, geçersiz handle'da `-1` döndürür; `IsRunning` "hâlâ çalışıyor" etiketli özel durum koduyla karşılaştırma yapar. `RunWait`, `Start → Wait → ExitCode` zincirini tek adımda kurar ve **başlatılamayan ya da zamanında bitmeyen süreç için `-1`** döndürür — çıkış kodlarıyla karışmasın diye. Böylece `kod = uxprocess.RunWait("cmd /c exit 3", klasor, 1, 10000)` çağrısında `kod = 3` olmasını güvenle bekleyebilirsiniz. `ShellOpen` bir belge ya da adresi sistem varsayılan uygulamasına verir; dönüş `32`'den büyükse çağrı kabul edilmiştir. `Close`, hem süreç hem iş parçacığı handle'larını kapatır — süreçten çıkıldıktan sonra bile çağrılmalıdır.

**Örnek** (`docs/kitaplar/_ortak/ornekler/64_kv_kutuphane/ayar_gunluk_surec.uxb`'den):

```basic
kod = uxprocess.RunWait("cmd /c exit 3", klasor, 1, 10000)
PRINT "dis komut cikis kodu: "; kod
```

## 15.5 uxconfig — INI ayar dosyaları

**Amaç.** Klasik `bölüm/anahtar=değer` biçimindeki INI dosyalarını okumak ve yazmak. 16 fonksiyon; ayar dosyası bir `U64` handle'dır ve dosya yolu handle içinde taşınır.

**Fonksiyonlar (16):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Open(path AS STRING) AS U64`, `Close(handle AS U64)`, `Path(handle AS U64) AS STRING` |
| Okuma | `GetString(handle AS U64, section AS STRING, key AS STRING, defaultValue AS STRING) AS STRING`, `GetI64(...) AS I64`, `GetF64(...) AS F64`, `GetBoolean(handle AS U64, section AS STRING, key AS STRING, defaultValue AS I32) AS I32`, `HasKey(handle AS U64, section AS STRING, key AS STRING) AS I32` |
| Yazma | `SetString(... AS STRING) AS I32`, `SetI64(...) AS I32`, `SetF64(...) AS I32`, `SetBoolean(... AS I32) AS I32` — dördü de `1` başarı, `0` hata |
| Silme | `DeleteKey(handle AS U64, section AS STRING, key AS STRING) AS I32`, `DeleteSection(handle AS U64, section AS STRING) AS I32` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `Open` üst klasörleri kendisi kurar; dosya yoksa ilk yazıda doğar. Okuma fonksiyonları asla başarısız olmaz: anahtar yoksa **varsayılanı** döndürürler. `GetBoolean` okurken `"1"`, `"true"`, `"yes"`, `"on"` değerlerini (büyük/küçük harf duyarsız) `1` olarak yorumlar; yazarken `"true"`/`"false"` yazar. `HasKey` bir gizli işaret metniyle çalışır: anahtar yoksa `0`, varsa `1`. Geçersiz handle'da okuma fonksiyonları varsayılanı, yazma fonksiyonları `0`'ı döndürür. Bu kütüphane metinleri sistem ANSI kod sayfasıyla taşır; Türkçe karakterli anahtarlar kullanırken ortamınızın kod sayfasını göz önünde bulundurun.

**Örnek** (`freebasic_a_group_smoke.uxb`'den):

```basic
cfg = uxconfig.Open(uxpath.Join(base, "test.ini"))
ASSERT cfg <> 0
ASSERT uxconfig.SetString(cfg, "main", "name", "uXBasic") = 1
ASSERT uxconfig.GetString(cfg, "main", "name", "") = "uXBasic"
uxconfig.Close(cfg)
```

Kalıcılığı kanıtlayan tam senaryo (`yaz → kapat → yeniden aç → oku`) `docs/kitaplar/_ortak/ornekler/64_kv_kutuphane/ayar_gunluk_surec.uxb` içinde durur; ayar dosyası yöneten gerçek bir uygulamanın iskeletini orada bulursunuz.

## 15.6 uxdatetime — zaman ölçümü ve biçimlendirme

**Amaç.** Unix milisaniyesi, dosya zamanı, monotonik yüksek çözünürlüklü sayaç, ISO-8601 biçimlendirme ve çözümleme, zaman aritmetiği ve uyku. 12 fonksiyon; handle yoktur.

**Fonksiyonlar (12):**

| Grup | Fonksiyonlar |
|---|---|
| Okuma | `UnixMillisecondsUtc() AS I64`, `FileTimeUtc() AS U64`, `MonotonicTicks() AS I64`, `MonotonicFrequency() AS I64` |
| Biçim | `FormatUtc(unixMilliseconds AS I64) AS STRING`, `FormatLocal(unixMilliseconds AS I64) AS STRING`, `ParseUtc(iso8601 AS STRING) AS I64` |
| Aritmetik | `AddMilliseconds(unixMilliseconds AS I64, delta AS I64) AS I64`, `DifferenceMilliseconds(laterMilliseconds AS I64, earlierMilliseconds AS I64) AS I64` |
| Bekleme | `SleepMilliseconds(milliseconds AS U32)` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** Kitapta iki saat kavramı birbirinden kesin olarak ayrılır: **duvar saati** (`UnixMillisecondsUtc`, `FileTimeUtc`) kullanıcıya gösterilecek damgalar içindir ve sistem saatiyle birlikte ileri geri gidebilir; **monotonik saat** (`MonotonicTicks`, `MonotonicFrequency`) süre ölçümü içindir ve asla geri gitmez. Süre ölçümü örüntüsü şudur: iki `MonotonicTicks` değeri alıp farkını `MonotonicFrequency`'ye bölmek. `FileTimeUtc` 100 nanosaniye biriminde, 1601-01-01 tabanlıdır; dönüşüm sabiti `FILETIME = unixMs * 10000 + 116444736000000000` biçimindedir.

`FormatUtc` çıktısı `YYYY-MM-DDTHH:MM:SS.mmmZ` biçimindedir; `FormatLocal` yerel saate çevirir ve çıktısında `Z` eki ile milisaniye **yoktur** (`YYYY-MM-DD HH:MM:SS`). `ParseUtc` en az 19 karakterlik (`YYYY-MM-DDTHH:MM:SS`) ISO metni bekler; 23 ve üzeri karakterde 21. karakterden itibaren üç haneli milisaniye okur. Bozuk ya da kısa girdi `-1` döndürür. `DifferenceMilliseconds(later, earlier)` çağrısında sıra önemlidir: önce **sonraki**, sonra **önceki** damga gelir; sonuç pozitif süre demektir.

## 15.7 uxlog — dosya günlüğü

**Amaç.** Programa eklenen mesajları damgalı satırlar hâlinde dosyaya yazmak; önem seviyesi filtresi ve dosya boyutu eşiğiyle rotasyon. 13 fonksiyon; günlük dosyası bir `U64` handle'dır.

**Fonksiyonlar (13):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Open(path AS STRING, minLevel AS I32, rotateBytes AS U64) AS U64`, `Close(handle AS U64)`, `Flush(handle AS U64)` |
| Yazma | `Write(handle AS U64, level AS I32, message AS STRING) AS I32`, `Trace(handle AS U64, message AS STRING) AS I32`, `Debug(..., message AS STRING) AS I32`, `Info(...) AS I32`, `Warning(...) AS I32`, `Error(handle AS U64, message AS STRING) AS I32`, `Fatal(...) AS I32` |
| Ayar | `SetLevel(handle AS U64, level AS I32) AS I32` |
| Genel | `Version() AS STRING`, `LastError() AS STRING` |

**Seviye kodları.** `0 = TRACE, 1 = DEBUG, 2 = INFO, 3 = WARN, 4 = ERROR, 5 = FATAL`. Adlandırılmış yazma fonksiyonları (`Info`, `Error` vb.) bu kodları sizin yerinize kullanır.

**Davranış notları.** Satır biçimi şudur: `[GG-AA-YYYY SS:DD:NN] [SEVIYE] mesaj`. Seviyesi `minLevel`'in altındaki mesajlar yazılmaz; ama bu bir hata değildir ve çağrı yine `1` döndürür — filtre normal akış sayılır. Rotasyon: her yazma öncesinde dosya boyutu `rotateBytes`'i aştıysa mevcut dosya `dosya.1` adına taşınır ve yeni dosya açılır; `rotateBytes = 0` rotasyonu tamamen kapatır. `Open` üst klasörleri kurar; dosya açılamazsa `0` handle ve hata metni döner. `Flush`, dosyayı kapatıp ekleme kipinde yeniden açarak yazma tamponunu diske boşaltır; program kritik bir adımdan önce `Flush` çağırmayı alışkanlık edinmelidir.

**Örnek** (`freebasic_a_group_smoke.uxb`'den):

```basic
logger = uxlog.Open(uxpath.Join(base, "test.log"), 0, 1048576)
ASSERT logger <> 0
ASSERT uxlog.Info(logger, "smoke") = 1
uxlog.Close(logger)
```

## 15.8 uxuuid — GUID üretimi ve denetimi

**Amaç.** Evrensel benzersiz kimlik (GUID) üretmek, biçimini normalize etmek, geçerliliğini sınamak. 9 fonksiyon; handle yoktur.

**Fonksiyonlar (9):**

| Grup | Fonksiyonlar |
|---|---|
| Üretim | `NewUuid() AS STRING`, `Nil() AS STRING` |
| Denetim | `IsValid(uuid AS STRING) AS I32`, `IsNil(uuid AS STRING) AS I32`, `Equal(a AS STRING, b AS STRING) AS I32` |
| Biçim | `Normalize(uuid AS STRING) AS STRING`, `WithoutBraces(uuid AS STRING) AS STRING` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** Kanonik biçim küçük harflidir ve süslü parantezlidir: `{XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX}` (8-4-4-4-12). `Nil`, tamamen sıfırlardan oluşan nil-GUID'i verir. `IsValid` ve `Normalize` girdide **süslü parantez arar**; parantezsiz metin geçersiz sayılır. `Normalize` geçersiz girdide boş metin ve `"invalid uuid"` hatası döndürür. `WithoutBraces`, normalize edilmiş metnin ortasındaki 36 karakteri verir — süslü parantezlerdendirilmiş biçim. `Equal`, iki tarafı da normalize edip karşılaştırır; ilk metin bozuksa `0` döner. Kayıt anahtarı, oturum kimliği, dağıtım paket kimliği gibi yerlerde bu kütüphane kimliği taşır.

**Örnek** (`freebasic_a_group_smoke.uxb`'den):

```basic
id = uxuuid.NewUuid()
ASSERT uxuuid.IsValid(id) = 1
```

## 15.9 Birlikte çalışırken: ayar–günlük–süreç üçlüsü

Bu ailenin gerçek gücü, üyelerinin birbirine eklenmesinden doğar. Aşağıdaki örüntüyü kendi programlarınızda birebir kullanabilirsiniz: program açılışında `uxconfig` ile ayarları oku, `uxlog` ile günlüğü aç, uzun işleri `uxprocess` ile dışarıda koştur, her adımı `uxdatetime`'in monotonik saatiyle ölç. `docs/kitaplar/_ortak/ornekler/64_kv_kutuphane/ayar_gunluk_surec.uxb` örneği tam bu örüntüyü sergiler: ayar dosyasına yazıp kapatır, yeniden açarak kalıcılığı kanıtlar, dış komutun çıkış kodunu günlüğe damgalar. Bu üçlü, masaüstü araçlarından sunucu yardımcılarına kadar her uXBasic programının omurgası olarak tasarlanmıştır.

---
# Bölüm 16 — Koleksiyonlar: uxcollections

## 16.1 Amaç ve genel bakış

`uxcollections`, GLib tabanlı hazır koleksiyon ailesidir: **liste, yığın, kuyruk, çift uçlu kuyruk, sözlük, küme, sıralı ağaç ve n-dallı düğüm ağacı**. 210 yüzey fonksiyonuyla kitabın en kalabalık tek kütüphanesidir; ancak her aile aynı kalıbı izlediği için öğrenme yükü düşüktür: her koleksiyon bir `U64` handle'dır, her ailenin `New`/`Free`/`Count` üçlüsü, değer ekleme/okuma/arama fonksiyonları aynı ad düzenini taşır.

İki kütüphanenin burada **olmaması** bilinçli bir karardır: graf yapıları `uxgraph`'ta (21.5), tablo biçimli veri `uxdataframe`'te (22.1) yaşar. Kütüphane bunu sorgulanabilir kılar: `GraphBackendAvailable()` ve `DataframeBackendAvailable()` fonksiyonları, ilgili modüllerin ayrı kütüphaneler olarak hazır olup olmadığını raporlar.

**Değer kodları.** Koleksiyonlar dört tip değer taşır; `GetKind` ailesi bu kodları raporlar:

| Kod | Anlam |
|---|---|
| 0 | NULL (boş) |
| 1 | I64 (64-bit tam sayı) |
| 2 | F64 (64-bit kayan) |
| 3 | STR (metin) |
| 4 | PTR (işaretçi) |

**Koleksiyon tür kodları** (C tarafındaki tanımla birebir): `C_LIST=1, C_STACK=2, C_QUEUE=3, C_DEQUE=4, C_DICT=5, C_SET=6, C_TREE=7, C_NODE=8`.

## 16.2 Liste (LIST)

Liste, sıralı ve indeksli büyüyen dizidir; 54 fonksiyonla ailenin en zengin üyesidir. Tüm indeksler **0 tabanlıdır**.

**Temel (15):** `ListNew() AS U64`, `ListFree(h AS U64)`, `ListCount(h AS U64) AS I64`, `ListClear(h AS U64)`, `ListPushI64(h AS U64, x AS I64)`, `ListPushF64(h AS U64, x AS F64)`, `ListPushStr(h AS U64, s AS STRING)`, `ListRemoveAt(h AS U64, idx AS I64) AS I32`, `ListGetI64(h AS U64, idx AS I64) AS I64`, `ListGetF64(...) AS F64`, `ListGetStr(...) AS STRING`, `ListSetI64(h AS U64, idx AS I64, x AS I64) AS I32`, `ListSetF64(...) AS I32`, `ListSetStr(...) AS I32`, `ListGetKind(h AS U64, idx AS I64) AS I32`.

**Sıralama (3):** `ListSort(h AS U64)` sayısal artan sıralar (I64/F64 karışık listelerde sayısal değerle çalışır); `ListSortAlpha(h AS U64)` metinsel artan sıralar; `ListReverse(h AS U64)` ters çevirir.

**İstatistik (11):** `ListSum(h AS U64) AS F64`, `ListAverage`, `ListMin`, `ListMax`, `ListRange`, `ListMedian`, `ListPercentile(h AS U64, p AS F64) AS F64`, `ListVariance`, `ListStdDev`, `ListStdErr`, `ListMode`. `ListVariance` **popülasyon** varyansıdır (n'e böler); `ListStdErr` `stddev / √n` formülüyle standart hatadır; `ListPercentile` `p`'yi `0..100` aralığına kırpar ve lineer interpolasyon yapar; `ListMode` en sık sayısal değeri bulur. Boş listede tüm istatistikler `0` döndürür.

**Metin (9):** `ListJoin(h AS U64, sep AS STRING) AS STRING`, `ListSplitToList(text AS STRING, sep AS STRING) AS U64`, `ListToUpper(h AS U64) AS U64`, `ListToLower(h AS U64) AS U64`, `ListCapitalize(h AS U64) AS U64`, `ListTrim(h AS U64) AS U64`, `ListFilterByPrefix(h AS U64, prefix AS STRING) AS U64`, `ListFilterBySuffix(h AS U64, suffix AS STRING) AS U64`, `ListFilterContains(h AS U64, needle AS STRING) AS U64`. Metin dönüşümleri ve filtreler **yeni liste** döndürür; kaynak değişmez.

**Arama ve yapı (16):** `ListIndexOfI64/F64/Str(h, x) AS I64` bulunamayanda **-1**; `ListContainsI64/F64/Str` → `I32`; `ListCountValueI64/F64/Str` değerin kaç kez geçtiğini sayar; `ListSlice(h AS U64, startIdx AS I64, endIdx AS I64) AS U64` yarım-açık `[start, end)` aralığını keser (sınırlar kırpılır); `ListExtend(dstH AS U64, srcH AS U64)` hedefe ekler; `ListInsertAtI64/F64/Str(h, idx, x) AS I32` (ekleme için `idx = ListCount` geçerlidir); `ListUnique(h AS U64) AS U64`, `ListClone(h AS U64) AS U64` — ikisi de yeni liste döndürür.

## 16.3 Yığın, kuyruk, çift uçlu kuyruk

**Yığın (LIFO, 21):** `StackNew/Free/Count/Clear/IsEmpty`, `StackPushI64/F64/Str`, `StackPopI64/F64/Str`, `StackPeekKind/PeekI64/PeekF64/PeekStr`, `StackClone`, `StackContainsI64/F64/Str`, `StackToList`, `StackPushRange(h AS U64, listH AS U64)`. Ekleme üstten, çekme üstten yapılır.

**Kuyruk (FIFO, 21):** `QueueNew/Free/Count/Clear/IsEmpty`, `QueuePushI64/F64/Str` (arkaya ekler), `QueuePopI64/F64/Str` (önden çeker), `QueuePeekKind/I64/F64/Str`, `QueueClone`, `QueueContainsI64/F64/Str`, `QueueToList`, `QueuePushRange(h, listH)`.

**Çift uçlu kuyruk (33):** Deque her iki uçtan ekleyip çıkarır: `DequePushFrontI64/F64/Str`, `DequePushBackI64/F64/Str`, `DequePopFrontI64/F64/Str`, `DequePopBackI64/F64/Str`, `DequePeekFrontKind/BackKind`, `DequePeekFrontI64/F64/Str`, `DequePeekBackI64/F64/Str`, `DequeIsEmpty`, `DequeClear`, `DequeClone`, `DequeContainsI64/F64/Str`, `DequeToList`, `DequePushRangeFront(h, listH)`, `DequePushRangeBack(h, listH)`, `DequeRotate(h AS U64, n AS I64)` — `n > 0` öne doğru döndürür.

Boş yığın/kuyruktan `Pop`/`Peek` çağrısı çökmez: sayı için `0`, metin için `""`, `PeekKind` için `0` (NULL) döner. Tip güvenliği sizdedir: `PushStr` ile koyduğunuz değeri `PopI64` ile çekmek tanımsız sonuç üretir; emin olmadığınızda önce `PeekKind` ile bakın.

## 16.4 Sözlük (DICT) — ekleme sıralı

Sözlük, metin anahtarla değer saklar ve **ekleme sırasını korur** — ilk eklenen anahtar ilk sırada kalır, `DictKeyAt` bu sırayla erişir. Bu sıralama, dilin `FOR EACH` döngüsünün beklediği düzeni kasten eşler. 37 fonksiyon:

**Temel:** `DictNew() AS U64`, `DictFree(h)`, `DictCount(h) AS I64`, `DictSetI64(h AS U64, key AS STRING, x AS I64)`, `DictSetF64(h, key, x AS F64)`, `DictSetStr(h, key, s AS STRING)`, `DictHas(h, key) AS I32`, `DictRemove(h, key) AS I32`, `DictGetI64(h, key) AS I64`, `DictGetF64(h, key) AS F64`, `DictGetStr(h, key) AS STRING`, `DictGetKind(h, key) AS I32`.

**Sıralı erişim:** `DictKeyAt(h AS U64, idx AS I64) AS STRING`, `DictKeysAsList(h) AS U64`, `DictValuesAsList(h) AS U64`, `DictFirstKey(h) AS STRING`, `DictLastKey(h) AS STRING`, `DictPopFirst(h) AS I32`, `DictPopLast(h) AS I32`, `DictIsEmpty(h) AS I32`.

**Varsayılanlı okuma:** `DictGetOrDefaultI64(h, key, defVal AS I64) AS I64`, `DictGetOrDefaultF64(...)`, `DictGetOrDefaultStr(...)`; ekleme-sayma örüntüsünün temel taşı `DictSetDefaultI64/F64/Str` — anahtar yoksa varsayılanı koyar ve **koyduğu değeri** döndürür.

**Pop ve birleşim:** `DictPopI64/F64/Str(h, key)` değeri okuyup anahtarı siler; `DictContainsValueI64/F64/Str(h, x)` değer tarafında arar; `DictClone(h) AS U64`, `DictUpdate(dstH, srcH)` yerinde birleştirir, `DictMerge(aH, bH) AS U64` yeni sözlük üretir, `DictInvert(h) AS U64` anahtarla değeri yer değiştirir (değerler metne çevrilir), `DictEquals(aH, bH) AS I32` içerik eşitliği raporlar.

## 16.5 Küme (SET) — ekleme sıralı

Küme, tekrarsız metin öğeleri saklar ve küme cebirinin tam arsene taşır (21 fonksiyon): `SetNew/Free/Count/IsEmpty`, `SetAdd(h, key)`, `SetContains(h, key) AS I32`, `SetRemove(h, key) AS I32`, `SetKeyAt(h, idx) AS STRING`, `SetUnion(aH, bH) AS U64`, `SetIntersect(aH, bH) AS U64`, `SetDifference(aH, bH) AS U64`, `SetSymmetricDifference(aH, bH) AS U64`, `SetIsSupersetOf(aH, bH) AS I32`, `SetIsSubsetOf(aH, bH) AS I32`, `SetIsDisjoint(aH, bH) AS I32`, `SetEquals(aH, bH) AS I32`, `SetToList(h) AS U64`, `SetClone(h) AS U64`, `SetAddRange(h, listH)`, `SetRemoveRange(h, listH)`, `SetPop(h) AS STRING`.

Küme işlemlerinin her biri **yeni küme** döndürür; kaynak kümeler bozulmaz. Bir metin listesini tekrarlardan arındırmanın en kısa yolu şudur: `ListSplitToList` ile böl, `SetAddRange` ile kümeye al, `SetToList` ile geri listeye dök.

## 16.6 Sıralı ağaç ve düğüm ağacı

**Sıralı ağaç (13):** `TreeNew/Free/Count`, `TreeHeight(h) AS I64`, `TreeSetI64(h, key, x)`, `TreeSetF64(h, key, x)`, `TreeSetStr(h, key, s)`, `TreeHas(h, key) AS I32`, `TreeGetI64/GetF64/GetStr(h, key)`, `TreeGetKind(h, key) AS I32`, `TreeRemove(h, key) AS I32`. Ağaç anahtar sırasına göre düzenli tutar; sözlükten farkı budur.

**N-dallı düğüm ağacı (7):** `NodeNewStr(s AS STRING) AS U64`, `NodeFree(h)`, `NodeAppendChildStr(h, s) AS U64`, `NodeChildCount(h) AS I64`, `NodeDepth(h) AS I64`, `NodeMaxHeight(h) AS I64`, `NodeGetStr(h) AS STRING`. Her düğüm bir metin taşır ve alt düğümler ekler; yorum ağaçları ve hiyerarşik veri için tasarlanmıştır.

## 16.7 Davranış kuralları

Kütüphanenin tamamı için geçerli beş kural şunlardır:

1. **Hata bildirimi yoktur.** Geçersiz handle ya da sınır dışı indeks güvenli nötr değerle döner: `0`, `""`, `-1`. `ListIndexOf`'un `-1`'i "bulunamadı" demektir; sınır dışı `ListSet*`'in `0`'ı ise "yazılamadı".
2. **Metin dönüşleri geçicidir.** `ListGetStr`, `DictGetStr`, pop/peek metinleri ve `ListJoin` çıktısı, kütüphanenin iş parçacığı-yerel statik tamponlarında yaşar; **bir sonraki kütüphane çağrısı üzerine yazılır**. Metni uzun süre saklayacaksanız kendi `STRING` değişkeninize kopyalayın.
3. **İstatistiklerde boş liste sıfırdır**, `NAN` değil.
4. **DICT/SET ekleme sıralıdır** ve `DictKeyAt`/`SetKeyAt` bu sırayı verir.
5. **Handle kapatma zorunludur**; 210 fonksiyonun hiçbiri sizin yerinize `Free` yapmaz.

**Takma ad dosyası.** `include/modules/uxcollections_aliases.uxmh` dosyası, dilin `ALIAS` anahtar kelimesiyle kısa adlar tanımlar (`ListAddInt AS uxcollections.ListPushI64` gibi). Dosyanın kendi uyarısı önemlidir: `ALIAS` bildirimi **dahil edilen dosyadan etkilidir**; kısa adları kullanmak isterseniz `ALIAS` satırlarını programınıza kopyalayın.

**Örnek** (`docs/kitaplar/_ortak/ornekler/64_kv_kutuphane/koleksiyonlar_karma.uxb`'den, kısaltılmış):

```basic
INCLUDE "include/modules/uxcollections.uxmh"
yigin = uxcollections.StackNew()
uxcollections.StackPushStr(yigin, c)
ust = uxcollections.StackPopStr(yigin)
sozcukler = uxcollections.ListSplitToList("kedi,kopek,kus,kedi,balik,kedi", ",")
sozluk = uxcollections.DictNew()
FOR i = 0 TO uxcollections.ListCount(sozcukler) - 1
    kelime = uxcollections.ListGetStr(sozcukler, i)
    sayi = uxcollections.DictGetOrDefaultI64(sozluk, kelime, 0)
    uxcollections.DictSetI64(sozluk, kelime, sayi + 1)
NEXT i
anahtarlar = uxcollections.DictKeysAsList(sozluk)
uxcollections.ListSortAlpha(anahtarlar)
```

Bu on satır, kitabın en sık kullanacağınız örüntüsüdür: metni listeye böl, listeden sözlüğe say, sözlükten sıralı listeye dök.

---

# Bölüm 17 — Metin ve Veri Biçimleri: uxjson, uxregex, uxcompress, uxarchive

Bu bölümün dördü, verinin biçimleriyle konuşur: JSON ayrıştıran `uxjson`, desen arayan `uxregex`, bayt sıkıştıran `uxcompress` ve arşiv açan `uxarchive`. Dördü de C tabanlı güçlü çekirdeklere (yyjson, PCRE2, zstd, libarchive) yaslanır ve dördü de aynı üslubu taşır: doküman/desen/blob `U64` handle'dır, hata kütüphane başına metinle bildirilir.

## 17.1 uxjson — JSON okuma ve yazma

**Amaç.** JSON metnini bellek içi dokümana ayrıştırmak, kök/JSON-Pointer/anahtar/endeks yollarıyla değere inmek, tipli okumak ve dokümanı yeniden metne yazmak. 16 fonksiyon; doküman ve değerler `U64` handle'dır.

**Fonksiyonlar (16):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Parse(text AS STRING) AS U64`, `Free(doc AS U64)` |
| Gezinme | `Root(doc AS U64) AS U64`, `PointerGet(doc AS U64, pointer AS STRING) AS U64`, `ObjectGet(value AS U64, key AS STRING) AS U64`, `ArrayGet(value AS U64, index0 AS U64) AS U64`, `ArraySize(value AS U64) AS U64` |
| Tipli okuma | `ValueType(value AS U64) AS I32`, `GetString(value AS U64) AS STRING`, `GetI64(value AS U64) AS I64`, `GetU64(value AS U64) AS U64`, `GetF64(value AS U64) AS F64`, `GetBoolean(value AS U64) AS I32` |
| Yazma/Genel | `Write(doc AS U64, pretty AS I32) AS STRING`, `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `Parse` başarısızlıkta `0` döndürür ve hata metni `<mesaj> at byte <pos>` biçimindedir — konum bilgisiyle. `PointerGet`, RFC 6901 JSON Pointer söz dizimini anlar: `/adlar/2` kök nesnenin `adlar` dizisinin üçüncü öğesidir. `ArrayGet` parametre adının da söylediği gibi **0 tabanlıdır**; sınır dışı `0` döndürür. Tipli okuma fonksiyonları tip uyuşmazlığında çökmez: sayı olmayan değerde `GetI64`/`GetF64` `0`, metin olmayan değerde `GetString` `""`, `GetBoolean` yalnız `true` için `1` döner; `GetU64` negatif değerleri `0`'a indirger.

`Write` iki kipte çalışır: `pretty = 0` sıkıştırılmış, `pretty <> 0` iki boşluk girintili. Döndürülen metin, doküman handle'ında önbelleğe alınır ve **sonraki `Write` ya da `Free` çağrısına kadar geçerlidir**; metni saklayacaksınız `uxfs.WriteAllText` gibi bir yere hemen yazın.

**Örnek** (`tests/libraries/cbase/cbase_smoke.uxb`'den):

```basic
doc = uxjson.Parse("{""name"":""uXBasic"",""n"":3}")
ASSERT doc <> 0
jsonRoot = uxjson.Root(doc)
value = uxjson.ObjectGet(jsonRoot, "name")
ASSERT uxjson.GetString(value) = "uXBasic"
value = uxjson.PointerGet(doc, "/n")
ASSERT uxjson.GetI64(value) = 3
uxjson.Free(doc)
```

Dikkat edin: JSON metnini uXBasic metin sabitine yazarken `""` kaçışı iki kez uygulanır — BASIC'in metin sabiti kuralı budur.

## 17.2 uxregex — PCRE2 düzenli ifadeler

**Amaç.** Düzenli ifade derlemek, konumlü eşleşme koşturmak, yakalama gruplarının konum ve metnini okumak. 10 fonksiyon; derlenen desen bir `U64` handle'dır.

**Fonksiyonlar (10):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Compile(pattern AS STRING, options AS U32) AS U64`, `Free(regex AS U64)` |
| Eşleşme | `Match(regex AS U64, subject AS STRING, startOffset AS U64, options AS U32) AS I32`, `IsMatch(regex AS U64, subject AS STRING) AS I32` |
| Gruplar | `GroupCount(regex AS U64) AS I32`, `GroupStart(regex AS U64, group AS I32) AS I64`, `GroupEnd(regex AS U64, group AS I32) AS I64`, `GroupText(regex AS U64, subject AS STRING, group AS I32) AS STRING` |
| Genel | `Version() AS STRING`, `ErrorText(regex AS U64) AS STRING` |

**Davranış notları.** `Match`'in dönüş anlaşması PCRE2'nin ham dönüşüdür ve dikkat ister: **`≥ 0` eşleşme var** (değer, yakalanan grup sayısı + 1), **`-1` uyuşmadı** (NOMATCH), **diğer negatifler gerçek hatadır** ve hata metnine yazılır. `IsMatch`, `Match`'in `≥ 0` kısaltmasıdır — günlük kullanımda çoğu işinizi `IsMatch` görür, grupları gerektiğinde `Match`'e geçersiniz. **Grup 0 eşleşmenin tümüdür**; `GroupStart`/`GroupEnd` bayt ofsetleri **0 tabanlıdır**; değer atanmamış (alternatifte seçilmemiş) grup için `-1` döner. `GroupText`, sonucu handle içindeki önbellekte tutar ve bir sonraki `GroupText`'e kadar geçerlidir — grupları işlerken hemen kopyalayın.

`ErrorText` bu kütüphanede **parametrelidir**: `uxregex.ErrorText(regex)`. Derleme hatası `<mesaj> at offset <n>` biçiminde desen içindeki konumu raporlar; geçersiz handle `"invalid regex handle"` der.

**Örnek** (`cbase_smoke.uxb`'den):

```basic
rx = uxregex.Compile("^[A-Z]+[0-9]+$", 0)
ASSERT rx <> 0
ASSERT uxregex.IsMatch(rx, "ABC123") = 1
ASSERT uxregex.IsMatch(rx, "abc123") = 0
uxregex.Free(rx)
```

Gerçek bir uygulama (`regex_log_ayikla.uxb`), günlük satırlarını gruplara ayırır:

```basic
re = uxregex.Compile("^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (INFO|WARN|ERROR)\s+(.*)$", 0)
IF uxregex.Match(re, satirlar(i), 0, 0) > 0 THEN
    duzey = uxregex.GroupText(re, satirlar(i), 3)
END IF
```

## 17.3 uxcompress — zstd sıkıştırma

**Amaç.** Tampon, metin ve dosya sıkıştırmak/çözmek; blob handle'larıyla veri ve boyut taşımak. 10 fonksiyon; blob bir `U64` handle'dır.

**Fonksiyonlar (10):**

| Grup | Fonksiyonlar |
|---|---|
| Tampon | `Compress(sourcePtr AS U64, sourceSize AS U64, level AS I32) AS U64`, `Decompress(sourcePtr AS U64, sourceSize AS U64, expectedSize AS U64) AS U64` |
| Metin | `CompressText(sourceText AS STRING, level AS I32) AS U64` |
| Blob | `BlobData(blob AS U64) AS U64`, `BlobSize(blob AS U64) AS U64`, `BlobFree(blob AS U64)` |
| Dosya | `CompressFile(sourcePath AS STRING, targetPath AS STRING, level AS I32) AS I32`, `DecompressFile(sourcePath AS STRING, targetPath AS STRING) AS I32` |
| Genel | `Version() AS STRING`, `ErrorText() AS STRING` |

**Davranış notları.** `level` doğrudan zstd sıkıştırma düzeyine gider: `0` kitaplık varsayılanı (yaklaşık 3), tipik aralık `1..22`; yüksek düzey yavaş ama küçüktür. Sıkışan her şey bir **blob** handle'ıdır: `BlobData` ham baytların adresini, `BlobSize` boyutunu verir; `BlobFree` ikisini birlikte serbest bırakır. `Decompress`'in üçüncü parametresi kritiktir: beklenen boyutu biliyorsanız verin (örneğin `LEN(text)`); vermezseniz kütüphane sıkıştırma çerçevesinin başlığından okumayı dener; boyut başlıktan okunamıyorsa hata metni açıkça `"decompressed size unknown; expected_size is required"` der. Dosya fonksiyonları kaynak okunamazsa `"cannot read source file"`, hedefe yazılamazsa `"cannot write target file"` der. `CompressText`, boş metni `0` uzunlukta sıkıştırılmış blob olarak işler.

**Örnek** (`cbase_smoke.uxb`'den):

```basic
text = "uXBasic cbase smoke"
packed = uxcompress.CompressText(text, 3)
ASSERT packed <> 0
unpacked = uxcompress.Decompress(uxcompress.BlobData(packed), uxcompress.BlobSize(packed), LEN(text))
ASSERT unpacked <> 0
ASSERT uxcompress.BlobSize(unpacked) = LEN(text)
uxcompress.BlobFree(unpacked)
uxcompress.BlobFree(packed)
```

## 17.4 uxarchive — arşiv sayma ve çıkarma

**Amaç.** Arşiv dosyalarının (zip, tar, 7z, gz, xz ve libarchive'in tanıdığı tüm biçimler) girdilerini saymak ve hedef klasöre **güvenli biçimde** çıkarmak. Yüzeyde yalnız 4 fonksiyon vardır — küçük ama en çok korumalı kütüphane:

**Fonksiyonlar (4):**

```basic
FUNCTION Version() AS STRING
FUNCTION EntryCount(path AS STRING) AS I64
FUNCTION ExtractAll(path AS STRING, destination AS STRING) AS I64
FUNCTION ErrorText() AS STRING
```

**Davranış notları.** `EntryCount` arşiv başlıklarını gezer ve girdi sayısını verir; başarısızlık `-1`. `ExtractAll` çıkarılan girdi sayısını döndürür; **tek bir girdi bile reddedilirse orada durur ve `-1` döner** — kısmi çıkarma mümkündür, hedef klasörünüzü kontrol edin. Güvenlik denetimi şunları reddeder: boş girdi yolu, `/` ya da `\` ile başlayan mutlak yol, `X:` sürücü harfi ve `..` bileşeni; reddedilen girdi hata metnine yazılır. Buna ek olarak çıkarma katmanı zaman/izin kurtarma ve güvenli yol bayraklarıyla çalışır. `destination` klasörünün önceden var olduğu varsayılır — yoksa kendiniz `uxfs.CreateDirectories` ile kurun. Bu yüzeyin gücü, arşivin içinden gelen yollara karşı savunmadır: kullanıcıdan gelen bir `zip` dosyasının `..\Windows\...` gibi yollarla klasöründen kaçmasına izin vermez.

**Örnek** (`tests/library_surface_gaps/uxarchive_missing_surface.uxb`'den):

```basic
INCLUDE "include/modules/uxarchive.uxmh"
MAIN
    PRINT uxarchive.EntryCount("paket.zip")
    PRINT uxarchive.ExtractAll("paket.zip", "cikti_klasoru")
    PRINT uxarchive.ErrorText()
END MAIN
```

---
# Bölüm 18 — Kriptografi: uxcrypto

## 18.1 Amaç ve genel bakış

`uxcrypto`, libsodium kütüphanesinin uXBasic yüzeyidir: güvenli rastgele baytlar, SHA-256 özeti, Argon2id parola karma/doğrulama, anahtarlı simetrik şifreleme ve güvenli bellek yönetimi. 13 fonksiyon; ikili veri her yerde **blob** (`U64` handle) olarak taşınır. Kitabın kuralını burada bir kez daha yazıyoruz çünkü kriptografide hata bedeli yüksektir: parolalarını asla düz metin saklamayın, `PasswordHash` kullanın; anahtarlarınızı sabit metinle üretmeyin, `RandomBlob` ile üretin; şifrelediğiniz veriyi doğrulamadan kullanmayın — `SecretboxDecrypt` zaten bunu sizin yerinize yapar ve doğrulama düşerse `0` döndürür.

## 18.2 Fonksiyonlar (13)

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Initialize() AS I32`, `Version() AS STRING`, `ErrorText() AS STRING` |
| Rastgele | `RandomBlob(size AS U64) AS U64` |
| Blob | `BlobData(blob AS U64) AS U64`, `BlobSize(blob AS U64) AS U64`, `BlobFree(blob AS U64)` |
| Özet | `Sha256Hex(dataPtr AS U64, size AS U64) AS STRING`, `Sha256Text(text AS STRING) AS STRING` |
| Parola | `PasswordHash(password AS STRING) AS STRING`, `PasswordVerify(encodedHash AS STRING, password AS STRING) AS I32` |
| Şifre | `SecretboxEncrypt(messagePtr AS U64, messageSize AS U64, keyPtr AS U64, keySize AS U64) AS U64`, `SecretboxDecrypt(encryptedPtr AS U64, encryptedSize AS U64, keyPtr AS U64, keySize AS U64) AS U64` |

## 18.3 Davranış notları

**Yaşam.** `Initialize` altta yatan motoru başlatır; `0` dönüşü başlatma hatasıdır. Kütüphanedeki tüm fonksiyonlar gerekirse başlatmayı kendileri tetikler, dolayısıyla `Initialize`'i programınızın açılışına koymak iyi bir alışkanlıktır ama zorunlu bir sıra dayatmaz; fonksiyon idempotenttir.

**Blob'lar ve güvenli bellek.** Blob'lar kütüphanenin güvenli bellek havuzunda açılır. `BlobFree` yalnız belleği bırakmaz; **önce içeriği sıfırlar** — parola ve anahtar gibi hassas baytların disk/havuz artığında kalmaması için. Bu yüzden blob'ları kapatırken `BlobFree` dışında bir yol aramayın.

**Özetler.** `Sha256Hex` 64 karakterlik küçük-harf hex metni döndürür; başarısızlıkta `""`. `Sha256Text` metinleri doğrudan özetler. Bilinen referans değeri test kümesinde saklıdır: `"abc"` metninin özeti `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` — kendi kurulumunuzu doğrulamak isterseniz bu değeri kullanın.

**Parola karma.** `PasswordHash`, Argon2id tabanlı, kendi tuzunu içeren, doğrudan saklanabilir bir karma metni üretir; başarısızlıkta `""`. `PasswordVerify` saklanmış karma ile deneme parolasını karşılaştırır: `1` doğru, `0` yanlış. Karma metnini veritabanınıza ya da INI dosyanıza yazabilirsiniz; doğrulama sırasında tuz ve parametreler karma metninden okunur — sizin yerinize.

**Şifreleme.** `SecretboxEncrypt` anahtarlı simetrik şifredir. Çıktı düzeni üç bölümdür: **[24 bayt nonce][16 bayt MAC][şifreli veri]**. Nonce her çağrıda güvenli rastgele üretilir; sizin işiniz yoktur. `SecretboxDecrypt` tam tersi yapar ve şunları reddeder: uzunluğu 40 bayttan (24+16) az olan tampon ("encrypted buffer is too short"), doğrulaması bozulan veri ("authentication failed") — ikisinde de `0` döner. **Anahtar kuralı kesindir:** tam 32 bayt; başka boyutta anahtar hata metniyle reddedilir: `"secretbox key must be 32 bytes"`.

**Örnek** (`cbase_smoke.uxb`'den):

```basic
ASSERT uxcrypto.Initialize() = 1
hashInput = "abc"
digest = uxcrypto.Sha256Text(hashInput)
ASSERT digest = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
```

## 18.4 Uygulama örüntüsü: parolalı giriş denetimi

Aşağıdaki örüntü, kullanıcı parolalarını güvenle saklamanın tüm arsene şudur:

```basic
INCLUDE "include/modules/uxcrypto.uxmh"
karma = uxcrypto.PasswordHash("deneme_parolasi")
IF karma = "" THEN
    PRINT "karma uretilemedi"
ELSE
    uxfs.WriteAllText("kullanicilar.json", karma)
    okunan = uxfs.ReadAllText("kullanicilar.json")
    IF uxcrypto.PasswordVerify(okunan, "deneme_parolasi") = 1 THEN
        PRINT "giris kabul edildi"
    END IF
END IF
```

---

# Bölüm 19 — Genel C Çağrı Motoru: uxcapi

## 19.1 Amaç ve genel bakış

`uxcapi`, kitabın **köprü bölümüdür**: herhangi bir DLL'deki herhangi bir C fonksiyonunu, o DLL için yüzey dosyası yazmadan çağırmanızı sağlar. libffi tabanlı motor; sembol adresleme, tip tanımlayıcıları, çağrı nesneleri, bağımsız argüman listeleri, ham bellek okuma/yazma ve **geri çağrı (callback)** üretimi sunar. 108 fonksiyon ve 17 tip sabitiyle ikinci en kalabalık kütüphanedir; C ABI'yi birebir konuşur.

Kütüphanenin kendi beyanı şudur: STRUCT tanımlayıcıları C ABI'ye uygun by-value argüman ve dönüşleri destekler; UNION değerleri paylaşılan bellek/işaretçi yoluyla ya da üretilmiş C adaptörüyle by-value çağrılır. Tüm dışa aktarılan çağrılar, `CALL(DLL)` ABI'nin güvenli skaler biçimlerini korur.

**Tip sabitleri (17)** — çağrıların parametre ve dönüş tipleri bu kodlarla ifade edilir:

| Sabit | Değer | Sabit | Değer |
|---|---|---|---|
| `KIND_VOID` | 0 | `KIND_PTR` | 11 |
| `KIND_I8` | 1 | `KIND_STRPTR` | 12 |
| `KIND_U8` | 2 | `KIND_WSTRPTR` | 13 |
| `KIND_I16` | 3 | `KIND_LONGDOUBLE` | 14 |
| `KIND_U16` | 4 | `KIND_STRUCT` | 15 |
| `KIND_I32` | 5 | `KIND_UNION` | 16 |
| `KIND_U32` | 6 |  |  |
| `KIND_I64` | 7 | `KIND_F32` | 9 |
| `KIND_U64` | 8 | `KIND_F64` | 10 |

## 19.2 Genel ve sembol katmanı

```basic
FUNCTION Version() AS I32                      ' 200 döner (ABI sürümü)
FUNCTION LastError() AS STRING                 ' thread-local, 2048 bayt
SUB Shutdown()                                 ' önbellekteki tüm DLL'leri kapatır
FUNCTION SymbolAddress(dllName AS STRING, symbolName AS STRING) AS U64
```

`SymbolAddress` bir DLL'deki sembolün ham adresini verir; `uxgsl`'in ham GSL köprüsü bu fonksiyon üzerine kuruludur (21.5). Kütüphane yüklediği DLL'leri en fazla 256 modül kapasiteli bir önbellekte tutar; `Shutdown` hepsini kapatır.

## 19.3 Tip tanımlayıcıları: STRUCT ve UNION

C fonksiyonları bazen yapı (struct) alır ve döndürür. `uxcapi` bunu iki aşamada yapar: önce yapının şemasını tanımlarsınız, sonra `TypeFinalize` ile yerleşimini doğrularsınız.

| Grup | Fonksiyonlar |
|---|---|
| Kurma | `TypeStructNew() AS U64`, `TypeUnionNew(sizeBytes AS U64, alignmentBytes AS U32) AS U64` |
| Alan ekleme | `TypeAddField(typeHandle AS U64, fieldKind AS I32) AS I32`, `TypeAddStructField(typeHandle AS U64, fieldTypeHandle AS U64) AS I32`, `TypeAddArrayField(typeHandle AS U64, elementKind AS I32, elementCount AS U64) AS I32`, `TypeAddStructArrayField(typeHandle AS U64, fieldTypeHandle AS U64, elementCount AS U64) AS I32` |
| Yerleşim | `TypeSetExpectedLayout(typeHandle AS U64, sizeBytes AS U64, alignmentBytes AS U32) AS I32`, `TypeFinalize(typeHandle AS U64) AS I32` |
| Sorgu | `TypeKind(typeHandle AS U64) AS I32`, `TypeSize(typeHandle AS U64) AS U64`, `TypeAlignment(typeHandle AS U64) AS U32`, `TypeFree(typeHandle AS U64)` |

Kurallar şunlardır: `VOID`, `STRUCT` ve `UNION` bir alan olarak geçersizdir; iç içe yapı eklemede iç yapının **tamamlanmış** olması şarttır; dizi alanı tek alan değil, `elementCount` adet ayrı alan olarak genişletilir (`elementCount = 0` geçersiz). `TypeFinalize`, gerçek bir libffi yerleşim denemesiyle boyut ve hizalamayı hesaplar; siz `TypeSetExpectedLayout` ile beklediğiniz boyutu bildirdiyseniz ve gerçek yerleşim uyuşmuyorsa finalize **reddedilir** — bu bir güvenlik denetimidir ve hata metni ne yapmanız gerektiğini söyler: yapı boyutu derleyici yerleşiminden farklıysa işaretçi yolu kullanın.

`TypeUnionNew` farklıdır: boyut ve hizalamayı siz verirsiniz, otomatik tamamlanır ve yalnız yerleşim bilgisi taşır — UNION değerini by-value geçmek için üretilmiş C adaptörü gerekir; pratikte UNION'ı işaretçiyle taşımak en sağlam yoldur.

## 19.4 Çağrı nesnesi ve argümanlar

Çağrı, bir `U64` nesnesidir: hedef DLL + sembol + dönüş tipi + argüman anlaşması.

```basic
FUNCTION CallNew(dllName AS STRING, symbolName AS STRING, returnKind AS I32, isVariadic AS I32, fixedArgumentCount AS I32) AS U64
SUB CallFree(callHandle AS U64)
FUNCTION CallClearArguments(callHandle AS U64) AS I32
FUNCTION CallSetReturnStruct(callHandle AS U64, typeHandle AS U64) AS I32
```

Argümanlar iki yolla eklenir: doğrudan çağrı nesnesine (`Arg*`) ya da bağımsız bir argüman listesine (`Args*` — değişken sayılı çağrılar için).

**Arg ekleme (18):** `ArgI8(c, value AS I32)`, `ArgU8(c, value AS U32)`, `ArgI16`, `ArgU16`, `ArgI32`, `ArgU32`, `ArgI64(c, value AS I64)`, `ArgU64(c, value AS U64)`, `ArgF32(c, value AS F64)` — F64'ten F32'ye daraltılır, `ArgF64(c, value AS F64)`, `ArgStruct(c, typeHandle, dataPointer AS U64, byteCount AS U64)`, `ArgPtr(c, value AS U64)`, `ArgString(c, value AS STRING)`, `ArgWString(c, utf8Value AS STRING)` — UTF-8'i UTF-16'ya çevirip `wchar*` geçirir, `ArgLongDouble(c, value AS F64)`.

**Argüman listesi (18):** `ArgsNew() AS U64`, `ArgsFree(argsHandle)`, `ArgsClear(argsHandle)`, `ArgsAddI8/U8/I16/U16/I32/U32/I64/U64/F32/F64/Ptr/String/WString/LongDouble(argsHandle, value)`, `ArgsAddStruct(argsHandle, typeHandle, dataPointer, byteCount)`; liste hazır olunca `CallAppendArgs(callHandle, argsHandle) AS I32` ile çağrıya eklenir.

## 19.5 Çağırma ve sonuç okuma

```basic
FUNCTION Invoke(callHandle AS U64) AS I32      ' 1 = başarılı, 0 = hata
FUNCTION ResultI32(callHandle AS U64) AS I32
FUNCTION ResultU32(callHandle AS U64) AS U32
FUNCTION ResultI64(callHandle AS U64) AS I64
FUNCTION ResultU64(callHandle AS U64) AS U64
FUNCTION ResultF64(callHandle AS U64) AS F64
FUNCTION ResultPtr(callHandle AS U64) AS U64
FUNCTION ResultString(callHandle AS U64) AS STRING
FUNCTION ResultStructSize(callHandle AS U64) AS U64
FUNCTION ResultStructCopy(callHandle AS U64, targetPointer AS U64, targetCapacity AS U64) AS I32
FUNCTION CallError(callHandle AS U64) AS STRING
```

`Invoke` `0` dönerse nedeni `CallError`'dadır — çağrı-başına hata, küresel `LastError`'tan ayrıdır. Yapı dönüşü iki adımda okunur: `ResultStructSize` gerçek boyutu verir, `ResultStructCopy` tamponunuza kopyalar.

**Örnek** — 12 argümanlı bir C fonksiyonu (`tests/libraries/c_full_api/full_api_smoke.uxb`'den, kısaltılmış):

```basic
c = uxcapi.CallNew("uxcapi_test.dll", "uxc_test_sum12", uxcapi.KIND_I64, 0, 12)
ASSERT uxcapi.ArgI64(c, 1) = 1
' ... 12 argümanın tamamı ArgI64 ile eklenir ...
ASSERT uxcapi.Invoke(c) = 1
ASSERT uxcapi.ResultI64(c) = 78
uxcapi.CallFree(c)
```

**Örnek** — by-value STRUCT dönüşü (`tests/struct_union_uxcapi/aggregate_ffi_smoke.uxb`'den, kısaltılmış):

```basic
vecType = uxcapi.TypeStructNew()
ok = uxcapi.TypeAddField(vecType, uxcapi.KIND_F32)
ok = uxcapi.TypeAddField(vecType, uxcapi.KIND_F32)
ok = uxcapi.TypeSetExpectedLayout(vecType, 8, U32(4))
ok = uxcapi.TypeFinalize(vecType)
callHandle = uxcapi.CallNew("uxcabi_aggregate_test.dll", "uxcabi_vec2_sum", uxcapi.KIND_F64, 0, 0)
ok = uxcapi.ArgStruct(callHandle, vecType, leftMem, 8)
ok = uxcapi.CallSetReturnStruct(callHandle, vecType)
ok = uxcapi.Invoke(callHandle)
ok = uxcapi.ResultStructCopy(callHandle, resultMem, 8)
```

## 19.6 Ham bellek

Bellek fonksiyonları, C dünyasıyla veri paylaşmanın ikinci ayağıdır: yapılar, diziler, ham tamponlar.

**Ayırma (6):** `MemoryAlloc(byteCount AS U64) AS U64`, `MemoryCalloc(itemCount AS U64, itemSize AS U64) AS U64` — sıfırlı, `MemoryRealloc(memory AS U64, byteCount AS U64) AS U64`, `MemoryFree(memory AS U64)`, `MemoryZero(memory AS U64, byteCount AS U64) AS I32`, `MemoryCopy(target AS U64, source AS U64, byteCount AS U64) AS I32`.

**Yazma (12):** `MemoryWriteI8/U8/I16/U16/I32/U32/I64/U64(memory, offset AS U64, value)`, `MemoryWriteF32/F64(memory, offset, value AS F64)`, `MemoryWritePtr(memory, offset, value AS U64)`, `MemoryWriteString(memory, offset, value AS STRING, capacity AS U64)` — metni `capacity - 1` bayta kırpar ve NUL bitirici yazar.

**Okuma (12):** `MemoryReadI8/U8/I16/U16/I32/U32/I64/U64(memory, offset)`, `MemoryReadF32/F64(memory, offset) AS F64`, `MemoryReadPtr(memory, offset) AS U64`, `MemoryReadString(memory, offset) AS STRING` — **kopya üretmez**, `memory + offset` adresini doğrudan döndürür.

## 19.7 Geri çağrılar: C'den BASIC'e köprü

Geri çağrı, C tarafına verdiğiniz ve C kodunun çağırdığı bir fonksiyon adresidir. `uxcapi`'nin modeli iki fazlıdır:

**Faz 1 — Kurulum:** `CallbackNew(returnKind AS I32, defaultU64 AS U64, defaultF64 AS F64) AS U64`; `CallbackAddArg(callbackHandle, argumentKind AS I32) AS I32` (kurulumdan sonra kilitlenir); `CallbackBuild(callbackHandle) AS I32` (gerçek closure üretir, idempotent); `CallbackPointer(callbackHandle) AS U64` — C'ye geçeceğiniz yürütülebilir adres.

**Faz 2 — Olay kuyruğu:** C kodu closure'u çağırdığında argümanlar kopyalanır ve korumalı bir olay kuyruğuna eklenir. BASIC tarafı şunlarla tüketir: `CallbackPending(callbackHandle) AS U64` (kuyrukta kaç olay var), `CallbackNext(callbackHandle) AS U64` (bir olay çıkarır; yoksa `0`), `EventArgCount(eventHandle) AS I32`, `EventArgKind(eventHandle, index0 AS I32) AS I32`, `EventArgU64(eventHandle, index0) AS U64`, `EventArgF64(eventHandle, index0) AS F64`, `EventArgString(eventHandle, index0) AS STRING`, `EventFree(eventHandle)`. İş bitince `CallbackFree(callbackHandle)`.

İki kuralı ezberleyin. Birincisi: **geri çağrının C'ye döndürdüğü değer her zaman `CallbackNew`'de verdiğiniz varsayılan değerdir** — tam sayı/işaretçi tipleri için `defaultU64`, kayan tipler için `defaultF64`. İkincisi: metin argümanları olaya kopyalanır, dolayısıyla C tarafı tamponu serbest bıraksa bile `EventArgString` güvenle okunur.

**Örnek** (`full_api_smoke.uxb`'den, kısaltılmış):

```basic
cb = uxcapi.CallbackNew(uxcapi.KIND_I32, 7, 0.0)
uxcapi.CallbackAddArg(cb, uxcapi.KIND_I32)
uxcapi.CallbackAddArg(cb, uxcapi.KIND_STRPTR)
uxcapi.CallbackBuild(cb)
ASSERT uxcapi.CallbackPending(cb) = 1
eventValue = uxcapi.CallbackNext(cb)
ASSERT uxcapi.EventArgString(eventValue, 1) = "callback"
uxcapi.EventFree(eventValue)
```

## 19.8 uxcapi ne zaman kullanılır?

Kısa yanıttır: **yüzey dosyası olmayan her DLL için**. İşletim sistemi API'leri, üçüncü parti kütüphaneler, kendi C modüllerinizin hızlı denemesi — hepsi `uxcapi`'nin işidir. Uzun ömürlü ve sık kullanacağınız bir DLL için doğru yol yine de yüzey dosyası yazmaktır (28. bölüm); `uxcapi` o dosyanın altyapısıdır ve ad hoc çağrıların motorudur. Ayrıca kitabın ilerleyen bölümlerinde göreceğiniz gibi `uxgsl`'in ham GSL/CBLAS köprüsü doğrudan bu kütüphaneye yaslanır: `uxgsl.GslSymbol("gsl_sf_bessel_J0")` çağrısı, `uxcapi.SymbolAddress("libgsl-28.dll", "gsl_sf_bessel_J0")`'in kaplıdır.

---
# Bölüm 20 — Matematik Çekirdeği

Bu bölümde uXBasic'in sayısal omurgası olan dört kütüphane vardır ve her biri farklı bir katmana hizmet eder: `uxmath` vektör/polinom/ODE/aktivasyon çekirdeği; `uxmathcore` tipli tampon deposu; `uxmatrix` çizgisel cebir; `uxtensor` çok boyutlu tensör. Dördü de `U64` handle modelini kullanır, hepsi 0 tabanlı indekslerle çalışır ve hepsinde bellek kuralı aynıdır: açan kapatır, sahiplik 14.4'teki desenlerden birine uyar.

## 20.1 uxmath — vektör, polinom, ODE ve aktivasyon

**Amaç.** Sayısal hesabın günlük arsene: F64 vektörü, polinom değerlendirme/türev/integral/kök bulma, ODE çözücüler, sinir ağı aktivasyonları ve küçük yoğun matris API'si. Sürüm değeri `1001`'dir; fonksiyonlar ad alanı yerine `UXMATH_` önekiyle tanımlıdır. **Sahiplik deseni A** geçerlidir: işlem fonksiyonları çıktıyı sizin açtığınız hedeflere yazar.

**Vektör (9):** `UXMATH_VecCreate(capacity AS I32) AS U64` (kapasite 1'den küçükse 8 ile açılır), `UXMATH_VecFree(h AS U64) AS I32`, `UXMATH_VecPush(h AS U64, value AS F64) AS I32`, `UXMATH_VecSet(h AS U64, index AS I32, value AS F64) AS I32` — vektörü otomatik büyütür ve uzunluğu `index + 1`'e çeker, `UXMATH_VecGet(h AS U64, index AS I32) AS F64` — aralık dışı `NAN`, `UXMATH_VecCount(h AS U64) AS I32`, `UXMATH_VecClear(h AS U64) AS I32`, `UXMATH_VecDataPtr(h AS U64) AS U64`.

**Polinom (9):** Katsayı vektörü **düşükten yükseğe** okunur — `data[i]` x'in i'inci kuvvetinin katsayısıdır; yani 1, 2, 3 katsayıları `1 + 2x + 3x²` polinomudur. `UXMATH_PolyEval(coeffs AS U64, x AS F64) AS F64` Horner yöntemiyle değerlendirir; `UXMATH_PolyDerivativeEval(coeffs, x) AS F64` türevi noktada verir; `UXMATH_PolyIntegralEval(coeffs, a, b) AS F64` a'dan b'ye kesin integrali hesaplar; `UXMATH_PolyDerivativeCoeff(coeffs, outCoeffs AS U64) AS I32` ve `UXMATH_PolyIntegralCoeff(coeffs, outCoeffs, c0 AS F64) AS I32` katsayı vektörü üretir. Kök bulma: `UXMATH_PolyBisection(coeffs, a, b, maxIter AS I32, tolerance AS F64) AS F64` (varsayılanlar 100 adım, `1e-10`; kök aralıkta değilse `NAN`), `UXMATH_PolyNewton(coeffs, x0 AS F64, maxIter, tolerance) AS F64` (varsayılan 50 adım; türev sıfıra yakınsa `NAN`), `UXMATH_NumericDerivativePoly(coeffs, x, h AS F64) AS F64` (merkezi fark; `h ≤ 0` ise `1e-6`), `UXMATH_IntegratePolySimpson(coeffs, a, b, intervals AS I32) AS F64` (2'den az aralıkta 2 kullanılır; tek sayı bir artırılır).

**ODE (2):** Lojistik büyüme denkleminin iki çözücüsü — `UXMATH_ODE_RK4_Logistic(y0, rate, capacity, t0, t1, steps) AS F64` (dördüncü mertebe Runge-Kutta) ve `UXMATH_ODE_Euler_Logistic(...)` (Euler). `steps < 1` ya da `capacity = 0` girdide `NAN` döner.

**Aktivasyonlar (7):** `UXMATH_Sigmoid(x AS F64) AS F64` (taşma-güvenli biçim), `UXMATH_DSigmoidFromOutput(y AS F64) AS F64` — çıktıdan türev, girdi sigmoid'in sonucudur, `UXMATH_ReLU`, `UXMATH_DReLU`, `UXMATH_Tanh`, `UXMATH_DTanhFromOutput`, `UXMATH_VecSoftmax(src AS U64, dst AS U64) AS I32` — maksimum kaydırmalı, sayısal olarak kararlı softmax; hedef vektörü siz açarsınız.

**Matris (14):** `UXMATH_MatCreate(rows AS I32, cols AS I32) AS U64` (boyut 1'den küçükse açılmaz), `UXMATH_MatFree(matrix AS U64) AS I32`, `UXMATH_MatRows/MatCols(matrix) AS I32`, `UXMATH_MatSet(matrix, row, col, value) AS I32`, `UXMATH_MatGet(matrix, row, col) AS F64`, `UXMATH_MatFill(matrix, value) AS I32`, `UXMATH_MatRandomUniform(matrix, lo AS F64, hi AS F64, seed AS U32) AS I32`, `UXMATH_MatAdd/MatSub(a, b, output) AS I32`, `UXMATH_MatMul(a, b, output) AS I32`, `UXMATH_MatTranspose(a, output) AS I32` — çıktı `cols × rows` boyutlu açılmış olmalı, `UXMATH_MatApplySigmoid/MatApplyReLU(a, output) AS I32`, `UXMATH_MatVecMul(matrix, vector, output) AS I32`. Boyut uyuşmazlığında işlemler `0` döndürür; çıktılar her zaman **önceden açılmış** olmalıdır.

**Örnek** (`tests/uxmath/uxmath_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxmath.uxmh"
DIM p AS U64
ASSERT UXMATH_Version() = 1001
p = UXMATH_VecCreate(4)
ASSERT UXMATH_VecPush(p, 1.0) = 1
ASSERT UXMATH_VecPush(p, 2.0) = 1
ASSERT UXMATH_VecPush(p, 3.0) = 1
ASSERT UXMATH_VecCount(p) = 3
ASSERT ABS(UXMATH_PolyEval(p, 2.0) - 17.0) < 0.000001
ASSERT ABS(UXMATH_PolyDerivativeEval(p, 2.0) - 14.0) < 0.000001
ASSERT ABS(UXMATH_PolyIntegralEval(p, 0.0, 1.0) - 3.0) < 0.000001
ASSERT ABS(UXMATH_Sigmoid(0.0) - 0.5) < 0.000001
ASSERT UXMATH_ODE_RK4_Logistic(1.0, 0.5, 100.0, 0.0, 10.0, 100) > 1.0
ASSERT UXMATH_VecFree(p) = 1
```

## 20.2 uxmathcore — tipli tampon çekirdeği

**Amaç.** On veri tipiyle tampon (buffer) depolamak ve F64 vektörleştirilmiş işlemler sunmak. Sürüm `1100`. Modülün kendi beyanı, dilin yerleşik skaler fonksiyonlarını (`SIN`, `COS`, `LOG` vb.) bilinçli olarak tekrarlamaz; matris, polinom, ODE ve AI katmanları ayrı paketlerdedir. Fonksiyon öneki `UXMC_`'dir; hata anlaşması `UXMC_OK = 1`, `UXMC_FAIL = 0`'dır.

**Tip kodları (10).** C tarafında `UXMC_TYPE_I8 = 1`'den `UXMC_TYPE_F64 = 10`'a uzanan kodlar; BASIC yüzeyinde her biri aynı değeri döndüren fonksiyon olarak tanımlıdır: `UXMC_TYPE_I8() AS I32`, `UXMC_TYPE_U8()`, `UXMC_TYPE_I16()`, `UXMC_TYPE_U16()`, `UXMC_TYPE_I32()`, `UXMC_TYPE_U32()`, `UXMC_TYPE_I64()`, `UXMC_TYPE_U64()`, `UXMC_TYPE_F32()`, `UXMC_TYPE_F64()`. Çağrılarda `UXMC_TYPE_F64()` biçiminde kullanırsınız.

**Çekirdek (19):** `UXMC_BufferCreate(typeId AS I32, count AS I32) AS U64`, `UXMC_BufferCreateCapacity(typeId, count, capacity) AS U64`, `UXMC_BufferFree(h AS U64) AS I32`, `UXMC_BufferType(h) AS I32`, `UXMC_BufferCount(h) AS I32`, `UXMC_BufferCapacity(h) AS I32`, `UXMC_BufferElemSize(h) AS I32`, `UXMC_BufferByteSize(h) AS I64`, `UXMC_BufferDataPtr(h) AS U64`, `UXMC_BufferClear(h) AS I32`, `UXMC_BufferResize(h, count) AS I32`, `UXMC_BufferReserve(h, capacity) AS I32`, `UXMC_BufferFillZero(h) AS I32`, `UXMC_BufferClone(h) AS U64`, `UXMC_BufferSlice(h, startIndex, count) AS U64`, `UXMC_BufferAppend(dst, src) AS I32`, `UXMC_BufferCast(src AS U64, dstType AS I32) AS U64` — hedef tipte **yeni tampon** döndürür; `UXMC_Version() AS I32`, `UXMC_TypeSize(typeId) AS I32` (geçersiz tipte `0`).

**Erişim (10):** `UXMC_GetF64(h, index) AS F64`, `UXMC_SetF64(h, index, value) AS I32`, `UXMC_PushF64(h, value) AS I32`, `UXMC_FillF64(h, value) AS I32`, `UXMC_SetI64(h, index, value AS I64) AS I32`, `UXMC_PushI64(h, value)`, `UXMC_SetU64(h, index, value AS U64)`, `UXMC_PushU64(h, value)`, `UXMC_SetByte(h, index, value AS I32) AS I32`, `UXMC_PushByte(h, value)`. Tüm erişimler 0 tabanlıdır; `GetF64` her tipten okur ve `F64`'e çevirir.

**Vektörleştirilmiş (12):** `UXMC_VecAddF64(a, b, outv) AS I32`, `UXMC_VecSubF64`, `UXMC_VecMulF64`, `UXMC_VecDivF64` — sıfıra bölme `NAN` üretir, çömez; `UXMC_VecScaleF64(a, scalar AS F64, outv)`, `UXMC_VecAxpyF64(alpha AS F64, x, y, outv)` — `α·x + y`, `UXMC_VecDotF64(a, b) AS F64`, `UXMC_VecL1NormF64(a)`, `UXMC_VecL2NormF64(a)`, `UXMC_VecNormalizeL2F64(a, outv)`, `UXMC_VecMinF64(a)`, `UXMC_VecMaxF64(a)`.

İki iç not: `uxmathcore.dll` içinde `uxmath` uyumluluk takma adları da bulunur (aynı vektör sembolleri iki DLL'de yaşar) ve `UXMC_GetF64` bu uyumluluk sembolüne bağlanır — davranış açısından şeffaftır, siz `UXMC_` yüzeyini kullanmaya devam edin.

**Örnek** (`tests/uxmathcore/uxmathcore_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxmathcore.uxmh"
v1 = UXMC_BufferCreate(UXMC_TYPE_F64(), 0)
v2 = UXMC_BufferCreate(UXMC_TYPE_F64(), 0)
outv = UXMC_BufferCreate(UXMC_TYPE_F64(), 0)
UXMC_PushF64(v1, 1.0) : UXMC_PushF64(v1, 2.0) : UXMC_PushF64(v1, 3.0)
UXMC_PushF64(v2, 10.0) : UXMC_PushF64(v2, 20.0) : UXMC_PushF64(v2, 30.0)
UXMC_VecAddF64(v1, v2, outv)
PRINT UXMC_GetF64(outv, 2)
PRINT UXMC_VecDotF64(v1, v2)
PRINT UXMC_VecL2NormF64(v1)
UXMC_BufferFree(v1) : UXMC_BufferFree(v2) : UXMC_BufferFree(outv)
```

## 20.3 uxmatrix — çizgisel cebir

**Amaç.** Yoğun F64 matrisleri ve tam çizgisel cebir arsene: toplama, çarpma, transpoze, determinant, çözüm, ters, Cholesky, QR, SVD, özdeğer, rank ve koşul sayısı. `NAMESPACE uxmatrix`; sürüm `1`. OpenBLAS/LAPACKE ile ya da kendi yedek gerçeklemesiyle (Gauss eleme, Jacobi) derlenebilir. **Sahiplik deseni B**: tüm işlemler **yeni handle** döndürür ve kapatmak size düşer.

**Kurma ve erişim (13):** `Create(rows AS I32, cols AS I32) AS U64`, `Free(m AS U64)`, `Rows(m) AS I32`, `Cols(m) AS I32`, `Size(m) AS I32`, `DataPtr(m) AS U64`, `Set(m, r, c, v AS F64) AS I32`, `Get(m, r, c) AS F64`, `Fill(m, v) AS I32`, `Zero(m) AS I32`, `Eye(m) AS I32` — birim matris, `Clone(m) AS U64`, `PrintMatrix(m) AS I32`.

**Aritmetik (8):** `Transpose(a) AS U64`, `Add(a, b) AS U64`, `Sub(a, b) AS U64`, `Scale(a, s AS F64) AS U64`, `Mul(a, b) AS U64`, `MatVec(a, x) AS U64` — x tek sütunlu olmalı, `Dot(a, b) AS F64` — yalnız sütun vektörleri, `Trace(a) AS F64`.

**Normlar ve ayrıştırmalar (13):** `NormL1/NormL2/NormFro(a) AS F64`, `Det(a) AS F64`, `Solve(a, b) AS U64`, `Inverse(a) AS U64`, `Cholesky(a) AS U64`, `QR(a, qOutPtr AS U64, rOutPtr AS U64) AS I32`, `SVD(a, uOutPtr, sOutPtr, vtOutPtr) AS I32` — s, tekil değerlerin sütun vektörüdür, `EigenSymmetric(a, valuesOutPtr, vectorsOutPtr) AS I32`, `RankSVD(a, tol AS F64) AS I32` — SVD başarısızsa `-1`, `Cond2(a) AS F64` — başarısızsa `NAN`.

QR, SVD ve `EigenSymmetric`'in çıkış parametreleri `qOutPtr` gibi adlanır: bunlar **matris handle'ı değişkenlerinin adresleridir** ve `VARPTR` ile verilir — `uxmatrix.QR(A, VARPTR(q), VARPTR(r))` biçiminde. Geçersiz girdide işlemler sıfır handle döndürür.

**Örnek** (`tests/uxmatrix/uxmatrix_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxmatrix.uxmh"
DIM A AS U64 : DIM B AS U64 : DIM C AS U64
A = uxmatrix.Create(2, 2) : B = uxmatrix.Create(2, 2)
uxmatrix.Set(A, 0, 0, 1.0) : uxmatrix.Set(A, 0, 1, 2.0)
uxmatrix.Set(A, 1, 0, 3.0) : uxmatrix.Set(A, 1, 1, 4.0)
uxmatrix.Set(B, 0, 0, 5.0) : uxmatrix.Set(B, 0, 1, 6.0)
uxmatrix.Set(B, 1, 0, 7.0) : uxmatrix.Set(B, 1, 1, 8.0)
C = uxmatrix.Mul(A, B)
PRINT uxmatrix.Get(C, 0, 0)
PRINT uxmatrix.Get(C, 1, 1)
PRINT uxmatrix.Trace(A)
uxmatrix.Free(A) : uxmatrix.Free(B) : uxmatrix.Free(C)
```

## 20.4 uxtensor — çok boyutlu tensör

**Amaç.** Sekiz eksene kadar N-boyutlu tensörler; F64 odaklı aritmetik, dilimleme ve BLAS köprüsü. `NAMESPACE uxtensor`; sürüm `1`; `Backend()` `"openblas-cblas"` ya da `"fallback-c"` döndürür. **Deseni B**: aritmetik işlemler yeni tensör döndürür.

**Sabitler:** `DTYPE_F64 = 1`, `DTYPE_F32 = 2`, `DTYPE_I64 = 3`. Maksimum eksen sayısı 8'dir.

**Kurma (7):** `Create1D(n AS I64) AS U64`, `Create2D(rows, cols)`, `Create3D(a, b, c)`, `Create4D(a, b, c, d)`, `Free(t AS U64)`, `Clone(t) AS U64`, `SliceAxis0(t, start AS I64, count AS I64) AS U64` — 0. eksende keser, **kopya** döndürür.

**Yapı sorguları (7):** `DType(t) AS I32`, `NDim(t) AS I32`, `Dim(t, axis) AS I64` — geçersiz eksende `0`, `Stride(t, axis) AS I64` — satır-başlı C düzeni, `Size(t) AS I64` (eleman sayısı), `ElemSize(t) AS I64` (F64 = 8, F32 = 4, I64 = 8), `DataPtr(t) AS U64`.

**Değer erişimi (10):** `Fill(t, value AS F64)`, `Zero(t)`, `GetFlat(t, index) AS F64` / `SetFlat(t, index, value)`, `Get2D(t, r, c) AS F64` / `Set2D(t, r, c, value)`, `Get3D(t, a, b, c)` / `Set3D(...)`, `Get4D(t, a, b, c, d)` / `Set4D(...)`. Geçersiz eksende `Get*` `NAN`, `Set*` sessizce atlanır.

**Aritmetik (9):** `Add(a, b) AS U64`, `Subtract(a, b) AS U64`, `Multiply(a, b) AS U64`, `Divide(a, b) AS U64` — dördü yalnız **aynı tip (F64) ve aynı şekil** kabul eder; `Scale(a, scalar) AS U64`, `Sum(a) AS F64`, `Mean(a) AS F64`, `Dot(a, b) AS F64`, `Norm2(a) AS F64`.

**Matris işlemleri (3):** `MatMul(a, b) AS U64` — 2 boyutlu çarpım, `MatVec(a, x) AS U64`, `Transpose2D(a) AS U64`.

**Örnek** (`tests/uxtensor/uxtensor_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxtensor.uxmh"
A = uxtensor.Create2D(2, 3) : B = uxtensor.Create2D(3, 2)
uxtensor.Set2D(A, 0, 0, 1.0) : uxtensor.Set2D(A, 0, 1, 2.0) : uxtensor.Set2D(A, 0, 2, 3.0)
uxtensor.Set2D(A, 1, 0, 4.0) : uxtensor.Set2D(A, 1, 1, 5.0) : uxtensor.Set2D(A, 1, 2, 6.0)
uxtensor.Set2D(B, 0, 0, 1.0) : uxtensor.Set2D(B, 0, 1, 2.0)
uxtensor.Set2D(B, 1, 0, 3.0) : uxtensor.Set2D(B, 1, 1, 4.0)
uxtensor.Set2D(B, 2, 0, 5.0) : uxtensor.Set2D(B, 2, 1, 6.0)
C = uxtensor.MatMul(A, B)
PRINT uxtensor.Get2D(C, 0, 0)
PRINT uxtensor.Get2D(C, 1, 1)
uxtensor.Free(A) : uxtensor.Free(B) : uxtensor.Free(C)
```

## 20.5 Hangi matematik kütüphanesi hangi iş için?

Karar tablosu, dört kütüphaneyi yan yana koyar:

| İhtiyacınız | Doğru kütüphane | Neden |
|---|---|---|
| Polinom, kök, integral, küçük ODE | uxmath | Kapsamlı ve handle'sız kullanımı kolay çekirdek |
| Tip kontrollü büyük sayı dizileri | uxmathcore | 10 tip, vektörleştirilmiş işlemler, veri tutarlılığı |
| Det, ters, SVD, özdeğer | uxmatrix | Çizgisel cebir arsene; sonuç yeni handle |
| Görüntü/batch verisi, çok boyut | uxtensor | Eksen mantığı, BLAS, AI ailesiyle uyum |
| Sinir ağı eğitimi | Bölüm 23 | uxmath/uxtensor bu yığının tabanıdır |

---

# Bölüm 21 — İstatistik ve Bilimsel Hesap

## 21.1 uxstats — standart istatistik

**Amaç.** Bağımlılıksız, `math.h` tabanlı küçük istatistik DLL'i: vektör ve yirmiyi aşkın istatistiksel ölçü. Sürüm `1`; fonksiyon öneki `UXSTATS_`. Boş ya da geçersiz vektörde tüm ölçüler **`NAN`** döndürür; `VarianceSamp` için en az iki eleman gerekir.

**Fonksiyonlar (27):** `UXSTATS_Version() AS I32`, `UXSTATS_VecCreate(capacity AS I32) AS U64`, `UXSTATS_VecFree(h AS U64) AS I32`, `UXSTATS_VecClear(h) AS I32`, `UXSTATS_VecCount(h) AS I32`, `UXSTATS_VecCapacity(h) AS I32`, `UXSTATS_VecPush(h, value AS F64) AS I32`, `UXSTATS_VecSet(h, index, value) AS I32`, `UXSTATS_VecGet(h, index) AS F64`; ölçüler: `UXSTATS_Sum(h) AS F64`, `UXSTATS_Mean`, `UXSTATS_Min`, `UXSTATS_Max`, `UXSTATS_Range`, `UXSTATS_VariancePop`, `UXSTATS_VarianceSamp`, `UXSTATS_StdDevPop`, `UXSTATS_StdDevSamp`, `UXSTATS_Median`, `UXSTATS_Percentile(h, p AS F64) AS F64`; iki değişkenli: `UXSTATS_CovarianceSamp(x, y) AS F64`, `UXSTATS_Correlation(x, y) AS F64`, `UXSTATS_RegressionSlope(x, y) AS F64`, `UXSTATS_RegressionIntercept(x, y) AS F64`, `UXSTATS_RegressionR2(x, y) AS F64`; ham işaretçi: `UXSTATS_RawMeanF64(dataPtr AS U64, count AS I32) AS F64`, `UXSTATS_RawStdDevSampF64(dataPtr, count) AS F64`.

Ham işaretçi fonksiyonları ileri düzeydir: kendi `F64` dizinizin bitişik adresini `VARPTR` ile verirsiniz; vektör handle'ı kurmadan ölçü alırsınız.

**Örnek** (`tests/uxstats/uxstats_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxstats.uxmh"
DIM v AS U64
v = UXSTATS_VecCreate(8)
UXSTATS_VecPush(v, 1.0) : UXSTATS_VecPush(v, 2.0) : UXSTATS_VecPush(v, 3.0) : UXSTATS_VecPush(v, 4.0)
ASSERT UXSTATS_Version() = 1
ASSERT UXSTATS_VecCount(v) = 4
ASSERT ABS(UXSTATS_Mean(v) - 2.5) < 0.000001
ASSERT ABS(UXSTATS_StdDevSamp(v) - 1.29099444873581) < 0.000001
ASSERT ABS(UXSTATS_Median(v) - 2.5) < 0.000001
ASSERT ABS(UXSTATS_Percentile(v, 75.0) - 3.25) < 0.000001
UXSTATS_VecFree(v)
```

## 21.2 uxstats2 — ileri istatistiksel testler

**Amaç.** Hipotez testleri ve çok değişkenli tanılama: z/t/F/ki-kare testleri, ANOVA ve post-hoc, regresyon tanılamaları, zaman serisi testleri. Sürüm `2`; öneki `UXSTATS2_`. Kitabın şeffaflık kuralı gereği not düşelim: p-değerleri sayısal yaklaşımlardır ve mühendislik/bilim iş akışları için tasarlanmıştır. Maksimum grup sayısı 128'dir.

**Vektör (7):** `UXSTATS2_Version() AS I32`, `UXSTATS2_VecCreate(capacity) AS U64`, `UXSTATS2_VecFree(h)`, `UXSTATS2_VecPush(h, value) AS I32`, `UXSTATS2_VecSet(h, index, value)`, `UXSTATS2_VecGet(h, index) AS F64`, `UXSTATS2_VecCount(h) AS I32`.

**Olasılık yardımcıları (5):** `UXSTATS2_NormalCDF(z AS F64) AS F64`, `UXSTATS2_NormalP2(z) AS F64` — iki kuyruklu p, `UXSTATS2_TP2(t, df) AS F64`, `UXSTATS2_ChiSquareP(stat, df) AS F64`, `UXSTATS2_FP(stat, df1, df2) AS F64`.

**t testleri (8):** `OneSampleTStat(x, mu0) / OneSampleTP(x, mu0)`, `WelchTStat(x, y) / WelchTP(x, y)`, `PooledTStat(x, y) / PooledTP(x, y)`, `PairedTStat(before, after) / PairedTP(before, after)` — hepsi `F64`. Anlaşma tutarlıdır: `*Stat` test istatistiğini, `*P` p-değerini verir.

**z testleri (8):** `OneSampleZStat/ZP(x, mu0, sigma)`, `TwoSampleZStat/ZP(x, y, sigmaX, sigmaY)`, `OnePropZStat/ZP(successes AS I32, n AS I32, p0 AS F64)`, `TwoPropZStat/ZP(s1, n1, s2, n2 AS I32)`.

**Ki-kare, F ve ANOVA (11):** `FVarianceStat/FVarianceP(x, y)`, `ChiSquareGOFStat/GOFP(obs, expected)`, `ChiSquare2x2Stat/2x2P(a, b, c, d AS F64)`, `AnovaOneWayF/AnovaOneWayP(values, groups)`, `PosthocBonferroniTP(values, groups, g1, g2 AS F64, comparisons AS I32)`, `PosthocTukeyQ(values, groups, g1, g2)`, `PosthocScheffeF(values, groups, g1, g2)`.

**Regresyon ve çok değişkenli tanılama (16):** `CovarianceSamp(x, y)`, `Correlation(x, y)`, `RegressionSlope/Intercept/R2(x, y)`, `RegressionF(x, y)`, `RegressionFP(x, y)`, `VIFPair(x, y)`, `DurbinWatson(resid)`, `BreuschGodfreyLM(resid, lags AS I32)`, `BreuschGodfreyP(resid, lags)`, `ADFStat(y)`, `ADFP(y)`, `AncovaBinaryF/P(y, covar, groups, g1, g2)`, `HotellingT2_2D/HotellingP_2D(x1, x2, groups, g1, g2)`.

**Örnek** (`tests/uxstats2/uxstats2_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxstats2.uxmh"
x = UXSTATS2_VecCreate(16) : y = UXSTATS2_VecCreate(16) : g = UXSTATS2_VecCreate(16)
UXSTATS2_VecPush(x, 1.0) : UXSTATS2_VecPush(x, 2.0) : UXSTATS2_VecPush(x, 3.0) : UXSTATS2_VecPush(x, 4.0)
UXSTATS2_VecPush(y, 2.0) : UXSTATS2_VecPush(y, 4.0) : UXSTATS2_VecPush(y, 6.0) : UXSTATS2_VecPush(y, 8.0)
UXSTATS2_VecPush(g, 1.0) : UXSTATS2_VecPush(g, 1.0) : UXSTATS2_VecPush(g, 2.0) : UXSTATS2_VecPush(g, 2.0)
PRINT UXSTATS2_OneSampleTP(x, 2.5)
PRINT UXSTATS2_WelchTP(x, y)
PRINT UXSTATS2_Correlation(x, y)
PRINT UXSTATS2_AnovaOneWayP(x, g)
UXSTATS2_VecFree(x) : UXSTATS2_VecFree(y) : UXSTATS2_VecFree(g)
```

## 21.3 uxgraph — graf yapısı ve algoritmalar

**Amaç.** Yönlü/yönsüz graf kurma, sorgulama, mesafe hesaplama ve kenar listesi Girdi/Çıktı. `NAMESPACE uxgraph`; sürüm fonksiyonu yoktur. Düğüm indeksleri **0 tabanlıdır**; mesafe fonksiyonları ulaşılamazda **-1** döndürür. `BFSDistances` ve `DegreeVector` **yeni vektör handle** döndürür — `VecFree` ile kapatırsınız.

**Fonksiyonlar (30):** `Create(vertices AS I32, directed AS I32) AS U64`, `Free(g AS U64)`, `AddVertex(g) AS I32`, `AddVertices(g, count) AS I32`, `AddEdge(g, fromV, toV) AS I32`, `VCount(g) AS I32`, `ECount(g) AS I32`, `IsDirected(g) AS I32`, `HasEdge(g, fromV, toV) AS I32`, `Degree(g, v) AS I32`, `InDegree(g, v) AS I32`, `OutDegree(g, v) AS I32`, `Density(g) AS F64`, `SelfLoops(g) AS I32`, `Components(g) AS I32`, `IsConnected(g) AS I32`, `ShortestDistance(g, source, target) AS I32`, `PathExists(g, source, target) AS I32`, `TriangleCount(g) AS I32`, `Transitivity(g) AS F64`, `DegreeVector(g, mode) AS U64` — `mode: 0 = tümü, 1 = gelen, 2 = giden`, `BFSDistances(g, source) AS U64`, `VecCount(v) AS I32`, `VecGet(v, index) AS F64`, `VecFree(v)`, `WriteEdgeListCSV(g, path) AS I32`, `ReadEdgeListCSV(path, directed) AS U64`, `MakePath(vertices, directed) AS U64`, `MakeCycle(vertices, directed) AS U64`, `MakeComplete(vertices, directed) AS U64`.

**Örnek** (`tests/uxgraph/uxgraph_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxgraph.uxmh"
g = uxgraph.Create(5, 0)
uxgraph.AddEdge(g, 0, 1)
uxgraph.AddEdge(g, 1, 2)
uxgraph.AddEdge(g, 2, 3)
uxgraph.AddEdge(g, 3, 4)
PRINT uxgraph.VCount(g)
PRINT uxgraph.ECount(g)
PRINT uxgraph.Degree(g, 1)
PRINT uxgraph.ShortestDistance(g, 0, 4)
PRINT uxgraph.Components(g)
uxgraph.Free(g)
```

## 21.4 uxgsl — GNU Bilimsel Kütüphanesi yüzeyi

**Amaç.** GSL'nin dar, doğrulanmış bir yüzeyi: özel fonksiyonlar, rastgele sayı üretimi, istatistiksel vektörler, matrisler, sayısal integrasyon, kök bulma, karmaşık sayılar — ve uxcapi üzerinden **tüm GSL/CBLAS ihracına ham erişim**. `NAMESPACE uxgsl`; `ApiVersion()` `106` döndürür; altta yatan DLL'ler `libgsl-28.dll` ve `libgslcblas-0.dll`'dir.

**Durum modeli (8).** GSL yüzeyinin en özgün tarafı: `STATUS_OK = 0`'dan `INVALID_CALLBACK = 9`'a numaralı durum kümesi (`OK, INVALID_ARGUMENT, ALLOCATION_FAILED, INVALID_HANDLE, OUT_OF_RANGE, DOMAIN_ERROR, RANGE_ERROR, BACKEND_ERROR, SHAPE_MISMATCH, INVALID_CALLBACK`). Kayan değer döndüren fonksiyonlar bir yüzey hatasında **`NAN`** döndürür; siz `LastStatus()` ile nedeni okursunuz. `LastError()` metni ve `StatusText(status)` de hazırdır; `Available()` GSL'nin yüklenebildiğini, `SelfTest()` iç bütünlüğü raporlar.

**Skaler özel fonksiyonlar (7):** `BesselJ0(x)`, `BesselJ1(x)`, `BesselY0(x)`, `Gamma(x)`, `LnGamma(x)`, `Erf(x)`, `GaussianPdf(x, sigma)` — hepsi `F64`.

**Rastgele (4):** `RngCreate(seed AS U64) AS U64`, `RngFree(handle)`, `RngUniform(handle) AS F64` — `[0,1)`, `RngGaussian(handle, sigma) AS F64`.

**Vektör (7):** `VectorCreate(count) AS U64`, `VectorFree(handle)`, `VectorSize(handle) AS I32`, `VectorSet(handle, index, value) AS I32`, `VectorGet(handle, index) AS F64`, `VectorMean(handle) AS F64`, `VectorStandardDeviation(handle) AS F64` — **örneklem** standart sapması; `VectorVariance(handle) AS F64`.

**Matris (9):** `MatrixCreate(rows, columns) AS U64`, `MatrixFree(handle)`, `MatrixRows/MatrixColumns(handle) AS I32`, `MatrixSet(handle, row, column, value) AS I32`, `MatrixGet(handle, row, column) AS F64`, `MatrixSetZero(handle) AS I32`, `MatrixSetIdentity(handle) AS I32`, `MatrixMultiply(leftHandle, rightHandle, outputHandle) AS I32` — **çıkış handle'ı girdilerden farklı olmalıdır**.

**Sayısal integrasyon (4):** `IntegrationWorkspaceCreate(limit AS I32) AS U64`, `IntegrationWorkspaceFree(handle)`, `IntegrateQag(callbackAddress AS PTR, userData AS PTR, lower AS F64, upper AS F64, absoluteTolerance AS F64, relativeTolerance AS F64, limit AS I32, key AS I32, workspaceHandle AS U64) AS F64`, `LastEstimatedError() AS F64`. Geri çağrı imzası `F64 callback(F64 x, PTR userData)`'dir ve adres `CODEPTR` ile verilir.

**Kök bulma (8):** `RootBisectionCreate() AS U64`, `RootBisectionFree(handle)`, `RootBisectionSet(handle, callbackAddress, userData, lower, upper) AS I32`, `RootBisectionIterate(handle) AS I32`, `RootBisectionRoot(handle) AS F64`, `RootBisectionLower(handle) AS F64`, `RootBisectionUpper(handle) AS F64`, `RootBisectionIntervalConverged(handle, absoluteTolerance, relativeTolerance) AS I32`.

**Karmaşık sayılar (7):** `ComplexCreate(real, imaginary) AS U64`, `ComplexFree(handle)`, `ComplexReal(handle) AS F64`, `ComplexImaginary(handle) AS F64`, `ComplexAbs(handle) AS F64`, `ComplexAdd(left, right, output) AS I32`, `ComplexMultiply(left, right, output) AS I32`. Kural: **çıkış handle'ı girdilerden farklı olmalıdır** — aksi hâlde çağrı `0` döndürür ve `LastStatus()` `INVALID_ARGUMENT` olur.

**Ham köprü (4):** `GslSymbol(symbolName) AS U64`, `CblasSymbol(symbolName) AS U64`, `GslCallNew(symbolName, returnKind, isVariadic, fixedArgumentCount) AS U64`, `CblasCallNew(...)` — dördü de `uxcapi`'nin sembol ve çağrı motoruna delege olur; GSL'nin kapsanmayan her fonksiyonunu bu yolla çağırırsınız.

**Üretilmiş özel fonksiyon yüzeyi.** `libsx/uxgsl/generated/` altında GSL'nin 23 aile modülü için 354 otomatik üretilmiş skaler fonksiyon bulunur: Airy, Bessel (86 fonksiyon), Coulomb, coupling, Debye, erf, exp, expint (26), Fermi-Dirac, gamma (38), Gegenbauer, Hermite (26), hyperg (18), Laguerre, Lambert, Legendre (34), log, psi, sincos_pi, synchrotron, transport, trig, zeta (12). Adlandırma örüntüsü `uxgsl.SfBesselI0(arg0 AS F64) AS F64` biçimindedir; Airy sıfır fonksiyonlarında sıra numarası `U32`'dir. Bu yüzey "açık talep üzerine" kullanılır: ilgili başlık dosyasını dahil ettiğinizde devreye girer.

**Örnek** (`tests/libraries/uxgsl/uxgsl_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxgsl.uxmh"
MAIN
    ASSERT uxgsl.ApiVersion() = 106
    ASSERT uxgsl.Available() = 1
    ASSERT ABS(uxgsl.BesselJ0(0.0) - 1.0) < 0.000000000001
    ASSERT ABS(uxgsl.Gamma(5.0) - 24.0) < 0.000000000001
    values = uxgsl.VectorCreate(4)
    ASSERT uxgsl.VectorSet(values, 0, 1.0) = 1
    ASSERT ABS(uxgsl.VectorVariance(values) - 1.666666666666667) < 0.000000000001
    uxgsl.VectorFree(values)
    rng = uxgsl.RngCreate(12345)
    randomValue = uxgsl.RngUniform(rng)
    uxgsl.RngFree(rng)
END MAIN
```

Kök bulma örneği (`uxgsl_basic_root_bisection_smoke.uxb`'den) `CODEPTR` ile gerçek fonksiyon adresi geçirir:

```basic
FUNCTION SqrtTwoResidual(x AS F64) AS F64
    RETURN x * x - 2.0
END FUNCTION
MAIN
    callbackAddress = CODEPTR(SqrtTwoResidual)
    solver = uxgsl.RootBisectionCreate()
    ASSERT uxgsl.RootBisectionSet(solver, callbackAddress, 0, 1.0, 2.0) = 1
    FOR iteration = 1 TO 64
        ASSERT uxgsl.RootBisectionIterate(solver) = 1
    NEXT iteration
    ASSERT uxgsl.RootBisectionIntervalConverged(solver, 0.000000000001, 0.000000000001) = 1
    root = uxgsl.RootBisectionRoot(solver)
    uxgsl.RootBisectionFree(solver)
END MAIN
```

## 21.5 uxlogic — bulanık mantık, Lua ve Prolog köprüleri

**Amaç.** Üç zekâ köprüsü tek kütüphanede: bulanık mantık fonksiyonları, gömülü Lua yorumlayıcısı (`lua54.dll` dinamik yükleme) ve SWI-Prolog süreç köprüsü. `NAMESPACE uxlogic`; sürüm `110`.

**Fonksiyonlar (19):** `Version() AS I32`, `LastError() AS STRING`, `LastText() AS STRING`; Lua: `LuaLoad(dllPath AS STRING) AS I32`, `LuaNew() AS U64`, `LuaClose(state AS U64)`, `LuaDoString(state, code AS STRING) AS I32`, `LuaDoFile(state, path AS STRING) AS I32`, `LuaGetNumber(state, name AS STRING) AS F64`, `LuaGetString(state, name) AS STRING`, `LuaSetNumber(state, name, value AS F64)`; Prolog: `PrologQuery(scriptPath, goal AS STRING) AS I32`, `PrologQueryWith(swiplPath, scriptPath, goal) AS I32`; bulanık: `Triangle(x, a, b, c) AS F64`, `Trapezoid(x, a, b, c, d) AS F64`, `FuzzyAnd(a, b) AS F64`, `FuzzyOr(a, b) AS F64`, `FuzzyNot(value) AS F64`, `Weighted(value1, weight1, value2, weight2) AS F64`.

**Davranış notları.** Bulanık üçgen üyelik: `x = b`'de `1`, `x ≤ a` ya da `x ≥ c`'de `0`, arada doğrusal interpolasyon; trapezoid `b..c` aralığında `1`. `FuzzyAnd` min, `FuzzyOr` max, `FuzzyNot` `1 − x`, `Weighted` ağırlıklı ortalama (toplam ağırlık 0 ise `0`). Lua sembolleri çalışma anında çözülür; eksik sembol `LastError`'a yazılır. Prolog sorgusunda `swipl.exe` önce PATH'ten, yoksa `UXB_SWIPL` ortam değişkeninden çözülür; bulunamazsa hata bunu açıkça söyler. Prolog çıktısı `LastText()`'e yazılır — sorgudan sonra okuyun.

**Örnek** (`tests/logic_bridges/logic_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxlogic.uxmh"
DIM luaState AS U64
PRINT "LOGIC_VERSION="; uxlogic.Version()
PRINT "LUA_LOAD="; uxlogic.LuaLoad("lua54.dll")
luaState = uxlogic.LuaNew()
uxlogic.LuaSetNumber(luaState, "input_value", 21)
PRINT "LUA_FILE="; uxlogic.LuaDoFile(luaState, "tests/logic_bridges/sample.lua")
PRINT "LUA_ANSWER="; uxlogic.LuaGetNumber(luaState, "answer")
uxlogic.LuaClose(luaState)
PRINT "TRIANGLE="; uxlogic.Triangle(5, 0, 5, 10)
PRINT "FUZZY_AND="; uxlogic.FuzzyAnd(0.7, 0.4)
```

## 21.6 Büyük sayı çalışma anı: BIGI, BIGF, BIGD, BALL, F80, F128

Bu alt bölüm kütüphane çağrısından değil, **dil tiplerinin çalışma anı** yüzeyinden söz eder. Kısım 2'de tanıdığınız geniş sayı tipleri, derleyici tarafından beş çalışma anı ailesine indirgenir: `uxb_bigi_*` (GMP tabanlı tam sayı), `uxb_bigf_*` (MPFR ikilik kayan), `uxb_bigd_*` (ondalık basamaklı), `uxb_ball_*` (aralık aritmetiği), `uxb_f80_*` ve `uxb_f128_*` (geniş kayan). Sizin programa dokunmanız gerekmez; derleyici indirme işlemlerini (metinden kur, metne yaz, dört işlem, karşılaştırma, yazdırma) bu ailelerin sembolleriyle kurar. Yine de davranışları bilmek, sonuçlarınızı yorumlamanızı sağlar.

**Depolama sözleşmesi.** `F80` ve `F128` **16 baytlık değersel depolamadır** — handle değildir; atama ve dört işlem doğrudan değerle yapılır. `BIGF`, `BIGD`, `BALL` **8 baytlık handle'dır**; yaşam döngüsü derleyici tarafından yönetilir.

**Hassasiyet politikaları:**

| Tip | Taban | Hassasiyet | Varsayılan |
|---|---|---|---|
| `BIGI` (adları: `BIGINT`) | GMP mpz | sınırsız tam sayı | — |
| `BIGF` (adı: `BIGFLOAT`) | MPFR | bit; 64'ün altı → 256 | `BIGINIT(BIGF, "1.2345", 256)` |
| `BIGD` (adı: `BIGDECIMAL`) | MPFR | ondalık basamak × 3.321928... + 16 bit, en az 64 | `BIGD(80)` → 80 basamak |
| `BALL` | MPFR midpoint-radius | bit; 64'ün altı → 256 | `BALL(256)` |
| `F80` (adları: `EXT`, `EXTENDED`) | 80-bit geniş kayan | ~18-19 ondalık basamak | 16 bayt depolama |
| `F128` (adları: `FLOAT128`, `QUAD`) | 128-bit quad | ~33-34 ondalık basamak | 16 bayt depolama |

**Kullanım** (`tests/adim35_big_number/` dizininden):

```basic
DIM A AS BIGF(256)
A = BIGINIT(BIGF, "1.2345", 256)
DIM B AS BIGD(80)
B = BIGINIT("BIGD", "123.45", 80)
DIM C AS BALL(256)
C = BIGINIT(BALL, "3.14", 256)
DIM D AS BIGI : DIM E AS BIGINT
D = BIGINIT(BIGI, "123456789123456789", 0)
```

`F80` ve `F128` değer olarak yaşar:

```basic
DIM gA AS F80 : DIM gB AS F80 : DIM gC AS F80
gA = 1.25 : gB = 2.50 : gC = gA + gB : PRINT gC
DIM tA AS F128 : DIM tB AS F128 : DIM tC AS F128
tA = 1.0000000000000000000000000000000001
tB = 2.0000000000000000000000000000000001
tC = tA + tB : PRINT tC
```

İki davranış notu: `BIGD` sabit ölçekli finansal ondalık motoru değildir — bilimsel ondalık hassasiyet içindir; `BALL`, midpoint-radius aralığı taşır ve metin çıktısı `mid +/- rad` biçimindedir, bölmede sıfır orta değeri `NaN ± ∞` aralığını verir. `BIGINIT`'in kind argümanı metin olarak da verilir (`"BIGD"` gibi) ve bilinmeyen kind reddedilir.

---
# Bölüm 22 — Veri Bilimi: uxdataframe ve uxdataset

## 22.1 uxdataframe — DuckDB tabanlı veri çerçevesi

**Amaç.** SQL gücüyle veri çerçevesi: CSV/Parquet yükleyin, SQL koşturun, filtreleyip sıralayın, gruplayın, birleştirin, tekrar CSV/Parquet'e yazın. `NAMESPACE uxdataframe`; sürüm `1`. Altta yatan motor DuckDB'dir ve çalışma anında `duckdb.dll` olarak yüklenir; `DuckDBAvailable()` hazır olup olmadığını raporlar, `DuckDBVersion()` motor sürümünü verir. **Sahiplik deseni B**: `LoadCSV`, `Query`, `Filter`, `Head` gibi üretici fonksiyonlar **yeni çerçeve handle'ı** döndürür — `Free` sizin görevinizdir.

**Fonksiyonlar (31):**

| Grup | Fonksiyonlar |
|---|---|
| Bağlantı | `OpenMemory() AS U64`, `OpenDatabase(path AS STRING) AS U64`, `Free(df AS U64)`, `LastError(df AS U64) AS STRING` |
| Girdi/Çıktı | `LoadCSV(path AS STRING, header AS I32) AS U64`, `LoadParquet(path AS STRING) AS U64`, `ToCSV(df AS U64, path AS STRING) AS I32`, `ToParquet(df AS U64, path AS STRING) AS I32` |
| SQL | `Exec(df AS U64, sql AS STRING) AS I32`, `Query(df AS U64, sql AS STRING) AS U64` |
| Sorgu | `RowCount(df) AS I64`, `ColCount(df) AS I32`, `ColName(df, col AS I32) AS STRING`, `GetF64(df, row AS I64, col) AS F64`, `GetText(df, row, col) AS STRING` |
| Dönüşüm | `Head(df, n AS I64) AS U64`, `SelectCols(df, columns AS STRING) AS U64`, `Filter(df, whereSql AS STRING) AS U64`, `OrderBy(df, orderSql AS STRING) AS U64`, `Describe(df) AS U64`, `GroupMean(df, groupCol, valueCol) AS U64`, `JoinInner(leftDf, rightDf, leftKey, rightKey) AS U64` |
| Matris | `ToF64Matrix(df) AS U64`, `MatrixFree(m AS U64)`, `MatrixRows(m) AS I64`, `MatrixCols(m) AS I32`, `MatrixDataPtr(m) AS U64`, `MatrixGet(m, row, col) AS F64` |
| Genel | `RuntimeVersion() AS I32`, `DuckDBAvailable() AS I32`, `DuckDBVersion() AS STRING` |

**Davranış notları.** `LoadCSV`, dosyayı SQL'e çevirir: `CREATE TEMP TABLE t AS SELECT * FROM read_csv_auto('path', header=true/false)`. Dönüşüm fonksiyonlarının argümanları **SQL parçalarıdır**: `Filter(frame, "x > 10")`, `OrderBy(frame, "x DESC")`, `SelectCols(frame, "x,y")` — SQL bildiğinizde bu üç fonksiyon tüm işiniz görür; bilmiyorsanız `Describe` ile başlayın. Tüm satır/sütun indeksleri **0 tabanlıdır**. `GetText`, iş parçacığı-yerel döngüsel tampondan okur; bir sonraki `GetText` çağrısı öncekini ezebilir — metni hemen saklayın. Hata modeli iki katmanlıdır: iş parçacığı-yerel küresel hata ve çerçeve-başına `LastError`. `Exec` `1/0`, üretici fonksiyonlar başarısızlıkta `0` handle döndürür.

**Örnek** (`tests/uxdataframe/uxdataframe_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxdataframe.uxmh"
MAIN
    DIM frame AS U64 : DIM selected AS U64 : DIM matrix AS U64
    ASSERT uxdataframe.RuntimeVersion() = 1
    ASSERT uxdataframe.DuckDBAvailable() = 1
    frame = uxdataframe.LoadCSV("dist/runtime_ext/uxdf_probe.csv", 1)
    ASSERT frame <> 0
    ASSERT uxdataframe.RowCount(frame) = 3
    ASSERT uxdataframe.ColCount(frame) = 4
    ASSERT uxdataframe.ColName(frame, 0) = "id"
    ASSERT ABS(uxdataframe.GetF64(frame, 1, 2) - 4.0) < 0.000001
    ASSERT uxdataframe.GetText(frame, 0, 3) = "A"
    selected = uxdataframe.SelectCols(frame, "x,y")
    ASSERT selected <> 0
    matrix = uxdataframe.ToF64Matrix(selected)
    ASSERT matrix <> 0
    ASSERT uxdataframe.MatrixRows(matrix) = 3
    ASSERT uxdataframe.MatrixCols(matrix) = 2
    ASSERT ABS(uxdataframe.MatrixGet(matrix, 0, 0) - 1.0) < 0.000001
    uxdataframe.MatrixFree(matrix)
    uxdataframe.Free(selected)
    uxdataframe.Free(frame)
END MAIN
```

## 22.2 uxdataset — makine öğrenmesi veri kümeleri

**Amaç.** AI yığınına veri sağlayan köprü: X/Y matrisli veri kümesi, ölçekleyici (standard/min-max), karıştırma, eğitim/test ayrımı ve mini-yığın (mini-batch) yükleyici. `NAMESPACE uxdataset`; sürüm `1`; `Backend()` `"uxdataset.c/std-c"` döndürür.

**Sabitler:** `SPLIT_TRAIN = 0`, `SPLIT_TEST = 1`, `NORM_STANDARD = 1`, `NORM_MINMAX = 2`.

**Fonksiyonlar (34):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Create(rows AS I32, inputDim AS I32, targetDim AS I32) AS U64`, `Free(ds AS U64)`, `Clone(ds) AS U64` |
| Girdi/Çıktı | `LoadCSV(path, inputDim, targetDim, hasHeader) AS U64`, `SaveCSV(ds, path) AS I32` |
| Sorgu | `RowCount(ds) AS I32`, `InputDim(ds) AS I32`, `TargetDim(ds) AS I32`, `XPtr(ds) AS U64`, `YPtr(ds) AS U64`, `GetX(ds, row, col) AS F64`, `SetX(ds, row, col, value)`, `GetY(...)` / `SetY(...)` |
| Hazırlık | `Shuffle(ds, seed AS U64)`, `SplitTrain(ds, trainRatio AS F64, seed) AS U64`, `SplitTest(ds, trainRatio, seed) AS U64`, `FillMissingMean(ds)` |
| Ölçekleyici | `ScalerFitStandard(ds) AS U64`, `ScalerFitMinMax(ds) AS U64`, `ScalerFree(sc AS U64)`, `ScalerTransform(sc, ds)`, `ScalerInverseTransform(sc, ds)` |
| Yığın yükleyici | `BatchCreate(ds, batchSize AS I32, shuffle AS I32, seed) AS U64`, `BatchFree(loader AS U64)`, `BatchReset(loader)`, `BatchNext(loader) AS I32`, `BatchRows(loader) AS I32`, `BatchXPtr(loader) AS U64`, `BatchYPtr(loader) AS U64`, `BatchGetX(loader, row, col) AS F64`, `BatchGetY(loader, row, col) AS F64` |
| Genel | `Version() AS I32`, `Backend() AS STRING` |

**Davranış notları.** X matrisi satır-başlıdır: `(row, col)` erişimi `row * inputDim + col` hücresine gider; Y için aynı `targetDim` ile. `Shuffle` kendi LCG üreticisiyle X ve Y satırlarını birlikte karıştırır — satır-bağıntısı korunur. `SplitTrain`/`SplitTest` **yeni veri kümesi** döndürür; kaynak değişmez, iki küme de ayrı `Free` ister. `ScalerTransform` **yerinde** dönüştürür: veri kümenizin kopyasını almak isterseniz `Clone` önce. `FillMissingMean`, eksik (NaN) hücreleri sütun ortalamasıyla doldurur — kirli CSV'lerin ilk durağı. Yığın yükleyicinin ritmi: `BatchCreate` → `BatchNext` (dönüş `1` yığın hazır, `0` tükendi) → `BatchRows`/`BatchXPtr`/`BatchYPtr` ile yığını oku → `BatchReset` ile başa dön.

**Örnek** (`tests/uxdataset/uxdataset_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxdataset.uxmh"
ds = uxdataset.Create(4, 2, 1)
uxdataset.SetX(ds, 0, 0, 1.0)
uxdataset.SetX(ds, 0, 1, 2.0)
uxdataset.SetY(ds, 0, 0, 1.0)
PRINT uxdataset.RowCount(ds)
PRINT uxdataset.InputDim(ds)
PRINT uxdataset.GetX(ds, 0, 1)
uxdataset.Free(ds)
```

## 22.3 Veri hattı örüntüsü

Veri bilimi akışının tamamı üç kütüphanenin el sıkışmasıdır ve örüntü şudur:

```basic
INCLUDE "include/modules/uxdataframe.uxmh"
INCLUDE "include/modules/uxdataset.uxmh"
ham = uxdataframe.LoadCSV("veri.csv", 1)
temiz = uxdataframe.Filter(ham, "y IS NOT NULL")
veri = uxdataset.LoadCSV("veri.csv", 4, 1, 1)
olcek = uxdataset.ScalerFitStandard(veri)
uxdataset.ScalerTransform(olcek, veri)
egitim = uxdataset.SplitTrain(veri, 0.8, 12345)
test = uxdataset.SplitTest(veri, 0.8, 12345)
```

`uxdataframe` keşif ve SQL işlerini taşır; `uxdataset` eğitim boru hattını. İkisinin arayüzü ham F64 işaretçilerdir (`XPtr`/`YPtr`/`DataPtr`), dolayısıyla bölüm 23'ün eğitim motorları doğrudan bu veriyi tüketir.

---

# Bölüm 23 — Yapay Zekâ Yığını

uXBasic'in yapay zekâ katmanı beş kademeli bir merdivendir: `uxmath`/`uxtensor` temel (bölüm 20), `uxnn` ileri geçiş temelleri, `uxnn2` eğitim çekirdeği, `uxnn3` veri kümesi bilinçli yüksek düzey eğitim; yanına ONNX çıkarım motorları (`uxonnx`, `uxonnx2`), dil modeli köprüsü (`uxllama`/`uxllamax`) ve aktivasyon/işlem arsene `uxaimath` eklenir. Merdivenin her basamağı, bir alt basamağın sorunu çözüldüğü yerden başlar; siz yalnız ihtiyacınız olan basamağı kullanırsınız.

## 23.1 uxnn — ileri beslemeli temel

**Amaç.** Nöron, katman ve ağ handle'larıyla yoğun (dense) ileri geçiş, MSE ölçümü ve basit SGD geri yayılımı. `NAMESPACE uxnn`; sürüm `1`; `Backend()` `"uxnn-openblas"` ya da `"uxnn-c-fallback"` döndürür.

**Sabitler:**

| Sabit | Değer | Anlamı |
|---|---|---|
| `ACT_LINEAR` | 0 | doğrusal (varsayılan) |
| `ACT_SIGMOID` | 1 | 1/(1+e^-x) |
| `ACT_TANH` | 2 | tanh(x) |
| `ACT_RELU` | 3 | max(0, x) |
| `ACT_LEAKY_RELU` | 4 | x > 0 ? x : 0.01x |
| `ACT_SOFTMAX` | 5 | sayısal kararlı softmax |
| `INIT_ZEROS` | 0 | tüm ağırlıklar 0 |
| `INIT_UNIFORM` | 1 | ±scale tek düze |
| `INIT_XAVIER` | 2 | r = √(6/(giriş+çıkış)) |
| `INIT_HE` | 3 | r = √(6/giriş) |

**Fonksiyonlar (33):** `Version() AS I32`, `Backend() AS STRING`, `Seed(seed AS U64)`. Nöron: `NeuronCreate(inputCount AS I32, activation AS I32) AS U64`, `NeuronFree(n)`, `NeuronSetWeight(n, index, value)`, `NeuronGetWeight(n, index) AS F64`, `NeuronSetBias(n, value)`, `NeuronGetBias(n) AS F64`, `NeuronForwardPtr(n, inputPtr AS U64) AS F64`. Katman: `DenseLayerCreate(inputDim, outputDim, activation) AS U64`, `ActivationLayerCreate(size, activation) AS U64`, `LayerFree(layer)`, `LayerInputDim/LayerOutputDim(layer) AS I32`, `LayerSetWeight(layer, outIndex, inIndex, value)` — satır-başlı `W[out*in + inIdx]`, `LayerGetWeight(...)` aynı düzen, `LayerSetBias(layer, outIndex, value)`, `LayerGetBias`, `LayerInit(layer, initKind, scale AS F64)` — `scale ≤ 0` ise 0.1; bias 0'a çekilir, `LayerForwardPtr(layer, inputPtr, outputPtr)`. Ağ: `NetworkCreate() AS U64`, `NetworkFree(net)`, `NetworkAddLayer(net, layer) AS I32`, `NetworkLayerCount(net) AS I32`, `NetworkInputDim/NetworkOutputDim(net) AS I32`, `NetworkForwardPtr(net, inputPtr, outputPtr)`, `NetworkPredictArgmaxPtr(net, inputPtr) AS I32` — hata `-1`, `NetworkMSEPtr(net, xPtr, yPtr, sampleCount, inputDim, outputDim) AS F64`, `NetworkTrainMSESGDPtr(net, xPtr, yPtr, sampleCount, inputDim, outputDim, epochs, lr) AS F64` — son MSE döner. Tensör köprüsü: `NetworkForwardTensor(net, inputTensor, outputTensor)`, `NetworkPredictArgmaxTensor(net, inputTensor) AS I32`.

**Sahiplik kuralı.** `NetworkAddLayer` ile ağa eklenen katman **ağın malıdır**; `NetworkFree` tüm katmanları kapatır. Ekledikten sonra katmana `LayerFree` çağırmayın. Ağ zincirini kurarken her katmanın giriş boyutu, önceki katmanın çıkış boyutuna eşit olmalıdır; aksi hâlde `NetworkAddLayer` `0` döndürür.

**Örnek** (`tests/uxnn/uxnn_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxnn.uxmh"
DIM net AS U64
DIM l1 AS U64
DIM l2 AS U64
uxnn.Seed(1234)
net = uxnn.NetworkCreate()
l1 = uxnn.DenseLayerCreate(2, 4, uxnn.ACT_RELU)
l2 = uxnn.DenseLayerCreate(4, 1, uxnn.ACT_SIGMOID)
uxnn.LayerInit(l1, uxnn.INIT_XAVIER, 0.0)
uxnn.LayerInit(l2, uxnn.INIT_XAVIER, 0.0)
uxnn.NetworkAddLayer(net, l1)
uxnn.NetworkAddLayer(net, l2)
PRINT uxnn.NetworkLayerCount(net)
uxnn.NetworkFree(net)
```

## 23.2 uxnn2 — eğitim çekirdeği

**Amaç.** Tek handle ile yönetilen MLP eğitimi: katmanlar isimle değil sırayla eklenir, optimize edici SGD/Momentum/Adam seçilir, model ikili dosyaya kaydedilip geri yüklenir. `NAMESPACE uxnn2`; sürüm `2`.

**Sabitler.** `ACT_*` ve `INIT_*` kümesi uxnn ile aynıdır. Optimize edici kodları: `OPT_SGD = 0`, `OPT_MOMENTUM = 1`, `OPT_ADAM = 2`.

**Fonksiyonlar (23):** `Version() AS I32`, `Backend() AS STRING`, `Seed(seed AS U64)` — LCG + Box-Muller normal dağılım; `NetworkCreate(inputDim AS I32) AS U64` — varsayılanlar: SGD, lr = 0.05, β1 = 0.9, β2 = 0.999, ε = 1e-8; `NetworkFree(net)`, `AddDense(net, outputDim, activation) AS I32` — **katman indeksini döndürür**; `-1` argüman hatası, `-2` yeniden boyutlama hatası, `-3` bellek yetersizliği; `LayerCount(net) AS I32`, `InputDim(net) AS I32`, `OutputDim(net) AS I32`, `Init(net, initKind, scale)`, `SetOptimizer(net, optKind, learningRate AS F64)`, `SetOptimizerParams(net, beta1, beta2, epsilon, weightDecay AS F64)`, `ForwardPtr(net, inputPtr, outputPtr)`, `LossMSEPtr(net, inputPtr, targetPtr) AS F64`, `TrainSampleMSEPtr(net, inputPtr, targetPtr) AS F64` — **güncelleme öncesi kaybı** döndürür, `TrainArrayMSEPtr(net, xPtr, yPtr, sampleCount, epochs, shuffle) AS F64` — son epok ortalama kaybı; Fisher-Yates karıştırma, `PredictArgmaxPtr(net, inputPtr) AS I32` — hata `-1`, `GetWeight/SetWeight(net, layerIndex, outIndex, inIndex, value)`, `GetBias/SetBias(net, layerIndex, outIndex, value)`, `Save(net, path) AS I32`, `Load(path) AS U64` — hata `0`.

**Model dosyası.** Kayıt biçimi ikilidir: `UXN2` sihri, giriş boyutu, katman sayısı ve katman başına boyut/aktivasyon/ağırlık/bias blokları. Dosya mimariye bağlı bit düzeniyle yazılır; aynı makinede taşır.

**Çağrı sırası:** `NetworkCreate` → `AddDense`… → `Init` → `SetOptimizer` (+ `SetOptimizerParams`) → eğitim (`TrainSampleMSEPtr`/`TrainArrayMSEPtr`) ya da çıkarım (`ForwardPtr`/`PredictArgmaxPtr`) → `Save`/`Load` → `NetworkFree`.

**Örnek** (`tests/uxnn2/uxnn2_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxnn2.uxmh"
uxnn2.Seed(1234)
net = uxnn2.NetworkCreate(2)
uxnn2.AddDense(net, 4, uxnn2.ACT_RELU)
uxnn2.AddDense(net, 1, uxnn2.ACT_SIGMOID)
uxnn2.Init(net, uxnn2.INIT_XAVIER, 0.0)
PRINT uxnn2.LayerCount(net)
PRINT uxnn2.OutputDim(net)
uxnn2.NetworkFree(net)
```

## 23.3 uxnn3 — veri kümesi bilinçli eğitim

**Amaç.** Merdivenin üst basamağı: CSV girdi/çıktı, karıştırma, eğitim/test ayrımı, standardizasyon/min-max ölçekleme, veri kümesi üzerinde toplu eğitim, değerlendirme ve `.uxn3` kalıcılığı. `NAMESPACE uxnn3`; sürüm `3`; ailenin **tek `LastError()` metni taşıyan** üyesi — hataları metinle söyler.

**Sabitler — dikkat, uxnn2'den farklıdır.** `ACT_LINEAR..ACT_LEAKY_RELU = 0..4` (softmax yoktur); `OPT_SGD = 1`, `OPT_MOMENTUM = 2`. uxnn2'nin kod uzayını değil kendi uzayını kullanın.

**Veri kümesi fonksiyonları (18):** `DatasetCreate(rows, inputDim, outputDim) AS U64`, `DatasetFree(ds)`, `LoadCSV(path, inputDim, outputDim, hasHeader) AS U64` — ilk `inputDim` sütun X, kalan `outputDim` sütun Y; satır sınırı 8192 karakter, `SaveCSV(ds, path, includeHeader) AS I32` — başlık `x0..xN,y0..yM`, `Rows(ds) AS I32`, `InputDim/OutputDim(ds) AS I32`, `XGet/YGet(ds, row, col) AS F64`, `XSet/YSet(ds, row, col, v) AS I32`, `XPtr/YPtr(ds) AS U64`, `Shuffle(ds, seed AS U32) AS I32` — X ve Y birlikte, `SplitTrain/SplitTest(ds, ratio, seed) AS U64` — yeni küme döndürür, `Standardize(ds) AS I32` — sütun bazında z-skoru; sapma 1e-12'nin altındaysa 1.0, `MinMax(ds, a, b) AS I32` — `[a,b]` aralığına.

**Model fonksiyonları (13):** `ModelCreate(inputDim) AS U64` — varsayılanlar: SGD, lr = 0.01, momentum = 0.9; `ModelFree(model)`, `AddDense(model, outputDim, activation) AS I32`, `Init(model, seed AS U32, scale AS F64) AS I32` — `scale ≤ 0` ise √(2/(giriş+çıkış)), `SetOptimizer(model, opt, lr, momentum) AS I32`, `LayerCount(model) AS I32`, `ModelOutputDim(model) AS I32`, `PredictArgMax(model, ds, row) AS I32` — hata `-1`, `TrainDataset(model, ds, epochs, batchSize, shuffle, seed) AS F64` — son epok ortalama kaybı; `shuffle ≠ 0` ise her epokta `seed + ep` ile karıştırılır, `EvalMSE(model, ds) AS F64` — hata `-1`, `EvalBinaryAccuracy(model, ds, threshold) AS F64`, `Save(model, path) AS I32`, `Load(path) AS U64`.

**Örnek** (`tests/uxnn3/uxnn3_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxnn3.uxmh"
ds = uxnn3.DatasetCreate(4, 2, 1)
uxnn3.XSet(ds, 0, 0, 0.0)
uxnn3.XSet(ds, 0, 1, 0.0)
uxnn3.YSet(ds, 0, 0, 0.0)
net = uxnn3.ModelCreate(2)
uxnn3.AddDense(net, 4, uxnn3.ACT_TANH)
uxnn3.AddDense(net, 1, uxnn3.ACT_SIGMOID)
uxnn3.Init(net, 1234, 0.0)
uxnn3.SetOptimizer(net, uxnn3.OPT_MOMENTUM, 0.1, 0.9)
PRINT uxnn3.LayerCount(net)
PRINT uxnn3.ModelOutputDim(net)
uxnn3.ModelFree(net)
uxnn3.DatasetFree(ds)
```

## 23.4 uxaimath — aktivasyon, kayıp, ilkleyici, optimize edici

**Amaç.** Ham F64 işaretçiler üzerinde yapay zekâ aritmetiği: yedi skaler aktivasyon, işaretçi-yerinde uygulayıcılar, uxtensor köprüsü, beş kayıp fonksiyonu (+gradyanları), altı ilkleyici, gradyan kırpma ve iki optimize edici adımı, yoğun ileri geçiş, argmax ve doğruluk metriği. `NAMESPACE uxaimath`; sürüm `1`; `Backend()` OpenBLAS/fallback raporlar.

**Fonksiyonlar (46):** `Version() AS I32`, `Backend() AS STRING`, `Seed(seed AS U64)`. Skaler aktivasyonlar: `Sigmoid(x)`, `ReLU(x)`, `LeakyReLU(x, alpha)`, `ELU(x, alpha)`, `GELU(x)`, `Swish(x)`, `Softplus(x)` — hepsi `AS F64`. Yerinde uygulayıcılar: `ApplySigmoidPtr(dataPtr, n)`, `ApplyTanhPtr`, `ApplyReLUPtr`, `ApplyLeakyReLUPtr(dataPtr, n, alpha)`, `ApplyELUPtr`, `ApplyGELUPtr`, `ApplySwishPtr`, `SoftmaxPtr(inputPtr, outputPtr, n)`, `SoftmaxInPlacePtr(dataPtr, n)`. Tensör köprüsü: `TensorSigmoid(t AS U64)`, `TensorTanh(t)`, `TensorReLU(t)`, `TensorLeakyReLU(t, alpha)`, `TensorGELU(t)`, `TensorSoftmax(src, dst)`. Kayıplar: `MSE(yTruePtr, yPredPtr, n) AS F64`, `MAE(...)`, `Huber(..., delta)`, `BinaryCrossEntropy(...)`, `CategoricalCrossEntropy(...)`; gradyanları: `MSEGrad(yTruePtr, yPredPtr, outPtr, n)`, `BCEGrad(...)`. İlkleyiciler: `FillZeros(dataPtr, n)`, `FillOnes(...)`, `FillUniform(dataPtr, n, lo, hi)`, `FillNormal(dataPtr, n, mean, stddev)`, `XavierUniform(dataPtr, n, fanIn, fanOut)`, `HeUniform(dataPtr, n, fanIn)`. Gradyan/optimizer: `ClipValue(dataPtr, n, lo, hi)`, `ClipNorm(dataPtr, n, maxNorm)`, `SGDUpdate(paramPtr, gradPtr, n, lr)`, `MomentumUpdate(paramPtr, gradPtr, velocityPtr, n, lr, momentum)`. Yoğun ileri: `DenseForward(inputPtr, weightPtr, biasPtr, outputPtr, inN, outN)`, `DenseBatchForward(xPtr, weightPtr, biasPtr, yPtr, batch, inN, outN)`. Metrikler: `ArgMax(dataPtr, n) AS I64`, `BinaryAccuracy(yTruePtr, yPredPtr, n, threshold) AS F64`.

Tüm yerinde işlemler `SUB`'tur: veriyi dönüşle değil, kendi üzerinden değiştirirler. `Seed`, `FillUniform`/`FillNormal` üreticilerini besler.

**Örnek** (`tests/uxaimath/uxaimath_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxtensor.uxmh"
INCLUDE "include/modules/uxaimath.uxmh"
uxaimath.Seed(12345)
DIM x AS U64 : DIM y AS U64
x = uxtensor.Create1D(4) : y = uxtensor.Create1D(4)
uxtensor.SetFlat(x, 0, -1.0) : uxtensor.SetFlat(x, 1, 0.0)
uxtensor.SetFlat(x, 2, 1.0) : uxtensor.SetFlat(x, 3, 2.0)
uxaimath.TensorSoftmax(x, y)
PRINT uxtensor.Sum(y)
uxaimath.TensorReLU(x)
PRINT uxtensor.GetFlat(x, 0)
PRINT uxaimath.Sigmoid(0.0)
uxtensor.Free(x) : uxtensor.Free(y)
```

## 23.5 uxonnx — ONNX Runtime temel çıkarımı

**Amaç.** Microsoft ONNX Runtime'ın sade yüzeyi: model aç, tek F32 tensör girişle çıkar, F32 tensör çıkışı al. `NAMESPACE uxonnx`. Motor çalışma anında `onnxruntime.dll` olarak yüklenir; `Init` arama dizinini bildirir.

**Fonksiyonlar:** `Init(runtimeDir AS STRING) AS I32`, `Version() AS STRING` — motor sürümü; `LastError(session AS U64) AS STRING` — oturum hatası önceliklidir; `SessionCreate(modelPath AS STRING, intraThreads AS I32) AS U64`, `SessionFree(session)`, `InputCount/OutputCount(session) AS I64` — hata `-1`, `InputName/OutputName(session, index) AS STRING`, `TensorCreate1D(n) / TensorCreate2D(r, c) / TensorCreate3D(a, b, c) / TensorCreate4D(a, b, c, d) AS U64`, `TensorFree(t)`, `TensorCount(t) AS I64`, `TensorRank(t) AS I64`, `TensorDim(t, axis) AS I64`, `TensorDataPtr(t) AS U64`, `TensorSet(t, idx, value AS F64)` — F32'ye daraltarak yazar, `TensorGet(t, idx) AS F64`, `Run1(session, inputName, inputTensor, outputName) AS U64` — çıktı **yeni tensör handle'ı**; kapatmak sizin göreviniz.

Çağrı sırası: `Init` → `SessionCreate` → `InputName`/`OutputName` → `TensorCreate*` + `TensorSet` → `Run1` → `TensorGet` → `TensorFree` (çıktı, sonra girdi) → `SessionFree`. Eksen sayısı 8'i geçemez.

**Örnek** (`tests/uxonnx/uxonnx_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxonnx.uxmh"
ok = uxonnx.Init("uxb\\dist\\runtime_ext\\deps\\uxonnx")
PRINT ok
PRINT uxonnx.Version()
t = uxonnx.TensorCreate2D(1, 3)
uxonnx.TensorSet(t, 0, 1.0)
uxonnx.TensorSet(t, 1, 2.0)
uxonnx.TensorSet(t, 2, 3.0)
PRINT uxonnx.TensorCount(t)
PRINT uxonnx.TensorGet(t, 2)
uxonnx.TensorFree(t)
```

## 23.6 uxonnx2 — ileri ONNX çıkarımı

**Amaç.** Temel yüzeyin dört eksik giderini kapatır: çok girişli/çok çıkışlı **run builder**; F32/F64/I64/I32/STRING tensör tipleri; model girdi/çıktı meta sorgusu (ad, tip, eksen sayısı, boyutlar); CPU/DirectML/CUDA sağlayıcı seçimi. `NAMESPACE uxonnx2`.

**Sabitler:**

| Sabit | Değer | Sabit | Değer |
|---|---|---|---|
| `DTYPE_F32` | 1 | `PROVIDER_CPU` | 0 |
| `DTYPE_F64` | 2 | `PROVIDER_DIRECTML` | 1 |
| `DTYPE_I64` | 3 | `PROVIDER_CUDA` | 2 |
| `DTYPE_I32` | 4 | `PROVIDER_AUTO` | 99 |
| `DTYPE_STRING` | 5 | `GRAPH_EXTENDED` | 2 (varsayılan) |

Graf optimizasyon kümesi: `GRAPH_DISABLE_ALL = 0`, `GRAPH_BASIC = 1`, `GRAPH_EXTENDED = 2`, `GRAPH_ALL = 99`.

**Oturum ve meta (17):** `Init(runtimeDir) AS I32`, `Version() AS STRING`, `LastError() AS STRING`, `ProviderAvailable(provider) AS I32`, `SessionCreate(modelPath) AS U64` — CPU, uzatılmış graf optimizasyonu; `SessionCreateAdvanced(modelPath, provider, intraThreads, interThreads, graphOpt) AS U64`, `SessionFree(s)`, `InputCount/OutputCount(s) AS I64`, `InputName/OutputName(s, idx) AS STRING`, `InputDType/OutputDType(s, idx) AS I32`, `InputRank/OutputRank(s, idx) AS I64`, `InputDim/OutputDim(s, idx, axis) AS I64`.

**Tensör (16):** `TensorCreate1D(dtype, n) / 2D / 3D / 4D AS U64`, `TensorFree(t)`, `TensorDType(t) AS I32`, `TensorRank(t)`, `TensorDim(t, axis)`, `TensorCount(t)`, `TensorDataPtr(t)`, `TensorSetF64(t, idx, value)` — hedef tipe daraltarak yazar, `TensorGetF64(t, idx) AS F64` — her sayısal tipten okur, `TensorSetI64/GetI64`, `TensorSetString/GetString`.

**Run builder (9):** `RunCreate(s) AS U64`, `RunFree(r)` — yalnız kendi ad kopyalarını kapatır, tensor'lara dokunmaz; `RunAddInput(r, name, t) AS I32` — ad kopyalanır, tensor **referans** tutulur; `RunAddOutput(r, name) AS I32`; `RunExecute(r) AS U64` — sonuç handle'ı; en az bir girdi ve bir çıkış şarttır; `ResultFree(res)` — **içindeki tüm çıktı tensor'larını da kapatır**; `ResultCount(res) AS I64`, `ResultTensor(res, idx) AS U64` — **ödüncel referans: TensorFree çağrılmaz**; kısayol `Run1(s, inputName, inputTensor, outputName) AS U64` — sonuç `ResultFree` ile kapatılır.

**Ödüncü referans kuralı** bu kütüphanenin en önemli tek cümlesidir: `ResultTensor`'ın verdiği tensor'u `TensorFree` ile kapatmak **çift serbest bırakmadır**; tek `ResultFree` yeterlidir.

**Örnek** (`tests/uxonnx2/uxonnx2_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxonnx2.uxmh"
ok = uxonnx2.Init("uxb\\dist\\runtime_ext\\deps\\uxonnx2")
PRINT ok
PRINT uxonnx2.Version()
t = uxonnx2.TensorCreate2D(uxonnx2.DTYPE_F32, 1, 4)
uxonnx2.TensorSetF64(t, 0, 1.25)
uxonnx2.TensorSetF64(t, 3, 9.5)
PRINT uxonnx2.TensorRank(t)
PRINT uxonnx2.TensorCount(t)
PRINT uxonnx2.TensorGetF64(t, 0)
PRINT uxonnx2.TensorGetF64(t, 3)
uxonnx2.TensorFree(t)
```

## 23.7 uxllama ve uxllamax — GGUF metin tamamlama

**Amaç.** llama.cpp'nin `llama-cli.exe` aracını alt süreç olarak çalıştırıp çıktısını yakalayan metin tamamlama köprüsü. Model biçimi GGUF'tur; çağrı senkron ve engelleyicidir. İki yüzey dosyası aynı DLL'i hedefler: `uxllama` temel 18 fonksiyon; `uxllamax` **tam yüzey** — aynı her şeyi taşır ve ek olarak `Version() AS I32` (değer `100`) sunar. Hangi ad alanıyla başladıysanız onda kalın.

**Profil sabitleri:**

| Profil | threads | ctx | predict | temp | top_p | top_k |
|---|---|---|---|---|---|---|
| `PROFILE_TINY` (0) | 1 | 512 | 64 | 0.65 | 0.85 | 30 |
| `PROFILE_LOW` (1) | 2 | 1024 | 128 | 0.70 | 0.90 | 40 |
| `PROFILE_NORMAL` (2) | 4 | 2048 | 256 | 0.75 | 0.95 | 50 |

**Fonksiyonlar (uxllamax tam liste):** `Version() AS I32`, `Create() AS U64` — varsayılanlar: cli yolu, boş model, threads 2, ctx 1024, predict 128, top_k 40, seed -1, temp 0.70, top_p 0.90; `Free(h AS U64)`; ayarlayıcılar (dönüş `I32`, aralık dışı değer kırpılır): `SetCliPath(h, path)`, `SetModelPath(h, path)` — GGUF dosyası, `SetThreads(h, n)` 1..64, `SetContext(h, n)` 128..131072, `SetPredict(h, n)` 1..8192, `SetTemperature(h, t)` 0..5, `SetTopP(h, p)` 0.001..1, `SetTopK(h, k)` 0..10000, `SetSeed(h, seed)`, `LowMemoryProfile(h, profile)`; denetim: `ModelExists(h) AS I32`; çıkarım: `Prompt(h, promptText, outBuffer AS U64, outBytes AS I32) AS I32` — yakalanan bayt sayısı; hata `0`, `PromptFile(h, promptPath, outBuffer, outBytes) AS I32`; tanılama: `LastError(h, outBuffer, outBytes) AS I32`, `LastCommand(h, outBuffer, outBytes) AS I32` — üretilen tam komut satırı.

**Davranış notları.** Çıkarım çağrısı şunları üretir ve koşturur: `llama-cli.exe -m MODEL -p PROMPT -n N -t T -c C --temp .. --top-p .. --top-k .. --seed ..`. Ön koşullar iki dosyanın varlığıdır; eksikse hata metni bunu açıkça söyler. Çıktı **sizin** tamponunuza yazılır (`outBuffer` + `outBytes`); `LastError` ve `LastCommand` da aynı tampon örüntüsünü kullanır. Komut satırı 32700 baytı geçemez — prompt bu sınıra sığmalıdır. Aynı handle'ı birden çok iş parçacığından kullanmak güvenli değildir; handle başına bir iş parçacığı kuralına uyun.

**Örnek** (`tests/uxllama/uxllama_include_smoke.bas`'den):

```basic
INCLUDE "include/modules/uxllama.uxmh"
h = uxllama.Create()
uxllama.LowMemoryProfile(h, uxllama.PROFILE_TINY)
PRINT uxllama.ModelExists(h)
uxllama.Free(h)
```

## 23.8 Merdiveni özetleyelim

| İhtiyacınız | Kütüphane | Temel çağrı zinciri |
|---|---|---|
| Katmanların ileri geçişini elle kurmak | uxnn | DenseLayerCreate → LayerInit → NetworkAddLayer → NetworkForwardPtr |
| Tek handle'la eğitmek (Adam dahil) | uxnn2 | NetworkCreate → AddDense → Init → SetOptimizer → TrainArrayMSEPtr → Save |
| CSV'den eğitmek, ölçeklemek, değerlendirmek | uxnn3 | LoadCSV → Standardize → SplitTrain → ModelCreate → AddDense → TrainDataset → EvalMSE |
| Hazır ONNX modeli koşturmak (tek giriş) | uxonnx | Init → SessionCreate → TensorCreate2D → Run1 |
| Çok girişli model, farklı tipler, GPU sağlayıcı | uxonnx2 | Init → SessionCreateAdvanced → Run builder → RunExecute |
| Yerel dil modeliyle metin tamamlamak | uxllama/max | Create → SetModelPath → (LowMemoryProfile) → Prompt |
| Aktivasyon/kayıp/ilkleyici araçları | uxaimath | Seed → Fill* → DenseForward → SGDUpdate |

---
# Bölüm 24 — Gömülü Dil Motorları

Bu bölümdeki üç kütüphane, uXBasic programınızın içine başka dillerin motorlarını gömer: CPython (`uxpython`), JavaScript (`uxjsruntime`) ve WebAssembly (`uxwasmrt`). Üçünün de tasarım felsefesi aynıdır: motor DLL olarak çalışma anında yüklenir, derleme sırasında bağımlılık gerektirmez, handle/token modeliyle yaşar ve JSON'u ortak veri dili olarak kullanır.

## 24.1 uxpython — CPython gömme

**Amaç.** Kurulu CPython çalışma zamanını programınızın içine almak: Python modülü ithal edin, nitelik okuyun, fonksiyon çağırın, sonucu tam sayı/kayan/metin/JSON olarak alın. Python nesneleri ABI'de asla ham işaretçi olarak geçmez; üretim numaralı (generation) handle tablosunda yaşar.

**Sabitler (fonksiyon biçiminde):** `PythonVersion() AS I32` → `100` (ABI sürümü); bayraklar `PythonFlagIsolated() → 1`, `PythonFlagIgnoreEnvironment() → 2`, `PythonFlagNoSite() → 4` — toplama yaparak birleştirilir.

**Fonksiyonlar (24):**

| Grup | Fonksiyonlar |
|---|---|
| Oturum | `PythonOpen(pythonHome AS STRING, venvPath AS STRING, modulePath AS STRING, flags AS I32) AS U64`, `PythonClose(session AS U64) AS I32`, `PythonReady(session) AS I32`, `PythonAddPath(session, pathValue AS STRING) AS I32`, `PythonError(session) AS STRING`, `PythonRuntimeVersion(session) AS STRING` |
| Nesne | `PythonImport(session, moduleName AS STRING) AS U64`, `PythonGet(session, objectHandle AS U64, attributeName AS STRING) AS U64`, `PythonRelease(session, objectHandle) AS I32` |
| Çağrı | `PythonCall(session, callableHandle, argsJson AS STRING, kwargsJson AS STRING) AS U64`, `PythonCallModule(session, moduleName, functionName, argsJson, kwargsJson) AS U64` |
| Dönüşüm | `PythonInt(session, objectHandle) AS I64`, `PythonFloat(...) AS F64`, `PythonString(...) AS STRING`, `PythonJson(...) AS STRING` |
| Süreç | `PythonShutdown() AS I32` |

**Davranış notları.** `PythonOpen`'in üç yol argümanının rolünü ayırt edin: `pythonHome` DLL keşfini yönlendirir; `venvPath` verilmişse sanal ortamın paket klasörü yola eklenir; `modulePath` `sys.path[0]`'a gider. Python yorumlayıcısı **süreç başına bir kez** başlatılır; sonraki `PythonOpen` çağrıları yalnızca yolları genişletir. `PythonShutdown`'dan sonra aynı süreçte yeniden başlatmak **mümkün değildir** — süreci kapatın. Her `Import`/`Get`/`Call` **yeni nesne handle'ı** döndürür; `PythonRelease` ile bırakırsınız. `PythonClose`, oturuma ait tüm nesneleri tek seferde bırakır — toplu temizlik yolu.

Çağrı verisi JSON'dur: `argsJson` bir **liste**, `kwargsJson` bir **nesne** olmalıdır — `"[81]"`, `"{}"` gibi. Bozuk JSON'da çağrı `0` döndürür ve `PythonError` bunu raporlar. Python istisnaları `<önek>: Tip: değer` biçiminde hata metnine yazılır.

DLL keşfi üç adımlıdır: `UXPYTHON_DLL` ortam değişkeni → `pythonHome` altındaki sürümlü DLL → süreç arama yolu. Kapasiteler: 64 oturum, 8192 nesne. Tüm tablolar kilitlidir; kütüphane çok iş parçacığından çağrılabilir.

**Örnek** (`tests/libraries/uxpython/uxpython_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxpython.uxmh"
MAIN
    DIM session AS U64
    DIM mathModule AS U64
    DIM sqrtFunction AS U64
    DIM result AS U64
    DIM numberValue AS F64
    ASSERT PythonVersion() = 100
    session = PythonOpen("", "", "tests/libraries/uxpython", 0)
    ASSERT session <> 0
    ASSERT PythonReady(session) = 1
    mathModule = PythonImport(session, "math")
    sqrtFunction = PythonGet(session, mathModule, "sqrt")
    result = PythonCall(session, sqrtFunction, "[81]", "{}")
    numberValue = PythonFloat(session, result)
    ASSERT ABS(numberValue - 9.0) < 0.0001
    ASSERT PythonRelease(session, result) = 1
    ASSERT PythonRelease(session, sqrtFunction) = 1
    ASSERT PythonRelease(session, mathModule) = 1
    ASSERT PythonClose(session) = 1
    PRINT "PASS_UXPYTHON"
END MAIN
```

## 24.2 uxjsruntime — QuickJS gömme

**Amaç.** QuickJS JavaScript motorunu süreç içine almak: bellek/yığın/zaman sınırları, uXBasic yerel sunucu enjeksiyonu (`globalThis.__uxbNative`), uXBasic'in JS çekirdek dosyalarını önyükleme, kod değerlendirme ve JSON tabanlı fonksiyon çağrısı (senkron + `await`). Motor sürümü QuickJS `2026-06-04`; `JsRuntimeApiVersion()` `110`, `JsContractVersion()` `1`.

**Sabitler (fonksiyon biçiminde):** `JsEvalScriptFlag() → 0` (klasik script), `JsEvalModuleFlag() → 1` (ES modülü), `JsEvalDrainJobsFlag() → 2` (değerlendirme sonrası iş kuyruğunu boşalt). Bayraklar toplanır.

**Fonksiyonlar (24):**

| Grup | Fonksiyonlar |
|---|---|
| Çalışma anı | `JsRuntimeCreate() AS I32`, `JsRuntimeFree(runtimeHandle)`, `JsRuntimeMemoryLimitMb(runtimeHandle, megabytes AS I32) AS I32`, `JsRuntimeStackLimitKb(runtimeHandle, kilobytes) AS I32`, `JsRuntimeTimeLimitMs(runtimeHandle, milliseconds) AS I32`, `JsRuntimeCollectGarbage(runtimeHandle) AS I32`, `JsPumpJobs(runtimeHandle, maxJobs) AS I32` |
| Bağlam | `JsContextCreate(runtimeHandle) AS I32`, `JsContextFree(contextHandle)`, `JsInstallNativeHost(contextHandle) AS I32`, `JsBootstrapUxb(contextHandle, corePath AS STRING, providerPath AS STRING) AS I32` |
| Değerlendirme | `JsEval(contextHandle, sourceText, filename, flags) AS I32`, `JsEvalFile(contextHandle, pathValue, flags) AS I32` |
| Çağrı | `JsCall(contextHandle, functionName, argumentsJson) AS I32`, `JsCallAwait(contextHandle, functionName, argumentsJson, maxJobs) AS I32` |
| Sonuç | `JsResultJson(contextHandle, resultHandle) AS STRING`, `JsResultFree(contextHandle, resultHandle) AS I32` |
| Tanı | `JsLastError(contextHandle) AS STRING`, `JsClearError(contextHandle) AS I32` |
| Bilgi | `JsRuntimeApiVersion() AS I32`, `JsContractVersion() AS I32`, `JsQuickJsVersion() AS STRING` |

**Davranış notları.** Kapasiteler: 16 çalışma anı, 64 bağlam, 1024 sonuç; çağrı başına en çok 64 argüman. `JsPumpJobs`'a `maxJobs ≤ 0` verilirse 100000 varsayılır; dönüş, çalıştırılan iş sayısıdır. **İş parçacığı yakınlığı kuralı:** her çalışma anı sahibi iş parçacığına kilitlidir; başka iş parçacığından çağrı hata üretir. `JsCallAwait`, Promise düzgün çözülmeden dış I/O bekliyorsa hatayla döner — gömülü motor dış ağ işini beklemez.

`JsBootstrapUxb`, `JsInstallNativeHost` + iki JS dosyasının değerlendirilmesiyle eşittir: uXBasic'in JS çekirdeğini (`runtime/js/common/ux_runtime_core.js`) ve QuickJS sağlayıcısını (`runtime/js/quickjs/ux_runtime_quickjs.js`) yükler. Enjekte edilen yerel sunucu `globalThis.__uxbNative = { print, println, nowMs, randomU32, hostCall(name, arg), version, apiVersion }` biçimindedir. Çağrı sonuçları JSON metnine çevrilir; `undefined`, fonksiyon ve büyük tam sayılar `$uxbType` etiketleriyle temsil edilir.

**Örnek** (`tests/libraries/uxjsruntime/uxjsruntime_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxjsruntime.uxmh"
DIM runtimeHandle AS I32
DIM contextHandle AS I32
DIM resultHandle AS I32
DIM resultJson AS STRING
runtimeHandle = JsRuntimeCreate()
ASSERT runtimeHandle > 0
ASSERT JsRuntimeMemoryLimitMb(runtimeHandle, 64) = 1
ASSERT JsRuntimeStackLimitKb(runtimeHandle, 1024) = 1
ASSERT JsRuntimeTimeLimitMs(runtimeHandle, 5000) = 1
contextHandle = JsContextCreate(runtimeHandle)
ASSERT contextHandle > 0
ASSERT JsBootstrapUxb(contextHandle, "runtime/js/common/ux_runtime_core.js", "runtime/js/quickjs/ux_runtime_quickjs.js") = 1
ASSERT JsEvalFile(contextHandle, "tests/libraries/uxjsruntime/smoke.js", JsEvalScriptFlag() + JsEvalDrainJobsFlag()) = 1
resultHandle = JsCallAwait(contextHandle, "uxbMain", "[]", 10000)
ASSERT resultHandle > 0
resultJson = JsResultJson(contextHandle, resultHandle)
PRINT resultJson
ASSERT INSTR(resultJson, "UXJSRT_GLOBALTHIS_UXB_PASS") > 0
ASSERT JsResultFree(contextHandle, resultHandle) = 1
ASSERT JsContextFree(contextHandle) = 1
ASSERT JsRuntimeFree(runtimeHandle) = 1
```

## 24.3 uxwasmrt — WebAssembly köprüsü

**Amaç.** Wasmtime tabanlı WASM çalıştırma: `.wasm` dosyalarını doğrulamak, örneklemek ve **i32 çekirdek profili** fonksiyon çağrıları sunmak. `WasmProvider()` `"wasmtime-wasm-c-api/core-i32"` döndürür; motor çalışma anında `wasmtime.dll`'den çözülür.

**Fonksiyonlar (18):**

| Grup | Fonksiyonlar |
|---|---|
| Bilgi | `WasmRuntimeApiVersion() AS I32`, `WasmProvider() AS STRING`, `WasmRuntimeAvailable() AS I32`, `WasmRuntimePath() AS STRING` |
| Yaşam | `WasmValidateFile(pathValue AS STRING) AS I32`, `WasmOpenFile(pathValue AS STRING) AS I32`, `WasmClose(sessionHandle AS I32) AS I32` |
| Çağrı | `WasmHasExport(sessionHandle, exportName AS STRING) AS I32`, `WasmCallI32_0(sessionHandle, exportName) AS I32`, `WasmCallI32_1(sessionHandle, exportName, a0 AS I32) AS I32`, `WasmCallI32_2(sessionHandle, exportName, a0, a1) AS I32`, `WasmCallI32_3(...) AS I32`, `WasmCallI32_4(...) AS I32` |
| Tanı | `WasmLastOk(sessionHandle) AS I32`, `WasmLastErrorCode(sessionHandle) AS I32`, `WasmLastError(sessionHandle) AS STRING` |

**İmza disiplini.** `WasmCallI32_N` ailesi katıdır: tüm parametreler **i32**, sonuç tam **bir i32**; aksi hâlde imza hatası (`WasmLastErrorCode`'ta raporlanır). Trap'ler (bölme sıfıra, bellek sınırı) mesajıyla raporlanır. Modül sınırı 64 MiB'dir; boş ya da büyük modül reddedilir. Tanınmayan ithalat da reddedilir; modülün `ux` adlı ithalat modülü konuşması beklenirse sunucu üç yerel fonksiyon sağlar: `host_call4` (beş i32 → i32; kimlik 1 tam sayı yazdırır, 1000 yeni satır, 3 zaman, 4 rastgele, 5 tohum, 10 ABS, 11 SQR, 12 SIN, 13 COS, 14 TAN, 15 ATAN, 16 LOG, 17 EXP), `print_i32`, `print_f64`.

`wasmtime.dll` keşfi sırayla şunlara bakar: `UXB_WASMTIME_DLL` ortam değişkeni → DLL'in kendi dizini → exe dizini → `tools\wasm\wasmtime\` → genel `LoadLibraryA`. Oturumlar sahibi iş parçacığına bağlıdır.

**Örnek** (`tests/libraries/uxwasmrt/uxwasmrt_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxwasmrt.uxmh"
DIM sessionHandle AS I32
DIM resultValue AS I32
ASSERT WasmRuntimeApiVersion() = 100
ASSERT WasmRuntimeAvailable() = 1
ASSERT WasmValidateFile("tests\\libraries\\uxwasmrt\\reference_26_07\\add.wasm") = 1
sessionHandle = WasmOpenFile("tests\\libraries\\uxwasmrt\\reference_26_07\\add.wasm")
ASSERT sessionHandle <> 0
ASSERT WasmHasExport(sessionHandle, "ADD") = 1
resultValue = WasmCallI32_2(sessionHandle, "ADD", 10, 20)
ASSERT WasmLastOk(sessionHandle) = 1
ASSERT resultValue = 30
ASSERT WasmClose(sessionHandle) = 1
```

## 24.4 Hangi motor ne zaman?

| İhtiyacınız | Motor | Ortak dil |
|---|---|---|
| Python bilimi/otomasyonu (numpy, pandas) | uxpython | JSON argümanlar, tipli dönüşümler |
| JS kodu çalıştırmak, uXBasic JS çekirdeğini barındırmak | uxjsruntime | JSON çağrı ve sonuç sözleşmesi |
| WebAssembly modülleri koşturmak | uxwasmrt | i32 çekirdek profili |

---

# Bölüm 25 — Ağ ve Veritabanı: uxhttp ve uxsqlite

## 25.1 uxhttp — libcurl tabanlı HTTP istemcisi

**Amaç.** Bir URL'ye istek göndermek, durum kodunu ve gövdeyi okumak, yanıtı diske kaydetmek. 15 fonksiyon; oturum bir `U64` handle'dır. Altta yatan katman libcurl'dür: kullanıcı ajanı `uXBasic-uxhttp/1.0`, yönlendirmeler varsayılan izlenir, sinyal kurulumu kapalıdır.

**Fonksiyonlar (15):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Open() AS U64`, `Close(h AS U64)` |
| Ayar | `SetUrl(h, url AS STRING) AS I32`, `SetMethod(h, methodName AS STRING) AS I32`, `AddHeader(h, header AS STRING) AS I32`, `SetBody(h, body AS STRING) AS I32`, `SetTimeout(h, timeoutMs AS I64) AS I32`, `FollowRedirects(h, enabled AS I32) AS I32` |
| Koşum | `Perform(h AS U64) AS I32` |
| Sonuç | `Status(h) AS I64`, `ResponseText(h) AS STRING`, `ResponseSize(h) AS U64`, `SaveResponse(h, path AS STRING) AS I32` |
| Genel | `Version() AS STRING`, `ErrorText(h) AS STRING` |

**Davranış notları.** Ayarlayıcılar `1/0` döndürür; `Perform` ise libcurl'in dönüş kodunu verir: **`0` başarı**, sıfırdan farklı `CURLcode` hatadır ve `ErrorText` metnini taşır. `SetMethod`, GET/POST/HEAD'i özel işler; diğerlerini ham istek satırına geçirir ve büyük/küçük harf duyarsızdır. `Status` son HTTP durum kodunu verir; istek henüz koşmadıysa `0`. Yanıt bellekte büyüyen tampondadır (4096'dan başlar, ikiye katlanarak büyür); `ResponseText` NUL-bitirici metin döndürür — **ikili içerik için `ResponseText` kullanmayın**, `ResponseSize` + `SaveResponse` ikilisini kullanın. `AddHeader` tam başlık satırı bekler: `"Content-Type: application/json"` gibi.

**Örnek** (`docs/uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu` içindeki başvuru örneğinden):

```basic
INCLUDE "include/modules/uxhttp.uxmh"
MAIN
    DIM h AS U64
    h = uxhttp.Open()
    uxhttp.SetUrl(h, "https://example.com/")
    uxhttp.SetMethod(h, "GET")
    uxhttp.SetTimeout(h, 10000)
    IF uxhttp.Perform(h) = 0 THEN
        PRINT uxhttp.Status(h)
        PRINT uxhttp.ResponseText(h)
    ELSE
        PRINT uxhttp.ErrorText(h)
    END IF
    uxhttp.Close(h)
END MAIN
```

POST gövdesi göndermek üç çağrı ekler: `SetMethod(h, "POST")`, `AddHeader(h, "Content-Type: application/json")`, `SetBody(h, """"+ payload + """")` örüntüsüyle hazırlanmış JSON gövde.

## 25.2 uxsqlite — SQLite bağlayıcısı

**Amaç.** SQLite veritabanı açmak, SQL koşturmak, hazırlanmış ifadeyle bağlayıp adım atmak, sütunları tipli okumak. 20 fonksiyon + 3 sabit; veritabanı ve ifade ayrı `U64` handle'lardır. Bağlantı `READWRITE|CREATE|FULLMUTEX` anlaşmasıyla açılır.

**Sabitler:** `SQLITE_OK = 0`, `SQLITE_ROW = 100`, `SQLITE_DONE = 101`.

**Fonksiyonlar (20):**

| Grup | Fonksiyonlar |
|---|---|
| Yaşam | `Open(path AS STRING) AS U64`, `OpenMemory() AS U64`, `Close(db AS U64)` |
| SQL | `Exec(db, sql AS STRING) AS I32`, `Prepare(db, sql) AS U64`, `Finalize(stmt AS U64)` |
| Bağlama | `BindI64(stmt, index1 AS I32, value AS I64) AS I32`, `BindF64(stmt, index1, value AS F64) AS I32`, `BindText(stmt, index1, value AS STRING) AS I32` |
| Adım | `Step(stmt AS U64) AS I32`, `Reset(stmt) AS I32` |
| Okuma | `ColumnCount(stmt) AS I32`, `ColumnType(stmt, column0 AS I32) AS I32`, `ColumnI64(stmt, column0) AS I64`, `ColumnF64(stmt, column0) AS F64`, `ColumnText(stmt, column0) AS STRING` |
| Bilgi | `LastInsertRowId(db) AS I64`, `Changes(db) AS I32`, `ErrorText(db) AS STRING` |

**Davranış notları.** Parametre adları sözleşme taşır ve uyulması şarttır: `index1` bağlama indeksleri **1 tabanlıdır**; `column0` sütun indeksleri **0 tabanlıdır**. `Exec`/`Step` SQLite'in dönüş kodunu verir: `SQLITE_OK` başarılı koşum, `SQLITE_ROW` okunacak satır var, `SQLITE_DONE` sonuç tükendi. Okuma örüntüsü şudur: `Prepare` → `Step` (`SQLITE_ROW` döndükçe) → `Column*` → `Step`… → `Finalize`. `Close` açık ifadeleri kapatmaz — **önce `Finalize`**, sonra `Close`; aksi hâlde kaynak sızar. `Reset`'in bir gizli davranışı vardır: bağlamaları da temizler; yeniden bağlamayı unutmayın. `Open`, `":memory:"` yoluyla bellek içi veritabanı açar; `OpenMemory` bunun kısayoludur. Hata metni veritabanı handle'ına bağlıdır; geçersiz handle'da sabit `"invalid database handle"` metni döner.

**Örnek** (`cbase_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxsqlite.uxmh"
MAIN
    DIM db AS U64
    DIM stmt AS U64
    db = uxsqlite.OpenMemory()
    ASSERT db <> 0
    ASSERT uxsqlite.Exec(db, "CREATE TABLE t(x INTEGER)") = uxsqlite.SQLITE_OK
    ASSERT uxsqlite.Exec(db, "INSERT INTO t VALUES(1),(2),(3)") = uxsqlite.SQLITE_OK
    stmt = uxsqlite.Prepare(db, "SELECT SUM(x) FROM t")
    ASSERT stmt <> 0
    ASSERT uxsqlite.Step(stmt) = uxsqlite.SQLITE_ROW
    ASSERT uxsqlite.ColumnI64(stmt, 0) = 6
    uxsqlite.Finalize(stmt)
    uxsqlite.Close(db)
END MAIN
```

Bağlama örüntüsü, kullanıcı verisini SQL'e gömmenin doğru yoludur — metin birleştirme değil:

```basic
stmt = uxsqlite.Prepare(db, "INSERT INTO urun(adi, fiyat) VALUES(?, ?)")
uxsqlite.BindText(stmt, 1, "Kalem")
uxsqlite.BindF64(stmt, 2, 12.5)
uxsqlite.Step(stmt)
uxsqlite.Finalize(stmt)
PRINT uxsqlite.Changes(db)
```

## 25.3 Veri akışı örüntüsü: HTTP → JSON → SQLite

Bu iki kütüphane, JSON kütüphanesiyle birleşince modern istemcilerin çekirdeğini kurar:

```basic
INCLUDE "include/modules/uxhttp.uxmh"
INCLUDE "include/modules/uxjson.uxmh"
INCLUDE "include/modules/uxsqlite.uxmh"
h = uxhttp.Open()
uxhttp.SetUrl(h, "https://api.ornek.com/urunler")
uxhttp.Perform(h)
doc = uxjson.Parse(uxhttp.ResponseText(h))
db = uxsqlite.Open("urunler.db")
uxsqlite.Exec(db, "CREATE TABLE IF NOT EXISTS urun(adi TEXT, fiyat REAL)")
koku = uxjson.Root(doc)
' koku üzerinden dizi öğelerini dolaş, ObjectGet ile alanları al,
' Prepare + Bind + Step ile tabloya yaz
uxjson.Free(doc)
uxsqlite.Close(db)
uxhttp.Close(h)
```

Örüntünün disiplinini not edin: üç handle açıldı, üçü de **ters sırada** kapatıldı — önce JSON, sonra veritabanı, en son HTTP oturumu.

---
# Bölüm 26 — Grafik, Oyun, Ses ve Terminal

Bu bölümün üç üyesi farklı görüntüleme katmanlarını temsil eder: `uxraylib` tam oyun penceresi ve ses; `uxsdl3` SDL3 tabanlı yedek pencere/çizim/ses çalışma anı; `uxterminal` penceresiz ANSI konsol oyun ekranı. Üçü de skaler C ABI modeliyle yazılmıştır: **yüzeyde struct tipi yoktur**; renk ya dört ayrı argümandır ya `U32`'ye paketlenmiştir; vektörler düzleştirilmiş argümanlardır ya slot/yazmaç mekanizmasına gider.

## 26.1 uxraylib — oyun penceresi, çizim ve ses

**Amaç.** raylib 5.5 ve raygui'nin uXBasic yüzeyi: pencere kurma, 2D çizim, doku/sprite, ses/müzik, klavye/fare girdisi, CPU görüntü işleme ve 3D yardımcı işlemler. Yüzey dört dosyadan kurulur: `uxraylib.bas` (175 sarmalayıcı), `uxraylib_math_core.bas` (20), `uxraylib_math.bas` (135, raymath üretimi), `uxraylib_3d_cpu.bas` (20). Toplam **350 sarmalayıcı + 10 sabit**.

**Kademeli yüzeyler.** Aynı DLL'i kullanan iki küçük yüzey de vardır: `uxraylib_s100` (tam yüzeyin ilk 100 sarmalayıcısı) ve `uxraylib_s60` (ilk 60). Demolar ve küçük programlar için hafif yüzeyler; tam oyunlar için ana yüzey.

**Pencere sabitleri (10):** `KEY_ESCAPE = 256`, `KEY_SPACE = 32`, `KEY_RIGHT = 262`, `KEY_LEFT = 263`, `KEY_DOWN = 264`, `KEY_UP = 265`, `KEY_A = 65`, `KEY_D = 68`, `KEY_S = 83`, `KEY_W = 87`.

**Renk anlaşması.** Renk iki biçimde geçilir: dört ayrı argüman (`r, g, b, a AS I32`) ya da paketli `U32` — düzen `r | g << 8 | b << 16 | a << 24`'tür. `ColorRGBA(r, g, b, a) AS U32` paketi kurar.

### 26.1.1 Çekirdek: pencere ve döngü

| Fonksiyon | İş |
|---|---|
| `InitWindow(width AS I32, height AS I32, title AS STRING)` | pencereyi kurar |
| `WindowShouldClose() AS I32` | kapatma isteği sorgusu — döngü şartı |
| `WindowReady() AS I32`, `IsWindowFullscreen/Focused/Resized/Minimized/Maximized() AS I32` | durum sorguları |
| `SetTargetFPS(fps AS I32)`, `GetFPS() AS I32`, `FrameTime() AS F64`, `GetTime() AS F64`, `WaitTime(seconds AS F64)` | kare hızı ve zaman |
| `BeginDrawing()` / `EndDrawing()` | çizim bloğunun sınırları |
| `CloseWindow()` | pencereyi kapatır |
| `ClearBackground(r, g, b, a AS I32)` | arka planı siler |
| `SetWindowTitle/SetWindowSize/SetWindowPosition`, `ToggleFullscreen()`, `SetWindowMinSize(w, h)` | pencere yönetimi |
| `GetScreenWidth/GetScreenHeight() AS I32`, `SetConfigFlags(flags AS U32)`, `TakeScreenshot(fileName)` | ekran |
| `ShowCursor/HideCursor/IsCursorHidden/EnableCursor/DisableCursor` | imleç |
| `SetRandomSeed(seed AS U32)`, `GetRandomValue(minVal, maxVal) AS I32` | rastgele |
| `AdapterVersion() AS I32`, `RaylibVersion() AS STRING`, `RayguiVersion() AS STRING` | sürümler |

Klasik oyun döngüsü şöyledir: `InitWindow` → `SetTargetFPS` → `WHILE WindowShouldClose() = 0` → girdi oku → durum güncelle → `BeginDrawing` → çiz → `EndDrawing` → `WEND` → kaynakları bırak → `CloseWindow`.

### 26.1.2 Çizim 2D, çarpışma, metin

**Şekiller (17):** `DrawPixel(x, y, r, g, b, a)`, `DrawLine(x1, y1, x2, y2, thick AS F64, renkler)`, `DrawCircle(x, y, radius AS F64, r, g, b, a)`, `DrawCircleLines`, `DrawCircleGradient(x, y, radius, color1 AS U32, color2 AS U32)`, `DrawEllipse/DrawEllipseLines`, `DrawRectangle(x, y, w, h AS F64, r, g, b, a)`, `DrawRectangleLines`, `DrawRectangleRounded`, `DrawRectangleGradientV/H`, `DrawTriangle/DrawTriangleLines`, `DrawPoly/DrawPolyLines`, `DrawRing(..., segments AS I32, rgba AS U32)`, `DrawLineBezier(..., rgba AS U32)`.

**Çarpışma (9):** `RectCollision(ax, ay, aw, ah, bx, by, bw, bh AS F64) AS I32`, `CircleCollision(ax, ay, ar, bx, by, br) AS I32`, `CollisionCircleRec`, `CollisionPointRec`, `CollisionPointCircle`, `CollisionPointTriangle` — hepsi `I32`; 1 kesişim var.

**Metin (3):** `DrawText(text AS STRING, x, y, fontSize AS I32, r, g, b, a)`, `MeasureText(text, fontSize) AS I32`, `DrawFPS(x, y)`, `SetTextLineSpacing(spacing)`.

### 26.1.3 Doku, sprite ve görüntü

**Doku (12):** `LoadTexture(path) AS I32`, `TextureValid/TextureWidth/TextureHeight(handle) AS I32`, `UnloadTexture(handle)`, `DrawTexture(handle, x, y, renkler)`, `DrawTextureEx(handle, x, y, rotation, scale, renkler)`, `DrawTextureRec(handle, srcX, srcY, srcW, srcH, x, y, rgba AS U32)`, `DrawTexturePro(handle, src..., dstX, dstY, scale, rotation, rgba)`, `TextureSetFilter/SetWrap(handle, value)`, `TextureGenMipmaps(handle)`.

**Sprite ve kamera (5):** `DrawSprite(handle AS I32, srcX, srcY, srcW, srcH, worldX, worldY, scale, rotation AS F64)` — çizimden bağımsız oyun dünyası koordinatıyla; `SetCameraScroll(x, y AS F64)`; `SpriteFrame(frame, frameCount) AS I32` — sprite sayfası karesi; `BeginMode2D(offsetX, offsetY, targetX, targetY, rotation, zoom AS F64)` / `EndMode2D()` — 2D kamera bloğu.

**RenderTexture (6):** `LoadRenderTexture(w, h) AS I32`, `RenderTextureValid(handle) AS I32`, `UnloadRenderTexture(handle)`, `BeginTextureMode(handle)` / `EndTextureMode()`, `DrawRenderTexture(handle, x, y, renkler)`.

**CPU görüntü (27).** Pencere gerekmeden çalışan görüntü işleme ailesi: `ImageGenColor(w, h, rgba) AS I32`, `ImageGenChecked(w, h, checksX, checksY, c1, c2)`, `ImageGenGradientLinear(w, h, direction, start, end)`, `ImageLoad(path) AS I32`, `ImageCopy(image) AS I32`, `ImageUnload`, `ImageValid AS I32`, `ImageWidth/ImageHeight AS I32`, `ImagePixelFormat AS I32`, `ImageGetColor(image, x, y) AS U32`, `ImageClearBackground/DPixel/Line/Circle/Rectangle`, `ImageResize/ResizeNN/Crop/FlipVertical/FlipHorizontal/RotateCW/RotateCCW/ColorInvert/ColorGrayscale/ColorContrast/ColorBrightness/ColorTint/ConvertFormat`, `ImageExport(image, path) AS I32`.

**Yazı tipi (2):** `LoadFont(path) AS I32`, `DrawFont(handle, text, x, y, size, spacing AS F64, r, g, b, a)`, `UnloadFont`.

### 26.1.4 Ses

**Kurulum (3):** `InitAudio()`, `AudioReady() AS I32`, `CloseAudio()`.

**Ses (10):** `LoadSound(path) AS I32`, `PlaySound/StopSound/PauseSound/ResumeSound(handle)`, `SoundPlaying(handle) AS I32`, `SetSoundVolume/SetSoundPitch(handle, f AS F64)`, `UnloadSound`.

**Müzik (12):** `LoadMusicStream(path) AS I32`, `PlayMusicStream/UpdateMusicStream/StopMusicStream/PauseMusicStream/ResumeMusicStream(handle)`, `MusicStreamPlaying(handle) AS I32`, `SetMusicVolume(handle, f)`, `GetMusicTimePlayed/GetMusicTimeLength(handle) AS F64`, `UnloadMusicStream`, `SetMasterVolume(volume AS F64)`.

Müzik akışının disiplini: çalarken her karede `UpdateMusicStream` çağırmak zorunludur; aksi hâlde akış durur.

### 26.1.5 Girdi, raygui, raymath

**Klavye (7):** `KeyDown/KeyPressed/KeyReleased/KeyUp(key) AS I32`, `GetKeyPressed() AS I32`, `GetCharPressed() AS I32`, `SetExitKey(key)`.

**Fare (9):** `MouseButtonPressed/Down/Released/Up(button) AS I32`, `GetMouseX/GetMouseY() AS I32`, `SetMousePosition(x, y)`, `GetMouseWheelMove() AS F64`.

**raygui (2):** `GuiButton(x, y, w, h AS F64, text) AS I32`, `GuiLabel(x, y, w, h, text)`.

**raymath (135).** C tarafındaki `raymath.h`'nin tam üretimidir; imzalar düzleştirilmiştir — vektörler ayrı bileşenler olarak geçer. Skaler yardımcılar: `Clamp`, `Lerp`, `Normalize`, `Remap`, `Wrap`, `FloatEquals`. Aileler: Vector2 (26 fonksiyon), Vector3 (36), Vector4 (19), Matrix (21), Quaternion (21). Örnek imzalar: `Vector2Length(vx AS F64, vy AS F64) AS F64`, `Vector3Distance(v1x, v1y, v1z, v2x, v2y, v2z) AS F64`, `QuaternionSlerp(q1x, q1y, q1z, q1w, q2x, q2y, q2z, q2w, amount AS F64)`, `MatrixInvert(m0..m15) AS I32`.

### 26.1.6 Sonuç yazmaçları, slotlar ve 3D çekirdek

`CALL(DLL)` çağrısı en çok on sayısal argüman taşıyabilir. Bu sınırı aşan işlemler için yüzey iki mekanizma sunar:

**Sonuç yazmaçları:** çoklu sonuç üreten işlemler sonucu numaralı yazmaçlara yazar; `ResGet(reg AS I32, component AS I32) AS F64`, `ResX()/ResY()/ResZ()/ResW() AS F64` okur. Yazmaçlar küreseldir — aynı karede ardışık çağrılarda **hemen okuyun**.

**Slotlar:** `VectorSlotSet(slotIndex AS I32, x, y, z, w AS F64)` 0..7 numaralı slotlara değer koyar; ışınlama ve çarpışma fonksiyonları girdilerini slotlardan okur.

**math_core (20):** hata: `MathLastError() AS I32` — `1` geçersiz matris handle'ı (birim matris gibi davranır), `2` havuz dolu, `3` kötü slot; `MathClearError()`; matris havuzu: `MatrixRelease(handle)`, `MatrixLiveCount() AS I32`, `MatrixCopy(h) AS I32`, `MatrixElement(h, index) AS F64`, `MatrixSetElement(h, index, value) AS I32`, `MatrixAt(h, row, col) AS F64` — satır r, sütun c → index `c * 4 + r`; çoklu sonuç: `Vector3OrthoNormalize` (yazmaç 0 ve 1), `QuaternionToAxisAngle(...)` (eksen yazmaç 0), `MatrixDecompose(h)` (0 öteleme, 1 döndürme kuaterniyonu, 2 ölçek); slot varyantları: `Vector3CubicHermiteSlots`, `Vector3BarycenterSlots`, `QuaternionCubicHermiteSplineSlots`.

**3D CPU (20):** çarpışma: `CheckCollisionSpheres(...8 F64...) AS I32`, `CheckCollisionBoxesSlots(min1, max1, min2, max2)`, `CheckCollisionBoxSphereSlots`; ışın: `RayCollisionSphere/Box/Triangle/QuadSlots(...)` → sonuç: `RayHit() AS I32`, `RayDistance() AS F64`, `RayPoint(component)`, `RayNormal(component)`; kamera: `CameraCreate(posSlot, targetSlot, upSlot, fovy AS F64, projection AS I32) AS I32` — `0` perspektif, `1` ortografik; `CameraRelease(handle)`, `CameraValid AS I32`, `CameraGet(handle, part, component) AS F64` — parçalar: `0` konum, `1` hedef, `2` yukarı, `3` fovy, `4` izdüşüm; `CameraSet(handle, part, x, y, z)`, `CameraUpdatePro(handle, moveF, moveR, moveU, yaw, pitch, roll, zoom AS F64)`, `CameraMatrix(handle) AS I32` — görünüm matrisi; dönüşüm: `WorldToScreen(handle, px, py, pz, width, height)` — yazmaç 0 piksel x,y; `ScreenToWorldRay(handle, sx, sy, width, height)` — yazmaç 0 başlangıç, 1 yön.

**Matris handle'ı kuralı:** her matris üreten fonksiyon **yeni handle** döndürür; `MatrixRelease` ile kapatmak sizin görevinizdir.

### 26.1.7 Tam oyun örneği

`examples/games/sprite_collision_game.uxb`'den (kısaltılmış):

```basic
INCLUDE "include/modules/uxraylib.uxmh"
MAIN
    DIM playerTexture AS I32
    DIM playerX AS F64
    DIM hit AS I32
    uxraylib.InitWindow(960, 540, "uXBasic Sprite Collision Game")
    uxraylib.SetTargetFPS(60)
    playerTexture = uxraylib.LoadTexture("assets/player.png")
    WHILE uxraylib.WindowShouldClose() == 0
        IF uxraylib.KeyDown(uxraylib.KEY_LEFT) THEN
            playerX = playerX - 220 * uxraylib.FrameTime()
        END IF
        hit = uxraylib.RectCollision(playerX, playerY, 64, 64, enemyX, enemyY, 64, 64)
        uxraylib.BeginDrawing()
        uxraylib.ClearBackground(20, 30, 48, 255)
        IF playerTexture <> 0 THEN
            uxraylib.DrawSprite(playerTexture, frame * 32, 0, 32, 32, playerX, playerY, 2, 0)
        END IF
        uxraylib.EndDrawing()
    WEND
    IF playerTexture <> 0 THEN uxraylib.UnloadTexture(playerTexture)
    uxraylib.CloseWindow()
END MAIN
```

## 26.2 uxsdl3 — SDL3 yedek çalışma anı

**Amaç.** raylib'in alternatifi olarak SDL3: pencere, renderer, doku, olay kuyruğu, klavye/fare/oyun kolu, ses (WAV + tone), pano, metin girişi, dosya sistemi ve sistem bilgisi. Yüzey **334 çağrılabilir + 387 sabit**; pencere/renderer/doku handle'ları `I64` (0 geçersiz), ses/oyun kolu handle'ları 1..15 aralığında havuz indeksidir. GPU API, iş parçacığı, kamera ve sensör aygıtları bilinçli olarak sarmalanmamıştır; yüzey doku girdisinde yalnız BMP okur.

**Çekirdek (6):** `AdapterVersion() AS I32` → `100`, `RuntimeVersion() AS I32` (SDL sürümü, ≥ 3000000), `Revision() AS STRING`, `Init(flags AS U32) AS I32`, `Quit()`, `LastError() AS STRING`.

**Init sabitleri:** `INIT_AUDIO = 16`, `INIT_VIDEO = 32`, `INIT_JOYSTICK = 512`, `INIT_GAMEPAD = 8192`, `INIT_EVENTS = 16384` ve diğerleri; `WasInit(flags) AS I32` sorgusu, `InitSubSystem/QuitSubSystem(flags)` ile parça parça yönetim.

**Pencere (54):** `CreateWindow(title AS STRING, w AS I32, h AS I32, flags AS U64) AS I64`, `DestroyWindow(handle)`, `SetWindowTitle/Size/Position`, `GetWindowWidth/Height(handle) AS I32`, `ShowWindow/HideWindow`, genişletilmişler: `SetWindowFullscreen`, `GetWindowFlags AS I64`, `SetWindowBordered/Resizable/AlwaysOnTop`, `Minimize/Maximize/Restore/Raise`, `Set/GetWindowOpacity`, `WindowDisplayScale AS F64`, `SetWindowIconBMP`, `FlashWindow(handle, operation)`. `WINDOW_*` sabitleri: `WINDOW_FULLSCREEN = 1`, `WINDOW_RESIZABLE = 32`, `WINDOW_HIGH_PIXEL_DENSITY = 8192`, `WINDOW_ALWAYS_ON_TOP = 65536` ve diğerleri.

**Renderer (52):** `CreateRenderer(windowHandle, name AS STRING) AS I64` — boş ad ilk uygun sürücüyü seçer; `DestroyRenderer`, `SetRenderDrawColor(handle, r, g, b, a) AS I32`, `RenderClear/RenderPresent AS I32`, `RenderFillRect/RenderRect/RenderLine/RenderPoint(handle, x, y, w, h AS F64) AS I32`; genişletilmişler: `RendererName AS STRING`, `RenderOutputSize(handle, which)`, `SetRenderViewport/Reset/Get`, `SetRenderClipRect/DisableRenderClip`, `Set/GetRenderScale`, `SetRenderLogicalPresentation/GetRenderLogicalSize/Mode` — çözünürlük bağımsız çizim; `Set/GetRenderVSync`, `RenderReadPixel(handle, x, y) AS U32`, `RenderSaveBMP(handle, path)`, `RenderDebugText(handle, x, y, text)`, `SetRenderTarget(handle, texture)`. `RenderReadPixel`, ekran görüntüsüz piksel denetimi yapar — test ve çizim doğrulamasının vazgeçilmezi.

**Doku (15):** `LoadTexture(rendererHandle, bmpPath) AS I64`, `DestroyTexture`, `GetTextureWidth/Height AS I32`, `RenderTexture(renderer, texture, x, y, w, h AS F64) AS I32`; `CreateTexture(renderer, w, h, access) AS I64`, `TextureFill(handle, rgba)`, `TextureSetPixel(handle, x, y, rgba)`, `TextureSet/GetColorMod/AlphaMod/BlendMode/ScaleMode`, `RenderTextureRotated(..., flipAndCenter)`, `RenderTextureFrame(frameW, frameH, frameIndex, ...)` — sprite sayfası karesi.

**Olay ve girdi (35):** `PumpEvents()`, `ShouldQuit() AS I32`, `ClearQuit()`, `WindowEvents() AS I32` — son pump'ın pencere olayları bit kümesi; klavye: `KeyDown/KeyPressed/KeyReleased(scancode) AS I32`, `LastKey()`, `GetScancodeName(scancode) AS STRING`; fare: `GetMouseX/Y`, `MouseButtonDown/Pressed/Released(button)`, `GetMouseWheelX/Y`, `MouseRelX/RelY AS F64`; sürükle-bırak: `DropCount/TakeDrop/PushDrop`; olay enjeksiyonu (test için): `PushQuit/PushKey/PushMouseButton/PushMouseMotion/PushMouseWheel`. `SCANCODE_*` sabit ailesi 248 üyelidir.

**Metin girişi (7):** `StartTextInput/StopTextInput`, `TextInputActive(winHandle) AS I32`, `SetTextInputArea(win, x, y, w, h, cursor)`, `TakeTextInput() AS STRING`, `PushTextInput(txt)`, `GetModState() AS I32`.

**Ses (23):** `LoadSound(wavPath AS STRING) AS I32`, `PlaySound/StopSound/PauseSound/ResumeSound(handle AS I32)`, `IsSoundPlaying/IsSoundPaused AS I32`, `CreateTone(freqHz AS I32, ms AS I32, volume AS F64) AS I32` — üretilmiş dalga; `SaveSoundWAV(handle, path)`, `Set/GetSoundLoop/Volume`, `Set/GetMasterVolume`, `SoundLengthMs/SoundRemainingMs AS I32`, `AudioDeviceCount(recording AS I32)`, `AudioDeviceName(recording, index) AS STRING`, `CurrentAudioDriver() AS STRING`.

**Joystick/Gamepad (64):** sayım/açma/kapatma/bağlantı/eksene-düğmeye-şapkaya erişim ve titreşim (`Rumble`); sanal aygıt: `AttachVirtualJoystick(axes, buttons, hats)`, `AttachVirtualGamepad()`, `DetachVirtual(instanceId)`, `SetVirtual*` — donanımsız test için. `GAMEPAD_BUTTON_*` (15) ve `GAMEPAD_AXIS_*` (6) sabitleri hazırdır.

**Pano, zaman, sistem (38+):** `SetClipboardText/GetClipboardText/HasClipboardText`; `GetTicksNS/DelayNS/DelayPreciseNS/CurrentTimeNS`, `PerfCounter/PerfFrequency`, `DatePart(ns, localTime, which) AS I32`, `DaysInMonth/DayOfYear`; `GetPlatform() AS STRING`, `SetAppMetadata(name, version, identifier) AS I32`, `GetAppMetadata(which) AS STRING`, `Set/GetHint`, ekran sorguları (`DisplayCount/Bounds/UsableBounds/Mode`), `BasePath() AS STRING`, `PrefPath(org, app) AS STRING`, `ListDirectory(path, pattern) AS I32` + `ListItem(index) AS STRING`, `CPUCount`, `SystemRAMMB`, `PowerState/PowerPercent`, `LocaleLanguage/LocaleCountry`, dokunmatik sorguları.

**Kolaylık fonksiyonları (15):** `PackRGBA(r, g, b, a) AS U32`, `UnpackR/UnpackG/UnpackB/UnpackA(rgba AS U32) AS I32`, `HasWindowFlag(handle, flag) AS I32`, `GetDisplayWidth/Height`, `GetWindowX/Y`, `GetWindowPixelWidth/Height`, `RenderOutputWidth/Height`, `SetRenderDrawColorRGBA(handle, rgba)`.

**Örnek** (`tests/libraries/uxsdl3/uxsdl3_core_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxsdl3.uxmh"
MAIN
    ASSERT uxsdl3.Init(uxsdl3.INIT_EVENTS) = 1
    ASSERT uxsdl3.WasInit(uxsdl3.INIT_GAMEPAD) = 0
    ASSERT uxsdl3.RuntimeVersion() >= 3000000
    ASSERT uxsdl3.SetAppMetadata("uXBasic SDL3 sinavi", "1.2.3", "com.uxbasic.sdl3test") = 1
    ASSERT uxsdl3.GetAppMetadata(0) = "uXBasic SDL3 sinavi"
    ASSERT uxsdl3.SetHint("SDL_UXB_TEST_HINT", "abc") = 1
    ASSERT uxsdl3.GetHint("SDL_UXB_TEST_HINT") = "abc"
    uxsdl3.ClearError()
    ASSERT uxsdl3.LastError() = ""
END MAIN
```

Render doğrulaması (`uxsdl3_render_smoke.uxb`'den):

```basic
r = uxsdl3.CreateRenderer(w, "")
uxsdl3.SetRenderDrawColor(r, 0, 255, 0, 255)
uxsdl3.RenderFillRect(r, 10, 10, 20, 20)
px = uxsdl3.RenderReadPixel(r, 10, 10)
ASSERT uxsdl3.UnpackG(px) = 255
```

## 26.3 uxterminal — ANSI konsol oyun ekranı

**Amaç.** Pencere açmadan, VT/ANSI kaçış dizileriyle konsol hücre çizimi: metin, sprite, çizgi, kutu; ekran boyutu, tuş okuma, AABB çarpışması ve dünyadan ekrana kaydırma. 17 fonksiyon; C tabanlıdır; hata metni yoktur — dönüş değerleri konuşur. Sürüm değeri `100`'dür.

**Fonksiyonlar (17):** `Version() AS I32`, `EnableAnsi() AS I32`; ekran: `Clear()`, `HideCursor()`, `ShowCursor()`, `GetWidth() AS I32`, `GetHeight() AS I32` — hata `0`; kaydırma: `SetScroll(x AS I32, y AS I32)`; çizim: `DrawText(x, y, fg, bg, text AS STRING)`, `DrawSprite(x, y, fg, bg, sprite AS STRING)` — sprite metni `\n` ile satırlara bölünür, `DrawCell(x, y, fg, bg, ch AS I32)`, `DrawHLine(x, y, length, ch, fg, bg)`, `DrawVLine(x, y, length, ch, fg, bg)`, `DrawBox(x, y, w, h, fg, bg)`; girdi: `KeyHit() AS I32`, `GetKey() AS I32`; çarpışma: `RectCollision(ax, ay, aw, ah, bx, by, bw, bh) AS I32`.

**Davranış notları.** Koordinatlar **0 tabanlı dünya koordinatıdır**; `SetScroll` ile verilen ofset düşülerek ekrana yazılır, sonuç ekranın solunda/üstünde kalırsa çizim atlanır — büyük dünyalar bu yolla gezilir. Renkler **256 renk paletiyle** gönderilir; değer 255 ile maskelenir. `DrawBox` köşeleri `+`, kenarları `-`/`|` karakteriyle çizer; `w < 2` ya da `h < 2` ise işlem yapmaz. `GetKey` özel/ok tuşlarında iki baytlık diziyi tek değere paketler: `1000 + ikinci kod`. `DrawHLine` tampon sınırı 4096'dır; uzunluk kırpar.

**Örnek** (`tests/multimedia_wrappers/sprite_terminal_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxraylib.uxmh"
INCLUDE "include/modules/uxterminal.uxmh"
PRINT "TERM_VERSION="; uxterminal.Version()
PRINT "TERM_COLLIDE="; uxterminal.RectCollision(0, 0, 8, 4, 7, 3, 2, 2)
```

## 26.4 Hangi görüntüleme katmanı hangi iş için?

| İhtiyacınız | Kütüphane | Neden |
|---|---|---|
| 2D oyun, sprite, ses, kamera | uxraylib | Tek entegre oyun katmanı; raymath ve 3D yardımcıları hazır |
| SDL3'e bağımlı pencere/renderer, logical presentation, oyun kolu | uxsdl3 | Yedek çalışma anı; 387 sabitli geniş girdi yüzeyi |
| Penceresiz konsol oyunu/CLI görselliği | uxterminal | ANSI 256 renk; kaydırmalı dünya koordinatı |
| Görüntü dosyası işleme (penceresiz) | uxraylib Image ailesi | CPU görüntü işleme pencere gerektirmez |

---

# Bölüm 27 — Nesne Kayıt Defteri, Üretilmiş Kod Desteği ve Küçük Modüller

## 27.1 uxclz — bağımsız C++ nesne kayıt defteri

**Amaç.** `uxclz.dll`, uXBasic sınıf sisteminden **bağımsız**, ikinci bir nesne sisteminin C++ çekirdeğidir: tip kayıt defteri, retain/release nesne modeli, metot tabloları, multimethod gönderimi ve JSON metadata. Kitabın net cümlesi budur: bu, uXBasic `CLASS`/vtable'ının yerine değildir — ayrı bir sistemdir; yerel DLL'lerle nesne düzeyinde konuşmak istediğinizde kullanılır.

**Sabitler:**

| Grup | Sabitler |
|---|---|
| ABI | `ABI_VERSION = 65536` — `Version() AS U32` bu değeri döndürür |
| Tip bayrakları | `TYPE_CLASS = 1`, `TYPE_INTERFACE = 2`, `TYPE_VALUE = 4`, `TYPE_ENTITY = 8`, `TYPE_COMPONENT = 16`, `TYPE_ACTOR = 32`, `TYPE_NATIVE = 64`, `TYPE_ABSTRACT = 128` |
| Değer türleri | `VALUE_NULL = 0`, `VALUE_I64 = 1`, `VALUE_U64 = 2`, `VALUE_F64 = 3`, `VALUE_PTR = 4`, `VALUE_BOOL = 5`, `VALUE_STRPTR = 6`, `VALUE_HANDLE = 7` |

**Fonksiyonlar (43):** kayıt defteri: `ResetRegistry() AS I32`, `TypeRegister(name AS STRING, baseType AS U32, flags AS U32) AS U32`, `TypeAddInterface(typeId, interfaceId) AS I32`, `TypeName(typeId) AS STRING`, `TypeIsA(typeId, expectedType) AS I32` — taban zincirinde yukarı bakar, `TypeHasInterface(typeId, interfaceId) AS I32`, `TypeMetadataJson(typeId) AS STRING`, `RegistryMetadataJson() AS STRING`; metot: `MethodRegister(typeId, methodId, name, functionPointer AS U64) AS I32`; nesne: `ObjectWrap(typeId, payload AS U64, destructorPointer AS U64) AS U64`, `ObjectRetain(handle) AS I32`, `ObjectRelease(handle) AS I32`, `ObjectIsValid(handle) AS I32`, `ObjectType(handle) AS U32`, `ObjectPayload(handle) AS U64`, `ObjectQueryInterface(handle, interfaceId) AS U64`; argüman: `ArgsNew() AS U64`, `ArgsFree/ArgsClear(argsHandle)`, `ArgsCount(argsHandle) AS U32`, `ArgsPushI64/U64/F64/Ptr/Bool/String/Handle(argsHandle, value) AS I32`; sonuç: `ResultNew() AS U64`, `ResultFree/ResultClear(resultHandle)`, `ResultKind(resultHandle) AS U32`, `ResultI64/U64/F64/Ptr/Bool/String/Handle(resultHandle)`; gönderim: `InvokeArgs(objectHandle, methodId, argsHandle, resultHandle) AS I32`, `MultimethodRegister(methodId, leftType, rightType, name, functionPointer) AS I32`, `MultimethodInvokeArgs(methodId, leftHandle, rightHandle, argsHandle, resultHandle) AS I32`.

**Sınıf cephesi.** `libsx/uxclz/uxclz_object.bas`, yerel handle'ları uXBasic sınıfı gibi kullanmak için `CLASS UxClzObject` sunar: `Attach(nativeHandle AS U64, owns AS I32)`, `NativeHandle() AS U64`, `IsValid() AS BOOLEAN`, `Retain() AS BOOLEAN`, `QueryInterface(interfaceId AS U32) AS U64`, `Close()` ve `DESTRUCTOR()` — sahip olunan handle'ı release eder. Sahipliği sınıfa devretmek, `ObjectRelease` disiplinini unutmaya en iyi panzehirdir.

**Örnek** (`tests/uxclz/uxclz_host_parity.uxb`'den, kısaltılmış):

```basic
INCLUDE "include/modules/uxclz.uxmh"
ASSERT uxclz.Version() == uxclz.ABI_VERSION
ASSERT uxclz.ResetRegistry() == 1
typeId = uxclz.TypeRegister("ParityType", 0, uxclz.TYPE_CLASS)
ASSERT typeId <> 0
ASSERT uxclz.TypeName(typeId) == "ParityType"
ASSERT uxclz.TypeIsA(typeId, typeId) == 1
argsHandle = uxclz.ArgsNew()
ASSERT uxclz.ArgsPushI64(argsHandle, 42) == 1
ASSERT uxclz.ArgsPushString(argsHandle, "uxclz") == 1
nativeResult = uxclz.ResultNew()
ASSERT uxclz.ResultKind(nativeResult) == uxclz.VALUE_NULL
uxclz.ResultFree(nativeResult)
uxclz.ArgsFree(argsHandle)
```

## 27.2 uxclazz_support — UXClazz üretilmiş kodun yardımcıları

**Amaç.** UXClazz kaynak üreticisi (`tools/uxclazz/uxclazz.py`), `CLAZZ VALUE|DATA|ENTITY|COMPONENT|ACTOR|NATIVE` bildirimlerini sıradan `CLASS/PROPERTY/METHOD/MAGIC` koduna çevirir; **üretilen kod** da paylaşılan yardımcıları `uxclazz_support.bas`'tan alır. Kütüphane saf uXBasic'tir — içinde tek bir `CALL(DLL)` bile yoktur; derleyici uzantısı gerektirmez.

**Fonksiyonlar (5):**

| Fonksiyon | Davranış |
|---|---|
| `HashCombine(seed AS U64, value AS U64) AS U64` | `(seed XOR value) * 1099511628211` |
| `HashI64(value AS I64) AS U64` | `HashString(STR(value))` |
| `HashString(value AS STRING) AS U64` | FNV-1a 64-bit: ofset `1469598103934665603`, asal `1099511628211` |
| `EscapeJson(value AS STRING) AS STRING` | `"`, `\`, `\n`, `\r`, `\t` kaçışları |
| `BoolJson(value AS BOOLEAN) AS STRING` | `"true"` / `"false"` |

Üretici sözleşmesi şöyledir: `DERIVE HASH` bildirimi, üretilen sınıfa her alan için `HashCombine` zinciri kuran bir `MAGIC HASH() AS U64` ekler — alan tipine göre `HashString` (STRING), `HashString(STR(ref))` (metne dönüşebilen) ya da `HashI64(I64(ref))` (sayısal) kullanılır. `DERIVE JSON` bildirimi, `EscapeJson(THIS.alan)` ve `BoolJson(THIS.alan)` çağrılarıyla `ToJson` üretir.

Girdi örneği (`examples/uxclazz/fish_sample.uxclz`):

```basic
CLAZZ DATA FishSample
    DERIVE EQ, HASH, CLONE, TOSTRING, JSON
    Code AS STRING
    Alive AS BOOLEAN
END CLAZZ
```

Taşınabilirlik notu — hash'ler yerel motorlara özgüdür: `HashString("abc")` yerel motorlarda `16242233503745875709` verir; JS hedefinde U64 çarpma taşması farklı sonuç üretir. Hash tabanlı eşitlik yerel hedeflerde tutarlıdır; JS/WASM hedefiyle hash değeri paylaşmayın.

## 27.3 uxscalar_module — en küçük modül örneği

`uxscalar_module`, `uxbdll` araç zinciriyle üretilen en küçük örnek modüldür; derleme/dağıtım hattının ABI duman testi olarak yaşar. Üç fonksiyonu vardır ve dosyanın üstünde "elle düzenleme yapılmayacak" üretici mührü durur:

```basic
FUNCTION uxscalar_init() AS I32
FUNCTION uxscalar_add(leftValue AS I32, rightValue AS I32) AS I32
FUNCTION uxscalar_shutdown() AS I32
```

**Örnek** (`examples/uxbdll/uxscalar_module_smoke.uxb`'den):

```basic
INCLUDE "include/modules/uxscalar_module.uxmh"
MAIN
    ASSERT uxscalar_module.uxscalar_init() == 1
    ASSERT uxscalar_module.uxscalar_add(10, 32) == 42
    ASSERT uxscalar_module.uxscalar_shutdown() == 1
    PRINT "UXSCALAR_MODULE_SMOKE_PASS"
END MAIN
```

---

# Bölüm 28 — Kendi Kütüphanenizi Yazın

Bu bölüm kitabın laboratuvarıdır: şimdiye kadar tükettiğiniz kütüphane dünyasının **üretim** tarafına geçiyoruz. Üç yol vardır ve hepsi 14. bölümde öğrendiğiniz kurallara dayanır.

## 28.1 Yol 1: Saf uXBasic yüzeyi

Bir fonksiyon kümesi sadece uXBasic kodunu çağırıyorsa, hiç DLL'e gerek yoktur: `NAMESPACE` bloğu ve sıradan `FUNCTION`'lar yeter. `uxclazz_support` (27.2) bu yolun resmî örneğidir — beş fonksiyonlu, sıfır bağımlılıklı, dört motorda çalışan bir kütüphane. Paylaşılan yardımcılarınızı, algoritmalarınızı, biçim dönüşümlerinizi bu yolla dağıtın; `include/modules/` altına bir `uxmh` yönlendirici yazmanız, kütüphanenizin kullanıcı için tek satırlık kapısı olur.

## 28.2 Yol 2: C DLL + CALL(DLL) yüzeyi

Bu kitaptaki kütüphanelerin çoğu bu yoldadır ve kalıp üç dosyalıktır:

1. **C gerçeklemesi.** `runtime_ext/uxbenim/uxbenim.c`. Ortak başlık `runtime_ext/cbase_common/uxb_cbase.h` temel türleri tanımlar: `uxb_handle = uint64_t`, `uxb_i32/u32/i64/u64/f64` ve `UXB_EXPORT` makrosu (`__declspec(dllexport)`), `UXB_CALL = __cdecl`, `UXB_THREAD_LOCAL`. C kuralları: handle'lar `uint64_t`; `uxb_ptr_to_handle`/`uxb_handle_to_ptr` düz dönüşümdür; sıfır handle geçersizdir; hata için thread-local tampon + `uxbenim_error()` fonksiyonu.
2. **FreeBASIC yüzeyi.** `libsx/uxbenim/uxbenim.bas`: `NAMESPACE uxbenim` + `CONST DLL_NAME = "uxbenim.dll"` + her C sembolü için `CALL(DLL, DLL_NAME, "uxbenim_adi", dönüşTipi, CDECL, "imza", ...)` sarmalayıcısı.
3. **Modül başlığı.** `include/modules/uxbenim.uxmh`: `INCLUDE "libsx/uxbenim/uxbenim.bas"`.

FreeBASIC tabanlı gerçekleme de geçerlidir: `runtime_ext/` altındaki `.bas` gerçeklemeleri `runtime_ext/fb_common/uxb_fb_common.bi` yardımcılarını kullanır — `uxb_bool(v)` (mantıksal düzeltme), `uxfb_runtime_ready()` (hazırlık denetimi, `1` döndürür), `uxb_ptr_to_handle/uxb_handle_to_ptr`, `uxb_copy_z` (NUL-bitirici kopya), `uxb_safe_error_text(code)` (sistem hata kodunu metne çevirir), `uxb_parent_dir/uxb_ensure_parent` (üst klasör garantisi). `uxconfig`, `uxfs`, `uxpath`, `uxprocess`, `uxsystem`, `uxdatetime`, `uxlog`, `uxuuid` ailesi bu yolla yazılmıştır; kendi kütüphanenizi bu sekiz örneğin kalıbıyla kurarsınız.

**İsim disiplini.** C sembol adı `uxbenim_is` örüntüsündedir; BASIC yüzeyindeki ad `uxbenim.Is` ad alanı çağrısıdır. Sürüm fonksiyonunu (14.6) unutmayın: metin döndürüyorsanız `"1.0.0"`, ABI numarası taşıyorsanız sayısal değer kullanın; kitaptaki kütüphanelerin ikisini de gördünüz.

**Sahiplik sözleşmesini yazın.** 28.2'li kütüphanelerin en sık hatası, 14.4'teki iki deseni karıştırmaktır. Fonksiyonunuzu yazarken şu üç soruya şimdiden yanıt verin ve başlık yorumuna yazın: sonuç belleğini kim açıyor? kim kapatıyor? geçersiz handle'da ne dönüyor?

## 28.3 Yol 3: uxbdll ile otomatik yüzey

`uxbdll`, C modülünüzden yüzey dosyasını otomatik üreten araçtır: modül bildiriminizi (`uxbenim.uxdll.json`) alır, `libsx/` altına `NAMESPACE` sarmalayıcılarını yazar — `uxscalar_module` bu hattın çıktısıdır ve 27.3'te birebir görüldü. Yüzey dosyalarında `"Auto-generated by uxbdll"` mührü gördüğünüzde dosyayı elle düzenlemeyin; bildirimi güncelleyip yeniden üretin. C imzalarınızda şu ad kuralını benimseyin: `uxbenim_add(left_value AS i32, right_value AS i32)` → yüzeyde `uxbenim_add(leftValue AS I32, rightValue AS I32)` — alt çizgili C, camelCase BASIC.

## 28.4 Bitmiş kütüphaneyi nasıl sınarsınız?

Kitap boyunca örneklerin kaynağı olan test ağacı, sizin de sınav yoldaşınızdır:

1. **Duman testi.** `tests/libraries/uxbenim/uxbenim_smoke.uxb`: her fonksiyonu `ASSERT` ile çağıran, `PRINT "PASS_UXBENIM"` ile biten en kısa program.
2. **Yüzey testi.** `tests/library_surface_gaps/` örüntüsündeki dosya: tüm yüzeyin derleme-zamanı kapsanışı — fonksiyon eksik kalırsa derleme şikâyet eder.
3. **Negatif test.** Geçersiz handle, sınır dışı indeks, bozuk girdi: kütüphanenizin nötr değerlerle döndüğünü kanıtlayın.
4. **Günlük kaydı.** Geliştirme boyunca `uxlog` açık olsun; kütüphane davranışı günlükte yazıldığında hata avı dakikalar sürer, saatler değil.

Kütüphaneniz bu dört sınavdan geçtiğinde, bu kitabın 15-27. bölümlerinde anlatılan modüllerin yanına layık bir komşu olmuştur: aynı handle disipliniyle, aynı hata üslubuyla, aynı `INCLUDE` kapısıyla. Ve uXBasic'in asıl sözü tamamlanmış olur: küçük bir çekirdek, sınırsız bir çevre — ve çevreyi büyüten, dilin kendisi gibi davranan sizsiniz.

---
