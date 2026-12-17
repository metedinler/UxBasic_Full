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

# A type name in an expression does not prove declaration or assignment semantics.
TYPES = {}
for name in "I8 I16 I64 U8 U16 U32 U64 F32 F64 BOOLEAN BYTE".split():
    target = {"BYTE": "I8", "BOOLEAN": "BOOL"}.get(name, name)
    TYPES[name] = (f'DIM x AS {name} = "bad"', f"assignment cannot convert TYPE_STRING to TYPE_{target}")
TYPES["STRING"] = ("DIM x AS STRING = 1", "assignment cannot convert TYPE_I32 to TYPE_STRING")
for name in ("TRUE", "FALSE", "NAN", "INF"):
    TYPES[name] = (f"DIM {name} AS I32", f"DIM: '{name.lower()}' is a reserved uXBasic keyword")
