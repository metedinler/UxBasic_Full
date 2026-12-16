DECLARE SUB Sleep LIB "kernel32.dll" ALIAS "Sleep" (BYVAL milliseconds AS U32)
CALL(API, "kernel32.dll", "Sleep", VOID, STDCALL, 1)
PRINT "WINAPI_ROUTE"
