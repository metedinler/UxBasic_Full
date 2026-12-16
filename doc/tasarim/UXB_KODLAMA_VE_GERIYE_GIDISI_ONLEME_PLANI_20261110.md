---
tarih: "2026-11-10"
tur: "Kodlama ve kabul planı"
durum: "İncelenebilir plan; üretim imalatı tamamlanmış değildir"
ai_uretimi: true
insan_dogrulamasi: "bekliyor"
---

# Kodlama ve geriye gidişi önleme planı

Bu plan, [kaynak/kod denetimindeki](UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md) DR01–DR15 maddelerini uygulama işlerine dönüştürür. Önceki V2 → TUR1–16 kalanları → BSS/TUR17 sonrası sırası korunur. **Genel S030 açıkken bağımsız S031/genel iterator paketine geçilmiş sayılmayacak.** Yeni dil geliştirmeleri kaybolmayacak; kendi önkoşullarıyla aynı izleme ağacında tutulacak.

Bu tur denetim ve plan yapılmıştır. Yeni üretim compiler/runtime düzeltmesi bu dosya yazılarak tamamlanmış olmaz. Sekiz programlık yeni taban 48 benzersiz motor hücresinde 40 doğru, 8 başarısızdır; bunların 3’ü sessiz yanlış, 5’i destek/host eksikliğidir. Olumsuz parser/semantic kapıları 6/6 beklenen ret verdi. İmalatın ilk dar doğruluk hedefi, bu üç sessiz hücreyi mevcut tip ve cleanup altyapısıyla düzeltmektir; ilgili kaynak ömrü çalışması S030 kapsamında denetlenir.

## 1. Değişmeden korunacak kurallar

1. Kararlı kullanıcı davranışı yalnız ortak yardımcıya taşındığı için değişmez. Hatalı davranışın düzeltilmesi ile onaylı yeni semantik açık ayrılır.
2. ARRAY’in ikinci EACH değişkeni gerçek indis; DICT’in ikincisi değer; LIST/SET/scalar listede ordinaldir. Hepsine aynı rol verilmez.
3. FOR scalar listesinde kaynak ifadeleri gövdeden önce birer kez; DO scalar listesinde sırası geldiğinde birer kez hesaplanır.
4. Mevcut DO koleksiyonunda başlangıç uzunluğu sabittir, öğe değerleri canlıdır. Büyüyen producer farklı capability olarak tasarlanır.
5. Mevcut FOR ARRAY değerleri başta kopyalamaz. Yeni snapshot hedefi eski davranışla açık geçiş olmadan karıştırılmaz.
6. Numeric cast, parse, format, checked dynamic cast ve pointer reinterpret ayrı işlemdir. Aynı hedef tip aynı işlemi ifade etmez.
7. Owned, borrowed, returned ve kaçan değer ayrılır. STRING/dizi/ERROR/iterator bütün normal, hata ve iptal yollarında doğru bırakılır.
8. RETURN rutin hedefini korur; BREAK erken biter ve ELSE çalışmaz. Dışa THROW/cancel/RETURN için sahte normal sonuç üretilmez.
9. Eksik backend/host kapısı gerçek destek olmadan kaldırılmaz. Açık ret, çalışan özellik kabulü değildir.
10. Her aday compiler/import-library/DLL hash’iyle tanımlanır. Yanlış runtime sonucu compiler kusuru diye kapatılmaz.

## 2. İş ağacı ve sıra

```text
P00 — kaynak/karar/aday/kanıt tabanı
  └─ P10 — S030 değer ömrü ve dar tipli taşıma düzeltmeleri
       ├─ P11 — AST scalar EACH tip kaybı
       ├─ P12 — legacy scalar EACH typed snapshot/yükleme
       └─ P13 — S030 kalan A3/B/C/D/E/S227 kapıları
            └─ G-S030 — genel kapanış kanıtı
                 ├─ eski alt kuyruk: SLEEP → DATA/RESTORE label → PALETTE/PAL
                 └─ P20 — S031/S034/S036 ve genel iterator/MemoryRef zemini
                      ├─ P30 — dönüşüm/parse/ANY/NONE/ERROR geçişi
                      ├─ P40 — değer döngüsü/MATCH ve control-flow
                      └─ P50 — AST/MIR kimlik ve metadata sadeleştirmesi
                           └─ P60 — tek PP etkileri ve META imalatı
                                └─ P70 — generic/lambda/stream/async/PIPE/kontrat/TABLE
```

