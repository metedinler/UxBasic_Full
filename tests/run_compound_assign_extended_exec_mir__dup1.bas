#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_compound_assign_extended_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "a = 20" & Chr(10) & _
        "a %= 6" & Chr(10) & _
        "a &= 7" & Chr(10) & _
        "a |= 8" & Chr(10) & _
        "a ^= 3" & Chr(10) & _
        "a <<= 1" & Chr(10) & _
        "a >>= 2" & Chr(10) & _
        "OPEN ""tests\\tmp_compound_assign_extended_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    Dim mirResult As MIRValue
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL compound assign MIR parse | "; errText
        End 1
    End If

    If RTMIRRunProgram(ps, errText, mirResult) = 0 Then
        Print "FAIL compound assign MIR run | "; errText
        End 1
    End If

    Dim outA As Long
    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Close #1

    If RTMIRAssertEq(outA, 4, "extended compound assignment chain result") = 0 Then End 1

    Kill tmpOutPath
    Print "PASS compound assign extended MIR exec"
    End 0
End Sub

Main
