"""Run against a Win64 compiler, optionally via WINE."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

compiler = Path(sys.argv[1]).resolve()
command = ([os.environ["WINE"]] if os.getenv("WINE") else []) + [str(compiler)]
inline = (Path(__file__).parents[1] / "x86_emeklilik/inline_x64.uxb").read_text()

def check(label, source, error="", *, args=("run",), public=False, generated=False):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "media/sub").mkdir(parents=True)
        (root / "media/sub/text.txt").write_text("ok")
        (root / "case.uxb").write_text(source)
        (root / "public.cfg").write_text("TITLE=synthetic_marker\n")
        env = dict(os.environ, UXB_PUBLIC_ENV="UXB_TEST_KEY" if public else "",
                   UXB_TEST_KEY="synthetic_marker")
        run = subprocess.run([*command, *args, "case.uxb"], cwd=root, env=env,
                             capture_output=True, timeout=30)
        log = (run.stdout + run.stderr).decode(errors="replace")
        print(label, run.returncode, log.strip()[:250], flush=True)
        if error:
            assert run.returncode != 0 and error in log, log
        else:
            assert run.returncode == 0, log
            if args == ("run",):
                assert "42" in log.split(), log
        if not error and args == ("web",):
            manifest, = root.rglob("browser/manifest.json")
            if "COPY_DIR" in source:
                assert (manifest.parent / "images/sub/text.txt").read_text() == "ok"
        if generated:
            assert any("hello" in f.read_text() for f in root.rglob("generated/sub/result.txt"))
        for f in root.rglob("*.json"):
            assert b"synthetic_marker" not in f.read_bytes(), f

check("176 on", "%%SAFE_PATHS ON\nPRINT 42\n")
check("176 off", "%%SAFE_PATHS OFF\nPRINT 42\n", "UXB_SAFE_PATHS_REQUIRED")
check("176 tree", '%%COPY_DIR "media" TO "images"\nPRINT 42\n', args=("web",))
check("176 target", '%%COPY_DIR "media" TO "C:/outside"\nPRINT 42\n', "ASSET_TARGET_UNSAFE", args=("web",))
check("177 ABI", inline, args=("--interop",))
check("177 override", inline.replace("shadow=32", "shadow=32;CC=other"), "UXB_INLINE_TOOL_POLICY", args=("--interop",))
block = '%%GEN_BLOCK "sub/result.txt" BODY\nhello\n%%GEN_END\nPRINT 42\n'
check("178 file", block, generated=True)
check("178 invalid", block.replace("sub/result.txt", "bad:name"), "PATH")
env_source = '%%ENV "UXB_TEST_KEY" AS LABEL\nPRINT 42\n'
check("179 public", env_source, public=True, args=("web",))
check("179 private", env_source, "UXB_ENV_IMPORT_DENIED")
check("179 config", '%%CONFIG_FILE "public.cfg"\nPRINT 42\n', args=("web",))
check("179 absolute", '%%CONFIG_FILE "C:/outside.cfg"\nPRINT 42\n', "UXB_CONFIGFILE_IMPORT_DENIED")
check("179 asset", '%%COPY_DIR "C:/missing" TO "images"\nPRINT 42\n', "ASSET_SANDBOX_ESCAPE", args=("web",))
