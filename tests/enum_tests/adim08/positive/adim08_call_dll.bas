CALL(DLL, "kernel32.dll", "Beep", "U32,U32->I32", 440, 100)
CALL(API, "user32.dll", "MessageBoxA", "PTR,STRPTR,STRPTR,U32->I32", 0, "hi", "uxb", 0)