Bu şema her büyük paketin bitmesini bekleyen tek bir aylarca süren PR anlamına gelmez. Her paketin bağımsız, ölçülen alt teslimi vardır. S030 içindeki tipli geçici/cleanup ile ortak olan P11/P12 dar düzeltmesi ayrı adayda ele alınabilir; bunu S031 yeni iterator özelliği veya genel S030 kapanışı diye adlandırmayız. Bağımsız tasarım ayrıntıları belgeye işlenebilir, fakat karar/ABI kapısı geçilmeden kamu syntax’ı yayımlanmaz.

PP A/B kaldırma ve canonical MIR paylaşımının yapılmış kısmı yeniden yapılacak iş olarak açılmaz. Eski Yama Paketi 2=PALETTE ile BSS Paket 2=S031/S034/S036 numarası karıştırılmaz. SLEEP/DATA/PALETTE sırası yeni büyük özellikler arasında unutulmayacak ayrı eski alt kuyruktur.

## 3. P00 — tabanı ve kanıtı dondur

**Girdi:** mevcut s739b/runtime 15; canlı çalışma ağacı; S030 kapanış matrisi; bu denetimin 8 olumlu+3 olumsuz fixture’ı; son kullanıcı kararları.

**İşler:**

- `DURUM`, karar/soru ve sorun kayıtlarının sonunu oku; başka canlı ajanın durumunu ve son dokunduğu dosyaları kontrol et.
- İlgili kaynak dosyalarının SHA-256’larını, compiler/runtime/import library kimliklerini ve etkin ortam değişkenlerini kaydet. Ana launcher’a aday binary yazma.
- Son kullanıcı kararını, eski davranışı, kabul edilmiş hedefi ve ayrıntısı açık öneriyi ayrı satırlara bağla.
- Denetim fixture’larını tekrar koş; compiler/runtime karışmasını önleyen açık `UXB_NATIVE_RUNTIME_DIR` kullan.
- Bilinen destek eksiklerini “pozitif oracle yanlışmış” diye ret oracle’ına dönüştürme; ürün açığını görünür tut.

**Çıktı:** bu klasörün kanıt alt dizininde source/binary manifesti; gerçek komut/exit/çıktı; sorun maddesine bağlı başlangıç tablosu.

**Kabul:**48 pozitif hücrenin hangilerinin başarısız olduğu aday/runtime ile yeniden açıklanabilir; yanlış runtime native VAL sapması tekrar ürün bugı diye kaydedilmez. Bu taban kabulü ürünün tamamlandığı anlamına gelmez.

## 4. P11 — AST scalar EACH’i tipli değerle çalıştır

**Kapatılacak kök:** DR04/DR05; mevcut S107 ve ilgili EACH kayıtlarına bağlı doğruluk alt işi. Yeni kamu tip veya komut eklenmez.

### 4.1 Kaynak dosyaları

| Dosya | İş |
|---|---|
| `src/runtime/exec/exec_stmt_flow.fbs` | ExecRunForEachStmt ve ExecRunDoEachStmt scalar fallback; snapshot ve binding |
| `src/runtime/exec/exec_state_value_utils.fbs` | Mevcut ExecValueInit/ExecSetVarValue/ExecApplyDeclaredType semantiğini yeniden kullan |
| `src/runtime/memory_exec.fbs` | ExecEvalExpression ve geçici/argüman snapshot ömrüyle entegrasyon |
| `src/runtime/exec/exec_types.fbs` | Mevcut ExecValue taşıyıcısının gereken alanları; yeni genel public tip yok |
| `tests/design_review_20261109` ve iterator paketleri | Repro ve anlam/ömür regresyonları |

Bu listede bir yardımcıyı kullanmak için mutlaka dosyasını değiştirmek gerekmez. Mevcut helper yeterliyse gövdesi korunur. Private include/declare sırası FreeBASIC wrapper’ında doğrulanır.

