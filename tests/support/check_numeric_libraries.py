"""Compare uxaimath C ABI results with independent small numerical examples."""
import ctypes as c
import math as m
import re
from pathlib import Path

D, N, P = c.c_double, c.c_int64, c.POINTER(c.c_double)


def vec(*values):
    return (D * len(values))(*values)


def near(actual, expected, name):
    for a, b in zip(actual, expected, strict=True):
        if not m.isclose(a, b, rel_tol=1e-10, abs_tol=1e-12):
            raise ValueError(f"{name}: {a} != {b}")


def check_uxaimath(call):
    seen = set()

    def invoke(name, result, types, *args):
        symbol = "uxaimath_" + name
        value = call("uxaimath", symbol, result, types, *args)
        seen.add(symbol)
        return value

    near([invoke("version", c.c_int, [])], [1], "version")
    backend = invoke("backend", c.c_char_p, [])
    if backend not in (b"uxaimath:fallback_c", b"uxaimath:openblas_cblas"):
        raise ValueError(backend)

    for name, args, expected in [
        ("relu", [], [0, 0, 1]),
        ("leaky_relu", [.2], [-.2, 0, 1]),
        ("elu", [.2], [.2 * m.expm1(-1), 0, 1]),
        ("sigmoid", [], [1/(1+m.e), .5, m.e/(1+m.e)]),
        ("swish", [], [-1/(1+m.e), 0, m.e/(1+m.e)]),
        ("gelu", [], [-.15880800939172324, 0, .8411919906082768]),
        ("tanh", [], [-m.tanh(1), 0, m.tanh(1)]),
    ]:
        x = vec(-1, 0, 1)
        extra = [D] * len(args)
        if name != "tanh":
            near([invoke(name, D, [D, *extra], v, *args) for v in x], expected, name)
        invoke(name + "_inplace_f64", None, [P, N, *extra], x, len(x), *args)
        near(x, expected, name + " inplace")
    near([invoke("softplus", D, [D], 0)], [m.log(2)], "softplus")
    x, y = vec(1000, 1000), vec(0, 0)
    invoke("softmax_f64", None, [P, P, N], x, y, 2)
    near(y, [.5, .5], "softmax")
    invoke("softmax_inplace_f64", None, [P, N], x, 2)
    near(x, y, "softmax inplace")

    target, pred = vec(0, 1), vec(.25, .75)
    for name, expected in [("mse", .0625), ("mae", .25), ("bce", -m.log(.75)), ("cce", -m.log(.75))]:
        near([invoke(name+"_f64", D, [P, P, N], target, pred, 2)], [expected], name)
    near([invoke("huber_f64", D, [P, P, N, D], target, pred, 2, .1)], [.02], "huber")
    for name, expected in [("mse", .25), ("bce", 2/3)]:
        invoke(name+"_grad_f64", None, [P, P, P, N], target, pred, y, 2)
        near(y, [expected, -expected], name+" grad")
    near([invoke("binary_accuracy_f64", D, [P, P, N, D], target, pred, 2, .8)], [.5], "accuracy")
    near([invoke("argmax_f64", N, [P, N], pred, n) for n in (2, 0)], [1, -1], "argmax")
    if not m.isnan(invoke("mse_f64", D, [P, P, N], target, pred, 0)):
        raise ValueError("empty mse")

    for name, value in [("one", 1), ("zero", 0)]:
        invoke("fill_"+name+"_f64", None, [P, N], x, 2)
        near(x, [value]*2, name)
    for name, types, args, bounds in [
        ("fill_uniform", [D, D], [3, 4], (3, 4)),
        ("fill_normal", [D, D], [3, 1], (-m.inf, m.inf)),
        ("xavier_uniform", [N, N], [2, 4], (-1, 1)),
        ("he_uniform", [N], [6], (-1, 1)),
    ]:
        samples = []
        for _ in range(2):
            invoke("seed", None, [c.c_uint64], 123)
            buf = (D * 128)()
            invoke(name+"_f64", None, [P, N, *types], buf, len(buf), *args)
            if not all(m.isfinite(v) and bounds[0] <= v <= bounds[1] for v in buf):
                raise ValueError(name+" bounds")
            samples.append(list(buf))
        if samples[0] != samples[1] or len(set(samples[0])) < 2:
            raise ValueError(name+" seed")

    x = vec(3, 4)
    invoke("clip_norm_f64", None, [P, N, D], x, 2, 2.5)
    near(x, [1.5, 2], "clip norm")
    invoke("clip_value_f64", None, [P, N, D, D], x, 2, 1.6, 1.8)
    near(x, [1.6, 1.8], "clip value")
    grad, velocity = vec(2, -2), vec(1, -1)
    invoke("sgd_update_f64", None, [P, P, N, D], x, grad, 2, .1)
    near(x, [1.4, 2], "sgd")
    invoke("momentum_update_f64", None, [P, P, P, N, D, D], x, grad, velocity, 2, .1, .5)
    near(velocity, [.3, -.3], "velocity")
    near(x, [1.7, 1.7], "momentum")
    weights, inputs = vec(1, 2, 3, 4), vec(2, 1, 1, 0)
    invoke("dense_forward_f64", None, [P]*4+[N]*2, inputs, weights, None, y, 2, 2)
    near(y, [4, 10], "dense")
    batch = vec(0, 0, 0, 0)
    invoke("dense_batch_forward_f64", None, [P]*4+[N]*3, inputs, weights, vec(1, -1), batch, 2, 2, 2)
    near(batch, [5, 9, 2, 2], "dense batch")

    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxaimath/uxaimath.h"
    declared = set(re.findall(r"\buxaimath_\w+(?=\s*\()", header.read_text()))
    if declared != seen:
        raise ValueError(f"uxaimath coverage mismatch: {declared ^ seen}")
    print(f"PASS uxaimath {len(seen)}/{len(declared)} {backend.decode()}")


