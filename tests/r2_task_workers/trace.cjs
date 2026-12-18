// Preload in the generated Node process and its workers. No runtime stubs.
const { isMainThread, threadId, workerData } = require('node:worker_threads');
const fs = require('node:fs');
if (!isMainThread && workerData?.uxbLane) {
    fs.writeFileSync('worker-' + threadId + '.json', JSON.stringify({
        threadId, lane: workerData.uxbLane, args: workerData.args
    }, (_, v) => typeof v === 'bigint' ? String(v) : v), {flag: 'wx'});
}
