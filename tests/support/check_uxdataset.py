"""Exercise numeric CSV, preprocessing, deterministic splits and loader ownership."""
import ctypes as c
import math
import re
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

H, I, D, S, U = c.c_void_p, c.c_int, c.c_double, c.c_char_p, c.c_uint64


def check_dataset(call):
    seen = set()

    def fn(name, ret, types, *args):
        symbol = "uxdataset_" + name
        result = call("uxdataset", symbol, ret, types, *args)
        seen.add(symbol)
        return result

    def own(h, release="free"):
        if not h:
            raise ValueError("null dataset object")
        stack.callback(fn, release, None, [H], h)
        return h

    def check(actual, expected):
        if actual != expected:
            raise ValueError(f"{actual!r} != {expected!r}")

    def column(h, key, col=0):
        n = fn("row_count", I, [H], h)
        return [fn("get_"+key, D, [H, I, I], h, i, col) for i in range(n)]

    check(fn("version", I, []), 1)
    check(fn("backend", S, []), b"uxdataset.c/std-c")
    check(fn("create", H, [I]*3, 65536, 65536, 1), None)
    with TemporaryDirectory() as tmp, ExitStack() as stack:
        path = Path(tmp) / "data.csv"
        path.write_bytes(b"a,b,y\r\n# comment\n1,,10\n2;4;20\n3\t6\t30\n")
        ds = own(fn("load_csv", H, [S, I, I, I], bytes(path), 2, 1, 1))
        check(fn("input_dim", I, [H], ds), 2)
        check(fn("target_dim", I, [H], ds), 1)
        check(column(ds, "y"), [10, 20, 30])
        check(math.isnan(column(ds, "x", 1)[0]), True)
        fn("fill_missing_mean", None, [H], ds)
        check(column(ds, "x", 1), [5, 4, 6])
        check(fn("save_csv", I, [H, S], ds, bytes(path)), 1)
        check(path.read_text(), "1,5,10\n2,4,20\n3,6,30\n")
        if Path("/dev/full").is_char_device():
            check(fn("save_csv", I, [H, S], ds, b"/dev/full"), 0)
        path.write_bytes(b"\t2\t3\n4," + b" "*70000 + b"5,6\n")
        wide = own(fn("load_csv", H, [S, I, I, I], bytes(path), 2, 1, 0))
        check(column(wide, "y"), [3, 6])
        check(math.isnan(column(wide, "x")[0]), True)

        for kind, expected in [("standard", [-1, 0, 1]), ("minmax", [0, .5, 1])]:
            sc = own(fn("scaler_fit_"+kind, H, [H], ds), "scaler_free")
            fn("scaler_transform", None, [H, H], sc, ds)
            check(column(ds, "x"), expected)
            fn("scaler_inverse_transform", None, [H, H], sc, ds)
            check(column(ds, "x"), [1, 2, 3])
        copy = own(fn("clone", H, [H], ds))
        fn("shuffle", None, [H, U], copy, 91)
        train, test = [own(fn("split_"+part, H, [H, D, U], ds, .6, 91))
                       for part in ("train", "test")]
        check(fn("split_train", H, [H, D, U], ds, math.nan, 1), None)
        check(len(column(train, "x")), 2)
        for key in ("x", "y"):
            check(column(train, key)+column(test, key), column(copy, key))
        check(sorted(zip(column(copy, "x"), column(copy, "y"))), [(1, 10), (2, 20), (3, 30)])

        batch = own(fn("batch_create", H, [H, I, I, U], ds, 2, 0, 1), "batch_free")
        for count, value in [(2, 1), (1, 3)]:
            check(fn("batch_next", I, [H], batch), 1)
            check(fn("batch_rows", I, [H], batch), count)
            for key, first in [("x", value), ("y", value*10)]:
                check(fn("batch_get_"+key, D, [H, I, I], batch, 0, 0), first)
                check(fn("batch_"+key+"_ptr", c.POINTER(D), [H], batch)[0], first)
        check(fn("batch_next", I, [H], batch), 0)
        fn("batch_reset", None, [H], batch)
        check(fn("batch_rows", I, [H], batch), 0)
        with ExitStack() as owner:
            src = fn("create", H, [I]*3, 1, 1, 1)
            owner.callback(fn, "free", None, [H], src)
            for key, val in [("x", 7), ("y", 8)]:
                fn("set_"+key, None, [H, I, I, D], src, 0, 0, val)
                check(fn(key+"_ptr", c.POINTER(D), [H], src)[0], val)
            reader = own(fn("batch_create", H, [H, I, I, U], src, 2, 0, 1), "batch_free")
        check(fn("batch_next", I, [H], reader), 1)
        check(fn("batch_get_y", D, [H, I, I], reader, 0, 0), 8)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxdataset/uxdataset.h"
    declared = set(re.findall(r"\buxdataset_\w+(?=\s*\()", header.read_text()))
    check(seen, declared)
    print("PASS uxdataset", len(seen))
