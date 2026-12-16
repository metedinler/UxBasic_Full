VAL doğrudan karşılaştırma adaptörü — 18 Kasım 2026

Bu adaptör hazırlanırken derleme veya test çalıştırılmadı. Çalıştırma tek doğrulama sahibine aittir.

Depo kökünden, daha önce var olmayan bir çıktı klasörü seçerek:

```powershell
python tests/tip_p0_p1_20261118/run_val_reference.py --out build/tip_p0_val_reference_attempt01
```

Varsayılan araçlar: `C:/msys64/ucrt64/bin/gcc.exe`, depodaki `tools/FreeBASIC-1.10.1-win64/fbc64.exe` ve PATH üzerindeki Node. Gerektiğinde `--gcc`, `--fbc`, `--node` verilebilir. Süre sınırı her alt işlem için 180 saniyedir; `--timeout` ile değiştirilebilir. Mevcut çıktı klasörünün üzerine yazılmaz. Boş disk 256 MiB altına düşerse durur.

Yapılan işler:

1. Claude'un korunmuş `tests/claude_val_ref_20261117/uxb_val_ref.c` dosyasını Windows DLL olarak derler, `ctypes` ile yalnız Mode1 çağırır. Referansın üretim ayrıştırıcısıyla algoritma kökeni ortaktır; bağımsız bir sayısal doğruluk ispatı değildir.
2. Korunmuş `js/gen_inputs.py` betiğini çıktı klasöründe çalıştırır; beklenen 220041 satır değişirse durur. Ayrıca boş metin ve 0–31/127 kontrol karakterlerini başta/ortada/tek başına sınayan 100 girdi oluşturur.
3. `val_fb_probe.bas` küçük sürücüsünü derler. Üretim compiler'ını derlemez. Her girdi UInt32 little-endian bayt uzunluğu ve ham UTF-8 baytlarıyla taşınır. Böylece LF, CR, NUL ve boş metin kaybolmaz. Tek kayıt üst sınırı 1 MiB'dir. FB çıktısındaki F64 bitleri, radix bayrağı ve I64 radix bitleri C referansıyla tam karşılaştırılır; FB NaN bitleri normalleştirilmez.
4. Gerçek `js_runtime_embedded_generated.fbs` ve `wasm_value_runtime_generated.fbs` dosyalarındaki FB dizgilerini salt okunur çözer, her birinden `uxbVal` gövdesini çıkarır. Üretilen küçük test kaynakları bu klasörün `generated/<unique-run>/` altındadır. Korunmuş `js/jsparity.js` ile Node'da aynı girdileri yürütür. Bu mevcut sürücü yalnız NaN bitlerini kanonikleştirir; diğer F64 bitleri tam karşılaştırılır.
5. Komutlar, çıkış kodları, ham stdout/stderr dosyaları, corpus/binary girişler, referans çıktıları, araç/kaynak SHA256 değerleri ve fark örnekleri çıktı klasöründe korunur. `summary.json` ilgili üretim ve test girdilerinin önce/sonra hash'lerini karşılaştırır; değişiklik varsa kabul geçersiz sayılır.

`PASS_DIRECT_HELPERS_ONLY`, yalnız bu doğrudan yardımcılar ve bu corpus için parite demektir. Compiler CLI, sabit katlama, bütün motor dispatch'i, gerçek WASM modülü/ABI, native CPP ayrıştırıcı çalıştırması ve diğer dönüşüm aileleri bu adaptörle kanıtlanmaz. Eski `patched_body.inc` kullanılmaz ve eski Linux sonuçları yeni Windows kanıtı sayılmaz. Genel S-030 kapanışı iddia edilmez.

FB sürücüsünün eski satır-dosyası kullanımı korunur: `val_fb_probe.exe <text-file>`. Yeni kullanım: `val_fb_probe.exe <length-prefixed-file> --binary`. Hatalı/kısa başlık için çıkış4, 1 MiB sınırını aşan kayıt için çıkış5, eksik gövde için çıkış6 verir. Bu wire için genel platform endian iddiası yoktur; Windows x64 hedeflenir.
