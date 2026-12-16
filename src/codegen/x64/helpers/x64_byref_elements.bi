Private Function X64EmitByRefArgumentAddress(ByRef ps As ParseState, ByVal argNode As Integer, ByRef cg As X64CodegenContext, ByRef errText As String) As Integer
    Select Case ps.ast.nodes(argNode).kindNormalizedId
    Case UXB_AST_KIND_IDENTIFIER, UXB_AST_KIND_LONG_IDENTIFIER
        Return X64EmitAddrOfVar(cg, Trim(ps.ast.nodes(argNode).value), errText)
    End Select

    ' Resolve storage before emitting the index. Never evaluate it again on
    ' return, or retry a failed local lookup against a shadowed global.
    Dim baseName As String
    Dim indexExpr As Integer = -1
    If X64TryExtractIndexedTarget(ps, argNode, baseName, indexExpr) <> 0 Then
        Dim stride As Integer
        If cg.currentRoutineLabel <> "" AndAlso X64TryGetLocalElemBytes(cg, baseName, stride) <> 0 Then
            Return X64EmitAddrOfIndexedLocal(ps, cg, baseName, indexExpr, stride, errText)
        End If
        If X64TryGetGlobalElemBytes(cg, baseName, stride) <> 0 Then
            Return X64EmitAddrOfIndexedGlobal(ps, cg, baseName, indexExpr, stride, errText)
        End If
    End If
    errText = "legacy AST-x64: BYREF argumani degisken veya dizi elemani olmali (S-167-L) -- satir " & LTrim(Str(ps.ast.nodes(argNode).lineNo))
    Return 0
End Function

' B1M: compound arguments use value-result, even when two indexes select
' the same element. Keep its address and value in the current call frame.
Private Function X64StageByRefElement(ByRef cg As X64CodegenContext, ByVal off As Integer, ByRef paramType As String, ByRef stores As String, ByRef errText As String) As Integer
    If Trim(paramType) = "" Then
        errText = "AST-x64: missing BYREF element type"
        Return 0
    End If
    Dim scratch As String
    Select Case X64ByRefValueBytes(paramType)
    Case 1: scratch = "r11b"
    Case 2: scratch = "r11w"
    Case 4: scratch = "r11d"
    Case Else: scratch = "r11"
    End Select
    Dim savedAddr As String = "[rsp + " & X64ToStr(off) & "]"
    Dim savedValue As String = "[rsp + " & X64ToStr(off + 8) & "]"
    X64EmitText cg, "    mov " & savedAddr & ", rax"
    X64EmitText cg, "    mov " & scratch & ", [rax]"
    X64EmitText cg, "    mov " & savedValue & ", " & scratch
    X64EmitText cg, "    lea rax, " & savedValue
    ' Preserve the method result in RAX or XMM0.
    stores &= "    mov r10, " & savedAddr & Chr(10)
    stores &= "    mov " & scratch & ", " & savedValue & Chr(10)
    stores &= "    mov [r10], " & scratch & Chr(10)
    Return 1
End Function

Private Sub X64CommitByRefElements(ByRef cg As X64CodegenContext, ByRef stores As String)
    If stores = "" Then Exit Sub
    Dim done As String = X64NextLabel(cg, "byref_done")
    X64EmitText cg, "    cmp dword [rel __uxb_exc_active], 0"
    X64EmitText cg, "    jne " & done
    X64EmitText cg, stores
    X64EmitLabel cg, done
End Sub
