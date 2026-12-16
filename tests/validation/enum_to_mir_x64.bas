' ENUM -> MIR -> native x64 yolu (bld -x MIR). ENUM degiskeni SELECT CASE'te dogru kola girer (R2 U014).
ENUM Mode AS I32
    OFF = 0
    ON = 1
END ENUM
DIM m AS Mode
m = Mode.ON
SELECT CASE m
CASE Mode.OFF
    PRINT "kapali"
CASE Mode.ON
    PRINT "acik"
END SELECT
PRINT I32(m)
