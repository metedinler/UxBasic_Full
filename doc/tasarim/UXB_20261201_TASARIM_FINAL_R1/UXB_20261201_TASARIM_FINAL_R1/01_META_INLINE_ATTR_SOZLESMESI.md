# uXBasic META — ortak önişlemci, AST/MIR bilgisi ve bağlama sözleşmesi (R1)

**Normatif kapsam:** R1-01…04, D30-31, F30-02/03 ve özgün META planı. Kaynak: 30.11 arşivi `docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md`, özellikle 20–21 Ekim ekli §16–26; `UXB_META_KOMUT_KATALOGU_PLAN_20261020.json`; `META_BIRLESIK_IMALAT_PLANI_20261020.md`. Örnekler hedef sözdizimidir, çalışan derleyici testi değildir.

## 1. Bir motor, iki giriş

```text
ham .uxb → %% PP → expandedSource + PreprocessResult
                 → REM %% tarama + lexer/parser → AST
                 → MetaBindAST → semantic/type/layout → AST_TYPED
                 → MIR lowering + MetaBindMIR → canonical MIR / verifier
                 → altı ürün yolu → POST çıktıları

CONFIG/PRE/AST/AST_TYPED/MIR/POST MetaSession
    └─ ortak CommandRegistry → ortak PP handler / tipli sorgu / gerçek generator / pass
       → MetaDelta (kaynak, unit, metadata, artifact, tanı, bağımlılık, staged patch)
```

124 PP başlığı aynı komut kimliği, parametre şeması, handler ve tanıya bağlanır. `%%DEFINE` ve açık META oturumundaki `REM %%DEFINE` farklı oturum verileriyle aynı hizmeti çağırır. DEFINE/MACRO/ALIAS metinsel; LET tipli; COMMAND_ALIAS komut kimliği eşleme. Hiçbiri birbirinin yerine sessizce kullanılmaz. `PP_RUN TEXT ...` veya `FILE ...` normal PP hizmetini yeni izole oturumda çağırır; `PPResult` kaynak, manifest, assets, diagnostics, origin ve bağımlılıkları taşır. Aynı çeviri birimi INCLUDE makroları paylaşabilir; ayrı derlemeler sızdırmaz. Yeni bir PP kopyası, ayrı 124 META parser'ı ya da 124 MIR opcode yoktur.

| Kanal | Anlam |
|---|---|
| `%%...` | Ham kaynak önişlemci veya izinli CONFIG kaydı |
| `REM %%ATTR ...` | Sonraki uygun AST öğesine bağlı metadata |
| `REM %%MIR ...` | Sonraki uygun öğenin gerçek derleme politikası |
| `REM %%META BEGIN faz NAME ad` … `REM %%META END` | Açık programlanabilir META oturumu |
| `REM %%<eski 124 PP adı>` açık blok dışında | Özgün §17'deki eski yorum istisnası; yürütülmez |
| Tanınmayan META adı | Açık META tanısı, yorum gibi yutulmaz |
| String/literal içindeki `REM %%` | Veri, yürütülmez |

`%%PP A/B`, `--pp`, `--preprocessor` yok; eski A/B seçici no-op olarak geri getirilmez. `_` içeren özgün PP/META kanonik isimleri aynı kalır; çekirdek kullanıcı adlarının kuralı bu ayrı direktif kanalına topluca uygulanmaz.

## 2. INLINE çakışması — kaynak kanıtı

| Yapı | Gerçek iş | Dayanak |
|---|---|---|
| `INLINE ... END INLINE` | Ham hedef kodu/assembly bloğu | `src/parser/parser/parser_stmt_basic.fbs:55–115`: `INLINE_STMT`, header/body, `AST_FLAG_INLINE`; `src/codegen/x64/inline_backend.fbs:65–127`: dört argüman ve kapanış; 183–255 x64 arch, assembler, ABI, preserve, stack, shadow kontrolü |
| `REM %%MIR INLINE` | Rutin gövdesini çağrı noktasında genişletme politikası | Özgün META planı §5, satır 124–130 |

Normal INLINE başlığı kaynakta dört parçalıdır: `INLINE(arch, assembler, kind, policy)` ve `END INLINE`. x64 doğrulayıcısında `X64/X86_64/AMD64`, `NASM/MASM/GAS`, `SUB/FUNCTION/PROC`, `ABI=WIN64`, `PRESERVE=...`, `STACK=16`, CALL varsa `SHADOW=32` aranır. Bu statik denetim, tüm assembler ve yürütme yollarının çalıştığı anlamına gelmez. 32-bit x86 emekli. Linux ve diğer ABI için mevcut hedef sözleşmesi/gerçek sağlayıcı gerekir; Win64 bayraklarını otomatik taşıma.

