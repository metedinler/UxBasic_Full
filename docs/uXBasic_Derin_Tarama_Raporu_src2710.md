# uXBasic — Derin Tarama Raporu: src(27.10) Anlık Görüntüsü

Bu belge, bana iletilen **src(27.10).zip** kaynak anlık görüntüsünün derinlemesine taramasının kaydıdır. Rapor iki işe yarar: birincisi, kullanma kılavuzunun Kısım 1–5'te anlattığı her yüzeyin bu en yeni kaynakla birebir doğrulanması; ikincisi, taramanın ortaya çıkardığı farkların — kılavuza uygulanan düzeltmelerin ve yüzeyin yeni katmanlarının — tek yerde toplanması. Satır referansları doğrudan zip içindeki dosyalara göredir; her iddianın arkasında okunabilir bir kod satırı vardır.

**Tarama kapsamı:** 580 `.fbs` derleyici dosyası, 2 `.bas` girdi dosyası (`main.bas`, `wrappers/uxb_main_wrapper.bas`), 1 gömülü JS çalışma zamanı (`src/codegen/js/runtime/ux_basic_runtime.js`). Zip yalnızca derleyici gövdesini taşır; `runtime_ext/` ve `libsx/` kütüphane modülleri bu pakette değildir, onların sözleşmeleri önceki taramadaki (yayin/20261015) envanterle geçerlidir.

---

## 1. Sözcük Çözücü Katmanı: Kesin Anahtar Kelime Envanteri

Kaynak: `src/parser/lexer/lexer_keyword_table.fbs` (`IsKeyword`, satır 162–210). Tablo, aday sözcüğü önce kanonik yazıma indirger (`CanonicalIdentifier`): ASCII harfler büyük-küçük duyarsız; **ç ğ ö ş ü İ** Türkçe harfleri de duyarsız katlanır, **ı** kendi başına bir harftir ve ASCII `I`'nın küçük karşılığı değildir (`ISIK = isik`, ama `kısa ≠ kisa` — S-579, satır 1–9). On iki Türkçe harfin dışındaki her UTF-8 baytı `LEX_IDENT_CHAR` tanısıyla reddedilir (`lexer_readers.fbs` 189–196).

| Küme | Üyeler |
|---|---|
| Akış | `IF THEN ELSE ELSEIF END SELECT CASE IS` |
| Kestirim | `TRY CATCH FINALLY THROW ASSERT` |
| Görev/olay | `EVENT THREAD PARALEL PIPE SLOT ON OFF TRIGGER SPAWN` |
| Döngü | `FOR TO STEP NEXT DO LOOP WHILE WEND UNTIL EXIT CONTINUE EACH IN` |
| Yordam | `SUB FUNCTION DECLARE RETURN GOTO GOSUB CALL` |
| Tür/OOP | `TYPE STRUCT UNION ABI PACK ALIGN CLASS INTERFACE ENUM IMPLEMENTS METHOD MAGIC VIRTUAL OVERRIDE CONSTRUCTOR DESTRUCTOR NEW DELETE DIM REDIM AS CONST INCLUDE LIBTYPE IMPORT ABSTRACT FINAL SEALED STATIC PROPERTY OPERATOR MIXIN DECORATOR` |
| Erişim | `PUBLIC PRIVATE PROTECTED RESTRICTED FRIEND READONLY MUTABLE IMMUTABLE` |
| Örgütleme | `MAIN NAMESPACE MODULE USING ALIAS` |
| Öntip | `DEFINT DEFLNG DEFSNG DEFDBL DEFEXT DEFSTR DEFBYT` |
| Giriş/çıkış | `PRINT INPUT OPEN CLOSE GET PUT SEEK` |
| Konsol | `CLS COLOR LOCATE` |
| Mantık ailesi | `AND OR ANDALSO ORELSE NOT XOR MOD SHL SHR ROL ROR NAND NOR XNOR NXOR EQV EQA IFF IMP CIMP NIMP NCIMP IDA IDB NOTA NOTB` |
| Gömme/kabuk | `INLINE SHELL TIMEOUT OUTVAR ERRVAR CODEVAR RUNPATH OUTPATH ERRPATH` |
| Tür adları | `I8 U8 I16 U16 I32 U32 I64 U64 F32 F64 F80 F128 BIGF BIGD BALL BOOLEAN STRING OBJECT PTR STRPTR BYREF BYVAL CDECL STDCALL TRUE FALSE ZERO ONE` |
| Görev türleri | `TASK TASKGROUP` |
| Koleksiyon | `ARRAY LIST DICT SET` |
| İşlev anahtarları | `SETSTRINGSIZE TIMER LOF EOF LEN MID STR VAL ABS INT UCASE LCASE ASC CHR LTRIM RTRIM STRING SPACE SGN SQRT SIN COS TAN ATN EXP LOG INKEY GETKEY VARPTR SADD LPTR CODEPTR SIZEOF OFFSETOF` |
| Dönüşüm/rastgele | `CINT CLNG CDBL CSNG FIX SQR RND RANDOMIZE` |
| Bellek | `PEEK PEEKS PEEKB PEEKW PEEKD PEEKQ NATIVE POKE POKEB POKEW POKED POKEQ POKES MEMCOPYB MEMCOPYW MEMCOPYD MEMCOPYQ MEMFILLB MEMFILLW MEMFILLD MEMFILLQ SETNEWOFFSET INC DEC` |

