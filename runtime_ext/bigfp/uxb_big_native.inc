/* Included by the BIGINIT bridge. Native slots keep the printable pointer for
   PRINT and assignment. Only pointers issued here have a backing handle.
   Ordinary literal and machine operands are parsed at the peer's precision. */
#include <stdint.h>
#include <stdatomic.h>

typedef struct BigNative {
    const char *text;
    void *handle;
    const char *kind;
    int precision;
    struct BigNative *next;
} BigNative;

static atomic_flag native_lock = ATOMIC_FLAG_INIT;
static BigNative **native_table;
static size_t native_capacity, native_count;

static void native_enter(void) {
    while (atomic_flag_test_and_set_explicit(&native_lock, memory_order_acquire)) {}
}
static void native_leave(void) {
    atomic_flag_clear_explicit(&native_lock, memory_order_release);
}
static size_t native_index(const char *text, size_t capacity) {
    uintptr_t x = (uintptr_t)text >> 3;
    return (x ^ (x >> 13)) & (capacity - 1);
}

static void native_shutdown(void) {
    for (size_t i = 0; i < native_capacity; ++i) {
        BigNative *p = native_table[i];
        while (p) {
            BigNative *next = p->next;
            __uxb_rt_big_free(p->kind, p->handle);
            free((void *)p->text);
            free(p);
            p = next;
        }
    }
    free(native_table);
    native_table = NULL;
    native_capacity = native_count = 0;
}

static int native_grow(void) {
    size_t n = native_capacity ? native_capacity * 2 : 256;
    if (n <= native_capacity) return 0;
    BigNative **table = calloc(n, sizeof(*table));
    if (!table) return 0;
    if (!native_capacity && atexit(native_shutdown)) {
        free(table);
        return 0;
    }
    for (size_t i = 0; i < native_capacity; ++i) {
        BigNative *p = native_table[i];
        while (p) {
            BigNative *next = p->next;
            size_t slot = native_index(p->text, n);
            p->next = table[slot];
            table[slot] = p;
            p = next;
        }
    }
    free(native_table);
    native_table = table;
    native_capacity = n;
    return 1;
}

/* Published handles are read-only and valid for the lifetime of the program. */
static BigNative *native_find(const char *text) {
    native_enter();
    BigNative *p = native_capacity ? native_table[native_index(text, native_capacity)] : NULL;
    while (p && p->text != text) p = p->next;
    native_leave();
    return p;
}

static const char *native_kind(const char *kind) {
    if (kind_is(kind, "BIGINT") || kind_is(kind, "BIGI")) return "BIGI";
    if (kind_is(kind, "BIGF")) return "BIGF";
    if (kind_is(kind, "BIGD")) return "BIGD";
    if (kind_is(kind, "BALL")) return "BALL";
    return NULL;
}

/* Takes ownership even if formatting or insertion fails. */
static const char *native_publish(const char *kind, void *handle, int precision) {
    if (!handle) return NULL;
    const char *text = big_handle_to_heap_text(kind, handle);
    BigNative *p = text ? malloc(sizeof(*p)) : NULL;
    if (p) {
        native_enter();
        if (native_count < native_capacity || native_grow()) {
            size_t slot = native_index(text, native_capacity);
            *p = (BigNative){text, handle, kind, precision, native_table[slot]};
            native_table[slot] = p;
            ++native_count;
            native_leave();
            return text;
        }
        native_leave();
        free(p);
    }
    free((void *)text);
    __uxb_rt_big_free(kind, handle);
    return NULL;
}

const char *__uxb_rt_big_native_init(const char *kind, const char *value, int precision) {
    kind = native_kind(kind);
    if (!kind || !value) return NULL;
    precision = big_default_precision(kind, precision);
    return native_publish(kind, __uxb_rt_biginit(kind, value, precision), precision);
}

typedef struct {
    void *a, *b;
    int own_a, own_b, precision;
} NativePair;

static int native_pair(NativePair *pair, const char *kind, const char *a, const char *b, int precision) {
    if (!kind || !a || !b) return 0;
    BigNative *x = native_find(a), *y = native_find(b);
    if ((x && strcmp(x->kind, kind)) || (y && strcmp(y->kind, kind))) return 0;
    if (precision <= 0) {
        if (x) precision = x->precision;
        if (y && y->precision > precision) precision = y->precision;
    }
    pair->precision = big_default_precision(kind, precision);
    pair->own_a = !x;
    pair->own_b = !y;
    pair->a = x ? x->handle : __uxb_rt_biginit(kind, a, pair->precision);
    pair->b = y ? y->handle : __uxb_rt_biginit(kind, b, pair->precision);
    return pair->a && pair->b;
}

static void native_pair_release(const char *kind, NativePair *pair) {
    if (pair->own_a && pair->a) __uxb_rt_big_free(kind, pair->a);
    if (pair->own_b && pair->b) __uxb_rt_big_free(kind, pair->b);
}

const char *__uxb_rt_big_native_binop(const char *kind, int op, const char *a, const char *b, int precision) {
    NativePair pair = {0};
    const char *text = NULL;
    kind = native_kind(kind);
    if (native_pair(&pair, kind, a, b, precision)) {
        void *r = __uxb_rt_biginit(kind, "0", pair.precision);
        if (r && big_apply(kind, op, pair.a, pair.b, r))
            text = native_publish(kind, r, pair.precision);
        else if (r) __uxb_rt_big_free(kind, r);
    }
    native_pair_release(kind, &pair);
    return text;
}

int __uxb_rt_big_native_cmp(const char *kind, const char *a, const char *b, int precision) {
    NativePair pair = {0};
    int result = 2;
    kind = native_kind(kind);
    if (native_pair(&pair, kind, a, b, precision))
        result = big_compare(kind, pair.a, pair.b);
    native_pair_release(kind, &pair);
    return result;
}
