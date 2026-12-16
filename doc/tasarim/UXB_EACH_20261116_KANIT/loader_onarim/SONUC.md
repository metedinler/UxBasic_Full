# Native loader test koşucusu onarımı — 17 Kasım 2026

**Sonuç:** Yalnız `tests/task_provider_completion/run_loader_contract.py` değişti. Donmuş `1c` derleyiciyle odaklı koşu **8/8** geçti. Üretim derleyicisi veya runtime kaynakları değiştirilmedi; nihai CL01 adayı henüz bu testle ölçülmedi.

## Hata ve doğru paket davranışı

Eski test, üretilen her program klasöründe altı DLL'nin de bulunacağını varsayıp hepsinin SHA256 değerini okumaya çalışıyordu. Oysa seçilen `build/runtime/codex_each_20261116` std runtime'ı C++ ve GCC çalışma katmanlarını statik bağlıyor. Bu runtime'ın gerçek haricî kapanışında `uxb_runtime.dll` ve `libwinpthread-1.dll` var; `libstdc++-6.dll` yok. Paketleyicinin kullanılmayan C++ DLL'sini kopyalamaması doğrudur. Test ise bulunmayan dosyada `FileNotFoundError` verip özet yazamıyordu. İlk ham hata `HAM_HATA_ILK.log`, değişiklik öncesi koşucu `once/run_loader_contract.py` olarak korundu.

## Düzeltme ve korunan hata sınaması

Geçerli paket testinde yalnız gerçekten üretilen DLL'ler hashlenir. Kopyalama hatasını sınamak için paket içinde gerçekten gereken DLL kilitlenir: std paketinde `uxb_runtime.dll`; C++ bağımlı pakette mevcutsa `libstdc++-6.dll`. Kilit nedeniyle kopya başarısız olunca build hâlâ hata vermelidir; hata beklentisi kaldırılmadı.

`missing_once_export` testi atlanmadı. Mevcut `native/uxb_runtime/build/uxb_runtime_full.dll` yalnız izole test paketine kopyalanır. Bu runtime'ın gerçek zinciri `uxb_runtime.dll → libtbb12.dll → libstdc++-6.dll`; TBB gerçekten `_ZSt15__get_once_callv` sembolünü içe aktarıyor. Libuv varyantı tek başına bu C++ sınamasını sağlamaz. Tam PE import envanteri `PE_IMPORT_ENVANTERI.json` dosyasındadır.

Önce full runtime ve aynı seçili import kütüphanesiyle `PRINT 42` derlenip yalnız System32 içeren PATH altında çalıştırılır; `42`, exit 0 ve gerçek C++ DLL kapanışı doğrulanır. Sonra bu geçerli paketin başka test kopyasında yalnız `_ZSt15__get_once_callv` export adı bozulur; tek gerçek eşleşme şartı korunur. Derleyici, hatayı paket doğrulamasında **`win32=127`** ile reddetmelidir. Kullandığımız mevcut full runtime eski tarihli bir loader test girdisidir; bu ölçüm onun bütün güncel dil/S030 özelliklerini desteklediği anlamına gelmez.

Mevcut full/TBB dosyaları bulunamazsa sessiz atlama veya sahte geçiş yoktur; test açıklayıcı hata verir. `--dynamic-runtime-dll` ile kullanılacak mevcut varyant açıkça seçilebilir. Kurulum yapılmaz, yüklü veya kaynak runtime DLL'leri yamalanmaz.

## Gerçek odaklı sonuçlar

| Denetim | MIR-x64 | Eski AST-x64 |
|---|---|---|
| Minimal std paket, System32 PATH, `42` | Geçti | Geçti |
| Gerekli DLL kilitli, kopya/build reddi | Geçti | Geçti |
| Gerçek dinamik C++ kapanışlı paket, `42` | Geçti | Geçti |
| Bozulmuş gerçek C++ export, `win32=127` reddi | Geçti | Geçti |

İki bozuk-export build'i de exit **14** verdi. Pozitifler gerçek program yürütmesi, olumsuzlar beklenen build reddidir; dört ret, çalışan dil özelliği sayılmadı. `py_compile` geçti. Odaklı komut `run_loader_contract.py --uxb build/compilers/codex_p12_20261116/uxb.exe --runtime-dir build/runtime/codex_each_20261116 --output .../loader_onarim/focused` idi.

Derleyici SHA256: `1c2650616d9340d31cbba3be37f0c05672f2e25a4062d3d9d9e320b20bc84b1a`. Koşucu SHA256: `29fff5fbb93014f846077fbdcb5765ac26e0ee393c30e3042b69b25b4d72dfbe`. Ek full runtime SHA256: `c4e57609d1b37064ff74c8e4d2df77b741e662b75a766be1ae7eb7713cffb617`.

Ham komutlar/çıkışlar ve DLL hash'leri `focused/summary.json`; özet `manifest.json`; konsol günlüğü `focused_runner.log` içindedir. Bu alt görev bütün model paketini veya INCDEC ile birleşik wrapper'ı yeniden çalıştırmadı. Nihai CL01 adayı kaynak sahibi tarafından yayımlandığında aynı loader denetimi ayrıca koşulmalıdır. Ana koordinasyon kayıtları ve başka çalışan işler değiştirilmedi.
