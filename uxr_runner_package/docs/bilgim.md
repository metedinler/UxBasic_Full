bilgim.md
Mete abi, son `src.zip` durumuna göre net mimari hükmüm şu:

```text
uXBasic artık oyuncak bir BASIC derleyicisi değil.
Geniş bir compiler mimarisi kurulmuş durumda.

Ama dil yüzeyi çok hızlı büyüdüğü için bazı kararlar lexer/parser/AST/MIR/interpreter/backend katmanlarında aynı anda kapanmamış.
Şu an en büyük risk: “anahtar tanınıyor ama her katmanda aynı davranmıyor” sorunu.
```

## 1. Genel durum

Kaynak ağacında şu ana katmanlar var:

```text
src/parser
src/semantic
src/mir
src/interpreter
src/runtime
src/codegen/js
src/codegen/wasm
src/codegen/x64
src/codegen/x86
src/backend
src/cli
src/build
src/layout
src/symbols
src/type_binding
src/surface
src/common
```

Bu iyi. Çünkü program tek dosyalık karmaşa olmaktan çıkmış. Lexer, parser, AST, semantic, HIR/MIR, runtime, JS/WASM/x64 backend, CLI ve test kapıları ayrı katmanlara ayrılmış.

Sayısal yüzey olarak:

```text
Lexer keyword tablosu: 195 civarı anahtar sözcük
AST node kind listesi: 138 civarı AST düğüm türü
MIR opcode listesi: 170 civarı MIR komutu
Runtime service catalog: 72 kayıtlı servis
CLI registry: 121 civarı seçenek
```

Bu genişlik artık “küçük BASIC” değil, **çok hedefli sistem dili taslağı** seviyesine gelmiş.

Ama kalite açısından durum şöyle:

```text
Yüzey genişliği: iyi
Katman ayrımı: iyi
Test/gate fikri: iyi
CLI çıktı sözleşmesi: iyi yolda
Operatör bütünlüğü: eksik
TRUE/FALSE boolean bütünlüğü: eksik
Logic16: kaynakta yok, yama olarak dışarıda
Kütüphane gerçekliği: src içinde değil, runtime servis ve dış DLL/kitap/registry düzeyinde
JS/WASM/x64 eşitliği: tam kapanmamış
```

## 2. Mimari katman yorumu

### Lexer

Lexer tarafında `lexer_keyword_table.fbs` geniş bir anahtar sözcük listesi taşıyor. Komutlar, tipler, veri yapıları, OOP, event/thread/paralel/pipe, büyük sayı tipleri, yerel fonksiyonlar ve bellek komutları burada tanınıyor.

Güçlü taraf:

```text
Dil yüzeyi geniş şekilde lexer’a alınmış.
OPERATOR anahtar sözcüğü var.
BIGI / BIGINT / BIGD / BIGF / BALL var.
ARRAY / LIST / DICT / SET var.
THREAD / PARALEL / PIPE / SLOT var.
MAGIC var.
```

Sorunlu taraf:

```text
TRUE / FALSE normal keyword tablosunda yok.
== lexer operatörü olarak yok.
**= lexer operatörü olarak yok.
Logic16 operatörleri yok: NAND, NOR, XNOR, IMP, CIMP, NIMP, NCIMP, IDA, IDB, NOTA, NOTB.
```

Yani TRUE/FALSE bazı alt katmanlarda özel ad gibi yakalanmış ama lexer seviyesinde resmi literal değil. Bu ileride LLM eğitiminde sorun çıkarır; model “TRUE keyword mü, IDENT mi?” diye karışık veri görür.

### Parser

Parser oldukça geniş. Şunlar gerçek dosyalarda var:

```text
parser_stmt_flow.fbs
parser_stmt_io.fbs
parser_stmt_basic.fbs
parser_stmt_decl_*.fbs
parser_stmt_event_pipe.fbs
parser_expr.fbs
parser_adim08_operator_contract.fbs
```

Parser şunları karşılıyor:

```text
IF / SELECT / FOR / DO / WHILE / GOTO / GOSUB / RETURN / EXIT
PRINT / INPUT / OPEN / CLOSE / GET / PUT / SEEK / LOCATE / COLOR / CLS
DIM / REDIM / CONST
SUB / FUNCTION / DECLARE
TYPE / CLASS / INTERFACE / METHOD / PROPERTY / OPERATOR
EVENT / THREAD / PARALEL / PIPE / SLOT / ON / OFF / TRIGGER
CALL / INLINE / IMPORT / INCLUDE / USING / ALIAS / MODULE / NAMESPACE
```

Ama operatörlerde önemli mimari hata var:

```text
ParseAssignment içinde "=" assignment operatörü sayılıyor.
ParseRelation içinde "=" yok; sadece ==, <>, !=, <, >, <=, >= var.
Lexer ise == üretmiyor.
```

Bu şu anlama geliyor:

```uxbasic
IF a = b THEN
```

BASIC kökenli dil için doğal olması gereken bu ifade mevcut kaynakta güvenli şekilde kapanmamış.

Doğru kararımız şuydu:

```text
Satır başında lvalue = expr       -> assignment
IF/WHILE/expr içinde a = b        -> equality comparison
a == b                            -> modern açık equality
```

Bu henüz mevcut kaynakta tam uygulanmış değil; bunun için hazırladığımız BASIC eşitlik yaması uygulanmalı.

### AST

AST tarafı güçlü:

```text
PROGRAM, BLOCK
IDENT, NUMBER, STRING, BOOLEAN
BINARY, UNARY, TERNARY_EXPR
CALL_EXPR, FIELD_EXPR, NEW_EXPR, INDEX_EXPR
DIM_STMT, CONST_STMT, ASSIGN_STMT
PRINT_STMT, INPUT_STMT
IF_STMT, SELECT_STMT, FOR_STMT, DO_STMT
CLASS_STMT, CLASS_METHOD_DECL, CLASS_OPERATOR_DECL
EVENT_STMT, THREAD_STMT, PARALEL_STMT, PIPE_STMT, SLOT_STMT
```

Bu iyi haber: AST modeli genel olarak yeterli. Her operatör için ayrı AST node açmak gerekmez. Doğru model:

```text
BINARY.op = "AND"
BINARY.op = "NAND"
BINARY.op = "+"
BINARY.op = "=="
BINARY.left
BINARY.right
```

Ama AST interpreter tarafında sorun var:

Parser `UNARY` için operandı `right` alanına yazıyor:

```text
UNARY.right = operand
```

AST interpreter ise önce `left` sonra child arıyor; `right` fallback yok. Bu tekli operatörlerde bozulma yaratabilir.

Ternary tarafında da parser:

```text
TERNARY.left = condition
TERNARY.right = falseExpr
child[0] = trueExpr
```

AST interpreter ise child[0], child[1], child[2] gibi bekliyor. Bu da katman uyumsuzluğu.

Yani AST var ama çocuk modeli bazı düğümlerde katmanlar arasında tutarsız.

## 3. Komutlar açısından durum

Komut yüzeyi geniş ve iyi kurulmuş.

### Güçlü komut aileleri

```text
Akış:
IF, THEN, ELSE, ELSEIF, SELECT, CASE, FOR, TO, STEP, NEXT, DO, LOOP, WHILE, WEND, UNTIL, EXIT, RETURN

Yordam:
SUB, FUNCTION, DECLARE, CALL, BYREF, BYVAL, CDECL, STDCALL

Dosya/ekran:
PRINT, INPUT, OPEN, CLOSE, GET, PUT, SEEK, CLS, COLOR, LOCATE

OOP:
TYPE, CLASS, INTERFACE, IMPLEMENTS, METHOD, PROPERTY, OPERATOR, CONSTRUCTOR, DESTRUCTOR, NEW, DELETE, VIRTUAL, OVERRIDE, MAGIC

Modül:
INCLUDE, IMPORT, MODULE, NAMESPACE, USING, ALIAS, MAIN

Eşzamanlılık:
EVENT, THREAD, PARALEL, PIPE, SLOT, ON, OFF, TRIGGER

Bellek:
PEEKB, PEEKW, PEEKD, POKE, POKEB, POKEW, POKED, POKES, MEMCOPYB/W/D, MEMFILLB/W/D, SETNEWOFFSET, INC, DEC
```

Durum:

```text
Lexer: büyük oranda var.
Parser: büyük oranda var.
AST: büyük oranda var.
MIR lowering: seçici/parçalı.
AST interpreter: bazıları var, bazıları fail-closed.
MIR interpreter: temel aritmetik/akış var, geniş yüzey parçalı.
x64/js/wasm backend: hedefe göre değişken.
```

Yani “komut tanınıyor” ile “her hedefte çalışıyor” aynı şey değil. Bizim artık her komut için şu matrisi tutmamız lazım:

```text
Keyword var mı?
Parser node var mı?
AST contract var mı?
Semantic/type kontrol var mı?
MIR lowering var mı?
AST interpreter çalıştırıyor mu?
MIR interpreter çalıştırıyor mu?
x64 emit var mı?
JS emit var mı?
WASM emit var mı?
Test var mı?
```

