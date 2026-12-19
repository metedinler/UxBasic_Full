# Tür kimliği ve boş tutamaçlar

S-154 ve S-386 için iki düzeyde test yapılır.

```bash
python tests/r2_numeric_surface/check_handles.py bin/uxb.exe build/handle-check
```

Dört program FUNCTION_PTR, DLL_HANDLE, JS_OBJECT ve WASM_EXTERNREF
değişkenlerinin varsayılan boş değerini, aynı türden kopyasını, yordam
parametresini, ISTYPE sonucunu ve NONE atamasını altı motorda karşılaştırır.
Her örnekte AST tür bildirimleri ve beş MIR imzası denetlenir. Sayı
ataması, türler arası örtük atama, sayısal işlemler, uyumsuz karşılaştırma
ve C ABI alanı ayrı tanılarla reddedilir.

`registry.bas` bir FreeBASIC birim testidir. Derleyicinin Win64 derleme
komutunda ana kaynak olarak bu dosyayı, ana modül olarak `registry`
adını kullanın. Program gerçek kayıt tablosunda adın tür kimliğine ve
tekrar ada dönüşünü, aynı adın aynı yuvaya dönmesini, altı ayrı
kimliği, bellek boyutu, hizalama ve eleman adımını denetler.
FILE_HANDLE kanal numarası dört bayttır. Diğer beş Win64 saklama alanı
sekiz bayttır. Geçersiz bir tür adı ile geçersiz tablo indisi reddedilir.

Bu testler DLL edinme ve kapatma, canlı işlev çağrısı, JS nesnesi
edinme veya WebAssembly externref ömrü için kanıt sağlamaz. Bu yüzden
bu dört öğe 490 satırlık yürütme matrisinde açık kalır.
