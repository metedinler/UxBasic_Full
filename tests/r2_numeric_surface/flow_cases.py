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

# Each mapped item requires its own positive program and all named rejection cases.
SYNTAX = {
    "DO EACH": ("each", "doeach_loop"),
    "FOR EACH STATIC": ("static_each", "static_modify"),
    "ARRAY": ("static_each", "array_bounds"),
    "(": ("round", "open_group"),
    ")": ("round", "extra_close"),
    ",": ("round", "comma"),
    "ROUND": ("round", "round_empty", "round_extra", "round_mode", "round_text"),
    "FOR EACH": ("each", "each_next"),
    "EACH": ("each", "each_name"),
    "IN": ("each", "each_in"),
}
REJECTIONS = {
    "doeach_loop": ('DO EACH c IN "abc"', "missing LOOP in DO EACH"),
    "static_modify": ("DIM a(2) AS I32\nDIM v AS I32\nFOR EACH STATIC v IN a\n    a(0) = 9\nNEXT", "FOR EACH STATIC source is modified directly"),
    "array_bounds": ("DIM a(1 TO ) AS I32", "upper bound expected after TO"),
    "open_group": ("PRINT (3 + 4", "missing ) near EOL"),
    "extra_close": ("PRINT 3 + 4)", "statement parse failed near OP(')')"),
    "comma": ("PRINT ROUND(,1)", "expression expected near OP(',')"),
    "round_empty": ("PRINT ROUND()", "ROUND: expected (number"),
    "round_extra": ("PRINT ROUND(1,2,3)", "ROUND: expected (number"),
    "round_mode": ("PRINT ROUND(2, WRONG)", "ROUND: unknown mode WRONG"),
    "round_text": ('PRINT ROUND("5")', "ROUND takes a number, not text"),
    "each_next": ('FOR EACH c IN "abc"', "missing NEXT in FOR EACH"),
    "each_name": ('FOR EACH IN "abc"', "FOR EACH: 'in' is a reserved"),
    "each_in": ('FOR EACH c "abc"', "missing IN in FOR EACH"),
    "cp_empty": ("PRINT CPLEN()", "CPLEN expects 1 to 2 argument(s)"),
    "cp_extra": ('PRINT CPLEN("abc", 1, 2)', "CPLEN expects 1 to 2 argument(s)"),
    "cp_type": ("PRINT CPLEN(42)", "CPLEN expects text"),
    "cp_offset": ('PRINT CPLEN("abc", "1")', "CPLEN expects an integer byte offset"),
    "suffix": ('PRINT LEFT$("abc", 2)', "LEX_UNKNOWN_CHAR"),
}

SYNTAX.update({
    "REDIM": ("bounds", "redim_upper"),
    "LBOUND": ("bounds", "lbound_empty", "lbound_extra", "lbound_scalar"),
    "UBOUND": ("bounds", "ubound_empty", "ubound_extra", "ubound_scalar"),
    "INSTR": ("find", "instr_start", "instr_missing", "instr_extra"),
})
REJECTIONS.update({
    "redim_upper": ("DIM a() AS I32\nREDIM a(1 TO ) AS I32", "upper bound expected after TO"),
    "instr_missing": ('PRINT INSTR("abc")', "UXB_TEXT_ARGUMENT_COUNT: INSTR expects 2 or 3 arguments"),
    "instr_extra": ('PRINT INSTR(1,"abc","a","b")', "UXB_TEXT_ARGUMENT_COUNT: INSTR expects 2 or 3 arguments"),
    "instr_start": ('PRINT INSTR(0,"abc","a")', "INSTR start must be >= 1"),
    "len_bad_selector": ('PRINT LEN(UNKNOWN, "abc")', "UXB_LEN_SELECTOR"),
    "len_bad_ascii": ('PRINT LEN(ASCII, "çağ😀")', "UXB_LEN_ASCII"),
})
for fn in ("LBOUND", "UBOUND"):
    diagnostic = f"{fn} expects (array [, dimension])"
    REJECTIONS[fn.lower() + "_empty"] = (f"PRINT {fn}()", diagnostic)
    REJECTIONS[fn.lower() + "_extra"] = (f"PRINT {fn}(1,2,3)", diagnostic)
    REJECTIONS[fn.lower() + "_scalar"] = (f"PRINT {fn}(1)", f"{fn} needs an array variable")

# D-050 keeps VAL(OF T, ...) separate from the retired untyped spelling.
PARSE_RETIRED = {
    "VAL": ('PRINT VAL("42")', "VAL(text) kaldirildi"),
    "VALINT": ('PRINT VALINT("42")', "VALINT kaldirildi; VALI32 kullanin"),
}
for fn, rejection in PARSE_RETIRED.items():
    REJECTIONS["removed_" + fn] = rejection
SYNTAX["VAL(OF T,...)"] = ("val", "val_bad_type", "val_missing_comma")
REJECTIONS["val_bad_type"] = ('PRINT VAL(OF STRING, "42")', "VAL(OF T, text): T must be")
REJECTIONS["val_missing_comma"] = ('PRINT VAL(OF I32 "42")', "expected after the type")
for suffix in ("I8", "I16", "I32", "I64", "U8", "U16", "U32", "U64", "F32", "F64"):
    for variant in (("",) if suffix.startswith("F") else ("", "N")):
        fn = "VAL" + suffix + variant
        missing, extra = "missing_" + fn, "extra_" + fn
        SYNTAX[fn] = ("valn" if variant else "val", missing, extra, "numeric_" + fn)
        message = fn + ": expected (text"
        REJECTIONS[missing] = (f"PRINT {fn}()", message)
        REJECTIONS[extra] = (f'PRINT {fn}("42",1,2,3,4)', message)
        REJECTIONS["numeric_" + fn] = (f"PRINT {fn}(123)", "UXB_PARSE_TEXT_REQUIRED")
REJECTIONS["val_numeric_var"] = ("DIM v AS I32 = 123\nPRINT VAL(OF I32, v)", "UXB_PARSE_TEXT_REQUIRED")
REJECTIONS["val_boolean"] = ("PRINT VALI16(TRUE)", "UXB_PARSE_TEXT_REQUIRED")
SYNTAX["VAL(OF T,...)"] += ("val_numeric_var",)
SYNTAX["VALI16"] += ("val_boolean",)
