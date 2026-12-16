' ENUM -> JS yolu (js + node).
ENUM Level AS I32
    LOW = 10
    HIGH = 20
END ENUM
DIM l AS I32
l = I32(Level.HIGH)
PRINT l
IF Level.HIGH = Level.HIGH THEN PRINT "esit"
