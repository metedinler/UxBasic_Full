Private Function UXBAstClosedBigLoop(ByRef ps As ParseState) As Integer
    ' No escaping pointers, arrays, routines, foreign calls or concurrent code.
    Dim hasBig As Integer = 0
    For i As Integer = 0 To ps.ast.count - 1
        Select Case ps.ast.nodes(i).kindNormalizedId
        Case UXB_AST_KIND_PROGRAM, UXB_AST_KIND_DIM_STMT, UXB_AST_KIND_DIM_DECL, UXB_AST_KIND_TYPE_REF
        Case UXB_AST_KIND_DO_STMT, UXB_AST_KIND_FOR_STMT, UXB_AST_KIND_IF_STMT, UXB_AST_KIND_ASSIGN_STMT
        Case UXB_AST_KIND_PRINT_STMT, UXB_AST_KIND_PRINT_ITEM
        Case UXB_AST_KIND_IDENTIFIER, UXB_AST_KIND_NUMBER, UXB_AST_KIND_STRING, UXB_AST_KIND_BINARY
        Case UXB_AST_KIND_KEYWORD_REF
            Select Case UXBMIRTypeId(ps.ast.nodes(i).value)
            Case UXB_TID_BIGINT, UXB_TID_BIGF, UXB_TID_BIGD, UXB_TID_BALL
            Case Else: Return 0
            End Select
        Case UXB_AST_KIND_CALL_EXPR
            If UXBOpcodeIdFromName(ps.ast.nodes(i).value) <> UXB_OPID_BIGINIT Then Return 0
            hasBig = 1
        Case Else
            Return 0
        End Select
    Next
    Return hasBig
End Function
