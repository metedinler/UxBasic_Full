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
    "CLASS Cfg" & Chr(10) & _
    "PUBLIC" & Chr(10) & _
    "STATIC count AS I32" & Chr(10) & _
    "READONLY build AS I32" & Chr(10) & _
    "MUTABLE cache AS I32" & Chr(10) & _
    "IMMUTABLE frozen AS I32" & Chr(10) & _
    "END CLASS" & Chr(10) & _
    "ABSTRACT CLASS AbsA" & Chr(10) & _
    "PUBLIC" & Chr(10) & _
    "x AS I32" & Chr(10) & _
    "END CLASS" & Chr(10) & _
    "FINAL CLASS BaseF" & Chr(10) & _
    "PUBLIC" & Chr(10) & _
    "x AS I32" & Chr(10) & _
    "END CLASS" & Chr(10) & _
    "CLASS BaseM" & Chr(10) & _
    "PUBLIC" & Chr(10) & _
    "METHOD Ping() AS I32" & Chr(10) & _
    "END CLASS" & Chr(10) & _
    "CLASS ChildMix" & Chr(10) & _
    "MIXIN BaseM" & Chr(10) & _
    "DECORATOR Trace(1, ""X"")" & Chr(10) & _
    "PUBLIC" & Chr(10) & _
    "END CLASS"

Dim ps As ParseState, errText As String, semErr As String, asmText As String
If ParseText(src, ps, errText)=0 Then Print "PARSE_FAIL "; errText: End 1
If SemanticAnalyze(ps, semErr)=0 Then Print "SEM_FAIL "; semErr: End 1
If X64CodegenEmitNasm(ps, asmText, errText)=0 Then Print "CG_FAIL "; errText: End 1
Print "PASS" 
Print Left(asmText, 1200)
End 0
