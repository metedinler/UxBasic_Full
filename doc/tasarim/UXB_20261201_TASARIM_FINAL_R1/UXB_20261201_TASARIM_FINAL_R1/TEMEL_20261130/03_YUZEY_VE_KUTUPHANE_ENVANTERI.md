# Kaynak yüzeyi ve kütüphane envanteri

Kaynakta 115 builtin tip kuralı, 88 statement-dispatch satırı, surface known 341 ve MIR step4 known 268 farklı kayıt, 46 libsx klasörü, 82 BASIC/UX kaynak ve 2505 deklarasyon bulundu. Bu kümeler aynı türde envanter değildir: bir token, uzantı, iç yardımcı, deyim ve fonksiyon aynı sayılmamalı. Fark, otomatik olarak hata veya eksik tasarım anlamına gelmez.

## 1. Builtin tip kuralları — kaynak satırı ve imza

| ID | Ad | Sonuç | Arg policy | Target policy | Satır |
|---:|---|---|---|---|---:|
| 0 | `LEN` | TYPE_I32 | STRING:1 | ALL | 29 |
| 1 | `VAL` | TYPE_F64 | STRING:1 | ALL | 30 |
| 2 | `VALINT` | TYPE_I32 | STRING:1 | ALL | 31 |
| 3 | `STR` | TYPE_STRING | ANY:1 | ALL | 32 |
| 4 | `LEFT` | TYPE_STRING | STRING,INT | ALL | 33 |
| 5 | `RIGHT` | TYPE_STRING | STRING,INT | ALL | 34 |
| 6 | `MID` | TYPE_STRING | STRING,INT[,INT] | ALL | 35 |
| 7 | `INSTR` | TYPE_I32 | STRING,STRING | ALL | 36 |
| 8 | `ASC` | TYPE_I32 | STRING:1 | ALL | 37 |
| 9 | `CHR` | TYPE_STRING | INT:1 | ALL | 38 |
| 10 | `ABS` | TYPE_F64 | NUMONLY:1 | ALL | 43 |
| 11 | `SIN` | TYPE_F64 | NUMONLY:1 | ALL | 44 |
| 12 | `COS` | TYPE_F64 | NUMONLY:1 | ALL | 45 |
| 13 | `TAN` | TYPE_F64 | NUMONLY:1 | ALL | 46 |
| 14 | `ATN` | TYPE_F64 | NUMONLY:1 | ALL | 47 |
| 15 | `LOG` | TYPE_F64 | NUMONLY:1 | ALL | 48 |
| 16 | `EXP` | TYPE_F64 | NUMONLY:1 | ALL | 49 |
| 17 | `SQR` | TYPE_F64 | NUMONLY:1 | ALL | 50 |
| 18 | `SQRT` | TYPE_F64 | NUMONLY:1 | ALL | 51 |
| 19 | `RND` | TYPE_F64 | OPTIONAL_SEED | ALL | 52 |
| 20 | `TIMER` | TYPE_F64 | NOARGS | ALL | 53 |
| 21 | `SGN` | TYPE_I32 | NUMONLY:1 | ALL | 54 |
| 22 | `INT` | TYPE_I32 | NUMERIC:1 | ALL | 55 |
| 23 | `CINT` | TYPE_I32 | NOTTEXT:1 | ALL | 58 |
| 24 | `CLNG` | TYPE_I32 | NOTTEXT:1 | ALL | 59 |
| 25 | `CSNG` | TYPE_F32 | NOTTEXT:1 | ALL | 60 |
| 26 | `CDBL` | TYPE_F64 | NOTTEXT:1 | ALL | 61 |
| 27 | `LCASE` | TYPE_STRING | STRING:1 | ALL | 62 |
| 28 | `UCASE` | TYPE_STRING | STRING:1 | ALL | 63 |
| 29 | `TRIM` | TYPE_STRING | STRING:1 | ALL | 64 |
| 30 | `LTRIM` | TYPE_STRING | STRING:1 | ALL | 65 |
| 31 | `RTRIM` | TYPE_STRING | STRING:1 | ALL | 66 |
| 32 | `INPUT` | TYPE_STRING | OPTIONAL_PROMPT | CONSOLE_RUNTIME | 67 |
| 33 | `STRPTR` | TYPE_STRPTR | STRING:1 | NATIVE_RUNTIME | 68 |
| 34 | `WSTRPTR` | TYPE_WSTRPTR | WSTRING:1 | NATIVE_RUNTIME | 69 |
| 35 | `PTR` | TYPE_PTR | ANY:1 | NATIVE_RUNTIME | 70 |
| 36 | `CASTPTR` | TYPE_PTR | TYPE,VALUE | NATIVE_RUNTIME | 71 |
| 37 | `VARPTR` | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | 72 |
| 38 | `SADD` | TYPE_PTR | STRING:1 | NATIVE_RUNTIME | 73 |
| 39 | `BIGINIT` | TYPE_BIGFLOAT | BIG_EXTERNAL_INIT | EXTFP_RUNTIME | 74 |
| 40 | `F80` | TYPE_F80 | EXTFP_CONSTRUCT | EXTFP_RUNTIME | 75 |
| 41 | `F128` | TYPE_F128 | EXTFP_CONSTRUCT | EXTFP_RUNTIME | 76 |
| 42 | `BIGF` | TYPE_BIGFLOAT | EXTFP_CONSTRUCT | EXTFP_RUNTIME | 77 |
| 43 | `BIGD` | TYPE_BIGD | EXTFP_CONSTRUCT | EXTFP_RUNTIME | 78 |
| 44 | `BALL` | TYPE_BALL | EXTFP_CONSTRUCT | EXTFP_RUNTIME | 79 |
| 45 | `SIZEOF` | TYPE_I32 | TYPE:1 | ALL | 80 |
| 46 | `OFFSETOF` | TYPE_I32 | TYPE,STRING | ALL | 81 |
| 47 | `PEEK` | TYPE_I32 | PTR:1 | NATIVE_RUNTIME | 82 |
| 48 | `PEEKB` | TYPE_U8 | PTR:1 | NATIVE_RUNTIME | 83 |
| 49 | `PEEKW` | TYPE_U16 | PTR:1 | NATIVE_RUNTIME | 84 |
| 50 | `PEEKD` | TYPE_U32 | PTR:1 | NATIVE_RUNTIME | 89 |
| 51 | `LISTLEN` | TYPE_I32 | LIST:1 | ALL | 90 |
| 52 | `LISTGET` | TYPE_OBJECT | LIST,INT | ALL | 91 |
| 53 | `LISTSET` | TYPE_BOOL | LIST,INT,ANY | ALL | 92 |
| 54 | `LISTADD` | TYPE_BOOL | LIST,ANY | ALL | 93 |
| 55 | `LISTREMOVE` | TYPE_BOOL | LIST,INT | ALL | 94 |
| 56 | `LISTCLEAR` | TYPE_BOOL | LIST:1 | ALL | 95 |
| 57 | `DICTLEN` | TYPE_I32 | DICT:1 | ALL | 96 |
| 58 | `DICTHAS` | TYPE_BOOL | DICT,STRING | ALL | 97 |
| 59 | `DICTGET` | TYPE_OBJECT | DICT,STRING | ALL | 98 |
| 60 | `DICTSET` | TYPE_BOOL | DICT,STRING,ANY | ALL | 99 |
| 61 | `DICTCLEAR` | TYPE_BOOL | DICT:1 | ALL | 100 |
| 62 | `SETLEN` | TYPE_I32 | SET:1 | ALL | 101 |
| 63 | `SETHAS` | TYPE_BOOL | SET,STRING | ALL | 102 |
| 64 | `SETADD` | TYPE_BOOL | SET,STRING | ALL | 103 |
| 65 | `SETREMOVE` | TYPE_BOOL | SET,STRING | ALL | 104 |
| 66 | `SETCLEAR` | TYPE_BOOL | SET:1 | ALL | 105 |
| 67 | `CODEPTR` | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | 106 |
| 68 | `LPTR` | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | 107 |
| 69 | `LIST_NEW` | "LIST" | NOARGS | ALL | 108 |
| 70 | `DICT_NEW` | "DICT" | NOARGS | ALL | 109 |
| 71 | `SET_NEW` | "SET" | NOARGS | ALL | 110 |
| 72 | `EOF` | TYPE_I32 | INT:1 | CONSOLE_RUNTIME | 111 |
| 73 | `LOF` | TYPE_I32 | INT:1 | CONSOLE_RUNTIME | 112 |
| 74 | `PEEKQ` | TYPE_U64 | PTR:1 | NATIVE_RUNTIME | 113 |
| 75 | `LBOUND` | TYPE_I32 | ARRAY[,INT] | ALL | 115 |
| 76 | `UBOUND` | TYPE_I32 | ARRAY[,INT] | ALL | 116 |
| 77 | `FIX` | TYPE_I32 | NOTTEXT:1 | ALL | 122 |
| 78 | `GETKEY` | TYPE_I32 | NOARGS | CONSOLE_RUNTIME | 123 |
| 79 | `INKEY` | TYPE_I32 | FLAGS[,STATE] | CONSOLE_RUNTIME | 124 |
| 80 | `CSRLIN` | TYPE_I32 | NOARGS | ALL | 125 |
| 81 | `POS` | TYPE_I32 | NOARGS | ALL | 126 |
| 82 | `STRING` | TYPE_STRING | ANY,ANY | ALL | 130 |
| 83 | `ISNAN` | TYPE_BOOL | NUMONLY:1 | ALL | 132 |
| 84 | `ISINF` | TYPE_BOOL | NUMONLY:1 | ALL | 133 |
| 85 | `ISFINITE` | TYPE_BOOL | NUMONLY:1 | ALL | 134 |
| 86 | `VALI8` | "I8" | PARSE:STRING[,OUT:I8[,OUT:I32]][,LAX] | ALL | 136 |
| 87 | `VALU8` | "U8" | PARSE:STRING[,OUT:U8[,OUT:I32]][,LAX] | ALL | 137 |
| 88 | `VALI16` | "I16" | PARSE:STRING[,OUT:I16[,OUT:I32]][,LAX] | ALL | 138 |
| 89 | `VALU16` | "U16" | PARSE:STRING[,OUT:U16[,OUT:I32]][,LAX] | ALL | 139 |
| 90 | `VALI32` | "I32" | PARSE:STRING[,OUT:I32[,OUT:I32]][,LAX] | ALL | 140 |
| 91 | `VALU32` | "U32" | PARSE:STRING[,OUT:U32[,OUT:I32]][,LAX] | ALL | 141 |
| 92 | `VALI64` | "I64" | PARSE:STRING[,OUT:I64[,OUT:I32]][,LAX] | ALL | 142 |
| 93 | `VALU64` | "U64" | PARSE:STRING[,OUT:U64[,OUT:I32]][,LAX] | ALL | 143 |
| 94 | `VALF32` | "F32" | PARSE:STRING[,OUT:F32[,OUT:I32]][,LAX] | ALL | 144 |
| 95 | `VALF64` | "F64" | PARSE:STRING[,OUT:F64[,OUT:I32]][,LAX] | ALL | 145 |
| 96 | `_UXB_VAL_STATUS` | "I32" | STRING,I32,I32 | ALL | 147 |
| 97 | `_UXB_VALI8_VALUE` | "I8" | STRING,I32 | ALL | 148 |
| 98 | `_UXB_VALU8_VALUE` | "U8" | STRING,I32 | ALL | 149 |
| 99 | `_UXB_VALI16_VALUE` | "I16" | STRING,I32 | ALL | 150 |
| 100 | `_UXB_VALU16_VALUE` | "U16" | STRING,I32 | ALL | 151 |
| 101 | `_UXB_VALI32_VALUE` | "I32" | STRING,I32 | ALL | 152 |
| 102 | `_UXB_VALU32_VALUE` | "U32" | STRING,I32 | ALL | 153 |
| 103 | `_UXB_VALI64_VALUE` | "I64" | STRING,I32 | ALL | 154 |
| 104 | `_UXB_VALU64_VALUE` | "U64" | STRING,I32 | ALL | 155 |
| 105 | `_UXB_VALF32_VALUE` | "F32" | STRING,I32 | ALL | 156 |
| 106 | `_UXB_VALF64_VALUE` | "F64" | STRING,I32 | ALL | 157 |
| 107 | `VALI8N` | "I8" | PARSE:STRING[,OUT:I8N[,OUT:I32]][,LAX] | ALL | 159 |
| 108 | `VALU8N` | "U8" | PARSE:STRING[,OUT:U8N[,OUT:I32]][,LAX] | ALL | 160 |
| 109 | `VALI16N` | "I16" | PARSE:STRING[,OUT:I16N[,OUT:I32]][,LAX] | ALL | 161 |
| 110 | `VALU16N` | "U16" | PARSE:STRING[,OUT:U16N[,OUT:I32]][,LAX] | ALL | 162 |
| 111 | `VALI32N` | "I32" | PARSE:STRING[,OUT:I32N[,OUT:I32]][,LAX] | ALL | 163 |
| 112 | `VALU32N` | "U32" | PARSE:STRING[,OUT:U32N[,OUT:I32]][,LAX] | ALL | 164 |
| 113 | `VALI64N` | "I64" | PARSE:STRING[,OUT:I64N[,OUT:I32]][,LAX] | ALL | 165 |
| 114 | `VALU64N` | "U64" | PARSE:STRING[,OUT:U64N[,OUT:I32]][,LAX] | ALL | 166 |

