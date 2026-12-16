#ifndef UXB_MIR_CLASS_SERVICE
#define UXB_MIR_CLASS_SERVICE
' Canonical CALL names enter here. Class indices belong to the current module.
Const UXB_CLASS_INSTANCEOF = 119
Const UXB_WASM_INSTANCEOF = 159
Private Function UXBMIRClassService(ByRef targetName As String) As Integer
    If targetName = "INSTANCEOF" Then Return UXB_CLASS_INSTANCEOF
    Return -1
End Function

Private Function UXBMIRClassIndex(names() As String, ByVal n As Integer, ByVal key As String) As Integer
    key = UCase(Trim(key))
    If key = "" Then Return -1
    For i As Integer = 0 To n - 1
        If UCase(Trim(names(i))) = key Then Return i
    Next i
    Return -1
End Function

Private Function UXBMIRClassMatches(names() As String, bases() As String, ByVal n As Integer, ByVal actual As Integer, ByVal wanted As Integer) As Integer
    For hop As Integer = 0 To n - 1
        If actual < 0 OrElse actual >= n Then Exit For
        If actual = wanted Then Return -1
        actual = UXBMIRClassIndex(names(), n, bases(actual))
    Next hop
    Return 0
End Function
#endif
