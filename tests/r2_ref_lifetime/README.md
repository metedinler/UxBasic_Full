# KAPSAM-172, E-012 ve E-018 — Yerel dizilerin ömrü

Otomatik yerel diziye veya yerel kayıt alanına bağlı REF değeri,
sahibinden uzun yaşayan genel değişkene, BYREF parametresine veya
dönüş değerine aktarılamaz. Yordam içi kullanım geçerlidir. Koşulsuz
yeniden bağlama eski bağı değiştirebilir. Daha önce alınan kopya
kendi sahibine bağlı kalır.

Win64 derleyici sarmalayıcısı için compiler değişkenini ve yeni bir
sonuç klasörü için out değişkenini tanımlayıp depo kökünden çalıştırın.

```bash
bash tools/cloud_win64.sh test python3 -B tests/support/run_six_engine_parity.py \
  --compiler "$compiler" --suite tests/r2_ref_lifetime --out "$out/positive" \
  --response-artifacts --exact-lines
bash tools/cloud_win64.sh test python3 -B tests/r2_ref_lifetime/check_negative.py \
  "$compiler" "$out/negative"
```

Olumlu örneklerde çıktı ve çıkış kodu karşılaştırılır. Olumsuz örnekler
her hedefte anlamsal ret, doğru sahip adı ve kaçış satırını gerektirir.
Eski kayıt alanı örnekleri tests/r2_ptr_ref klasöründen okunur. Dolaylı
çağrılar ve GOTO ile oluşabilecek bütün akışlar burada sınanmaz.
