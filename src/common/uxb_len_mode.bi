#ifndef UXB_LEN_MODE_BI
#define UXB_LEN_MODE_BI
' Numeric selectors shared by the parser and native/web emitters.
Enum UXBLenMode
    UXB_LEN_INVALID
    UXB_LEN_BYTES
    UXB_LEN_UTF16
    UXB_LEN_SCALARS
    UXB_LEN_ASCII
    UXB_LEN_GRAPHEME
End Enum

Private Function UXBLenModeId(ByVal tokenText As String) As Integer
    Select Case UCase(Trim(tokenText))
    Case "BYTES", "UTF8": Return UXB_LEN_BYTES
    Case "UTF16": Return UXB_LEN_UTF16
    Case "UTF32", "CODEPOINT": Return UXB_LEN_SCALARS
    Case "ASCII": Return UXB_LEN_ASCII
    Case "GRAPHEME": Return UXB_LEN_GRAPHEME
    End Select
    Return UXB_LEN_INVALID
End Function
#endif
