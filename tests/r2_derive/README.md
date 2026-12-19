# TYPE içinde DERIVE

`TYPE` başlığındaki `DERIVE EQ` aynı kayıt türünün alanlarını tanım
sırasıyla karşılaştırır. `a = b`, `a <> b` ve `a.EQ(b)` aynı yordamı
kullanır. Her alan kendi türünün eşitlik kuralına uyar. Örneğin F64
alanında artı ve eksi sıfır eşit kabul edilir. NaN kendisine eşit değildir.

```basic
TYPE Position DERIVE EQ, CLONE
    x AS I32
    y AS I32
END TYPE
DIM a AS Position
DIM b AS Position
a.x = 3
b = a.Clone()
a.x = 4
IF a <> b THEN PRINT b.x
```

Bu örnek `3` yazar. CLONE için üretilen yordam kaydı değer olarak alır
ve aynı türde bir değer döndürür. Kayıtların parametre ve dönüş alanlarına
ayrılması S-229 ve S-227 geçişlerinde yapılır. Eşitlik bayt dolgularını
karşılaştırmaz.

İlk uygulama düz tamsayı, F32, F64, BOOLEAN ve STRING alanları olan TYPE
kayıtlarını kapsar. Dizi, iç içe kayıt ve işaretçi alanlarında türetme
reddedilir. CLASS üyeleri, HASH, JSON ve özel üye önceliği
açıktır. Genel bir CLONE işlevi eklenmedi.

```sh
python tests/r2_numeric_surface/check_derive.py COMPILER RUN/derive
```

## Alanları metne dönüştürme

`TYPE Point DERIVE TOSTRING` yazıldığında `p.ToString()` ifadesi
[örnekteki](fmt_point.uxb) değerlerle `POINT(X=-7, Y=2.5, LABEL=sample)`
döndürür. Tür ve alan adları büyük harflidir. Alanların sırası bildirim
sırasıdır. Sayılar ve BOOLEAN, STR biçimini kullanır. Metin değerleri
tırnak veya kaçış eklenmeden yazılır. Virgül içeren bir değeri geri
okumak için bu gösterim kullanılmamalıdır.

```sh
python tests/r2_numeric_surface/check_format.py COMPILER RUN/format
python tests/r2_record_return/check_six.py COMPILER RUN/record
```
