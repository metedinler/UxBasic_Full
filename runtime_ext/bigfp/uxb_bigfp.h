#ifndef UXB_BIGFP_H
#define UXB_BIGFP_H
#ifndef UXB_EXPORT
#ifdef _WIN32
#define UXB_EXPORT __declspec(dllimport)
#else
#define UXB_EXPORT
#endif
#endif
#ifdef __cplusplus
extern "C" {
#endif

UXB_EXPORT int uxb_big_runtime_version(void);
UXB_EXPORT int uxb_bigf_handle_size(void);
UXB_EXPORT int uxb_bigd_handle_size(void);
UXB_EXPORT int uxb_ball_handle_size(void);

UXB_EXPORT void* uxb_bigf_init(int precision_bits);
UXB_EXPORT void  uxb_bigf_free(void *handle);
UXB_EXPORT int   uxb_bigf_precision(void *handle);
UXB_EXPORT int   uxb_bigf_from_str(const char *src, void *handle);
UXB_EXPORT void  uxb_bigf_to_str(void *handle, char *outBuf, int outBytes);
UXB_EXPORT void  uxb_bigf_copy(void *src, void *outp);
UXB_EXPORT void  uxb_bigf_add(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigf_sub(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigf_mul(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigf_div(void *a, void *b, void *outp);
UXB_EXPORT int   uxb_bigf_cmp(void *a, void *b);

UXB_EXPORT void* uxb_bigd_init(int decimal_digits);
UXB_EXPORT void  uxb_bigd_free(void *handle);
UXB_EXPORT int   uxb_bigd_precision_digits(void *handle);
UXB_EXPORT int   uxb_bigd_from_str(const char *src, void *handle);
UXB_EXPORT void  uxb_bigd_to_str(void *handle, char *outBuf, int outBytes);
UXB_EXPORT void  uxb_bigd_copy(void *src, void *outp);
UXB_EXPORT void  uxb_bigd_add(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigd_sub(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigd_mul(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_bigd_div(void *a, void *b, void *outp);
UXB_EXPORT int   uxb_bigd_cmp(void *a, void *b);

enum { UXB_BIG_OK = 0, UXB_BALL_ZERO_DIVISOR = 1, UXB_BALL_SHORT_BUFFER = 2 };
UXB_EXPORT int __uxb_rt_big_status(const char *kind, void *handle);
UXB_EXPORT void* uxb_ball_init(int precision_bits);
UXB_EXPORT void  uxb_ball_free(void *handle);
UXB_EXPORT int   uxb_ball_precision(void *handle);
UXB_EXPORT int   uxb_ball_from_str(const char *src, void *handle);
UXB_EXPORT void  uxb_ball_to_str(void *handle, char *outBuf, int outBytes);
UXB_EXPORT void  uxb_ball_copy(void *src, void *outp);
UXB_EXPORT void  uxb_ball_add(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_ball_sub(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_ball_mul(void *a, void *b, void *outp);
UXB_EXPORT void  uxb_ball_div(void *a, void *b, void *outp);
UXB_EXPORT int   uxb_ball_equal_exact(void *a, void *b);
UXB_EXPORT int   uxb_ball_cmp_mid(void *a, void *b);

#ifdef __cplusplus
}
#endif
#endif
