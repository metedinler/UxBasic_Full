#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Sub Main()
    Dim src As String
    src = _
        "DIM a AS I32" & Chr(10) & _
        "DIM b AS I32" & Chr(10) & _
        "DIM c AS I32" & Chr(10) & _
        "DIM x AS I32" & Chr(10) & _
        "EVENT Tick, 7" & Chr(10) & _
        "a = a + 1" & Chr(10) & _
        "END EVENT" & Chr(10) & _
        "THREAD Worker, 3" & Chr(10) & _
        "b = b + 10" & Chr(10) & _
        "END THREAD" & Chr(10) & _
        "PARALEL Job, 4" & Chr(10) & _
        "c = c + 100" & Chr(10) & _
        "END PARALEL" & Chr(10) & _
        "PIPE Pump, 9" & Chr(10) & _
        "x = 15" & Chr(10) & _
        "END PIPE" & Chr(10) & _
        "SLOT EVENT 8" & Chr(10) & _
        "SLOT THREAD 8" & Chr(10) & _
        "SLOT PARALEL 8" & Chr(10) & _
        "SLOT PIPE 8" & Chr(10) & _
        "ON EVENT 7" & Chr(10) & _
        "ON THREAD 3" & Chr(10) & _
        "ON PARALEL 4" & Chr(10) & _
        "ON PIPE 9" & Chr(10) & _
        "TRIGGER EVENT 7" & Chr(10) & _
        "TRIGGER THREAD 3" & Chr(10) & _
        "TRIGGER PARALEL 4" & Chr(10) & _
        "TRIGGER PIPE 9" & Chr(10) & _
        "OFF EVENT 7" & Chr(10) & _
        "TRIGGER EVENT 7" & Chr(10) & _
        "ON EVENT 7" & Chr(10) & _
        "TRIGGER EVENT 7" & Chr(10) & _
        "POKED 6100, a" & Chr(10) & _
        "POKED 6104, b" & Chr(10) & _
        "POKED 6108, c" & Chr(10) & _
        "POKED 6112, x"

    Dim ps As ParseState
    Dim errText As String
    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL slot lane AST parse | "; errText
        End 1
    End If

    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL slot lane AST exec | "; errText
        End 1
    End If

    Dim ok As Integer
    ok = 1
    ok And= RTAssertEq(VMemPeekD(6100), 2, "EVENT trigger + on/off/id flow")
    ok And= RTAssertEq(VMemPeekD(6104), 10, "THREAD trigger")
    ok And= RTAssertEq(VMemPeekD(6108), 100, "PARALEL trigger")
    ok And= RTAssertEq(VMemPeekD(6112), 15, "PIPE trigger body run")

    If ok = 0 Then End 1
    Print "PASS run_slot_lane_exec_ast"
    End 0
End Sub

Main
