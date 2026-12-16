DIM addr AS I32 = 1024
POKE addr, 7
POKEB addr, 8
POKEW addr, 9
POKED addr, 10
PRINT PEEKB(addr)
PRINT PEEKW(addr)
PRINT PEEKD(addr)
