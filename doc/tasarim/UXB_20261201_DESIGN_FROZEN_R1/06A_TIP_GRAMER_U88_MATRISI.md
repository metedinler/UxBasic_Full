# Tip, veri yapısı, parser üretimi ve U88 hedefleri

Kodlar **hedef yoldur**, bugünkü destek/PASS değildir: T = ortak taşınabilir semantik; R = yazılım/runtime sayısal veya veri sağlayıcısı; H = açık host/ABI/provider koşulu; N = native hedefe özgü yol; C = compile-time/artifact tüketimi; X = bu makine kodunun doğrudan hedefte karşılığı yok; D = kaldırılmış public yüzey, negatif kabul; ? = yalnız envanter kaydı, anlam/aidiyet ayrıca doğrulanır. Her satır için yeni test kanıtı U = bu oturumda çalıştırılmadı. WAT = WASM metinsel çıktı yolu, bağımsız motor değildir. H/R/T işaretleri uygulama taahhüdünün yolunu gösterir; eksiklerin bugün tamamlandığını söylemez.

Kaynakta bir adın bulunması normatif olarak korunacağı anlamına gelmez. D30/F30 kaldırma kararları registry'deki eski aliaslardan üstündür. `.UXM` gibi uzantılar veya `@` token'ı uXm servis gramerini uXBasic'e eklemez. Satır yolu ve SHA `KAYNAK_MANIFESTI.json` ile izlenir.

Bu ek, 341 surface kelimesinin üstüne çok sözcüklü grameri ve özellik kapsamını getirir. Parser MakeNode/MakeNodeFromToken çağrılarından çıkarılan benzersiz düğüm adları gözlenen alt envanterdir; bütün gramerin formel ispatı değildir. U88 eski kartların başlıklarıdır; R1 bu kartlara yeni semantik eklemez. Feature satırındaki genel T, kartın portable program davranışını hedefler; kartın içindeki host/ABI kısıtları 08 belge ve asıl kart hükümlerine tabidir.

## İç tip sabitleri

| Sabit | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak | Açıklama |
|---|---|---|---|---|---|---|---|---|---|---|
| TYPE_VOID | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:3 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_BOOL | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:4 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_I8 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:5 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_U8 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:6 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_I16 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:7 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_U16 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:8 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_I32 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:9 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_U32 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:10 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_I64 | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:11 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_U64 | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:12 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_F32 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:13 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_F64 | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:14 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_F80 | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:15 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_F128 | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:16 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_BIGINT | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:17 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_BIGFLOAT | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:18 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_BIGD | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:19 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_BALL | R | R | R | R | R | R | R | U | src/type_binding/type_kinds.fbs:20 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| TYPE_STRING | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:21 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_WSTRING | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:22 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_PTR | H | H | N | N | H | H | H | U | src/type_binding/type_kinds.fbs:23 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| TYPE_STRPTR | H | H | N | N | H | H | H | U | src/type_binding/type_kinds.fbs:24 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| TYPE_WSTRPTR | H | H | N | N | H | H | H | U | src/type_binding/type_kinds.fbs:25 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| TYPE_ARRAY | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:26 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_OBJECT | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:27 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_VARIANT | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:28 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_ANY | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:29 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_TYPEDEF | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:30 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_CLASS | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:31 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_INTERFACE | T | T | T | T | T | T | T | U | src/type_binding/type_kinds.fbs:32 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE_FUNCTION_PTR | H | H | N | N | H | H | H | U | src/type_binding/type_kinds.fbs:33 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| TYPE_DLL_HANDLE | H | H | N | N | H | H | H | U | src/type_binding/type_kinds.fbs:34 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| TYPE_FILE_HANDLE | H | H | H | H | H | H | H | U | src/type_binding/type_kinds.fbs:35 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. Runtime/host/provider gerekir; host yoksa tanılı ret |
| TYPE_JS_OBJECT | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:36 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_WASM_EXTERNREF | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:37 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_TASK | H | H | H | H | H | H | H | U | src/type_binding/type_kinds.fbs:38 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TYPE_TASKGROUP | H | H | H | H | H | H | H | U | src/type_binding/type_kinds.fbs:39 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TYPE_MUTEX | H | H | H | H | H | H | H | U | src/type_binding/type_kinds.fbs:41 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TYPE_NULL | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:44 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_UNKNOWN | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:45 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |
| TYPE_ERROR | C | C | C | C | C | C | C | U | src/type_binding/type_kinds.fbs:46 | İç taşıyıcı/özel bağlam; public tip adı ve ABI ayrıca eşlenir. İç taşıyıcı/özel bağlam; public kaynak tipi değildir; uygun semantik/runtime eşlemesi gerekir |

