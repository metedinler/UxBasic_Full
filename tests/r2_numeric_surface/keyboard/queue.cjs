const assert = require("node:assert/strict");
const keys = [65, 66];
const calls = [];
globalThis.uxbKeyInput = {
  inkey(flags) {
    calls.push(["INKEY", flags]);
    return keys.shift() ?? 0;
  },
  getkey() {
    calls.push(["GETKEY"]);
    assert.ok(keys.length, "GETKEY cannot block in this test");
    return keys.shift();
  }
};
process.on("exit", () => assert.deepEqual(calls, [["INKEY", 7], ["GETKEY"], ["INKEY", 0]]));
