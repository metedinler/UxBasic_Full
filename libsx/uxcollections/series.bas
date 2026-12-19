' Row-major I32 data. Positive distances move values toward higher indices.
' Always allocate a separate result, even for a zero offset or an empty list.
NAMESPACE Series
    FUNCTION Transform(dataItems AS LIST OF I32, rows AS I32, cols AS I32, distance AS I64, axis AS I32, wrapItems AS BOOLEAN, padding AS I32) AS LIST OF I32
        IF axis < -2 OR axis > 1 THEN THROW "UXB_AXIS_OUT_OF_RANGE"
        IF rows < 0 OR cols < 0 THEN THROW "UXB_SHAPE_MISMATCH"
        DIM countItems AS I64 = LISTLEN(dataItems)
        IF I64(rows) * I64(cols) <> countItems THEN THROW "UXB_SHAPE_MISMATCH"
        DIM copied AS LIST OF I32 = LISTNEW()
        IF countItems = 0 THEN RETURN copied
        DIM span AS I64 = cols
        DIM stride AS I64 = 1
        IF axis = 0 OR axis = -2 THEN
            span = rows
            stride = cols
        END IF
        DIM amount AS I64 = distance
        IF wrapItems THEN
            amount = distance MOD span
        ELSE
            IF distance > span THEN amount = span
            IF distance < -span THEN amount = -span
        END IF
        DIM dest AS I64
        FOR dest = 0 TO countItems - 1
            DIM coord AS I64 = (dest \ stride) MOD span
            DIM origin AS I64 = coord - amount
            IF wrapItems THEN
                IF origin < 0 THEN origin = origin + span
                IF origin >= span THEN origin = origin - span
            END IF
            IF origin < 0 OR origin >= span THEN
                LISTADD(copied, padding)
            ELSE
                DIM sourcePos AS I64 = dest + (origin - coord) * stride
                LISTADD(copied, LISTGET(dataItems, sourcePos))
            END IF
        NEXT dest
        RETURN copied
    END FUNCTION

    FUNCTION Roll(dataItems AS LIST OF I32, distance AS I64) AS LIST OF I32
        RETURN Series.Transform(dataItems, 1, LISTLEN(dataItems), distance, 1, TRUE, 0)
    END FUNCTION

    FUNCTION Shift(dataItems AS LIST OF I32, distance AS I64, padding AS I32) AS LIST OF I32
        RETURN Series.Transform(dataItems, 1, LISTLEN(dataItems), distance, 1, FALSE, padding)
    END FUNCTION

    FUNCTION Roll2D(dataItems AS LIST OF I32, rows AS I32, cols AS I32, distance AS I64, axis AS I32) AS LIST OF I32
        RETURN Series.Transform(dataItems, rows, cols, distance, axis, TRUE, 0)
    END FUNCTION

    FUNCTION Shift2D(dataItems AS LIST OF I32, rows AS I32, cols AS I32, distance AS I64, axis AS I32, padding AS I32) AS LIST OF I32
        RETURN Series.Transform(dataItems, rows, cols, distance, axis, FALSE, padding)
    END FUNCTION
END NAMESPACE
