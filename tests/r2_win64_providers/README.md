### Win64 DLL sağlayıcılarının örnek sınamaları

Bağımlılıklar MinGW x64 ve Wine üzerinde çalışır. Test, güvenilen depodaki
dokuz programı çalıştırır. Arşiv ve SQLite verileri test dizininde veya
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