D30/F30 ile bilinen farklar: VAL/VALINT tarihsel public kalıntısı; `_UXB_` iç taşıyıcılar; TipN sonuç TypeId kontrolü; ROUND ve LEN seçicileri hedef olarak açık kodlama. Public yüzeyin otoritesi karar + semantic + runtime kabulüdür, bu tablo tek başına değildir.

## 2. Statement dispatch

| Sözcük | Handler | Lookahead | Lookahead handler | Satır |
|---|---|---|---|---:|
| `PRINT` | STMT_HANDLER_PRINT | — | 0 | 113 |
| `INLINE` | STMT_HANDLER_INLINE | — | 0 | 114 |
| `CALL` | STMT_HANDLER_CALL | — | 0 | 115 |
| `SHELL` | STMT_HANDLER_SHELL | — | 0 | 116 |
| `IF` | STMT_HANDLER_IF | — | 0 | 118 |
| `SELECT` | STMT_HANDLER_SELECT | — | 0 | 119 |
| `FOR` | STMT_HANDLER_FOR | EACH | STMT_HANDLER_FOR_EACH | 120 |
| `WHILE` | STMT_HANDLER_WHILE | — | 0 | 121 |
| `DO` | STMT_HANDLER_DO | EACH | STMT_HANDLER_DO_EACH | 122 |
| `GOTO` | STMT_HANDLER_GOTO | — | 0 | 123 |
| `GOSUB` | STMT_HANDLER_GOSUB | — | 0 | 124 |
| `RETURN` | STMT_HANDLER_RETURN | — | 0 | 125 |
| `EXIT` | STMT_HANDLER_EXIT | — | 0 | 126 |
| `CONTINUE` | STMT_HANDLER_EXIT | — | 0 | 127 |
| `END` | STMT_HANDLER_END | — | 0 | 128 |
| `TRY` | STMT_HANDLER_TRY | — | 0 | 129 |
| `THROW` | STMT_HANDLER_THROW | — | 0 | 130 |
| `ASSERT` | STMT_HANDLER_ASSERT | — | 0 | 131 |
| `DELETE` | STMT_HANDLER_DELETE | — | 0 | 132 |
| `DECLARE` | STMT_HANDLER_DECLARE | — | 0 | 134 |
| `SUB` | STMT_HANDLER_SUB | — | 0 | 135 |
| `FUNCTION` | STMT_HANDLER_FUNCTION | — | 0 | 136 |
| `CONST` | STMT_HANDLER_CONST | — | 0 | 137 |
| `DIM` | STMT_HANDLER_DIM | — | 0 | 138 |
| `STATIC` | STMT_HANDLER_DIM | — | 0 | 139 |
| `REDIM` | STMT_HANDLER_REDIM | — | 0 | 140 |
| `TYPE` | STMT_HANDLER_TYPE | — | 0 | 141 |
| `STRUCT` | STMT_HANDLER_TYPE | — | 0 | 142 |
| `UNION` | STMT_HANDLER_TYPE | — | 0 | 143 |
| `CLASS` | STMT_HANDLER_CLASS | — | 0 | 144 |
| `ABSTRACT` | STMT_HANDLER_CLASS | CLASS | STMT_HANDLER_CLASS | 145 |
| `FINAL` | STMT_HANDLER_CLASS | CLASS | STMT_HANDLER_CLASS | 146 |
| `SEALED` | STMT_HANDLER_CLASS | CLASS | STMT_HANDLER_CLASS | 147 |
| `INTERFACE` | STMT_HANDLER_INTERFACE | — | 0 | 148 |
| `ENUM` | STMT_HANDLER_ENUM | — | 0 | 149 |
| `NAMESPACE` | STMT_HANDLER_NAMESPACE | — | 0 | 150 |
| `MODULE` | STMT_HANDLER_MODULE | — | 0 | 151 |
| `MAIN` | STMT_HANDLER_MAIN | — | 0 | 152 |
| `USING` | STMT_HANDLER_USING | — | 0 | 153 |
| `ALIAS` | STMT_HANDLER_ALIAS | — | 0 | 154 |
| `DEFINT` | STMT_HANDLER_DEFTYPE | — | 0 | 155 |
| `DEFLNG` | STMT_HANDLER_DEFTYPE | — | 0 | 156 |
| `DEFSNG` | STMT_HANDLER_DEFTYPE | — | 0 | 157 |
| `DEFDBL` | STMT_HANDLER_DEFTYPE | — | 0 | 158 |
| `DEFEXT` | STMT_HANDLER_DEFTYPE | — | 0 | 159 |
| `DEFSTR` | STMT_HANDLER_DEFTYPE | — | 0 | 160 |
| `DEFBYT` | STMT_HANDLER_DEFTYPE | — | 0 | 161 |
| `SETSTRINGSIZE` | STMT_HANDLER_SETSTRINGSIZE | — | 0 | 162 |
| `INCLUDE` | STMT_HANDLER_INCLUDE | — | 0 | 163 |
| `LIBTYPE` | STMT_HANDLER_LIBTYPE | — | 0 | 164 |
| `IMPORT` | STMT_HANDLER_IMPORT | — | 0 | 165 |
| `INPUT` | STMT_HANDLER_INPUT | — | 0 | 167 |
| `INPUTF` | STMT_HANDLER_INPUTF | — | 0 | 168 |
| `OPEN` | STMT_HANDLER_OPEN | — | 0 | 169 |
| `CLOSE` | STMT_HANDLER_CLOSE | — | 0 | 170 |
| `GET` | STMT_HANDLER_GET | — | 0 | 171 |
| `PUT` | STMT_HANDLER_PUT | — | 0 | 172 |
| `SEEK` | STMT_HANDLER_SEEK | — | 0 | 173 |
| `LOCATE` | STMT_HANDLER_LOCATE | — | 0 | 174 |
| `COLOR` | STMT_HANDLER_COLOR | — | 0 | 175 |
| `CLS` | STMT_HANDLER_CLS | — | 0 | 176 |
| `INC` | STMT_HANDLER_INC | — | 0 | 177 |
| `DEC` | STMT_HANDLER_DEC | — | 0 | 178 |
| `RANDOMIZE` | STMT_HANDLER_RANDOMIZE | — | 0 | 179 |
| `POKEB` | STMT_HANDLER_POKEB | — | 0 | 180 |
| `POKEW` | STMT_HANDLER_POKEW | — | 0 | 181 |
| `POKED` | STMT_HANDLER_POKED | — | 0 | 182 |
| `POKE` | STMT_HANDLER_POKE | — | 0 | 183 |
| `MEMCOPYB` | STMT_HANDLER_MEMCOPYB | — | 0 | 184 |
| `MEMFILLB` | STMT_HANDLER_MEMFILLB | — | 0 | 185 |
| `POKES` | STMT_HANDLER_POKES | — | 0 | 186 |
| `MEMCOPYW` | STMT_HANDLER_MEMCOPYW | — | 0 | 187 |
| `MEMCOPYD` | STMT_HANDLER_MEMCOPYD | — | 0 | 188 |
| `MEMFILLW` | STMT_HANDLER_MEMFILLW | — | 0 | 189 |
| `MEMFILLD` | STMT_HANDLER_MEMFILLD | — | 0 | 190 |
| `SETNEWOFFSET` | STMT_HANDLER_SETNEWOFFSET | — | 0 | 191 |
| `VIRTUAL` | STMT_HANDLER_VIRTUAL | — | 0 | 192 |
| `POKEQ` | STMT_HANDLER_POKEQ | — | 0 | 193 |
| `MEMCOPYQ` | STMT_HANDLER_MEMCOPYQ | — | 0 | 194 |
| `MEMFILLQ` | STMT_HANDLER_MEMFILLQ | — | 0 | 195 |
| `EVENT` | STMT_HANDLER_EVENT | — | 0 | 196 |
| `THREAD` | STMT_HANDLER_THREAD | — | 0 | 197 |
| `PARALEL` | STMT_HANDLER_PARALEL | — | 0 | 198 |
| `PIPE` | STMT_HANDLER_PIPE | — | 0 | 199 |
| `SLOT` | STMT_HANDLER_SLOT | — | 0 | 200 |
| `ON` | STMT_HANDLER_ON | — | 0 | 201 |
| `OFF` | STMT_HANDLER_OFF | — | 0 | 202 |
| `TRIGGER` | STMT_HANDLER_TRIGGER | — | 0 | 203 |

