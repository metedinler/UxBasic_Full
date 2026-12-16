// Read-only service/bridge acceptance. No resource ingestion or model training.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import { pathToFileURL } from 'node:url';

const output = path.resolve(process.argv[2]);
const project = path.join(process.env.USERPROFILE, 'Zotero/chlorellaOS_migrated/chlorellaOS_20260222_221441');
const bridge = path.join(project, 'tools/openviking-mcp-bridge/server.js');
const sdk = path.join(project, 'tools/ai-stack/gitnexus-runtime/node_modules/@modelcontextprotocol/sdk/dist/esm');
const { Client } = await import(pathToFileURL(path.join(sdk, 'client/index.js')).href);
const { StdioClientTransport } = await import(pathToFileURL(path.join(sdk, 'client/stdio.js')).href);
const digest = async file => crypto.createHash('sha256').update(await fs.readFile(file)).digest('hex');
const before = await digest(bridge);
const transport = new StdioClientTransport({ command: process.execPath, args: [bridge], cwd: project, stderr: 'pipe' });
const errors = [];
transport.stderr.on('data', chunk => errors.push(Buffer.from(chunk)));
const client = new Client({ name: 'UXB OpenViking live acceptance', version: '1.0.0' }, { capabilities: {} });
const report = { schema: 'uxb.openviking.live_probe.v1', dateUtc: new Date().toISOString(), bridge, bridgeSha256Before: before,
  hostRegistrationReloadVerified: false, ingestion: false, paidProvider: false, checks: [] };
try {
  await client.connect(transport, { timeout: 10000 });
  report.tools = (await client.listTools({}, { timeout: 10000 })).tools.map(tool => tool.name);
  const calls = [
    ['openviking.status', {}, text => text.includes('[system] (healthy)')],
    ['openviking.ls', { uri: 'viking://resources/' }, text => text.includes('uxb_ai_koordinasyon')],
    ['openviking.find', { query: 'S-722 FINALLY RETURN STRING sahiplik', topk: 3 }, text => text.includes('viking://resources/') && !text.includes('unexpected argument')],
    ['openviking.grep', { pattern: 'STRING', uri: 'viking://resources/kasa_uxb_tasarimlar/IMALAT-17-S722-DIM-STRING' }, text => text.includes('DIM STRING')],
    ['openviking.tree', { uri: 'viking://resources/kasa_uxb_tasarimlar/IMALAT-17-S722-DIM-STRING', depth: 1 }, text => text.includes('IMALAT-17-S722-DIM-STRING')],
  ];
  for (const [name, args, accept] of calls) {
    const result = await client.callTool({ name, arguments: args }, undefined, { timeout: 60000 });
    const text = (result.content || []).filter(item => item.type === 'text').map(item => item.text).join('\n');
    report.checks.push({ name, args, result, passed: !result.isError && accept(text) });
  }
} catch (error) {
  report.error = { name: error.name, message: error.message };
} finally {
  await client.close().catch(() => {});
  await transport.close();
  report.stderr = Buffer.concat(errors).toString('utf8');
}
report.bridgeSha256After = await digest(bridge);
report.passed = !report.error && !report.stderr && report.tools?.length === 6 && report.checks.length === 5
  && report.checks.every(item => item.passed) && before === report.bridgeSha256After;
await fs.writeFile(output, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ passed: report.passed, checks: report.checks.map(({ name, passed }) => ({ name, passed })), bridgeSha256: before }));
if (!report.passed) process.exitCode = 1;
