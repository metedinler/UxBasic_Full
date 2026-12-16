import sys; sys.path.insert(0,'.')
from lib import *
import os
R=os.environ.get('R','work')
C="' TIP-P1b: "
# 1 lexer: NAN / INF tirnaksiz anahtar kelime (TRUE/FALSE gibi)
edit(R,'src/parser/lexer/lexer_keyword_table.fbs',[('"true", "false", "zero", "one"\n','"true", "false", "zero", "one", "nan", "inf"\n')])
# 2 parser: NAN -> VAL(""), INF -> VAL("1e999"); tip F64, alti motorda yeni runtime gerekmez
edit(R,'src/parser/parser/parser_expr.fbs',[('''        If kw = "TRUE" Or kw = "FALSE" Then
            AdvanceTok ps
            Return MakeNodeFromToken(ps, "BOOLEAN", kw, "", tk)
        End If
''','''        If kw = "TRUE" Or kw = "FALSE" Then
            AdvanceTok ps
            Return MakeNodeFromToken(ps, "BOOLEAN", kw, "", tk)
        End If
        ' TIP-P1b (K-A): NAN / INF are unquoted F64 constants. They lower to the one VAL grammar every
        ' engine already shares (D1: no digit -> NaN; overflow -> +Inf), so no engine needs a new opcode.
        ' -INF is the ordinary unary minus. The name stays usable after a dot (x.nan) via the lexer rule.
        If kw = "NAN" Or kw = "INF" Then
            AdvanceTok ps
            Dim constCall As Integer
            constCall = MakeNodeFromToken(ps, "CALL_EXPR", "VAL", "", tk)
            If constCall = -1 Then Return -1
            Dim constText As Integer
            constText = MakeNodeFromToken(ps, "STRING", IIf(kw = "NAN", "", "1e999"), "", tk)
            If constText = -1 Then Return -1
            ASTAddChild ps.ast, constCall, constText
            Return constCall
        End If
''')])
# 3 parser arg sayisi
edit(R,'src/parser/parser/parser_shared.fbs',[('"CINT", "CLNG", "CDBL", "CSNG", "FIX", "SQR"\n        Return ValidateArgCountInRange(ps, callNode, callName, 1, 1)',
 '"CINT", "CLNG", "CDBL", "CSNG", "FIX", "SQR", "ISNAN", "ISINF", "ISFINITE"\n        Return ValidateArgCountInRange(ps, callNode, callName, 1, 1)')])
# 4 tip kaydi
edit(R,'src/type_binding/type_builtin_registry.fbs',[('    Return 83\n','    Return 86\n'),
 ('''    Case 82: r = UXBBuiltinTypeRuleMake("STRING", TYPE_STRING, "ANY,ANY", "ALL")
''','''    Case 82: r = UXBBuiltinTypeRuleMake("STRING", TYPE_STRING, "ANY,ANY", "ALL")
    ' TIP-P1b: IEEE class tests. BOOLEAN (-1/0). An integer operand is never NaN/Inf: ISNAN/ISINF 0, ISFINITE -1.
    Case 83: r = UXBBuiltinTypeRuleMake("ISNAN", TYPE_BOOL, "NUMONLY:1", "ALL")
    Case 84: r = UXBBuiltinTypeRuleMake("ISINF", TYPE_BOOL, "NUMONLY:1", "ALL")
    Case 85: r = UXBBuiltinTypeRuleMake("ISFINITE", TYPE_BOOL, "NUMONLY:1", "ALL")
''')])
# 5 yuzey kaydi (Known / Group / Kind)
edit(R,'src/surface/uxb_surface_registry.fbs',[
 ('    Case "SGN"\n        Return 1\n','    Case "SGN"\n        Return 1\n    Case "ISNAN", "ISINF", "ISFINITE", "NAN", "INF"\n        Return 1\n'),
 ('    Case "SGN": Return "BUILTIN"\n','    Case "SGN": Return "BUILTIN"\n    Case "ISNAN", "ISINF", "ISFINITE", "NAN", "INF": Return "BUILTIN"\n'),
 ('    Case "SGN": Return "BUILTIN_FUNCTION"\n','    Case "SGN": Return "BUILTIN_FUNCTION"\n    Case "ISNAN", "ISINF", "ISFINITE": Return "BUILTIN_FUNCTION"\n')])
