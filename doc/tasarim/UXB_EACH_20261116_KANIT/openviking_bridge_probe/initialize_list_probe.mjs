/** Isolated MCP transport evidence: initialize/list only, never tools/call. */
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn } from 'node:child_process';
import { StringDecoder } from 'node:string_decoder';
import { fileURLToPath, pathToFileURL } from 'node:url';

const output = path.dirname(fileURLToPath(import.meta.url));
const sdk = path.join(process.env.USERPROFILE, 'Zotero/chlorellaOS_migrated/chlorellaOS_20260222_221441/tools/ai-stack/gitnexus-runtime/node_modules/@modelcontextprotocol/sdk/dist/esm');
const { Client } = await import(pathToFileURL(path.join(sdk, 'client/index.js')).href);
const { StdioClientTransport } = await import(pathToFileURL(path.join(sdk, 'client/stdio.js')).href);
const { serializeMessage } = await import(pathToFileURL(path.join(sdk, 'shared/stdio.js')).href);
const environment = { PATH: path.join(process.env.SystemRoot, 'System32') };
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');

class RecordingTransport extends StdioClientTransport {
  constructor(bridge, chunked = false) {
    super({ command: process.execPath, args: [bridge], cwd: output, env: environment, stderr: 'pipe' });
    this.chunked = chunked;
    this.sent = [];
    this.received = [];
    this.errors = [];
    this.stderr.on('data', chunk => this.errors.push(Buffer.from(chunk)));
  }
  async start() {
    await super.start();
    this._process.stdout.on('data', chunk => this.received.push(Buffer.from(chunk)));
  }
  async send(message) {
    if (!['initialize', 'notifications/initialized', 'tools/list'].includes(message.method)) throw new Error('Probe forbids backend methods');
    const serialized = serializeMessage(message);
    const wire = this.chunked ? '\r\n\n' + serialized.replace(/\n$/, '\r\n') : serialized;
    const row = { message, wire, chunks_hex: [] };
    this.sent.push(row);
    if (!this.chunked) return super.send(message);
    const bytes = Buffer.from(wire, 'utf8');
    const lengths = [1, 3, 2, 5];
    for (let at = 0, index = 0; at < bytes.length; index++) {
      const part = bytes.subarray(at, at + lengths[index % lengths.length]);
      row.chunks_hex.push(part.toString('hex'));
      await new Promise((resolve, reject) => this._process.stdin.write(part, error => error ? reject(error) : resolve()));
      at += part.length;
    }
  }
}

async function sdkCase(label, bridge, chunked, expectedSuccess) {
  const transport = new RecordingTransport(bridge, chunked);
  const client = new Client({ name: 'UXB Türkçe taşıma denetimi', version: '1.0.0' }, { capabilities: {} });
  const row = { label, expected_success: expectedSuccess, bridge, sdk_client: true, backend_requests: 0 };
  try {
    await client.connect(transport, { timeout: expectedSuccess ? 5000 : 2000 });
    const list = await client.listTools({}, { timeout: 5000 });
    row.connected = true;
    row.tool_names = list.tools.map(tool => tool.name);
    row.observed_success = list.tools.length === 6;
  } catch (error) {
    row.connected = false;
    row.observed_success = false;
    row.error = { name: error.name, code: error.code, message: error.message };
  } finally {
    await client.close().catch(() => {});
    await transport.close();
    row.tx = transport.sent;
    row.rx = Buffer.concat(transport.received).toString('utf8');
    row.stderr = Buffer.concat(transport.errors).toString('utf8');
  }
  row.passed = expectedSuccess ? row.observed_success && !row.stderr :
    !row.observed_success && row.error?.code === -32001 && !row.rx && !row.stderr;
  return row;
}

async function idBoundaryCase(bridge) {
  const child = spawn(process.execPath, [bridge], { cwd: output, env: { ...process.env, ...environment }, windowsHide: true, stdio: ['pipe', 'pipe', 'pipe'] });
  const outputChunks = [], errors = [], messages = [];
  const decoder = new StringDecoder('utf8');
  let buffer = '', timer, complete, failure;
  const received = new Promise((resolve, reject) => { complete = resolve; failure = reject; timer = setTimeout(() => reject(new Error('Boundary response timeout')), 5000); });
  child.stdout.on('data', part => {
    outputChunks.push(Buffer.from(part)); buffer += decoder.write(part);
    while (buffer.includes('\n')) {
      const at = buffer.indexOf('\n'), line = buffer.slice(0, at).replace(/\r$/, ''); buffer = buffer.slice(at + 1);
      if (!line.trim()) continue;
      try { messages.push(JSON.parse(line)); } catch (error) { failure(error); }
      if (messages.length === 2) complete();
    }
  });
  child.stderr.on('data', part => errors.push(Buffer.from(part)));
  const requests = [
    { jsonrpc: '2.0', id: 0, method: 'initialize', params: { protocolVersion: '2024-11-05', capabilities: {}, clientInfo: { name: 'İ', version: '1' } } },
    { jsonrpc: '2.0', id: 'istek-İ-ç', method: 'tools/list', params: {} }
  ];
  const wire = '\r\n' + requests.map(request => JSON.stringify(request)).join('\r\n\n') + '\r\n\n';
  const chunks = [];
  const row = { label: 'chunked_CRLF_blanklines_numeric_and_unicode_string_ids', sdk_client: false, requests, tx: wire, chunks_hex: chunks, backend_requests: 0 };
  try {
    for (const byte of Buffer.from(wire, 'utf8')) {
      const part = Buffer.from([byte]); chunks.push(part.toString('hex'));
      await new Promise((resolve, reject) => child.stdin.write(part, error => error ? reject(error) : resolve()));
    }
    await received;
    row.passed = messages.length === 2 && messages[0].id === 0 && messages[1].id === 'istek-İ-ç' && messages[1].result.tools.length === 6 && errors.length === 0;
  } catch (error) { row.passed = false; row.error = error.message; }
  finally {
    clearTimeout(timer);
    child.stdin.end();
    await new Promise(resolve => { if (child.exitCode !== null) resolve(); else child.once('close', resolve); });
    row.rx = Buffer.concat(outputChunks).toString('utf8'); row.stderr = Buffer.concat(errors).toString('utf8'); row.responses = messages;
  }
  return row;
}

const original = path.join(output, 'server_original.mjs');
const adapter = path.join(output, 'server_ndjson.mjs');
const results = [await sdkCase('original_ContentLength_with_standard_SDK', original, false, false),
                 await sdkCase('NDJSON_adapter_with_standard_SDK', adapter, false, true),
                 await sdkCase('NDJSON_adapter_SDK_chunked_CRLF_blanklines', adapter, true, true),
                 await idBoundaryCase(adapter)];
const report = { schema: 'uxb.openviking_stdio_probe.v1', original_copy_sha256: digest(await fs.readFile(original)), adapter_sha256: digest(await fs.readFile(adapter)),
  third_party_sdk_modified: false, original_bridge_modified: false, http_backend_started: false, backend_methods_called: false,
  cases: results, passed: results.filter(row => row.passed).length, total: results.length };
await fs.writeFile(path.join(output, 'protocol_results.json'), JSON.stringify(report, null, 2));
console.log(JSON.stringify({ passed: report.passed, total: report.total }));
if (report.passed !== report.total) process.exitCode = 1;
