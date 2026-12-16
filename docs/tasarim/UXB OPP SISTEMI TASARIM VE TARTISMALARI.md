Eklenen belgelere ve alınan kararlara uygun olarak, **uXBasic Nesne Yönelimli Programlama (OOP)** sisteminin tüm komutları, adları, işlevleri ve kod örnekleriyle detaylı tasarımı aşağıda sunulmuştur.

---

# uXBasic OOP Sistemi Tasarım Belgesi

## 1. Temel Yapı ve Nesne Tanımlama

### Komutlar ve İşlevleri

* **`CLASS ... END CLASS`**: Yeni bir sınıf (nesne şablonu) tanımlar.


* **`DIM ad AS Sınıf = NEW Sınıf(...)`**: Bellekte yeni bir nesne örneği (instance) oluşturur ve kurucusunu çağırır.


* **`DELETE nesne`**: Nesneyi bellekten siler, yıkıcısını çalıştırır ve nesne değişkenini otomatik olarak `NOTHING` / `NULL` yapar.


* **`NULL` / `NOTHING**`: Başlatılmamış veya silinmiş nesne referansını temsil eder.



### Kod Örneği

```basic
CLASS Nokta
    PUBLIC
    DIM x AS I32
    DIM y AS I32

    CONSTRUCTOR(ax AS I32, ay AS I32)
        x = ax
        y = ay
    END CONSTRUCTOR

    DESTRUCTOR()
        PRINT "Nokta temizlendi"
    END DESTRUCTOR
END CLASS

' Nesne oluşturma
DIM p AS Nokta = NEW Nokta(10, 20)
PRINT p.x

' Nesne silme (p otomatik olarak NOTHING olur)
DELETE p

IF p = NOTHING THEN
    PRINT "Referans bosaltildi"
END IF

```

---

## 2. Erişim Belirteçleri ve Kapsülleme

### Komutlar ve İşlevleri

* **`PUBLIC`**: Kendinden sonra gelen alan ve metotların dışarıdan erişilebilir olmasını sağlar.


* **`PRIVATE`**: Kendinden sonra gelen alan ve metotların yalnızca ilgili sınıf içinden kullanılabilmesini sağlar (Sınıf dışı erişim derleme hatası verir).


* **`PROTECTED`**: Yalnızca tanımlandığı sınıf ve o sınıftan türeyen alt sınıflar içinden erişilebilir.



### Kod Örneği

```basic
CLASS BankaHesabi
    PRIVATE
    DIM bakiye AS F64

    PUBLIC
    CONSTRUCTOR(ilkBakiye AS F64)
        bakiye = ilkBakiye
    END CONSTRUCTOR

    METHOD ParaYatira(miktar AS F64)
        IF miktar > 0 THEN
            bakiye = bakiye + miktar
        END IF
    END METHOD

    METHOD BakiyeOku() AS F64
        RETURN bakiye
    END METHOD
END CLASS

DIM hesap AS BankaHesabi = NEW BankaHesabi(100.0)
hesap.ParaYatira(50.0)
PRINT hesap.BakiyeOku()
DELETE hesap

```

---

## 3. Metotlar, Alıcı Sözlükleri ve Özellikler (Property)

### Komutlar ve İşlevleri

* **`METHOD ... END METHOD`**: Sınıfın fonksiyon/yordam üyesini tanımlar.


* **`THIS`**: Metodu çalıştıran sınıfın statik/doğrudan alan ve metotlarına erişim sağlar.


* **`ME`**: Çok biçimli (polimorfik) olarak nesnenin kendisini temsil eder (türetilmiş sınıftaki ezilmiş metodun çalışmasını garantiler).


* **`PROPERTY`**: Alan gibi okunan ve yazılan kapsüllenmiş özellikler tanımlar.


* *Kısa biçim*: `PROPERTY Ad AS Tip GET SET`

* *Blok biçim*: `PROPERTY Ad AS Tip GET ... END GET SET(v) ... END SET`




### Kod Örneği

```basic
CLASS Ogrenci
    PRIVATE
    DIM _not AS I32

    PUBLIC
    CONSTRUCTOR(n AS I32)
        THIS._not = n
    END CONSTRUCTOR

    ' Blok biçimli PROPERTY
    PROPERTY Puan AS I32
        GET
            RETURN _not
        END GET
        SET(yeniNot AS I32)
            IF yeniNot >= 0 ANDALSO yeniNot <= 100 THEN
                _not = yeniNot
            END IF
        END SET
    END PROPERTY
END CLASS

DIM o AS Ogrenci = NEW Ogrenci(80)
o.Puan = 95
PRINT o.Puan
DELETE o

```

---

## 4. Kalıtım, Polimorfizm ve Arayüzler (Seçenek C1 - Mixin Destekli)

### Komutlar ve İşlevleri

* **`EXTENDS`**: Tek bir taban sınıftan türetme yapar (`CLASS Alt EXTENDS Taban`).


* **`MIXIN`**: Durumsuz yetenek kutularını sınıfa ekler (`CLASS Alt EXTENDS Taban MIXIN Yazar, Siler`).


* **`VIRTUAL`**: Alt sınıflar tarafından yeniden yazılabilecek (ezilebilecek) metotları belirtir.


* **`OVERRIDE`**: Taban sınıftaki `VIRTUAL` metodu ezen alt sınıf metodunu belirtir.


* **`SUPER`**: Taban sınıfın metotlarını veya kurucusunu çağırır (`SUPER.Metot()`).


* **`INTERFACE ... END INTERFACE`**: Sınıfların uymak zorunda olduğu sözleşmeleri tanımlar.


* **`IMPLEMENTS`**: Bir sınıfın bir veya birden fazla arayüzü uygulamasını sağlar.



### Kod Örneği

```basic
' Arayüz
INTERFACE IYazdirilabilir
    METHOD Yazdir()
END INTERFACE

' Taban Sınıf
CLASS Sekil
    PUBLIC
    VIRTUAL METHOD AlanHesapla() AS F64
        RETURN 0.0
    END METHOD
END CLASS

' Türetilmiş Sınıf ve Arayüz Uygulaması
CLASS Kare EXTENDS Sekil IMPLEMENTS IYazdirilabilir
    PRIVATE
    DIM kenar AS F64

    PUBLIC
    CONSTRUCTOR(k AS F64)
        kenar = k
    END CONSTRUCTOR

    OVERRIDE METHOD AlanHesapla() AS F64
        RETURN kenar * kenar
    END METHOD

    METHOD Yazdir()
        PRINT "Kare Alani: "; THIS.AlanHesapla()
    END METHOD
END CLASS

DIM k AS Kare = NEW Kare(5.0)
k.Yazdir()
DELETE k

```

---

## 5. Sihirli Metotlar (MAGIC Operator Loading)

### Komutlar ve İşlevleri

Sınıfların matematiksel ve mantıksal operatörlerle doğrudan çalışabilmesini ve metinsel temsilini sağlar.

* **`MAGIC ADD(o)`**, **`MAGIC SUB(o)`**, **`MAGIC MUL(o)`**, **`MAGIC DIV(o)`**: `+`, `-`, `*`, `/` operatörlerini yükler.


* **`MAGIC EQ(o)`**, **`MAGIC NE(o)`**, **`MAGIC LT(o)`**, **`MAGIC GT(o)`**: Karşılaştırma operatörlerini (`=`, `<>`, `<`, `>`) yükler.


* **`MAGIC TOSTRING()`**: Nesne `STR(nesne)` ile metne dönüştürüldüğünde tetiklenir.



### Kod Örneği

```basic
CLASS Vektor2D
    PUBLIC
    DIM x AS F64
    DIM y AS F64

    CONSTRUCTOR(ax AS F64, ay AS F64)
        x = ax
        y = ay
    END CONSTRUCTOR

    ' + Operatörü yükleme
    MAGIC ADD(diger AS Vektor2D) AS Vektor2D
        RETURN NEW Vektor2D(THIS.x + diger.x, THIS.y + diger.y)
    END MAGIC

    ' Metin dönüşümü
    MAGIC TOSTRING() AS STRING
        RETURN "(" + STR(THIS.x) + ", " + STR(THIS.y) + ")"
    END MAGIC
END CLASS

DIM v1 AS Vektor2D = NEW Vektor2D(2.0, 3.0)
DIM v2 AS Vektor2D = NEW Vektor2D(4.0, 1.0)
DIM v3 AS Vektor2D = v1 + v2

PRINT STR(v3) ' Çıktı: (6.0, 4.0)

DELETE v1
DELETE v2
DELETE v3

```
uXBasic'te **Çoklu Kalıtım (Multiple Inheritance)**, **Karışım (Mixin/Trait)** ve **Çoklu Miras Altında Çok Biçimlilik (Polymorphism)** tam olarak desteklendiğinde, dilin söz dizimi, bellek modeli ve yürütme motorlarındaki davranış şöyle olacaktır:

---

## 1. Çoklu Kalıtım (Multiple Inheritance: `EXTENDS A, B`)

Birden fazla somut/soyut sınıftan aynı anda veri (alan) ve davranış (metot) devralınmasını sağlar.

```basic
CLASS KaraAraci
    PUBLIC
    DIM tekerSayisi AS I32
    CONSTRUCTOR(t AS I32)
        tekerSayisi = t
    END CONSTRUCTOR
    VIRTUAL METHOD Sür()
        PRINT "Karada gidiyor..."
    END METHOD
END CLASS

CLASS SuAraci
    PUBLIC
    DIM pervaneSayisi AS I32
    CONSTRUCTOR(p AS I32)
        pervaneSayisi = p
    END CONSTRUCTOR
    VIRTUAL METHOD Yüz()
        PRINT "Suda yüzüyor..."
    END METHOD
END CLASS

' Çoklu Kalıtım: Hem KaraAraci hem SuAraci
CLASS AmfibiArac EXTENDS KaraAraci, SuAraci
    PUBLIC
    CONSTRUCTOR(t AS I32, p AS I32)
        SUPER[KaraAraci](t)   ' Belirli taban sınıfın kurucusu
        SUPER[SuAraci](p)
    END CONSTRUCTOR

    OVERRIDE METHOD Sür()
        PRINT "Amfibi mod: Karada ilerleniyor."
    END METHOD
END CLASS

```

