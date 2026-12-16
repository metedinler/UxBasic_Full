#ifndef UXB_MIR_ROUND_MODE
#define UXB_MIR_ROUND_MODE
' R2-D035. Mode values are part of the AST and WASM ABI.
Const UXB_ROUND_UNKNOWN = -1
Const UXB_ROUND_EVEN = 0
Const UXB_ROUND_AWAY = 1
Const UXB_ROUND_TRUNC = 2
Const UXB_ROUND_FLOOR = 3
Const UXB_ROUND_CEIL = 4

Private Function UXBRoundModeId(ByRef spelling As String, ByVal contextual As Integer = 0) As Integer
    If contextual Then
        Select Case spelling
        Case "EVEN": Return UXB_ROUND_EVEN
        Case "AWAY": Return UXB_ROUND_AWAY
        Case "TRUNC": Return UXB_ROUND_TRUNC
        Case "FLOOR": Return UXB_ROUND_FLOOR
        Case "CEIL": Return UXB_ROUND_CEIL
        End Select
    Else
        Select Case spelling
        Case "ROUND": Return UXB_ROUND_EVEN
        Case "ROUND_EVEN": Return UXB_ROUND_EVEN
        Case "ROUND_AWAY": Return UXB_ROUND_AWAY
        Case "ROUND_TRUNC": Return UXB_ROUND_TRUNC
        Case "ROUND_FLOOR": Return UXB_ROUND_FLOOR
        Case "ROUND_CEIL": Return UXB_ROUND_CEIL
        End Select
    End If
    Return UXB_ROUND_UNKNOWN
End Function

Private Function UXBRoundTarget(ByVal modeId As Integer) As String
    Select Case modeId
    Case UXB_ROUND_EVEN: Return "ROUND_EVEN"
    Case UXB_ROUND_AWAY: Return "ROUND_AWAY"
    Case UXB_ROUND_TRUNC: Return "ROUND_TRUNC"
    Case UXB_ROUND_FLOOR: Return "ROUND_FLOOR"
    Case UXB_ROUND_CEIL: Return "ROUND_CEIL"
    End Select
    Return ""
End Function
#endif
