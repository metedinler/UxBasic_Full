#include "uxffi.h"
#include <ffi.h>
#ifdef _WIN32
#include <windows.h>
#else
#include "uxffi_posix.h"
#endif
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

#define UXFFI_HANDLE_CAPACITY 65535u
#define UXFFI_HANDLE_TAG 0x40000000u
#define UXFFI_HANDLE_TAG_MASK 0xC0000000u
#define UXFFI_HANDLE_INDEX_MASK 0x0000FFFFu
#define UXFFI_HANDLE_GENERATION_MASK 0x00003FFFu
#define UXFFI_MODULE_CAPACITY 64
#define UXFFI_MAX_STRING_BYTES (16u * 1024u * 1024u)

typedef struct {
    void *ptr;
    uint16_t generation;
    uint8_t owned;
    uint8_t live;
    uint32_t pins;
} uxffi_handle_entry;

typedef struct {
    char name[MAX_PATH];
    HMODULE module;
    uint32_t active_calls;
} uxffi_module_entry;

typedef struct {
    uint32_t index;
    uint32_t generation;
} uxffi_handle_pin;

typedef int (__cdecl *uxffi_fb_ready_fn)(void);

static uxffi_handle_entry g_handles[UXFFI_HANDLE_CAPACITY];
static uint32_t g_next_handle = 1;
static uxffi_module_entry g_modules[UXFFI_MODULE_CAPACITY];
static int g_module_count = 0;
static SRWLOCK g_lock = SRWLOCK_INIT;
static SRWLOCK g_string_call_lock = SRWLOCK_INIT;
static int g_closing = 0;
static int g_unload_in_progress = 0;
static uint64_t g_owned_buffers = 0;

static int decode_token(uint64_t value, uint32_t *index_out, uint32_t *generation_out);

/* Only known SQLite constructors transfer ownership. Other pointer returns
   remain borrowed. The SQLite lock covers the foreign call and registration,
   and is always acquired before g_lock. */
typedef void (__cdecl *sqlite_drop_fn)(uint64_t);
typedef struct {
    uint32_t token, parent;
    void *ptr;
    sqlite_drop_fn drop;
} sqlite_resource;
static sqlite_resource g_sqlite[UXFFI_HANDLE_CAPACITY];
static SRWLOCK g_sqlite_lock = SRWLOCK_INIT;
#ifndef UXFFI_SQLITE_QUOTA
#define UXFFI_SQLITE_QUOTA 8192u
#endif
static unsigned g_sqlite_count;

static void set_error(char *buffer, int capacity, const char *message) {
    if (!buffer || capacity <= 0) return;
    if (!message) message = "unknown uxffi error";
    snprintf(buffer, (size_t)capacity, "%s", message);
    buffer[capacity - 1] = '\0';
}

