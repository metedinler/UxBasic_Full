' ENUM -> eski AST-x64 yolu (bld -x AST). ENUM nominal tiptir (R2 U014, D30-13):
' tamsayiya gecis acik donusumle yazilir.
ENUM Color AS I32
    RED = 1
    GREEN = 2
END ENUM
DIM c AS I32
c = I32(Color.RED)
PRINT c
c = I32(Color.GREEN) + 40
PRINT c
