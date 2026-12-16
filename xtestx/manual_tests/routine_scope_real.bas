DIM globalValue AS I32
DIM shadowedValue AS I32

FUNCTION UpdateGlobal() AS I32
    globalValue = globalValue + 1
    RETURN globalValue
END FUNCTION

FUNCTION KeepLocal(BYVAL shadowedValue AS I32) AS I32
    DIM localValue AS I32
    localValue = shadowedValue + 5
    shadowedValue = 99
    RETURN localValue
END FUNCTION

MAIN
    globalValue = 10
    shadowedValue = 7
    ASSERT UpdateGlobal() = 11
    ASSERT globalValue = 11
    ASSERT KeepLocal(20) = 25
    ASSERT shadowedValue = 7
    PRINT "PASS_ROUTINE_SCOPE"
END MAIN