## Çok sözcüklü kritik kabul kapsamı

| Yüzey / veri yapısı | Altı motor hedefi | Önemli koşul |
|---|---|---|
| I8/U8/I16/U16/I32/U32/I64/U64 | T; geniş tamsayıda R | Ortak promotion, CHECK, signed/unsigned ve exact literal |
| I8N/U8N/I16N/U16N/I32N/U32N/I64N/U64N | R | Aynı özel değer ve doygunluk kuralları; erken clamp yok |
| F32/F64 | T | NaN/INF/signed-zero ve F32 yuvarlama; JS number otomatik tam model değildir |
| F80/F128/BIGI/BIGF/BIGD/BALL | R | Gerçek hassasiyet/provider; F64'e sessiz indirgeme yok |
| STRING/WSTRING/ANY/OBJECT/NONE | R/T | Byte/Unicode, NUL, tag/owner; NONE boş metin değildir |
| ARRAY ve REDIM PRESERVE | R/T | Rank/bounds/stride/owner ve doğru preserve |
| LIST/DICT/SET; OPTION/RESULT/TASK/STREAM/TABLE OF ... | R/T/H | Ortak TypeRef; typed provider ve yaşam; host etkileri ayrıca |
| TYPE/STRUCT/UNION/CLASS/INTERFACE/ENUM | T/R | Layout/copy/drop, dispatch, shared diamond; bütün aggregate ABI testleri |
| PTR TO T / REF / CODEPTR / BYREF | N/H/R | Origin/stride/alias/ömür; raw native adres web adresi değildir |
| FUNCTION ... AS TYPE | R/T | Onaylı internal hidden result slot; mevcut ret testini pozitif destek sayma |
| FOR EACH / FOR EACH STATIC / DO EACH | T/R | Sığ değer snapshot / no-copy garanti / live; ayrı fixture |
| IFF iki operand / IFF üç argüman | T | XNOR / tembel koşullu ifade; arite ve yan etki |
| INLINE ... END INLINE | Native N; JS/WASM X | x64 makine kodu; eşdeğer portable kaynak/provider ayrı |
| REM %%ATTR / REM %%MIR / açık META | C + üretilen programda T/R/H | Derleme özelliği; metadata ve gerçek tüketici gerekir |
| SHADOW / BUILTIN / ALIAS / DECLARE | C/T | Mevcut isim çözümleme; DECLARE isteğe bağlı |
| TRY/CATCH/FINALLY, THROW, CANCEL | T/R/H | Cleanup ve worker/FFI ömürleri; trap kendiliğinden dil hatası değildir |

I128/U128 ve F32N–F128N eklenmez. İç tip sabiti public yeni tip ilanı değildir. Yeni isim/alias bu tabloyla kabul edilmez.

## Gözlenen parser düğümleri

