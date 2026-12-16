# BIS P1 gerçek kaynak envanteri — 2026-12-16

Bu rapor yeni registry icat etmez; BIS taslağındaki Type/Operation/Provider
kavramlarının canlı kaynakta hangi mevcut yapılara karşılık geldiğini gösterir.

## Type registry

| Sorumluluk | Gerçek kaynak | Durum |
|---|---|---|
| TypeRef çözümleme | `src/semantic/type_binding.fbs`, `src/type_binding/type_registry.fbs` | canlı |
| canonical type kuralları | `src/type_binding/type_rules.fbs`, `type_kinds.fbs` | canlı |
| generic collection child TypeRef | `src/parser/parser/parser_stmt_decl_proc.fbs` | LIST/DICT/SET canlı; OPTION/RESULT metadata canlı |
| layout/size/align | `src/semantic/layout/layout_type_table.fbs` | canlı, aggregate kapsamı kısmi |
| library type manifest | `src/semantic/library_type_contract.fbs` | RATIONAL ve v1 provider kayıtları canlı |

## Operation registry

| Sorumluluk | Gerçek kaynak | Durum |
|---|---|---|
| builtin imza/arg policy | `src/type_binding/type_builtin_registry.fbs` | canlı |
| MIR opcode registry | `src/mir/mir_registry.fbs`, `src/semantic/mir_opcode_contract.fbs` | canlı |
| collection operation lowering | `src/semantic/mir_lower_expr.fbs`, `mir_lower_stmt_core_split.fbs` | LIST/DICT/SET canlı |
| backend operation dispatch | `src/interpreter/mir/mir_interp_collections.fbs`, `src/codegen/x64/mir_x64_collections.fbs`, WASM emitters | target bazında canlı |
| BIS `OperationDescriptor` tek kaydı | henüz yok | yeni paralel tablo eklenmedi; P1 tasarım işi |

## Provider registry

| Sorumluluk | Gerçek kaynak | Durum |
|---|---|---|
| LIBTYPE provider manifest | `src/semantic/library_type_contract.fbs` | canlı |
| target provider seçimi | aynı dosyada `UXBLibraryTypeProviderForTarget` ve capability kontrolleri | canlı, kapsam genişletilecek |
| RATIONAL providers | `manifests/library_types/uxmath/rational.library_type.json` + native/JS/WASM bridges | gerçek parity kanıtı mevcut |
| BIS generic provider descriptor | henüz yok | P4'e bırakıldı |

## Çıkarım

Mevcut sistemde üç ayrı bağımsız registry otoritesi yok; TypeBinding, builtin/MIR
operation kayıtları ve LIBTYPE provider sözleşmesi farklı katmanlarda ama canlı
ve birbirine bağlı. BIS P1 için doğru sonraki iş yeni tablo yazmak değil, bu kayıtlar
arasında stable key/TypeId/operation capability raporu üretmek ve eksik parity'yi
test etmektir. `OperationDescriptor` ve `ProviderDescriptor` önerileri onaylanmadan
public API veya yeni DLL eklenmeyecektir.

