INCLUDE "libs/uxstats/uxstats.bas"

x = UXSTATS_VecCreate(8)
y = UXSTATS_VecCreate(8)

UXSTATS_VecPush(x, 1.0)
UXSTATS_VecPush(y, 2.0)
UXSTATS_VecPush(x, 2.0)
UXSTATS_VecPush(y, 4.0)
UXSTATS_VecPush(x, 3.0)
UXSTATS_VecPush(y, 6.0)
UXSTATS_VecPush(x, 4.0)
UXSTATS_VecPush(y, 8.0)

PRINT UXSTATS_Correlation(x, y)
PRINT UXSTATS_RegressionSlope(x, y)
PRINT UXSTATS_RegressionIntercept(x, y)
PRINT UXSTATS_RegressionR2(x, y)

UXSTATS_VecFree(x)
UXSTATS_VecFree(y)
