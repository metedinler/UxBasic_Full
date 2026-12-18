#include once "src/mir/mir_round_mode.bi"
#include once "src/mir/mir_file_service.bi"
#include once "src/mir/mir_print_service.bi"
#include once "src/parser/ast.fbs"
#include once "src/mir/mir_memory_width.bi"
#include once "src/parser/ast_node_kind_id.fbs"
#include once "src/mir/class_operator_id.fbs"
Private Sub CheckKindKeys(ByVal spelling As String)
    Dim node As ASTNode
    node.kind = spelling
    If node.kindLookupId <> UXBAstExactKindId(spelling) Then End 63
    If node.kindUpperId <> UXBAstExactKindId(UCase(spelling)) Then End 58
    If node.kindNormalizedId <> UXBAstExactKindId(UCase(Trim(spelling))) Then End 59
End Sub

Private Sub CheckOpKeys(ByVal spelling As String)
    Dim node As ASTNode
    node.op = spelling
    If node.opUpperId <> UXBExactOpcodeId(UCase(spelling)) Then End 60
    If node.opNormalizedId <> UXBExactOpcodeId(UCase(Trim(spelling))) Then End 61
    If node.opTrimmedId <> UXBExactOpcodeId(Trim(spelling)) Then End 62
End Sub

Dim a As ASTNode
a.kind = "IDENT"
If a.kindId <> 3 Or a.kind <> "IDENT" Then End 1
For i As Integer = 1 To UXB_AST_KIND_COUNT - 1
    CheckKindKeys UXBAstKindNames(i)
    CheckKindKeys LCase(UXBAstKindNames(i))
    CheckKindKeys " " & LCase(UXBAstKindNames(i)) & " "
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
If UXBAstFirstChildByKindCI(pool,rootIdx,"number") <> childIdx Then End 50
If UXBAstFirstChildById(pool,pool.count,UXB_AST_KIND_NUMBER) <> AST_NULL Then End 51
pool.nodes(childIdx).nextSibling = childIdx
If UXBAstFirstChildById(pool,rootIdx,UXB_AST_KIND_NUMBER + 1) <> AST_NULL Then End 52
pool.nodes(childIdx).kind = "number"
If UXBAstFirstChildById(pool,rootIdx,UXB_AST_KIND_NUMBER,1) <> AST_NULL Then End 55
If UXBAstFirstChildById(pool,rootIdx,UXB_AST_KIND_NUMBER) <> childIdx Then End 56
If ASTFirstChildByKind(pool,rootIdx,"other") <> AST_NULL Then End 57
pool.nodes(childIdx).nextSibling = AST_NULL
pool.nodes(childIdx).kind = "unregistered"
If ASTFirstChildByKind(pool,rootIdx,"unregistered") <> childIdx Then End 8
If ASTFirstChildByKind(pool,rootIdx,"UNREGISTERED") <> AST_NULL Then End 9
If UXBAstFirstChildByKindCI(pool,rootIdx,"UNREGISTERED") <> childIdx Then End 53
If UXBAstFirstChildById(pool,rootIdx,UXB_AST_KIND_UNKNOWN) <> AST_NULL Then End 54

