#include once "../../src/common/text_encoding.fbs"

Dim Shared checks As Integer, failures As Integer
Sub Expect(ByVal condition As Integer, ByRef labelText As String)
    checks += 1
    If condition = 0 Then failures += 1: Print "FAIL "; labelText
End Sub

Dim fixtureDir As String = Command(1)
If fixtureDir = "" Then End 2
Dim samples(0 To 5) As String
samples(0) = "CONST a = 1" & Chr(10) & "CONST b = 2" & Chr(10)
samples(1) = "CONST a = 1" & Chr(13) & Chr(10) & "CONST b = 2" & Chr(13) & Chr(10)
samples(2) = "CONST a = 1" & Chr(10) & "CONST b = 2" & Chr(13) & Chr(10)
samples(3) = "CONST a = 1"
samples(4) = ""
samples(5) = Chr(239) & Chr(187) & Chr(191) & samples(1)
For idx As Integer = 0 To 5
    Dim filePath As String = fixtureDir & "/sample_" & LTrim(Str(idx)) & ".uxbh"
    Dim fileNumber As Integer = FreeFile
    Open filePath For Binary Access Write As #fileNumber
    If samples(idx) <> "" Then Put #fileNumber, 1, samples(idx)
    Close #fileNumber
    Dim actual As String
    Expect UXBReadSourceTextFile(filePath, actual), "source readable"
    Dim expected As String = UXBStripUtf8Bom(samples(idx))
    Expect actual = expected, "exact LF/CRLF/mixed/final-line/empty/BOM bytes"
Next idx
Dim absent As String = fixtureDir & "/not_present.uxbh"
Dim actual As String = "old contents"
Expect UXBReadSourceTextFile(absent, actual) = 0, "missing source rejected"
Expect actual = "", "missing source clears output"
Expect Dir(absent) = "", "missing read does not create source file"
Print "CHECKS="; LTrim(Str(checks)); " FAIL="; LTrim(Str(failures))
Dim exitCode As Integer = IIf(failures = 0, 0, 1)
End exitCode
