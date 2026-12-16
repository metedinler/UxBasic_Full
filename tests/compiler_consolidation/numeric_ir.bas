#include once "src/parser/ast.fbs"
#include once "src/parser/ast_node_kind_id.fbs"
Dim a As ASTNode
a.kind = "IDENT"
If a.kindId <> 3 Or a.kind <> "IDENT" Then End 1
For i As Integer = 1 To UXB_AST_KIND_COUNT - 1
    a.kind = UXBAstKindNames(i)
    If a.kindId <> i Or a.kindExactId <> i Or a.kind <> UXBAstKindNames(i) Then End 2
Next
a.kind = " number "
If a.kindId <> 4 Or a.kindExactId <> 0 Or a.kind <> " number " Then End 3
a.kind = "AN_UNKNOWN"
If a.kindId <> 0 Or a.kind <> "AN_UNKNOWN" Then End 4
Dim pool As ASTPool
ASTPoolInit pool
Dim rootIdx As Integer = ASTNewNode(pool, "PROGRAM", "", "", 1, 1)
Dim childIdx As Integer = ASTNewNode(pool, "IDENT", "", "", 1, 1)
ASTAddChild pool, rootIdx, childIdx
If ASTFirstChildByKind(pool,rootIdx,"IDENT") <> childIdx Then End 5
pool.nodes(childIdx).kind = "NUMBER"
If UXBAstNodeKindIdForNode(pool,childIdx) <> UXB_AST_KIND_NUMBER Then End 6
If ASTFirstChildByKind(pool,rootIdx,"IDENT") <> AST_NULL Then End 7
pool.nodes(childIdx).kind = "unregistered"
If ASTFirstChildByKind(pool,rootIdx,"unregistered") <> childIdx Then End 8
If ASTFirstChildByKind(pool,rootIdx,"UNREGISTERED") <> AST_NULL Then End 9

#include once "src/mir/mir_instruction_record.fbs"
Dim raw As MIRIRInstruction, canonical As UXBMIRInstructionRecord
For i As Integer = 1 To UXB_OPID_MAX
    Dim spelling As String = UXBOpcodeNameFromId(i)
    If Len(spelling) = 0 OrElse UXBOpcodeIdFromName(spelling) <> i Then End 10
    raw.opcode = spelling
    canonical = raw
    If canonical.opcodeId <> i OrElse canonical.opcode <> spelling Then End 11
    If UXBJSOpcodeId(i) <= 0 OrElse UXBWasmOpcodeId(i) <= 0 OrElse UXBX64OpcodeId(i) <= 0 Then End 12
Next
raw.opcode = " ret "
If raw.opcodeId <> UXB_OPID_RET OrElse raw.opcode <> " ret " Then End 13
If UXBOpcodeAliasId(raw.opcodeId) <> UXB_OPID_MIR_RETURN Then End 14
If UXBOpcodeAliasId(UXB_OPID_REDIM) <> UXB_OPID_MIR_ARRAY_REDIM Then End 15
If UXBOpcodeAliasId(UXB_OPID_EQV) <> UXB_OPID_MIR_XNOR Then End 16
If UXBOpcodeRegistered(UXB_OPID_MIR_ABS) <> 1 Then End 17
raw.opcode = "ext_Unknown"
If raw.opcodeId <> 0 OrElse raw.opcode <> "ext_Unknown" Then End 18
raw.opcode = "ADD"
raw.result = "r1"
raw.srcLoc.lineNo = 42
raw.declaredOperandTypes(15) = "PTR TO I32"
raw.tryTargetPlus1 = 5
canonical = raw
If canonical.opcode <> "ADD" OrElse canonical.resultName <> "r1" Then End 19
If canonical.sourceLine <> 42 OrElse canonical.tryTargetPlus1 <> 5 Then End 20
If canonical.declaredOperandTypes(15) <> "PTR TO I32" Then End 21
canonical.resultName = "r2"
canonical.sourceColumn = 9
If canonical.result <> "r2" OrElse canonical.srcLoc.colNo <> 9 Then End 22
If UXBJSOpcodeId(UXB_OPID_MIR_ADD) <> UXB_OPID_ADD Then End 23
If UXBWasmOpcodeId(UXB_OPID_MIR_ITER_NEXT) <> UXB_OPID_ITER_NEXT Then End 24
If UXBX64OpcodeId(UXB_OPID_MIR_LOAD_CONST) <> UXB_OPID_LOAD_CONST Then End 25
Print "AST"; UXB_AST_KIND_COUNT - 1; " MIR"; UXB_OPID_MAX
