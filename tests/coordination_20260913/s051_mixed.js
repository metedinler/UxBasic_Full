/*
 * uXBasic JavaScript host contract v1.
 * Source of truth for generated JS, browser providers and QuickJS providers.
 *
 * Public global: globalThis.uxb
 * Temporary compatibility alias: globalThis.ux -> globalThis.uxb.compat
 */
(function bootstrapUxBasicRuntime(globalObject) {
  "use strict";

  const CONTRACT_VERSION = 1;
  const existing = globalObject.uxb;
  if (existing && existing.contractVersion === CONTRACT_VERSION && existing.compat) {
    if (!globalObject.ux) globalObject.ux = existing.compat;
    return;
  }

  const state = {
    out: [],
    pending: "",
    channel: "screen",
    cursor: { row: 1, col: 1 },
    colorState: [],
    seed: 1,
    canvas: null,
    ctx: null,
    sink: null,
  };

  const fail = (code, message) => {
    const error = new Error(String(message || code));
    error.code = String(code);
    throw error;
  };

  const uxb = {
    contractVersion: CONTRACT_VERSION,
    autoRun: true,
    provider: Object.freeze({ name: "unbound", version: "0", capabilities: [] }),
    exports: Object.create(null),
    system: {},
    file: {},
    net: {},
    storage: {},
    audio: {},
    input: {},
    ai: {},
    wasm: {},
  };

  uxb.console = {
    setSink(sink) {
      if (!sink || (typeof sink.write !== "function" && typeof sink.writeLine !== "function")) {
        return fail("UXB_BAD_CONSOLE_SINK", "console sink must provide write or writeLine");
      }
      state.sink = sink;
      return 1;
    },
    print(...args) {
      const text = args.map(value => String(value)).join(" ");
      state.pending += text;
      return text;
    },
    println(...args) {
      const text = args.map(value => String(value)).join(" ");
      const line = state.pending + text;
      state.pending = "";
      state.out.push(line);
      if (state.sink && typeof state.sink.writeLine === "function") {
        state.sink.writeLine(line);
      } else if (typeof globalObject.console !== "undefined" && typeof globalObject.console.log === "function") {
        globalObject.console.log(line);
      }
      return line;
    },
    clear() {
      state.out.length = 0;
      state.pending = "";
      return 0;
    },
    lines() {
      return state.out.slice();
    },
  };

  uxb.time = {
    now: () => Date.now(),
    timer: () => Date.now() / 1000,
  };

  uxb.random = {
    seed(value = Date.now()) {
      state.seed = (Number(value) || 1) >>> 0;
      return state.seed;
    },
    u32() {
      state.seed = (Math.imul(1664525, state.seed) + 1013904223) >>> 0;
      return state.seed;
    },
    next() {
      return uxb.random.u32() / 4294967296;
    },
  };

  uxb.lang = {
    typeOf(value) {
      if (Array.isArray(value)) return "ARRAY";
      if (value === null || value === undefined) return "VOID";
      if (typeof value === "bigint") return "BIGINT";
      if (typeof value === "number") return "NUMBER";
      if (typeof value === "string") return "STRING";
      if (typeof value === "boolean") return "BOOLEAN";
      if (typeof value === "function") return "FUNCTION";
      return String(typeof value).toUpperCase();
    },
    sizeOf(name) {
      const key = String(name || "").toUpperCase();
      const sizes = {
        I8: 1, U8: 1, BYTE: 1, BOOLEAN: 1,
        I16: 2, U16: 2,
        I32: 4, U32: 4, F32: 4,
        I64: 8, U64: 8, F64: 8, PTR: 8, STRPTR: 8, OBJECT: 8,
        ANY: 16, VARIANT: 16, BIGINT: 16, BIGF: 32, BIGD: 32, BALL: 1,
      };
      if (!(key in sizes)) return fail("UXB_SIZEOF_LAYOUT_MISSING", `SIZEOF layout missing: ${key}`);
      return sizes[key];
    },
    offsetOf() {
      return fail("UXB_OFFSETOF_METADATA_REQUIRED", "OFFSETOF requires emitted layout metadata");
    },
    pointerOf() {
      return fail("UXB_POINTER_UNAVAILABLE", "pointer values are not available on the JavaScript target");
    },
    builtin(name, args = []) {
      const op = String(name || "").toUpperCase();
      const a = Array.isArray(args) ? args : [];
      switch (op) {
        case "ABS": return Math.abs(Number(a[0] || 0));
        case "SQR":
        case "SQRT": return Math.sqrt(Number(a[0] || 0));
        case "SIN": return Math.sin(Number(a[0] || 0));
        case "COS": return Math.cos(Number(a[0] || 0));
        case "TAN": return Math.tan(Number(a[0] || 0));
        case "ATN": return Math.atan(Number(a[0] || 0));
        case "LOG": return Math.log(Number(a[0] || 0));
        case "EXP": return Math.exp(Number(a[0] || 0));
        case "FIX":
        case "INT":
        case "CINT":
        case "CLNG": return Math.trunc(Number(a[0] || 0));
        case "CSNG":
        case "CDBL":
        case "VAL": return Number(a[0] || 0);
        case "SGN": return Math.sign(Number(a[0] || 0));
        case "RND": return uxb.random.next();
        case "TIMER": return uxb.time.timer();
        case "ASC": return String(a[0] || "").charCodeAt(0) || 0;
        case "CHR": return String.fromCharCode(Number(a[0] || 0));
        case "STR": return String(a[0]);
        case "LEN": return String(a[0] ?? "").length;
        case "LEFT": return String(a[0] ?? "").substring(0, Number(a[1] || 0));
        case "RIGHT": {
          const source = String(a[0] ?? "");
          return source.substring(Math.max(0, source.length - Number(a[1] || 0)));
        }
        case "MID": {
          const source = String(a[0] ?? "");
          const start = Math.max(0, Number(a[1] || 1) - 1);
          return source.substring(start, start + Number(a[2] || source.length));
        }
        case "INSTR": return String(a[0] ?? "").indexOf(String(a[1] ?? "")) + 1;
        case "LCASE": return String(a[0] ?? "").toLowerCase();
        case "UCASE": return String(a[0] ?? "").toUpperCase();
        case "LTRIM": return String(a[0] ?? "").replace(/^\s+/, "");
        case "RTRIM": return String(a[0] ?? "").replace(/\s+$/, "");
        case "TRIM": return String(a[0] ?? "").trim();
        case "SPACE": return " ".repeat(Number(a[0] || 0));
        case "HEX": return Math.trunc(Number(a[0] || 0)).toString(16).toUpperCase();
        case "OCT": return Math.trunc(Number(a[0] || 0)).toString(8);
        case "BIN": return Math.trunc(Number(a[0] || 0)).toString(2);
        case "ROL": return ((a[0] << a[1]) | (a[0] >>> (32 - a[1]))) | 0;
        case "ROR": return ((a[0] >>> a[1]) | (a[0] << (32 - a[1]))) | 0;
        case "POW": return Math.pow(Number(a[0] || 0), Number(a[1] || 0));
        case "BIGINIT": {
          const kind = String(a[0] ?? "").toUpperCase();
          const value = String(a[1] ?? "0");
          if (kind === "BIGI" || kind === "BIGINT") return BigInt(value);
          return fail("UXB_BIG_RUNTIME_REQUIRED", `BIGINIT ${kind} requires a real external precision runtime`);
        }
        default:
          return fail("UXB_JS_BUILTIN_UNSUPPORTED", `unsupported uXBasic builtin on JavaScript target: ${op}`);
      }
    },
  };

  uxb.data = {
    arrayNew(length = 0, fill = 0, lower = 0) {
      const arr = Array(Number(length) || 0).fill(fill);
      arr.__uxbLower = Number(lower) || 0;
      return arr;
    },
    arrayResize(array, length, fill = 0, lower = 0, preserve = false) {
      const next = Array(Number(length) || 0).fill(fill);
      if (preserve && array) { const n = Math.min(array.length, next.length); for (let i = 0; i < n; i++) next[i] = array[i]; }
      next.__uxbLower = Number(lower) || 0;
      return next;
    },
    arrayLoad(array, index) {
      if (!array) return 0;
      const i = (Number(index) | 0) - (Number(array.__uxbLower) || 0);
      return array[i] ?? 0;
    },
    arrayStore(array, index, value) {
      if (!array) return fail("UXB_ARRAY_TARGET_MISSING", "arrayStore target is missing");
      const i = (Number(index) | 0) - (Number(array.__uxbLower) || 0);
      array[i] = value;
      return value;
    },
    memoryRefArray(array, elementBytes = 8) {
      if (!Array.isArray(array)) return fail("UXB_ARRAY_MEMORY_REF", "memoryRefArray requires an array");
      const w = Number(elementBytes)|0; if (![1,2,4,8].includes(w)) return fail("UXB_ARRAY_MEMORY_REF_WIDTH", `unsupported array memory width: ${w}`);
      return { __uxbMemoryRef: "ARRAY", array, elementBytes: w, byteLength: array.length*w };
    },
  };

  uxb.memory = {
    size: 1048576,
    bytes: new Uint8Array(1048576),
    _isRef(value) { return !!(value && typeof value === "object" && value.__uxbMemoryRef === "ARRAY"); },
    _arrayBytes(ref) { const a=ref.array,w=ref.elementBytes|0,out=new Uint8Array(a.length*w),dv=new DataView(out.buffer); for(let i=0;i<a.length;i++){const v=a[i]??0,p=i*w;if(w===1)out[p]=Number(v)&255;else if(w===2)dv.setUint16(p,Number(v)&65535,true);else if(w===4)dv.setUint32(p,Number(v)>>>0,true);else if(w===8)dv.setBigUint64(p,BigInt(v),true);} return out; },
    _writeArrayBytes(ref,bytes) { const a=ref.array,w=ref.elementBytes|0,dv=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength); for(let i=0;i<a.length&&i*w<bytes.byteLength;i++){const p=i*w;if(w===1)a[i]=bytes[p];else if(w===2)a[i]=dv.getUint16(p,true);else if(w===4)a[i]=dv.getUint32(p,true);else if(w===8)a[i]=dv.getBigUint64(p,true);} return 1; },
    _mode(mode) {
      const m = String(mode || "AUTO").toUpperCase();
      if (m === "NATIVE") return fail("UXB_JS_NATIVE_MEMORY_UNAVAILABLE", "native process memory is unavailable on JavaScript target");
      return m === "VIRTUAL" ? "VIRTUAL" : "AUTO";
    },
    _range(addr, count) {
      const a = Number(addr); const n = Number(count);
      if (!Number.isSafeInteger(a) || !Number.isSafeInteger(n) || a < 0 || n < 0 || a > this.size || n > this.size - a) return fail("UXB_MEMORY_RANGE", `memory range out of bounds: ${a}+${n}`);
      return a;
    },
    load(mode, addr, width) {
      this._mode(mode); const w = Number(width);
      if (this._isRef(addr)) { const b = this._arrayBytes(addr); const dv = new DataView(b.buffer); if (w === 1) return b[0] ?? 0; if (w === 2) return dv.getUint16(0, true); if (w === 4) return dv.getUint32(0, true); if (w === 8) return dv.getBigUint64(0, true); return fail("UXB_MEMORY_WIDTH", `unsupported memory load width: ${width}`); }
      const a = this._range(addr, w); const dv = new DataView(this.bytes.buffer);
      if (w === 1) return this.bytes[a];
      if (w === 2) return dv.getUint16(a, true);
      if (w === 4) return dv.getUint32(a, true);
      if (w === 8) return dv.getBigUint64(a, true);
      return fail("UXB_MEMORY_WIDTH", `unsupported memory load width: ${width}`);
    },
    store(mode, addr, value, width) {
      this._mode(mode); const w = Number(width);
      if (this._isRef(addr)) { const b = new Uint8Array(w); const dv = new DataView(b.buffer); if (w === 1) b[0] = Number(value) & 255; else if (w === 2) dv.setUint16(0, Number(value) & 65535, true); else if (w === 4) dv.setUint32(0, Number(value) >>> 0, true); else if (w === 8) dv.setBigUint64(0, BigInt(value), true); else return fail("UXB_MEMORY_WIDTH", `unsupported memory store width: ${width}`); return this._writeArrayBytes(addr, b); }
      const a = this._range(addr, w); const dv = new DataView(this.bytes.buffer);
      if (w === 1) this.bytes[a] = Number(value) & 255;
      else if (w === 2) dv.setUint16(a, Number(value) & 65535, true);
      else if (w === 4) dv.setUint32(a, Number(value) >>> 0, true);
      else if (w === 8) dv.setBigUint64(a, BigInt(value), true);
      else return fail("UXB_MEMORY_WIDTH", `unsupported memory store width: ${width}`);
      return 1;
    },
    copy(mode, src, dst, count, width) {
      this._mode(mode); const n=Number(count)*Number(width); if(this._isRef(src)||this._isRef(dst)){const tmp=this._isRef(src)?this._arrayBytes(src).slice(0,n):this.bytes.slice(this._range(src,n),this._range(src,n)+n);if(this._isRef(dst))return this._writeArrayBytes(dst,tmp);const d=this._range(dst,n);this.bytes.set(tmp,d);return 1;} const s0=this._range(src,n),d0=this._range(dst,n);this.bytes.copyWithin(d0,s0,s0+n);return 1;
    },
    fill(mode, dst, value, count, width) {
      this._mode(mode); const w = Number(width); const n = Number(count); const total = n * w;
      if (this._isRef(dst)) { const b = new Uint8Array(total); const dv = new DataView(b.buffer); for (let i = 0; i < n; i++) { const p = i * w; if (w === 1) b[p] = Number(value) & 255; else if (w === 2) dv.setUint16(p, Number(value) & 65535, true); else if (w === 4) dv.setUint32(p, Number(value) >>> 0, true); else return fail("UXB_MEMORY_WIDTH", `unsupported memory fill width: ${width}`); } return this._writeArrayBytes(dst, b); }
      const d = this._range(dst, total); const dv = new DataView(this.bytes.buffer); const v = Number(value);
      for (let i = 0; i < n; i++) { const p = d + i * w; if (w === 1) this.bytes[p] = v & 255; else if (w === 2) dv.setUint16(p, v & 65535, true); else if (w === 4) dv.setUint32(p, v >>> 0, true); else return fail("UXB_MEMORY_WIDTH", `unsupported memory fill width: ${width}`); }
      return n;
    },
    readSequence(mode, addr, length) {
      this._mode(mode); const n = Number(length); const a = this._range(addr, n); let out = ""; for (let i = 0; i < n; i++) out += String.fromCharCode(this.bytes[a + i]); return out;
    },
    writeSequence(mode, dst, source, length) {
      this._mode(mode); const text = String(source ?? ""); const n = Number(length); if (!Number.isSafeInteger(n) || n < 0 || n > text.length) return fail("UXB_MEMORY_SEQUENCE_LENGTH", "sequence length exceeds source string length"); const d = this._range(dst, n); for (let i = 0; i < n; i++) this.bytes[d + i] = text.charCodeAt(i) & 255; return 1;
    },
  };

  uxb.object = {
    classes: new Map(),
    async create(className = "OBJECT", ...args) {
      const name = String(className || "OBJECT").toUpperCase();
      const spec = this.classes.get(name);
      if (!spec) return fail("UXB_CLASS_NOT_REGISTERED", name);
      const object = { __uxbClass: name, __uxbVTable: spec.slots.slice() };
      const construct = async (key) => { const cur = this.classes.get(String(key).toUpperCase()); if (!cur) return fail("UXB_CLASS_NOT_REGISTERED", key); if (cur.base) await construct(cur.base); if (cur.ctor) { const fn = uxb.exports[cur.ctor]; if (typeof fn !== "function") return fail("UXB_CONSTRUCTOR_NOT_FOUND", cur.ctor); await fn(object, ...args.slice(0, cur.ctorParamCount)); } };
      await construct(name);
      return object;
    },
    registerClass(className, slots = [], ctor = "", dtor = "", base = "", ctorParamCount = 0) {
      this.classes.set(String(className || "OBJECT").toUpperCase(), {slots: Array.isArray(slots) ? slots.slice() : [], ctor: String(ctor || "").toUpperCase(), dtor: String(dtor || "").toUpperCase(), base: String(base || "").toUpperCase(), ctorParamCount: Math.max(0, Number(ctorParamCount)|0)});
      return 1;
    },
    fieldLoad(object, key) {
      return object ? object[key] : undefined;
    },
    fieldStore(object, key, value) {
      if (!object) return fail("UXB_OBJECT_TARGET_MISSING", "fieldStore target is missing");
      object[key] = value;
      return value;
    },
    async callStaticMethod(target, args = []) {
      const fn = uxb.exports[String(target).toUpperCase()];
      if (typeof fn !== "function") return fail("UXB_STATIC_METHOD_NOT_FOUND", target);
      return await fn(...(Array.isArray(args) ? args : []));
    },
    async callMethod(object, target, args = []) {
      if (!object) return fail("UXB_OBJECT_TARGET_MISSING", "callMethod target is missing");
      const fn = uxb.exports[String(target).toUpperCase()];
      if (typeof fn !== "function") return fail("UXB_METHOD_NOT_FOUND", `method not found: ${target}`);
      return await fn(object, ...(Array.isArray(args) ? args : []));
    },
    async virtualCall(object, slot, args = []) {
      if (!object) return fail("UXB_OBJECT_TARGET_MISSING", "virtualCall target is missing");
      const index = Number(slot) | 0;
      const target = object.__uxbVTable && object.__uxbVTable[index];
      if (!target) return fail("UXB_VTABLE_SLOT_MISSING", `vtable slot ${index} is not bound for ${object.__uxbClass}`);
      const fn = uxb.exports[String(target).toUpperCase()];
      if (typeof fn !== "function") return fail("UXB_METHOD_NOT_FOUND", `vtable target not found: ${target}`);
      return await fn(object, ...(Array.isArray(args) ? args : []));
    },
    async delete(object) {
      if (!object || object.__uxbDeleted) return 0;
      const destroy = async (key) => { const cur = this.classes.get(String(key).toUpperCase()); if (!cur) return fail("UXB_CLASS_NOT_REGISTERED", key); if (cur.dtor) { const fn = uxb.exports[cur.dtor]; if (typeof fn !== "function") return fail("UXB_DESTRUCTOR_NOT_FOUND", cur.dtor); await fn(object); } if (cur.base) await destroy(cur.base); };
      await destroy(object.__uxbClass); object.__uxbDeleted = true; return 0;
    },
  };

  uxb.canvas = {
    screen(width = 800, height = 600) {
      if (typeof globalObject.document === "undefined") {
        return fail("UXB_BROWSER_DOM_REQUIRED", "SCREEN requires a browser DOM provider");
      }
      let canvas = globalObject.document.getElementById("ux-canvas");
      if (!canvas) {
        canvas = globalObject.document.createElement("canvas");
        canvas.id = "ux-canvas";
        globalObject.document.body.appendChild(canvas);
      }
      canvas.width = Number(width) || 800;
      canvas.height = Number(height) || 600;
      state.canvas = canvas;
      state.ctx = canvas.getContext("2d");
      if (!state.ctx) return fail("UXB_CANVAS2D_UNAVAILABLE", "Canvas2D context is unavailable");
      return canvas;
    },
    clear() {
      if (state.ctx && state.canvas) state.ctx.clearRect(0, 0, state.canvas.width, state.canvas.height);
      return 0;
    },
    fillRect(x, y, width, height) {
      if (!state.ctx) uxb.canvas.screen();
      state.ctx.fillRect(Number(x) || 0, Number(y) || 0, Number(width) || 0, Number(height) || 0);
      return 0;
    },
    text(x, y, value) {
      if (!state.ctx) uxb.canvas.screen();
      state.ctx.fillText(String(value ?? ""), Number(x) || 0, Number(y) || 0);
      return 0;
    },
  };

  uxb.json = {
    parse(text) {
      return JSON.parse(String(text));
    },
    stringify(value, space = 0) {
      return JSON.stringify(value, (_key, item) => {
        if (typeof item === "bigint") return { $uxbType: "bigint", value: item.toString() };
        return item;
      }, space);
    },
  };

  uxb.host = {
    _call: null,
    install(callFunction) {
      if (typeof callFunction !== "function") return fail("UXB_BAD_HOST_PROVIDER", "host provider must be a function");
      uxb.host._call = callFunction;
      return 1;
    },
    async call(name, args = []) {
      const normalized = String(name || "").toUpperCase();
      switch (normalized) {
        case "SCREEN": return uxb.canvas.screen(args[0], args[1]);
        case "CLS": uxb.console.clear(); return uxb.canvas.clear();
        case "FILLRECT": return uxb.canvas.fillRect(args[0], args[1], args[2], args[3]);
        case "TEXT": return uxb.canvas.text(args[0], args[1], args[2]);
        default:
          if (typeof uxb.host._call !== "function") {
            return fail("UXB_HOST_BINDING_MISSING", `UXB host binding missing: ${name}`);
          }
          return await uxb.host._call(String(name), Array.isArray(args) ? args : []);
      }
    },
  };

  uxb.input.prompt = async (...args) => await uxb.host.call("INPUT_PROMPT", args);

  const compat = {
    get out() { return state.out; },
    get pending() { return state.pending; },
    set pending(value) { state.pending = String(value ?? ""); },
    get channel() { return state.channel; },
    set channel(value) { state.channel = String(value ?? "screen"); },
    get cursor() { return state.cursor; },
    get colorState() { return state.colorState; },
    get seed() { return state.seed; },
    get canvas() { return state.canvas; },
    get ctx() { return state.ctx; },
    get wasm() { return uxb.wasm.instance || null; },
    set wasm(value) { uxb.wasm.instance = value; },
    print: (...args) => uxb.console.print(...args),
    println: (...args) => uxb.console.println(...args),
    input: async (...args) => await uxb.input.prompt(...args),
    cls: () => { uxb.console.clear(); return uxb.canvas.clear(); },
    color: (...args) => { state.colorState = args; return 0; },
    locate: (...args) => { state.cursor = { row: args[0] || 1, col: args[1] || 1 }; return 0; },
    randomize: value => uxb.random.seed(value),
    rnd: () => uxb.random.next(),
    typeOf: value => uxb.lang.typeOf(value),
    sizeOf: name => uxb.lang.sizeOf(name),
    offsetOf: (...args) => uxb.lang.offsetOf(...args),
    pointerOf: (...args) => uxb.lang.pointerOf(...args),
    arrayNew: (...args) => uxb.data.arrayNew(...args),
    arrayResize: (...args) => uxb.data.arrayResize(...args),
    arrayLoad: (...args) => uxb.data.arrayLoad(...args),
    arrayStore: (...args) => uxb.data.arrayStore(...args),
    memoryRefArray: (...args) => uxb.data.memoryRefArray(...args),
    memoryLoad: (...args) => uxb.memory.load(...args),
    memoryStore: (...args) => uxb.memory.store(...args),
    memoryCopy: (...args) => uxb.memory.copy(...args),
    memoryFill: (...args) => uxb.memory.fill(...args),
    memoryReadSequence: (...args) => uxb.memory.readSequence(...args),
    memoryWriteSequence: (...args) => uxb.memory.writeSequence(...args),
    objectNew: (...args) => uxb.object.create(...args),
    fieldLoad: (...args) => uxb.object.fieldLoad(...args),
    fieldStore: (...args) => uxb.object.fieldStore(...args),
    registerClass: (...args) => uxb.object.registerClass(...args),
    callStaticMethod: (...args) => uxb.object.callStaticMethod(...args),
    callMethod: (...args) => uxb.object.callMethod(...args),
    virtualCall: (...args) => uxb.object.virtualCall(...args),
    objectDelete: (...args) => uxb.object.delete(...args),
    screen: (...args) => uxb.canvas.screen(...args),
    fillRect: (...args) => uxb.canvas.fillRect(...args),
    text: (...args) => uxb.canvas.text(...args),
    builtin: (...args) => uxb.lang.builtin(...args),
    callHost: async (...args) => await uxb.host.call(...args),
  };

  Object.defineProperty(uxb, "compat", { value: compat, enumerable: false, configurable: false, writable: false });
  Object.defineProperty(globalObject, "uxb", { value: uxb, enumerable: true, configurable: true, writable: false });

  // Temporary migration bridge. New generated code must bind through globalThis.uxb.
  if (!globalObject.ux) globalObject.ux = compat;
})(globalThis);

