Type SourceLocation
    filePath As String
    lineNo As Integer
    colNo As Integer
    length As Integer
    offset As Integer
    lexemeSnippet As String
End Type

Type MIRIRInstruction
    opcode As String  ' LOAD, STORE, ADD, SUB, MUL, DIV, CALL, JMP, JZ, JNZ, RET, etc.
    operands(0 To 15) As String  ' Operand listesi (variable names, constants, labels)
    operandCount As Integer
    result As String  ' Result variable name (for assignments)
    blockId As Integer  ' Which block this belongs to
    srcLoc As SourceLocation
    comment As String
    flags As Integer
    resultType As String
    ffiStubId As Integer
    ffiArgStart As Integer
    stmtSeq As Integer  ' S-146 Model D: ureten deyimin sira numarasi (senkron gecisi deyim sinirini buradan bilir)
    bareReturn As Integer  ' Source RETURN without expression: may resume this activation's GOSUB.
    tryTargetPlus1 As Integer  ' S-160: buyruk uretilirken etkin TRY'nin CATCH/FINALLY blogu + 1 (0 = TRY disi)
    cancelTargetPlus1 As Integer ' Cancellation skips CATCH, runs nearest enclosing FINALLY.
    finallyDepth As Integer     ' Lexical cleanup body: defer cancellation in its helper calls.
    cancelBoundary As Integer   ' Shared FINALLY completed: propagate pending cancellation.
End Type

Type MIRBasicBlock
    id As Integer
    instructions(Any) As MIRIRInstruction
    instructionCount As Integer
    predecessors(Any) As Integer  ' Block IDs that can jump here
    predecessorCount As Integer
    successors(Any) As Integer  ' Block IDs this can jump to
    successorCount As Integer
    isEntry As Integer  ' 1 if this is entry block
    isExit As Integer   ' 1 if this is exit block
End Type

Type MIRFunction
    name As String
    blocks(Any) As MIRBasicBlock
    blockCount As Integer
    entryBlock As Integer
    localVars(Any) As String  ' Local variable names
    localVarTypes(Any) As String
    localVarCount As Integer
    paramVars(Any) As String  ' Parameter variable names
    paramVarTypes(Any) As String
    paramByRef(Any) As Integer  ' 1 = BYREF parameter (caller passes an address, not a value)
    paramVarCount As Integer
    returnType As String
    srcLoc As SourceLocation
End Type

Const MIR_OP_JMP As String = "JMP"

Const MIR_OP_JZ As String = "JZ"

Const MIR_OP_JNZ As String = "JNZ"

Const MIR_OP_RET As String = "RET"

Function MIRX64IsIntegerLiteral(ByRef s As String) As Integer
    Dim As String t = Trim(s)
    If t = "" Then Return 0

    Dim i As Integer
    For i = 1 To Len(t)
        Dim c As Integer
        c = Asc(Mid(t, i, 1))

        If i = 1 And (c = 45 Or c = 43) Then
            If Len(t) = 1 Then Return 0
            Continue For
        End If

        If c < 48 Or c > 57 Then Return 0
    Next i

    Return 1
End Function

Function MIRX64TryParseBlockId(ByRef s As String, ByRef blockIdOut As Integer) As Integer
    Dim As String t = Trim(s)
    If MIRX64IsIntegerLiteral(t) = 0 Then Return 0
    blockIdOut = ValInt(t)
    Return 1
End Function

