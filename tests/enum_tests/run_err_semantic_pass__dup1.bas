#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"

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

Private Sub Main()
    Dim ok As Integer
    ok = 1

    Dim srcOk As String
    srcOk = _
        "MAIN" & Chr(10) & _
        "a = 0" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 404" & Chr(10) & _
        "CATCH err" & Chr(10) & _
        "a = 1" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 10" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "ASSERT a = 11, ""unexpected""" & Chr(10) & _
        "POKED 9300, a" & Chr(10) & _
        "END MAIN"

    Dim ps As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcOk, ps, errText), "err semantic parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(ps, errText), "err semantic analyze: " & errText)

    Dim srcParseFail As String
    srcParseFail = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "PRINT 1" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "PRINT 2" & Chr(10) & _
        "END MAIN"

    Dim psFail As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcParseFail, psFail, errText) = 0, "err semantic parser should reject missing END TRY")

    If ok = 0 Then End 1
    Print "PASS err semantic pass"
    End 0
End Sub

Main
