#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_slot_lane_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "DIM a AS I32" & Chr(10) & _
        "DIM x AS I32" & Chr(10) & _
        "EVENT Tick, 7" & Chr(10) & _
        "a = 42" & Chr(10) & _
        "END EVENT" & Chr(10) & _
        "PIPE Pump, 9" & Chr(10) & _
        "OUTPUT = 15" & Chr(10) & _
        "END PIPE" & Chr(10) & _
        "SLOT EVENT 8" & Chr(10) & _
        "SLOT PIPE 4" & Chr(10) & _
        "ON EVENT ""Tick""" & Chr(10) & _
        "TRIGGER EVENT ""Tick""" & Chr(10) & _
        "OFF EVENT ""Tick""" & Chr(10) & _
        "TRIGGER EVENT ""Tick""" & Chr(10) & _
        "ON EVENT 7" & Chr(10) & _
        "TRIGGER EVENT 7" & Chr(10) & _
        "ON PIPE ""Pump""" & Chr(10) & _
        "x = 5 |> Pump" & Chr(10) & _
        "OPEN ""tests\\tmp_slot_lane_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "PUT #1, 5, 4, x" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    Dim mirResult As MIRValue
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL slot lane MIR parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL slot lane MIR semantic | "; errText
        End 1
    End If

    If RTMIRRunProgram(ps, errText, mirResult) = 0 Then
        Print "FAIL slot lane MIR run | "; errText
        End 1
    End If

    Dim outA As Long
    Dim outX As Long

    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Get #1, 5, outX
    Close #1

    Dim ok As Integer
    ok = 1
    ok And= RTMIRAssertEq(outA, 42, "slot trigger on/off/id path")
    ok And= RTMIRAssertEq(outX, 15, "pipe lane OUTPUT passthrough")

    Kill tmpOutPath
    If ok = 0 Then End 1

    Print "PASS slot lane MIR exec"
    End 0
End Sub

Main
