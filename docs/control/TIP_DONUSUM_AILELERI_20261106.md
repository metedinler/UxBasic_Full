# uXBasic — bütün dönüşüm ailelerinin kaynak ve çalışma denetimi

**9 Kasım tarihli ek:** Bu dosya6Kasım kaynak/test durumudur; son kullanıcı tasarım beyanlarının yerine geçmez. NAN/NONE, BOOLEAN/ANY, yeni parse/CHECK/ERROR yönü ve Claude'un8Kasım FIX/SGN düzeltmeleri için [son sohbet incelemesi](PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md) okunmalıdır. Özellikle aşağıdaki VAL("abc")=0 mevcut eski davranış kaydıdır, yeni hedef değildir; DON03FIX metin açığı son kaynakta giderilmiştir.

6 Kasım 2026. İstenen kapsam: yalnız CINT/CDBL değil, çekirdek dönüşüm, yuvarlama, taban gösterimi, metin, Boolean, dinamik/nesne, adres/FFI ve kütüphane ailelerinin bütünü. Kaynakta bulunan yüzeyler aşağıda sınıflandırılmıştır. Her olası kaynak×hedef×motor çifti çalıştırılmış değildir; tablo adı veya descriptor tek başına çalışan özellik sayılmamıştır.

**Sonuç:** uXBasic'te dönüşüm sistemi var; fakat tek, eksiksiz ve bütün motorlarda aynı uygulanmış bir sözleşme henüz yok. Özellikle kayıtlı dönüş tipiyle fiilî sonuç genişliği, CSNG, Boolean→float, VALINT, negatif taban yazımı, WASM ve kütüphane adaptörleri arasında açıklar bulundu. Bunlar kullanıcının yanlış anlaması değildir; kod/doküman ayrışmasıdır.

## 1. Aile haritası: hangi isimler ne işe yarıyor?

| Aile | Kaynakta bulunan yüzey | Asıl yaptığı iş |
|---|---|---|
| Yuvarlayarak tam sayı | CINT, CLNG | En yakın tam sayı; tam yarıda çift sayı |
| Kesir kaldırma | FIX, INT | FIX sıfıra doğru, INT aşağı doğru |
| Float genişliği | CSNG, CDBL | F32 veya F64 sonuç; CSNG hassasiyet azaltmalıdır |
| Adıyla skaler dönüşüm | I8/U8/I16/U16/I32/U32/I64/U64/F32/F64/BOOL/BOOLEAN/PTR(...) | Hedef tipin genişlik/işaret/hassasiyet kuralı |
| Enum dönüşümü | EnumAdı(sayı), I32(enum), vb. | Enum kimliğiyle taban sayısal tipi ayırır |
| Metinden sayı | VAL; kayıtlı fakat çalışmayan VALINT | Sayısal önek okuma; VAL sonucu F64 |
| Sayıdan metin | STR; katmanlarda STR$ aliası | Sayının yazı gösterimi; matematiksel değeri değiştirmez |
| Taban gösterimi | HEX/HEX$, OCT/OCT$, BIN/BIN$ | Sayıyı 16/8/2 tabanında STRING yapar |
| Karakter/kod | ASC, CHR/CHR$ | Metin/kod dönüşümü; genel sayı parse işlemi değildir |
| Metin genişliği | STRING/WSTRING tip uyarlamaları, STRPTR/WSTRPTR ve CAPI adaptörleri | Encoding, adres ve sahiplik ayrı kavramlardır |
| Adres/ABI | PTR, CASTPTR, VARPTR, SADD, CODEPTR, LPTR; CALL(DLL/API,...) dönüş imzası | Değeri parse etmek yerine bellek adresi veya ABI temsilini taşır |
| Dinamik ve nesne | ANY/ANYREF, VARIANT/VAR, OBJECT; CLASS/INTERFACE, INSTANCEOF | Tip silme/nesne uyumluluğu; otomatik metin parse değildir |
| Büyük/özel sayılar | BIGI/BIGINT, BIGINIT, F80/FP80, F128/FP128, BIGF, BIGD, BALL, EXTFP; RATIONAL | Ayrı sağlayıcı, hassasiyet ve sahiplik sözleşmeleri |
| Kütüphane dönüşümleri | uxmathcore buffer CAST; ComplexCreate/Real/Imaginary; ColorRGBA/GetColor; collections Split/Join/ToList | Genel dil cast'i yerine ilgili kütüphanenin açık API'si |
| Bilgi sorguları | TYPEOF, SIZEOF, OFFSETOF | Dönüştürmez; tip/boyut/alan konumu bildirir |

ABS ve SGN komşu sayısal ailedir: ABS işareti kaldırır; SGN -1/0/1 üretir. SQR/SQRT/SIN/COS/TAN/ATN/LOG/EXP/POW matematik fonksiyonlarıdır; veri tipini dönüştürme API'si diye sınıflandırılmamalıdır. Ana kayıt 82 builtin satırı içerir; bütün dil/kütüphane API'lerinin sayısı 82 değildir.

