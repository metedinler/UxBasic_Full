# Series

`INCLUDE "series.bas"` ile [kütüphaneyi](../../libsx/uxcollections/series.bas)
kaynağa ekleyin. Her işlem bağımsız LIST OF I32 döndürür. Pozitif miktar
değerleri büyük indekslere taşır. Roll sınırı aşanları başa sarar, Shift
boşalan yerlere açıkça verilen dolgu değerini koyar.

```basic
DIM xs AS LIST OF I32 = [1,2,3,4,5,6]
DIM a AS LIST OF I32 = Series.Roll(xs, 1)
DIM b AS LIST OF I32 = Series.Shift(xs, -1, 0)
DIM c AS LIST OF I32 = Series.Roll2D(xs, 2, 3, 1, 0)
DIM d AS LIST OF I32 = Series.Shift2D(xs, 2, 3, 1, -1, 9)
```

Satır sıralı iki boyutlu veride 0 ve -2 satır, 1 ve -1 sütun eksenidir.
Şekil uyuşmazlığı UXB_SHAPE_MISMATCH, geçersiz eksen UXB_AXIS_OUT_OF_RANGE
üretir. Bu girişler LIST OF I32 içindir. Genel tensör tutamacı, F64,
grafemler ve operatör yüklemesi bu sürümün dışındadır.

`python tests/r2_numeric_surface/check_series.py bin/uxb.exe build/series`
