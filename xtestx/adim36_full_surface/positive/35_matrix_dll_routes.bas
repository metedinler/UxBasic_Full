INCLUDE "tests/adim36_full_surface/includes/science_routes.uxbh"
CALL(DLL, "uxmatrix.dll", "ux_matmul_f64", I32, CDECL, 0, 0, 0, 0)
PRINT "MATRIX_ROUTE"