**Başka BASIC'lerden isim taşımayalım:** incelenen çekirdek registry/lexer/undefined-call yüzeylerinde CBOOL, CSTR, CBYTE/CUBYTE, CSHORT/CUSHORT, CUINT/CULONG/CLNGINT, CDEC/CVAR; ROUND/FLOOR/CEIL/TRUNC; DEC ve CVI/CVS/CVD/MKI/MKS/MKD adlı genel builtin ailesi bulunmadı. Bu adların başka dillerde olması uXBasic'te var olduklarını göstermez. Kütüphane veya kullanıcı kendi yordamını tanımlayabilir; kaynakta mevcut özel API'ler ayrı değerlendirilir. FLOAT→integer TRUNC davranışı şimdilik FIX veya I32(...) gibi mevcut yazımlardadır. CAST/COERCE MIR opcode'larıdır; bunların varlığı `CAST(T,x)` adlı kamu sözdiziminin uygulandığını kanıtlamaz.

Kanıt: [builtin kayıtları](../../src/type_binding/type_builtin_registry.fbs), [skaler constructor denetimi](../../src/type_binding/type_infer_expr.fbs), [parser rutin adları](../../src/parser/parser/parser_shared.fbs), [MIR builtin bağları](../../src/interpreter/mir/mir_interp_builtin.fbs).

## 2. CINT/CLNG/CSNG/CDBL ile FIX/INT arasındaki gerçek fark

| Girdi x | CINT(x), CLNG(x) | FIX(x) | INT(x) | I32(x) |
|---:|---:|---:|---:|---:|
| 2.5 | 2 | 2 | 2 | 2 |
| 3.5 | 4 | 3 | 3 | 3 |
| -2.5 | -2 | -2 | -3 | -2 |
| -3.5 | -4 | -3 | -4 | -3 |
| -2.9 | -3 | -2 | -3 | -2 |

Tam yarıda çift sayı seçilir: 2.5 ikiye, 3.5 dörde; -2.5 eksi ikiye gider. Native MIR `cvtsd2si`, JS/WASM lower/fraction/çiftlik denetimi, yorumlayıcı FreeBASIC sayısal dönüşümü kullanıyor. Native komut ortamın yuvarlama durumuna bağlıdır; FFI'nin değiştirdiği yuvarlama modu ayrıca test edilmedi.

```basic
PRINT CINT(3.5)       ' 4: yuvarla
PRINT FIX(-2.9)       ' -2: sıfıra doğru kes
PRINT INT(-2.9)       ' -3: aşağı yuvarla
PRINT I32(-2.9)       ' -2: hedef tam sayıya dönüştür
PRINT CDBL(7) / 2     ' 3.5
```

**CLNG adı I64 garantisi değildir.** `type_builtin_registry.fbs:51–57,116` INT/FIX/CINT/CLNG sonucunu TYPE_I32 bildiriyor. Fakat 3.000.000.000 sınır testinde çoğu motor bunları 64-bit taşıyıcıyla 3.000.000.000 yazdırdı; eski AST-x64 yalnız CINT'te -1294967296, WASM ise aralık tuzağı verdi. I32(3000000000.9) çalışan beş motorda -1294967296. Dolayısıyla “CLNG her motorda 32/64 bit” diye mevcut durumu tek cümleyle açıklamak yanlış olur. Kayıt sözleşmesi I32; uygulamalar uyumsuz. I64 isteniyorsa adı açıkça I64(x) kullanılmalı; bu da bütün hedeflerin I64 desteği sınırlarını kaldırmaz.

CSNG F32, CDBL F64'tür. F32 yaklaşık 24 bit, F64 yaklaşık 53 bit tamsayı hassasiyeti taşır. Örnek: 16777217 F32'de 16777216 olur; CDBL bu kaybı sonradan geri getiremez.

```basic
DIM x AS F64 = 16777217
PRINT F64(F32(x)) - x     ' -1
PRINT F64(CSNG(x)) - x    ' -1 olmalı
PRINT CDBL(x) - x         ' 0
```

İlk testte MIR ve JS ikinci satırı 0 verdi: CSNG yalnız etiket gibi kalıyordu. Codex düzeltmesi MIR'de F32 declared-type yolunu, JS'te Math.fround kullanır. Son kabul ölçümü aşağıdaki kanıt ekinde tutulur; ilk ham başarısız sonuç silinmez.

### Metin kabul ediyorlar mı?

