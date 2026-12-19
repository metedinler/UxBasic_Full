# D30-23 ve S-030 — DELETE sırasında yıkıcı hataları

R2 127 ve 129 için hata yollarını sınar. Gövde hata verdiyse 41 birincil
kalır ve yıkıcının 72 hatası bir kez eklenir. Gövde başarılıysa 72
birincil olur. Doğrudan değişken, nesne alanı ve dizi hücresi boşalır.
Dizi indeksi bir kez hesaplanır. Aynı nesneye işaret eden başka bir
başvuruyu silmek yıkıcıyı tekrar çağırmaz. İç içe örnekte çocuk nesnenin
hatası ebeveynin yıkıcısından dışarı taşınır.

Aşağıdaki komutlarda derleyici sarmalayıcısını ve yeni sonuç dizinlerini
belirtin. İkinci komut yakalanmayan yıkıcı hatalarını, silinmiş nesneye
başka bir başvurudan erişimi ve 21 eski örneğin çıktılarını sınar.

```bash
bash tools/cloud_win64.sh test python3 -B tests/support/run_six_engine_parity.py \
    --compiler "$compiler" --suite tests/r2_destructor --out "$out/direct" \
    --exact-lines --response-artifacts
bash tools/cloud_win64.sh test python3 -B tests/r2_destructor/check_regression.py \
    "$compiler" "$out/regression"
```

Kalıtım zincirinde birden çok yıkıcının hata vermesi ve bellek tükenmesi
bu testlerin kapsamı dışındadır.

`transfer` alt dizini RETURN ve EXIT DO sırasında oluşan yıkıcı hatalarını
ve iki ayrı FINALLY içindeki yıkıcıların hata sırasını sınar. İlk komutu
`--suite tests/r2_destructor/transfer` ve ayrı bir sonuç diziniyle çalıştırın.
