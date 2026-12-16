' Sleep(1 ms) maps to usleep(1000 microseconds).
CALL(DLL, "libc.so.6", "usleep", I32, CDECL, 1000)
CALL(API, "libc.so.6", "usleep", I32, CDECL, 1000)
