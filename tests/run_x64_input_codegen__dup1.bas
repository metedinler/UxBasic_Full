#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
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

Private Function HasToken(ByRef textIn As String, ByRef tokenText As String) As Integer
    Return InStr(1, textIn, tokenText) > 0
End Function

Private Sub Main()
    Dim src As String
    src = _
        "DIM i AS I32" & Chr(10) & _
        "DIM d AS F64" & Chr(10) & _
        "DIM s AS STRING" & Chr(10) & _
        "INPUT i" & Chr(10) & _
        "INPUT d" & Chr(10) & _
        "INPUT s"

    Dim ps As ParseState
    Dim errText As String
    Dim ok As Integer
    ok = 1

    ok And= AssertTrue(ParseText(src, ps, errText), "parse source: " & errText)

    Dim asmText As String
    errText = ""
    ok And= AssertTrue(X64CodegenEmitNasm(ps, asmText, errText), "x64 codegen emit: " & errText)

    ok And= AssertTrue(HasToken(asmText, "call __uxb_runtime_input_i32"), "i32 input helper emit")
    ok And= AssertTrue(HasToken(asmText, "call __uxb_runtime_input_f64"), "f64 input helper emit")
    ok And= AssertTrue(HasToken(asmText, "call __uxb_runtime_input_str"), "string input helper emit")
    ok And= AssertTrue(HasToken(asmText, "__uxb_scan_f64: db " & Chr(34) & "%lf" & Chr(34) & ", 0"), "f64 scan format emit")
    ok And= AssertTrue(HasToken(asmText, "__uxb_scan_str: db " & Chr(34) & "%4095s" & Chr(34) & ", 0"), "string scan format emit")

    If ok = 0 Then End 1

    Print "PASS x64 input codegen"
    End 0
End Sub

Main