Private Function MIRX64StringTempLiveFromBlock(ByRef fn As MIRFunction, ByVal startBlockId As Integer, ByRef nameText As String) As Integer
    If fn.blockCount <= 0 Then Return 1

    Dim startIndex As Integer = -1
    Dim bi As Integer
    For bi = 0 To fn.blockCount - 1
        If fn.blocks(bi).id = startBlockId Then
            startIndex = bi
            Exit For
        End If
    Next bi
    If startIndex < 0 Then Return 1

    Dim visited() As Integer
    Dim queue() As Integer
    ReDim visited(0 To fn.blockCount - 1)
    ReDim queue(0 To fn.blockCount - 1)
    For bi = 0 To fn.blockCount - 1
        visited(bi) = 0
    Next bi

    Dim head As Integer = 0, tail As Integer = 0
    queue(tail) = startIndex
    tail += 1
    visited(startIndex) = 1

    Do While head < tail
        Dim blockIndex As Integer = queue(head)
        head += 1
        Dim blockPtr As MIRBasicBlock Ptr = @fn.blocks(blockIndex)
        Dim killed As Integer = 0
        Dim terminated As Integer = 0
        Dim ii As Integer
        For ii = 0 To blockPtr->instructionCount - 1
            Dim instructionPtr As MIRIRInstruction Ptr = @blockPtr->instructions(ii)
            Dim oi As Integer
            For oi = 0 To instructionPtr->operandCount - 1
                If UCase(Trim(instructionPtr->operands(oi))) = UCase(Trim(nameText)) Then Return 1
            Next oi

            Dim op As String = UCase(Trim(instructionPtr->opcode))
            If op = "JZ" Or op = "JNZ" Or op = "MIR_JZ" Or op = "MIR_JNZ" Then
                If instructionPtr->operandCount < 2 Then Return 1
                Dim branchTarget As Integer
                If MIRX64TryParseBlockId(instructionPtr->operands(1), branchTarget) = 0 Then Return 1
                Dim branchIndex As Integer = -1
                For bi = 0 To fn.blockCount - 1
                    If fn.blocks(bi).id = branchTarget Then branchIndex = bi: Exit For
                Next bi
                If branchIndex < 0 Then Return 1
                If visited(branchIndex) = 0 Then
                    If tail >= fn.blockCount Then Return 1
                    queue(tail) = branchIndex
                    tail += 1
                    visited(branchIndex) = 1
                End If
            ElseIf op = "JMP" Or op = "GOTO" Or op = "MIR_JMP" Then
                If instructionPtr->operandCount < 1 Then Return 1
                Dim jumpTarget As Integer
                If MIRX64TryParseBlockId(instructionPtr->operands(0), jumpTarget) = 0 Then Return 1
                Dim jumpIndex As Integer = -1
                For bi = 0 To fn.blockCount - 1
                    If fn.blocks(bi).id = jumpTarget Then jumpIndex = bi: Exit For
                Next bi
                If jumpIndex < 0 Then Return 1
                If visited(jumpIndex) = 0 Then
                    If tail >= fn.blockCount Then Return 1
                    queue(tail) = jumpIndex
                    tail += 1
                    visited(jumpIndex) = 1
                End If
                terminated = 1
                Exit For
            ElseIf op = "RET" Or op = "MIR_RET" Then
                terminated = 1
                Exit For
            End If

            If UCase(Trim(instructionPtr->result)) = UCase(Trim(nameText)) Then
                killed = 1
                Exit For
            End If
        Next ii

        If killed = 0 And terminated = 0 Then
            For bi = 0 To blockPtr->successorCount - 1
                Dim nextIndex As Integer = -1
                Dim candidateIndex As Integer
                For candidateIndex = 0 To fn.blockCount - 1
                    If fn.blocks(candidateIndex).id = blockPtr->successors(bi) Then
                        nextIndex = candidateIndex
                        Exit For
                    End If
                Next candidateIndex
                If nextIndex < 0 Then Return 1
                If visited(nextIndex) = 0 Then
                    If tail >= fn.blockCount Then Return 1
                    queue(tail) = nextIndex
                    tail += 1
                    visited(nextIndex) = 1
                End If
            Next bi
        End If
    Loop

    Return 0
End Function

Private Sub MIRCfgAddEdge(ByRef fn As MIRFunction, ByVal fromBlock As Integer, ByVal toBlock As Integer)
    If fromBlock < 0 Or fromBlock >= fn.blockCount Then Exit Sub
    If toBlock < 0 Or toBlock >= fn.blockCount Then Exit Sub

    Dim fromBlk As MIRBasicBlock Ptr
    Dim toBlk As MIRBasicBlock Ptr
    fromBlk = @fn.blocks(fromBlock)
    toBlk = @fn.blocks(toBlock)

    Dim i As Integer
    For i = 0 To fromBlk->successorCount - 1
        If fromBlk->successors(i) = toBlock Then GoTo addPred
    Next i

    If fromBlk->successorCount = 0 Then
        ReDim fromBlk->successors(0)
    Else
        ReDim Preserve fromBlk->successors(fromBlk->successorCount)
    End If
    fromBlk->successors(fromBlk->successorCount) = toBlock
    fromBlk->successorCount += 1

addPred:
    For i = 0 To toBlk->predecessorCount - 1
        If toBlk->predecessors(i) = fromBlock Then Exit Sub
    Next i

    If toBlk->predecessorCount = 0 Then
        ReDim toBlk->predecessors(0)
    Else
        ReDim Preserve toBlk->predecessors(toBlk->predecessorCount)
    End If
    toBlk->predecessors(toBlk->predecessorCount) = fromBlock
    toBlk->predecessorCount += 1
