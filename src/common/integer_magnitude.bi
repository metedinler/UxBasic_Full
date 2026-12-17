Private Function Step3EnumDigitValue(ByRef ch As String) As Integer
    Dim u As String
    u = UCase(ch)
    If u >= "0" And u <= "9" Then Return Asc(u) - Asc("0")
    If u >= "A" And u <= "F" Then Return 10 + Asc(u) - Asc("A")
    Return -1
End Function

Private Function UXBIntegerMagnitude(ByVal literalText As String, ByRef negative As Integer, ByRef magnitude As ULongInt) As Integer
    Dim t As String = UCase(Trim(literalText))
    negative = 0
    If Left(t, 1) = "-" Then negative = 1: t = Mid(t, 2)
    If Left(t, 1) = "+" Then t = Mid(t, 2)
    Dim radix As ULongInt = 10
    Select Case Left(t, 2)
    Case "&H", "0X": radix = 16: t = Mid(t, 3)
    Case "&O", "0O": radix = 8: t = Mid(t, 3)
    Case "&B", "%B", "0B": radix = 2: t = Mid(t, 3)
    End Select
    If t = "" Then Return 0
    magnitude = 0
    Dim digits As Integer = 0
    For literalPos As Integer = 1 To Len(t)
        Dim ch As String = Mid(t, literalPos, 1)
        If ch = "_" Then Continue For
        Dim digit As Integer = Step3EnumDigitValue(ch)
        If digit < 0 Then Return 0
        If CULngInt(digit) >= radix Then Return 0
        ' Compare before multiplication, including the exact U64 boundary.
        If magnitude > (&hFFFFFFFFFFFFFFFFULL - CULngInt(digit)) \ radix Then Return 0
        magnitude = magnitude * radix + CULngInt(digit)
        digits += 1
    Next literalPos
    If digits = 0 Then Return 0
    Return 1
End Function
