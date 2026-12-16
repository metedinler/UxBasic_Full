// uXBasiC BIGF / BIGD / BALL runtime DLL.
// Backend: MPFR + GMP via MSYS2 UCRT64.
// ABI rule: uXBasiC stores only an 8-byte handle. All operations are pointer/handle based.
// BIGD v1 uses MPFR with decimal-digit precision policy. It is arbitrary-precision decimal I/O,
// but not a fixed-scale financial decimal engine. It is suitable for scientific decimal precision.
// BALL v1 uses midpoint-radius interval arithmetic over MPFR.

#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <math.h>
#include <mpfr.h>

#if defined(_WIN32)
#define UXB_EXPORT __declspec(dllexport)
#else
#define UXB_EXPORT
#endif

#include "uxb_bigfp.h"

#ifndef UXB_RND
#define UXB_RND MPFR_RNDN
#endif

typedef struct UXB_BigF {
    uint32_t kind;
    uint32_t precision_bits;
    mpfr_t value;
} UXB_BigF;

typedef struct UXB_BigD {
    uint32_t kind;
    uint32_t decimal_digits;
    uint32_t precision_bits;
    mpfr_t value;
} UXB_BigD;

typedef struct UXB_Ball {
    uint32_t kind;
    uint32_t precision_bits;
    mpfr_t mid;
    mpfr_t rad;
    int status;
} UXB_Ball;

static uint32_t uxb_digits_to_bits(uint32_t decimal_digits) {
    if (decimal_digits < 1) decimal_digits = 80;
    double bits = ((double)decimal_digits) * 3.32192809488736234787 + 16.0;
    if (bits < 64.0) bits = 64.0;
    if (bits > 2147483647.0) bits = 2147483647.0;
    return (uint32_t)bits;
}

static void uxb_copy_cstr(char *outBuf, int outBytes, const char *src) {
    if (!outBuf || outBytes <= 0) return;
    if (!src) src = "";
    size_t n = strlen(src);
    if (n >= (size_t)outBytes) n = (size_t)outBytes - 1;
    memcpy(outBuf, src, n);
    outBuf[n] = 0;
}

UXB_EXPORT int uxb_big_runtime_version(void) { return 1; }
UXB_EXPORT int uxb_bigf_handle_size(void) { return (int)sizeof(void*); }
UXB_EXPORT int uxb_bigd_handle_size(void) { return (int)sizeof(void*); }
UXB_EXPORT int uxb_ball_handle_size(void) { return (int)sizeof(void*); }

// ---------- BIGF ----------
UXB_EXPORT void* uxb_bigf_init(int precision_bits) {
    if (precision_bits < 64) precision_bits = 256;
    UXB_BigF *x = (UXB_BigF*)calloc(1, sizeof(UXB_BigF));
    if (!x) return NULL;
    x->kind = 0x42494746u; // BIGF
    x->precision_bits = (uint32_t)precision_bits;
    mpfr_init2(x->value, (mpfr_prec_t)x->precision_bits);
    mpfr_set_ui(x->value, 0, UXB_RND);
    return x;
}

UXB_EXPORT void uxb_bigf_free(void *handle) {
    if (!handle) return;
    UXB_BigF *x = (UXB_BigF*)handle;
    mpfr_clear(x->value);
    free(x);
}

UXB_EXPORT int uxb_bigf_precision(void *handle) {
    if (!handle) return 0;
    return (int)((UXB_BigF*)handle)->precision_bits;
}

UXB_EXPORT int uxb_bigf_from_str(const char *src, void *handle) {
    if (!src || !handle) return 0;
    UXB_BigF *x = (UXB_BigF*)handle;
    return mpfr_set_str(x->value, src, 10, UXB_RND) == 0;
}

UXB_EXPORT void uxb_bigf_to_str(void *handle, char *outBuf, int outBytes) {
    if (!handle || !outBuf || outBytes <= 0) return;
    UXB_BigF *x = (UXB_BigF*)handle;
    char *tmp = NULL;
    int digits = (int)((double)x->precision_bits * 0.30103) + 2;
    mpfr_asprintf(&tmp, "%.*Rg", digits, x->value);
    uxb_copy_cstr(outBuf, outBytes, tmp);
    if (tmp) mpfr_free_str(tmp);
}

UXB_EXPORT void uxb_bigf_copy(void *src, void *outp) {
    if (!src || !outp) return;
    UXB_BigF *a = (UXB_BigF*)src;
    UXB_BigF *o = (UXB_BigF*)outp;
    mpfr_set(o->value, a->value, UXB_RND);
}

