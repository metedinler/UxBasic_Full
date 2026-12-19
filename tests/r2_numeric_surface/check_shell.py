"""Explicitly opt in to OS shell execution for these trusted Node fixtures."""
from pathlib import Path
import json
import os
import sys

from fixture_checks import execute, fixture_checks
from run_tests import six

SUITE = Path(__file__).resolve().parent / "shell"
HOST = SUITE.parents[2] / "runtime/js/node/uxb_shell.cjs"
LOCAL = ("execs_array", "execs_member", "execs_skip")
PROGRAMS = ("shell_capture", "shell_paths", "execs_output", "execs_shadow", "execs_scope", *LOCAL)
DIAGNOSTICS = {
    "execs_missing": "EXECS expects one STRING command",
    "execs_extra": "EXECS expects one STRING command",
    "execs_type": "EXECS command must be STRING",
    "execs_reserved": "'execs' is a reserved uXBasic builtin function name",
    "shell_bad_shell": "SHELL NOWAIT cannot use TIMEOUT",
    "shell_bad_timeout": "SHELL TIMEOUT must be an integer",
    "shell_bad_runpath": "SHELL RUNPATH must be STRING",
    "shell_bad_outpath": "SHELL OUTPATH must be STRING",
    "shell_bad_errpath": "SHELL ERRPATH must be STRING",
    "shell_bad_outvar": "SHELL OUTVAR target must be STRING",
    "shell_bad_errvar": "SHELL ERRVAR target must be STRING",
    "shell_bad_codevar": "SHELL CODEVAR target must be integer",
}


def verify_denial(out, run=False):
    """Re-run the same artifacts without the optional host, never a substitute script."""
    for stem in ("shell_capture", "execs_output", *LOCAL):
        for engine, script in (("JS", "program.js"), ("WASM", "run_wasm.js")):
            folder = out / "six_engines" / stem / engine
            report = folder / "no_host.json"
            if run:
                stage = six.run(["node", script], folder, 15)
                stage["scriptSha256"] = six.digest(folder / script)
                report.write_text(json.dumps(stage, indent=2), encoding="utf-8")
            stage = json.loads(report.read_text(encoding="utf-8"))
            if stem in LOCAL:
                expected = (SUITE / "expected" / (stem + ".txt")).read_text(encoding="utf-8")
                valid = stage["exitCode"] == 0 and stage["stdout"].replace("\r\n", "\n") == expected
            else:
                valid = stage["exitCode"] > 0 and "UXB_SHELL_HOST_REQUIRED" in stage["stdout"] + stage["stderr"]
            if (stage["args"] != ["node", script] or not valid or stage["timedOut"]
                    or stage["scriptSha256"] != six.digest(folder / script)):
                raise ValueError(f"Unexpected host access for {stem}/{engine}: {stage}")


def checks(out, main):
    if (out / "host.sha256").read_text(encoding="ascii") != six.digest(HOST):
        raise ValueError("SHELL host changed")
    verify_denial(out)
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "SHELL")


if __name__ == "__main__":
    compiler, out = (Path(arg).resolve() for arg in sys.argv[1:])
    host_digest = six.digest(HOST)
    os.environ["NODE_OPTIONS"] = f'--require="{HOST}"'
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "SHELL")
    del os.environ["NODE_OPTIONS"]
    verify_denial(out, run=True)
    if host_digest != six.digest(HOST):
        raise ValueError("SHELL host changed during execution")
    (out / "host.sha256").write_text(host_digest, encoding="ascii")
    print("PASS SHELL and EXECS without host 10 checks")
