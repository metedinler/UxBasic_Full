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
    printColumn: 0,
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

  // S-142b: the language's floating-point text rule, parameterized by the
  // declared precision. F64 uses 16 significant digits; F32 uses 7 after
  // Math.fround. This keeps JS PRINT/STR aligned with the other engines.
  const formatSignificantNumber = (value, digits) => {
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

  const rational = (n, d) => { if (d < 0) { n = -n; d = -d; } let a = Math.abs(n), b = Math.abs(d); while (b) { const t = a % b; a = b; b = t; } const g = a || 1; return { __uxbRational: true, n: n / g, d: d / g }; };
  const formatNumber = (value) => value && value.__uxbRational ? `${value.n}/${value.d}` : formatSignificantNumber(value, 16);

  // S-085: I64/U64 JS tasiyicisi hibrittir: deger |x| <= 2^53-1 ise Number (ayirma yok, hizli yol), disindaysa BigInt
  // (Number 2^53 ustunde kesinligi kaybeder). Tum yardimcilar iki bicimi de kabul eder; sonucu ayni kurala gore dondurur.
  // Number girdi Math.trunc ile kesilir; NaN/Inf eski CAST yolundaki gibi RangeError verir; bos yuva (undefined/null) 0'dir.
  const SAFE_BIG = 9007199254740991n;
  const isSafe = Number.isSafeInteger;
  const toBig = (v) => typeof v === "bigint" ? v : v == null ? 0n : BigInt(Math.trunc(Number(v)));
  const hyb = (b) => (b >= -SAFE_BIG && b <= SAFE_BIG) ? Number(b) : b;
  const i64 = (v) => (typeof v === "number" && isSafe(v)) ? v : hyb(BigInt.asIntN(64, toBig(v)));
  const u64 = (v) => (typeof v === "number" && isSafe(v) && v >= 0) ? v : hyb(BigInt.asUintN(64, toBig(v)));
  const wrapW = (b, u) => hyb(u ? BigInt.asUintN(64, b) : BigInt.asIntN(64, b));
  // Toplama/cikarma/carpma: iki guvenli Number'in sonucu guvenliyse kesindir (IEEE dogru yuvarlama, tamsayi sonuc).
  const add64 = (a, b, u) => { if (typeof a === "number" && typeof b === "number" && isSafe(a) && isSafe(b)) { const r = a + b; if (isSafe(r) && (!u || r >= 0)) return r; } return wrapW(toBig(a) + toBig(b), u); };
  const sub64 = (a, b, u) => { if (typeof a === "number" && typeof b === "number" && isSafe(a) && isSafe(b)) { const r = a - b; if (isSafe(r) && (!u || r >= 0)) return r; } return wrapW(toBig(a) - toBig(b), u); };
  const mul64 = (a, b, u) => { if (typeof a === "number" && typeof b === "number" && isSafe(a) && isSafe(b)) { const r = a * b; if (isSafe(r) && (!u || r >= 0)) return r; } return wrapW(toBig(a) * toBig(b), u); };
  // Tamsayi bolme sifira dogru keser; a - a % b, b'nin tam kati oldugundan Number yolunda bolum kesindir.
  // Isaretsiz (U64) islemde negatif islenen once 2^64 moduna cevrilmelidir: o durumda BigInt yolu.
  const div64 = (a, b, u) => {
    if (typeof a === "number" && typeof b === "number" && isSafe(a) && isSafe(b) && (!u || (a >= 0 && b >= 0))) {
      if (b === 0) fail("UXB_DIV_ZERO", "division by zero");
      return (a - a % b) / b;
    }
    const x = u ? BigInt.asUintN(64, toBig(a)) : BigInt.asIntN(64, toBig(a)), y = u ? BigInt.asUintN(64, toBig(b)) : BigInt.asIntN(64, toBig(b));
    if (y === 0n) fail("UXB_DIV_ZERO", "division by zero");
    return wrapW(x / y, u);
  };
  const mod64 = (a, b, u) => {
    if (typeof a === "number" && typeof b === "number" && isSafe(a) && isSafe(b) && (!u || (a >= 0 && b >= 0))) {
      if (b === 0) fail("UXB_MOD_ZERO", "modulo by zero");
      const r = a % b; return r === 0 ? 0 : r;
    }
    const x = u ? BigInt.asUintN(64, toBig(a)) : BigInt.asIntN(64, toBig(a)), y = u ? BigInt.asUintN(64, toBig(b)) : BigInt.asIntN(64, toBig(b));
    if (y === 0n) fail("UXB_MOD_ZERO", "modulo by zero");
    return wrapW(x % y, u);
  };
  // Tamsayi us: negatif us 1/(a^n) degerinin sifira dogru kesilmis halidir (0 tabani sifira bolme).
  const pow64 = (a, b, u) => {
    const x = toBig(a), y = toBig(b);
    if (y >= 0n) return wrapW(x ** y, u);
    if (x === 0n) fail("UXB_DIV_ZERO", "division by zero");
    if (x === 1n) return 1;
    if (x === -1n) return (y % 2n === 0n) ? 1 : wrapW(-1n, u);
    return 0;
  };
  // Bit islemleri BigInt uzerinde tanimlidir; sonuc hibrit bicime normalize edilir.
  const bit64 = (b, u) => wrapW(b, u);
  // AND/OR/XOR/NOT: iki islenen int32 araligindaysa JS 32 bit islemi 64 bit iki tumleyen sonucuyla aynidir
  // (isaret uzatmasi tutarli); isaretsiz sonuc negatifse ya da islenen genisse BigInt yolu.
  const i32 = (v) => typeof v === "number" && (v | 0) === v;
  const and64 = (a, b, u) => { if (i32(a) && i32(b)) { const r = a & b; if (!u || r >= 0) return r; } return wrapW(toBig(a) & toBig(b), u); };
  const or64 = (a, b, u) => { if (i32(a) && i32(b)) { const r = a | b; if (!u || r >= 0) return r; } return wrapW(toBig(a) | toBig(b), u); };
  const xor64 = (a, b, u) => { if (i32(a) && i32(b)) { const r = a ^ b; if (!u || r >= 0) return r; } return wrapW(toBig(a) ^ toBig(b), u); };
  const not64 = (a, u) => { if (i32(a)) { const r = ~a; if (!u || r >= 0) return r; } return wrapW(~toBig(a), u); };
  const formatF32 = (value) => formatSignificantNumber(Math.fround(Number(value)), 7);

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

  const advanceCursor = text => {
    for (const ch of text) {
      if (ch === "\n") { state.cursor.row++; state.printColumn = 0; }
      else if (ch === "\r") state.printColumn = 0;
      else if (ch === "\t") state.printColumn += 8 - state.printColumn % 8;
      else if (ch === "\b") state.printColumn = Math.max(0, state.printColumn - 1);
      else if (ch.codePointAt(0) >= 32 && ch !== "\x7f") state.printColumn++;
    }
    state.cursor.col = state.printColumn + 1;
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
      const text = args.map(value => formatNumber(value)).join(" ");
      state.pending += text;
      advanceCursor(text);
      if (state.sink && typeof state.sink.write === "function") state.sink.write(text);
      else if (!state.sink && typeof process !== "undefined" && process.stdout) process.stdout.write(text);
      return text;
    },
    println(...args) {
      const text = args.map(value => formatNumber(value)).join(" ");
      const line = state.pending + text;
      state.pending = "";
      advanceCursor(text + "\n");
      state.out.push(line);
      if (state.sink && typeof state.sink.write === "function") {
        state.sink.write(text + "\n");
      } else if (!state.sink && typeof process !== "undefined" && process.stdout) {
        // S-776 (2026-12-12): stdout of a host process gets the platform newline (CRLF on Windows), as the
        // AST/MIR interpreters and native x64 write it; sinks (browser, host) keep receiving "\n".
        process.stdout.write(text + (process.platform === "win32" ? "\r\n" : "\n"));
      } else if (state.sink && typeof state.sink.writeLine === "function") {
        state.sink.writeLine(line);
      } else if (typeof globalObject.console !== "undefined" && typeof globalObject.console.log === "function") {
        globalObject.console.log(line);
      }
      return line;
    },
    separator(kind) {
      return this.print(kind === "comma" ? " ".repeat(14 - state.printColumn % 14) : " ");
    },
    formatF32,
    clear() {
      state.out.length = 0;
      state.pending = "";
      state.printColumn = 0;
      state.cursor = { row: 1, col: 1 };
      if (state.sink && typeof state.sink.clear === "function") state.sink.clear();
      else if (typeof process !== "undefined" && process.stdout?.isTTY) process.stdout.write("\x1b[2J\x1b[H");
      return 0;
    },
    lines() {
      return state.out.slice();
    },
  };

  uxb.time = {
    now: () => Date.now(),
    // S-624: TIMER = yerel gece yarisindan beri gecen kesirli saniye (tum motorlarda ayni tanim, src/common/uxb_clock.fbs).
    timer: () => { const d = new Date(); return d.getHours() * 3600 + d.getMinutes() * 60 + d.getSeconds() + d.getMilliseconds() / 1000; },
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
        case "ABS": return typeof a[0] === "bigint" ? (a[0] < 0n ? -a[0] : a[0]) : Math.abs(Number(a[0] ?? 0));
        case "SQR":
        case "SQRT": return Math.sqrt(Number(a[0] ?? 0));
        case "SIN": return Math.sin(Number(a[0] ?? 0));
        case "COS": return Math.cos(Number(a[0] ?? 0));
        case "TAN": return Math.tan(Number(a[0] ?? 0));
        case "ATN": return Math.atan(Number(a[0] ?? 0));
        case "LOG": return Math.log(Number(a[0] ?? 0));
        case "EXP": return Math.exp(Number(a[0] ?? 0));
        case "FIX": return typeof a[0] === "bigint" ? a[0] : Math.trunc(Number(a[0] || 0));
        case "INT": return typeof a[0] === "bigint" ? a[0] : Math.floor(Number(a[0] || 0));
        case "ROUND":
        case "ROUND_EVEN":
        case "ROUND_AWAY":
        case "ROUND_TRUNC":
        case "ROUND_FLOOR":
        case "ROUND_CEIL": {
          if (typeof a[0] === "bigint") return a[0];
          const value = Number(a[0] || 0);
          const modeName = String(op).toUpperCase();
          const mode = modeName === "ROUND_AWAY" ? 1 : modeName === "ROUND_TRUNC" ? 2 : modeName === "ROUND_FLOOR" ? 3 : modeName === "ROUND_CEIL" ? 4 : Number(a[1] ?? 0);
          if (mode === 2) return Math.trunc(value);
          if (mode === 3) return Math.floor(value);
          if (mode === 4) return Math.ceil(value);
          const lower = Math.floor(value);
          const fraction = value - lower;
          return fraction < 0.5 ? lower : fraction > 0.5 ? lower + 1 : (mode === 1 ? (value < 0 ? lower : lower + 1) : (lower % 2 === 0 ? lower : lower + 1));
        }
        case "CINT":
        case "CLNG": {
          if (typeof a[0] === "bigint") return a[0];
          const value = Number(a[0] || 0);
          const lower = Math.floor(value);
          const fraction = value - lower;
          return fraction < 0.5 ? lower : fraction > 0.5 ? lower + 1 : lower % 2 === 0 ? lower : lower + 1;
        }
        case "CSNG": return Math.fround(Number(a[0] ?? 0));
        case "CDBL": return Number(a[0] ?? 0);
        case "VAL": return uxbVal(a[0]);
        case "SGN": return typeof a[0] === "bigint" ? (a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0) : Math.sign(Number(a[0] || 0));
        // TIP-P1b: BOOLEAN -1/0; BigInt and integer Numbers are never NaN/Inf.
        // TIP-P2b: tipli parse ic yuzeyi (semantic uretilmis yardimcilar cagirir). I64/U64 S-085 hibrit
        // tasiyicisiyla (ux.i64/u64: guvenli aralikta Number, disinda BigInt) tam; digerleri Number.
        case "_UXB_VAL_STATUS": return uxbParseNum.raw(a[0], Number(a[1]), Number(a[2]))[0];
        case "_UXB_VALI8_VALUE":
        case "_UXB_VALU8_VALUE":
        case "_UXB_VALI16_VALUE":
        case "_UXB_VALU16_VALUE":
        case "_UXB_VALI32_VALUE":
        case "_UXB_VALU32_VALUE":
        case "_UXB_VALI64_VALUE":
        case "_UXB_VALU64_VALUE":
        case "_UXB_VALF32_VALUE":
        case "_UXB_VALF64_VALUE":
          { const k = { _UXB_VALI8_VALUE: 1, _UXB_VALU8_VALUE: 2, _UXB_VALI16_VALUE: 3, _UXB_VALU16_VALUE: 4, _UXB_VALI32_VALUE: 5, _UXB_VALU32_VALUE: 6, _UXB_VALI64_VALUE: 7, _UXB_VALU64_VALUE: 8, _UXB_VALF32_VALUE: 9, _UXB_VALF64_VALUE: 10 }[op]; const r = uxbParseNum(a[0], k, Number(a[1])); return r[0] ? 0 : k === 7 ? i64(r[1]) : k === 8 ? u64(r[1]) : Number(r[1]); }
        case "ISNAN": return typeof a[0] === "number" && Number.isNaN(a[0]) ? -1 : 0;
        case "ISINF": return a[0] === Infinity || a[0] === -Infinity ? -1 : 0;
        case "ISFINITE": return typeof a[0] === "bigint" || Number.isFinite(Number(a[0])) ? -1 : 0;
        case "RND": return uxb.random.next();
        case "TIMER": return uxb.time.timer();
        case "CSRLIN": return state.cursor.row;
        case "POS": return state.cursor.col;
        case "ASC": {
          const value = String(a[0] ?? "");
          if (!value.length) throw new Error("ASC empty string");
          return value.charCodeAt(0);
        }
        case "CHR": {
          const code = Number(a[0]);
          if (code < 0 || code > 255) throw new Error("CHR range error");
          return String.fromCharCode(code);
        }
        case "STR": return formatNumber(a[0]);
        case "LEN": {
          if (a.length === 1 && Array.isArray(a[0])) return a[0].length;
          const lenSelector = a.length >= 2 ? String(a[0] ?? "UTF8").toUpperCase() : "UTF8";
          const lenText = String(a.length >= 2 ? (a[1] ?? "") : (a[0] ?? ""));
          if (lenSelector === "UTF16") return lenText.length;
          if (lenSelector === "UTF32" || lenSelector === "CODEPOINT" || lenSelector === "GRAPHEME") return Array.from(lenText).length;
          if (lenSelector === "ASCII") { for (const ch of lenText) if (ch.codePointAt(0) > 127) return fail("UXB_LEN_ASCII", "LEN ASCII selector requires ASCII text"); return lenText.length; }
          if (lenSelector === "UTF8" || lenSelector === "BYTES") return new TextEncoder().encode(lenText).length;
          return fail("UXB_LEN_SELECTOR", `unknown LEN selector: ${lenSelector}`);
        }
        // S-107: FOR EACH over a STRING walks Unicode CODE POINTS. JS strings are UTF-16, so a code
        // point outside the BMP is a surrogate PAIR (2 code units); CPLEN(s, pos) is the width (in
        // code units, matching LEN/MID's own unit) of the code point starting at 0-based unit pos.
        case "CPLEN": {
          const cpSource = String(a[0] ?? "");
          const cpPos = Number(a[1] || 0);
          if (cpPos < 0 || cpPos >= cpSource.length) return 1;
          const lead = cpSource.charCodeAt(cpPos);
          if (lead >= 0xd800 && lead <= 0xdbff && cpPos + 1 < cpSource.length) {
            const trail = cpSource.charCodeAt(cpPos + 1);
            if (trail >= 0xdc00 && trail <= 0xdfff) return 2;
          }
          return 1;
        }
        // S-290: konum/uzunluk gecerliligi derleyicide (semantic_text_args.fbs) denetlenir; burada 0 gecerli bir
        // degerdir ve `|| varsayilan` ile yutulmaz (MID(s, i, 0) = "").
        case "LEFT": return String(a[0] ?? "").substring(0, Number(a[1] ?? 0));
        case "RIGHT": {
          const source = String(a[0] ?? "");
          const count = Number(a[1] ?? 0);
          return count <= 0 ? "" : source.substring(Math.max(0, source.length - count));
        }
        case "MID": {
          const source = String(a[0] ?? "");
          const start = Math.max(0, Number(a[1] ?? 1) - 1);
          return a.length >= 3 ? source.substring(start, start + Number(a[2])) : source.substring(start);
        }
        case "INSTR": {
          // INSTR(metin, aranan) ya da INSTR(baslangic, metin, aranan); S-247: baslangic eskiden metin sanilip yok sayiliyordu.
          const instrHasStart = a.length >= 3;
          const instrFrom = instrHasStart ? Math.max(1, Number(a[0] || 1)) : 1;
          const instrHay = String(a[instrHasStart ? 1 : 0] ?? "");
          const instrNeedle = String(a[instrHasStart ? 2 : 1] ?? "");
          // S-292: bos aranan baslangicta eslesir, baslangic > LEN+1 ise 0 (src/common/uxb_text_instr.fbs sozlesmesi).
          if (instrNeedle === "") return instrFrom <= instrHay.length + 1 ? instrFrom : 0;
          return instrHay.indexOf(instrNeedle, instrFrom - 1) + 1;
        }
        case "LCASE": return String(a[0] ?? "").toLowerCase();
        case "UCASE": return String(a[0] ?? "").toUpperCase();
        case "LTRIM": return String(a[0] ?? "").replace(/^\s+/, "");
        case "RTRIM": return String(a[0] ?? "").replace(/\s+$/, "");
        case "TRIM": return String(a[0] ?? "").trim();
        case "SPACE": return " ".repeat(Number(a[0] || 0));
        case "STRING": {
          const count = Number(a[0]);
          if (!Number.isInteger(count) || count < 0 || count > 65535)
            return fail("UXB_STRING_COUNT", "STRING count must be between 0 and 65535");
          const code = typeof a[1] === "string" ? a[1].charCodeAt(0) : Number(a[1]);
          if (!Number.isInteger(code) || code < 0 || code > 255)
            return fail("UXB_STRING_CODE", "STRING char code range error or empty text");
          return String.fromCharCode(code).repeat(count);
        }
        case "HEX": { let q = typeof a[0] === "bigint" ? a[0] : BigInt(Math.trunc(Number(a[0] || 0))); if (q < 0n) q = BigInt.asUintN(64, q); return q.toString(16).toUpperCase(); }
        case "OCT": { let q = typeof a[0] === "bigint" ? a[0] : BigInt(Math.trunc(Number(a[0] || 0))); if (q < 0n) q = BigInt.asUintN(64, q); return q.toString(8); }
        case "BIN": { let q = typeof a[0] === "bigint" ? a[0] : BigInt(Math.trunc(Number(a[0] || 0))); if (q < 0n) q = BigInt.asUintN(64, q); return q.toString(2); }
        case "ROL": return ((a[0] << a[1]) | (a[0] >>> (32 - a[1]))) | 0;
        case "ROR": return ((a[0] >>> a[1]) | (a[0] << (32 - a[1]))) | 0;
        case "POW": return Math.pow(Number(a[0] ?? 0), Number(a[1] ?? 0));
        case "BIGINIT": {
          const kind = String(a[0] ?? "").toUpperCase();
          const value = String(a[1] ?? "0");
          if (kind === "BIGI" || kind === "BIGINT") return BigInt(value);
          return fail("UXB_BIG_RUNTIME_REQUIRED", `BIGINIT ${kind} requires a real external precision runtime`);
        }
        case "RATIONAL.FROM_I64": return rational(Number(a[0] ?? 0), 1);
        case "RATIONAL.FROM_PAIR": { const n = Number(a[0] ?? 0), d = Number(a[1] ?? 0); if (d === 0) return fail("UXB_INTERP_ERR_DIV_ZERO", "RATIONAL.FROM_PAIR divide by zero"); return rational(n, d); }
        case "RATIONAL.ADD": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return rational(x.n * y.d + y.n * x.d, x.d * y.d); }
        case "RATIONAL.SUB": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return rational(x.n * y.d - y.n * x.d, x.d * y.d); }
        case "RATIONAL.MUL": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return rational(x.n * y.n, x.d * y.d); }
        case "RATIONAL.DIV": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; if (y.n === 0) return fail("UXB_INTERP_ERR_DIV_ZERO", "RATIONAL.DIV divide by zero"); return rational(x.n * y.d, x.d * y.n); }
        case "RATIONAL.EQ": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d === y.n * x.d ? -1 : 0; }
        case "RATIONAL.NE": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d !== y.n * x.d ? -1 : 0; }
        case "RATIONAL.LT": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d < y.n * x.d ? -1 : 0; }
        case "RATIONAL.LE": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d <= y.n * x.d ? -1 : 0; }
        case "RATIONAL.GT": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d > y.n * x.d ? -1 : 0; }
        case "RATIONAL.GE": { const x = a[0]?.__uxbRational ? a[0] : { n: Number(a[0] ?? 0), d: 1 }, y = a[1]?.__uxbRational ? a[1] : { n: Number(a[1] ?? 0), d: 1 }; return x.n * y.d >= y.n * x.d ? -1 : 0; }
        default:
          return fail("UXB_JS_BUILTIN_UNSUPPORTED", `unsupported uXBasic builtin on JavaScript target: ${op}`);
      }
    },
  };

  // S-097/S-101: validate JS integer bounds before allocation, preserve,
  // or address calculation.  Bitwise 32-bit coercion is never valid here.
  const checkedArrayShape = (length, lower, allowEmpty) => {
    const n = Number(length), lo = Number(lower);
    if (!Number.isSafeInteger(n) || n < (allowEmpty ? 0 : 1) || n > 268435455) {
      return fail("UXB_ARRAY_SIZE", "array invalid length");
    }
    if (!Number.isSafeInteger(lo) || lo > Number.MAX_SAFE_INTEGER - (n - 1) || lo < Number.MIN_SAFE_INTEGER - (n - 1)) {
      return fail("UXB_ARRAY_BOUNDS", "array lower/upper bound is not a safe integer");
    }
    return { n, lo };
  };
  const arrayBounds = (array) => {
    if (!Array.isArray(array)) return fail("UXB_ARRAY_TARGET_MISSING", "array target is not an array");
    const lo = Number(array.__uxbLower ?? 0);
    if (!Number.isSafeInteger(lo) || lo > Number.MAX_SAFE_INTEGER - (array.length - 1) || lo < Number.MIN_SAFE_INTEGER - (array.length - 1)) {
      return fail("UXB_ARRAY_BOUNDS", "array lower/upper bound is not a safe integer");
    }
    return { lo, hi: lo + array.length - 1 };
  };
  const arrayIndex = (array, index) => {
    if (array && array.__uxbRefStale) return fail("UXB_REF_STALE", "invalid or expired REF generation: " + array.__uxbRefStale);
    const bounds = arrayBounds(array);
    const ix = Number(index);
    if (!Number.isSafeInteger(ix)) return fail("UXB_ARRAY_INDEX", "array index out of bounds");
    const offset = ix - bounds.lo;
    if (!Number.isSafeInteger(offset) || offset < 0 || offset >= array.length) {
      return fail("UXB_ARRAY_INDEX", "array index out of bounds");
    }
    return offset;
  };

  uxb.data = {
    _dataItems: [],
    _dataLabels: Object.create(null),
    _dataCursor: 0,
    dataAppend(label, ...values) {
      const key = String(label ?? "").toUpperCase();
      if (key) this._dataLabels[key] = this._dataItems.length;
      this._dataItems.push(...values);
      return 0;
    },
    dataRead(...targets) {
      if (this._dataCursor + targets.length > this._dataItems.length) return fail("UXB_DATA_EXHAUSTED", "UXB_DATA_EXHAUSTED");
      const values = this._dataItems.slice(this._dataCursor, this._dataCursor + targets.length);
      this._dataCursor += targets.length;
      return values;
    },
    dataRestore(label = "") {
      const key = String(label ?? "").toUpperCase();
      if (!key) { this._dataCursor = 0; return 0; }
      if (!(key in this._dataLabels)) return fail("UXB_DATA_LABEL_UNKNOWN", "UXB_DATA_LABEL_UNKNOWN: " + key);
      this._dataCursor = this._dataLabels[key];
      return 0;
    },
    arrayNew(length = 0, fill = 0, lower = 0) {
      const { n, lo } = checkedArrayShape(length, lower, true);
      const arr = Array(n).fill(fill);
      arr.__uxbLower = lo;
      return arr;
    },
    arrayResize(array, length, fill = 0, lower = 0, preserve = false) {
      if (!Array.isArray(array)) return fail("UXB_ARRAY_TARGET_MISSING", "REDIM target is not an array");
      const { n, lo } = checkedArrayShape(length, lower, false);
      const { lo: oldLo, hi: oldHi } = arrayBounds(array);
      // Construct the replacement before mutating the original descriptor.
      const next = Array(n).fill(fill);
      if (preserve) {
        const first = Math.max(lo, oldLo), last = Math.min(lo + n - 1, oldHi);
        for (let i = first; i <= last; i++) next[i-lo] = array[i-oldLo];
      }
    // REF aliases keep the old array generation alive; REDIM returns a replacement.
    if ((array.__uxbRefCount|0) > 0) { array.__uxbRefStale = 'stale REF after REDIM'; next.__uxbLower = lo; return next; }
    // Preserve descriptor identity for forwarded array parameters.
      array.length = n;
      for (let i = 0; i < n; i++) array[i] = next[i];
      array.__uxbLower = lo;
      return array;
    },
    arrayLoad(array, index) {
      const i = arrayIndex(array, index);
      return array[i] ?? 0;
    },
    arrayStore(array, index, value) {
      const i = arrayIndex(array, index);
      array[i] = value;
      return value;
    },
    inlineFieldStore(root, index, field, value, lower, count, type) {
      const i = Number(index) - Number(lower);
      if (i < 0 || i >= Number(count)) return fail("UXB_REF_BOUNDS", "REF index out of bounds: " + field);
      const key = String(root).toUpperCase() + "." + String(field).toUpperCase();
      if (!this._inlineFields) this._inlineFields = Object.create(null);
      if (!this._inlineFields[key]) this._inlineFields[key] = Array(Number(count)).fill(String(type).toUpperCase().includes("STRING") ? "" : 0);
      this._inlineFields[key][i] = String(type).toUpperCase().indexOf("STRING") >= 0 ? String(value) : value;
      return value;
    },
    inlineFieldLoad(root, index, field, lower, count, type) {
      const i = Number(index) - Number(lower);
      if (i < 0 || i >= Number(count)) return fail("UXB_REF_BOUNDS", "REF index out of bounds: " + field);
      const key = String(root).toUpperCase() + "." + String(field).toUpperCase();
      if (!this._inlineFields) this._inlineFields = Object.create(null);
      if (!this._inlineFields[key]) this._inlineFields[key] = Array(Number(count)).fill(String(type).toUpperCase().includes("STRING") ? "" : 0);
      return this._inlineFields[key][i] === undefined ? 0 : this._inlineFields[key][i];
    },
    inlineFieldRef(root, field, lower, count, type) {
      const key = String(root).toUpperCase() + "." + String(field).toUpperCase();
      if (!this._inlineFields) this._inlineFields = Object.create(null);
      if (!this._inlineFields[key]) this._inlineFields[key] = Array(Number(count)).fill(String(type).toUpperCase().includes("STRING") ? "" : 0);
      const cells = this._inlineFields[key];
      cells.__uxbLower = Number(lower);
      return cells;
    },
    arrayFieldRecord(array, index) {
      if (array && array.__uxbRefStale) return fail("UXB_REF_STALE", "stale REF after REDIM");
      let record = this.arrayLoad(array, index);
      if (record === 0) { record = {}; this.arrayStore(array, index, record); }
      if (!record || typeof record !== "object") return fail("UXB_RECORD_ARRAY_TYPE", "inline record expected");
      uxb.object.inlineRecords.add(record);
      return record;
    },
    arrayFieldLoad(array, index, field, offset, width, type) {
      const record = this.arrayFieldRecord(array, index);
      // Inline TYPE text fields contain immutable strings, not numeric union bytes.
      if (String(type).toUpperCase().replace(/^TYPE_/, "") === "STRING") return record[field] ?? "";
      return uxb.object.unionFieldLoad(record, field, offset, width, type);
    },
    arrayFieldStore(array, index, field, value, offset, width, type) {
      const record = this.arrayFieldRecord(array, index);
      if (String(type).toUpperCase().replace(/^TYPE_/, "") === "STRING") return record[field] = String(value);
      const stored = uxb.object.unionFieldStore(record, field, value, offset, width, type);
      record[field] = stored;
      return stored;
    },
    refAlias(array) {
      if (!Array.isArray(array)) return fail("UXB_REF_TARGET_MISSING", "REF requires an array");
      array.__uxbRefCount = (array.__uxbRefCount|0) + 1; return array;
    },
    // S-765 (2026-12-12): ERASE(a) is an UNALLOCATED DIM: the variable gets a fresh empty array. The old
    // array object may still be held by a REF alias or a forwarded array parameter; emptying it makes every
    // later access through such a holder fail with "array index out of bounds" (as on the other engines)
    // instead of reading/writing storage the program has released.
    arrayRelease(array) {
      if (Array.isArray(array)) { if (array.__uxbRefCount) array.__uxbRefStale = 'array index out of bounds after ERASE'; array.length = 0; }
      return 0;
    },
    // S-101: LBOUND/UBOUND of an array whose bounds exist only at run time (REDIM'd array,
    // `arr AS T[]` parameter). Compile-time bounds are folded to constants by the lowering.
    arrayLBound(array) {
      return arrayBounds(array).lo;
    },
    arrayUBound(array) {
      return arrayBounds(array).hi;
    },
    memoryRefArray(array, elementBytes = 8) {
      if (!Array.isArray(array)) return fail("UXB_ARRAY_MEMORY_REF", "memoryRefArray requires an array");
      const w = Number(elementBytes)|0; if (![1,2,4,8].includes(w)) return fail("UXB_ARRAY_MEMORY_REF_WIDTH", `unsupported array memory width: ${w}`);
      return { __uxbMemoryRef: "ARRAY", array, elementBytes: w, byteLength: array.length*w };
    },
  };

  // Collections use stable runtime handles so generated JS, browser and
  // native-facing host calls share one LIST/DICT/SET contract.
  uxb.collections = {
    nextId: 1,
    values: new Map(),
    create(kind = "LIST") {
      const id = `c${this.nextId++}`;
      const k = String(kind || "LIST").toUpperCase();
      this.values.set(id, { kind: k, value: k === "DICT" ? new Map() : k === "SET" ? new Set() : [] });
      return id;
    },
    op(op, id, ...args) {
      const c = this.values.get(String(id));
      if (!c) return fail("UXB_COLLECTION_MISSING", `collection not found: ${id}`);
      const o = String(op || "").toUpperCase();
      if (c.kind === "LIST") {
        // S-652: degistirici islemler (ADD/PUSH/SET/REMOVE/CLEAR) basarida dilin DOGRU degeri -1'i dondurur (AST, MIR, x64 ile ayni);
        // gecersiz dizin AST ve MIR gibi calisma anı hatasidir.
        if (o === "ADD" || o === "PUSH") { c.value.push(args[0]); return -1; }
        if (o === "GET") { const i = Number(args[0]) | 0; if (i < 0 || i >= c.value.length) return fail("UXB_COLLECTION_INDEX", "LIST index out of range"); return c.value[i]; }
        if (o === "SET") {
          const i = Number(args[0]) | 0;
          if (i < 0 || i >= c.value.length) return fail("UXB_COLLECTION_INDEX", "LIST index out of range");
          c.value[i] = args[1];
          return -1;
        }
        if (o === "REMOVE") {
          const i = Number(args[0]) | 0;
          if (i < 0 || i >= c.value.length) return fail("UXB_COLLECTION_INDEX", "LIST index out of range");
          c.value.splice(i, 1);
          return -1;
        }
        if (o === "CLEAR") { c.value.length = 0; return -1; }
        if (o === "LEN") return c.value.length;
      } else if (c.kind === "DICT") {
        if (o === "SET") { c.value.set(String(args[0]), args[1]); return -1; }
        if (o === "GET") { const k = String(args[0]); if (!c.value.has(k)) return fail("UXB_COLLECTION_KEY", "DICT key not found"); return c.value.get(k); }
        if (o === "KEYAT") { const i = Number(args[0]) | 0; const keys = Array.from(c.value.keys()); if (i < 0 || i >= keys.length) return fail("UXB_COLLECTION_INDEX", "DICT key index out of range"); return keys[i]; }
        if (o === "VALUEAT") { const i = Number(args[0]) | 0; const values = Array.from(c.value.values()); if (i < 0 || i >= values.length) return fail("UXB_COLLECTION_INDEX", "DICT value index out of range"); return values[i]; }
        if (o === "HAS") return c.value.has(String(args[0])) ? -1 : 0;   // S-569/S-246: dilde DOGRU = -1 (AST, MIR, x64 ile ayni)
        if (o === "CLEAR") { c.value.clear(); return -1; }
        if (o === "LEN") return c.value.size;
      } else if (c.kind === "SET") {
        if (o === "ADD") { c.value.add(args[0]); return -1; }
        if (o === "MEMBERAT") { const i = Number(args[0]) | 0; const values = Array.from(c.value.values()); if (i < 0 || i >= values.length) return fail("UXB_COLLECTION_INDEX", "SET member index out of range"); return values[i]; }
        if (o === "HAS") return c.value.has(args[0]) ? -1 : 0;   // S-569/S-246: dilde DOGRU = -1
        if (o === "REMOVE") { c.value.delete(args[0]); return -1; }
        if (o === "CLEAR") { c.value.clear(); return -1; }
        if (o === "LEN") return c.value.size;
      }
      return fail("UXB_COLLECTION_OP", `unsupported ${c.kind} operation: ${o}`);
    },
  };

  // K3 iterator ABI: handles are independent from collection handles; NEXT
  // always returns an explicit hasValue bit.
  uxb.iterators = {
    nextId: 1,
    values: new Map(),
    create(source, kind, policy = "LIVE") {
      const k = String(kind || "").toUpperCase();
      const baseKind = k.startsWith("ARRAY:") ? "ARRAY" : k;
      const p = String(policy || "LIVE").toUpperCase();
      if (p !== "LIVE" && p !== "SNAPSHOT") return fail("UXB_ITER_POLICY", `invalid iterator policy: ${policy}`);
      let values = [], keys = [], liveArray = null;
      if (baseKind === "STRING") values = Array.from(String(source ?? ""));
      else if (baseKind === "ARRAY") {
        if (!Array.isArray(source)) return fail("UXB_ITER_PROVIDER", "ARRAY source is not an array");
        if (p === "SNAPSHOT") values = Array.from(source, item => {
          const bytes = uxb.object.recordBytes.get(item);
          if (!bytes && !uxb.object.inlineRecords.has(item)) return item;
          const copy = {...item};
          if (bytes) uxb.object.recordBytes.set(copy, bytes.slice(0));
          return copy;
        });
        else liveArray = source;
      }
      else {
        const c = this._collection(source, baseKind);
        if (!c) return fail("UXB_ITER_PROVIDER", `unsupported iterator provider: ${baseKind}`);
        if (baseKind === "DICT") { keys = Array.from(c.value.keys()); values = Array.from(c.value.values()); }
        else if (baseKind === "SET") values = Array.from(c.value.values());
        else values = Array.from(c.value);
      }
      if (p === "SNAPSHOT") { values = values.slice(); keys = keys.slice(); }
      const id = `i${this.nextId++}`;
      this.values.set(id, { kind: baseKind, values, keys, liveArray, liveList: baseKind === "LIST" && p === "LIVE" ? source : null, cursor: 0, closed: false, aux: 0 });
      return id;
    },
    _collection(id, kind) {
      const c = uxb.collections.values.get(String(id));
      return c && c.kind === kind ? c : null;
    },
    next(id) {
      const it = this.values.get(String(id));
      if (!it || it.closed) return fail("UXB_ITER_HANDLE", "invalid or closed iterator handle");
      if (it.kind === "ARRAY" && it.liveArray !== null) {
        if (it.cursor >= it.liveArray.length) return { hasValue: 0, value: 0 };
        return { hasValue: -1, value: it.liveArray[it.cursor++] };
      }
      if (it.cursor >= it.values.length) return { hasValue: 0, value: 0 };
      const n = it.cursor++; if (it.liveList != null) { const c = this._collection(it.liveList, "LIST"); if (!c || n >= c.value.length) return fail("UXB_COLLECTION_INDEX", "LIST index out of range"); it.aux = n; return { hasValue: -1, value: c.value[n] }; }
      it.aux = it.kind === "DICT" ? it.values[n] : (it.kind === "SET" ? n : 0);
      return { hasValue: -1, value: it.kind === "DICT" ? it.keys[n] : it.values[n] };
    },
    aux(id) {
      const it = this.values.get(String(id));
      if (!it || it.closed) return fail("UXB_ITER_HANDLE", "invalid or closed iterator handle");
      return it.aux ?? 0;
    },
    close(id) {
      const it = this.values.get(String(id));
      if (!it) return 1;
      it.closed = true;
      return 1;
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
    unions: new Map(),
    inlineRecords: new WeakSet(),
    recordBytes: new WeakMap(),
    resolveUserRoutine(name, internal = false) {
      const key = String(name || "").toUpperCase();
      if (internal && globalObject.uxb && globalObject.uxb.__internalFunctions) {
        const fn = globalObject.uxb.__internalFunctions[key];
        if (typeof fn === "function") return fn;
      }
      return uxb.exports[key];
    },
    async _create(className, args, internal) {
      const name = String(className || "OBJECT").toUpperCase();
      const spec = this.classes.get(name);
      if (!spec) return fail("UXB_CLASS_NOT_REGISTERED", name);
      const object = { __uxbClass: name, __uxbVTable: spec.slots.slice() };
      // S-485 / S-487 (P0.2): only the constructor of the class being created runs here; the base constructors are called from inside its body
      // (the front end writes `SUPER.CONSTRUCTOR(args)` as its first statement), so every engine runs the same chain.
      const construct = async (key) => { const cur = this.classes.get(String(key).toUpperCase()); if (!cur) return fail("UXB_CLASS_NOT_REGISTERED", key); if (cur.ctor) { const fn = this.resolveUserRoutine(cur.ctor, internal); if (typeof fn !== "function") return fail("UXB_CONSTRUCTOR_NOT_FOUND", cur.ctor); await fn(object, ...args.slice(0, cur.ctorParamCount)); } };
      await construct(name);
      return object;
    },
    async create(className = "OBJECT", ...args) { return this._create(className, args, false); },
    async createInternal(className = "OBJECT", args = []) { return this._create(className, Array.isArray(args) ? args : [], true); },
    registerClass(className, slots = [], ctor = "", dtor = "", base = "", ctorParamCount = 0) {
      this.classes.set(String(className || "OBJECT").toUpperCase(), {slots: Array.isArray(slots) ? slots.slice() : [], ctor: String(ctor || "").toUpperCase(), dtor: String(dtor || "").toUpperCase(), base: String(base || "").toUpperCase(), ctorParamCount: Math.max(0, Number(ctorParamCount)|0)});
      return 1;
    },
    // S-574 (2026-10-17): a DELETEd object (`__uxbDeleted`, set by `delete` below) is the same error as a NULL reference in field and method access.
    fieldLoad(object, key, dflt = 0) {
      // S-573: reading a field of a NULL / DELETEd class reference used to return `undefined` silently
      // (AST, MIR, x64 and the legacy backend stop with "field access on a null object reference").
      if (!object || object.__uxbDeleted) return fail("UXB_OBJECT_TARGET_MISSING", "fieldLoad target is missing (field access on a null object reference)");
      // S-598: a field that was never written reads as the zero value of its type (AST, MIR, native x64, WASM and legacy x64 allocate
      // zero-filled objects); a JS object starts empty, so the emitter passes the typed default. Without it `x.n = x.n + 1` was NaN.
      const v = object[key];
      return v === undefined ? dflt : v;
    },
    fieldStore(object, key, value) {
      if (!object || object.__uxbDeleted) return fail("UXB_OBJECT_TARGET_MISSING", "fieldStore target is missing (field access on a null object reference)");
      object[key] = value;
      return value;
    },
    unionFieldLoad(root, field, offset, width, type) {
      const isRecord = root !== null && typeof root === "object";
      const rootKey = isRecord ? root : String(root || "").toUpperCase();
      const off = Number(offset) | 0;
      const w = Number(width) | 0;
      const t = String(type || "").toUpperCase().replace(/^TYPE_/, "");
      if (!rootKey || !String(field || "") || off < 0 || ![1, 2, 4, 8].includes(w) || (!isRecord && off + w > 256)) return fail("UXB_UNION_FIELD_RANGE", "invalid UNION field range");
      const buffers = isRecord ? this.recordBytes : this.unions;
      let bytes = buffers.get(rootKey);
      if (!bytes || bytes.byteLength < off + w) {
        const grown = new ArrayBuffer(isRecord ? off + w : 256);
        if (bytes) new Uint8Array(grown).set(new Uint8Array(bytes));
        buffers.set(rootKey, bytes = grown);
      }
      const dv = new DataView(bytes);
      if (t === "F32" || t === "SINGLE") { if (w !== 4) return fail("UXB_UNION_FIELD_TYPE", "F32 UNION field must be 4 bytes"); return dv.getFloat32(off, true); }
      if (t === "F64" || t === "DOUBLE") { if (w !== 8) return fail("UXB_UNION_FIELD_TYPE", "F64 UNION field must be 8 bytes"); return dv.getFloat64(off, true); }
      if (t === "I8" || t === "BYTE" || t === "SBYTE") return w === 1 ? dv.getInt8(off) : fail("UXB_UNION_FIELD_TYPE", "I8 UNION field must be 1 byte");
      if (t === "I16" || t === "SHORT") return w === 2 ? dv.getInt16(off, true) : fail("UXB_UNION_FIELD_TYPE", "I16 UNION field must be 2 bytes");
      if (t === "I32" || t === "INTEGER" || t === "INT" || t === "LONG") return w === 4 ? dv.getInt32(off, true) : fail("UXB_UNION_FIELD_TYPE", "I32 UNION field must be 4 bytes");
      if (t === "U8" || t === "UBYTE" || t === "BOOLEAN" || t === "BOOL") return w === 1 ? dv.getUint8(off) : fail("UXB_UNION_FIELD_TYPE", "U8 UNION field must be 1 byte");
      if (t === "U16" || t === "USHORT") return w === 2 ? dv.getUint16(off, true) : fail("UXB_UNION_FIELD_TYPE", "U16 UNION field must be 2 bytes");
      if (t === "U32" || t === "UINTEGER" || t === "UINT" || t === "ULONG") return w === 4 ? dv.getUint32(off, true) : fail("UXB_UNION_FIELD_TYPE", "U32 UNION field must be 4 bytes");
      if (t === "I64" || t === "LONGINT") return w === 8 ? dv.getBigInt64(off, true) : fail("UXB_UNION_FIELD_TYPE", "I64 UNION field must be 8 bytes");
      if (t === "U64" || t === "ULONGINT") return w === 8 ? dv.getBigUint64(off, true) : fail("UXB_UNION_FIELD_TYPE", "U64 UNION field must be 8 bytes");
      return fail("UXB_UNION_FIELD_TYPE", `unsupported UNION field type: ${type}`);
    },
    unionFieldStore(root, field, value, offset, width, type) {
      const isRecord = root !== null && typeof root === "object";
      const rootKey = isRecord ? root : String(root || "").toUpperCase();
      const off = Number(offset) | 0;
      const w = Number(width) | 0;
      const t = String(type || "").toUpperCase().replace(/^TYPE_/, "");
      if (!rootKey || !String(field || "") || off < 0 || ![1, 2, 4, 8].includes(w) || (!isRecord && off + w > 256)) return fail("UXB_UNION_FIELD_RANGE", "invalid UNION field range");
      const buffers = isRecord ? this.recordBytes : this.unions;
      let bytes = buffers.get(rootKey);
      if (!bytes || bytes.byteLength < off + w) {
        const grown = new ArrayBuffer(isRecord ? off + w : 256);
        if (bytes) new Uint8Array(grown).set(new Uint8Array(bytes));
        buffers.set(rootKey, bytes = grown);
      }
      const dv = new DataView(bytes);
      const n = Number(value);
      if (t === "F32" || t === "SINGLE") { if (w !== 4) return fail("UXB_UNION_FIELD_TYPE", "F32 UNION field must be 4 bytes"); dv.setFloat32(off, n, true); return value; }
      if (t === "F64" || t === "DOUBLE") { if (w !== 8) return fail("UXB_UNION_FIELD_TYPE", "F64 UNION field must be 8 bytes"); dv.setFloat64(off, n, true); return value; }
      if (t === "I8" || t === "BYTE" || t === "SBYTE") { if (w !== 1) return fail("UXB_UNION_FIELD_TYPE", "I8 UNION field must be 1 byte"); dv.setInt8(off, n); return value; }
      if (t === "I16" || t === "SHORT") { if (w !== 2) return fail("UXB_UNION_FIELD_TYPE", "I16 UNION field must be 2 bytes"); dv.setInt16(off, n, true); return value; }
      if (t === "I32" || t === "INTEGER" || t === "INT" || t === "LONG") { if (w !== 4) return fail("UXB_UNION_FIELD_TYPE", "I32 UNION field must be 4 bytes"); dv.setInt32(off, n, true); return value; }
      if (t === "U8" || t === "UBYTE" || t === "BOOLEAN" || t === "BOOL") { if (w !== 1) return fail("UXB_UNION_FIELD_TYPE", "U8 UNION field must be 1 byte"); dv.setUint8(off, n); return value; }
      if (t === "U16" || t === "USHORT") { if (w !== 2) return fail("UXB_UNION_FIELD_TYPE", "U16 UNION field must be 2 bytes"); dv.setUint16(off, n, true); return value; }
      if (t === "U32" || t === "UINTEGER" || t === "UINT" || t === "ULONG") { if (w !== 4) return fail("UXB_UNION_FIELD_TYPE", "U32 UNION field must be 4 bytes"); dv.setUint32(off, n, true); return value; }
      if (t === "I64" || t === "LONGINT") { if (w !== 8) return fail("UXB_UNION_FIELD_TYPE", "I64 UNION field must be 8 bytes"); dv.setBigInt64(off, typeof value === "bigint" ? value : BigInt(Math.trunc(n)), true); return value; }
      if (t === "U64" || t === "ULONGINT") { if (w !== 8) return fail("UXB_UNION_FIELD_TYPE", "U64 UNION field must be 8 bytes"); dv.setBigUint64(off, typeof value === "bigint" ? value : BigInt(Math.trunc(n)), true); return value; }
      return fail("UXB_UNION_FIELD_TYPE", `unsupported UNION field type: ${type}`);
    },
    async callStaticMethod(target, args = [], internal = false) {
      const fn = this.resolveUserRoutine(target, internal);
      if (typeof fn !== "function") return fail("UXB_STATIC_METHOD_NOT_FOUND", target);
      return await fn(...(Array.isArray(args) ? args : []));
    },
    async callMethod(object, target, args = [], internal = false, methodName = "") {
      if (!object || object.__uxbDeleted) return fail("UXB_OBJECT_TARGET_MISSING", "callMethod target is missing (method call on a null object reference" + (methodName ? ": " + methodName : "") + ")");
      const fn = this.resolveUserRoutine(target, internal);
      if (typeof fn !== "function") return fail("UXB_METHOD_NOT_FOUND", `method not found: ${target}`);
      return await fn(object, ...(Array.isArray(args) ? args : []));
    },
    async virtualCall(object, slot, args = [], internal = false, methodName = "") {
      if (!object || object.__uxbDeleted) return fail("UXB_OBJECT_TARGET_MISSING", "virtualCall target is missing (method call on a null object reference" + (methodName ? ": " + methodName : "") + ")");
      const index = Number(slot) | 0;
      const target = object.__uxbVTable && object.__uxbVTable[index];
      if (!target) return fail("UXB_VTABLE_SLOT_MISSING", `vtable slot ${index} is not bound for ${object.__uxbClass}`);
      const fn = this.resolveUserRoutine(target, internal);
      if (typeof fn !== "function") return fail("UXB_METHOD_NOT_FOUND", `vtable target not found: ${target}`);
      return await fn(object, ...(Array.isArray(args) ? args : []));
    },
    async delete(object, internal = false) {
      // S-616: a DELETE of the same object from inside its own destructor does nothing (the chain is already running).
      if (!object || object.__uxbDeleted || object.__uxbDestroying) return 0;
      object.__uxbDestroying = true;
      const destroy = async (key) => { const cur = this.classes.get(String(key).toUpperCase()); if (!cur) return fail("UXB_CLASS_NOT_REGISTERED", key); if (cur.dtor) { const fn = this.resolveUserRoutine(cur.dtor, internal); if (typeof fn !== "function") return fail("UXB_DESTRUCTOR_NOT_FOUND", cur.dtor); await fn(object); } if (cur.base) await destroy(cur.base); };
      try { await destroy(object.__uxbClass); } finally { object.__uxbDeleted = true; object.__uxbDestroying = false; }
      return 0;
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

  // Node fallback for the MIR file ABI. Explicit host adapters retain priority.
  const fileIds = new Map([
    ["OPEN", 50], ["CLOSE", 51], ["GET", 52], ["PUT", 53], ["SEEK", 54],
    ["EOF", 55], ["LOF", 56], ["INPUTF", 57], ["FILE_PRINT_BEGIN", 58],
    ["FILE_PRINT_ITEM", 59], ["FILE_PRINT_END", 60]
  ]);
  let fileFs;
  const files = new Map();
  const filePrint = [];
  const fileInteger = (value, label, minimum = 0) => {
    if (!Number.isSafeInteger(value) || value < minimum) throw new Error('UXB_JS_FILE_ARGUMENT: ' + label);
    return value;
  };
  const fileChannel = value => {
    const channel = fileInteger(value, 'channel must be in 1..255', 1);
    if (channel > 255) throw new Error('UXB_JS_FILE_CHANNEL_RANGE: ' + channel);
    return channel;
  };
  const fileState = channel => {
    channel = fileChannel(channel);
    const file = files.get(channel);
    if (!file) throw new Error('UXB_JS_FILE_NOT_OPEN: ' + channel);
    return file;
  };
  const fileCloseAll = () => {
    let failure;
    for (const [channel, file] of files) {
      try { fileFs.closeSync(file.fd); } catch (error) { failure ??= error; }
      files.delete(channel);
    }
    filePrint.length = 0;
    if (failure) throw failure;
  };
  const fileWrite = (file, bytes) => {
    if (!file.writable) throw new Error('UXB_JS_FILE_NOT_WRITABLE');
    let done = 0;
    while (done < bytes.length) {
      const count = fileFs.writeSync(file.fd, bytes, done, bytes.length - done, file.position);
      if (count <= 0) throw new Error('UXB_JS_FILE_SHORT_WRITE');
      done += count;
      file.position += count;
    }
    if (file.mode === 'APPEND') file.position = fileFs.fstatSync(file.fd).size;
  };
  const filePosition = (file, position) => {
    position = fileInteger(position, 'position must be at least 1', 1);
    const offset = (position - 1) * (file.mode === 'RANDOM' ? file.recordLength : 1);
    fileInteger(offset, 'position overflow');
    return offset;
  };
  const fileCall = (id, args) => {
    fileFs ??= require("node:fs");
    const argc = args.length;
    try {
      if (id === 50) {
        const path = String(args[0]), rawMode = String(args[1]).toUpperCase();
        const mode = ({I:'INPUT', IN:'INPUT', O:'OUTPUT', A:'APPEND', B:'BINARY', R:'RANDOM', RAND:'RANDOM'})[rawMode] || rawMode;
        const channel = fileChannel(args[2]);
        if (files.has(channel)) throw new Error('UXB_JS_FILE_CHANNEL_IN_USE: ' + channel);
        const flags = {INPUT:'r', OUTPUT:'w', APPEND:'a', BINARY:'r+', RANDOM:'r+'}[mode];
        if (!flags) throw new Error('UXB_JS_FILE_MODE: ' + mode);
        const recordLength = mode === 'RANDOM' ? (argc === 4 ? fileInteger(args[3], 'record length', 1) : 4) : 0;
        let fd;
        try { fd = fileFs.openSync(path, flags); }
        catch (error) {
          if ((mode !== 'BINARY' && mode !== 'RANDOM') || error.code !== 'ENOENT') throw error;
          fd = fileFs.openSync(path, 'w+');
        }
        try {
          const position = mode === 'APPEND' ? fileFs.fstatSync(fd).size : 0;
          files.set(channel, {fd, mode, position, recordLength,
            readable:mode !== 'OUTPUT' && mode !== 'APPEND', writable:mode !== 'INPUT'});
        } catch (error) { fileFs.closeSync(fd); throw error; }
        return 1;
      }
      if (id === 51) {
        if (!argc) { fileCloseAll(); return 1; }
        const channel = fileChannel(args[0]), file = fileState(channel);
        fileFs.closeSync(file.fd);
        files.delete(channel);
        return 1;
      }
      if (id === 60) {
        const context = filePrint.pop();
        if (!context) throw new Error('UXB_JS_FILE_PRINT_CONTEXT');
        const lineEnd = typeof process !== 'undefined' && process.platform === 'win32' ? '\r\n' : '\n';
        const tail = context.sep === ';' || context.sep === ',' ? '' : lineEnd;
        fileWrite(fileState(context.channel), new TextEncoder().encode(context.text + tail));
        return 1;
      }
      if (id === 59) {
        const context = filePrint[filePrint.length - 1];
        if (!context) throw new Error('UXB_JS_FILE_PRINT_CONTEXT');
        context.text += typeof args[0] === "number" ? formatNumber(args[0]) : String(args[0]);
        context.sep = args[1] || "";
        if (context.sep === ',') context.text += '\t';
        else if (context.sep === ' ') context.text += ' ';
        return 0;
      }
      const file = fileState(args[0]);
      if (id === 58) {
        if (!file.writable) throw new Error('UXB_JS_FILE_NOT_WRITABLE');
        filePrint.push({channel:args[0], text:'', sep:''});
        return 0;
      }
      if (id === 55) return file.position >= fileFs.fstatSync(file.fd).size ? -1 : 0;
      if (id === 56) return fileFs.fstatSync(file.fd).size;
      if (id === 54) {
        if (argc === 2) {
          if (file.mode !== 'BINARY' && file.mode !== 'RANDOM') throw new Error('UXB_JS_FILE_SEEK_MODE');
          file.position = filePosition(file, args[1]);
        }
        return file.mode === 'RANDOM' ? Math.floor(file.position / file.recordLength) + 1 : file.position + 1;
      }
      if (id === 57) {
        if (!file.readable) throw new Error('UXB_JS_FILE_NOT_READABLE');
        const parts = [], buffer = Buffer.alloc(4096);
        for (;;) {
          const count = fileFs.readSync(file.fd, buffer, 0, buffer.length, file.position);
          if (!count) break;
          const newline = buffer.subarray(0, count).indexOf(10);
          const length = newline < 0 ? count : newline;
          parts.push(Buffer.from(buffer.subarray(0, length)));
          file.position += length + (newline < 0 ? 0 : 1);
          if (newline >= 0) break;
        }
        let bytes = Buffer.concat(parts);
        if (bytes.length && bytes[bytes.length - 1] === 13) bytes = bytes.subarray(0, bytes.length - 1);
        return (new TextDecoder('utf-8', {fatal:true, ignoreBOM:true}).decode(bytes));
      }
      if (id === 52 || id === 53) {
        if (file.mode !== 'BINARY' && file.mode !== 'RANDOM') throw new Error('UXB_JS_FILE_BINARY_MODE');
        const isGet = id === 52;
        if (isGet && !file.readable) throw new Error('UXB_JS_FILE_NOT_READABLE');
        if (!isGet && !file.writable) throw new Error('UXB_JS_FILE_NOT_WRITABLE');
        const hasPosition = argc >= (isGet ? 2 : 3);
        const hasWidth = argc === (isGet ? 3 : 4);
        const width = hasWidth ? args[2] : file.mode === 'RANDOM' ? file.recordLength : 4;
        if (![1,2,4].includes(width) || (file.mode === 'RANDOM' && width !== file.recordLength))
          throw new Error('UXB_JS_FILE_TRANSFER_WIDTH: requires 1, 2 or 4 bytes and matching RANDOM length');
        if (hasPosition && args[1] >= 0) file.position = filePosition(file, args[1]);
        const buffer = Buffer.alloc(width);
        if (isGet) {
          const count = fileFs.readSync(file.fd, buffer, 0, width, file.position);
          if (count !== width) throw new Error('UXB_JS_FILE_READ_PAST_END');
          file.position += count;
          return width === 4 ? buffer.readInt32LE() : buffer.readUIntLE(0, width);
        }
        const value = args[argc - 1];
        if (!Number.isSafeInteger(value)) throw new Error('UXB_JS_FILE_BINARY_INTEGER_REQUIRED');
        if (width === 4) buffer.writeInt32LE(value | 0);
        else buffer.writeUIntLE((value >>> 0) & (width === 1 ? 255 : 65535), 0, width);
        fileWrite(file, buffer);
        return width;
      }
      throw new Error('UXB_JS_FILE_OPERATION_UNBOUND: ' + id);
    } catch (error) {
      throw new Error('UXB_JS_FILE_IO: ' + error.message, {cause:error});
    }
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
        case "LIST_NEW": return uxb.collections.create("LIST");
        case "DICT_NEW": return uxb.collections.create("DICT");
        case "SET_NEW": return uxb.collections.create("SET");
        case "LISTADD": return uxb.collections.op("ADD", args[0], args[1]);
        case "LISTGET": return uxb.collections.op("GET", args[0], args[1]);
        case "LISTSET": return uxb.collections.op("SET", args[0], args[1], args[2]);
        case "LISTREMOVE": return uxb.collections.op("REMOVE", args[0], args[1]);
        case "LISTCLEAR": return uxb.collections.op("CLEAR", args[0]);
        case "LISTLEN": return uxb.collections.op("LEN", args[0]);
        case "DICTSET": return uxb.collections.op("SET", args[0], args[1], args[2]);
        case "DICTGET": return uxb.collections.op("GET", args[0], args[1]);
        case "DICTKEYAT": return uxb.collections.op("KEYAT", args[0], args[1]);
        case "DICTVALUEAT": return uxb.collections.op("VALUEAT", args[0], args[1]);
        case "DICTHAS": return uxb.collections.op("HAS", args[0], args[1]);
        case "DICTCLEAR": return uxb.collections.op("CLEAR", args[0]);
        case "DICTLEN": return uxb.collections.op("LEN", args[0]);
        case "SETADD": return uxb.collections.op("ADD", args[0], args[1]);
        case "SETHAS": return uxb.collections.op("HAS", args[0], args[1]);
        case "SETMEMBERAT": return uxb.collections.op("MEMBERAT", args[0], args[1]);
        case "SETREMOVE": return uxb.collections.op("REMOVE", args[0], args[1]);
        case "SETCLEAR": return uxb.collections.op("CLEAR", args[0]);
        case "SETLEN": return uxb.collections.op("LEN", args[0]);
        case "__UXB_DATA_APPEND": return uxb.data.dataAppend(args[0], ...args.slice(1));
        case "__UXB_DATA_READ": return uxb.data.dataRead(...args);
        case "__UXB_DATA_RESTORE": return uxb.data.dataRestore(args[0]);
        case "PROGRAM_END": {
          // S-538: END inside a SUB/FUNCTION ends the whole program. The signal unwinds every awaiting routine up to the
          // entry point, whose catch handler treats it as a normal end (no message, exit status 0).
          const programEnd = new Error("UXB_PROGRAM_END");
          programEnd.uxbProgramEnd = true;
          throw programEnd;
        }
        default:
          if (typeof uxb.host._call !== "function") {
            const fileId = fileIds.get(normalized);
            if (fileId && typeof require === "function" && typeof process !== "undefined" && process.versions?.node) {
              return fileCall(fileId, args);
            }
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
    big: toBig,
    i64,
    u64,
    add64,
    sub64,
    mul64,
    div64,
    mod64,
    pow64,
    bit64,
    and64,
    or64,
    xor64,
    not64,
    print: (...args) => uxb.console.print(...args),
    println: (...args) => uxb.console.println(...args),
    printSeparator: kind => uxb.console.separator(kind),
    formatF32: value => uxb.console.formatF32(value),
    input: async (...args) => await uxb.input.prompt(...args),
    cls: () => { uxb.console.clear(); return uxb.canvas.clear(); },
    color: (...args) => { state.colorState = args; return 0; },
    locate: (row, col) => {
      state.cursor = { row: Math.max(1, Math.trunc(Number(row) || 1)), col: Math.max(1, Math.trunc(Number(col) || 1)) };
      state.printColumn = state.cursor.col - 1;
      if (state.sink && typeof state.sink.locate === "function") state.sink.locate(state.cursor.row, state.cursor.col);
      else if (typeof process !== "undefined" && process.stdout?.isTTY) process.stdout.write(`\x1b[${state.cursor.row};${state.cursor.col}H`);
      return 0;
    },
    randomize: value => uxb.random.seed(value),
    rnd: () => uxb.random.next(),
    typeOf: value => uxb.lang.typeOf(value),
    sizeOf: name => uxb.lang.sizeOf(name),
    offsetOf: (...args) => uxb.lang.offsetOf(...args),
    pointerOf: (...args) => uxb.lang.pointerOf(...args),
    arrayNew: (...args) => uxb.data.arrayNew(...args),
    arrayResize: (...args) => uxb.data.arrayResize(...args),
    refAlias: (...args) => uxb.data.refAlias(...args),
    arrayRelease: (...args) => uxb.data.arrayRelease(...args),
    arrayLoad: (...args) => uxb.data.arrayLoad(...args),
    arrayStore: (...args) => uxb.data.arrayStore(...args),
    arrayFieldLoad: (...args) => uxb.data.arrayFieldLoad(...args),
    inlineFieldLoad: (...args) => uxb.data.inlineFieldLoad(...args),
    inlineFieldStore: (...args) => uxb.data.inlineFieldStore(...args),
    inlineFieldRef: (...args) => uxb.data.inlineFieldRef(...args),
    arrayFieldStore: (...args) => uxb.data.arrayFieldStore(...args),
    arrayLBound: (...args) => uxb.data.arrayLBound(...args),
    arrayUBound: (...args) => uxb.data.arrayUBound(...args),
    memoryRefArray: (...args) => uxb.data.memoryRefArray(...args),
    memoryLoad: (...args) => uxb.memory.load(...args),
    memoryStore: (...args) => uxb.memory.store(...args),
    memoryCopy: (...args) => uxb.memory.copy(...args),
    memoryFill: (...args) => uxb.memory.fill(...args),
    memoryReadSequence: (...args) => uxb.memory.readSequence(...args),
    memoryWriteSequence: (...args) => uxb.memory.writeSequence(...args),
    objectNew: (...args) => uxb.object.create(...args),
    objectNewInternal: (className, args = []) => uxb.object.createInternal(className, args),
    fieldLoad: (...args) => uxb.object.fieldLoad(...args),
    fieldStore: (...args) => uxb.object.fieldStore(...args),
    unionFieldLoad: (...args) => uxb.object.unionFieldLoad(...args),
    unionFieldStore: (...args) => uxb.object.unionFieldStore(...args),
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
    iterators: uxb.iterators,
  };

  Object.defineProperty(uxb, "compat", { value: compat, enumerable: false, configurable: false, writable: false });
  Object.defineProperty(globalObject, "uxb", { value: uxb, enumerable: true, configurable: true, writable: false });

  // Temporary migration bridge. New generated code must bind through globalThis.uxb.
  if (!globalObject.ux) globalObject.ux = compat;
})(globalThis);
