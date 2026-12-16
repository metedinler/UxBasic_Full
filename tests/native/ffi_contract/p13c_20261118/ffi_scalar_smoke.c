/* Native host avoids Python's preloaded, differently built libffi-8.dll. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

typedef int (__cdecl *invoke_fn)(const char *, const char *, int, int,
    const int *, const uint64_t *, const double *, uint64_t *, double *, char *, int);

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    HMODULE bridge = LoadLibraryA(argv[1]);
    if (!bridge) { fprintf(stderr, "bridge load error=%lu\n", GetLastError()); return 2; }
    FARPROC proc = GetProcAddress(bridge, "uxffi_invoke10");
    invoke_fn invoke;
    if (!proc || sizeof(invoke) != sizeof(proc)) return 2;
    memcpy(&invoke, &proc, sizeof(invoke));
    int kinds[] = {1}; /* UXFFI_I32; ABI enum is unchanged. */
    uint64_t integers[] = {7}, out_int = 0;
    double floats[] = {0.0}, out_float = 0.0;
    char error[512] = {0};
    int ok = invoke(argv[2], "uxb_test_half", 5, 1, kinds, integers, floats,
                    &out_int, &out_float, error, sizeof(error)); /* UXFFI_F64 */
    printf("OK=%d HALF=%.17g ERROR=%s\n", ok, out_float, error);
    HMODULE ffi = GetModuleHandleA("libffi-8.dll");
    char name[32768] = {0};
    if (ffi) GetModuleFileNameA(ffi, name, sizeof(name));
    printf("LIBFFI=%s\n", name);
    return ok && out_float == 7.5 && !error[0] ? 0 : 1;
}
