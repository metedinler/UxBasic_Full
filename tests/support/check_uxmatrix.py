"""uxmatrix ABI regression tests, including reconstruction of factorizations."""
import ctypes as c
import math
import re
from contextlib import ExitStack
from pathlib import Path

I, H, D = c.c_int, c.c_void_p, c.c_double


def close(actual, expected):
    for a, e in zip(actual, expected, strict=True):
        if not math.isclose(a, e, rel_tol=1e-8, abs_tol=1e-9):
            raise ValueError(f"{a} != {e}")


def check_matrix(call):
    seen = set()

    def fn(name, ret, types, *args):
        symbol = "uxmatrix_" + name
        result = call("uxmatrix", symbol, ret, types, *args)
        seen.add(symbol)
        return result

    def ok(name, types, *args):
        if fn(name, I, types, *args) != 1:
            raise ValueError(name)

    def own(h):
        if not h:
            raise ValueError("null matrix")
        stack.callback(fn, "free", None, [H], h)
        return h

    def matrix(rows, cols, *data):
        return own(fn("from_array", H, [I, I, H], rows, cols, (D*len(data))(*data)))

    def op(name, *handles):
        return own(fn(name, H, [H]*len(handles), *handles))

    def elements(h):
        n = fn("size", I, [H], h)
        buf = (D*n)()
        if fn("copy_to_array", I, [H, H, I], h, buf, n) != n:
            raise ValueError("copy_to_array")
        return list(buf)

    def factor(name, count, *handles):
        outputs = [H() for _ in range(count)]
        ok(name, [H]*(len(handles)+count), *handles, *(c.byref(x) for x in outputs))
        return [own(h.value) for h in outputs]

    with ExitStack() as stack:
        ok("runtime_version", [])
        if fn("create", H, [I, I], -1, 3):
            raise ValueError("negative dimensions")
        a = matrix(2, 2, 5, 2, 2, 2)
        b = own(fn("create", H, [I, I], 2, 2))
        ok("fill", [H, D], b, 4)
        close(elements(b), [4]*4)
        ok("zero", [H], b)
        close(elements(b), [0]*4)
        ok("eye", [H], b)
        close(elements(b), [1, 0, 0, 1])
        v = matrix(2, 1, 1, 2)
        close([fn(k, I, [H], v) for k in ("rows", "cols", "size")], [2, 1, 2])
        close(fn("data_ptr", c.POINTER(D), [H], v)[:2], [1, 2])
        if fn("set", I, [H, I, I, D], v, 2, 0, 0):
            raise ValueError("out-of-bounds set")
        if not math.isnan(fn("get", D, [H, I, I], v, -1, 0)):
            raise ValueError("out-of-bounds get")
        copy = op("clone", a)
        ok("set", [H, I, I, D], copy, 0, 1, 9)
        close(elements(a), [5, 2, 2, 2])
        close(elements(op("transpose", copy)), [5, 2, 9, 2])
        close([fn("copy_from_array", I, [H, H, I], copy, (D*2)(7, 8), 2)], [2])
        close(elements(copy), [7, 8, 2, 2])
        close(elements(op("add", a, b)), [6, 2, 2, 3])
        close(elements(op("sub", a, b)), [4, 2, 2, 1])
        close(elements(own(fn("scale", H, [H, D], a, .5))), [2.5, 1, 1, 1])
        close(elements(op("matvec", a, v)), [9, 6])
        if fn("mul", H, [H, H], v, a):
            raise ValueError("invalid product dimensions")
        close([fn("dot", D, [H, H], v, v)], [5])
        for name, val in [("norm_l1", 11), ("norm_l2", math.sqrt(37)),
                          ("norm_fro", math.sqrt(37)), ("trace", 7), ("det", 6), ("cond2", 6)]:
            close([fn(name, D, [H], a)], [val])
        close([fn("rank_svd", I, [H, D], a, 1e-8)], [2])
        for name, args, expected in [
            ("solve", (a, v), [-1/3, 4/3]),
            ("inverse", (a,), [1/3, -1/3, -1/3, 5/6]),
            ("cholesky", (a,), [math.sqrt(5), 0, 2/math.sqrt(5), math.sqrt(1.2)]),
        ]:
            close(elements(factor(name, 1, *args)[0]), expected)
            close(elements(op(name+"_new", *args)), expected)
        q, r = factor("qr", 2, a)
        close(elements(op("mul", q, r)), elements(a))
        close(elements(op("mul", op("transpose", q), q)), elements(b))
        u, s, vt = factor("svd", 3, a)
        w, vec = factor("eigen_symmetric", 2, a)
        for left, values, right in [(u, s, vt), (vec, w, op("transpose", vec))]:
            p, t = elements(values)
            close(sorted([p, t]), [1, 6])
            diagonal = matrix(2, 2, p, 0, 0, t)
            close(elements(op("mul", op("mul", left, diagonal), right)), elements(a))
        ok("print", [H], matrix(1, 1, 42))

    x, y = (D*3)(1, 2, 3), (D*3)(4, 5, 6)
    close([fn("blas_ddot", D, [I, H, I, H, I], 3, x, -1, y, 1)], [28])
    ok("blas_daxpy", [I, D, H, I, H, I], 3, 2, x, 1, y, -1)
    close(y, [10, 9, 8])
    sig = [I, I, I, D, H, H, D, H]
    dst = (D*2)(math.nan, math.nan)
    ok("blas_dgemm_rowmajor", sig, 1, 2, 3, 1, x, (D*6)(1, 2, 3, 4, 5, 6), 0, dst)
    close(dst, [22, 28])
    ok("blas_dgemm_rowmajor", sig, 1, 2, 0, 1, None, None, 2, dst)
    close(dst, [44, 56])
    if fn("blas_dgemm_rowmajor", I, sig, -1, 2, 3, 1, x, y, 0, dst):
        raise ValueError("negative dimensions")
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxmatrix/uxmatrix.h"
    names = set(re.findall(r"\buxmatrix_\w+(?=\s*\()", header.read_text()))
    if seen != names:
        raise ValueError(names ^ seen)
    print("PASS uxmatrix", len(seen))
