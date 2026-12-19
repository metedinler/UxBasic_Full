"""Exercise generated JavaScript and WebAssembly against a real Chromium canvas."""
import json
import os
from pathlib import Path
import shutil
import sys

from fixture_checks import COMMANDS, execute, fixture_checks, six

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "tests/browser/03_canvas_rect.bas"
SUITE = ROOT / "tests/r2_canvas"
CORE = ROOT / "runtime/js/common/ux_runtime_core.js"


DIAGNOSTICS = {
    "bad_count": "UXB_CANVAS_ARGUMENT_COUNT",
    "bad_width": "UXB_CANVAS_ARGUMENT_TYPE: SCREEN argument 1",
    "bad_text": "UXB_CANVAS_ARGUMENT_TYPE: TEXT argument 3",
    "bad_expression": "UXB_CANVAS_STATEMENT_REQUIRED",
}


def run_at(folder, args, diagnostic=None):
    result = six.run(args, folder, 60)
    passed = result["exitCode"] == 0
    if diagnostic:
        passed = result["exitCode"] > 0 and diagnostic in result["stdout"] + result["stderr"]
    if result["timedOut"] or not passed:
        raise RuntimeError(result)
    return result


def render(browser, folder, engine):
    page = browser.new_page()
    try:
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        if engine == "JS":
            page.add_script_tag(path=folder / "program.js")
        else:
            page.add_script_tag(path=CORE)
            page.add_script_tag(path=folder / "ux_wasm_runtime.js")
            page.evaluate("""async bytes => {
                const {instance} = await WebAssembly.instantiate(new Uint8Array(bytes), uxbWasmImports);
                globalThis.uxbWasmInstance = instance;
                instance.exports.MAIN();
            }""", list((folder / "program.wasm").read_bytes()))
        page.wait_for_selector("canvas#ux-canvas", timeout=6000)
        pixels = page.evaluate("""() => {
            const c = document.getElementById('ux-canvas');
            const ctx = c.getContext('2d');
            const alpha = (x,y) => ctx.getImageData(x,y,1,1).data[3];
            const text = ctx.getImageData(20,85,140,20).data;
            return [c.width, c.height, alpha(9,10), alpha(10,10),
                    alpha(129,69), alpha(130,70), text.some((v,i) => i%4===3 && v>0)];
        }""")
        if pixels != [800, 600, 0, 255, 255, 0, True] or errors:
            raise ValueError((engine, pixels, errors))
        return pixels
    finally:
        page.close()


def check(out, reference):
    report = json.loads((out / "browser.json").read_text(encoding="utf8"))
    verify_record(report, out, reference)


def verify_record(report, out, reference):
    compiler = reference["compiler"]
    if (report["compiler"] != six.digest(compiler) or report["source"] != six.digest(SOURCE)
            or report["runtime"] != six.digest(CORE) or not report["chromium"]
            or report["compilerExecutable"] != reference["compilerExecutable"]["sha256"]
            or set(report["cases"]) != set(COMMANDS)):
        raise ValueError("Canvas build or host mismatch")
    for engine, case in report["cases"].items():
        folder = out / engine
        if engine in ("JS", "WASM"):
            js = engine == "JS"
            artifact = folder / ("program.js" if js else "program.wasm")
            run = case["compile"]
            if (case["canvas"] != [800, 600, 0, 255, 255, 0, True]
                    or case["artifactSha256"] != six.digest(artifact)
                    or run["args"][:5] != [compiler, "jsw" if js else "wat", str(SOURCE), "--out-root", str(folder)]
                    or str(artifact) not in run["args"] or run["timedOut"] or run["exitCode"]):
                raise ValueError(f"Invalid canvas execution {engine}")
            failure = case["noDOM"]
            expected = ["node", str(folder / ("program.js" if js else "run_wasm.js"))]
            code = "SCREEN requires a browser DOM provider" if js else "UXB_BROWSER_DOM_REQUIRED"
        else:
            failure = case["rejection"]
            expected = [compiler, *COMMANDS[engine], str(SOURCE), "--out-root", str(folder)]
            code = "UXB_BROWSER_REQUIRED"
        if (failure["args"] != expected or failure["exitCode"] <= 0 or failure["timedOut"]
                or code not in failure["stdout"] + failure["stderr"]):
            raise ValueError(f"Invalid canvas rejection {engine}")
    tests = list(fixture_checks(out / "common", reference, SUITE, ("shadow",), DIAGNOSTICS, "Canvas"))
    if not all(t["passed"] for t in tests):
        raise ValueError("Invalid canvas visibility or diagnostic")


def main(compiler, out):
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True)
    report = {"compiler": six.digest(compiler), "source": six.digest(SOURCE),
              "runtime": six.digest(CORE), "cases": {}}
    report["compilerExecutable"] = six.digest(os.environ.get("UXB_COMPILER_EXE", compiler))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"), headless=True)
        report["chromium"] = browser.version
        for engine in ("JS", "WASM", "AST", "MIR", "AST-x64", "MIR-x64"):
            folder = out / engine
            folder.mkdir()
            case = report["cases"][engine] = {}
            args = [compiler, *COMMANDS[engine], SOURCE, "--out-root", folder]
            if engine == "JS":
                args = [compiler, "jsw", SOURCE, "--out-root", folder, "--js-out", folder / "program.js"]
                runner, diagnostic = "program.js", "SCREEN requires a browser DOM provider"
            elif engine == "WASM":
                wabt = ROOT / "tools/wabt/bin/wat2wasm.exe"
                if not wabt.exists():
                    wabt = shutil.which("wat2wasm") or "wat2wasm"
                args += ["--emit-wasm", "--wat-out", folder / "program.wat",
                         "--wasm-out", folder / "program.wasm", f"--wat2wasm={wabt}"]
                runner, diagnostic = "run_wasm.js", "UXB_BROWSER_DOM_REQUIRED"
            else:
                case["rejection"] = run_at(folder, args, "UXB_BROWSER_REQUIRED")
                continue
            case["compile"] = run_at(folder, args)
            case["artifactSha256"] = six.digest(folder / ("program.js" if engine == "JS" else "program.wasm"))
            case["noDOM"] = run_at(folder, ["node", folder / runner], diagnostic)
            case["canvas"] = render(browser, folder, engine)
            print("PASS canvas", engine, case["canvas"])
        browser.close()
    execute(compiler, out / "common", SUITE, ("shadow",),
            DIAGNOSTICS, "Canvas visibility, arity and types")
    reference = json.loads((out / "common/six_engines/results.json").read_text(encoding="utf8"))
    verify_record(report, out, reference)
    (out / "browser.json").write_text(json.dumps(report, indent=2), encoding="utf8")


if __name__ == "__main__":
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