UXB_EXPORT void uxb_bigf_add(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_add(((UXB_BigF*)outp)->value, ((UXB_BigF*)a)->value, ((UXB_BigF*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigf_sub(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_sub(((UXB_BigF*)outp)->value, ((UXB_BigF*)a)->value, ((UXB_BigF*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigf_mul(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_mul(((UXB_BigF*)outp)->value, ((UXB_BigF*)a)->value, ((UXB_BigF*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigf_div(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_div(((UXB_BigF*)outp)->value, ((UXB_BigF*)a)->value, ((UXB_BigF*)b)->value, UXB_RND);
}
UXB_EXPORT int uxb_bigf_cmp(void *a, void *b) {
    if (!a || !b) return 0;
    return mpfr_cmp(((UXB_BigF*)a)->value, ((UXB_BigF*)b)->value);
}

// ---------- BIGD ----------
UXB_EXPORT void* uxb_bigd_init(int decimal_digits) {
    if (decimal_digits < 1) decimal_digits = 80;
    UXB_BigD *x = (UXB_BigD*)calloc(1, sizeof(UXB_BigD));
    if (!x) return NULL;
    x->kind = 0x42494744u; // BIGD
    x->decimal_digits = (uint32_t)decimal_digits;
    x->precision_bits = uxb_digits_to_bits((uint32_t)decimal_digits);
    mpfr_init2(x->value, (mpfr_prec_t)x->precision_bits);
    mpfr_set_ui(x->value, 0, UXB_RND);
    return x;
}

UXB_EXPORT void uxb_bigd_free(void *handle) {
    if (!handle) return;
    UXB_BigD *x = (UXB_BigD*)handle;
    mpfr_clear(x->value);
    free(x);
}
UXB_EXPORT int uxb_bigd_precision_digits(void *handle) {
    if (!handle) return 0;
    return (int)((UXB_BigD*)handle)->decimal_digits;
}
UXB_EXPORT int uxb_bigd_from_str(const char *src, void *handle) {
    if (!src || !handle) return 0;
    UXB_BigD *x = (UXB_BigD*)handle;
    return mpfr_set_str(x->value, src, 10, UXB_RND) == 0;
}
UXB_EXPORT void uxb_bigd_to_str(void *handle, char *outBuf, int outBytes) {
    if (!handle || !outBuf || outBytes <= 0) return;
    UXB_BigD *x = (UXB_BigD*)handle;
    char *tmp = NULL;
    mpfr_asprintf(&tmp, "%.*Rg", (int)x->decimal_digits, x->value);
    uxb_copy_cstr(outBuf, outBytes, tmp);
    if (tmp) mpfr_free_str(tmp);
}
UXB_EXPORT void uxb_bigd_copy(void *src, void *outp) {
    if (!src || !outp) return;
    mpfr_set(((UXB_BigD*)outp)->value, ((UXB_BigD*)src)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigd_add(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_add(((UXB_BigD*)outp)->value, ((UXB_BigD*)a)->value, ((UXB_BigD*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigd_sub(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_sub(((UXB_BigD*)outp)->value, ((UXB_BigD*)a)->value, ((UXB_BigD*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigd_mul(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_mul(((UXB_BigD*)outp)->value, ((UXB_BigD*)a)->value, ((UXB_BigD*)b)->value, UXB_RND);
}
UXB_EXPORT void uxb_bigd_div(void *a, void *b, void *outp) {
    if (!a || !b || !outp) return;
    mpfr_div(((UXB_BigD*)outp)->value, ((UXB_BigD*)a)->value, ((UXB_BigD*)b)->value, UXB_RND);
}
UXB_EXPORT int uxb_bigd_cmp(void *a, void *b) {
    if (!a || !b) return 0;
    return mpfr_cmp(((UXB_BigD*)a)->value, ((UXB_BigD*)b)->value);
}

// ---------- BALL ----------
UXB_EXPORT int __uxb_rt_big_status(const char *kind, void *handle) {
    if (!kind || !handle || strcmp(kind, "BALL")) return UXB_BIG_OK;
    return ((UXB_Ball *)handle)->status;
}

UXB_EXPORT void* uxb_ball_init(int precision_bits) {
    if (precision_bits < 64) precision_bits = 256;
    UXB_Ball *x = (UXB_Ball*)calloc(1, sizeof(UXB_Ball));
    if (!x) return NULL;
    x->kind = 0x42414C4Cu; // BALL
    x->precision_bits = (uint32_t)precision_bits;
    mpfr_init2(x->mid, (mpfr_prec_t)x->precision_bits);
    mpfr_init2(x->rad, (mpfr_prec_t)x->precision_bits);
    mpfr_set_ui(x->mid, 0, UXB_RND);
    mpfr_set_ui(x->rad, 0, UXB_RND);
    return x;
}
UXB_EXPORT void uxb_ball_free(void *handle) {
    if (!handle) return;
    UXB_Ball *x = (UXB_Ball*)handle;
    mpfr_clear(x->mid);
    mpfr_clear(x->rad);
    free(x);
}
UXB_EXPORT int uxb_ball_precision(void *handle) {
    if (!handle) return 0;
    return (int)((UXB_Ball*)handle)->precision_bits;
}
// Enclose the decimal centre and the binary midpoint at the target precision.
static int decimal_error(mpfr_ptr error, mpfr_srcptr mid, const char *text) {
    mpfr_t bound;
    mpfr_init2(bound, mpfr_get_prec(mid));
    mpfr_strtofr(bound, text, NULL, 10, MPFR_RNDD);
    mpfr_sub(error, mid, bound, MPFR_RNDU);
    mpfr_strtofr(bound, text, NULL, 10, MPFR_RNDU);
    mpfr_sub(bound, bound, mid, MPFR_RNDU);
    mpfr_max(error, error, bound, MPFR_RNDU);
    mpfr_clear(bound);
    return mpfr_number_p(error);
}

UXB_EXPORT int uxb_ball_from_str(const char *src, void *handle) {
    UXB_Ball *x = handle;
    if (!src || !x) return 0;
    mpfr_t mid, rad, error;
    mpfr_inits2(x->precision_bits, mid, rad, error, (mpfr_ptr)0);
    char *end;
    mpfr_strtofr(mid, src, &end, 10, MPFR_RNDN);
    int ok = end != src && mpfr_number_p(mid);
    // BIGINIT scalar literals denote the rounded MPFR point (pack_16).
    // Explicit intervals instead enclose the exact decimal input.
    int point = ok && !*end;
    if (point) mpfr_set_zero(rad, 1);
    else if (ok && !strncmp(end, " +/- ", 5)) {
        const char *radius = end + 5;
        mpfr_strtofr(rad, radius, &end, 10, MPFR_RNDU);
        ok = end != radius && !*end && mpfr_number_p(rad) && !mpfr_signbit(rad);
    } else ok = 0;
    if (ok && !point) {
        ok = decimal_error(error, mid, src);
        mpfr_add(rad, rad, error, MPFR_RNDU);
        ok = ok && mpfr_number_p(rad);
    }
    if (ok) {
        x->status = UXB_BIG_OK;
        mpfr_swap(mid, x->mid);
        mpfr_swap(rad, x->rad);
    }
    mpfr_clears(mid, rad, error, (mpfr_ptr)0);
    return ok;
}

UXB_EXPORT void uxb_ball_to_str(void *handle, char *outBuf, int outBytes) {
    if (!outBuf || outBytes <= 0) return;
    outBuf[0] = 0;
    UXB_Ball *x = handle;
    if (!x || !mpfr_number_p(x->mid) || !mpfr_number_p(x->rad)) return;
    x->status = UXB_BIG_OK;
    int digits = (int)(x->precision_bits * 0.30103) + 2;
    char *m = NULL;
    if (mpfr_asprintf(&m, "%.*RNg", digits, x->mid) < 0) return;
    mpfr_t radius;
    mpfr_init2(radius, x->precision_bits);
    mpfr_set_zero(radius, 1);
    if (mpfr_zero_p(x->rad) || decimal_error(radius, x->mid, m)) {
        mpfr_add(radius, radius, x->rad, MPFR_RNDU);
        if (mpfr_number_p(radius)) {
            int n = mpfr_snprintf(outBuf, outBytes, "%s +/- %.*RUg", m, digits, radius);
            if (n >= outBytes) x->status = UXB_BALL_SHORT_BUFFER;
            if (n < 0 || n >= outBytes) outBuf[0] = 0;
        }
    }
    mpfr_clear(radius);
    mpfr_free_str(m);
}

static void ball_bounds(mpfr_ptr lo, mpfr_ptr hi, const UXB_Ball *x) {
    mpfr_sub(lo, x->mid, x->rad, MPFR_RNDD);
    mpfr_add(hi, x->mid, x->rad, MPFR_RNDU);
}

static void ball_invalid(UXB_Ball *x) {
    mpfr_set_nan(x->mid);
    mpfr_set_inf(x->rad, 1);
}

// Both bounds are temporaries. Preserve the nominal midpoint even for division.
static void ball_enclose(UXB_Ball *o, mpfr_ptr lo, mpfr_ptr hi) {
    mpfr_sub(lo, o->mid, lo, MPFR_RNDU);
    mpfr_sub(hi, hi, o->mid, MPFR_RNDU);
    mpfr_max(o->rad, lo, hi, MPFR_RNDU);
    if (!mpfr_number_p(o->mid) || !mpfr_number_p(o->rad)) ball_invalid(o);
}

UXB_EXPORT void uxb_ball_copy(void *src, void *outp) {
    UXB_Ball *a = src, *o = outp;
    if (!a || !o || a == o) return;
    o->status = a->status == UXB_BALL_ZERO_DIVISOR ? UXB_BALL_ZERO_DIVISOR : UXB_BIG_OK;
    if (o->precision_bits >= a->precision_bits) {
        mpfr_set(o->mid, a->mid, MPFR_RNDN);
        mpfr_set(o->rad, a->rad, MPFR_RNDU);
        return;
    }
    mpfr_t lo, hi;
    mpfr_inits2(a->precision_bits, lo, hi, (mpfr_ptr)0);
    ball_bounds(lo, hi, a);
    mpfr_set(o->mid, a->mid, MPFR_RNDN);
    ball_enclose(o, lo, hi);
    mpfr_clears(lo, hi, (mpfr_ptr)0);
}

typedef int (*BallOp)(mpfr_ptr, mpfr_srcptr, mpfr_srcptr, mpfr_rnd_t);

static void ball_binary(UXB_Ball *a, UXB_Ball *b, UXB_Ball *o, BallOp op) {
    if (!a || !b || !o) return;
    o->status = UXB_BIG_OK;
    mpfr_prec_t p = o->precision_bits;
    if (p < a->precision_bits) p = a->precision_bits;
    if (p < b->precision_bits) p = b->precision_bits;
    mpfr_t x[2], y[2], lo, hi, t;
    mpfr_inits2(p, x[0], x[1], y[0], y[1], lo, hi, t, (mpfr_ptr)0);
    ball_bounds(x[0], x[1], a);
    ball_bounds(y[0], y[1], b);
    for (int i=0; i<2; ++i)
        if (!mpfr_number_p(x[i]) || !mpfr_number_p(y[i])) goto invalid;
    if (op == mpfr_div && mpfr_sgn(y[0]) <= 0 && mpfr_sgn(y[1]) >= 0) {
        o->status = UXB_BALL_ZERO_DIVISOR;
        goto invalid;
    }
    mpfr_set_inf(lo, 1);
    mpfr_set_inf(hi, -1);
    for (int i=0; i<2; ++i) {
        for (int j=0; j<2; ++j) {
            op(t, x[i], y[j], MPFR_RNDD);
            mpfr_min(lo, lo, t, MPFR_RNDD);
            op(t, x[i], y[j], MPFR_RNDU);
            mpfr_max(hi, hi, t, MPFR_RNDU);
        }
    }
    op(o->mid, a->mid, b->mid, MPFR_RNDN);
    ball_enclose(o, lo, hi);
    goto done;
invalid:
    ball_invalid(o);
done:
    mpfr_clears(x[0], x[1], y[0], y[1], lo, hi, t, (mpfr_ptr)0);
}

UXB_EXPORT void uxb_ball_add(void *a, void *b, void *out) {
    ball_binary(a, b, out, mpfr_add);
}
UXB_EXPORT void uxb_ball_sub(void *a, void *b, void *out) {
    ball_binary(a, b, out, mpfr_sub);
}
UXB_EXPORT void uxb_ball_mul(void *a, void *b, void *out) {
    ball_binary(a, b, out, mpfr_mul);
}
UXB_EXPORT void uxb_ball_div(void *a, void *b, void *out) {
    ball_binary(a, b, out, mpfr_div);
}
UXB_EXPORT int uxb_ball_cmp_mid(void *a, void *b) {
    if (!a || !b) return 0;
    return mpfr_cmp(((UXB_Ball*)a)->mid, ((UXB_Ball*)b)->mid);
}

UXB_EXPORT int uxb_ball_equal_exact(void *left, void *right) {
    UXB_Ball *a = left, *b = right;
    return a && b && a->precision_bits == b->precision_bits &&
           mpfr_signbit(a->mid) == mpfr_signbit(b->mid) &&
           mpfr_equal_p(a->mid, b->mid) && mpfr_equal_p(a->rad, b->rad);
}
