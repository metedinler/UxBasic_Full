# uXBasic — 30 Kasım 2026 kaynak temelli tasarım kararları

**Teslim:** Tasarım kapanış turu 1 · **Dayanak:** 30.11.2026 yüklenen üç arşiv · **Belge statüsü:** Kullanıcının bu turdaki karar alma yetkisine dayanılarak seçilmiş yeni hedef sözleşme. Eski kullanıcı kararları ile bu turda seçilen tasarım hükümleri ayrı tutulur. Kaynak düzeyinde denetim yapılmıştır; uygulama değişikliği/derleme/çalıştırma yapılmamıştır.

> **Dondurma eki:** `00_TASARIM_DONDURMA_VE_SON_KARAR.md` içindeki F30 hükümleri özellikle D30-28 ve D30-31 motor/PP geçiş hükümlerine üstün gelir. Bu dosya ilk tur tarihsel ana karar metni olarak aynen korunmuştur.

## 0. Okuma ve yetki

Bu belge `doc/tasarim/UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md` (24.11 birleşik sözleşme) içindeki A-01…A-20'yi ve `docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md` içindeki N01…N15'i aynı karar zincirinde çözer. İlave kararlar doğrudan kaynak incelemesi ve `ai_koordinasyon/SORUN_TAKIP.md` ile ilişkilendirilir. BSS'nin U001–U088 özellik kartları iptal edilmez; ek envanter her birini gösterir. Önceki metindeki K-01 ile BSS'deki K01 aynı kimlik değildir. Bu belgede yeni kararlar **D30-xx** olarak adlandırılır; mevcut kayıt numaraları değiştirilmez.

- **K:** Önceden kullanıcı tarafından kesinleştirilmiş hüküm.
- **D30:** Bu turda kullanıcının yetkilendirdiği tasarım seçimi; uygulanabilir normatif hedef. Önceki açık kullanıcı hükmüyle çelişirse önce kullanıcı hükmü geçerlidir.
- **S:** Yüklenen 30.11 kaynak kodunda doğrudan görülmüş uygulama/eksiklik. Bu bir derleme sonucu değildir.
- **R:** Arşivdeki geçmiş tarihli ölçüm veya rapor. Güncel test olarak kullanılmaz.
- **İ:** İmalat/ölçüm işi. Tasarım kararı kapalı olabilir ama İ açık kalır.

Arşiv dosyaları kaynak çalışma alanına birleştirilmiştir; kullanıcının bilgisayarına veya GitHub deposuna yazılmamıştır. Arşivlerin ortak dosyaları CRC ve boyut bakımından çelişmiyor. Bu oturumda yerel `fbc` çalıştırılabilir dosyası bulunmadı; bağımsız test klasörleri, Windows derleyici çıktıları ve güncel çalıştırma logları da talep gereği paketten çıkarılmış. Arşivde geçmiş test kopyaları ve örnekler var; bunlar ile canlı test paketi birbirinin yerine geçmez. Bu nedenle hiçbir motor için yeni PASS iddia edilmeyecek. 23 paradigma ve 88 U kartı hedef kapsamda kalır. Bu dosya bütün tarihsel belgelerin satır satır tamamlandığı iddiası değil, açık kararların öncelikli kaynak temelli çözümüdür.

## 1. Kaynak incelemesinin önceki konuşmayı düzelttiği noktalar

| # | Önceki anlatım / risk | 30 Kasım kaynağında görülen durum | Karar |
|---|---|---|---|
| 1 | `STATIC` parser/MIR henüz yok | `ParseForEachStmt` STATIC belirtecini okuyor, `AST_FLAG_EACH_STATIC` tanımlı; `MIREachUsesSnapshot` ayrımı yapıyor | S-135 eski raporu güncellenmeli; kod var ama tam kabul yok |
| 2 | Dizi MIR FOR EACH canlı okuyor | `MIRLowerArrayEachLoop` önce `LIST_NEW/LISTADD`, sonra `LISTGET` ile yakalıyor | Tipli tampon, cleanup, dynamic bounds ve parity henüz kapanmadı |
| 3 | Yeni `OPTION OVERFLOW` gerekli | K-I ve `semantic_check_block.fbs` zaten `CHECK ... END CHECK` kullanıyor | Yeni OPTION OVERFLOW yok; mevcut CHECK korunur |
| 4 | 6105 boş / taşma kodu seçilecek | `common/uxb_error_codes.fbs` 6105 `INT_OVERFLOW` atamış | Yeni kod çakıştırılmaz |
| 5 | `ISANY` anlamı belirsiz | K-C ve `semantic_naming.fbs` değeri var, ne NONE ne NAN diye tanımlıyor | ISANY ayrı bir ANY tür testi değildir |
| 6 | VAL(OF T,s) kaldırılmış veya korunmuş? | 22.11 P6 belgesi kaldırıldı diyor; güncel `parser_expr.fbs:140–165` kabul edip VALT'ye indiriyor | K-B'nin tipli ortak yüzeyi + güncel parser korunur, doküman düzeltilir; tipsiz VAL kaldırılmış kalır |
| 7 | `NULL` veya `NOTHING` yeni kodda kullanılabilir | 22.11 kesin karar NONE; `semantic_null_literal.fbs` ve P6 adlandırma geçişi mevcut | Public yüzeyde NONE; eski TYPE_NULL iç adı kalabilir |
| 8 | F80/F128N veya 128 bit I/U doğal genişleme | Son kullanıcı kararı ret; `BIGI` parserda `BIGINT` kanonik adına indirgeniyor (`parser_shared.fbs`) | Yeni sabit genişlikli/N float türü açılmaz |
| 9 | T→TN doygunluk INF üretir | `SemTnFoldLiteral` sonlu MAXN/MINN'ye sıkıştırır, uyarı verir; runtime FROMI64/FROMU64 yardımcıları da sonlu sınıra sıkıştırıyor | K-E korunur; aritmetik taşması ayrı ±INF, float→TN ayrı |
| 10 | T+TN için doğrudan dönüştürmek güvenli | `SemTnRewriteBinary` her operandı `SemTnCoerce` ile ortak N tipe çeviriyor; bu erken doygunluk yapabilir | Operand kayıplarını önleyen ortak işlem semantiği şart |
| 11 | Tamsayı ortak tipi tek | `SemCkPromote`, `SemTnPromote`, `UXBStep3TypePromoteNumeric` ayrı; ilk ikisi 64'te kısıtlıyor | Tek tip yükseltme matrisi; CHECK tip değiştiren operatör değil |
| 12 | `^` ve `XOR` zaten aynı öncelik | `parser_adim08_operator_contract.fbs:30,54` ve `parser_expr.fbs:628–648,700+` farklı seviyeler | Tek XOR precedence hedefi, ayrı testli uyum düzeltmesi |
| 13 | `-2**2=-4` kaynakta çalışır | Registry prefix 145, power 140 ve parser unary/power yapısı ters davranışı belgeler | Matematiksel hedefe geçiş kararı aşağıda; eski çıktıyı kaydet |
| 14 | STRUCT ABI BINARY mevcut | `ParseTypeStmt` seçenek döngüsü yalnız ABI C/UX, PACK, ALIGN; STRUCT/UNION C, TYPE UX | Mevcut grammar kesin; binary codec yeni hedef, C ABI'ye karışmaz |
| 15 | Çoklu kalıtım syntax mevcut | `parser_stmt_decl_core.fbs:1368–1383` yalnız bir `CLASS_BASE_REF` kuruyor | B hedefi açık; PREFER/SUPER yolları imalat işi |
| 16 | ARRAY ve LIST doğal tipli snapshot hazır | ARRAY MIR snapshot legacy dinamik LIST üzerinden; `common/iterator_contract.fbs` temel kind ve Create/Next/Close isimleri | Öğe TypeRef, owned snapshot yaşamı, scalar/managed gerçek taşıma gerekir |
| 17 | DO EACH eklemeleri doğal görür | MIR LIST/DICT/SET `srcLen` başlangıçta tek okunuyor, pozisyon döngüsü bu sınırı kullanıyor | Önce güvenli live structural mutation kuralı, sonra provider adaptasyonu |
| 18 | 255 çağrı limiti zaten uygulanmış | `exec_types.fbs:7` ve `mir_interp_state.fbs:58` 1000 tavan ve stack-safe limit kullanıyor | Kullanıcının 255 mantıksal sınırı ayrı uygulanmalı |
| 19 | Birinci sınıf kütüphane tipi yeni baştan yazılmalı | `UXBLibraryTypeContract` zaten packageName/version/dependencies/capabilities/layout/operators/magic/conversions/lifecycle ve hedef provider alanlarını içeriyor; RATIONAL manifesti var | Eski schema v1'i koru, sürümlü genişletme yap; ayrı tip engine yok |
| 20 | Sonlu float→integer kontrolü bütün tipleri kapsıyor | `SemCvHelperCode` F64 parametreli, `SemNormalizeConvChecks` INT değil FLOAT sınıfını dönüştürüyor | F80/F128 ve normal integer daraltma ayrıca düzeltilmeli |
| 21 | `ISANY` sabit katlanırken ifade çalışır | `semantic_naming.fbs:129–155` düz INT/STRING/BOOL için düğümü TRUE yapıp x'i atıyor | Bu açık yan etki çelişkisi; value query argümanı bir kez çalışmalı |

## 2. Karar ve kabul ayrımı

**D30-00:** Mevcut `A-01…A-20` artık “hangi semantik tercih edilmeli?” diye boş bırakılmayacak. Aşağıdaki seçilen hükümler tasarım hedefidir. Fiziksel ABI'nin ölçümle doğrulanması, provider bulunması veya tüm motorların eşitliği için test kapısı kapanmadan issue `YAPILDI-DOGRULANDI` yapılamaz. Tasarım ve imalat ayrı durum alanlarıdır.

## 3. Sayısal sistem — A-06/07/08/09/15/16/17/18, N14, S-740

### D30-01 — Tür evreni, yerleşim ve kanonik adlar

**K:** I8/I16/I32/I64, U8/U16/U32/U64; aynı genişlikte I/U-N; F32/F64/F80/F128; BIGI/BIGINT, BIGF, BIGD, BALL. Sabit 128-bit tamsayılar ve F*N yok. `BIGI` kullanıcı yazımı, iç kayıt `BIGINT` olabilir; iki ayrı tip kimliği değildir. İç aliaslar kullanıcıya yeni veri tipi diye sunulmaz. `BIGI`, `BIGINT` ikisi de açıkça kabul edilen isimdir. `BOOLEAN` tek kanonik mantık tipi; TRUE=-1/FALSE=0. Mevcut ABI payload/align/stride:

| Aile | Payload | Alignment | ARRAY stride | Hüküm |
|---|---:|---:|---:|---|
| I8/U8/BOOLEAN | 1 | 1 | 1 | BOOLEAN fiziksel temsil uygun canonical true/false ile |
| I16/U16 | 2 | 2 | 2 | Native |
| I32/U32/F32 | 4 | 4 | 4 | Native |
| I64/U64/F64 | 8 | 8 | 8 | Native |
| I/U-N | normal eş tip | eş tip | eş tip | Sentinel payload korunur; TypeId ayrı |
| F80 | 10 | 16 | 16 | `common/type_abi.fbs` |
| F128 | 16 | 16 | 16 | Binary128 hedef; yazılım olabilir |
| BIGI/BIGF/BIGD/BALL | 8 handle | 8 | 16 | Mevcut ABI tablo değeri; gerçek heap payload ayrı |

Bu tablo native hedef sözleşmesidir; JS/WASM fiziksel pointer/handle genişliği kendi ABI'siyle ölçülür. F80/F128 IEEE özel değer sınıfları doğru desteklenmeli; hiçbir işlem F64'e sessiz daraltılmamalı. `ISNAN`, `ISINF`, `ISFINITE` tüm F türlerinde ve N türlerinde; geniş provider yoksa açık `UNSUPPORTED`. BIGI normal tamsayı, özel değer taşımak için BIGIN eklenmez.

### D30-02 — Tek normal integer işlem tipi matrisi (A-17)

