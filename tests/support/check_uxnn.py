"""Check public uxnn functions and exact one-step SGD updates."""
import ctypes as c
from contextlib import ExitStack
from pathlib import Path
import re

P, I, D = c.c_void_p, c.c_int, c.c_double


def check_nn(call):
    seen = set()

    def nn(name, ret, types, *args):
        seen.add("uxnn_" + name)
        return call("uxnn", "uxnn_" + name, ret, types, *args)

    def expect(value, expected):
        if value != expected:
            raise ValueError(f"uxnn expected {expected}, got {value}")

    expect(nn("version", I, []), 1)
    if nn("backend", c.c_char_p, []) not in (b"uxnn-c-fallback", b"uxnn-openblas"):
        raise ValueError("uxnn backend")
    nn("seed", None, [c.c_uint64], 42)
    x = (D * 1)(1)
    y = (D * 2)(0, 1)
    out = (D * 2)()
    with ExitStack() as cleanup:
        neuron = nn("neuron_create", P, [I, I], 1, 0)
        cleanup.callback(nn, "neuron_free", None, [P], neuron)
        nn("neuron_set_weight", None, [P, I, D], neuron, 0, 3)
        nn("neuron_set_bias", None, [P, D], neuron, -1)
        expect(nn("neuron_get_weight", D, [P, I], neuron, 0), 3)
        expect(nn("neuron_get_bias", D, [P], neuron), -1)
        expect(nn("neuron_forward_ptr", D, [P, P], neuron, x), 2)

    for separate in (False, True):
        with ExitStack() as cleanup:
            net = nn("network_create", P, [])
            cleanup.callback(nn, "network_free", None, [P], net)
            dense = nn("layer_dense_create", P, [I]*3, 1, 2, 0 if separate else 5)
            expect(nn("network_add_layer", I, [P, P], net, dense), 1)
            expect(nn("layer_input_dim", I, [P], dense), 1)
            expect(nn("layer_output_dim", I, [P], dense), 2)
            if separate:
                act = nn("layer_activation_create", P, [I, I], 2, 5)
                expect(nn("network_add_layer", I, [P, P], net, act), 1)
                expect(nn("network_add_layer", I, [P, P], net, act), 0)
                nn("layer_free", None, [P], act)  # owned by network
            expect(nn("network_layer_count", I, [P], net), 1 + separate)
            expect(nn("network_input_dim", I, [P], net), 1)
            expect(nn("network_output_dim", I, [P], net), 2)
            nn("layer_set_weight", None, [P, I, I, D], dense, 1, 0, 2)
            nn("layer_set_bias", None, [P, I, D], dense, 0, 2)
            nn("layer_forward_ptr", None, [P]*3, dense, x, out)
            expect(list(out), [2 if separate else 0.5]*2)
            nn("layer_init", None, [P, I, D], dense, 0, 0)
            nn("network_forward_ptr", None, [P]*3, net, x, out)
            expect(list(out), [0.5, 0.5])
            types = [P]*3 + [I]*3
            args = (net, x, y, 1, 1, 2)
            expect(nn("network_mse_ptr", D, types, *args), 0.25)
            expect(nn("network_mse_ptr", D, types, net, x, y, 1, 1, 1), 0)
            loss = nn("network_train_mse_sgd_ptr", D, types+[I, D], *args, 1, 0.5)
            if not 0 < loss < 0.25:
                raise ValueError(f"unexpected loss {loss}")
            # Equal logits give dL/dz = (+1/4, -1/4) for target (0,1).
            for j, value in enumerate((-0.125, 0.125)):
                expect(nn("layer_get_weight", D, [P, I, I], dense, j, 0), value)
                expect(nn("layer_get_bias", D, [P, I], dense, j), value)
            expect(nn("network_predict_argmax_ptr", I, [P, P], net, x), 1)

    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxnn/uxnn.h"
    expect(seen, set(re.findall(r"(uxnn_\w+)\(", header.read_text())))
    print("PASS uxnn", len(seen))