### 4.2 Algoritma

Mevcut `feValues As Integer` yaklaşımını kaldırıp **tipli ExecValue snapshot** kullan. Her kaynak ifadesini mevcut typed evaluator ile bir kez hesapla. FOR bütün değerleri gövdeden önce yakalar; DO yalnız o turdaki ifadeyi yakalar. Kaynak değerini hedef döngü değişkenine bağlarken declared-type normalleştirmesi kullan; F32/F64, signed/unsigned ve BOOLEAN bilgisini kaybetme.

Kavramsal sıra; son kaynak patch’i değildir:

```text
FOR scalar liste:
  kaynak ifadeleri için tipli değerleri sırayla bir kez yakala
  her değer için:
    tipli hedef bağlama
    gövdeyi çalıştır
    kontrol aktarımını tüket
  bütün yakalanan owner/geçicileri bırak

DO scalar liste:
  her ifadenin sırası gelince:
    tipli değeri bir kez hesapla
    tipli hedef bağlama
    gövdeyi çalıştır
    o adımın geçicisini bırak
```

STRING literal’in bu scalar yolda gerçek metni korunmalı. Sadece literal’i character-iterator yoluna iterek sonucu değiştirme. `ExecSetVarValue` depolama kapasitesi veya type normalleştirme hatasının sessiz kalmadığı da kontrol edilmeli; var olan değişken hatası üst çağrıya taşınmalıdır.

### 4.3 Sahiplik ve yan etki

Eval sırasında yordam çağrısı varsa sonuç, sonraki kaynak ifadesi hesaplanırken kaybolmamalı. ExecValue’nun STRING alanının FreeBASIC kopyalama davranışı ile uXBasic managed handle sahipliği aynı kabul edilmez. ARRAY/CLASS/collection gibi ownerlı payload varsa mevcut copy/retain/drop kuralı açık izlenir. Hedefe atanan borrowed değeri fazladan free etme.

Başlangıçta bütün FOR ifadeleri hesaplanırken üçüncü ifade hata verirse ilk iki geçici temizlenir; gövde başlamaz. DO ikinci ifade hata verirse birinci gövdenin görünür yan etkisi geri alınmaz; buna rağmen ownerlar temizlenir. RETURN/THROW/cancel ve CONTINUE cleanup’ı aynı ortak çıkış düzenini kullanır.

### 4.4 Kabul

- F64 scalar 1.25/2.75 AST’de aynen korunur; STRING literalabtek öğe olur.
- FOR 10/15/30 ve DO 10/105/120 tarihsel sırası değişmez.
- F32 rounding, I64/U64 uç değerleri, BOOLEAN, NUL içeren STRING ve iç içe çağrı sonuçları tipli taşınır.
- Kaynak ifade çağrı sayıları tam birer; FOR capture zamanı ile DO capture zamanı farklı kalır.
- Başlangıç hatası, gövde THROW, RETURN, BREAK/EXIT, CONTINUE ve çalışan cancelda geçici owner farkı 0 olur. Sayısal ve STRING metriği ayrı kaydedilir.
- ARRAY/DICT/LIST özel yollarının ikinci değişken rolü ve mevcut snapshot/live davranışı değişmez.

## 5. P12 — AST-x64 scalar EACH’in typed snapshot’ı

**Kapatılacak kök:** DR04 legacy float bozulması. Mevcut legacy destek retlerini kaldırmak bu alt işin kapsamı değildir.

### 5.1 Kaynak ve yapılacak değişiklik

`src/codegen/x64/code_generator.fbs`: X64EmitForEachStmt/X64EmitDoEachStmt; source expression type çözümleme, snapshot slot tahsisi, typed store/load. Mevcut `X64TryGetVarType`, `X64TypeToFloatKind`, `X64EmitExprToXmm0As`, `X64EmitStoreXmm0ToFloatVarAs` ve ilgili typed helper’lar incelenerek kullanılır. Sadece her şeye RAX üzerinden integer dönüşümü uygulayan yol genişletilmez.

