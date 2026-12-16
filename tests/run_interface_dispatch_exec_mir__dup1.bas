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

Private Function HasInterfaceVtSlotCall(ByRef module As MIRModule, ByRef debugCallsOut As String) As Integer
    debugCallsOut = ""
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If debugCallsOut <> "" Then debugCallsOut &= ", "
                    debugCallsOut &= Trim(inst.operands(0))
                    If Left(UCase(Trim(inst.operands(0))), 20) = "__VT_SLOT__:IANIMAL:" Then Return 1
                End If
            Next ii
        Next bi
    Next fi
    Return 0
End Function

Private Function HasAnyInterfaceVtSlotCall(ByRef module As MIRModule) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If Left(UCase(Trim(inst.operands(0))), 20) = "__VT_SLOT__:IANIMAL:" Then Return 1
                End If
            Next ii
        Next bi
    Next fi
    Return 0
End Function

Private Function HasClassVtSlotPrefix(ByRef module As MIRModule, ByRef className As String) As Integer
    Dim prefixText As String
    prefixText = "__VT_SLOT__:" & UCase(Trim(className)) & ":"

    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If Left(UCase(Trim(inst.operands(0))), Len(prefixText)) = prefixText Then Return 1
                End If
            Next ii
        Next bi
    Next fi

    Return 0
End Function

Private Sub Main()

    Dim src As String
    src = _
        "INTERFACE IANIMAL" & Chr(10) & _
        "METHOD SPEAK()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS DOG IMPLEMENTS IANIMAL" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD SPEAK()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM d AS DOG" & Chr(10) & _
        "DIM i AS IANIMAL" & Chr(10) & _
        "i = d" & Chr(10) & _
        "i.SPEAK()"

    Dim ps As ParseState
    Dim errText As String
    If ParseToState(src, ps, errText) = 0 Then
        Print "FAIL parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL semantic | "; errText
        End 1
    End If

    Dim module As MIRModule
    If MIRBuildModuleFromAST(ps, module, errText) = 0 Then
        Print "FAIL mir-build | "; errText
        End 1
    End If

    Dim debugCalls As String
    If HasInterfaceVtSlotCall(module, debugCalls) = 0 Then
        Print "FAIL vt-slot route missing for interface dispatch | calls="; debugCalls
        End 1
    End If

    Dim srcNoSlot As String
    srcNoSlot = _
        "INTERFACE IANIMAL" & Chr(10) & _
        "METHOD SPEAK()" & Chr(10) & _
        "END INTERFACE" & Chr(10) & _
        "CLASS DOG IMPLEMENTS IANIMAL" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD SPEAK()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM d AS DOG" & Chr(10) & _
        "DIM i AS IANIMAL" & Chr(10) & _
        "i = d" & Chr(10) & _
        "i.MEOW()"

    Dim psNoSlot As ParseState
    If ParseToState(srcNoSlot, psNoSlot, errText) = 0 Then
        Print "FAIL no-slot parse | "; errText
        End 1
    End If
    If SemanticAnalyze(psNoSlot, errText) <> 0 Then
        Print "FAIL no-slot semantic fail-fast expected"
        End 1
    End If
    If InStr(UCase(errText), "METHOD NOT FOUND [INTERFACE] IANIMAL.MEOW") = 0 Then
        Print "FAIL no-slot semantic fail-fast message | "; errText
        End 1
    End If

    Dim srcClassNoSlot As String
    srcClassNoSlot = _
        "CLASS DOG" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD SPEAK()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM d AS DOG" & Chr(10) & _
        "d.MEOW()"

    Dim psClassNoSlot As ParseState
    If ParseToState(srcClassNoSlot, psClassNoSlot, errText) = 0 Then
        Print "FAIL class-no-slot parse | "; errText
        End 1
    End If
    If SemanticAnalyze(psClassNoSlot, errText) <> 0 Then
        Print "FAIL class-no-slot semantic fail-fast expected"
        End 1
    End If
    If InStr(UCase(errText), "METHOD NOT FOUND [CLASS] DOG.MEOW") = 0 Then
        Print "FAIL class-no-slot semantic fail-fast message | "; errText
        End 1
    End If

    Print "PASS interface dispatch MIR lowering"
    End 0
End Sub

Main
