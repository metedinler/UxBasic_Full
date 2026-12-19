"""EXEC exit status and actual RUN process identity. Only for trusted fixtures."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

from fixture_checks import execute, fixture_checks
from run_tests import COMMANDS, six

SUITE = Path(__file__).resolve().parent.parent / "r2_process"
HOST = SUITE.parents[1] / "runtime/js/node/uxb_shell.cjs"
LOCAL = ("local_process", "process_array", "process_member", "process_skip")
PROGRAMS = ("exit_status", "run_pid", *LOCAL)
DIAGNOSTICS = {
    f"{name}_{suffix}": name.upper() + (" command must be STRING" if suffix == "wrong"
                                        else " expects one STRING command")
    for name in ("exec", "run") for suffix in ("missing", "extra", "wrong")
}


def verify(out, run=False):
    if (out / "host.sha256").read_text() != six.digest(HOST):
        raise ValueError("Process host changed")
    for engine in COMMANDS:
        folder = out / "six_engines/run_pid" / engine
        child = folder / "child.txt"
        deadline = time.monotonic() + 5
        while run and (not child.exists() or not child.stat().st_size) and time.monotonic() < deadline:
            time.sleep(.02)
        pid = int((folder / "parent.txt").read_text(encoding="utf-8-sig"))
        if pid <= 0 or int(child.read_text()) != pid:
            raise ValueError(f"{engine} did not return the child's own PID")
    for name in PROGRAMS:
        for engine, script in (("JS", "program.js"), ("WASM", "run_wasm.js")):
            folder = out / "six_engines" / name / engine
            log = folder / "no_host.json"
            if run:
                stage = six.run(["node", script], folder, 15)
                stage["scriptSha256"] = six.digest(folder / script)
                log.write_text(json.dumps(stage, indent=2), encoding="utf8")
            stage = json.loads(log.read_text(encoding="utf8"))
            if name in LOCAL:
                expected = (SUITE / "expected" / (name + ".txt")).read_text()
                valid = stage["exitCode"] == 0 and stage["stdout"].replace("\r\n", "\n") == expected
            else:
                valid = stage["exitCode"] > 0 and "UXB_SHELL_HOST_REQUIRED" in stage["stdout"] + stage["stderr"]
            if (not valid or stage["timedOut"] or stage["args"] != ["node", script]
                    or stage["scriptSha256"] != six.digest(folder / script)):
                raise ValueError(f"Unexpected provider behavior on {name}/{engine}")


def checks(out, main):
    verify(out)
    yield from fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "EXEC and RUN")
    failures = json.loads((out / "missing/results.json").read_text(encoding="utf8"))
    for field in ("compiler", "compilerSha256", "compilerExecutable", "nativeRuntime"):
        if failures[field] != main[field]:
            raise ValueError(f"RUN compiler changed in {field}")
    remaining = set(COMMANDS)
    source = SUITE / "no_program.uxb"
    for item in failures["cases"]:
        remaining.remove(item["engine"])
        ok = (item["passed"] and item["source"] == str(source) and item["sourceSha256"] == six.digest(source)
              and "RUN launch failed" in item["actual"])
        yield dict(name="no_program/" + item["engine"], passed=ok)
    if remaining:
        raise ValueError("Missing RUN failure evidence")


def test(compiler, out):
    # The Win64 and Node child programs implement the same bounded handshake.
    tools = out.with_name(out.name + "_tools")
    tools.mkdir(parents=True)
    name = "uxb_pid_probe.exe"
    subprocess.run([os.getenv("CCWIN", "gcc" if os.name == "nt" else "x86_64-w64-mingw32-gcc"),
                    "-static", SUITE / "child.c", "-o", tools / name], check=True)
    if os.name != "nt":
        os.environ["WINEPATH"] = "Z:" + str(tools).replace("/", "\\") + ";" + os.getenv("WINEPATH", "")
        tools = tools / "node"
        tools.mkdir()
        shutil.copyfile(SUITE / "child.py", tools / name)
        (tools / name).chmod(0o700)
    os.environ["PATH"] = str(tools) + os.pathsep + os.environ["PATH"]
    digest = six.digest(HOST)
    os.environ["NODE_OPTIONS"] = f'--require="{HOST}"'
    execute(compiler, out, SUITE, PROGRAMS, DIAGNOSTICS, "EXEC and RUN")
    subprocess.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", SUITE,
                    "--out", out / "missing", "--runtime-errors", SUITE / "runtime_errors.json",
                    "--only", "no_program", "--exact-lines"], check=True)
    del os.environ["NODE_OPTIONS"]
    (out / "host.sha256").write_text(digest)
    verify(out, run=True)
    print("PASS 6 PID handshakes and 12 no-host controls")


if __name__ == "__main__":
    test(*(Path(arg).resolve() for arg in sys.argv[1:]))
