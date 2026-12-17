#ifndef UXB_PARSER_DEF_DEFAULTS_BI
#define UXB_PARSER_DEF_DEFAULTS_BI

' Materialize the type once, before the first implicit top-level assignment.
' All consumers then use the normal DIM storage and conversion rules.
Private Sub UXBUpdateLetterDefaults(ByRef ps As ParseState, ByVal stmt As Integer, defaults() As Integer)
    Dim item As Integer = ps.ast.nodes(stmt).firstChild
    Do While item >= 0
        Dim lo As Integer = item, hi As Integer = item
        If ps.ast.nodes(item).kindId = UXB_AST_KIND_BINARY Then
            lo = ps.ast.nodes(item).left
            hi = ps.ast.nodes(item).right
        End If
        If lo >= 0 AndAlso hi >= 0 Then
            Dim firstCode As Integer = Asc(UCase(ps.ast.nodes(lo).value))
            Dim lastCode As Integer = Asc(UCase(ps.ast.nodes(hi).value))
            If firstCode >= 65 AndAlso lastCode <= 90 Then
                For code As Integer = firstCode To lastCode
                    defaults(code) = ps.ast.nodes(stmt).opNormalizedId
                Next
            End If
        End If
        item = ps.ast.nodes(item).nextSibling
    Loop
End Sub

Private Sub UXBDeclareDefaultScalar(ByRef ps As ParseState, ByVal stmt As Integer, defaults() As Integer)
    Dim lhs As Integer = ps.ast.nodes(stmt).left
    If lhs < 0 OrElse ps.ast.nodes(lhs).kindId <> UXB_AST_KIND_IDENTIFIER Then Exit Sub
    Dim varName As String = ps.ast.nodes(lhs).value
    Dim key As String = UCase(varName)
    Dim letter As Integer = Asc(key)
    If letter < 65 OrElse letter > 90 Then Exit Sub
    Dim typeText As String
    Select Case defaults(letter)
    Case UXB_OPID_DEFINT, UXB_OPID_DEFLNG: typeText = "I32"
    Case UXB_OPID_DEFSNG: typeText = "F32"
    Case UXB_OPID_DEFDBL: typeText = "F64"
    Case UXB_OPID_DEFEXT: typeText = "F80"
    Case UXB_OPID_DEFSTR: typeText = "STRING"
    Case UXB_OPID_DEFBYT: typeText = "I8"
    Case Else: Exit Sub
    End Select
    Dim prev As Integer = ps.ast.nodes(ps.rootNode).firstChild
    Do While prev >= 0
        Select Case ps.ast.nodes(prev).kindId
        Case UXB_AST_KIND_DIM_STMT, UXB_AST_KIND_CONST_STMT, UXB_AST_KIND_REDIM_STMT
            Dim child As Integer = ps.ast.nodes(prev).firstChild
            Do While child >= 0
                If UCase(ps.ast.nodes(child).value) = key Then Exit Sub
                child = ps.ast.nodes(child).nextSibling
            Loop
        Case UXB_AST_KIND_ASSIGN_STMT
            Dim oldLhs As Integer = ps.ast.nodes(prev).left
            If oldLhs >= 0 AndAlso UCase(ps.ast.nodes(oldLhs).value) = key Then Exit Sub
        End Select
        prev = ps.ast.nodes(prev).nextSibling
    Loop
    Dim ln As Integer = ps.ast.nodes(lhs).lineNo, col As Integer = ps.ast.nodes(lhs).colNo
    Dim sourceName As String = ps.ast.nodes(lhs).sourceFile
    Dim declStmt As Integer = ASTNewNode(ps.ast, "DIM_STMT", "", "", ln, col, sourceName)
    Dim decl As Integer = ASTNewTypedNode(ps.ast, "DIM_DECL", varName, "", typeText, ln, col, sourceName)
    Dim typeNode As Integer = ASTNewNode(ps.ast, "TYPE_REF", typeText, "", ln, col, sourceName)
    ASTAddChild ps.ast, decl, typeNode
    ASTAddChild ps.ast, declStmt, decl
    ASTAddChild ps.ast, ps.rootNode, declStmt
End Sub
#endif
