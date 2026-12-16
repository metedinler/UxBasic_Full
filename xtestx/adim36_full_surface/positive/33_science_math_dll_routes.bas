INCLUDE "tests/adim36_full_surface/includes/science_routes.uxbh"
CALL(DLL, "uxstats.dll", "ux_mean_f64", F64, CDECL, 0, 0)
PRINT "SCIENCE_MATH_ROUTE"
