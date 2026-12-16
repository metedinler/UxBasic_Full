#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/codegen/x64/code_generator.fbs"
#include once "../src/codegen/x86/code_generator.fbs"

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
        "DIM l AS LIST" & Chr(10) & _
        "CALL LISTADD(l, 10)" & Chr(10) & _
        "CALL LISTADD(l, 20)" & Chr(10) & _
        "a = LISTLEN(l)" & Chr(10) & _
        "b = LISTGET(l, 1)" & Chr(10) & _
        "DIM d AS DICT" & Chr(10) & _
        "CALL DICTSET(d, ""A"", 42)" & Chr(10) & _
        "c = DICTGET(d, ""A"")" & Chr(10) & _
        "DIM s AS SET" & Chr(10) & _
        "CALL SETADD(s, ""X"")" & Chr(10) & _
        "e = SETLEN(s)"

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
    ok And= AssertTrue(X86CodegenEmitNasm(ps, asmText, errText), "x86 collection codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "bits 32"), "x86 header bits32")
    ok And= AssertTrue(HasTokenCI(asmText, "call LISTADD"), "LISTADD call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call LISTLEN"), "LISTLEN call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call LISTGET"), "LISTGET call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call DICTSET"), "DICTSET call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call DICTGET"), "DICTGET call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call SETADD"), "SETADD call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call SETLEN"), "SETLEN call emit")

    If ok = 0 Then End 1

    Print "PASS x86 collection codegen"
    End 0
End Sub

Main
