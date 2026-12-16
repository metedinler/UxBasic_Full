#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Function RunExpectMirFail(ByRef src As String, ByRef expectedPart As String, ByRef failMsg As String) As Integer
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

    If RTMIRRunProgram(ps, errText, mirResult) <> 0 Then
        failMsg = "expected MIR runtime failure"
        Return 0
    End If

    If InStr(UCase(errText), UCase(expectedPart)) = 0 Then
        failMsg = "unexpected MIR error text: " & errText
        Return 0
    End If

    Return 1
End Function

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_class_modifier_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "CLASS Counter" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "STATIC count AS I32" & Chr(10) & _
        "MUTABLE value AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM a AS Counter" & Chr(10) & _
        "DIM b AS Counter" & Chr(10) & _
        "a.count = 7" & Chr(10) & _
        "b.count = b.count + 5" & Chr(10) & _
        "a.value = 11" & Chr(10) & _
        "b.value = 22" & Chr(10) & _
        "OPEN ""tests\\tmp_class_modifier_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a.count" & Chr(10) & _
        "PUT #1, 5, 4, b.count" & Chr(10) & _
        "PUT #1, 9, 4, a.value" & Chr(10) & _
        "PUT #1, 13, 4, b.value" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    Dim mirResult As MIRValue
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class modifier MIR parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL class modifier MIR semantic | "; errText
        End 1
    End If

    If RTMIRRunProgram(ps, errText, mirResult) = 0 Then
        Print "FAIL class modifier MIR run | "; errText
        End 1
    End If

    Dim outStaticA As Long
    Dim outStaticB As Long
    Dim outMutA As Long
    Dim outMutB As Long

    Open tmpOutPath For Binary As #1
    Get #1, 1, outStaticA
    Get #1, 5, outStaticB
    Get #1, 9, outMutA
    Get #1, 13, outMutB
    Close #1
    Kill tmpOutPath

    Dim ok As Integer
    ok = 1
    ok And= RTMIRAssertEq(outStaticA, 12, "STATIC field shared read via first instance (MIR)")
    ok And= RTMIRAssertEq(outStaticB, 12, "STATIC field shared read via second instance (MIR)")
    ok And= RTMIRAssertEq(outMutA, 11, "MUTABLE field keeps per-instance value a (MIR)")
    ok And= RTMIRAssertEq(outMutB, 22, "MUTABLE field keeps per-instance value b (MIR)")

    Dim failMsg As String
    If RunExpectMirFail( _
        "CLASS Guard" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "READONLY ro AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM g AS Guard" & Chr(10) & _
        "g.ro = 1", _
        "READONLY/IMMUTABLE FIELD ASSIGNMENT DENIED", failMsg) = 0 Then
        Print "FAIL class modifier MIR readonly lock | "; failMsg
        End 1
    End If

    If ok = 0 Then End 1

    Print "PASS class modifier MIR exec"
    End 0
End Sub

Main
