#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdio.h>
int wmain(int argc, wchar_t **argv) {
  SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX | SEM_NOOPENFILEERRORBOX);
  if (argc != 2) return 2;
  HMODULE module = LoadLibraryExW(argv[1], NULL, 0x00000100 | 0x00000800);
  if (!module) {
    DWORD code = GetLastError();
    const char *reason = code == 127 ? "entry point missing" : code == 126 ? "dependency missing" : "loader rejected package";
    fprintf(stderr, "[x64-build] native DLL package validation failed (win32=%lu): %s\n", code, reason);
    return 1;
  }
  FreeLibrary(module);
  return 0;
}
