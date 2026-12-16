#include once "../../src/common/file_type_registry.fbs"
#include once "../../src/cli/cli_output_contract_adim41.fbs"
#include once "../../src/parser/parser/parser_path_validation_helpers.fbs"
#include once "../../src/mir/mir_surface_registry.fbs"

Dim Shared checks As Integer
Dim Shared failures As Integer
Sub Expect(ByVal condition As Integer, ByRef nameText As String)
    checks += 1
    If condition = 0 Then
        failures += 1
        Print "FAIL "; nameText
    End If
End Sub

Expect UXBFileTypeHasRole("main.BAS", UXB_FILE_SOURCE), "upper source"
Expect UXBFileTypeHasRole("main.UXB", UXB_FILE_SOURCE), "upper source uxb"
Expect UXBFileTypeHasRole("header.uxbh", UXB_FILE_HEADER), "header uxbh"
Expect UXBFileTypeHasRole("header.UXH", UXB_FILE_HEADER), "header uxh"
Expect UXBFileTypeHasRole("header.uxh", UXB_FILE_SOURCE) = 0, "header is not source"
Expect UXBFileTypeHasRole("header.bi", UXB_FILE_SOURCE) = 0, "legacy include is not source"
Expect UXBFileTypeHasRole("dir.bas/no_extension", UXB_FILE_SOURCE) = 0, "directory suffix is not extension"
Expect UXBFileTypeHasRole("dir.uxb\no_extension", UXB_FILE_SOURCE) = 0, "windows directory suffix"
Expect UXBFileTypeHasRole("old.uxm", UXB_FILE_SOURCE) = 0, "retired source"
Expect UXBFileTypeHasRole("old.uxmh", UXB_FILE_INCLUDE) = 0, "retired header"
Expect UXBFileTypeHasRole("args.UXCLI", UXB_FILE_RESPONSE), "response role"
Expect ParserPathIsValidIncludePath("header.uxh"), "parser header"
Expect ParserPathIsValidIncludePath("header.UXBH"), "parser upper header"
Expect ParserPathIsValidIncludePath("header.bi"), "parser legacy bi"
Expect ParserPathIsValidIncludePath("header.inc"), "parser legacy inc"
Expect ParserPathIsValidIncludePath("old.uxmh") = 0, "parser retired header"
Expect ParserPathIsValidIncludePath("../escape.uxbh") = 0, "parser parent guard retained"
Expect ParserPathIsValidImportPath("NASM", "code.NASM"), "nasm import"
Expect ParserPathIsValidImportPath("ASM", "code.nasm"), "asm import nasm suffix"
Expect ParserPathIsValidImportPath("ASM", "code.s"), "asm s compatibility"
Expect ParserPathIsValidImportPath("C", "code.c"), "c import"
Expect ParserPathIsValidImportPath("CXX", "code.cxx"), "cxx import"
Expect ParserPathIsValidImportPath("NASM", "code.uxb") = 0, "wrong import role"
Expect UXBMIRStep4SurfaceKnown(".UXBH"), "mir header surface"
Expect UXBMIRStep4SurfaceKnown(".UXH"), "mir alternate header surface"
Expect UXBMIRStep4SurfaceKnown(".UXCLI"), "mir response surface"
Expect UXBMIRStep4SurfaceKnown(".UXM") = 0, "mir retired source"
Expect UXBMIRStep4SurfaceKnown(".UXMH") = 0, "mir retired header"
Expect UXBMIRStep4SurfaceKnown(".HX") = 0, "mir uxm header excluded"
Expect UXBMIRStep4SurfaceKnown(".UXBASIC") = 0, "mir retired spelling"

Dim contract As UXBCliOutputContractAdim41
Dim errText As String
UXBCliOutputContractInitAdim41 contract, "--emit-x64-nasm-out", "out.nasm"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText), "nasm output validator"
UXBCliOutputContractInitAdim41 contract, "--x64gen-out", "out.NASM"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText), "nasm alias validator"
UXBCliOutputContractInitAdim41 contract, "--x64gen-out", "out.txt"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText) = 0, "nasm wrong suffix"
UXBCliOutputContractInitAdim41 contract, "--preprocessed-out", "out.uxbh"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText), "preprocessed header"
UXBCliOutputContractInitAdim41 contract, "--preprocessed-out", "out.uxh"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText) = 0, "preprocessed alternate header excluded"
UXBCliOutputContractInitAdim41 contract, "--tokens-json-out", "out.txt"
Expect UXBCliOutputContractValidatePathAdim41(contract, errText) = 0, "other output policy retained"

Print "CHECKS="; LTrim(Str(checks)); " FAIL="; LTrim(Str(failures))
Dim exitCode As Integer = IIf(failures = 0, 0, 1)
End exitCode