FOR snapshot yuvasına kaynak tipini yaz. F32/F64 için XMM temsilini doğru genişlikte sakla; döngü hedefi farklı numeric tipteyse ortak conversion standardını uygula. Snapshot tipi ile hedef tipi aynı varsayılmasın. STRING için owned slot/prolog/epilog düzenini mevcut S030 cleanup’ına bağla. Her iterasyonda gereksiz heap numeric kutusu üretme.

DO her ifade için aynı typed yükleme/binding’i sırası geldiğinde yapar. CONTINUE etiketi temizliği atlamamalı; RETURN/THROW/cancel ortak çıkışı kullanmalı. Döngü içinde label/FINALLY varsa gövde çoğaltılarak duplicate label üretilmez.

### 5.2 Kabul

- scalar_floatlegacyçıktısı 1.25/2.75 olur; ham IEEE/integer bit karışması kalmaz.
- scalar_timing, array_index, array_mutation ve string_literal mevcut doğru legacy sonuçları korunur.
- F32/F64 kaynak ve hedef kombinasyonları, numeric function sonucu, I64/U64, STRING/NUL ve iç içe çağrı çalışır.
- Legacy LIST/DICT desteklenmiyorsa açık ret devam eder; bunu başarılı dolaşım diye sayma.
- Native kaynak değiştiği için ilgili geniş numeric/flow/string/exception paketleri ve gerekli tam model regresyonu yeni aday/runtime çiftiyle çalıştırılır.8 Kasım 4705/4705 logu yeni adayın sonucu değildir.

**P11/P12 dar sonuç hedefi:** bu fixture tabanında üç sessiz yanlış hücre düzelir;40/48 başlangıç sonucu en az 43/48 gerçek çalışma seviyesine gelir. Kalan beş destek eksiği görünür kalır. “43/48 oldu, genel parite tamam” denmez.

**17 Kasım uygulama durumu:** dar hedef gerçek43/48 ile elde edildi. Typed float/STRING/akış/recursive dört program24/24, native sahiplik9/9; geniş integer ek testi4/6, JS/WASM taşıyıcı borcu açık. Son ortak aday1c265061... ve DLL/import-library hashleri [uygulama raporunda](UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md). Tam model72paket koşusu sürüyor; ilk iki yük kaynaklı120sn timeout, ayrı55.922/52.484sn doğru tekrarıyla birlikte raporlanır. Geniş integer ve tam regresyon kapıları tamamlanmadan P11/P12 tam kapanışı verilmez. P13'ün üç küçük ortak kökü yeni kaynak denetimiyle hazırlandı; tamamlanmış CLASS/FFI/worker imalatı sayılmaz.

## 6. P13 — S030 genel kapanışı

Bu plan yeni özellikler nedeniyle S030’u arka plana bırakmaz. P11/P12 geçici değer taşımasının ömür denetimi bu üst işin bir parçasıdır; diğer A 3/B/C/D/Ekapıları ayrıca tamamlanır.

| Kapı | Uygulama konusu | Başlangıç kaynakları / doğrulama |
|---|---|---|
| A 3 kalan | Kaçan değer, imported MIR, geçici owner ve pending error | MIR lifetime/cleanup geçişleri, iki native epilog, importer/exporter metadata |
| B | CLASS owner/pin/generation, alias/DELETE/slot reuse | Layout/CLASS lowering, native object registry, Model D kilidi ile yaşam pin’ini ayır |
| C | Constructor/destructor ve kısmi kurulum | Başarısız ctor, kurulan taban/alanların ters yıkımı, destructor tek kazanan |
| D | FFI ve callback/resource ömrü | CALL imza, borrowed/owned dönüş, DLL kapama ve callback/thread-affinity |
| E | JS/WASM/webworker owner ve hata aktarımı | Worker sınırı, host resource release, hata JSON’u ve iptal |
| S227 | Gerçek kayıt sonucu ve escape | Owned return uygulanana kadar mevcut ortak açık ret korunur |

Doğru kaynak adresi her dilimde canlı sembolle doğrulanacak; bu tabloda bütün modüller bulunmuş/bitmiş sayılmıyor. `S030_KAPANIS_MATRISI_20261105.md` özgün kapıların ana izleme kaydıdır.

