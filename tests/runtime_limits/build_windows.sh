#!/usr/bin/env bash
# Arguments are the output folder and the three cross-built source trees.
set -eu
cd "$(dirname "$0")/../.."
out=${1:?output directory required}
mkdir -p "$out"
flags=(-static -Wall -Wextra -Werror)
src=tests/runtime_limits/windows_limits.c
"$CCWIN" "${flags[@]}" -DCHECK_ZSTD -I"$2/lib" "$src" "$2/lib/libzstd.a" -o "$out/zstd.exe"
"$CCWIN" "${flags[@]}" -DCHECK_ARCHIVE -DLIBARCHIVE_STATIC -I"$3/libarchive" "$src" \
    "$3/.libs/libarchive.a" -lbcrypt -ladvapi32 -o "$out/archive.exe"
"$CCWIN" "${flags[@]}" -DCHECK_HTTP -DCURL_STATICLIB -I"$4/include" "$src" \
    "$4/lib/.libs/libcurl.a" -lws2_32 -lcrypt32 -lbcrypt -lsecur32 -lwldap32 \
    -liphlpapi -ladvapi32 -lnormaliz -o "$out/http.exe"
