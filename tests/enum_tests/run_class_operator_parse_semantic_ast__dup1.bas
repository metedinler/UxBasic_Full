#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Function RTSemanticExpectFail(ByRef src As String, ByRef expectedPart As String, ByRef errOut As String) As Integer
    Dim ps As ParseState
    If RTParseProgram(src, ps, errOut) = 0 Then Return 0

    Dim semErr As String
    If SemanticAnalyze(ps, semErr) <> 0 Then
        errOut = "expected semantic failure"
        Return 0
    End If

    errOut = semErr
    If InStr(UCase(errOut), UCase(expectedPart)) = 0 Then
        errOut = "unexpected semantic error text: " & errOut
        Return 0
    End If
    Return 1
End Function

Private Sub Main()
    Dim errText As String
    Dim semErr As String
    Dim ps As ParseState

    Dim src As String
    src = _
        "CLASS Vec" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "RETURN THIS.x + rhs" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM v AS Vec" & Chr(10) & _
        "v.x = 3" & Chr(10) & _
        "POKED 11100, v.x"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class operator parse | "; errText
        End 1
    End If
    If SemanticAnalyze(ps, semErr) = 0 Then
        Print "FAIL class operator semantic | "; semErr
        End 1
    End If
    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL class operator exec | "; errText
        End 1
    End If
    If RTAssertEq(VMemPeekD(11100), 3, "operator class baseline exec") = 0 Then End 1

    If RTSemanticExpectFail( _
        "CLASS BadOp" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "END CLASS", _
        "duplicate signature", errText) = 0 Then
        Print "FAIL class operator duplicate semantic gate | "; errText
        End 1
    End If

    If RTParseExpectFail( _
        "CLASS BadTok" & Chr(10) & _
        "OPERATOR (rhs AS I32) AS I32" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "END CLASS", _
        "missing ( in signature", errText) = 0 Then
        Print "FAIL class operator token parse gate | "; errText
        End 1
    End If

    Print "PASS class operator parse/semantic"
    End 0
End Sub

Main