| Yazım | Son ölçülen durum |
|---|---|
| CINT/CLNG/CSNG/CDBL("12") | Claude S738b ortak anlamsal ret; sayı okumak için VAL önerir |
| I8/U32/F64/BOOL/PTR("12") | Ortak skaler constructor politikası sayısal/Boolean/pointer ister; metin reddedilir |
| INT("-2.9") | Altı motorda anlamsal ret |
| FIX("2.9") | **Açık hata:** AST/MIR/JS 2, native adres sayısı, WASM metin tanıtıcısı verir |
| VAL("12abc") | 12; tasarlanmış önek okuma |

FIX için NUMERIC:1 kayıtlı olmasına rağmen bu politikanın bütün çağrılarda uygulanmaması ortak köktür. CINT ailesine gelen NOTTEXT kapısı bu açığı tek başına kapatmıyor. Claude'a aynı koordinasyon dosyasında bildirildi; onun CLAIM alanları üzerine ikinci değişiklik yapılmadı.

## 3. I8(), U32() ve bütün skaler tip ailesi

| Aile | Canonical tipler | Bildirim aliasları | Temsil/aralık |
|---|---|---|---|
| İşaretli | I8, I16, I32, I64 | BYTE/SBYTE; SHORT; INTEGER/LONG/INT; LONGINT/LONGLONG | -2^(n-1)..2^(n-1)-1 |
| İşaretsiz | U8, U16, U32, U64 | UBYTE; USHORT; UINTEGER/UINT/ULONG; ULONGINT/ULONGLONG | 0..2^n-1 |
| Binary float | F32, F64 | SINGLE/FLOAT; DOUBLE/DBL | Tek/çift duyarlık |
| Geniş/haricî float | F80, F128, BIGF, BIGD, BALL | EXTENDED/EXT; FLOAT128/QUAD; BIGFLOAT; BIGDECIMAL | Ayrı sağlayıcılar; aşağıdaki kütüphane bölümü |
| Mantıksal | BOOLEAN, BOOL | İkisi aynı canonical tip | Kullanıcı sayısal gösterimi TRUE=-1, FALSE=0 |
| Adres | PTR | POINTER/PVOID; ayrıca STRPTR/WSTRPTR/function/handle tipleri | Native adres/ömrü; web adresiyle eşit değil |

Alias listesi canonical bildirim çözümlemesidir; her aliasın constructor çağrısı her parser yolunda ayrıca test edilmiş değildir. Çalışan, açık yazım I8/U8/.../F64/BOOL biçimidir.

Bellek maliyeti de aileye göre değişir: native sabit genişlikli sayısal cast O(1) ve register/yuva işlemidir; büyük sayı oluşturucuları dinamik depo kullanır. STR/taban formatı çıktı metni ayırır; kopyanın ömrü S030 sahiplik kurallarına bağlıdır. VAL girdi öneki uzunluğuna göre tarama yapar; bir metin parse işlemiyle sabit-zaman bit cast aynı değildir. Collection dönüşümü O(n) yeni depo/eleman klonu üretebilir. JS BigInt ara değerleri kendi runtime tahsislerini kullanır; native ile aynı allocator maliyeti varsayılmaz. Benchmark veya tüm allocator ölçümü yapılmadı.

```basic
PRINT I8(255)         ' -1: alt 8 bit 11111111, işaretli yorum
PRINT U8(-2)          ' 254: alt 8 bit 11111110, işaretsiz yorum
PRINT U32(-1)         ' 4294967295; WASM mevcut testte -1 yazdı (açık fark)
PRINT I32(2.9)        ' 2
PRINT CINT(2.9)       ' 3
```

Kod karşılığı: interpreter `UXBInterpApplyDeclaredType` maskeler ve işaret genişletir; float→integer önce `UXBFloatTruncateIntegerBits` ile kesilir. Bu yardımcı NaN'ı ve [-2^63,2^64) dışını reddeder, sonra hedef genişliğine daraltır. Bu kontrolün tüm motorlardaki NaN/Inf/taşma davranışı aynı olduğu henüz kanıtlanmış değildir. JS Math.trunc→BigInt.asIntN/asUintN→Number; native typed yükleme/saklama; WASM i32 maske/trunc yolları vardır.

Kanıt: [canonical tipler ve kurallar](../../src/type_binding/type_rules.fbs), [integer kesme](../../src/common/float_integer_conversion.fbs), [yorumlayıcı değerleri](../../src/interpreter/common/interp_value.fbs), [JS cast](../../src/codegen/js/js_stmt_emit.fbs), [native cast](../../src/codegen/x64/mir_x64_emit_helpers.fbs).

## 4. Sayısal tipler arası örtük ve açık dönüşüm standardı

`UXBStep3TypeCanCoerce` ve `UXBStep3RequireImplicitAssignment` birlikte okunmalıdır: bir dönüşüme “mümkün” denmesi örtük atamaya izin verildiği anlamına gelmez.

