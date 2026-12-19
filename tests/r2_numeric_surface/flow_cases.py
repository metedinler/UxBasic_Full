"""Invalid source, expected diagnostic and corresponding R2 surface rows."""
import oop_cases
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

# Declarations, routine parameters and control flow.
SYNTAX["ENUM"] = ("named", "invalid_enum")
REJECTIONS["invalid_enum"] = ('ENUM Renk\nKirmizi', "missing END ENUM")
SYNTAX["CONST"] = ("named", "invalid_const")
REJECTIONS["invalid_const"] = ('CONST K =', "CONST: value expression expected")
SYNTAX["."] = ("named", "invalid_dot")
REJECTIONS["invalid_dot"] = ('ENUM Renk\nKirmizi\nEND ENUM\nPRINT Renk.', "member name expected after .")
SYNTAX["FUNCTION"] = ("routines", "invalid_func")
REJECTIONS["invalid_func"] = ('FUNCTION Foo() AS I32\nRETURN 1', "missing END FUNCTION")
SYNTAX["BYVAL"] = ("routines", "invalid_byval")
REJECTIONS["invalid_byval"] = ('FUNCTION Foo(BYVAL AS I32) AS I32\nRETURN 1\nEND FUNCTION', "parameter identifier expected")
SYNTAX["BYREF"] = ("routines", "invalid_byref")
REJECTIONS["invalid_byref"] = ('SUB Foo(BYREF n AS I32)\nn = 1\nEND SUB\nCALL Foo(1)', "UXB_BYREF_VARIABLE_REQUIRED")
SYNTAX["RETURN"] = ("routines", "invalid_ret")
REJECTIONS["invalid_ret"] = ('RETURN 42', "RETURN outside any SUB")
SYNTAX["SUB"] = ("routines", "invalid_sub")
REJECTIONS["invalid_sub"] = ('SUB Foo()\nPRINT 1', "missing END SUB")
SYNTAX["MAIN"] = ("routines", "invalid_main")
REJECTIONS["invalid_main"] = ('MAIN\nPRINT 1', "missing END MAIN")
SYNTAX["CALL"] = ("routines", "invalid_call")
REJECTIONS["invalid_call"] = ('CALL', "CALL: callee name expected")
SYNTAX["NAMESPACE"] = ("space", "invalid_namespace")
REJECTIONS["invalid_namespace"] = ('NAMESPACE Sizes\nCONST K = 1', "missing END NAMESPACE")
SYNTAX["ELSE"] = ("branches", "invalid_else")
REJECTIONS["invalid_else"] = ('ELSE\nPRINT 1', "UXB_ORPHAN_ELSE")
SYNTAX["ELSEIF"] = ("branches", "invalid_elseif")
REJECTIONS["invalid_elseif"] = ('IF 0 THEN\nPRINT 1\nELSEIF 1\nPRINT 2\nEND IF', "missing THEN in ELSEIF")
SYNTAX["SELECT"] = ("branches", "invalid_sel")
REJECTIONS["invalid_sel"] = ('SELECT CASE 2\nCASE 1\nPRINT 2', "missing END SELECT")
SYNTAX["CASE"] = ("branches", "invalid_case")
REJECTIONS["invalid_case"] = ('SELECT CASE 2\nCASE\nPRINT 2\nEND SELECT', "expression expected near EOL")
REJECTIONS["grapheme_type"] = ('PRINT LEN(GRAPHEME, 42)', "UXB_LEN_TEXT_REQUIRED")
REJECTIONS["grapheme_missing"] = ('PRINT LEN(GRAPHEME,)', "expression expected near OP")
REJECTIONS["grapheme_extra"] = ('PRINT LEN(GRAPHEME,"a","b")', "LEN expects 1 to 2")
for name in "I8N I16N I32N I64N U8N U16N U32N U64N".split():
    key = "invalid_" + name
    SYNTAX[name] = ("tipn", key)
    REJECTIONS[key] = (f'DIM bad AS {name} = "abc"', f"bu deger {name} tipine donusturulemez")

# Public collection names share one fixed argument count across all engines.
COLLECTION_RETIRED = {}
for kind, operations in {
    "LIST": {"NEW": 0, "ADD": 2, "GET": 2, "SET": 3, "REMOVE": 2, "LEN": 1, "CLEAR": 1},
    "DICT": {"NEW": 0, "SET": 3, "GET": 2, "HAS": 2, "LEN": 1, "CLEAR": 1},
    "SET": {"NEW": 0, "ADD": 2, "HAS": 2, "REMOVE": 2, "LEN": 1, "CLEAR": 1},
}.items():
    program = kind.lower()
    SYNTAX[kind] = (program, "wrong_type_" + kind)
    REJECTIONS["wrong_type_" + kind] = (f"DIM bad AS {kind} = 123", f"cannot convert TYPE_I32 to {kind}")
    old = kind + "_NEW"
    COLLECTION_RETIRED[old] = (f"DIM bad AS {kind} = {old}()", f"{old} kaldirildi; {kind}NEW kullanin")
    REJECTIONS["removed_" + old] = COLLECTION_RETIRED[old]
    for operation, arity in operations.items():
        fn = kind + operation
        failures = []
        for number in ([0, arity + 1] if arity else [1]):
            key = f"arity_{fn}_{number}"
            args = ", ".join(["1"] * number)
            source = f"PRINT {fn}({args})" if arity else f"DIM bad AS {kind} = {fn}({args})"
            REJECTIONS[key] = (source, f"UXB_COLLECTION_ARGUMENT_COUNT: {fn} expects {arity} argument(s)")
            failures.append(key)
        SYNTAX[fn] = (program, *failures)

for name, stem, key, code, diagnostic in (
    ("GOTO", "labels", "goto", "GOTO", "GOTO: label expected"),
    ("GOSUB", "labels", "gosub", "GOSUB", "GOSUB: label expected"),
    ("INC", "steps", "inc", "INC", "INC: identifier expected"),
    ("DEC", "steps", "dec", "DEC", "DEC: identifier expected"),
    ("++", "steps", "post_inc", "DIM n AS I32\nn++ 5", "UXB_POSTFIX_TRAILING: unexpected token after ++"),
    ("--", "steps", "post_dec", "DIM n AS I32\nn-- 5", "UXB_POSTFIX_TRAILING: unexpected token after --"),
    ("/=", "steps", "divide_assign", "DIM n AS I32\nn /=", "expression expected near EOL"),
    ("CONTINUE", "conditional", "continue_for", "CONTINUE FOR", "CONTINUE used outside matching loop"),
    ("EXIT", "conditional", "exit_for", "EXIT FOR", "EXIT used outside matching loop"),
    ("PRINT", "inline", "print_expr", "PRINT (", "expression expected near EOL"),
    (":", "inline", "colon", "PRINT 1 : DIM AS I32", "DIM: 'as' is a reserved"),
    ("LIST OF T", "typed_list", "list_type", "DIM x AS LIST OF", "type expected near EOL"),
    ("SET OF T", "typed_set", "set_type", "DIM x AS SET OF", "type expected near EOL"),
    ("DICT OF K,V", "typed_dict", "dict_type", "DIM x AS DICT OF STRING,", "type expected near EOL"),
):
    SYNTAX[name] = (stem, key)
    REJECTIONS[key] = (code, diagnostic)
