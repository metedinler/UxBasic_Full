# DECORATOR sınıf etiketleri

```basic
CLASS Sample
    DECORATOR Audit("demo", 12, TRUE, -3)
    DECORATOR LocalOnly
    DIM amount AS I32
END CLASS
```

Etiketler derleme zamanında okunur. Her etiketin sınıfı, adı, erişim
düzeyi ve sıralı bağımsız değişkenleri AST'de ve MIR modülünde korunur.
MIR JSON içindeki `class_decorators` alanı yalnızca etiketi olan modüllerde
bulunur. Etiketlerin ve sınıfların isimleri büyük harfe çevrilir. Metin
değerleri olduğu gibi aktarılır.

Bu ilk sürüm sayısal, BOOLEAN ve STRING sabit değerleri kabul eder.
Bir değişken veya işlev çağrısı verilirse derleyici
`UXB_DECORATOR_LITERAL` bildirir. Adaş bir kullanıcı işlevi yalnızca
program açıkça çağırırsa çalışır. Örneklerdeki etiketler bir çalışma
zamanı çağrısı veya otomatik kod üretimi eklemez.

```sh
python tests/r2_numeric_surface/check_decorator.py COMPILER RUN/decorator
```

Testler tüm motorlarda AST etiketlerini ve çıktı satırlarını, MIR üreten
beş yolda ayrıca modülün etiketlerini denetler. Geçersiz etiketlerde
tanı ve çıkış kodu birlikte denetlenir.
