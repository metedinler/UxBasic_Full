CALL(DLL, "libc.so.6", "putchar", I32, CDECL, 7)
CALL(API, "libc.so.6", "usleep", I32, CDECL, 1000)
PRINT "FFI43"
