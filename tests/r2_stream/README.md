# Sonlu I32 akışı

D30-24 örneğinde üretici bir değer parametresi alır, 1'den o sınıra
kadar ilerler ve her turda bir I32 üretir.

```basic
FUNCTION Sayilar(n AS I32) AS STREAM OF I32
    FOR i AS I32 = 1 TO n
        YIELD i
    NEXT
END FUNCTION
DIM s AS STREAM OF I32 = Sayilar(5)
DO EACH x IN s
    PRINT x
LOOP
```

Sırayla 1, 2, 3, 4 ve 5 yazılır. Üst sınır akış oluşturulurken bir
kez hesaplanır. YIELD ifadesi her öğe istendiğinde bir kez çalışır.
`s_lazy` örneği I32 üst sınırını kullanır ve iki öğeden sonra çıkar.
Böylece tüm aralık için dizi oluşturmadan erken çıkış sınanır.

Bu biçimde devam etmek için yalnızca üst sınır ve sıra numarası
gerekir. İlk tüketici akışı kullanılmış olarak işaretler. BREAK,
boş akış veya hata sonrasında ikinci tüketici `UXB_STREAM_CONSUMED`
alır. FOR EACH de bu sonlu biçimi tüketebilir.

Yalnız bir I32 parametresi, `1 TO n`, döngü sonunda tek YIELD ve
adlandırılmış yerel bir akış desteklenir. Başka türler, genel duraklatma,
birden çok YIELD, FINALLY ile kapatma, iptal, zincirleme işlemler,
akış aktarımı ve asenkron üretim henüz doğrulanmadı.

```sh
python tests/r2_numeric_surface/check_stream.py COMPILER RUN/stream
```
