#include once "../../src/common/source_origin_map.fbs"

Dim Shared checks As Integer, failures As Integer
Sub Expect(ByVal condition As Integer, ByRef labelText As String)
    checks += 1
    If condition = 0 Then failures += 1: Print "FAIL "; labelText
End Sub

Dim m As UXBSourceOriginMap
Dim sourceText As String = "alpha" & Chr(13) & Chr(10) & "beta" & Chr(10)
Dim fileName As String = "main.uxb"
UXBOriginAddText m, sourceText, 1, fileName, 1, 1
Dim origin As UXBSourceOrigin
Expect m.count = 2, "physical CRLF line count"
Expect UXBOriginResolve(m, 9, origin), "lookup beta"
Expect origin.sourceLine = 2 And origin.sourceColumn = 2 And origin.sourceOffset = 9, "original byte column and offset"
Expect UXBOriginFind(m, 0) = -1 And UXBOriginFind(m, Len(sourceText) + 1) = -1, "outside spans"

Dim invocation As UXBSourceOrigin
UXBOriginResolve m, 1, invocation
Dim inserted As String = "generated one" & Chr(10) & "generated two" & Chr(10)
UXBOriginInsertGenerated m, 8, inserted, invocation
Expect m.count = 4, "inserted lines"
Expect UXBOriginResolve(m, 8, origin), "generated lookup"
Expect origin.generated = 1 And origin.sourceLine = 1 And origin.sourceOffset = 1, "generated invocation anchor"
Expect UXBOriginResolve(m, 9 + Len(inserted), origin), "original suffix lookup"
Expect origin.generated = 0 And origin.sourceLine = 2 And origin.sourceColumn = 2 And origin.sourceOffset = 9, "insert does not relabel original suffix"

Dim child As UXBSourceOriginMap
Dim childFile As String = "header.uxbh", childText As String = "CONST value = 42" & Chr(10)
UXBOriginAddText child, childText, 1, childFile, 7, 81
UXBOriginRebaseFrom child, 0, 100
Expect UXBOriginResolve(child, 107, origin), "rebased nested include"
Expect origin.sourceFile = childFile And origin.sourceLine = 7 And origin.sourceOffset = 87, "rebase preserves original location"

' Dynamic growth and binary searches beyond the old 1024 metadata table.
Dim many As UXBSourceOriginMap
Dim textLine As String = "x" & Chr(10)
For lineIndex As Integer = 1 To 20000
    UXBOriginAddText many, textLine, (lineIndex - 1) * 2 + 1, fileName, lineIndex, (lineIndex - 1) * 2 + 1
Next lineIndex
For lineIndex As Integer = 1 To 20000 Step 97
    Expect UXBOriginResolve(many, lineIndex * 2 - 1, origin), "large map lookup"
    Expect origin.sourceLine = lineIndex, "large map line"
Next lineIndex
UXBOriginInit many
Expect many.count = 0 And UXBOriginFind(many, 1) = -1, "reset invalidates old spans"
Print "CHECKS="; LTrim(Str(checks)); " FAIL="; LTrim(Str(failures))
Dim exitCode As Integer = IIf(failures = 0, 0, 1)
End exitCode