| Kaynak → hedef | Mevcut anlamsal politika | Risk |
|---|---|---|
| Aynı tip | Örtük | Sağlayıcı kendi temsilini korumalı |
| Küçük integer → büyük integer | Örtük | Signed/unsigned alanı byte boyutuyla tamamen ifade edilemez |
| Büyük integer → küçük integer | Açık cast gerekir | Bitler atılır; mevcut scalar cast wrapping kullanır |
| Integer → float | Örtük | I64/U64→F64 2^53 üstünde hassasiyet kaybedebilir |
| F64→F32 | Örtük | Yuvarlama/hassasiyet kaybı vardır |
| Float → integer | Açık cast gerekir | I32(x) keser; CINT(x) yuvarlar |
| Boolean → integer | Örtük | TRUE sayısal -1, unsigned hedefte tüm bitler |
| Integer → Boolean | Açık cast gerekir | Sıfır false, sıfır dışı true |
| Enum → sayı / sayı → enum / farklı enum | Açık dönüşüm | Enum kimliği korunmalı; taban genişliğine daralır |

Signed/unsigned aynı byte boyutunda dönüşüm için mevcut temel kural ayrıca explicit istemiyor; bu “bütün değerler kayıpsız sığar” demek değildir. Örneğin U32 alanı I32'den farklıdır. Bu, standartlaştırma incelemesinde ayrı ele alınmalıdır.

İşlem tipi yükseltmesi de ayrı mekanizmadır: mevcut öncelik F128→F80→F64→F32→BALL→BIGD→BIGF→BIGINT→U64→I64→U32→I32. U8/U16 küçük işlemler I32'ye yükselir; U32 sonucu modulo2^32 sarar. Bu sırada F64'ün BIGINT/BIGD önünde olması büyük sayı hassasiyetinin otomatik korunacağı anlamına gelmez. Sayısal tür olarak tanınmak, ilgili motor sağlayıcısının varlığını kanıtlamaz.

```basic
DIM a AS I32 = 12
DIM b AS F64 = a              ' örtük
DIM c AS I8 = I8(a)           ' daraltma açık
DIM d AS I32 = I32(b)         ' kesme açık
DIM e AS I32 = CINT(b)        ' yuvarlama seçimi açık
```

## 5. STRING, WSTRING, Boolean, OBJECT, ANY, VARIANT ve diğer tipler

| Dönüşüm | Mevcut durum | Önerilen kullanım/neden |
|---|---|---|
| STRING→sayı | VAL; doğrudan skaler constructor reddedilir | Metin parse ile bit cast ayrılmalı |
| Sayı→STRING | STR | Biçimlendirme; binary dump değildir |
| STRING→STRING via STR | AST/MIR/native/JS `abc`; WASM mevcut testte 1310720 | WASM STR metin tanıtıcısını sayı sanıyor; açık hata |
| STRING→WSTRING | Temel type-rule örtük izin verir | Bu izin tek başına doğru UTF8→UTF16 dönüşümü kanıtı değildir |
| WSTRING→STRING | Temel type-rule açık dönüşüm ister | Encoding/bozuk girdi politikası gerekir |
| Sayı/pointer→BOOL | Constructor sayısal/Boolean/pointer kabul eder | 0 false, diğerleri true; metin `"false"` parse'ı yok |
| BOOL→sayı/metin | -1/0 temel kullanıcı standardı | İlk MIR CDBL/CSNG(TRUE)=+1 hatası bulundu; dar düzeltme ayrı doğrulanır |
| ANY/VARIANT/OBJECT↔tip | Temel coerce tablosu explicit bayrağıyla geniş izinler taşır | Bu bir tamamlanmış, checked boxing/unboxing sistemi kanıtı değil |
| Derived CLASS→base/uygulanan INTERFACE/OBJECT | Ayrı SemCanAssignClassType denetimi var | Gerçek kalıtım/implements uyumu kontrol edilir |
| OBJECT/base→derived | Ortak, her hedefte kanıtlı checked downcast gösterilmedi | INSTANCEOF testi tek başına cast değildir; adresi yeniden etiketlememek gerekir |
| NULL/NOTHING→referans | Pointer/object/class/interface/function-reference hedeflerine örtük | Integer/float/string yerine sessiz 0 yapmaya izin verilmez |
| ARRAY/LIST/DICT/SET | Ayrı depolar/handle'lar; kütüphane açık dönüşümleri var | Genel sayısal cast değildir; sıra/eleman tipi/kopya ömrü gerekir |
| TASK/TASKGROUP/MUTEX/FILE/DLL handle | Kaynak sahibi/runtime kimliği | Keyfî sayı/metin cast'iyle geçerli kaynak yaratılamaz |
| TYPE/UDT/UNION | Alan/layout ve kayıt semantiği | Aynı byte sayısında olması birbirine anlamsal dönüşüm sağlamaz |
| JS_OBJECT/WASM_EXTERNREF | Tanınan köprü tipleri | Bütün native tiplere otomatik cast veya tüm motorlarda aynı temsil kanıtlanmadı |