for word in ("EXIT", "CONTINUE"):
    key = "mismatched_" + word
    SYNTAX[word] += (key,)
    REJECTIONS[key] = (f"DO\n{word} WHILE\nLOOP UNTIL 1", f"{word} used outside matching loop")

# S-805. Both CATCH spellings must expose the error fields.
SYNTAX["TRY"] = ("catch_full", "try_no_handler")
SYNTAX["CATCH"] = ("catch_full", "catch_short", "catch_fields", "catch_filters", "catch_nested", "catch_scalar", "catch_invalid", "catch_write")
SYNTAX["FINALLY"] = ("catch_range", "finally_incomplete")
SYNTAX["THROW"] = ("catch_short", "throw_empty")
REJECTIONS["try_no_handler"] = ("TRY\nPRINT 1\nEND TRY", "TRY: CATCH or FINALLY is required")
REJECTIONS["catch_invalid"] = ("TRY\nTHROW 1\nCATCH e AS I32\nPRINT 1\nEND TRY", "CATCH AS: only ERROR is supported")
REJECTIONS["catch_write"] = ("TRY\nTHROW 1\nCATCH e\ne.Code = 2\nEND TRY", "ERROR alanlari salt okunurdur")
REJECTIONS["finally_incomplete"] = ("TRY\nPRINT 1\nFINALLY\nPRINT 2", "missing END TRY")
REJECTIONS["throw_empty"] = ("THROW", "THROW: expression expected")

for name, program, bad, diagnostic in (
    ("TYPE", "records", "TYPE Coord\nx AS I32", "missing END TYPE"),
    ("STRUCT", "layout", "STRUCT Point ABI C\nx AS I32", "missing END STRUCT"),
    ("UNION", "layout", "UNION Bits ABI C\nx AS I32", "missing END UNION"),
    ("ABI", "layout", "STRUCT Point ABI ZZZ\nx AS I32\nEND STRUCT", "STRUCT: ABI must be C or UX"),
    ("ALIGN", "layout", "STRUCT Point ABI C ALIGN 3\nx AS I32\nEND STRUCT", "STRUCT: ALIGN must be"),
    ("PACK", "layout", "STRUCT Point ABI C PACK 3\nx AS I32\nEND STRUCT", "STRUCT: PACK must be"),
    ("SIZEOF", "layout", "PRINT SIZEOF()", "SIZEOF expects exactly 1"),
    ("OFFSETOF", "layout", 'TYPE Point\nx AS I32\nEND TYPE\nPRINT OFFSETOF(Point, "z")', "OFFSETOF unknown field: Z"),
    ("ASSERT", "assertions", "ASSERT", "ASSERT: condition expression expected"),
    ("ROL", "rotations", "PRINT 1 ROL", "expression expected near EOL"),
    ("ROR", "rotations", "PRINT 1 ROR", "expression expected near EOL"),
    ("OPTION", "optional", "DIM opt AS OPTION OF I32 = 1", "cannot convert TYPE_I32 to TYPE_OPTION"),
    ("OPTION OF T", "optional", "DIM opt AS OPTION OF NO_SUCH_TYPE", "unknown type: NO_SUCH_TYPE"),
    ("RESULT", "optional", "DIM outcome AS RESULT OF I32, STRING = 42", "cannot convert TYPE_I32 to TYPE_RESULT"),
    ("RESULT OF T,E", "optional", "DIM outcome AS RESULT OF I32", "RESULT OF T,E icin virgul"),
    ("NONE", "optional", "DIM n AS I32 = NONE", "UXB_NULL_TYPE"),
    ("REQUIRES", "contracts", "REQUIRES 1", "UXB_CONTRACT_CLAUSE_POSITION: REQUIRES"),
    ("ENSURES", "contracts", "ENSURES 1", "UXB_CONTRACT_CLAUSE_POSITION: ENSURES"),
    ("OLD", "contracts", "PRINT OLD(42)", "UXB_UNDEFINED_ROUTINE: 'OLD'"),
    ("F80", "f80", 'DIM x AS F80 = "bad"', "cannot convert TYPE_STRING to TYPE_F80"),
    ("F128", "f128", 'DIM x AS F128 = "bad"', "cannot convert TYPE_STRING to TYPE_F128"),
    ("BIGI", "bigi", 'DIM x AS BIGI = "bad"', "cannot convert TYPE_STRING to TYPE_BIGINT"),
    ("BIGINIT", "bigi", "PRINT BIGINIT()", "BIGINIT expects 2 to 3 argument(s)"),
):
    key = "invalid_" + name.replace(" ", "_").replace(",", "_")
    SYNTAX[name] = (program, key)
    REJECTIONS[key] = (bad, diagnostic)

SYNTAX["BIGI"] += ("bigi_ops", "bigi_boundary", "bigi_zero")
SYNTAX["BIGINIT"] += ("bigi_ops", "bigi_initializer", "big_extra", "big_decimal", "big_old_kind")
REJECTIONS["big_extra"] = ('PRINT BIGINIT(BIGI, "1", 2, 3)', "BIGINIT expects 2 to 3 argument(s)")
REJECTIONS["big_decimal"] = ('DIM x AS BIGI\nx = BIGINIT(BIGI, "3.14")', "decimal string not allowed")
REJECTIONS["big_old_kind"] = ('PRINT BIGINIT("BIGINT", "42")', "BIGINT kaldirildi; BIGI kullanin (S-808)")
OTHER_RETIRED = {
    "BIGINT": ("DIM n AS BigInt", "BIGINT kaldirildi; BIGI kullanin (S-808)"),
    "NULL": ("PRINT NULL", "NULL kaldirildi; yokluk adi NONE"),
    "THREAT": ("THREAT t", "forbidden keyword form: THREAT"),
    "SIHIRLIMETOT": ("SIHIRLIMETOT f()", "forbidden keyword form: SIHIRLIMETOT"),
}
for name, rejection in OTHER_RETIRED.items():
    REJECTIONS["removed_" + name] = rejection

SYNTAX["["] = ("brackets", "literal_nested", "list_unclosed")
SYNTAX["]"] = ("brackets", "literal_nested", "list_extra_close")
SYNTAX["DICT"] += ("literal_dict",)
SYNTAX["SET"] += ("literal_set",)
SYNTAX["RATIONAL"] = ("rational", "rational_sign", "rational_type", "rational_empty")
REJECTIONS["list_unclosed"] = ("PRINT [1, 2", "missing ] in LIST literal")
REJECTIONS["list_extra_close"] = ("PRINT [1, 2]]", "statement parse failed near OP(']')")
REJECTIONS["rational_type"] = ('DIM r AS RATIONAL = "bad"', "assignment cannot convert TYPE_STRING to RATIONAL")
REJECTIONS["rational_empty"] = ("PRINT RATIONAL()", "RATIONAL expects one or two numeric arguments")