## 3. Surface / MIR coverage farkları (mekanik)

Bu liste registry drift incelemesine yarar. Deyim, type, target suffix ve iç isimler dahil; MIR gerektirmeyenler mevcut no-emit sözleşmesinden doğrulanır. Desteklenmeyen özelliği sırf farkı azaltmak için registryye ekleme.

- Ortak: 268. Yalnız surface: 73. Yalnız MIR: 0.
- Surface-only: `!`, `!=`, `&&`, `**`, `**=`, `==`, `?`, `ABI`, `ALIGN`, `CIMP`, `ENUM`, `EQA`, `EQV`, `FALSE`, `IDA`, `IDB`, `IFF`, `IMP`, `INF`, `ISFINITE`, `ISINF`, `ISNAN`, `LOCK`, `MEMCOPY`, `MEMCOPYQ`, `MEMFILL`, `MEMFILLQ`, `NAN`, `NAND`, `NATIVE`, `NCIMP`, `NIMP`, `NOR`, `NOTA`, `NOTB`, `NXOR`, `ONE`, `PACK`, `PEEK`, `PEEKQ`, `PEEKS`, `POKEQ`, `SHELL`, `STRUCT`, `TASK`, `TASKGROUP`, `TRUE`, `UNION`, `UNSAFE`, `VALF32`, `VALF64`, `VALI16`, `VALI16N`, `VALI32`, `VALI32N`, `VALI64`, `VALI64N`, `VALI8`, `VALI8N`, `VALU16`, `VALU16N`, `VALU32`, `VALU32N`, `VALU64`, `VALU64N`, `VALU8`, `VALU8N`, `WEND`, `XNOR`, `ZERO`, `|>`, `||`, `~`
- MIR-only: 

