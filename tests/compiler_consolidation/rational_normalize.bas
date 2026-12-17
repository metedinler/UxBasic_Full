#include once "src/common/rational_normalize.fbs"
Const minI64 As LongInt = &H8000000000000000LL
Dim value As String
If UXBRationalNormalize(6, -9, value) = 0 OrElse value <> "-2/3" Then End 1
If UXBRationalNormalize(-6, 9, value) = 0 OrElse value <> "-2/3" Then End 2
If UXBRationalNormalize(-6, -9, value) = 0 OrElse value <> "2/3" Then End 3
If UXBRationalNormalize(0, minI64, value) = 0 OrElse value <> "0/1" Then End 4
If UXBRationalNormalize(minI64, minI64, value) = 0 OrElse value <> "1/1" Then End 5
If UXBRationalNormalize(minI64, 1, value) = 0 OrElse value <> "-9223372036854775808/1" Then End 6
If UXBRationalNormalize(minI64, -2, value) = 0 OrElse value <> "4611686018427387904/1" Then End 7
If UXBRationalNormalize(2, minI64, value) = 0 OrElse value <> "-1/4611686018427387904" Then End 8
If UXBRationalNormalize(1, minI64, value) OrElse value <> "" Then End 9
If UXBRationalNormalize(minI64, -1, value) OrElse value <> "" Then End 10
If UXBRationalNormalize(1, 0, value) OrElse value <> "" Then End 11
Print "PASS rational normalization"
