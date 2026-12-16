#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "../src/codegen/x64/code_generator.fbs"
#include once "../src/codegen/x64/ffi_call_backend.fbs"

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

Private Function RunMirExpectFailContains(ByRef src As String, ByRef expectedPart As String, ByRef failMsg As String) As Integer
    Dim ps As ParseState
    Dim errText As String
    failMsg = "unknown failure"

    If ParseToState(src, ps, errText) = 0 Then
        failMsg = "parse failed unexpectedly: " & errText
        Return 0
    End If
    If SemanticAnalyze(ps, errText) = 0 Then
        failMsg = "semantic failed unexpectedly: " & errText
        Return 0
    End If

    Dim m As MIRModule
    If MIRBuildModuleFromAST(ps, m, errText) = 0 Then
        failMsg = "mir build failed unexpectedly: " & errText
        Return 0
    End If

    Dim resultOut As MIRValue
    If MIRRunModule(m, resultOut, errText) <> 0 Then
        failMsg = "expected MIR runtime failure"
        Return 0
    End If

    If InStr(UCase(errText), UCase(expectedPart)) = 0 Then
        failMsg = "unexpected MIR runtime error text: " & errText
        Return 0
    End If

    failMsg = ""
    Return 1
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1

    Dim srcFlow As String
    srcFlow = _
        "MAIN" & Chr(10) & _
        "a = 1" & Chr(10) & _
        "TRY" & Chr(10) & _
        "ASSERT a = 0, ""boom""" & Chr(10) & _
        "CATCH" & Chr(10) & _
        "a = 5" & Chr(10) & _
        "FINALLY" & Chr(10) & _
        "a = a + 2" & Chr(10) & _
        "END TRY" & Chr(10) & _
        "PRINT a" & Chr(10) & _
        "END MAIN"

    Dim psFlow As ParseState
    Dim errText As String
    ok And= AssertTrue(ParseToState(srcFlow, psFlow, errText), "backend-hooks parse flow: " & errText)
    ok And= AssertTrue(SemanticAnalyze(psFlow, errText), "backend-hooks semantic flow: " & errText)

    Dim asmText As String
    ok And= AssertTrue(X64CodegenEmitNasm(psFlow, asmText, errText), "backend-hooks x64 emit flow: " & errText)
    ok And= AssertTrue(HasToken(asmText, "passthrough node kind='TRY_STMT'"), "try hook passthrough comment")
    ok And= AssertTrue(HasToken(asmText, "call __uxb_runtime_print"), "print emit after passthrough")

    Dim srcFfi As String
    srcFfi = _
        "MAIN" & Chr(10) & _
        "CALL(DLL, ""kernel32.dll"", ""GetTickCount"", I32, 1, 2, 3, 4, 5)" & Chr(10) & _
        "END MAIN"

    Dim psFfi As ParseState
    errText = ""
    ok And= AssertTrue(ParseToState(srcFfi, psFfi, errText), "backend-hooks parse ffi: " & errText)

    Dim stubsAsm As String
    ok And= AssertTrue(FfiX64BackendEmitNasmStubs(psFfi, stubsAsm, errText), "backend-hooks ffi stub emit: " & errText)
    ok And= AssertTrue(HasToken(stubsAsm, "sub rsp, 56"), "ffi reserve includes shadow + one stack arg")
    ok And= AssertTrue(HasToken(stubsAsm, "mov qword [rsp+32], rax"), "ffi stack arg slot write")
    ok And= AssertTrue(HasToken(stubsAsm, "call r11"), "ffi indirect call register lane")

    Dim srcMirEightArgs As String
    srcMirEightArgs = _
        "MAIN" & Chr(10) & _
        "CALL(DLL, ""missing_backend_hooks.dll"", ""NoSym"", I32, 1, 2, 3, 4, 5, 6, 7, 8)" & Chr(10) & _
        "END MAIN"

    Dim failMsg As String
    Dim laneOk As Integer
    laneOk = RunMirExpectFailContains(srcMirEightArgs, "LOADLIBRARY FAILED", failMsg)
    ok And= AssertTrue(laneOk, "mir ffi 8-arg lane should pass arg gate: " & failMsg)

    Dim srcMirNineArgs As String
    srcMirNineArgs = _
        "MAIN" & Chr(10) & _
        "CALL(DLL, ""missing_backend_hooks.dll"", ""NoSym"", I32, 1, 2, 3, 4, 5, 6, 7, 8, 9)" & Chr(10) & _
        "END MAIN"

    failMsg = ""
    laneOk = RunMirExpectFailContains(srcMirNineArgs, "EN FAZLA 8 ARGUMAN", failMsg)
    ok And= AssertTrue(laneOk, "mir ffi 9-arg must fail limit gate: " & failMsg)

    If ok = 0 Then End 1
    Print "PASS err backend hooks"
    End 0
End Sub

Main
