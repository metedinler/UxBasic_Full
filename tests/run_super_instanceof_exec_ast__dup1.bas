#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Sub Main()
    Dim src As String
    Dim ps As ParseState
    Dim errText As String
    Dim ok As Integer
    ok = 1

    src = _
        "CLASS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "v AS I32" & Chr(10) & _
        "METHOD Touch() AS I32" & Chr(10) & _
        "METHOD Mark()" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS Child EXTENDS Base" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "METHOD Touch() AS I32" & Chr(10) & _
        "METHOD Mark()" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASE_TOUCH(self AS I32) AS I32" & Chr(10) & _
        "RETURN 7" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION CHILD_TOUCH(self AS I32) AS I32" & Chr(10) & _
        "RETURN SUPER.Touch() + 5" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "SUB BASE_MARK(self AS I32)" & Chr(10) & _
        "POKED self + OFFSETOF(Base, ""v""), 100" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "SUB CHILD_MARK(self AS I32)" & Chr(10) & _
        "CALL SUPER.Mark()" & Chr(10) & _
        "POKED self + OFFSETOF(Base, ""v""), PEEKD(self + OFFSETOF(Base, ""v"")) + 23" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM c AS Child" & Chr(10) & _
        "CALL c.Mark()" & Chr(10) & _
        "t = c.Touch()" & Chr(10) & _
        "POKED 9900, PEEKD(VARPTR(c) + OFFSETOF(Base, ""v""))" & Chr(10) & _
        "POKED 9904, t" & Chr(10) & _
        "POKED 9908, INSTANCEOF(c, Child)" & Chr(10) & _
        "POKED 9912, INSTANCEOF(c, Base)" & Chr(10) & _
        "POKED 9916, INSTANCEOF(c, ""Child"")" & Chr(10) & _
        "POKED 9920, INSTANCEOF(0, Base)"

    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL SUPER/INSTANCEOF parse | "; errText
        End 1
    End If

    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL SUPER/INSTANCEOF exec | "; errText
        End 1
    End If

    ok And= RTAssertEq(VMemPeekD(9900), 123, "SUPER.Mark() invokes base then extends behavior")
    ok And= RTAssertEq(VMemPeekD(9904), 12, "SUPER.Touch() return path works")
    ok And= RTAssertEq(IIf(VMemPeekD(9908) <> 0, 1, 0), 1, "INSTANCEOF exact class")
    ok And= RTAssertEq(IIf(VMemPeekD(9912) <> 0, 1, 0), 1, "INSTANCEOF base class")
    ok And= RTAssertEq(IIf(VMemPeekD(9916) <> 0, 1, 0), 1, "INSTANCEOF string class arg")
    ok And= RTAssertEq(IIf(VMemPeekD(9920) <> 0, 1, 0), 0, "INSTANCEOF null object is false")

    If RTExecExpectFail("CALL SUPER.Mark()", "SUPER used outside method context", errText) = 0 Then
        Print "FAIL SUPER outside method fail-fast | "; errText
        End 1
    End If

    If RTExecExpectFail( _
        "CLASS A" & Chr(10) & "x AS I32" & Chr(10) & "END CLASS" & Chr(10) & _
        "DIM a AS A" & Chr(10) & "k = INSTANCEOF(a, UnknownClass)", _
        "INSTANCEOF unknown class", errText) = 0 Then
        Print "FAIL INSTANCEOF unknown class fail-fast | "; errText
        End 1
    End If

    If ok = 0 Then End 1

    Print "PASS SUPER + INSTANCEOF exec AST"
    End 0
End Sub

Main