| AST düğümü | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| NEW_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:39 |
| SPAWN_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:86 |
| CALL_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:166 |
| KEYWORD_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:205 |
| IDENT | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:208 |
| FIELD_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:318 |
| INCDEC_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:326 |
| NUMBER | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:351 |
| STRING | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:356 |
| BOOLEAN | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:366 |
| UNARY | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:439 |
| BINARY | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:462 |
| TERNARY_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_expr.fbs:860 |
| PRINT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:5 |
| INLINE_STMT | H | H | N | N | X | X | X | U | src/parser/parser/parser_stmt_basic.fbs:57 |
| SHELL_OPTION | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:163 |
| SHELL_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:176 |
| CALL_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:253 |
| INCDEC_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:372 |
| RANDOMIZE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:431 |
| VIRTUAL_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:463 |
| DELETE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:611 |
| SETNEWOFFSET_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_basic.fbs:663 |
| CLASS_METHOD_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:411 |
| RETURN_TYPE | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:428 |
| CLASS_METHOD_FLAG | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:437 |
| CLASS_MAGIC_NAME | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:459 |
| CLASS_MAGIC_ORIGINAL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:463 |
| CLASS_MAGIC_KIND | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:470 |
| CLASS_MAGIC_AUTOHOOK | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:474 |
| CLASS_ACCESS | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_class_method.fbs:487 |
| PARAM_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:251 |
| TYPE_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:268 |
| CLASS_FRIEND_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:374 |
| FRIEND_ITEM | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:384 |
| CLASS_MIXIN_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:418 |
| CLASS_DECORATOR_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:452 |
| CLASS_CONSTRUCTOR_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:506 |
| CLASS_DESTRUCTOR_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:587 |
| CLASS_FIELD | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:726 |
| CLASS_FIELD_FLAG | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:759 |
| CLASS_PROPERTY_FLAG | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:861 |
| TYPE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1173 |
| TYPE_FIELD | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1224 |
| CLASS_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1357 |
| CLASS_FLAG | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1361 |
| CLASS_BASE_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1380 |
| CLASS_IMPLEMENTS_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1396 |
| INTERFACE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1477 |
| INTERFACE_METHOD_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1498 |
| DEFTYPE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1542 |
| SETSTRINGSIZE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1571 |
| INCLUDE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1586 |
| IMPORT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1692 |
| RANGE_EXPR | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:18 |
| DIM_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:97 |
| DIM_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:161 |
| CONST_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:178 |
| CONST_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:222 |
| REDIM_DECL | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:247 |
| REDIM_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_dim_redim.fbs:285 |
| DECLARE_SUB_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_proc.fbs:265 |
| DECLARE_FUNCTION_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_proc.fbs:267 |
| SUB_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_proc.fbs:318 |
| FUNCTION_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_proc.fbs:357 |
| USING_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:45 |
| USING_ITEM | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:55 |
| ALIAS_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:100 |
| ALIAS_TARGET | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:103 |
| NAMESPACE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:117 |
| MODULE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:156 |
| MAIN_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_scope.fbs:199 |
| SLOT_CONTROL_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_event_pipe.fbs:38 |
| SLOT_TABLE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_event_pipe.fbs:349 |
| SLOT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_event_pipe.fbs:400 |
| TRIGGER_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_event_pipe.fbs:546 |
| IF_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:3 |
| ELSE_PART | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:31 |
| ELSEIF_PART | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:67 |
| SELECT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:136 |
| CASE_ELSE | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:166 |
| CASE_BLOCK | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:168 |
| CASE_IS_VALUE | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:188 |
| CASE_RANGE_VALUE | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:206 |
| FOR_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:275 |
| DO_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:309 |
| FOR_EACH_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:374 |
| EACH_ITEMS | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:378 |
| EACH_BODY | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:395 |
| DO_EACH_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:512 |
| GOTO_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:575 |
| GOSUB_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:591 |
| RETURN_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:597 |
| CONTINUE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:618 |
| END_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:658 |
| TRY_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:672 |
| TRY_BODY | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:675 |
| CATCH_PART | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:697 |
| FINALLY_PART | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:770 |
| BLOCK | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:816 |
| THROW_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:836 |
| ASSERT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_flow.fbs:858 |
| OPEN_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:3 |
| MODE_REF | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:27 |
| INPUT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:124 |
| CLOSE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:165 |
| GET_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:199 |
| PUT_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:243 |
| SEEK_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:287 |
| LOCATE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:322 |
| COLOR_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:350 |
| CLS_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_io.fbs:378 |
| LABEL_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_registry.fbs:434 |
| LOCK_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_registry.fbs:490 |
| LOCK_TARGET | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_registry.fbs:499 |
| UNSAFE_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_registry.fbs:515 |
| ASSIGN_STMT | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_registry.fbs:563 |

## 88 özellik kartı

