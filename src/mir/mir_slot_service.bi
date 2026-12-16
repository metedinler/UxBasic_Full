#ifndef UXB_MIR_SLOT_SERVICE
#define UXB_MIR_SLOT_SERVICE
' Stable host service IDs. Decode the CALL operand at the MIR boundary.
Const UXB_MIR_SLOT_DEF = 180
Const UXB_MIR_SLOT_BIND = 181
Const UXB_MIR_SLOT_ENABLED = 182
Const UXB_MIR_SLOT_ON = 183
Const UXB_MIR_SLOT_OFF = 184

Private Function UXBMIRSlotService(ByRef nameText As String) As Integer
    Select Case UCase(Trim(nameText))
    Case "SLOT_DEF": Return UXB_MIR_SLOT_DEF
    Case "SLOT_BIND": Return UXB_MIR_SLOT_BIND
    Case "SLOT_ON": Return UXB_MIR_SLOT_ON
    Case "SLOT_OFF": Return UXB_MIR_SLOT_OFF
    End Select
    Return 0
End Function

#endif