```basic
REM %%MIR INLINE
FUNCTION Kare(x AS F64) AS F64
    RETURN x * x
END FUNCTION
```

Bu satır normal INLINE parser'ına gönderilmez, assembly bloğu açmaz. `END FUNCTION` fonksiyonun sonudur, `END INLINE` veya `END MIR` gerekmez. Bağlanan rutin kimliği, overload imzası ve gövde revizyonu üzerinden politikayı gerçek inliner tüketir. Sadece isimden gövde genişletme isteği anlaşılmaz; fonksiyon adı kimlik, politika ise optimize etme talebidir. Uygun rutinlerde normal otomatik optimizasyon da yapılabilir; ikisi aynı gerçek inlining altyapısını kullanır. Gerçek inliner yoksa `META_MIR_POLICY_NOT_IMPLEMENTED`. Tüketici varsa ama recursion, FFI, asm, yan etki, ömür veya ABI nedeniyle genişletme mümkün değilse açık sebep raporu; politika başarı taklidi yapmaz. Gerekli uygunluk koşulları eski optimizasyon semantiğine bağlıdır.

### 2.1. Semantik koruma örneği

```basic
sonuc = Kare(Oku())
```

Yanlış inlining `Oku()*Oku()` üretir; iki çağrı ve değişen yan etkiler. Doğru lowering önce `Oku()` sonucunu bir kez değerlendirir, tipli geçiciyle çarpar; hata/temizlik/çağrı bağlamı korunur. `CHECK`, TipN, F80/F128 hassasiyeti ve `RETURN` kontrol akışı değiştirilmez. AST ve AST-x64 aynı program sözleşmesini korur; optimizasyon zorunlu runtime dönüşüm değildir. JS/WASM tarafında ham x64 asm doğrudan çalışmaz: `js_expr_emit.fbs:355`, `wasm_instr_emit.fbs:96` bloklama kaydı mevcut. Native callable provider veya taşınabilir BASIC/ortak runtime alternatifine ihtiyaç vardır.

## 3. ATTR bağlama — kapatma gerektirmez

```basic
REM %%ATTR TEST
FUNCTION TestToplama() AS BOOLEAN
    RETURN (2 + 2) == 4
END FUNCTION

FUNCTION NormalHesap() AS I32
    RETURN 7
END FUNCTION
```

| Aşama | Bağlama durumu |
|---|---|
| Genişletilmiş kaynakta ATTR | Kaynak konumu, origin, lexical scope ve öznitelik argümanlarıyla bekleyen kayıt |
| FUNCTION TestToplama ayrıştırılır | Rutin düğümü ve sembol kimliğine bir kez bağlanır; bekleyen kayıt tüketilir |
| END FUNCTION | Rutin gövdesi biter; ATTR daha önce bağlanmıştır |
| FUNCTION NormalHesap | TEST kaydı yok |

Öznitelik bir blok değil, düğümün metadata'sıdır. `END ATTR` eklenmez. İsim üzerinden test keşfi yardımcı konvansiyon olabilir ancak `TestVerisiOlustur` gibi yanlış pozitif üretir; `ATTR TEST` kesin açık niyettir. TEST adı başına işlev çalıştırılmaz. Gerçek test keşfi/runner ilgili çağrılabilir imzayı, argüman beklentisini ve sonucun yorumlanmasını kendi kayıt şemasından doğrular; örnekteki parametresiz BOOLEAN test hedef biçimidir.

### 3.1. R1 deterministik bağlama kuralları

