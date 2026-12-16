' CALL_DLL_AST_STRICT
DECLARE FUNCTION ux_mean_f64 LIB "uxstats.dll" ALIAS "ux_mean_f64" (BYVAL dataPtr AS PTR, BYVAL n AS I32) AS F64
CALL(DLL, "uxstats.dll", "ux_mean_f64", F64, CDECL, 0, 0)
PRINT "DLL-CALL"
