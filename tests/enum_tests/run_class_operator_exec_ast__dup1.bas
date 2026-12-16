#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Sub Main()
    Dim errText As String

    Dim src As String
    src = _
        "CLASS Box" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Holder" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "child AS Box" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BOX_OP_ADD(self AS I32, rhs AS I32) AS I32" & Chr(10) & _
        "BOX_OP_ADD = rhs + 77" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "DIM b AS Box" & Chr(10) & _
        "DIM h AS Holder" & Chr(10) & _
        "h.child = b" & Chr(10) & _
        "POKED 13000, b + 5" & Chr(10) & _
        "POKED 13008, h.child + 9" & Chr(10) & _
        "POKED 13004, 5 + 6"

    Dim ps As ParseState
    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class-operator parse | "; errText
        End 1
    End If

    errText = ""
    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL class-operator exec | "; errText
        End 1
    End If

    If RTAssertEq(VMemPeekD(13000), 82, "operator overload dispatch") = 0 Then End 1
    If RTAssertEq(VMemPeekD(13008), 86, "operator overload field receiver dispatch") = 0 Then End 1
    If RTAssertEq(VMemPeekD(13004), 11, "plain integer binary fallback") = 0 Then End 1

    Print "PASS class operator exec_ast"
    End 0
End Sub

Main
