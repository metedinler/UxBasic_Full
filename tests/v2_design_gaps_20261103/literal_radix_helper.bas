#include once "../../src/common/number_literal.fbs"
Dim a As String = "0xFE"
Dim b As String = "&HFE"
Print "raw_0xFE="; UXBNumberLiteralIsFloat(a)
Print "canonical_AndHFE="; UXBNumberLiteralIsFloat(b)
