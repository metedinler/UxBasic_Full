# OPTION OF I32 ve WHILE LET

```basic
FUNCTION ReadAt(i AS I32) AS OPTION OF I32
    IF i >= 3 THEN RETURN NONE
    RETURN Some(i - 1)
END FUNCTION
DIM pos AS I32 = 0
WHILE LET Some(item) = ReadAt(pos)
    PRINT item
    pos = pos + 1
ELSE
    PRINT "done"
WEND
```

Beklenen sıra `-1`, `0`, `1`, `done`. Sıfır da geçerli bir değerdir.
Her turda önce kaynak değerlendirilir. Değeri olmayan son turda aynı
sonuç kullanılır. BREAK doğrudan döngüden çıkar. CONTINUE yeni bir
kaynak değerlendirmesi yapar.

Döngünün gövdesindeki ad yalnızca başarılı eşlemede bağlıdır. Kaynak,
ELSE ve döngüden sonraki kod dıştaki ada erişmeye devam eder. Derleyici,
kullanıcının tanımladığı Some işlevini korur.

D30-20 için ilk kapsam I32 değerli OPTION ile sınırlıdır. Değer
varsa alt sözcük 1, üst sözcük işaretli I32 değeridir. NONE için
her iki sözcük sıfırdır. Yük taşımayan varsayılan OPTION davranışı
korunur. Başka yük türleri, Ok ve Err, ELSE LET ve RESULT ile kurucu
eşleştirme ayrıca ele alınmalıdır.

```sh
python tests/r2_numeric_surface/check_while_let.py COMPILER RUN/while_let
```
