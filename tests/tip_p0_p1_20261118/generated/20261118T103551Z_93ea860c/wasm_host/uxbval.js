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
