#include once "../src/parser/token_kinds.fbs"
#include once "../src/parser/lexer.fbs"
#include once "../src/parser/parser.fbs"
#include once "../src/semantic/semantic_pass.fbs"
#include once "../src/semantic/hir.fbs"
#include once "../src/semantic/mir.fbs"
#include once "helpers/mir_test_common.fbs"

Private Sub Main()
    Dim tmpOutPath As String
    tmpOutPath = "tests\\tmp_call_dll_mir_out.bin"
    Kill tmpOutPath

    Dim src As String
    src = _
        "msg = ""uxbasic-mir-call-dll""" & Chr(10) & _
        "t0 = TIMER(""ms"")" & Chr(10) & _
        "CALL(DLL, ""kernel32.dll"", ""Sleep"", I32, STDCALL, 30)" & Chr(10) & _
        "tick = CALL(DLL, ""kernel32.dll"", ""GetTickCount"", I32)" & Chr(10) & _
        "CALL(DLL, ""kernel32.dll"", ""OutputDebugStringA"", STRPTR, STDCALL, msg)" & Chr(10) & _
        "mixF64 = CALL(DLL, ""msvcrt.dll"", ""pow"", F64, CDECL, ""F64,F64"", 2, 3)" & Chr(10) & _
        "envLen = CALL(DLL, ""kernel32.dll"", ""GetEnvironmentVariableA"", U64, STDCALL, ""STRPTR,PTR,U64"", ""PATH"", 0, 0)" & Chr(10) & _
        "t1 = TIMER(""ms"")" & Chr(10) & _
        "delta = t1 - t0" & Chr(10) & _
        "OPEN ""tests\\tmp_call_dll_mir_out.bin"" FOR BINARY AS #1" & Chr(10) & _
        "PUT #1, 1, 4, delta" & Chr(10) & _
        "PUT #1, 5, 4, tick" & Chr(10) & _
        "PUT #1, 9, 4, mixF64" & Chr(10) & _
        "PUT #1, 13, 4, envLen" & Chr(10) & _
        "CLOSE #1"

    Dim ps As ParseState
    Dim errText As String
    If RTMIRParseProgram(src, ps, errText) = 0 Then
        Print "FAIL call_dll MIR parse | "; errText
        End 1
    End If

    If SemanticAnalyze(ps, errText) = 0 Then
        Print "FAIL call_dll MIR semantic | "; errText
        End 1
    End If

    Dim module As MIRModule
    If MIRBuildModuleFromAST(ps, module, errText) = 0 Then
        Print "FAIL call_dll MIR build | "; errText
        End 1
    End If

    Dim resultValue As MIRValue
    If MIRRunModule(module, resultValue, errText) = 0 Then
        Print "FAIL call_dll MIR run | "; errText
        End 1
    End If

    Dim outDelta As Long
    Dim outTick As Long
    Dim outMixF64 As Long
    Dim outEnvLen As Long
    Open tmpOutPath For Binary As #1
    Get #1, 1, outDelta
    Get #1, 5, outTick
    Get #1, 9, outMixF64
    Get #1, 13, outEnvLen
    Close #1
    Kill tmpOutPath

    If outDelta < 15 Then
        Print "FAIL call_dll MIR delta too small actual="; outDelta
        End 1
    End If
    If outTick <= 0 Then
        Print "FAIL call_dll MIR tick invalid actual="; outTick
        End 1
    End If
    If outMixF64 <> 8 Then
        Print "FAIL call_dll MIR pow typed-list expected=8 actual="; outMixF64
        End 1
    End If
    If outEnvLen <= 0 Then
        Print "FAIL call_dll MIR getenv mixed expected>0 actual="; outEnvLen
        End 1
    End If

    Print "PASS run_call_dll_exec_mir"
    End 0
End Sub

Main