### Elmas Sorunu (Diamond Problem) Çözümü

Eğer `KaraAraci` ve `SuAraci` sınıflarının ikisi de ortak bir `Arac` taban sınıfından türiyorsa:

1. **Sanal Taban Kalıtımı (Virtual Base / Single Storage):** `Arac` sınıfının alanları (`hiz`, `id`) `AmfibiArac` içinde yalnızca **bir kez** yer kaplar.
2. **Çakışan Metot Çözümü:** İki tabanda aynı isimli metot varsa (`Sür()`), türetilmiş sınıf bunu açıkça `OVERRIDE` etmek zorundadır; aksi takdirde derleyici `ambiguous member resolution` hatası verir.

---

## 2. Karışımlar (Mixins / Traits: `MIXIN`)

Kod tekrarını önleyen, sınıflara **esnek yetenekler katan** yapılardır. uXBasic tasarımında iki aşamada çalışır:

### A) Durumsuz Karışım (Stateless Mixin)

İçinde `DIM` alanı barındırmayan, yalnızca metot gövdeleri veren yetenek kutularıdır.

```basic
MIXIN Yazdirilabilir
    METHOD Yazdir()
        PRINT "Nesne metin temsili: "; ME.TOSTRING()
    END METHOD
END MIXIN

MIXIN Kaydedilebilir
    METHOD Kaydet(dosyaYolu AS STRING)
        PRINT "Dosyaya yazildi: "; dosyaYolu
    END METHOD
END MIXIN

' Tek taban sınıf + İstendiği kadar Mixin
CLASS Rapor EXTENDS Belge MIXIN Yazdirilabilir, Kaydedilebilir
    PUBLIC
    ' Yazdir() ve Kaydet() metotları otomatik olarak kazanılır
END CLASS

```

### B) Durum Taşıyan Karışım (Stateful Mixin)

Genişletilmiş aşamada, karışımlar kendi yerel `DIM` alanlarını da taşıyabilir.

```basic
MIXIN Sayacli
    PRIVATE
    DIM _kullanimSayisi AS I32 = 0

    PUBLIC
    METHOD SayacArttir()
        _kullanimSayisi = _kullanimSayisi + 1
    END METHOD

    METHOD KullanimSayisiOku() AS I32
        RETURN _kullanimSayisi
    END METHOD
END MIXIN

```

---

## 3. Çoklu Miras Altında Çok Biçimlilik (Polymorphism)

Çoklu kalıtım ve karışımlar aktif olduğunda polimorfizm **üç farklı görünüm üzerinden** kesintisiz çalışır:

### 1. Taban Tip Değişkeni ile Çok Biçimli Çağrı

Türetilmiş nesne, devraldığı **herhangi bir taban sınıfın değişkenine** atanabilir. Sanal tablo (vtable) off-set kaydırması ile doğru metot tetiklenir.

```basic
DIM a AS AmfibiArac = NEW AmfibiArac(4, 2)

' 1. KaraAraci görünümü
DIM k AS KaraAraci = a
k.Sür()    ' "Amfibi mod: Karada ilerleniyor." çalışır (Polimorfik)

' 2. SuAraci görünümü
DIM s AS SuAraci = a
s.Yüz()    ' "Suda yüzüyor..." çalışır

DELETE a

```

### 2. Mixin Tip Değişkeni ile Çağrı

Nesne, uyguladığı `MIXIN` tipiyle de tutulabilir:

```basic
DIM r AS Rapor = NEW Rapor()
DIM y AS Yazdirilabilir = r  ' Mixin arabirimi üzerinden tutma

y.Yazdir()                   ' Rapor'un Yazdir metodu çalışır

```

### 3. `THIS` vs `ME` Sözlük Ayrımı (Dinamik Dağıtım)

Çoklu miras altında belirsizliği önlemek için alıcı anahtar sözcükleri kesin kurallara bağlanır:

* **`THIS`**: Metodun yazıldığı **statik sınıfın** uygulamasını doğrudan çağırır (sanal yuvayı yeniden dağıtmaz, en hızlıdır).
* **`ME`**: Çok biçimli olarak **en alt türetilmiş gerçek nesne türüne** bakar ve en güncel `OVERRIDE` edilmiş metodu çağırır.
* **`SUPER[TabanSinis]`**: Çoklu kalıtımda hangi taban sınıfın metodunun kastedildiğini net olarak belirtir.

```basic
CLASS TabanA
    VIRTUAL METHOD Test()
        PRINT "TabanA"
    END METHOD
END CLASS

CLASS TabanB
    VIRTUAL METHOD Test()
        PRINT "TabanB"
    END METHOD
END CLASS

CLASS Torun EXTENDS TabanA, TabanB
    OVERRIDE METHOD Test()
        SUPER[TabanA].Test()  ' TabanA'nın Test'ini çalıştırır
        SUPER[TabanB].Test()  ' TabanB'nin Test'ini çalıştırır
        PRINT "Torun"
    END METHOD
END CLASS

```

---

## 4. Motorlar Düzeyinde Arka Plan (Derleyici Mühendisliği)

| Motor | Çoklu Kalıtım Hizalaması (Offset/Vtable) |
| --- | --- |
| **Native x64 (NASM)** | Nesne içinde her ek taban sınıf için ayrı bir vtable göstericisi (`vptr`) ve `this` kaydırma (thunk) kodları üretilir. |
| **MIR Yorumlayıcı** | MIR seviyesinde nesne hücreleri `baseOffsets` haritası üzerinden adreslenir, dinamik çağrıda yuva indeksi çözümlenir. |
| **AST Yorumlayıcı** | Düz sembol tablosunda üye isimleri `Sınıf.Üye` biçiminde nitelenerek tam erişim sağlanır. |
| **JS / WASM** | JS nesne prototiplerinde delegasyon zincirleri kurulur; WASM tarafında ise doğrusal bellekte blok birleştirme ve `call_indirect` indeks tabloları kullanılır. |


Doğru biliyorsunuz; **JS (JavaScript)** ve özellikle **WAT/WASM (WebAssembly)** hedeflerinde geleneksel/karmaşık C++ tarzı nesne yönelimli programlama (OOP) desteği, yerel makine kodlarına (x64) kıyasla oldukça kısıtlıdır veya farklı sınırlamalara sahiptir.

Ancak uXBasic derleyicinizin **6 farklı yürütme motorunun tümünde (AST, MIR, Native x64, AST-x64, JS, WASM)** birebir aynı OOP davranışını (parite) vermesi mümkündür. Bunun yolu, yüksek seviyeli OOP kavramlarını derleyicinin **orta aşamasında (Lowering / IR)** temel veri yapılarına ve fonksiyon çağrılarına indirgemektir.

Aşağıda JS/WAT tarafındaki kısıtlamaların nedenleri ve derleyici mimarisi düzeyinde **tüm motorlarda bu desteğin nasıl sağlanabileceği** detaylandırılmıştır:

---

### 1. JS ve WAT/WASM'daki Sınırlamaların Nedenleri

* **WASM (WebAssembly) Kısıtları:**
* WASM doğası gereği doğrusal bir bellek (Linear Memory - düz bir bayt dizisi) modeline sahiptir.
* Sanal metot tabloları (vtable), bellek hizalamaları (alignment), nesne kalıtım offset'leri ve çoklu kalıtımdaki "Elmas Sorunu" için yerel bir makine desteği yoktur.
* WASM sınıfları veya metot ezmeyi (override) doğrudan bilmez; yalnızca sayısal tipleri (`i32`, `i64`, `f32`, `f64`) ve `call_indirect` (dolaylı fonksiyon çağrısı) mekanizmasını tanır.


* **JS (JavaScript) Kısıtları:**
* JS prototip tabanlı bir dildir (`prototype`).
* Derleyicinizin ürettiği bellekteki ham Class yapısı JS nesnelerine birebir haritalandığında `this` bağlamı (context) kayıpları, performans düşüşü ve bellek sızıntıları oluşur.
* Çoklu kalıtım JS'te prototip zincirinde (`__proto__`) varsayılan olarak desteklenmez (JS sınıfı yalnızca tek bir sınıftan `extends` edebilir).



---

### 2. Tüm Motorlarda (JS ve WASM Dahil) OOP Desteği Nasıl Sağlanır?

Derleyicinizde tüm motorlara OOP desteği sunmanın anahtarı, **OOP kodunu alt seviye çıktılara (JS/WAT) göndermeden önce MIR (Medium-Level IR) aşamasında Düz C / Procedural yapıya indirgemektir (Lowering / Canonicalization).**

Aşağıdaki teknik adımlarla alt motorların karmaşık OOP kurallarını bilmesine gerek kalmaz:

#### A. Nesnelerin Bellek Düzeninin Düzleştirilmesi (Struct Flattening)

Çoklu kalıtım (`EXTENDS A, B`) veya tekli kalıtım fark etmeksizin, bir sınıf örneği derleyici tarafından düz bir bayt bloğuna veya indekslenmiş bir alanlar dizisine indirgenir:

* **Tüm motorlarda (WASM dahil):** `NEW Sinif()` ifadesi arka planda `MALLOC(SIZEOF_SINIF)` işlemine dönüşür.
* Nesne değişkeni, yalnızca bellekteki başlangıç adresini tutan bir **`i32` / `PTR` işaretçisine** indirgenir.
* Çoklu kalıtımda `A` ve `B` sınıflarının alanları art arda bellek bloğuna dizilir.

#### B. Sanal Metot Tablosu (vtable) ve `call_indirect` (WASM için)

Metot çağırma ve polimorfizm (`VIRTUAL` / `OVERRIDE`) derleme zamanında iki şekilde çözülür:

1. **WASM Tarafında (`call_indirect`):**
* Her nesne bloğunun ilk 4 baytına (`offset 0`) sanal metot tablosunun indeksi (`vptr`) yazılır.
* WASM kod üreticisi `nesne.SanalMetot()` gördüğünde, önce `vptr`'yi okur, ardından WASM'ın `call_indirect` komutunu kullanarak ilgili fonksiyon tablosundan (`Table`) doğru fonksiyonu çağırır.


