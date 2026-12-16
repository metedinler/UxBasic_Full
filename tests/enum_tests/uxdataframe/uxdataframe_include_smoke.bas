INCLUDE "include/modules/uxdataframe.uxmh"

MAIN
    ASSERT uxdataframe.RuntimeVersion() = 1
    ASSERT uxdataframe.DuckDBAvailable() = 1
    ASSERT LEN(uxdataframe.DuckDBVersion()) > 0
    PRINT "PASS_UXDATAFRAME_ENUM"
END MAIN