SYNTAX["RND"] = ("rng_sequence", "rng_reseed", "rnd_bare", "rnd_extra", "rnd_text")
SYNTAX["RANDOMIZE"] = ("randomize", "rng_sequence", "randomize_extra")
SYNTAX["TIMER"] = ("timer", "timer_bare", "timer_unit")
REJECTIONS["rnd_bare"] = ("PRINT RND", "UXB_CALL_PAREN_REQUIRED: use RND()")
REJECTIONS["timer_bare"] = ("PRINT TIMER", "UXB_CALL_PAREN_REQUIRED: use TIMER()")
REJECTIONS["timer_unit"] = ("PRINT TIMER(1)", "TIMER(unit) expects string unit")
REJECTIONS["rnd_extra"] = ("PRINT RND(1,2)", "RND expects 0 to 1 argument(s)")
REJECTIONS["rnd_text"] = ('PRINT RND("x")', "RND takes a number, not text")
REJECTIONS["randomize_extra"] = ("RANDOMIZE 1,2", "RANDOMIZE: unexpected trailing tokens")
SYNTAX["REF"] = ("ref_refs", "ref_local", "ref_scalar")
SYNTAX["REF TO T"] = ("ref_narrow", "ref_copy", "ref_type", "ref_mismatch")
SYNTAX["REF(a)"] = ("ref_refs", "ref_copy", "ref_missing", "ref_scalar")
REJECTIONS["ref_scalar"] = ("DIM r AS REF TO I32 = REF(42)", "REF expects an array identifier")
REJECTIONS["ref_type"] = ("DIM r AS REF TO", "type expected near EOL")
REJECTIONS["ref_missing"] = ("DIM r AS REF TO I32 = REF()", "REF expects an array operand")
REJECTIONS["ref_mismatch"] = ("DIM a(1 TO 3) AS I32\nDIM r AS REF TO I16 = REF(a)\nPRINT r(2)",
                              "assignment requires explicit cast REF TO I32 to REF TO I16")
SYNTAX["RANDOMIZE"] += ("rng_high",)
for directive in "DEFBYT DEFDBL DEFEXT DEFINT DEFLNG DEFSNG DEFSTR".split():
    key = "bad_" + directive
    SYNTAX[directive] = ("def_defaults", key)
    REJECTIONS[key] = (directive + " 9", directive + ": invalid range expression")
SYNTAX["DEFINT"] += ("def_original",)
SYNTAX["DEFDBL"] += ("def_ranges", "def_override")
SYNTAX["DEFSTR"] += ("def_override",)

HELPERS = {f"_UXB_VAL{k}_VALUE": 2 for k in
           "I8 I16 I32 I64 U8 U16 U32 U64 F32 F64".split()}
HELPERS["_UXB_VAL_STATUS"] = 3
for helper in HELPERS:
    SYNTAX[helper] = ("val", "private" + helper)

for command, code, error in (
    ("CLS", "CLS 1", "CLS: unexpected arguments"),
    ("COLOR", "COLOR 4", "COLOR: missing comma"),
    ("LOCATE", "LOCATE 2", "LOCATE: missing comma"),
    ("POS", "PRINT POS(1)", "POS expects exactly 0 argument(s)"),
    ("CSRLIN", "PRINT CSRLIN(1)", "CSRLIN expects exactly 0 argument(s)"),
):
    key = "bad_" + command
    REJECTIONS[key] = (code, error)
    SYNTAX[command] = ("cursor", key)
    if command != "COLOR":
        SYNTAX[command] += ("unicode_cursor",)

for command, code, error, examples in (
    ("OPEN", 'OPEN "x" FOR OUTPUT AS', "OPEN: file handle expected", ("channel", "binary_seek", "random_records")),
    ("CLOSE", "CLOSE #", "CLOSE: file handle expected", ("channel", "binary_seek", "random_records")),
    ("INPUT", "INPUT #1,", "INPUT#: target expression expected", ("channel",)),
    ("PUT", "PUT #1,", "PUT: expression expected after comma", ("binary_seek", "random_records")),
    ("GET", "GET #1,", "GET: expression expected after comma", ("binary_seek", "random_records")),
    ("SEEK", "SEEK #1,", "SEEK: position expression expected", ("binary_seek",)),
    ("EOF", "PRINT EOF()", "EOF expects exactly 1 argument", ("binary_seek",)),
    ("LOF", "PRINT LOF()", "LOF expects exactly 1 argument", ("binary_seek", "random_records")),
):
    key = "bad_file_" + command
    REJECTIONS[key] = (code, error)
    SYNTAX[command] = (*examples, key)

# ONE/ZERO are BASIC boolean aliases. CINT(TRUE) is -1.
SYNTAX["ONE"] = ("aliases", "choice_expr", "reserved_one")
SYNTAX["ZERO"] = ("aliases", "choice_expr", "reserved_zero")
REJECTIONS["reserved_one"] = ("DIM ONE AS I32", "DIM: 'one' is a reserved uXBasic keyword")
REJECTIONS["reserved_zero"] = ("DIM ZERO AS I32", "DIM: 'zero' is a reserved uXBasic keyword")
SYNTAX["?"] = ("choice_expr", "missing_choice_colon")
REJECTIONS["missing_choice_colon"] = ("PRINT 1 ? 5", "missing : in ternary expression")
SYNTAX["|>"] = ("pipe_expr", "pipe_order", "missing_pipe_target", "invalid_pipe_target", "pipe_sqr_extra")
REJECTIONS["missing_pipe_target"] = ("PRINT 1 |>", "expression expected near EOL")
REJECTIONS["invalid_pipe_target"] = ("PRINT 1 |> 2", "|> target must be identifier")
REJECTIONS["pipe_sqr_extra"] = ("PRINT 16 |> SQR(2)", "SQR expects exactly 1 argument")
CHECK_PROGRAMS = ("p5_tasma", "p5_dar", "p5_genis", "p5_bolme")
SYNTAX["CHECK"] = (*CHECK_PROGRAMS, "missing_end_check")
SYNTAX["END CHECK"] = (*CHECK_PROGRAMS, "missing_end_check", "stray_end_check")
REJECTIONS["missing_end_check"] = ("CHECK\nPRINT 1", "missing END CHECK")
REJECTIONS["stray_end_check"] = ("END CHECK", "END: unexpected arguments")
SYNTAX["WSTRING"] = ("wstring_each", "wstring_assign", "wstring_astral", "invalid_wstring")

SYNTAX.update(oop_cases.CASES)
REJECTIONS.update(oop_cases.ERRORS)

HEADER_SUFFIXES = ("uxbh", "uxh", "bi", "inc")
for suffix in HEADER_SUFFIXES:
    SYNTAX["." + suffix.upper()] = ("plain_" + suffix, "raw_" + suffix, "reject_entry_" + suffix)
SYNTAX["INCLUDE"] = ("plain_uxb", "plain_bas", "plain_uxbh", "plain_upper_uxbh",
                     "plain_uxh", "plain_bi", "plain_inc", "reject_include_plain_txt")

# Each job executes an actual source via a response file and emits four artifacts.
SYNTAX[".BAS"] = ("sample_bas", "plain_bas", "reject_bad.bas")
SYNTAX[".UXB"] = ("sample_uxb", "plain_uxb", "reject_bad.uxb")
for extension, rejected in (
    (".UXCLI", "missing.uxcli"), (".JSON", "tokens.json"), (".TXT", "pre.txt"),
    (".AST.JSON", "sample.ast.json"), (".MIR.JSON", "sample.mir.json"),
):
    SYNTAX[extension] = ("sample_bas", "sample_uxb", "reject_" + rejected)

