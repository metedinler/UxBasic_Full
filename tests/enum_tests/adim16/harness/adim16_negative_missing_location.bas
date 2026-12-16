#include once "../../src/common/source_location.fbs"
#include once "../../src/common/source_location_adim16_ext.fbs"
#include once "../../src/common/json_builder.fbs"
#include once "../../src/common/report_writer.fbs"
#include once "../../src/common/diagnostic.fbs"
#include once "../../src/common/source_mapping.fbs"
#include once "../../src/common/diagnostic_schema_writer.fbs"
#include once "../../src/common/adim16_diagnostics_gate.fbs"

Dim diags As UXBDiagnosticList
UXBDiagnosticListInit diags
Dim smap As UXBSourceMapList
UXBSourceMapInit smap
Dim loc As SourceLocation
loc = UXBSourceLocationMake("negative.bas", 1, 1, 1, "X")
UXBDiagnosticPush diags, "UXB_TEST", UXB_DIAG_WARNING, "test", "negative", "normal diagnostic", loc, "X", ""
Dim emptyLoc As SourceLocation
emptyLoc = UXBSourceLocationMake("", 0, 0, 0, "")
UXBSourceMapAdd smap, "X", "ast", "mir", "instruction", "LOAD", emptyLoc, "mir#1", "MISSING_LOCATION"
Dim gate As UXBAdim16GateResult
UXBAdim16RunDiagnosticsGate diags, smap, gate
If gate.ok <> 0 Then
    Print "FAIL: missing source location accepted"
    End 1
End If
Print "ADIM16_NEGATIVE_MISSING_LOCATION_PASS"
