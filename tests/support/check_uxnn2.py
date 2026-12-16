"""Check uxnn2 gradients, parameter storage and model I/O."""
import ctypes as c
from contextlib import ExitStack
from pathlib import Path
import re
import struct
from tempfile import TemporaryDirectory

P, I, D, S = c.c_void_p, c.c_int, c.c_double, c.c_char_p


def check_nn2(call):
    seen = set()

    def nn(name, ret, types, *args):
        seen.add("uxnn2_" + name)
        return call("uxnn2", "uxnn2_" + name, ret, types, *args)

    def expect(value, expected):
        if value != expected:
            raise ValueError(f"uxnn2 expected {expected}, got {value}")

    expect(nn("version", I, []), 2)
    expect(nn("backend", S, []), b"uxnn2 pure-c training core")
    nn("seed", None, [c.c_uint64], 42)
    x = (D * 2)(1, 1)
    y = (D * 4)(0, 1, 0, 1)
    out = (D * 2)()
    with ExitStack() as cleanup, TemporaryDirectory() as tmp:
        path = Path(tmp) / "model"
        for hidden in (False, True):
            net = nn("network_create", P, [I], 1)
            cleanup.callback(nn, "network_free", None, [P], net)
            expect(nn("network_add_dense", I, [P, I, I], net, 2, 5), 0)
            if hidden:
                expect(nn("network_add_dense", I, [P, I, I], net, 2, 0), 1)
            expect(nn("network_layer_count", I, [P], net), 1 + hidden)
            expect(nn("network_input_dim", I, [P], net), 1)
            expect(nn("network_output_dim", I, [P], net), 2)
            nn("network_init", None, [P, I, D], net, 0, 0)
            if hidden:  # identity projection gives the same initial gradient
                for j in range(2):
                    nn("set_weight", None, [P, I, I, I, D], net, 1, j, j, 1)
                    nn("set_bias", None, [P, I, I, D], net, 1, j, 0)
            nn("set_optimizer", None, [P, I, D], net, 0, 0.5)
            nn("set_optimizer_params", None, [P]+[D]*4, net, 0.9, 0.999, 1e-8, 0)
            nn("forward_ptr", None, [P]*3, net, x, out)
            expect(list(out), [0.5, 0.5])
            expect(nn("loss_mse_ptr", D, [P]*3, net, x, y), 0.25)
            expect(nn("train_sample_mse_ptr", D, [P]*3, net, x, y), 0.25)
            expect(nn("save", I, [P, S], net, bytes(path)), 1)
            if Path("/dev/full").is_char_device():
                expect(nn("save", I, [P, S], net, b"/dev/full"), 0)
            restored = nn("load", P, [S], bytes(path))
            cleanup.callback(nn, "network_free", None, [P], restored)
            expect(nn("predict_argmax_ptr", I, [P, P], restored, x), 1)
            for j, value in enumerate((-0.125, 0.125)):
                expect(nn("get_weight", D, [P, I, I, I], restored, 0, j, 0), value)
                expect(nn("get_bias", D, [P, I, I], restored, 0, j), value)
            loss = nn("train_array_mse_ptr", D, [P]*3+[I]*3, net, x, y, 2, 1, 1)
            if not 0 <= loss < 0.25:
                raise ValueError(f"unexpected loss {loss}")

        data = path.read_bytes()
        for length in range(len(data)):
            path.write_bytes(data[:length])
            expect(nn("load", P, [S], bytes(path)), None)
        for offset, value in [(8, -1), (12, 2), (16, 2147483647), (20, 6)]:
            path.write_bytes(data[:offset] + struct.pack("=i", value) + data[offset+4:])
            expect(nn("load", P, [S], bytes(path)), None)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxnn2/uxnn2.h"
    expect(seen, set(re.findall(r"(uxnn2_\w+)\(", header.read_text())))
    print("PASS uxnn2", len(seen))
