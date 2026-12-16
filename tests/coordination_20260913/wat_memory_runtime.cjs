const fs = require('node:fs');
const assert = require('node:assert/strict');
(async () => {
  const { instance } = await WebAssembly.instantiate(fs.readFileSync(process.argv[2]));
  const m = instance.exports;
  for (const width of [1, 2, 4]) {
    const value = width === 1 ? 0xfe : width === 2 ? 0xfedc : 0x12345678;
    assert.equal(m.store(0, 64, value, width), 1);
    assert.equal(m.load(0, 64, width), value);
    assert.equal(m.fill(0, 128, value, 3, width), 1);
    for (let i = 0; i < 3; i++) assert.equal(m.load(0, 128 + i * width, width), value);
    assert.equal(m.copy(0, 128, 256, 3, width), 1);
    for (let i = 0; i < 3; i++) assert.equal(m.load(0, 256 + i * width, width), value);
    m.fill(0, 128, 0, 0, width);
    assert.equal(m.load(0, 128, width), value);
  }
  const bytes = new Uint8Array(m.memory.buffer);
  bytes.set([10, 20, 30, 40], 512);
  m.copy(0, 512, 513, 3, 1);
  assert.deepEqual(Array.from(bytes.slice(512, 516)), [10, 10, 20, 30]);
  bytes.set([65, 0, 66], 600);
  const ptr = m.read_sequence(0, 600, 3);
  assert.deepEqual(Array.from(bytes.slice(ptr, ptr + 4)), [65, 0, 66, 0]);
  assert.equal(m.write_sequence(0, 700, ptr, 3), 1);
  assert.deepEqual(Array.from(bytes.slice(700, 703)), [65, 0, 66]);
  for (const call of [
    () => m.load(0, 0, 3), () => m.store(0, 0, 1, 3), () => m.fill(0, 0, 1, 1, 3),
    () => m.load(0, bytes.length, 1), () => m.read_sequence(0, 0, 65536),
    () => m.load(2, 0, 1), () => m.store(2, 0, 0, 1),
    () => m.copy(2, 0, 0, 1, 1), () => m.fill(2, 0, 0, 1, 1),
    () => m.read_sequence(2, 0, 1), () => m.write_sequence(2, 0, 0, 1)
  ]) assert.throws(call, WebAssembly.RuntimeError);
  console.log('WAT_MEMORY_RUNTIME_PASS');
})().catch(e => { console.error(e); process.exitCode = 1; });