## 4. 46 kütüphane klasörü — gerçek kaynak yüzeyi

| Klasör | BASIC/UX dosya | Deklarasyon | Aynı adlı runtime_ext kaynak dosyası | CALL(DLL) literal adları |
|---|---:|---:|---:|---|
| uxaimath | 1 | 47 | 2 | uxaimath.dll |
| uxarchive | 2 | 10 | 1 | uxarchive.dll |
| uxcapi | 1 | 109 | 3 | uxcapi.dll |
| uxclazz | 1 | 7 | 0 | — |
| uxclz | 2 | 53 | 3 | uxclz.dll |
| uxcollections | 1 | 211 | 2 | uxcollections.dll |
| uxcompress | 2 | 22 | 1 | uxcompress.dll |
| uxconfig | 1 | 17 | 1 | uxconfig.dll |
| uxcrypto | 2 | 28 | 1 | uxcrypto.dll |
| uxdataframe | 1 | 32 | 2 | uxdataframe.dll |
| uxdataset | 1 | 35 | 2 | uxdataset.dll |
| uxdatetime | 1 | 13 | 1 | uxdatetime.dll |
| uxfs | 1 | 24 | 1 | uxfs.dll |
| uxgraph | 1 | 31 | 2 | uxgraph.dll |
| uxgsl | 25 | 260 | 3 | uxgsl.dll |
| uxhttp | 2 | 32 | 1 | uxhttp.dll |
| uxjson | 2 | 34 | 1 | uxjson.dll |
| uxjsruntime | 1 | 25 | 27 | uxjsrt.dll |
| uxllama | 1 | 18 | 2 | uxllama.dll |
| uxllamax | 1 | 19 | 0 | uxllama.dll |
| uxlog | 1 | 14 | 1 | uxlog.dll |
| uxlogic | 1 | 20 | 2 | uxlogic.dll |
| uxmath | 1 | 42 | 2 | uxmath.dll |
| uxmathcore | 1 | 51 | 2 | uxmathcore.dll |
| uxmatrix | 1 | 35 | 2 | uxmatrix.dll |
| uxnn | 1 | 34 | 2 | uxnn.dll |
| uxnn2 | 1 | 24 | 2 | uxnn2.dll |
| uxnn3 | 1 | 34 | 2 | uxnn3.dll |
| uxonnx | 1 | 22 | 2 | uxonnx.dll |
| uxonnx2 | 1 | 43 | 2 | uxonnx2.dll |
| uxpath | 1 | 15 | 1 | uxpath.dll |
| uxprocess | 1 | 13 | 1 | uxprocess.dll |
| uxpython | 1 | 20 | 2 | uxpython.dll |
| uxraylib | 4 | 354 | 4 | uxraylib.dll |
| uxraylib_s100 | 1 | 101 | 0 | uxraylib.dll |
| uxraylib_s60 | 1 | 61 | 0 | uxraylib.dll |
| uxregex | 2 | 22 | 1 | uxregex.dll |
| uxscalar_module | 1 | 4 | 1 | uxscalar_module.dll |
| uxsdl3 | 1 | 335 | 0 | uxsdl3.dll |
| uxsqlite | 2 | 42 | 1 | uxsqlite.dll |
| uxstats | 2 | 83 | 2 | uxstats.dll, uxstats2.dll |
| uxsystem | 1 | 26 | 1 | uxsystem.dll |
| uxtensor | 1 | 39 | 2 | uxtensor.dll |
| uxterminal | 1 | 18 | 1 | uxterminal.dll |
| uxuuid | 1 | 10 | 1 | uxuuid.dll |
| uxwasmrt | 1 | 16 | 166 | uxwasmrt.dll |

