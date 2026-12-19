# MIXIN ve USES

```basic
MIXIN Doubles
    METHOD Twice(n AS I32) AS I32
        RETURN n * 2
    END METHOD
END MIXIN
CLASS Counter USES Doubles
END CLASS
DIM c AS Counter = NEW Counter()
PRINT c.Twice(21)
```

Bir şablon alan ve metot bildirir. Doğrudan NEW ile oluşturulamaz.
Sınıf başlığında veya gövdesinde USES yazılabilir. MIXIN ile birden
fazla şablon alınabilir ve sınıfın EXTENDS tabanı korunur. Alanlar her
nesnenin kendi yerleşiminde tutulur.

İki şablon aynı adlı genel metodu sağlıyorsa türetilen sınıfın
gövdesinde PREFER Blue.CodeValue ile Blue seçilebilir. RENAME
Blue.CodeValue AS SeaCode iki uygulamayı ayrı adlarla çağırır.
EXCLUDE Red.CodeValue ile Red üzerindeki ad çıkarılır. Bunlar şablon
bileşimi örnekleridir. Özel alanı dışarı açmak, çoklu fiziksel taban
ve SUPER yolları bu testlerin kapsamı dışındadır.

```sh
python tests/r2_numeric_surface/check_mixins.py "$UXB_WRAPPER" build/mixins
```

Çıktıdaki mixins.tsv yalnız bu beş satırı ölçer. Diğer dil özelliklerinin
sonuçları önceki derlemeden bu dosyaya aktarılmaz.
