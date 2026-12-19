#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../.."
base=runtime_ext/uxjsruntime
vendor=$base/vendor/quickjs
"${CC:-cc}" -std=gnu11 -O1 -static -fwrapv -D_GNU_SOURCE -DUXJSRT_BUILD_DLL -pthread \
  -DCONFIG_VERSION="\"$(cat "$vendor/VERSION")\"" -I"$base" -I"$vendor" \
  "$vendor"/{quickjs,dtoa,libregexp,libunicode,cutils}.c "$base/uxjsrt.c" \
  tests/runtime_limits/quickjs_deadline.c -lm -o "${1:?output path required}"