## 4. Fonksiyonlar açısından durum

Yerel fonksiyonlar lexer’da var:

```text
SETSTRINGSIZE, TIMER, LOF, EOF, LEN, MID, STR, VAL, ABS, INT,
UCASE, LCASE, ASC, CHR, LTRIM, RTRIM, SPACE, SGN,
SQRT, SIN, COS, TAN, ATN, EXP, LOG,
INKEY, GETKEY, VARPTR, SADD, LPTR, CODEPTR, SIZEOF, OFFSETOF,
CINT, CLNG, CDBL, CSNG, FIX, SQR, RND, RANDOMIZE
```

Parser shared tarafında intrinsic doğrulama izleri var. Runtime service catalog tarafında da matematik/string/dosya servisleri var.

Durum:

```text
Temel matematik/string fonksiyonları: iyi yolda.
Dosya bilgi fonksiyonları EOF/LOF: özel doğrulama var.
Adres fonksiyonları VARPTR/SADD/LPTR/CODEPTR: lexer/parser yüzeyinde var; hedefe göre dikkat ister.
RND/RANDOMIZE/TIMER: runtime servisleri var.
```

Ama burada da hedef farkı var:

```text
JS/WASM tarafında her fonksiyonun birebir emitter karşılığı olmayabilir.
x64 tarafında bazıları runtime call olarak çözülüyor.
AST/MIR interpreter bazılarını doğrudan, bazılarını runtime dispatch ile çözmeye çalışıyor.
```

## 5. Operatörler açısından durum

Operatör konusu hâlâ en kritik açık.

Mevcut kaynakta lexer sembollü operatör listesi şuna yakın:

```text
<<=  >>=
++   --   +=   -=   *=   /=   \=   %=   &=   |=   ^=   =+   =-
**   <<   >>   <=   >=   <>   !=   &&   ||   |>
+    -    *    /    \    %    =    <    >    @    #
(    )    [    ]    ,    :    ;    .    |    &    !    ~    ?
```

Kelime operatörleri:

```text
AND, OR, NOT, XOR, MOD, SHL, SHR, ROL, ROR
```

Ama eksikler ve çelişkiler:

```text
== lexer’da yok.
**= lexer’da yok.
= parser expression içinde assignment sayılıyor.
IF a = b THEN BASIC eşitlik olarak kapanmamış.
TRUE/FALSE keyword değil.
Logic16 yok.
^ bazı x64/js noktalarında POW gibi, bazı yerlerde XOR gibi ele alınmış.
& x64 capability tarafında STR_CONCAT olarak eşlenmiş; bu dil kararıyla çakışıyor.
UNARY ve TERNARY AST child modeli uyumsuz.
```

Önceki yama paketlerimiz neden gerekliydi?

Çünkü sadece lexer’a `==` eklemek yetmez. Şu katmanların aynı sözleşmeye çekilmesi gerekiyor:

```text
lexer
parser operator contract
parser_expr
AST child model
AST interpreter
semantic type inference
MIR lowering
MIR model/opcode registry
MIR evaluator
MIR interpreter
JS emitter
WASM emitter
x64 emitter/capability
surface/gate
tests
```

Şu an kaynak kodun doğal durumu: **operatörler geniş ama henüz kanonik sözleşmeye tam bağlanmamış.**

## 6. Veri tipleri açısından durum

Lexer ve parser shared tarafında güçlü tip yüzeyi var:

```text
I8, U8, I16, U16, I32, U32, I64, U64
F32, F64, F80, F128
BIGF, BIGD, BALL, BIGI, BIGINT
BOOLEAN, STRING, OBJECT
PTR, STRPTR
ARRAY, LIST, DICT, SET
BYREF, BYVAL
CDECL, STDCALL
```

Ayrıca parser shared içinde alias/canonical tip izleri var:

```text
INTEGER -> I32
SINGLE/SNG -> F32
DOUBLE/DBL -> F64
F80/EXTENDED/EXT -> F80
F128/FLOAT128/QUAD -> F128
BIGF/BIGFLOAT -> BIGF
BIGD/BIGDECIMAL -> BIGD
BIGI/BIGINT/BIG_INTEGER -> BIGINT
```

Bu iyi. LLM eğitimi için de çok iyi, çünkü eski BASIC/FreeBASIC dokümanındaki tipleri uXBasic tiplerine çevirebiliriz.

Durum:

```text
Tip adları: güçlü
Tip canonicalization: var
Type binding: var
Layout katmanı: var
Extfp policy: var
Ama F80/F128/BIGD/BIGF/BALL gerçek çalışma zamanı dış DLL/kütüphane ile tamamlanmalı.
```

## 7. Veri yapıları açısından durum

Dil yüzeyinde:

```text
ARRAY
LIST
DICT
SET
OBJECT
TYPE
CLASS
```

AST tarafında:

```text
INDEX_EXPR
ARRAY_NEW / ARRAY_LOAD / ARRAY_STORE MIR tarafında
OBJECT_NEW / FIELD_LOAD / FIELD_STORE MIR tarafında
TYPE_FIELD / CLASS_FIELD / CLASS_PROPERTY_DECL
```

Runtime tarafında `exec_collections.fbs` var. Bu iyi işaret.

Ama şunu ayırmak lazım:

```text
ARRAY çekirdek derleyici veri yapısıdır.
LIST/DICT/SET daha çok runtime/kütüphane/collection davranışı ister.
```

Yani:

```text
ARRAY: compiler + layout + MIR + backend ile daha doğal kapanır.
LIST/DICT/SET: runtime service / collection library ile güçlenir.
```

Bu noktada kitaplarda yazdığımız LIST/DICT/SET örnekleri doğru hedef ama mevcut kaynakta her hedef için aynı olgunlukta olmayabilir.

## 8. Kütüphaneler açısından durum

Senin dediğin doğru: **asıl kütüphaneler src klasöründe değil.**

`src` içinde olan şey daha çok:

```text
runtime service catalog
library route registry
FFI registry
interop manifest
DLL/API çağrı köprüsü
native/web diagnostic gate
```

`runtime_service_catalog.fbs` içinde 72 servis sözleşmesi var. Aileler:

```text
console: PRINT, INPUT, CLS, COLOR, LOCATE
string: LEN, CONCAT, LEFT, RIGHT, MID, COMPARE, UPPER, LOWER, TRIM, ASC, CHR, VAL, STR
math: ABS, SQRT, SIN, COS, TAN, ATN, LOG, EXP, SGN, FIX, INT, RND, RANDOMIZE, TIMER
memory: PEEK, POKE, MEM_LOAD, MEM_STORE, MEM_COPY, MEM_FILL
file: OPEN, CLOSE, READ, WRITE, SEEK, DELETE, EOF, LOF
ffi: DLL_LOAD, DLL_CALL, API_CALL, INLINE_NATIVE
library: LIBRARY_CALL, JSON, REGEX, HTTP, OS, LLAMA, LUA, PROLOG, SQLITE
browser: CANVAS, AUDIO, INPUT, FILE, FETCH, WEBGPU
wasm/host: WASM_IMPORT, WASM_EXPORT, HOST_CALL
extfp: EXTFP_CALL
```

Bu iyi bir servis mimarisi.

Ama gerçek kütüphane paketleri:

```text
uxstats
uxstats2
uxmatrix
uxtensor
uxdataframe
uxdataset
uxgraph
uxnn
uxnn2
uxnn3
uxaimath
uxonnx
uxonnx2
uxllama
uxcollections
uxmath
uxmathcore
```

bunlar `src.zip` içinde değil. Kaynakta sadece bazı hata loglarında ve registry izlerinde görünüyor. Hata seed dosyasında örneğin şunlar var:

```text
duckdb.h not found
ONNX Runtime headers not found
uxcollections.dll build failed
uxmatrix OpenBLAS/LAPACKE build failed
uxnn OpenBLAS build failed
uxstats.dll build failed
uxtensor OpenBLAS build failed
```

Bu bize şunu söylüyor:

```text
Kütüphane mimarisi düşünülmüş.
Dış DLL/kütüphane paketleri ayrı.
Ama src tek başına bu kütüphanelerin gerçek kodu değildir.
```

Bu yüzden durumumuz:

```text
uXBasic compiler çekirdeği kütüphane çağrısını taşıyabilecek durumda.
Ama kütüphanelerin “gerçek çalışma garantisi” src.zip içinden kanıtlanamaz.
Bunu dist/libraries, runtime_ext, dll build logları ve smoke testlerle ayrıca doğrulamak gerekir.
```

## 9. CLI ve çıktı sözleşmesi

ADIM41 tarafı kaynakta var:

```text
cli_registry_adim41.fbs
cli_output_contract_adim41.fbs
main_cli_bridge_adim41.fbs
main_output_contract_bridge_adim41_ext.fbs
```

Bu iyi. Çünkü LLM eğitim veri fabrikası için CLI çıktıları şart:

```text
tokens.json
ast.json
semantic.json
symbol_table.json
type_table.json
mir_full.json
mir_verify.json
stdout.txt
stderr.txt
run_report.json
program.js
program.wat
index.html
manifest.json
```

