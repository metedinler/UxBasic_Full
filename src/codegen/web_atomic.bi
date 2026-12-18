#ifndef UXB_WEB_ATOMIC_BI
#define UXB_WEB_ATOMIC_BI
Enum UXBWebAtomicOp
    UXB_WEB_ATOMIC_NONE
    UXB_WEB_ATOMIC_LOAD
    UXB_WEB_ATOMIC_STORE
    UXB_WEB_ATOMIC_ADD
    UXB_WEB_ATOMIC_SUB
    UXB_WEB_ATOMIC_EXCHANGE
    UXB_WEB_ATOMIC_CAS
End Enum

Private Function UXBWebAtomicService(ByRef nameText As String) As Integer
    Select Case nameText
    Case "ATOMIC_LOAD": Return UXB_WEB_ATOMIC_LOAD
    Case "ATOMIC_STORE": Return UXB_WEB_ATOMIC_STORE
    Case "ATOMIC_ADD": Return UXB_WEB_ATOMIC_ADD
    Case "ATOMIC_SUB": Return UXB_WEB_ATOMIC_SUB
    Case "ATOMIC_EXCHANGE": Return UXB_WEB_ATOMIC_EXCHANGE
    Case "ATOMIC_CAS": Return UXB_WEB_ATOMIC_CAS
    End Select
    Return UXB_WEB_ATOMIC_NONE
End Function

Private Function UXBWebAtomicOperandCount(ByVal service As Integer) As Integer
    If service = UXB_WEB_ATOMIC_LOAD Then Return 2
    If service = UXB_WEB_ATOMIC_CAS Then Return 4
    Return 3
End Function
#endif
