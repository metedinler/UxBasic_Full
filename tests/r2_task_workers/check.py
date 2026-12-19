"""Run actual native/Node programs, checking worker identities independently of PRINT."""
import json
import os
from pathlib import Path
import subprocess
import sys

suite = Path(__file__).resolve().parent
compiler, output = [Path(arg).resolve() for arg in sys.argv[1:3]]
engines = ["AST", "MIR", "AST-x64", "MIR-x64", "JS", "WASM"]
expected = {
    "task_group": [("WORKER", [4]), ("WORKER", [6])],
    "task_join": [("W", [21])],
    "task_zero": [("READY", [])],
    "task_two": [("SUM", [20, -25]), ("SUM", [39, 3])],
    "task_shadow": [("SUM", [20, -25]), ("SUM", [39, 3])],
}
fixtures = suite
extra = []
if sys.argv[3:] == ["--task-model"]:
    fixtures = suite.parent / "task_model"
    expected = {
        "spawn_paralel_order": [("SQUARE", [3]), ("SQUARE", [4]), ("SQUARE", [5])],
        "task_group_join": [("WORKER", [1]), ("WORKER", [2]), ("WORKER", [3])],
        "task_status_wait_cancel": [("WORKER", [4])],
    }
elif sys.argv[3:] in (["--node-cancellation"], ["--cancellation"]):
    fixtures = suite / "cancellation"
    if sys.argv[3] == "--node-cancellation":
        engines = ["JS", "WASM"]
    expected = {"running": [("SPIN", [1])]}
elif sys.argv[3:] == ["--group-errors"]:
    fixtures = suite / "group_errors"
    extra = ["--runtime-errors", fixtures / "errors.json"]
    expected = {
        "ordered": [("EARLY", [1]), ("LATE", [2])],
        "overflow": [("BROKEN", [i]) for i in range(1, 12)],
    }
elif sys.argv[3:] == ["--errors"]:
    fixtures = suite.parent / "task_model"
    extra = ["--runtime-errors", suite / "runtime_errors.json"]
    expected = {
        "task_error_errortext": [("BOOM", [1])],
        "task_error_result_raises": [("BOOM", [1])],
        "task_group_join_error": [("BOOM", [2]), ("WORKER", [1])],
        "task_unread_error": [("BOOM", [1])],
    }
elif sys.argv[3:] == ["--mixed"]:
    fixtures = suite.parent / "task_model"
    expected = {
        "mixed_float": [("SCALE", [2.25, -3])],
        "mixed_negative_length": [("PREFIX", ["abcdef", -1])],
        "mixed_text": [("PREFIX", ["abcdef", 3]), ("SCORE", [39, "abc"])],
        "mixed_wide": [("ADDOFFSET", ["9007199254740993", -2])],
        "task_of_string_f64": [("HALVER", [3]), ("NAMER", [7])],
    }
elif sys.argv[3:] == ["--wide"]:
    fixtures = suite / "wide"
    expected = {
        "spin_wide": [("SPIN", ["1"])],
        "task_wide": [("SUM", ["-9007199254740993", "-20"]), ("SUM", ["9007199254740993", "16"])],
    }
elif sys.argv[3:] == ["--many"]:
    fixtures = suite / "many"
    expected = {
        "eleven": [("WEIGHTED", list(range(1, 12)))],
        "eleven_wide": [("WEIGHTED", [str(i) for i in range(1, 11)] + ["-9007199254740993"])],
    }
elif sys.argv[3:] == ["--shell"]:
    fixtures = suite.parent / "r2_numeric_surface/shell_tasks"
    expected = {
        "thread_capture": [("INVOKE", ["echo TASK"])],
        "thread_identity": [("PLAIN", ["TASK"])],
        "thread_numeric": [("RUNONCE", [41])],
        "thread_text_group": [("ECHOTEXT", ["first"]), ("ECHOTEXT", ["second"])],
        "thread_text_reuse": [("ECHOTEXT", [""]), ("ECHOTEXT", ["İzmir🙂"])],
    }
elif sys.argv[3:]:
    raise SystemExit("Expected COMPILER OUT [--task-model | --node-cancellation | --cancellation | --wide | --many | --group-errors | --errors | --mixed | --shell]")
