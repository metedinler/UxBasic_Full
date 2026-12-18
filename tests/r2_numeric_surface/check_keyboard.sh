#!/usr/bin/env bash
# Wine cross build with a private pseudo-terminal per program. Arguments match run_tests.py.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
out=$(realpath -m "$2/keyboard")
mkdir -p "$out"
export REAL_WINE=${WINE:-wine} QUEUE_EXE="$out/queue.exe"
env -u CPATH -u LIBRARY_PATH "${CCWIN:-x86_64-w64-mingw32-gcc}" "$here/keyboard/queue.c" -o "$QUEUE_EXE"
export WINE="$here/keyboard/wine-queue.sh"
export NODE_OPTIONS="${NODE_OPTIONS:-} --require=$here/keyboard/queue.cjs"
python3 "$here/../support/run_six_engine_parity.py" --compiler "$1" --suite "$here/keyboard" \
    --out "$out/six_engines" --timeout 15 --exact-lines --engines AST MIR AST-x64 MIR-x64 JS WASM
