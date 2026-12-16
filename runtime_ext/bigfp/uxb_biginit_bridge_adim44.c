/* BIGINIT bridge shared by the interpreter and generated native code. */

#include <stdlib.h>
#include <string.h>
#ifndef _WIN32
#include <strings.h>
#define _stricmp strcasecmp
#endif
#include "uxb_bigi_gmp.h"

extern void* uxb_bigf_init(int precision);
extern int uxb_bigf_from_str(const char* value, void* handle);
extern void uxb_bigf_to_str(void* handle, char* out, int out_len);
extern void uxb_bigf_free(void* handle);
extern void* uxb_bigd_init(int precision);
extern int uxb_bigd_from_str(const char* value, void* handle);
extern void uxb_bigd_to_str(void* handle, char* out, int out_len);
extern void uxb_bigd_free(void* handle);
extern void* uxb_ball_init(int precision);
extern int uxb_ball_from_str(const char* value, void* handle);
extern void uxb_ball_to_str(void* handle, char* out, int out_len);
extern void uxb_ball_free(void* handle);
extern void uxb_bigf_add(void* a, void* b, void* out);
extern void uxb_bigf_sub(void* a, void* b, void* out);
extern void uxb_bigf_mul(void* a, void* b, void* out);
extern void uxb_bigf_div(void* a, void* b, void* out);
extern int uxb_bigf_cmp(void* a, void* b);
extern void uxb_bigd_add(void* a, void* b, void* out);
extern void uxb_bigd_sub(void* a, void* b, void* out);
extern void uxb_bigd_mul(void* a, void* b, void* out);
extern void uxb_bigd_div(void* a, void* b, void* out);
extern int uxb_bigd_cmp(void* a, void* b);
extern void uxb_ball_add(void* a, void* b, void* out);
extern void uxb_ball_sub(void* a, void* b, void* out);
extern void uxb_ball_mul(void* a, void* b, void* out);
extern void uxb_ball_div(void* a, void* b, void* out);
extern int uxb_ball_cmp_mid(void* a, void* b);

static int kind_is(const char* kind, const char* expected) {
    return kind && expected && _stricmp(kind, expected) == 0;
}

void* __uxb_rt_biginit(const char* kind, const char* value, int precision) {
    if (!kind || !value) return NULL;

    if (kind_is(kind, "BIGI") || kind_is(kind, "BIGINT")) {
        void* p = uxb_bigi_init();
        if (!p) return NULL;
        if (!uxb_bigi_from_str(p, value, 10)) {
            uxb_bigi_free(p);
            return NULL;
        }
        return p;
    }

    if (kind_is(kind, "BIGF")) {
        void* p = uxb_bigf_init(precision);
        if (!p) return NULL;
        if (!uxb_bigf_from_str(value, p)) { uxb_bigf_free(p); return NULL; }
        return p;
    }

    if (kind_is(kind, "BIGD")) {
        void* p = uxb_bigd_init(precision);
        if (!p) return NULL;
        if (!uxb_bigd_from_str(value, p)) { uxb_bigd_free(p); return NULL; }
        return p;
    }

    if (kind_is(kind, "BALL")) {
        void* p = uxb_ball_init(precision);
        if (!p) return NULL;
        if (!uxb_ball_from_str(value, p)) { uxb_ball_free(p); return NULL; }
        return p;
    }

    return NULL;
}

int __uxb_rt_big_to_str(const char* kind, void* handle, char* out, int out_len) {
    if (!kind || !handle || !out || out_len <= 0) return 0;
    out[0] = 0;
    if (kind_is(kind, "BIGI") || kind_is(kind, "BIGINT"))
        return uxb_bigi_to_str(handle, out, out_len, 10);
    if (kind_is(kind, "BIGF")) uxb_bigf_to_str(handle, out, out_len);
    else if (kind_is(kind, "BIGD")) uxb_bigd_to_str(handle, out, out_len);
    else if (kind_is(kind, "BALL")) uxb_ball_to_str(handle, out, out_len);
    else return 0;
    return out[0] != 0;
}

void __uxb_rt_big_free(const char* kind, void* handle) {
    if (!kind || !handle) return;
    if (kind_is(kind, "BIGI") || kind_is(kind, "BIGINT")) uxb_bigi_free(handle);
    else if (kind_is(kind, "BIGF")) uxb_bigf_free(handle);
    else if (kind_is(kind, "BIGD")) uxb_bigd_free(handle);
    else if (kind_is(kind, "BALL")) uxb_ball_free(handle);
}

/* S-760 (2026-12-12): generated native code (MIR-x64 and the legacy AST-x64) keeps a big value in its
   8-byte slot as a pointer to its CANONICAL text -- the same text the AST/MIR interpreters print. Every
   text returned below is a fresh heap copy that is never reused: the old 8-slot thread-local ring handed
   out slot memory, so the ninth BIGINIT silently overwrote the value of a variable set eight calls earlier,
   and it returned the caller's input ("007") instead of the runtime's canonical text ("7"). Values are
   immutable (each operation makes a new text), so copying the pointer on assignment is safe. The
   interpreters likewise keep every handle until the program ends. */

