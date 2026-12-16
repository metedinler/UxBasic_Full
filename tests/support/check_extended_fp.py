"""Pointer ABI and precision tests, including packed and in-place operands."""
import ctypes as c

P, S, I = c.c_void_p, c.c_char_p, c.c_int


def check_fp(call):
    def expect(got, expected):
        if got != expected:
            raise ValueError(f"F{width}: {got!r} != {expected!r}")

    for width, bits in [(80, 64), (128, 113)]:
        seen = set()

        def fp(name, ret, types, *args):
            seen.add(name)
            return call(f"uxb_fp{width}", f"uxb_f{width}_{name}", ret, types, *args)

        def value(text):
            holder = (c.c_ubyte * 18)(*([0xA5]*18))
            ptr = c.byref(holder, 1)
            fp("from_str", None, [S,P], text.encode(), ptr)
            return ptr

        def render(ptr):
            out = c.create_string_buffer(96)
            fp("to_str", None, [P,S,I], ptr, out, len(out))
            return out.value.decode()

        expect(fp("size", I, []), 16)
        expect(fp("storage_size", I, []), 16)
        a, b, out = value("7.5"), value("2.5"), value("-99")
        expect(fp("cmp", I, [P,P], b, a), -1)
        expect(fp("cmp", I, [P,P], a, b), 1)
        for name, expected in [("add","10"), ("sub","5"), ("mul","18.75"), ("div","3")]:
            fp(name, None, [P]*3, a, b, out)
            expect(render(out), expected)
        fp("copy", None, [P,P], a, out)
        expect(render(out), "7.5")
        if width == 80:
            fp("neg", None, [P,P], out, out)
            expect(render(out), "-7.5")
        fp("zero", None, [P], out)
        expect(bytes(out._obj), b"\xa5" + bytes(16) + b"\xa5")
        # One unit at this magnitude is lost if any step passes through F64.
        base = value(str(1 << (bits-1)))
        fp("add", None, [P]*3, base, value("1"), out)
        expect(fp("cmp", I, [P,P], out, value(render(out))), 0)
        fp("sub", None, [P]*3, out, base, out)
        expect(render(out), "1")
        tiny = c.create_string_buffer(b"xxxx")
        fp("to_str", None, [P,S,I], a, tiny, 2)
        expect(tiny.raw, b"7\0xx\0")
        print("PASS", f"F{width}", len(seen))
