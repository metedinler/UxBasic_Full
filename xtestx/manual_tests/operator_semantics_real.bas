DIM calls AS I32

FUNCTION Touch() AS I32
    calls = calls + 1
    RETURN 1
END FUNCTION

MAIN
    calls = 0

    ASSERT (0 ANDALSO Touch()) = 0
    ASSERT calls = 0
    ASSERT (1 ORELSE Touch()) = -1
    ASSERT calls = 0

    ASSERT (0 && Touch()) = 0
    ASSERT calls = 0
    ASSERT (1 || Touch()) = -1
    ASSERT calls = 0

    ASSERT (1 ANDALSO Touch()) = -1
    ASSERT calls = 1
    ASSERT (0 ORELSE Touch()) = -1
    ASSERT calls = 2

    ASSERT (12 AND 5) = 4
    ASSERT (12 OR 5) = 13
    ASSERT (12 XOR 5) = 9
    ASSERT (NOT 5) = -6
    ASSERT (~5) = -6

    ASSERT (1 = 1) = -1
    ASSERT (1 <> 1) = 0
    ASSERT (!0) = -1
    ASSERT (!1) = 0

    ASSERT (TRUE AND FALSE) = 0
    ASSERT (TRUE OR FALSE) = -1
    ASSERT (TRUE XOR FALSE) = -1
    ASSERT (NOT TRUE) = 0
    ASSERT (NOT FALSE) = -1

    PRINT "PASS_OPERATOR_SEMANTICS"
END MAIN
