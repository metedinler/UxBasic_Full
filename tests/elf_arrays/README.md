# Çok boyutlu dizilerde sınır denetimi

`axes` iki boyutta sıfırdan farklı alt sınırları, `cube` üç boyutta
yan etkili indis ifadesinin yalnız bir kez çalıştığını denetler.
`edge_guard` birinci boyutu 1'den başlayan dizinin son elemanına
yazıldığında diziyi izleyen değişkenin 73 kaldığını doğrular.

`negative/axis_read.uxb` bir önceki satıra, `negative/axis_write.uxb`
sonraki satıra taşar. `negative/axis_cancel.uxb` içinde iki geçersiz
indisin etkisi birbirini götürür. Üçünde de düzleştirilmiş adres ayrılan
belleğin içindedir. Her örnek sınır hatasıyla durmalıdır.

Linux'ta depo kökünden çalıştırın. JS ve WASM için Node.js, WASM için
ayrıca wat2wasm gereklidir.

```sh
python3 tests/turkce_ad/run_tests.py --uxb linux/run_uxb.sh \
  --test-root tests/elf_arrays --output "$(mktemp -d)/results" --engines AST MIR JS WASM
python3 tests/turkce_ad/run_tests.py --uxb linux/run_uxb.sh \
  --test-root tests/elf_arrays/negative --output "$(mktemp -d)/results" --engines AST MIR JS WASM
linux/test_elf64.sh
```
