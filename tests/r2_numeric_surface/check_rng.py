"""Compare JS and WASM RNGs with independent integer reference vectors (S-163)."""
import argparse
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MASK = (1 << 64) - 1
DEFAULT = 0x5EED0000C0FFEE01
SEEDS = [DEFAULT, 123, 0, -7, 2**53, 2**53 + 1, -(2**63), 2**63 - 1]


def rotate(value, k):
    value &= MASK
    return ((value << k) | (value >> (64 - k))) & MASK


def split(seed, i):
    z = (seed + i * 0x9E3779B97F4A7C15) & MASK
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
    return z ^ (z >> 31)


def stream(seed, count=16):
    a, b, c, d = (split(seed, i) for i in range(1, 5))
    for _ in range(count):
        yield ((rotate(b * 5, 7) * 9) & MASK) >> 11
        a, b, c, d = a ^ d ^ b, b ^ c ^ a, c ^ a ^ ((b << 17) & MASK), rotate(d ^ b, 45)


def write_suite(out):
    (out / "expected").mkdir(parents=True)
    for i, seed in enumerate(SEEDS[4:]):
        source = f"RANDOMIZE {seed}\n" + "PRINT INT(RND() * 1000000)\n" * 3
        golden = "".join(f"{x * 1000000 >> 53}\n" for x in stream(seed, 3))
        (out / f"wide{i}.uxb").write_text(source, encoding="utf-8")
        (out / "expected" / f"wide{i}.txt").write_text(golden, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", type=Path, help="create a new six-engine fixture directory")
    args = parser.parse_args()
    if args.suite:
        write_suite(args.suite)
    expected = [list(stream(seed)) for seed in SEEDS]
    golden = [int(x) for x in (HERE / "expected/rng_sequence.txt").read_text().splitlines()]
    if golden != [x * 1000000 >> 53 for row in expected[:4] for x in row[:3]]:
        raise ValueError("Incorrect expected millionths in rng_sequence")
    for path in ("runtime/js/common/ux_runtime_core.js", "runtime/wasm/ux_value_runtime.js"):
        source = (ROOT / path).read_text(encoding="utf-8")
        start = source.index("function uxbCreateRng()")
        end = source.rindex("}", start, source.index("= uxbCreateRng();", start)) + 1
        script = source[start:end] + """
const rng = uxbCreateRng();
const values = JSON.parse(process.argv[1]).map((s, index) => {
    if (index) rng.seed(BigInt(s));
    if (rng.next(0) !== 0) throw Error('RND(0) after seed');
    return Array.from({length:16}, () => rng.next() * 2**53);
});
console.log(JSON.stringify(values));
"""
        raw = subprocess.check_output(["node", "-e", script, json.dumps(list(map(str, SEEDS)))])
        if json.loads(raw) != expected:
            raise ValueError(f"Random stream mismatch in {path}")
        print(f"PASS {path} 8 seeds x 16 draws")


if __name__ == "__main__":
    main()