const uxb = globalThis.uxb;
if (!uxb || !uxb.compat) throw new Error('UXB_GLOBALTHIS_UXB_RUNTIME_MISSING');
const ux = uxb.compat;

// Generated by uXBasic JS backend.
// Source: .\\tests\\coordination_20260913\\s051_byref_mixed.uxb

const __uxbUser = Object.create(null);
const __uxbGlobals = Object.create(null);
__uxbGlobals["A"] = 0;
__uxbGlobals["B"] = 0;

async function MAIN() {
  const vars = Object.create(null);
  Object.defineProperty(vars, "A", { enumerable: true, get: () => __uxbGlobals["A"], set: value => { __uxbGlobals["A"] = value; } });
  Object.defineProperty(vars, "B", { enumerable: true, get: () => __uxbGlobals["B"], set: value => { __uxbGlobals["B"] = value; } });
  let pc = "B0";
  while (pc !== null) {
    switch (pc) {
    case "B0":
    // block 0 first-src .\\tests\\coordination_20260913\\s051_byref_mixed.uxb:9:1
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:9:1 LOAD_CONST lexeme="DIM"
      vars["__T4"] = 0;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:9:1 STORE_VAR lexeme="DIM"
      vars["A"] = vars["__T4"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:10:1 LOAD_CONST lexeme="DIM"
      vars["__T5"] = 0;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:10:1 STORE_VAR lexeme="DIM"
      vars["B"] = vars["__T5"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:11:5 LOAD_CONST lexeme="5"
      vars["__T6"] = 5;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:11:5 STORE_VAR lexeme="5"
      vars["A"] = vars["__T6"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:12:5 LOAD_CONST lexeme="100"
      vars["__T7"] = 100;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:12:5 STORE_VAR lexeme="100"
      vars["B"] = vars["__T7"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:13:10 LOAD_CONST lexeme="3"
      vars["__T9"] = 3;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:13:1 CALL lexeme="addto"
      if (__uxbUser["ADDTO"]) {vars["__T8"] = await __uxbUser["ADDTO"]({ get value() { return vars["A"]; }, set value(v) { vars["A"] = v; } }, vars["__T9"]); } else {vars["__T8"] = await ux.callHost("ADDTO", [vars["A"], vars["__T9"]]); }
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:13:1 STORE_VAR lexeme="addto"
      vars["__RESULT__"] = vars["__T8"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:14:10 LOAD_CONST lexeme="7"
      vars["__T11"] = 7;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:14:1 CALL lexeme="addto"
      if (__uxbUser["ADDTO"]) {vars["__T10"] = await __uxbUser["ADDTO"]({ get value() { return vars["B"]; }, set value(v) { vars["B"] = v; } }, vars["__T11"]); } else {vars["__T10"] = await ux.callHost("ADDTO", [vars["B"], vars["__T11"]]); }
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:14:1 STORE_VAR lexeme="addto"
      vars["__RESULT__"] = vars["__T10"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:15:7 CALL lexeme="a"
      ux.print(vars["A"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:15:7 CALL lexeme="a"
      ux.println();
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:16:7 CALL lexeme="b"
      ux.print(vars["B"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:16:7 CALL lexeme="b"
      ux.println();
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:17:7 CALL lexeme="noref"
      if (__uxbUser["NOREF"]) {vars["__T12"] = await __uxbUser["NOREF"](vars["A"]); } else {vars["__T12"] = await ux.callHost("NOREF", [vars["A"]]); }
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:17:7 CALL lexeme="noref"
      ux.print(vars["__T12"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:17:7 CALL lexeme="noref"
      ux.println();
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:18:10 LOAD_CONST lexeme="1"
      vars["__T14"] = 1;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:18:1 CALL lexeme="addto"
      if (__uxbUser["ADDTO"]) {vars["__T13"] = await __uxbUser["ADDTO"]({ get value() { return vars["A"]; }, set value(v) { vars["A"] = v; } }, vars["__T14"]); } else {vars["__T13"] = await ux.callHost("ADDTO", [vars["A"], vars["__T14"]]); }
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:18:1 STORE_VAR lexeme="addto"
      vars["__RESULT__"] = vars["__T13"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:19:7 CALL lexeme="a"
      ux.print(vars["A"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:19:7 CALL lexeme="a"
      ux.println();
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:19:7 RET lexeme="a"
      return vars["__RESULT__"];
      pc = null; break;
    default:
      pc = null; break;
    }
  }
}

async function ADDTO(TOTAL, AMOUNT) {
  const vars = Object.create(null);
  Object.defineProperty(vars, "A", { enumerable: true, get: () => __uxbGlobals["A"], set: value => { __uxbGlobals["A"] = value; } });
  Object.defineProperty(vars, "B", { enumerable: true, get: () => __uxbGlobals["B"], set: value => { __uxbGlobals["B"] = value; } });
  Object.defineProperty(vars, "TOTAL", { enumerable: true, get: () => TOTAL.value, set: value => { TOTAL.value = value; } });
  vars["AMOUNT"] = AMOUNT;
  let pc = "B0";
  while (pc !== null) {
    switch (pc) {
    case "B0":
    // block 0 first-src .\\tests\\coordination_20260913\\s051_byref_mixed.uxb:2:21
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:2:21 ADD lexeme="amount"
      vars["__T1"] = (vars["TOTAL"] + vars["AMOUNT"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:2:19 STORE_VAR lexeme="+"
      vars["TOTAL"] = vars["__T1"];
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:2:19 RET lexeme="+"
      return;
      pc = null; break;
    default:
      pc = null; break;
    }
  }
}

async function NOREF(A) {
  const vars = Object.create(null);
  Object.defineProperty(vars, "B", { enumerable: true, get: () => __uxbGlobals["B"], set: value => { __uxbGlobals["B"] = value; } });
  vars["A"] = A;
  let pc = "B0";
  while (pc !== null) {
    switch (pc) {
    case "B0":
    // block 0 first-src .\\tests\\coordination_20260913\\s051_byref_mixed.uxb:6:16
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:6:16 LOAD_CONST lexeme="2"
      vars["__T2"] = 2;
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:6:16 MUL lexeme="2"
      vars["__T3"] = (vars["A"] * vars["__T2"]);
      // .\tests\coordination_20260913\s051_byref_mixed.uxb:6:14 RET lexeme="*"
      return vars["__T3"];
      pc = null; break;
    default:
      pc = null; break;
    }
  }
}

__uxbUser["MAIN"] = MAIN;
__uxbUser["ADDTO"] = ADDTO;
__uxbUser["NOREF"] = NOREF;

if (globalThis.uxb) globalThis.uxb.exports = __uxbUser;
globalThis.uxbMain = MAIN;
if (!globalThis.uxb || globalThis.uxb.autoRun !== false) { MAIN().catch(err => { const message = 'uXBasic runtime error: ' + (err && err.message ? err.message : String(err)); if (globalThis.uxb && globalThis.uxb.console) globalThis.uxb.console.println(message); else if (typeof console !== 'undefined' && console.error) console.error(err); if (typeof process !== 'undefined' && process) process.exitCode = 1; else throw err; }); }
