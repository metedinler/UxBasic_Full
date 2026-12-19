#!/usr/bin/env bash
# From the repository root. PREFIX contains MinGW headers, import libs and DLLs.
set -euo pipefail
compiler=$(realpath "${1:?Win64 compiler path}")
prefix=$(realpath "${2:?MinGW dependencies prefix}")
cc=${CCWIN:-x86_64-w64-mingw32-gcc}
export WINE=${WINE:-wine64}
out=$(mktemp -d)
echo "Win64 host tests in $out"
python3 tests/host_policy/check_compiler.py "$compiler"
cp "$prefix"/bin/*.dll "$out/"
flags=(-O1 -Wall "-I$prefix/include" "-L$prefix/lib")
run_check() {
    local test=$1
    shift
    "$cc" "${flags[@]}" "tests/host_policy/$test.c" "$@" -o "$out/$test.exe"
    (cd "$out" && timeout 60 "$WINE" "$test.exe")
}
run_check archive -larchive
run_check limits -lzstd -lcurl
q=runtime_ext/uxjsruntime
v=$q/vendor/quickjs
run_check deadline -I"$v" -DUXJSRT_BUILD_DLL -D_GNU_SOURCE -D__USE_MINGW_ANSI_STDIO \
    "-DCONFIG_VERSION=\"$(cat "$v/VERSION")\"" -fwrapv "$q/uxjsrt.c" \
    "$v"/{quickjs,dtoa,libregexp,libunicode,cutils}.c -pthread -lm
"$cc" "${flags[@]}" -shared runtime_ext/uxsqlite/uxsqlite.c -lsqlite3 -o "$out/uxsqlite.dll"
run_check sqlite -lffi
