# P13-c — senkron FFI yaşam sınırı için test hazırlığı

18 Kasım 2026. **Hazırlık kaydıdır: derlenmedi, çalıştırılmadı, PASS veya hata yeniden üretimi iddiası yoktur.** Compiler/runtime production kaynağı değiştirilmedi. S-030/P13 kapanışı değildir.

## Dosyalar ve mevcut araca bağlantı

- Test DLL kaynağı: `tests/native/ffi_contract/p13c_20261118/p13c_overlap_target.c`.
- Sürücü: aynı klasörde `run_overlap.py`.
- ABI imzaları mevcut `runtime_ext/uxffi/uxffi.h` dosyasındandır: `uxffi_invoke10`, `uxffi_release_handle`, `uxffi_shutdown`, `uxffi_version`; cdecl/64-bit Windows kullanılır.
- Toolchain keşfi mevcut `runtime_ext/uxffi/build_uxffi_dll.bat` yaklaşımıyla `UXB_GCC`, ardından kurulu UCRT64 GCC yollarını kullanır. Kurulum veya production uxffi derlemesi yapmaz.
- Her koşu yeni çıktı klasörü ister. Ayrı child süreçler, süre sınırları, gerçek exit/stdout/stderr, DLL/kaynak/koşucu SHA256 kimlikleri kaydedilir. Parent, C DLL'i ctypes ile ayrıca yüklemez; aksi halde ek LoadLibrary referansı shutdown kusurunu gizlerdi.

## Dar davranış modeli

Bir senkron foreign çağrı başladıktan sonra doğrulanmış bridge-owned STRING token'ının verisi ve kullanılan DLL, foreign gövde tamamlanana dek erişilebilir kalmalıdır. Aynı anda release/shutdown istemi gelebilir. Güvenli uygulama ya istemi bekletir ya da dış kimliği kapatıp fiziksel free/unload'u son aktif çağrıya erteler. Burada yeni uXBasic public syntax veya borrowed raw pointer sahibine otomatik koruma tasarlanmıyor.

Token release'in erken başarıyla dönmesi **tek başına hata değildir**: deferred free geçerli olabilir. Bu ayrım test oracle'ında korunur.

## Üç ayrı kök vaka

1. **quiescent:** bridge, test DLL'inin döndürdüğü 2 MiB metni STRPTR üzerinden owned kopyaya çevirir. Foreign gövde gerçek pointer'dan bütün metni okur ve döner. Sonra release=1, ikinci release=0, eski token PTR çağrısında stale ret ve shutdown sonrası module detach beklenir.
2. **release_owned:** foreign gövde pointer'ı alıp Win32 event'inde bekler. İkinci Python/OS thread gerçek `uxffi_release_handle` çağrısını başlatır. Release erken dönerse sekiz aynı boy bridge-owned, farklı içerikli kopyayla yeniden kullanım zorlanır. Sonra foreign gövde serbest bırakılır ve asıl 2 MiB içeriği OS `ReadProcessMemory` ile okur. Geçersiz adres/bozulmuş içerik gerçek FAIL'dir. Release dönüşü çağrı sonuna kadar beklemişse ve stale/ikinci-release kabulü de geçmişse dar blocking-lease PASS verilir. Erken dönmüş release'e rağmen içerik sağlamsa **INCONCLUSIVE**, exit3: freed ama hâlâ committed sayfa eski baytları korumuş olabilir. Deferred-free uygulamasını kesin kabul etmek için ileride fiziksel free/lease sayacı test kancası veya eşdeğer allocator kanıtı gerekir; oracle gevşetilmez.
3. **shutdown:** hedef DLL yalnız uxffi cache referansıyla yüklüdür. Foreign gövde beklerken ikinci thread shutdown başlatır. DLL'in `DllMain(DLL_PROCESS_DETACH)` bildirimi dış Win32 event'ine yazılır. Foreign gövdeye devam izni verilmeden detach görülürse deterministik FAIL; child, serbest bırakılmış DLL koduna geri dönmeden sona erer. Güvenli yolda gövde istekten sonra veriyi okuyup döner; shutdown tamamlanır ve detach gözlenir. Deferred unload ile erken shutdown dönüşü de, modül gerçekten çağrı boyunca korunuyorsa kabul edilir.

Thread başlaması, native gövdeye girilmesi, mutation isteği, mutation dönüşü, devam izni ve foreign dönüş ayrı zaman damgalarıdır. Gövdeye giriş için Win32 event rendezvous vardır; 0,5 saniyelik mutation gözlem penceresi bir zamanlama garantisi veya bütün olası yarışların tüketildiği iddiası değildir. Normal yol 10 saniyelik native bekleme, 3/4 saniyelik ana sınırlar ve 20 saniyelik parent child sınırıyla sonlanır. Native AV/çocuk crash'i de PASS değildir; exit ve eksik child sonucu hamda görünür.

## Çalıştırma örnekleri — henüz uygulanmadı

Repo kökünden, yeni ve kullanılmamış çıktı yollarıyla:

