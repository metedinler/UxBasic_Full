/* Included by the BIGINIT bridge. Native slots keep the printable pointer for
   PRINT and assignment. Only pointers issued here have a backing handle.
   Ordinary literal and machine operands are parsed at the peer's precision. */
#include <stdint.h>
#include <stdatomic.h>

typedef struct BigNative {
    void *handle;
    const char *kind;
    int precision;
    int marked;
    struct BigNative *next;
    char text[];
} BigNative;

/* A collision only evicts a candidate for reuse. Existing pointers remain valid. */
enum { NATIVE_RECENT = 4096 };
static BigNative *recent[NATIVE_RECENT];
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

            free(p);
            p = next;
        }
    }
    memset(recent, 0, sizeof recent);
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

/* A printed BIGD may hide guard digits. BALL comparison alone only tests
   midpoints. Verify both the printable representation and the exact value. */
static int native_equal(BigNative *p, const char *kind, const char *text, int precision, void *handle) {
    if (!p || p->precision != precision || strcmp(p->kind, kind) || strcmp(p->text, text)) return 0;
    if (kind_is(kind, "BIGI")) return 1; /* exact canonical decimal */
    if (kind_is(kind, "BALL")) return uxb_ball_equal_exact(p->handle, handle);
    if (strpbrk(text, "nN")) return 0; /* NaN and infinity */
    return big_compare(kind, p->handle, handle) == 0;
}

/* Takes ownership even on failure or a duplicate value. */
static const char *native_publish(const char *kind, void *handle, int precision, int *status) {
    if (!handle) return NULL;
    const char *text = big_handle_to_heap_text(kind, handle);
    if (!text) {
        if (status && kind_is(kind, "BALL")) *status = __uxb_rt_big_status(kind, handle);
        __uxb_rt_big_free(kind, handle);
        return NULL;
    }
    size_t n = strlen(text);
    uint32_t hash = (uint32_t)precision;
    for (size_t i = 0; i < n; ++i) hash = hash * 16777619u ^ (unsigned char)text[i];
    size_t key = hash % NATIVE_RECENT;
    /* Short BIGI values are cheap to reconstruct exactly. A published
       record needs no separate mpz allocation for these values. */
    int compact = kind_is(kind, "BIGI") && n <= 18;
    const char *result = NULL;
    native_enter();
    if (native_equal(recent[key], kind, text, precision, handle)) {
        result = recent[key]->text;
    } else if (native_count < native_capacity || native_grow()) {
        BigNative *p = malloc(sizeof(*p) + n + 1);
        if (p) {
            size_t slot = native_index(p->text, native_capacity);
            p->kind = kind;
            p->precision = precision;
            p->marked = 0;
            p->handle = compact ? NULL : handle;
            if (!compact) handle = NULL;
            memcpy(p->text, text, n + 1);
            p->next = native_table[slot];
            native_table[slot] = recent[key] = p;
            ++native_count;
            result = p->text;
        }
    }
    native_leave();
    free((void *)text);
    if (handle) __uxb_rt_big_free(kind, handle);
    return result;
}

const char *__uxb_rt_big_native_init(const char *kind, const char *value, int precision) {
    return __uxb_rt_big_native_init_checked(kind, value, precision, NULL);
}

const char *__uxb_rt_big_native_init_checked(const char *kind, const char *value, int precision, int *status) {
    if (status) *status = UXB_BIG_OK;
    kind = native_kind(kind);
    if (!kind || !value) return NULL;
    precision = big_default_precision(kind, precision);
    return native_publish(kind, __uxb_rt_biginit(kind, value, precision), precision, status);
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
    if (x && !x->handle) x = NULL;
    if (y && !y->handle) y = NULL;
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

static const char *native_binop(const char *kind, int op, const char *a, const char *b, int precision, int *status) {
    if (status) *status = UXB_BIG_OK;
    NativePair pair = {0};
    const char *text = NULL;
    kind = native_kind(kind);
    if (native_pair(&pair, kind, a, b, precision)) {
        void *r = __uxb_rt_biginit(kind, "0", pair.precision);
        if (r && big_apply(kind, op, pair.a, pair.b, r))
        {
            if (status && kind_is(kind, "BALL")) *status = __uxb_rt_big_status(kind, r);
            text = native_publish(kind, r, pair.precision, status);
        }
        else if (r) __uxb_rt_big_free(kind, r);
    }
    native_pair_release(kind, &pair);
    return text;
}

const char *__uxb_rt_big_native_binop(const char *kind, int op, const char *a, const char *b, int precision) {
    return native_binop(kind, op, a, b, precision, NULL);
}

const char *__uxb_rt_big_native_binop_checked(const char *kind, int op, const char *a, const char *b, int *status) {
    return native_binop(kind, op, a, b, 0, status);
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

/* Only used by closed, single-thread scalar programs at statement boundaries.
   Every slot is supplied, including MIR temporaries. Non-pointer words are
   only compared to published addresses, never dereferenced. */
int __uxb_rt_big_collect(const void *const *roots, int count) {
    if (!roots || count <= 0 || count > 128) return 0;
    native_enter();
    if (native_count < 256) {
        native_leave();
        return 0;
    }
    for (int i = 0; i < count; ++i) {
        const char *address = roots[i];
        size_t k = native_index(address, native_capacity);
        for (BigNative *p = native_table[k]; p; p = p->next) {
            if (address == p->text) p->marked = 1;
        }
    }
    for (size_t i = 0; i < NATIVE_RECENT; ++i) {
        if (recent[i] && !recent[i]->marked) recent[i] = NULL;
    }
    int released = 0;
    for (size_t i = 0; i < native_capacity; ++i) {
        BigNative **link = &native_table[i];
        while (*link) {
            BigNative *p = *link;
            if (p->marked) {
                p->marked = 0;
                link = &p->next;
            } else {
                *link = p->next;
                if (p->handle) __uxb_rt_big_free(p->kind, p->handle);
                free(p);
                --native_count;
                ++released;
            }
        }
    }
    native_leave();
    return released;
}