#include once "src/mir/mir_instruction_record.fbs"
Dim raw As MIRIRInstruction, canonical As UXBMIRInstructionRecord
Dim activeOpcodes As Integer
raw.SetOpcodeId(501)
If raw.opcodeId <> UXB_OPID_INVALID OrElse raw.opcode <> "" Then End 134
If UXBOpcodeNameFromId(501) <> "" OrElse UXBOpcodeRegistered(501) Then End 135
If UXBExactOpcodeId("MIR_SQRT") <> 0 OrElse UXBOpcodeIdFromName(" mir_sqrt ") <> 0 Then End 136
If UXBOpcodeIdFromName(" mir_sqr ") <> UXB_OPID_MIR_SQR Then End 137
raw.SetOpcodeId(650)
If raw.opcodeId <> UXB_OPID_INVALID OrElse raw.opcode <> "" Then End 122
If UXBOpcodeNameFromId(650) <> "" OrElse UXBOpcodeRegistered(650) Then End 115
If UXBExactOpcodeId("SQRT") <> 0 OrElse UXBOpcodeIdFromName(" sqrt ") <> 0 Then End 116
If UXBExactOpcodeId("") <> 0 OrElse UXBOpcodeIdFromName("sqr") <> UXB_OPID_SQR Then End 117
If UXBOpcodeAliasId(UXB_OPID_SQR) <> UXB_OPID_MIR_SQR Then End 118
If UXBJSOpcodeId(UXB_OPID_MIR_SQR) <> UXB_OPID_SQR Then End 119
If UXBWasmOpcodeId(UXB_OPID_MIR_SQR) <> UXB_OPID_SQR Then End 120
If UXBX64OpcodeId(UXB_OPID_MIR_SQR) <> UXB_OPID_SQR Then End 121
For i As Integer = 1 To UXB_OPID_MAX
    If i = UXB_RETIRED_OPCODE_501 OrElse i = UXB_RETIRED_OPCODE_650 Then Continue For
    Dim spelling As String = UXBOpcodeNameFromId(i)
    If Len(spelling) = 0 OrElse UXBOpcodeIdFromName(spelling) <> i Then End 10
    activeOpcodes += 1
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
raw.operands(16) = "p16"
raw.operandTypes(16) = "PTR TO I32"
raw.declaredOperandTypes(16) = "I32"
raw.tryTargetPlus1 = 5
canonical = raw
If canonical.opcode <> "ADD" OrElse canonical.resultName <> "r1" Then End 19
If canonical.sourceLine <> 42 OrElse canonical.tryTargetPlus1 <> 5 Then End 20
If canonical.declaredOperandTypes(15) <> "PTR TO I32" Then End 21
If canonical.operands(16) <> "p16" OrElse canonical.declaredOperandTypes(16) <> "I32" Then End 81
If canonical.operandTypeIds(16) <> UXB_TID_PTR OrElse canonical.operandTypes(16) <> "PTR TO I32" Then End 82
raw.operandCount = 101
If raw.HasOperandStorage() Then End 83
raw.ReserveOperands(raw.operandCount)
If raw.HasOperandStorage() = 0 Then End 84
raw.operands(100) = "last"
raw.operandTypes(100) = "PTR TO I32"
raw.declaredOperandTypes(100) = "I32"
canonical = raw
raw.operands(100) = "changed"
raw.operandTypes(100) = "I32"
If canonical.operands(16) <> "p16" OrElse canonical.operands(100) <> "last" Then End 85
If canonical.operandTypeIds(100) <> UXB_TID_PTR OrElse canonical.declaredOperandTypes(100) <> "I32" Then End 86
canonical.resultName = "r2"
canonical.sourceColumn = 9
If canonical.result <> "r2" OrElse canonical.srcLoc.colNo <> 9 Then End 22
If UXBJSOpcodeId(UXB_OPID_MIR_ADD) <> UXB_OPID_ADD Then End 23
If UXBWasmOpcodeId(UXB_OPID_MIR_ITER_NEXT) <> UXB_OPID_ITER_NEXT Then End 24
If UXBX64OpcodeId(UXB_OPID_MIR_LOAD_CONST) <> UXB_OPID_LOAD_CONST Then End 25
For i As Integer = 1 To UXB_TID_LAYOUT_MISSING
    Dim typeText As String = UXBMIRTypeNameFromId(i)
    raw.resultType = typeText
    raw.operandTypes(15) = typeText
    canonical = raw
    If canonical.resultTypeId <> i OrElse canonical.operandTypeIds(15) <> i Then End 26
    If canonical.operandTypes(15) <> typeText OrElse canonical.resultType <> typeText Then End 27
