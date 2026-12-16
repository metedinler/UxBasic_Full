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
        "n = 0" & Chr(10) & _
        "FOR i = 1 TO 3" & Chr(10) & _
        "IF i = 2 THEN" & Chr(10) & _
        "EXIT IF" & Chr(10) & _
        "END IF" & Chr(10) & _
        "n = n + i" & Chr(10) & _
        "NEXT" & Chr(10) & _
        "DO" & Chr(10) & _
        "n = n + 1" & Chr(10) & _
        "EXIT" & Chr(10) & _
        "LOOP" & Chr(10) & _
        "SELECT CASE n" & Chr(10) & _
        "CASE 4" & Chr(10) & _
        "GOSUB worker" & Chr(10) & _
        "CASE ELSE" & Chr(10) & _
        "GOTO done" & Chr(10) & _
        "END SELECT" & Chr(10) & _
        "worker:" & Chr(10) & _
        "n = n + 10" & Chr(10) & _
        "RETURN" & Chr(10) & _
        "done:" & Chr(10) & _
        "PRINT n"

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
    ok And= AssertTrue(X86CodegenEmitNasm(ps, asmText, errText), "x86 flow codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "bits 32"), "x86 header bits32")
    ok And= AssertTrue(HasTokenCI(asmText, "for_start"), "FOR loop label emit")
    ok And= AssertTrue(HasTokenCI(asmText, "if_end"), "IF end label emit")
    ok And= AssertTrue(HasTokenCI(asmText, "select_end"), "SELECT CASE end label emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_label_") And HasTokenCI(asmText, "worker"), "GOSUB call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "jmp __uxb_label_") And HasTokenCI(asmText, "done"), "GOTO jump emit")
    ok And= AssertTrue(HasTokenCI(asmText, "stmt: EXIT"), "EXIT emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_runtime_print"), "PRINT emit")

    If ok = 0 Then End 1
    Print "PASS x86 flow codegen matrix"
    End 0
End Sub

Main
