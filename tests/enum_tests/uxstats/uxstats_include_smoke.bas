INCLUDE "libs/uxstats/uxstats.bas"

v = UXSTATS_VecCreate(8)
UXSTATS_VecPush(v, 1.0)
UXSTATS_VecPush(v, 2.0)
UXSTATS_VecPush(v, 3.0)
UXSTATS_VecPush(v, 4.0)

PRINT UXSTATS_Version()
PRINT UXSTATS_VecCount(v)
PRINT UXSTATS_Mean(v)
PRINT UXSTATS_StdDevSamp(v)
PRINT UXSTATS_Median(v)
PRINT UXSTATS_Percentile(v, 75.0)

UXSTATS_VecFree(v)