# Last aligned address, multi-element fill/copy, little endian byte and reset.
for suffix in ("B", "W", "D", "Q", ""):
    sample = "virtual_" + (suffix.lower() or "plain")
    for operation in (("PEEK", "POKE", "MEMFILL", "MEMCOPY") if suffix else ("PEEK", "POKE")):
        name = operation + suffix
        reject = "invalid_" + name
        SYNTAX[name] = (sample, reject)
        if operation == "PEEK":
            REJECTIONS[reject] = (f"PRINT {name}(VIRTUAL, )", "expression expected")
        else:
            REJECTIONS[reject] = (f"{name} VIRTUAL, 64", f"{name}: missing comma")
SYNTAX["PEEKS"] = ("virtual_string", "virtual_saved", "invalid_PEEKS", "reject_peeks_number")
SYNTAX["POKES"] = ("virtual_string", "invalid_POKES")
REJECTIONS["invalid_PEEKS"] = ("PRINT PEEKS(VIRTUAL, )", "expression expected")
REJECTIONS["invalid_POKES"] = ("POKES VIRTUAL, 64", "POKES: expects address,text[,length]")

REJECTIONS["reject_peeks_number"] = ("DIM k AS I32\nk = PEEKS(120, 3)",
                                     "assignment cannot convert TYPE_STRING to TYPE_I32")
for operation in ("MEMCOPY", "MEMFILL"):
    reject = "invalid_" + operation
    SYNTAX[operation] = ("virtual_block", "block_names", reject)
    REJECTIONS[reject] = (f"{operation} VIRTUAL, 64", f"{operation}: missing comma")

PRESENCE_PROGRAMS = ("p6_none", "p6_isany", "p6_isany_tipn", "p6_istype_alias",
                     "p6_istype_chain", "p6_istype_sinif")
SYNTAX["IS"] = ("case_is", "p6_none", "p6_isany_tipn", "case_is_invalid", "is_dot_missing")
SYNTAX["ISANY"] = ("p6_isany", "p6_isany_tipn", "isany_missing")
REJECTIONS.update({
    "case_is_invalid": ("SELECT CASE 1\nCASE IS 3\nPRINT 1\nEND SELECT",
                        "CASE IS: relational operator expected"),
    "is_dot_missing": ("PRINT IS.I32()", "semantic: IS.I32 tek arguman alir"),
    "isany_missing": ("PRINT ISANY()", "semantic: ISANY tek arguman alir"),
    "ptr_bad_source": ('DIM p AS PTR = "bad"', "assignment cannot convert TYPE_STRING to TYPE_PTR"),
})
SYNTAX["PTR"] = ("rawdist", "p6_none", "ptr_bad_source")
SYNTAX["OBJECT"] = ("object", "p6_istype_alias", "p6_istype_chain", "p6_istype_sinif", "obj_bad_source")
REJECTIONS["obj_bad_source"] = ("DIM x AS OBJECT = 5", "assignment requires explicit cast TYPE_I32 to TYPE_OBJECT")

POINTER_PROGRAMS = ("typed_native", "ptr_byte", "ptr_i16", "ptr_i32", "ptr_i64", "ptr_f80", "ptr_record", "ptr_eval")
SYNTAX["PTR TO T"] = ("ptr_i32", "ptr_byte", "ptr_i16", "ptr_i64", "ptr_f80", "ptr_record",
                      "ptr_eval", "ptr_add_pair", "ptr_float_offset", "ptr_bad_typed_source")
SYNTAX["PTR"] += ("ptr_add_raw_pair",)
REJECTIONS.update({
    "ptr_add_pair": ("DIM p AS PTR TO I32 = NONE\nPRINT p + p",
                     "typed pointer arithmetic requires an integer element offset"),
    "ptr_float_offset": ("DIM p AS PTR TO I32 = NONE\nPRINT p + 1.5",
                         "typed pointer arithmetic requires an integer element offset"),
    "ptr_add_raw_pair": ("DIM p AS PTR = NONE\nPRINT p + p", "cannot add two pointers"),
    "ptr_bad_typed_source": ('DIM p AS PTR TO I32 = "bad"',
                             "assignment cannot convert TYPE_STRING to PTR TO I32"),
})

SYNTAX["DECLARE"] = ("declare_fonksiyon_ileri", "declare_ileri_cagri", "declare_karsilikli_ozyineleme",
                     "declare_ad_alani", "neg_declare_arite_uyusmazligi", "neg_declare_imza_uyusmazligi")

HANDLE_NEGATIVES = {
    "add": "PRINT g + 1", "right": "PRINT 5 - g", "negate": "PRINT -g",
    "multiply": "PRINT g * 2", "divide": "PRINT g / 2", "mod": "PRINT g MOD 2",
    "assign": "g += 1", "increment": "INC g", "decrement": "DEC g",
}
for key, statement in HANDLE_NEGATIVES.items():
    REJECTIONS["handle_" + key] = ("DIM g AS FILE_HANDLE\ng = 5\n" + statement,
                                  "UXB_FILE_HANDLE_ARITHMETIC")
REJECTIONS["handle_index"] = ('DIM h(3) AS FILE_HANDLE\nOPEN "bad.txt" FOR OUTPUT AS h(2)',
                              "UXB_FILE_HANDLE_TARGET")
SYNTAX["FILE_HANDLE"] = ("fh_okuma_geri", "fh_tasarim_ornegi", "fh_tip_adi_her_motor",
                         "fh_freefile_siralama", "handle_index",
                         *("handle_" + key for key in HANDLE_NEGATIVES))

# B-018. A SUB is callable as a statement but cannot supply a value.
for key, statement in {
    "numeric": "PRINT Notify() + 1",
    "condition": "IF Notify() THEN PRINT 1",
    "output": "PRINT Notify()",
    "argument": "PRINT ABS(Notify())",
    "assignment": "DIM n AS I32\nn = Notify()",
}.items():
    REJECTIONS["void_" + key] = ("SUB Notify()\nPRINT 7\nEND SUB\n" + statement,
                                  "UXB_VOID_VALUE")
REJECTIONS["void_type"] = ("DIM n AS VOID", "unknown type: VOID")
SYNTAX["VOID"] = ("void_call", "routines", "void_numeric", "void_condition",
                  "void_output", "void_argument", "void_assignment", "void_type")

for form, expression in (("at_literal", "@4"), ("at_nested", "@@x"),
                         ("varptr_text", 'VARPTR("x")'), ("varptr_sum", "VARPTR(1 + 2)")):
    REJECTIONS[form] = ("DIM x AS I32\nDIM p AS PTR\np = " + expression,
                        "VARPTR expects an identifier or an array element argument")
SYNTAX["@"] = ("address_scalar", "address_identity", "address_element", "address_direct", "address_rebind", "address_unsigned",
               "at_literal", "at_nested")
SYNTAX["VARPTR"] = ("address_direct", "address_identity", "address_rebind", "address_unsigned", "varptr_text", "varptr_sum")

REJECTIONS["sadd_bad_variable"] = ("DIM n AS I32\nDIM p AS PTR\np = SADD(n)",
                                   "SADD requires a STRING argument")
REJECTIONS["sadd_bad_literal"] = ("DIM p AS PTR\np = SADD(5)",
                                  "SADD expects a string literal or identifier argument")
