"""Check tensor copies, row-major addressing, BLAS strides and numeric limits."""
import ctypes as c
import math
from contextlib import ExitStack
from pathlib import Path
import re

P, I, D, L = c.c_void_p, c.c_int, c.c_double, c.c_longlong


def check_tensor(call):
    seen = set()

    def tensor(name, ret, types, *args):
        seen.add("uxtensor_" + name)
        return call("uxtensor", "uxtensor_" + name, ret, types, *args)

    def owned(name, types, *args):
        ptr = tensor(name, P, types, *args)
        if not ptr:
            raise ValueError(name)
        cleanup.callback(tensor, "free", None, [P], ptr)
        return ptr

    def expect(value, expected):
        if value != expected:
            raise ValueError(f"uxtensor expected {expected}, got {value}")

    def values(ptr):
        size = tensor("size", L, [P], ptr)
        return tensor("data_ptr", c.POINTER(D), [P], ptr)[:size]

    expect(tensor("version", I, []), 1)
    if tensor("backend", c.c_char_p, []) not in (b"fallback-c", b"openblas-cblas"):
        raise ValueError("tensor backend")
    limit = 2**63-1
    expect(tensor("create2d_f64", P, [L,L], limit, 2), None)
    expect(tensor("create1d_f64", P, [L], limit), None)
    with ExitStack() as cleanup:
        shape = (L*2)(2, 3)
        for dtype, width in [(1,8), (2,4), (3,8)]:
            obj = owned("create", [I,I,P], dtype, 2, shape)
            expect(tensor("dtype", I, [P], obj), dtype)
            expect(tensor("elem_size", L, [P], obj), width)
            expect(tensor("ndim", I, [P], obj), 2)
            expect(tensor("dim", L, [P,I], obj, 1), 3)
            expect(tensor("stride", L, [P,I], obj, 0), 3)
            expect(tensor("fill_f64", I, [P,D], obj, 2), int(dtype == 1))
        for rank in (2,3,4):
            obj = owned(f"create{rank}d_f64", [L]*rank, *([2]*rank))
            types = [P]+[L]*rank
            args = [obj]+[1]*rank
            expect(tensor(f"set{rank}d_f64", I, types+[D], *args, 9), 1)
            expect(tensor(f"get{rank}d_f64", D, types, *args), 9)
            expect(values(obj)[-1], 9)
            args[-1] = 2
            expect(tensor(f"set{rank}d_f64", I, types+[D], *args, 7), 0)
            expect(math.isnan(tensor(f"get{rank}d_f64", D, types, *args)), True)

        a = owned("create2d_f64", [L,L], 2, 3)
        for i in range(6):
            expect(tensor("set_flat_f64", I, [P,L,D], a, i, i+1), 1)
        expect(tensor("get_flat_f64", D, [P,L], a, 5), 6)
        expect(tensor("slice_axis0_copy", P, [P,L,L], a, limit, 1), None)
        expect(values(owned("slice_axis0_copy", [P,L,L], a, 1, 1)), [4,5,6])
        tr = owned("transpose2d_f64", [P], a)
        expect(values(tr), [1,4,2,5,3,6])
        expect(values(owned("matmul2d_f64", [P,P], a, tr)), [14,32,32,77])
        expect(tensor("add_f64", P, [P,P], a, tr), None)
        expect(tensor("reshape_copy", P, [P,I,P], a, 1, shape), None)
        cp = owned("reshape_copy", [P,I,P], a, 2, (L*2)(3,2))
        expect(tensor("zero", I, [P], cp), 1)
        expect(tensor("sum_f64", D, [P], a), 21)
        expect(tensor("mean_f64", D, [P], a), 3.5)
        expect(tensor("dot_f64", D, [P,P], a, a), 91)
        b = owned("clone", [P], a)
        expect(tensor("fill_f64", I, [P,D], b, 2), 1)
        for op, expected in [("add",3),("sub",-1),("mul",2),("div",0.5)]:
            expect(values(owned(op+"_f64", [P,P], a, b))[0], expected)
        expect(values(owned("scale_f64", [P,D], a, 2)), [2,4,6,8,10,12])
        v = owned("create1d_f64", [L], 3)
        tensor("fill_f64", I, [P,D], v, 1)
        expect(values(owned("matvec2d_f64", [P,P], a, v)), [6,15])
        for mag in (1e200, 1e-200):
            tensor("fill_f64", I, [P,D], v, mag)
            expect(math.isclose(tensor("norm2_f64", D, [P], v)/mag, math.sqrt(3)), True)

    x, y = (D*3)(1,2,3), (D*3)(4,5,6)
    expect(tensor("blas_ddot", D, [L,P,L,P,L], 3, x, -1, y, 1), 28)
    expect(math.isnan(tensor("blas_ddot", D, [L,P,L,P,L], 3, None, 1, y, 1)), True)
    expect(tensor("blas_daxpy", I, [L,D,P,L,P,L], 2, 2, x, 2, y, -2), 1)
    expect(list(y), [10,5,8])
    expect(tensor("blas_dscal", I, [L,D,P,L], 3, 2, x, 0), 0)
    expect(tensor("blas_dscal", I, [L,D,P,L], 3, 2, x, 1), 1)
    expect(list(x), [2,4,6])
    dest = (D*1)(math.nan)
    expect(tensor("blas_dgemm_rowmajor", I, [L,L,L,D,P,P,D,P], 1,1,3,1,x,y,0,dest), 1)
    expect(dest[0], 88)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxtensor/uxtensor.h"
    expect(seen, set(re.findall(r"(uxtensor_\w+)\(", header.read_text())))
    print("PASS uxtensor", len(seen))
