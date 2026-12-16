"""Native uxmath and uxmathcore numerical and lifetime checks."""
import ctypes as c
import math
import re
from contextlib import ExitStack
from pathlib import Path

I, D, H, L, U = c.c_int, c.c_double, c.c_void_p, c.c_int64, c.c_uint64


def equal(actual, expected):
    if actual != expected:
        raise ValueError(f"{actual!r} != {expected!r}")


def close(actual, expected):
    for x, y in zip(actual, expected, strict=True):
        if not math.isclose(x, y, abs_tol=1e-8, rel_tol=1e-8):
            raise ValueError(f"{x} != {y}")


def check_math(call):
    for lib in ("uxmath", "uxmathcore"):
        seen = set()
        with ExitStack() as stack:
            def invoke(name, result, types, *args):
                symbol = "uxmath_" + name
                value = call(lib, symbol, result, types, *args)
                seen.add(symbol)
                return value

            def create(kind, *args):
                h = invoke(kind+"_create", H, [I]*len(args), *args)
                if not h:
                    raise ValueError(kind)
                stack.callback(invoke, kind+"_free", None, [H], h)
                return h

            equal(invoke("version", I, []), 1001 if lib == "uxmath" else 1100)
            v = create("vec", 1)
            for x in (-2, 5, 1):
                equal(invoke("vec_push", I, [H, D], v, x), 1)
            equal(invoke("vec_set", I, [H, I, D], v, 1, 0), 1)
            equal(invoke("vec_count", I, [H], v), 3)
            equal(invoke("vec_get", D, [H, I], v, 2), 1)
            equal(invoke("vec_data_ptr", c.POINTER(D), [H], v)[:3], [-2, 0, 1])
            if lib == "uxmath":
                check_polynomial(invoke, create, v)
            else:
                check_buffers(call, seen, stack)
            equal(invoke("vec_clear", I, [H], v), 1)
            equal(invoke("vec_count", I, [H], v), 0)
        header = Path(__file__).resolve().parents[2] / "runtime_ext" / lib / (lib+".h")
        equal(set(re.findall(r"\buxmath(?:core)?_\w+(?=\s*\()", header.read_text())), seen)
        print("PASS", lib, len(seen))


