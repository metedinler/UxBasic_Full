#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"

Private Function ParseOnly(ByRef src As String, ByRef errText As String) As Integer
    Dim st As LexerState
    LexerInit st, src

    Dim ps As ParseState
    ParserInit ps, st
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If

    errText = ""
    Return 1
End Function

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function ParseMustPass(ByRef src As String, ByRef msg As String) As Integer
    Dim errText As String
    If ParseOnly(src, errText) = 0 Then
        Print "FAIL "; msg; " | "; errText
        Return 0
    End If
    Return 1
End Function

Private Function ParseMustFailContains(ByRef src As String, ByRef needle As String, ByRef msg As String) As Integer
    Dim errText As String
    If ParseOnly(src, errText) <> 0 Then
        Print "FAIL "; msg; " | expected parse failure"
        Return 0
    End If
    If InStr(UCase(errText), UCase(needle)) = 0 Then
        Print "FAIL "; msg; " | unexpected parse text: "; errText
        Return 0
    End If
    Return 1
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1

    Dim srcTryCatch As String
    srcTryCatch = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 1" & Chr(10) & _
        "CATCH e" & Chr(10) & _
        "PRINT e" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"
    ok And= ParseMustPass(srcTryCatch, "parse TRY+CATCH")

    Dim srcTryFinally As String
    srcTryFinally = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "ASSERT 1, ""ok""" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "PRINT 1" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"
    ok And= ParseMustPass(srcTryFinally, "parse TRY+FINALLY")

    Dim srcTryBoth As String
    srcTryBoth = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 3" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "PRINT 1" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "PRINT 2" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"
    ok And= ParseMustPass(srcTryBoth, "parse TRY+CATCH+FINALLY")

    Dim srcTryInvalid As String
    srcTryInvalid = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "PRINT 1" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"
    ok And= ParseMustFailContains(srcTryInvalid, "CATCH OR FINALLY IS REQUIRED", "reject TRY without CATCH/FINALLY")

    ok And= ParseMustFailContains("THROW", "THROW: EXPRESSION EXPECTED", "reject THROW without expression")
    ok And= ParseMustFailContains("ASSERT", "ASSERT: CONDITION EXPRESSION EXPECTED", "reject ASSERT without condition")
    ok And= ParseMustFailContains("ASSERT 1,", "ASSERT: MESSAGE EXPRESSION EXPECTED", "reject ASSERT without message expression")

    Dim srcDllArgs As String
    srcDllArgs = _
        "MAIN" & Chr(10) & _
        "CALL(DLL, ""kernel32.dll"", ""GetTickCount"", I32, 1, 2, 3, 4, 5, 6, 7, 8)" & Chr(10) & _
        "END MAIN"
    ok And= ParseMustPass(srcDllArgs, "parse CALL(DLL) 8 args")

    If ok = 0 Then End 1
    Print "PASS err parser errorflow"
    End 0
End Sub

Main
