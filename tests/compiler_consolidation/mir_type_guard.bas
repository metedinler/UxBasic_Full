#include once "src/mir/mir_instruction_record.fbs"
Dim ins As MIRIRInstruction
ins.opcode = "LOAD_CONST"
ins.result = "my_TYPE_ERROR_text"
ins.operandCount = 10
If UXBMIRTypeViolation(ins) = "" Then End 1
ins.ReserveOperands(ins.operandCount)
For i As Integer = 0 To 2
    Dim sentinel As String
    Select Case i
    Case 0: sentinel = "TYPE_UNKNOWN"
    Case 1: sentinel = "TYPE_ERROR"
    Case 2: sentinel = "LAYOUT_MISSING"
    End Select
    ins.operands(0) = sentinel
    ins.operands(9) = Chr(34) & sentinel & Chr(34)
    If UXBMIRTypeViolation(ins) <> "" Then End 2
    ins.resultType = sentinel
    If UXBMIRTypeViolation(ins) = "" Then End 3
    ins.resultType = "STRING"
    ins.declaredResultType = sentinel
    If UXBMIRTypeViolation(ins) = "" Then End 4
    ins.declaredResultType = "STRING"
    For j As Integer = 0 To 9 Step 9
        ins.operandTypes(j) = sentinel
        If UXBMIRTypeViolation(ins) = "" Then End 5
        ins.operandTypes(j) = "STRING"
        ins.declaredOperandTypes(j) = sentinel
        If UXBMIRTypeViolation(ins) = "" Then End 6
        ins.declaredOperandTypes(j) = "STRING"
        If UXBMIRTypeViolation(ins) <> "" Then End 7
    Next
Next
Print "PASS MIR type guard"