# 6 parser yuzey sozlesmesi + kapsam kapisi
t,_=read(f'{R}/src/parser/parser/uxb_parser_surface_contract.fbs')
old317=[l for l in t.split('\n') if l.startswith('    Case "ABS", "ASC", "ATN", "CDBL"') and '"TRUE", "FALSE", "ZERO", "ONE"' in l][0]
edit(R,'src/parser/parser/uxb_parser_surface_contract.fbs',[
 ('    Case "SGN": Return UXBSurfaceLayerStatus(surfaceText, layerText)\n','    Case "SGN": Return UXBSurfaceLayerStatus(surfaceText, layerText)\n    Case "ISNAN", "ISINF", "ISFINITE", "NAN", "INF": Return UXBSurfaceLayerStatus(surfaceText, layerText)\n'),
 (old317+'\n', old317.replace('"TRUE", "FALSE", "ZERO", "ONE"','"TRUE", "FALSE", "ZERO", "ONE", "NAN", "INF", "ISNAN", "ISINF", "ISFINITE"')+'\n')])
edit(R,'src/parser/parser/parser_surface_coverage_gate.fbs',[
 ('    ' "' S-196: Model D (LOCK/UNSAFE/TASK/TASKGROUP) and PEEK/MEMCOPY/MEMFILL added (227-233).\n    Return 234\n",
  '    ' "' S-196: Model D (LOCK/UNSAFE/TASK/TASKGROUP) and PEEK/MEMCOPY/MEMFILL added (227-233).\n    ' TIP-P1b: NAN/INF/ISNAN/ISINF/ISFINITE (234-238).\n    Return 239\n"),
 ('    Case 233: Return "MEMFILL"\n','    Case 233: Return "MEMFILL"\n    Case 234: Return "NAN"\n    Case 235: Return "INF"\n    Case 236: Return "ISNAN"\n    Case 237: Return "ISINF"\n    Case 238: Return "ISFINITE"\n')])