SYNTAX["SADD"] = ("sadd_variable", "sadd_literal", "sadd_empty", "sadd_length_scan",
                  "sadd_dword", "sadd_utf8", "sadd_alias", "sadd_bad_variable", "sadd_bad_literal")

# Require execution and rejection evidence separately for each event surface.
SYNTAX["EVENT"] = ("event_nested", "event_payload", "event_pair", "event_off",
                   "neg_unknown_event", "neg_extra_event", "ambiguous_event")
SYNTAX["SLOT"] = ("slot_edges", "slot_radix", "slot_independent", "slot_independent_replace",
                  "slot_replace", "slot_replace_off", "slot_replace_same", "slot_radix_replace",
                  "fractional_id", "stale_alias", "stale_target")
SYNTAX["TRIGGER"] = ("slot_direct", "slot_alias", "event_nested", "slot_do", "slot_case",
                     "slot_else", "slot_if", "slot_loop", "fractional_trigger", "neg_extra_event",
                     "neg_unknown_event", "ambiguous_event")
SYNTAX["ON"] = ("slot_toggle", "slot_toggle_alias", "slot_toggle_rebind", "slot_radix_toggle",
                "missing_on", "neg_wrong_on")
SYNTAX["OFF"] = ("event_off", "slot_disabled", "slot_toggle", "slot_toggle_alias", "slot_radix_toggle",
                 "range_off", "neg_wrong_off", "ambiguous_event_control")

# Include the module-storage cases alongside virtual memory for each width.
for suffix, lanes in (("B", ("i8", "u8")), ("W", ("i16", "u16")),
                      ("D", ("i32", "u32", "f32")), ("Q", ("i64", "u64", "f64"))):
    for operation in ("PEEK", "POKE"):
        SYNTAX[operation + suffix] += tuple("address_lane_" + lane for lane in lanes)
for suffix, lane in (("B", "u8"), ("W", "i16"), ("D", "i32")):
    for operation in ("MEMCOPY", "MEMFILL"):
        SYNTAX[operation + suffix] += ("address_copy_" + lane,)

REJECTIONS.update({
    "strptr_nontext": ("DIM n AS I32\nPRINT STRPTR(n)", "STRPTR requires a STRING argument"),
    "strptr_numeric": ("PRINT STRPTR(42)", "STRPTR expects a string literal or identifier argument"),
    "strptr_temp": ('PRINT STRPTR("a" + "b")', "STRPTR expects a string literal or identifier argument"),
    "strptr_empty": ("PRINT STRPTR()", "STRPTR expects exactly 1 argument"),
    "strptr_extra": ('PRINT STRPTR("a", "b")', "STRPTR expects exactly 1 argument"),
    "strptr_implicit": ('DIM p AS PTR\np = STRPTR("x")',
                        "assignment requires explicit cast TYPE_STRPTR to TYPE_PTR"),
})
SYNTAX["STRPTR"] = ("strptr", "strptr_nontext", "strptr_numeric", "strptr_temp",
                    "strptr_empty", "strptr_extra", "strptr_implicit")

REJECTIONS.update({
    "castptr_number": ("PRINT CASTPTR(1, 0)", "CASTPTR requires a type name as its first argument"),
    "castptr_unknown": ("PRINT CASTPTR(Ghost, 0)", "unknown symbol: ghost"),
    "castptr_missing": ("PRINT CASTPTR(I32)", "CASTPTR expects exactly 2 argument(s)"),
    "castptr_extra": ("PRINT CASTPTR(I32, 0, 1)", "CASTPTR expects exactly 2 argument(s)"),
    "castptr_float": ("PRINT CASTPTR(I32, 1.5)", "CASTPTR requires a pointer or integer address"),
    "castptr_text": ('PRINT CASTPTR(I32, "x")', "CASTPTR requires a pointer or integer address"),
    "castptr_variable": ("DIM n AS I32\nPRINT CASTPTR(n, 0)", "CASTPTR requires a concrete type"),
})
SYNTAX["CASTPTR"] = ("castptr", "castptr_number", "castptr_unknown", "castptr_missing",
                     "castptr_extra", "castptr_float", "castptr_text", "castptr_variable")

REJECTIONS.update({
    "stringsize_zero": ("SETSTRINGSIZE 0", "SETSTRINGSIZE: size must be positive"),
    "stringsize_text": ('SETSTRINGSIZE "x"', "SETSTRINGSIZE: size expression must be numeric"),
    "stringsize_missing": ("SETSTRINGSIZE", "SETSTRINGSIZE: size expression expected"),
    "stringsize_variable": ("DIM t AS STRING\nSETSTRINGSIZE t", "assignment cannot convert TYPE_STRING to TYPE_I32"),
})
SYNTAX["SETSTRINGSIZE"] = ("sizeonce", "sizeroutine", "sizetry", "stringsize_zero",
                           "stringsize_text", "stringsize_missing", "stringsize_variable")

REJECTIONS.update({
    "offset_literal": ("SETNEWOFFSET 1, 5", "SETNEWOFFSET: first child must be IDENT"),
    "offset_text": ('DIM x AS I32\nSETNEWOFFSET x, "a"', "SETNEWOFFSET: second child cannot be STRING"),
    "offset_missing": ("DIM x AS I32\nSETNEWOFFSET x,", "SETNEWOFFSET: new address expected"),
    "offset_float": ("DIM x AS I32\nSETNEWOFFSET x, 1.5", "assignment requires explicit cast TYPE_F64 to TYPE_I32"),
})
SYNTAX["SETNEWOFFSET"] = ("offset", "offset_memory", "offset_auto", "offset_chain", "offset_branch",
                          "offset_routine", "offset_recursive", "offset_local_memory",
                          "offset_literal", "offset_text", "offset_missing", "offset_float")

REJECTIONS.update({
    "break_outside": ("BREAK", "BREAK used outside matching loop"),
    "break_value": ("DO\nBREAK VALUE 3\nLOOP UNTIL 1", "BREAK: expected statement end"),
    "break_qualified": ("FOR i = 1 TO 2\nBREAK FOR\nNEXT", "BREAK: expected statement end"),
})
SYNTAX["BREAK"] = ("break_loop", "break_nested", "break_else", "break_inner", "break_each",
                    "break_outside", "break_value", "break_qualified")

REJECTIONS.update({
    "value_no_else": ("DIM n AS I32\nn = WHILE 0\nBREAK VALUE 2\nWEND", "value loop requires ELSE VALUE"),
    "value_no_result": ("DIM n AS I32\nn = WHILE 1\nBREAK\nELSE\nVALUE 0\nWEND", "value loop requires VALUE"),
    "value_exit": ("DIM n AS I32\nn = WHILE 1\nEXIT WHILE\nELSE\nVALUE 0\nWEND", "value loop requires BREAK VALUE"),
    "value_empty": ("DIM n AS I32\nn = WHILE 0\nELSE\nVALUE\nWEND", "value loop requires a result expression"),
    "value_nontext": ('DIM n AS I32\nn = WHILE 0\nELSE\nVALUE "text"\nWEND', "assignment cannot convert TYPE_STRING to TYPE_I32"),
})
SYNTAX["BREAK VALUE"] = ("value_while", "value_each", "value_inner", "value_no_else",
                         "value_no_result", "value_exit", "break_value", "value_empty", "value_nontext")
