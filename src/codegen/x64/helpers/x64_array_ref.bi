' Keep the descriptor and captured generation together, separate from the
' scalar REF representation. Each routine invocation owns its local snapshots.
Private Function X64RefParameter(ByRef cg As X64CodegenContext, ByRef key As String) As Integer
    For i As Integer = 0 To cg.paramCount - 1
        If i > 255 Then Exit For
        If UCase(key) = UCase(gX64ParamNames(i)) Then Return Left(UCase(gX64ParamTypes(i)), 7) = "REF TO "
    Next
    Return 0
End Function

Private Function X64RefMetadata(ByRef cg As X64CodegenContext, ByRef key As String, ByVal reg As String) As Integer
    If X64RefParameter(cg, key) Then
        Dim off As Integer, slots As Integer
        If X64TryFindLocalInfo(cg, key, off, slots) = 0 Then Return 0
        X64EmitText cg, "    mov " & reg & ", " & X64FormatRbpRef(off)
        Return 1
    End If
    Return X64SdaDescriptorToReg(cg, "_UXB_REF_META_" & key, reg)
End Function

Private Function X64HasRefSlot(ByRef cg As X64CodegenContext, ByRef key As String) As Integer
    If X64RefParameter(cg, key) Then Return 1
    Dim off As Integer, n As Integer, sym As String, hidden As String = "_UXB_REF_META_" & key
    If cg.currentRoutineLabel <> "" Then
        If X64TryFindLocalInfo(cg, hidden, off, n) Then Return 1
        If X64TryFindLocalInfo(cg, key, off, n) Then Return 0
    End If
    Return X64TryFindGlobalInfo(cg, hidden, sym, n)
End Function

Private Sub X64AdvanceVersion(ByRef cg As X64CodegenContext, ByRef key As String)
    Dim paramSize As Integer
    If X64ParamArrayElemBytes(cg, key, paramSize) Then Exit Sub
    If X64SdaDescriptorToReg(cg, key, "r10") Then X64EmitText cg, "    inc qword [r10 + 24]"
End Sub

Private Function X64BindNamedRef(ByRef ps As ParseState, ByRef cg As X64CodegenContext, ByRef dest As String, ByVal rhs As Integer, ByRef errText As String) As Integer
    Dim src As String, hidden As String = "_UXB_REF_META_" & dest
    Select Case ps.ast.nodes(rhs).kindId
    Case UXB_AST_KIND_CALL_EXPR
        If UCase(ps.ast.nodes(rhs).value) <> "REF" Then Return 0
        Dim arg As Integer = ps.ast.nodes(rhs).firstChild
        If arg < 0 OrElse ps.ast.nodes(arg).kindId <> UXB_AST_KIND_IDENTIFIER Then Return 0
        src = ps.ast.nodes(arg).value
        If X64SdaKind(ps, src) = 0 Then Return 0
        Dim paramSize As Integer
        If X64ParamArrayElemBytes(cg, src, paramSize) Then errText = "REF requires owned descriptor": Return -1
        If X64SdaDescriptorToReg(cg, src, "r10") = 0 Then Return -1
        X64EmitText cg, "    mov r11, [r10 + 24]"
    Case UXB_AST_KIND_IDENTIFIER
        src = ps.ast.nodes(rhs).value
        If X64HasRefSlot(cg, src) = 0 Then Return 0
        If X64RefMetadata(cg, src, "rdx") = 0 Then Return -1
        X64EmitText cg, "    mov r10, [rdx]"
        X64EmitText cg, "    mov r11, [rdx + 8]"
    Case Else
        Return 0
    End Select
    Dim off As Integer, n As Integer
    If cg.currentRoutineLabel <> "" AndAlso X64TryFindLocalInfo(cg, dest, off, n) Then
        X64EnsureLocalSlot(cg, hidden, 2, 8)
    Else
        X64EnsureGlobalSymbol(cg, hidden, 2, 8)
    End If
    If X64SdaDescriptorToReg(cg, hidden, "rdx") = 0 Then Return -1
    X64EmitText cg, "    mov [rdx], r10"
    X64EmitText cg, "    mov [rdx + 8], r11"
    X64EmitText cg, "    mov rax, [r10]"
    X64EmitStoreVar cg, dest
    Return 1
End Function

Private Function X64CheckedRefDescriptor(ByRef cg As X64CodegenContext, ByRef key As String) As Integer
    Dim failLabel As String = X64NextLabel(cg, "expired_ref")
    Dim good As String = X64NextLabel(cg, "valid_ref")
    Dim msg As String = X64NextLabel(cg, "ref_message")
    If X64RefMetadata(cg, key, "rdx") = 0 Then Return 0
    X64EmitText cg, "    mov rcx, [rdx]"
    X64EmitText cg, "    test rcx, rcx"
    X64EmitText cg, "    jz " & failLabel
    X64EmitText cg, "    mov r10, [rdx + 8]"
    X64EmitText cg, "    cmp r10, [rcx + 24]"
    X64EmitText cg, "    je " & good
    X64EmitLabel cg, failLabel
    X64EmitData cg, msg & ": db ""invalid or expired REF generation"", 10, 0"
    X64EmitText cg, "    lea rcx, [rel " & msg & "]"
    X64EmitText cg, "    and rsp, -16"
    X64EmitText cg, "    sub rsp, 32"
    X64EmitText cg, "    call printf"
    X64EmitText cg, "    mov ecx, 1"
    X64EmitText cg, "    call exit"
    X64EmitLabel cg, good
    Return 1
End Function
