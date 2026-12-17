// Run the generated cursor WASM in both host callback and terminal modes.
const assert = require("node:assert/strict");
const path = require("node:path");
const {spawnSync} = require("node:child_process");
const fs = require("node:fs");

const script = path.resolve(process.argv[2], "six_engines/cursor/WASM/run_wasm.js");
const expected = fs.readFileSync(path.join(__dirname, "expected/cursor.txt"), "utf8").replaceAll("\r\n", "\n");
function invoke(preload) {
  const result = spawnSync(process.execPath, ["-e", preload, script], {encoding: "utf8"});
  assert.ifError(result.error);
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stderr, "");
  return result.stdout.replaceAll("\r\n", "\n");
}
assert.equal(invoke(`
  const calls = [];
  globalThis.ux = {
    cls() { calls.push(["cls"]); },
    locate(r,c) { calls.push(["locate",r,c]); },
    color(f,b) { calls.push(["color",f,b]); }
  };
  process.on("exit", () => require("node:assert/strict").deepEqual(calls,
    [["cls"], ["locate",5,7], ["color",14,1], ["cls"]]));
  require(process.argv[1]);
`), expected);
const clear = "\x1b[2J\x1b[H";
const terminal = invoke(`
  Object.defineProperty(process.stdout, "isTTY", {value: true});
  require(process.argv[1]);
`);
assert.equal(terminal, clear + "\x1b[5;7H\x1b[93;44m" + expected.replace("5\n7\n", "5\n7\n" + clear));
console.log("PASS WASM console callbacks and ANSI output");
