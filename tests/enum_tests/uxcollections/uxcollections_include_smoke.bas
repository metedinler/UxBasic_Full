INCLUDE "include/modules/uxcollections.uxmh"

MAIN
    DIM handle AS U64
    handle = uxcollections.ListNew()
    ASSERT handle <> 0
    uxcollections.ListPushF64(handle, 1.5)
    uxcollections.ListPushF64(handle, 2.5)
    ASSERT uxcollections.ListCount(handle) = 2
    ASSERT ABS(uxcollections.ListGetF64(handle, 0) - 1.5) < 0.000001
    uxcollections.ListFree(handle)
    PRINT "PASS_UXCOLLECTIONS_ENUM"
END MAIN