def check_uxstats(call):
    seen = set()
    integer, handle = c.c_int32, c.c_void_p

    def invoke(name, result, types, *args):
        symbol = "uxstats_" + name
        value = call("uxstats", symbol, result, types, *args)
        seen.add(symbol)
        return value

    near([invoke("version", integer, [])], [1], "stats version")
    x, y = vec(3, 1, 4, 2), vec(-1, 3, -3, 1)  # y = 5 - 2x
    handles = []
    try:
        for values in (x, y):
            h = invoke("vec_create", handle, [integer], 1)
            if not h:
                raise RuntimeError("vec_create")
            handles.append(h)
            for v in values:
                near([invoke("vec_push", integer, [handle, D], h, v)], [1], "push")
            near([invoke("vec_count", integer, [handle], h)], [4], "count")
            if invoke("vec_capacity", integer, [handle], h) < 4:
                raise ValueError("capacity")
        hx, hy = handles
        for name, expected in [
            ("sum", 10), ("mean", 2.5), ("min", 1), ("max", 4), ("median", 2.5),
            ("variance_pop", 1.25), ("variance_samp", 5/3),
            ("stddev_pop", m.sqrt(1.25)), ("stddev_samp", m.sqrt(5/3)),
        ]:
            near([invoke(name+"_f64", D, [P, integer], x, 4),
                  invoke("vec_"+name, D, [handle], hx)], [expected]*2, name)
        for name, expected in [
            ("covariance_samp", -10/3), ("correlation", -1),
            ("regression_slope", -2), ("regression_intercept", 5), ("regression_r2", 1),
        ]:
            near([invoke(name+"_f64", D, [P, P, integer], x, y, 4),
                  invoke("vec_"+name, D, [handle, handle], hx, hy)], [expected]*2, name)
        near([invoke("vec_range", D, [handle], hx)], [3], "range")
        for p, expected in [(0, 1), (25, 1.75), (100, 4)]:
            near([invoke("percentile_f64", D, [P, integer, D], x, 4, p),
                  invoke("vec_percentile", D, [handle, D], hx, p)], [expected]*2, "percentile")
        near([invoke("vec_set", integer, [handle, integer, D], hx, i, 8)
              for i in (-1, 4, 0)], [0, 0, 1], "set")
        near([invoke("vec_get", D, [handle, integer], hx, 0)], [8], "get")
        invoke("vec_clear", None, [handle], hx)
        near([invoke("vec_count", integer, [handle], hx)], [0], "clear")
    finally:
        for h in handles:
            invoke("vec_free", None, [handle], h)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxstats/uxstats.h"
    declared = set(re.findall(r"\buxstats_\w+(?=\s*\()", header.read_text()))
    if declared != seen:
        raise ValueError(f"uxstats coverage mismatch: {declared ^ seen}")
    print(f"PASS uxstats {len(seen)}/{len(declared)}")


if __name__ == "__main__":
    import sys
    root = Path(sys.argv[1])
    libs = {}

    def direct(lib, symbol, result, types, *args):
        if lib not in libs:
            libs[lib] = c.CDLL(str((root / f"lib{lib}.so").resolve()))
        fn = getattr(libs[lib], symbol)
        fn.restype, fn.argtypes = result, types
        return fn(*args)

    check_uxaimath(direct)
    check_uxstats(direct)
    from check_math_buffers import check_math
    check_math(direct)
    from check_uxstats2 import check_uxstats2
    check_uxstats2(direct)
    from check_uxmatrix import check_matrix
    check_matrix(direct)
    from check_uxgraph import check_graph
    check_graph(direct)
    from check_uxdataset import check_dataset
    check_dataset(direct)
    from check_uxnn import check_nn
    check_nn(direct)
    from check_uxnn2 import check_nn2
    check_nn2(direct)
    from check_uxnn3 import check_nn3
    check_nn3(direct)
    from check_uxtensor import check_tensor
    check_tensor(direct)
    from check_extended_fp import check_fp
    check_fp(direct)
