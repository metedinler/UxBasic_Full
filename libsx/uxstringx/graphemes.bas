' Unicode 17. Positive distances move input clusters towards larger indices.
NAMESPACE StringX
    FUNCTION MoveClusters(srcText AS STRING, distance AS I64, wrapping AS BOOLEAN, padding AS STRING) AS STRING
        IF NOT wrapping THEN
            IF LEN(GRAPHEME, padding) <> 1 THEN THROW "UXB_GRAPHEME_FILL"
        END IF
        DIM span AS I64 = LEN(GRAPHEME, srcText)
        IF span = 0 THEN RETURN srcText
        DIM amount AS I64 = distance
        IF wrapping THEN
            amount = distance MOD span
        ELSE
            IF distance > span THEN amount = span
            IF distance < -span THEN amount = -span
        END IF
        IF amount = 0 THEN RETURN srcText
        DIM splitAt AS I64 = span - amount
        IF amount < 0 THEN splitAt = -amount
        DIM earlier AS STRING = ""
        DIM later AS STRING = ""
        DIM cluster AS STRING = ""
        DIM point AS STRING
        DIM ordinal AS I64 = 0
        FOR EACH point IN srcText
            DIM joined AS STRING = cluster + point
            IF LEN(GRAPHEME, joined) > 1 THEN
                ordinal = ordinal + 1
                cluster = point
            ELSE
                cluster = joined
            END IF
            IF ordinal < splitAt THEN
                earlier = earlier + point
            ELSE
                later = later + point
            END IF
        NEXT
        IF wrapping THEN RETURN later + earlier
        DIM fillText AS STRING = ""
        DIM slots AS I64 = amount
        IF amount < 0 THEN slots = -amount
        DIM i AS I64
        FOR i = 1 TO slots
            fillText = fillText + padding
        NEXT i
        IF amount > 0 THEN RETURN fillText + earlier
        RETURN later + fillText
    END FUNCTION

    FUNCTION RollGraphemes(srcText AS STRING, distance AS I64) AS STRING
        RETURN StringX.MoveClusters(srcText, distance, TRUE, "")
    END FUNCTION

    FUNCTION ShiftGraphemes(srcText AS STRING, distance AS I64, padding AS STRING) AS STRING
        RETURN StringX.MoveClusters(srcText, distance, FALSE, padding)
    END FUNCTION
END NAMESPACE
