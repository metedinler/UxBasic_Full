#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_class_property_operator_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "CLASS Box" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "x AS I32" & Chr(10) & _
        "PROPERTY P AS I32" & Chr(10) & _
        "GET" & Chr(10) & _
        "RETURN THIS.x" & Chr(10) & _
        "END GET" & Chr(10) & _
        "SET" & Chr(10) & _
        "THIS.x = VALUE" & Chr(10) & _
        "END SET" & Chr(10) & _
        "OPERATOR +(rhs AS I32) AS I32" & Chr(10) & _
        "RETURN THIS.P + rhs" & Chr(10) & _
        "END OPERATOR" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "DIM b AS Box" & Chr(10) & _
        "b.P = 12" & Chr(10) & _
        "a = b.P" & Chr(10) & _
        "c = b + 5" & Chr(10) & _
        "OPEN ""tests\\tmp_class_property_operator_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, a" & Chr(10) & _
        "PUT #1, 5, 4, c" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL class property/operator MIR parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL class property/operator MIR semantic | "; errText
        End 1
    End If

    Dim module As MIRModule
    If MIRBuildModuleFromAST(ps, module, errText) = 0 Then
        Print "FAIL class property/operator MIR build | "; errText
        End 1
    End If

    Dim hasPropGetCall As Integer
    Dim hasOpAddCall As Integer
    Dim hasPropGetInOpBody As Integer
    Dim hasRawThisPInOpBody As Integer
    Dim debugCalls As String
    Dim debugOpBody As String
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim fnName As String
        fnName = UCase(Trim(module.functions(fi).name))
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If debugCalls <> "" Then debugCalls &= ", "
                    debugCalls &= UCase(Trim(inst.operands(0)))
                    If UCase(Trim(inst.operands(0))) = "BOX_PROPGET_P" Then hasPropGetCall = 1
                    If UCase(Trim(inst.operands(0))) = "BOX_OP_ADD" Then hasOpAddCall = 1
                    If fnName = "BOX_OP_ADD" And UCase(Trim(inst.operands(0))) = "BOX_PROPGET_P" Then hasPropGetInOpBody = 1
                End If
                If fnName = "BOX_OP_ADD" And inst.opcode = MIR_OP_LOAD_VAR And UCase(Trim(inst.operands(0))) = "THIS.P" Then
                    hasRawThisPInOpBody = 1
                End If
                If fnName = "BOX_OP_ADD" Then
                    If debugOpBody <> "" Then debugOpBody &= " | "
                    debugOpBody &= inst.opcode
                    If inst.operandCount >= 1 Then debugOpBody &= "(" & UCase(Trim(inst.operands(0))) & ")"
                End If
            Next ii
        Next bi
    Next fi

    If hasPropGetCall = 0 Then
        Print "FAIL MIR lowering missing property GET call | calls="; debugCalls
        End 1
    End If
    If hasOpAddCall = 0 Then
        Print "FAIL MIR lowering missing operator call | calls="; debugCalls
        End 1
    End If
    If hasPropGetInOpBody = 0 Then
        Print "FAIL MIR lowering missing property GET inside BOX_OP_ADD | calls="; debugCalls; " | body="; debugOpBody
        End 1
    End If
    If hasRawThisPInOpBody <> 0 Then
        Print "FAIL MIR lowering leaked raw THIS.P load in BOX_OP_ADD | body="; debugOpBody
        End 1
    End If

    Dim resultValue As MIRValue
    If MIRRunModule(module, resultValue, errText) = 0 Then
        Print "FAIL class property/operator MIR run | "; errText
        End 1
    End If

    Dim outA As Long
    Dim outC As Long
    Open tmpOutPath For Binary As #1
    Get #1, 1, outA
    Get #1, 5, outC
    Close #1
    Kill tmpOutPath

    If RTMIRAssertEq(outA, 12, "property getter via MIR") = 0 Then End 1
    If RTMIRAssertEq(outC, 17, "operator overload via MIR") = 0 Then End 1

    Print "PASS class property/operator MIR exec"
    End 0
End Sub

Main
