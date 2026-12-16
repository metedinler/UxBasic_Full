# Tek boyutlu kayıt dizilerinde REDIM

grow ve local_rows, I32/F64/I32 alanlarını alt sınırı 2 olan dizide
sınar. PRESERVE sonrası önceki alanlar korunur ve eklenen kayıt sıfırdır.
PRESERVE olmadan yeniden ayırmada eski değerler silinir.

resize_call iki alanı BYREF ile aktarır. Çağrı içinde dizi büyüdüğünde
iki sonuç da yeni veri bloğuna yazılmalıdır. negative/shrink aynı elemanı
kaldırır. Geri yazma sınır hatası vermeli ve UNREACHABLE yazılmamalıdır.

Linux deposu kökünden, Node.js ve wat2wasm PATH üzerindeyken çalıştırın.

```sh
python3 tests/support/run_six_engine_parity.py --compiler linux/run_uxb.sh --suite tests/record_resize --out /tmp/record-results --engines AST MIR JS WASM
python3 tests/byref_resize/check_shrink.py linux/run_uxb.sh --source tests/record_resize/negative/shrink.uxb
```

strings yerel dizide iki metin alanını küçültme, büyütme ve sıfırlama
boyunca izler. Silinen metinler dizi yeniden büyüyünce geri gelmemelidir.
shift alt sınırı iki yönde değiştirir ve dizinin yanındaki bağımsız
kaydın alanının korunmasını denetler. Testler çıktı karşılaştırır.
Bellek sızıntısını ölçmezler.
