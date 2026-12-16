#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/codegen/x64/code_generator.fbs"

Private Function ParseText(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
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

Private Function HasTokenCI(ByRef textIn As String, ByRef tokenText As String) As Integer
    Return InStr(1, UCase(textIn), UCase(tokenText)) > 0
End Function

Private Sub Main()
    Dim src As String
    src = _
        "CLASS Box" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "PROPERTY P AS I32" & Chr(10) & _
        "GET" & Chr(10) & _
        "RETURN THIS.x" & Chr(10) & _
        "END GET" & Chr(10) & _
        "SET" & Chr(10) & _
        "THIS.x = VALUE" & Chr(10) & _
        "END SET" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "RETURN THIS.x + rhs" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Meter" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD READF() AS F64" & Chr(10) & _
        "RETURN 2.5" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM b AS Box" & Chr(10) & _
        "DIM m AS Meter" & Chr(10) & _
        "DIM q AS F64" & Chr(10) & _
        "b.P = 10" & Chr(10) & _
        "POKED 14000, b.P" & Chr(10) & _
        "POKED 14004, b + 4" & Chr(10) & _
        "q = m.READF()" & Chr(10) & _
        "POKED 14008, CINT(q * 10)"

    Dim ps As ParseState
    Dim errText As String
    Dim semErr As String
    Dim ok As Integer
    ok = 1

    ok And= AssertTrue(ParseText(src, ps, errText), "parse source: " & errText)
    semErr = ""
    ok And= AssertTrue(SemanticAnalyze(ps, semErr), "semantic analyze: " & semErr)

    Dim asmText As String
    errText = ""
    ok And= AssertTrue(X64CodegenEmitNasm(ps, asmText, errText), "x64 codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "global BOX_PROPGET_P"), "getter routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global BOX_PROPSET_P"), "setter routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global BOX_OP_ADD"), "operator routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global METER_READF"), "float method routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BOX_PROPSET_P"), "property setter call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BOX_PROPGET_P"), "property getter call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BOX_OP_ADD"), "operator call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call METER_READF"), "float method call emit")

    If ok = 0 Then End 1

    Print "PASS x64 property/operator codegen"
    End 0
End Sub

Main
