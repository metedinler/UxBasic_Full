DECLARE FUNCTION ux_stddev_f64 LIB "uxstats2.dll" ALIAS "ux_stddev_f64" (BYVAL dataPtr AS PTR, BYVAL n AS I32) AS F64
CALL(DLL, "uxstats2.dll", "ux_stddev_f64", F64, CDECL, 0, 0)
PRINT "STATS2_ROUTE"
