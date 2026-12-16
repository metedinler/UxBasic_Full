// Exercise the real custom bridge file with the installed SDK. No backend calls.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';

const output = path.dirname(fileURLToPath(import.meta.url));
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
const client = new Client({ name: 'UXB deployed bridge transport proof', version: '1.0.0' }, { capabilities: {} });
const report = { schema: 'uxb.openviking.deployed_transport.v1', dateUtc: new Date().toISOString(),
  bridge, bridgeSha256Before: before, backendCalls: 0, backendStarted: false,
  hostRegistrationVerified: false, sdkPatched: false };
try {
  await client.connect(transport, { timeout: 5000 });
  const result = await client.listTools({}, { timeout: 5000 });
  report.toolNames = result.tools.map(tool => tool.name);
  report.connected = true;
} catch (error) {
  report.connected = false;
  report.error = { name: error.name, code: error.code, message: error.message };
} finally {
  await client.close().catch(() => {});
  await transport.close();
  report.stderr = Buffer.concat(errors).toString('utf8');
}
report.bridgeSha256After = await digest(bridge);
report.passed = report.connected && report.toolNames.length === 6 && !report.stderr
  && before === '3d8c297e95f350f1a78d008a39030c6b30525faadae67f67cb20e410603aecb9'
  && before === report.bridgeSha256After;
await fs.writeFile(path.join(output, 'DEPLOYED_TRANSPORT.json'), JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ passed: report.passed, connected: report.connected, tools: report.toolNames, backendStarted: false }));
if (!report.passed) process.exitCode = 1;
