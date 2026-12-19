"""Explicitly opt in to OS shell execution for these trusted Node fixtures."""
from pathlib import Path
import os
import sys

from fixture_checks import execute, fixture_checks

SUITE = Path(__file__).resolve().parent / "shell"
HOST = SUITE.parents[2] / "runtime/js/node/uxb_shell.cjs"
PROGRAMS = ("shell_capture", "shell_paths")
DIAGNOSTICS = {
    "shell_bad_shell": "SHELL NOWAIT cannot use TIMEOUT",
    "shell_bad_timeout": "SHELL TIMEOUT must be an integer",
    "shell_bad_runpath": "SHELL RUNPATH must be STRING",
    "shell_bad_outpath": "SHELL OUTPATH must be STRING",
    "shell_bad_errpath": "SHELL ERRPATH must be STRING",
    "shell_bad_outvar": "SHELL OUTVAR target must be STRING",
    "shell_bad_errvar": "SHELL ERRVAR target must be STRING",
    "shell_bad_codevar": "SHELL CODEVAR target must be integer",
}


def checks(out, main):
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "SHELL")


if __name__ == "__main__":
    os.environ["NODE_OPTIONS"] = f'--require="{HOST}"'
    execute(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), SUITE, PROGRAMS, DIAGNOSTICS, "SHELL")
