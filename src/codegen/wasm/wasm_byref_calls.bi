#ifndef UXB_WASM_BYREF_CALLS
#define UXB_WASM_BYREF_CALLS
Private Function UXBWasmDirectTarget(ByRef m As MIRModule, ByVal idx As Integer, ByRef ins As MIRIRInstruction, ByVal argBase As Integer) As String
    Dim bindings As String = ""
    With m.functions(idx)
        For p As Integer = 0 To .paramVarCount - 1
            If UXBWasmParamIsScalarByRef(m.functions(idx), p) = 0 Then Continue For
            If argBase + p >= ins.operandCount Then Exit For
            Dim arg As String = Trim(ins.operands(argBase + p))
            Dim initial As String = UCase(Left(arg, 1))
            If initial <> "_" AndAlso (initial < "A" OrElse initial > "Z") Then Continue For
            If UXBWasmCarrier(UXBWasmValueType(arg)) <> UXBWasmCarrier(.paramVarTypes(p)) Then Continue For
            Dim cell As String = UXBWasmRefStorage(UXBWasmSafeName(arg))
            Dim dest As String = ""
            If Left(cell, 1) = "G" Then
                dest = cell
            Else
                ' The first formal owns a repeated local for this stack frame.
                For q As Integer = 0 To p - 1
                    If UXBWasmParamIsScalarByRef(m.functions(idx), q) = 0 Then Continue For
                    If UXBWasmCarrier(.paramVarTypes(q)) <> UXBWasmCarrier(.paramVarTypes(p)) Then Continue For
                    If UXBWasmRefStorage(UXBWasmSafeName(ins.operands(argBase + q))) = cell Then
                        dest = "L" & UXBWasmSafeName(.paramVars(q))
                        Exit For
                    End If
                Next q
            End If
            If dest <> "" Then bindings &= "|" & UXBWasmSafeName(.paramVars(p)) & "=" & dest & "|"
        Next p
        If bindings = "" Then Return UXBWasmSafeName(.name)
    End With

    ' Register before emitting the body so recursion reuses the same variant.
    For k As Integer = 0 To gWasmRefCount - 1
        If gWasmRefVariants(k).fnIndex = idx AndAlso gWasmRefVariants(k).bindings = bindings Then Return UXBWasmRefLabel(k)
    Next k
    If gWasmRefCount > UBound(gWasmRefVariants) Then ReDim Preserve gWasmRefVariants(0 To 2 * gWasmRefCount + 7)
    gWasmRefVariants(gWasmRefCount).fnIndex = idx
    gWasmRefVariants(gWasmRefCount).bindings = bindings
    gWasmRefCount += 1
    Return UXBWasmRefLabel(gWasmRefCount - 1)
End Function
Dim Shared gWasmRefExports As String
Dim Shared gWasmRefSiteCount As Integer

' Host 94 resolves overrides at runtime. A negative selector identifies a
' call site whose slot and specialized targets are exported by this module.
Private Function UXBWasmVirtualSelector(ByRef m As MIRModule, ByRef ins As MIRIRInstruction, ByVal slotId As Integer) As String
    Dim selector As String = LTrim(Str(slotId))
    Dim methodSuffix As String = "_" & UXBWasmSafeName(ins.operands(2))
    Dim siteKey As String = "__uxb.vref." & LTrim(Str(gWasmRefSiteCount + 1))
    Dim exports As String = ""
    Dim seen As String = "|"
    For e As Integer = 0 To m.vtableEntryCount - 1
        If m.vtableEntrySlots(e) <> slotId Then Continue For
        Dim idx As Integer = m.vtableEntryFunctionIndex(e)
        If idx < 0 OrElse idx >= m.functionCount Then Continue For
        Dim fnName As String = UXBWasmSafeName(m.functions(idx).name)
        If Right(fnName, Len(methodSuffix)) <> methodSuffix Then Continue For
        If InStr(seen, "|" & fnName & "|") Then Continue For
        seen &= fnName & "|"
        Dim target As String = UXBWasmDirectTarget(m, idx, ins, 3)
        If target = fnName Then Continue For
        exports &= "  (export " & Chr(34) & siteKey & "." & fnName & Chr(34) & " (func $" & target & "))" & Chr(10)
    Next e
    If exports <> "" Then
        gWasmRefSiteCount += 1
        gWasmRefExports &= "  (global (export " & Chr(34) & siteKey & Chr(34) & ") i32 (i32.const " & selector & "))" & Chr(10) & exports
        selector = "-" & LTrim(Str(gWasmRefSiteCount))
    End If
    Return selector
End Function
#endif
