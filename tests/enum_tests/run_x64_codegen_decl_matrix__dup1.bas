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
        "CONST C1 = 5" & Chr(10) & _
        "CONST C2 = C1 + 3" & Chr(10) & _
        "TYPE Vec2" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "y AS I32" & Chr(10) & _
        "END TYPE" & Chr(10) & _
        "CLASS Box" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "PROPERTY P AS I32" & Chr(10) & _
        "GET" & Chr(10) & _
        "RETURN THIS.x + C2" & Chr(10) & _
        "END GET" & Chr(10) & _
        "SET" & Chr(10) & _
        "THIS.x = VALUE" & Chr(10) & _
        "END SET" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB HELLO()" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "FUNCTION ADDONE(a AS I32) AS I32" & Chr(10) & _
        "ADDONE = a + C2" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "DIM p AS Vec2" & Chr(10) & _
        "DIM b AS Box" & Chr(10) & _
        "DIM arr(1) AS I32" & Chr(10) & _
        "REDIM arr(3) AS I32" & Chr(10) & _
        "p.x = 10" & Chr(10) & _
        "p.y = 20" & Chr(10) & _
        "b.P = p.x" & Chr(10) & _
        "arr(0) = ADDONE(b.P)" & Chr(10) & _
        "PRINT arr(0)"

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
    ok And= AssertTrue(X64CodegenEmitNasm(ps, asmText, errText), "x64 decl codegen emit: " & errText)

    ok And= AssertTrue(HasTokenCI(asmText, "global HELLO"), "SUB routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global ADDONE"), "FUNCTION routine emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global BOX_PROPSET_P"), "CLASS property setter emit")
    ok And= AssertTrue(HasTokenCI(asmText, "global BOX_PROPGET_P"), "CLASS property getter emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_decl_schema_v1: dq 1"), "declaration metadata schema emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_type_vec2_size"), "TYPE metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_class_box_size"), "CLASS metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_meta_const_c1_"), "CONST metadata emit")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_var_global_C1") = 0, "CONST does not allocate mutable global slot (C1)")
    ok And= AssertTrue(HasTokenCI(asmText, "__uxb_var_global_C2") = 0, "CONST does not allocate mutable global slot (C2)")

    If ok = 0 Then End 1
    Print "PASS x64 declaration codegen matrix"
    End 0
End Sub

Main
