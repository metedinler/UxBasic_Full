# Metin ve STRING dizisi testleri

- `alias_text` iki BYREF ve bir değer parametresine aynı değişkeni verir.
  Değer parametresi A kalır. Ortak değişken A12 olur. Son atama kendisinedir.
- `stack_text` altı tamsayıdan sonra gelen iki metin argümanını sınar.
- `grow_text` BYREF güncellemesi ve metin dönüş değeri kullanır.
- `loop_text` yüz çağrı boyunca yerel ve geçici metinleri değiştirir.
- `copy_text` bir kopyanın özgün değişken değiştiğinde korunduğunu sınar.
- `relations` altı karşılaştırma, boş metin ve birleştirme içerir.
- `utf_bytes` iki Unicode karakteri için altı UTF-8 baytı bekler.
- `service_names` ve `grow_text` içindeki Capital, suffix ve metin
  sabitleri web hedeflerinde yerel hizmet olarak yorumlanmamalıdır.

Linux deposunda çalıştırmak için

```sh
python3 tests/turkce_ad/run_tests.py --uxb linux/run_uxb.sh \
  --test-root tests/elf_text --output "$(mktemp -d)/results" --engines AST MIR JS WASM
linux/tests/check_text.sh
```

## Sıfır baytları ve sınırlar

- `binary_scalar` ve `binary_copy` gömülü sıfırı, sonrasındaki baytları,
  kopyalama ve karşılaştırmayı denetler. `src` normal bir parametredir.
- `dynamic_slice` metnin içindeki sıfırı değişken uzunluklu RIGHT ve MID
  ile okur. `clip_slice` on bayt istendiğinde üç baytlık kaynağın dışına
  çıkılmadığını sınar. LEN gerçek uzunluğu vermelidir.
- `negative` geçersiz CHR değerleri, boş ASC girdisi ve negatif MID
  uzunluğu için hata bekler.

```sh
python3 tests/turkce_ad/run_tests.py --uxb linux/run_uxb.sh \
  --test-root tests/elf_text/negative --output "$(mktemp -d)/results" --engines AST MIR JS WASM
```

`byte_transform` iç sıfırı koruyarak ASCII harf dönüşümü, boşluk kırpma,
SPACE ve STRING işlemlerini sınar. `tests/native_nul` altındaki
`literal_bytes` ise doğrudan kaynak dosyasına yazılmış sıfır baytı içerir.

## Tek boyutlu STRING dizileri

- `preserve_text` alt sınırı değiştirir, diziyi daraltır ve son olarak
  PRESERVE olmadan sıfırlar. Gömülü sıfır metni kesmemelidir.
- `grow_array` BYREF çağrısı sırasında diziyi büyütüp indeks değişkenini
  değiştirir. Güncelleme ilk seçilen mantıksal hücreye gitmelidir.
- `forward_text` alt sınırı 3 olan bir diziyi yordam parametresinden
  değiştirir. Birleştirmede dördüncü indeksin metni kullanılmalıdır.
- `local_text` yerel dizi yok edildikten sonra işlevin döndürdüğü
  metnin geçerliliğini ve STR ile negatif sayı ve sıfır dönüşümünü sınar.

## Sınıf alanlarında metin

- `two_fields` iki nesnenin iki ayrı STRING alanını ve parametre alan bir
  yöntemi sınar. Kaynak alan değişince önceki kopya değişmez. İki nesne
  de silindikten sonra saklanan yöntem sonucu hâlâ `AB!` olmalıdır.
- `delete_text` aynı nesneyi iki farklı değişken üzerinden siler.
  Yıkıcı her nesne için bir kez çağrılır. Yıkıcı kendi alanını okuyabilir.
- `tests/native_nul/fields.uxb` içinde uzunluğu 3 olan metin A, sıfır ve B
  baytlarını içerir. Alan değiştirildikten ve nesne silindikten sonra
  kopyanın uzunluğu yine 3 olmalıdır.

`mixed_fields` aynı sekiz bayt içinde dört ayrı tamsayı alanını sınar.
İşaretli alanların negatif değerleri ve işaretsiz alanların üst bitleri
korunmalıdır. Ardından gömülü sıfır içeren STRING, F32 yöntem sonucu,
negatif I32 ve 32 bit sınırını aşan I64 denetlenir.

`unsigned_fields` yan yana iki U32 alanına 4294967295 ve 2147483648
yazar. Üçüncü alandaki U64 değeri 18446744073709551615 olarak okunmalıdır.
Son I64 alanı -9223372036854775807 değerini kayıpsız taşımalıdır.