End Sub

Private Function MIRFinalizeCfgForFunction(ByRef fn As MIRFunction, ByRef errText As String) As Integer
    errText = ""
    If fn.blockCount <= 0 Then Return 1

    Dim bi As Integer
    For bi = 0 To fn.blockCount - 1
        fn.blocks(bi).predecessorCount = 0
        fn.blocks(bi).successorCount = 0
        Erase fn.blocks(bi).predecessors
        Erase fn.blocks(bi).successors
    Next bi

    For bi = 0 To fn.blockCount - 1
        Dim blk As MIRBasicBlock
        blk = fn.blocks(bi)

        Dim hasTerminalTransfer As Integer
        hasTerminalTransfer = 0

        Dim ii As Integer
        For ii = 0 To blk.instructionCount - 1
            Dim inst As MIRIRInstruction
            inst = blk.instructions(ii)

            Dim op As String
            op = UCase(Trim(inst.opcode))

            Select Case op
            Case MIR_OP_JMP
                If inst.operandCount < 1 Then
                    errText = "mir: CFG JMP target missing in fn " & fn.name & " block " & LTrim(Str(bi))
                    Return 0
                End If
                Dim tgt As Integer
                tgt = Val(inst.operands(0))
                If tgt < 0 Or tgt >= fn.blockCount Then
                    errText = "mir: CFG JMP target out of range in fn " & fn.name & " block " & LTrim(Str(bi))
                    Return 0
                End If
                MIRCfgAddEdge fn, bi, tgt
                If ii = blk.instructionCount - 1 Then hasTerminalTransfer = 1

            Case MIR_OP_JZ, MIR_OP_JNZ
                If inst.operandCount < 2 Then
                    errText = "mir: CFG conditional target missing in fn " & fn.name & " block " & LTrim(Str(bi))
                    Return 0
                End If
                Dim tgt2 As Integer
                tgt2 = Val(inst.operands(1))
                If tgt2 < 0 Or tgt2 >= fn.blockCount Then
                    errText = "mir: CFG conditional target out of range in fn " & fn.name & " block " & LTrim(Str(bi))
                    Return 0
                End If
                MIRCfgAddEdge fn, bi, tgt2
                If ii = blk.instructionCount - 1 Then
                    If bi + 1 < fn.blockCount Then MIRCfgAddEdge fn, bi, bi + 1
                    hasTerminalTransfer = 1
                End If

            Case MIR_OP_RET
                If ii = blk.instructionCount - 1 Then hasTerminalTransfer = 1
            End Select
        Next ii

        If hasTerminalTransfer = 0 And bi + 1 < fn.blockCount Then
            MIRCfgAddEdge fn, bi, bi + 1
        End If
    Next bi

    For bi = 0 To fn.blockCount - 1
        fn.blocks(bi).isExit = IIf(fn.blocks(bi).successorCount = 0, 1, 0)
    Next bi

    Return 1
End Function

Private Sub P13CfgInit(ByRef fn As MIRFunction)
    fn.name = "P13_CFG_UNIT"
    fn.returnType = "I64"
    fn.blockCount = 3
    fn.entryBlock = 0
    ReDim fn.blocks(0 To 2)
    For bi As Integer = 0 To 2
        Dim bp As MIRBasicBlock Ptr = @fn.blocks(bi)
        bp->id = bi
        bp->instructionCount = 1
        ReDim bp->instructions(0 To 3)
        bp->instructions(0).opcode = "RET"
        bp->instructions(0).blockId = bi
    Next bi
End Sub

Private Sub P13CfgInstruction(ByRef fn As MIRFunction, ByVal bi As Integer, ByVal ii As Integer, ByVal op As String, ByVal resultName As String = "", ByVal nOps As Integer = 0, ByVal op0 As String = "", ByVal op1 As String = "")
    Dim blank As MIRIRInstruction
    fn.blocks(bi).instructions(ii) = blank
    With fn.blocks(bi).instructions(ii)
        .opcode = op
        .result = resultName
        .blockId = bi
        .operandCount = nOps
        If nOps > 0 Then .operands(0) = op0
        If nOps > 1 Then .operands(1) = op1
    End With
    If fn.blocks(bi).instructionCount < ii + 1 Then fn.blocks(bi).instructionCount = ii + 1
