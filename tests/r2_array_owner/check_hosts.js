// Run against the JS source and the emitted WASM host from the six-engine run.
const assert = require("node:assert/strict");
const path = require("node:path");
require("../../runtime/js/common/ux_runtime_core.js");
const data = globalThis.uxb.data;
const owner = data.arrayNew(2, 0, 0);
for (let i = 0; i < 10000; i++) {
    const old = data.refAlias(owner);
    assert.equal(old, data.refAlias(owner));
    data.arrayStore(old, 0, i);
    assert.equal(data.arrayResize(owner, 3, 0, 0, true), owner);
    assert.equal(data.arrayLoad(owner, 0), i);
    assert.throws(() => data.arrayLoad(old, 0), /invalid or expired REF/);
}
console.log("JS 10000/10000");

// Record the array table at creation without changing the generated file.
const originalMap = globalThis.Map;
let table;
try {
    globalThis.Map = class extends originalMap {
        constructor(...args) {
            super(...args);
            if (new.target.name === "ArrayHandles") table = this;
        }
    };
    require(path.resolve(process.argv[2], "fresh/WASM/ux_wasm_runtime.js"));
} finally {
    globalThis.Map = originalMap;
}
const call = globalThis.uxbWasmImports.ux.host_call4;
const array = call(80, 2, 0, 0, 0);
assert.ok(table);
const start = table.size;
for (let i = 0; i < 10000; i++) {
    const ref = call(88, array);
    assert.equal(ref, call(88, array));
    call(82, ref, 0, i);
    assert.equal(call(85, array, 0, 2, 1), array);
    assert.equal(call(81, array, 0), i);
    assert.throws(() => call(81, ref, 0), /invalid or expired REF/);
    assert.equal(table.size, start);
}
console.log("WASM host 10000/10000");
