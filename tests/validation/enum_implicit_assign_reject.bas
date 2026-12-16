' OLUMSUZ: ENUM nominal tiptir; acik donusum olmadan I32'ye atanamaz.
' Beklenen: derleme reddi (cikis 1), tanida "explicit cast"; program calismaz.
ENUM Level AS I32
    LOW = 10
    HIGH = 20
END ENUM
DIM l AS I32
l = Level.HIGH
PRINT l
