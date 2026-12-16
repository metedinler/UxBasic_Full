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
        "CLASS Box" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "v AS I32" & Chr(10) & _
        "CONSTRUCTOR()" & Chr(10) & _
        "DESTRUCTOR()" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB BOX_CTOR(self AS I32)" & Chr(10) & _
        "POKED self + OFFSETOF(Box, ""v""), 77" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "SUB BOX_DTOR(self AS I32)" & Chr(10) & _
        "POKED self + OFFSETOF(Box, ""v""), 0" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM p AS Box" & Chr(10) & _
        "p = NEW Box()" & Chr(10) & _
        "DELETE p"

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
    ok And= AssertTrue(X86CodegenEmitNasm(ps, asmText, errText), "x86 codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "bits 32"), "x86 header bits32")
    ok And= AssertTrue(HasTokenCI(asmText, "call calloc"), "NEW allocation emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BOX_CTOR"), "NEW constructor call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BOX_DTOR"), "DELETE destructor call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call free"), "DELETE free emit")

    If ok = 0 Then End 1
    Print "PASS x86 NEW/DELETE codegen"
    End 0
End Sub

Main