Ayrıntı `04_KAYNAK_IMZALARI.tsv`. Declaration sayısı public işlev sayısı değildir (namespace, sınıf, tekrar, private vb. dahil). Literal DLL dışı dinamik çağrılar bu sütunda bulunmayabilir; aynı adlı runtime_ext bulunmaması provider yok demek değildir. ABI ve algoritma gerçek testi bu turda yok. F30-09/10 ortak paket/lifecycle kurallarını uygula.

### Klasör başına dosya listesi

**uxaimath:** `libsx/uxaimath/uxaimath.bas`

**uxarchive:** `libsx/uxarchive/uxarchive.bas`; `libsx/uxarchive/uxarchive_easy.bas`

**uxcapi:** `libsx/uxcapi/uxcapi.bas`

**uxclazz:** `libsx/uxclazz/uxclazz_support.bas`

**uxclz:** `libsx/uxclz/uxclz.bas`; `libsx/uxclz/uxclz_object.bas`

**uxcollections:** `libsx/uxcollections/uxcollections.bas`

**uxcompress:** `libsx/uxcompress/uxcompress.bas`; `libsx/uxcompress/uxcompress_easy.bas`

**uxconfig:** `libsx/uxconfig/uxconfig.bas`

**uxcrypto:** `libsx/uxcrypto/uxcrypto.bas`; `libsx/uxcrypto/uxcrypto_easy.bas`