SYNTAX["VALUE"] = ("value_paths", "value_nested", "value_empty", "value_nontext")

REJECTIONS.update({
    "pipe_fallthrough": ("DIM n AS I32\nn = PIPE 7\nIF INPUT = 0 THEN VALUE 1\nEND PIPE",
                         "UXB_VALUE_PATH_MISSING: PIPE requires a result on every normal path"),
    "pipe_no_value": ("DIM n AS I32\nn = PIPE 1\nVALUE\nEND PIPE", "PIPE VALUE requires an expression"),
    "pipe_unclosed": ("DIM n AS I32\nn = PIPE 1\nVALUE INPUT", "anonymous PIPE requires END PIPE"),
    "pipe_type": ('DIM n AS I32\nn = PIPE "abc"\nVALUE INPUT\nEND PIPE', "assignment cannot convert TYPE_STRING to TYPE_I32"),
})
SYNTAX["PIPE"] = ("pipe_block", "pipe_once", "pipe_text", "pipe_nested", "pipe_outer_return",
                  "pipe_loop", "pipe_finally", "pipe_multiloop",
                  "pipe_fallthrough", "pipe_no_value", "pipe_unclosed", "pipe_type")

REJECTIONS.update({
    "match_missing": ("MATCH 1\nCASE 1 THEN PRINT 2\nEND MATCH", "MATCH requires ELSE for an open domain"),
    "match_guard_number": ("MATCH 1\nCASE 1 WHEN 2 THEN PRINT 3\nELSE PRINT 4\nEND MATCH", "MATCH WHEN requires BOOLEAN"),
    "match_empty": ("MATCH 1\nELSE PRINT 3\nEND MATCH", "MATCH requires a CASE before ELSE"),
    "match_unclosed": ("MATCH 1\nCASE 1 THEN PRINT 2\nELSE PRINT 4", "missing END MATCH"),
    "match_unreachable": ("MATCH 1\nCASE 1 THEN PRINT 2\nELSE PRINT 4\nCASE 5 THEN PRINT 3\nEND MATCH", "MATCH ELSE must be last"),
})
SYNTAX["MATCH"] = ("match_once", "match_text", "match_guard", "match_missing", "match_guard_number",
                   "match_empty", "match_unclosed", "match_unreachable")

for modifier in ("READONLY", "IMMUTABLE"):
    key = "write_" + modifier.lower()
    REJECTIONS[key] = (
        f"CLASS Counter\nPUBLIC\n{modifier} amount AS I32\nEND CLASS\n"
        "DIM a AS Counter = NEW Counter()\na.amount = 11",
        "semantic-step3: MIR: readonly/immutable field assignment denied AMOUNT",
    )
REJECTIONS["mutable_conflict"] = (
    "CLASS Counter\nPUBLIC\nMUTABLE READONLY amount AS I32\nEND CLASS",
    "duplicate mutability field modifier",
)

for access in ("PRIVATE", "PROTECTED"):
    prefix = f"CLASS Box1\n{access}\nsecret AS I32\nEND CLASS\n"
    diag = f"{access} field access denied BOX1.SECRET"
    for action, statement in (("read", "PRINT b.secret"), ("write", "b.secret = 4")):
        REJECTIONS[f"{access.lower()}_field_{action}"] = (
            prefix + "DIM b AS Box1 = NEW Box1()\n" + statement, diag,
        )
    body = "THIS.secret" if access == "PRIVATE" else "other.secret"
    REJECTIONS[access.lower() + "_derived_receiver"] = (
        prefix + "CLASS Basket1 EXTENDS Box1\nPUBLIC\nMETHOD Inspect() AS I32\n"
        "DIM other AS Box1 = NEW Box1()\nRETURN " + body + "\nEND METHOD\nEND CLASS",
        diag,
    )

_friend_class = ("CLASS Safe1\nRESTRICTED\nFRIEND Trusted\ndata1 AS I32\n"
                 "METHOD Secret() AS I32\n RETURN 4\nEND METHOD\nEND CLASS\n")
REJECTIONS.update({
    "restricted_outside": (_friend_class + "DIM s AS Safe1 = NEW Safe1()\nPRINT s.Secret()",
                           "RESTRICTED method SAFE1.SECRET cannot be called from outside its module"),
    "restricted_read": (_friend_class + "DIM s AS Safe1 = NEW Safe1()\nPRINT s.data1",
                        "RESTRICTED field access denied SAFE1.DATA1"),
    "friend_prefix": (_friend_class + "FUNCTION Trusted_Other() AS I32\nDIM s AS Safe1 = NEW Safe1()\n"
                      "RETURN s.Secret()\nEND FUNCTION\nPRINT Trusted_Other()",
                      "RESTRICTED method SAFE1.SECRET cannot be called from outside its module"),
    "friend_public": ("CLASS Safe1\nPUBLIC\nFRIEND Trusted\nEND CLASS",
                      "PUBLIC access cannot declare friend list"),
})

SYNTAX["MUTABLE"] = ("field_modes", "mutable_conflict")
for qualifier in ("READONLY", "IMMUTABLE"):
    SYNTAX[qualifier] = ("field_modes", "write_" + qualifier.lower())
for access in ("PRIVATE", "PROTECTED"):
    SYNTAX[access] += ("field_scope", access.lower() + "_field_read",
                       access.lower() + "_field_write", access.lower() + "_derived_receiver")
SYNTAX["RESTRICTED"] = ("restricted_inside", "friend_call", "restricted_outside", "restricted_read")
SYNTAX["FRIEND"] = ("friend_call", "friend_prefix", "friend_public")

for container in ("MODULE", "NAMESPACE"):
    REJECTIONS["restricted_cross_" + container.lower()] = (
        f"{container} Vault\nCLASS Safe1\nRESTRICTED\nMETHOD Secret() AS I32\n"
        f"RETURN 31\nEND METHOD\nEND CLASS\nEND {container}\n"
        f"{container} Other\nFUNCTION ReadSafe() AS I32\n"
        f"DIM s AS Safe1 = NEW Safe1()\nRETURN s.Secret()\nEND FUNCTION\nEND {container}\n"
        "PRINT Other.ReadSafe()",
        "RESTRICTED method SAFE1.SECRET cannot be called from outside its module",
    )
SYNTAX["RESTRICTED"] += ("inside_module", "inside_namespace",
                         "restricted_cross_module", "restricted_cross_namespace")

for key, first, second in (
    ("operator_conflict", "OPERATOR +", "MAGIC ADD"),
    ("magic_conflict", "MAGIC ADD", "OPERATOR +"),
    ("operator_duplicate", "OPERATOR +", "OPERATOR +"),
):
    REJECTIONS[key] = (
        "CLASS Vek\nPUBLIC\n"
        + "".join(f"{x}(other AS Vek) AS Vek\nRETURN other\nEND {x.split()[0]}\n"
                  for x in (first, second))
        + "END CLASS",
        "duplicate member name: MAGIC_ADD",
    )
REJECTIONS["operator_missing_end"] = (
    "CLASS Vek\nPUBLIC\nOPERATOR +(other AS Vek) AS Vek\nRETURN other\nEND CLASS",
    "OPERATOR: missing END OPERATOR",
)

