' Test-only prelude: same order as src/main.bas, without its CLI entry.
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

Private Sub P13Abort(ByVal stageName As String, ByVal detail As String)
    Print "P13_FAIL "; stageName; ": "; detail
    End 1
End Sub

Private Function P13ReadText(ByRef sourcePath As String) As String
    Dim fileNo As Integer = FreeFile()
    Open sourcePath For Binary Access Read As #fileNo
    Dim text As String = Space(LOF(fileNo))
    If Len(text) > 0 Then Get #fileNo, , text
    Close #fileNo
    Return text
End Function

Private Sub P13WriteMetadata(ByRef m As MIRModule, ByRef path As String)
    Dim fileNo As Integer = FreeFile()
    Open path For Output As #fileNo
    Print #fileNo, "function"; Chr(9); "block"; Chr(9); "instruction"; Chr(9); "opcode"; Chr(9); "result"; Chr(9); "resultType"; Chr(9); "stmtSeq"; Chr(9); "tryTargetPlus1"; Chr(9); "cancelTargetPlus1"; Chr(9); "finallyDepth"; Chr(9); "cancelBoundary"
    For fi As Integer = 0 To m.functionCount - 1
        For bi As Integer = 0 To m.functions(fi).blockCount - 1
            For ii As Integer = 0 To m.functions(fi).blocks(bi).instructionCount - 1
                With m.functions(fi).blocks(bi).instructions(ii)
                    Print #fileNo, fi; Chr(9); bi; Chr(9); ii; Chr(9); .opcode; Chr(9); .result; Chr(9); .resultType; Chr(9); .stmtSeq; Chr(9); .tryTargetPlus1; Chr(9); .cancelTargetPlus1; Chr(9); .finallyDepth; Chr(9); .cancelBoundary
                End With
            Next ii
        Next bi
    Next fi
    Close #fileNo
End Sub

Private Sub P13BuildVariant(ByRef sourcePath As String, ByRef outputRoot As String, ByVal caseName As String, ByVal clearStatementMetadata As Integer)
    ' Each call has a fresh parser and MIR module. No UDT/module copy is used.
    Dim sourceText As String = P13ReadText(sourcePath)
    Dim lexer As LexerState
    Dim ps As ParseState
    Dim m As MIRModule
    Dim activePlan As UXBActiveBindPlan
    Dim gateResult As UXBSemanticGateResult
    Dim errText As String
    UXBActiveBindPlanInit activePlan
    LexerInitFromPreprocessed lexer, sourceText, sourcePath
    ParserInit ps, lexer
    If ParseProgram(ps) = 0 Then P13Abort "parse", ps.lastError
    If UXBSemanticRunAllGates(ps, gateResult, activePlan, errText) = 0 Then P13Abort "semantic", errText
    If MIRBuildModuleFromAST(ps, m, errText) = 0 Then P13Abort "mir-build", errText

    Dim outputDir As String = outputRoot & "/" & caseName
    Dim beforeJson As String = outputDir & "/before.json"
    Dim afterJson As String = outputDir & "/after.json"
    Dim beforeMetadata As String = outputDir & "/before.tsv"
    Dim afterMetadata As String = outputDir & "/after.tsv"
    If UXBMIRWriteFullJson(m, beforeJson, sourcePath, errText) = 0 Then P13Abort "export-before", errText
    P13WriteMetadata m, beforeMetadata

    Dim changed As Integer = 0
    If clearStatementMetadata <> 0 Then
        For fi As Integer = 0 To m.functionCount - 1
            For bi As Integer = 0 To m.functions(fi).blockCount - 1
                For ii As Integer = 0 To m.functions(fi).blocks(bi).instructionCount - 1
                    ' The sole mutation is test-owned instruction metadata.
                    With m.functions(fi).blocks(bi).instructions(ii)
                        If .stmtSeq <> 0 Then changed += 1
                        .stmtSeq = 0
                    End With
                Next ii
            Next bi
        Next fi
        If changed = 0 Then P13Abort "mutation", "No positive stmtSeq was present"
    End If
    ' MIRBuild already performed sync/exception/CFG passes. Do not repeat them.
    P13WriteMetadata m, afterMetadata
    If UXBMIRWriteFullJson(m, afterJson, sourcePath, errText) = 0 Then P13Abort "export-after", errText
    Dim asmPath As String = outputDir & "/program.asm"
    If MIRX64EmitModule(m, asmPath, errText) = 0 Then P13Abort "native-emit", errText
    Dim asmText As String = P13ReadText(asmPath)
    Dim exeName As String = "program.exe"
    If X64BuildRunArtifactsFromAsmNamed(ps, sourcePath, outputDir, exeName, asmText, errText) = 0 Then P13Abort "native-build", errText
    Print "P13_BUILT "; caseName; " mutated_stmtSeq="; changed
End Sub

If Len(Command(1)) = 0 Or Len(Command(2)) = 0 Then P13Abort "arguments", "source path and prepared output root required"
Dim p13SourcePath As String = Command(1)
Dim p13OutputRoot As String = Command(2)
P13BuildVariant p13SourcePath, p13OutputRoot, "positive", 0
P13BuildVariant p13SourcePath, p13OutputRoot, "stmtseq_zero", 1
Print "P13_DRIVER_COMPLETE"
