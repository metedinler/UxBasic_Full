DECLARE FUNCTION Beep LIB "kernel32.dll" ALIAS "Beep" (freq AS I32, dur AS I32) AS I32
CALL(DLL, "kernel32.dll", "Beep", 750, 10)
CALL(API, "kernel32.dll", "Sleep", VOID, STDCALL, 1)
PRINT "FFI43"
