DIM value AS U8

MAIN
    value = U8(128)
    ASSERT (value SHR 1) = 64
    value >>= 1
    ASSERT value = 64
    PRINT "PASS_UNSIGNED_SHIFT_COMPOUND"
END MAIN
