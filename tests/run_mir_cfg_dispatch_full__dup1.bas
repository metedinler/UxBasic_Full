#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"

Function ExecResolveRuntimeClassByObjectAddr(ByVal objAddr As ULongInt, ByRef classNameOut As String) As Integer
    classNameOut = ""
    Return 0
End Function

Private Function ParseToState(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim st As LexerState
    LexerInit st, src
    ParserInit ps, st
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function ValidateCfgEdges(ByRef module As MIRModule, ByRef errText As String) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim fn As MIRFunction
        fn = module.functions(fi)
        If fn.blockCount <= 0 Then
            errText = "cfg: blockCount<=0 fn=" & fn.name
            Return 0
        End If

        Dim bi As Integer
        For bi = 0 To fn.blockCount - 1
            Dim blk As MIRBasicBlock
            blk = fn.blocks(bi)

            Dim si As Integer
            For si = 0 To blk.successorCount - 1
                Dim succ As Integer
                succ = blk.successors(si)
                If succ < 0 Or succ >= fn.blockCount Then
                    errText = "cfg: successor out of range fn=" & fn.name
                    Return 0
                End If

                Dim backOk As Integer
                Dim pi As Integer
                backOk = 0
                For pi = 0 To fn.blocks(succ).predecessorCount - 1
                    If fn.blocks(succ).predecessors(pi) = bi Then
                        backOk = 1
                        Exit For
                    End If
                Next pi
                If backOk = 0 Then
                    errText = "cfg: successor/predecessor reciprocity missing fn=" & fn.name
                    Return 0
                End If
            Next si

            Dim pi2 As Integer
            For pi2 = 0 To blk.predecessorCount - 1
                Dim pred As Integer
                pred = blk.predecessors(pi2)
                If pred < 0 Or pred >= fn.blockCount Then
                    errText = "cfg: predecessor out of range fn=" & fn.name
                    Return 0
                End If
            Next pi2

            Dim ii As Integer
            For ii = 0 To blk.instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = blk.instructions(ii)
                Dim op As String
                op = UCase(Trim(inst.opcode))
                If op = MIR_OP_JMP Then
                    If inst.operandCount < 1 Then
                        errText = "cfg: JMP operand missing fn=" & fn.name
                        Return 0
                    End If
                ElseIf op = MIR_OP_JZ Or op = MIR_OP_JNZ Then
                    If inst.operandCount < 2 Then
                        errText = "cfg: JZ/JNZ operand missing fn=" & fn.name
                        Return 0
                    End If
                End If
            Next ii
        Next bi
    Next fi

    errText = ""
    Return 1
End Function

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_mir_cfg_dispatch_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "FUNCTION ADD2(x AS I32, y AS I32) AS I32" & Chr(10) & _
        "ADD2 = x + y" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "MAIN" & Chr(10) & _
        "a = 0" & Chr(10) & _
        "FOR i = 1 TO 3" & Chr(10) & _
        "a += i" & Chr(10) & _
        "NEXT" & Chr(10) & _
        "DO" & Chr(10) & _
        "a = a + 1" & Chr(10) & _
        "EXIT DO" & Chr(10) & _
        "LOOP" & Chr(10) & _
        "IF a > 5 THEN" & Chr(10) & _
        "a = a + 10" & Chr(10) & _
        "ELSE" & Chr(10) & _
        "a = a + 20" & Chr(10) & _
        "END IF" & Chr(10) & _
        "TRY" & Chr(10) & _
        "ASSERT a > 0, ""ok""" & Chr(10) & _
        "THROW 5" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "a = a + 30" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 1" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "OPEN ""tests\\tmp_mir_cfg_dispatch_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "CLOSE #1" & Chr(10) & _
        "END MAIN"

    Dim ps As ParseState
    Dim errText As String
    Dim ok As Integer
    ok = 1

    ok And= AssertTrue(ParseToState(src, ps, errText), "mir-cfg-dispatch parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(ps, errText), "mir-cfg-dispatch semantic: " & errText)

    Dim moduleOut As MIRModule
    ok And= AssertTrue(MIRBuildModuleFromAST(ps, moduleOut, errText), "mir-cfg-dispatch build: " & errText)
    ok And= AssertTrue(ValidateCfgEdges(moduleOut, errText), "mir-cfg-dispatch cfg validation: " & errText)

    Dim resultOut As MIRValue
    ok And= AssertTrue(MIRRunModule(moduleOut, resultOut, errText), "mir-cfg-dispatch run: " & errText)

    Dim outA As Long
    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Close #1

    ok And= AssertTrue(outA = 48, "mir-cfg-dispatch expected final value 48")

    Kill tmpOutPath

    If ok = 0 Then End 1
    Print "PASS mir cfg dispatch full"
    End 0
End Sub

Main
