/* Test-only rendezvous DLL. Do not load with ctypes: that would pin the module
   and hide an in-flight uxffi_shutdown/FreeLibrary bug. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdint.h>
#include <string.h>

#define API __declspec(dllexport)
#define TEXT_SIZE (2u * 1024u * 1024u)
static HANDLE entered, resume_call, leaving, detached, requested;
static volatile LONG64 *observed_pointer;
static char text[TEXT_SIZE + 1];

API int p13c_configure(uint64_t a, uint64_t b, uint64_t c, uint64_t d,
                       uint64_t e, void *pointer_cell) {
    entered = (HANDLE)(uintptr_t)a;
    resume_call = (HANDLE)(uintptr_t)b;
    leaving = (HANDLE)(uintptr_t)c;
    detached = (HANDLE)(uintptr_t)d;
    requested = (HANDLE)(uintptr_t)e;
    observed_pointer = (volatile LONG64 *)pointer_cell;
    return entered && resume_call && leaving && detached && requested && observed_pointer;
}

API const char *p13c_text(int fill_byte) {
    memset(text, fill_byte, TEXT_SIZE);
    text[TEXT_SIZE] = 0;
    return text;
}

API int p13c_read_blocked(const void *pointer, int expected_byte, uint64_t length) {
    unsigned char chunk[4096];
    uint64_t offset = 0;
    int result = 1;
    if (!observed_pointer) return -1;
    InterlockedExchange64(observed_pointer, (LONG64)(uintptr_t)pointer);
    SetEvent(entered);
    if (WaitForSingleObject(resume_call, 10000) != WAIT_OBJECT_0) result = -2;
    if (WaitForSingleObject(requested, 0) != WAIT_OBJECT_0) result = -3;
    /* Reading an already-freed C pointer directly is undefined behavior. The
       OS copies instead: invalid memory yields a recorded failure, not a test
       process AV. Still-committed freed memory can retain bytes; see oracle. */
    while (result == 1 && offset < length) {
        SIZE_T count = (SIZE_T)((length - offset) > sizeof(chunk) ? sizeof(chunk) : length - offset);
        SIZE_T copied = 0;
        if (!ReadProcessMemory(GetCurrentProcess(),
                (const void *)((uintptr_t)pointer + (uintptr_t)offset),
                chunk, count, &copied) || copied != count) {
            result = -4;
            break;
        }
        for (SIZE_T i = 0; i < count; ++i) {
            if (chunk[i] != (unsigned char)expected_byte) { result = -5; break; }
        }
        offset += count;
    }
    SetEvent(leaving);
    return result;
}

typedef int (__cdecl *p13c_callback)(void);
API int p13c_callback_roundtrip(const void *pointer, p13c_callback callback) {
    if (!callback || callback() != 1) return -6;
    return p13c_read_blocked(pointer, 65, TEXT_SIZE);
}

API const char *p13c_return_after_callback(p13c_callback callback) {
    if (!callback || callback() != 1) return NULL;
    return text;
}

API int p13c_same_pointer10(const void *a, const void *b, const void *c,
    const void *d, const void *e, const void *f, const void *g,
    const void *h, const void *i, const void *j) {
    return a && a == b && a == c && a == d && a == e && a == f &&
        a == g && a == h && a == i && a == j;
}

BOOL WINAPI DllMain(HINSTANCE instance, DWORD reason, LPVOID reserved) {
    (void)instance;
    if (reason == DLL_PROCESS_DETACH && reserved == NULL && detached) SetEvent(detached);
    return TRUE;
}
