#include once "mir_opcode_id.fbs"
#include once "mir_types.fbs"

' Stable operation numbers consumed by __uxb_rt_big_binop_text.
Enum UXBBigOperation
    UXB_BIG_NONE = 0
    UXB_BIG_ADD = 1
    UXB_BIG_SUB = 2
    UXB_BIG_MUL = 3
    UXB_BIG_DIV = 4
    UXB_BIG_IDIV = 5
    UXB_BIG_MOD = 6
End Enum

Private Function UXBBigOperationId(ByVal id As Integer) As Integer
    Select Case id
    Case UXB_OPID_SYMBOL_2B, UXB_OPID_ADD, UXB_OPID_FADD, UXB_OPID_MIR_ADD, UXB_OPID_MIR_FADD: Return UXB_BIG_ADD
    Case UXB_OPID_SYMBOL_2D, UXB_OPID_SUB, UXB_OPID_FSUB, UXB_OPID_MIR_SUB, UXB_OPID_MIR_FSUB: Return UXB_BIG_SUB
    Case UXB_OPID_SYMBOL_2A, UXB_OPID_MUL, UXB_OPID_FMUL, UXB_OPID_MIR_MUL, UXB_OPID_MIR_FMUL: Return UXB_BIG_MUL
    Case UXB_OPID_SYMBOL_2F, UXB_OPID_DIV, UXB_OPID_FDIV, UXB_OPID_MIR_DIV, UXB_OPID_MIR_FDIV: Return UXB_BIG_DIV
    Case UXB_OPID_SYMBOL_5C, UXB_OPID_IDIV, UXB_OPID_MIR_IDIV: Return UXB_BIG_IDIV
    Case UXB_OPID_SYMBOL_25, UXB_OPID_MOD, UXB_OPID_MIR_MOD: Return UXB_BIG_MOD
    End Select
    Return UXB_BIG_NONE
End Function

Private Function UXBBigOperationName(ByVal op As Integer) As String
    Select Case op
    Case UXB_BIG_ADD: Return "ADD"
    Case UXB_BIG_SUB: Return "SUB"
    Case UXB_BIG_MUL: Return "MUL"
    Case UXB_BIG_DIV: Return "DIV"
    Case UXB_BIG_IDIV: Return "IDIV"
    Case UXB_BIG_MOD: Return "MOD"
    End Select
    Return ""
End Function

Private Function UXBBigAllows(ByVal tid As Integer, ByVal op As Integer) As Integer
    Select Case tid
    Case UXB_TID_BIGINT: Return op >= UXB_BIG_ADD AndAlso op <= UXB_BIG_MOD
    Case UXB_TID_BIGF, UXB_TID_BIGD, UXB_TID_BALL: Return op >= UXB_BIG_ADD AndAlso op <= UXB_BIG_DIV
    End Select
    Return 0
End Function

' Keep spelling at the dynamic library boundary only.
Private Function UXBBigSymbol(ByVal tid As Integer, ByVal op As Integer) As String
    Dim prefix As String
    Select Case tid
    Case UXB_TID_BIGINT: prefix = "uxb_bigi_"
    Case UXB_TID_BIGF: prefix = "uxb_bigf_"
    Case UXB_TID_BIGD: prefix = "uxb_bigd_"
    Case UXB_TID_BALL: prefix = "uxb_ball_"
    Case Else: Return ""
    End Select
    If UXBBigAllows(tid, op) = 0 Then Return ""
    Select Case op
    Case UXB_BIG_ADD: Return prefix & "add"
    Case UXB_BIG_SUB: Return prefix & "sub"
    Case UXB_BIG_MUL: Return prefix & "mul"
    Case UXB_BIG_DIV, UXB_BIG_IDIV: Return prefix & IIf(tid = UXB_TID_BIGINT, "tdiv_q", "div")
    Case UXB_BIG_MOD: Return prefix & "mod"
    End Select
    Return ""
End Function