### Kapanış kanıtı

Normal çağrı, erken RETURN, THROW, yeniden THROW, iç içe FINALLY, cleanup sırasında ikinci hata, task cancel, borrowed argüman, iki worker, slot reuse ve FFI callback programları ayrı ölçülür. STRING payload baytı, numeric dış blok, snapshot ve nesne/pin/generation sayaçları farklı metriklerdir; biri 0 oldu diye hepsi 0 sayılmaz. Tepe bellek ve RSS ayrı ölçülür.

S734 mark/save_into/discardveS 735 shared FINALLYkapıları yeniden bozulmayacak. Eski canlı snapshot’ları kapasiteyi azaltmak için silmek yok. Runtime ABI değişirse binary/import library/DLL üçlüsü aynı adayla dağıtılır. Kalan kapıların hepsi karşılanmadan genel S030 kapandı yazılmaz.

## 7. P20 — genel iterator ve bellek zemini

**Önkoşul:** S030 kapsamının ilgili yaşam/pin/kaçış kapıları ve ana sıradaki S031/S034/S036 ele alınır. Bu bölüm yeni iterator zemininin planıdır; mevcut kaynak davranışını sessiz değiştirmez.

### 7.1 Descriptor ve capability

`src/common/iterator_contract.fbs` bugün ağırlıkla kind/method sabitleri içeriyor. Tam descriptor ve verifier burada varmış gibi davranma. `type_storage_contract.fbs` de tek başına sadece forward declarationdır; gerçek `UXBStep3StorageType` type_rulesiçindedir. Yeni ikinci depolama otoritesi yaratma.

Descriptor’da gereken bilgiler: kaynak tipi, element tipi, öğe stride/rank/lower bounds, ikinci binding rolü, başlangıç/live uzunluk politikası, snapshot politikası, owner/borrow lease, mutation epoch, reopen/one-shotve target capability. Bunlar source object/provider’ın gerçek yeteneklerine bağlanır; her kaynak için bütün alanların maliyeti aynı değildir.

### 7.2 Operasyonlar ve cleanup

ITER_CREATE/NEXT/CLOSE yolu özel ARRAY/STRING/LIST/DICT/SET lowering’lerini aşamalı ortaklaştırır. NEXT sonucu item/end/error ayrılır; hata normal son olmaz. CLOSE normal, erken çıkış, THROW, RETURN ve cancelda tam bir kez; partial createfail’de açılmış kaynaklar ters sırayla kapanır. İdempotent Closekuralı ikinci çağrıya güvenli olmalı fakat gerçek lifecycleaynı kaynağı iki kez bırakmamalı.

CHAIN kaynakları gerektiğinde açar. ZIP varsayılan kısa kaynak sonunda biter; STRICT uzunluk farkı hatadır. Genel kullanıcı iterator/MAGICITERmanifesti gerçek provider’a bağlanır. Sadece MAGIC başlığını parse etmek kabul değildir.

### 7.3 Mevcut destek açıkları

Bu denetimde legacy LIST/DICT açık ret; JS DICTKEYAThostbağı yok; WASM LIST_NEW/DICT_NEWbağı yok. Kaynak/type/bindplan ve runtimehedefi birlikte tamamlanmalı. Bir ALLetiketi ekleyip kapıyı kaldırmak çözüm değildir. Her provider’ın eleman tipi, STRING/copy/drop vehata semantiği aynı fixture’la ölçülür.

Mevcut dizi indis rolü ve ARRAY 10/99 çıktısı korunur veya onaylı yeni snapshot geçişinde açıkça değişir. Bu karar tamamlanmadan bütün FOR kaynaklarına O(n)snapshot uygulanmaz. RAMkabulü cursor, snapshot bytes ve owner holdayrı metriklerle yapılır.

**Kabul:** mevcut 8 programın 48/48 gerçek çalışması hedeflenir; daha geniş iterator kabulü boş kaynak, keyfî alt indis, mutasyon, typed collection, kaynak ifadesi, Unicode/NUL, partial open, Closehatası ve taskcancelile tamamlanır.48/48 tek başına bütün genel iterator kapsamı değildir.