def check_polynomial(fn, create, v):
    # p(x) = x² - 2
    out = create("vec", 1)
    for name, sig, args, expected in [
        ("poly_eval", [D], [3], 7), ("poly_derivative_eval", [D], [3], 6),
        ("poly_integral_eval", [D,D], [0,3], 3),
        ("poly_bisection", [D,D,I,D], [0,2,100,1e-12], math.sqrt(2)),
        ("poly_newton", [D,I,D], [1,100,1e-12], math.sqrt(2)),
        ("numeric_derivative_poly", [D,D], [3,1e-5], 6),
        ("integrate_poly_simpson", [D,D,I], [0,3,10], 3),
    ]:
        close([fn(name, D, [H]+sig, v, *args)], [expected])

    def vector(expected):
        equal(fn("vec_count", I, [H], out), len(expected))
        close(fn("vec_data_ptr", c.POINTER(D), [H], out)[:len(expected)], expected)

    equal(fn("poly_derivative_coeff", I, [H,H], v, out), 1)
    vector([0, 2])
    equal(fn("poly_integral_coeff", I, [H,H,D], v, out, 4), 1)
    vector([4, -2, 0, 1/3])
    equal(fn("vec_softmax", I, [H,H], v, out), 1)
    e = [math.exp(x) for x in (-2,0,1)]
    vector([x/sum(e) for x in e])
    for name, x, y in [("sigmoid",0,.5), ("dsigmoid_from_output",.5,.25),
                       ("relu",-2,0), ("drelu",1,1), ("tanh_act",1,math.tanh(1)),
                       ("dtanh_from_output",.5,.75)]:
        close([fn(name,D,[D],x)], [y])
    for mode, steps, expected in [("euler",1,1.5), ("rk4",100,2/(1+math.exp(-1)))]:
        close([fn("ode_"+mode+"_logistic", D, [D]*5+[I], 1,1,2,0,1,steps)], [expected])

    a, b, result = [create("mat", 2, 2) for _ in range(3)]
    for axis in ("rows","cols"):
        equal(fn("mat_"+axis,I,[H],a), 2)
    for i, x in enumerate([-1,2,3,4]):
        equal(fn("mat_set", I, [H,I,I,D], a, i//2, i%2, x), 1)
    equal(fn("mat_fill", I, [H,D], b, 2), 1)

    def data():
        return [fn("mat_get",D,[H,I,I],result,i//2,i%2) for i in range(4)]

    for op, expected in [("add",[1,4,5,6]), ("sub",[-3,0,1,2]), ("mul",[2,2,14,14])]:
        equal(fn("mat_"+op,I,[H]*3,a,b,result),1)
        close(data(),expected)
    for op, expected in [("transpose",[-1,3,2,4]), ("apply_relu",[0,2,3,4]),
                         ("apply_sigmoid",[1/(1+math.exp(-x)) for x in (-1,2,3,4)])]:
        equal(fn("mat_"+op,I,[H,H],a,result),1)
        close(data(),expected)
    equal(fn("mat_random_uniform",I,[H,D,D,c.c_uint],result,2,3,17),1)
    if not all(2 <= x <= 3 for x in data()):
        raise ValueError(data())
    equal(fn("vec_clear",I,[H],v),1)
    for x in (1,2):
        equal(fn("vec_push",I,[H,D],v,x),1)
    equal(fn("mat_vec_mul",I,[H]*3,a,v,out),1)
    vector([3,11])


def check_buffers(call, seen, stack):
    def fn(name, ret, sig, *args):
        sym = "uxmathcore_" + name
        value = call("uxmathcore", sym, ret, sig, *args)
        seen.add(sym)
        return value

    def ok(name, sig, *args):
        equal(fn(name, I, sig, *args), 1)

    def own(h):
        if not h:
            raise ValueError("missing buffer")
        stack.callback(fn, "buffer_free", None, [H], h)
        return h

    def create(kind, size):
        return own(fn("buffer_create", H, [I,I], kind, size))

    equal(fn("version",I,[]),1100)
    for kind, suffix, typ, value in [(7,"i64",L,-(2**53+1)), (8,"u64",U,2**64-1),
                                     (10,"f64",D,1.25), (2,"byte",c.c_ubyte,201)]:
        h = create(kind,2)
        equal(fn("type_size",I,[I],kind), c.sizeof(typ))
        equal(fn("type_name",c.c_char_p,[I],kind), b"U8" if kind==2 else suffix.upper().encode())
        equal(fn("buffer_type",I,[H],h),kind)
        equal(fn("buffer_elem_size",I,[H],h),c.sizeof(typ))
        if suffix != "byte":
            ok("buffer_fill_"+suffix,[H,typ],h,value)
        ok("buffer_set_"+suffix,[H,I,typ],h,0,value)
        ok("buffer_push_"+suffix,[H,typ],h,value)
        equal(fn("buffer_count",I,[H],h),3)
        equal(fn("buffer_byte_size",L,[H],h),3*c.sizeof(typ))
        cast = own(fn("buffer_cast_handle",H,[H,I],h,kind))
        for idx in range(3):
            got = typ()
            ok("buffer_get_"+suffix,[H,I,H],cast,idx,c.byref(got))
            equal(got.value,0 if idx==1 and kind==2 else value)

    a, b = create(10,0), create(10,0)
    out = own(fn("buffer_create_capacity",H,[I]*3,10,0,8))
    ok("buffer_reserve",[H,I],out,16)
    if fn("buffer_capacity",I,[H],out) < 16:
        raise ValueError("reserve")
    for h, vals in [(a,[3,4]), (b,[1,2])]:
        ok("buffer_copy_from_ptr",[H,H,I],h,(D*2)(*vals),2)

    def data(h, expected):
        equal(fn("buffer_count",I,[H],h), len(expected))
        arr = (D*len(expected))()
        ok("buffer_copy_to_ptr",[H,H,I],h,arr,len(expected))
        close(arr,expected)

    for op, sig, args, expected in [
        ("clone",[],[],[3,4]), ("slice",[I,I],[1,1],[4]), ("cast",[I],[10],[3,4])
    ]:
        obj = H()
        ok("buffer_"+op,[H]+sig+[H],a,*args,c.byref(obj))
        data(own(obj.value),expected)
        if op != "cast":
            data(own(fn("buffer_"+op+"_handle",H,[H]+sig,a,*args)),expected)
    ok("buffer_copy",[H,H],a,out)
    ok("buffer_append",[H,H],out,out)
    data(out,[3,4,3,4])
    ok("buffer_resize",[H,I],out,2)
    ok("buffer_fill_zero",[H],out)
    data(out,[0,0])
    ok("buffer_clear",[H],out)
    equal(fn("buffer_count",I,[H],out),0)
    close(fn("buffer_data_ptr",c.POINTER(D),[H],a)[:2],[3,4])
    for op, expected in [("add",[4,6]),("sub",[2,2]),("mul",[3,8]),("div",[3,2])]:
        ok("vec_"+op+"_f64",[H]*3,a,b,out)
        data(out,expected)
    ok("vec_scale_f64",[H,D,H],a,2,out)
    data(out,[6,8])
    ok("vec_axpy_f64",[D,H,H,H],2,a,b,out)
    data(out,[7,10])
    ok("vec_normalize_l2_f64",[H,H],a,out)
    data(out,[.6,.8])
    for op, args, expected in [("dot",[a,b],11), ("l1_norm",[a],7), ("l2_norm",[a],5)]:
        v = D()
        name = "vec_"+op+"_f64"
        ok(name,[H]*(len(args)+1),*args,c.byref(v))
        close([v.value,fn(name+"_value",D,[H]*len(args),*args)],[expected]*2)
    lo, hi = D(), D()
    ok("vec_minmax_f64",[H]*3,a,c.byref(lo),c.byref(hi))
    close([lo.value,hi.value],[3,4])
    close([fn("vec_"+k+"_f64_value",D,[H],a) for k in ("min","max")],[3,4])