# 7 AST yorumlayici
edit(R,'src/runtime/memory_exec.fbs',[
 ('''    Case "SQR"
        If argFloat < 0 Then
            errText = "exec: SQR domain error"''','''    Case "ISNAN", "ISINF", "ISFINITE"
        ' TIP-P1b: an integer-class value is never NaN/Inf; a float is classified by IEEE bits. BOOLEAN = -1/0.
        ' Shl 1 drops the sign: > 0xFFE0... NaN, = Inf, < finite (bit test, no NaN-compare reliance).
        Dim ieeeHit As Integer
        If isIntArg <> 0 Then
            ieeeHit = IIf(builtinName = "ISFINITE", 1, 0)
        Else
            Dim ieeeBits As ULongInt = (*CPtr(ULongInt Ptr, @argFloat)) Shl 1
            Select Case builtinName
            Case "ISNAN": ieeeHit = IIf(ieeeBits > &hFFE0000000000000ull, 1, 0)
            Case "ISINF": ieeeHit = IIf(ieeeBits = &hFFE0000000000000ull, 1, 0)
            Case Else: ieeeHit = IIf(ieeeBits < &hFFE0000000000000ull, 1, 0)
            End Select
        End If
        ExecValueSetInteger result, IIf(ieeeHit <> 0, -1, 0)
    Case "SQR"
        If argFloat < 0 Then
            errText = "exec: SQR domain error"'''),
 ('        Case "INT", "CINT", "SGN", "SQR", "SIN", "COS", "TAN", "ATN", "EXP", "LOG"\n            ' "' S-137: see ExecApplyNumericBuiltin",
  '        Case "INT", "CINT", "SGN", "SQR", "SIN", "COS", "TAN", "ATN", "EXP", "LOG", "ISNAN", "ISINF", "ISFINITE"\n            ' "' S-137: see ExecApplyNumericBuiltin"),
 ('"PTR", "LEN", "ABS", "INT", "SGN", "VAL", "ASC",','"PTR", "LEN", "ABS", "INT", "SGN", "ISNAN", "ISINF", "ISFINITE", "VAL", "ASC",'),
 ('    Case "ABS", "INT", "SGN", "VAL", "CINT", "CLNG", "CDBL", "CSNG", "FIX", "SQR", "SIN", "COS", "TAN", "ATN", "EXP", "LOG"\n        ' "' S-137: the integer-only",
  '    Case "ABS", "INT", "SGN", "VAL", "CINT", "CLNG", "CDBL", "CSNG", "FIX", "SQR", "SIN", "COS", "TAN", "ATN", "EXP", "LOG", "ISNAN", "ISINF", "ISFINITE"\n        ' "' S-137: the integer-only"),
])
# 8 MIR yorumlayici
edit(R,'src/interpreter/mir/mir_interp_builtin.fbs',[
 ('    Case "SGN": Return "MIR_SGN"\n','    Case "SGN": Return "MIR_SGN"\n    Case "ISNAN": Return "MIR_ISNAN"\n    Case "ISINF": Return "MIR_ISINF"\n    Case "ISFINITE": Return "MIR_ISFINITE"\n'),
 ('    Case "MIR_ABS"\n','''    Case "MIR_ISNAN", "MIR_ISINF", "MIR_ISFINITE"
        ' TIP-P1b: integer kinds are never NaN/Inf; floats are classified by IEEE bits (sign dropped by Shl 1).
        If a.kind = UXB_VAL_I32 Or a.kind = UXB_VAL_I64 Or a.kind = UXB_VAL_U32 Or a.kind = UXB_VAL_U64 Or a.kind = UXB_VAL_BOOL Then
            Return UXBInterpValueBool(IIf(op = "MIR_ISFINITE", 1, 0))
        End If
        Dim ieeeX As Double = UXBMIRBuiltinAsDouble(a)
        Dim ieeeBits As ULongInt = (*CPtr(ULongInt Ptr, @ieeeX)) Shl 1
        If op = "MIR_ISNAN" Then Return UXBInterpValueBool(IIf(ieeeBits > &hFFE0000000000000ull, 1, 0))
        If op = "MIR_ISINF" Then Return UXBInterpValueBool(IIf(ieeeBits = &hFFE0000000000000ull, 1, 0))
        Return UXBInterpValueBool(IIf(ieeeBits < &hFFE0000000000000ull, 1, 0))
    Case "MIR_ABS"
''')])
# 9 MIR lowering geri dusus tipi
edit(R,'src/semantic/mir_lower_expr.fbs',[('''                Case "CSNG"
                    callResultType = "F32"
                End Select''','''                Case "CSNG"
                    callResultType = "F32"
                Case "ISNAN", "ISINF", "ISFINITE"
                    callResultType = "BOOLEAN"
                End Select''')])
# 10 native x64: satir ici, cagri yok
edit(R,'src/codegen/x64/mir_x64_builtins.fbs',[
 ('''    Select Case target
    Case "ABS"
''','''    Select Case target
    Case "ISNAN", "ISINF", "ISFINITE"
        ' TIP-P1b: inline IEEE class test, BOOLEAN -1/0 in RAX. NaN: ucomisd x,x sets PF. Inf/finite: drop the
        ' sign (shl 1) and compare with the shifted all-ones exponent 0xFFE0000000000000 (= Inf, below = finite).
        ' An integer operand is never NaN/Inf, so the answer is a constant.
        If MIRX64OperandIsFloat(cg, ins.operands(1)) = 0 Then
            MIRX64Emit cg, "    mov rax, " & IIf(target = "ISFINITE", "-1", "0")
            Return MIRX64StoreRegToVar(cg, "rax", ins.result, errText)
        End If
        If MIRX64LoadFloatOperandToXmm(cg, ins.operands(1), "xmm0", errText) = 0 Then Return 0
        If target = "ISNAN" Then
            MIRX64Emit cg, "    ucomisd xmm0, xmm0"
            MIRX64Emit cg, "    setp al"
        Else
            MIRX64Emit cg, "    movq rax, xmm0"
            MIRX64Emit cg, "    shl rax, 1"
            MIRX64Emit cg, "    mov r10, 0xFFE0000000000000"
            MIRX64Emit cg, "    cmp rax, r10"
            MIRX64Emit cg, IIf(target = "ISINF", "    sete al", "    setb al")
        End If
        MIRX64Emit cg, "    movzx rax, al"
        MIRX64Emit cg, "    neg rax"
        Return MIRX64StoreRegToVar(cg, "rax", ins.result, errText)
    Case "ABS"
'''),
 ('    Case "ABS", "SGN", "INT", "FIX", "CINT",','    Case "ABS", "SGN", "ISNAN", "ISINF", "ISFINITE", "INT", "FIX", "CINT,'.replace('"CINT,','"CINT",'))])
