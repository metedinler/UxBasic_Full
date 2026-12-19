"""Run trusted Win64 DLL fixtures and verify the DLL boundary on web targets."""
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "r2_numeric_surface"))
from run_tests import COMMANDS, six

PROVIDERS = {"archive_count": "uxarchive.dll", "http_limits": "uxhttp.dll",
             "sqlite_memory": "uxsqlite.dll", "math_version": "uxmath.dll",
             "curl_info": "libcurl-4.dll", "regex_match": "uxregex.dll",
             "json_array": "uxjson.dll", "lua_parse": "lua54.dll",
             "crypto_digest": "uxcrypto.dll", "os_win": "uxsystem.dll",
             "audio_tone": "uxsdl3.dll", "graphics_color": "uxraylib.dll", "image_size": "uxraylib.dll",
             "prolog_query": "uxlogic.dll", "onnx_tensor": "uxonnx.dll", "llama_context": "uxllama.dll"}


def run(compiler, out):
    os.environ["SDL_AUDIO_DRIVER"] = "dummy"
    suite = out / "positive"
    (suite / "expected").mkdir(parents=True)
    directory = Path(os.environ["UXB_NATIVE_RUNTIME_DIR"]).resolve()
    dlls = {name: six.digest(directory / name) for name in [*PROVIDERS.values(), "uxffi.dll"]}
    facts = suite / "facts.pl"
    facts.write_text("color(blue).\n", encoding="ascii")
    archive = suite / "two.zip"
    with zipfile.ZipFile(archive, "w") as package:
        for member in ("a.txt", "b.txt"):
            package.writestr(member, "ok")
    location = archive.as_posix() if os.name == "nt" else "Z:" + archive.as_posix()
    for stem in PROVIDERS:
        filename = stem + ".uxb"
        text = (HERE / filename).read_text(encoding="utf8").replace('"two.zip"', f'"{location}"')
        text = text.replace('"facts.pl"', '"' + location.removesuffix("two.zip") + 'facts.pl"')
        (suite / filename).write_text(text, encoding="utf8")
        expected = Path("expected") / (stem + ".txt")
        (suite / expected).write_bytes((HERE / expected).read_bytes())
    subprocess.run([sys.executable, six.__file__, "--compiler", compiler, "--suite", suite,
                    "--out", out / "native", "--exact-lines", "--ffi-artifacts",
                    "--engines", "AST", "MIR", "AST-x64", "MIR-x64"], check=True)
    checks = []
    for stem, dll in PROVIDERS.items():
        source = suite / (stem + ".uxb")
        symbol = next(line.split('"')[3] for line in source.read_text(encoding="utf8").splitlines()
                      if "CALL(DLL," in line)
        invalid = out / (stem + "_bad.uxb")
        invalid.write_text(f'DIM n AS I32\nn = CALL(DLL, "{dll}", "{symbol}", I32, CDECL, "I32")\n',
                           encoding="utf8")
        for engine, route in COMMANDS.items():
            cases = [(invalid, ["CALL(DLL): argument type-list count mismatch expected=1 actual=0"])]
            if engine in ("JS", "WASM"):
                surface = "CALL_DLL_STMT" if "\nCALL(DLL," in source.read_text(encoding="utf8") else "DLL"
                cases.append((source, [f"NATIVE_ONLY_UNSUPPORTED_ON_{engine}", f'"surface":"{surface}"']))
            for fixture, diagnostics in cases:
                folder = out / fixture.stem / engine
                folder.mkdir(parents=True)
                stage = six.run([compiler, *route, fixture, "--out-root", folder], folder, 30)
                passed = (stage["exitCode"] > 0 and not stage["timedOut"]
                          and all(s in stage["stdout"] + stage["stderr"] for s in diagnostics))
                checks.append(dict(name=fixture.stem + "/" + engine, passed=passed, stage=stage,
                                   sourceSha256=six.digest(fixture)))
    if any(six.digest(directory / name) != digest for name, digest in dlls.items()):
        raise RuntimeError("Provider DLL changed during test")
    (out / "diagnostics.json").write_text(json.dumps(dict(dlls=dlls, checks=checks), indent=2))
    failed = [row["name"] for row in checks if not row["passed"]]
    if failed:
        raise ValueError(failed)
    print(f"PASS {len(checks)} provider diagnostics")


if __name__ == "__main__":
    run(*(Path(arg).resolve() for arg in sys.argv[1:]))
