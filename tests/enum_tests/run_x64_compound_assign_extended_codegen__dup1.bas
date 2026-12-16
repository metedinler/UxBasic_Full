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
        "a = 20" & Chr(10) & _
        "a %= 6" & Chr(10) & _
        "a &= 7" & Chr(10) & _
        "a |= 8" & Chr(10) & _
        "a ^= 3" & Chr(10) & _
        "a <<= 1" & Chr(10) & _
        "a >>= 2" & Chr(10) & _
        "DIM f AS F64" & Chr(10) & _
        "f = 5.5" & Chr(10) & _
        "f %= 2.0" & Chr(10) & _
        "PRINT a"

    Dim ps As ParseState
    Dim errText As String
    Dim semErr As String
    Dim ok As Integer
    ok = 1

    ok And= AssertTrue(ParseText(src, ps, errText), "parse source: " & errText)
    ok And= AssertTrue(SemanticAnalyze(ps, semErr), "semantic analyze: " & semErr)

    Dim asmText As String
    errText = ""
    ok And= AssertTrue(X64CodegenEmitNasm(ps, asmText, errText), "x64 compound codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "and rax, rbx"), "integer &= emit")
    ok And= AssertTrue(HasTokenCI(asmText, "or rax, rbx"), "integer |= emit")
    ok And= AssertTrue(HasTokenCI(asmText, "xor rax, rbx"), "integer ^= emit")
    ok And= AssertTrue(HasTokenCI(asmText, "shl rax, cl"), "integer <<= emit")
    ok And= AssertTrue(HasTokenCI(asmText, "sar rax, cl"), "integer >>= emit")
    ok And= AssertTrue(HasTokenCI(asmText, "idiv rbx"), "modulo emit")
    ok And= AssertTrue(HasTokenCI(asmText, "cvttsd2si rax, xmm0"), "float %= lhs convert emit")
    ok And= AssertTrue(HasTokenCI(asmText, "cvtsi2sd xmm0, rax"), "float %= back-convert emit")

    If ok = 0 Then End 1
    Print "PASS x64 compound assign extended codegen"
    End 0
End Sub

Main