# 11 JS emitter + runtime
edit(R,'src/codegen/js/js_stmt_emit.fbs',[
 ('    Case "ABS", "SQR", "SQRT", "SIN", "COS", "TAN", "ATN", "LOG", "EXP", "FIX", "INT", "SGN", "RND", "TIMER"\n        Return 1',
  '    Case "ABS", "SQR", "SQRT", "SIN", "COS", "TAN", "ATN", "LOG", "EXP", "FIX", "INT", "SGN", "RND", "TIMER", "ISNAN", "ISINF", "ISFINITE"\n        Return 1'),
 ('    Case "ABS", "SQR", "SQRT", "SIN", "COS", "TAN", "ATN", "LOG", "EXP", "FIX", "INT", "SGN", "RND", "TIMER"\n        If Trim',
  '    Case "ABS", "SQR", "SQRT", "SIN", "COS", "TAN", "ATN", "LOG", "EXP", "FIX", "INT", "SGN", "RND", "TIMER", "ISNAN", "ISINF", "ISFINITE"\n        If Trim')])
edit(R,'runtime/js/common/ux_runtime_core.js',[('        case "SGN": return Math.sign(Number(a[0] || 0));\n',
 '        case "SGN": return Math.sign(Number(a[0] || 0));\n        // TIP-P1b: BOOLEAN -1/0; BigInt and integer Numbers are never NaN/Inf.\n        case "ISNAN": return typeof a[0] === "number" && Number.isNaN(a[0]) ? -1 : 0;\n        case "ISINF": return a[0] === Infinity || a[0] === -Infinity ? -1 : 0;\n        case "ISFINITE": return typeof a[0] === "bigint" || Number.isFinite(Number(a[0])) ? -1 : 0;\n')])
# 12 WASM: host id 36/37/38
edit(R,'src/codegen/wasm/wasm_instr_emit.fbs',[('    Case "STR": Return 34\n','    Case "STR": Return 34\n    ' "' TIP-P1b: IEEE class tests (35 = F32 STR is taken).\n    Case \"ISNAN\": Return 36\n    Case \"ISINF\": Return 37\n    Case \"ISFINITE\": Return 38\n")])
edit(R,'src/codegen/wasm/wasm_typed_instructions.fbs',[('        Case "STR", "VAL", "CLNG", "CINT", "FIX", "INT", "SGN", "CSNG",','        Case "STR", "VAL", "CLNG", "CINT", "FIX", "INT", "SGN", "ISNAN", "ISINF", "ISFINITE", "CSNG",')])
edit(R,'runtime/wasm/ux_value_runtime.js',[('    case 23: return Math.sign(a);\n',
 '    case 23: return Math.sign(a);\n    // TIP-P1b: BOOLEAN -1/0 over the f64 ABI (UXBWasmConvert F64->BOOLEAN keeps -1/0).\n    case 36: return Number.isNaN(a) ? -1 : 0;\n    case 37: return a === Infinity || a === -Infinity ? -1 : 0;\n    case 38: return Number.isFinite(a) ? -1 : 0;\n')])
gen_js(R); gen_wasm(R)
print('P1b ok')
edit(R,'src/codegen/wasm/runtime/wasm_runtime_bridge.fbs',[("if(Number.isNaN(v)) return 'nan'; if(!Number.isFinite(v)) return v<0?'-inf':'inf';","if(Number.isNaN(v)) return 'NAN'; if(!Number.isFinite(v)) return v<0?'-INF':'INF';")])
print('P1b bridge ok')