Normal I/U aritmetiği için önce iki kaynak türünün **bütün değer aralığını** kapsayan ortak tür bulunur. Mevcut I8+I8 → I32 davranışı (28 Ekim ad çözümleme ölçümünde `RETURN a+b` I16'ya açık cast ister) korunarak en küçük normal işlem genişliği 32 seçilir; yalnız küçük signed/unsigned çiftinin güvenli ortak türü için aşağıdaki tablo kullanılır. **Atama/compound atama ve `CHECK` ayrı hesaplamanın sonucunu sessiz değiştiremez.**

| Sol \ Sağ | I8 | U8 | I16 | U16 | I32 | U32 | I64 | U64 |
|---|---|---|---|---|---|---|---|---|
| I8 | I32 | I32 | I32 | I32 | I32 | I64 | I64 | — |
| U8 | I32 | I32 | I32 | I32 | I32 | U32 | I64 | U64 |
| I16 | I32 | I32 | I32 | I32 | I32 | I64 | I64 | — |
| U16 | I32 | I32 | I32 | I32 | I32 | U32 | I64 | U64 |
| I32 | I32 | I32 | I32 | I32 | I32 | I64 | I64 | — |
| U32 | I64 | U32 | I64 | U32 | I64 | U32 | I64 | U64 |
| I64 | I64 | I64 | I64 | I64 | I64 | I64 | I64 | — |
| U64 | — | U64 | — | U64 | — | U64 | — | U64 |

Not: küçük iki unsigned (U8/U16) tüm aralıkları I32'ye sığdığı için eski I32 minimum genişlik kuralı; daha büyük U32/U64 birlikte unsigned kalır. Mevcut `type_rules.fbs:215–242`, U64 ile signed karışımını U64, U32 ile I32 karışımını U32 yapar. Bu D30 hedefi o davranışı bilinçli olarak değiştirir (S-077 eski C benzeri model); U32+U32 K korunur. CHECK küçük integer işlemleri dar tipte yürütmüşse yeni minimum I32 ortak işlem kuralına geçişte eski fixture ayrı raporlanır; I8 daraltması/compound store CHECK içinde denetlenmeye devam eder. Bu yeni birleştirme, kaynakta bulunan `type_rules.fbs:215` ile CHECK ve TipN ayrı tablolarını tek kayıt altında düzeltmek için seçilmiş hedef. Bitwise aynı genişlik ve işaret sözleşmesi ayrıca seçilir: iki integer için aritmetik ortak tipin bit genişliği, signedness korunur; U64/I64 için açık dönüşüm; bitwise N ve float yok. Küçük türlerde özellikle mevcut `NOT/ROL/ROR` genişlik sözleşmesi (S-219) korunur; genel aritmetik yükseltme onların doğal bit genişliğini silmez.

`—`: Genel kayıpsız ortak sabit tip yoktur. `I64+U64`, `I32+U64` gibi ifadeler için açık `BIGI(a)` ve `BIGI(b)` veya bilinçli güvenli daraltma zorunlu. Otomatik BIGI tahsisi yok. **Karşılaştırma farklıdır:** signed negatifse bütün unsigned değerlerden küçüktür; değilse iki büyüklük unsigned biçimde kayıpsız karşılaştırılabilir. `<`, `=`, `>` için sırf ortak işlem tipi yok diye BIGI tahsisi veya hata gerekmez. Eşitliği ve sıralamayı kayıpsız hesaplayan ortak karşılaştırma işlemi seçilir.

```basic
DIM s AS I64 = -100
DIM u AS U64 = 18446744073709551615
PRINT s < u                              ' TRUE
PRINT BIGI(s) + BIGI(u)                   ' 18446744073709551515
' PRINT s + u                            ' Açık tür/BIGI gerekli
DIM a AS I8 = 120
DIM b AS I8 = 20
PRINT a + b                              ' I32, 140
```

Literal kuralı: sabit ondalık tamsayı önce kesin okunur; değer karşı operandın türüne sığıyorsa literal o tipe bağlanabilir; sonra **normal aritmetik minimum genişliği** uygulanır. İki literal için en küçük varsayılan I32, daha büyük pozitif değer gerekiyorsa I64/U64, 64 bit üstü açık BIGI bağlamı/literal parser. `9223372036854775808` önce signed taşırılıp sonra U64 yapılmaz. TipN'nin dar genişlikli işlemleri ayrı N matrisini izler. Compile-time sabit sonuç runtime işlemiyle aynı tip, aynı taşma kipinde hesaplanır. BYREF ve overload literal maliyeti bu aritmetik yükseltmeden ayrı.

### D30-03 — Taşma: mevcut CHECK tek kullanıcı yüzeyi (A-07, A-08, A-15)

**K-I, 18.11 TIP planı:** `CHECK ... END CHECK` lexical, ilk taşmada 6105; blok yokken yeni kontrol komutu yok. Yeni `OPTION OVERFLOW`, `CHECKED`, `WRAP` global komutu ve `SATURATE` arithmetic kipi EKLENMEZ. Normal sabit integer işlemler ikiye tümleyen/modüler WRAP; CHECK içindeki aynı işlem **aynı TypeId'de** 6105 verir. U32 mod 2^32 K kararı korunur. `SemCkPromote` CHECK içinde farklı tip seçiyorsa düzeltilir. Eski davranış farkları yeni normal semantik sürüm notuyla belgelenir.

```basic
DIM a AS I32 = 2147483647
DIM b AS I32 = 1
PRINT a + b                              ' -2147483648
TRY
    CHECK
        PRINT a + b                       ' 6105
    END CHECK
CATCH e AS ERROR(6105)
    PRINT e.Code
END TRY
```

| İşlem | Normal | CHECK |
|---|---|---|
| +, -, *, unary -, ++, --, compound | ortak/hedef türde sarma | o türde 6105 |
| `MIN \ -1` | MIN | 6105 |
| `MIN MOD -1` | 0 | 0, bölme ara overflow'u yanlış tetiklenmez |
| Tamsayı `x \ 0`, `x MOD 0` | integer divide-by-zero hatası | aynı hata |
| Normal açık dönüşüm `T(x)` | 6106/6104 | integer→integer daraltma 6105 (mevcut K-I/P5); float→integer 6104/6106 |
| Compound assignment hedef aralığı | mevcut normal modüler target store | hedef aralığında 6105 |
| I/U-N | kendi sentinel politikası | değişmez |
| Float | IEEE | değişmez |
| BIGI | kaynak sınırı | değişmez |

Kaynak `semantic_check_block.fbs` açık integer daraltmayı 6105'e yönlendiriyor. Bu davranış eski P5 raporunda yer alıyor; **uyumluluk için mevcut CHECK içi açık integer daraltma 6105 kalır**. Bu istisna lexical CHECK sözleşmesine aittir; float→integer dönüştürmesi 6104/6106 kalır. Blok dışında `I8(128)` her zaman 6106 hedefi. Aritmetik CHECK seçimi aynı ifade içinde yeni sayısal aralığa yükselme yapmaz. Sıradan dönüşümler taşma anını gizlemez.

**Hata kodları**: gerçek tablo 6101 PARSE_EMPTY, 6102 PARSE_SYNTAX, 6103 PARSE_RANGE, 6104 CONV_NAN, 6105 INT_OVERFLOW, 6106 CONV_RANGE. 6107–6109 backend kodları olarak `src/backend/common/backend_error_codes.fbs` içinde zaten ayrılmıştır. **6110 INT_DIV_ZERO** yeni hedef rezervasyonu (incelenen src içinde 6110 kullanımına rastlanmadı); registry tek otoritedir. Yeni normal integer bölme hatası yakalanabilir ERROR olacak; legacy fatal yol değişikliği sürüm/uyum kabulüyle yapılır. Normal float 0'a bölme IEEE, TipN `\`/MOD kendi özel değeri. 6104 ismi değişmez (eski CATCH ve ERROR.Name); INF de kapsamda olduğu açıklanır.

**N08 ve U071:** Genel limit ve CHECK birbirine karıştırılmaz. `CHECK` overflow denetimi, `WITH GUARD` açık kaynak/iterasyon limiti. `CHECK` kapsamı çağırılan fonksiyonun lexical koduna taşınmaz; blok içinde yazılan işlemler kapsanır. Sabit katlama CHECK'te taşmayı teşhis eder veya aynı THROW semantiğine indirger; iki literal olmasının denetimi kaldırması yasaktır.

### D30-04 — ROUND ve klasik dönüşümler (A-06, A-18)

Klasik işlevler `INT/FIX/CINT/CLNG/CSNG/CDBL` korunur. I32 dönüşlü INT/FIX'yi aynı ad altında F64/I64'a değiştirmiyoruz. `CLNG` I32 (LONG tarihi adı). `CBYT`, `CSGN`, `ROUNDEVEN`, `CINT64` eklenmez. `ROUND` genel yuvarlama işlevi, giriş türünü korur.

```ebnf
round-call = "ROUND" "(" numeric-expression [ "," round-mode ] ")" ;
round-mode = "EVEN" | "AWAY" | "TRUNC" | "FLOOR" | "CEIL" ;
```

| İşlev | Sonuç türü | Kip |
|---|---|---|
| `INT(x)` | I32 | FLOOR |
| `FIX(x)` | I32 | TRUNC |
| `CINT(x)`, `CLNG(x)` | I32 | EVEN |
| `I8(x)…U64(x)` | Hedef T | TRUNC + aralık |
| `CSNG(x)`, `F32(x)` | F32 | IEEE nearest even |
| `CDBL(x)`, `F64(x)` | F64 | IEEE nearest even |
| `F80(x)`, `F128(x)` | Hedef F | Hedefe doğrudan doğru yuvarlama |
| `ROUND(x)` | x'in tipi | EVEN |
| `ROUND(x,kip)` | x'in tipi | Açık kip |

| x | EVEN | AWAY | TRUNC | FLOOR | CEIL |
|---:|---:|---:|---:|---:|---:|
| 2.1 | 2 | 2 | 2 | 2 | 3 |
| 2.5 | 2 | 3 | 2 | 2 | 3 |
| 2.9 | 3 | 3 | 2 | 2 | 3 |
| 3.5 | 4 | 4 | 3 | 3 | 4 |
| -2.1 | -2 | -2 | -2 | -3 | -2 |
| -2.5 | -2 | -3 | -2 | -3 | -2 |
| -2.9 | -3 | -3 | -2 | -3 | -2 |
| -3.5 | -4 | -4 | -3 | -4 | -3 |

`ROUND(F64(NAN))` NaN, ±INF kendisi, signed zero korunur; `ROUND(I32)`/BIGI/TipN sonlu veya özel değer zaten integral olduğu için aynı değer, aynı TypeId; argümanı bir kez değerlendir. `ROUND(BIGD/BIGF)` ilgili provider ile çalışır; BALL için tek sonuçlu yuvarlama değil kapsayıcı aralık gerekebileceğinden özel provider sözleşmesi olmadıkça reddedilir. Ondalık basamak yuvarlaması ayrı kütüphane. `AWAY` yalnız bağda sıfırdan uzak, her sayı için ceil değil. Kipler contextual; genel reserved sözcük değil.

**Dönüşüm:** önce kaynak özel değer sınıflaması, sonra seçilen yuvarlama, sonra tam integer hedef aralık, sonra encode. Kaynak F128'i F64'e geçirip denetleme yasak. Integer→integer daraltma da aralık kontrolü ister. Normal I/U için NaN/INF 6104; sonlu sınır dışı 6106. Float hedef normal IEEE taşma/underflow/inexact; geçerli precision yuvarlama hata değil. Normal tamsayı değerini N sentinel koduyla karıştırma. `CINT(2147483647.5)` 6106, `CINT(-2147483648.5)` MIN, `FIX(-2147483648.9)` MIN, `U8(-0.9)` 0, `U8(-1)` 6106. TipN dönüşüm hatası K-E kapsamı hariç. `F64(I64(9007199254740993))` → 9007199254740992. Bu örnekler kaynak kod testi değil matematiksel oracle.

### D30-05 — TipN: mevcut K-E'yi koru, işlemde erken doygunluğu kaldır (A-09)

Kullanıcı tarafından 18.11 K-E seçilmiş; kayıplı **normal tamsayı → N atama/açık dönüşüm** sonlu doygunluk verir ve derleme zamanı belirlenebiliyorsa `TIPN_SATURATE` uyarısı. Önceki asistanın bunu varsayılan 6106 veya doğrudan INF ile değiştirme önerisi kabul edilmez. Runtime kaynak doygunluğu mevcut K-E'ye uygun sonlu clamp; dinamik durumda uyarı politikası derleme raporunda potansiyel kayıp olarak, runtime'da her öğede metin basma yok (açık tanı/istatistik isteğe bağlı).

| N tipi | NaN kodu | +INF kodu | -INF kodu | Sonlu aralık |
|---|---|---|---|---|
| I8N | -128 | 127 | -127 | -126..126 |
| I16N | -32768 | 32767 | -32767 | -32766..32766 |
| I32N | -2147483648 | 2147483647 | -2147483647 | -2147483646..2147483646 |
| I64N | MIN | MAX | MIN+1 | MIN+2..MAX-1 |
| U8N | 255 | 254 | yok | 0..253 |
| U16N | 65535 | 65534 | yok | 0..65533 |
| U32N | MAX | MAX-1 | yok | 0..MAX-2 |
| U64N | MAX | MAX-1 | yok | 0..MAX-2 |

| Durum | Sonuç |
|---|---|
| `I8N(I8(127))` tek başına | 126, K-E clamp |
| `I8(127)+I8N(-1)` | 126, önce kesin işlem, **operand clamp yok** |
| `I8(127)+I8N(0)` | +INF, sonuç 127 N sonlu aralığı dışında |
| `I8N(126)+I8N(1)` | +INF |
| U8N(0)-U8N(1) | NAN |
| NAN aritmetiği | NAN |
| INF+(-INF), INF-INF, INF*0, 0\0, INF\INF | NAN |
| Sonlu nonzero \0 | uygun işarette INF (işaretsiz negatif mümkün değil) |
| x MOD 0 veya INF MOD sonlu | NAN |
| Sonlu \ INF | 0 |
| Sonlu MOD INF | sonlu değer (matematiksel limit); negatif INF için de aynı |
| NaN kıyası | `=` false, `<>` true, sıralı kıyas false |
| N→normal T | açık; özel değer 6104; sonlu aralık 6106 |
| F→N | özel değer korunur (U-N negatif INF → NAN); finite TRUNC ardından N sonlu sınır, taşma özel değer |
| N→F | özel değer korunur; precision kaybı normal hedefe göre |
| N→N | özel değer sınıfı korunur; hedefte yoksa NAN; sonlu daraltma sonucu aralık dışı INF/NAN |

**TipN ortak tipi:** İki N aynı genişlik aynı N; farklı genişlik aynı işaret geniş N. Karışık signed/unsigned en küçük bütün sonlu operand aralığını karşılayan signed N; normal T operandı tam aralığıyla katılır, özel kod gibi ele alınmaz. N operandı bulunduğu için sonuç türü N olur (karşılaştırma BOOLEAN). I64N/U64N gibi ortak N yoksa aritmetik açık hata; sonlu olduğu denetlenip BIGI'ye açık aktarılabilir. `N + F` normal F genişliğine doğru yükselir; F32/F64 en az kayıpsız ortak precision mümkün değilse genel float dönüşüm sözleşmesi, F80/F128 varsa en geniş F korunur. `/` gerçek bölme için F ailesi, `\` integer N bölmesi; `**` için normal exponent sözleşmesi; `^`/XOR ve diğer bit/mantık işleçleri N üzerinde **reddedilir**. Kaynak `SemTnRewriteBinary` içindeki `op="^"` TOF64 dalı eski POW kalıntısıdır, kaldırılmalı. 64 bit ara hesabı gerçekleştirmek için public I128 gerekmez: sınır ön-denetimi, iki 64-bit limb veya derleme zamanı BIGI kullan; normal N işlemi başına otomatik heap gerekmez.

**Nihai N kapsama:** FOR sayacı ve indeks için özel değerlerin normal integer'a açık dönüşümü istenir; SELECT CASE özel değer kontrolü önce `ISNAN/ISINF` ile yapılır, ordinary CASE eşitliği normal NaN kuralını izler; N metot parametresi/RETURN, TYPE, ARRAY, LIST destek hedefidir. FFI normal C integer ABI'ye yalnız uygun sonlu değer; BYREF veya dış yazma raw sorumluluk ve açık staging. `N` default 0. FFI sentinel normal MAX gibi geçirilemez. TipN ve IEEE NaN `OPTION NONE` değildir.

### D30-06 — NONE, ISANY, ISTYPE, VAL, STR

**K-B/K-C/K-D ve 22.11 P6:** Yokluk public adı `NONE`. `NULL`, `NOTHING`, `NIL`, `BOOL`, `VALINT`, `SQRT`, tipsiz `VAL(s)`, alt çizgili collection kurucuları public yüzeyden kaldırılmış kalır. İç `_UXB_...`, C/DLL sembolleri ve önişlemci ayrı. `NONE` pointer/OBJECT/yokluk bağlamında; normal STRING boş metin ve NONE ayrı; `OPTION OF STRING` yokluğu taşır. `ANY` runtime dinamik değer, `ISANY` onun tip testi değildir.

| Yüzey | Kesin görev |
|---|---|
| `ISNONE(x)` | NONE / OPTION None mi (typed option aşamasında), pointer yokluk ayrı uygun bağlam |
| `ISANY(x)` | ne NONE ne NAN; INF var olan değer sayılır; FALSE ve 0 var; boş STRING var |
| `ISTYPE(x,T)` / `IS.T(x)` | statik tip ya da nesne için INSTANCEOF; ANY dinamik içerik için runtime TypeId |
| `ISNAN/ISINF/ISFINITE` | sayısal sınıflama |
| `BOOLEAN(x)` | mevcut numeric/boolean ve kaynak K-C kurallarına göre; metin→sayı yok |

Değer sorgusu `ISANY(f())` argümanı bir kez çalıştırmalı, statik sonuç TRUE olsa bile `f()` yan etkileri kaybolmaz. `ISTYPE` statik tür sorgusu: doğrudan statik TypeId bilindiğinde kaynak ifadeyi çalıştırmayan **unevaluated** type operator olarak belgelenir (mevcut `semantic_naming.fbs` davranışı); dinamik ANY/CLASS incelemesi değeri bir kez gerektirir. Statik sorgunun etkisiz olduğunu IDE açık göstermeli. `ISNONFINITE` yeni builtin şart değil, `NOT ISFINITE(x)` yeterli.

```basic
DIM r AS I32 = VALI32("42")
DIM z AS I32
DIM e AS I32
IF VALI32("12abc", z, e, LAX) THEN PRINT z
PRINT VAL(OF I32, "42")
PRINT I32.Parse("42")
```

Tipli üç yüzey aynı parser family: `VALI8...VALU64`, `VALF32/VALF64`, `VALI8N...VALU64N`, `VAL(OF T,s[,out[,err]][,LAX])`, `T.Parse(...)`. Son ikisi canonical tipli form K-B kapsamında korunur; 22.11 kaldırma raporunda `VAL(OF T)` yazsa da 30.11 parser kabul ediyor; belgeleri güncelle. Tipsiz VAL geri gelmez. F80/F128 ve BIGI için aynı generic parse provider eklenir; sabit 18 kind tablosunu bağımsız ikinci parser yapmadan genişlet. Metinsel tamsayı kesir/üstel alamaz; `VALI32("1e3")` 6102; BASE radix tam bit deseni; `VALI8("&HFF")=-1`; N sentinel bit deseni metin sayı olarak yanlışlıkla NaN üretmemeli (`VALI8N("&H80")` 6103; özel değer ancak NAN metni ile). `LAX` açık önek, strict tüm metin, uç boşluk serbest. Boolean out yalnız başarıda yazılır, errorCode her durumda yazılır, hedefle alias/çakışma (out ve errorCode aynı değişken) statik görüldüğünde ret, dinamik alias aynı hedefte sözleşme gereği geçersiz. Metin → sayı için `CINT("12")` yasak. F32 doğrudan doğru yuvarlama; çift yuvarlama yok.

**Float NAN/INF metni:** P2 raporundaki `VALF64("inf")` 6102 korunmuş davranış olsa da STR ile IEEE özel değer round-trip eksik kalıyor. D30 seçimi: typed float parser da `NAN`, `INF`, `+INF`, `-INF` özel metinlerini case-insensitive kabul etsin; sıradan ondalık aralık dışı literal 6103 kalır (özel değer açık yazılmalı). Bu P2 kabulünde belgelenmiş semantik genişletmedir; normal F'nin özel değer taşımasıyla uyumludur, F*N icat etmiyoruz. STR sonlu float round-trip hassasiyeti, canonical NAN/INF yazımı, signed zero (-0) korunması; NaN payload metinle korunmaz. Normal TipN aralık dışı sayı metni 6103, `-INF` işaretsiz N 6103. 6101 boş, 6102 syntax, 6103 parse aralık.

### D30-07 — DIM sınırları, normal FOR ve çağrı limiti (S-740, S-295, S-118/296)

**S-740 karar:** Kullanılan BASIC kaynaklarını kırmamak için sonlu float array bound `TRUNC` ile ilgili **indeks türüne** çevrilir. `DIM a(3.7)` üst sınır 3, alt varsayılan 0 → 4 öğe. `DIM a(n/2)` kesme. NaN/INF 6104, aralık 6106, negatif boyut değil alt/üst sınır ilişkisi değerlendirilir. Açık `lo TO hi`, `hi < lo` için eski boş/dinamik ayrım korunur; geçersiz rank veya taşan boyut byte çarpımı allocation öncesi hata. İndeks türü mevcut ARRAY descriptor ABI'ye göre kanonik signed I64 hedefidir; AST'nin 32-bit index kapasitesi açık hedef ret, sessiz daraltma olmaz. ARRAY erişim indeksi için genel float örtük dönüştürme açılmaz; tamsayı beklenir. `REDIM` aynı sınır kuralını izler; hata eski owner/bounds'i bozmaz.

**S-295 karar:** `FOR i = bas TO bitis STEP adim` üç giriş ifadesi soldan sağa bir kez; bitiş/adım döngü içinde yeniden okunmaz. Giriş adımı 0 açık tanı. Adım işareti yönü belirler. Sayacın son artımı tip aralığını taşıracaksa, daha fazla geçerli yineleme yoksa döngü normal biter; wrap nedeniyle sonsuz döngü yok. Sıradan aritmetik CHECK uygulanması ayrı. Özyineleme kullanıcı K: en fazla 255 **etkin iç içe kullanıcı rutin aktivasyonu**; recursive/mutual/lambda çağrılarını say. Motorun iç helper/FFI trampoline'u bu sayıyı şişirmez. Fiziksel stack kaynağı yetmiyorsa daha erken ayrı resource hatası; 255 garanti için frame/heap/stack yeniden düzenlemesi gerekebilir. Normal 40000 tur sınırı yok. 1000 mevcut implementation tavanı K ile eşit değil.

## 4. Operatör sözleşmesi — U020/U021 ve önceki K-03

### D30-08 — `^` ve `XOR`, tekli eksi ve precedence

`^` XOR, `**` kuvvet. Eski resmi `UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt` XOR'u 70'e, exponenti 140, prefix'i 130'a koyuyor; güncel parserda `^=70`, `XOR=45`, prefix=145. Önceki tasarım tartışmasında aynı anlamdaki sembol ve kelime XOR'un aynı önceliğe bağlanması istendi. **Bu turdaki seçim:** eski resmi operator tablosundaki 70 seviyesini ikisi için kullan; Logic16 XNOR/EQV/IFF ailesi de XOR'un aynı seviyesine bağlanır. `&` ve `|` bit, AND/OR kelime Logic16 ayrı seviyede; boolean ve integer imza ayrımı korunur. Legacy parser davranışı değişecek; eski AST ve precedence registry birlikte güncellenir. `-2**2` matematiksel -4, `(-2)**2` 4, `2**-2` 0.25, `2**3**2` 512. Eski source yorumunda `(-2)**2` şeklinde 4 yazıyordu; bu bilinçli düzeltme kaydıdır.

| Öncelik | Aile | Yön |
|---:|---|---|
| 150 | üye, call, index, postfix ++/-- | sol |
| 140 | `**` | sağ |
| 130 | unary +/-, ++/--, @, !, ~, NOT | sağ |
| 120 | *, /, \\, %, MOD | sol |
| 110 | +, - | sol |
| 100 | <<, >>, SHL, SHR, ROL, ROR | sol |
| 90 | =, ==, <>, !=, <, <=, >, >= | sol; zincir otomatik matematiksel AND sayılmaz |
| 80 | & | sol |
| 70 | ^, XOR, XNOR ve kayıtlı eş adlar | sol |
| 60 | \| | sol |
| 50 | AND, ANDALSO, NAND, NIMP, NCIMP, && | sol |
| 40 | OR, ORELSE, NOR, IMP, CIMP, IDA, IDB, NOTA, NOTB, \|\| | sol |
| 30 | \|> | sol |
| 20 | ?: | sağ |
| 10 | statement assignment ve compound assignment | sağ / lvalue bir kez |

`=` statement başında atanabilir lvalue varsa atama, expression içinde EQ. `==` daima EQ; `<>`/`!=` NE. `^=` XOR assignment, `**=` power assignment. `=+`/`=-` önceki semantic CHECK kodunda compound ADD/SUB gibi kullanılıyor; eski belgede unary atama da denmiş. Seçim: mevcut kanonik `+=/-=` ile aynı compound alias davranışı; yeni örnekte tercih edilmez. Kısa devre yalnız sözleşmesindeki kısa devre operatörleri ve koşullu dallar; tüm bitwise eager. Bir operand veya lvalue adresi iki kez hesaplanmaz. `**` integer exponent ≥0 için ortak integer sonuç tipinde overflow kuralı; negatif integer exponent için gerçek F64 (daha geniş F operand varsa o F); `0**0=1` normal hesap sözleşmesi; `0**negative` float özel değer, negatif tabanın noninteger üstü normal float domain NaN. BIGI exponent exact provider nonnegative, negatif exponent açık başka tip ister. `^` N float yoluna düşemez.

## 5. Iterator — A-13, N06, S-135, U063–U065

### D30-09 — K-01 kesinleşmiş üç kip, kaynak düzeltmesi

```ebnf
each-for = "FOR" "EACH" ["STATIC"] identifier ["," identifier]
           "IN" source [newline] block "NEXT" ;
each-do  = "DO" "EACH" identifier ["," identifier]
           "IN" source [newline] block "LOOP" ;
source   = iterable-expression | scalar-expression {"," scalar-expression} ;
```

| Kip | Üyelik / sıra / öğe | Fiziksel veri | Sorumluluk |
|---|---|---|---|
| `FOR EACH x IN a` | başta sığ değer snapshot | bağımsız tipli veri kopyası | sistem |
| `FOR EACH STATIC x IN a` | kaynak değişmezlik garantisi | mevcut depolama, snapshot öğe kopyası yok | programcı |
| `DO EACH x IN a` | güncel değer ve ilan edilen canlı mutasyon | kopya yok; cursor | sağlayıcı |

**K:** Ham PTR/typed PTR/FFI yazıları programcının sorumluluğu; zorunlu izleme, COW/delta, derin copy yok. STATIC doğrudan yazma/REDIM/bilinen mutator ve bağlama değişkeninin kaynak değişkeniyle aynı olması statik görüldüğünde tanı (mevcut `semantic_step3_gate.fbs:1700–1780`); dolaylı yazma/alias/ham erişim için ek EFFECTS veya guard zorunlu değil. Güvenli container/REF standart denetimleri devam eder. `FOR EACH STATIC` yalnız gerçekten kararlı mevcut depolama sunan sağlayıcıda; ilk kaynak uygulaması tek statik ARRAY veya LIST/DICT/SET identifier, sonraki genişletmeler capability'ye göre. Skaler ifade listesinde STATIC anlamsız: reddet, `FOR EACH` veya `DO EACH` yaz. STRING için stable buffer sağlayıcısı gelirse aç; mevcut kod STATIC STRING'i reddediyor, bu açık ret tasarımın eksik uygulanması değil destek sınırı. Snapshot n*stride + managed retain; n*legacy untyped LIST boxing zorunlu olmamalı. ARRAY native contiguous, F80 stride16, TipN mantıksal TypeId, U64/F128/managed TYPE bitlerini kaybetmeyen typed snapshot owner.

**Bağlama kesin:** tek değişken element; ARRAY ikinci değişken gerçek indis (1D), LIST/STRING/SET ikinci değişken 0 tabanlı ordinal, DICT ilk key ikinci value. STRING `FOR EACH` kod noktası olarak dolaşır, ordinal 0 tabanlı; eski CPLEN/MID byte index 1 tabanlı ayrı. Dizi rank>1 için `FOR EACH x IN a` row-major, son boyut en hızlı; ikinci değişken 0 tabanlı linear ordinal (alt sınırları dönüştürmek için ARRAY descriptor; 1D gerçek indis korunur). Çok boyutlu gerçek koordinat tuple'ı ancak typed provider `ZIP`/index adapter ile; üçüncü/dördüncü variable grammar eklenmez. Kaynak `arrayDims <>1` ve dynamic MIR ret verdiğinden imalat işi. `ARRAY` rank hedef ≤255; boyut çarpımı/stride overflow önce denetlenir. Scalar liste kaynak sayısı için 3 sınırı yok, tip ortak; kaynak ifadeler FOR'da girişte, DO'da sırada soldan sağa birer kez.

**DO EACH canlı yapısal mutasyon – ilk üretim sürümü:** Mevcut indexli legacy LIST/DICT/SET kaynakları başlangıç count'ı tutuyor ve silme/eklemelerde semantik açık değil. Aşırı karmaşık kimlik/versiyon defteri yerine güvenli iki aşama:

| İşlem | FOR EACH | STATIC | DO EACH (nihai varsayılan) |
|---|---|---|---|
| Eleman değerini değiştirme | eski değer | garanti ihlali | sonraki okunmamış öğenin yeni değeri |
| Liste sonuna append / yeni DICT key / SET member | görünmez | ihlal | sona ekleme destek capability varsa yeni öğe görülür; aksi halde açık invalidation |
| Silme / CLEAR | snapshot etkilenmez | ihlal | stabil cursor capability yoksa `UXB_ITER_INVALIDATED`; stabil cursor varsa silinen görülmez, sıradaki atlanmaz; CLEAR biter |
| Sort / arbitrary insertion / rehash | eski sıra | ihlal | semantic reorder capability yoksa açık invalidation; yalnız fiziksel rehash mantıksal sıra değişmiyorsa iterator devam |
| REDIM | snapshot bağımsız | ihlal | ilk sürüm invalidation; gerçek dynamic owner cursor sağlayıcısı gelirse yeni bounds sözleşmesi |
| Kaynağın değişkenini başka owner'a atama | ilk snapshot | ihlal | başlangıçta seçilen kaynak owner üzerinde ilerle; yeni nesneye sessiz geçme yok |

Bu model `DO EACH` değerleri canlı okur ve desteklenen yapısal mutasyonu izler; her provider her mutasyonu desteklemek zorunda değil. İlk geçişte yalnız değer değişikliği + fail-closed yapısal invalidation, sonrasında append/silme cursor capability. `FOR EACH STATIC` için ek heap/snapshot yok. Aynı `DO EACH` kodu bir motorda yanlış öğe atlayıp ötekinde doğru dönemez. `srcLen` sabit tutulması, canlı append destekli providerda eksik. Iterator owner tutulmalı; Close normal, BREAK/EXIT/RETURN, THROW, CANCEL'da bir kez; başlatma ortasında hata önce edinilenleri ters bırakır. `MIRLowerArrayEachLoop` içindeki snapshotHandle için yerel explicit close/drop görünmüyor; dış genel owner/drop yoluna bağlandığı kanıtlanmadan sızıntı kapalı sayılmaz. **Test:** 10 milyon F64 öğede STATIC ek öğe tahsisi 0; FOR fiziksel sığ snapshot 80 MB payload + overhead; hiçbir derin nesne clone yok.

### D30-10 — Genel iterator ve çok kaynaklı kullanım

Mevcut `ITER_CREATE/NEXT/CLOSE` iç isimlerini koru; ikinci engine yok. `Next` item/end/error, `Current` yalnız başarılı Next sonrası, `Close` idempotent owner release. Generic `IIterator OF T` (eski non-generic IIterator uyumlu), `MAGIC ITER` sağlayıcı protokolüne kayıtlıysa destek; yalnız metot adı bulunması yetmez. `FOR EACH` snapshot capability, STATIC stable storage capability, DO live capability. Provider yoksa tek elemanlık scalar fallback **yasak**. `FOR EACH x IN a,b` iki iterable için ret; `CHAIN(a,b,...)` ve `ZIP(a,b,...)` kütüphane/providera ait, yeni keyword değil. ZIP varsayılan kısa kaynakta bitir, `ZIP(..., STRICT)` uzunluk farkında açık hata; kısıtlı provider kaynaklarda fazla öğe tüketim/sorgu yan etkisini belgelemeli. `CHAIN` sıralı; kaynaklar gerektiğinde açılır ve açılmış olanlar ters sırada Close; FOR tam materialize; DO lazy. Tuple/heterojen bağlama ortak TypeRef ve `MATCH` ile, ilk grammar iki binding sınırı saklı. Sonsuz STREAM FOR snapshot olmaz, açık sonlu `Take(n).ToList()` gibi işlem gerekir. Generic feature kabulü P6, iç ABI P2.

---

## 6. Metin, veri yapıları ve literal kuralları

### D30-11 — LEN ve Unicode (A-04, U022–023)

Eski `LEN(s)` UTF-8 byte uzunluğudur; bunu değiştirmek binary tampon, MID ve FFI kodlarını kırar. Kullanıcı tarafından dile getirilen ASCII varsayılanı kabul edilmez: ASCII olmayan girdinin normal LEN ile işlenememesi gereksiz. Seçiciler bağlamsal; global reserved kelime yapılmaz.

| Yazım | Sonuç | `çağ😀` |
|---|---|---:|
| `LEN(s)` / `LEN(UTF8,s)` | UTF-8 kod birimi/bayt | 9 |
| `LEN(UTF16,s)` | UTF-16 kod birimi | 5 |
| `LEN(UTF32,s)` / `LEN(CODEPOINT,s)` | Unicode scalar sayısı | 4 |
| `LEN(GRAPHEME,s)` | Unicode extended grapheme cluster | 4 |
| `LEN(ASCII,s)` | yalnız ASCII temsil edilebilirse byte sayısı | hata |
| `CPLEN(s,i)` | i konumundaki UTF-8 kod noktasının bayt sayısı | konuma bağlı |

`LEN` eski dönüş tipini korur; sığmazsa açık aralık hatası. BOM/NUL terminator uzunluğa katılmaz; metindeki U+0000 ise sayılır. Byte uzunluğu geçersiz UTF-8 dahil ham byte sayısını verebilir; Unicode seçicileri ve kod noktası iteratoru geçersiz dizide açık `UXB_INVALID_UTF8` tanısı verir; değiştirme karakterine dönüştürme ancak açık decoder politikası. Grapheme sağlayıcısında Unicode veri sürümü manifestte sabitlenir ve bütün motorlar aynı fixture'ı kullanır. `LEN(BYTES,UTF16,s)` gereksiz yeni overload: `2 * LEN(UTF16,s)` yeterli, byte hesabı gerektiğinde geniş tamsayı kullanılır. MID/LEFT/RIGHT eski indeks sözleşmesi değişmez; kod noktası/grapheme temelli algoritmalar kütüphane işi. `STRING` metin değer semantiği; geçici UTF16 FFI tamponunun ömrü çağrı boyunca korunur. Kullanıcı tanımlı embedded NUL C terminator değildir. Eski `CPLEN` kaldırılmaz. **İ:** mevcut registry/parser overload ve Unicode runtime sağlayıcısına eklenir; GRAPHEME sahte codepoint fallback yapmaz.

### D30-12 — Tipli koleksiyon, literal, DATA (A-05, U011–017)

`LIST OF T`, `DICT OF K,V`, `SET OF T`, `OPTION OF T`, `RESULT OF T,E`, `TASK OF T`, `STREAM OF T`, `TABLE OF T` aynı TypeRef parametre modelini kullanır. Mevcut untyped LIST/DICT/SET API korunur; bunları sessizce yeni generic wrapper'a dönüştürme. 22.11 P6'da public `LIST_NEW` gibi alt çizgili yapıcılar kaldırılmış; internal MIR/runtime sembolü kalabilir. Eski public `LISTADD` vb. mevcut adlar korunur. Tipli LIST için `.Add`, `.Get`, `.Set`, `.Remove`, `.Clear`, `.Count` öneri olarak tek metot adapterına bağlanır; aynı işi yapan ikinci storage sistemi yoktur. Tam tip imzaları:

```basic
DIM sayilar AS LIST OF I32 = [10,20,30]
DIM d AS DICT OF STRING,F64 = {"pH":7.1,"temp":22.5}
DIM s AS SET OF I32 = {1,2,2,3}
DIM karma AS LIST OF ANY = [I32(1),"abc",F64(2.5)]
```

| Yapı | Öğe ve kapasite | Atama ve erişim |
|---|---|---|
| ARRAY | rank 1–255, descriptor bounds, toplam byte checked | value storage; whole array copy yalnız mevcut atama sözleşmesi; REDIM geçici başarılı olduktan sonra commit |
| LIST OF T | 0 taban, runtime count/size checked | yönetilen handle ataması aynı owner; eleman T normal copy; açık clone bağımsız |
| DICT OF K,V | eski DICT STRING key; generic key immutable eşdeğerlik sözleşmesi | insertion order; yeni key sona; existing key update sırayı değiştirmez |
| SET OF T | benzersiz key; insertion order hedefi | eşdeğer mevcut elemanı tekrar ekleme no-op |
| ANY | TypeId + payload / owner | 16-byte evrensel layout vaadi yok |
| OBJECT | nesne kimliği/referansı | skaler ve metin için ANY kullanılır |

`LIST OF C` C ve uyumlu alt nesneler tutar; mutable container generic parametresi invariant: `LIST OF D` doğrudan `LIST OF C` değildir. Generic DICT/SET key, hash ve eşdeğerlik ile bağımsız key copy/immutability garantisini sağlamalı; managed mutable CLASS key varsayılan kimlik bazlı veya açık immutable key provider; sonradan alan değişimi hash tablosunu bozamaz. Float NaN anahtarları için D30-16 kanonik key equality; normal IEEE `=` değişmez. Kolon schema ve count kapasitesi TypeRef registry; max count fiziksel bellekten büyük söz vermez.

**K-LIT S-550/551:** hedef türü biliniyorsa (), [], {} aynı hedef koleksiyonu kurabilir. İç ayraç kendi türünü belirler: [] LIST, {k:v} DICT, {a,b} SET, {} boş DICT; açık beklenen SET ise boş SET. (5) grouping, (5,) seri. Tuple altyapısı yoksa iç tuple açık ret. Duplicate literal DICT key statikse compile error, dinamikse `UXB_LITERAL_DUPLICATE_KEY`; SET tekrar birleşir. DICTSET mevcut key'i günceller; literal ile karıştırma. Çok boyutlu initializer shape uyuşmazlığı ret; tek skalerle bütün dizi doldurulmaz. Öğeler soldan sağa tek evaluation, geçici owner başarısızlıkta drop, hedef eski değeri korur. Pointer/bit literal kuralları N, float ve normal integer anlamlarını karıştırmaz.

**K DATA:** Modül başına tek kaynak sıralı sabit akış; `DATA` module scope, CONST-only; `READ` hedef başına bir öğe; `RESTORE` başa, `RESTORE etiket` ilk sonraki öğeye, sonraki etiket akışı kesmez. Hedefler soldan sağa, başarısız öğe cursor'u ilerletmez, önceki başarılı READ'ler kalır. Float→integer ve string→number otomatik ret. Görevde READ/RESTORE ilk sürüm açık ret (eski K). Etiket/READ contextual; names korunur. Örnek:

```basic
baslangic:
DATA 10,20,30
DIM x AS I32
RESTORE baslangic
READ x
```

**İ:** S-550/551 geçmiş testlerini yeniden çalıştır; typed storage mevcut library runtime'a bağlanır. Yeni generic işi P6, non-generic koleksiyon yaşamı P1/P3. Önce sahiplik; parserda OF kabulü tek başına destek değildir.

## 7. TYPE, STRUCT, UNION, ABI ve türetme

### D30-13 — Yerleşim, kopya ve initializer (A-12, U012–014)

Mevcut parser `parser_stmt_decl_core.fbs:1082–1169` ABI UX/C, PACK/ALIGN seçeneklerini tanıyor. TYPE yönetilen UX kayıt; STRUCT dış C uyumlu düz değer; UNION overlay. Birbirlerinin aliası değildir. TYPE sınıf gövdesi gömmez fakat CLASS/OBJECT referansı dahil yönetilen değerler taşıyabilir. TYPE alan ataması TypeRef Copy/Retain/Drop ile, bitcopy yalnız descriptor uygun diyorsa. TYPE recursive fiziksel self-field ret; referans aracılığıyla recursion geçerli. ENUM nominal; taban I/U width, değer aralığı denetlenir, iki nominal enum sırf aynı width diye aynı tip olmaz. K S-742 sabit alan başlangıcı korunur; dynamic expression/init çağrısı yok. UNION field defaults ret. İlk aşamada S-742 dizi alanı/REDIM PRESERVE kısıtları uygulanmış destek sınırı; açılması için önce default init + partial cleanup testi, sonra kaldırılır.

```basic
TYPE Olcum
    ph AS F64 = 7.0
    isim AS STRING
END TYPE
STRUCT Baslik ABI C PACK 8 ALIGN 8
    boyut AS U32
    bayrak AS U32
    veri AS PTR
END STRUCT
UNION Ham ABI C
    w AS U32
    f AS F32
END UNION
```

| Nitelik | Hüküm |
|---|---|
| ABI UX | TYPE: descriptor + yönetilen alan; dış C struct diye aktarılmaz |
| ABI C | STRUCT/UNION: hedef ABI'nin C POD alanları; C++ için yalnız standard-layout/trivially-copyable C-compatible veri; vtable/class ABI garantisi yok |
| PACK n | Alan etkin hizalamasına üst sınır; 1,2,4,8,16,32,64 |
| ALIGN n | Toplam kayıt hizalamasına açık alt sınır; doğal hizalamayı zayıflatmaz, final stride bu değere yuvarlanır |
| SIZEOF | payload boyutu; kayıt toplam layout boyutu; F80 SIZEOF=10, dizi stride=16 |
| OFFSETOF | Field storage byte offset; bitfield için doğrudan pointer yasak |
| UNION | bütün alan offset 0; max storage size, toplam alignment'a yuvarlanır; yönetilen alan ret |

`STRUCT Baslik` x64 örneğinde 0,4,8; toplam16. PACK/ALIGN kuralı yerel C compiler örnekleriyle doğrulanır; F80/F128, BOOL, function pointer, pointer width ve ABI10 return sınıflandırması platforma özeldir. TYPE sahibi/managed handle içeriyorsa dış yapı olarak geçmez. ABI C alanı için N tamsayı semantiğini ham C int sanmak yasak, normal alan tipi + açık dönüşüm kullanılır. UNION bit reinterpretation ham bellek kapsamındadır; sıradan kaynak erişimi sınır güvenli, sonuç bit deseninin yorumu programcıya ait.

### D30-14 — Endian ve bit alanları: kontrollü binary codec

**Karar:** Native ABI C üzerine ENDIAN dayatılmaz. İhtiyaç için ayrı `ABI BINARY` seçeneği hedef grammar olarak kabul edilir; yalnız sabit genişlikli bit depolama, yönetilen alan/PTR/native F80/uzunluğu belirsiz alan ret. `ABI BINARY` default `PACK 1 ALIGN 1 ENDIAN LITTLE BITORDER LSB0`; explicit n 1..64, üst seviye storage stride belirtir. İlk implementasyon yalnız I/U8..64, F32/F64, nested BINARY STRUCT, sabit boyut byte dizisi. F128 ancak canonical binary128 codec varsa; TipN, native F80, managed types otomatik wire'a düşmez. Field erişimi endian-aware load/store; VARPTR(field) raw bytes, typed PTR dereference codec yerine geçmez. Binary struct C çağrı imzasına doğrudan aktarılmaz; byte buffer olarak açık aktarılır. Bitfield grubu aynı unsigned storage tipi ve bitorder; consecutive bit widths aynı storage unit'e sığdığı sürece paylaşır; sığmazsa yeni unit. Width 1..bitwidth; signed bitfield ilk aşamada yok, birim taşırılmaz. Bitfield yazımında aralık hatası, komşu bitler korunur; endian önce byte decoding, bitorder sonra logical word içinde bit sırası.

```basic
STRUCT Paket ABI BINARY PACK 1 ENDIAN BIG BITORDER LSB0
    tur AS U8
    uzunluk AS U16
    kimlik AS U32
    aktif AS U8 BITS 1
    bayrak AS U8 BITS 7
END STRUCT
```

Örnek `uzunluk=&H1234` byte `[12,34]`; kimlik `&H12345678` `[12,34,56,78]`; son byte aktif1 bayrak2 ise `05`. `LSB0` ilk alan low bit; MSB0 ilk alan high bit. C native bitfield otomatik uyumluluk vaadi yok; dış header/layout testine bağlanır. ABI BINARY yeni grammar; **P3.6 ayrı alt teslim**, mevcut STRUCT default değişmez. Kütüphane codec aynı işlemleri sağlayabilir; yeni core bit ops çoğaltılmaz.

### D30-15 — Elmas, üye seçimi, THIS/ME/SUPER/BASE (A-01/02, N15, S-555)

**K:** S-555 `docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md` §B: ortak taban G tek fiziksel alt nesne, tek constructor/destructor. BSS N15 ayrı kopya önerisi bu K'yi değiştirmez. Ayrı G kopyası, SHARED BASE yeni keyword veya implicit duplicated storage bu tasarımda yoktur. Ayrı state gerekiyorsa açık composition (TYPE/CLASS alanları). Parser şu an `CLASS_BASE_REF` bir tane kuruyor; mevcut tekli mirası koruyarak ordered parent list'e genişletilir.

```basic
CLASS D EXTENDS A, B
    PREFER A.Hesapla
    RENAME B.Hesapla AS HesaplaB
    EXCLUDE B.Yazdir
END CLASS
' D EXTENDS A,B; A ve B EXTENDS G
' Sınıf içinden doğrudan base implementasyonu:
SUPER[A.G].Hesapla()
' Nesne üzerinden nitelikli taban görünümü:
BASE(d,A.G).deger = 10
BASE(d,B.G).deger = 20
PRINT BASE(d,A.G).deger   ' 20 (aynı G)
```

Kurallar: parent graph acyclic; aynı doğrudan parent iki kez ret. Yol type-id dizisidir, normal field chain değildir; `A.G` doğru inheritance path olmalı. PREFER yalnız çakışan görünür ada/overload grubuna varsayılan yol seçer; RENAME görünür ikinci isim (eski görünür adı o yol için kaldırır); EXCLUDE türemiş public lookup'tan çıkarır, fiziksel base state veya constructor silinmez. Private taban üyeleri erişilemez; PROTECTED yalnız ilgili subclass bağlamı; RENAME/PREFER erişim seviyesini yükseltemez. `SUPER[A.G].M` lexical direct call, `BASE(d,A.G).M` normal virtual dispatch kuralı; `THIS` direct, `ME` virtual eski K. Override dominance: aynı kök slotu aynı implementation'a ulaşıyorsa tek; tek daha türemiş override varsa o; iki bağımsız override varsa D explicit override veya aynı slot için PREFER ile final implementation seçmeli, aksi halde ambiguity diagnostic. PREFER unrelated slotları birleştirmez. `FINAL`, `ABSTRACT`, `SEALED`, interface obligation eski sözleşmeleri korunur.

Construction: ordered DFS postorder unique class-id, G bir kez, sonra A/B ve son D. Ortak G ctor seçimini en türemiş D sağlar (`SUPER[A.G](args)` hedef syntax; eski `SUPER.CONSTRUCTOR` tekli miras için saklı), yoksa default ctor; A/B kaynaklı ortak G argümanı aynı olmak zorunda sayılmaz: iki bağımsız istekte D explicit çözüm ister, birincisini rastgele alma yok. Base tamamlanınca ilgili sınıf field defaults, sonra ctor body. Kısmi hata yalnız başarıyla kurulan base/alanları ters sırada temizler; dtor reverse construction, G tam bir kez. BASE görünümü owner ve offset/thunk taşımalı; `DELETE` root ownership üzerinden, alt görünüm raw free olamaz. TypeId, layout/vtable, multiple interface projection ve target ABI ölçülür; JS/WASM nesne modeli native offset'i sahte üretmez. `SUPER[A]` / `SUPER[A.G]`, `BASE(d,A.G)` tek yeni yüzey; `BASEVIEW` ikinci alias yok. **Uygulama yapılmadı.**

### D30-16 — DERIVE ve UXClazz (U029–035)

`DERIVE EQ,HASH,CLONE,TOSTRING,JSON` TYPE/CLASS deklarasyonunda contextual list; gerçek typed AST/MIR davranış gövdesi üretir. META direktifi ile aynı isimde ise `%%` kanalı farklı registry; global keyword büyümez. `USES` trait/mixin, `VALUE/DATA/ENTITY/ACTOR/COMPONENT/NATIVE` profilleri eski hedef; yeni ayrı object runtime yaratmaz. `ADAPT/INJECT` mevcut OOP/DI provider üstünde, explicit lifecycle. S-742'deki sabit defaults korunur.

| Türetme | Seçilen davranış |
|---|---|
| EQ | VALUE/DATA alan bazlı normal `=`; ENTITY/ACTOR/COMPONENT/NATIVE kimlik bazlı default; özel field comparator gerekebilir |
| HASH | Normal EQ ile uyumlu; hash-key equivalence ayrı internal provider; `+0.0` ve `-0.0` aynı hash; NaN tüm payload/işaretleri tek anahtar sınıfı; `NAN=NAN` normal ifadede FALSE kalır |
| CLONE | Alan normal Copy semantiği; nesne/owner referansı korunur; açık deep clone yalnız provider ilan ederse, cycle map ve dış resource ret |
| TOSTRING | declaration order, stable format; ham pointer/owner içeriğini dereference etmez; cyclic graph güvenli gösterim |
| JSON | alan şeması + serializer/deserializer; NONE nullable yalnız schema uygun; NaN/INF strict JSON default hata; özel string encoding açık adapter; pointer/handle sessiz serialize edilmez |

Custom EQ/HASH birlikte uyumlu olmak zorunda: kullanıcı kendi EQ yazıp field HASH türetmek istiyorsa uyum kanıtı/explicit provider gerekir, aksi ret. DERIVE yalnız eksik davranışı üretir; generated symbol kullanıcı adını overwrite etmez. Mutable field-based hash key'nin snapshot immutable kopyası veya ret zorunlu. Generated AST kaynak izinde declaration ve generated member birlikte; hata gerçek kaynak alanını gösterir. Eski `MAGIC_*` hook internal isimleri korunabilir; yeni core kullanıcı adlarında `_` açılmaz. Uygulama P3/P4 ortak metadata; ikinci META derleyicisi yok.

---

## 8. Bellek, referans, FFI ve sağlayıcı sözleşmesi

### D30-17 — PTR/REF, adres kökeni (A-11, N13, U036–042, S-491)

K raw PTR tüm sorumluluk programcı. PTR byte arithmetic, PTR TO T elementStride(T); `REF TO T` owner + view range + generation/lease. Fiziksel REF 24-byte şartı yok; ABI hedefe göre registry. Safe REF için ilk sürüm `REF(a)` → ilk elemandan itibaren dizi view; `r(i)` view 0 tabanlı offset; referans oluştururken owner retention, REDIM generation invalidate, invalid read/write açık tanı. `REF` raw adresden implicit üretilemez; foreign owner explicit bounded adapter gerekir. REF erişim check ile kullanım arasında lease/owner güvenli; eşzamanlı release sırasında UAF olmaz. Kullanıcının raw yazısı safe invariants bozarsa raw sözleşmesi geçerlidir; sistem raw memory monitor kurmaz.

```basic
DIM a(0 TO 9) AS I32
DIM p AS PTR = VARPTR(a(0))
DIM q AS PTR TO I32 = VARPTR(a(0))
p = p + 1
q = q + 1
DIM r AS REF TO I32 = REF(a)
PRINT r(2)
REDIM a(0 TO 100)
' PRINT r(2)  -> invalidated reference
```

S-491: AST/MIR dış pointer tutamacı, native x64 gerçek pointer. Opaque FFI handle adres tamsayısı değildir; aynı canlı foreign address + aynı provenance/domain aynı pointer equality, iki farklı domain rastgele numeric compare olmaz. Null/NONE pointer equality korunur. Raw native PTR ancak provider true address modelini desteklerse arithmetic; opaque handle + offset ret veya explicit bounded provider operation. PTR→integer yalnız gerçek adres domaininde explicit; JS/WASM sahte 31-bit handle numeric address diye kullanılamaz. Native/Virtual/AUTO seçimi korunur; cross-space erişim açık adapter. FFI `free`, destructor, ownership function adı `_free` suffix'ten tahmin edilmez, manifest explicit copy/drop/borrow; dış kaynak sahibi bir kez serbest bırakır. CALL(API/DLL) ABI10 mevcut argüman sınırı kendi FFI sınırı, dilde normal routine arity sınırı değildir. BYREF managed data için dış function writes sınırı explicit; C int içine TipN sentinel aktarılmaz (6104); return/out inputları decode/validate. Windows x64 ABI ayrı SysV/wasm host sözleşmesi.

### D30-18 — LIBTYPE ve kütüphane bağımlılığı

Mevcut `src/semantic/library_type_contract.fbs` ve `manifests/library_types/uxmath/rational.library_type.json` tip kaydı zaten var. **Yeniden yazma yok.** Schema v1 sabit layout korunur; v2 generic parametre, constraint, layout resolver, variant, target capability ve explicit owner hook ekler. `LIBTYPE "...json"` mevcut parser yüzeyi; göreli yol bildiren modüle göre, path traversal/aynı isim çakışması açık tanı, paket bağımlılığı exact version/hash lock ile. Derleme kendiliğinden ağdan provider indirmez veya sürüm yükseltmez. Topological dependencies, cycle/missing provider/ABI mismatch compile diagnostic. Type identity `(package, version ABI, canonical name, type arguments)`; export adı mevcut diye işlevin çalıştığı iddia edilmez. Provider `copy/clone/drop`, operators, conversion, target binding, layout/stride tek registry. RATIONAL sabit I64 num/den, den>0, gcd normalize, 0/1; exact ara hesap 64-bit parçalar ya da provider big arithmetic kullanabilir; sonuç I64 aralığı dışı açık range error; kullanıcıya gizli I128 tip yok. Den=0 hata; silent approximate F64 yasak. COMPLEX/MATRIX/istatistik/GLM vb. library provider; çekirdeğe her domain için özel branch ekleme. Kütüphane API'si, testleri ve binary build kayıtları ayrı; `libs/` registry, `libsx/` source sağlayıcıları birbirinin yerine geçmez.


## 9. N01–N15: tamamlayıcı dil sözleşmeleri

Bu bölüm BSS'nin 4 Kasım önerilerini son konuşma ile uzlaştırır. Gösterilen yeni grammar **hedef grammar**; çalışan parser kabulü olduğu iddia edilmez. Eski mevcut sözdizimi ve K kararları açıkça korunur.

### D30-19 — N01, değer döngüsü ve anonim PIPE (A-03, U062/069/070/080)

BSS'de `ELSE YIELD` ve anonim PIPE `YIELD` önerilmişti. Son tercih: blok sonucunu `VALUE ifade`, akış üretimini `YIELD ifade`, erken döngü sonucunu `BREAK VALUE ifade`, rutin dönüşünü `RETURN ifade` olarak ayır. `VALUE` yalnız yeni expression-block sonucu bağlamında tanınır; mevcut VALUE profilini/identifiers bozmaz. `VALUE = x` eklenmez (atama ile karışır). `WHILE` kapanışı kaynak ve BSS ile uyumlu **WEND**; önceki yanıtta yazılan END WHILE yeni alias olarak eklenmez. Mevcut NEXT, LOOP korunur. FOR VALUE yeni keyword yok. İlk üretim değer WHILE ve daha önce istenen DO EACH; diğer döngülerin value context'e açılması aynı common node ile, yeni komut yok.

```basic
DIM i AS I32 = 0
DIM bulunan AS I32
bulunan = WHILE i < n
    IF a(i) > 10 THEN BREAK VALUE a(i)
    i += 1
ELSE
    VALUE -1
WEND

bulunan = DO EACH x IN liste
    IF x > 10 THEN BREAK VALUE x
ELSE
    VALUE -1
LOOP

DIM sonuc AS I32
sonuc = PIPE 7
    DIM y AS I32 = INPUT * 2
    IF y > 10 THEN
        VALUE y + 1
    ELSE
        VALUE 0
    END IF
END PIPE
```

| Çıkış | Değer döngüsü | ELSE | Cleanup |
|---|---|---|---|
| koşul false / iterator tükenir / sıfır tur | ELSE içinde VALUE zorunlu | bir kez | evet |
| BREAK VALUE x | x bir kez eval | hayır | evet |
| BREAK veya EXIT sonuçsuz | `UXB_VALUE_PATH_MISSING` statik ret | hayır | — |
| CONTINUE | sonraki tur | henüz değil | yerel tur |
| RETURN x | dış rutin | hayır | bütün çıkılan kapsam |
| THROW/CANCEL | hata/iptal | hayır | bütün çıkılan kapsam |

Normal statement döngüsünde `BREAK VALUE` ret, normal BREAK/EXIT eski anlamı. `BREAK etiket VALUE x`, `BREAK etiket`, `CONTINUE etiket` BSS DN04 yazımı; lexical aktif döngü etiketi açıkça `etiket:` ile hemen döngüden önce belirlenir. İç içe loop/TRY/FINALLY/PIPE'da hedef tek lexical id ile çözülür; ELSE içindeyken biten döngü artık aktif hedef değildir. Outer label varsa ona geçebilir. RETURN nearest routine/lambda, VALUE nearest expression block (WHILE ELSE ve DO ELSE), YIELD yalnız nearest generator; iç routine dış loop'a BREAK edemez. Bütün normal çıkış yolları değer üretmeli; açık hedef tipi varsa o, yoksa ortak type inference; ANY fallback yok. Erken VALUE PIPE için terminaldir, generator YIELD gibi duraklatmaz. Named PIPE, INPUT/OUTPUT/RETURN/SLOT mevcut davranışı değişmez; anonim PIPE yalnız ifade bağlamında, INPUT giriş değeri bir kez, OUTPUT implicit result yok. MIR typed CFG/result phi + cleanup edges; her blok için heap pipeline oluşturma yok. `VALUE` kullanılan kaynak parser belirsizliği testlenir; literal `$` veya yeni sigil gerekmez.

### D30-20 — OPTION, RESULT, MATCH, WHILE LET (U066–068)

```basic
DIM x AS OPTION OF I32 = Some(12)
DIM r AS RESULT OF I32,STRING = Ok(12)
MATCH r
    CASE Ok(v) THEN PRINT v
    CASE Err(e) THEN PRINT e
END MATCH
```

`OPTION OF T`: Some(T), NONE. `RESULT OF T,E`: Ok(T), Err(E). NONE bağlamsal; mevcut NONE pointer/nullable sözleşmesi değişmez, metin NONE olmaz. `Some`, `Ok`, `Err` bağlamsal typed constructor; hedef yoksa inference belirsiz T/E için explicit typed binding gerekir. Tag+active payload aligned union; sadece aktif alan copy/drop; default OPTION NONE; RESULT varsayılan otomatik Ok(0) yok, açık initializer veya definite assignment gerekir. `UnwrapOr(fallback)` eager argüman standardına bağlı; lazy ayrı callback provider. Checked unwrap yanlış varyantta ERROR; ham tag erişimi ayrı raw risk. `MATCH` scrutinee bir kez; CASE literal, range, constructor pattern; payload variables kol scope; guard `WHEN kosul` BOOLEAN, false sonraki kol. Closed variants exhaustive olmalı, guarded case tek başına variantı kapamaz; open domain ELSE zorunlu. Unreachable pattern uyarı, eksik kapalı varyant hata. Expression MATCH için CASE/ELSE block `VALUE` ile sonuçlanır. Normal SELECT CASE değişmez.

```basic
WHILE LET Some(v) = OkuSonraki()
    PRINT v
ELSE
    PRINT "bitti"
WEND
WHILE LET Ok(v) = Hesapla()
    PRINT v
ELSE LET Err(e)
    PRINT e
WEND
```

Her WHILE LET koşulu bir kez evaluation/iteration; başarısız variant son kez bağlanır, ELSE LET yeniden source call yapmaz. Result başarısız pattern için explicit Err kolu; erken BREAK'te ELSE yok. Varyantlar lexical dışına kaçmaz. Generic sum TypeRef/owner ABI P5/P6 ortak; P5 built-in generic containers minimal TypeRef kullanır, P6 full user generic daha sonra. BSS `Some/None` yazımı public NONE anahtarına uyarlanır, NULL alias geri getirilmez.

### D30-21 — N02 sözleşme sürümü, CLI (U001–006/052–053)

Yeni source keyword yok. Mevcut CLI registry tek otorite; kanonik ek sorgular `uxb info --contract`, `uxb info --capabilities --json`, desteklenen `uxb chk kaynak` profiline `--alloc-report`/`--effect-report` eklenir; eski `uxb hlp`, `x64 --x64-mode=MIR --emit-x64-nasm` vb. değişmez. Bunlar yeni CLI hedefleri, mevcut çalışıyor iddiası değil. Manifest: `language_contract_id`, `source_sha256`, `compiler_build_id`, `mir_schema_version`, `runtime_abi_id`, `target`, `host`, `provider_hashes`, feature id, parse/semantic/lower/execute/test durumları ve artifact refs. `UNSUPPORTED` kabul edilen çalışma özelliği sayılmaz; ayrı beklenen negatif test. Eski compiler source contract selection explicit build profile; eski programın anlamı sessiz değişmez, yeni davranış default için migration changelog. Compiler kendi capabilities'i test sonucu olmadan PASS yazamaz. Sürüm seçimi ayrı ayrı çelişen grammar fork oluşturmak için kullanılmaz.

### D30-22 — N03 görev kapsamı / FOR AWAIT (A-19, U054–061/078–079)

**K S-146 Model D:** normal global/STATIC görevlerde doğal otomatik per-storage senkronizasyon, açık LOCK çok-deyimli bölüm, ATOMIC, MUTEX, UNSAFE; görev içinde END yasak. Tek global lock veya zorunlu SHARED declaration geri gelmez. Kullanıcı call önce, otomatik statement lock sonra; raw PTR sorumluluğu programcı. Worker gerçek paralellik için native/host capability, senkron taklit parallel PASS sayılmaz. Eski TASK/SPAWN/JOIN/CANCEL/TASKGROUP.ADD ve TASK dönüşü korunur.

```basic
TASKSCOPE g AS TASKGROUP
    g.ADD(SPAWN Worker(1))
    g.ADD(SPAWN Worker(2))
    FOR AWAIT item IN g SUPERVISOR
        MATCH item.OUTCOME
            CASE Ok(v) THEN PRINT v
            CASE Err(e) THEN PRINT e.Message
        END MATCH
    NEXT
END TASKSCOPE
```

BSS N03 gerçek sözdizimi korunur. En yakın lexical TASKSCOPE içindeki SPAWN önce owner'a kayıt olur, sonra worker başlar; aynı owner'ın `.ADD(t)` çağrısı idempotent kayıt doğrulaması (iki kez sayılmaz); legacy scope dışında eski ADD davranışı. `.ATTACH(inner)` alt grup tek parent, cycle/error varsa eski graph değişmez; `.ADOPT(t)` tek live owner transferi, scope kapanmış/active borrow/join varsa ret. Handle kopyası sahiplik transferi değil. Bunlar metotlar, ayrı global komut değil; ilk TASKSCOPE imalatından sonra explicit transfer alt işi. `OUTCOME` yeni sayı/variant ailesi değil: `RESULT OF T,TASKERROR`, Done Ok, Error/Cancelled Err (farklı category), `item.TASK`, `item.INDEX` captured zero-based order. FOR AWAIT üyelik girişte sabit, completion order, eşzamanlı bitişlerde sıra garanti yok; snapshot değer kopyası değildir. Boş group normal biter.

| Politika | Anlamı |
|---|---|
| SUPERVISOR (varsayılan) | kardeşler devam, bütün terminal durumlar gözlemlenir |
| FAILFAST | ilk gözlenen hata kalan çocuklara cooperative cancel isteği verir; gerçek bitiş beklenir |
| COLLECTERRORS | tüm seçili terminal hatalar kayıt sırasıyla; ELSE LET error collection bir kez |

BSS eski `FAIL_FAST`/`COLLECT_ERRORS` yazımı yeni core adlandırma K ile çelişiyor. **Kanonik yeni yazım FAILFAST/COLLECTERRORS**, `_` runtime iç sembol olabilir; eski underscore public token gerçek destek kanıtı yok, yeni alias açılmaz. `FOR AWAIT item IN g COLLECTERRORS ... ELSE LET hatalar ... NEXT` yeni grammar. Döngüden BREAK/RETURN/THROW await iterator kapatır; normal BREAK owner'ı otomatik iptal etmez, scope kapanışı bekler. Scope normal kapanış tüm sahipli çocukları bekler; scope'dan RETURN/BREAK dışa/THROW/CANCEL çıkışlarında canlı çocuklara cancel isteği + join; işbirlikçi iptal, DLL ortasında zorla kill yok. Timeout bekleyene timeout bildirir, worker bitmiş gibi kaynak drop yapmaz. Ömür uzatılmayan stack BYREF görev sınırından kaçamaz. Observation: OUTCOME okunup işlendiğinde gözlenmiş; legacy STATUS/ERRORTEXT eski observation korunur; structured scope kapanışında gözlenmemiş hatalar birincil/suppressed zinciriyle bildirilir. FAILFAST ilk temporal hata kaydı, tie stable registration id; COLLECTERRORS list index sırası. Scope içindeki yeni spawn, await snapshot'a dahil değilse de scope sahipliğinden kaçamaz. `TASKSCOPE` önce P7; P1 S-030/EVENT/worker lifecycle çözülmeden grammar PASS ile kapatılmaz.

### D30-23 — N04 birincil/ek hata ve S-030 yaşam (U034–035/044/058)

Mevcut ERROR.Code/Name/Message/Source/Engine alanları korunur; `Cause` ve `Suppressed` ek metadata (sonuç başarılıyken zorunlu tahsis yok). İlk body hatası primary; unwind sırasında close, dtor, join, FINALLY hataları oluşma sırasıyla suppressed. Body başarılıysa ilk cleanup hatası primary. Normal RETURN/BREAK yerine cleanup hata üretirse hata öne geçer (değer commit edilmez). Suppressed capacity aşımı/OOM orijinal hatayı yok etmez; reserved küçük metadata + `SuppressedOmittedCount`, sayısal omitted count raporu, sessiz düşürme yok. ERROR graph cycle engellenir. Exception dış C callback ABI'ye sızmaz, bridge error kayıtlar. Owner release idempotent; otomatik cleanup tek kez. `TRY/CATCH/FINALLY` mevcut parser ve ERROR range 61xx korunur; yeni throw engine yok.

```basic
TRY
    Islem()
CATCH e AS ERROR
    PRINT e.Code; e.Name; e.Message
    FOR EACH hata IN e.Suppressed
        PRINT hata.Code; hata.Message
    NEXT
END TRY
```

S-030 uygulaması: acquire→owner→transfer→release tablosu; constructor başarılı kısımlar, temporary STRING, aggregate, BIGI, array resize, task, foreign handle, closure capture; her normal/transfer/hata/cancel edge'de lifetime doğrulanır. Dtor exception double release yaratmaz. Legacy fatal deadlock hatalarını yeni TRY ile sessiz catch edilebilir yapma. `STATIC` local once init thread-safe (S-742/U026), initialization başarısızsa tekrar giriş politikası: başarısız init hatayı çağırana iletir ve state uninitialized, sonraki erişim explicit retry değil normal girişte yeniden deneyebilir; aynı thread recursive init self-deadlock yerine açık tanı. Normal bir kez başarıdan sonra yeniden init yok. Hata yolunda yarım nesne yayınlanmaz.

### D30-24 — N05 / generic / lambda / STREAM (A-20, U072–077)

Koleksiyon tipi `OF`; BSS generic type/routine declaration `<T>` önerisi korunur. Tek canonical TypeRef parser; declaration angle vs `LIST OF T` farklı görev. Kullanıcı generic uygulama `Kuyruk<I32>`; generic routine çağrısı type inference, gerekirse `Buyuk<I32>(a,b)` (lexer `<` kıyaslama ile belirsizse call context/registered generic arity; çözülemeyen parsingde açık hata, yanlış arithmetic parse yok). Constraint `WHERE T: IComparable` optional. `INumeric` her tipte MOD/POW zorunlu sayılmaz; semantik capability setleri Add/Sub/Mul/Div/Compare/Hash/Clone/Integral. Kısıtsız T gövdesinde yalnız bütün T'lerde geçerli storage/copy; missing capability derleme hatası. Instantiation key generic-id+type IDs+target+ABI+provider revision; same type same instance. Runtime rekürsiyon 255 ile compile instantiation depth ayrı. Varsayılan value specialization, referans erasure yalnız aynı type/lifecycle ABI kanıtlı; %%GENERICMODE contextual directive hedefi (BSS eski %%GENERIC_MODE yazımından underscore K gereği ayrılır). Eski mevcut META direktif adları migration ile, sırf eski ad diye kaldırılmaz. Compiler cache exact inputs ile invalidate.

```basic
FUNCTION Buyuk<T>(a AS T,b AS T) AS T WHERE T: IComparable
    IF a > b THEN RETURN a
    RETURN b
END FUNCTION
```

Lambda BSS `x => ifade`, `(a,b) => ifade`, `x => BEGIN ... END` hedef; expression result ya da block `RETURN`. Parameter type beklenen callback signature'dan infer, ambiguity explicit typed params. Closure default BYVAL capture (normal copy semantics), BYREF/BYSHARED açık capture niyeti; **capture grammar** `LAMBDA [BYREF x, BYVAL y] (n) => ...` ek hedef, kısa lambda default capture için yeterli. `LAMBDA` yeni contextual belirteç; mevcut `{}` collection literal ile aynı parser görevi değil. Escaping stack BYREF ret unless lifetime pin/owner proof; shared Model D. Captures soldan sağa bir kez; lambda oluşturma body'yi çalıştırmaz. Raw CODEPTR ile closure env farklı ABI; FFI callback explicit bridge, error/lifetime contract. Bu ilave capture grammar D30 yeni seçimidir, source test gerektirir.

```basic
FUNCTION Sayilar(n AS I32) AS STREAM OF I32
    FOR i AS I32 = 1 TO n
        YIELD i
    NEXT
END FUNCTION
DIM s AS STREAM OF I32 = Sayilar(5)
DO EACH x IN s
    PRINT x
LOOP
```

`YIELD` yalnız AS STREAM OF T dönen generator body (aynı lexical rutin içinde YIELD varsa); ordinary function returning a STREAM handle RETURN normal. Generator çağrısı argüman/capture once, body first Next'te başlar; YIELD suspend ve state owner; generator RETURN sonuçsuz tamamlanma (payload RETURN yasak); hata terminal. Close/TAKE/BREAK/CANCEL suspended frame FINALLY/drop çalıştırır; worker yaratmak şart değil. BSS `MAP/FILTER/TAKE/SKIP`, `.SNAPSHOT()`, `.TO LIST` eski öneri korunur; canonical terminal metot `.ToList()`, `.ToArray()`, `.ToSet()` kütüphane olarak, eski BSS TO LIST yazımı yeni ayrı grammar yapılmaz (henüz çalıştığına kanıt yok). REDUCE terminal accumulator, empty without seed error; explicit seed empty'de seed. Default single consumption; ikinci consumer `UXB_STREAM_CONSUMED`; replay only explicit provider; `.Snapshot()` materialization açık maliyet; finite-only FOR EACH, STATIC ancak stable storage; unknown/infinite default ret, `Take(n)` bounded then materialize. Map/filter lazy, side effects demand order; no hidden parallel/order change. `FOR AWAIT` async task/stream capability; synchronous fallback fake async değil. `FOR AWAIT item IN g` completion adapter ve `FOR AWAIT x IN asyncStream` element adapter aynı lifecycle, ayrı provider; close cancels subscription/source only own ownership. N05/N06 ortak iterator.

### D30-25 — N07 kontratlar, N08 guard (U071/081)

```basic
FUNCTION Bol(a AS F64,b AS F64) AS F64
    REQUIRES ISFINITE(a) ANDALSO ISFINITE(b) ANDALSO b <> 0
    ENSURES ISFINITE(RESULT)
    RETURN a / b
END FUNCTION
SUB Arttir(BYREF x AS I32,n AS I32)
    REQUIRES n >= 0
    ENSURES x = OLD(x) + n
    x += n
END SUB
```

REQUIRES/ENSURES yalnız routine signature/body başında contextual clause, INVARIANT CLASS/TYPE contract section; `RESULT` context fonksiyon dönüş değeri (normal RESULT OF T,E tipini değiştirmez). Giriş precondition, sonra gereken OLD ifadeleri bir kez; postcondition bütün normal return'lerde return value evaluate old cleanup sequencing, error/cancel normal postcondition yok. INVARIANT public call dış giriş/başarılı çıkış, successful ctor end; destructor cleanup ortasında yok. Nested same-owner calls outer invariant only. Inherited alternative preconditions OR, same level AND; inherited+local postconditions/invariant AND. OLD başlangıçta scalar/value field only, managed deep clone yok. Unknown external side effect pre/post'ta ret, nonterminating contract'a “saf” diye guarantee verilmez. ON debug/release default; OFF explicit build manifest profile, normal safety/cast/bounds/REF checks kapanmaz, OFF'ta optimizer koşulu doğru varsayamaz. Contract violations named diagnostic, transaction rollback değil. BSS eski `WITH GUARD` ayrı kaynak limiti; yeni generic global LIMIT yok.

```basic
WITH GUARD MAXITER 100, MAXMS 5000
    DO EACH x IN kaynak
        PRINT x
    LOOP
END GUARD
```

**Sözdizimi seçimi:** MAXITER/MAXMS/MAXSIZE, BSS `MAX_ITER/MAX_MS/MAX_SIZE` eski önerisinin K uyumlu public yazımı; bağlamsal, runtime enum adı farklı olabilir. Guard bloktaki doğrudan hedef döngü/işlem sayacı; MAXITER gövde girişleri (CONTINUE dahil), N başarılı giriş, N+1 öncesi hata. Nested guard aynı faz+birim+hedef min, bağımsız inner loop sayaçları birleşmez. MAXMS monotonic deadline safe-point; native FFI hard preemption yok, elapsed gözlem gecikmesi rapor. MAXSIZE belirlenen provider managed object/queue byte kapasitesi (öğe sayısı isteniyorsa mevcut provider capacity). K 255 recursion değişmez, PP EXPANDLIMIT ayrı compile phase, timeout ile bytes min yapılmaz. Kapalı guard no clock/counter/heap. `WITH GUARD` yeni hedef grammar; existing CLI/PP limits korunur, eski sözleşme başka ad kabul ediyorsa registry eşdeğerliğine bağlanır. 40.000 evrensel runtime limit yok.

### D30-26 — N09 OBSERVABLE, N10 EFFECTS (U083–084)

BSS asıl yüzeyi korunur; son önceki mesajdaki `Publish/Close` yerine tek kanonik `.Emit/.Dispose` (mevcut provider varsa alias mapping ayrı uyum işi).

```basic
DIM sensor AS OBSERVABLE OF F64
DIM abonelik AS SUBSCRIPTION = sensor.Subscribe(x => BEGIN PRINT x END)
sensor.Emit(32.5)
abonelik.Dispose()
```

PRINT bir deyimdir; bu nedenle block lambda kullanılır. BSS kısa örneğindeki statement-lambda için ayrı kural eklenmez. SUBSCRIPTION managed owner, scope/field cleanup; default per-subscription bounded FIFO 256 öğe (BSS önerisi seçildi), full ERROR; explicit `DROPOLDEST`, `LATEST`, `BLOCK` provider policy; silent drop yok. Aynı subscription serial FIFO; farklı aboneler arasında global sıra yok. Default synchronous dispatch, async explicit scheduler provider. User callback queue lock altında çağrılmaz; self-dispose yeni callback'i engeller, in-flight lease dönüşte drop; dış dispose quiescence wait, deadlock yok. COMPLETE/ERROR terminal once; post-terminal Emit hata. FFI callback error bridge. Source queue/retained capture maliyeti ölçülür; EVENT/SLOT mevcut işlevleri değişmez. No second event engine.

```basic
FUNCTION Kare(x AS F64) AS F64 EFFECTS PURE
    RETURN x * x
END FUNCTION
```

Effects canonical public contextual list `PURE, READ, WRITE, IO, FFI, ALLOC, SPAWN, THROW, NONDETERMINISTIC`; alt provider effect IDs internal registry (FILE_READ/NETWORK vb.) public alias standardına bağlanır. PURE externally observable side-effect yok; deterministic return/exception ve termination ayrı properties; saf arithmetic overflow olası THROW etkisi PURE ile karıştırılmaz: strict contracts için no externally visible side effects **ve** güvenli başarılı sonlanma koşulu, çağrı hatası contract failure cause. Effect inference call graph SCC fixed point, closure/callback target set, unknown extern UNKNOWN. Annotation yok diye legacy program reddedilmez; optional annotation verifier veya strict requested context. Override üst effect sözleşmesini genişletemez; dynamic unknown explicit. Effect declaration capability permission/sandbox değildir. `FOR EACH STATIC` veya raw PTR için zorunlu analiz yok (son K); no runtime instrumentation by default.

### D30-27 — N11 TABLE (A-14, U082)

BSS grammar clause sırası FROM, JOIN, WHERE, GROUP BY, SELECT, ORDER BY olarak seçilir. Önceki yanıtta ORDER BY SELECT'ten önce yazılmıştı; kanonik sıra aşağıdaki gibidir. TABLE nominal schema owner; dataframe/DuckDB provider mevcutsa bağlanır, ikinci SQL motoru yok. FROM source once, snapshot logical view; eager materialized result. Provider gereksiz bütün kaynak kopyasını zorunlu yapmaz; sonuç başlangıç verisiyle hesaplanmalı. `ORDER BY` yoksa sıra garanti değil. Stable sort, ties entry order; unordered providerda deterministic tie için explicit unique order key.

```basic
TYPE Olcum
    tank AS I32
    ph AS F64
    sicaklik AS OPTION OF F64
END TYPE
DIM olcumler AS TABLE OF Olcum
DIM sonuc = FROM olcumler AS o
    WHERE o.ph >= 6.5 ANDALSO o.ph <= 8.5
    GROUP BY o.tank
    SELECT o.tank AS tank, AVG(o.sicaklik) AS ort
    ORDER BY tank ASC
```

`DIM sonuc` inference grammar yalnız mevcut DIM inference veya explicit `sonuc = FROM...` typed assignment'a bağlanır; eski parser inference desteklemiyorsa yeni TABLE inference node P8 işi, mevcut çalışıyor iddiası yok. Alias required if lexical conflict; unknown column compile diagnostic. INNER/LEFT/RIGHT JOIN `JOIN t AS r ON kosul`, default INNER; duplicate key multiple rows; missing outer fields nullable. Query `OPTION.NONE`/NONE nullable, SQL internal NULL; removed public NULL keyword geri gelmez. `ISNONE(o.sicaklik)` query predicate; `=` with missing operand UNKNOWN (confined query), WHERE only TRUE. Outside query normal BOOLEAN two-valued; NaN numeric NaN (not missing), aggregate NaN propagation default, explicit filter needed. COUNT(*) all rows, COUNT(col) present, SUM/AVG/MIN/MAX empty -> NONE, COUNT 0. SUM integer wider I64/U64 when provably type range, overflow explicit; exact BIGI only explicit requested result/provider. AVG F64 for normal integer/F32/F64, F80/F128 keep precision, BIGD/BIGF provider contract (no F64 fallback). Group key equality same key equivalence as DICT, missing keys group together. Nonaggregate selected field must group key/expression proven functionally dependent on grouping expression; first version exact group expression or aggregate. HAVING/union/window optional library expansion, not necessary for first scope. Query impure calls ret when they can mutate source/observable order, effect provider checks; no automatic transaction. Memory budget before result publish; spill only explicit provider+permission; no partial success. BSS U082 plus N11 required fixture results; real SQL/host provider availability separate.

### D30-28 — N12 performance / evidence / diagnostic

No universal percent guarantee. Comparable regression >5% suggested review gate (not automatically fail/pass, repeated measurements with CI/noise; BSS no fixed threshold guaranteed). Record same machine, compiler/build/source/provider hashes, workload, warmup, median/p95, repeat count, RSS/peak/live allocations, binary size, native instruction count, owner/task count, JS/WASM host external memory. Unused feature runtime overhead must not be inserted intentionally, genuine required safety metadata measured. FOR STATIC direct read vs FOR full snapshot benchmark 10m F64; no 80 MB snapshot for STATIC. Big/managed ref allocation costs actual, not assumed. P0 baseline before changing semantics, P1+ each patch negative/positive and prior package gate. 23 paradigms × 6 engines × library surface actual capability matrix; no full Cartesian test enumeration required, pairwise + higher risk combined fixtures, unsupported cases explicit. Preserve legacy AST-x64 while dependencies/accepted old programs exist; freeze new feature expansion only after verified migration, no removal without separate decision. AST interpreter reference, MIR canonical shared semantics, JS/WASM real provider and host profiles; source→AST→MIR→backend explicit type/lifecycle. C/C++ optional backend, not existing six. Test counts archived not current pass.

---

## 10. Açık S kararları, META ve kaynak uyumluluğu

### D30-29 — S-705, S-706, N14 overload / namespace (A-10, U024–028/045)

**K 28.10:** DECLARE isteğe bağlı, tanımdan önce çağrı geçerli, bilinmeyen routine ortak derleme hatası (S-329). İmza/gövde uyuşmazlığı açık tanı. Yeni EVENT/PIPE/THREAD/PARALEL forward deklarasyon desteği S-395 görev runtime parity sonrası; zorunlu DECLARE geri gelmez. `USING` iki namespace aynı unqualified name getirirse K3 gereği ambiguity, overload ranking ile gizlenmez. Yerleşik ad protected, namespace-qualified `S.Left` her zaman explicit user routine erişimi, namespace içindeki lexically declared `Left` kendi routine'ine çözülür. K2/S-705 için explicit shadow `DECLARE FUNCTION Left(...) AS STRING OF SHADOW` / definition aynı nitelik, doğrudan builtin `BUILTIN.Left(...)`; mevcut namespace/ad çözümleme kaydı tek otorite. S-705 A/B/C önerisinin A/B hemen, C yalnız S-225/S-271 prerequisite kapanınca uygulanması. `OF SHADOW` yalnız user explicit, implicit shadow yok. Yerleşik imzasıyla tam aynıysa user shadow explicit, aksi halde standard overload candidates; default builtin precedence when no explicit shadow. `USING` conflict before overload. `SHADOW` metot OVERRIDE değildir. Bu syntax daha önce önerildi, kaynakta yok; karar alındı, uygulama açık.

Overload: önce name/arity/kind/byref eligibility, sonra her argümana conversion rank (exact > allowed lossless widening > derived→base > generic applicable > explicit ANY fallback). Pareto dominance: A her argümanda B kadar iyi, en az birinde iyi; birden çok nondominated ambiguity; toplam puanla bir argümandaki kayıp örtülmez. Same generic/non-generic exact substitution tie non-generic, otherwise specificity proof. BYREF exact TypeId/lvalue, no temp narrowing; optional default count tie fewer omitted; varargs only if explicit, lowest fixed fit. Return type alone overload distinction yok; exact same signature duplicate. Value literal exact fit inference deterministic (default I32 preference when both fit; explicit cast resolves). Float narrowing/lossy integer→float existing normal assignment S-132 policy can remain, but overload implicit safe widening only; no text parse implicit. N→normal forbidden implicit. T→TN explicit K-E assignment preserve but overload cannot choose lossy sentinel clamp silently. I64/U64 arithmetic explicit BIGI. Generic constraint checked before ranking; no dynamic ANY fallback if candidate not registered.

### D30-30 — S-501, S-620, S-492: araç/dağıtım

S-501 seçenek A geliştir: structured diagnostics JSON `message_tr/hint_tr` doğru Türkçe UTF-8, stable code/source span/severity engine separate. UTF-8 console capability varsa Türkçe aynı; legacy console ASCII transliteration explicit renderer profile, gerçek mesaj kaydı ASCII'ye indirilmez. Locale code/exit status değiştirmez. S-620 frozen UXOTCC Stage-0 hash tarihi koru (kaynak paketine patch yok); güncel compiler uyumlu port ayrı version/artifact ve provenance, old toolchain required açık. `.bas` / `.uxm` / `.uxmh` S-492 eski policy: `.bas` ana kaynak, `.uxm` modül declarations ve explicit init, `.uxmh` yalnız declarations; executable side effects header ret. Mevcut `.uxb` kaynak uzantısı kullanıcı programlarında korunur, `.bas` ile main-compatible profile; extension auto + explicit `--source-kind` conflict açık tanı. `--include-path` deterministic search current file then declared roots; file not found diagnostic first cause. `--emit-header-surface-json-out` target output, no silent no-op CLI. Legacy x86 flag unsupported ise explicit ret, success/no artifact yok. Output dirs build-id izolasyonlu, tool failure propagate, frozen artifact manifest never overwrite.

### D30-31 — Önişlemci/META (U046–051, P4)

Eski A/B preprocessor yolları semantik otorite olmaktan çıkar; bir canonical pipeline, eski selector yalnız migration profile. `REM %%` / `%%` META kanalı, normal source DERIVE/QUERY ile ayrı contextual registry; `%%` C-style inline operator değildir. Macro/template/generator outputs token/typed AST with source map, string injection reparse only explicit legacy path; preserve hygiene, scope and unique generated IDs, literal delimiters and escaping. INCLUDE module/dependency hash, explicit ordered phases lex/PP/parse/semantic/MIR passes. META session transaction: edits staged, validate type/owner/CFG before commit; on failure original AST/MIR remains, diagnostics source and generated origin. Cache key source+included dependencies+compiler+registry+provider+phase+options; external inputs declared, no silent stale cache. PP expansion budget phase-local, not runtime recursion/guard. Generator cannot mutate native runtime live memory; typed QUERY views read-only snapshot of compilation state; command registry declares phase, input/output type, dependency and capability; pass ordering topological, cycles reject. No second semantics in META runtime. DERIVE typed code producer uses same registry. Existing preprocessor/metacommands not removed solely because older surface uses underscore; existing compatibility aliases explicitly catalogued, newly introduced core names K-compliant. This section fixes architecture rules, but **full historical META public directive grammar audit remains a separate coverage task**; do not invent 100+ directive spellings from memory.

## 11. Karar izlenebilirliği / plan

| Önceki açık madde | Hedef hüküm | İmalat |
|---|---|---|
| A-01/02 | D30-15 shared G, BASE/SUPER paths | P3 OOP |
| A-03 | D30-19 VALUE, BREAK VALUE, WEND | P5 |
| A-04 | D30-11 LEN UTF8 default, selectors | P3 |
| A-05 | D30-12 typed collections | P3/P6 |
| A-06 | D30-04 ROUND EVEN + modes | P3 |
| A-07/08 | D30-03 existing CHECK; no overflow OPTION/SATURATE mode | P3 |
| A-09 | D30-05 K-E clamp retained; no early clamp arithmetic | P3 |
| A-10 | D30-29 overload | P3 |
| A-11 | D30-17 PTR/REF owner/stride | P2/P3 |
| A-12 | D30-13/14 layouts | P3 |
| A-13 | D30-09/10 EACH | P2 |
| A-14 | D30-26/27 provider surface | P8 |
| A-15 | D30-03 error codes | P3 |
| A-16 | D30-01/04/05 full F80/F128 provider or explicit ret | P3 |
| A-17 | D30-02 normal promotion matrix | P3 |
| A-18 | D30-04 INT/FIX I32; ROUND preserves type | P3 |
| A-19 | D30-22 TASK scope | P1/P7 |
| A-20 | D30-09/23/24/25 copy/capture budgets | P1/P2/P6/P8 |

| BSS N | Karar | Durum |
|---|---|---|
| N01 | D30-19/20 | target selected |
| N02 | D30-21 | target selected |
| N03 | D30-22 | target selected |
| N04 | D30-23 | target selected |
| N05 | D30-24 | target selected |
| N06 | D30-09/10 | K + target selected |
| N07 | D30-25 | target selected |
| N08 | D30-25 | target selected |
| N09 | D30-26 | target selected |
| N10 | D30-26 | target selected |
| N11 | D30-27 | target selected |
| N12 | D30-28 | process target selected |
| N13 | D30-17 | K + target selected |
| N14 | D30-02/29 | target selected |
| N15 | D30-15 | old S-555 K prevails over two-G N15 proposal |

### P0–P8 uygulama sırası (eski sıra korunuyor)

| Paket | İş | Kapı |
|---|---|---|
| P0 | Arşiv hash, decision IDs, registry, S-issue status, full existing test baseline | mevcut sürüm rebuild; 6 target/host inventory |
| P1 | S-030 yaşam, ERROR primary/suppressed, model D tasks | normal/return/throw/cancel cleanup, worker real |
| P2 | TypeRef, layout, MIR verifier, typed iterator modes | snapshot independence / STATIC allocation / DO provider mutation test |
| P3 | D30 numeric/casts/CHECK, operator precedence, bounds, OOP, PTR/REF, record, LIBTYPE, collections | source contract + negative tests + FFI offsets + full regressions |
| P4 | PP/META shared pipeline, DERIVE | cache invalidation, hygiene, rollback, generated source maps |
| P5 | OPTION/RESULT/MATCH, VALUE WHILE/DO/PIPE | tagged payload cleanup, CFG results and lexical targets |
| P6 | generic, lambda, closure, STREAM | specialization cache, lifetime, stream terminal/error |
| P7 | TASKSCOPE/FOR AWAIT | real concurrency, owner transfer, timeout/cancel |
| P8 | contract/guard, TABLE/OBSERVABLE/EFFECTS | provider truth, memory bounds, no hidden overhead |

P0 and P1 are not permission to postpone a known silent wrong-result defect. S issue priority stays. D30 numeric fixes that avoid corruption can precede less dependent structural work; log dependency justification. Every package: source path/hash, semantic decision, test source and independent oracle, exact compiler args, stderr/stdout/exit, target type/ABI, ownership and measured costs. Do not modify tests to accept wrong outputs. Separate `DESIGN_SELECTED`, `IMPLEMENTED_STATIC`, `PASS_RUNTIME`, `UNSUPPORTED_EXPECTED`, `FAIL`, `NOT_RUN`. Current delivery is DESIGN_SELECTED + selected STATIC evidence, not PASS_RUNTIME.

## 12. Bu turun sınırı ve sonraki kesin inceleme

A01–A20 ve N01–N15'e hedef seçim verilmiştir. Açık S karar kayıtları için D30-17/29/30 ve numeric bounds hükmü verilmiştir. Bununla birlikte bu çalışma bütün 715 benzersiz S kaydının tek tek kaynak yürütme izinin, bütün kütüphane API'lerinin, bütün tarihsel belge varyantlarının ve META direktiflerinin tam kapatıldığı anlamına gelmez. Ek U088/S indeksleri kapsamın hangi kaynaktan geldiğini ve sonraki denetim yolunu gösterir. En önemli riskler: CHECK/TipN/normal promotion parity; typed snapshot + cleanup; S-555 OOP path/layout; provider-dependent F80/F128; S-030 owner; eski S kayıtlarının güncelliği. Kaynak/test eksikleri tasarım seçiminden ayrı açık kalır. Kullanıcı yeni kuralı değiştirirse D30 revizyonu izlenir; önceki açık K hükmü tespit edilirse öncelik ona verilir. Bu dosya proje dosyalarını otomatik değiştirme yetkisi kullanmaz.