Ama kaynakta hâlâ şu seçenekler registry içinde görünüyor:

```text
--ayikla
--sessiz
--semantik
```

Daha önce bunların kaldırılması kararını vermiştik. Eğer bu `src.zip` en son uygulanmış kaynaksa, bu karar henüz tam temizlenmemiş. Kullanıcıya göstermeyebiliriz ama CLI registry ve help yüzeyinde kalmamalılar.

## 10. Bizim şu anki durumumuz

Benim teknik hükmüm:

```text
1. Mimari omurga iyi.
2. Dil yüzeyi çok geniş.
3. Test/gate kültürü doğru yönde.
4. CLI çıktı sözleşmesi LLM veri fabrikası için uygun hale geliyor.
5. Parser yüzeyi çoğu komutu tanıyor.
6. AST/MIR/backend katmanlarında birçok bağlantı var.
7. Ama genişleyen yüzeyin hepsi aynı olgunlukta değil.
```

Asıl kalan sorunlar:

```text
A) Operatör sözleşmesi tüm katmanlarda kapanmalı.
B) TRUE/FALSE lexer literal olmalı.
C) Logic16 tüm katmanlara uygulanmalı.
D) = / == BASIC-modern eşitlik kararı uygulanmalı.
E) Unary/Ternary AST child modeli düzeltilmeli.
F) & ve ^ anlam çakışmaları temizlenmeli.
G) CLI registry eski Türkçe seçeneklerden arındırılmalı.
H) LIST/DICT/SET ve dış kütüphaneler için gerçek smoke testler ayrılmalı.
I) Runtime service catalog ile gerçek DLL/kütüphane paketleri arasında manifest bağ kurulmalı.
J) Her komut için layer matrix otomatik üretilmeli.
```

## 11. En doğru sıradaki çalışma planı

Bence bundan sonra sırayı şöyle yapmalıyız:

### 1. Operatör yamaları uygulanacak

Sıra:

```text
1. uXBasic_OPERATOR_BASIC_ESITLIK_YAMA_PAKETI
2. uXBasic_LOGIC16_TUM_KATMAN_YAMA_PAKETI
```

Bunlar uygulanmadan kitap ve LLM veri seti karışır. Çünkü eski BASIC dokümanları `IF A = B THEN` kullanıyor. Biz bunu doğru yorumlamazsak model de yanlış öğrenir.

### 2. Operatör layer testleri çalışacak

Şunlar zorunlu:

```text
tokens.json: == tek OP token
tokens.json: TRUE/FALSE keyword/literal
AST: IF a = b -> BINARY "="
AST: a = b statement -> ASSIGN_STMT
MIR: =/== -> EQ
MIR: ** -> POW
MIR: ^ -> XOR
x64/js/wasm: aynı anlam
```

### 3. CLI temizlenecek

```text
--ayikla
--sessiz
--semantik
```

kitapta ve public help içinde görünmemeli. İçeride legacy hata mesajı olarak kalacaksa “removed option” şeklinde kalmalı.

### 4. Kütüphane gerçekliği ayrı test edilecek

`src` çekirdek başka, `dist/libraries` başka. Her kütüphane için:

```text
build log
dll exists
header exists
smoke test
uXBasic örneği
stdout
runtime report
```

alınmalı.

### 5. LLM veri fabrikası başlatılacak

Operatör ve boolean düzelmeden veri fabrikasına başlamak yanlış olur. Çünkü veri seti hatalı dil gerçekliğini öğrenir.

## 12. Kısa sonuç

Mete abi, programın geldiği durum bence şöyle:

```text
uXBasic’in mimarisi artık gerçek bir compiler projesi seviyesine çıkmış.
Komut, tip, veri yapısı, OOP, dış çağrı, JS/WASM/x64, runtime servis ve CLI çıktı sözleşmesi var.

Ama bu geniş yüzeyin hepsi aynı oranda tamamlanmış değil.
Özellikle operatörler, TRUE/FALSE, Logic16, BASIC eşitliği ve dış kütüphane doğrulaması kapatılmadan “dil yüzeyi tam oturdu” denemez.
```

En net hüküm:

```text
Derleyici iskeleti güçlü.
Dil yüzeyi geniş.
Katman matrisi eksik yerleri gösteriyor.
Şu an ana iş yeni komut eklemek değil;
var olan komutların lexer → parser → AST → semantic → MIR → interpreter → backend → test zincirinde aynı anlama gelmesini sağlamak.
```

Bunu yaptığımızda uXBasic hem kitap için hem LLM eğitimi için çok daha sağlam hale gelir.

Mete abi, en son `src.zip` içindeki kaynak kodu inceleyince gördüğüm net durum şu:

`OPERATOR` anahtar sözcüğü aslında var. Lexer keyword tablosunda, class member parser’da, AST’de `CLASS_OPERATOR_DECL` olarak, semantic ve x64 tarafında izleri bulunuyor. Ama senin sorduğun konu doğru: **operatör davranışları tüm katmanlarda aynı sözleşmeyle kapatılmamış.**

Asıl eksikler şunlar:

```text
1. TRUE / FALSE normal lexer keyword listesinde yok.
2. Logic16 operatörleri lexer/parser/MIR/interpreter/codegen boyunca yok.
3. ID_A / ID_B / NOT_A / NOT_B yerine resmi adlar IDA / IDB / NOTA / NOTB olmalı.
4. AST’te her operatör için ayrı node yok; BINARY/UNARY/TERNARY_EXPR op alanı kullanılıyor.
5. AST interpreter Logic16 bilmiyor.
6. MIR lowering Logic16 bilmiyor.
7. MIR interpreter/evaluator Logic16 bilmiyor.
8. JS/WASM/x64 codegen Logic16 bilmiyor.
9. Unary node çocuk modeli karışık: parser `right`, AST helper/interpreter `left` bekliyor.
10. Ternary node çocuk modeli parser ile AST interpreter arasında tutarsız.
11. x64 tarafında `&` STR_CONCAT, `^` POW gibi hatalı eşlenmiş.
```

Bunları tek pakette topladım:

[uXBasic_LOGIC16_TUM_KATMAN_YAMA_PAKETI.zip](sandbox:/mnt/data/uXBasic_LOGIC16_TUM_KATMAN_YAMA_PAKETI.zip)

Ana karar dosyası:

[UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR.txt](sandbox:/mnt/data/uxbasic_logic16_all_layers_patch/docs/UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR.txt)

Katman matrisi:

[UXB_OPERATOR_LOGIC16_LAYER_MATRIX.txt](sandbox:/mnt/data/uxbasic_logic16_all_layers_patch/docs/UXB_OPERATOR_LOGIC16_LAYER_MATRIX.txt)

Copilot talimatı:

[README_COPILOT_LOGIC16_ALL_LAYERS.txt](sandbox:/mnt/data/uxbasic_logic16_all_layers_patch/README_COPILOT_LOGIC16_ALL_LAYERS.txt)

Paketin kararı:

```text
TRUE  = boolean literal, BASIC uyumlu doğru değer
FALSE = boolean literal, yanlış değer

IDA   = A değerini döndürür
IDB   = B değerini döndürür
NOTA  = NOT A
NOTB  = NOT B

ID_A / ID_B / NOT_A / NOT_B resmi yazım olmayacak.
```

Logic16 resmi adları:

```text
FALSE
AND
NIMP
IDA
NCIMP
IDB
XOR
OR
NOR
XNOR
NOTB
CIMP
NOTA
IMP
NAND
TRUE
```

Eş adlar:

```text
ZERO -> FALSE
ONE  -> TRUE
NXOR / EQV / EQA / IFF -> XNOR
```

Önemli katman kararı:

```text
AST’te ayrı NAND_AST, IMP_AST gibi düğüm açmaya gerek yok.
Doğru model:

BINARY.op = "NAND"
BINARY.left = A
BINARY.right = B

UNARY.op = "NOT"
UNARY.left = operand
UNARY.right = operand   ' eski tüketiciler kırılmasın diye

TERNARY_EXPR.left = condition
TERNARY_EXPR.firstChild = trueExpr
TERNARY_EXPR.right = falseExpr
```

Yani AST’te “yok” gibi görünmesinin sebebi ayrı düğüm türü açılmaması. Bu kötü değil; ama AST interpreter ve MIR lowering bu `op` alanını tanımıyorsa eksik olur. Paket bunu kapatıyor.

Copilot’a kısa emir:

```text
uXBasic_LOGIC16_TUM_KATMAN_YAMA_PAKETI.zip içindeki
README_COPILOT_LOGIC16_ALL_LAYERS.txt dosyasını uygula.

Bu paket önceki operatör yamalarının üstüne uygulanacak.

Özellikle:
- TRUE/FALSE normal lexer keyword/literal olacak.
- Logic16 operatörleri eklenecek.
- IDA, IDB, NOTA, NOTB kullanılacak.
- ID_A, ID_B, NOT_A, NOT_B resmi yazım olmayacak.
- == tek OP token olacak.
- **= tek OP token olacak.
- IF a = b THEN karşılaştırma olacak.
- a = b statement başında atama kalacak.
- ^ XOR olacak.
- ** POW olacak.
- & bit AND olacak, STR_CONCAT olmayacak.
- AST interpreter, MIR interpreter/evaluator, JS/WASM/x64 codegen aynı operatör sözleşmesini uygulayacak.
```