Next
raw.resultType = "INTEGER"
raw.operandTypes(0) = "PTR TO I32"
raw.operandTypes(1) = "Tür.Point"
If raw.resultTypeId <> UXB_TID_I32 OrElse raw.resultType <> "INTEGER" Then End 28
If raw.operandTypeIds(0) <> UXB_TID_PTR OrElse raw.operandTypes(0) <> "PTR TO I32" Then End 29
If raw.operandTypeIds(1) <> UXB_TID_NAMED OrElse raw.operandTypes(1) <> "Tür.Point" Then End 30
If UXBMIRTypeIdKnown(UXB_TID_ERROR) OrElse UXBMIRTypeIdKnown(UXB_TID_UNKNOWN) Then End 31
If UXBMIRTypeIdKnown(UXBMIRTypeId("TYPE_NOT_A_CARRIER")) Then End 32
Print "AST"; UXB_AST_KIND_COUNT - 1; " MIR"; activeOpcodes

' Exact keys must never normalize an operator or promote a legacy spelling.
For i As Integer = 1 To UXB_OPID_MAX
    If i = UXB_RETIRED_OPCODE_501 OrElse i = UXB_RETIRED_OPCODE_650 Then Continue For
    Dim opName As String = UXBOpcodeNameFromId(i)
    CheckOpKeys opName
    CheckOpKeys LCase(opName)
    CheckOpKeys " " & LCase(opName) & " "
    a.op = opName
    If a.opId <> i OrElse a.op <> opName Then End 33
    raw.opcode = "unregistered"
    raw.SetOpcodeId(i)
    If raw.opcodeId <> i OrElse raw.opcode <> opName Then End 34
Next
a.op = "add"
If a.opId <> 0 OrElse a.op <> "add" Then End 35
a.op = "OP_ADD"
If a.opId <> UXB_OP_LEGACY_OP_ADD OrElse a.op <> "OP_ADD" Then End 36
raw.SetOpcodeId(a.opId)
If raw.opcodeId <> 0 OrElse raw.opcode <> "" Then End 37
raw.sourceAstKind = " mir_function_label "
canonical = raw
If canonical.sourceTag <> UXB_SOURCE_FUNCTION_LABEL OrElse canonical.sourceAstKind <> " mir_function_label " Then End 38
raw.sourceAstKind = "custom"
If raw.sourceTag <> UXB_SOURCE_OTHER OrElse raw.sourceAstKind <> "custom" Then End 39

#define UXB_KEY(symbol, number, spelling) CheckKindKeys(LCase(spelling)) : CheckKindKeys(" " & spelling & " ")
#include "src/parser/ast_legacy_keys.bi"
#undef UXB_KEY
#define UXB_KEY(symbol, number, spelling) If UXBAstExactKindId(spelling) <> symbol OrElse UXBAstNodeKindIdFromName(spelling) <> 0 Then End 40
#include "src/parser/ast_legacy_keys.bi"
#undef UXB_KEY
#define UXB_KEY(symbol, number, spelling) If UXBExactOpcodeId(spelling) <> symbol OrElse UXBOpcodeIdFromName(spelling) <> 0 Then End 41
#include "src/mir/op_legacy_keys.bi"
#undef UXB_KEY
#include once "src/interpreter/mir/mir_interp_registry.fbs"
#include once "src/semantic/mir_opcode_contract.fbs"
Dim legacyOp As String = " add "
If UXBMIRGroupId(legacyOp) <> UXB_GROUP_ARITH Then End 42
If UXBMIRStep4OpcodeGroup(legacyOp) <> "MIR_ARITH" Then End 43
If UXBMIRInterpDecisionId(legacyOp) <> MIR_EXEC_IMPLEMENTED Then End 44
If UXBMIRInterpDecisionForOpcode(legacyOp) <> "MIR_EXEC_IMPLEMENTED" Then End 45
Dim unknownOp As String = "UNREGISTERED_16_DEC"
If UXBMIRGroupId(unknownOp) <> UXB_GROUP_INVALID Then End 46
If UXBMIRInterpDecisionId(unknownOp) <> MIR_EXEC_MISSING Then End 47
For i As Integer = 1 To UXB_OPID_MAX
    If i = UXB_RETIRED_OPCODE_501 OrElse i = UXB_RETIRED_OPCODE_650 Then Continue For
    Dim spelling As String = UXBOpcodeNameFromId(i)
    Dim ruleName As String = UXBMIRStep4VerifyRuleForOpcode(spelling)
    If UXBMIRStep4HasVerifyRule(spelling) <> IIf(ruleName <> "", 1, 0) Then End 48
    If UXBMIRCanBePureScalar(spelling) <> IIf(ruleName = "verify_arith" Or ruleName = "verify_expr", 1, 0) Then End 49