1. PP genişletmesi bittikten sonra `REM %%ATTR` ve `REM %%MIR` kayıtlarını kaynak haritasından çıkar. Dize veya sıradan yorum içinde görünen metni komut olarak işletme.
2. Aynı lexical kapsam içindeki birbiri ardına gelen öznitelik satırları bekleyen kayıt kümesinde birikebilir. Boş satır ve sıradan yorum bir öğe değildir. İlgili ilk gerçek AST öğesine bağlanır; **uyumsuz öğeyi atlayıp daha sonraki uygun fonksiyona sıçramaz**. Geçersiz target açık tanıdır.
3. Kapsam/derleme birimi sonu, hedefi olmayan EOF, yanlış nitelik/argüman, çakışan tekil nitelik, izin verilmeyen öğe türü açık tanı alır; başka dosya/namespace'e bekleyen kayıt sızdırılmaz. INCLUDE veya FOREACH tarafından birlikte üretilen direktif + bildirim kaynak izi sayesinde doğru bağlanır. Kayıtların tekrar edebilirliği ilgili ATTR şemasına bağlıdır; aynı TEST işaretini iki kez yürütmek yoktur.
4. Düğüm/simge kimliği kullanılır; yalnız satır veya metin adı yetmez. Overload, DECLARE ve tanım birleşiminde kayıt gerçek çözümlenmiş sembole bağlanır; çakışan beyanlar tanı. Kopyalanan/generatordan çıkan her öğenin ayrı kimliği ve origin kaydı olur.
5. AST_TYPED aşamasında tip/erişim/target sözleşmesi doğrulanır. MIR üretiminde gereken metadata çözülmüş rutin/işlem kimliğine taşınır. AST'de duran ve MIR/backend tarafından tüketilmeyen aktif politika tamamlandı sayılmaz.
6. `REM %%ATTR` kapsamı yalnız bağlandığı öğedir; sonraki öğe, kardeş sınıf veya bütün dosya kendiliğinden etkilenmez. Açık sembol hedefleme özgün katalog kapsamındadır; kesin parser argüman şeması M0/M3'te özgün §23 ile doğrulanır, yeni sözdizimi icat edilmez.

```basic
REM %%ATTR REFLECT
REM %%ATTR SERIALIZABLE
TYPE BalikOlcumu
    numara AS I32
    agirlik AS F64
END TYPE
```

İki ayrı kayıt aynı TYPE'a bağlanır. REFLECT ve SERIALIZABLE yalnız kayıt; gerçek reflection/serializer generator gereklidir. `DERIVE` kayıtlı davranış üreticisi üzerinden gerçek rutin oluşturur; kullanıcının tanımı ve EQ/HASH uyumu D30-16 ile korunur.

## 4. Faz ve öğrenilen bilgi

| Faz | Sorgu | İzinli çıktı | Yasak yanlış davranış |
|---|---|---|---|
| CONFIG | Şema, modül, hedef, profil | Modül/komut/üretici/check/pass kaydı | Yürütülmemiş provider'ı PASS |
| PRE | Ham kaynak, makro, dosya | expandedSource, artifact/manifest | Henüz olmayan AST'nin tip bilgisini varsayma |
| AST | Düğüm, bildirim, origin | ATTR, yapısal sorgu, staged kaynak | Çözülmemiş tipi ABI sayma |
| AST_TYPED | Sembol, tip, layout, erişim, LIBTYPE | Generator, typed check, staged AST patch | Semantik denetimi atlama |
| MIR | Opcode, operand, CFG, çağrı, politika, layout bağı | MIR analizi/politikası/staged patch | Ham IR belleğine doğrulamasız yazma |
| POST | Doğrulanmış snapshot ve gerçek target sonucu | Rapor, artifact, sonraki build önerisi | Bitmiş derlemeyi gizlice değiştirme |

Tipli MetaSession: compiler/build/registry revizyonu, hedef, faz, scope, makro ve değer ortamı, roots, kaynak izi, bağımlılık, bütçe. QueryResult değişmez görüntüdür; `SymbolRef`, `TypeRef`, `AstRef`, `MirRef`, `OriginRef`, `ArtifactRef`, `Diagnostic` opak ve revizyonlu kimliklerdir. AST/MIR AST iç pointer'ları kullanıcı runtime PTR'ı değildir. Eski revizyonlu sorgu sonucu commit sonrası yeni temsil için kullanılmaz. Bütün metadata'yı ASTNode içine gömerek her programın belleğini şişirme; yan kayıt/indeks kullanılabilir. Gereksiz yeni çalışma zamanı maliyeti yok.

### 4.1. Tipli sorgu + mevcut PP komutu örneği

```basic
REM %%META BEGIN AST_TYPED NAME BuildWrappers
REM %%LET functions = QUERY FUNCTIONS WHERE ATTR("EXPORT")
REM %%FOREACH function IN functions
REM %%GENERATE WRAPPER FOR function TARGET "JS,WASM"
REM %%ENDFOREACH
REM %%META END
```

Bu özgün 20 Ekim örneğidir. `WRAPPER` kayıtlı üretici gerektirir. `FOREACH` derleme zamanı tipli koleksiyon bağlar; programın `FOR EACH STATIC`/`DO EACH` davranışını değiştirmez. Şablon/HTML/JSON/DOC/GEN_FILE komutları veriyi çıktı işleyicisine aktarır. Öğrenilen program bilgisi kaynak/ABI kanıtı; rapor/manifest tek başına gerçekleşmiş işlev değildir.

