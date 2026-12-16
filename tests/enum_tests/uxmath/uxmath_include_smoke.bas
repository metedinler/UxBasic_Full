INCLUDE "libs/uxmath/uxmath.bas"

PRINT UXMATH_Version()

p = UXMATH_VecCreate(4)
UXMATH_VecPush(p, 1.0)
UXMATH_VecPush(p, 2.0)
UXMATH_VecPush(p, 3.0)

PRINT UXMATH_PolyEval(p, 2.0)
PRINT UXMATH_PolyDerivativeEval(p, 2.0)
PRINT UXMATH_PolyIntegralEval(p, 0.0, 1.0)
PRINT UXMATH_Sigmoid(0.0)
PRINT UXMATH_ODE_RK4_Logistic(1.0, 0.5, 100.0, 0.0, 10.0, 100)

UXMATH_VecFree(p)
