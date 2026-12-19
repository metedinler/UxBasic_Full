"""Reuse existing S-300, S-302, S-689, S-690 and catch-variable oracles."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

tests = Path(__file__).resolve().parents[1]
compiler, out = [Path(arg).resolve() for arg in sys.argv[1:]]
fixtures = out / "fixtures"
expected = fixtures / "expected"
expected.mkdir(parents=True)
catch = tests / "catch_ozel_degisken"
cases = json.loads((catch / "cases.json").read_text(encoding="utf-8-sig"))
for name in ("throw_sayi", "throw_metin", "assert_basarisiz", "rutin_siniri",
             "yeniden_at", "sonda_atama", "finally_ic_throw", "finally_ic_throw_yeniden"):
    shutil.copyfile(catch / f"{name}.uxb", fixtures / f"{name}.uxb")
    (expected / f"{name}.txt").write_text(cases[name]["output"] + "\n", encoding="utf-8")
legacy = tests / "kv_kapanis"
for name in ("s300_exit_finally", "s300_finally_istisna_return", "s300_return_finally",
             "s302_catch_yeniden_throw", "s689_catch_return", "s690_finally_cagri"):
    shutil.copyfile(legacy / f"{name}.uxb", fixtures / f"{name}.uxb")
    oracle = (legacy / "expected" / f"{name}.txt").read_text(encoding="utf-8-sig")
    (expected / f"{name}.txt").write_text(oracle.rstrip("\n") + "\n", encoding="utf-8")
subprocess.run([sys.executable, tests / "support/run_six_engine_parity.py",
                "--compiler", compiler, "--suite", fixtures, "--out", out / "matrix",
                "--exact-lines", "--response-artifacts"], check=True)
report = json.loads((out / "matrix/results.json").read_text(encoding="utf-8"))
if report["passed"] != 84 or report["failed"]:
    raise ValueError("Incomplete FINALLY regression matrix")
