#!/usr/bin/env bash
# Run from the checkout. Use the existing cloud toolchain and one fixed output.
set -euo pipefail
cd "$(dirname "$0")/.."
source /workspace/scratch/uxbasic/activate
export FB FBC="$D/fbc-win" UXB_NATIVE_RUNTIME_DIR="$D" UXB_TEST_LINK_RUNTIME=1
export PATH="$D:$PATH"
# publish_win64.py takes the same exclusive lock itself. Keep the other
# operations out of its Wine prefix and binary slot until cleanup finishes.
case ${1:-} in
  prepare|numeric|run|test)
    exec 9>>"$D/.publish.lock"
    flock -n 9 || { echo "Win64 üretim alanı kullanımda" >&2; exit 75; } ;;
esac
export UXB_COMPILER_EXE="$D/uxb.exe"
case ${1:-} in
  build)
    exec python3 -B tools/publish_win64.py "$D" ;;
  run)
    shift
    exec python3 -B tests/support/guard_linux.py --work "$D" -- "$D/compiler" "$@" ;;
  test)
    shift
    exec python3 -B tests/support/guard_linux.py --work "$D" -- bash -ec '
      "$WINE" cmd /c echo ready >/dev/null 2>&1
      exec "$@"
    ' cloud "$@" ;;
  numeric)
    # Build against the existing cross-compiled GMP and MPFR installation.
    mkdir -p "$D/fp"
    "$CCWIN" -O2 -shared -static -o "$D/fp/uxb_fp80.dll" runtime_ext/fp80/uxb_fp80_ld.c -Wl,--out-implib,"$D/fp/libuxb_fp80.dll.a" -lquadmath
    "$CCWIN" -O2 -shared -static -o "$D/fp/uxb_fp128.dll" runtime_ext/fp128/uxb_fp128_quad.c -Wl,--out-implib,"$D/fp/libuxb_fp128.dll.a" -lquadmath
    "$CCWIN" -O2 -DUXB_HAVE_GMP -shared -static -I"$D/winlibs/include" -o "$D/fp/uxb_bigfp.dll" runtime_ext/bigfp/*.c -Wl,--out-implib,"$D/fp/libuxb_bigfp.dll.a" -L"$D/winlibs/lib" -lmpfr -lgmp
    for module in fp80 fp128 bigfp; do
      mv "$D/fp/uxb_$module.dll" "$D/fp/libuxb_$module.dll.a" "$D/"
    done ;;
  prepare)
    cd "$D"
    if [[ ! -e libuxb_runtime.dll.a ]]; then ln -s libuxb_runtime.a libuxb_runtime.dll.a; fi
    if [[ ! -f wabt.tar.gz ]]; then
      curl -fLsS https://github.com/WebAssembly/wabt/releases/download/1.0.42/wabt-1.0.42-windows-x64.tar.gz -o wabt.tar.gz.part
      mv wabt.tar.gz.part wabt.tar.gz
    fi
    echo '62f1eb2b51aa57cf0f0b8ba333bf2c72a049930aa9c5de01dcad271c4fe48c88  wabt.tar.gz' | sha256sum -c -
    tar xf wabt.tar.gz wabt-1.0.42/bin/wat2wasm.exe
    ln -sfn wabt-1.0.42/bin/wat2wasm.exe wat2wasm
    cat > compiler <<'COMPILER'
#!/bin/bash
set -eu
queue_wine=${WINE:-}
source /workspace/scratch/uxbasic/activate
if [[ -n $queue_wine ]]; then export WINE=$queue_wine; fi
args=()
for arg in "$@"; do
  case "$arg" in
    --wat2wasm=*) arg="--wat2wasm=Z:${D//\//\\}\\wabt-1.0.42\\bin\\wat2wasm.exe";;
    /*) arg="Z:${arg//\//\\}";;
  esac
  args+=("$arg")
done
exec "$WINE" "$D/uxb.exe" "${args[@]}"
COMPILER
    chmod +x compiler ;;
  *) echo "Kullanım: bash tools/cloud_win64.sh prepare|numeric|build|run|test" >&2; exit 2 ;;
esac
