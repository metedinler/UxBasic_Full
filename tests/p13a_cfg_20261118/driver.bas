' Test-only same-TU access to the private native STRING liveness helper.
' Production source and public MIR import/CLI behavior are not modified.
#include once "hooks/uxb_global_noop_hook.fbs"
#include once "common/task_context_names.fbs"
#include once "common/number_literal.fbs"
#include once "common/float_text.fbs"
#include once "common/type_abi.fbs"
#include once "common/memory_ref.fbs"
#include once "common/string_pin.fbs"
#include once "runtime/native/uxb_runtime_integration.fbs"
#include once "build/main_runtime_include_bundle.fbs"
#include once "build/main_runtime_service_include_bundle.fbs"
#include once "build/main_cli_include_bundle.fbs"
#include once "build/main_preprocess_include_bundle.fbs"
#include once "build/main_frontend_include_bundle.fbs"
#include once "build/main_semantic_include_bundle.fbs"
#include once "build/main_type_binding_include_bundle.fbs"
#include once "build/main_layout_include_bundle.fbs"
#include once "build/main_canonical_mir_include_bundle.fbs"
#include once "build/main_interpreter_include_bundle.fbs"
#include once "build/main_backend_include_bundle.fbs"
#include once "build/main_x64_ast_include_bundle.fbs"
#include once "build/main_x64_mir_include_bundle.fbs"
#include once "build/main_web_backend_include_bundle.fbs"
#include once "build/main_artifact_include_bundle.fbs"
#include once "build/main_cli_runtime_helpers.fbs"

Private Sub P13CfgInit(ByRef fn As MIRFunction)
    fn.name = "P13_CFG_UNIT"
    fn.returnType = "I64"
    fn.blockCount = 3
    fn.entryBlock = 0
    ReDim fn.blocks(0 To 2)
    For bi As Integer = 0 To 2
        Dim bp As MIRBasicBlock Ptr = @fn.blocks(bi)
        bp->id = bi
        bp->instructionCount = 1
        ReDim bp->instructions(0 To 3)
        bp->instructions(0).opcode = "RET"
        bp->instructions(0).blockId = bi
    Next bi
End Sub

Private Sub P13CfgInstruction(ByRef fn As MIRFunction, ByVal bi As Integer, ByVal ii As Integer, ByVal op As String, ByVal resultName As String = "", ByVal nOps As Integer = 0, ByVal op0 As String = "", ByVal op1 As String = "")
    Dim blank As MIRIRInstruction
    fn.blocks(bi).instructions(ii) = blank
    With fn.blocks(bi).instructions(ii)
        .opcode = op
        .result = resultName
        .blockId = bi
        .operandCount = nOps
        If nOps > 0 Then .operands(0) = op0
        If nOps > 1 Then .operands(1) = op1
    End With
    If fn.blocks(bi).instructionCount < ii + 1 Then fn.blocks(bi).instructionCount = ii + 1
End Sub

Private Sub P13CfgEdge(ByRef fn As MIRFunction, ByVal bi As Integer, ByVal dest As Integer)
    Dim bp As MIRBasicBlock Ptr = @fn.blocks(bi)
    Dim n As Integer = bp->successorCount
    ReDim Preserve bp->successors(0 To n)
    bp->successors(n) = dest
    bp->successorCount += 1
End Sub

Private Function P13CfgCase(ByVal caseNo As Integer) As Integer
    ' Each invocation owns fresh nested arrays; no MIRFunction shallow copy.
    Dim fn As MIRFunction
    P13CfgInit fn
    Dim labelText As String
    Dim expected As Integer = 0
    Dim startId As Integer = 0
    Dim required As Integer = 1
    Dim finalizeCfg As Integer = 0
    Select Case caseNo
    Case 1
        labelText = "read_before_redefinition"
        expected = 1
        P13CfgInstruction fn, 0, 0, "MOVE", "__T77", 1, "__T77"
        P13CfgInstruction fn, 0, 1, "RET"
    Case 2
        labelText = "redefined_before_read"
        P13CfgInstruction fn, 0, 0, "MOVE", "__T77", 1, "new_value"
        P13CfgInstruction fn, 0, 1, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 0, 2, "RET"
    Case 3
        labelText = "branch_before_redefinition_live_target"
        expected = 1
        ' If cond=0 the branch reaches block2 without redefining __T77.
        ' Generate successors with the production normal CFG finalizer, rather
        ' than claiming that arbitrary hand-filled successor metadata is valid.
        P13CfgInstruction fn, 0, 0, "JZ", "", 2, "cond", "2"
        P13CfgInstruction fn, 0, 1, "MOVE", "__T77", 1, "new_value"
        P13CfgInstruction fn, 0, 2, "JMP", "", 1, "1"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
        finalizeCfg = 1
    Case 4, 5
        labelText = "cycle_without_read"
        If caseNo = 5 Then labelText = "cycle_with_live_exit": expected = 1
        P13CfgInstruction fn, 0, 0, "JZ", "", 2, "cond", "2"
        P13CfgInstruction fn, 0, 1, "JMP", "", 1, "1"
        P13CfgInstruction fn, 1, 0, "JMP", "", 1, "0"
        If caseNo = 5 Then
            P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
            P13CfgInstruction fn, 2, 1, "RET"
        End If
        finalizeCfg = 1
    Case 6
        labelText = "unknown_successor_keep"
        expected = 1
        ' The edge must be reachable: RET deliberately terminates the scan.
        ' A nonterminal block with an unknown successor must remain live.
        P13CfgInstruction fn, 0, 0, "NOP"
        P13CfgEdge fn, 0, 99
    Case 7
        labelText = "unknown_start_keep"
        expected = 1
        startId = 99
    Case 8
        labelText = "terminal_no_read"
    Case 9
        labelText = "successor_read"
        expected = 1
        P13CfgInstruction fn, 0, 0, "JMP", "", 1, "2"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
        finalizeCfg = 1
    Case 10
        labelText = "missing_successor_metadata_UNSUPPORTED"
        ' Deliberately NOT finalized: this is outside prior P13-a acceptance.
        ' Report the conservative desired value but do not count as a required
        ' failure until the owner adopts a missing-CFG validation contract.
        expected = 1
        required = 0
        P13CfgInstruction fn, 0, 0, "JMP", "", 1, "2"
        P13CfgInstruction fn, 2, 0, "PRINT", "", 1, "__T77"
        P13CfgInstruction fn, 2, 1, "RET"
    End Select
    If finalizeCfg <> 0 Then
        Dim errText As String
        If MIRFinalizeCfgForFunction(fn, errText) = 0 Then
            Print "P13_CFG_INVALID "; labelText; " "; errText
            Return 1
        End If
    End If
    Dim tempName As String = "__T77"
    Dim actual As Integer = MIRX64StringTempLiveFromBlock(fn, startId, tempName)
    Print "P13_CFG_CASE "; labelText; " expected="; expected; " actual="; actual; " required="; required
    If required <> 0 And actual <> expected Then Return 1
    Return 0
End Function

Dim p13CfgFailures As Integer = 0
For p13CfgCaseNo As Integer = 1 To 10
    p13CfgFailures += P13CfgCase(p13CfgCaseNo)
Next p13CfgCaseNo
Print "P13_CFG_REQUIRED_FAILURES="; p13CfgFailures
If p13CfgFailures <> 0 Then End 1
End 0