Next
#define UXB_KEY(symbol, number, spelling) CheckKindKeys spelling : CheckKindKeys " " & LCase(spelling) & " "
#include "src/parser/ast_legacy_keys.bi"
#undef UXB_KEY
#define UXB_KEY(symbol, number, spelling) CheckOpKeys spelling : CheckOpKeys " " & LCase(spelling) & " "
#include "src/mir/op_legacy_keys.bi"
#undef UXB_KEY
CheckKindKeys " unregistered "
CheckOpKeys " unregistered "
' Host ABI and opt-in x64 aliases. Unknown user CALLs must stay unclaimed.
If UXBMIRPrintService("PRINT") <> 1 Then End 81
If UXBMIRPrintService("PRINTLN") <> 1000 Then End 82
If UXBMIRPrintService("PRINT_SEP_COMMA") <> 1001 Then End 83
If UXBMIRPrintService("PRINT_SEP_SPACE") <> 1002 Then End 84
If UXBMIRPrintService("PRINT_SEP_SEMICOLON") <> UXB_MIR_PRINT_SEMICOLON Then End 85
If UXBMIRPrintService("CONSOLE_PRINT") <> 0 Then End 86
If UXBMIRPrintService("CONSOLE_PRINT", 1) <> UXB_MIR_PRINT_VALUE Then End 87
If UXBMIRPrintService("CONSOLE_PRINTLN", 1) <> UXB_MIR_PRINT_LINE Then End 88
If UXBMIRPrintService("PRINT_USER") <> 0 Then End 89
If UXBMIRFileService("OPEN") <> 50 Then End 90
If UXBMIRFileService("CLOSE") <> 51 Then End 91
If UXBMIRFileService("GET") <> 52 Then End 92
If UXBMIRFileService("PUT") <> 53 Then End 93
If UXBMIRFileService("SEEK") <> 54 Then End 94
If UXBMIRFileService("EOF") <> 55 Then End 95
If UXBMIRFileService("LOF") <> 56 Then End 96
If UXBMIRFileService("INPUTF") <> 57 Then End 97
If UXBMIRFileService("FILE_PRINT_BEGIN") <> 58 Then End 98
If UXBMIRFileService("FILE_PRINT_ITEM") <> 59 Then End 99
If UXBMIRFileService("FILE_PRINT_END") <> 60 Then End 100
If UXBMIRFileService("OPEN_USER") <> 0 Then End 101
For modeIdx As Integer = 0 To 4
    Dim roundName As String = UXBRoundTarget(modeIdx)
    If UXBRoundModeId(roundName) <> modeIdx Then End 102
    If UXBRoundModeId(Mid(roundName, 7), 1) <> modeIdx Then End 103
Next
If UXBRoundModeId("ROUND") <> UXB_ROUND_EVEN Then End 104
If UXBRoundModeId("ROUND_USER") <> UXB_ROUND_UNKNOWN Then End 105
If UXBRoundModeId("ROUND_EVEN", 1) <> UXB_ROUND_UNKNOWN Then End 106
If UXBRoundModeId("CEIL") <> UXB_ROUND_UNKNOWN Then End 107
If UXBLoopHasPreTest(UXB_OPID_DO) OrElse UXBLoopHasPostTest(UXB_OPID_DO) Then End 90
Dim loopModes(0 To 3) As Integer = {UXB_OP_LEGACY_LOOP_UNTIL, UXB_OP_LEGACY_LOOP_WHILE, UXB_OP_LEGACY_DO_UNTIL, UXB_OP_LEGACY_DO_WHILE}
For modeIndex As Integer = 0 To UBound(loopModes)
    Dim modeKey As Integer = loopModes(modeIndex)
    If UXBLoopHasPreTest(modeKey) <> (modeIndex >= 2) Then End 91
    If UXBLoopHasPostTest(modeKey) <> (modeIndex < 2) Then End 120
