DIM toplam AS I32 = 0
DIM i AS I32
FOR i = 1 TO 5
    toplam = toplam + i
NEXT i
PRINT toplam
IF toplam > 10 THEN
    PRINT "BUYUK"
ELSE
    PRINT "KUCUK"
END IF
DIM j AS I32 = 0
DO WHILE j < 3
    PRINT j
    j = j + 1
LOOP
