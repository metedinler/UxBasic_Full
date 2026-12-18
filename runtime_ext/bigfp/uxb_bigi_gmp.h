/* ADIM44 BIGI runtime additions - GMP based.
   This is real runtime code, but it requires GMP headers/libs at build time.
   Do not pretend BIGI native runtime is available unless this compiles and links. */

#ifndef UXB_BIGI_GMP_H
#define UXB_BIGI_GMP_H

#if defined(_WIN32)
#define UXB_BIG_EXPORT __declspec(dllexport)
#else
#define UXB_BIG_EXPORT
#endif

#ifdef __cplusplus
extern "C" {
#endif

UXB_BIG_EXPORT void* uxb_bigi_init(void);
UXB_BIG_EXPORT void  uxb_bigi_free(void* p);
UXB_BIG_EXPORT int   uxb_bigi_from_str(void* p, const char* s, int base);
UXB_BIG_EXPORT int   uxb_bigi_to_str(void* p, char* out, int out_len, int base);
UXB_BIG_EXPORT int   uxb_bigi_add(void* out, void* a, void* b);
UXB_BIG_EXPORT int   uxb_bigi_sub(void* out, void* a, void* b);
UXB_BIG_EXPORT int   uxb_bigi_mul(void* out, void* a, void* b);
UXB_BIG_EXPORT int   uxb_bigi_tdiv_q(void* out, void* a, void* b);
UXB_BIG_EXPORT int   uxb_bigi_mod(void* out, void* a, void* b);
UXB_BIG_EXPORT int   uxb_bigi_cmp(void* a, void* b);

UXB_BIG_EXPORT void* __uxb_rt_biginit(const char* kind, const char* value, int precision);
UXB_BIG_EXPORT int __uxb_rt_big_to_str(const char* kind, void* handle, char* out, int out_len);
UXB_BIG_EXPORT void __uxb_rt_big_free(const char* kind, void* handle);
UXB_BIG_EXPORT const char* __uxb_rt_biginit_text(const char* kind, const char* value, int precision);
UXB_BIG_EXPORT const char* __uxb_rt_big_binop_text(const char* kind, int op, const char* a, const char* b, int precision);
UXB_BIG_EXPORT int __uxb_rt_big_cmp_text(const char* kind, const char* a, const char* b, int precision);

/* Generated x64 keeps immutable text pointers until runtime shutdown.
   These results are borrowed, unlike the caller-owned *_text results. */
/* Exclusive safe point. Provide every live native pointer in the program. */
UXB_BIG_EXPORT int __uxb_rt_big_collect(const void *const *roots, int count);
UXB_BIG_EXPORT const char* __uxb_rt_big_native_init(const char* kind, const char* value, int precision);
UXB_BIG_EXPORT const char *__uxb_rt_big_native_init_checked(const char *kind, const char *value, int precision, int *status);
UXB_BIG_EXPORT const char *__uxb_rt_big_native_binop_checked(const char *kind, int op, const char *a, const char *b, int *status);
UXB_BIG_EXPORT const char* __uxb_rt_big_native_binop(const char* kind, int op, const char* a, const char* b, int precision);
UXB_BIG_EXPORT int __uxb_rt_big_native_cmp(const char* kind, const char* a, const char* b, int precision);

#ifdef __cplusplus
}
#endif

#endif
