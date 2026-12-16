' Separate interpreter pools use the same ownership and sweep rules.
Type UXBBigHandleEntry
    kindText As String
    handle As Any Ptr
End Type
Type UXBBigReleaseFn As Sub Cdecl (ByVal kindText As ZString Ptr, ByVal handle As Any Ptr)
Const UXB_BIG_ROOT_LIMIT As Integer = 128
Const UXB_BIG_SWEEP_AT As Integer = 256

Private Sub UXBBigTrack(pool() As UXBBigHandleEntry, ByRef used As Integer, ByRef kindText As String, ByVal handle As Any Ptr)
    If handle = 0 Then Exit Sub
    If UBound(pool) < used Then
        If used = 0 Then ReDim pool(0 To 31) Else ReDim Preserve pool(0 To 2 * used - 1)
    End If
    pool(used).kindText = kindText
    pool(used).handle = handle
    used += 1
End Sub

Private Sub UXBBigSweep(pool() As UXBBigHandleEntry, ByRef used As Integer, ByVal releaseProc As Any Ptr, ByVal roots As Any Ptr Ptr, ByVal rootCount As Integer)
    If releaseProc = 0 OrElse rootCount > UXB_BIG_ROOT_LIMIT Then Exit Sub
    Dim freeFn As UXBBigReleaseFn = CPtr(UXBBigReleaseFn, releaseProc)
    Dim kept As Integer = 0
    For i As Integer = 0 To used - 1
        Dim live As Integer = 0
        For j As Integer = 0 To rootCount - 1
            If roots[j] = pool(i).handle Then live = 1: Exit For
        Next
        If live Then
            If kept <> i Then pool(kept) = pool(i)
            kept += 1
        Else
            freeFn(StrPtr(pool(i).kindText), pool(i).handle)
        End If
    Next
    For i As Integer = kept To used - 1
        pool(i).kindText = ""
        pool(i).handle = 0
    Next
    used = kept
End Sub
