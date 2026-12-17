"""Invalid source, expected diagnostic and corresponding R2 surface rows."""
FLOW = {
    "name": ("DIM AS I32", "DIM: 'as' is a reserved", "DIM"),
    "type": ("DIM x AS", "type expected near EOL", "AS"),
    "i32": ('DIM x AS I32 = "abc"', "assignment cannot convert TYPE_STRING to TYPE_I32", "I32"),
    "if": ("IF 1 THEN\nPRINT 1", "missing END IF", "IF END"),
    "then": ("IF 1 PRINT 2", "missing THEN", "THEN"),
    "for": ("FOR i = 1 TO 3\nPRINT i", "missing NEXT", "FOR NEXT"),
    "to": ("FOR i = 1 TO", "expression expected near EOL", "TO"),
    "step": ("FOR i = 1 TO 3 STEP", "expression expected near EOL", "STEP"),
    "while": ("WHILE 1\nPRINT 1", "missing WEND", "WHILE WEND"),
    "do": ("DO\nPRINT 1", "missing LOOP", "DO LOOP"),
    "until": ("DO\nLOOP UNTIL", "expression expected near EOL", "UNTIL"),
}
RETIRED = ("NXOR", "EQV", "EQA", "IFF")
