#include once "../../src/codegen/wasm/wat/wat_memory.fbs"
Print "(module"
Print UXBWatDefaultMemory();
Dim names(0 To 5) As String = {"load", "store", "copy", "fill", "read_sequence", "write_sequence"}
For i As Integer = 0 To 5
    Print "(export " & Chr(34) & names(i) & Chr(34) & " (func $uxb_mem_" & names(i) & "))"
Next
Print ")"