Bu paket önceki “sadece lexer/parser/MIR” yaklaşımını genişletiyor; artık mesele **lexer → parser → AST → AST interpreter → semantic → MIR → MIR interpreter → JS/WASM/x64 backend → surface/gate/test** zinciri olarak kapanıyor.

Evet Mete abi, bunu unuttuk ve bu **küçük bir belge eksikliği değil**, dil yüzeyinde kapatılması gereken gerçek bir mantık boşluğu.

`TRUE` / `FALSE` yalnız ön-işleyicide geçmemeli; normal uXBasic kaynak kodunda da **anahtar sözcük + boolean literal** olmalı. Ayrıca senin verdiğin 16 kombinasyonluk doğruluk tablosu kitap, test, lexer, parser, MIR ve LLM eğitim verisi için ayrı bir mantık ailesi olarak tanımlanmalı.

Hazırladığım ek paket:

[uXBasic_TRUE_FALSE_LOGIC16_YAMA_PAKETI.zip](sandbox:/mnt/data/uXBasic_TRUE_FALSE_LOGIC16_YAMA_PAKETI.zip)

Ana karar dosyası:

[UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR.txt](sandbox:/mnt/data/uxbasic_logic16_true_false_patch/docs/UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR.txt)

Paket içinde:

```text
README_COPILOT_TRUE_FALSE_LOGIC16.txt
docs/UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR.txt

patch_files/src/parser/lexer/lexer_keyword_table_logic16_SNIPPET.fbs
patch_files/src/parser/parser/parser_expr_logic16_SNIPPET.fbs
patch_files/src/semantic/mir_logic16_SNIPPET.fbs
patch_files/src/mir/mir_registry_logic16_SNIPPET.fbs
patch_files/src/backend/common/backend_emit_policy_logic16_SNIPPET.fbs
patch_files/src/codegen/js/js_logic16_emit_NOTE.js
patch_files/src/codegen/wasm/wasm_logic16_emit_NOTE.wat

tests/operator_logic16/operator_logic16_001_true_false.uxb
tests/operator_logic16/operator_logic16_002_truth_table.uxb
tests/operator_logic16/operator_logic16_003_identity_boundary.uxb
tests/operator_logic16/EXPECTED_LOGIC16_CHECKS.txt
```

Kesin karar:

```text
TRUE  = doğru boolean literal, sayısal karşılığı 1
FALSE = yanlış boolean literal, sayısal karşılığı 0

IF a = b THEN   BASIC uyumlu eşitlik karşılaştırması
IF a == b THEN  modern açık eşitlik karşılaştırması
a = b           statement başında atama
```

16 mantıksal operatör ailesi:

```text
FALSE / ZERO
AND
NIMP
ID_A
NCIMP
ID_B
XOR
OR
NOR
XNOR / NXOR / EQV / EQA / IFF
NOT_B
CIMP
NOT_A
IMP
NAND
TRUE / ONE
```

Copilot’a kısa emir:

```text
uXBasic_TRUE_FALSE_LOGIC16_YAMA_PAKETI.zip içindeki
README_COPILOT_TRUE_FALSE_LOGIC16.txt dosyasını uygula.

Bu paket, uXBasic_OPERATOR_BASIC_ESITLIK_YAMA_PAKETI.zip üstüne uygulanacak ek yamadır.

Zorunlu kararlar:
- TRUE ve FALSE normal uXBasic kaynakta keyword/literal olacak.
- TRUE -> AST BOOLEAN value TRUE / MIR bool 1
- FALSE -> AST BOOLEAN value FALSE / MIR bool 0
- 16 mantıksal doğruluk fonksiyonu keyword/operator olarak tanınacak.
- IF a = b THEN karşılaştırma olarak kalacak.
- a = b statement başında atama olarak kalacak.
- == açık eşitlik olarak kalacak.
- tokens.json, ast.json, mir.json testleri eklenecek.
- Placeholder üretme.
```

Bu eklemeden sonra operatör ailesi daha doğru olur: sadece matematik ve bit işlemleri değil, **BASIC kökenli tam boolean mantık sistemi** de kapatılmış olur.

Mete abi, haklısın; bu düzeltme gerekliydi. Önceki operatör paketinde `==` resmi karşılaştırma olarak eklenmişti ama BASIC uyumluluğu için **`IF a = b THEN` karşılaştırma olmalı** kararı eksikti.

Yeni paketi hazırladım:

[uXBasic_OPERATOR_BASIC_ESITLIK_YAMA_PAKETI.zip](sandbox:/mnt/data/uXBasic_OPERATOR_BASIC_ESITLIK_YAMA_PAKETI.zip)

Ana karar dosyası:

[UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt](sandbox:/mnt/data/uxbasic_operator_basic_equal_patch/docs/UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt)

Paket içinde:

```text
README_COPILOT_OPERATOR_BASIC_EQUAL.txt
docs/UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt

patch_files/src/parser/lexer/lexer_readers_operator_function_REPLACE_v3.fbs
patch_files/src/parser/parser/parser_expr_basic_equal_patch_SNIPPET.fbs
patch_files/src/parser/parser/parser_stmt_registry_assign_ops_SNIPPET.fbs
patch_files/src/parser/parser/parser_adim08_operator_contract_REPLACE.fbs
patch_files/src/parser/parser/parser_equal_context_design_NOTE.fbs
patch_files/src/semantic/mir_model_pow_SNIPPET.fbs
patch_files/src/semantic/mir_operator_map_SNIPPET.fbs
patch_files/src/semantic/mir_evaluator_pow_SNIPPET.fbs
patch_files/src/semantic/mir_lower_assign_ops_SNIPPET.fbs
patch_files/src/mir/mir_registry_operator_patch_SNIPPET.fbs
patch_files/src/backend/common/backend_emit_policy_operator_patch_SNIPPET.fbs

tests/operator_basic_equal/operator_001_basic_equal_condition.uxb
tests/operator_basic_equal/operator_002_double_equal_condition.uxb
tests/operator_basic_equal/operator_003_assignment_vs_comparison.uxb
tests/operator_basic_equal/operator_004_power_xor.uxb
tests/operator_basic_equal/operator_005_power_assign_xor_assign.uxb
tests/operator_basic_equal/operator_006_precedence.uxb
tests/operator_basic_equal/operator_007_bitwise_logical.uxb
tests/operator_basic_equal/operator_008_field_equal_context.uxb
tests/operator_basic_equal/EXPECTED_TOKEN_AST_MIR_CHECKS.txt
```

Kesin karar:

```text
a = b          satır başında assignment
IF a = b THEN  koşul içinde karşılaştırma
IF a == b THEN açık karşılaştırma

**   üs alma
**=  üs alarak atama
^    XOR
^=   XOR ile atama
&    bit AND
|    bit OR
|>   boru/pipeline
```

Düzeltilecek ana hata:

```text
Parser expression seviyesinde `=` assignment gibi davranmamalı.
Statement parser zaten `a = b` atamasını yakalıyor.
Bu yüzden expression/condition içinde `=` equality olmalı.
```

Copilot’a verilecek kısa emir:

```text
uXBasic_OPERATOR_BASIC_ESITLIK_YAMA_PAKETI.zip içindeki
README_COPILOT_OPERATOR_BASIC_EQUAL.txt dosyasını uygula.

Özellikle:
- lexer’a `==` ve `**=` tek OP token olarak eklenecek.
- parser expression içinde `=` ve `==` karşılaştırma olacak.
- statement başında `a = b` assignment kalacak.
- `**` POW, `^` XOR olacak.
- `**=` POW_ASSIGN, `^=` XOR_ASSIGN olacak.
- `IF a = b THEN` testi PASS olacak.
```

Bu paket, önceki operatör paketinin üstüne geçecek düzeltmedir.

Mete abi, haklısın. Kaynağı lexer/parser üzerinden okuyunca operatör tarafında **gerçek hata** var. Sadece belge eksikliği değil, bazı katmanlar birbirini tutmuyor.

Hazırladığım paket:

[uXBasic_OPERATOR_KESIN_YAMA_PAKETI.zip](sandbox:/mnt/data/uXBasic_OPERATOR_KESIN_YAMA_PAKETI.zip)

Ana açıklama dosyası:

[uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU.txt](sandbox:/mnt/data/uxbasic_operator_patch_package/docs/uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU.txt)

Paket içinde:

