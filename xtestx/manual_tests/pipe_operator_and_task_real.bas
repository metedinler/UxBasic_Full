FUNCTION Twice(BYVAL value AS I32) AS I32
    RETURN value * 2
END FUNCTION

PIPE Pump value AS I32
    OUTPUT = value + 2
END PIPE

SLOT
    PumpSlot 9 ON PIPE Pump
END SLOT

MAIN
    DIM functionResult AS I32
    DIM pipeResult AS I32

    functionResult = 21 |> Twice
    pipeResult = 5 |> Pump

    ASSERT functionResult = 42
    ASSERT pipeResult = 7

    TRIGGER Pump, 8
    ASSERT OUTPUT = 10
    PRINT "PASS_PIPE_OPERATOR_TASK"
END MAIN
