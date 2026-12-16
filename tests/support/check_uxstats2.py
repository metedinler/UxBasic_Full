"""uxstats2 ABI tests. Fixed references from SciPy and NumPy OLS."""
import ctypes as c
import math
import re
from contextlib import ExitStack
from pathlib import Path

I, D, P = c.c_int32, c.c_double, c.c_void_p


def check_uxstats2(call):
    seen = set()

    def invoke(name, result, types, *args):
        symbol = "uxstats2_" + name
        value = call("uxstats2", symbol, result, types, *args)
        seen.add(symbol)
        return value

    def test(name, types, args, expected, result=D):
        actual = invoke(name, result, types, *args)
        if math.isnan(expected):
            valid = math.isnan(actual)
        else:
            valid = math.isclose(actual, expected, rel_tol=1e-8, abs_tol=0)
        if not valid:
            raise ValueError(f"{name}: {actual} != {expected}")

    def vector(*values):
        h = invoke("vec_create", P, [I], 1)
        if not h:
            raise MemoryError("uxstats2")
        stack.callback(invoke, "vec_free", None, [P], h)
        for value in values:
            test("vec_push", [P, D], [h, value], 1, I)
        return h

    test("version", [], [], 2, I)
    test("normal_cdf", [D], [0], .5)
    test("normal_p2", [D], [10], 1.523970604832094e-23)
    test("t_p2", [D, D], [100, 20], 1.7701732217925057e-28)
    test("f_p", [D]*3, [1e6, 5, 10], 3.7537030784668574e-28)
    test("chisq_p", [D, D], [2, 2], math.exp(-1))
    with ExitStack() as stack:
        x = vector(0, 2, 3, 4, 5, 6)
        y = vector(2, 1, 3, 5, 4, 7)
        g = vector(0, 0, 0, 1, 1, 1)
        test("vec_set", [P, I, D], [x, 0, 1], 1, I)
        test("vec_set", [P, I, D], [x, 6, 1], 0, I)
        test("vec_count", [P], [x], 6, I)
        test("vec_get", [P, I], [x, 5], 6)
        for name, sig, args, stat, p in [
            ("one_sample_t", [P, D], [x, 2], 1.9639610121239317, .10674552235509224),
            ("welch_t", [P, P], [x, y], -1/7, .8892974566818667),
            ("pooled_t", [P, P], [x, y], -1/7, .8892404831692793),
            ("paired_t", [P, P], [x, y], .41522739926869984, .6951922959317111),
            ("one_sample_z", [P, D, D], [x, 2, 2], 1.8371173070873834, .06619257972219345),
            ("two_sample_z", [P, P, D, D], [x, y, 1, 1], -.28867513459481264, .7728299926844477),
            ("one_prop_z", [I, I, D], [6, 10, .5], 2/math.sqrt(10), math.erfc(1/math.sqrt(5))),
            ("two_prop_z", [I]*4, [3, 4, 1, 4], math.sqrt(2), .15729920705028502),
            ("f_variance", [P, P], [x, y], .75, .759945300218093),
            ("chisq_gof", [P, P], [vector(3, 1), vector(2, 2)], 1, .31731050786291415),
            ("chisq_2x2", [D]*4, [3, 1, 1, 3], 2, math.erfc(1)),
        ]:
            test(name+"_stat", sig, args, stat)
            test(name+"_p", sig, args, p)

        for name, value in [
            ("covariance_samp", 3.6), ("correlation", .8907689867497085),
            ("regression_slope", 1.0285714285714287), ("regression_intercept", 1/15),
            ("regression_r2", .7934693877551023), ("regression_f", 15.367588932806353),
            ("regression_f_p", .01724548114919929), ("vif_pair", 4.841897233201588),
        ]:
            test(name, [P, P], [x, y], value)
        test("anova_oneway_f", [P, P], [y, g], 10)
        test("anova_oneway_p", [P, P], [y, g], .03410942316740961)
        groups = [P, P, D, D]
        test("posthoc_bonferroni_t_p", groups+[I], [y, g, 0, 1, 2], .06821884633481922)
        test("posthoc_tukey_q", groups, [y, g, 0, 1], math.sqrt(20))
        test("posthoc_scheffe_f", groups, [y, g, 0, 1], 10)
        test("durbin_watson", [P], [y], .18269230769230768)
        test("breusch_godfrey_lm", [P, I], [y, 1], 1.6)
        test("breusch_godfrey_p", [P, I], [y, 1], .20590321073206466)
        test("adf_stat", [P], [y], -.29704426289300234)
        test("adf_p_approx", [P], [y], .7858125156574721)
        for name, value in [
            ("ancova_binary_f", .273315363881401), ("ancova_binary_p", .637270546608759),
            ("hotelling_t2_2d", 15.094339622641508), ("hotelling_p_2d", .09588110326422325),
        ]:
            test(name, [P]+groups, [y, x, g, 0, 1], value)
            test(name, [P]+groups, [y, x, None, 0, 1], math.nan)
        test("one_prop_z_p", [I, I, D], [11, 10, .5], math.nan)
        test("two_prop_z_p", [I]*4, [-1, 4, 2, 4], math.nan)
        test("chisq_2x2_stat", [D]*4, [-1, 2, 2, 3], math.nan)
        test("chisq_gof_p", [P, P], [vector(-1, 5), vector(2, 2)], math.nan)
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxstats2/uxstats2.h"
    declared = set(re.findall(r"\buxstats2_\w+(?=\s*\()", header.read_text()))
    if seen != declared:
        raise ValueError(f"uxstats2 mismatch {declared ^ seen}")
    print(f"PASS uxstats2 {len(seen)}/{len(declared)}")
