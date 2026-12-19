# Grafemleri döndürme ve kaydırma

[graphemes.bas](../../libsx/uxstringx/graphemes.bas) kütüphanesindeki
iki işlem, metni Unicode 17'nin genişletilmiş grafem kümelerine göre ayırır.
Örneğin `é` harf ve birleştirici işaretten oluşur. Birlikte taşınırlar.

```basic
INCLUDE "graphemes.bas"
DIM textValue AS STRING = "é🇹🇷👩🏽‍💻"
PRINT StringX.RollGraphemes(textValue, 1)
PRINT StringX.ShiftGraphemes(textValue, -1, ".")
PRINT textValue
```

```text
👩🏽‍💻é🇹🇷
🇹🇷👩🏽‍💻.
é🇹🇷👩🏽‍💻
```

Pozitif uzaklık sağa, negatif uzaklık sola taşır. Döndürmede taşan
kısım diğer uçtan girer. Kaydırma, boşalan konumları verilen tek grafemle
doldurur. Dolgu boşsa veya birden çok grafem içeriyorsa
`THROW UXB_GRAPHEME_FILL` üretilir. İşlemler yeni bir metin döndürür.
Girişte belirlenen sınırlar kullanılır. Sonuçtaki yeni komşular Unicode
kurallarına göre yeniden birleşebilir. Normalleştirme uygulanmaz.

```sh
python tests/r2_numeric_surface/check_graphemes.py COMPILER RUN/graphemes
```

Bu kütüphane mevcut FOR EACH ve LEN(GRAPHEME, ...) davranışını kullanır.
Uzun bir grafemin her uzantısında o grafem yeniden sayılır. Çok uzun
birleştirici diziler için doğrusal süre garantisi yoktur.
