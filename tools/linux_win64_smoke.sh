#!/usr/bin/env bash
# FreeBASIC 1.10.1, Clang, MinGW-w64 POSIX, NASM and Wine64.
# FB_WIN64_LIB points to the directory containing fbrt0.o and libfb.a.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
rt=$(realpath "${FB_WIN64_LIB:?Set FB_WIN64_LIB to FreeBASIC lib/freebasic/win64}")
cc=${CCWIN:-x86_64-w64-mingw32-gcc}
mkdir -p "${1:?Specify a build directory}"
out=$(realpath "$1")
cd "$root"
"${FBC:-fbc}" -target win64 -m main -r src/main.bas -o "$out/main.c"
cd "$out"
"${UXCLANG:-clang}" --target=x86_64-w64-windows-gnu -O0 -std=gnu11 \
  -fno-strict-aliasing -fwrapv -frounding-math -fno-math-errno -masm=intel \
  -Wno-error=implicit-function-declaration -Wno-error=int-conversion \
  -Wno-error=incompatible-function-pointer-types -Wno-error=incompatible-pointer-types -c main.c -o main.o
"$cc" -static -Wl,--stack,67108864 -o uxb.exe "$rt/fbrt0.o" main.o -L"$rt" \
  -lfb -lkernel32 -luser32 -ladvapi32 -lgdi32 -lshell32 -lwinmm -lole32 -luuid -lws2_32
src=$root/native/uxb_runtime
"${CXXWIN:-x86_64-w64-mingw32-g++-posix}" -std=gnu++17 -O1 -DUXB_RT_BUILD_DLL \
  -shared "-I$src" "$src"/*.cpp "$src"/backends/*.cpp -static \
  -Wl,--enable-auto-import -Wl,--out-implib,libuxb_runtime.a -o uxb_runtime.dll
for stem in adim17_hello adim17_math; do
  cp "$root/tests/adim17/positive/$stem.bas" .
  expected=5
  if [[ $stem == adim17_hello ]]; then expected='HELLO ADIM17'; fi
  "${WINE:-wine}" uxb.exe int "$stem.bas" | tr -d '\r' >"$stem.int"
  grep -Ex " *$expected *" "$stem.int"
  "${WINE:-wine}" uxb.exe "$stem.bas" --emit-x64-nasm --emit-x64-nasm-out "$stem.asm"
  "${NASM:-nasm}" -f win64 "$stem.asm" -o "$stem.obj"
  "$cc" "$stem.obj" -L. -luxb_runtime -o "$stem.exe"
  "${WINE:-wine}" "$stem.exe" | tr -d '\r' >"$stem.out"
  test "$(sed 's/^ *//;s/ *$//' "$stem.out")" = "$expected"
  echo "PASS $stem"
done
