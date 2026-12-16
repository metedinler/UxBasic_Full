#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/codegen/x64/code_generator.fbs"

Private Function ParseText(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim st As LexerState
    LexerInit st, src
    ParserInit ps, st
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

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
    "e = SETLEN(s)"
Dim ps As ParseState, errText As String, semErr As String, asmText As String
If ParseText(src, ps, errText)=0 Then Print "PARSE_FAIL "; errText: End 1
If SemanticAnalyze(ps, semErr)=0 Then Print "SEM_FAIL "; semErr: End 1
If X64CodegenEmitNasm(ps, asmText, errText)=0 Then Print "CG_FAIL "; errText: End 1
Print "PASS"
Print Left(asmText, 2000)
End 0
