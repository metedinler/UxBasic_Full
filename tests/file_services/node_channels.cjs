'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
require('../../runtime/js/common/ux_runtime_core.js');

async function verify() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'uxb-files-'));
  const call = (name, ...args) => globalThis.uxb.host.call(name, args);
  try {
    const file = path.join(dir, 'data');
    for (const invalid of [0, 256, 1.5]) {
      await assert.rejects(call('OPEN', file, 'OUTPUT', invalid), /CHANNEL|ARGUMENT/);
    }
    assert.equal(fs.existsSync(file), false);
    for (const mode of ['OUTPUT', 'APPEND']) {
      await call('OPEN', file, mode, 255);
      await assert.rejects(call('OPEN', file, mode, 255), /IN_USE/);
      await call('FILE_PRINT_BEGIN', 255);
      await call('FILE_PRINT_ITEM', 'İ'.repeat(3000), ',');
      await call('FILE_PRINT_ITEM', 42, '');
      await call('FILE_PRINT_END');
      await call('CLOSE', 255);
    }
    await call('OPEN', file, 'INPUT', 1);
    assert.equal(await call('LOF', 1), fs.statSync(file).size);
    for (let i = 0; i < 2; i++) {
      assert.equal(await call('EOF', 1), 0);
      assert.equal(await call('INPUTF', 1), 'İ'.repeat(3000) + '\t42');
    }
    assert.equal(await call('EOF', 1), -1);
    await call('CLOSE');
    await assert.rejects(call('LOF', 1), /NOT_OPEN/);
    for (const mode of ['RANDOM', 'BINARY']) {
      await call('OPEN', path.join(dir, mode), mode, 2);
      await call('PUT', 2, -12345);
      assert.equal(await call('LOF', 2), 4);
      await call('SEEK', 2, 1);
      assert.equal(await call('GET', 2), -12345);
      await assert.rejects(call('GET', 2), /PAST_END/);
      await call('CLOSE', 2);
    }
  } finally {
    await call('CLOSE');
    fs.rmSync(dir, {recursive:true, force:true});
  }
  globalThis.uxb.host.install(name => 'custom:' + name);
  assert.equal(await call('OPEN'), 'custom:OPEN');
  console.log('PASS Node file channels');
}
verify().catch(error => { console.error(error); process.exitCode = 1; });