**uxdataframe:** `libsx/uxdataframe/uxdataframe.bas`

**uxdataset:** `libsx/uxdataset/uxdataset.bas`

**uxdatetime:** `libsx/uxdatetime/uxdatetime.bas`

**uxfs:** `libsx/uxfs/uxfs.bas`

**uxgraph:** `libsx/uxgraph/uxgraph.bas`

**uxgsl:** `libsx/uxgsl/generated/modules/gsl_sf_airy.bas`; `libsx/uxgsl/generated/modules/gsl_sf_bessel.bas`; `libsx/uxgsl/generated/modules/gsl_sf_coulomb.bas`; `libsx/uxgsl/generated/modules/gsl_sf_coupling.bas`; `libsx/uxgsl/generated/modules/gsl_sf_debye.bas`; `libsx/uxgsl/generated/modules/gsl_sf_erf.bas`; `libsx/uxgsl/generated/modules/gsl_sf_exp.bas`; `libsx/uxgsl/generated/modules/gsl_sf_expint.bas`; `libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas`; `libsx/uxgsl/generated/modules/gsl_sf_gamma.bas`; `libsx/uxgsl/generated/modules/gsl_sf_gegenbauer.bas`; `libsx/uxgsl/generated/modules/gsl_sf_hermite.bas`; `libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas`; `libsx/uxgsl/generated/modules/gsl_sf_laguerre.bas`; `libsx/uxgsl/generated/modules/gsl_sf_lambert.bas`; `libsx/uxgsl/generated/modules/gsl_sf_legendre.bas`; `libsx/uxgsl/generated/modules/gsl_sf_log.bas`; `libsx/uxgsl/generated/modules/gsl_sf_psi.bas`; `libsx/uxgsl/generated/modules/gsl_sf_sincos_pi.bas`; `libsx/uxgsl/generated/modules/gsl_sf_synchrotron.bas`; `libsx/uxgsl/generated/modules/gsl_sf_transport.bas`; `libsx/uxgsl/generated/modules/gsl_sf_trig.bas`; `libsx/uxgsl/generated/modules/gsl_sf_zeta.bas`; `libsx/uxgsl/generated/uxgsl_scalar_auto.bas`; `libsx/uxgsl/uxgsl.bas`