Next
If UXBLoopHasPreTest(UXB_OP_LEGACY_WHILE_WEND) = 0 Then End 92
If UXBShortCircuitId(UXB_OPID_SYMBOL_2626) <> UXB_OPID_ANDALSO Then End 93
If UXBShortCircuitId(UXB_OPID_SYMBOL_7C7C) <> UXB_OPID_ORELSE Then End 94
If UXBShortCircuitId(UXB_OPID_AND) <> UXB_OPID_INVALID Then End 95
If UXBShortCircuitId(UXB_OPID_OR) <> UXB_OPID_INVALID Then End 96
If UXBShortCircuitId(UXB_OP_LEGACY_SYMBOL_7C3E) <> UXB_OPID_INVALID Then End 97

' Lookup-only spellings must never become registered MIR instructions.
#define UXB_KEY(symbol, number, spelling) If UXBExactOpcodeId(spelling) <> symbol OrElse UXBOpcodeIdFromName(spelling) <> UXB_OPID_INVALID Then End 112
#include "src/mir/op_legacy_keys.bi"
#undef UXB_KEY
If UXBExactOpcodeId("SQR$") <> UXB_OPID_INVALID Then End 113
If UXBExactOpcodeId("LEFT$") = UXBExactOpcodeId("LEFT") Then End 114

If MIRPeekWidth(UXB_OPID_PEEK) <> 4 Then End 115
If MIRPeekWidth(UXB_OPID_PEEKS) <> 0 Then End 116
If MIRStmtMemoryWidth(UXB_AST_KIND_VIRTUAL_STMT) <> 0 Then End 117
If MIRPeekWidth(UXB_OPID_PEEKB) <> 1 Then End 118
If MIRStmtMemoryWidth(UXB_AST_KIND_POKEB_STMT) <> 1 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMCOPYB_STMT) <> 1 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMFILLB_STMT) <> 1 Then End 119
If MIRPeekWidth(UXB_OPID_PEEKW) <> 2 Then End 118
If MIRStmtMemoryWidth(UXB_AST_KIND_POKEW_STMT) <> 2 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMCOPYW_STMT) <> 2 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMFILLW_STMT) <> 2 Then End 119
If MIRPeekWidth(UXB_OPID_PEEKD) <> 4 Then End 118
If MIRStmtMemoryWidth(UXB_AST_KIND_POKED_STMT) <> 4 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMCOPYD_STMT) <> 4 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMFILLD_STMT) <> 4 Then End 119
If MIRPeekWidth(UXB_OPID_PEEKQ) <> 8 Then End 118
If MIRStmtMemoryWidth(UXB_AST_KIND_POKEQ_STMT) <> 8 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMCOPYQ_STMT) <> 8 Then End 119
If MIRStmtMemoryWidth(UXB_AST_KIND_MEMFILLQ_STMT) <> 8 Then End 119

If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_2B) <> "OP_ADD" Then End 120
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_2D) <> "OP_SUB" Then End 121
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_2A) <> "OP_MUL" Then End 122
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_2F) <> "OP_DIV" Then End 123
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_5C) <> "OP_IDIV" Then End 124
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_25) <> "OP_MOD" Then End 125
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_26) <> "OP_BAND" Then End 126
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_7C) <> "OP_BOR" Then End 127
If UXBClassOperatorSuffix(UXB_OPID_SHL) <> "OP_SHL" Then End 128
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_3E3E) <> "OP_SHR" Then End 129
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_3D) <> "OP_EQ" Then End 130
If UXBClassOperatorSuffix(UXB_OPID_SYMBOL_3C3E) <> "OP_NE" Then End 131
If UXBClassOperatorSuffix(UXB_OPID_INVALID) <> "" Then End 132
If UXBClassOperatorSuffix(UXB_OPID_SQR) <> "" Then End 133

Print "PASS numeric IR"