```powershell
python tests/native/ffi_contract/p13c_20261118/run_overlap.py --build-target --out build/tests/p13c_target_20261118_a
python tests/native/ffi_contract/p13c_20261118/run_overlap.py --ffi bin/uxffi.dll --target build/tests/p13c_target_20261118_a/p13c_overlap_target.dll --case quiescent --out build/tests/p13c_quiescent_20261118_a
python tests/native/ffi_contract/p13c_20261118/run_overlap.py --ffi bin/uxffi.dll --target build/tests/p13c_target_20261118_a/p13c_overlap_target.dll --case release_owned --out build/tests/p13c_release_20261118_a
python tests/native/ffi_contract/p13c_20261118/run_overlap.py --ffi bin/uxffi.dll --target build/tests/p13c_target_20261118_a/p13c_overlap_target.dll --case shutdown --out build/tests/p13c_shutdown_20261118_a
```

`--ffi` mevcut sabit adayın gerçek DLL yoluna çevrilmelidir; örnekte `bin/uxffi.dll` olması onun güncel veya kabul edilmiş olduğu anlamına gelmez. `--case` verilmezse üç child ayrı süreçte yürütülür. Exit0 bütün seçili ölçümlerin kabulü, exit1 gözlenen başarısızlık, exit2 setup sorunu, exit3 yetersiz allocator-lifetime kanıtıdır. Bağımlı DLL kimliklerini ayrıca aday manifestine bağlamak doğrulama sahibinin görevidir; bu hazırlık bağımlılıkların tamamını hash'lediği iddiası taşımaz.

## Kalan kapsam

Bu harness tek başına async retained callback, foreign allocator eşleştirme, core CLASS generation/pin, bütün borrowed raw pointer sahipleri veya her reentrant callback yolunu kanıtlamaz. Global mutex'i bütün foreign çağrı boyunca tutan bir çözümün deadlock riski ayrıca recursive/callback testleriyle ölçülmelidir. Hazırlayan ajan build/test çalıştırmadı; doğrulama tek test sahibi tarafından koordine edilir.


## 18 Kasım: ölçülen alt sorun çözüldü

İlk bölümlerdeki “henüz çalıştırılmadı” açıklaması tarihsel kayıttır. Testler artık gerçek Windows süreçlerinde çalıştırıldı.

Sorun şuydu: bir kütüphane metni kullanırken başka bir işlem metni silebiliyor veya kütüphaneyi kapatabiliyordu. Artık silme isteği, yeni kullanımı hemen engelliyor; çalışan çağrının kullandığı veri ise çağrı bitince bırakılıyor. Kütüphane de son çağrı bitmeden kapanmıyor. Kapanma sırasında güvenle verilemeyecek yeni bir pointer veya metin sonucu için açık hata dönüyor.

Sonuçlar:

- Altı silme, kapanış, hatalı çağrı ve geri çağırma senaryosu ölçümlü DLL ile geçti. Çağrı sürerken bir kullanım kaydı vardı; çağrı bitince kullanım, bekleyen silme ve sahipli tampon sayıları sıfırlandı.
- Normal DLL ile beş senaryo geçti. Altıncı senaryoda veri doğruydu; fakat ölçüm kancaları olmadığı için fiziksel bırakma tek başına kanıtlanamadı. Aynı kaynak ve derleme girdileriyle hazırlanan ölçümlü eş bu eksik kanıtı sağladı. Normal testin “belirsiz” sonucu gizlenmedi.
- Altı veri türü ve çağrı uyumluluğu kontrolü geçti. On argümanın toplamı 55, kayan nokta sonucu 7,5 oldu; metin kopyası ve eski tanıtıcının reddi korundu.
- Gerçek derleyiciyle son paket 6/6 geçti. AST ve MIR süreçlerinin doğru yeni DLL’i yüklediği, yüklenen dosyanın tam yolu ve sürümüyle doğrulandı.

Kurulu `bin` ve `dist` dosyaları değiştirilmedi. Yeni DLL çifti `build/runtime/ffi_lease_20261118` altında; test edilen derleyici ve DLL birleşimi `build/compilers/codex_ffi_lease_20261118` altında tutuluyor. Normal DLL’in sekiz mevcut dış işlevi ve API 131 sözleşmesi aynı kaldı.

Python 3.12’nin önceden yüklediği farklı `libffi` dosyası bir float testini yanıltıyordu. Aynı eski derleyici DLL’i, yerel C programında ve doğru bağımlılığı kullanan mevcut Conda Python’unda 7,5 verdi. Bu nedenle derleyicide olmayan bir float hatası için yama yapılmadı.

Bütün dosya kimlikleri ve ham sonuçlar: [son doğrulama](UXB_P13_20261118_KANIT/P13C_FFI_BITIS_DOGRULAMA.json). Doğrulama SHA256: `31ab2cfe4c0f56fcc81155bc707bde37931f9a140ae10dc43244424fee0ea905`.

Bu kabul genel S-030’u kapatmaz. S-380 mutlak DLL yolu farkı, dışarıya ait ham pointer’lar, sonradan çalışacak geri çağırmalar, DLL başlangıcındaki yeniden giriş, sınıf belleği ve kayıt sonucu işleri ayrı açık maddelerdir.