Önemli iç/dış ayrımı: interpreter'ın `UXBInterpApplyDeclaredType` yardımcısında string'i Val/ValInt ile okuyabilen iç yollar var. Kullanıcı `I32("12")` yazınca semantik kapı daha önce reddediyor. İç yardımcı gövdesini görmek, kamu dil yüzeyinin metin kabul ettiği anlamına gelmez. ANY/VARIANT'in STRING alanı ve tür etiketi de tam bir bütün-tip dönüşüm garantisi vermez.

**Mimari öneri — henüz yeni dil kararı değil:** her tip çiftini birbirine zorla çevirmeyelim. Numeric, metin parse/format, checked dinamik/nesne cast, encoding ve pointer reinterpret ayrı sözleşmeler olmalı. Nesne→sayı/pointer→nesne varsayılan olarak kapalı kalmalı; FFI'de açık yaşam süresi ve ABI gerekmeli. Collection dönüşümleri eleman bazında ve kopya/sahiplik tanımlı olmalı. Bu ayrım S-030 ömür/temizlik hedefiyle doğrudan ilişkilidir.

## 6. VAL tam olarak nasıl çalışıyor?

VAL metnin başındaki sayısal parçayı okur, F64 döndürür. Baştaki ASCII boşluklar atlanır. Ondalık işaret/nokta ve e/E/d/D üssü; ayrıca &H/&O/&B tabanı desteklenir. İlk uygun olmayan yerde durur. Hiç sayı yoksa 0. Radix biriktirme64 bit, sonuç işaretli yorumlanıp F64'e taşınır.

| Girdi | Sonuç |
|---|---:|
| `"12.5"` | 12.5 |
| `"12abc"` | 12 |
| `"abc"`, `""` | 0 |
| `"1d2"`, `"1e2"` | 100 |
| `"&H1F"`, `"&O37"`, `"&B11111"` | 31 |
| `"0x1F"` | 0; kaynak literalindeki 0x ile VAL parser'ı aynı değil |
| `"inf"`, `"nan"` | Kullanıcı K9 kararıyla 0 |
| `"&HFFFFFFFFFFFFFFFF"` | -1; unsigned U64 parse API'si değildir |

`VAL("abc")=0` ile `VAL("0")=0` ayırt edilemez. Bu yüzden VAL veri doğrulayan katı finansal/JSON parser yerine kullanılamaz. Tam metin tüketimi, parse başarısı ve taşma durumunu veren checked API ihtiyacı ayrı kaydedilmelidir. Böyle bir API'nin taslağı çalışan özellik diye yazılmadı.

```basic
DIM s AS STRING = "12.75kg"
PRINT VAL(s)           ' 12.75
PRINT I32(VAL(s))      ' 12
PRINT CINT(VAL(s))     ' 13
PRINT STR(VAL(s))      ' "12.75"
```

VALINT registry'de TYPE_I32/STRING:1/ALL yazıyor. Gerçek test altı motorun hepsinde uygulama/bağlantı hatası verdi. Native özel `__uxb_rt_val_i64` yardımcısının bulunması VALINT adlı kamu komutunun bağlı olduğunu göstermez. Kaynak: [native VAL parser](../../native/uxb_runtime/uxb_runtime_mir.cpp), [ortak interpreter K9 yardımcısı](../../src/common/uxb_val_text.fbs), [JS runtime](../../src/codegen/js/runtime/js_runtime_embedded_generated.fbs), [WASM runtime](../../src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs).

## 7. HEX/OCT/BIN/DEC: yazım, sayısal değer ve metin gösterimi

```basic
DIM a AS I32 = &H1F
DIM b AS I32 = 0x1F
DIM c AS I32 = &O37
DIM d AS I32 = 0o37
DIM e AS I32 = &B11111
DIM f AS I32 = 0b11111
DIM g AS I32 = %b11111
' Hepsi sayısal 31; bunlar STRING değil.
PRINT a + 1           ' 32
PRINT HEX(a)          ' STRING "1F"
PRINT OCT(a)          ' STRING "37"
PRINT BIN(a)          ' STRING "11111"
PRINT STR(a)          ' STRING "31": ondalık yazı
PRINT VAL("&H" + HEX(a))  ' 31, küçük ve pozitif örnekte round-trip
```

Literal önekleri lexer'da &H/&O/&B canonical biçimine getirilir; ham yazım JSON token raporunda saklanır. **HEX ayrı sayısal tip değildir.** 31 ile &H1F aynı büyüklüktür; hangi tabanda yazıldıkları ayrı veri tipi yaratmaz. Diğer sayısal tiplere normal I8/F64/... dönüşümü yapılır. HEX sonucu ise STRING olduğundan doğrudan I32(HEX(31)) kabul edilmez; uygun radix önekiyle VAL gerekir. F64 sonucu nedeniyle çok büyük tamsayılar için bu round-trip kayıpsız garanti değildir.

