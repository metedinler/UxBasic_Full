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

## JS ve WASM

`MAIN` içinde kaynağı belirlenebilen modül değişkenleri ve sabit sınırlı
tek boyutlu diziler için I8/U8, I16/U16, I32/U32, I64/U64, F32 ve F64
okuma ve yazma genişliği öğeyle aynı olmalıdır. `lane_*` testleri bit
desenini, adres adımını ve komşu öğenin korunmasını sınar. İşaretçi
değişkeninin adresi karşılaştırılabilir. `MEMCOPY` ve `MEMFILL` bir,
iki veya dört baytlık tamsayı öğeleri destekler. Kopyada kaynak ve hedef
türü eşleşmelidir. `copy_*` testleri örtüşen aralıkları da kapsar.
Adresler modüle göredir. Bellek işlemleri asıl değişkene
veya diziye erişir. `direct` her iki yönde değişiklik görünürlüğünü,
`rebind` aynı blokta işaretçinin başka bir değişkene bağlanmasını ve
`unsigned` eksi birin işaretsiz dört bayt olarak okunmasını sınar.

```powershell
python tests/r2_address/check_web_bounds.py bin/uxb.exe build/address-bounds
```

Sınırdan önceki ve sonraki adresler ile hizasız adresler için gerçek
Node yürütmesinde `UXB_ADDRESS_RANGE` gerekir. Ham sayısal adres
kullanıldığında derleyici hedefe özgü NATIVE reddi vermelidir. Bu
denetimler yalnızca JS ve WASM için geçerlidir.

## SADD

JS ve WASM metin okumalarında aynı UTF-8 tamponunu kullanır. İlk
sıfır baytı dahil okuma geçerlidir. Sınır testinde metnin öncesi ve
sonlandırıcıdan sonrası reddedilir. Web hedeflerinde metin adresine
yazma desteklenmez. Betik 16 sayısal adres, 8 metin, 20 genişlik ve 10 blok denetimi çalıştırır.

`tests/sadd_model` örnekleri boş metni, sabiti, metin değişkenini,
sıfır baytına kadar taramayı, iki ve dört baytlık okumaları, adres
eşitliğini ve `çĞ` metninin UTF-8 baytlarını kapsar.