#define UXB_BIG_TEXT_BYTES 65536

static int big_default_precision(const char* kind, int precision) {
    if (precision > 0) return precision;
    if (kind_is(kind, "BIGD")) return 80;
    if (kind_is(kind, "BIGF") || kind_is(kind, "BALL")) return 256;
    return 0;
}

static const char* big_handle_to_heap_text(const char* kind, void* handle) {
    char* buf = (char*)malloc(UXB_BIG_TEXT_BYTES);
    if (!buf) return NULL;
    if (!__uxb_rt_big_to_str(kind, handle, buf, UXB_BIG_TEXT_BYTES)) { free(buf); return NULL; }
    size_t n = strlen(buf);
    char* out = (char*)realloc(buf, n + 1);
    return out ? out : buf;
}

const char* __uxb_rt_biginit_text(const char* kind, const char* value, int precision) {
    if (!kind || !value) return NULL;
    precision = big_default_precision(kind, precision);
    void* handle = __uxb_rt_biginit(kind, value, precision);
    if (!handle) return NULL;
    const char* text = big_handle_to_heap_text(kind, handle);
    __uxb_rt_big_free(kind, handle);
    return text;
}

/* op: 1 ADD, 2 SUB, 3 MUL, 4 DIV, 5 IDIV, 6 MOD -- the same operation set the interpreters accept
   (BIGI: DIV and IDIV are truncating division, MOD is GMP's non-negative mod; BIGF/BIGD/BALL: no IDIV/MOD).
   Returns the canonical text of the result or NULL (bad operand text, division by zero, unsupported op). */
const char* __uxb_rt_big_binop_text(const char* kind, int op, const char* a, const char* b, int precision) {
    if (!kind || !a || !b) return NULL;
    precision = big_default_precision(kind, precision);
    int is_int = kind_is(kind, "BIGI") || kind_is(kind, "BIGINT");
    if (!is_int && (op == 5 || op == 6)) return NULL;
    void* ha = __uxb_rt_biginit(kind, a, precision);
    void* hb = ha ? __uxb_rt_biginit(kind, b, precision) : NULL;
    void* hr = hb ? __uxb_rt_biginit(kind, "0", precision) : NULL;
    const char* text = NULL;
    if (hr) {
        int ok = 1;
        if (is_int) {
            switch (op) {
            case 1: ok = uxb_bigi_add(hr, ha, hb); break;
            case 2: ok = uxb_bigi_sub(hr, ha, hb); break;
            case 3: ok = uxb_bigi_mul(hr, ha, hb); break;
            case 4: case 5: ok = uxb_bigi_tdiv_q(hr, ha, hb); break;
            case 6: ok = uxb_bigi_mod(hr, ha, hb); break;
            default: ok = 0; break;
            }
        } else {
            void (*fn)(void*, void*, void*) = NULL;
            if (kind_is(kind, "BIGF")) fn = op == 1 ? uxb_bigf_add : op == 2 ? uxb_bigf_sub : op == 3 ? uxb_bigf_mul : op == 4 ? uxb_bigf_div : NULL;
            else if (kind_is(kind, "BIGD")) fn = op == 1 ? uxb_bigd_add : op == 2 ? uxb_bigd_sub : op == 3 ? uxb_bigd_mul : op == 4 ? uxb_bigd_div : NULL;
            else if (kind_is(kind, "BALL")) fn = op == 1 ? uxb_ball_add : op == 2 ? uxb_ball_sub : op == 3 ? uxb_ball_mul : op == 4 ? uxb_ball_div : NULL;
            if (fn) fn(ha, hb, hr); else ok = 0;
        }
        if (ok) text = big_handle_to_heap_text(kind, hr);
    }
    if (hr) __uxb_rt_big_free(kind, hr);
    if (hb) __uxb_rt_big_free(kind, hb);
    if (ha) __uxb_rt_big_free(kind, ha);
    return text;
}

/* Returns -1, 0 or 1; 2 when an operand text is not a valid value of the kind. */
int __uxb_rt_big_cmp_text(const char* kind, const char* a, const char* b, int precision) {
    if (!kind || !a || !b) return 2;
    precision = big_default_precision(kind, precision);
    void* ha = __uxb_rt_biginit(kind, a, precision);
    void* hb = ha ? __uxb_rt_biginit(kind, b, precision) : NULL;
    int result = 2;
    if (hb) {
        int c;
        if (kind_is(kind, "BIGI") || kind_is(kind, "BIGINT")) c = uxb_bigi_cmp(ha, hb);
        else if (kind_is(kind, "BIGF")) c = uxb_bigf_cmp(ha, hb);
        else if (kind_is(kind, "BIGD")) c = uxb_bigd_cmp(ha, hb);
        else c = uxb_ball_cmp_mid(ha, hb);
        result = c < 0 ? -1 : (c > 0 ? 1 : 0);
    }
    if (hb) __uxb_rt_big_free(kind, hb);
    if (ha) __uxb_rt_big_free(kind, ha);
    return result;
}
