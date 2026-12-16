Declare Function LoadLibraryA Lib "kernel32" Alias "LoadLibraryA" (ByVal fileName As ZString Ptr) As Any Ptr
Declare Function GetProcAddress Lib "kernel32" Alias "GetProcAddress" (ByVal moduleHandle As Any Ptr, ByVal symbolName As ZString Ptr) As Any Ptr

Type InitFn As Function Cdecl (ByVal kindText As ZString Ptr, ByVal valueText As ZString Ptr, ByVal precisionValue As Long) As Any Ptr
Type AddFn As Sub Cdecl (ByVal leftHandle As Any Ptr, ByVal rightHandle As Any Ptr, ByVal outHandle As Any Ptr)
Type CmpFn As Function Cdecl (ByVal leftHandle As Any Ptr, ByVal rightHandle As Any Ptr) As Long
Type FreeFn As Sub Cdecl (ByVal kindText As ZString Ptr, ByVal handle As Any Ptr)

Dim dllPath As String = Command(1)
Dim moduleHandle As Any Ptr = LoadLibraryA(StrPtr(dllPath))
If moduleHandle = 0 Then Print "LOAD_FAIL": End 1

Dim initProc As Any Ptr = GetProcAddress(moduleHandle, StrPtr("__uxb_rt_biginit"))
Dim addProc As Any Ptr = GetProcAddress(moduleHandle, StrPtr("uxb_bigf_add"))
Dim cmpProc As Any Ptr = GetProcAddress(moduleHandle, StrPtr("uxb_bigf_cmp"))
Dim freeProc As Any Ptr = GetProcAddress(moduleHandle, StrPtr("__uxb_rt_big_free"))
If initProc = 0 Or addProc = 0 Or cmpProc = 0 Or freeProc = 0 Then Print "EXPORT_FAIL": End 2

Dim initValue As InitFn = CPtr(InitFn, initProc)
Dim addValue As AddFn = CPtr(AddFn, addProc)
Dim compareValue As CmpFn = CPtr(CmpFn, cmpProc)
Dim freeValue As FreeFn = CPtr(FreeFn, freeProc)
Dim kindText As String = "BIGF"
Dim a As Any Ptr = initValue(StrPtr(kindText), StrPtr("0.1"), 256)
Dim b As Any Ptr = initValue(StrPtr(kindText), StrPtr("0.2"), 256)
Dim c As Any Ptr = initValue(StrPtr(kindText), StrPtr("0"), 256)
Dim loValue As Any Ptr = initValue(StrPtr(kindText), StrPtr("0.299999999999999999999999"), 256)
Dim hiValue As Any Ptr = initValue(StrPtr(kindText), StrPtr("0.300000000000000000000001"), 256)
addValue(a, b, c)
Print "C_LO=" & LTrim(Str(compareValue(c, loValue)))
Print "C_HI=" & LTrim(Str(compareValue(c, hiValue)))
Print "LO_C=" & LTrim(Str(compareValue(loValue, c)))
Print "HI_C=" & LTrim(Str(compareValue(hiValue, c)))
freeValue(StrPtr(kindText), a)
freeValue(StrPtr(kindText), b)
freeValue(StrPtr(kindText), c)
freeValue(StrPtr(kindText), loValue)
freeValue(StrPtr(kindText), hiValue)
