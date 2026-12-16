#include once "../src/runtime/error_localization.fbs"

Private Function AssertTrue(ByVal condValue As Integer, ByRef msg As String) As Integer
    If condValue = 0 Then
        Print "FAIL "; msg
        Return 0
    End If
    Return 1
End Function

Private Function ContainsText(ByRef haystack As String, ByRef needle As String) As Integer
    Return InStr(UCase(haystack), UCase(needle)) > 0
End Function

Private Sub Main()
    Dim ok As Integer
    ok = 1

    Dim tr As String

    tr = UxbYerellestirHata("semantic: duplicate overload signature A(2)")
    ok And= AssertTrue(ContainsText(tr, "Semantik hata"), "semantic prefix localization")
    ok And= AssertTrue(ContainsText(tr, "duplicate overload signature"), "semantic tail preserved")

    tr = UxbYerellestirHata("mir: CASE values missing")
    ok And= AssertTrue(ContainsText(tr, "MIR hata"), "mir prefix localization")
    ok And= AssertTrue(ContainsText(tr, "CASE values missing"), "mir tail preserved")

    tr = UxbYerellestirHata("x64-codegen: argument count mismatch for Foo expected=1 actual=2")
    ok And= AssertTrue(ContainsText(tr, "x64 kod uretim hatasi"), "x64 codegen prefix localization")
    ok And= AssertTrue(ContainsText(tr, "argument count mismatch"), "x64 codegen tail preserved")

    tr = UxbYerellestirHata("ffi-x86: CALL(DLL/API) invalid calling convention at line 12")
    ok And= AssertTrue(ContainsText(tr, "FFI x86 kod uretim hatasi"), "ffi x86 prefix localization")
    ok And= AssertTrue(ContainsText(tr, "invalid calling convention"), "ffi x86 tail preserved")

    tr = UxbYerellestirHata("exec: CALL(API) invalid signature token I128")
    ok And= AssertTrue(ContainsText(tr, "API cagrisi hatasi"), "call(api) localization")

    tr = UxbYerellestirHata("open failed (7007)")
    ok And= AssertTrue(ContainsText(tr, "Dosya acma hatasi"), "file op localization")
    ok And= AssertTrue(ContainsText(tr, "Yazma modu uygun degil"), "file code localization detail")

    tr = UxbYerellestirHata("totally unknown error text")
    ok And= AssertTrue(ContainsText(tr, "Isletim hatasi"), "fallback localization")

    If ok = 0 Then End 1
    Print "PASS error localization matrix"
    End 0
End Sub

Main
