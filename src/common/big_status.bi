' Optional BIGFP diagnostics. Older libraries retain their generic error.
Type UXBBigStatusFn As Function Cdecl (ByVal kindName As ZString Ptr, ByVal handle As Any Ptr) As Long
Private Function UXBBigFormatError(ByVal statusProc As Any Ptr, ByRef kindName As String, ByVal handle As Any Ptr, ByVal fallback As String) As String
    If statusProc = 0 Then Return fallback
    Dim statusFn As UXBBigStatusFn = CPtr(UXBBigStatusFn, statusProc)
    Select Case statusFn(StrPtr(kindName), handle)
    Case 1: Return "BALL division by zero: divisor interval contains zero"
    Case 2: Return "BALL output buffer too small"
    End Select
    Return fallback
End Function
