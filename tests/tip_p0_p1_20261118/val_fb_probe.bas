' Direct test of the production FreeBASIC VAL parser, independent of compiler folding.
#include once "../../src/common/uxb_val_text.fbs"

Private Sub EmitParsed(ByRef textValue As String)
    Dim isRadix As Long
    Dim radixBits As LongInt
    Dim value As Double = UXBValTextEx(textValue, isRadix, radixBits)
    Dim floatBits As ULongInt = *CPtr(ULongInt Ptr, @value)
    Print Hex(floatBits, 16); ","; LTrim(Str(isRadix)); ","; Hex(CULngInt(radixBits), 16)
End Sub

Dim inputPath As String = Command(1)
If Len(inputPath) = 0 Then End 2
Dim fileNo As Integer = FreeFile()
If Command(2) = "--binary" Then
    ' Little-endian UInt32 length, followed by exactly length raw bytes.
    ' ULong is 32 bits even on the 64-bit FreeBASIC target. No sentinel:
    ' empty strings, embedded NUL, CR/LF and all other control bytes survive.
    If Open(inputPath For Binary Access Read As #fileNo) <> 0 Then End 3
    While Seek(fileNo) <= Lof(fileNo)
        If Lof(fileNo) - Seek(fileNo) + 1 < 4 Then End 4
        Dim byteLength As ULong
        Get #fileNo, , byteLength
        If byteLength > 1048576 Then End 5
        If CULngInt(byteLength) > CULngInt(Lof(fileNo) - Seek(fileNo) + 1) Then End 6
        Dim textValue As String = String(byteLength, Chr(0))
        If byteLength <> 0 Then Get #fileNo, , textValue
        EmitParsed(textValue)
    Wend
    Close #fileNo
Else
    ' Preserve the original line-file interface for the existing small probe.
    If Open(inputPath For Input As #fileNo) <> 0 Then End 3
    While Eof(fileNo) = 0
        Dim textValue As String
        Line Input #fileNo, textValue
        EmitParsed(textValue)
    Wend
    Close #fileNo
End If
