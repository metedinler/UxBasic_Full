#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../.."
out=${1:?output directory required}
mkdir -p "$out"
"$CCWIN" -shared tests/runtime_limits/ffi_fixture.c -o "$out/fixture.dll"
"$CCWIN" -static -DUXFFI_TEST_PROBE -DUXFFI_TEST_SMALL_TABLE -DFFI_STATIC_BUILD \
    -Iruntime_ext/uxffi -I"$2/include" tests/runtime_limits/ffi_reservation.c \
    runtime_ext/uxffi/uxffi.c "$2/lib/libffi.a" -o "$out/check.exe"
