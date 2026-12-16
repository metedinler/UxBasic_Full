#include once "src/common/big_handles.bi"
Dim Shared freed(1 To 1024) As Integer
Private Sub CheckFree Cdecl(ByVal kind As ZString Ptr, ByVal handle As Any Ptr)
    Dim id As Integer = CInt(handle)
    If id < 1 OrElse id > 1024 Then End 1
    If *kind <> IIf(id Mod 2, "BIGI", "BALL") Then End 2
    freed(id) += 1
    If freed(id) <> 1 Then End 3
End Sub

Dim pool(Any) As UXBBigHandleEntry
Dim used As Integer = 0
Dim roots(0 To 3) As Any Ptr = {CPtr(Any Ptr, 12), CPtr(Any Ptr, 1), CPtr(Any Ptr, 12), CPtr(Any Ptr, 513)}
For i As Integer = 1 To 1024
    Dim k As String = IIf(i Mod 2, "BIGI", "BALL")
    UXBBigTrack pool(), used, k, CPtr(Any Ptr, i)
Next
UXBBigSweep pool(), used, @CheckFree, @roots(0), UXB_BIG_ROOT_LIMIT + 1
If used <> 1024 Then End 4
UXBBigSweep pool(), used, @CheckFree, @roots(0), 4
If used <> 3 OrElse freed(1) OrElse freed(12) OrElse freed(513) Then End 5
UXBBigSweep pool(), used, @CheckFree, @roots(0), 4
If used <> 3 Then End 6
UXBBigSweep pool(), used, @CheckFree, 0, 0
If used Then End 7
For i As Integer = 1 To 1024
    If freed(i) <> 1 Then End 8
Next
Print "PASS 1024 handles, duplicate roots, capacity guard, repeated sweep, shutdown"
