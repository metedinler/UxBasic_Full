' Sleep(1 ms) maps to usleep(1000 microseconds).
DECLARE FUNCTION usleep LIB "libc.so.6" ALIAS "usleep" (BYVAL microseconds AS U32) AS I32
CALL(API, "libc.so.6", "usleep", I32, CDECL, 1000)
PRINT "POSIX_ROUTE"
