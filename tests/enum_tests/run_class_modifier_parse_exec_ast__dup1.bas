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
    Dim ok As Integer
    ok = 1

    Dim src As String
    Dim ps As ParseState

    src = _
        "CLASS Cfg" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "STATIC count AS I32" & Chr(10) & _
        "READONLY build AS I32" & Chr(10) & _
        "MUTABLE cache AS I32" & Chr(10) & _
        "IMMUTABLE frozen AS I32" & Chr(10) & _
        "STATIC METHOD Ping() AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION CFG_PING() AS I32" & Chr(10) & _
        "RETURN 1" & Chr(10) & _
        "END FUNCTION"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class modifier parse | "; errText
        End 1
    End If
    If SemanticAnalyze(ps, semErr) = 0 Then
        Print "FAIL class modifier semantic | "; semErr
        End 1
    End If

    If RTParseExpectFail( _
        "CLASS Bad" & Chr(10) & _
        "STATIC VIRTUAL METHOD X()" & Chr(10) & _
        "END CLASS", _
        "STATIC cannot be combined", errText) = 0 Then
        Print "FAIL static/virtual parse gate | "; errText
        End 1
    End If

    If RTParseExpectFail( _
        "CLASS Bad2" & Chr(10) & _
        "READONLY MUTABLE x AS I32" & Chr(10) & _
        "END CLASS", _
        "duplicate mutability", errText) = 0 Then
        Print "FAIL mutability duplicate parse gate | "; errText
        End 1
    End If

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
        "POKED 9940, a.count" & Chr(10) & _
        "POKED 9944, b.count" & Chr(10) & _
        "POKED 9948, a.value" & Chr(10) & _
        "POKED 9952, b.value"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL static/mutable parse | "; errText
        End 1
    End If
    If SemanticAnalyze(ps, semErr) = 0 Then
        Print "FAIL static/mutable semantic | "; semErr
        End 1
    End If
    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL static/mutable exec | "; errText
        End 1
    End If

    ok And= RTAssertEq(VMemPeekD(9940), 12, "STATIC field shared read via first instance")
    ok And= RTAssertEq(VMemPeekD(9944), 12, "STATIC field shared read via second instance")
    ok And= RTAssertEq(VMemPeekD(9948), 11, "MUTABLE field keeps per-instance value (a)")
    ok And= RTAssertEq(VMemPeekD(9952), 22, "MUTABLE field keeps per-instance value (b)")

    If RTExecExpectFail( _
        "CLASS Guard" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "READONLY ro AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM g AS Guard" & Chr(10) & _
        "g.ro = 1", _
        "readonly/immutable field assignment denied", errText) = 0 Then
        Print "FAIL READONLY runtime lock | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "CLASS Frozen" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "IMMUTABLE iv AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM f AS Frozen" & Chr(10) & _
        "f.iv = 9", _
        "readonly/immutable field assignment denied", errText) = 0 Then
        Print "FAIL IMMUTABLE runtime lock | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "ABSTRACT CLASS AbsA" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM a AS AbsA", _
        "cannot instantiate ABSTRACT class", errText) = 0 Then
        Print "FAIL ABSTRACT DIM runtime lock | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "ABSTRACT CLASS AbsB" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM p AS I32" & Chr(10) & _
        "p = NEW AbsB()", _
        "NEW target class is ABSTRACT", errText) = 0 Then
        Print "FAIL ABSTRACT NEW runtime lock | "; errText
        End 1
    End If

    If RTSemanticExpectFail( _
        "FINAL CLASS BaseF" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildF EXTENDS BaseF" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "y AS I32" & Chr(10) & _
        "END CLASS", _
        "cannot extend FINAL/SEALED base", errText) = 0 Then
        Print "FAIL FINAL extend semantic gate | "; errText
        End 1
    End If

    If RTSemanticExpectFail( _
        "SEALED CLASS BaseS" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildS EXTENDS BaseS" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "y AS I32" & Chr(10) & _
        "END CLASS", _
        "cannot extend FINAL/SEALED base", errText) = 0 Then
        Print "FAIL SEALED extend semantic gate | "; errText
        End 1
    End If

    If RTSemanticExpectFail( _
        "ABSTRACT CLASS MixA" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM p AS I32" & Chr(10) & _
        "p = NEW MixA()", _
        "NEW target class is ABSTRACT", errText) = 0 Then
        Print "FAIL ABSTRACT NEW semantic gate | "; errText
        End 1
    End If

    If ok = 0 Then End 1

    Print "PASS class modifier parse/semantic/runtime"
    End 0
End Sub

Main