OPERATOR_PROGRAMS = (
    "operator_add", "operator_sub", "operator_mul", "operator_compare",
    "operator_div", "operator_idiv", "operator_mod", "operator_and", "operator_or",
    "operator_xor", "operator_shl", "operator_shr", "operator_rol", "operator_ror",
)
SYNTAX["OPERATOR"] = (*OPERATOR_PROGRAMS, "operator_conflict", "magic_conflict",
                      "operator_duplicate", "operator_missing_end")
SYNTAX["MAGIC"] += ("operator_conflict", "magic_conflict")

REJECTIONS.update({
    "shadow_invalid": ("FUNCTION Foo1(x AS I32) AS I32 OF SHADOW\n RETURN x\nEND FUNCTION",
                       "OF SHADOW requires a builtin function"),
    "shadow_conflict": ("NAMESPACE S\nDECLARE FUNCTION Left(x AS I32) AS I32 OF SHADOW\n"
                        "FUNCTION Left(x AS I32) AS I32\n RETURN x\nEND FUNCTION\nEND NAMESPACE",
                        "DECLARE and FUNCTION must agree on OF SHADOW"),
    "shadow_unknown": ("PRINT BUILTIN.DoesNotExist(1)", "unknown qualified builtin"),
})
SYNTAX["SHADOW"] = ("shadow_global", "shadow_ns", "shadow_len", "shadow_arity",
                    "shadow_invalid", "shadow_conflict", "shadow_unknown")

REJECTIONS.update({
    "inkey_missing": ("PRINT INKEY()", "INKEY expects 1 to 2 argument(s)"),
    "inkey_extra": ("DIM n AS I32\nPRINT INKEY(0,n,n)", "INKEY expects 1 to 2 argument(s)"),
    "inkey_flags": ('PRINT INKEY("abc")', "INKEY flags must be integer"),
    "inkey_literal": ("PRINT INKEY(0, 2)", "INKEY state requires an integer variable"),
    "inkey_string": ("DIM n AS STRING\nPRINT INKEY(0,n)", "INKEY state requires an integer variable"),
    "inkey_constant": ("CONST n AS I32 = 1\nPRINT INKEY(0,n)", "INKEY state requires an integer variable"),
})
REJECTIONS["getkey_extra"] = ("PRINT GETKEY(1)", "GETKEY expects exactly 0 argument(s)")
SYNTAX["INKEY"] = ("nonblocking", "key_state", "key_queue", "inkey_missing", "inkey_extra",
                   "inkey_flags", "inkey_literal", "inkey_string", "inkey_constant")
SYNTAX["GETKEY"] = ("key_queue", "getkey_extra")

REJECTIONS.update({
    "inputf_comma": ("DIM s AS STRING\nINPUTF #1 s", "INPUT#: missing comma after file handle"),
    "inputf_handle": ("DIM s AS STRING\nINPUTF #, s", "INPUT#: file handle expected"),
    "inputf_missing": ("INPUTF 1,", "INPUT#: target expression expected"),
    "inputf_literal": ("INPUTF 1, 9", "INPUT#: targets must be IDENT"),
})
SYNTAX["INPUTF"] = ("file_alias", "file_many", "file_number", "file_float",
                    "inputf_comma", "inputf_handle", "inputf_missing", "inputf_literal")

REJECTIONS.update({
    "wide_number": ("DIM n AS I32 = 4\nPRINT WSTRPTR(n)", "WSTRPTR requires a WSTRING argument"),
    "wide_narrow": ('DIM n AS STRING = "a"\nPRINT WSTRPTR(n)', "WSTRPTR requires a WSTRING argument"),
    "wide_zero": ("PRINT WSTRPTR()", "WSTRPTR expects"),
    "wide_extra": ("DIM n AS WSTRING\nPRINT WSTRPTR(n,n)", "WSTRPTR expects"),
})
SYNTAX["WSTRPTR"] = ("wide", "wide_empty", "wide_narrow", "wide_number", "wide_zero", "wide_extra")

REJECTIONS.update({
    "lib_missing": ('LIBTYPE "no_such_manifest.library_type.json"', "library type manifest not found"),
    "lib_extension": ('LIBTYPE "sample.txt"', "LIBTYPE: unsafe or unsupported manifest path"),
    "lib_literal": ("LIBTYPE 123", "LIBTYPE: manifest path string expected"),
})

REJECTIONS.update({
    "atomic_bool_add": ("DIM ATOMIC b AS BOOLEAN\nb.ADD(1)", "BOOLEAN uzerinde aritmetik yok"),
    "atomic_string": ("DIM ATOMIC s AS STRING", "ATOMIC tamsayi"),
    "lock_repeat": ("DIM x AS I64\nLOCK x\nLOCK x\nx += 1\nEND LOCK\nEND LOCK", "SELF_DEADLOCK"),
    "lock_local": ("SUB S()\nDIM y AS I64\nLOCK y\ny += 1\nEND LOCK\nEND SUB\nS()", "yerel degisken"),
    "lock_undeclared": ("LOCK xyz\nPRINT 0\nEND LOCK", "LOCK hedefi bulunamadi"),
    "mutex_relock": ("DIM m AS MUTEX\nLOCK m\nLOCK m\nPRINT 0\nEND LOCK\nEND LOCK", "SELF_DEADLOCK"),
})
SYNTAX["LIBTYPE"] = ("lib_fraction", "lib_div", "lib_mul", "lib_sub", "lib_implicit",
                     "lib_nested", "lib_compare", "lib_order", "lib_missing", "lib_literal", "lib_extension")

REJECTIONS.update({
    "cdecl_duplicate": ("DECLARE FUNCTION F CDECL cdecl() AS I32", "UXB_DECLARE_CALLCONV"),
    "stdcall_duplicate": ("DECLARE SUB F stdcall STDCALL()", "UXB_DECLARE_CALLCONV"),
    "cdecl_conflict": ('DECLARE FUNCTION F CDECL LIB "example.dll" STDCALL() AS I32', "UXB_DECLARE_CALLCONV"),
    "stdcall_conflict": ("DECLARE SUB F STDCALL CDECL()", "UXB_DECLARE_CALLCONV"),
})
REJECTIONS.update({
    "internal_unknown": ("DIM x AS TYPE_UNKNOWN", "unknown type: TYPE_UNKNOWN"),
    "internal_error": ("DIM x AS TYPE_ERROR", "unknown type: TYPE_ERROR"),
})

SYNTAX["ATOMIC"] = ("atomic_methods", "atomic_bool_add", "atomic_string")
SYNTAX["MUTEX"] = ("mutex_local", "lock_distinct", "mutex_relock")
SYNTAX["LOCK"] = ("continue_lock", "lock_exit_paths", "lock_goto_exit", "lock_distinct",
                  "lock_repeat", "lock_local", "lock_undeclared")
# File roles are compile-time checks. Only JS and WASM create these artifacts.
for ext in ("js", "wat", "wasm"):
    SYNTAX["." + ext.upper()] = ("sample_bas", "sample_uxb", "reject_program." + ext)

