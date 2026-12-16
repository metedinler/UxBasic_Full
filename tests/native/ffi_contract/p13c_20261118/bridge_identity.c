#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdio.h>
#include <string.h>

__declspec(dllexport) const char *p13c_loaded_bridge(void) {
    static char result[32768];
    HMODULE bridge = GetModuleHandleA("uxffi.dll");
    char name[32000] = {0};
    if (!bridge || !GetModuleFileNameA(bridge, name, sizeof(name))) return "NO_BRIDGE";
    FARPROC proc = GetProcAddress(bridge, "uxffi_version");
    int (__cdecl *version)(void);
    if (!proc || sizeof(version) != sizeof(proc)) return "NO_VERSION";
    memcpy(&version, &proc, sizeof(version));
    snprintf(result, sizeof(result), "%s|%d", name, version());
    return result;
}
