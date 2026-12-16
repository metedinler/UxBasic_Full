// Real generated code: external exports must still turn pending THROW into rejection.
const path = require('node:path');
const fs = require('node:fs');
const Module = require('node:module');
const filename = path.resolve(process.argv[2]);
const source = fs.readFileSync(filename, 'utf8');
const guard = 'if (!globalThis.uxb || globalThis.uxb.autoRun !== false)';
if (source.split(guard).length !== 2) throw new Error('Expected exactly one generated autorun guard');
// Set this after embedded runtime initialization, which replaces the old global.
// All generated routines and the public export wrappers remain unchanged.
const loaded = new Module(filename, module);
loaded.filename = filename;
loaded.paths = Module._nodeModulePaths(path.dirname(filename));
loaded._compile(source.replace(guard, 'globalThis.uxb.autoRun = false;\n' + guard), filename);
(async () => {
  let rejected = false;
  try {
    await globalThis.uxb.exports.RAISEEXTERNAL();
  } catch (error) {
    if (String(error.message) !== '91') throw error;
    rejected = true;
    console.log('EXTERNAL_ERROR:91');
  }
  if (!rejected) throw new Error('External THROW was silently accepted');
  const good = await globalThis.uxb.exports.GOODEXTERNAL();
  if (Number(good) !== 42) throw new Error('Exception state leaked into next external call');
  console.log('42');
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
