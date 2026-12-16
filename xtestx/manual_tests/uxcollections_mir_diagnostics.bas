INCLUDE "include/modules/uxcollections.uxbh"

MAIN
    DIM handle AS U64

    PRINT "VERSION="; uxcollections.Version()

    handle = uxcollections.ListNew()
    PRINT "LIST_HANDLE="; handle
    uxcollections.ListPushF64(handle, 1.5)
    uxcollections.ListPushF64(handle, 2.5)
    PRINT "LIST_COUNT="; uxcollections.ListCount(handle)
    PRINT "LIST_VALUE="; uxcollections.ListGetF64(handle, 0)
    uxcollections.ListFree(handle)

    handle = uxcollections.StackNew()
    uxcollections.StackPushF64(handle, 7.0)
    PRINT "STACK_VALUE="; uxcollections.StackPopF64(handle)
    uxcollections.StackFree(handle)

    handle = uxcollections.DictNew()
    uxcollections.DictSetF64(handle, "mean", 12.5)
    PRINT "DICT_HAS="; uxcollections.DictHas(handle, "mean")
    PRINT "DICT_VALUE="; uxcollections.DictGetF64(handle, "mean")
    uxcollections.DictFree(handle)
END MAIN