```text
docs/uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU.txt

patch_files/src/parser/lexer/lexer_readers_operator_function_REPLACE.fbs
patch_files/src/parser/parser/parser_adim08_operator_contract.fbs
patch_files/src/parser/parser/parser_expr_assignment_patch_SNIPPET.fbs
patch_files/src/semantic/mir_model_pow_SNIPPET.fbs
patch_files/src/semantic/mir_operator_map_SNIPPET.fbs
patch_files/src/semantic/mir_lower_stmt_power_assign_SNIPPET.fbs
patch_files/src/mir/mir_registry_operator_patch_SNIPPET.fbs
patch_files/src/surface/uxb_surface_layer_bridge_operator_patch_SNIPPET.fbs
patch_files/src/backend/common/backend_emit_policy_operator_patch_SNIPPET.fbs

tests/operator/operator_001_equal_equal.uxb
tests/operator/operator_002_power_xor.uxb
tests/operator/operator_003_assignments.uxb
tests/operator/operator_004_precedence.uxb
tests/operator/operator_005_bit_shift.uxb
```

Net bulunan hatalar:

```text
1. == parser/semantic tarafında bekleniyor ama lexer tek OP token üretmiyor.
2. parser_adim08_operator_contract.fbs içinde \ ve \= için \\ / \\= yazımı hatalı.
3. ^ bazı katmanlarda POW, bazı katmanlarda XOR gibi davranıyor.
4. ^= bazı yerlerde POW_ASSIGN, bazı yerlerde XOR_ASSIGN gibi geçiyor.
5. ** parserda üs alma ama MIR mapping tarafında eksik.
6. **= hiç kanonikleşmemiş; POW_ASSIGN için doğru kaynak sözdizimi bu olmalı.
7. & parserda bit AND iken backend_emit_policy tarafında STR_CONCAT olarak eşlenmiş; bu da anlam çakışmasıdır.
```

Benim kesin yama kararım şu:

```text
==  : eşitlik karşılaştırması
=   : atama
**  : üs alma
**= : üs alarak atama
^   : XOR
^=  : XOR ile atama
&   : bit AND
&=  : bit AND ile atama
|   : bit OR
|=  : bit OR ile atama
|>  : boru / pipeline
? : : üçlü koşul
```

İşlem önceliği dosyada ayrıntılı var; kısa hali:

```text
1  Postfix / üye / çağrı       .  ()  []  a++  a--
2  Üs alma                     **
3  Prefix unary                ++a --a +a -a @a !a ~a NOT a
4  Çarpımsal                   * / \ % MOD
5  Toplamsal                   + -
6  Kaydırma / döndürme         << >> SHL SHR ROL ROR
7  Karşılaştırma               == <> != < <= > >=
8  Bit AND                     &
9  Bit XOR                     ^ XOR
10 Bit OR                      |
11 Mantıksal AND               AND &&
12 Mantıksal OR                OR ||
13 Boru                        |>
14 Üçlü koşul                  ? :
15 Atama                       = += -= *= /= \= %= &= |= ^= <<= >>= **= =+ =-
```

Copilot’a kısa emir:

```text
uXBasic_OPERATOR_KESIN_YAMA_PAKETI.zip içindeki README.txt dosyasını oku.

Önce docs/uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU.txt dosyasındaki kesin dil kararını uygula.

1. lexer_readers.fbs içinde ReadOperatorOrPunct fonksiyonunu
patch_files/src/parser/lexer/lexer_readers_operator_function_REPLACE.fbs içindeki fonksiyonla değiştir.

2. parser_adim08_operator_contract.fbs dosyasını tamamen
patch_files/src/parser/parser/parser_adim08_operator_contract.fbs ile değiştir.

3. SNIPPET dosyalarındaki değişiklikleri ilgili dosyalara işle:
- parser_expr.fbs
- semantic/mir_model.fbs
- semantic/mir.fbs
- semantic/mir_lower_stmt.fbs
- semantic/mir_lower_stmt_core_split.fbs
- mir/mir_registry.fbs
- surface/uxb_surface_layer_bridge.fbs
- backend/common/backend_emit_policy.fbs

4. tests/operator altındaki 5 operatör testini ekle.

5. Derlemeden sonra tokens.json içinde:
== tek OP token olmalı.
**= tek OP token olmalı.

6. AST/MIR tarafında:
** POW olmalı.
^ XOR olmalı.
**= POW_ASSIGN olmalı.
^= XOR_ASSIGN olmalı.

7. Placeholder üretme.
8. Test runner çıktı uydurmasın.
```

Bu paketle operatör konusu artık belge seviyesinde değil, **lexer → parser → semantic → MIR → backend sözleşmesi** olarak kapanacak şekilde tarif edildi.
Haklısın Mete abi. Önceki listede **kitaptan ve parser/MIR izlerinden fazla genelleme yapmışım**. Lexer üzerinden okuyunca gerçek durum daha net:

Kaynakta operatörleri asıl tanıyan yer:

```text
src/parser/lexer/lexer_readers.fbs
ReadOperatorOrPunct()
```

Orada `TOK_OPERATOR / OP` olarak tanınan gerçek sembollü operatörler şunlar.

## 1. Lexer’ın doğrudan OP olarak tanıdığı 3 karakterli operatörler

```text
<<=
>>=
```

| Operatör | Görev                 |
| -------- | --------------------- |
| `<<=`    | sola kaydırarak atama |
| `>>=`    | sağa kaydırarak atama |

Örnek:

```uxbasic
DIM bayrak AS U32
bayrak = 1
bayrak <<= 3
PRINT bayrak
```

---

## 2. Lexer’ın doğrudan OP olarak tanıdığı 2 karakterli operatörler

```text
++
--
+=
-=
*=
/=
\=
%=
&=
|=
^=
=+
=-
**
<<
>>
<=
>=
<>
!=
&&
||
|>
```

| Operatör | Görev                                                                        |                       |                |
| -------- | ---------------------------------------------------------------------------- | --------------------- | -------------- |
| `++`     | artırma                                                                      |                       |                |
| `--`     | azaltma                                                                      |                       |                |
| `+=`     | toplayarak atama                                                             |                       |                |
| `-=`     | çıkararak atama                                                              |                       |                |
| `*=`     | çarparak atama                                                               |                       |                |
| `/=`     | bölerek atama                                                                |                       |                |
| `\=`     | tam sayı bölerek atama                                                       |                       |                |
| `%=`     | kalan alarak atama                                                           |                       |                |
| `&=`     | bit VE ile atama                                                             |                       |                |
| `        | =`                                                                           | bit VEYA ile atama    |                |
| `^=`     | özel işlem / güç veya XOR ailesiyle atama; parser/MIR tarafında dikkat ister |                       |                |
| `=+`     | uyumluluk/özel atama biçimi                                                  |                       |                |
| `=-`     | uyumluluk/özel atama biçimi                                                  |                       |                |
| `**`     | üs alma                                                                      |                       |                |
| `<<`     | sola bit kaydırma                                                            |                       |                |
| `>>`     | sağa bit kaydırma                                                            |                       |                |
| `<=`     | küçük veya eşit                                                              |                       |                |
| `>=`     | büyük veya eşit                                                              |                       |                |
| `<>`     | eşit değil                                                                   |                       |                |
| `!=`     | eşit değil, C tarzı yazım                                                    |                       |                |
| `&&`     | mantıksal VE                                                                 |                       |                |
| `        |                                                                              | `                     | mantıksal VEYA |
| `        | >`                                                                           | boru / aktarım işleci |                |

Önemli düzeltme:

```text
== lexer’da 2 karakterli operatör olarak yok.
```

Parser tarafında `==` bekleyen yer var, ama lexer `==` ifadesini tek OP olarak üretmiyor; iki ayrı `=` gibi okuma riski var. Bu yüzden kitaba `==` “lexer gerçekliği” olarak yazılmamalı. Ya lexer’a eklenmeli ya da belgeden çıkarılmalı.

---

## 3. Lexer’ın doğrudan OP olarak tanıdığı 1 karakterli operatör ve ayırıcılar

```text
+
-
*
/
\
%
=
<
>
@
#
(
)
[
]
,
:
;
.
|
&
!
~
?
```

| Operatör / işaret | Görev                                        |          |
| ----------------- | -------------------------------------------- | -------- |
| `+`               | toplama / tekli artı                         |          |
| `-`               | çıkarma / tekli eksi                         |          |
| `*`               | çarpma                                       |          |
| `/`               | bölme                                        |          |
| `\`               | tam sayı bölme                               |          |
| `%`               | kalan alma                                   |          |
| `=`               | atama veya eşitlik bağlamı                   |          |
| `<`               | küçüktür                                     |          |
| `>`               | büyüktür                                     |          |
| `@`               | adres / başvuru ailesi                       |          |
| `#`               | dosya kanalı veya özel kanal işareti         |          |
| `(`               | çağrı veya gruplama açar                     |          |
| `)`               | çağrı veya gruplama kapatır                  |          |
| `[`               | köşeli indeks açar                           |          |
| `]`               | köşeli indeks kapatır                        |          |
| `,`               | parametre / öğe ayırır                       |          |
| `:`               | aynı satır ayırıcı veya üçlü ifadede ayırıcı |          |
| `;`               | PRINT ayırıcı veya komut içi ayırıcı         |          |
| `.`               | üye / alan / modül erişimi                   |          |
| `                 | `                                            | bit VEYA |
| `&`               | bit VE                                       |          |
| `!`               | mantıksal değil                              |          |
| `~`               | bit tersleme                                 |          |
| `?`               | üçlü koşul başlangıcı                        |          |

