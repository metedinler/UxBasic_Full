#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"

Private Function ParseToState(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim lx As LexerState
    LexerInit lx, src
    ParserInit ps, lx
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

Private Sub Main()
    Dim srcOk As String
    srcOk = _
        "INTERFACE IAnimal" & Chr(10) & _
        "METHOD Speak()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS Dog IMPLEMENTS IAnimal" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB"

    Dim ps As ParseState
    Dim errText As String

    If ParseToState(srcOk, ps, errText) = 0 Then
        Print "FAIL interface parse ok-src | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL interface semantic ok-src | "; errText
        End 1
    End If

    Dim srcInterfaceDim As String
    srcInterfaceDim = _
        "INTERFACE IWalker" & Chr(10) & _
        "METHOD Walk()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS Human IMPLEMENTS IWalker" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB HUMAN_WALK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM w AS IWalker"

    Dim psInterfaceDim As ParseState
    If ParseToState(srcInterfaceDim, psInterfaceDim, errText) = 0 Then
        Print "FAIL interface DIM parse | "; errText
        End 1
    End If
    If SemanticAnalyze(psInterfaceDim, errText) = 0 Then
        Print "FAIL interface DIM semantic | "; errText
        End 1
    End If

    Dim srcFailUnknownType As String
    srcFailUnknownType = "DIM z AS INotDeclaredType"
    Dim psFailUnknownType As ParseState
    If ParseToState(srcFailUnknownType, psFailUnknownType, errText) <> 0 Then
        Print "FAIL unknown type parse fail-fast expected"
        End 1
    End If
    If InStr(UCase(errText), "UNKNOWN TYPE") = 0 Then
        Print "FAIL unknown type parse fail-fast message | "; errText
        End 1
    End If

    Dim srcFailMissing As String
    srcFailMissing = _
        "INTERFACE IAnimal" & Chr(10) & _
        "METHOD Speak()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS Cat IMPLEMENTS IAnimal" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "END CLASS"

    Dim psFailMissing As ParseState
    If ParseToState(srcFailMissing, psFailMissing, errText) = 0 Then
        Print "FAIL interface parse missing-src | "; errText
        End 1
    End If

    If SemanticAnalyze(psFailMissing, errText) <> 0 Then
        Print "FAIL interface semantic fail-fast expected"
        End 1
    End If

    If InStr(UCase(errText), "INTERFACE METHOD NOT IMPLEMENTED") = 0 Then
        Print "FAIL interface semantic fail-fast message | "; errText
        End 1
    End If

    Dim srcFailUnknown As String
    srcFailUnknown = _
        "CLASS Bird IMPLEMENTS IUnknown" & Chr(10) & _
        "END CLASS"

    Dim psFailUnknown As ParseState
    If ParseToState(srcFailUnknown, psFailUnknown, errText) = 0 Then
        Print "FAIL interface parse unknown-src | "; errText
        End 1
    End If

    If SemanticAnalyze(psFailUnknown, errText) <> 0 Then
        Print "FAIL unknown interface fail-fast expected"
        End 1
    End If

    If InStr(UCase(errText), "IMPLEMENTS UNKNOWN INTERFACE") = 0 Then
        Print "FAIL unknown interface fail-fast message | "; errText
        End 1
    End If

    Dim srcFailUnknownInterfaceMethod As String
    srcFailUnknownInterfaceMethod = _
        "INTERFACE IAnimal" & Chr(10) & _
        "METHOD Speak()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS Dog IMPLEMENTS IAnimal" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD Speak()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM d AS Dog" & Chr(10) & _
        "DIM i AS IAnimal" & Chr(10) & _
        "i = d" & Chr(10) & _
        "i.Meow()"

    Dim psFailUnknownInterfaceMethod As ParseState
    If ParseToState(srcFailUnknownInterfaceMethod, psFailUnknownInterfaceMethod, errText) = 0 Then
        Print "FAIL interface unknown-method parse | "; errText
        End 1
    End If
    If SemanticAnalyze(psFailUnknownInterfaceMethod, errText) <> 0 Then
        Print "FAIL interface unknown-method semantic fail-fast expected"
        End 1
    End If
    If InStr(UCase(errText), "METHOD NOT FOUND [INTERFACE] IANIMAL.MEOW") = 0 Then
        Print "FAIL interface unknown-method semantic fail-fast message | "; errText
        End 1
    End If

    Print "PASS interface semantic AST"
    End 0
End Sub

Main