Bu taramanın kılavuza eklediği üç nüans: **(1)** `REM` satır yorumudur ama yalnız deyim/satır başında ve arkasından boşluk gelirse (`lexer_driver.fbs` FIX14 bloğu); `remote` bir değişken adı kalır. **(2)** Satır devamı `_`'dir; alt çizgiden sonra bir yorum bile gelebilir, devam yeni satırda biter (`lexer_core.fbs` `TryConsumeLineContinuation`). **(3)** Dizge sabitlerinde tek kaçış biçimi çift yazımdır: `"deneme""x"` → `deneme"x` (`lexer_readers.fbs` 17–22).

**Yasak yazımlar:** Sözcük çözücü, üç adı tanı almadan önce yakalar ve `LEX_FORBIDDEN_KEYWORD` tanısıyla reddeder: İngilizce `thread`, İngilizce `parallel`, `sihirlimetot` (`lexer_readers.fbs` 207–217). Görev bildiriminin tartışmasız yazımı **`PARALEL`**'dir; kılavuzdaki kod buna uygundur.

## 2. Sayı ve Dizge Yazımları

Kaynak: `lexer_readers.fbs` `ReadNumber`/`ReadStringLiteral`, `common/number_literal.fbs` (S-078).

- Onaltılık/sekizlik/ikilik kanonik yazım `&H`/`&O`/`&B`'dir; `0x1F`, `0b101`, `0o17`, `%B101` alternatif yazımları da tanınır ve kanonik `&H1F` biçimine katlanır (S-562, satır 123–128). Ham yazım `rawLexeme`'de korunur.
- Ondalık sayı `.` ve `e/E` üs taşıyabilir; tabanlı yazımda `E` harfi üs sanılmaz (S-078'in tek tanımı).
- Sayı sonuna harf/rakam/alt çizgi dizisi eklenerek tür soneki taşınabilir; sonek metni belirteçle birlikte saklanır.
- `TRUE`/`FALSE` mantıksal sabitlerdir; dahili gösterim `TRUE = -1`, `FALSE = 0`'dır (`mir_lower_expr.fbs` 1042–1051). `ZERO`/`ONE` bunların eş anlamlılarıdır (`parser_expr.fbs` 277–283).
- S-564: `NULL`/`NOTHING` yazımı ifade konumunda `0`'a indirgenir ve `PTR` türüyle işaretlenir.

## 3. Operatör Merdiveni (öncelik, en düşükten en yükseğe)

Kaynak: `parser_expr.fbs` (`ParseAssignment` → `ParsePrimary` zinciri) ve `lexer_readers.fbs` `ReadOperatorOrPunct`.

| Seviye | Operatörler | Not |
|---|---|---|
| Atama | `= += -= *= /= \= %= &= \|= ^= <<= >>= **= ROL= ROR=` | sağdan birleşir; `=+`/`=-` geçmiş uyumluluk yazımlarıdır |
| Üçlü | `koşul ? a : b` | `TERNARY_EXPR` |
| Boru | `x \|> f` | ifade düzeyinde akış; `PIPE` deyiminden bağımsızdır |
| Mantık VEYA ailesi | `\|\| OR ORELSE NOR IMP CIMP IDA IDB NOTA NOTB` | 16 boole işlevinin tamamı dilde yazılıdır |
| Mantık XOR ailesi | `XOR XNOR` | `NXOR EQV EQA IFF` → `XNOR`'a katlanır |
| Mantık VE ailesi | `&& AND ANDALSO NAND NIMP NCIMP` | `ANDALSO` kısa devre yapar |
| Bit | `\|` sonra `^` sonra `&` | |
| İlişki | `= == <> != < > <= >=` | `==`→`=`, `!=`→`<>` katlanır |
| Kaydırma | `<< >> SHL SHR ROL ROR` | |
| Toplama | `+ -` | |
| Çarpma | `* / \ % MOD` | `\` tamsayı bölme, `%` ve `MOD` kalan |
| Kuvvet | `**` | sağdan birleşir |
| Tekli önek | `++ -- + - @ ! ~ NOT` | `!`→mantıksal değil (`LNOT`), `~`→bit değil (`BNOT`), `@` adres |
| Sonek | `.alan` `.metot(args)` `++ --` | |
| İlk öğe | sayı, dizge, `TRUE/FALSE`, tanımlayıcı, `NEW Sınıf(args)`, `SPAWN Gorev(args)`, `RND`, `TIMER` | `RND`/`TIMER` parantezsiz de çağrılabilir |

## 4. Deyim Envanteri ve Kesin Sözdizimleri

Kaynak: `parser_stmt_registry.fbs` dağıtım tablosu + ilgili ayrıştırıcı dosyalar; her satır kaynakta doğrulanmıştır.

**Bildirimler.** `DIM [STATIC|ATOMIC] ad[(sınır[ TO sınır][, ...])] [AS tip] [= ilkdeğer]` — `ATOMIC` bağlamsaldır: arkasından ad gelirse depolama sınıfı olur (S-146; `parser_stmt_decl_dim_redim.fbs` 72–80). `DIM l AS LIST` / `DICT` / `SET` / `TASKGROUP` / `MUTEX` bildirimi, değişkeni kendi kurucusuyla (`LIST_NEW`/`DICT_NEW`/`SET_NEW`/`TASK_GROUP_CREATE`/`MUTEX_NEW`) hazır verir (`mir_lower_stmt_core_split.fbs` 505–540). Çok boyutlu sınırlar derleme zamanı sabitidir ve tek düz diziye indirgenir. `CONST ad [AS tip] = ifade`. `REDIM`. `DEFINT/DEFLNG/... aralık[, aralık...]` (örnek: `DEFINT A-Z`). `SETSTRINGSIZE n`. `INCLUDE "yol"`. `IMPORT(C|CPP|ASM, "yol")` — yalnızca bu üç dil ve güvenli yollar (`parser_stmt_decl_core.fbs` 1615–1657). `LIBTYPE "bildirim.json"` — tür kütüphanesi manifestosu.

**Yordamlar.** `SUB ad[(paramlar)] ... END SUB`, `FUNCTION ad[(paramlar)] [AS tip] ... END FUNCTION`, `DECLARE SUB|FUNCTION ad(...) [AS tip] [CDECL|STDCALL] [LIB "dosya"] [ALIAS "ad"]` — `LIB`/`ALIAS`/çağrı kuralı zincirlenebilir (`parser_stmt_decl_proc.fbs` 170–218). Parametre: `ad [AS tip]`, isteğe bağlı `BYVAL|BYREF` öneki.

**Akış.** `IF koşul THEN ... [ELSEIF ...] [ELSE ...] END IF` — tek satırlık biçim de geçerli. `SELECT CASE ifade` + `CASE değer[, değer...]`, `CASE a TO b`, `CASE IS op değer`, `CASE ELSE` + `END SELECT`; CASE gövdesi boş olamaz. `FOR i = a TO b [STEP n] ... NEXT [i]` — NEXT değişkeni eşleşmek zorunda. `FOR EACH öğe[, sıra] IN ifade[, ifade...] ... NEXT [öğe]` — öğe listesi tek bir `LIST` tanımlayıcısıysa döngü gerçek liste yineleyicisine iner; `FOR EACH` döngüden önce anlık görüntü alır (gövdede `LISTADD` yinelemeyi bozmaz), `DO EACH` canlı okur (`iterator_lowering.fbs` 55–70). `DO [WHILE|UNTIL koşul] ... LOOP [WHILE|UNTIL koşul]`. `WHILE ... WEND`. `EXIT [FOR|DO|WHILE|IF]` — `EXIT IF` yalnız IF bloğu içinde; `CONTINUE [FOR|DO|WHILE]` yalnız eşleşen döngüde (`parser_stmt_dispatch.fbs` 41–99). `GOTO etiket`, `GOSUB etiket`, `RETURN [ifade]`; etiket `ad:` ya da `sayı:` biçiminde deyim konumundadır (`parser_stmt_registry.fbs` 431–439). `TRY ... CATCH [e] ... FINALLY ... END TRY` — CATCH ya da FINALLY zorunlu. `THROW ifade`. `ASSERT koşul[, ileti]`. `END`.

**Giriş/çıkış.** `PRINT [#h,] öğe[,|; öğe...]` — ayraç `,` sütun bölgesi açar, `;` tek boşluk bırakır; satır sonu ayraçla bitiyorsa satır başı yapılmaz (`exec_stmt_io_file.fbs` 2–66). `INPUT [#h,] [istem;|,] hedef[, hedef...]`; `INPUTF` dosya formunun eş adıdır. `OPEN yol FOR INPUT|OUTPUT|APPEND|BINARY|RANDOM AS [#]h [LEN = n]` — mod eş anlamlıları: `IN/I`, `OUT/O`, `A`, `BIN/B`, `RAND/R` (`file_io.fbs` 204–233). `GET [#h,] arg[...]` ve `PUT [#h,] arg[...]` — tutamaç sonrası en çok 3 argüman. `SEEK [#h,] konum` — konum 1 tabanlıdır. `CLOSE [#h][, ...]`. `LOCATE satır, sütun` — iki ifade de zorunlu. `COLOR fg, bg`. `CLS` — argüman kabul etmez.

**Bellek.** `POKE/POKEB/POKEW/POKED/POKEQ/POKES hedef[, ...]`, `MEMCOPYB/W/D/Q`, `MEMFILLB/W/D/Q`, `SETNEWOFFSET` — hepsi ilk öğe olarak `VIRTUAL`/`NATIVE` mod öneki kabul eder; işaretçi türlü adres varsa mod otomatik NATIVE seçilir (S-069 AUTO; `parser_stmt_basic.fbs` 498–578, `exec_eval_text_helpers.fbs` 808–815). `INC x`/`DEC x` tek tanımlayıcı deyimidir; `++`/`--` önek/sonek ifadedir. `DELETE ifade`. `VIRTUAL ram[, disk]` — yorumlayıcının bellek kum havuzunu çalışma zamanında yapılandırır; boyutlar `K/M/G/T` sonekli tek SAYI belirtecidir (S-036/S-049; `parser_stmt_basic.fbs` 454–496).

**Kabuk/gömme.** `SHELL komut [NOWAIT] [TIMEOUT e] [RUNPATH e] [OUTPATH e] [ERRPATH e] [OUTVAR değişken] [ERRVAR değişken] [CODEVAR değişken]` (`parser_stmt_basic.fbs` 174–218). `INLINE (başlık) gövde ... END INLINE` — başlık parantez kapanınca biter, gövde belirteç metni olarak saklanır (55–115).

**Görev sistemi.** `EVENT ad[(paramlar)] ... END EVENT` — eşzamanlı, sonuçsuz. `PIPE ad[(paramlar)|girdi [AS tip]] [AS tip] ... END PIPE` — değer üretir; eski yalın girdi yazımı (`PIPE Isim veri AS I32`) kabul edilir. `PARALEL ad[(paramlar)] [AS tip] ... END PARALEL` ve `THREAD ...` — `AS tip` bildirilirse `SPAWN`'ın döndürdüğü `TASK OF tip` tutamacıyla denetlenir (S-149; `parser_stmt_event_pipe.fbs` 154–193). Görev gövdesi içinde payload adları **`TASKIN`** ve **`TASKOUT`**'tur; eski `INPUT/OUTPUT` yazımı kaldırılmıştır ve uyumluluk takma adı yoktur — eski yazım yüksek sesle hata verir (`task_context_names.fbs` 11–20). `SPAWN Gorev(args)` yalnız adla çağrılan PARALEL/THREAD hedefini kabul eder; en çok 11 argüman; argüman türleri görev sınırından geçmek zorundadır (Sti* denetimi). Tutamaç üyeleri: yöntem `WAIT()/JOIN()/CANCEL()`, alan `STATUS` (STRING), `RESULT`, `ERRORTEXT` (STRING) (`mir_lower_expr.fbs` 875–901). `TASKGROUP` üyeleri: `ADD(görev)` ve `JOIN()`; **`JOINALL` bu kaynakta çağrılabilir bir üye değildir** — çözümleyici onu bilinmeyen üye olarak reddeder (905–912). `TRIGGER hedef[, veri...]` kısa biçim; `TRIGGER EVENT|PIPE|THREAD|PARALEL hedef` açık biçim. `SLOT` tek başına açılırsa 0–255 bağlama tablosu kurar: `ad kimlik ON|OFF [EVENT|PIPE|THREAD|PARALEL] hedef` satırları + `END SLOT`; `SLOT <U8 n>` bayt ek açıklaması yalnız I8/U8 kabul eder. `ON tür hedef [SLOT <U8 n>]` / `OFF tür hedef [SLOT <U8 n>]`. `LOCK hedef[, hedef...] ... END LOCK` — hedef değişken, MUTEX ya da CONSOLE olabilir; `UNSAFE ... END UNSAFE` (S-146 Model D; `parser_stmt_registry.fbs` 477–518). `DIM m AS MUTEX` kendi kilidini kurar; `DIM ATOMIC sayaç AS I64` değişkene `LOAD()/STORE(v)/ADD(v)/SUB(v)/EXCHANGE(v)/CAS(eski, yeni)` üyelerini bağlar — CAS `I32` döndürür, üye başına en çok 2 argüman (`mir_lower_expr.fbs` 956–991; yerli yayım `lock xadd/xchg/cmpxchg`).

**OOP.** `CLASS ad [: taban] [IMPLEMENTS arayüzler] [MIXIN sınıf...] [DECORATOR ad[(arglar)]] ... END CLASS`; bayraklar `ABSTRACT FINAL SEALED STATIC`; alan `alan[(sınırlar)] AS tip` (`STATIC`/değişmezlik niteleyicileriyle), `PROPERTY ad AS tip [GET ... END GET] [SET ... END SET]`, `METHOD ad[(paramlar)] [AS tip] ... END METHOD`, `CONSTRUCTOR[(paramlar)] ... END CONSTRUCTOR` — sınıf başına bir kez, ad ve dönüş tipi yasak; `DESTRUCTOR [ad] ... END DESTRUCTOR` — parametre ve dönüş tipi yasak, ad verilirse sınıf adıyla eşleşmek zorunda; `OPERATOR sembol[(param)] [AS tip] ... END OPERATOR`; `FRIEND ad[, ad...]` (`parser_stmt_decl_core.fbs` 240–1048). `INTERFACE ad ... END INTERFACE` gövdesi `METHOD` bildirimleridir. `ENUM ad [AS taban]` öğeleri `ad [= ifade]` biçiminde, virgül ya da satır ayrıklı, `END ENUM`. Alıcılar: `THIS`/`ME`/`SUPER` — `CALL ME.m(...)` ifadesel çağrıya indirgenir (S-601). `INSTANCEOF` çalışma zamanı denetimidir. `NEW Sınıf(args)` ifadesi, `DELETE ifade` deyimidir.

**Kayıtlar.** `TYPE ad` / `STRUCT ad [ABI C|UX] [PACK 1|2|4|8|16|32|64] [ALIGN n]` / `UNION ad [ABI ...] [PACK ...] [ALIGN ...]` + alanlar + `END TYPE`; UX ABI yerleşimi dilin kendisidir, C ABI çağrı sınırı içindir (`parser_stmt_decl_core.fbs` 1519–1560+).

**Büyük sayılar.** `DIM x AS BIGF(100)` — kesinlik sabiti zorunlu olabilir; `BIGI/BIGINT`, `BIGF` (öntanımlı 256), `BIGD` (80), `BALL` (256), `EXTFP/FP80` (80), `FP128` (128) kurucu çağrıları `BIGINIT(kind, değer[, kesinlik])` genel biçimine katlanır (`exec_eval_text_helpers.fbs` 64–147). Arka uç `uxb_bigfp.dll` ABI'sidir (`__uxb_rt_big_init/to_str/free`).

## 5. Yerleşik İşlevler (motor motor)

Üç motorun (AST yorumlayıcı `exec_eval_*`, kanonik-MIR yorumlayıcı `mir_interp_builtin.fbs`, yerli x64 `mir_x64_builtins.fbs`) ortak paydası ve farkları:

| Küme | İşlevler |
|---|---|
| Aritmetik | `ABS SQR SQRT SIN COS TAN ATN LOG EXP FIX INT SGN POW(x64) MOD` |
| Dönüşüm | `CINT(banker) CLNG CSNG CDBL VAL STR ASC CHR LEN CPLEN(UTF-8 kod noktası) HEX OCT BIN` |
| Dizge | `LEFT RIGHT MID INSTR LCASE UCASE LTRIM RTRIM TRIM SPACE STRING(n, ch\|s)` |
| Bellek | `PEEK PEEKS PEEKB/W/D/Q VARPTR SADD LPTR CODEPTR SIZEOF OFFSETOF` |
| Dosya | `LOF EOF` (tek argüman zorunlu) |
| Rastgele/zaman | `RND [x] RANDOMIZE TIMER` — `TIMER()` boş, `TIMER(birim)`, `TIMER(baş, son, birim)`; birimler ns/us/ms/s/min/h/day/year |
| Klavye | `INKEY(bayraklar[, durum]) GETKEY()` |
| Koleksiyon | `LIST_NEW/LISTADD/LISTGET/LISTSET/LISTLEN/LISTREMOVE/LISTCLEAR` · `DICT_NEW/DICTSET/DICTGET/DICTHAS/DICTLEN/DICTKEYAT/DICTVALUEAT/DICTCLEAR` · `SET_NEW/SETADD/SETHAS/SETLEN/SETREMOVE/SETMEMBERAT/SETCLEAR` |
| Tür | `TYPEOF INSTANCEOF BIGINIT BIGI BIGF BIGD BALL EXTFP FP128` |

## 6. Ön İşlemci: `%%` Komut Kataloğu

Kaynak: `preprocessor/preprocess_parser.fbs` 44–87 (kanonik komut tablosu) + `preprocess_engine.fbs` işleyicileri. Yönerge biçimi `%%KOMUT argümanlar`'dır; sözcük çözücü yalnız `%%` ile başlayan satırları ön işlemciye verir (`preprocess_lexer.fbs` 37–42). Meta döngü gövdelerinde değişken genişletme `%%ad` ya da `{{ad}}` yazımıyladır (`preprocess_engine.fbs` 395–401).

| Aile | Komutlar |
|---|---|
| Makro | `DEFINE MACRO UNDEF IF IFN IFC ELIF ELSE ENDIF` |
| Yapılandırma | `INCLUDE ALIAS SET EVAL PROFILE CONFIG_FILE PATH_ALIAS` |
| Meta | `LOCK_META DUMP_META SOURCE_MAP EMITNOTE ENV DEPRECATED INFOMETA ASSERT_META WARN_META` |
| Şablon | `TEMPLATE TEMPLATE_BEGIN TEMPLATE_END TEMPLATE_USE` |
| Derleme | `MINIFY FINGERPRINT_ASSETS HASHFILE COPY_DIR EXPANDLIMIT` |
| Gömme | `EMBEDTEXT EMBEDBASE64 LICENSEFILE HTMLIMAGE HTMLAUDIO` |
| Web üretim | `CSS_RULE CSS_IMPORT MD_SAFE MD_CSS BREAK CONTINUE TARGET OUTDIR ASSET_ROOT ASSET_COPY ASSET_FILE ASSET_IMAGE ASSET_AUDIO ASSET_REQUIRE` |
| Manifesto | `MANIFEST_SET MANIFEST_REQUIRE WAT_IMPORT WAT_EXPORT JS_LINE HTML_LINE CSS_LINE JSON_SET` |
| Bölüm | `SECTION ENDSECTION JS_BEGIN JS_END WAT_BEGIN WAT_END WAT_FUNC_BEGIN WAT_FUNC_END WASM_HOST_JS_BEGIN WASM_HOST_JS_END HTML_BEGIN HTML_END CSS_BEGIN CSS_END JSON_BEGIN JSON_END JSON_ARRAY_BEGIN JSON_ARRAY_END MD_BEGIN MD_END` |
| Meta döngü | `FOR FOREACH ENDFOR ENDFOREACH NEXTMETA REPEAT ENDREPEAT UNTILMETA` |
| Platform | `PLATFORM DESTOS NOZEROVARS SECSTACK ENDCOMP ERRORENDCOMP` (`NOZEROVARS` yerel sayısal değişkenleri sıfırlanmamış bırakır — MIR'de `__nzv_` sonekiyle işaretlenir) |
| Web manifesto B | `BUNDLE_NAME BUNDLE_VERSION BUNDLE_ID AUTHOR LICENSE BUILD_ID SANDBOX_ROOT BROWSER_ENTRY SCRIPT_ENTRY STYLE_ENTRY DATA_JSON CSP SECURITY_NOTE CAPABILITY EXPORT_BASIC API_ENDPOINT ROUTE REQUIRE_ASSET HOST_IMPORT GEN_FILE FEATURE TEST_EXPECT DOC GEN_BLOCK GEN_END` |

`%%TARGET` değeri makro olarak da kaydedilir; `%%EXPANDLIMIT` 1–10 000 000 aralığı dışında reddedilir; `%%ALIAS` döngüsel genişletmede `PREPROCESSOR_ALIAS_CYCLE` ile kapanır.

## 7. Komut Satırı: Fiiller ve Seçenekler

Kaynak: `cli/cli_help.fbs` (tüm tablo), `cli/cli_verb_dispatch.fbs`. Sürüm metni: **uXBasic Compiler v1.06 (12.06.2026)**. Kullanım: `uxb <fiil> [kaynak] [seçenekler...]`; `uxb @komutlar.uxcli` toplu komut dosyası çalıştırır.

Fiiller: `lex par ast sem hir mir int x64 jsw wat bld run chk fmt map doc rel hlp ver`. Seçenek aileleri: denetim (`--strict --max-steps N --task-workers N(1..1024) --time-passes --validate-all...`), hedef (`--target x64|js|wat|wasm|browser --emit-js/--emit-wat/--emit-wasm/--emit-browser/--emit-x64-nasm --build-x64 --wat2wasm[=yol]`), çıktı yolu (`--js-out --wat-out --wasm-out --html-out --build-x64-out --out-root --artifact-root --extfp-runtime-dir`), kanıt JSON'ları (30'dan çok `--*-json-out` anahtarı: token/ast/hir/mir/semantic/symbol/type/layout/backend/trace/...). Kılavuzun Kısım 4'teki komut tablosu bu envanterle birebir örtüşür.

## 8. Tarayıcı Çalışma Zamanı (JS ana bilgisayar sözleşmesi v2)

Kaynak: `src/codegen/js/runtime/ux_basic_runtime.js` (215 satır — önceki 600+ satırlık çekirdeğin yerine geçen, manifesto güvenceli küçük köprü). `bootUxBasic(manifestUrl)` → `UxBasicRuntime`; yetenek modeli `manifest.capabilities` üzerinden `requireCapability` ile kapanır (`UXB_CAPABILITY_DENIED`); BASIC dışa aktarımları `manifest.exports` beyan edilmeden JS'den çağrılamaz (`BASIC_EXPORT_NOT_ALLOWED`); nesne modeli `registerClass/objectNew` — kurucu zinciri tabandan türe doğru, `__uxbVTable` yuvalarıyla `virtualCall`; `objectDelete` yıkıcıyı türe doğru sırayla çağırır; `on/emit` olay demeti; `api(alias, body)` yalnız `manifest.api` beyanlı uca `fetch`; `loadWasm/callWasm` WASM modülünü bağlar. Kılavuzun proje 50'sindeki `%%EXPORT_BASIC`/`%%CAPABILITY`/`%%API_ENDPOINT` yönergeleri bu sözleşmenin manifesto karşılığıdır.

## 9. Kılavuza Uygulanan Düzeltmeler (bu taramanın sonucu)

| Yer | Önce | Sonra | Gerekçe (kaynak) |
|---|---|---|---|
| Kısım 5, Bölüm 46 kodu | `g.JOINALL()` | `g.JOIN()` | `mir_lower_expr.fbs` 905–912: grup üyesi tablosunda yalnız `ADD` ve `JOIN` var; `JOINALL` bilinmeyen üye hatası üretir |
| Kısım 5, Bölüm 46 anlatım (46.2) | "`g.JOINALL()` ile toplu beklenir" | "`g.JOIN()` ile toplu beklenir" + imanın kapsamı | aynı |
| Kısım 5, Bölüm 46 anlatım (46.3 sonrası) | "`TASKGROUP`'un `JOINALL`'ı" | "`TASKGROUP`'un `JOIN`'i" | aynı |
| Kısım 5, Bölüm 46 yüzey tablosu | `.JOINALL` tümünü bekler | `.JOIN()` tümünü bekler | aynı |
| Kısım 5, Bölüm 46 yüzey tablosu | `sira.CAS(eski, eski + 1) = 1` | `IF sira.CAS(eski, eski + 1) = 1 THEN` | gerçek programdaki kullanımın sözdizimiyle birebir örtüşmesi |

**Kılavuzun doğrulanan ve dokunulmayan kısımları:** Bölüm 43 (çekirdek dil + `PRINT #` + `TIMER`), 44 (uxnn3), 45 (uxraylib), 47 (uxcrypto/uxjson/uxfs), 48 (uxhttp/uxjson/uxsqlite/uxlog), 49 (uxllama/uxconfig) kod listeleri, bu taramanın çözümleyici grameriyle satır satır uyumludur: `PUT #1, pos, 8, n` (tutamaç sonrası ≤3 argüman), `OPEN ... FOR BINARY AS #1`, `PEEKS(adres, uzunluk)`, `SADD`, `LISTADD(tutamaç, değer)`, `SELECT CASE`/`CASE a TO b`/`CASE ELSE`, `WHILE/WEND`, `DO/LOOP`, `EXIT DO`, `TRY/CATCH`, `DIM ... = ilkdeğer`, `CONST ad AS I32 = ...`, `FUNCTION ad(p AS F64) AS I32`, `MAIN ... END MAIN`.

## 10. Kütüphane Çağrı Sınırı: FFI ve Kütüphane Sözleşmeleri

`CALL DLL "dosya", "işlev", tipListe, argümanlar...` ve `CALL API ...` biçimleri tek ABI10 yüzeyini paylaşır: gerçekleme türleri **VOID I32 U32 I64 U64 F64 PTR STRPTR** (+ eski BYREF/BYVAL) ve çalışma zamanı argüman sınırı **10**'dur — `uxffi.dll v1.20` sözleşmesi (`parser_stmt_dispatch.fbs` 296–321). `DECLARE FUNCTION f(...) AS tip CDECL LIB "x.dll" ALIAS "y"` bildirimi yerli hedefte doğrudan bağlanır. Kütüphane modülleri (`uxnn3`, `uxraylib`, `uxcrypto`, `uxjson`, `uxfs`, `uxdatetime`, `uxhttp`, `uxsqlite`, `uxlog`, `uxllama`, `uxsystem`, `uxconfig`...) `INCLUDE "include/modules/<mod>.uxmh"` başlığıyla bağlanır; çalışma zamanı servis kataloğunda kütüphane ailesi çağrıları `LIBRARY/JSON/REGEX/HTTP/OS/LLAMA/LUA/PROLOG/SQLITE` servisleri olarak `X64,JS,WASM,BROWSER` hedef matrisiyle taahhüt edilmiştir (`runtime_service_catalog.fbs` 135–154; dosya ve DLL ailesi yalnız `X64`).

---

**Sonuç:** src(27.10) anlık görüntüsü, kılavuzun anlattığı dil yüzeyini satır satır doğrulamış; tek zorunlu düzeltme (TASKGROUP üyesi) kılavuza uygulanmıştır. Görev modelinin tartışmasız yazımı `PARALEL`, görev içi payload adları `TASKIN`/`TASKOUT`, grup beklemesi `JOIN()`, atomik üyeler `LOAD/STORE/ADD/SUB/EXCHANGE/CAS` olarak sabittir. Bu rapor, izleyen kısımların ve gözden geçirmelerin kaynak dayanağıdır.
