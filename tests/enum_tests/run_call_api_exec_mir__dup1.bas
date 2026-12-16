#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"

Function ExecResolveRuntimeClassByObjectAddr(ByVal objAddr As ULongInt, ByRef classNameOut As String) As Integer
    classNameOut = ""
    Return 0
End Function

Private Function ParseToState(ByRef src As String, ByRef ps As ParseState, ByRef errText As String) As Integer
    Dim st As LexerState
    LexerInit st, src
    ParserInit ps, st
    If ParseProgram(ps) = 0 Then
        errText = ps.lastError
        Return 0
    End If
    Return 1
End Function

Private Function HasCallApiInstruction(ByRef module As MIRModule) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If UCase(Trim(inst.operands(0))) = "API" Then Return 1
                End If
            Next ii
        Next bi
    Next fi
    Return 0
End Function

Private Sub Main()
    Dim src As String
    src = _
        "t = CALL(API, ""kernel32"", ""GetTickCount"", I32)" & Chr(10) & _
        "OPEN ""tests\\tmp_call_api_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, t" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    If ParseToState(src, ps, errText) = 0 Then
        Print "FAIL call api MIR parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL call api MIR semantic | "; errText
        End 1
    End If

    Dim module As MIRModule
    If MIRBuildModuleFromAST(ps, module, errText) = 0 Then
        Print "FAIL call api MIR build | "; errText
        End 1
    End If

    If HasCallApiInstruction(module) = 0 Then
        Print "FAIL call api MIR lowering: API opcode path not found"
        End 1
    End If

    Dim resultValue As MIRValue
    If MIRRunModule(module, resultValue, errText) = 0 Then
        Print "FAIL call api MIR run | "; errText
        End 1
    End If

    Kill "tests\\tmp_call_api_mir_out.bin"
    Print "PASS call api MIR exec/lowering"
    End 0
End Sub

Main
