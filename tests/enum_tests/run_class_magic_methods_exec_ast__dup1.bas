#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Function HashUpperPath(ByRef textIn As String) As ULong
    Dim h As ULong
    h = CULng(&h811C9DC5)

    Dim i As Integer
    For i = 1 To Len(textIn)
        Dim ch As Integer
        ch = Asc(UCase(Mid(textIn, i, 1))) And &hFF
        h = h Xor CULng(ch)
        h *= CULng(&h01000193)
    Next i

    Return h
End Function

Private Sub Main()
    Dim errText As String

    Dim src As String
    src = _
        "CLASS DynBox" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "SIHIRLIMETOT GET(keyHash AS I32) AS I32" & Chr(10) & _
        "SIHIRLIMETOT SET(keyHash AS I32, incoming AS I32) AS I32" & Chr(10) & _
        "SIHIRLIMETOT ADD(rhs AS I32) AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION DYNBOX_MAGIC_GET(self AS I32, keyHash AS I32) AS I32" & Chr(10) & _
        "DYNBOX_MAGIC_GET = 123" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION DYNBOX_MAGIC_SET(self AS I32, keyHash AS I32, incoming AS I32) AS I32" & Chr(10) & _
        "POKED 15000, keyHash" & Chr(10) & _
        "POKED 15004, incoming" & Chr(10) & _
        "DYNBOX_MAGIC_SET = incoming" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "FUNCTION DYNBOX_MAGIC_ADD(self AS I32, rhs AS I32) AS I32" & Chr(10) & _
        "DYNBOX_MAGIC_ADD = rhs + 900" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "DIM d AS DynBox" & Chr(10) & _
        "POKED 15008, d + 5" & Chr(10) & _
        "POKED 15012, d.ghost" & Chr(10) & _
        "d.ghost = 77"

    Dim ps As ParseState
    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class-magic parse | "; errText
        End 1
    End If

    errText = ""
    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL class-magic exec | "; errText
        End 1
    End If

    If RTAssertEq(VMemPeekD(15008), 905, "magic operator add fallback") = 0 Then End 1
    If RTAssertEq(VMemPeekD(15012), 123, "magic field get fallback") = 0 Then End 1
    If RTAssertEq(VMemPeekD(15000), CInt(HashUpperPath("GHOST")), "magic field set key hash") = 0 Then End 1
    If RTAssertEq(VMemPeekD(15004), 77, "magic field set value") = 0 Then End 1

    Print "PASS class magic methods exec_ast"
    End 0
End Sub

Main
