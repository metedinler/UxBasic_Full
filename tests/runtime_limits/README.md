# Daybreak sonrası çalışma zamanı sınırları

Bu değerler derleme zamanında değiştirilebilen geçici kaynak bütçeleridir.
Yeni dil sözdizimi veya hedef sözleşmesi tanımlamazlar.

| Makro | Varsayılan | Kapsam |
| --- | ---: | --- |
| UXARCHIVE_MAX_ENTRIES | 4096 | Sayım ve çıkarma başına kayıt |
| UXARCHIVE_MAX_BYTES | 256 MiB | Çıkarma başına toplam mantıksal dosya boyutu |
| UXARCHIVE_MAX_MS | 30000 | Sayım ve çıkarma başına milisaniye |
| UXCOMPRESS_MAX_OUTPUT | 64 MiB | Zstandard açma çağrısı başına çıktı |
| UXHTTP_MAX_RESPONSE | 16 MiB | Aktarım başına bellekte biriken yanıt |

Arşiv sınırı başlıkta bildirilen boyut ile okunan blokların bitiş
konumlarının büyüğünü hesaba katar. Dizin ve normal dosya desteklenir.
Bağlantılar ve özel dosyalar reddedilir. Süre başlık ve veri blokları
arasında denetlenir. Bir kütüphane çağrısını zorla kesmez. Başarısız
işlem daha önce yazılmış dosyaları geri almaz. Boş geçici dizine açın
ve yalnız başarılı sonucu kullanın.

QuickJS, JsRuntimeTimeLimitMs ile tanımlanan bütçeyi bütün işlem boyunca
paylaşır. Sıfır önceki gibi sınırı kapatır. Kesme denetimi QuickJS
tarafından yapılır. Bekleyen yerel G/Ç işlemini durdurmaz.
FFI testinde iki kullanılabilir yuva vardır. Üretim tablosu ve ABI 131
korunur. Test tablo doluyken yerel çağrının çalışmadığını, kopyalanan
metnin serbest bırakıldığını ve eski kimliğin reddedildiğini doğrular.

## Koşum

Depo kökünden çalıştırın. Yerel C denetimi libarchive, libzstd ve
libcurl geliştirme paketlerini kullanır. HTTP için yerel dosya aktarır.

```sh
python3 -B tests/runtime_limits/check_limits.py
```

Windows x64 için CCWIN MinGW derleyicisidir. libffi dizini include ve
lib içermelidir. Zstandard, libarchive ve Schannel kullanan libcurl
statik olarak kendi kaynak ağaçlarında derlenmiştir. Bu koşum sırasıyla
1.5.7, 3.7.4 ve 8.14.1 sürümlerini kullandı. HTTP testi yalnızca yerel
döngü adresinde geçici bir sunucu açar. Aşağıdaki değişkenler bu bulut
çalışma alanına aittir.

```sh
source /workspace/scratch/uxbasic/activate
CC="$CCWIN" bash tests/runtime_limits/build_deadline.sh "$D/quick-limit.exe"
bash tests/runtime_limits/build_ffi.sh "$D/limit-ffi" "$D/winlibs"
bash tests/runtime_limits/build_windows.sh "$D/limit-tests" "$D/limit-libzstd" "$D/limit-libarchive" "$D/limit-curl"
bash tools/cloud_win64.sh test bash -ec 'timeout 20 "$WINE" "$1"' cloud "$D/quick-limit.exe"
bash tools/cloud_win64.sh test bash -ec 'cd "$1"; timeout 20 "$WINE" check.exe' cloud "$D/limit-ffi"
bash tools/cloud_win64.sh test python3 -B tests/runtime_limits/windows_limits.py "$D/limit-tests"
bash tools/cloud_win64.sh test python3 -B tests/preprocessor_effects/check_host_policy.py --compiler "$D/compiler" --cross
```
