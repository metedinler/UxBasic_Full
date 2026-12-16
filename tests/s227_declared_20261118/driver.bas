' Same production prelude as tests/p13a_stmtseq_20261117/driver.bas.
' Test-only synthetic MIR metadata: no source-language record execution/import.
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

Private Sub S227Check(ByVal condition As Integer, ByVal detail As String)
    If condition = 0 Then
        Print "FAIL "; detail
        End 1
    End If
End Sub

Private Sub S227ExportCase(ByVal caseName As String, ByVal declaredType As String, ByVal expectedCarrier As String, ByVal outputDirectory As String)
    Dim sourceModule As MIRModule
    ReDim sourceModule.functions(0)
    sourceModule.functionCount = 1
    sourceModule.functions(0).name = "MAKE_VALUE"
    sourceModule.functions(0).returnType = declaredType

    Dim sourceInst As MIRIRInstruction
    sourceInst.opcode = "CALL"
    sourceInst.result = "caller_result_slot"
    sourceInst.resultType = declaredType
    sourceInst.operandCount = 1
    sourceInst.operands(0) = "MAKE_VALUE"

    Dim canonical As UXBMIRInstructionRecord
    Dim errText As String
    S227Check UXBSemanticMIRInstructionToCanonical(sourceModule, sourceInst, canonical, errText), caseName & ": bridge " & errText
    S227Check canonical.resultName = "caller_result_slot", caseName & ": destination identity"
    S227Check canonical.resultType = expectedCarrier, caseName & ": execution carrier=" & canonical.resultType
    S227Check canonical.declaredResultType = declaredType, caseName & ": exact declared type"

    ' Exercise the production record-copy append path, not a hand-written JSON.
    Dim result As UXBSemanticToCanonicalMIRBridgeResult
    UXBSemanticToCanonicalMIRBridgeInit result
    UXBSemanticToCanonicalMIRAddFunction result, sourceModule.functions(0)
    UXBSemanticToCanonicalMIRAddInstruction result, canonical
    S227Check result.instructions(0).declaredResultType = declaredType, caseName & ": appended instruction copy"
    S227Check result.functions(0).returnType = declaredType, caseName & ": function signature"
    Dim payload As String = UXBSemanticCanonicalMIRBridgeToJson(result)
    Dim fileNo As Integer = FreeFile()
    Open outputDirectory & "/" & caseName & ".json" For Output As #fileNo
    Print #fileNo, payload
    Close #fileNo
    Print "PASS "; caseName
End Sub

Private Sub S227ExportParsedRecord(ByVal sourcePath As String, ByVal outputDirectory As String)
    Dim fileNo As Integer = FreeFile()
    Open sourcePath For Binary Access Read As #fileNo
    Dim sourceText As String = Space(LOF(fileNo))
    If Len(sourceText) > 0 Then Get #fileNo, , sourceText
    Close #fileNo
    Dim lexer As LexerState
    Dim ps As ParseState
    Dim sourceModule As MIRModule
    Dim activePlan As UXBActiveBindPlan
    Dim gateResult As UXBSemanticGateResult
    Dim errText As String
    UXBActiveBindPlanInit activePlan
    LexerInitFromPreprocessed lexer, sourceText, sourcePath
    ParserInit ps, lexer
    S227Check ParseProgram(ps), "existing TYPE fixture parse: " & ps.lastError
    S227Check UXBSemanticRunAllGates(ps, gateResult, activePlan, errText), "existing TYPE fixture semantic: " & errText
    S227Check MIRBuildModuleFromAST(ps, sourceModule, errText), "existing TYPE fixture MIR: " & errText
    S227Check UXBSemanticMIRModuleDeclaresNamedType(sourceModule, "TPOINT"), "existing TYPE fixture declares TPOINT"

    ' A synthetic LOAD_VAR metadata probe over a real parsed TYPE declaration.
    ' No aggregate-return source program, layout transfer or execution is tested.
    Dim sourceInst As MIRIRInstruction
    sourceInst.opcode = "LOAD_VAR"
    sourceInst.result = "parsed_record_probe"
    sourceInst.resultType = "TPOINT"
    sourceInst.operandCount = 1
    sourceInst.operands(0) = "P"
    Dim canonical As UXBMIRInstructionRecord
    S227Check UXBSemanticMIRInstructionToCanonical(sourceModule, sourceInst, canonical, errText), "parsed TYPE bridge: " & errText
    S227Check canonical.resultType = "TPOINT", "parsed TYPE execution carrier"
    S227Check canonical.declaredResultType = "TPOINT", "parsed TYPE declared identity"
    Dim result As UXBSemanticToCanonicalMIRBridgeResult
    UXBSemanticToCanonicalMIRBridgeInit result
    UXBSemanticToCanonicalMIRAddFunction result, sourceModule.functions(0)
    UXBSemanticToCanonicalMIRAddInstruction result, canonical
    Dim payload As String = UXBSemanticCanonicalMIRBridgeToJson(result)
    fileNo = FreeFile()
    Open outputDirectory & "/parsed_record_load.json" For Output As #fileNo
    Print #fileNo, payload
    Close #fileNo
    Print "PASS parsed_record_load"
End Sub

Dim outputDirectory As String = Command(1)
S227Check Len(outputDirectory) > 0, "output directory required"
S227ExportCase "scalar", "I32", "TYPE_I32", outputDirectory
S227ExportCase "named_record_tag", "Point", "POINT", outputDirectory
S227ExportCase "prefixed_record_tag", "TYPE_Point", "TYPE_OBJECT", outputDirectory
S227ExportCase "named_class_tag", "ReviewClass", "REVIEWCLASS", outputDirectory
S227ExportCase "prefixed_class_tag", "TYPE_ReviewClass", "TYPE_OBJECT", outputDirectory
S227ExportCase "library_tag", "RATIONAL", "RATIONAL", outputDirectory
S227ExportCase "scalar_alias", "TYPE_I32", "TYPE_I32", outputDirectory
S227Check Len(Command(2)) > 0, "existing TYPE fixture path required"
S227ExportParsedRecord Command(2), outputDirectory
Print "EXPORT_ONLY_NO_PRODUCT_IMPORT_OR_RECORD_EXECUTION"
