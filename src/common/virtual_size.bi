Private Function UXBParseVirtualBytes(ByRef rawText As String, ByRef bytesOut As ULongInt) As Integer
    Dim s As String = Trim(rawText)
    If s = "" Then Return 0
    Dim suffix As String = UCase(Right(s, 1))
    Dim mult As ULongInt = 1
    If suffix = "K" Then mult = 1024: s = Left(s, Len(s) - 1)
    If suffix = "M" Then mult = 1048576: s = Left(s, Len(s) - 1)
    If suffix = "G" Then mult = 1073741824: s = Left(s, Len(s) - 1)
    If suffix = "T" Then mult = 1099511627776ULL: s = Left(s, Len(s) - 1)
    s = Trim(s)
    If s = "" Then Return 0
    Dim n As ULongInt = 0
    Dim i As Integer
    For i = 1 To Len(s)
        Dim c As String = Mid(s, i, 1)
        If c < "0" Or c > "9" Then Return 0
        Dim digit As ULongInt = Asc(c) - 48
        If n > (&hFFFFFFFFFFFFFFFFULL - digit) \ 10 Then Return 0
        n = n * 10 + digit
    Next i
    If n <> 0 Then
        If mult > &hFFFFFFFFFFFFFFFFULL \ n Then Return 0
    End If
    bytesOut = n * mult
    Return 1
End Function

Private Function UXBSandboxVirtualBytes(ByRef ramText As String, ByRef diskText As String, ByRef total As ULongInt, ByRef errText As String) As Integer
    Dim ramBytes As ULongInt, diskBytes As ULongInt
    If UXBParseVirtualBytes(ramText, ramBytes) = 0 OrElse UXBParseVirtualBytes(diskText, diskBytes) = 0 Then errText = "VIRTUAL size is invalid": Return 0
    If ramBytes < 65536 OrElse ramBytes > 2147483647ULL Then errText = "VIRTUAL ram size must be between 64K and 2G": Return 0
    If diskBytes > 1048576ULL OrElse ramBytes + diskBytes > 1048576ULL Then errText = "VIRTUAL total size exceeds the 1 MiB linear-memory sandbox": Return 0
    total = ramBytes + diskBytes
    Return 1
End Function
