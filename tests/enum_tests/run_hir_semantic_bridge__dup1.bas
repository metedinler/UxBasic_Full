#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/hir.fbs"

Private Function ParseToState(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim st As LexerState
    LexerInit st, src
    ParserInit ps, st
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function FindAnnotatedIdent(ByRef ps As ParseState, ByRef identName As String) As Integer
    Dim want As String
    want = UCase(Trim(identName))
    Dim i As Integer
    For i = 0 To ps.ast.count - 1
        Dim k As String
        k = UCase(Trim(ps.ast.nodes(i).kind))
        If k <> "IDENT" And k <> "IDENTIFIER" Then Continue For
        If UCase(Trim(ps.ast.nodes(i).value)) <> want Then Continue For
        If UCase(Trim(ps.ast.nodes(i).typeName)) = "I32" Then Return i
    Next i
    Return -1
End Function

Private Function FindFirstByKind(ByRef ps As ParseState, ByRef kindText As String) As Integer
    Dim want As String
    want = UCase(Trim(kindText))
    Dim i As Integer
    For i = 0 To ps.ast.count - 1
        If UCase(Trim(ps.ast.nodes(i).kind)) = want Then Return i
    Next i
    Return -1
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1

    Dim srcOk As String
    srcOk = _
        "DIM a AS I32" & Chr(10) & _
        "a = 5" & Chr(10) & _
        "SUB WORK(p AS I32)" & Chr(10) & _
        "DIM localX AS I32" & Chr(10) & _
        "localX = p" & Chr(10) & _
        "END SUB"

    Dim psOk As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcOk, psOk, errText), "hir bridge parse baseline: " & errText)
    errText = ""
    ok And= AssertTrue(HIRSemanticAnalyze(psOk, errText), "hir bridge semantic baseline: " & errText)

    Dim annotatedA As Integer
    annotatedA = FindAnnotatedIdent(psOk, "a")
    ok And= AssertTrue(annotatedA <> -1, "hir bridge typed ident a found")
    If annotatedA <> -1 Then
        ok And= AssertTrue(UCase(Trim(psOk.ast.nodes(annotatedA).typeName)) = "I32", "hir bridge type annotation for a")
        ok And= AssertTrue(UCase(Trim(psOk.ast.nodes(annotatedA).symbolName)) = "A", "hir bridge symbol annotation for a")
    End If

    Dim srcDup As String
    srcDup = _
        "DIM a AS I32" & Chr(10) & _
        "DIM a AS I32"

    Dim psDup As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcDup, psDup, errText), "hir bridge parse duplicate: " & errText)
    errText = ""
    ok And= AssertTrue(HIRSemanticAnalyze(psDup, errText) = 0, "hir bridge duplicate should fail")
    ok And= AssertTrue(InStr(UCase(errText), "TEKRAR EDEN SEMBOL") > 0, "hir bridge duplicate error text")

    Dim psMut As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState("DIM q AS I32", psMut, errText), "hir bridge parse mutate: " & errText)
    Dim dimDecl As Integer
    dimDecl = FindFirstByKind(psMut, "DIM_DECL")
    ok And= AssertTrue(dimDecl <> -1, "hir bridge DIM_DECL found")
    If dimDecl <> -1 Then
        psMut.ast.nodes(dimDecl).firstChild = -1
    End If
    errText = ""
    ok And= AssertTrue(HIRSemanticAnalyze(psMut, errText) = 0, "hir bridge missing TYPE_REF should fail")
    ok And= AssertTrue(InStr(UCase(errText), "TYPE_REF") > 0, "hir bridge TYPE_REF error text")

    If ok = 0 Then End 1
    Print "PASS hir semantic bridge"
    End 0
End Sub

Main