static HMODULE acquire_cached_module(
    const char *dll_name, int *closing_out, int arg_count, const int *arg_kinds,
    const uint64_t *arg_u64, void **values_ptr, uxffi_handle_pin *pins,
    int *pin_count, int *pointer_needs_validation, int *pointer_was_token, int *pin_failure_out
) {
    HMODULE result = NULL;
    if (closing_out) *closing_out = 0;
    if (pin_count) *pin_count = 0;
    if (pin_failure_out) *pin_failure_out = 0;
    AcquireSRWLockExclusive(&g_lock);
    if (g_closing || g_unload_in_progress) {
        if (closing_out) *closing_out = 1;
        ReleaseSRWLockExclusive(&g_lock);
        return NULL;
    }
    for (int i = 0; i < g_module_count; ++i) {
        #ifdef _WIN32
        if (_stricmp(g_modules[i].name, dll_name) == 0) {
#else
        if (strcmp(g_modules[i].name, dll_name) == 0) {
#endif
            ++g_modules[i].active_calls;
            result = g_modules[i].module;
            break;
        }
    }
    if (!result && g_module_count < UXFFI_MODULE_CAPACITY) {
        result = LoadLibraryA(dll_name);
        if (result) {
            snprintf(g_modules[g_module_count].name, MAX_PATH, "%s", dll_name);
            g_modules[g_module_count].name[MAX_PATH - 1] = '\0';
            g_modules[g_module_count].module = result;
            g_modules[g_module_count].active_calls = 1;
            ++g_module_count;
        }
    }
    if (result) {
        int failure = 0;
        for (int i = 0; i < arg_count; ++i) {
            uint32_t index;
            uint32_t generation;
            if (arg_kinds[i] != UXFFI_PTR) continue;
            values_ptr[i] = (void *)(uintptr_t)arg_u64[i];
            pointer_needs_validation[i] = 0;
            pointer_was_token[i] = 0;
            if (!decode_token(arg_u64[i], &index, &generation)) continue;
            if (g_handles[index].live && g_handles[index].ptr && g_handles[index].generation == generation) {
                if (g_handles[index].pins == UINT32_MAX || *pin_count >= UXFFI_MAX_ARGS) {
                    failure = 1;
                    break;
                }
                ++g_handles[index].pins;
                pins[*pin_count].index = index;
                pins[*pin_count].generation = generation;
                ++*pin_count;
                values_ptr[i] = g_handles[index].ptr;
                pointer_was_token[i] = 1;
            } else if (g_handles[index].generation != 0) {
                pointer_needs_validation[i] = 1;
            }
        }
        if (failure) {
            for (int i = 0; i < *pin_count; ++i) --g_handles[pins[i].index].pins;
            *pin_count = 0;
            for (int i = 0; i < g_module_count; ++i) {
                if (g_modules[i].module == result && g_modules[i].active_calls > 0) {
                    --g_modules[i].active_calls;
                    break;
                }
            }
            if (pin_failure_out) *pin_failure_out = 1;
            result = NULL;
        }
    }
    ReleaseSRWLockExclusive(&g_lock);
    return result;
}

static int detach_modules_if_drained_locked(HMODULE *modules_out, int *start_unload_out) {
    int count = 0;
    if (start_unload_out) *start_unload_out = 0;
    if (!g_closing || g_unload_in_progress) return 0;
    for (int i = 0; i < g_module_count; ++i) {
        if (g_modules[i].active_calls != 0) return 0;
    }
    count = g_module_count;
    for (int i = 0; i < count; ++i) modules_out[i] = g_modules[i].module;
    memset(g_modules, 0, sizeof(g_modules));
    g_module_count = 0;
    g_unload_in_progress = 1;
    if (start_unload_out) *start_unload_out = 1;
    return count;
}

static void finish_deferred_unload(HMODULE *modules, int module_count) {
    for (int i = 0; i < module_count; ++i) {
        if (modules[i]) FreeLibrary(modules[i]);
    }
    AcquireSRWLockExclusive(&g_lock);
    g_unload_in_progress = 0;
    g_closing = 0;
    ReleaseSRWLockExclusive(&g_lock);
}

static void release_module_lease(HMODULE module) {
    HMODULE unload_modules[UXFFI_MODULE_CAPACITY];
    int unload_count = 0;
    int start_unload = 0;
    AcquireSRWLockExclusive(&g_lock);
    for (int i = 0; i < g_module_count; ++i) {
        if (g_modules[i].module == module) {
            if (g_modules[i].active_calls > 0) --g_modules[i].active_calls;
            break;
        }
    }
    unload_count = detach_modules_if_drained_locked(unload_modules, &start_unload);
    ReleaseSRWLockExclusive(&g_lock);
    if (start_unload) finish_deferred_unload(unload_modules, unload_count);
}

static const char *module_basename(const char *path) {
    const char *base = path;
    const char *p;
    if (!path) return "";
    for (p = path; *p; ++p) {
        if (*p == '\\' || *p == '/') base = p + 1;
    }
    return base;
}

static int is_required_freebasic_module(const char *dll_name) {
    static const char *const names[] = {
        "uxsystem.dll", "uxfs.dll", "uxpath.dll", "uxprocess.dll",
        "uxlog.dll", "uxconfig.dll", "uxdatetime.dll", "uxuuid.dll"
    };
    const char *base = module_basename(dll_name);
    size_t i;
    for (i = 0; i < sizeof(names) / sizeof(names[0]); ++i) {
        if (_stricmp(base, names[i]) == 0) return 1;
    }
    return 0;
}

static int call_optional_freebasic_ready(HMODULE module, const char *dll_name) {
    FARPROC proc;
    uxffi_fb_ready_fn fn;
    if (!module) return 0;
    proc = GetProcAddress(module, "uxfb_runtime_ready");
    if (!proc) return is_required_freebasic_module(dll_name) ? 0 : 1;
    if (sizeof(fn) != sizeof(proc)) return 0;
    memcpy(&fn, &proc, sizeof(fn));
    return fn() != 0;
}

static uint32_t next_generation(uint16_t previous) {
    uint32_t value = ((uint32_t)previous + 1u) & UXFFI_HANDLE_GENERATION_MASK;
    if (value == 0) value = 1;
    return value;
}

static uint32_t make_token(uint32_t index, uint32_t generation) {
    return UXFFI_HANDLE_TAG |
           ((generation & UXFFI_HANDLE_GENERATION_MASK) << 16) |
           (index & UXFFI_HANDLE_INDEX_MASK);
}

static int decode_token(uint64_t value, uint32_t *index_out, uint32_t *generation_out) {
    uint32_t token;
    if ((value >> 32) != 0) return 0;
    token = (uint32_t)value;
    uint32_t index;
    uint32_t generation;
    if ((token & UXFFI_HANDLE_TAG_MASK) != UXFFI_HANDLE_TAG) return 0;
    index = token & UXFFI_HANDLE_INDEX_MASK;
    generation = (token >> 16) & UXFFI_HANDLE_GENERATION_MASK;
    if (index == 0 || index >= UXFFI_HANDLE_CAPACITY || generation == 0) return 0;
    if (index_out) *index_out = index;
    if (generation_out) *generation_out = generation;
    return 1;
}

static uint32_t store_handle(void *ptr, int owned) {
    uint32_t token = 0;
    if (!ptr) return 0;
    AcquireSRWLockExclusive(&g_lock);
    if (g_closing || g_unload_in_progress) {
        ReleaseSRWLockExclusive(&g_lock);
        return 0;
    }
    for (uint32_t attempts = 0; attempts < UXFFI_HANDLE_CAPACITY - 1; ++attempts) {
        uint32_t index = g_next_handle++;
        uint32_t generation;
        if (g_next_handle >= UXFFI_HANDLE_CAPACITY) g_next_handle = 1;
        if (!g_handles[index].ptr && g_handles[index].pins == 0) {
            generation = next_generation(g_handles[index].generation);
            g_handles[index].generation = (uint16_t)generation;
            g_handles[index].ptr = ptr;
            g_handles[index].owned = owned ? 1u : 0u;
            g_handles[index].live = 1u;
            if (owned) ++g_owned_buffers;
            token = make_token(index, generation);
            break;
        }
    }
    ReleaseSRWLockExclusive(&g_lock);
    return token;
}

/* S-653: A handle token is a 32-bit value (so it fits an interpreter I32/U32 variable), which makes it
   numerically indistinguishable from a real user-mode address in 0x40000000..0x7FFFFFFF.  The old rule
   ("every value with the tag bits is a token") rejected genuine pointers (VARPTR, heap addresses) as
   "stale or invalid pointer handle token" whenever the process happened to place memory in that band.
   A PTR argument is therefore classified by looking at the handle table:
     - the value names a LIVE handle (slot in use, same generation)         -> TOKEN: use the registered pointer
     - not live, but the address is committed memory in this process         -> RAW:   pass the value through
     - not live, not committed memory, and the slot was handed out before     -> STALE: the token was released
     - anything else                                                          -> RAW:   pass the value through
   The only remaining ambiguity is a real address numerically equal to a currently LIVE token, which resolves
   in favour of the token. */
static int address_is_committed(uint64_t value) {
    MEMORY_BASIC_INFORMATION info;
    if (VirtualQuery((LPCVOID)(uintptr_t)value, &info, sizeof(info)) != sizeof(info)) return 0;
    return info.State == MEM_COMMIT;
}

static void unpin_handle(uxffi_handle_pin pin) {
    void *owned_ptr = NULL;
    AcquireSRWLockExclusive(&g_lock);
    if (pin.index > 0 && pin.index < UXFFI_HANDLE_CAPACITY &&
        g_handles[pin.index].generation == pin.generation && g_handles[pin.index].pins > 0) {
        --g_handles[pin.index].pins;
        if (g_handles[pin.index].pins == 0 && !g_handles[pin.index].live) {
            if (g_handles[pin.index].owned) {
                owned_ptr = g_handles[pin.index].ptr;
                if (owned_ptr && g_owned_buffers > 0) --g_owned_buffers;
            }
            g_handles[pin.index].ptr = NULL;
            g_handles[pin.index].owned = 0;
        }
    }
    ReleaseSRWLockExclusive(&g_lock);
    if (owned_ptr) free(owned_ptr);
}

static void unpin_call_handles(uxffi_handle_pin *pins, int pin_count) {
    for (int i = 0; i < pin_count; ++i) unpin_handle(pins[i]);
}

static int memory_region_is_readable(const MEMORY_BASIC_INFORMATION *info) {
    DWORD protect;
    if (!info || info->State != MEM_COMMIT) return 0;
    protect = info->Protect;
    if ((protect & PAGE_GUARD) != 0 || (protect & PAGE_NOACCESS) != 0) return 0;
    return 1;
}

/* Snapshot a foreign C string while the exporting DLL call is still serialized.
   ReadProcessMemory avoids an access violation if a DLL returns an invalid pointer. */
static char *duplicate_bounded_string(const char *source) {
    char *copy;
    size_t capacity = 256u;
    size_t length = 0u;
    HANDLE process;
    if (!source) return NULL;
    copy = (char *)malloc(capacity);
    if (!copy) return NULL;
    process = GetCurrentProcess();

    while (length < UXFFI_MAX_STRING_BYTES) {
        MEMORY_BASIC_INFORMATION info;
        const char *cursor = source + length;
        uintptr_t region_end;
        size_t available;
        size_t chunk;
        SIZE_T bytes_read = 0;
        void *zero;

        if (VirtualQuery(cursor, &info, sizeof(info)) != sizeof(info) || !memory_region_is_readable(&info)) {
            free(copy);
            return NULL;
        }
        region_end = (uintptr_t)info.BaseAddress + info.RegionSize;
        if (region_end <= (uintptr_t)cursor) {
            free(copy);
            return NULL;
        }
        available = (size_t)(region_end - (uintptr_t)cursor);
        chunk = available;
        if (chunk > 65536u) chunk = 65536u;
        if (chunk > UXFFI_MAX_STRING_BYTES - length) chunk = UXFFI_MAX_STRING_BYTES - length;
        if (chunk == 0u) {
            free(copy);
            return NULL;
        }
        if (length + chunk + 1u > capacity) {
            size_t new_capacity = capacity;
            char *grown;
            while (new_capacity < length + chunk + 1u) {
                if (new_capacity >= UXFFI_MAX_STRING_BYTES / 2u) {
                    new_capacity = UXFFI_MAX_STRING_BYTES + 1u;
                    break;
                }
                new_capacity *= 2u;
            }
            grown = (char *)realloc(copy, new_capacity);
            if (!grown) {
                free(copy);
                return NULL;
            }
            copy = grown;
            capacity = new_capacity;
        }
        if (!ReadProcessMemory(process, cursor, copy + length, chunk, &bytes_read) || bytes_read == 0u) {
            free(copy);
            return NULL;
        }
        zero = memchr(copy + length, '\0', (size_t)bytes_read);
        if (zero) {
            size_t final_length = (size_t)((char *)zero - copy);
            copy[final_length] = '\0';
            return copy;
        }
        length += (size_t)bytes_read;
    }

    free(copy);
    return NULL;
}

static int string_token_length_locked(uint32_t token, size_t *length_out) {
    uint32_t index;
    uint32_t generation;
    const char *source;
    size_t length = 0u;
    if (!decode_token((uint64_t)token, &index, &generation)) return 0;
    if (!g_handles[index].live || !g_handles[index].ptr || g_handles[index].generation != generation || !g_handles[index].owned) return 0;
    source = (const char *)g_handles[index].ptr;
    while (length < UXFFI_MAX_STRING_BYTES && source[length] != '\0') ++length;
    if (length >= UXFFI_MAX_STRING_BYTES) return 0;
    if (length_out) *length_out = length;
    return 1;
}

int uxffi_string_length(uint32_t token) {
    size_t length = 0u;
    int ok;
    if (token == 0u) return 1;
    AcquireSRWLockShared(&g_lock);
    ok = string_token_length_locked(token, &length);
    ReleaseSRWLockShared(&g_lock);
    if (!ok || length >= (size_t)INT_MAX) return 0;
    return (int)(length + 1u);
}

static int release_token(uint32_t token);

int uxffi_copy_string(uint32_t token, char *out_text, int out_capacity) {
    size_t length = 0u;
    int ok;
    if (!out_text || out_capacity <= 0) return 0;
    out_text[0] = '\0';
    if (token == 0u) return 1;

    AcquireSRWLockShared(&g_lock);
    ok = string_token_length_locked(token, &length);
    if (ok && (size_t)out_capacity > length) {
        memcpy(out_text, g_handles[token & UXFFI_HANDLE_INDEX_MASK].ptr, length + 1u);
    } else {
        ok = 0;
    }
    ReleaseSRWLockShared(&g_lock);
    if (!ok) return 0;
    release_token(token);
    return 1;
}

static int release_token(uint32_t token) {
    uint32_t index;
    uint32_t generation;
    void *owned_ptr = NULL;
    int released = 0;
    if (!decode_token((uint64_t)token, &index, &generation)) return 0;
    AcquireSRWLockExclusive(&g_lock);
    if (g_handles[index].live && g_handles[index].ptr && g_handles[index].generation == generation) {
        g_handles[index].live = 0;
        if (g_handles[index].pins == 0) {
            if (g_handles[index].owned) {
                owned_ptr = g_handles[index].ptr;
                if (owned_ptr && g_owned_buffers > 0) --g_owned_buffers;
            }
            g_handles[index].ptr = NULL;
            g_handles[index].owned = 0;
        }
        released = 1;
    }
    ReleaseSRWLockExclusive(&g_lock);
    if (owned_ptr) free(owned_ptr);
    return released;
}

static void sqlite_dispose(sqlite_resource *r) {
    if (!r->parent) {
        for (unsigned i = 1; i < UXFFI_HANDLE_CAPACITY; ++i)
            if (g_sqlite[i].parent == r->token) sqlite_dispose(&g_sqlite[i]);
    }
    release_token(r->token);
    r->drop((uint64_t)(uintptr_t)r->ptr);
    memset(r, 0, sizeof(*r));
    --g_sqlite_count;
}

static void sqlite_dispose_all(void) {
    for (unsigned i = 1; i < UXFFI_HANDLE_CAPACITY && g_sqlite_count; ++i)
        if (g_sqlite[i].token) sqlite_dispose(&g_sqlite[i]);
}

int uxffi_release_handle(uint32_t token) {
    uint32_t index, generation;
    if (!decode_token(token, &index, &generation)) return 0;
    AcquireSRWLockExclusive(&g_sqlite_lock);
    int released = 1;
    if (g_sqlite[index].token == token) sqlite_dispose(&g_sqlite[index]);
    else released = release_token(token);
    ReleaseSRWLockExclusive(&g_sqlite_lock);
    return released;
}

static void invalidate_handles_locked(void **free_ptrs, size_t *free_count) {
    if (free_count) *free_count = 0;
    for (uint32_t i = 1; i < UXFFI_HANDLE_CAPACITY; ++i) {
        uxffi_handle_entry *entry = &g_handles[i];
        entry->live = 0;
        if (!entry->ptr || entry->pins != 0) continue;
        if (entry->owned) {
            if (free_ptrs && free_count) {
                free_ptrs[*free_count] = entry->ptr;
                ++*free_count;
            } else {
                free(entry->ptr);
            }
            if (g_owned_buffers > 0) --g_owned_buffers;
        }
        entry->ptr = NULL;
        entry->owned = 0;
    }
    g_next_handle = 1;
}

static void free_invalidated_handle_buffers(void **free_ptrs, size_t free_count) {
    for (size_t i = 0; i < free_count; ++i) free(free_ptrs[i]);
    free(free_ptrs);
}

void uxffi_clear_handles(void) {
    void **free_ptrs = (void **)malloc((size_t)UXFFI_HANDLE_CAPACITY * sizeof(void *));
    size_t free_count = 0;
    AcquireSRWLockExclusive(&g_sqlite_lock);
    sqlite_dispose_all();
    AcquireSRWLockExclusive(&g_lock);
    invalidate_handles_locked(free_ptrs, &free_count);
    ReleaseSRWLockExclusive(&g_lock);
    ReleaseSRWLockExclusive(&g_sqlite_lock);
    free_invalidated_handle_buffers(free_ptrs, free_count);
}

void uxffi_shutdown(void) {
    HMODULE modules[UXFFI_MODULE_CAPACITY];
    int module_count = 0;
    int start_unload = 0;
    void **free_ptrs = (void **)malloc((size_t)UXFFI_HANDLE_CAPACITY * sizeof(void *));
    size_t free_count = 0;
    AcquireSRWLockExclusive(&g_sqlite_lock);
    sqlite_dispose_all();
    AcquireSRWLockExclusive(&g_lock);
    g_closing = 1;
    invalidate_handles_locked(free_ptrs, &free_count);
    module_count = detach_modules_if_drained_locked(modules, &start_unload);
    ReleaseSRWLockExclusive(&g_lock);
    ReleaseSRWLockExclusive(&g_sqlite_lock);
    free_invalidated_handle_buffers(free_ptrs, free_count);
    if (start_unload) finish_deferred_unload(modules, module_count);
}

int uxffi_version(void) { return UXFFI_API_VERSION; }
int uxffi_max_args(void) { return UXFFI_MAX_ARGS; }

static ffi_type *kind_to_ffi_type(int kind) {
    switch (kind) {
        case UXFFI_I32: return &ffi_type_sint32;
        case UXFFI_U32: return &ffi_type_uint32;
        case UXFFI_I64: return &ffi_type_sint64;
        case UXFFI_U64: return &ffi_type_uint64;
        case UXFFI_F64: return &ffi_type_double;
        case UXFFI_PTR:
        case UXFFI_STRPTR: return &ffi_type_pointer;
        case UXFFI_VOID: return &ffi_type_void;
        default: return NULL;
    }
}

static int release_like_symbol(const char *symbol) {
    size_t n = strlen(symbol);
    const char *suffixes[] = {"_free", "_destroy", "_release", "_close"};
    for (size_t i = 0; i < sizeof(suffixes) / sizeof(suffixes[0]); ++i) {
        size_t m = strlen(suffixes[i]);
        if (n >= m && _stricmp(symbol + n - m, suffixes[i]) == 0) return 1;
    }
    return _stricmp(symbol, "free") == 0 || _stricmp(symbol, "close") == 0;
}

int uxffi_invoke10(
    const char *dll_name, const char *symbol_name, int return_kind, int arg_count,
    const int *arg_kinds, const uint64_t *arg_u64, const double *arg_f64,
    uint64_t *return_u64, double *return_f64, char *error_text, int error_capacity
) {
    HMODULE module = NULL;
    FARPROC proc = NULL;
    ffi_type *ret_type = NULL;
    ffi_type *arg_types[UXFFI_MAX_ARGS];
    void *arg_values[UXFFI_MAX_ARGS];
    int32_t values_i32[UXFFI_MAX_ARGS];
    uint32_t values_u32[UXFFI_MAX_ARGS];
    int64_t values_i64[UXFFI_MAX_ARGS];
    uint64_t values_u64[UXFFI_MAX_ARGS];
    double values_f64[UXFFI_MAX_ARGS];
    void *values_ptr[UXFFI_MAX_ARGS];
    ffi_cif cif;
    union { int32_t i32; uint32_t u32; int64_t i64; uint64_t u64; double f64; void *ptr; } result;
    int lock_string_call = 0;
    int closing = 0;
    int succeeded = 0;
    int pin_count = 0;
    int pin_failure = 0;
    uxffi_handle_pin pins[UXFFI_MAX_ARGS];
    int pointer_needs_validation[UXFFI_MAX_ARGS] = {0};
    int pointer_was_token[UXFFI_MAX_ARGS] = {0};
    int sqlite_locked = 0;
    sqlite_drop_fn drop = NULL;
    uint32_t parent = 0;

    if (return_u64) *return_u64 = 0;
    if (return_f64) *return_f64 = 0.0;
    if (error_text && error_capacity > 0) error_text[0] = '\0';
    if (!dll_name || !*dll_name || !symbol_name || !*symbol_name) {
        set_error(error_text, error_capacity, "dll or symbol is empty");
        return 0;
    }
    if (arg_count < 0 || arg_count > UXFFI_MAX_ARGS) {
        set_error(error_text, error_capacity, "argument count exceeds ABI10");
        return 0;
    }
    if (arg_count > 0 && (!arg_kinds || !arg_u64 || !arg_f64)) {
        set_error(error_text, error_capacity, "argument arrays are missing");
        return 0;
    }

    ret_type = kind_to_ffi_type(return_kind);
    if (!ret_type) {
        set_error(error_text, error_capacity, "invalid return kind");
        goto cleanup;
    }

    for (int i = 0; i < arg_count; ++i) {
        int kind = arg_kinds[i];
        arg_types[i] = kind_to_ffi_type(kind);
        if (!arg_types[i] || kind == UXFFI_VOID) {
            set_error(error_text, error_capacity, "invalid argument kind");
            goto cleanup;
        }
        switch (kind) {
            case UXFFI_I32: values_i32[i] = (int32_t)arg_u64[i]; arg_values[i] = &values_i32[i]; break;
            case UXFFI_U32: values_u32[i] = (uint32_t)arg_u64[i]; arg_values[i] = &values_u32[i]; break;
            case UXFFI_I64: values_i64[i] = (int64_t)arg_u64[i]; arg_values[i] = &values_i64[i]; break;
            case UXFFI_U64: values_u64[i] = arg_u64[i]; arg_values[i] = &values_u64[i]; break;
            case UXFFI_F64: values_f64[i] = arg_f64[i]; arg_values[i] = &values_f64[i]; break;
            case UXFFI_PTR:
                values_ptr[i] = (void *)(uintptr_t)arg_u64[i];
                arg_values[i] = &values_ptr[i];
                break;
            case UXFFI_STRPTR: values_ptr[i] = (void *)(uintptr_t)arg_u64[i]; arg_values[i] = &values_ptr[i]; break;
            default: set_error(error_text, error_capacity, "unsupported argument kind"); goto cleanup;
        }
    }

    if (ffi_prep_cif(&cif, FFI_DEFAULT_ABI, (unsigned int)arg_count, ret_type, arg_types) != FFI_OK) {
        set_error(error_text, error_capacity, "ffi_prep_cif failed");
        goto cleanup;
    }

#ifdef __linux__
    proc = uxffi_posix_builtin(dll_name, symbol_name, return_kind, arg_count, arg_kinds);
    if (proc) dll_name = "libc.so.6";
#endif
    int sqlite_call = !_stricmp(module_basename(dll_name), "uxsqlite.dll");
    if (sqlite_call) {
        AcquireSRWLockExclusive(&g_sqlite_lock);
        sqlite_locked = 1;
    }
    module = acquire_cached_module(dll_name, &closing, arg_count, arg_kinds, arg_u64,
        values_ptr, pins, &pin_count, pointer_needs_validation, pointer_was_token, &pin_failure);
    if (!module) {
        if (pin_failure) set_error(error_text, error_capacity, "pointer handle pin count is exhausted");
        else if (closing) set_error(error_text, error_capacity, "FFI bridge is shutting down");
#ifdef _WIN32
        else set_error(error_text, error_capacity, "LoadLibraryA failed or module cache is full");
#else
        else if (!strcasecmp(dll_name, "kernel32.dll") || !strcasecmp(dll_name, "user32.dll"))
            set_error(error_text, error_capacity, "Win32 API unavailable on Linux; use Windows x64 or a POSIX library");
        else set_error(error_text, error_capacity, "dlopen failed or module cache is full");
#endif
        goto cleanup;
    }
    for (int i = 0; i < arg_count; ++i) {
        if (arg_kinds[i] == UXFFI_PTR && pointer_needs_validation[i] && !address_is_committed(arg_u64[i])) {
            set_error(error_text, error_capacity, "stale or invalid pointer handle token");
            goto cleanup;
        }
    }
    if (!call_optional_freebasic_ready(module, dll_name)) {
        set_error(error_text, error_capacity, "required uxfb_runtime_ready export is missing or returned failure");
        goto cleanup;
    }
    if (!proc) proc = GetProcAddress(module, symbol_name);
    if (!proc) {
        set_error(error_text, error_capacity, "GetProcAddress failed");
        goto cleanup;
    }

    if (sqlite_call) {
        int prepare = !strcmp(symbol_name, "uxsqlite_prepare");
        int open_db = !strcmp(symbol_name, "uxsqlite_open") || !strcmp(symbol_name, "uxsqlite_open_memory");
        int close_db = !strcmp(symbol_name, "uxsqlite_close");
        int finalize = !strcmp(symbol_name, "uxsqlite_stmt_finalize");
        if (arg_count && arg_kinds[0] == UXFFI_PTR && arg_u64[0]) {
            uint32_t tok = (uint32_t)arg_u64[0];
            int is_stmt = finalize || !strncmp(symbol_name, "uxsqlite_bind_", 14) ||
                !strncmp(symbol_name, "uxsqlite_column_", 16) || !strcmp(symbol_name, "uxsqlite_step") ||
                !strcmp(symbol_name, "uxsqlite_reset");
            if (!pointer_was_token[0] || g_sqlite[tok & UXFFI_HANDLE_INDEX_MASK].token != tok ||
                !!g_sqlite[tok & UXFFI_HANDLE_INDEX_MASK].parent != is_stmt) {
                set_error(error_text, error_capacity, "invalid SQLite resource type");
                goto cleanup;
            }
            if (close_db || finalize) {
                sqlite_dispose(&g_sqlite[tok & UXFFI_HANDLE_INDEX_MASK]);
                succeeded = 1;
                goto cleanup;
            }
            if (prepare) parent = tok;
        }
        if (prepare || open_db) {
            drop = (sqlite_drop_fn)GetProcAddress(module, prepare ? "uxsqlite_stmt_finalize" : "uxsqlite_close");
            if (!drop || return_kind != UXFFI_PTR || !return_u64 || (prepare && !parent) ||
                g_sqlite_count >= UXFFI_SQLITE_QUOTA) {
                set_error(error_text, error_capacity, "SQLite resource contract or quota");
                goto cleanup;
            }
        }
    }

    memset(&result, 0, sizeof(result));

    lock_string_call = (return_kind == UXFFI_STRPTR || is_required_freebasic_module(dll_name));
    if (lock_string_call) AcquireSRWLockExclusive(&g_string_call_lock);
    ffi_call(&cif, FFI_FN(proc), return_kind == UXFFI_VOID ? NULL : &result, arg_values);

    switch (return_kind) {
        case UXFFI_VOID: break;
        case UXFFI_I32: if (return_u64) *return_u64 = (uint64_t)(int64_t)result.i32; break;
        case UXFFI_U32: if (return_u64) *return_u64 = result.u32; break;
        case UXFFI_I64: if (return_u64) *return_u64 = (uint64_t)result.i64; break;
        case UXFFI_U64: if (return_u64) *return_u64 = result.u64; break;
        case UXFFI_F64: if (return_f64) *return_f64 = result.f64; break;
        case UXFFI_PTR: {
            uint32_t token = store_handle(result.ptr, 0);
            if (drop && result.ptr) {
                if (!token) drop((uint64_t)(uintptr_t)result.ptr);
                else {
                    g_sqlite[token & UXFFI_HANDLE_INDEX_MASK] = (sqlite_resource){token, parent, result.ptr, drop};
                    ++g_sqlite_count;
                }
            }
            if (result.ptr && token == 0) {
                set_error(error_text, error_capacity, "interpreter handle table is full or FFI bridge is shutting down");
                goto cleanup;
            }
            if (return_u64) *return_u64 = token;
            break;
        }
        case UXFFI_STRPTR: {
            char *copy = duplicate_bounded_string((const char *)result.ptr);
            uint32_t token = 0;
            if (result.ptr && !copy) {
                set_error(error_text, error_capacity, "STRPTR result is invalid, too long, or out of memory");
                goto cleanup;
            }
            if (copy) token = store_handle(copy, 1);
            if (copy && token == 0) {
                free(copy);
                set_error(error_text, error_capacity, "interpreter handle table is full or FFI bridge is shutting down");
                goto cleanup;
            }
            if (return_u64) *return_u64 = token;
            break;
        }
        default: break;
    }
    if (release_like_symbol(symbol_name)) {
        /* Destructors in the standard library consume their first PTR handle.
           Do not invalidate unrelated/buffer pointer arguments. */
        for (int i = 0; i < arg_count; ++i) {
            uint32_t index;
            uint32_t generation;
            if (arg_kinds[i] == UXFFI_PTR && pointer_was_token[i] && decode_token(arg_u64[i], &index, &generation) &&
                release_token((uint32_t)arg_u64[i])) {
                (void)index;
                (void)generation;
                break;
            }
        }
    }
    succeeded = 1;

cleanup:
    if (lock_string_call) ReleaseSRWLockExclusive(&g_string_call_lock);
    unpin_call_handles(pins, pin_count);
    if (module) release_module_lease(module);
    if (sqlite_locked) ReleaseSRWLockExclusive(&g_sqlite_lock);
    return succeeded;
}

#ifdef UXFFI_TEST_PROBE
#ifdef _WIN32
#define UXFFI_TEST_API __declspec(dllexport)
#else
#define UXFFI_TEST_API
#endif

/* These observability hooks exist only in the test-built bridge. They are not
   declared in the public header and are absent from normal production builds. */
UXFFI_TEST_API uint64_t uxffi_probe_active_calls(void) {
    uint64_t count = 0;
    AcquireSRWLockShared(&g_lock);
    for (int i = 0; i < g_module_count; ++i) count += g_modules[i].active_calls;
    ReleaseSRWLockShared(&g_lock);
    return count;
}

UXFFI_TEST_API uint64_t uxffi_probe_handle_pins(uint32_t token) {
    uint32_t index;
    uint32_t generation;
    uint64_t count = 0;
    if (!decode_token((uint64_t)token, &index, &generation)) return 0;
    AcquireSRWLockShared(&g_lock);
    if (g_handles[index].ptr && g_handles[index].generation == generation) count = g_handles[index].pins;
    ReleaseSRWLockShared(&g_lock);
    return count;
}

UXFFI_TEST_API uint64_t uxffi_probe_retired_handles(void) {
    uint64_t count = 0;
    AcquireSRWLockShared(&g_lock);
    for (uint32_t i = 1; i < UXFFI_HANDLE_CAPACITY; ++i) {
        if (g_handles[i].ptr && !g_handles[i].live && g_handles[i].pins > 0) ++count;
    }
    ReleaseSRWLockShared(&g_lock);
    return count;
}

UXFFI_TEST_API uint64_t uxffi_probe_owned_buffers(void) {
    uint64_t count;
    AcquireSRWLockShared(&g_lock);
    count = g_owned_buffers;
    ReleaseSRWLockShared(&g_lock);
    return count;
}
#endif
