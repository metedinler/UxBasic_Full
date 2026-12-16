Type X64ByRefElement
    off As Integer
    textOffset As Integer
    fieldOffset As Integer
    dynamicName As String
    scratch As String
End Type

Private Function X64EmitByRefArgumentAddress(ByRef ps As ParseState, ByVal argNode As Integer, ByRef paramType As String, ByRef item As X64ByRefElement, ByRef cg As X64CodegenContext, ByRef errText As String) As Integer
    Select Case ps.ast.nodes(argNode).kindNormalizedId
    Case UXB_AST_KIND_IDENTIFIER, UXB_AST_KIND_LONG_IDENTIFIER
        Return X64EmitAddrOfVar(cg, Trim(ps.ast.nodes(argNode).value), errText)
    Case UXB_AST_KIND_FIELD_EXPR
        ' S-229: a resized record needs both its logical index and the
        ' scalar leaf offset. Never retain the old data pointer.
        Dim rootName As String, fieldPath As String, rootType As String, fieldType As String
        Dim root As Integer, fieldSize As Integer, fieldOffset As Integer
        If X64ResolveFieldInfo(ps, argNode, cg, rootName, fieldPath, root, rootType, fieldOffset, fieldType, fieldSize, errText) = 0 Then Return 0
        Dim arrayName As String, subscript As Integer, strideBytes As Integer
        If root >= 0 AndAlso X64TryExtractIndexedTarget(ps, root, arrayName, subscript) <> 0 Then
            If X64ParamArrayElemBytes(cg, arrayName, strideBytes) <> 0 Then
                errText = "AST-x64: BYREF field of array parameter unsupported (S-167-L)"
                Return 0
            End If
            If X64SdaKind(ps, arrayName) <> 0 Then
                strideBytes = X64SdaStride(ps, arrayName)
                If fieldOffset < 0 OrElse fieldSize <= 0 OrElse fieldOffset > strideBytes - fieldSize Then
                    errText = "AST-x64: invalid dynamic record field layout"
                    Return 0
                End If
                item.dynamicName = arrayName
                item.fieldOffset = fieldOffset
                If X64EmitExprToRax(ps, subscript, cg, errText) = 0 Then Return 0
                X64EmitText cg, "    mov [rsp + " & X64ToStr(item.off) & "], rax"
                If X64EmitSdaElementAddr(ps, cg, arrayName) = 0 Then Return 0
                X64EmitText cg, "    lea rax, [rcx + " & X64ToStr(fieldOffset) & "]"
            End If
        End If
        If item.dynamicName = "" Then
            If X64EmitAddrOfFieldExpr(ps, argNode, cg, fieldType, fieldSize, errText) = 0 Then Return 0
        End If
        If fieldSize <> X64ByRefValueBytes(paramType) OrElse X64TypeNameIsStringLike(fieldType) <> X64TypeNameIsStringLike(paramType) Then
            errText = "AST-x64: incompatible BYREF field storage"
            Return 0
        End If
        Return 1
    End Select

    ' Resolve storage before emitting the index. Never evaluate it again on
    ' return, or retry a failed local lookup against a shadowed global.
    Dim baseName As String
    Dim indexExpr As Integer = -1
    If X64TryExtractIndexedTarget(ps, argNode, baseName, indexExpr) <> 0 Then
        Dim stride As Integer
        If X64SdaKind(ps, baseName) <> 0 OrElse X64ParamArrayElemBytes(cg, baseName, stride) <> 0 Then
            ' A call can replace the data block. Save the evaluated index,
            ' never the address of an element in a resizable array.
            item.dynamicName = baseName
            If X64EmitExprToRax(ps, indexExpr, cg, errText) = 0 Then Return 0
            X64EmitText cg, "    mov [rsp + " & X64ToStr(item.off) & "], rax"
            If X64EmitSdaElementAddr(ps, cg, baseName) = 0 Then Return 0
            X64EmitText cg, "    mov rax, rcx"
            Return 1
        End If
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
' the same element. Each argument owns two slots in the call frame.
Private Function X64StageByRefElement(ByRef cg As X64CodegenContext, ByRef item As X64ByRefElement, ByRef paramType As String, ByRef errText As String) As Integer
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
    item.scratch = scratch
    Dim savedValue As String = "[rsp + " & X64ToStr(item.off + 8) & "]"
    If item.dynamicName = "" Then X64EmitText cg, "    mov [rsp + " & X64ToStr(item.off) & "], rax"
    ' Own a separate string for copy-in and release it with the call frame.
    If X64TypeNameIsStringLike(paramType) <> 0 Then
        item.textOffset = X64CreateCallTextSlot(cg, errText)
        If item.textOffset = 0 Then Return 0
        X64EmitText cg, "    mov rax, [rax]"
        X64StoreCallText cg, item.textOffset
        X64EmitText cg, "    lea rax, " & X64FormatRbpRef(item.textOffset)
        Return 1
    End If
    X64EmitText cg, "    mov " & scratch & ", [rax]"
    X64EmitText cg, "    mov " & savedValue & ", " & scratch
    X64EmitText cg, "    lea rax, " & savedValue
    Return 1
End Function

Private Function X64CommitByRefElements(ByRef ps As ParseState, ByRef cg As X64CodegenContext, items() As X64ByRefElement, ByRef errText As String) As Integer
    Dim done As String = X64NextLabel(cg, "byref_done")
    X64EmitText cg, "    cmp dword [rel __uxb_exc_active], 0"
    X64EmitText cg, "    jne " & done
    ' X64EmitSdaElementAddr uses RAX, RBX, RCX and RDX. Preserve the
    ' integer result in R8. The floating result in XMM0 remains untouched.
    X64EmitText cg, "    mov r8, rax"
    For i As Integer = 0 To UBound(items)
        If items(i).off = 0 Then Continue For
        Dim saved As String = "[rsp + " & X64ToStr(items(i).off) & "]"
        If items(i).dynamicName <> "" Then
            X64EmitText cg, "    mov rax, " & saved
            If X64EmitSdaElementAddr(ps, cg, items(i).dynamicName) = 0 Then
                errText = "AST-x64: missing array descriptor for BYREF writeback"
                Return 0
            End If
            X64EmitText cg, "    lea r10, [rcx + " & X64ToStr(items(i).fieldOffset) & "]"
        Else
            X64EmitText cg, "    mov r10, " & saved
        End If
        If items(i).textOffset <> 0 Then
            ' The runtime store can clobber both result registers.
            X64EmitText cg, "    sub rsp, 16"
            X64EmitText cg, "    mov [rsp], r8"
            X64EmitText cg, "    movq [rsp + 8], xmm0"
            X64EmitText cg, "    mov rcx, r10"
            X64EmitText cg, "    mov rdx, " & X64FormatRbpRef(items(i).textOffset)
            X64EmitCall0 cg, "__uxb_rt_str_store"
            X64EmitText cg, "    mov r8, [rsp]"
            X64EmitText cg, "    movq xmm0, [rsp + 8]"
            X64EmitText cg, "    add rsp, 16"
            Continue For
        End If
        X64EmitText cg, "    mov " & items(i).scratch & ", [rsp + " & X64ToStr(items(i).off + 8) & "]"
        X64EmitText cg, "    mov [r10], " & items(i).scratch
    Next
    X64EmitText cg, "    mov rax, r8"
    X64EmitLabel cg, done
    Return 1
End Function