---

## 4. Lexer’da KEYWORD olarak tanınan kelime operatörleri

Bunlar `OP` token değil, `KEYWORD` token olarak gelir; ama parser ifade içinde bunların bir kısmını operatör gibi kullanır.

```text
AND
OR
NOT
XOR
MOD
SHL
SHR
ROL
ROR
```

| Kelime operatör | Görev                            |
| --------------- | -------------------------------- |
| `AND`           | mantıksal VE                     |
| `OR`            | mantıksal VEYA                   |
| `NOT`           | mantıksal değil / tekli tersleme |
| `XOR`           | özel VEYA                        |
| `MOD`           | kalan alma                       |
| `SHL`           | sola kaydırma                    |
| `SHR`           | sağa kaydırma                    |
| `ROL`           | sola döndürme                    |
| `ROR`           | sağa döndürme                    |

Örnek:

```uxbasic
DIM a AS U32
DIM b AS U32

a = 12
b = 5

PRINT a AND b
PRINT a OR b
PRINT a XOR b
PRINT a MOD b
PRINT a SHL 2
PRINT a SHR 1
PRINT a ROL 1
PRINT a ROR 1
```

---

# Lexer gerçekliğine göre tam liste

## Sembollü OP listesi

```text
<<=  >>=
++   --   +=   -=   *=   /=   \=   %=   &=   |=   ^=   =+   =-
**   <<   >>   <=   >=   <>   !=   &&   ||   |>
+    -    *    /    \    %    =    <    >    @    #
(    )    [    ]    ,    :    ;    .    |    &    !    ~    ?
```

## Kelime operatör listesi

```text
AND
OR
NOT
XOR
MOD
SHL
SHR
ROL
ROR
```

---

# Kaynaktan çıkan önemli tutarsızlıklar

Bunları kitapta “operatör gerçekliği notu” diye yazmak gerekir.

## 1. `==` lexer’da yok

Parser ilişki karşılaştırmalarında `==` kabul ediyor gibi duruyor; fakat lexer `==` üretmiyor. Bu yüzden:

```text
== şu an resmi lexer operatörü sayılmamalı.
```

Kitaba ya hiç konmamalı ya da şöyle yazılmalı:

```text
== parser tarafında iz bırakmış ama lexer listesinde yoktur; kullanılacaksa lexer’a eklenmelidir.
```

## 2. `^` konusu dikkat istiyor

Lexer `^` ve `^=` tanıyor. Parser tarafında `^` bitwise XOR hattında görünüyor. MIR registry tarafında ise `^` için `MIR_POW`, `^=` için `MIR_POW_ASSIGN` eşlemesi izi var.

Yani burada karar verilmesi gerekir:

```text
^ = XOR mu?
^ = üs alma mı?
```

Lexer açısından cevap basit: `^` tanınıyor.
Dil tasarımı açısından karar lazım. Benim önerim:

```text
** üs alma olsun.
^ XOR / bit özel veya ailesinde kalsın.
```

Çünkü BASIC türevlerinde `^` çoğu zaman üs alma olarak bilinir; ama bu kaynakta parser `**` ile üs almayı zaten kurmuş. Bu yüzden karışıklık istemiyorsak kitapta şöyle yazmak daha temiz:

```text
Üs alma için ** kullan.
Bit özel veya için XOR kullan.
^ sembolü kaynakta tanınır ama dil kararında dikkatli kullanılmalıdır.
```

## 3. `PIPE` kelimesi operatör değil

`PIPE` lexer’da anahtar sözcük olarak var. Fakat ifade içindeki boru operatörü olarak lexer’ın sembollü yüzeyi:

```text
|>
```

Yani kitapta:

```text
PIPE komutu: veri borusu tanımlar.
|> işleci: ifadede veri aktarım zinciri kurar.
```

diye ayrılmalı.

---

# Kitaba konacak doğru kısa tablo

```text
Aritmetik:
+  -  *  /  \  %  MOD  **

Karşılaştırma:
=  <>  !=  <  >  <=  >=
Not: == lexer listesinde yoktur; resmi tabloya alınmamalı.

Mantıksal:
AND  OR  NOT  XOR  &&  ||  !

Bit:
&  |  ~  SHL  SHR  ROL  ROR  <<  >>
Not: ^ lexer’da var; ama parser/MIR yorumu netleştirilmelidir.

Atama:
=  +=  -=  *=  /=  \=  %=  &=  |=  ^=  <<=  >>=  =+  =-

Artırma / azaltma:
++  --

Tekli:
+  -  NOT  !  ~  @

Üye / çağrı / indeks / ayırıcı:
.  ( )  [ ]  ,  :  ;  #

Üçlü ifade:
? :

Boru:
|>

Özel:
OPERATOR anahtar sözcüğü, sınıf içinde operatör davranışı tanımlamak içindir; kendisi hesap operatörü değildir.
```

Net hüküm:

```text
Önceki cevabımdaki == fazlaydı.
^ için de kesin dil kararı yazmadan “üs alma” demek riskliydi.
Lexer gerçek tam sembol listesi yukarıdaki listedir.
Kelime operatörleri de AND, OR, NOT, XOR, MOD, SHL, SHR, ROL, ROR’dur.
```
Mete abi, kitapta açıkça belgelenmiş uXBasic işleçleri şu 9 tanedir: `AND`, `OR`, `NOT`, `XOR`, `MOD`, `SHL`, `SHR`, `ROL`, `ROR`. Kitap bunları “mantık, kalan, bit kaydırma ve bit döndürme” ailesi olarak veriyor. 

Ama `src(30.05_5)` kod gerçekliğine göre daha geniş düşünmek gerekir. Derleyici ifadesel olarak sembollü işleçleri de kullanıyor. Bu yüzden tam listeyi ikiye ayırıyorum.

## 1. Aritmetik işleçler

| İşleç | Sözdizimi | Görev                                                   |
| ----- | --------- | ------------------------------------------------------- |
| `+`   | `a + b`   | Toplama; metinlerde birleştirme için de kullanılabilir. |
| `-`   | `a - b`   | Çıkarma.                                                |
| `*`   | `a * b`   | Çarpma.                                                 |
| `/`   | `a / b`   | Ondalıklı bölme.                                        |
| `\`   | `a \ b`   | Tam sayı bölme.                                         |
| `%`   | `a % b`   | Kalan alma; `MOD` ile aynı aile.                        |
| `MOD` | `a MOD b` | Bölmeden kalanı verir.                                  |
| `**`  | `a ** b`  | Üs alma.                                                |

Örnek:

```uxbasic
DIM a AS I32
DIM b AS I32
a = 17
b = 5

PRINT a + b
PRINT a - b
PRINT a * b
PRINT a / b
PRINT a \ b
PRINT a MOD b
PRINT a ** 2
```

## 2. Karşılaştırma işleçleri

| İşleç | Sözdizimi | Görev                                                              |
| ----- | --------- | ------------------------------------------------------------------ |
| `=`   | `a = b`   | Eşit mi? Ayrıca atama bağlamında değer verme için kullanılır.      |
| `==`  | `a == b`  | Eşitlik karşılaştırması; içeride `=` karşılaştırmasına indirgenir. |
| `<>`  | `a <> b`  | Eşit değil mi?                                                     |
| `!=`  | `a != b`  | Eşit değil; içeride `<>` karşılaştırmasına indirgenir.             |
| `<`   | `a < b`   | Küçük mü?                                                          |
| `>`   | `a > b`   | Büyük mü?                                                          |
| `<=`  | `a <= b`  | Küçük veya eşit mi?                                                |
| `>=`  | `a >= b`  | Büyük veya eşit mi?                                                |

Örnek:

```uxbasic
DIM ph AS F64
ph = 7.2

IF ph >= 6.5 AND ph <= 8.5 THEN
    PRINT "uygun"
ELSE
    PRINT "uygunsuz"
END IF
```

## 3. Mantıksal işleçler

| İşleç | Sözdizimi   | Görev                                  |    |   |    |                          |
| ----- | ----------- | -------------------------------------- | -- | - | -- | ------------------------ |
| `AND` | `a AND b`   | İki koşul da doğruysa doğru verir.     |    |   |    |                          |
| `&&`  | `a && b`    | Sembollü mantıksal VE.                 |    |   |    |                          |
| `OR`  | `a OR b`    | Koşullardan biri doğruysa doğru verir. |    |   |    |                          |
| `     |             | `                                      | `a |   | b` | Sembollü mantıksal VEYA. |
| `NOT` | `NOT koşul` | Koşulu tersine çevirir.                |    |   |    |                          |
| `!`   | `!koşul`    | Sembollü mantıksal değil.              |    |   |    |                          |
| `XOR` | `a XOR b`   | Yalnız biri doğruysa doğru verir.      |    |   |    |                          |

Kitapta `AND`, `OR`, `NOT`, `XOR` tek tek açıklanmış; `AND` iki koşul/bit birlikte doğruysa doğru verir, `OR` koşullardan biri doğruysa doğru verir, `NOT` koşulu ters çevirir, `XOR` yalnız biri doğruysa doğru verir diye anlatılıyor. 

Örnek:

```uxbasic
DIM yas AS I32
DIM izin AS BOOLEAN

