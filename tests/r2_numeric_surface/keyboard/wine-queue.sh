#!/usr/bin/env bash
# The Win64 compiler wrapper calls $WINE <compiler.exe> run ... for interpreters.
# The cross-target runner calls $WINE <artifact> for each native executable.
set -eu
if [[ $1 == */program.exe ]]; then
    set -- program.exe
elif [[ ${2:-} == run && $1 == /* ]]; then
    set -- "Z:${1//\//\\}" "${@:2}"
else
    exec "$REAL_WINE" "$@"
fi
printf -v cmd '%q ' "$REAL_WINE" "$QUEUE_EXE" "$@"
status=0
SHELL=/bin/bash script -qec "$cmd >key_stdout.txt 2>key_stderr.txt" /dev/null >tty.log || status=$?
cat key_stdout.txt
cat key_stderr.txt >&2
exit "$status"
