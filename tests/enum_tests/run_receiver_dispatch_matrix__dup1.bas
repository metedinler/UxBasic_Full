#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "../src/codegen/x64/code_generator.fbs"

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

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function HasToken(ByRef textIn As String, ByRef tokenText As String) As Integer
    Return InStr(1, textIn, tokenText) > 0
End Function

Private Function HasCallPrefix(ByRef module As MIRModule, ByRef prefixText As String) As Integer
    Dim fi As Integer
    For fi = 0 To module.functionCount - 1
        Dim bi As Integer
        For bi = 0 To module.functions(fi).blockCount - 1
            Dim ii As Integer
            For ii = 0 To module.functions(fi).blocks(bi).instructionCount - 1
                Dim inst As MIRIRInstruction
                inst = module.functions(fi).blocks(bi).instructions(ii)
                If inst.opcode = MIR_OP_CALL And inst.operandCount >= 1 Then
                    If Left(UCase(Trim(inst.operands(0))), Len(prefixText)) = UCase(prefixText) Then Return 1
                End If
            Next ii
        Next bi
    Next fi
    Return 0
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1

    ' Case A: interface receiver valid method -> semantic pass + MIR VT_SLOT + x64 indirect call.
    Dim srcInterfaceOk As String
    srcInterfaceOk = _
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

    Dim psA As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcInterfaceOk, psA, errText), "A parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psA, errText), "A semantic: " & errText)

    Dim moduleA As MIRModule
    ok And= AssertTrue(MIRBuildModuleFromAST(psA, moduleA, errText), "A mir-build: " & errText)
    ok And= AssertTrue(HasCallPrefix(moduleA, "__VT_SLOT__:IANIMAL:"), "A mir vt-slot route")

    Dim asmA As String
    errText = ""
    ok And= AssertTrue(X64CodegenEmitNasm(psA, asmA, errText), "A x64 emit: " & errText)
    ok And= AssertTrue(HasToken(asmA, "call r11"), "A x64 indirect call")

    ' Case B: class receiver unknown method -> semantic fail-fast [CLASS]
    Dim srcClassFail As String
    srcClassFail = _
        "CLASS DOG" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD SPEAK()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM d AS DOG" & Chr(10) & _
        "d.MEOW()"

    Dim psB As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcClassFail, psB, errText), "B parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psB, errText) = 0, "B semantic must fail")
    ok And= AssertTrue(InStr(UCase(errText), "METHOD NOT FOUND [CLASS] DOG.MEOW") > 0, "B semantic message")

    ' Case C: interface receiver unknown method -> semantic fail-fast [INTERFACE]
    Dim srcInterfaceFail As String
    srcInterfaceFail = _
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

    Dim psC As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcInterfaceFail, psC, errText), "C parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psC, errText) = 0, "C semantic must fail")
    ok And= AssertTrue(InStr(UCase(errText), "METHOD NOT FOUND [INTERFACE] IANIMAL.MEOW") > 0, "C semantic message")

    ' Case D: OBJECT receiver should stay permissive at semantic layer.
    Dim srcObjectLoose As String
    srcObjectLoose = _
        "CLASS DOG" & Chr(10) & _
        "PUBLIC" & Chr(10) & _
        "VIRTUAL METHOD SPEAK()" & Chr(10) & _
        "END METHOD" & Chr(10) & _
        "END CLASS" & Chr(10) & _
        "SUB DOG_SPEAK(self AS I32)" & Chr(10) & _
        "END SUB" & Chr(10) & _
        "DIM o AS OBJECT" & Chr(10) & _
        "o.MEOW()"

    Dim psD As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcObjectLoose, psD, errText), "D parse: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psD, errText), "D semantic object permissive: " & errText)

    If ok = 0 Then End 1
    Print "PASS receiver dispatch matrix"
    End 0
End Sub

Main
