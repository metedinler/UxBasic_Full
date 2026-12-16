import { execFile } from "node:child_process";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);
const TOOL_PREFIX = "openviking";

function writeMessage(message) {
  const json = JSON.stringify(message);
  const payload = `Content-Length: ${Buffer.byteLength(json, "utf8")}\r\n\r\n${json}`;
  process.stdout.write(payload);
}

function createError(id, code, message, data) {
  return { jsonrpc: "2.0", id, error: { code, message, data } };
}

function createResult(id, result) {
  return { jsonrpc: "2.0", id, result };
}

async function runOv(args, timeoutMs = 120000) {
  const mergedEnv = {
    ...process.env,
    NO_COLOR: "1",
  };

  try {
    const { stdout, stderr } = await execFileAsync("ov", args, {
      timeout: timeoutMs,
      windowsHide: true,
      maxBuffer: 10 * 1024 * 1024,
      env: mergedEnv,
    });

    const out = [stdout?.trim(), stderr?.trim()].filter(Boolean).join("\n").trim();
    return out || "Command completed with no output.";
  } catch (error) {
    const details = [
      error?.message,
      error?.stdout?.toString?.().trim?.(),
      error?.stderr?.toString?.().trim?.(),
    ]
      .filter(Boolean)
      .join("\n")
      .trim();

    throw new Error(details || "OpenViking command failed.");
  }
}

function textResult(text) {
  return {
    content: [{ type: "text", text }],
  };
}

function getTools() {
  return [
    {
      name: `${TOOL_PREFIX}.status`,
      description: "Check OpenViking server status via `ov status`.",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
    },
    {
      name: `${TOOL_PREFIX}.addResource`,
      description: "Add a resource URL or path to OpenViking via `ov add-resource`.",
      inputSchema: {
        type: "object",
        properties: {
          uri: { type: "string", description: "HTTP(S), Git URL, or file path." },
          wait: { type: "boolean", default: true },
        },
        required: ["uri"],
        additionalProperties: false,
      },
    },
    {
      name: `${TOOL_PREFIX}.find`,
      description: "Semantic find on OpenViking resources via `ov find`.",
      inputSchema: {
        type: "object",
        properties: {
          query: { type: "string" },
          topk: { type: "integer", minimum: 1, maximum: 100 },
        },
        required: ["query"],
        additionalProperties: false,
      },
    },
    {
      name: `${TOOL_PREFIX}.ls`,
      description: "List virtual paths in OpenViking via `ov ls`.",
      inputSchema: {
        type: "object",
        properties: {
          uri: { type: "string", default: "viking://resources/" },
        },
        additionalProperties: false,
      },
    },
    {
      name: `${TOOL_PREFIX}.tree`,
      description: "Show resource tree via `ov tree`.",
      inputSchema: {
        type: "object",
        properties: {
          uri: { type: "string" },
          depth: { type: "integer", minimum: 1, maximum: 8, default: 2 },
        },
        required: ["uri"],
        additionalProperties: false,
      },
    },
    {
      name: `${TOOL_PREFIX}.grep`,
      description: "Search inside OpenViking resources via `ov grep`.",
      inputSchema: {
        type: "object",
        properties: {
          pattern: { type: "string" },
          uri: { type: "string" },
        },
        required: ["pattern", "uri"],
        additionalProperties: false,
      },
    },
  ];
}

async function handleToolCall(name, args = {}) {
  switch (name) {
    case `${TOOL_PREFIX}.status`:
      return textResult(await runOv(["status"]));
    case `${TOOL_PREFIX}.addResource`: {
      const commandArgs = ["add-resource", args.uri];
      if (args.wait !== false) commandArgs.push("--wait");
      return textResult(await runOv(commandArgs, 10 * 60 * 1000));
    }
    case `${TOOL_PREFIX}.find`: {
      const commandArgs = ["find", args.query];
      if (typeof args.topk === "number") commandArgs.push("--topk", String(args.topk));
      return textResult(await runOv(commandArgs));
    }
    case `${TOOL_PREFIX}.ls`:
      return textResult(await runOv(["ls", args.uri || "viking://resources/"]));
    case `${TOOL_PREFIX}.tree`: {
      const depth = typeof args.depth === "number" ? args.depth : 2;
      return textResult(await runOv(["tree", args.uri, "-L", String(depth)]));
    }
    case `${TOOL_PREFIX}.grep`:
      return textResult(await runOv(["grep", args.pattern, "--uri", args.uri]));
    default:
      throw new Error(`Unknown tool: ${name}`);
  }
}

let buffer = "";

function processBuffer() {
  while (true) {
    const headerEnd = buffer.indexOf("\r\n\r\n");
    if (headerEnd === -1) return;

    const headerText = buffer.slice(0, headerEnd);
    const lengthMatch = headerText.match(/Content-Length:\s*(\d+)/i);
    if (!lengthMatch) {
      buffer = "";
      return;
    }

    const contentLength = Number(lengthMatch[1]);
    const messageStart = headerEnd + 4;
    const messageEnd = messageStart + contentLength;

    if (buffer.length < messageEnd) return;

    const raw = buffer.slice(messageStart, messageEnd);
    buffer = buffer.slice(messageEnd);

    let message;
    try {
      message = JSON.parse(raw);
    } catch {
      continue;
    }

    void handleMessage(message);
  }
}

async function handleMessage(message) {
  const { id, method, params } = message;

  try {
    if (method === "initialize") {
      writeMessage(
        createResult(id, {
          protocolVersion: "2024-11-05",
          capabilities: {
            tools: { listChanged: false },
          },
          serverInfo: {
            name: "openviking-mcp-bridge",
            version: "1.0.0",
          },
        }),
      );
      return;
    }

    if (method === "notifications/initialized") {
      return;
    }

    if (method === "ping") {
      writeMessage(createResult(id, {}));
      return;
    }

    if (method === "tools/list") {
      writeMessage(createResult(id, { tools: getTools() }));
      return;
    }

    if (method === "tools/call") {
      const toolName = params?.name;
      const argumentsObj = params?.arguments || {};
      const result = await handleToolCall(toolName, argumentsObj);
      writeMessage(createResult(id, result));
      return;
    }

    writeMessage(createError(id, -32601, `Method not found: ${method}`));
  } catch (error) {
    writeMessage(createError(id, -32000, error?.message || "Unhandled MCP error"));
  }
}

process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  buffer += chunk;
  processBuffer();
});

process.stdin.on("error", () => {
  process.exit(1);
});
