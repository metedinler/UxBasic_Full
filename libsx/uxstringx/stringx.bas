NAMESPACE StringX
    FUNCTION ReplaceAll(srcText AS STRING, needle AS STRING, replacement AS STRING) AS STRING
        IF LEN(needle) = 0 THEN RETURN srcText
        DIM firstPos AS I32 = 1
        DIM foundPos AS I32 = INSTR(srcText, needle)
        DIM bufferText AS STRING = ""
        WHILE foundPos > 0
            IF foundPos > firstPos THEN bufferText = bufferText + MID(srcText, firstPos, foundPos - firstPos)
            bufferText = bufferText + replacement
            firstPos = foundPos + LEN(needle)
            foundPos = INSTR(firstPos, srcText, needle)
        WEND
        IF firstPos <= LEN(srcText) THEN bufferText = bufferText + MID(srcText, firstPos, LEN(srcText) - firstPos + 1)
        RETURN bufferText
    END FUNCTION

    FUNCTION Split(srcText AS STRING, delimiter AS STRING) AS LIST OF STRING
        DIM parts AS LIST OF STRING = LISTNEW()
        IF LEN(delimiter) = 0 THEN
            LISTADD(parts, srcText)
            RETURN parts
        END IF
        DIM firstPos AS I32 = 1
        DIM foundPos AS I32 = INSTR(srcText, delimiter)
        WHILE foundPos > 0
            LISTADD(parts, MID(srcText, firstPos, foundPos - firstPos))
            firstPos = foundPos + LEN(delimiter)
            foundPos = INSTR(firstPos, srcText, delimiter)
        WEND
        LISTADD(parts, MID(srcText, firstPos, LEN(srcText) - firstPos + 1))
        RETURN parts
    END FUNCTION
END NAMESPACE