**uxhttp:** `libsx/uxhttp/uxhttp.bas`; `libsx/uxhttp/uxhttp_easy.bas`

**uxjson:** `libsx/uxjson/uxjson.bas`; `libsx/uxjson/uxjson_easy.bas`

**uxjsruntime:** `libsx/uxjsruntime/uxjsruntime.bas`

**uxllama:** `libsx/uxllama/uxllama.bas`

**uxllamax:** `libsx/uxllamax/uxllamax.bas`

**uxlog:** `libsx/uxlog/uxlog.bas`

**uxlogic:** `libsx/uxlogic/uxlogic.bas`

**uxmath:** `libsx/uxmath/uxmath.bas`

**uxmathcore:** `libsx/uxmathcore/uxmathcore.bas`

**uxmatrix:** `libsx/uxmatrix/uxmatrix.bas`

**uxnn:** `libsx/uxnn/uxnn.bas`

**uxnn2:** `libsx/uxnn2/uxnn2.bas`

**uxnn3:** `libsx/uxnn3/uxnn3.bas`

**uxonnx:** `libsx/uxonnx/uxonnx.bas`

**uxonnx2:** `libsx/uxonnx2/uxonnx2.bas`

**uxpath:** `libsx/uxpath/uxpath.bas`

**uxprocess:** `libsx/uxprocess/uxprocess.bas`