DEC adlı genel dönüşüm builtin'i bulunmadı. 31 zaten ondalık sayı literalidir; ondalık metin çıktısı STR(31). DEC/decimal tabanı, sabit ölçekli DECIMAL veri tipi ve BIGD birbirine karıştırılmamalıdır.

Negatif sayı gösterimi uyumsuz: HEX(-1) interpreter/native'de FFFFFFFFFFFFFFFF; JS'te -1. OCT/BIN için de aynı işaret/bit deseni ayrışması görüldü. WASM HEX çağrısında UXB_WASM_CALL_TARGET_UNBOUND veriyor; o test HEX'te kesildiği için OCT/BIN ayrı WASM çalıştı denemez. Kaynak eşlemelerinde bu aile için eksik bağlantı ayrıca incelenmelidir.

## 8. Karakter, byte ve metin encoding ailesi

ASC("A")=65, CHR(65)="A" canlı altı motor örneğinde aynı. Fakat ASC/CHR büyük kod noktaları için ortak Unicode standardı sayılmamalı: ASC(CHR(256)) AST'de CHR range error, MIR/native/WASM 0, JS256 verdi. MIR CHR kodu &255 maskeler; JS String.fromCharCode UTF16 code unit üretir. Uzak Unicode noktaları, NUL ve UTF8 byte/kod noktası ayrımı ayrı kabul testi gerektirir.

STRPTR/SADD metin parse etmez; buffer adresi/ABI köprüsüdür. CALL dönüş imzası STRPTR ise type-infer sonucu yönetilen STRING'e uyarlanır; PTR ise U64 olarak modellenir. Bu iki yolun aynı olduğu varsayılamaz. VARPTR değişken adresi, CODEPTR/LPTR kod adresi/işaretçi yüzeyidir; SIZEOF/OFFSETOF bilgi sorgusudur. CASTPTR işaretçi temsiliyle ilgilidir, güvenli string→integer değildir.

WSTRING CAPI köprüsünde UTF8→Windows wchar_t dönüşümü MultiByteToWideChar ile yapılır; bazı adaptörler MB_ERR_INVALID_CHARS kullanırken ONNX yolları farklıdır. Genel UTF8/16/32 aile standardı henüz tüm adaptörlerde aynı kanıtlanmadı. Genel CVI/MKI tarzı binary pack/unpack ailesi bu denetimde bulunmadı; CHR/ASC veya pointer cast bunun yerine geçirilmemeli.

## 9. Kütüphane tipleri ve onların kaynakları

| Tip/aile | Gerçek bulunan dönüşüm | Sınır |
|---|---|---|
| BIGI/BIGINT | GMP mpz metinden tabanlı parse/format; BIGINIT köprüsü | Core I64 cast'iyle aynı değil; doğrudan bütün-tip bridge yok |
| BIGF | MPFR metin→handle→metin; precision bit sayısı | F64 ara değer kullanılırsa büyük hassasiyet kaybolur |
| BIGD | MPFR ve ondalık-digit hassasiyet politikası | Kaynak açıkça fixed-scale finansal DECIMAL olmadığını söylüyor |
| BALL | Metinden midpoint, radius0; çıktı midpoint +/- radius | Kendi çıktısını aynı parser'a verme round-trip garantisi yok |
| F80/FP80 | Extended/long double;16 byte depo ve metin giriş/çıkışı | Exec bazı çağrıları BIGF precision80'e yönlendiriyor; aynı ABI değil |
| F128/FP128 | __float128/quadmath;16 byte ve metin giriş/çıkışı | Exec BIGF128 yönlendirmesiyle karıştırılmamalı |
| EXTFP | Haricî sayı aile yönlendirmesi | Tek concrete veri tipi varsayılmamalı |
| RATIONAL | FROM_I64 sözleşmesi, pay/payda I64, MIR TOSTRING | RATIONAL<T>/FROM_STRING/FROM_F64 veya native/JS/WASM desteği varsayılmaz |
| COMPLEX | ComplexCreate(real,imag); ComplexReal/Imaginary/Abs | Real seçmek açık projeksiyondur; otomatik scalar cast yapılmamalı |
| COLOR | ColorRGBA→packedU32; GetColor RGBA hex→internal packedU32 | Console COLOR veya taslak PALETTE/COLOR tipiyle aynı değil |
| Math buffers | uxmathcore_buffer_cast:10 scalar buffer tipi | I64/U64 dahil her şeyi double ara değerle çevirmesi kayıp riski |
| Collections | Split/Join, Stack/Queue/Deque/Dict/Set→List | O(n) yeni depo/klon; genel recursive generic cast değil |

