# Hamle-4 Test Matrisi

| Test | Kapsam | Beklenen |
|---|---|---|
| hamle4_chain_ast_contract.uxb | Parser/AST | `CALL_EXPR.left` receiver korunur, `FIELD_EXPR/MEMBER_EXPR` zinciri kaybolmaz. |
| hamle4_chain_runtime_ok.uxb | Runtime pozitif | `obj.child.Value()`, `factory().Value()`, `obj.GetChild().Next().Value()`, `obj.Self().child.Next().Value()` çalışır. |
| hamle4_chain_error_null_receiver.uxb | Runtime negatif | Null/boş receiver kontrollü hata verir. |
| hamle4_chain_recursion.uxb | Recursion + chain | Recursive `Walk()` dönüşünden `.Value()` çağrısı çalışır. |
| hamle4_chain_mir_contract.uxb | MIR | `METHOD_CALL`, `FIELD_GET/LOAD_FIELD`, receiver bilgisi JSON'a düşer. |
| hamle4_chain_x64_contract.uxb | x64 | Zincirli çağrı unsupported/pending hatasına düşmez. |

## Riskli noktalar

1. `CALL_EXPR.value` geriye uyumluluk için durur; asıl güvenilir bilgi `CALL_EXPR.left` içindeki receiver AST'dir.
2. Runtime tarafında receiver herhangi bir expression olabilir: `IDENT`, `FIELD_EXPR`, `CALL_EXPR`, `NEW_EXPR`.
3. MIR tarafında method çağrısı yalnız string hedef değildir; `receiver + method_leaf + args` sözleşmesi taşınmalıdır.
4. x64 tarafında receiver ilk argüman/this gibi davranmalıdır; string split tek başına yeterli değildir.
5. Null receiver crash değil kontrollü hata üretmelidir.
