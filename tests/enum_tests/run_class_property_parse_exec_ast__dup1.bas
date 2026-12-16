#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Sub Main()
    Dim errText As String
    Dim semErr As String
    Dim ps As ParseState

    Dim src As String
    src = _
        "CLASS Config" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "PROPERTY Name AS STRING" & Chr(10) & _
        "PROPERTY Version AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM c AS Config" & Chr(10) & _
        "c.Version = 42" & Chr(10) & _
        "POKED 11000, c.Version"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class property parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, semErr) = 0 Then
        Print "FAIL class property semantic | "; semErr
        End 1
    End If

    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL class property exec | "; errText
        End 1
    End If

    If RTAssertEq(VMemPeekD(11000), 42, "PROPERTY storage read/write") = 0 Then End 1

    If RTParseExpectFail( _
        "CLASS Bad" & Chr(10) & _
        "PROPERTY P I32" & Chr(10) & _
        "END CLASS", _
        "PROPERTY: AS type expected", errText) = 0 Then
        Print "FAIL class property AS gate | "; errText
        End 1
    End If

    If RTParseExpectFail( _
        "CLASS Dup" & Chr(10) & _
        "PROPERTY Name AS STRING" & Chr(10) & _
        "Name AS I32" & Chr(10) & _
        "END CLASS", _
        "duplicate member name", errText) = 0 Then
        Print "FAIL class property duplicate gate | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "CLASS GetOnly" & Chr(10) & _
        "PROPERTY P AS I32 GET" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM g AS GetOnly" & Chr(10) & _
        "g.P = 7", _
        "property SET accessor denied", errText) = 0 Then
        Print "FAIL class property SET gate | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "CLASS SetOnly" & Chr(10) & _
        "PROPERTY P AS I32 SET" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM s AS SetOnly" & Chr(10) & _
        "POKED 11004, s.P", _
        "property GET accessor denied", errText) = 0 Then
        Print "FAIL class property GET gate | "; errText
        End 1
    End If

    src = _
        "CLASS PropBody" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "PROPERTY P AS I32" & Chr(10) & _
        "GET" & Chr(10) & _
        "RETURN THIS.x" & Chr(10) & _
        "END GET" & Chr(10) & _
        "SET" & Chr(10) & _
        "THIS.x = VALUE" & Chr(10) & _
        "END SET" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM q AS PropBody" & Chr(10) & _
        "q.P = 99" & Chr(10) & _
        "POKED 11008, q.P"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class property body parse | "; errText
        End 1
    End If
    If SemanticAnalyze(ps, semErr) = 0 Then
        Print "FAIL class property body semantic | "; semErr
        End 1
    End If
    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL class property body exec | "; errText
        End 1
    End If
    If RTAssertEq(VMemPeekD(11008), 99, "PROPERTY GET/SET body runtime") = 0 Then End 1

    If RTParseExpectFail( _
        "CLASS BadBody" & Chr(10) & _
        "PROPERTY P AS I32" & Chr(10) & _
        "GET" & Chr(10) & _
        "RETURN 1" & Chr(10) & _
        "END CLASS", _
        "missing END GET", errText) = 0 Then
        Print "FAIL class property END GET gate | "; errText
        End 1
    End If

    Print "PASS class property parse/semantic/runtime"
    End 0
End Sub

Main
