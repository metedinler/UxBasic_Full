#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"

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

Private Function RunAst(ByRef src As String, ByRef errText As String) As Integer
    Dim ps As ParseState
    If ParseToState(src, ps, errText) = 0 Then Return 0
    If SemanticAnalyze(ps, errText) = 0 Then Return 0
    Return ExecRunMemoryProgram(ps, errText)
End Function

Private Function RunMir(ByRef src As String, ByRef errText As String) As Integer
    Dim ps As ParseState
    If ParseToState(src, ps, errText) = 0 Then Return 0
    If SemanticAnalyze(ps, errText) = 0 Then Return 0

    Dim m As MIRModule
    If MIRBuildModuleFromAST(ps, m, errText) = 0 Then Return 0

    Dim resultOut As MIRValue
    Return MIRRunModule(m, resultOut, errText)
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1
    Dim astOutPath As String
    Dim mirOutPath As String
    astOutPath = "tests\\tmp_err_parity_ast.bin"
    mirOutPath = "tests\\tmp_err_parity_mir.bin"
    Kill astOutPath
    Kill mirOutPath

    Dim srcHandledAst As String
    srcHandledAst = _
        "MAIN" & Chr(10) & _
        "a = 0" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 3" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "a = 4" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 6" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "OPEN ""tests\\tmp_err_parity_ast.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "CLOSE #1" & Chr(10) & _
        "END MAIN"

    Dim srcHandledMir As String
    srcHandledMir = _
        "MAIN" & Chr(10) & _
        "a = 0" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 3" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "a = 4" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 6" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "OPEN ""tests\\tmp_err_parity_mir.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "CLOSE #1" & Chr(10) & _
        "END MAIN"

    Dim errText As String
    ok And= AssertTrue(RunAst(srcHandledAst, errText), "parity ast handled run: " & errText)
    Dim outAst As Long
    Open astOutPath For Binary As #1
    Get #1, 1, outAst
    Close #1
    ok And= AssertTrue(outAst = 10, "parity ast handled value")

    errText = ""
    ok And= AssertTrue(RunMir(srcHandledMir, errText), "parity mir handled run: " & errText)
    Dim outMir As Long
    Open mirOutPath For Binary As #1
    Get #1, 1, outMir
    Close #1
    ok And= AssertTrue(outMir = 10, "parity mir handled value")

    Dim srcUncaught As String
    srcUncaught = _
        "MAIN" & Chr(10) & _
        "THROW 12" & Chr(10) & _
        "END MAIN"

    errText = ""
    ok And= AssertTrue(RunAst(srcUncaught, errText) = 0, "parity ast uncaught should fail")
    ok And= AssertTrue(InStr(UCase(errText), "THROW 12") > 0, "parity ast uncaught message")

    errText = ""
    ok And= AssertTrue(RunMir(srcUncaught, errText) = 0, "parity mir uncaught should fail")
    ok And= AssertTrue(InStr(UCase(errText), "UNCAUGHT") > 0, "parity mir uncaught message")

    Kill astOutPath
    Kill mirOutPath

    If ok = 0 Then End 1
    Print "PASS err codegen parity gate"
    End 0
End Sub

Main