## 8. P30 — dönüşüm, parse ve yokluk/hata geçişi

### 8.1 Tek işlem şeması

Her dönüşüm için kaynak/hedef canonical tip, işlem sınıfı, rounding mode, overflow/invalidpolitikası, runtime maliyeti, owner etkisi, target provider ve tanı kaydı tutulur. Ad eşlemesi tek semantik işlem anlamına gelmez: INTfloor, I32 truncate, CINT nearestayrı kalır.

Başlangıç dosyaları: `type_builtin_registry.fbs`, `type_infer_expr.fbs`, `type_rules.fbs`, `float_integer_conversion.fbs`, AST ExecApplyDeclaredType, MIR declared-type uygulaması, native/JS/WASMconversion yolları. Parser’daki çalışan arity denetimi korunur; ikinci kopya yazılmaz. DIM/REDIMvecompile-time bağlamlar ortak type-check kapsamına açık kuralla alınır; S740 kararı uygulanmadan kesme/ret seçilmez.

### 8.2 Parse ve VAL

Esnek prefix VALile strict typed Parseayrı sözleşme, ortak lexer/radix/range çekirdeği kullanır. I64/U64 rakamları F64 ara değere uğramaz. F32 parse hedef precision’a göre tanımlanır. Whitespace, locale, NUL, radix, suffix, taşma ve kaynak bütçesi hata kodları ayrı olur.

Son kullanıcı yönündeki başarısız numeric=NAN uygulanacak; bugünkü VAL abc=0 tabanı yeni hedef sanılmayacak. Eski VALINT ghostkaydı son yönle kaldırma/ret/help/MIR ithal sürüm sürecine alınır; CASTPTR ayrı gerekli işlev olarak korunur. Downloadsreferans C/FBparserdosyası strict VAL/radix/locale açıkları giderilmeden üretime kopyalanmaz.

### 8.3 Canonical tip ve isim eşlemesi

ANY/VARIANT birleşimi, NONE/nullve BOOLEAN kamu adları için public spelling→canonical identity→layout/owner→ABI→JSON eşlemesi yazılır. Runtime ERROR valueile compiler TYPE_ERROR sentinel ayrı internal kimlikte kalır. FUNCPTR çağrı imzası, DLLHANDLE resourceömrü, FILE kanal I 32 ileinternal 8 byte handle ayrımı çözülür.

Alt çizgi kuralı dış C/Win 32 DLLsembollerine otomatik uygulanmaz. Eski kayıtlı isimlerin kaldırılması kullanıcı kararıyla sürüm/geçiş raporunda görünür olur; bu plan ayrıca yeni aliasadları icat etmez.

### 8.4 Açık karar kapıları

N temsilinin sentinel/gölge/büyük payload seçimi, ISANY anlamı, CHECK birikim/ilk hata/görev geçişi, ERROR alanları ve NONE taşıyan STRING modeli somut seçenek/örnekle kapanmalı. Bu kapılar bağımsız doğruluk düzeltmelerini durdurmaz; fakat temsili belirlenmemiş N ailesi kamu ABI’sine gömülmez.

**Kabul:** numeric pair/yuvarlama/range, NAN/NONE ayrımı, parsepartial/fullgirdi, I64/U64 uçlar, ERROR copy/rethrow/cancelve aynı tanı JSON’u bütün motorlarda ölçülür. Parse(Format(x))eşliği bit eşitliğiyle aynı sayılmaz; NaN,-0,precision,BALLayrıntıları açık olmalı.

## 9. P40 — değer döngüsü, MATCH ve kontrol sonucu

Kaynaklar: parser_expr/flow/dispatch, AST contract/node kayıtları, type-infer/semanticgate, mir_lower_expr/stmt, loopcontext, mir_exc_pass, iki native emitter, JS/WASMflowruntime.

