# S-227 kayıt dönüşleri

```sh
python tests/r2_record_return/check_six.py COMPILER RUN/record
```

Bir kayıt döndüren FUNCTION, çıktı alanları BYREF ile aktarılan bir
SUB olarak yürütülür. DIM içinde ilk değer verildiğinde önce hedefin
bellek alanları kurulur. Ardından bu alanlar çağrıya verilir. Kaynak
çağrının eski ifade düğümü tekrar bir değer olarak okunmamalıdır.

Testler önceden var olan örnekleri altı yolda aynı tam satırlarla
karşılaştırır. İç içe alanlar, iki boyutlu dizi, aynı ifadede iki sonuç,
FINALLY ve THROW dahil edilir. Geçici kaydın BYREF olarak geçirilmesi
ve farklı TYPE adına atama ayrı tanılarla reddedilmelidir.

Dosya adı `negative_nested_array_field` olarak kalan eski örnek,
önceki PowerShell testindeki gibi sıfırla başlatılmış alanın okunmasını
sınar. Başarılı programlar arasındadır.

Kopyalama ve dönüş parametrelerinde bir ya da iki sabit, negatif olmayan
aralık açılır. Önceki tek boyut üst sınırı olan 1025 eleman, iki boyutta
eleman sayılarının çarpımına uygulanır. Son indis en hızlı değişir.

* `nested_offset` sıfırdan başlamayan aralıkları, kaydın ilk alanından
  sonra gelen diziyi ve her elemandaki iki bağımsız alanı doğrular.
* `negative_product` 33 × 33 eleman için açılımı reddeder.
* `negative_member` içteki I32 alana STRING atanmasını reddeder.
* `blank_bounds` hiçbir eleman yazılmadan önce alt sınırın dışına
  erişimi dener. Altı motor da çalışma zamanında hata vermelidir.
