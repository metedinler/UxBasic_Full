#include once "../../common/uxb_len_mode.bi"

Private Function UXBX64LenSymbol(ByVal modeId As Integer) As String
    Select Case modeId
    Case UXB_LEN_SCALARS: Return "__uxb_rt_cplen"
    Case UXB_LEN_GRAPHEME: Return "__uxb_rt_graphemes"
    Case UXB_LEN_UTF16: Return "__uxb_rt_utf16len"
    Case UXB_LEN_ASCII: Return "__uxb_rt_asciilen"
    End Select
    Return "__uxb_rt_strlen"
End Function
