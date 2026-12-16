#include once "src/mir/mir_big_service.bi"

Dim astIds(1 To 6) As Integer = {UXB_OPID_SYMBOL_2B, UXB_OPID_SYMBOL_2D, UXB_OPID_SYMBOL_2A, UXB_OPID_SYMBOL_2F, UXB_OPID_SYMBOL_5C, UXB_OPID_SYMBOL_25}
Dim mirIds(1 To 6) As Integer = {UXB_OPID_MIR_ADD, UXB_OPID_MIR_SUB, UXB_OPID_MIR_MUL, UXB_OPID_MIR_DIV, UXB_OPID_MIR_IDIV, UXB_OPID_MIR_MOD}
Dim x64Ids(1 To 6) As Integer = {UXB_OPID_ADD, UXB_OPID_SUB, UXB_OPID_MUL, UXB_OPID_DIV, UXB_OPID_IDIV, UXB_OPID_MOD}
For i As Integer = 1 To 6
    If UXBBigOperationId(astIds(i)) <> i Then End 1
    If UXBBigOperationId(mirIds(i)) <> i Then End 2
    If UXBBigOperationId(x64Ids(i)) <> i Then End 3
    If UXBBigAllows(UXB_TID_BIGINT, i) = 0 Then End 4
    If (UXBBigAllows(UXB_TID_BIGD, i) <> 0) <> (i <= 4) Then End 5
Next
If UXBBigSymbol(UXBMIRTypeId("BIGI"), UXB_BIG_DIV) <> "uxb_bigi_tdiv_q" Then End 6
If UXBBigSymbol(UXB_TID_BALL, UXB_BIG_IDIV) <> "" Then End 7
If UXBBigOperationId(UXB_OPID_INVALID) <> UXB_BIG_NONE Then End 8
If UXBBigOperationId(UXB_OPID_MIR_FDIV) <> UXB_BIG_DIV Then End 9
If UXBBigOperationName(UXB_BIG_IDIV) <> "IDIV" Then End 10
If UXBBigOperationName(UXB_BIG_MOD) <> "MOD" Then End 11
Print "PASS BIG operation IDs"