| Kart | Eski başlık | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test |
|---|---|---|---|---|---|---|---|---|---|
| U001 | Karar önceliği ve kaynak kimliği | T | T | T | T | T | T | T | U |
| U002 | Geriye uyum ve eski program sözleşmesi | T | T | T | T | T | T | T | U |
| U003 | Ortak tanı ve hata kodları | T | T | T | T | T | T | T | U |
| U004 | CLI, build ve çıktı izolasyonu | T | T | T | T | T | T | T | U |
| U005 | İndeks, derleme hızı ve ölçüm bütçeleri | T | T | T | T | T | T | T | U |
| U006 | Unicode adlar ve bağlamsal anahtar sözcükler | T | T | T | T | T | T | T | U |
| U007 | Skaler tipler, cast ve daraltma | T | T | T | T | T | T | T | U |
| U008 | Kesin I64/U64 ve radix sayılar | T | T | T | T | T | T | T | U |
| U009 | F80/F128 gerçek değer taşıma | T | T | T | T | T | T | T | U |
| U010 | BIGINT/BIGF/BALL sayısal yaşamı | T | T | T | T | T | T | T | U |
| U011 | DIM/REDIM, alt sınır ve rank | T | T | T | T | T | T | T | U |
| U012 | TYPE/STRUCT/UNION, PACK ve aggregate ABI | T | T | T | T | T | T | T | U |
| U013 | Sahipli alan içeren TYPE kopya ve kapanışı | T | T | T | T | T | T | T | U |
| U014 | Nominal ENUM ve taban genişliği | T | T | T | T | T | T | T | U |
| U015 | LIST/DICT/SET sahiplik ve yöntem sözleşmesi | T | T | T | T | T | T | T | U |
| U016 | Hedef tipli (), [], {} veri sabitleri | T | T | T | T | T | T | T | U |
| U017 | Etiketli DATA/READ/RESTORE | T | T | T | T | T | T | T | U |
| U018 | Gerçek SLEEP sağlayıcısı | T | T | T | T | T | T | T | U |
| U019 | PALETTE/PAL ve konsol rengi | T | T | T | T | T | T | T | U |
| U020 | İşleçler ve typed aritmetik | T | T | T | T | T | T | T | U |
| U021 | Kısa devre, IFF ve pipe operatörü | T | T | T | T | T | T | T | U |
| U022 | STRING, Unicode, NUL ve MID ataması | T | T | T | T | T | T | T | U |
| U023 | Metin yardımcıları, uxregex ve STRINGX | T | T | T | T | T | T | T | U |
| U024 | SUB/FUNCTION ve özyineleme | T | T | T | T | T | T | T | U |
| U025 | BYREF/BYVAL, aggregate parametre ve RETURN | T | T | T | T | T | T | T | U |
| U026 | STATIC yerel depo ve bir kez başlangıç | T | T | T | T | T | T | T | U |
| U027 | Overload, imza ve çözümleme | T | T | T | T | T | T | T | U |
| U028 | Lexical kapsam ve iç içe yordam bağları | T | T | T | T | T | T | T | U |
| U029 | CLASS, THIS/ME/SUPER, PROPERTY ve MAGIC | T | T | T | T | T | T | T | U |
| U030 | Arayüz, kalıtım ve erişim | T | T | T | T | T | T | T | U |
| U031 | MIXIN, çoklu davranış ve çakışma kuralları | T | T | T | T | T | T | T | U |
| U032 | UXClazz profilleri, DERIVE ve USES | T | T | T | T | T | T | T | U |
| U033 | uxclz dinamik tür/handle köprüsü | T | T | T | T | T | T | T | U |
| U034 | Constructor başarısızlığında rollback | T | T | T | T | T | T | T | U |
| U035 | Destructor, hata yayılımı ve FINALLY temizliği | T | T | T | T | T | T | T | U |
| U036 | NATIVE/VIRTUAL/AUTO adres alanları | T | T | T | T | T | T | T | U |
| U037 | MemoryRef sınır, generation ve bayat erişim | T | T | T | T | T | T | T | U |
| U038 | PTR TO T tipli stride ve checked REF | T | T | T | T | T | T | T | U |
| U039 | Raw PTR ve dış adres kökeni | T | T | T | T | T | T | T | U |
| U040 | CALL(API), CALL(DLL), ABI ve bağımlı yükleme | T | T | T | T | T | T | T | U |
| U041 | LIBTYPE değer/kopya/yaşam sözleşmesi | T | T | T | T | T | T | T | U |
| U042 | Hedef başına gerçek type provider | T | T | T | T | T | T | T | U |
| U043 | Bilim, grafik, veri ve AI kütüphane yüzeyi | T | T | T | T | T | T | T | U |
| U044 | Dosya, konsol, SHELL ve kaynak kapanışı | T | T | T | T | T | T | T | U |
| U045 | INCLUDE/NAMESPACE/USING/ALIAS/DECLARE | T | T | T | T | T | T | T | U |
| U046 | Tek önişlemci ve eski A/B seçici geçişi | T | T | T | T | T | T | T | U |
| U047 | Makro, template ve generator çıktıları | T | T | T | T | T | T | T | U |
| U048 | META oturumu, typed AST/MIR binding ve QUERY | T | T | T | T | T | T | T | U |
| U049 | META transaction ve pass manager | T | T | T | T | T | T | T | U |
| U050 | META dependency, cache, invalidation ve trace | T | T | T | T | T | T | T | U |
| U051 | META komut/generator registry ve bootstrap | T | T | T | T | T | T | T | U |
| U052 | Tek yetkili MIR, import/export ve verifier | T | T | T | T | T | T | T | U |
| U053 | AST/MIR/native/legacy/JS/WASM anlam eşliği | T | T | T | T | T | T | T | U |
| U054 | Native worker ve görev sağlayıcısı | T | T | T | T | T | T | T | U |
| U055 | TASK handle, dönüş değeri ve TASKGROUP | T | T | T | T | T | T | T | U |
| U056 | Model D otomatik paylaşım | T | T | T | T | T | T | T | U |
| U057 | LOCK/MUTEX/ATOMIC ve kilit sırası | T | T | T | T | T | T | T | U |
| U058 | Görev iptali, JOIN ve cleanup | T | T | T | T | T | T | T | U |
| U059 | Gerçek JS/WASM worker ve host | T | T | T | T | T | T | T | U |
| U060 | EVENT/SLOT/TRIGGER ve bağlama | T | T | T | T | T | T | T | U |
| U061 | Adlandırılmış PIPE ve görev zinciri | T | T | T | T | T | T | T | U |
| U062 | Klasik kontrol akışı ve EXIT | T | T | T | T | T | T | T | U |
| U063 | FOR EACH snapshot / DO EACH canlı kaynak | T | T | T | T | T | T | T | U |
| U064 | IIterator<T>, create/next/current/close | T | T | T | T | T | T | T | U |
| U065 | CHAIN/ZIP ve birleşik iterator | T | T | T | T | T | T | T | U |
| U066 | Option/Result ve tagged union | T | T | T | T | T | T | T | U |
| U067 | WHILE LET, ELSE LET ve desen kapsamı | T | T | T | T | T | T | T | U |
| U068 | MATCH ve kapsama kontrolü | T | T | T | T | T | T | T | U |
| U069 | Değer üreten WHILE ve açık normal sonuç | T | T | T | T | T | T | T | U |
| U070 | BREAK/CONTINUE/EXIT, etiket ve ELSE | T | T | T | T | T | T | T | U |
| U071 | WITH GUARD ve faz/birimli limitler | T | T | T | T | T | T | T | U |
| U072 | Generic tür/rutin ve WHERE constraints | T | T | T | T | T | T | T | U |
| U073 | Generic somutlaştırma ve GENERIC_MODE | T | T | T | T | T | T | T | U |
| U074 | Generic LIBTYPE ve varyant şeması | T | T | T | T | T | T | T | U |
| U075 | Lambda capture, closure ve kaçış | T | T | T | T | T | T | T | U |
| U076 | STREAM, SNAPSHOT, MAP/FILTER/TAKE/SKIP | T | T | T | T | T | T | T | U |
| U077 | REDUCE ve terminal tüketim | T | T | T | T | T | T | T | U |
| U078 | FOR AWAIT ve açık owner scope | T | T | T | T | T | T | T | U |
| U079 | SUPERVISOR/FAIL_FAST/COLLECT_ERRORS | T | T | T | T | T | T | T | U |
| U080 | Anonim değer üreten PIPE bloğu | T | T | T | T | T | T | T | U |
| U081 | REQUIRES/ENSURES/INVARIANT ve OLD | T | T | T | T | T | T | T | U |
| U082 | TABLE/FROM/WHERE/SELECT/JOIN/GROUP/ORDER | T | T | T | T | T | T | T | U |
| U083 | OBSERVABLE/SUBSCRIBE ve reaktif yaşam | T | T | T | T | T | T | T | U |
| U084 | EFFECTS ve yetenek analizi | T | T | T | T | T | T | T | U |
| U085 | 23 paradigmanın iç içe birlikte kullanımı | T | T | T | T | T | T | T | U |
| U086 | Kaynak izi, debugger ve IDE tanıları | T | T | T | T | T | T | T | U |
| U087 | V2 kitap, RAG ve koordinasyon kaydı | T | T | T | T | T | T | T | U |
| U088 | Paketleyici, kütüphane kaynakları ve kanıt dağıtımı | T | T | T | T | T | T | T | U |
