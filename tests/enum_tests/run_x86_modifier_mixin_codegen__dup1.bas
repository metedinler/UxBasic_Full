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
        "CLASS Cfg" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "STATIC count AS I32" & Chr(10) & _
        "READONLY build AS I32" & Chr(10) & _
        "MUTABLE cache AS I32" & Chr(10) & _
        "IMMUTABLE frozen AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "ABSTRACT CLASS AbsA" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FINAL CLASS ClosedA" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SEALED CLASS ClosedB" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS BaseM" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Ping() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildMix" & Chr(10) & _
        "MIXIN BaseM" & Chr(10) & _
        "DECORATOR Trace(1, ""X"")" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASEM_PING(self AS I32) AS I32" & Chr(10) & _
        "RETURN 77" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "DIM c AS ChildMix" & Chr(10) & _
        "v = c.Ping()"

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
    ok And= AssertTrue(X86CodegenEmitNasm(ps, asmText, errText), "x86 modifier/mixin codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "bits 32"), "x86 header bits32")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_cfg_size"), "CFG metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_absa_size"), "ABSTRACT class metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_closeda_size"), "FINAL class metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_closedb_size"), "SEALED class metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_childmix_size"), "MIXIN class metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_runtime_class_vtables:"), "class vtable support emit")
    ok And= AssertTrue(HasTokenCI(asmText, "call BASEM_PING"), "mixin inherited method dispatch emit")

    If ok = 0 Then End 1
    Print "PASS x86 modifier+mixin codegen"
    End 0
End Sub

Main
