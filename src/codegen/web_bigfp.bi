#ifndef UXB_WEB_BIGFP_BI
#define UXB_WEB_BIGFP_BI
#include once "web_bigfp_generated.bi"
Private Function UXBWebFPKind(ByVal typ As String) As Integer
    Dim precisionAt As Integer = InStr(typ, "(")
    If precisionAt > 1 AndAlso Right(typ, 1) = ")" Then typ = Left(typ, precisionAt - 1)
    Select Case UXBMIRTypeId(typ)
    Case UXB_TID_BIGF, UXB_TID_BIGD, UXB_TID_BALL: Return 1
    End Select
    Return 0
End Function

Private Function UXBWebFPOp(ByVal id As Integer) As String
    Select Case id
    Case UXB_OPID_ADD, UXB_OPID_FADD: Return "ADD"
    Case UXB_OPID_SUB, UXB_OPID_FSUB: Return "SUB"
    Case UXB_OPID_MUL, UXB_OPID_FMUL: Return "MUL"
    Case UXB_OPID_DIV, UXB_OPID_FDIV: Return "FDIV"
    Case UXB_OPID_NEG, UXB_OPID_FNEG: Return "NEG"
    Case UXB_OPID_GT, UXB_OPID_GE, UXB_OPID_LT, UXB_OPID_LE, UXB_OPID_EQ, UXB_OPID_NE
        Return UXBOpcodeNameFromId(id)
    End Select
    Return ""
End Function

Private Function UXBWebFPNeeded(ByRef m As MIRModule) As Integer
    For fi As Integer = 0 To m.functionCount - 1
        For bi As Integer = 0 To m.functions(fi).blockCount - 1
            For ii As Integer = 0 To m.functions(fi).blocks(bi).instructionCount - 1
                Dim ins As MIRIRInstruction Ptr = @m.functions(fi).blocks(bi).instructions(ii)
                Select Case ins->resultTypeId
                Case UXB_TID_BIGF, UXB_TID_BIGD, UXB_TID_BALL: Return 1
                End Select
                If ins->operandCount > 0 AndAlso ins->operands(0) = "BIGINIT" Then Return 1
            Next
        Next
    Next
    Return 0
End Function
#endif
