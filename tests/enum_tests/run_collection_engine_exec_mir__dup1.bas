#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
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
    tmpOutPath = "tests\\tmp_collection_engine_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "DIM l AS LIST" & Chr(10) & _
        "CALL LISTADD(l, 10)" & Chr(10) & _
        "CALL LISTADD(l, 20)" & Chr(10) & _
        "a = LISTLEN(l)" & Chr(10) & _
        "b = LISTGET(l, 1)" & Chr(10) & _
        "DIM d AS DICT" & Chr(10) & _
        "CALL DICTSET(d, ""A"", 42)" & Chr(10) & _
        "c = DICTGET(d, ""A"")" & Chr(10) & _
        "DIM s AS SET" & Chr(10) & _
        "CALL SETADD(s, ""X"")" & Chr(10) & _
        "e = SETLEN(s)" & Chr(10) & _
        "OPEN ""tests\\tmp_collection_engine_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "PUT #1, 5, 4, b" & Chr(10) & _
        "PUT #1, 9, 4, c" & Chr(10) & _
        "PUT #1, 13, 4, e" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    Dim mirResult As MIRValue
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL collection MIR parse | "; errText
        End 1
    End If

    If RTMIRRunProgram(ps, errText, mirResult) = 0 Then
        Print "FAIL collection MIR run | "; errText
        End 1
    End If

    Dim outA As Long
    Dim outB As Long
    Dim outC As Long
    Dim outE As Long

    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Get #1, 5, outB
    Get #1, 9, outC
    Get #1, 13, outE
    Close #1

    Dim ok As Integer
    ok = 1
    ok And= RTMIRAssertEq(outA, 2, "LISTLEN after two adds")
    ok And= RTMIRAssertEq(outB, 20, "LISTGET index 1")
    ok And= RTMIRAssertEq(outC, 42, "DICTGET existing key")
    ok And= RTMIRAssertEq(outE, 1, "SETLEN after one add")

    Dim failMsg As String
    If RunExpectMirFail("DIM d AS DICT" & Chr(10) & "x = DICTGET(d, ""MISSING"")", "DICT KEY NOT FOUND", failMsg) = 0 Then
        Print "FAIL collection MIR fail-fast | "; failMsg
        End 1
    End If

    Kill tmpOutPath

    If ok = 0 Then End 1

    Print "PASS collection engine MIR exec"
    End 0
End Sub

Main