**uxpython:** `libsx/uxpython/uxpython.bas`

**uxraylib:** `libsx/uxraylib/uxraylib.bas`; `libsx/uxraylib/uxraylib_3d_cpu.bas`; `libsx/uxraylib/uxraylib_math.bas`; `libsx/uxraylib/uxraylib_math_core.bas`

**uxraylib_s100:** `libsx/uxraylib_s100/uxraylib.bas`

**uxraylib_s60:** `libsx/uxraylib_s60/uxraylib.bas`

**uxregex:** `libsx/uxregex/uxregex.bas`; `libsx/uxregex/uxregex_easy.bas`

**uxscalar_module:** `libsx/uxscalar_module/uxscalar_module.bas`

**uxsdl3:** `libsx/uxsdl3/uxsdl3.bas`

**uxsqlite:** `libsx/uxsqlite/uxsqlite.bas`; `libsx/uxsqlite/uxsqlite_easy.bas`

**uxstats:** `libsx/uxstats/uxstats.bas`; `libsx/uxstats/uxstats2.bas`

**uxsystem:** `libsx/uxsystem/uxsystem.bas`

**uxtensor:** `libsx/uxtensor/uxtensor.bas`

**uxterminal:** `libsx/uxterminal/uxterminal.bas`

**uxuuid:** `libsx/uxuuid/uxuuid.bas`

**uxwasmrt:** `libsx/uxwasmrt/uxwasmrt.bas`