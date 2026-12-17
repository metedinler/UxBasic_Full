# Dizi elemanlarının BYREF aktarımı

KAPSAM-027 ve B1M için örnekler. B1M, dizi elemanı gibi bir bileşik
argümanın değerini çağrıdan önce alır ve sonucu dönüşte geri yazar.
Düz değişkenlerin ortak adres davranışı için `tests/byref_visibility` kullanılır.

- `once` ve `method_once` sayaçla indisin bir kez hesaplandığını, doğru
  elemanın güncellendiğini ve komşuların korunduğunu sınar.
- `method_repeat` aynı elemanı iki parametreye geçirir. İlk parametre 3,
  ikincisi 4 olur. Metot 3 döndürür. Sıralı geri yazma sonunda eleman 4 olur.
- `local_array` yerel dizinin sıfırdan farklı alt sınırını sınar.
- `forward_array` bir dizi parametresinin F64 elemanını başka rutine geçirir.
- `single` F32 hücrelerinin ve bağımsız F32 değişkenin güncellenmesini sınar.

Linux deposunda derlenmiş uxb, WABT ve Node.js ile çalıştırma

```sh
python3 tests/support/run_six_engine_parity.py --compiler linux/run_uxb.sh \
  --suite tests/byref_elements --out "$(mktemp -d)/results" --engines AST MIR JS WASM
```

Windows için derleyici yolunu değiştirin ve motorlara AST-x64 MIR-x64 ekleyin.

`grid` ve `grid_count` iki boyutlu sabit dizinin bir elemanını metoda
aktarır. Boyutların alt sınırları farklıdır. İkinci örnekte sayaç iki
indis için toplam iki kez artmalıdır.

- `index_snapshot` içinde yordam indisi 1'den 2'ye değiştirir. Sonuç
  ilk elemana yazılır. Ekranda sırasıyla 14 ve 0 görünür.
- `resize_snapshot` içinde yordam hem indisi hem dizinin alt ve üst
  sınırlarını değiştirir. Geri yazma yeni dizide 2 numaralı elemana
  yapılır. Çıktı sırasıyla 10, 120, 30 ve 3 olur.