yas = 19
izin = TRUE

IF (yas >= 18) AND izin THEN
    PRINT "giris serbest"
END IF

IF NOT izin THEN
    PRINT "izin yok"
END IF
```

## 4. Bit işleçleri

| İşleç | Sözdizimi   | Görev                                  |    |                     |
| ----- | ----------- | -------------------------------------- | -- | ------------------- |
| `&`   | `a & b`     | Bit düzeyinde VE.                      |    |                     |
| `     | `           | `a                                     | b` | Bit düzeyinde VEYA. |
| `^`   | `a ^ b`     | Bit düzeyinde özel VEYA; `XOR` ailesi. |    |                     |
| `~`   | `~a`        | Bit düzeyinde tersleme.                |    |                     |
| `SHL` | `a SHL bit` | Bitleri sola kaydırır.                 |    |                     |
| `SHR` | `a SHR bit` | Bitleri sağa kaydırır.                 |    |                     |
| `<<`  | `a << bit`  | Sembollü sola kaydırma.                |    |                     |
| `>>`  | `a >> bit`  | Sembollü sağa kaydırma.                |    |                     |
| `ROL` | `a ROL bit` | Bitleri döndürerek sola kaydırır.      |    |                     |
| `ROR` | `a ROR bit` | Bitleri döndürerek sağa kaydırır.      |    |                     |

Kitapta `SHL`, `SHR`, `ROL`, `ROR` bit kaydırma/döndürme işleçleri olarak veriliyor. 

Örnek:

```uxbasic
DIM bayrak AS U8
bayrak = 0

bayrak = bayrak OR 1
bayrak = bayrak OR 4

IF (bayrak AND 4) <> 0 THEN
    PRINT "ucuncu bit acik"
END IF

PRINT "1 sola 3 bit = "; 1 SHL 3
PRINT "16 saga 2 bit = "; 16 SHR 2
```

## 5. Atama ve birleşik atama işleçleri

| İşleç | Sözdizimi | Görev                                               |      |        |    |
| ----- | --------- | --------------------------------------------------- | ---- | ------ | -- |
| `=`   | `a = b`   | Değer atar.                                         |      |        |    |
| `+=`  | `a += b`  | `a = a + b`                                         |      |        |    |
| `-=`  | `a -= b`  | `a = a - b`                                         |      |        |    |
| `*=`  | `a *= b`  | `a = a * b`                                         |      |        |    |
| `/=`  | `a /= b`  | `a = a / b`                                         |      |        |    |
| `\=`  | `a \= b`  | `a = a \ b`                                         |      |        |    |
| `%=`  | `a %= b`  | `a = a % b`                                         |      |        |    |
| `&=`  | `a &= b`  | `a = a & b`                                         |      |        |    |
| `     | =`        | `a                                                  | = b` | `a = a | b` |
| `^=`  | `a ^= b`  | `a = a ^ b`                                         |      |        |    |
| `<<=` | `a <<= b` | `a = a << b`                                        |      |        |    |
| `>>=` | `a >>= b` | `a = a >> b`                                        |      |        |    |
| `=+`  | `a =+ b`  | Uyumluluk/özel atama biçimi; dikkatli kullanılmalı. |      |        |    |
| `=-`  | `a =- b`  | Uyumluluk/özel atama biçimi; dikkatli kullanılmalı. |      |        |    |

Örnek:

```uxbasic
DIM toplam AS I32
toplam = 10
toplam += 5
toplam *= 2
toplam -= 3
PRINT toplam
```

## 6. Artırma / azaltma işleçleri

| İşleç | Sözdizimi | Görev        |
| ----- | --------- | ------------ |
| `++`  | `++a`     | Ön artırma.  |
| `++`  | `a++`     | Son artırma. |
| `--`  | `--a`     | Ön azaltma.  |
| `--`  | `a--`     | Son azaltma. |

Örnek:

```uxbasic
DIM i AS I32
i = 0
i++
PRINT i
++i
PRINT i
```

## 7. Tekli işleçler

| İşleç | Sözdizimi | Görev                                  |
| ----- | --------- | -------------------------------------- |
| `+`   | `+a`      | Pozitif işaret.                        |
| `-`   | `-a`      | Negatif işaret.                        |
| `NOT` | `NOT a`   | Mantıksal tersleme.                    |
| `!`   | `!a`      | Mantıksal tersleme.                    |
| `~`   | `~a`      | Bit düzeyi tersleme.                   |
| `@`   | `@a`      | Adres/başvuru ailesi için tekli işlem. |

Örnek:

```uxbasic
DIM x AS I32
x = 5

PRINT -x
PRINT +x
PRINT NOT FALSE
PRINT ~x
```

## 8. Üye, çağrı, indeks ve ayırıcı işleçleri

Bunlar klasik “hesap işleci” değil ama lexer/parser tarafında `OP` ailesindedir.

| İşleç   | Sözdizimi                          | Görev                                             |              |                        |
| ------- | ---------------------------------- | ------------------------------------------------- | ------------ | ---------------------- |
| `.`     | `nesne.alan` / `modul.fonksiyon()` | Üye, alan veya modül fonksiyonu erişimi.          |              |                        |
| `(` `)` | `fonksiyon(arg)`                   | Çağrı ve gruplama.                                |              |                        |
| `[` `]` | `dizi[i]`                          | Köşeli indeksleme yüzeyi.                         |              |                        |
| `,`     | `a, b`                             | Parametre/öğe ayırma.                             |              |                        |
| `:`     | `komut1: komut2` veya `?:` içinde  | Aynı satır komut ayırıcı veya üçlü koşul parçası. |              |                        |
| `;`     | `PRINT a; b`                       | PRINT çıktısında yan yana yazdırma/ayırma.        |              |                        |
| `#`     | `#1`                               | Dosya numarası / kanal belirtme.                  |              |                        |
| `? :`   | `koşul ? doğru : yanlış`           | Üçlü koşul ifadesi.                               |              |                        |
| `       | >`                                 | `veri                                             | > fonksiyon` | Boru/pipeline ifadesi. |

Örnek:

```uxbasic
DIM sonuc AS F64
sonuc = uxstats.MEAN(veri)

PRINT "sonuc="; sonuc

durum = IF_OK ? "tamam" : "hata"
```

## 9. Nesne içi özel işleç tanımlama

`OPERATOR` bir aritmetik işlemci değil, sınıf içinde işlem davranışı tanımlama anahtar sözcüğüdür. Kitapta `OPERATOR +(a,b)` biçimiyle “sınıf için işlemci davranışı tanımlar” diye geçiyor. 

Örnek:

```uxbasic
CLASS Vektor2
    PUBLIC x AS F64
    PUBLIC y AS F64

    OPERATOR +(a AS Vektor2, b AS Vektor2) AS Vektor2
        DIM r AS Vektor2
        r.x = a.x + b.x
        r.y = a.y + b.y
        RETURN r
    END OPERATOR
END CLASS
```

## Kısa tam liste

```text
Aritmetik:
+  -  *  /  \  %  MOD  **

Karşılaştırma:
=  ==  <>  !=  <  >  <=  >=

Mantıksal:
AND  OR  NOT  XOR  &&  ||  !

Bit:
&  |  ^  ~  SHL  SHR  <<  >>  ROL  ROR

Atama:
=  +=  -=  *=  /=  \=  %=  &=  |=  ^=  <<=  >>=  =+  =-

Artırma / azaltma:
++  --

Tekli:
+  -  NOT  !  ~  @

Üye / çağrı / indeks / yardımcı:
.  ( )  [ ]  ,  :  ;  #  ? :  |>

Sınıf içi özel işlem tanımı:
OPERATOR
```

Benim hükmüm: **kitaba “resmî belgelenmiş işleçler” olarak 9 kelimelik aileyi değil, yukarıdaki geniş kaynak-gerçekliği listesini koymalıyız.** Belgede ayrıca “kelime işleçleri” ve “sembollü işleçler” diye iki tablo açmak en temiz yol olur.
Haklısın Mete abi. Önceki listede **kitaptan ve parser/MIR izlerinden fazla genelleme yapmışım**. Lexer üzerinden okuyunca gerçek durum daha net:

Kaynakta operatörleri asıl tanıyan yer:

```text
src/parser/lexer/lexer_readers.fbs
ReadOperatorOrPunct()
```

Orada `TOK_OPERATOR / OP` olarak tanınan gerçek sembollü operatörler şunlar.

## 1. Lexer’ın doğrudan OP olarak tanıdığı 3 karakterli operatörler

```text
<<=
>>=
```

| Operatör | Görev                 |
| -------- | --------------------- |
| `<<=`    | sola kaydırarak atama |
| `>>=`    | sağa kaydırarak atama |

Örnek:

```uxbasic
DIM bayrak AS U32
bayrak = 1
bayrak <<= 3
PRINT bayrak
```

---

## 2. Lexer’ın doğrudan OP olarak tanıdığı 2 karakterli operatörler

