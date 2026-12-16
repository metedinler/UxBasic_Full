#include "../../src/parser/lexer.fbs"

Dim st As LexerState
Dim src As String
src = "a = &hFF" & Chr(10) & "b = 0b1010" & Chr(10) & "c = %b11" & Chr(10) & "d = 0o77" & Chr(10)
LexerInit st, src, "codex_numeric_probe.bas"
Print LexerTokensToJson(st.tokens)
