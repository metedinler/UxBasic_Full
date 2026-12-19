"""Offline Chromium test of the shipped browser provider. No compiler coverage implied."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parents[2] / "runtime/browser"
MODULES = ("ux_runtime.js", "ux_surface_registry.js", "ux_webgpu.js")


def local_only(route):
    url = route.request.url
    if url == "http://localhost/":
        route.fulfill(content_type="text/html", body="<body></body>")
    elif url in {"http://localhost/" + name for name in MODULES}:
        route.fulfill(content_type="application/javascript", path=BASE / url.split("/")[-1])
    else:
        route.abort()


def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"), headless=True,
                                     args=["--enable-unsafe-webgpu", "--use-angle=swiftshader",
                                           "--enable-features=Vulkan"])
        page = browser.new_page(service_workers="block")
        page.route("**/*", local_only)
        page.goto("http://localhost/")
        result = page.evaluate("""async () => {
            const {ux} = await import('./ux_runtime.js');
            await import('./ux_webgpu.js');
            const small = await ux.gpuVectorAdd([1,2,3],[4,5,6]);
            const count = 65;
            const gpu = ux.webgpu;
            const device = gpu.device;
            device.pushErrorScope('validation');
            const large = await ux.gpuVectorAdd(Array.from({length:count},(_,i)=>i),Array(count).fill(2));
            const empty = await ux.gpuVectorAdd([], []);
            const rejected = [];
            for (const args of [[[1],[]],[{length:2**40},{length:2**40}]]) {
                try { await ux.gpuVectorAdd(...args); }
                catch (err) { rejected.push(err.message); }
            }
            const occupied = document.createElement('canvas');
            occupied.getContext('2d');
            try { await gpu.init(occupied); }
            catch (err) { rejected.push(err.message); }
            if (gpu.device !== device || !gpu.ready) throw new Error('Lost previous device');
            const source = new Float32Array([91, 3, 5, 92]);
            const view = gpu.createBuffer(source.subarray(1,3),
                GPUBufferUsage.MAP_READ | GPUBufferUsage.COPY_DST);
            let slice;
            try {
                await view.mapAsync(GPUMapMode.READ);
                slice = Array.from(new Float32Array(view.getMappedRange()));
            } finally { view.destroy(); }
            const validation = await device.popErrorScope();
            return {small, large, empty, rejected, slice, adapter:gpu.adapter.info?.description,
                    validation:validation?.message ?? null};
        }""")
        expected = {"small": [5, 7, 9], "large": list(range(2, 67)), "empty": [],
                    "rejected": ["computeVectorAdd length mismatch", "UXB_WEBGPU_VECTOR_SIZE",
                                 "UXB_WEBGPU_CONTEXT_UNAVAILABLE"],
                    "slice": [3, 5], "validation": None}
        if any(result.get(key) != value for key, value in expected.items()):
            raise ValueError(result)
        result["chromium"] = browser.version
        result["modules"] = {name: hashlib.sha256((BASE / name).read_bytes()).hexdigest() for name in MODULES}
        browser.close()
        return result


if __name__ == "__main__":
    report = run()
    Path(sys.argv[1]).write_text(json.dumps(report, indent=2), encoding="utf8")
    print("PASS WebGPU", report["chromium"], report.get("adapter"))