RATIONAL descriptor'ın içinde wasm_provider/native_provider yazması çalışan sağlayıcı kanıtı değildir: provider registry bu örnekte yalnız MIR sağlayıcılarını kaydediyor. Ayrıca üretim descriptor status=package_search_test. Önceki Qwen'in “WASM OOP zaten çözülmüş” sonucu bu kanıtla savunulamaz.

Kütüphane kaynak incelemesinde ayrıca: MPFR header/implementation from_str dönüş tipi uyuşmazlığı; küçük format buffer'ında sessiz kesme; F80/F128 parse'in tam girdiyi doğrulamaması; BALL format/parse uyumsuzluğu; invalid collection handle'ın boş sonuca dönüşmesi görüldü. Bunlar **kaynak bulgusu**, bu tur ilgili DLL'lerde yürütülmüş test veya kapanış değildir.

Ayrıntılı dosya:satır kanıtları: [kütüphane denetimi](../../reports/type_conversion_20261106/LIBRARY_AUDIT.md). Üretim kaynakları libsx/, runtime_ext/, include/modules/, manifests/library_types/; yalnız test descriptor'ları üretim desteği sayılmaz.

## 10. JS ve WASM'a nasıl indirgeniyor?

| Dil değeri | JS yolu | Etkin WASM typed yolu |
|---|---|---|
| I8/I16/I32/U8/U16/U32 | Number; cast'te BigInt.asIntN/asUintN, sonra Number | i32; küçük tipler maske/işaret genişletme |
| I64/U64 | Pek çok yolda Number'a dönüyor; 2^53 üstü kayıpsız değil | Eski type emit i64 haritası var; etkin Carrier çoğunu i32 yapıyor; tam I64 paritesi yok |
| F32 | Math.fround ile tek duyarlık gereklidir | f32, demote/promote |
| F64 | Number | f64 |
| Boolean | Dil sayısal true=-1/false0 | i32 normalleştirme |
| STRING/WSTRING | JS string ve runtime/host köprüsü; native pointer değil | i32 metin handle/descriptor; UTF8 byte depolama |
| CLASS/ARRAY/collection | Runtime nesne/depo kimliği | Runtime/host handle/linear memory sözleşmesi |
| Pointer/haricî sayı/library type | Hedefe özgü provider gerekir | Aynı şekilde explicit host/provider gerekir |

WASM'da .wasm tipi destekleyebilir diye uXBasic emitter'ın o tipi eksiksiz kullandığı söylenemez. `UXBWasmType(I64)` i64 döndürse de `UXBWasmCarrier` yalnız F32/F64'ü ayırıp diğerlerini i32 yapıyor. U32(-1)'in -1 basılması bu ayrımın canlı örneğidir. JS'de de BigInt ara değerinin sonunda Number'a çevrilmesi tam64bit koruma değildir.

WASM float→integer i32.trunc_f64_s/u taşmada Wasm trap üretebilir; native aynı programda sarılmış/büyük değer verebilir. Ortak UXB tanı kodu/JSON hata bildirimi de bu sebeple tek tip olmuş sayılmaz. Hedef, lexer→parser→semantic→MIR→backend→runtime boyunca aynı sözleşme ve aynı açık hata sınıfıdır.

Kaynak: [JS cast](../../src/codegen/js/js_stmt_emit.fbs), [JS 64-bit sınırlama yorumu](../../src/codegen/js/js_expr_emit.fbs), [WASM carrier/convert](../../src/codegen/wasm/wasm_value_types.fbs), [WASM eski tip haritası](../../src/codegen/wasm/wasm_type_emit.fbs).

## 11. Açık sorunlar ve uygulama sırası

Denetim kimlikleri DON-01.. kullanılır; mevcut S numaralarıyla çakışmadan ortak sorun defterine bağlanır. Kapanan madde aynı satırda kanıtla güncellenir.

| Kimlik | Kök | Durum |
|---|---|---|
| DON-01 | CSNG F32 hassasiyeti MIR/JS | KAPANDI: compiler58, hassasiyet6/6 + float regresyon18/18 |
| DON-02 | Boolean→float MIR +1 / ortak -1 | KAPANDI: compiler58, Boolean6/6 + numeric20/20 |
| DON-03 | FIX(text) NUMERIC politikasından kaçıyor, adres/tanıtıcı sayı oluyor | KAPANDI: sonraki Claude S738/s738d ortak NOTTEXT ve DIM/REDIM kapısı; 9 Kasım belge uzlaştırması, özgün kabul 6 Kasım |
| DON-04 | INT/FIX/CINT/CLNG kayıt I32, fiilî genişlik/taşma ayrışıyor | Açık; mevcut davranışa gelişigüzel yeni64bit standardı verilmez |
| DON-05 | VALINT var diye kaydedilmiş, gerçek uygulama bağlı değil | Açık; genel registry/implementation doğrulaması gerekir |
| DON-06 | HEX/OCT/BIN negatif bit gösterimi JS; WASM bağlantı | Açık |
| DON-07 | WASM U32 signed yazdırma ve geniş tip carrier | Açık |
| DON-08 | CHR aralığı/Unicode anlamı motorlarda farklı | Açık |
| DON-09 | WASM STR(text) metin handle'ını yazdırıyor | Açık |
| DON-10 | ANY/VARIANT/OBJECT checked dönüşüm ve sahiplik matrisi | Tam uygulanmış sayılmaz; kaynak/ömür tasarımı gerekir |
| DON-11 | Kütüphane buffer cast ve parse/format/ABI kökleri | Kaynak bulguları; DLL testleri/kapanış yok |

