"""Generate extended grapheme transitions from the Unicode 17.0.0 UCD (UAX #29).

Pass a directory containing the four pinned files below. The first two come
from auxiliary/, emoji-data.txt from emoji/, and DerivedCoreProperties.txt
from the root of https://www.unicode.org/Public/17.0.0/ucd/.
"""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HASHES = {
    "GraphemeBreakProperty.txt": "d6b51d1d2ae5c33b451b7ed994b48f1f4dc62b2272a5831e7fd418514a6bae89",
    "GraphemeBreakTest.txt": "e2d134d2c52919bace503ebb6a551c1855fe1a1faec18478c78fff254a1793ec",
    "emoji-data.txt": "2cb2bb9455cda83e8481541ecf5b6dfda66a3bb89efa3fa7c5297eccf607b72b",
    "DerivedCoreProperties.txt": "24c7fed1195c482faaefd5c1e7eb821c5ee1fb6de07ecdbaa64b56a99da22c08",
}


def records(directory, filename):
    data = (directory / filename).read_bytes()
    if hashlib.sha256(data).hexdigest() != HASHES[filename]:
        raise ValueError(filename)
    for raw in data.decode().splitlines():
        line = raw.partition('#')[0].strip()
        if line:
            yield line


def properties(directory):
    # Combine the three properties into a small input alphabet.
    props = [('Other', '', False)] * 0x110000
    for filename in ('GraphemeBreakProperty.txt', 'DerivedCoreProperties.txt', 'emoji-data.txt'):
        for line in records(directory, filename):
            span, prop, *value = map(str.strip, line.split(';'))
            if filename != 'GraphemeBreakProperty.txt' and prop not in ('InCB', 'Extended_Pictographic'):
                continue
            ends = [int(x, 16) for x in span.split('..')]
            for cp in range(ends[0], ends[-1] + 1):
                g, indic, ep = props[cp]
                if prop == 'InCB':
                    indic = value[0]
                elif prop == 'Extended_Pictographic':
                    ep = True
                else:
                    g = prop
                props[cp] = (g, indic, ep)
    return props


def transition(state, symbol):
    prev, odd, emoji, chain = state
    cur, incb, pict = symbol
    if prev == 'CR' and cur == 'LF':                        # GB3
        boundary = False
    elif prev in ('start', 'Control', 'CR', 'LF') or cur in ('Control', 'CR', 'LF'):
        boundary = True                                    # GB1, GB4-5
    elif prev == 'L' and cur in ('L', 'V', 'LV', 'LVT'):
        boundary = False                                   # GB6
    elif prev in ('LV', 'V') and cur in ('V', 'T'):
        boundary = False                                   # GB7
    elif prev in ('LVT', 'T') and cur == 'T':
        boundary = False                                   # GB8
    elif cur in ('Extend', 'ZWJ', 'SpacingMark') or prev == 'Prepend':
        boundary = False                                   # GB9-9b
    elif chain == 2 and incb == 'Consonant':
        boundary = False                                   # GB9c
    elif emoji == 2 and pict:
        boundary = False                                   # GB11
    elif odd and cur == 'Regional_Indicator':
        boundary = False                                   # GB12-13
    else:
        boundary = True                                    # GB999
    odd = cur == 'Regional_Indicator' and not odd
    if pict:
        emoji = 1
    elif emoji == 1 and cur == 'ZWJ':
        emoji = 2
    elif cur != 'Extend' or emoji != 1:
        emoji = 0
    if incb == 'Consonant':
        chain = 1
    elif chain and incb == 'Linker':
        chain = 2
    elif incb != 'Extend':
        chain = 0
    return (cur, odd, emoji, chain), boundary


def tables(props):
    alphabet = sorted(set(props))
    assert len(alphabet) <= 32
    ranges = [cp * 32 + alphabet.index(sym) for cp, sym in enumerate(props)
              if not cp or sym != props[cp - 1]]
    states = [('start', False, 0, 0)]
    steps = []
    for state in states:  # include newly reachable states
        for sym in alphabet:
            target, boundary = transition(state, sym)
            if target not in states:
                states.append(target)
            steps.append(states.index(target) * 2 + boundary)
    assert max(steps) <= 255
    return alphabet, ranges, steps


def check(directory, props, alphabet, steps):
    count = 0
    for line in records(directory, 'GraphemeBreakTest.txt'):
        parts = line.split()
        state = 0
        for marker, cp in zip(parts[::2], parts[1::2]):
            step = steps[state * len(alphabet) + alphabet.index(props[int(cp, 16)])]
            if (step & 1) != (marker == '÷'):
                raise AssertionError(line)
            state = step >> 1
        count += 1
    print(count, 'Unicode grapheme test sequences passed')


def rows(numbers, joiner):
    return joiner.join(', '.join(map(str, numbers[i:i+16])) for i in range(0, len(numbers), 16))


def generate(directory):
    props = properties(directory)
    alphabet, ranges, steps = tables(props)
    check(directory, props, alphabet, steps)
    width = len(alphabet)
    comment = 'Generated by tools/unicode/grapheme.py, Unicode 17.0.0. See tools/unicode/LICENSE.'
    print(width, len(ranges), len(steps))
    fb = ["' " + comment, f'Const UXB_GCB_WIDTH = {width}']
    cpp = ['// ' + comment, f'static constexpr unsigned gcb_width = {width};']
    js = ['// ' + comment]
    for name, values, fbtype, ctype in [('Ranges', ranges, 'ULong', 'uint32_t'), ('Steps', steps, 'UByte', 'uint8_t')]:
        fb += [f'Static gcb{name}(0 To {len(values)-1}) As {fbtype} = {{ _',
               '    ' + rows(values, ', _\n    ') + ' }']
        cpp += [f'static constexpr {ctype} gcb{name}[] = {{', '    ' + rows(values, ',\n    '), '};']
        js += [f'const gcb{name} = [', '  ' + rows(values, ',\n  '), '];']
    (ROOT/'src/common/grapheme_data.bi').write_text('\n'.join(fb)+'\n')
    (ROOT/'native/uxb_runtime/grapheme_data.h').write_text('\n'.join(cpp)+'\n')
    js += ['''function uxbGraphemeCount(value) {
  let state = 0, count = 0;
  for (const ch of value) {
    const key = ch.codePointAt(0);
    let lo = 0, hi = gcbRanges.length;
    while (lo + 1 < hi) {
      const mid = (lo + hi) >>> 1;
      if (gcbRanges[mid] >>> 5 <= key) lo = mid; else hi = mid;
    }
    const step = gcbSteps[state * WIDTH + (gcbRanges[lo] & 31)];
    count += step & 1;
    state = step >>> 1;
  }
  return count;
}'''.replace('WIDTH', str(width)), '// End generated grapheme data']
    for location, anchor in [('js/common/ux_runtime_core.js', '  const CONTRACT_VERSION'),
                             ('wasm/ux_value_runtime.js', 'const advanceWasmCursor')]:
        path = ROOT/'runtime'/location
        text = path.read_text()
        end = text.index(anchor)
        start = text.find('// Generated by tools/unicode/grapheme.py')
        path.write_text(text[:start if start >= 0 else end] + '\n'.join(js) + '\n' + text[end:])


if __name__ == '__main__':
    generate(Path(sys.argv[1]))
