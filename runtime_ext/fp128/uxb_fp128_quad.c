// uXBasiC F128 runtime DLL.
// Backend: GCC __float128 + libquadmath.
// ABI rule: values are passed by pointer; results written to out pointer.

#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <quadmath.h>

#if defined(_WIN32)
#define UXB_EXPORT __declspec(dllexport)
#else
#define UXB_EXPORT
#endif

typedef __float128 uxb_f128;

/* The pointer ABI also accepts byte buffers and packed record fields. */
static uxb_f128 load128(const void *src) {
    uxb_f128 v;
    memcpy(&v, src, sizeof v);
    return v;
}

static void store128(void *dst, uxb_f128 v) {
    memcpy(dst, &v, sizeof v);
}

UXB_EXPORT int uxb_f128_size(void) {
    return (int)sizeof(uxb_f128);
}

UXB_EXPORT int uxb_f128_storage_size(void) {
    return 16;
}

UXB_EXPORT void uxb_f128_zero(void *outp) {
    if (!outp) return;
    store128(outp, 0.0Q);
}

UXB_EXPORT void uxb_f128_from_str(const char *src, void *outp) {
    if (!src || !outp) return;
    store128(outp, strtoflt128(src, NULL));
}

UXB_EXPORT void uxb_f128_to_str(const void *a, char *outBuf, int outBytes) {
    if (!a || !outBuf || outBytes <= 0) return;
    quadmath_snprintf(outBuf, (size_t)outBytes, "%.36Qg", load128(a));
}

UXB_EXPORT void uxb_f128_copy(const void *src, void *outp) {
    if (!src || !outp) return;
    memmove(outp, src, sizeof(uxb_f128));
}

UXB_EXPORT void uxb_f128_neg(const void *a, void *outp) {
    if (!a || !outp) return;
    store128(outp, -load128(a));
}

UXB_EXPORT void uxb_f128_add(const void *a, const void *b, void *outp) {
    if (!a || !b || !outp) return;
    store128(outp, load128(a) + load128(b));
}

UXB_EXPORT void uxb_f128_sub(const void *a, const void *b, void *outp) {
    if (!a || !b || !outp) return;
    store128(outp, load128(a) - load128(b));
}

UXB_EXPORT void uxb_f128_mul(const void *a, const void *b, void *outp) {
    if (!a || !b || !outp) return;
    store128(outp, load128(a) * load128(b));
}

UXB_EXPORT void uxb_f128_div(const void *a, const void *b, void *outp) {
    if (!a || !b || !outp) return;
    store128(outp, load128(a) / load128(b));
}

UXB_EXPORT int uxb_f128_cmp(const void *a, const void *b) {
    if (!a || !b) return 0;
    const uxb_f128 av = load128(a);
    const uxb_f128 bv = load128(b);
    if (av < bv) return -1;
    if (av > bv) return 1;
    return 0;
}