17 Kasım 2026 ek kanıtı: DON-04/07 ile ilişkili geniş taşıyıcı bağımlılığı `tests/each_typed_20261116/integer_boolean.uxb` ile yeniden ölçüldü. AST/MIR/iki native tam büyük I64/U64 değerlerini korudu; JS 2^53 üzerini yuvarladı ve U64 maksimumu 0 yaptı; WASM büyük sabiti i32.const yazarak doğrulamada kaldı. I8/BOOLEAN bölümleri ayrıca kayıtta görülür; tüm fixture'ın başarısız olması bunların da başarısız olduğu anlamına gelmez. Eski DON-04, INT/FIX/CINT/CLNG dönüş genişliği kararı ayrı kalır; JS/WASM carrier düzeltmesi bu kararı kendiliğinden değiştirmez. Güncel ayrıntı ve aday kimliği [uygulama/kanıt raporunda](../../doc/tasarim/UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md); özgün DON-04/07 hâlâ açıktır.

Plana dönüş sırası korunur: V2→TUR16 sonrası BSS17→S030 ömür/FINALLY kapanış kapıları. CSNG/Boolean gibi kanıtlanmış dar ortak kökler diğer görevi ezmeden giderilir. Yeni isim/taşma/strict parser kararları mevcut kullanıcı kararları gibi yazılmaz. Sonrasında dönüşüm matrisinin bütün kaynak/hedef çiftleri, hata JSON'u ve library adapter testleri ele alınmalıdır. SLEEP/DATA-READ-RESTORE label/PALETTE kuyrukları unutulmaz fakat S030 kapanmış sayılarak öne alınmaz.

## 12. Ham kanıt ve güncellik

Ölçüm adayları: başlangıç Claude s738b (SHA rapor JSON'unda), native runtime codex15; S030 ayrı compiler57/runtime15/probe. `tests/type_conversion_audit`, `tests/type_conversion_edges`, `tests/type_conversion_boolean` kaynakları korunur. İlk F32 yazdırma testinde bilimsel gösterim farkı yanlış başarısızlık sayılmıştır; düzeltildi, hassasiyet farkını ölçen çıkarma testiyle tekrarlandı. İlk ham14/30 sonucu “16 gerçek compiler hatası” diye sunulmaz.

Ham JSON: build/type_conversion_audit_s738b/summary.json, build/type_conversion_precision2/summary.json, build/type_conversion_edges_s738b/summary.json, build/type_conversion_boolean_s738b/summary.json. Son düzeltmelerin test sonuçları ayrı SON_KANIT.md ve manifest içinde tutulur. Rapor kaynak tarihiyle okunmalı; canlı Claude/Codex ağacı gelişmeye devam ediyor. RAG hedef tasarımı ile ölçülmüş uygulama bilgisi ayrı etiketlenir.

**Son kabul:** compiler58/runtime15 ile CSNG6/6, Boolean6/6, numeric_model20/20, seçili float18/18, VAL18/18: dönüşüm/regresyon68/68. Ayrı S030 kabulü snapshot2/2, seçili CATCH15/15 (6 beklenen yakalanmayan hata dahil), native iptal/sahiplik6/6. Toplam91/91 motor hücresi; 85 normal çalışma ve6 beklenen hata. Runtime özel ABI7/7 ayrıca. Compiler57 geniş CATCH64/65; kalan MIR gorev_esz90sn, tek başına120sn zaman aşımı: yeniden tam65/65 koşusu iddia edilmez. Bunlar Windows adaylarıdır; diğer işletim sistemi/üretim hedeflerine genişletilmez. [Son kanıt](../../reports/type_conversion_20261106/SON_KANIT.md).

Ek ortak-kapı kabulü: Claude'un S738 CINT/CLNG/CSNG/CDBL metin reddi yeni compiler58 ile4vaka×6motor24/24 beklenen ret olarak ayrıca doğrulandı (`build/type_conversion_nottext58/summary.json`). Bu24 kontrol normal çalışma/özellik başarısı diye sayılmadı.
