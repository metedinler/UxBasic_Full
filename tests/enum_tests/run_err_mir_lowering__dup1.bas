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

Private Function HasCfgEdge(ByRef module As MIRModule) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            If module.functions(fi).blocks(bi).successorCount > 0 Then Return 1
            If module.functions(fi).blocks(bi).predecessorCount > 0 Then Return 1
        Next bi
    Next fi
    Return 0
End Function

Private Function HasOpcode(ByRef module As MIRModule, ByRef opcodeText As String) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                If UCase(Trim(module.functions(fi).blocks(bi).instructions(ii).opcode)) = UCase(Trim(opcodeText)) Then
                    Return 1
                End If
            Next ii
        Next bi
    Next fi
    Return 0
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_err_mir_lowering_out.bin"
    Kill tmpOutPath

    Dim srcHandled As String
    srcHandled = _
        "MAIN" & Chr(10) & _
        "a = 0" & Chr(10) & _
        "TRY" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 5" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 3" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "a = a + 7" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "OPEN ""tests\\tmp_err_mir_lowering_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "CLOSE #1" & Chr(10) & _
        "END MAIN"

    Dim psHandled As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcHandled, psHandled, errText), "mir-lowering parse handled: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psHandled, errText), "mir-lowering semantic handled: " & errText)

    Dim moduleHandled As MIRModule
    ok And= AssertTrue(MIRBuildModuleFromAST(psHandled, moduleHandled, errText), "mir-lowering build handled: " & errText)
    ok And= AssertTrue(HasCfgEdge(moduleHandled), "cfg finalize should create successor/predecessor edges")
    ok And= AssertTrue(HasOpcode(moduleHandled, MIR_OP_JZ), "try lowering should emit conditional branch")
    ok And= AssertTrue(HasOpcode(moduleHandled, MIR_OP_RET), "mir module must contain RET")

    Dim resultHandled As MIRValue
    ok And= AssertTrue(MIRRunModule(moduleHandled, resultHandled, errText), "mir-lowering run handled: " & errText)
    Dim outA As Long
    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Close #1
    ok And= AssertTrue(outA = 10, "nested try/finally throw must propagate to outer catch")

    Dim srcUncaught As String
    srcUncaught = _
        "MAIN" & Chr(10) & _
        "THROW 9" & Chr(10) & _
        "END MAIN"

    Dim psUncaught As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcUncaught, psUncaught, errText), "mir-lowering parse uncaught: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psUncaught, errText), "mir-lowering semantic uncaught: " & errText)

    Dim moduleUncaught As MIRModule
    ok And= AssertTrue(MIRBuildModuleFromAST(psUncaught, moduleUncaught, errText), "mir-lowering build uncaught: " & errText)

    Dim resultUncaught As MIRValue
    errText = ""
    ok And= AssertTrue(MIRRunModule(moduleUncaught, resultUncaught, errText) = 0, "mir-lowering uncaught throw should fail")
    ok And= AssertTrue(InStr(UCase(errText), "UNCAUGHT") > 0, "mir-lowering uncaught message")

    Kill tmpOutPath

    If ok = 0 Then End 1
    Print "PASS err mir lowering"
    End 0
End Sub

Main
