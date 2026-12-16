const advanceWasmCursor = value => {
  for (const ch of value) {
    if (ch === '\n') { printRow++; printColumn = 0; }
    else if (ch === '\r') printColumn = 0;
    else if (ch === '\t') printColumn += 8 - printColumn % 8;
    else if (ch === '\b') printColumn = Math.max(0, printColumn - 1);
    else if (ch.codePointAt(0) >= 32 && ch !== '\x7f') printColumn++;
  }
};

const formatWasmNumber = (value, digits) => {
    if (typeof value !== "number") return String(value);
    if (value === 0) return "0";
    if (Number.isNaN(value)) return "NAN";
    if (!Number.isFinite(value)) return value < 0 ? "-INF" : "INF";
    if (digits >= 16 && Number.isSafeInteger(value)) return String(value);
    const scientific = value.toExponential(digits - 1);
    const parts = scientific.split("e");
    const exponent = Number(parts[1]);
    if (exponent < -4 || exponent >= digits) {
      const mantissa = parts[0].indexOf(".") >= 0 ? parts[0].replace(/\.?0+$/, "") : parts[0];
      const expDigits = String(Math.abs(exponent));
      return mantissa + "e" + (exponent < 0 ? "-" : "+") + (expDigits.length < 2 ? "0" + expDigits : expDigits);
    }
    const fixed = value.toFixed(Math.max(0, digits - 1 - exponent));
    return fixed.indexOf(".") >= 0 ? fixed.replace(/\.?0+$/, "") : fixed;
  };

// TIP-P0 (D1+D8): VAL hic rakam yoksa NaN; &H/&O/&B 64 bit isaretli; 0x/0o/0b (rakam yoksa ondalik yola duser).
// native uxb_val_parse ve C referansi (tests/claude_val_ref_20261117) ile 220041 girdide bit esit.
// TIP-P0: VAL (S-737 + D1 rakam yoksa NaN + D8 0x/0o/0b). native uxb_val_parse ile ayni kural.
const uxbVal = (value) => {
  const s = String(value ?? '');
  let p = 0;
  while (p < s.length && ' \t\n\r\v\f'.indexOf(s[p]) >= 0) p++;
  const radix = (start, base) => {
    let acc = 0n, nd = 0;
    for (let i = start; i < s.length; i++) {
      const d = '0123456789abcdef'.indexOf(s[i].toLowerCase());
      if (d < 0 || d >= base) break;
      acc = (acc * BigInt(base) + BigInt(d)) & 0xFFFFFFFFFFFFFFFFn;
      nd++;
    }
    return nd > 0 ? Number(BigInt.asIntN(64, acc)) : null;
  };
  if (s[p] === '&') {
    const base = { h: 16, o: 8, b: 2 }[(s[p + 1] || '').toLowerCase()];
    if (!base) return NaN;
    const v = radix(p + 2, base);
    return v === null ? NaN : v;
  }
  if (s[p] === '0') {
    const base = { x: 16, o: 8, b: 2 }[(s[p + 1] || '').toLowerCase()];
    if (base) { const v = radix(p + 2, base); if (v !== null) return v; }
  }
  const found = /^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eEdD][+-]?\d+)?/.exec(s.slice(p));
  return found ? Number(found[0].replace(/[dD]/, 'e')) : NaN;
};

// Included inside the generated WASM host closure. Values crossing the numeric
// ABI are JavaScript Numbers; i32 handles and keys are converted only at lookup.
const wasmMemory = () => {
  const memory = globalThis.uxbWasmInstance?.exports?.memory;
  if (!memory) throw new Error('UXB_WASM_MEMORY_UNBOUND');
  return memory;
};
const text = handle => {
  if (handle === 0) return '';
  const memory = wasmMemory();
  const h = handle >>> 0;
  if (h + 16 > memory.buffer.byteLength) throw new Error('UXB_WASM_STRING_DESCRIPTOR_BOUNDS');
  const descriptor = new DataView(memory.buffer, h, 16);
  const ptr = descriptor.getUint32(0, true);
  const length = descriptor.getUint32(4, true);
  if (ptr + length > memory.buffer.byteLength) throw new Error('UXB_WASM_STRING_DATA_BOUNDS');
  return new TextDecoder('utf-8', { fatal: true }).decode(new Uint8Array(memory.buffer, ptr, length));
};
const internText = value => {
  const bytes = new TextEncoder().encode(String(value));
  if (bytes.length === 0) return 0;
  const handle = globalThis.uxbWasmInstance.exports.__uxb_str_alloc(bytes.length);
  const memory = wasmMemory(); // allocation can grow memory and detach the old view
  const ptr = new DataView(memory.buffer, handle, 16).getUint32(0, true);
  new Uint8Array(memory.buffer, ptr, bytes.length).set(bytes);
  return handle;
};
// S-764: SET members arrive with the emitter's value kind in the fourth host_call4
// argument, exactly like LISTADD/LISTSET: 3 = managed string handle, 2 = float,
// anything else = integer. Guessing "string handle first" turned the integers
// 7 and 9 into the same empty string, because any small integer is also a
// readable linear-memory address.
const setMember = (value, kind) => (kind|0) === 3 ? text(value) : ((kind|0) === 2 ? Number(value) : value|0);

