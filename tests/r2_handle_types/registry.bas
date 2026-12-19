' Exercise the real compiler binding table without entering its CLI.
Declare Function CheckHandleRegistry() As Integer
End CheckHandleRegistry()
#include once "../../src/main.bas"

Function CheckHandleRegistry() As Integer
    Dim names(0 To 5) As String = {"FUNCTION_PTR", "DLL_HANDLE", "FILE_HANDLE", "JS_OBJECT", "WASM_EXTERNREF", "PTR"}
    Dim indices(0 To 5) As Integer
    Dim diagnostic As String
    TypeBindingInit
    For i As Integer = 0 To UBound(names)
        Dim canonical As String = "TYPE_" & names(i)
        Dim expectedBytes As Integer = IIf(names(i) = "FILE_HANDLE", 4, 8)
        indices(i) = UXBStep3ResolveTypeIndex(names(i), diagnostic)
        If indices(i) < 0 Then Print diagnostic: Return 1
        If UXBStep3TypeNameForBindingIndex(indices(i)) <> canonical Then Return 2
        If UXBStep3ResolveTypeIndex(LCase(canonical), diagnostic) <> indices(i) Then Return 3
        If gTypeBindings(indices(i)).sizeBytes <> expectedBytes OrElse UXBStep3TypeSizeBytes(canonical) <> expectedBytes Then Return 4
        If gTypeBindings(indices(i)).alignBytes <> expectedBytes OrElse UXBStep3TypeAlignBytes(canonical) <> expectedBytes Then Return 5
        Dim payload As Integer, alignment As Integer, stride As Integer
        If UXBTypeAbi(names(i), payload, alignment, stride) = 0 Then Return 9
        If payload <> expectedBytes OrElse alignment <> expectedBytes OrElse stride <> expectedBytes Then Return 10
        For j As Integer = 0 To i - 1
            If indices(i) = indices(j) Then Return 6
        Next
        Print "PASS " & names(i)
    Next
    If UXBStep3ResolveTypeIndex("UNDEFINED_HANDLE", diagnostic) >= 0 Then Return 7
    If UXBStep3TypeNameForBindingIndex(-1) <> TYPE_ERROR Then Return 8
    Print "PASS registry rejection"
    Return 0
End Function
