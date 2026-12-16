#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Function RunExpectSemanticFail(ByRef src As String, ByRef expectedPart As String, ByRef failMsg As String) As Integer
    Dim ps As ParseState
    Dim errText As String

    If RTMIRParseProgram(src, ps, errText) = 0 Then
        failMsg = "parse failed unexpectedly: " & errText
        Return 0
    End If

    If SemanticAnalyze(ps, errText) <> 0 Then
        failMsg = "expected semantic failure"
        Return 0
    End If

    If InStr(UCase(errText), UCase(expectedPart)) = 0 Then
        failMsg = "unexpected semantic error text: " & errText
        Return 0
    End If

    Return 1
End Function

Private Function RunMirSuccess(ByRef src As String, ByRef failMsg As String) As Integer
    Dim ps As ParseState
    Dim errText As String
    Dim mirResult As MIRValue

    If RTMIRParseProgram(src, ps, errText) = 0 Then
        failMsg = "parse failed unexpectedly: " & errText
        Return 0
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        failMsg = "semantic failed unexpectedly: " & errText
        Return 0
    End If

    If RTMIRRunProgram(ps, errText, mirResult) = 0 Then
        failMsg = "MIR run failed unexpectedly: " & errText
        Return 0
    End If

    Return 1
End Function

Private Sub Main()
    Dim failMsg As String

    If RunExpectSemanticFail( _
        "ABSTRACT CLASS AbsA" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM p AS I32" & Chr(10) & _
        "p = NEW AbsA()", _
        "NEW TARGET CLASS IS ABSTRACT", failMsg) = 0 Then
        Print "FAIL abstract semantic lock | "; failMsg
        End 1
    End If

    If RunExpectSemanticFail( _
        "FINAL CLASS BaseF" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildF EXTENDS BaseF" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "y AS I32" & Chr(10) & _
        "END CLASS", _
        "CANNOT EXTEND FINAL/SEALED BASE", failMsg) = 0 Then
        Print "FAIL FINAL semantic lock | "; failMsg
        End 1
    End If

    If RunExpectSemanticFail( _
        "SEALED CLASS BaseS" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildS EXTENDS BaseS" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "y AS I32" & Chr(10) & _
        "END CLASS", _
        "CANNOT EXTEND FINAL/SEALED BASE", failMsg) = 0 Then
        Print "FAIL SEALED semantic lock | "; failMsg
        End 1
    End If

    If RunMirSuccess( _
        "ABSTRACT CLASS AbsOk" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FINAL CLASS ClosedOk" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SEALED CLASS SealedOk" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM n AS I32" & Chr(10) & _
        "n = 5", failMsg) = 0 Then
        Print "FAIL abstract/final MIR success path | "; failMsg
        End 1
    End If

    Print "PASS class abstract/final MIR gates"
    End 0
End Sub

Main