## 5. Güvenli üretim ve dönüşüm

- `EMIT_SOURCE` / `EMIT_UNIT` üretilen kaynakları normal lexer/parser/semantic/MIR zincirine döndürür. Yeni kaynak birimleri origin, dependency ve hijyenik unique ID taşır. Üretim döngüsü/rekürsiyon budget ile sınırlandırılır.
- `STAGE_AST_PATCH` / `STAGE_MIR_PATCH` expected revision taşır; `CHECK_PATCH` ilgili semantik/layout/owner/CFG/ABI kontrolü yapar; `COMMIT_PATCH` doğrulanmış transaction'a izin verir. Eski snapshot/cache'ler invalidate edilir. Başarısız durumda eski program korunur. AST değişikliği lowering'i tekrar gerektirir.
- `REGISTER_PASS` READS/WRITES/REQUIRES/INVALIDATES metadata; topolojik geçiş sırası, çevrim ret. `RUN_PASS` gerçek tüketici. S-034 doğrulayıcı tek registry/gate; yapısal verifier PASS, dönüşümün anlamsal eşdeğerliği için tek başına yeterli değildir.
- `DEPENDS_ON`, `CACHE_KEY`, `TRACE_META`, `EXPLAIN_META`: compiler, runtime, tip/ABI, provider, target, kaynak ve generator revizyonları. Kullanıcı cache etiketi zorunlu bağımlılıkların yerine geçmez. Dış I/O ve ENV açık bağımlılık; `SAFE_PATHS` ve root sözleşmesi korunur.
- `REGISTER_CHECK`, `RUN_CHECK`, `COMPARE_TARGETS`: gerçek test sonucu + bağımsız oracle. `PROPOSE_PATCH`: yama artifact'i; otomatik canlı compiler değiştirme yok. `BOOTSTRAP_CHECK`: gerçek toolchain ve test, var olmayan build'e PASS yok.
- `TARGET`, `DESTOS`, `NOZEROVARS`, `SECSTACK` geçmiş fazı değiştirmez; gerekli hedef tüketicisi yoksa açık ret. PP'nin `SOURCE_MAP` mevcut kaynak etiketi işlevi ile debugger source map/CLI çıktısı aynı vaat değildir.

## 6. Kabul senaryoları

| ID | Test | Beklenen |
|---|---|---|
| R1-M01 | 124 PP komutu ham kanalda + META bloğunda | Aynı handler, uygun fazda gerçek etki; kapatıcı ve argüman retleri |
| R1-M02 | A/B seçiciler | Açık removed tanısı; A/B motoru yok |
| R1-M03 | İki TEST fonksiyonu ve işaretsiz üçüncü | İlk ikisi keşfedilir, üçüncü edilmez |
| R1-M04 | İsim Test ile başlıyor ama ATTR yok | Açık ATTR temelli keşif listesinde yok |
| R1-M05 | Boş satır/yorum, birden çok ATTR | Doğru tek bildirime bağlanır |
| R1-M06 | Yanlış hedef, kapsam sonu, dangling, geçersiz ATTR | Tanı; metadata sızmaz |
| R1-M07 | FOREACH/INCLUDE iki ayrı fonksiyon üretir | İki farklı origin ve symbol ID, doğru ATTR |
| R1-M08 | Normal INLINE ve MIR INLINE aynı dosya | İki farklı parser/semantic görev, farklı kapanış; mevcut native blok bozulmaz |
| R1-M09 | Inliner yok veya unsafe aday | Açık tanı/sebep; sahte optimize başarı yok |
| R1-M10 | Kare(Oku()) inline edilirse | Oku bir kez, tip/yan etki/hata korunur |
| R1-M11 | QUERY AST/typed/MIR | Faz ve tip bilgisi doğru; stale ref ret |
| R1-M12 | Üretilen kaynak hatalı | Normal semantik tanı ve generated origin |
| R1-M13 | Patch invalid / valid | Rollback / doğrulanmış yeni revizyon |
| R1-M14 | Bağımlılık değişir | Cache invalidation; stale serializer yok |
| R1-M15 | Altı motor + oracle | Her desteklenen hedef gerçek çıktı/hata/ömrü ile sınanır |
| R1-M16 | Ham x64 blok JS/WASM | Gerçek sağlayıcı/portatif karşılık yoksa açık unsupported |

Bu liste özgün M0–M10 kabul senaryolarını genişletir; onları silmez. Yeni M11 aşaması yoktur. R1 yalnız kabul edilen hedefi netleştirir.