End Sub

Private Sub P13CfgEdge(ByRef fn As MIRFunction, ByVal bi As Integer, ByVal dest As Integer)
    Dim bp As MIRBasicBlock Ptr = @fn.blocks(bi)
    Dim n As Integer = bp->successorCount
    ReDim Preserve bp->successors(0 To n)
    bp->successors(n) = dest
    bp->successorCount += 1
End Sub

Private Function P13CfgCase(ByVal caseNo As Integer) As Integer
    ' Each invocation owns fresh nested arrays; no MIRFunction shallow copy.
    Dim fn As MIRFunction
    P13CfgInit fn
    Dim labelText As String
    Dim expected As Integer = 0
    Dim startId As Integer = 0
    Dim required As Integer = 1
    Dim finalizeCfg As Integer = 0
    Select Case caseNo
    Case 1
        labelText = "read_before_redefinition"
        expected = 1
        P13CfgInstruction fn, 0, 0, "MOVE", "__T77", 1, "__T77"
        P13CfgInstruction fn, 0, 1, "RET"
    Case 2
        labelText = "redefined_before_read"
        P13CfgInstruction fn, 0, 0, "MOVE", "__T77", 1, "new_value"
        P13CfgInstruction fn, 0, 1, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 0, 2, "RET"
    Case 3
        labelText = "branch_before_redefinition_live_target"
        expected = 1
        ' If cond=0 the branch reaches block2 without redefining __T77.
        ' Generate successors with the production normal CFG finalizer, rather
        ' than claiming that arbitrary hand-filled successor metadata is valid.
        P13CfgInstruction fn, 0, 0, "JZ", "", 2, "cond", "2"
        P13CfgInstruction fn, 0, 1, "MOVE", "__T77", 1, "new_value"
        P13CfgInstruction fn, 0, 2, "JMP", "", 1, "1"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
        finalizeCfg = 1
    Case 4, 5
        labelText = "cycle_without_read"
        If caseNo = 5 Then labelText = "cycle_with_live_exit": expected = 1
        P13CfgInstruction fn, 0, 0, "JZ", "", 2, "cond", "2"
        P13CfgInstruction fn, 0, 1, "JMP", "", 1, "1"
        P13CfgInstruction fn, 1, 0, "JMP", "", 1, "0"
        If caseNo = 5 Then
            P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
            P13CfgInstruction fn, 2, 1, "RET"
        End If
        finalizeCfg = 1
    Case 6
        labelText = "unknown_successor_keep"
        expected = 1
        ' The edge must be reachable: RET deliberately terminates the scan.
        ' A nonterminal block with an unknown successor must remain live.
        P13CfgInstruction fn, 0, 0, "NOP"
        P13CfgEdge fn, 0, 99
    Case 7
        labelText = "unknown_start_keep"
        expected = 1
        startId = 99
    Case 8
        labelText = "terminal_no_read"
    Case 9
        labelText = "successor_read"
        expected = 1
        P13CfgInstruction fn, 0, 0, "JMP", "", 1, "2"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
        finalizeCfg = 1
    Case 10
        labelText = "missing_successor_metadata_UNSUPPORTED"
        ' Deliberately NOT finalized: this is outside prior P13-a acceptance.
        ' Report the conservative desired value but do not count as a required
        ' failure until the owner adopts a missing-CFG validation contract.
        expected = 1
        required = 0
        P13CfgInstruction fn, 0, 0, "JMP", "", 1, "2"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
    End Select
    If finalizeCfg <> 0 Then
        Dim errText As String
        If MIRFinalizeCfgForFunction(fn, errText) = 0 Then
            Print "P13_CFG_INVALID "; labelText; " "; errText
            Return 1
        End If
    End If
    Dim tempName As String = "__T77"
    Dim actual As Integer = MIRX64StringTempLiveFromBlock(fn, startId, tempName)
    Print "P13_CFG_CASE "; labelText; " expected="; expected; " actual="; actual; " required="; required
    If required <> 0 And actual <> expected Then Return 1
    Return 0
End Function

Dim p13CfgFailures As Integer = 0
For p13CfgCaseNo As Integer = 1 To 10
    p13CfgFailures += P13CfgCase(p13CfgCaseNo)
Next p13CfgCaseNo
Print "P13_CFG_REQUIRED_FAILURES="; p13CfgFailures
If p13CfgFailures <> 0 Then End 1
End 0
