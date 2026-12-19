#ifndef UXB_ROUTINE_EFFECTS_BI
#define UXB_ROUTINE_EFFECTS_BI
' D30-26: zero on the declaration means unannotated. PURE is an explicit
' promise, UNKNOWN a conservative analysis result, never a permission.
Enum UXBRoutineEffect
    UXB_FX_READ = 1
    UXB_FX_WRITE = 2
    UXB_FX_IO = 4
    UXB_FX_FFI = 8
    UXB_FX_ALLOC = 16
    UXB_FX_SPAWN = 32
    UXB_FX_THROW = 64
    UXB_FX_NONDET = 128
    UXB_FX_PURE = 256
    UXB_FX_UNKNOWN = 512
End Enum

Private Function UXBEffectName(ByVal bitValue As Integer) As String
    Select Case bitValue
    Case UXB_FX_READ: Return "READ"
    Case UXB_FX_WRITE: Return "WRITE"
    Case UXB_FX_IO: Return "IO"
    Case UXB_FX_FFI: Return "FFI"
    Case UXB_FX_ALLOC: Return "ALLOC"
    Case UXB_FX_SPAWN: Return "SPAWN"
    Case UXB_FX_THROW: Return "THROW"
    Case UXB_FX_NONDET: Return "NONDETERMINISTIC"
    Case UXB_FX_PURE: Return "PURE"
    Case UXB_FX_UNKNOWN: Return "UNKNOWN"
    End Select
    Return ""
End Function

Private Function UXBEffectNames(ByVal effects As Integer) As String
    If effects = 0 Then Return "PURE"
    Dim names As String
    For fxBitIndex As Integer = 0 To 9
        Dim item As Integer = 1 Shl fxBitIndex
        If (effects And item) = 0 Then Continue For
        If names <> "" Then names &= ","
        names &= UXBEffectName(item)
    Next
    Return names
End Function
#endif
