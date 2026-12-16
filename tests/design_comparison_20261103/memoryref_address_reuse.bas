#include once "../../src/common/memory_ref.fbs"
Dim owner As String = "controlled-address-metadata-only"
UXBMemRefReset
Dim firstSlot As Integer = UXBMemRefRegister(1, 4096, 16, owner)
Dim capturedGeneration As Integer = gUxbMemRegions(firstSlot).generation
Print "before_release="; UXBMemRefCheck(4096, 4)
UXBMemRefRelease 4096
Print "after_release="; UXBMemRefCheck(4096, 4)
Dim nextSlot As Integer = UXBMemRefRegister(1, 4096, 16, owner)
Print "old_generation="; capturedGeneration; ";new_generation="; gUxbMemRegions(nextSlot).generation
Print "same_numeric_address_after_reuse="; UXBMemRefCheck(4096, 4)
' No read/write/dereference of address 4096 is performed.
