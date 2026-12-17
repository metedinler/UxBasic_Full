"""R2 operators and their positive fixtures."""
OPERATORS = {
    "arithmetic": "+ - * / \\ MOD % ^ **".split(),
    "bitwise": "& | SHL SHR << >> AND OR XOR NOT ~ ! ANDALSO ORELSE && ||".split(),
    "logic": "NAND NOR XNOR IMP CIMP NIMP NCIMP IDA IDB NOTA NOTB".split(),
    "power": ["**="],
    "assign": "+= -= *= \\= %= |= &= ^= <<= >>=".split(),
    "comparisons": "< > <= >= = == <> !=".split(),
}


def operator_id(token):
    # Portable filenames even for <, >, *, / and backslash.
    return "op_" + token.encode("ascii").hex()
