"""Check MPFR BALL enclosures against exact decimal rationals on Linux."""
import ctypes as c
from fractions import Fraction
from itertools import product
from operator import add, sub, mul, truediv
import sys

lib = c.CDLL(sys.argv[1])
ptr, string, integer = c.c_void_p, c.c_char_p, c.c_int
binary = lib.__uxb_rt_big_binop_text
binary.argtypes = [string, integer, string, string, integer]
binary.restype = ptr
free = c.CDLL(None).free
free.argtypes = [ptr]
free.restype = None


def evaluate(op, a, b, bits):
    address = binary(b"BALL", op, a.encode(), b.encode(), bits)
    if not address:
        return None
    try:
        return c.string_at(address).decode()
    finally:
        free(address)


def bounds(text):
    mid, radius = map(Fraction, text.split(" +/- "))
    assert radius >= 0
    return mid - radius, mid + radius


cases = ["0 +/- 0", "1 +/- 1", "-1 +/- 1", "0.5 +/- 2", "3 +/- 0.1",
         "-2.9 +/- 0.7", "1e-30 +/- 1e-32", "1e30 +/- 0.01", "0.1 +/- 0"]
count = 0
for bits, a, b, op in product((64, 128, 256), cases, cases, range(1, 5)):
    result = evaluate(op, a, b, bits)
    x, y = bounds(a), bounds(b)
    if op == 4 and y[0] <= 0 <= y[1]:
        assert result is None, (a, b, result)
    else:
        fn = (add, sub, mul, truediv)[op - 1]
        expected = [fn(i, j) for i, j in product(x, y)]
        lo, hi = bounds(result)
        assert lo <= min(expected) <= max(expected) <= hi, (bits, a, b, op, result)
        left, right = bounds(evaluate(1, result, "0", bits))
        assert left <= lo <= hi <= right
    count += 1
for invalid in ("1 +/- -1", "1 +/- ", "1 +/- nan", "nan", "inf", "1 +/- 2x"):
    assert evaluate(1, invalid, "0", 128) is None
print("PASS BALL", count, "interval operations and 6 malformed inputs")
