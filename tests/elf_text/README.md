# Skaler metin testleri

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
