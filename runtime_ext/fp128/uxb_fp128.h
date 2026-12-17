#ifndef UXB_FP128_H
#define UXB_FP128_H

#ifdef __cplusplus
extern "C" {
#endif

#ifdef _WIN32
#define UXB_FP_IMPORT __declspec(dllimport)
#else
#define UXB_FP_IMPORT
#endif

UXB_FP_IMPORT int  uxb_f128_size(void);
UXB_FP_IMPORT int  uxb_f128_storage_size(void);
UXB_FP_IMPORT void uxb_f128_zero(void *outp);
UXB_FP_IMPORT void uxb_f128_from_str(const char *src, void *outp);
UXB_FP_IMPORT void uxb_f128_to_str(const void *a, char *outBuf, int outBytes);
UXB_FP_IMPORT void uxb_f128_copy(const void *src, void *outp);
UXB_FP_IMPORT void uxb_f128_neg(const void *a, void *outp);
UXB_FP_IMPORT void uxb_f128_add(const void *a, const void *b, void *outp);
UXB_FP_IMPORT void uxb_f128_sub(const void *a, const void *b, void *outp);
UXB_FP_IMPORT void uxb_f128_mul(const void *a, const void *b, void *outp);
UXB_FP_IMPORT void uxb_f128_div(const void *a, const void *b, void *outp);
UXB_FP_IMPORT int  uxb_f128_cmp(const void *a, const void *b);
#undef UXB_FP_IMPORT

#ifdef __cplusplus
}
#endif

#endif
