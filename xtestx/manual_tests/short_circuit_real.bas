DIM calls AS I32

FUNCTION Touch() AS I32
    calls = calls + 1
    RETURN 1
END FUNCTION

MAIN
    calls = 0

    ASSERT (0 && Touch()) = 0
    ASSERT calls = 0

    ASSERT (1 || Touch()) <> 0
    ASSERT calls = 0

    ASSERT (1 && Touch()) <> 0
    ASSERT calls = 1

    ASSERT (0 || Touch()) <> 0
    ASSERT calls = 2

    PRINT "PASS_SHORT_CIRCUIT"
END MAIN
