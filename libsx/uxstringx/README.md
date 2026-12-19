# StringX

`stringx.bas` dosyasını projenin kaynak dizinine ekleyin. Altı motor
da aynı uXBasic kodunu kullanır. Yerel DLL veya Node izni gerekmez.

```basic
INCLUDE "stringx.bas"
PRINT StringX.ReplaceAll("a::b", "::", "/")
DIM parts AS LIST OF STRING = StringX.Split("a::b", "::")
PRINT LISTGET(parts, 1)
```

ReplaceAll soldan sağa çakışmayan eşleşmeleri değiştirir. Ürettiği metni
yeniden aramaz. Boş arama metninde girdiyi aynen döndürür. Split baştaki,
sondaki ve art arda gelen boş alanları korur. Boş ayraçta tüm girdiyi
tek eleman olarak döndürür. Arama düz metinle ve büyük küçük harf ayrımıyla
yapılır. Bu işlevler düzenli ifade işlemez.

```sh
python tests/r2_numeric_surface/check_stringx.py "$UXB_WRAPPER" build/stringx
```
