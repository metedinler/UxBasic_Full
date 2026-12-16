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
        "CLASS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Touch() AS I32" & Chr(10) & _
        "METHOD Mark()" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Child EXTENDS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Touch() AS I32" & Chr(10) & _
        "METHOD Mark()" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASE_TOUCH(self AS I32) AS I32" & Chr(10) & _
        "RETURN 7" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION CHILD_TOUCH(self AS I32) AS I32" & Chr(10) & _
        "RETURN SUPER.Touch() + 5" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "SUB BASE_MARK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "SUB CHILD_MARK(self AS I32)" & Chr(10) & _
        "CALL SUPER.Mark()" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM c AS Child" & Chr(10) & _
        "CALL c.Mark()" & Chr(10) & _
        "x = c.Touch()" & Chr(10) & _
        "POKED 9100, INSTANCEOF(c, Child)" & Chr(10) & _
        "POKED 9104, INSTANCEOF(c, Base)" & Chr(10) & _
        "POKED 9108, INSTANCEOF(c, ""Child"")"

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
    ok And= AssertTrue(HasTokenCI(asmText, "call BASE_TOUCH"), "SUPER.Touch() base direct call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BASE_MARK"), "SUPER.Mark() base direct call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_runtime_instanceof:"), "INSTANCEOF helper routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call __uxb_runtime_instanceof"), "INSTANCEOF call emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_runtime_class_vtables:"), "INSTANCEOF class vtable table emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_runtime_class_base_ids:"), "INSTANCEOF base chain table emit")

    If ok = 0 Then End 1
    Print "PASS x86 super+instanceof codegen"
    End 0
End Sub

Main
