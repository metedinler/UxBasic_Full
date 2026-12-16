#ifndef UXB_MIR_PRINT_SERVICE
#define UXB_MIR_PRINT_SERVICE
' Preserve the published WASM host IDs. Semicolon is local only (no host call).
Const UXB_MIR_PRINT_VALUE = 1
Const UXB_MIR_PRINT_LINE = 1000
Const UXB_MIR_PRINT_COMMA = 1001
Const UXB_MIR_PRINT_SPACE = 1002
Const UXB_MIR_PRINT_SEMICOLON = 1003

' CALL targets are already canonical at the emitter/interpreter boundary.
Private Function UXBMIRPrintService(ByRef targetName As String, ByVal consoleAliases As Integer = 0) As Integer
    Select Case targetName
    Case "PRINT": Return UXB_MIR_PRINT_VALUE
    Case "PRINTLN": Return UXB_MIR_PRINT_LINE
    Case "PRINT_SEP_COMMA": Return UXB_MIR_PRINT_COMMA
    Case "PRINT_SEP_SPACE": Return UXB_MIR_PRINT_SPACE
    Case "PRINT_SEP_SEMICOLON": Return UXB_MIR_PRINT_SEMICOLON
    Case "CONSOLE_PRINT"
        If consoleAliases Then Return UXB_MIR_PRINT_VALUE
    Case "CONSOLE_PRINTLN"
        If consoleAliases Then Return UXB_MIR_PRINT_LINE
    End Select
    Return 0
End Function
#endif