env = os.environ.copy()
if sys.argv[3:] == ["--shell"]:
    # Only the trusted subprocesses in this explicit mode may invoke the OS.
    host = suite.parents[1] / "runtime/js/node/uxb_shell.cjs"
    env["NODE_OPTIONS"] = f'--require="{host.as_posix()}"'

env["NODE_OPTIONS"] = env.get("NODE_OPTIONS", "") + f' --require="{(suite / "trace.cjs").as_posix()}"'
subprocess.run([sys.executable, suite.parent / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", fixtures, "--out", output, "--only", *expected,
                "--exact-lines", "--response-artifacts", "--engines", *engines, *extra],
               env=env, check=True)
report = json.loads((output / "results.json").read_text(encoding="utf-8"))
if report["passed"] != len(engines) * len(expected) or report["failed"]:
    raise ValueError("Incomplete worker matrix")
if sys.argv[3:] in (["--errors"], ["--group-errors"]):
    for case in report["cases"]:
        stem = Path(case["source"]).stem
        if stem == "task_error_errortext":
            continue
        engine = case["engine"]
        if engine in ("AST", "MIR"):
            printed = (output / stem / engine / "program_stdout.txt").read_text(encoding="utf-8-sig")
        else:
            printed = case["stages"][-1]["stdout"]
        lines = printed.splitlines()
        if sys.argv[3:] == ["--group-errors"]:
            message = case["actual"]
            if not lines or lines[0] != "before" or lines.count("before") != 1 or "after" in lines:
                raise ValueError(f"Unexpected JOIN output in {stem}/{engine}: {printed}")
            if stem == "ordered":
                valid = (message.count("failed-late") == message.count("failed-early") == 1
                         and message.count("Suppressed: ") == 1
                         and message.index("failed-late") < message.index("Suppressed: ") < message.index("failed-early")
                         and "SuppressedOmittedCount" not in message)
            else:
                valid = (message.count("failed-member") == 9 and message.count("Suppressed: ") == 8
                         and message.count("SuppressedOmittedCount: 2") == 1)
            if not valid or "okunmamis gorev hatasi" in message:
                raise ValueError(f"Incorrect JOIN diagnostics in {stem}/{engine}: {message}")
            continue
        if not lines or lines[0] != "once" or lines.count("once") != 1 or "sonra" in lines:
            raise ValueError(f"Unexpected program output in {stem}/{engine}: {printed}")
        message = case["actual"].lower()
        unread = stem == "task_unread_error"
        if ("gorev hatasi (boom)" not in message or "sonra" in message.splitlines()
                or ("okunmamis gorev hatasi" in message) != unread
                or (unread and "sessiz degil" not in message)):
            raise ValueError(f"Incorrect task error delivery in {stem}/{case['engine']}: {message}")
for stem, calls in expected.items():
    for engine in ["JS", "WASM"]:
        folder = output / stem / engine
        rows = [json.loads(p.read_text()) for p in folder.glob("worker-*.json")]
        ids = {row["threadId"] for row in rows}
        if len(ids) != len(calls) or min(ids) <= 0:
            raise ValueError(f"Missing distinct worker threads in {folder}")
        actual = sorted((r["lane"], r["args"]) for r in rows)
        kind = "PARALEL" if stem == "spawn_paralel_order" else "THREAD"
        if actual != [("__SLOTLANE_" + kind + "_" + fn, args) for fn, args in calls]:
            raise ValueError(f"Worker input mismatch in {folder}: {actual}")
        print("PASS workers", stem, engine, sorted(ids))

if sys.argv[3:] == ["--shell"]:
    # A worker receives the preload only when the parent opts in. Check the
    # same generated artifacts again without either preload or a test stub.
    env.pop("NODE_OPTIONS", None)
    for stem in ("thread_capture", "thread_numeric"):
        for engine, script in (("JS", "program.js"), ("WASM", "run_wasm.js")):
            folder = output / stem / engine
            result = subprocess.run(["node", script], cwd=folder, env=env, timeout=15,
                                    capture_output=True, text=True)
            (folder / "denied.json").write_text(json.dumps({
                "exitCode": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            }, indent=2), encoding="utf-8")
            if result.returncode <= 0 or "UXB_TASK_WORKER_FAILED" not in result.stderr + result.stdout:
                raise ValueError(f"Expected worker failure without shell host: {stem}/{engine}")
            print("PASS no host", stem, engine)