// File services keep the canonical 1..255 channels and one-based positions.
// This is a host provider: bytes live in real Node files, strings stay in WASM
// linear memory. Browser hosts may supply the existing host_call16 contract.
const wasmFileFs = typeof require === 'function' && typeof process !== 'undefined' && process.versions?.node
  ? require('node:fs') : null;
const wasmFiles = new Map();
const wasmFilePrint = [];
const fileInteger = (value, label, minimum = 0) => {
  if (!Number.isSafeInteger(value) || value < minimum) throw new Error('UXB_WASM_FILE_ARGUMENT: ' + label);
  return value;
};
const fileChannel = value => {
  const channel = fileInteger(value, 'channel must be in 1..255', 1);
  if (channel > 255) throw new Error('UXB_WASM_FILE_CHANNEL_RANGE: ' + channel);
  return channel;
};
const fileState = channel => {
  channel = fileChannel(channel);
  const file = wasmFiles.get(channel);
  if (!file) throw new Error('UXB_WASM_FILE_NOT_OPEN: ' + channel);
  return file;
};
const fileCloseAll = () => {
  let failure;
  for (const [channel, file] of wasmFiles) {
    try { wasmFileFs.closeSync(file.fd); } catch (error) { failure ??= error; }
    wasmFiles.delete(channel);
  }
  wasmFilePrint.length = 0;
  if (failure) throw failure;
};
const fileWrite = (file, bytes) => {
  if (!file.writable) throw new Error('UXB_WASM_FILE_NOT_WRITABLE');
  let done = 0;
  while (done < bytes.length) {
    const count = wasmFileFs.writeSync(file.fd, bytes, done, bytes.length - done, file.position);
    if (count <= 0) throw new Error('UXB_WASM_FILE_SHORT_WRITE');
    done += count;
    file.position += count;
  }
  if (file.mode === 'APPEND') file.position = wasmFileFs.fstatSync(file.fd).size;
};
const filePosition = (file, position) => {
  position = fileInteger(position, 'position must be at least 1', 1);
  const offset = (position - 1) * (file.mode === 'RANDOM' ? file.recordLength : 1);
  fileInteger(offset, 'position overflow');
  return offset;
};
const wasmFileCall = (id, args) => {
  if (typeof globalThis.uxbHostCall16 === 'function') {
    const value = globalThis.uxbHostCall16(id, ...args);
    if (typeof value !== 'number' || Number.isNaN(value)) throw new Error('UXB_WASM_FILE_PROVIDER_RESULT');
    return value;
  }
  if (!wasmFileFs) throw new Error('UXB_WASM_FILE_PROVIDER_MISSING: file I/O requires a Node or browser host provider');
  const argc = args[8] | 0;
  try {
    if (id === 50) {
      const path = text(args[0]), rawMode = text(args[1]).toUpperCase();
      const mode = ({I:'INPUT', IN:'INPUT', O:'OUTPUT', A:'APPEND', B:'BINARY', R:'RANDOM', RAND:'RANDOM'})[rawMode] || rawMode;
      const channel = fileChannel(args[2]);
      if (wasmFiles.has(channel)) throw new Error('UXB_WASM_FILE_CHANNEL_IN_USE: ' + channel);
      const flags = {INPUT:'r', OUTPUT:'w', APPEND:'a', BINARY:'r+', RANDOM:'r+'}[mode];
      if (!flags) throw new Error('UXB_WASM_FILE_MODE: ' + mode);
      const recordLength = mode === 'RANDOM' ? (argc === 4 ? fileInteger(args[3], 'record length', 1) : 4) : 0;
      let fd;
      try { fd = wasmFileFs.openSync(path, flags); }
      catch (error) {
        if ((mode !== 'BINARY' && mode !== 'RANDOM') || error.code !== 'ENOENT') throw error;
        fd = wasmFileFs.openSync(path, 'w+');
      }
      try {
        const position = mode === 'APPEND' ? wasmFileFs.fstatSync(fd).size : 0;
        wasmFiles.set(channel, {fd, mode, position, recordLength,
          readable:mode !== 'OUTPUT' && mode !== 'APPEND', writable:mode !== 'INPUT'});
      } catch (error) { wasmFileFs.closeSync(fd); throw error; }
      return 1;
    }
    if (id === 51) {
      if (!argc) { fileCloseAll(); return 1; }
      const channel = fileChannel(args[0]), file = fileState(channel);
      wasmFileFs.closeSync(file.fd);
      wasmFiles.delete(channel);
      return 1;
    }
    if (id === 60) {
      const context = wasmFilePrint.pop();
      if (!context) throw new Error('UXB_WASM_FILE_PRINT_CONTEXT');
      const lineEnd = typeof process !== 'undefined' && process.platform === 'win32' ? '\r\n' : '\n';
      const tail = context.sep === ';' || context.sep === ',' ? '' : lineEnd;
      fileWrite(fileState(context.channel), new TextEncoder().encode(context.text + tail));
      return 1;
    }
    if (id === 59) {
      const context = wasmFilePrint[wasmFilePrint.length - 1];
      if (!context) throw new Error('UXB_WASM_FILE_PRINT_CONTEXT');
      const kind = args[9] | 0;
      context.text += kind === 1 ? text(args[0]) : kind === 2 ? formatWasmNumber(Math.fround(args[0]), 7) : fmtNum(args[0]);
      context.sep = text(args[1]);
      if (context.sep === ',') context.text += '\t';
      else if (context.sep === ' ') context.text += ' ';
      return 0;
    }
    const file = fileState(args[0]);
    if (id === 58) {
      if (!file.writable) throw new Error('UXB_WASM_FILE_NOT_WRITABLE');
      wasmFilePrint.push({channel:args[0], text:'', sep:''});
      return 0;
    }
    if (id === 55) return file.position >= wasmFileFs.fstatSync(file.fd).size ? -1 : 0;
    if (id === 56) return wasmFileFs.fstatSync(file.fd).size;
    if (id === 54) {
      if (argc === 2) {
        if (file.mode !== 'BINARY' && file.mode !== 'RANDOM') throw new Error('UXB_WASM_FILE_SEEK_MODE');
        file.position = filePosition(file, args[1]);
      }
      return file.mode === 'RANDOM' ? Math.floor(file.position / file.recordLength) + 1 : file.position + 1;
    }
    if (id === 57) {
      if (!file.readable) throw new Error('UXB_WASM_FILE_NOT_READABLE');
      const parts = [], buffer = Buffer.alloc(4096);
      for (;;) {
        const count = wasmFileFs.readSync(file.fd, buffer, 0, buffer.length, file.position);
        if (!count) break;
        const newline = buffer.subarray(0, count).indexOf(10);
        const length = newline < 0 ? count : newline;
        parts.push(Buffer.from(buffer.subarray(0, length)));
        file.position += length + (newline < 0 ? 0 : 1);
        if (newline >= 0) break;
      }
      let bytes = Buffer.concat(parts);
      if (bytes.length && bytes[bytes.length - 1] === 13) bytes = bytes.subarray(0, bytes.length - 1);
      return internText(new TextDecoder('utf-8', {fatal:true, ignoreBOM:true}).decode(bytes));
    }
    if (id === 52 || id === 53) {
      if (file.mode !== 'BINARY' && file.mode !== 'RANDOM') throw new Error('UXB_WASM_FILE_BINARY_MODE');
      const isGet = id === 52;
      if (isGet && !file.readable) throw new Error('UXB_WASM_FILE_NOT_READABLE');
      if (!isGet && !file.writable) throw new Error('UXB_WASM_FILE_NOT_WRITABLE');
      const hasPosition = argc >= (isGet ? 2 : 3);
      const hasWidth = argc === (isGet ? 3 : 4);
      const width = hasWidth ? args[2] : file.mode === 'RANDOM' ? file.recordLength : 4;
      if (![1,2,4].includes(width) || (file.mode === 'RANDOM' && width !== file.recordLength))
        throw new Error('UXB_WASM_FILE_TRANSFER_WIDTH: requires 1, 2 or 4 bytes and matching RANDOM length');
      if (hasPosition && args[1] >= 0) file.position = filePosition(file, args[1]);
      const buffer = Buffer.alloc(width);
      if (isGet) {
        const count = wasmFileFs.readSync(file.fd, buffer, 0, width, file.position);
        if (count !== width) throw new Error('UXB_WASM_FILE_READ_PAST_END');
        file.position += count;
        return width === 4 ? buffer.readInt32LE() : buffer.readUIntLE(0, width);
      }
      const value = args[argc - 1];
      if (!Number.isSafeInteger(value)) throw new Error('UXB_WASM_FILE_BINARY_INTEGER_REQUIRED');
      if (width === 4) buffer.writeInt32LE(value | 0);
      else buffer.writeUIntLE((value >>> 0) & (width === 1 ? 255 : 65535), 0, width);
      fileWrite(file, buffer);
      return width;
    }
    throw new Error('UXB_WASM_FILE_OPERATION_UNBOUND: ' + id);
  } catch (error) {
    throw new Error('UXB_WASM_FILE_IO: ' + error.message, {cause:error});
  }
};
globalThis.uxbWasmCloseFiles = fileCloseAll;
const radixText = (value, base) => {
  let q = typeof value === 'bigint' ? value : BigInt(Math.trunc(Number(value) || 0));
  if (q < 0n) q = BigInt.asUintN(64, q);
  const out = q.toString(base | 0);
  return (base | 0) === 16 ? out.toUpperCase() : out;
};
const stringOp = (id, a, b) => {
  switch (id | 0) {
    case 1: return internText(text(a) + text(b));
    case 2: return text(a) === text(b) ? 0 : text(a) < text(b) ? -1 : 1;
    case 3: { const r = (typeof arrays !== 'undefined' && arrays.get) ? arrays.get(a|0) : null; return r ? r.data.length : text(a).length; }
    case 4: return text(a).length ? text(a).charCodeAt(0) : 0;
    case 5: return internText(String.fromCharCode(a & 255));
    case 6: return internText(text(a).slice(0, Math.max(0, b | 0)));
    case 7: return internText(b > 0 ? text(a).slice(-b) : '');
    case 8: return internText(text(a).toUpperCase());
    case 9: return internText(text(a).toLowerCase());
    case 10: return internText(text(a).trim());
    case 11: return internText(text(a).replace(/^\s+/, ''));
    case 12: return internText(text(a).replace(/\s+$/, ''));
    case 13: return internText(radixText(a, 16));
    case 14: return internText(radixText(a, 8));
    case 15: return internText(radixText(a, 2));
    case 16: { const raw = new TextEncoder().encode(text(a)); const p = b|0; if (p < 0 || p >= raw.length) return 1; const c = raw[p]; return c < 192 ? 1 : c < 224 ? 2 : c < 240 ? 3 : 4; }
    case 99: throw new Error(text(a));
    default: throw new Error('UXB_WASM_STRING_OPERATION_UNBOUND:' + id);
  }
};
// TIP-P2: tipli parse cekirdegi (native uxb_parse_num aynasi). Donus [durum, deger]:
// 0 OK, 6101 bos, 6102 sozdizimi, 6103 aralik. Deger: I8..U32 Number, I64/U64 BigInt, F32/F64 Number.
// F32/F64 BigInt ile kesin yuvarlanir (Number(text) 20 basamaktan sonra dogru yuvarlamayi garanti etmez).
const uxbParseNum = (() => {
  const WS = ' \t\n\r\v\f';
  const HEX = '0123456789abcdef';
  const bitLen = (v) => v.toString(2).length;
  const roundIeee = (dig, ex, f32) => {          // dig > 0n, deger dig*10^ex; donus binary bitleri veya null (tasma)
    const mant = f32 ? 24 : 53, emin = f32 ? -149 : -1074, emax = f32 ? 127 : 1023;
    const num0 = ex >= 0 ? dig * 10n ** BigInt(ex) : dig;
    const den0 = ex >= 0 ? 1n : 10n ** BigInt(-ex);
    const ratio = (k) => (k >= 0 ? [num0, den0 << BigInt(k)] : [num0 << BigInt(-k), den0]);
    let k = bitLen(num0) - bitLen(den0) - mant;
    for (;;) { const [n, d] = ratio(k); if (n >= d << BigInt(mant)) k++; else break; }
    for (;;) { const [n, d] = ratio(k); if (n < d << BigInt(mant - 1)) k--; else break; }
    if (k < emin) k = emin;
    const [n, d] = ratio(k);
    let q = n / d;
    const r2 = (n % d) * 2n;
    if (r2 > d || (r2 === d && (q & 1n))) q++;
    if (q === 1n << BigInt(mant)) { q >>= 1n; k++; }
    if (k + mant - 1 > emax) return null;
    if (q < 1n << BigInt(mant - 1)) return q;                       // alt normal (q*2^emin)
    const bias = f32 ? 127 : 1023;
    return (BigInt(k + mant - 1 + bias) << BigInt(mant - 1)) | (q - (1n << BigInt(mant - 1)));
  };
  const toValue = (kind, bits) => {
    if (kind <= 6) { const w = 8 << ((kind - 1) >> 1); const v = Number(BigInt.asUintN(w, bits));
      return kind & 1 ? Number(BigInt.asIntN(w, bits)) : v; }
    if (kind === 7) return BigInt.asIntN(64, bits);
    if (kind === 8) return BigInt.asUintN(64, bits);
    const dv = new DataView(new ArrayBuffer(8));
    if (kind === 9) { dv.setUint32(0, Number(bits)); return dv.getFloat32(0); }
    dv.setBigUint64(0, bits); return dv.getFloat64(0);
  };
  const raw = (text, kind, flags) => {
    const s = String(text ?? '');
    const lax = (flags & 1) !== 0;
    let p = 0, e = s.length;
    while (p < e && WS.includes(s[p])) p++;
    if (p === e) return [6101, 0n];
    while (e > p && WS.includes(s[e - 1])) e--;
    const isInt = kind <= 8, width = isInt ? 8 << ((kind - 1) >> 1) : 64, signed = isInt && (kind & 1) === 1;
    const done = (q) => (lax || q === e ? 0 : 6102);
    const dig = (c, b) => { const d = HEX.indexOf((c || '').toLowerCase()); return d >= 0 && d < b ? d : -1; };
    let base = 0, q = p;
    if (s[p] === '&') {
      base = { h: 16, o: 8, b: 2 }[(s[p + 1] || '').toLowerCase()] || 0;
      if (!base || p + 1 >= e) return [6102, 0n];
      q = p + 2;
    } else if (s[p] === '0' && p + 2 < e) {
      const b = { x: 16, o: 8, b: 2 }[s[p + 1].toLowerCase()] || 0;
      if (b && dig(s[p + 2], b) >= 0) { base = b; q = p + 2; }
    }
    if (base) {
      let acc = 0n; const start = q;
      while (q < e && dig(s[q], base) >= 0) { acc = acc * BigInt(base) + BigInt(dig(s[q], base)); q++; }
      if (q === start) return [6102, 0n];
      const st = done(q); if (st) return [st, 0n];
      if (acc >> 64n || (width < 64 && acc >> BigInt(width))) return [6103, 0n];
      if (isInt) return [0, signed ? BigInt.asUintN(64, BigInt.asIntN(width, acc)) : acc];
      const sv = BigInt.asIntN(64, acc);
      if (sv === 0n) return [0, 0n];
      const b = roundIeee(sv < 0n ? -sv : sv, 0, kind === 9);
      return [0, b | (sv < 0n ? 1n << BigInt(kind === 9 ? 31 : 63) : 0n)];
    }
    let neg = false;
    if (s[q] === '+' || s[q] === '-') { neg = s[q] === '-'; q++; }
    if (isInt) {
      const start = q;
      while (q < e && s[q] >= '0' && s[q] <= '9') q++;
      if (q === start) return [6102, 0n];
      const st = done(q); if (st) return [st, 0n];
      const mag = BigInt(s.slice(start, q));
      const posMax = signed ? (1n << BigInt(width - 1)) - 1n : (1n << BigInt(width)) - 1n;
      const negMax = signed ? posMax + 1n : 0n;
      if (mag > (neg ? negMax : posMax)) return [6103, 0n];
      return [0, BigInt.asUintN(64, neg ? -mag : mag)];
    }
    const m = /^(?:(\d+)\.?(\d*)|\.(\d+))(?:[eEdD]([+-]?\d+))?/.exec(s.slice(q, e));
    if (!m) return [6102, 0n];
    q += m[0].length;
    const st = done(q); if (st) return [st, 0n];
    const ip = m[1] ?? '', fp = m[3] ?? m[2] ?? '';
    const digits = (ip + fp).replace(/^0+/, '');
    const signBit = neg ? 1n << BigInt(kind === 9 ? 31 : 63) : 0n;
    if (!digits) return [0, signBit];
    const expNum = m[4] === undefined ? 0 : Number(m[4]);          // asiri us: Number +-Infinity olabilir
    const ex = expNum - fp.length;
    const scale = digits.length + ex;
    if (scale > 400) return [6103, 0n];
    if (scale < -400) return [0, signBit];
    const b = roundIeee(BigInt(digits), ex, kind === 9);
    if (b === null) return [6103, 0n];
    return [0, b | signBit];
  };
  const parse = (text, kind, flags) => { const [st, bits] = raw(text, kind, flags); return [st, st ? 0 : toValue(kind, bits)]; };
  parse.raw = raw;
  return parse;
})();

