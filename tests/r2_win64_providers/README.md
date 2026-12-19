### Win64 DLL sağlayıcılarının örnek sınamaları

Bağımlılıklar MinGW x64 ve Wine üzerinde çalışır. Test, güvenilen depodaki
programları çalıştırır. Arşiv ve SQLite verileri test dizininde veya
bellekte oluşur. HTTP ve curl örnekleri dış ağa istek göndermez.

`UXB_NATIVE_RUNTIME_DIR` test için ayrılmış yeni bir dizindir. Win64
uxb.exe, Wine sarmalayıcısı, uxb_runtime.dll ve libuxb_runtime.dll.a
burada olmalıdır. `UXB_COMPILER_EXE` gerçek uxb.exe dosyasını gösterir.
`PREFIX` altında libffi, libarchive, curl, SQLite, PCRE2 ve Lua 5.4 için
MinGW başlıkları, bağlantı dosyaları ve DLL'ler bulunur. YYJSON, yyjson
0.12.0 kaynak dizini, SODIUM ise libsodium 1.0.20 Win64 SDK dizinidir.

Depo kökünden aşağıdaki komutlarla çalıştırın. Derleyicinin güvenilir
FFI yapılandırmasını koruyun. Bu test dizinini dağıtım paketi olarak
kullanmayın.

```bash
d="$UXB_NATIVE_RUNTIME_DIR"
cc=x86_64-w64-mingw32-gcc
cp "$PREFIX"/bin/*.dll "$SODIUM"/bin/*.dll "$d"/
cp "$("$cc" -print-file-name=libgcc_s_seh-1.dll)" "$d"/
for pair in ffi:ffi archive:archive http:curl sqlite:sqlite3 regex:pcre2-8
do
    name=ux${pair%:*}
    "$cc" -static-libgcc -O1 -shared -I"$PREFIX/include" -L"$PREFIX/lib" \
      "runtime_ext/$name/$name.c" -o "$d/$name.dll" -l${pair#*:}
done
"$cc" -O2 -shared -static runtime_ext/uxmath/uxmath.c -o "$d/uxmath.dll"
"$cc" -static-libgcc -O1 -shared -I"$YYJSON" runtime_ext/uxjson/uxjson.c \
    "$YYJSON/yyjson.c" -o "$d/uxjson.dll"
"$cc" -static-libgcc -O1 -shared -I"$SODIUM/include" -L"$SODIUM/lib" \
    runtime_ext/uxcrypto/uxcrypto.c -lsodium -o "$d/uxcrypto.dll"
python tests/r2_numeric_surface/check_full_delta.py "$d/uxbwrap" build/delta
python tests/r2_win64_providers/check_providers.py "$d/uxbwrap" build/providers
python tests/r2_win64_providers/report.py build/delta build/providers build/full.tsv
```

DLL_PASS dört Windows çalıştırma yolunda gerçek DLL sonucunu gösterir.
DLL_REQUIRED iki web yolunda doğrudan DLL çağrısının reddedildiğini
gösterir. Web için eşdeğer bir JavaScript veya WASM sağlayıcısı ölçülmez.
Her örnekte hatalı imza ayrıca altı yolda reddedilmelidir. MATH satırındaki
kesir sonuçları altı motorlu LIBTYPE testine aittir. Ayrı DLL testi sürümü
doğrular. Kaynak sütununda R2_20261217 yazan satırlar eski ölçümdür.

KAPSAM-196 için MSYS2 UCRT64 raylib 6.2, GLFW ve SDL3 bağımlılıkları
kullanıldı. SDL_AUDIO_DRIVER=dummy fiziksel ses aygıtı gerektirmez.
Renk ve görüntü testleri pencere açmaz. Aşağıdaki ek adımlar sağlayıcı
testlerinden önce çalıştırılır. UCRT, bu paketlerin kurulu olduğu önektir.

```sh
cp "$UCRT"/bin/{SDL3,glfw3,libraylib}.dll "$d/"
"$cc" -std=c11 -shared -static-libgcc -O1 -I"$UCRT/include" -L"$UCRT/lib" \
    runtime_ext/uxraylib/uxsdl3_adapter.c -lSDL3 -o "$d/uxsdl3.dll"
"$cc" -std=c11 -shared -static-libgcc -O1 -I"$UCRT/include" -L"$UCRT/lib" \
    runtime_ext/uxraylib/uxraylib_adapter.c -lraylib -o "$d/uxraylib.dll"
fbc -target win64 -dll -r runtime_ext/uxsystem/uxsystem.bas -o "$d/uxsystem.c"
"$cc" -O1 -shared -static -std=gnu11 -masm=intel -Wno-incompatible-pointer-types \
    -Wno-implicit-function-declaration "$d/uxsystem.c" "$FB_WIN64_LIB/libfb.a" \
    -lshell32 -ladvapi32 -lgdi32 -lole32 -lwinmm -luser32 -o "$d/uxsystem.dll"
```

KAPSAM-197 için ek sağlayıcılar aşağıda. UXB_SWIPL kurulu Windows
SWI-Prolog programının tam yoludur. Örnekler test klasöründe color(blue)
olgusunu yazar. LLAMA modeli gerekmez. Tensör ölçümü yerel bellekle,
ayrı sürüm denetimi onnxruntime.dll ile çalışır.

```sh
"$cc" -O1 -static -shared -I"$UCRT/include/onnxruntime" runtime_ext/uxonnx/uxonnx.c -o "$d/uxonnx.dll"
"$cc" -O1 -static -shared runtime_ext/uxlogic/uxlogic.c -o "$d/uxlogic.dll"
"$cc" -O1 -static -shared runtime_ext/uxllama/uxllama_cli_bridge.c -o "$d/uxllama.dll"
"$cc" -static -Iruntime_ext/uxonnx tests/r2_win64_providers/onnx_version.c \
    "$d/uxonnx.dll" -o "$d/onnx_version.exe"
wine64 "$d/onnx_version.exe" 1.29.0
```

Sürüm denetiminde onnxruntime.dll, Protobuf, RE2, ONNX, libstdc++ ve
eşleşen Abseil DLL sürümleri Windows arama yolunda olmalıdır. Test edilen
MSYS2 paketlerinde ONNX Runtime için 2605 ve Protobuf için 2608 gerekti.

### Geçmiş raporu kullanmadan ölçme

tests/r2_numeric_surface/README.md içindeki altı motorlu ana koşuyu ve
ek kontrolleri çalıştırın. Wine üzerinde check_keyboard.sh betiğini de
çalıştırın. Aynı derleyici, çalışma zamanı ve içe aktarma kitaplığı ile
sağlayıcıları ölçtükten sonra aşağıdaki komutu kullanın.

```sh
python tests/r2_win64_providers/report.py --live build/r2-run build/providers build/full-live.tsv
```

FULL_RUN ana ölçümü, WIN64_PROVIDER_RUN ayrı sağlayıcı grubunu gösterir.
Eşleşmeyen satırlar UNMAPPED kalır. Tarihsel TSV okunmaz. Bu kipte
eksik veya başarısız eşleştirilmiş kontroller raporu durdurur.
