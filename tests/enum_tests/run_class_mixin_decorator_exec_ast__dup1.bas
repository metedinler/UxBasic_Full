#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/runtime/memory_vm.fbs"
#include once "../src/runtime/memory_exec.fbs"
#include once "helpers/runtime_test_common.fbs"

Private Function CountClassChildKind(ByRef ps As ParseState, ByRef classNameRaw As String, ByRef kindRaw As String) As Integer
    Dim className As String
    className = UCase(Trim(classNameRaw))
    Dim kindText As String
    kindText = UCase(Trim(kindRaw))

    Dim i As Integer
    For i = 0 To ps.ast.count - 1
        If UCase(ps.ast.nodes(i).kind) <> "CLASS_STMT" Then Continue For
        If UCase(Trim(ps.ast.nodes(i).value)) <> className Then Continue For

        Dim cnt As Integer
        Dim ch As Integer
        ch = ps.ast.nodes(i).firstChild
        Do While ch <> -1
            If UCase(ps.ast.nodes(ch).kind) = kindText Then cnt += 1
            ch = ps.ast.nodes(ch).nextSibling
        Loop
        Return cnt
    Next i

    Return 0
End Function

Private Sub Main()
    Dim src As String
    src = _
        "CLASS BaseM" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD Ping() AS I32" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "CLASS ChildMix" & Chr(10) & _
        "MIXIN BaseM" & Chr(10) & _
        "DECORATOR Trace(1, ""X"")" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "FUNCTION BASEM_PING(self AS I32) AS I32" & Chr(10) & _
        "RETURN 77" & Chr(10) & _
        "END FUNCTION" & Chr(10) & _
        "DIM c AS ChildMix" & Chr(10) & _
        "v = c.Ping()" & Chr(10) & _
        "POKED 9970, v"

    Dim ps As ParseState
    Dim errText As String
    If RTParseProgram(src, ps, errText) = 0 Then
        Print "FAIL mixin/decorator parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL mixin/decorator semantic | "; errText
        End 1
    End If

    If CountClassChildKind(ps, "ChildMix", "CLASS_MIXIN_REF") <> 1 Then
        Print "FAIL mixin metadata missing"
        End 1
    End If
    If CountClassChildKind(ps, "ChildMix", "CLASS_DECORATOR_REF") <> 1 Then
        Print "FAIL decorator metadata missing"
        End 1
    End If
    If CountClassChildKind(ps, "ChildMix", "CLASS_BASE_REF") <> 1 Then
        Print "FAIL mixin -> base bridge missing"
        End 1
    End If

    If RTExecProgram(ps, errText) = 0 Then
        Print "FAIL mixin/decorator exec | "; errText
        End 1
    End If

    If RTAssertEq(VMemPeekD(9970), 77, "mixin inherited dispatch result") = 0 Then End 1

    Print "PASS mixin/decorator parse-semantic-runtime"
    End 0
End Sub

Main
