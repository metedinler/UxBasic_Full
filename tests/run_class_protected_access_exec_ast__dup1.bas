#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Sub Main()
    Dim errText As String
    Dim ok As Integer
    ok = 1

    Dim srcProtectedOk As String
    srcProtectedOk = _
        "CLASS Base" & Chr(10) & _
        "PROTECTED" & Chr(10) & _
        "VIRTUAL METHOD Guard() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Child EXTENDS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Probe() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASE_GUARD(self AS I32) AS I32" & Chr(10) & _
        "BASE_GUARD = 77" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION CHILD_PROBE(self AS I32) AS I32" & Chr(10) & _
        "DIM c AS Child" & Chr(10) & _
        "CHILD_PROBE = c.GUARD()" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "POKED 9930, CHILD_PROBE(0)"

    Dim psProtectedOk As ParseState
    If RTParseProgram(srcProtectedOk, psProtectedOk, errText) = 0 Then
        Print "FAIL protected parse | "; errText
        End 1
    End If

    errText = ""
    If RTExecProgram(psProtectedOk, errText) = 0 Then
        Print "FAIL protected exec | "; errText
        End 1
    End If

    ok And= RTAssertEq(VMemPeekD(9930), 77, "PROTECTED allows derived class routine access")

    Dim srcProtectedDenied As String
    srcProtectedDenied = _
        "CLASS Base" & Chr(10) & _
        "PROTECTED" & Chr(10) & _
        "VIRTUAL METHOD Guard() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Child EXTENDS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Probe() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASE_GUARD(self AS I32) AS I32" & Chr(10) & _
        "BASE_GUARD = 77" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION OUTSIDE() AS I32" & Chr(10) & _
        "DIM c AS Child" & Chr(10) & _
        "OUTSIDE = c.GUARD()" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "POKED 9932, OUTSIDE()"

    If RTExecExpectFail(srcProtectedDenied, "access denied", errText) = 0 Then
        Print "FAIL protected-access fail-fast | "; errText
        End 1
    End If

    If ok = 0 Then End 1

    Print "PASS class protected access exec_ast"
    End 0
End Sub

Main