1. Deyim ve ifade WHILE bağlamı AST’de ayrılır; gramer baştan tamamlanır. LET/parantez zorunluluğu kullanıcı adına eklenmez.
2. BREAK erkençıkış, BREAKVALUE, normal ELSE sonucu, CONTINUE target, RETURN/THROW/cancelcompletiontürleri açık gösterilir.
3. Sonuç yolu veri akışı doğrulaması: normal yollar değer verir; ani dışa aktarım sahte 0 üretmez. Uyuşmayan I32/STRING gizli ANY yapılmaz.
4. Etiket hedefi scope/routine/task sınırlarıyla çözülür. ELSELETiçinden dışa etiketli aktarım ayrıntısı kapanmadan geniş izin verilmez.
5. Result/Optiontag ve payload copy/drop; MATCH closedvariants/exhaustivenessveWHILELETbindingscopeortak zemine bağlanır.
6. Sonuç geçicisi localcleanup’tan önce hedefe taşınır; FINALLY/iteratorcloseveowner-scopejoinatlanmaz.

**Kabul:** başlangıçfalse, doğalfalse, BREAKVALUE 20, ELSE 0, eksik sonuç, yanlış tip, nestedlambda RETURN, etiketli dış çıkış, NULSTRINGsonuç, THROW/cancel, cleanupikincihata; her hedefte değer/tür/hata/yan etki/sahiplik aynı olmalı.

## 10. P50 — AST-x64 ve MIR düzeni

Önce dar semantic helper’lar ve CodegenContext içindeki kaynak/diagnostic/cleanupdurumu düzenlenir. String karşılaştırmalarını ölçmeden bütün sistemi tek seferde enum’a çevirme.

AST node kind, MIR opcode, canonicaltypeve servicekimliği ayrı domain’lerde sürümlenir; ortak metadata tablosu bunları ilişkilendirir. Eski metin JSON alanları ve importer’lar doğrulamalı adapter’dan geçer. Internal enumordinal dış ABI olmaz. Kaynak location, owner/borrowed, tryTarget, cancelTarget, finallyDepth, stmtSeqve FFImetadata korunur.

`gX64LastEmitNode` context’e taşınabilir; bunun tek başına tüm compiler’ı reentrant yapmadığı belgelenir. S 159 L/S 160 L/S 167 Lret kapıları gerçek destek testleri geçmeden silinmez. Include yerleri sırf estetik için değiştirilmez; FreeBASICdeclare/implementation sırası korunur.

Canonical JSON/yorumlayıcı paylaşımı yapılmış tabandır; tam semantic/canonical birleşim açık. Her küçük göçte eski ve yeni artifact/çıktı/tanı/ownership karşılaştırılır. Farkı normalize ederek ABI veyaopcode değişimini saklama.

## 11. Eski terminal/veri kuyruğu

Bu işlerin konumu üst plandaki eski alt sırayla korunur; yeni META özellikleri nedeniyle kaybolmaz.

| İş | Kaynak/bağlantı | Kabul |
|---|---|---|
| Gerçek SLEEP | Ortak saat, task bekleme, native OS, JS/WASMhost | Birim/0/negatif/iptal,CPUvegecikme; busywaitgerçek sleep sayılmaz |
| DATA/READ/RESTORE label | Contextual parser, modül sabit tablosu, typed READ | Etiket giriş noktası, akış devamı, range/type/exhausted,modül/task sınırı |
| Veri ayraçları | Lexer/parser/type/literal lowering | Hedef tip, shape,duplicatekey,evaluationonce,partialcleanup |
| PALETTE/PAL | IOparser, service registry, host palette provider | Index 0/255,RGB paketleme,range hata,PAL readback,gerçek host etkisi |
| COLOR uyumu | Legacy 16 index,ANSI 256 vegraphicRGBAayrımı | Eski renk anlamı ve output/context ömrü |
| CSRLIN/POS | Konsol durumu,PRINT/LOCATE/CLS/fileoutput |1-basedmantıksal konum,CR/LF/TAB/BS/NUL; fiziksel hücre farkı görünür |

PALETTE hedefi için yalnız mevcut ANSIyazıcısına isim vermek yeterli değil. `uxterminal` uzun satır kesme ve hata iletimi de kütüphane işi olarak izlenir. Grafik COLOR ilekonsol COLORaynıcanonical tip varsayılmaz. Hatalı kanalın clamp/wrap/errorpolitikası açıkleşmeden üç yol tek helper’a bağlanmaz.

