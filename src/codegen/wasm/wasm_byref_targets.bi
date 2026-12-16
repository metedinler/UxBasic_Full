#ifndef UXB_WASM_BYREF_TARGETS
#define UXB_WASM_BYREF_TARGETS

' Direct calls retain the multi-result ABI. Specialize only when a global
' or another formal can observe a write before the routine returns.
Type UXBWasmRefVariant
    fnIndex As Integer
    bindings As String
End Type
Dim Shared gWasmRefVariants() As UXBWasmRefVariant
Dim Shared gWasmRefCount As Integer
Dim Shared gWasmRefBindings As String

Private Function UXBWasmRefLabel(ByVal idx As Integer) As String
    Return "__uxb.ref." & LTrim(Str(idx))
End Function

' Keys are safe WAT names. A tagged global must bypass callee shadowing.
Private Function UXBWasmRefStorage(ByRef n As String) As String
    If gWasmRefBindings <> "" Then
        Dim posKey As Integer = InStr(gWasmRefBindings, "|" & n & "=")
        If posKey Then
            posKey += Len(n) + 2
            Return Mid(gWasmRefBindings, posKey, InStr(posKey, gWasmRefBindings, "|") - posKey)
        End If
    End If
    If UXBWasmNameIsModuleGlobal(n) Then Return "G" & n
    Return "L" & n
End Function
#endif