const hostNumber4 = (id, a, b, c, d) => {
  switch (id | 0) {
    case 1: write(a); return a;
    case 3: { const d = new Date(); return d.getHours() * 3600 + d.getMinutes() * 60 + d.getSeconds() + d.getMilliseconds() / 1000; } // S-624: TIMER = yerel gece yarisindan beri kesirli saniye
    case 4: return Math.random();
    case 10: return Math.abs(a);
    case 11: return Math.sqrt(a);
    case 12: return Math.sin(a);
    case 13: return Math.cos(a);
    case 14: return Math.tan(a);
    case 15: return Math.atan(a);
    case 16: return Math.log(a);
    case 17: return Math.exp(a);
    case 18: return Math.pow(a, b);
    case 19: return Math.trunc(a);
    case 20: return Math.floor(a);
    case 21: case 22: {
      const lower = Math.floor(a);
      const fraction = a - lower;
      return fraction < 0.5 ? lower : fraction > 0.5 ? lower + 1 : lower % 2 === 0 ? lower : lower + 1;
    }
    case 23: return Math.sign(a);
    // TIP-P1b: BOOLEAN -1/0 over the f64 ABI (UXBWasmConvert F64->BOOLEAN keeps -1/0).
    case 36: return Number.isNaN(a) ? -1 : 0;
    case 37: return a === Infinity || a === -Infinity ? -1 : 0;
    case 38: return Number.isFinite(a) ? -1 : 0;
    case 24: return a;
    case 25: return Math.fround(a);
    case 26: case 27: case 28: case 29: case 30: { const mode = (id|0)===27 ? 1 : (id|0)===28 ? 2 : (id|0)===29 ? 3 : (id|0)===30 ? 4 : Number(b || 0); if (mode === 2) return Math.trunc(a); if (mode === 3) return Math.floor(a); if (mode === 4) return Math.ceil(a); const lo = Math.floor(a); const f = a - lo; return f < 0.5 ? lo : f > 0.5 ? lo + 1 : (mode === 1 ? (a < 0 ? lo : lo + 1) : (lo % 2 === 0 ? lo : lo + 1)); }
    case 33: return uxbVal(text(a));
    // TIP-P2b: tipli parse; F64 tasiyici (I64/U64 2^53 ustu S085 genis I64 ile birlikte acik).
    case 39: return uxbParseNum.raw(text(a), b | 0, c | 0)[0];
    case 40: case 41: case 42: case 43: case 44: case 45: case 46: case 47: case 48: case 49: {
      const r = uxbParseNum(text(a), (id | 0) - 39, b | 0); return r[0] ? 0 : Number(r[1]);
    }
    // Collection calls can arrive through the numeric lane when their MIR
    // result is inferred as a scalar handle/value. Keep the same handle ABI
    // as host_call4 so LIST/DICT/SET lowering is target-consistent.
    case 110: { const h=nextHandle++; collections.set(h,{kind:'LIST',value:[]}); return h; }
    // d carries the static collection element kind: 1=I64, 2=F64, 3=STRING.
    case 111: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.push((d|0)===3?text(b):((d|0)===2?Number(b):b|0)); return -1; }
    case 112: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); const v=c.value[b|0]; return (d|0)===3?internText(String(v??'')):((d|0)===2?Number(v??0):Number(v??0)|0); }
    case 113: { const col=collections.get(a|0); if(!col) throw new Error('UXB_COLLECTION_MISSING:'+a); col.value[b|0]=(d|0)===3?text(c):((d|0)===2?Number(c):c|0); return -1; }
    case 114: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.splice(b|0,1); return -1; }
    case 115: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.length=0; return -1; }
    case 116: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return c.value.length; }
    case 120: { const h=nextHandle++; collections.set(h,{kind:'DICT',value:new Map()}); return h; }
    case 121: { const col=collections.get(a|0); if(!col) throw new Error('UXB_COLLECTION_MISSING:'+a); col.value.set(text(b|0),c|0); return -1; }
    case 122: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return Number(c.value.get(text(b|0))??0); }
    case 123: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return c.value.has(text(b|0))?-1:0; }
    case 124: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.clear(); return -1; }
    case 125: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return c.value.size; }
    case 126: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return internText(Array.from(c.value.keys())[b|0]??''); }
    case 127: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return Number(Array.from(c.value.values())[b|0]??0); }
    case 130: { const h=nextHandle++; collections.set(h,{kind:'SET',value:new Set()}); return h; }
    case 131: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.add(setMember(b, d)); return -1; }
    case 132: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return c.value.has(setMember(b, d))?-1:0; }
    case 133: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.delete(setMember(b, d)); return -1; }
    case 134: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); c.value.clear(); return -1; }
    case 135: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return c.value.size; }
    case 136: { const c=collections.get(a|0); if(!c) throw new Error('UXB_COLLECTION_MISSING:'+a); return internText(String(Array.from(c.value.values())[b|0]??'')); }
    case 34: return internText(fmtNum(a));
    case 35: return internText(formatWasmNumber(Math.fround(a), 7));
    case 86: case 87: {
      const array = arrays.get(a | 0);
      if (!array) throw new Error('UXB_WASM_ARRAY_MISSING:' + a);
      if (array.stale) throw new Error('UXB_REF_STALE: stale REF after REDIM');
      const index = (b | 0) - array.lower;
      if (index < 0 || index >= array.data.length) throw new Error('array index out of bounds');
      const code = c % 16, offset = Math.floor(c / 16);
      // STRING stores its stable linear-memory descriptor handle in an ABI-sized slot.
      const spec = {1:['Int8',1],2:['Uint8',1],3:['Int16',2],4:['Uint16',2],5:['Int32',4],6:['Uint32',4],9:['Float32',4],10:['Float64',8],11:['Uint32',8]}[code];
      if (!spec || offset < 0 || !Number.isSafeInteger(offset)) throw new Error('UXB_WASM_RECORD_FIELD_RANGE');
      let bytes = array.data[index];
      if (bytes !== 0 && !(bytes instanceof ArrayBuffer)) throw new Error('UXB_WASM_RECORD_ARRAY_TYPE');
      if (!bytes || bytes.byteLength < offset + spec[1]) {
        const grown = new ArrayBuffer(offset + spec[1]);
        if (bytes) new Uint8Array(grown).set(new Uint8Array(bytes));
        array.data[index] = bytes = grown;
      }
      const view = new DataView(bytes);
      if (id === 87) view['set' + spec[0]](offset, d, true);
      return view['get' + spec[0]](offset, true);
    }
    case 81: case 82: {
      const array = arrays.get(a | 0);
      if (!array) throw new Error('UXB_WASM_ARRAY_MISSING:' + a);
      const index = (b | 0) - array.lower;
      if (index < 0 || index >= array.data.length) throw new Error('array index out of bounds');
      if (id === 82) array.data[index] = c;
      return Number(array.data[index] ?? 0);
    }
    default: throw new Error('UXB_WASM_NUMERIC_OPERATION_UNBOUND:' + id);
  }
};