## 12. P60 — META ve P70 ileri özellikler

META önce mevcut 124 PP başlığının gerçek argüman/faz/etki/targetmatrisini tamamlar.37 yeni ad için implementasyon yokluğu korunur. MetaSession,PP_RUN typed sonuç, origin/dependency ve gerçek consumer’lar kurulur; sonra typed QUERY,source/unit/artifactüretim,transaction/pass/cache/check/compareileri adımları gelir.

Yapılmış PP A/B/CLI kaldırma tekrarlanmaz. REM yorumlarıaktifblokdışında kod hâline getirilmez; unknownaktifkomut,phase, budget,cycle,stale-refvepatchconflictaçık tanıdır. PP_RUN açıklamasındaki eski 125 sayısı normalize kullanım metninde 124 olarak düzeltilir; raw tarihsel kaynak saklanır.

Generic/lambda/stream/async/PIPE/kontrat/TABLEaynı tip, owner ve control-flow temeli üstünde ilerler. Capture escape, one-shot stream, TASKGROUP join/cancel, kontrat saflığı, OLD snapshot vequery schema/NONE/SORT sözleşmeleri bağımsız testlere bağlanır. RATIONALdescriptor’daki provider adıWASM/native OOPtamamkanıtı değildir.23 paradigma kapsamı korunur;23 ayrı runtime yazılmaz.

## 13. Teslim, ölçüm ve kapatma düzeni

Her imalat dilimi şu bilgileri aynı özgün sorun maddesine yazar:

- Somut tetikleyici program; beklenen ve düzeltme öncesi gerçek sonuç.
- Değişen dosya/fonksiyon; ortak kök ve neden bu katmanda çözüldüğü.
- Compiler/runtime/importlib/source hash; çalışan gerçek komut, exit/stdout/stderr ve JSON tanı.
- Olumlu çalışma, beklenen ret, timeout ve desteksiz hedef sayıları ayrı.
- Owned/borrowed/copy/drop/escape/cleanup ölçümleri; ölçülmemiş RAM ve performans garantisi yok.
- Önceki plan adımı ve yeni durum; dar alt iş kapandı diye üst S030 kapandı yazılmaz.

İlgili dar testler geçince kaynak etkisine uygun model/regresyon paketleri çalıştırılır. Yeni kaynak/backend değişikliği varsa eski temiz log yeni kanıt sayılamaz. Kanıt geçmeden varsayılan launcher/dağıtım adayına yükseltme yapılmaz.

## 14. İlk kodlama dilimi için hazır görev

**Görev:** P00 tabanını kontrol et; S030 değer ömrü sırasına bağlı P11/P12 dar EACH tip kaybını gider. Eski kaynakların dondurulmuş davranışını koru. Mevcut tipli değerlendirme ve saklama yardımcılarını kullanarak AST ve eski AST-x64 motorunu düzelt; STRING geçicisinin bütün çıkışlarını S030 temizliğine bağla. Bu dilim yeni syntax, N tipi veya genel iterator ABI eklemez.

**Bitti ölçütü:** `scalar_float` ve `string_literal` için düşen üç hücre doğru; `scalar_timing`, `array_index`, `array_mutation`, `val_legacy` beklenenleri korunmuş olmalı. DO için F64/STRING ve sahipli hata/iptal testleri eklenmeli; native ABI çifti açıkça kaydedilmeli; gerekli geniş regresyonlar geçmeli. S135 alt kaydı, ilgili S107/S044 kapsam notları ve S030 ömür kayıtları kanıtla güncellenmeli. Kalan beş LIST/DICT destek eksiği açık kalır. Ardından P13/S030 kalanları ve ana sıradaki kuyruk sürdürülür.

Bu görev tanımı bir uygulama tamamlanma iddiası veya kullanıcı adına yeni bir dil kararı değildir. Çalışma sırasında yeni anlam/ABI seçimi gerektiren nokta çıkarsa somut örnek ve seçenekle kayda alınır; karar beklemeyen test/hata giderme işi sürdürülebilir.
