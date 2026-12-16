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
        "DIM i AS I32" & Chr(10) & _
        "DIM d AS F64" & Chr(10) & _
        "DIM s AS STRING" & Chr(10) & _
        "INPUT i" & Chr(10) & _
        "INPUT d" & Chr(10) & _
        "INPUT s" & Chr(10) & _
        "OPEN ""tests\\tmp_x86_codegen_io_matrix.bin"" FOR BINARY AS #3" & Chr(10) & _
        "i = 1234" & Chr(10) & _
        "PUT #3, 1, 4, i" & Chr(10) & _
        "SEEK #3, 1" & Chr(10) & _
        "GET #3, 1, 4, i" & Chr(10) & _
        "CLOSE #3" & Chr(10) & _
        "PRINT i"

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
    ok And= AssertTrue(X86CodegenEmitNasm(ps, asmText, errText), "x86 io codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "bits 32"), "x86 header bits32")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_runtime_input_i32"), "INPUT i32 emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_runtime_input_f64"), "INPUT f64 emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_runtime_input_str"), "INPUT string emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_file_open"), "OPEN emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_file_put_i32"), "PUT emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_file_seek"), "SEEK emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_file_get_i32"), "GET emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_file_close"), "CLOSE emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_file_open:"), "OPEN helper body emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_file_close:"), "CLOSE helper body emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_file_seek:"), "SEEK helper body emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_file_get_i32:"), "GET helper body emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_file_put_i32:"), "PUT helper body emit")

    If ok = 0 Then End 1
    Print "PASS x86 io codegen matrix"
    End 0
End Sub

Main
