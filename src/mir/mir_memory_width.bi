#include once "../parser/ast_kind_index.fbs"
#include once "mir_opcode_id.fbs"

' Statement nodes and expression opcodes occupy separate numeric domains.
Private Function MIRPeekWidth(ByVal opId As Integer) As Integer
    Select Case opId
    Case UXB_OPID_PEEKB: Return 1
    Case UXB_OPID_PEEKW: Return 2
    Case UXB_OPID_PEEK, UXB_OPID_PEEKD: Return 4
    Case UXB_OPID_PEEKQ: Return 8
    End Select
    Return 0
End Function

Private Function MIRStmtMemoryWidth(ByVal kindId As Integer) As Integer
    Select Case kindId
    Case UXB_AST_KIND_POKEB_STMT, UXB_AST_KIND_MEMCOPYB_STMT, UXB_AST_KIND_MEMFILLB_STMT: Return 1
    Case UXB_AST_KIND_POKEW_STMT, UXB_AST_KIND_MEMCOPYW_STMT, UXB_AST_KIND_MEMFILLW_STMT: Return 2
    Case UXB_AST_KIND_POKED_STMT, UXB_AST_KIND_MEMCOPYD_STMT, UXB_AST_KIND_MEMFILLD_STMT: Return 4
    ' S-055: Q (64-bit) memory family, parallel to B/W/D above.
    Case UXB_AST_KIND_POKEQ_STMT, UXB_AST_KIND_MEMCOPYQ_STMT, UXB_AST_KIND_MEMFILLQ_STMT: Return 8
    End Select
    Return 0
End Function
