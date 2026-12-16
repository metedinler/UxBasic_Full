"""Verify dataset integrity, mini-batch updates and UXN3 persistence."""
import ctypes as c
from contextlib import ExitStack
from pathlib import Path
import re
from tempfile import TemporaryDirectory

P, I, D, S, U = c.c_void_p, c.c_int, c.c_double, c.c_char_p, c.c_uint


def check_nn3(call):
    seen = set()

    def nn(name, ret, types, *args):
        name = "uxnn3_" + name
        seen.add(name)
        return call("uxnn3", name, ret, types, *args)

    def expect(value, expected):
        if value != expected:
            raise ValueError(f"uxnn3 expected {expected}, got {value}")

    def own(kind, name, types, *args):
        ptr = nn(kind + "_" + name, P, types, *args)
        if not ptr:
            raise ValueError(name)
        cleanup.callback(nn, kind + "_free", None, [P], ptr)
        return ptr

    def rows(ds):
        return nn("dataset_rows", I, [P], ds)

    def xy(ds, r):
        return tuple(nn("dataset_" + k + "_get", D, [P,I,I], ds, r, 0) for k in "xy")

    def model(n):
        net = own("model", "create", [I], 1)
        expect(nn("model_add_dense", I, [P,I,I], net, n, 0), 1)
        expect(nn("model_init", I, [P,U,D], net, 42, 0.1), 1)
        expect(nn("model_set_optimizer", I, [P,I,D,D], net, 1, 0.25, 0), 1)
        return net

    def train(net, ds, batch):
        return nn("model_train_dataset", D, [P,P,I,I,I,U], net, ds, 1, batch, 0, 42)

    with TemporaryDirectory() as tmp, ExitStack() as cleanup:
        path = Path(tmp) / "data"
        expect(nn("version", I, []), 3)
        expect(nn("dataset_create", P, [I]*3, -1, 1, 1), None)
        expect(nn("last_error", S, []), b"invalid dataset dimensions")
        ds = own("dataset", "create", [I]*3, 3, 1, 1)
        for k in ("input", "output"):
            expect(nn("dataset_"+k+"_dim", I, [P], ds), 1)
        for r in range(3):
            for k, v in zip("xy", (r, 10+r)):
                expect(nn("dataset_"+k+"_set", I, [P,I,I,D], ds, r, 0, v), 1)
        expect(nn("dataset_save_csv", I, [P,S,I], ds, bytes(path), 1), 1)
        cp = own("dataset", "load_csv", [S,I,I,I], bytes(path), 1, 1, 1)
        expect(nn("dataset_shuffle", I, [P,U], cp, 14), 1)
        parts = [own("dataset", "split_"+p, [P,D,U], cp, 0.6, 42) for p in ("train", "test")]
        expect(list(map(rows, parts)), [2, 1])
        expect(sorted(xy(p,r) for p in parts for r in range(rows(p))), [(0,10),(1,11),(2,12)])
        expect(nn("dataset_standardize_fit_transform", I, [P], ds), 1)
        expect(xy(ds,0), (-1,10))
        expect(nn("dataset_minmax_fit_transform", I, [P,D,D], ds, 0, 1), 1)
        expect(xy(ds,1), (0.5,11))
        for data in (b"1,,2", b"1,text", b"1", b"1,2,3"):
            path.write_bytes(data)
            expect(nn("dataset_load_csv", P, [S,I,I,I], bytes(path), 1, 1, 0), None)
        path.write_bytes(b" "*9000 + b"1,2")
        expect(xy(own("dataset", "load_csv", [S,I,I,I], bytes(path), 1, 1, 0),0), (1,2))

        samples = own("dataset", "create", [I]*3, 3, 1, 1)
        xp, yp = [nn("dataset_"+k+"_ptr", c.POINTER(D), [P], samples) for k in "xy"]
        for i in range(3):
            yp[i] = 1
        net = model(1)
        expect(nn("model_layer_count", I, [P], net), 1)
        expect(nn("model_output_dim", I, [P], net), 1)
        expect(train(net, samples, 0), -1)
        # Two identical targets, then a final single sample. Bias 0 -> .5 -> .75.
        expect(train(net, samples, 2), 0.75)
        expect(nn("model_eval_mse", D, [P,P], net, samples), 0.0625)
        expect(nn("model_eval_binary_accuracy", D, [P,P,D], net, samples, 0.5), 1)
        expect(nn("model_save", I, [P,S], net, bytes(path)), 1)
        restored = own("model", "load", [S], bytes(path))
        buf = (D*1)()
        expect(nn("model_forward1", D, [P,P,P], restored, xp, buf), 0.75)
        expect(nn("model_predict_dataset", D, [P,P,I,P], restored, samples, 1, buf), 0.75)
        expect(buf[0], 0.75)
        expect(nn("model_predict_argmax", I, [P,P,I], restored, samples, 3), -1)
        data = path.read_bytes()
        for size in range(len(data)):
            path.write_bytes(data[:size])
            expect(nn("model_load", P, [S], bytes(path)), None)
        wide = model(12)
        expect(train(wide, samples, 1), -1)
        multi = own("dataset", "create", [I]*3, 1, 1, 12)
        expect(nn("model_eval_binary_accuracy", D, [P,P,D], wide, multi, 0.5), 1)
        empty = own("dataset", "create", [I]*3, 0, 1, 1)
        expect(nn("model_eval_mse", D, [P,P], net, empty), -1)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxnn3/uxnn3.h"
    expect(seen, set(re.findall(r"(uxnn3_\w+)\(", header.read_text())))
    print("PASS uxnn3", len(seen))
