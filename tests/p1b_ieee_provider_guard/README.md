# P1b IEEE class-test operand contract

The six-engine acceptance runner should compile each source as a semantic rejection and compare the shared diagnostic text across AST, MIR, native x64, AST-x64, JS, and WASM.

Supported operands are BOOLEAN, fixed-width integers I8/U8/I16/U16/I32/U32/I64/U64, F32, and F64. F80 is rejected because the current WASM value bridge carries it as i32 while AST/x64/JS use an F64 carrier. F128 and BIG* types are provider/handle representations without a common IEEE carrier. A handle must never be reported finite just because its carrier is not a floating value.

Expected diagnostic substring for all cases: `requires BOOLEAN, fixed-width integer, F32 or F64 operand`.
