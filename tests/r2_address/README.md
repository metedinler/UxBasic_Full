# S-330 ve S-081 — değişken adresi

`identity` aynı değeri taşıyan iki değişkenin farklı adreslerde olduğunu,
`@x` ile `VARPTR(x)` eşitliğini ve atama sonrasında adresin değişmediğini
sınar. `scalar` adres üzerinden okur, yazar ve değişkeni yeniden okur.
`element` alt sınırı 5 olan dizide tek indeks değerlendirmesini, dört
baytlık I32 adımını ve komşu elemanın korunmasını sınar.

Her deneme için boş bir çıktı dizini kullanın. İkinci komut ilk komutun
ürettiği AST ve kanonik MIR dosyalarını kullanır. JS veya WASM yürütmesi
başarısız olsa bile bu dosyalar incelenebilir.

```powershell
python tests/support/run_six_engine_parity.py --compiler bin/uxb.exe --suite tests/r2_address --out build/address --exact-lines --engines AST MIR AST-x64 MIR-x64 JS WASM
python tests/r2_address/check_address.py bin/uxb.exe build/address
```

Dört alt hedefin her birinde `identity` için dört VARPTR düğümü ve
sırayla X, X, Y, X üzerinde dört MIR_VARPTR komutu gerekir. Kontrol
betiği sayı, toplam, iç içe adres alma ve metin sabiti için de altı
motorda ortak ret tanısını arar. IR kanıtı, çalıştırma sonucu yerine
geçmez.