```text
++
--
+=
-=
*=
/=
\=
%=
&=
|=
^=
=+
=-
**
<<
>>
<=
>=
<>
!=
&&
||
|>
```

| Operatör | Görev                                                                        |                       |                |
| -------- | ---------------------------------------------------------------------------- | --------------------- | -------------- |
| `++`     | artırma                                                                      |                       |                |
| `--`     | azaltma                                                                      |                       |                |
| `+=`     | toplayarak atama                                                             |                       |                |
| `-=`     | çıkararak atama                                                              |                       |                |
| `*=`     | çarparak atama                                                               |                       |                |
| `/=`     | bölerek atama                                                                |                       |                |
| `\=`     | tam sayı bölerek atama                                                       |                       |                |
| `%=`     | kalan alarak atama                                                           |                       |                |
| `&=`     | bit VE ile atama                                                             |                       |                |
| `        | =`                                                                           | bit VEYA ile atama    |                |
| `^=`     | özel işlem / güç veya XOR ailesiyle atama; parser/MIR tarafında dikkat ister |                       |                |
| `=+`     | uyumluluk/özel atama biçimi                                                  |                       |                |
| `=-`     | uyumluluk/özel atama biçimi                                                  |                       |                |
| `**`     | üs alma                                                                      |                       |                |
| `<<`     | sola bit kaydırma                                                            |                       |                |
| `>>`     | sağa bit kaydırma                                                            |                       |                |
| `<=`     | küçük veya eşit                                                              |                       |                |
| `>=`     | büyük veya eşit                                                              |                       |                |
| `<>`     | eşit değil                                                                   |                       |                |
| `!=`     | eşit değil, C tarzı yazım                                                    |                       |                |
| `&&`     | mantıksal VE                                                                 |                       |                |
| `        |                                                                              | `                     | mantıksal VEYA |
| `        | >`                                                                           | boru / aktarım işleci |                |

Önemli düzeltme:

```text
== lexer’da 2 karakterli operatör olarak yok.
```

Parser tarafında `==` bekleyen yer var, ama lexer `==` ifadesini tek OP olarak üretmiyor; iki ayrı `=` gibi okuma riski var. Bu yüzden kitaba `==` “lexer gerçekliği” olarak yazılmamalı. Ya lexer’a eklenmeli ya da belgeden çıkarılmalı.

---

## 3. Lexer’ın doğrudan OP olarak tanıdığı 1 karakterli operatör ve ayırıcılar

```text
+
-
*
/
\
%
=
<
>
@
#
(
)
[
]
,
:
;
.
|
&
!
~
?
```

| Operatör / işaret | Görev                                        |          |
| ----------------- | -------------------------------------------- | -------- |
| `+`               | toplama / tekli artı                         |          |
| `-`               | çıkarma / tekli eksi                         |          |
| `*`               | çarpma                                       |          |
| `/`               | bölme                                        |          |
| `\`               | tam sayı bölme                               |          |
| `%`               | kalan alma                                   |          |
| `=`               | atama veya eşitlik bağlamı                   |          |
| `<`               | küçüktür                                     |          |
| `>`               | büyüktür                                     |          |
| `@`               | adres / başvuru ailesi                       |          |
| `#`               | dosya kanalı veya özel kanal işareti         |          |
| `(`               | çağrı veya gruplama açar                     |          |
| `)`               | çağrı veya gruplama kapatır                  |          |
| `[`               | köşeli indeks açar                           |          |
| `]`               | köşeli indeks kapatır                        |          |
| `,`               | parametre / öğe ayırır                       |          |
| `:`               | aynı satır ayırıcı veya üçlü ifadede ayırıcı |          |
| `;`               | PRINT ayırıcı veya komut içi ayırıcı         |          |
| `.`               | üye / alan / modül erişimi                   |          |
| `                 | `                                            | bit VEYA |
| `&`               | bit VE                                       |          |
| `!`               | mantıksal değil                              |          |
| `~`               | bit tersleme                                 |          |
| `?`               | üçlü koşul başlangıcı                        |          |

---

## 4. Lexer’da KEYWORD olarak tanınan kelime operatörleri

Bunlar `OP` token değil, `KEYWORD` token olarak gelir; ama parser ifade içinde bunların bir kısmını operatör gibi kullanır.

```text
AND
OR
NOT
XOR
MOD
SHL
SHR
ROL
ROR
```

| Kelime operatör | Görev                            |
| --------------- | -------------------------------- |
| `AND`           | mantıksal VE                     |
| `OR`            | mantıksal VEYA                   |
| `NOT`           | mantıksal değil / tekli tersleme |
| `XOR`           | özel VEYA                        |
| `MOD`           | kalan alma                       |
| `SHL`           | sola kaydırma                    |
| `SHR`           | sağa kaydırma                    |
| `ROL`           | sola döndürme                    |
| `ROR`           | sağa döndürme                    |

Örnek:

```uxbasic
DIM a AS U32
DIM b AS U32

a = 12
b = 5

PRINT a AND b
PRINT a OR b
PRINT a XOR b
PRINT a MOD b
PRINT a SHL 2
PRINT a SHR 1
PRINT a ROL 1
PRINT a ROR 1
```

---

# Lexer gerçekliğine göre tam liste

## Sembollü OP listesi

```text
<<=  >>=
++   --   +=   -=   *=   /=   \=   %=   &=   |=   ^=   =+   =-
**   <<   >>   <=   >=   <>   !=   &&   ||   |>
+    -    *    /    \    %    =    <    >    @    #
(    )    [    ]    ,    :    ;    .    |    &    !    ~    ?
```

## Kelime operatör listesi

```text
AND
OR
NOT
XOR
MOD
SHL
SHR
ROL
ROR
```

---

# Kaynaktan çıkan önemli tutarsızlıklar

Bunları kitapta “operatör gerçekliği notu” diye yazmak gerekir.

## 1. `==` lexer’da yok

Parser ilişki karşılaştırmalarında `==` kabul ediyor gibi duruyor; fakat lexer `==` üretmiyor. Bu yüzden:

```text
== şu an resmi lexer operatörü sayılmamalı.
```

Kitaba ya hiç konmamalı ya da şöyle yazılmalı:

```text
== parser tarafında iz bırakmış ama lexer listesinde yoktur; kullanılacaksa lexer’a eklenmelidir.
```

## 2. `^` konusu dikkat istiyor

Lexer `^` ve `^=` tanıyor. Parser tarafında `^` bitwise XOR hattında görünüyor. MIR registry tarafında ise `^` için `MIR_POW`, `^=` için `MIR_POW_ASSIGN` eşlemesi izi var.

Yani burada karar verilmesi gerekir:

```text
^ = XOR mu?
^ = üs alma mı?
```

Lexer açısından cevap basit: `^` tanınıyor.
Dil tasarımı açısından karar lazım. Benim önerim:

```text
** üs alma olsun.
^ XOR / bit özel veya ailesinde kalsın.
```

Çünkü BASIC türevlerinde `^` çoğu zaman üs alma olarak bilinir; ama bu kaynakta parser `**` ile üs almayı zaten kurmuş. Bu yüzden karışıklık istemiyorsak kitapta şöyle yazmak daha temiz:

```text
Üs alma için ** kullan.
Bit özel veya için XOR kullan.
^ sembolü kaynakta tanınır ama dil kararında dikkatli kullanılmalıdır.
```

## 3. `PIPE` kelimesi operatör değil

`PIPE` lexer’da anahtar sözcük olarak var. Fakat ifade içindeki boru operatörü olarak lexer’ın sembollü yüzeyi:

```text
|>
```

Yani kitapta:

```text
PIPE komutu: veri borusu tanımlar.
|> işleci: ifadede veri aktarım zinciri kurar.
```

diye ayrılmalı.

---

# Kitaba konacak doğru kısa tablo

```text
Aritmetik:
+  -  *  /  \  %  MOD  **

Karşılaştırma:
=  <>  !=  <  >  <=  >=
Not: == lexer listesinde yoktur; resmi tabloya alınmamalı.

Mantıksal:
AND  OR  NOT  XOR  &&  ||  !

Bit:
&  |  ~  SHL  SHR  ROL  ROR  <<  >>
Not: ^ lexer’da var; ama parser/MIR yorumu netleştirilmelidir.

Atama:
=  +=  -=  *=  /=  \=  %=  &=  |=  ^=  <<=  >>=  =+  =-

Artırma / azaltma:
++  --

Tekli:
+  -  NOT  !  ~  @

Üye / çağrı / indeks / ayırıcı:
.  ( )  [ ]  ,  :  ;  #

Üçlü ifade:
? :

Boru:
|>

Özel:
OPERATOR anahtar sözcüğü, sınıf içinde operatör davranışı tanımlamak içindir; kendisi hesap operatörü değildir.
```

Net hüküm:

```text
Önceki cevabımdaki == fazlaydı.
^ için de kesin dil kararı yazmadan “üs alma” demek riskliydi.
Lexer gerçek tam sembol listesi yukarıdaki listedir.
Kelime operatörleri de AND, OR, NOT, XOR, MOD, SHL, SHR, ROL, ROR’dur.
```