2. **JS Tarafında (Fonksiyon İndeks Tablosu):**
* JS çıktısı üretilirken sınıflar JS `class` yapısına çevrilmek yerine, metotlar düz global fonksiyonlara dönüştürülür: `function Sinif_Metot(this_ptr, arg1)`.
* JS nesnesi düz bir dizi (`Array`) veya `TypedArray` olarak tutulur.



#### C. `THIS` / `ME` Alıcılarının Açık Parametreye Çevrilmesi (Explicit `this` Passing)

Tüm `METHOD` tanımları alt seviyede ilk argümanı `THIS` adresi olan sıradan yordamlara (SUB/FUNCTION) dönüştürülür:

* **uXBasic Kodu:**
```basic
METHOD BakiyeYatira(miktar AS F64)
    THIS.bakiye = THIS.bakiye + miktar
END METHOD

```


* **İndirgenmiş (Lowered / WASM & JS için Ortak) Hali:**
```basic
SUB BakiyeYatira_Lowered(THIS_PTR AS PTR, miktar AS F64)
    POKEF64(THIS_PTR + OFFSET_BAKIYE, PEEKF64(THIS_PTR + OFFSET_BAKIYE) + miktar)
END SUB

```



Bu dönüştürme sayesinde JS ve WASM motorlarının karmaşık nesne/prototip kurallarını bilmesine gerek kalmaz; yalnızca bellek okuma/yazma (`PEEK`/`POKE`) ve düz fonksiyon çağırma yeteneği yeterli olur.

#### D. Çoklu Kalıtımda Offset Kaydırma (Thunk Pointers)

Çoklu kalıtımda (`AmfibiArac EXTENDS KaraAraci, SuAraci`) nesne `SuAraci` tipindeki bir değişkene atandığında (`DIM s AS SuAraci = amfibiNesnesi`):

* Derleyici, `s` işaretçisine `KaraAraci`'nın bellek boyutu kadar bir offset ekler (`s = amfibiNesnesi + SIZEOF_KARA_ARACI`).
* Böylece JS ve WASM motorlarında `SuAraci` metotları çalışırken bellek erişimleri tamamen doğru alanlara denk gelir.

---

### Özet Mimari Yol Haritası

| OOP Özelliği | x64 Native Çıktısı | JS Çıktı Stratejisi | WAT / WASM Çıktı Stratejisi |
| --- | --- | --- | --- |
| **Nesne Yapısı** | C++ Struct / Malloc | Düz JS Dizi/Object Buffer | Doğrusal Bellek (`i32` Malloc adresi) |
| **Metot Çağrısı** | Doğrudan Assembly Call | Düz JS Fonksiyonu (`func(this, args)`) | `call` (Statik metotlar) |
| **Sanal Metot (`VIRTUAL`)** | Function Pointer / Vtable | JS Fonksiyon Dizi Indeksi | `call_indirect` (WASM Table) |
| **Kalıtım / Offset** | Assembly Displacement | Manuel Index Offset Hesabı | `i32.add` ile Offset Kaydırma |
| **Yıkıcı (`DELETE`)** | Free / Native Dtor | JS Garbage Collector / Manual Free | `free(this_ptr)` ve Manuel Temizlik |

**Sonuç:** JS ve WAT/WASM'ın kısıtlamalarını aşmanın yolu, OOP mantığını **Front-End / MIR (Orta Katman)** seviyesinde çözüp alt seviye kod üreteçlerine (Codegen) yalnızca **"Bellek Adresi + Düz Fonksiyon Çağrısı"** olarak indirmektir. Bu yaklaşımla uXBasic'in tüm yürütme motorlarında %100 OOP uyumu ve parite sağlanabilir.

uXBasic'in mevcut OOP ve bellek mimarisi (6 motorlu parite, MIR tabanlı indirme, `MemoryRef` izlemesi, `THIS`/`ME`/`SUPER` ayrımı) incelendiğinde; hem endüstri standartlarında **eksik kalan/olmazsa olmaz** nitelikteki bileşenler hem de dili öne çıkaracak **çığır açıcı, deneysel ama pratik** özellikler şu şekilde kurgulanabilir:

---

### 1. Standart OOP Açısından "Eksik Kalan / Olsa Çok İyi Olur" Dediğimiz Özellikler