REJECTIONS["removed_PARALLEL"] = ("PRINT PARALLEL(1)", "forbidden keyword form: PARALLEL")
REJECTIONS["parallel_lower"] = ("parallel Worker()", "forbidden keyword form: parallel")
REJECTIONS.update({
    "spawn_function": ("FUNCTION Twice(x AS I32) AS I32\nRETURN x * 2\nEND FUNCTION\nDIM t AS TASK = SPAWN Twice(1)", "SPAWN: hedef THREAD veya PARALEL"),
    "thread_empty": ("THREAD Bad(x AS I32) AS I32\nRETURN\nEND THREAD", "RETURN bir deger dondurmeli"),
    "task_wrong": ("THREAD Namer(x AS I32) AS STRING\nRETURN STR(x)\nEND THREAD\nDIM t AS TASK OF I32 = SPAWN Namer(1)", "bekleniyor, kaynak TASK OF"),
    "join_extra": ("THREAD W(x AS I32) AS I32\nRETURN x\nEND THREAD\nDIM t AS TASK OF I32 = SPAWN W(1)\nPRINT t.JOIN(2)", "UXB_TASK_ARITY: TASK.JOIN"),
})
REJECTIONS.update({
    "group_add_empty": ("DIM g AS TASKGROUP\ng.ADD()", "UXB_TASK_ARITY: TASKGROUP.ADD"),
    "group_join_extra": ("DIM g AS TASKGROUP\ng.JOIN(1)", "UXB_TASK_ARITY: TASKGROUP.JOIN"),
})
REJECTIONS["group_add_int"] = ("DIM g AS TASKGROUP\ng.ADD(7)", "UXB_TASK_ARGUMENT")

SYNTAX["CDECL"] = ("declare_cdecl", "cdecl_duplicate", "cdecl_conflict")
SYNTAX["STDCALL"] = ("declare_stdcall", "stdcall_duplicate", "stdcall_conflict")
SYNTAX["TYPE_UNKNOWN"] = ("internal_type_literals", "internal_unknown")
SYNTAX["TYPE_ERROR"] = ("internal_type_literals", "internal_error")
OTHER_RETIRED["PARALLEL"] = REJECTIONS["removed_PARALLEL"]

SYNTAX["THREAD"] = ("task_zero", "task_two", "task_shadow", "thread_empty")
SYNTAX["SPAWN"] = ("task_join", "task_zero", "task_two", "spawn_function")
SYNTAX["TASK"] = ("task_join", "task_two", "task_wrong")
SYNTAX["TASK OF T"] = ("task_join", "task_shadow", "task_wrong")
SYNTAX["JOIN"] = ("task_join", "task_two", "task_shadow", "join_extra")
SYNTAX["TASKGROUP"] = ("task_group", "group_add_empty", "group_join_extra")
SYNTAX["TASKGROUP.ADD"] = ("task_group", "group_add_empty", "group_add_int")

REJECTIONS.update({
    "cancel_extra": ("DIM t AS TASK\nt.CANCEL(1)", "UXB_TASK_ARITY: TASK.CANCEL"),
    "paralel_empty": ("PARALEL Bad(x AS I32) AS I32\nRETURN\nEND PARALEL", "RETURN bir deger dondurmeli"),
})
SYNTAX["PARALEL"] = ("spawn_paralel_order", "paralel_empty")
SYNTAX["CANCEL"] = ("task_status_wait_cancel", "cancel_extra")

REJECTIONS.update({
    "missing_module": ("IMPORT absentmodule133", "LEX_INCLUDE_FAILED"),
    "import_dll": ('IMPORT(DLL, "foo.dll")', "IMPORT: unsupported language"),
    "spawn_missing": ("THREAD Plus(x AS I64) AS I64\nRETURN x+1\nEND THREAD\nDIM t AS TASK = SPAWN Plus()", "UXB_TASK_ARITY: SPAWN"),
    "spawn_text": ('THREAD Plus(x AS I64) AS I64\nRETURN x+1\nEND THREAD\nDIM t AS TASK = SPAWN Plus("bad")', "UXB_TASK_ARGUMENT: SPAWN"),
})
SYNTAX["IMPORT"] = ("module_header", "missing_module", "import_dll")
SYNTAX["SPAWN"] += ("eleven", "eleven_wide", "spawn_missing", "spawn_text")
SYNTAX["TASK OF T"] += ("task_wide", "eleven_wide")
SYNTAX["CANCEL"] += ("spin_wide",)

REJECTIONS.update({
    "unsafe_unclosed": ("UNSAFE\nPRINT 1", "missing END UNSAFE"),
    "any_box": ("DIM value AS ANY\nvalue = 42", "assignment requires explicit cast TYPE_I32 to TYPE_ANY"),
    "any_unbox": ("DIM value AS ANY\nDIM typed AS I32\ntyped = value", "assignment requires explicit cast TYPE_ANY to TYPE_I32"),
})
SYNTAX["UNSAFE"] = ("unsafe_nested", "unsafe_unclosed")
SYNTAX["ANY"] = ("any_none", "any_box", "any_unbox")
for fp_kind, examples in (
    ("BIGF", ("bigf", "bigf128", "bigf384", "mixed")),
    ("BIGD", ("bigd", "bigd28")),
    ("BALL", ("ball", "ball128", "divide")),
):
    rejection = fp_kind.lower() + "_integer_division"
    REJECTIONS[rejection] = (
        f'DIM a AS {fp_kind}\nDIM b AS {fp_kind}\na = BIGINIT({fp_kind}, "12")\n'
        f'b = BIGINIT({fp_kind}, "3")\nPRINT a \\ b',
        "integer operands required",
    )
    SYNTAX[fp_kind] = (*examples, rejection)

for option in ("SHELL", "CODEVAR", "OUTVAR", "ERRVAR", "TIMEOUT", "RUNPATH", "OUTPATH", "ERRPATH"):
    sample = "shell_paths" if option.endswith("PATH") else "shell_capture"
    SYNTAX[option] = (sample, "shell_bad_" + option.lower())
SYNTAX["EXECS"] = ("execs_output", "execs_shadow", "execs_scope", "execs_array",
                   "execs_member", "execs_skip", "execs_missing",
                   "execs_extra", "execs_type", "execs_reserved")

REJECTIONS["native_missing_address"] = ("PRINT PEEKD(NATIVE, )", "expression expected near OP(')')")
REJECTIONS["native_bad_address"] = ("PRINT PEEKD(NATIVE, VARPTR(1))",
                                    "VARPTR expects an identifier or an array element argument")
SYNTAX["NATIVE"] = ("typed_native", "native_missing_address", "native_bad_address")

# R2-250 exercises the repository's uxmath rational LIBTYPE provider.
MATH_CASES = ("lib_fraction", "lib_div", "lib_mul", "lib_sub", "lib_nested",
              "lib_compare", "lib_order", "lib_implicit")
for name in ("rational_empty", "rational_type"):
    source, error = REJECTIONS[name]
    REJECTIONS["math_" + name] = ('LIBTYPE "rational.library_type.json"\n' + source, error)
SYNTAX["MATH"] = (*MATH_CASES, "math_rational_empty", "math_rational_type")

SYNTAX["STRINGX"] = ("replace_all", "split_parts", "stringx_edges", "replace_missing", "split_extra")

PROCESS_NAMES = ("local_process", "process_skip", "process_array", "process_member")
SYNTAX["EXEC"] = ("exit_status", *PROCESS_NAMES, "exec_missing", "exec_extra", "exec_wrong")
SYNTAX["RUN"] = ("run_pid", *PROCESS_NAMES, "run_missing", "run_extra", "run_wrong", "no_program")
