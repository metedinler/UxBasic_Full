' Expected: FFI_SIGNATURE_ERROR
CALL(DLL, "x.dll", "bad", (I32,XYZ)->I32, CDECL, 1)
