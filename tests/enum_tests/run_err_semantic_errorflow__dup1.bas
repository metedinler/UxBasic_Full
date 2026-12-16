#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"

Private Function ParseToState(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim lx As LexerState
    LexerInit lx, src
    ParserInit ps, lx
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

Private Function FindNodeByKind(ByRef ps As ParseState, ByRef kindText As String) As Integer
    Dim target As String
    target = UCase(Trim(kindText))
    Dim i As Integer
    For i = 0 To ps.ast.count - 1
        If UCase(Trim(ps.ast.nodes(i).kind)) = target Then Return i
    Next i
    Return -1
End Function

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function ExpectSemanticFail(ByRef ps As ParseState, ByRef needle As String, ByRef msg As String) As Integer
    Dim errText As String
    If SemanticAnalyze(ps, errText) <> 0 Then
        Print "FAIL "; msg; " | expected semantic failure"
        Return 0
    End If
    If InStr(UCase(errText), UCase(needle)) = 0 Then
        Print "FAIL "; msg; " | unexpected semantic text: "; errText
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
        "TRY" & Chr(10) & _
        "ASSERT 1, ""ok""" & Chr(10) & _
        "THROW 1" & Chr(10) & _
        "CATCH e" & Chr(10) & _
        "PRINT e" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "PRINT 2" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"

    Dim psOk As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcOk, psOk, errText), "semantic-errorflow parse baseline: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psOk, errText), "semantic-errorflow baseline analyze: " & errText)

    Dim srcMultiCatch As String
    srcMultiCatch = _
        "MAIN" & Chr(10) & _
        "TRY" & Chr(10) & _
        "THROW 1" & Chr(10) & _
        "CATCH e1" & Chr(10) & _
        "PRINT e1" & Chr(10) & _
        "CATCH e2" & Chr(10) & _
        "PRINT e2" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "END MAIN"
    Dim psMultiCatch As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcMultiCatch, psMultiCatch, errText), "semantic-errorflow parse multi-catch: " & errText)
    ok And= ExpectSemanticFail(psMultiCatch, "BIRDEN FAZLA CATCH", "semantic should reject multiple CATCH")

    Dim psTryMut As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcOk, psTryMut, errText), "semantic-errorflow parse try mutate: " & errText)
    Dim tryNode As Integer
    tryNode = FindNodeByKind(psTryMut, "TRY_STMT")
    ok And= AssertTrue(tryNode <> -1, "semantic-errorflow find TRY_STMT")
    If tryNode <> -1 Then
        Dim tryBody As Integer
        tryBody = psTryMut.ast.nodes(tryNode).firstChild
        If tryBody <> -1 Then psTryMut.ast.nodes(tryBody).kind = "CATCH_PART"
    End If
    ok And= ExpectSemanticFail(psTryMut, "ILK COCUK TRY_BODY", "semantic should enforce TRY first child")

    Dim psThrowMut As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState("THROW 9", psThrowMut, errText), "semantic-errorflow parse throw mutate: " & errText)
    Dim throwNode As Integer
    throwNode = FindNodeByKind(psThrowMut, "THROW_STMT")
    ok And= AssertTrue(throwNode <> -1, "semantic-errorflow find THROW_STMT")
    If throwNode <> -1 Then
        psThrowMut.ast.nodes(throwNode).firstChild = -1
    End If
    ok And= ExpectSemanticFail(psThrowMut, "THROW TEK BIR IFADE", "semantic should enforce THROW arity")

    Dim psAssertMut As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState("ASSERT 1, 2", psAssertMut, errText), "semantic-errorflow parse assert mutate: " & errText)
    Dim assertNode As Integer
    assertNode = FindNodeByKind(psAssertMut, "ASSERT_STMT")
    ok And= AssertTrue(assertNode <> -1, "semantic-errorflow find ASSERT_STMT")
    If assertNode <> -1 Then
        psAssertMut.ast.nodes(assertNode).firstChild = -1
    End If
    ok And= ExpectSemanticFail(psAssertMut, "ASSERT KOSUL VEYA KOSUL+MESAJ", "semantic should enforce ASSERT condition")

    If ok = 0 Then End 1
    Print "PASS err semantic errorflow"
    End 0
End Sub

Main
