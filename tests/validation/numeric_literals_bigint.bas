' Sayisal sabit onekleri (&H, &O, %B) ve BIGINT kurtarimi: 20 basamakli deger
' I64'e sigmaz; BIGINIT tam degeri korumali, sessiz F64/I64 dususu olmamali.
DIM h AS I64
DIM o AS I64
DIM b AS I64
DIM x AS BIGINT
h = &HFF
o = &O77
b = %B1010
x = BIGINIT(BIGINT, "12345678901234567890")
PRINT h
PRINT o
PRINT b
PRINT x
PRINT x + x
