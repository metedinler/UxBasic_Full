INCLUDE "libs/uxllama/uxllama.bas"

h = uxllama.Create()
uxllama.LowMemoryProfile(h, uxllama.PROFILE_TINY)
PRINT uxllama.ModelExists(h)
uxllama.Free(h)
