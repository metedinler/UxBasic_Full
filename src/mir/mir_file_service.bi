#ifndef UXB_MIR_FILE_SERVICE
#define UXB_MIR_FILE_SERVICE
' Stable WASM host IDs. Input is the canonical uppercase CALL operand.
Const UXB_MIR_FILE_OPEN = 50
Const UXB_MIR_FILE_CLOSE = 51
Const UXB_MIR_FILE_GET = 52
Const UXB_MIR_FILE_PUT = 53
Const UXB_MIR_FILE_SEEK = 54
Const UXB_MIR_FILE_EOF = 55
Const UXB_MIR_FILE_LOF = 56
Const UXB_MIR_FILE_INPUTF = 57
Const UXB_MIR_FILE_PRINT_BEGIN = 58
Const UXB_MIR_FILE_PRINT_ITEM = 59
Const UXB_MIR_FILE_PRINT_END = 60

Private Function UXBMIRFileService(ByRef targetName As String) As Integer
    Select Case targetName
    Case "OPEN": Return UXB_MIR_FILE_OPEN
    Case "CLOSE": Return UXB_MIR_FILE_CLOSE
    Case "GET": Return UXB_MIR_FILE_GET
    Case "PUT": Return UXB_MIR_FILE_PUT
    Case "SEEK": Return UXB_MIR_FILE_SEEK
    Case "EOF": Return UXB_MIR_FILE_EOF
    Case "LOF": Return UXB_MIR_FILE_LOF
    Case "INPUTF": Return UXB_MIR_FILE_INPUTF
    Case "FILE_PRINT_BEGIN": Return UXB_MIR_FILE_PRINT_BEGIN
    Case "FILE_PRINT_ITEM": Return UXB_MIR_FILE_PRINT_ITEM
    Case "FILE_PRINT_END": Return UXB_MIR_FILE_PRINT_END
    End Select
    Return 0
End Function
#endif
