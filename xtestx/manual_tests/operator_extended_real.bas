DIM signedValue AS I32
DIM unsignedValue AS U8
DIM powValue AS I32
DIM rolValue AS I32
DIM rorValue AS I32
DIM floatValue AS F64
DIM intValue AS I32

MAIN
    signedValue = -8
    unsignedValue = U8(128)
    powValue = 2
    rolValue = 1
    rorValue = 16
    floatValue = 5
    intValue = 5

    ASSERT (5 / 2) = 2.5
    ASSERT (5 \ 2) = 2

    ASSERT (signedValue SHR 1) = -4
    ASSERT (unsignedValue SHR 1) = 64

    ASSERT (12 NAND 5) = -5
    ASSERT (12 NOR 5) = -14
    ASSERT (12 XNOR 5) = -10
    ASSERT (12 IMP 5) = -9
    ASSERT (12 CIMP 5) = -2
    ASSERT (12 NIMP 5) = 8
    ASSERT (12 NCIMP 5) = 1
    ASSERT (12 IDA 5) = 12
    ASSERT (12 IDB 5) = 5
    ASSERT (12 NOTA 5) = -13
    ASSERT (12 NOTB 5) = -6

    ASSERT (2 ** 3 ** 2) = 512
    powValue **= 3
    ASSERT powValue = 8

    rolValue ROL= 3
    ASSERT rolValue = 8
    rorValue ROR= 2
    ASSERT rorValue = 4

    signedValue >>= 1
    ASSERT signedValue = -4
    unsignedValue >>= 1
    ASSERT unsignedValue = 64

    floatValue /= 2
    ASSERT floatValue = 2.5
    intValue \= 2
    ASSERT intValue = 2

    PRINT "PASS_OPERATOR_EXTENDED"
END MAIN