Günümüz modern dillerinde (C#, C++, Rust, Swift) bulunan ve uXBasic'in 6 motorlu yapısını güçlendirecek eksik yapısal katmanlar şunlardır:

#### A. Tür Jenerikleri ve Tür Kısıtlamaları (Generics & Type Constraints)

* **Neden Eksik?** `LIST`, `DICT` veya özel sınıflar bugün `OBJECT` (veya `TYPE_OBJECT`) üzerinden tip dönüşümüne zorlanmaktadır. Her okumada `CINT()`, `CDBL()` veya `FOR EACH` değişkeniyle döküm yapmak tür güvenliğini (type safety) zayıflatır.


* **Nasıl Olmalı?**
```basic
CLASS Depo<T>
    PRIVATE
    DIM elemanlar AS LIST OF T
    PUBLIC
    METHOD Ekle(oge AS T)
        LISTADD(elemanlar, oge)
    END METHOD
END CLASS

' Kullanım
DIM d AS Depo<Nokta> = NEW Depo<Nokta>()

```


* **Motor Paritesi (JS/WASM/x64):** Derleme zamanında *Monomorphization* (her somut tür için özel kod üretme) yöntemiyle indirgenir (Lowering). Böylece WASM ve Native x64 seviyesinde sıfır maliyetli (zero-cost) tür güvenliği sağlanır.

#### B. Desen Eşleme ve Model Eşleştirme (Pattern Matching)

* **Neden Eksik?** `SELECT CASE` yapısı yalnızca tamsayı/metin sabitlerini kontrol edebilmektedir. Nesne türlerini, durumları ve iç içe geçmiş yapıları sorgulamak için uzun `IF / ELSEIF` zincirleri gerekmektedir.


* **Nasıl Olmalı?**
```basic
SELECT CASE nesne
    CASE IS k AS Kare WHEN k.kenar > 10
        PRINT "Büyük Kare: "; k.AlanHesapla()
    CASE IS d AS Daire
        PRINT "Daire Yarıçapı: "; d.yaricap
    CASE NOTHING
        PRINT "Boş Referans"
END SELECT

```



#### C. Tür Dönüşüm Denetimi ve Güvenli Döküm (`IS` / `AS` Operators)

* **Neden Eksik?** `INSTANCEOF` yalnızca AST motorunda sınırlı olarak bulunup diğer motorlarda eksiktir. Çok biçimli bir değişkenden türetilmiş türe güvenli geçiş yapacak standart `AS` (safe cast) operatörü olmalıdır.


* **Nasıl Olmalı?**
```basic
DIM s AS Sekil = NEW Kare(5.0)
IF s IS Kare THEN
    DIM k AS Kare = s AS Kare
    PRINT k.AlanHesapla()
END IF

```



#### D. Kapsam Bağlamlı Otomatik Temizlik (`USING` / `RAII` Bloğu)

* **Neden Eksik?** `DELETE` işleminin unutulması bellek sızıntısına, manuel çağrılması ise karmaşık `TRY/FINALLY` bloklarına yol açar.


* **Nasıl Olmalı?**
```basic
USING f AS DosyaAkisi = NEW DosyaAkisi("veri.bin")
    f.Yaz("Merhaba")
END USING ' Kapsamdan çıkıldığında Otomatik DELETE f çalışır

```



---

### 2. Çığır Açıcı ve Gerçekçi "Deneysel" OOP Özellikleri

Deneysel derken fantezi olmayan, sistem/oyun/veri biliminde **gerçek bir problemi çözen** ve uXBasic'i öne çıkarabilecek konseptler:

#### A. Veri Odaklı OOP: Nesne Düzeninden ECS/AoS-to-SoA Dönüşümü (AoS to SoA Data Layout)

* **Problem:** Klasik OOP, nesne dizilerini bellekte *Array of Structures (AoS)* şeklinde tutar (`[x,y,z, x,y,z, ...]`). Ancak SIMD, grafik (Raylib/SDL3) ve matris hesaplamalarında CPU Önbellek Kaçırma (Cache Miss) oranını artırır.


* **Çığır Açan Çözüm:** `DATA_PARALLEL` niteliği alan sınıfların dizileri, derleyici tarafından arka planda otomatik olarak *Structure of Arrays (SoA)* biçimine indirgenir (`[x,x,x...], [y,y,y...], [z,z,z...]`).
* **Söz Dizi:**
```basic
CLASS DATA_PARALLEL Parcacik
    PUBLIC
    DIM x AS F32
    DIM y AS F32
    DIM vx AS F32
    DIM vy AS F32
END CLASS

DIM dizi(1000) AS Parcacik ' Arka planda SoA olarak depolanır

```


* **Etkisi:** Yazılımcı klasik `dizi(i).x = dizi(i).x + dizi(i).vx` şeklinde OOP kodu yazar; x64 ve WASM motorları ise bunu tek bir AVX/SIMD vektör komutuna çevirerek 4x-8x performans artışı elde eder.

#### B. Motor Odaklı Bellek Sahipliği ve Ömür Etiketleri (Lifetime & Region Annotations)

* **Problem:** JS'te GC vardır, WASM/x64'te ise manuel `DELETE` gerekir. Bu da motorlar arası ömür paritesini bozar.


* **Çığır Açan Çözüm:** `OWNED` ve `BORROWED` belirteçleri ile derleyici seviyesinde sıfır maliyetli sahiplik doğrulaması.
* **Söz Dizi:**
```basic
CLASS VeriIsleyici
    PUBLIC
    ' Bu metoda verilen nesne silinmeyecek, sadece ödünç alınacak
    METHOD Isle(BORROWED n AS Nokta)
        PRINT n.x
    END METHOD ' Metod bitince n SILINMEZ
END CLASS

```



#### C. Yapısal Arayüzleme / Örtük Sözleşmeler (Structural Typing / Compile-Time Duck Typing)

* **Problem:** Bir sınıfın bir arayüzü kullanabilmesi için açıkça `IMPLEMENTS IA` yazması gerekir. Dışarıdan gelen veya kütüphanelerdeki sınıfları değiştiremediğimizde bu durum engel oluşturur.


* **Çığır Açan Çözüm:** Sınıf `IMPLEMENTS` yazmasa bile, arayüzün metot imzalarını taşıyorsa derleme zamanında statik olarak o arayüzü karşılıyor kabul edilir.
* **Örnek:**
```basic
INTERFACE IKonumlanabilir
    METHOD GetX() AS F64
END INTERFACE

' Yapısal olarak GetX() metoduna sahip olan HERHANGİ bir sınıf, 
' IMPLEMENTS yazmasa dahi IKonumlanabilir parametresi alan metoda verilebilir.

```



#### D. Aktör Modeli Tabanlı Eşzamanlı OOP (Actor-Class / Isolation Boundaries)

* **Problem:** uXBasic'in güçlü bir görev/eşzamanlılık alt yapısı (`THREAD`, `PARALEL`, `ATOMIC`, `PIPE`) vardır. Ancak bir nesneye farklı thread'lerden aynı anda erişildiğinde veri yarışları (data race) oluşur.


* **Çığır Açan Çözüm:** `ACTOR CLASS` yapısı. Sınıfın metot çağrıları dışarıdan yapıldığında, derleyici bu çağrıları dahili bir `PIPE` veya `SLOT` mesajına çevirir. Nesne kendi durumunu (state) tek bir görevde yönetir ve kilit (`MUTEX`) ihtiyacını ortadan kaldırır.


* **Söz Dizi:**
```basic
ACTOR CLASS VeriSunucu
    PRIVATE
    DIM sayaç AS I32 = 0
    PUBLIC
    METHOD Artir()
        sayaç = sayaç + 1
    END METHOD
END CLASS

' Farklı THREAD'lerden güvenle çağrılabilir, veri yarışı imkansızdır.

```



---

### Özet Değerlendirme tablosu

| Özellik | Türü | Çözdüğü Kritik Problem | Motor Etkisi (AST/MIR/x64/JS/WASM) |
| --- | --- | --- | --- |
| **Generics `<T>**` | Standart Eksik | `OBJECT` dökümlerini kaldırma, tip güvenliği

 | Lowering ile sıfır çalışma zamanı maliyeti |
| **`IS` / `AS` & Pattern Matching** | Standart Eksik | Güvenli nesne dökümü ve tip kontrolü | MIR seviyesinde vtable/type-id sorgusu |
| **`USING` Bloğu** | Standart Eksik | Bellek ve kaynak sızıntılarını önleme | Otomatik `DELETE` / `FINALLY` üretimi

 |
| **AoS-to-SoA (`DATA_PARALLEL`)** | Deneysel / Çığır Açan | Önbellek kaçırma (Cache Miss) ve SIMD performansı | x64 AVX ve WASM SIMD için devasa hızlanma |
| **Aktör Sınıflar (`ACTOR CLASS`)** | Deneysel / Çığır Açan | Thread-safe nesne erişimi, kilitiz eşzamanlılık | Mevcut `PIPE`/`THREAD` altyapısına doğrudan indirgeme

 |

 uXBasic OOP V3: Eksiksiz nesne sistemi ve gerçekten yenilikçi özellikler
Gönderdiğin taslağın yönünü doğru buluyorum, fakat altı motoru bulunan, sistem belleğine erişebilen ve hem bilimsel hesaplama hem uygulama geliştirme hedefleyen uXBasic için bu tasarım henüz yeterli değil.
Benim temel önerim, uXBasic'e yalnızca daha fazla OOP komutu eklemek değil; nesneleri, belleği, eşzamanlılığı ve veri yerleşimini ortak bir tür sistemi altında birleştirmek.
Bu yaklaşım başarılı olursa uXBasic, BASIC sözdiziminin sadeliğini koruyarak C++'ın düşük düzeyli bellek denetimine, Rust'ın bazı güvenlik ilkelerine ve modern dillerin veri odaklı programlama olanaklarına yaklaşabilir.
Ancak bunların hepsini eksiksiz gerçekleştirmeden uXBasic'in bu dillerle eşdeğer olduğunu söylemek doğru olmaz.
1. Önce mevcut tasarım ve kaynak kod açısından önemli bulgular
Bağlı GitHub deponun main dalında bazı kaynakları inceledim. Bunlar özellikle MemoryRef için önemli ipuçları veriyor.
Mevcut bulgu	Mimari sonucu
MemoryRef bölge kaydı yapabiliyor	Sahiplik ve ömür yönetimi için kullanılabilecek temel var
Bellek bölgelerinde owner, generation, state tutuluyor	Kullanımdan kaldırılmış adresler belirli koşullarda yakalanabiliyor
Bölge türü olarak yalnızca ARRAY tanımlanmış	Nesne, metin, görünüm ve bileşen belleği henüz aynı izlemeye alınmış görünmüyor
Bölge tablosu 4096 kayıtla sınırlandırılmış	Büyük nesne sistemlerinde ölçekleme sorunu yaratabilir
Kayıtlı olmayan yerel adresler dış kaynak sayılıyor	Kaynağı bilinmeyen adreslere ilişkin güvenlik garantisi sınırlı
MIR bellek indirme kodu dinamik dizi sınırlarını reddediyor	Dinamik dizi ve genel MemoryRef sözleşmesinde tamamlanacak işler var
İlgili kaynaklar: memory_ref.fbs, memory_ref_lowering.fbs ve array_memory_ref.fbs.
Bunlar önemli, çünkü MemoryRef şu anda yalnızca genel bir bellek izleme fikri değil, somut bir uygulamaya sahip. Fakat mevcut yaklaşımda eski bir adresin serbest bırakılıp aynı adreste yeni bir nesnenin oluşturulması durumunda eski işaretçinin güvenli biçimde ayırt edilmesi her zaman mümkün değil. Bunun için adresin yanında nesil bilgisi taşıyan bir tutamaç gerekiyor.
Ayrıca UXClazz tarafında VALUE, DATA, ENTITY, ACTOR, COMPONENT, NATIVE profillerinin temelleri bulunduğunu görüyoruz. Bu nedenle aynı kavramları yeniden, bağımsız bir OOP sistemi olarak tasarlamamalıyız.
Bu inceleme GitHub'daki erişilebilir kaynaklarla sınırlı. Bilgisayarındaki en güncel derleyiciyi çalıştırıp altı motorun testlerini yapmadım. Dolayısıyla aşağıdaki özelliklerin her birini kesinlikle eksik veya kesinlikle tamamlanmış olarak sınıflandırmak yerine, gerekli mimari yetenek ve doğrulama durumu açısından ele alıyorum.
2. Gönderdiğin önerilerde düzeltilmesi gereken noktalar
Öneri	Değerlendirmem
Tür jenerikleri (Generics)	Gerekli  Ancak bütün türleri özel kod üretimine dönüştürmek kod boyutunu artırabilir.
IS / AS	Gerekli tür güvenliği. Fakat AS zaten tür bildiriminde kullanılıyor; dönüşüm sözdizimi açık olmalı.
Desen eşleme	Gerekli. Özellikle tür, değer ve boşluk durumlarının birlikte ele alınması önemli.
USING	Gerekli. Ancak her kaynak yalnızca DELETE ile kapatılmaz. Dosya, kilit, görev ve dış tutamaç için farklı temizleme gerekebilir.
Otomatik AoS → SoA	Çok değerli. Fakat her sınıf otomatik dönüştürülemez ve SIMD kullanımında 4–8 kat hızlanma garantisi yok.
OWNED / BORROWED	Çok değerli. Ancak bütün ödünç alma işlemlerini sıfır çalışma zamanı maliyetiyle doğrulamak mümkün olmayabilir.
Örtük arayüzler	Yararlı. Fakat kontrolsüz uygulanırsa isim benzerliğinden yanlış arayüz uyumu çıkabilir.
ACTOR CLASS	Güçlü fikir. Ancak aktörler tek başına bütün veri yarışlarını ortadan kaldırmaz; paylaşılan referanslar da denetlenmeli.
Bu ayrıntılar önemsiz değil. Özellikle bellek ve aktör modelinde eksik bir güvenlik garantisi, hiç garanti verilmemesinden daha tehlikeli olabilir.

3. Standart OOP için eksik bırakılmaması gereken özellikler
İlk dört özelliğe ek olarak aşağıdaki bileşenleri de temel gereksinim sayıyorum.
Özellik	Neden gerekli?	Öncelik
Tür jenerikleri ve kısıtlamalar	LIST OF T, DICT<K,V> ve tür güvenli sınıflar	Çok yüksek
Nesne ömrü ve sahiplik	Çift silme, geçersiz işaretçi, bellek sızıntısı	Çok yüksek
Güvenli tür dönüşümü	Kalıtım ve arayüzler arasında güvenli geçiş	Çok yüksek
Kurucu/yıkıcı yaşam döngüsü	Kısmi kurulum, kalıtım, kaynak temizliği	Çok yüksek
Boş olabilen türler	Boş nesne başvurularının güvenli yönetimi	Yüksek
OPTION<T> ve RESULT<T,E>	Bulunamayan değer ve hata sonuçları	Yüksek
Desen eşleme	Karmaşık nesne ve sonuç türlerini çözümleme	Yüksek
Özellik değişmezleri	Nesnenin her zaman geçerli durumda kalması	Yüksek
Arayüz ve USES çatışma çözümü	Birden fazla özelliğin aynı metodu tanımlaması	Yüksek
Tür bilgisi ve yansıma	Nesne inceleme, JSON, DLL, eklenti, hata ayıklama	Yüksek
Fonksiyon/metot göndergeleri	Geri çağrılar, olaylar, genel algoritmalar	Yüksek
İmza ve ikili uyumluluk	DLL, sınıf düzeni ve sürümlü kütüphaneler	Yüksek
A. Tür jenerikleri yalnızca CLASS<T> olmamalı
Ben jenerikleri üç düzeyde tasarlardım: sınıf, metot ve veri yapısı.
' Önerilen sözdizimi
CLASS Depo<T>
    PRIVATE
    DIM veri AS LIST OF T

    PUBLIC
    METHOD Ekle(deger AS T)
        veri.ADD(deger)
    END METHOD

    METHOD Getir(i AS I32) AS T
        RETURN veri(i)
    END METHOD
END CLASS


Ancak gerçek eksik, yalnızca T harfinin sözdizimine eklenmesi değil.
Jenerikler için tür kısıtları, somutlaştırma, tür çıkarımı, hata mesajları, dışa aktarılan tür kimliği ve kütüphane sınırları da tasarlanmalı.
Örneğin:
FUNCTION EnBuyuk<T>(a AS T, b AS T) AS T
    WHERE T IMPLEMENTS IComparable<T>

    IF a.CompareTo(b) >= 0 THEN RETURN a
    RETURN b
END FUNCTION


Burada derleyici T türünün karşılaştırılabilir olduğunu derleme zamanında bilir. Bu yaklaşım C# gibi dillerin jenerik kısıtlamalarına benzer. 


Microsoft Learn



uXBasic için geliştirme: Her jenerik türün mutlaka ayrı makine kodu üretmesine gerek yok.
Sayısal değer türleri için özelleştirilmiş kod üretimi, ortak davranış gösteren referans türleri için paylaşımlı gerçekleştirim ve gerekli durumlarda hedefe özel özelleştirme birlikte kullanılabilir. Böylece altı motor ve WASM dosya boyutu açısından daha dengeli sonuç elde edilir.
B. OWNED, BORROWED ve SHARED birlikte bulunmalı
İki sahiplik belirteciyle yetinmezdim.
Belirteç	Anlamı
OWNED	Nesnenin sorumluluğu belirli bir sahibindedir
BORROWED	Geçici kullanım; sahiplik devredilmez
SHARED	Paylaşımlı sahiplik
WEAK	Sahipliği uzatmayan başvuru
MOVED	Sahipliği taşınmış, artık eski konumdan kullanılamayan değer durumu
MOVED için ayrıca anahtar kelime zorunlu olmayabilir; MIR durum bilgisi olabilir.
Bu modelde şu sorular çözümlenebilir: Nesne kim tarafından serbest bırakılır? Ödünç alınmış bir referans fonksiyon dışına kaçabilir mi? THREAD içine taşınan nesne hâlâ başka yerde değiştirilebilir mi? DELETE sonrasında hangi başvurular geçersiz olur?
Rust ve Swift'te sahiplik ve ödünç alma üzerine kurulu olgun yaklaşımlar bulunuyor. uXBasic bu fikirleri BASIC kullanımına uygun ve gerektiğinde düşük düzeyli erişime izin veren bir modelle birleştirebilir. 


The Rust Programming Language
+1



Burada kesin kararım: MemoryRef, yalnızca adresin hangi bölgeye ait olduğunu izleyen sistem olmaktan çıkıp yönetilen nesnelerde ömür ve erişim yetkisini de denetleyen ortak altyapıya dönüşmeli. Ham yerel işaretçiler ise açık biçimde ayrı tutulmalı.
C. Nesne yaşam döngüsü ve kapsam temizliği
USING bloğu yeterli görünse de aşağıdaki durumların tümü çözümlenmeli:
Kurucu metot yarıda hata verirse önceden oluşturulmuş alanlar ne olacak? Bir sınıfın alt sınıfı oluşturulduğunda temel sınıf hangi sırayla kurulacak? Bir nesneye ait dosya ve kilit birlikte nasıl kapatılacak? Bir metot RETURN, THROW, BREAK veya görev iptaliyle sonlandığında temizlik nasıl yapılacak?
Bunlar C++'ta kaynak ömrüne bağlı temizleme yaklaşımının temel sorunlarıdır. 


cppreference.com



uXBasic'te zaten USING sözcüğü ad alanları ve içe aktarmayla ilişkili olduğundan yeni kapsam kullanımı, mevcut sözdizimiyle ayrıştırılmalı. Yeni bir USING komutunu doğrudan ekleyip eski anlamını bozmak doğru olmaz.
D. THIS, ME, SUPER: Ayrım tamamlanmalı
Burada yeni anahtar kelime aramaktan önce üç kavramın sözleşmesini kesinleştirmeliyiz.
THIS mevcut nesneye erişmeli. SUPER üst sınıfın uygun metoduna erişimi temsil etmeli. ME ise bugünkü uXBasic tasarımında hangi semantik rol için ayrıldıysa bu rol açıkça tanımlanmalı; yalnızca THIS ile eşanlamlıysa farklı bir davranış icat edilmemeli.
GitHub'daki semantic_implicit_this.fbs dosyasında, sınıf metodu içindeki açıkça yazılmamış alan ve metot başvurularını THIS üzerinden yeniden yazan bir düzenleme bulunuyor. Bu özellikle önemli, çünkü aynı alanın AST yorumlayıcısında başka, x64 üretiminde başka değişkene bağlanması gibi bir parite hatasını gidermeyi hedefliyor.
Bunu tamamlayacak sözleşme; yerel değişken gölgelemesi, kalıtılmış alan erişimi, sanal çağrı, üst sınıf çağrısı, STATIC metotlar, arayüz varsayılan metotları ve USES ile gelen metotların çözüm sırasını kesin olarak tanımlamalı.
E. OPTION ve RESULT: Bence jenerikler kadar önemli
Modern OOP tasarımında nesnenin var olmaması ve işlemin başarısız olması iki ayrı durumdur.
' Önerilen söz dizimi
FUNCTION BalikBul(kod AS STRING) AS OPTION<Balik>
    ' ...
END FUNCTION

DIM sonuc AS OPTION<Balik>
sonuc = BalikBul("A102")

SELECT CASE sonuc
    CASE SOME(b)
        PRINT b.Agirlik
    CASE NONE
        PRINT "Balık bulunamadı"
END SELECT


OPTION<T> değer yokluğunu, RESULT<T,E> ise bir işlemin başarı veya hata durumunu temsil eder.
Bunların önemli bir avantajı, derleyicinin bütün durumların ele alınıp alınmadığını denetleyebilmesidir. Örneğin Rust'ın desen eşleme altyapısında kapsayıcılık ve erişilemeyen durumlar derleme zamanında çözümlenebiliyor. 


Rust Compiler Development Guide



Bu yapıları OBJECT ile taklit etmek yerine birinci sınıf türler olarak ele almayı öneriyorum.

4. Deneysel ama gerçek değer üretebilecek yedi özellik
Burada çıtayı daha yukarı koyuyorum. Bu özelliklerin bazı fikirleri başka dillerde veya sistemlerde mevcut. uXBasic'in yeniliği, bunları birbirleriyle uyumlu, sade sözdizimli ve çok hedefli tek bir derleyici sisteminde gerçekleştirmesinde olabilir.
4.1. Uyarlanabilir nesne bellek yerleşimi
En güçlü adayım
Gönderdiğin DATA_PARALLEL önerisini daha da ileri taşırdım.
Yalnızca iki yerleşim değil, üç yerleşim desteklenebilir:
Aynı nesneler, üç farklı bellek düzeni
AoS: Nesne odaklı
x₁

y₁

v₁

x₂

y₂

v₂

x₃

y₃

v₃


Bir nesnenin bütün alanları yan yana
SoA: Alan odaklı
x₁

x₂

x₃

y₁

y₂

y₃

v₁

v₂

v₃


Aynı türdeki alanlar yan yana
AoSoA: Bloklu karma düzen
x₁…₄

y₁…₄

v₁…₄

x₅…₈

y₅…₈

v₅…₈


Nesneler bloklara bölünür; alanlar her blokta gruplanır

Bloklu düzen, hem işlemci önbelleği hem vektör işlemleri hem de toplu veri aktarımı bakımından yararlı olabilir. Veri odaklı yerleşim ve parçalar hâlinde işleme, Unity'nin ECS yaklaşımında da kullanılan bir fikirdir. 


unity.com



Bana göre uXBasic için sözdizimi şöyle olabilir:
' Tasarım önerisi, mevcut sözdizimi değil
CLASS DATA Parcacik
    PUBLIC
    DIM x AS F32
    DIM y AS F32
    DIM vx AS F32
    DIM vy AS F32
END CLASS

DIM p(9999) AS Parcacik

' Yerleşim seçimi derleyiciye bırakılıyor
REM %%LAYOUT Parcacik AUTO


AUTO seçimi, derleyicinin her durumda SoA kullanması demek değildir.
Derleyici; alan erişimlerinin yoğunluğu, nesnelerin dışarıya işaretçi olarak verilip verilmediği, veri türleri ve hedef işlemcinin olanakları gibi bilgileri değerlendirebilir.
Kritik sınırlama: VARPTR(p(i)) ile nesneye kalıcı ham adres veriliyorsa veya nesne bir DLL'e belirli bir C yapısı olarak aktarılıyorsa bellek düzenini değiştirmek güvenli olmayabilir. Böyle durumlarda yerleşim sabitlenmelidir.
Aynı şekilde vektörleştirme ayrı bir aşamadır. SoA kullanılması tek başına AVX veya WASM SIMD komutu üretildiği anlamına gelmez. WebAssembly SIMD'nin taşınabilir 128 bitlik işlemleri vardır; x64'te daha geniş vektör desteği ayrı değerlendirilir. 


GitHub



Yenilik potansiyeli: OOP kaynak kodunu değiştirmeden, güvenli olduğu kanıtlanan veri bölgelerini işlem yüküne ve hedefe göre yeniden düzenleyen bir derleyici.
4.2. MemoryRef V2: Nesil denetimli nesneler
Bence uXBasic'in en güçlü farklarından biri burada doğabilir.
Bugünkü MemoryRef adres bölgelerini takip ediyor. Bunu iki tamamlayıcı güvenlik katmanına genişletelim:
Yönetilen referans: Nesne kimliği, nesil, tür ve erişim izni denetlenir.
Ham işaretçi: Native/VIRTUAL adres davranışı korunur; güvenlik garantisi ayrıca tanımlanır.
Önerilen yönetilen tutamaç:
ObjectRef
├── bölge kimliği
├── nesne/yuva kimliği
├── nesil numarası
├── tür kimliği
└── erişim yetkisi


Örneğin bir nesne silinip aynı bellek yuvasında başka nesne oluşturulursa eski tutamacın nesil numarası artık uyuşmaz.
Bu yöntem gerçek ve uygulanabilir bir tekniktir. Nesil denetimli bellek havuzları, eski tutamaçların yeniden kullanılmış bellek yuvalarına erişmesini engellemek için kullanılıyor. 


Rust



Burada ham adreslere nesil bilgisi eklenemeyeceğini özellikle ayırmalıyız. Bir U64 içine dönüştürülmüş gerçek adres, yalnızca adres değeri olarak kalır.
Dolayısıyla uXBasic'te:
' Önerilen türler
DIM guvenli AS REF<Balik>
DIM ham AS PTR<Balik>


iki ayrı sözleşmeyi temsil edebilir.
Bu yaklaşım, daha önce kararlaştırdığımız tam native bellek erişimini ortadan kaldırmaz.
Ayrıca mevcut kaynakta SADD işlevi için metinleri sabitleyen bir mekanizma bulunuyor. string_pin.fbs dosyasında yorumlayıcılar için azami 8192 farklı sabitlenmiş metinlik tablo kullanılmış. V2'de bunun yerine yeniden kullanılabilir, ömür denetimli metin bölgeleri tasarlanabilir. Mevcut SADD sözleşmesi korunarak daha güçlü yönetim sağlanmalı.
4.3. Durum güvenli nesneler
Bu, gerçekten geliştirmeye değer bir özellik.
Bazı nesnelerin her metodu her durumda çağrılamaz. Örneğin bir dosya açılmadan okunamaz; bir cihaz başlatılmadan ölçüm yapamaz; bir veri bağlantısı kapatıldıktan sonra sorgu çalıştıramaz.
Normal OOP'de bunların çoğu çalışma sırasında denetlenir.
uXBasic'te nesnenin durumu tür sistemine taşınabilir.
' Tasarım önerisi
DIM f AS Dosya<CLOSED>

f = Dosya.Ac("veri.csv")
' Açma başarılıysa:
' f artık Dosya<OPEN> türünde

f.Oku()

f.Kapat()
' f artık Dosya<CLOSED>


Bu örnek kavramsaldır. Gerçek uygulamada başarısız açma işlemi RESULT ile temsil edilmeli ve aynı değişkenin türünün değişmesi için özel tür-durumu kuralları veya yeni bir değişkene sahiplik aktarımı kullanılmalıdır.
Asıl amaç şu hatayı derleme sırasında yakalamaktır:
DIM f AS Dosya<CLOSED>

f.Oku()  ' DERLEME HATASI


Bu özellik yalnızca dosyalar için değil, cihaz denetimi, ağ bağlantıları, veri tabanı işlemleri ve laboratuvar otomasyonu için de değerli olur.
Örneğin bir PCR cihazı nesnesinde READY, RUNNING, ERROR ve CLOSED durumları tanımlanabilir. Derleyici RUNNING durumundaki cihaza uygun olmayan bir yöntem çağrısını engelleyebilir.
Bunu STATE CLASS gibi yepyeni bir OOP dalı açarak değil, jenerikler, RESULT, sahiplik aktarımı ve tür kısıtları üzerinden oluşturmayı öneririm.
Yenilik potansiyeli: BASIC sadeliğinde, hatalı cihaz ve kaynak kullanım sıralarını derleme zamanında önlemek.
4.4. Aktör sınıflar ve görev güvenliği
Mevcut THREAD, PIPE, EVENT, SLOT ve PARALEL tasarımına en doğal bağlanan yeniliklerden biri.
' Önerilen söz dizimi
ACTOR CLASS Sayac
    PRIVATE
    DIM deger AS I64

    PUBLIC
    METHOD Artir()
        deger = deger + 1
    END METHOD

    METHOD Getir() AS I64
        RETURN deger
    END METHOD
END CLASS


Bunun gerçek bir aktör olabilmesi için yalnızca çağrıyı bir göreve aktarmak yeterli değil.
Sınıfın sahibi olan yürütme bağlamı, mesaj kuyruğu, metotların sıralaması, sonuçların beklenmesi, iptal işlemleri ve nesne kapanışı tanımlanmalı.
Ayrıca şu kurallar gerekli:
Konu	Gereken davranış
Nesne alanları	Dışarıdan doğrudan değiştirilemez
Metot çağrısı	Aktörün mesaj kuyruğuna iletilir
Sonuç	TASK<T> veya eşdeğer sonuç tutamacı
Mesaj aktarımı	Kopyalanabilir, değişmez veya sahipliği taşınabilen veri
Kuyruk doluluğu	Bekleme, reddetme veya açık geri basınç politikası
İptal	Güvenli kontrol noktaları
Hata	Çağıran görev tarafından gözlemlenebilir
Kapanış	Bekleyen mesajlar için belirli bir politika
Özellikle ACTOR CLASS içinden ham global işaretçiyle ortak veriye yazma serbest kalırsa, aktör güvenliği iddiası bozulur.
Bunun yanında THREAD ve PARALEL gerçek eşzamanlı çalışma mı, eşgüdümlü görev yürütme mi yapıyor sorusu hedefe göre ayrıca çözümlenmeli. JS, WASM ve x64 aynı olay sonuçlarını verebilir; fakat aynı zamanlama sırasını garanti etmek zorunda değildir.
4.5. Etki ve yetenek bildiren metotlar
Bana göre en az konuşulan ama uXBasic için en önemli fikirlerden biri bu.
Bir metodun ne yaptığını yalnızca dönüş türü açıklamaz.
Örneğin:
FUNCTION Hesapla(x AS F64) AS F64


Bu metodun dosya açıp açmadığını, ağ üzerinden veri gönderip göndermediğini, sistem belleğine dokunup dokunmadığını veya yeni görev başlatıp başlatmadığını imzadan anlayamayız.
Şöyle bir sistem öneriyorum:
' Önerilen söz dizimi
FUNCTION Hesapla(x AS F64) AS F64
    EFFECTS(PURE)
END FUNCTION

METHOD VeriOku() AS STRING
    EFFECTS(FILE_IO)
END METHOD

METHOD DonanimYaz(adres AS PTR<U8>)
    EFFECTS(NATIVE_MEMORY)
END METHOD


Burada EFFECTS yeni, önerilen bir nitelik.
Derleyici bu bilgileri kullanarak örneğin tarayıcı WASM hedefinde uygun dış arayüzü olmayan bir işlemi daha kod üretilmeden reddedebilir. Güvenli bellek modunda ham adres kullanan fonksiyonları belirleyebilir. Saf fonksiyonlar için daha güçlü iyileştirme fırsatları bulabilir.
Bunun kuramsal temeli gerçek. Koka gibi diller işlevlerin yan etkilerini tür sisteminde izliyor. 


koka-lang.github.io



Ancak uXBasic'te başlangıç için genel amaçlı etki işleyicileri değil, sınırlı ve somut bir etki sözlüğü yeterli.
Örneğin PURE, IO, MEMORY_WRITE, NATIVE_MEMORY, THREAD, HOST_API, THROW ve UNSAFE.
Yenilik potansiyeli: Altı motorlu bir dilde, kodun hangi yürütme hedeflerinde hangi yeteneklere ihtiyaç duyduğunu derleme zamanında bilen OOP sistemi.
4.6. Tepkisel özellikler ve bağımlılık grafiği
Bir nesnenin alanları birbirine bağımlı olduğunda, bunların tutarlılığını normalde programcı sağlar.
Örneğin bir yetiştiricilik sisteminde su hacmi ve yem miktarı değiştiğinde bazı hesapların yeniden yapılması gerekebilir.
' Önerilen söz dizimi
CLASS Tank
    PUBLIC
    OBSERVABLE DIM hacim AS F64
    OBSERVABLE DIM biyokutle AS F64

    COMPUTED PROPERTY Yogunluk AS F64
        RETURN biyokutle / hacim
    END PROPERTY
END CLASS


Amaç şu: hacim veya biyokutle değiştiğinde Yogunluk sonucu geçersiz sayılır. Sonraki erişimde yeniden hesaplanabilir.
Bu kavram yeni değil; bağımlılık grafikleri ve tepkisel programlama uzun zamandır var. Ancak uXBasic'teki PROPERTY, EVENT ve SLOT altyapısına entegre edildiğinde yararlı bir dil özelliği olabilir.
Zorunlu kurallar da var: bağımlılık döngüleri tespit edilmeli, güncellemeler belirli bir sırayla yapılmalı ve çoklu görevler arasında yarım güncellenmiş durumlar görünmemeli.
Bunu her sınıf için varsayılan davranış yapmazdım. Yalnızca açıkça istenen özelliklerde kullanılmalı.
4.7. Nesne davranışını kaydetme ve yeniden oynatma
Altı motorlu derleyici için özellikle ilginç bir fikir.
Bir programın belirli bir çalıştırmasında yapılan nesne değişiklikleri, görev mesajları ve dış veri girişleri kaydedilirse aynı yürütme tekrar oluşturulabilir.
' Kavramsal arayüz
TRACE START "deney01"

tank.Biyokutle = 12.5
tank.Hacim = 2000

TRACE STOP


Burada amaç yalnızca günlük kaydı değil.
Kaydedilen olay dizisi AST ve MIR motorlarında yeniden oynatılıp hesaplanan durumların karşılaştırılmasına yardımcı olabilir. x64, JS ve WASM çıktılarında da aynı olayların semantik etkileri doğrulanabilir.
Bu, hem derleyici geliştirmede hem bilimsel hesaplamalarda çok güçlü bir özellik olur.
Fakat yeniden oynatma için rastgele sayı üretimi, saat, dosya, ağ, görev sıralaması ve dış kütüphane davranışlarının kontrol edilmesi gerekir. Yalnızca nesne alanlarına yapılan atamaları kaydetmek tam tekrar üretilebilirlik sağlamaz.
Bence ilk sürümde bunu genel bir programlama komutu yerine derleyicinin test ve hata ayıklama sistemi olarak geliştirmek daha mantıklı.

5. Bir ek özellik: Kendi veri türlerini birinci sınıf hâline getirme
Bunu ayrıca vurgulamak istiyorum çünkü uXBasic'in önceden tasarladığımız VALUE, DATA, ENTITY, COMPONENT, NATIVE ve USES yapılarıyla doğrudan ilişkili.
uXBasic yalnızca kendi sınıflarını değil, dış kütüphanelerden gelen karmaşık türleri de doğal biçimde kullanabilmeli.
Örneğin bir GSL matrisini, C++ nesnesini veya WASM bileşen kaynağını her seferinde genel OBJECT olarak ele almak zorunda kalmamalıyız.
Bunun için ortak bir tür tanımlayıcı ve dış arayüz sözleşmesi öneriyorum.
Metaveri	Amacı
TypeId	Türün benzersiz kimliği
TypeLayout	Alan boyutları, hizalama ve yerleşim
TypeTraits	Desteklenen özellikler ve işlemler
TypeOwnership	Kaynak sahipliği ve ömür kuralları
TypeMethods	Metot ve sanal çağrı tanımları
TypeABI	DLL/C/WASM arayüzü
TypeVersion	Sürüm ve uyumluluk bilgisi
Bu yapı üzerinden UXClazz'ın DERIVE EQ, HASH, CLONE, TOSTRING, JSON özellikleri de derleyicinin anlayabildiği gerçek tür bilgilerine bağlanabilir.
Ayrıca WIT üzerinden WASM Component Model arayüzlerinin oluşturulması veya içeri alınması mümkün olabilir. Component Model sahip olunan ve ödünç alınan kaynak tutamaçlarını zaten ayrı kavramlar olarak tanımlıyor. 


GitHub
+1



Burada en kritik şart şu: İç sınıf belleğinin düzenini doğrudan DLL veya WASM dış arayüzüne zorlamamak. Dışarıya sabit, sürümlenebilir bir arayüz sunmak gerekiyor.
6. Altı motorlu mimaride bunların yeri
Yeni OOP özelliklerini her motor için ayrı ayrı programlamak yerine MIR öncesinde olabildiğince çözümlenmiş hâle getirmek gerekir.
Kaynak kod ve OOP sözdizimi


Tür ve anlam çözümlemesi
Jenerikler


Sahiplik ve ömür


Arayüzler


Metot çözümleme


Etki/yetki analizi


Nesne yerleşimi





Kanonik MIR
Doğrulanmış türler, nesne ömrü, bellek işlemleri, çağrılar

AST yorumlayıcı


MIR yorumlayıcı


MIR → x64


Eski AST → x64


JavaScript


WASM / WAT




Burada bir mimari düzeltme yapmalıyız: Her özelliğe karşılık mutlaka yeni bir MIR komutu eklenmesi gerekmiyor.
Örneğin jenerikler derleme sırasında somut türlere dönüştürülebilir. BORROWED çoğu durumda bir tür/ömür niteliğidir. Durum güvenli nesneler tür kontrolüyle çözümlenebilir. Buna karşılık sahiplik taşıma, yönetilen nesne edinme, bellek bırakma ve aktör mesajı gönderme gibi gerçek işlemler için açık MIR işlemleri gerekebilir.
Böylece MIR büyür ama gereksiz yere şişmez.
Altı motorlu parite konusunda özel uyarım
Altı motorun aynı özelliği tanıması, hepsinin aynı fiziksel nesne yerleşimini veya aynı iş parçacığı davranışını kullanması anlamına gelmez.
Parite şu noktalarda aranmalı: aynı tür denetimi, aynı değer sonucu, aynı görünür yan etkiler, aynı nesne yaşam döngüsü ve tanımlanmış hata davranışı.
Özellikle eski AST → x64 üreticisinin uzun vadede bağımsız bir ikinci OOP anlam sistemi hâline gelmesine izin vermemeliyiz. Geriye uyumluluk için tutulabilir; fakat yeni dil anlamının tek kaynağı olması gereken katman ortak tür çözümlemesi ve MIR olmalı.
7. Hangilerini gerçekten geliştirmeliyiz?
Ben özellikleri dört geliştirme grubuna ayırırdım.
Aşama	Yapılacak çalışma	Kazanım
1. Temel sağlamlaştırma	Nesne ömrü, MemoryRef genişletmesi, tür kimliği, kurucu/yıkıcı düzeni, THIS/ME/SUPER tutarlılığı	Güvenilir OOP çekirdeği
2. Modern OOP	Jenerikler, güvenli dönüşüm, OPTION, RESULT, desen eşleme, kapsam temizliği, arayüz denetimi	Eksiksiz modern programlama yetenekleri
3. Ayırt edici yetenekler	Veri yerleşimi, aktörler, durum güvenli nesneler, etki/yetki analizi	Gerçek teknik farklılaşma
4. Gelişmiş araçlar	Tepkisel özellikler, yürütme kaydı, türetilmiş dış arayüzler, profil yönlendirmeli iyileştirme	Üretkenlik ve performans
8. Öncelik ve özgünlük değerlendirmem
MemoryRef V2 + güvenli nesne tutamaçları
10/10



Mevcut bellek tasarımını doğrudan güçlendiriyor
Uyarlanabilir nesne yerleşimi
9/10



Bilimsel hesaplama, oyun ve veri yoğun programlarda güçlü
Durum güvenli nesneler
9/10



Cihaz ve kaynak denetiminde ciddi hata sınıflarını önleyebilir
Etki ve yetenek sistemi
9/10



Altı hedefin kullanılabilirliğini derleme sırasında çözebilir
Aktör sınıflar
8/10



Mevcut görev ve olay altyapısına doğal biçimde bağlanıyor
Tepkisel özellikler
7/10



Kullanışlı fakat çekirdek yerine seçmeli bir katman olmalı
Kayıt ve yeniden oynatma
8/10



Altı motorlu derleyicinin doğrulanmasında özellikle değerli
Bu puanlar dünya çapında benzersizlik iddiası değil; uXBasic'in mimarisi açısından benim teknik değer ve farklılaşma değerlendirmemdir.
9. Tasarıma koyacağım kesin sınırlar
Üç hatadan kaçınmalıyız.
Birincisi, mevcut özellikleri ikinci kez icat etmek. UXClazz, USES, MAGIC, DERIVE, SADD, MemoryRef ve görev altyapıları zaten bulunduğu için yeni OOP özellikleri bunların üzerine oturmalı.
İkincisi, programcının basit işler için sürekli yeni anahtar kelimeler öğrenmesini gerektirmek. Temel CLASS, DIM, METHOD, NEW ve DELETE anlaşılır kalmalı. Sahiplik, durum güvenliği ve veri yerleşimi gerektiğinde görünür olmalı.
Üçüncüsü, optimizasyonu dilin doğruluğunun önüne koymak. Bir özelliğin x64'te çok hızlı, WASM'da eksik, JS'te ise sessizce farklı davranması kabul edilemez. Çalışmayan özellik, başarılı derlenmiş gibi gösterilmemeli.
Bu nedenle her yeni OOP özelliğinin derleyici kabul sınaması yalnızca sözdizimini kabul etmesi değil, nesne ömrü, hata durumu ve altı motor davranışı açısından doğrulanması olmalı.

Son kararım
uXBasic'i farklılaştıracak şeyin daha fazla sınıf özelliği değil, nesnenin hem davranışını hem belleğini hem de çalışma ortamıyla ilişkisini anlayan bir derleyici olması gerektiğini düşünüyorum.
En fazla yatırım yapacağım üç özellik, MemoryRef ile bütünleşmiş yönetilen sahiplik, uyarlanabilir veri yerleşimi ve durum/etki güvenli nesne modeli olurdu.
Bunlara jenerikler, desen eşleme, kaynak temizliği ve güvenli tür dönüşümü gibi modern OOP gereksinimleri eklendiğinde güçlü bir temel oluşur.
Böyle bir sistem, mevcut fikirlerin yalnızca yan yana dizilmesinden farklıdır. Programcı nesneleri doğal BASIC sözdizimiyle tanımlar; derleyici nesnelerin hangi bellekte yaşayacağını, hangi durumlarda kullanılabileceğini, hangi göreve güvenle aktarılabileceğini ve hangi hedefte nasıl çalışacağını çözmeye başlar.
uXBasic'in çığır açma ihtimalini asıl gördüğüm yer burası. Yeni bir OOP sözdizimi bulmak değil; bugün genellikle ayrı araçların ve programlama modellerinin çözmeye çalıştığı problemleri, mevcut MIR mimarisinde tutarlı bir şekilde birleştirmek.

# uXBasic OOP sistemi: 16 Ekim kaynak kodu inceleme raporu

Yüklediğin `uxb(16.10).zip` paketini inceledim. OOP sistemini yalnızca `CLASS` komutları açısından değil, ayrıştırıcıdan (Parser) başlayıp AST, MIR, bellek yönetimi, yürütme motorları ve `UXClazz` sistemine kadar değerlendirdim.

İncelenen kaynak paketi

16 Ekim 2026

# 16.140

Arşiv girdisi

# 6

Yürütme yolu

# 12

Raporlanan bulgu

İlk sonuç: uXBasic'in OOP altyapısı düşündüğümüzden daha ileri bir noktada. Gerçek sınıf ayrıştırması, kalıtım, arayüz denetimleri, sanal metot tabloları, kurucu/yıkıcı işlemleri ve MIR karşılıkları var. Ancak bazı kritik işlemler altı motor arasında aynı davranışı henüz sağlamıyor.

## 1. Kaynakta belirlediğim kritik sorunlar

| Önem   | Bulgu                                                                                       | Kanıt                                       |
| ------ | ------------------------------------------------------------------------------------------- | ------------------------------------------- |
| Kritik | MIR yorumlayıcısında `DELETE_OBJECT` gerçek nesne silme gerçekleştirmiyor                   | `mir_interp_array_object.fbs:177–181`       |
| Kritik | JavaScript'te `DELETE` sonrası nesne alanlarına erişilebiliyor                              | Gerçek Node.js testi                        |
| Yüksek | `THIS` ve `ME` için tasarlanan doğrudan/sanal çağrı ayrımı MIR'de tam uygulanmış görünmüyor | `mir_lower_expr.fbs:531–573`                |
| Yüksek | Parametreli taban kurucusu ve `SUPER(...)` zinciri tamamlanmamış                            | `exec_class_layout_helpers.fbs:278–342`     |
| Yüksek | Aynı isimli sınıf metotlarının farklı parametrelerle aşırı yüklenmesi engelleniyor          | `parser_stmt_decl_class_method.fbs:395–407` |
| Yüksek | WASM nesnelerinin büyük bölümü dış ortam tutamaçlarına bağlı                                | `wasm_emitter.fbs`                          |
| Yüksek | `MemoryRef` yalnızca ham adreslerden tam nesne ömrü güvenliği sağlayamıyor                  | `memory_ref.fbs`                            |
| Yüksek | `UXClazz` profillerinin bir bölümü üstveri düzeyinde                                        | Gerçek kaynak üretim testi                  |

### En önemli hata: MIR nesne silme

İlgili kaynakta şu davranış var:

```
Case "MIR_DELETE_OBJECT"
    If ins.operandCount < 1 Then
        Return UXBInterpValueVoid()
    End If

    Dim dv As UXBInterpValue
    dv = UXBMIRInterpGetOperand(st, ins.operands(0))

    UXBRuntimeOutputEventAdd ctx.runtime, _
        "OBJECT", _
        "DELETE#" & Str(UXBMIRInterpObjectId(dv)), _
        ins.opcode

    Return UXBInterpValueVoid()
```

Burada silme işlemi olay kaydına yazılıyor; fakat bu dalda nesne devre dışı bırakılmıyor, yıkıcısı çağrılmıyor ve nesne tutamacı geçersizleştirilmiyor.

Bu, yalnızca yeni özellik eksikliği değil, mevcut `DELETE` sözleşmesinin önemli bir davranış açıklığıdır.

### JavaScript'te hatayı çalıştırarak doğruladım

`UxBasicRuntime` üzerinden nesne oluşturdum, alanına değer yazdım ve sildim.

Node.js test çıktısı

before-delete           3 delete-result           0 after-delete-field-read  3 after-delete-field-write 4

Silinen nesnenin alanı hem okunabiliyor hem değiştirilebiliyor. Bunun doğru davranış olması için özel bir dil sözleşmesi gerekir; mevcut yönetilen OOP hedefi açısından kabul edilemez.

## 2. OOP özelliklerinin gerçek durumu

| Özellik                          | Kaynak incelemesi                                                              |
| -------------------------------- | ------------------------------------------------------------------------------ |
| `CLASS`, `METHOD`, `PROPERTY`    | Gerçek ayrıştırıcı ve anlamsal denetimler mevcut                               |
| `EXTENDS`                        | Tek tabanlı kalıtım mevcut                                                     |
| `INTERFACE`, `IMPLEMENTS`        | İmza ve uygulama denetimleri mevcut                                            |
| `VIRTUAL`, `OVERRIDE`            | Sanal tablo ve temel sözleşme denetimleri mevcut                               |
| `ABSTRACT`, `FINAL`, `SEALED`    | Bazı önemli kısıtlamalar uygulanmış                                            |
| `PUBLIC`, `PRIVATE`, `PROTECTED` | Erişim altyapısı mevcut                                                        |
| `RESTRICTED`, `FRIEND`           | Ayrıştırıcı ve denetim altyapısı mevcut                                        |
| `CONSTRUCTOR`                    | Parametresiz taban zinciri geliştirilmiş                                       |
| `DESTRUCTOR`                     | AST ve x64 tarafında gerçek zincirler var; MIR açığı önemli                    |
| `THIS`, `ME`, `SUPER`            | Kullanılıyor; hedeflenen özel çağrı anlamları tamamlanmalı                     |
| `MAGIC`, `OPERATOR`              | Ayrıştırma ve anlamsal denetimler mevcut                                       |
| `MIXIN`                          | Tek taban modeline bağlı ve en fazla bir adet                                  |
| `DECORATOR`                      | Tam davranış dönüştürme sistemi değil                                          |
| `CLAZZ VALUE/DATA/ENTITY`        | Kod üretimi mevcut; bütün profil garantileri gerçek tür davranışına dönüşmüyor |
| `ACTOR CLASS`                    | Gerçek aktör yalıtımı doğrulanmadı                                             |
| Sınıf jenerikleri                | Genel sınıf bildirimi için tamamlanmış uygulama bulamadım                      |

Burada önemli bir kazanım var: Bunların tamamını sıfırdan tasarlamamız gerekmiyor. Büyük bölümünde mevcut kodu birleştirmek, anlamsal sözleşmeyi kesinleştirmek ve eksik çalışma zamanı işlemlerini tamamlamak gerekiyor.

## 3. Altı motorun değerlendirmesi

| Motor           | Değerlendirme                                                                          |
| --------------- | -------------------------------------------------------------------------------------- |
| AST yorumlayıcı | Nesne kurulum/yıkım altyapısı güçlü; bazı kalıtım ve ömür senaryoları açık             |
| MIR yorumlayıcı | Gerçek nesne işlemleri var; `DELETE` uygulaması kritik eksik                           |
| MIR → x64       | Nesne belleği, sanal tablo ve yıkıcı kod üretimi mevcut                                |
| Eski AST → x64  | Ayrı nesne üretim yolu mevcut; bakım ve parite maliyeti oluşturuyor                    |
| JavaScript      | OOP çalışma zamanı mevcut; silme sonrası erişim hatası doğrulandı                      |
| WASM/WAT        | Nesne işlemleri büyük ölçüde dış ortam çağrılarıyla; bağımsız yerel nesne modeli eksik |

Bu bir kaynak kodu değerlendirmesi, tamamlanmış altı motor çalışma testi değil. Pakette önceki raporlarda geçen `tests/oop_parity/` klasörü yoktu. Bu yüzden geçmiş belgelerdeki 122/122 veya 126/126 başarılı test kayıtlarını mevcut paket için yeniden doğrulanmış sonuçlar olarak kabul etmedim.

## 4. UXClazz ve uxclz sistemlerini ayrıca sınadım

uxclz C++ nesne kayıt sistemi

Kaynaktan derleyip örnek testi çalıştırdım. Sonuç: `UXCLZ_SMOKE_PASS value=42`.

Bu, ayrı nesne kayıt sisteminin temel örnek senaryosunun geçtiğini gösteriyor; ana uXBasic `CLASS` ile tam bütünleştiğini göstermez.

UXClazz kaynak üreticisi

`CLAZZ ACTOR Sayac` tanımıyla gerçek üretim denemesi yaptım. Üretici başarılı çalıştı, normal `CLASS Sayac` kodunu oluşturdu.

ACTOR davranışının sınırı

Oluşturulan sınıfta görev kuyruğu, mesaj yönlendirmesi veya yalıtılmış yürütme oluşmadı. `ACTOR` bilgisi üstveride saklandı.

Dolayısıyla kaynak üretiminin başarılı olması, gerçek aktör modelinin uygulandığını göstermiyor.

## 5. Öncelikle nasıl ilerlenmeli?

Önceki konuşmamızdaki gelişmiş OOP önerilerini tamamen değiştirmiyorum. Fakat uygulama sıralamasını kaynak gerçekliğine göre yeniden düzenliyorum.

P0

Mevcut OOP davranışını sağlamlaştır

Nesne silme, kurucu ve yıkıcı zinciri, `THIS/ME/SUPER`, güvenli nesne referansları ve metot kimlikleri. Yeni OOP özellikleri eklemeden önce bunların tamamlanması gerekli.

P1

Modern OOP gereksinimlerini tamamla

Jenerikler, güvenli tür dönüşümü, kapsam temelli kaynak temizliği, `OPTION/RESULT` ve gerçek sahiplik yönetimi.

P2

Mevcut gelişmiş yapıları gerçek davranışa dönüştür

UXClazz profilleri, `ACTOR`, `USES`, `MIXIN`, `DECORATOR` ve dış nesne kütüphanesi uyumu.

P3

Dili farklılaştıran özellikleri geliştir

Uyarlanabilir bellek yerleşimi, durum güvenli nesneler, metotların etki/yetki analizi, otomatik vektörleştirme ve deneysel veri odaklı OOP.

## 6. Ayrıntılı denetim raporu

Bulguları, ilgili kaynak dosyalarını ve satırlarını, riskleri, önerilen düzeltmeleri ve test koşullarını ayrı rapora yazdım.

uXBasic OOP Tam Sistem Denetimi

16 Ekim 2026 · Markdown · 12 bulgu, motor değerlendirme tablosu, düzeltme sırası ve test matrisi

Raporu aç / indir

## Genel mühendislik değerlendirmem

uXBasic'te şu anda birbirine bağlanması gereken üç ayrı nesne altyapısı bulunuyor:

Birincisi, derleyicinin kendi `CLASS`, `INTERFACE`, `PROPERTY` ve sanal metot altyapısı.

İkincisi, `UXClazz` ile oluşturulan gelişmiş sınıf profilleri.

Üçüncüsü, `uxclz` C++ kütüphanesinin tür kayıtları, nesil denetimli tutamaçları ve dinamik çağrı sistemi.

Bunların hepsini tek bir nesne gösterimine zorla dönüştürmek yerine, ortak tür kimliği, nesne yaşam döngüsü ve dış arayüz sözleşmesi üzerinden birlikte çalıştırmak daha doğru olacaktır.

En önemli kararım şu:

uXBasic'in yeni OOP özelliklerinden önce, mevcut OOP sisteminin gerçekten aynı programı aynı anlamla çalıştırmasını garanti altına almalıyız.

Böylece bugünkü derleyiciyi yıkıp yeni bir OOP çekirdeği yazmadan, var olan ciddi mühendislik çalışmasını koruyup eksik bağlantılarını tamamlayabiliriz.