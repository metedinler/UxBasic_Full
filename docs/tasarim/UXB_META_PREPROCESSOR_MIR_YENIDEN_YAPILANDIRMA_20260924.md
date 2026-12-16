# uXBasic Birleşik Önişlemci + REM Meta + MIR Sistemi

Kaynak temeli: `uxb(23.09)(1).zip` (23.09.2026 kaynak ağacı)

## 1. Kaynak koddan çıkan kesin sonuç

Mevcut A/B ayrımı artık gerçek mimariyi doğru anlatmıyor. `preprocess_selector.fbs` A'yı varsayılan, B'yi seçilebilir küme olarak tutuyor; ancak `preprocess_engine.fbs` içinde B aktif olduğunda önce yalnızca `UXBPreHandleWebManifestDirective()` deneniyor, ardından aynı ortak `Select Case` yine çalışıyor. Dolayısıyla B ayrı bir önişlemci değildir; gerçekte ortak komut kümesine eklenen web/manifest komutlarıdır.

Bunun doğrudan sonucu: `%%FOREACH`, `%%FOR`, `%%IF`, `%%DEFINE`, `%%SET` vb. B seçiliyken de çalışır. `%%FOREACH` ana tarayıcıda A/B kontrolünün dışında uygulanmıştır. Buna karşılık `BUNDLE_NAME`, `API_ENDPOINT`, `GEN_FILE`, `HOST_IMPORT` gibi komutlar A modunda yapay olarak `META_NEEDS_PP_B` ile engellenmektedir. Bu asimetri artık yarardan çok kafa karıştırmaktadır.

Ayrıca blok taramada ikinci bir tarihsel katman oluşmuştur. Genel `UXBPreTryScanKnownBlock()` yalnız B aktifken çağrılır; fakat aynı kaynakta JS/WAT/WASM_HOST_JS/HTML/CSS için ayrıca elle yazılmış blok tarayıcıları vardır. JSON/MD/TEMPLATE/SECTION/GEN_BLOCK genel tarayıcıya bağlıyken bazı diğer bloklar iki ayrı yoldan ele alınmaktadır. Bu yapı sadeleştirilmelidir.

`preprocess_parser.fbs` içindeki `UXBPreParseIsUnimplementedCanonicalDirective()` hâlâ `EMBEDBASE64`, `GEN_BLOCK`, `GEN_END` komutlarını uygulanmamış saymaktadır. Oysa 23.09 kaynakta `EMBEDBASE64` için gerçek işleyici, `GEN_BLOCK/GEN_END` için de blok tarayıcı desteği vardır. Bu liste güncel değildir.

## 2. Karar: A/B komut kümeleri kaldırılmalı, önişlemci tekleştirilmeli

Kanonik model:

```text
                    HAM .UXB KAYNAK
                          |
                  Birleşik %% önişlemci
                          |
      DEFINE / IF / FOREACH / TEMPLATE / ASSET / WEB / GEN / ...
                          |
                    expandedSource
```

Bütün mevcut `%%` komutları aynı komut uzayında çalışmalıdır. **20 Ekim son kullanıcı kararı:** `%%PP A/B` kaldırılır; uyumluluk no-op kabulü yapılmaz. Aşağıdaki eski uyumluluk örnekleri yürürlükten kalkmıştır.

Geçiş davranışı:

```basic
' PP seçimi yazılmaz; eski %%PP A/B kaldırılır
```

Kaldırılan girişler için açık hata üretilir; bilgi/uyarı ile kabul edilmez.
Eski `PREPROCESSOR_PP_DEPRECATED_NO_EFFECT` no-op tanısı bu hedefte kullanılmaz.

`--pp A` / `--pp B` ve `--preprocessor A|B` CLI seçenekleri parser ve help dahil tamamen kaldırılır (20 Ekim son kullanıcı kararı).

## 3. PP seçicisi dışındaki mevcut %% komutları korunur

Ham `%%` söz dizimi önişlemci dilidir ve parser/AST/MIR'den önce çalışır:

```basic
%%DEFINE N 4
%%IF N > 0
%%FOREACH T IN "I32,F64"
FUNCTION Max_{{T}}(a AS {{T}}, b AS {{T}}) AS {{T}}
    IF a > b THEN RETURN a
    RETURN b
END FUNCTION
%%ENDFOREACH
%%ENDIF
```

Ayrım kalkınca eski B komutu ile birlikte de doğal biçimde çalışır:

```basic
%%FOREACH API IN "fish,water,feed"
%%API_ENDPOINT {{API}} GET "/api/{{API}}"
%%ENDFOREACH
```

Mevcut `FOREACH` uygulaması genişletilen gövdede tekrar `%%` görürse içeriği yeniden kaynak akışına sokmaktadır. Bu nedenle iç içe/üretilmiş direktifler mevcut mimaride zaten işlenebilmektedir. A/B engeli kaldırıldığında former-B komutları için de aynı mekanizma çalışır.

## 4. REM %% meta komutları: önişlemcinin yerine değil, derleme modelinin üzerine

Yeni `REM %%` komutları ham kaynak önişlemci komutu değildir. En temiz ve en az müdahaleci sıra şudur:

```text
1. PreprocessRun()                -> ham %% komutlarını işler
2. expandedSource
3. MetaScanExpandedSource()      -> REM %% meta satırlarını toplar
4. Lexer / Parser                -> AST
5. MetaBindAST()                 -> meta kaydını AST hedefiyle eşler
6. Semantic / type / layout      -> gerçek tip ve sembol bilgisi
7. MIRBuildModuleFromAST()
8. MetaBindMIR()                 -> meta kayıtlarını MIR'e indirger
9. MIR optimize / verify
10. canonical MIR bridge
11. MIR interpreter / x64 / JS / WAT-WASM
12. MetaEmitArtifacts()          -> manifest, bridge, docs, test listesi vb.
```

Meta taramasının `PreprocessRun()` sonrasında yapılması özellikle önemlidir. Böylece `%%FOREACH`, `%%IF`, `%%INCLUDE` veya makrolarla üretilen `REM %%...` satırları önce doğal biçimde çoğalır ve sonrasında oluşmuş gerçek kaynak üzerinde meta kaydı haline gelir. Ayrı bir yinelemeli meta-önişlemci yazmaya gerek kalmaz.

Örnek:

```basic
%%FOREACH T IN "I32,F64"
REM %%ATTR TEST
FUNCTION Test_{{T}}() AS BOOLEAN
    RETURN 1
END FUNCTION
%%ENDFOREACH
```

Önişlemci iki fonksiyon ve iki `REM %%ATTR TEST` satırı üretir. Meta tarayıcı bunları genişletilmiş kaynakta görür ve her biri doğru fonksiyona bağlanır.

## 5. REM %% dilini küçük tut

İlk sürüm için iki ana komut ailesi yeterlidir:

```basic
REM %%ATTR <ad> [argümanlar]
REM %%MIR  <politika> [değer]
```

`ATTR`, programın ne olduğunu tanımlar. Örnekler:

```basic
REM %%ATTR TEST
REM %%ATTR DEPRECATED "YeniHesapla kullan"
REM %%ATTR REFLECT
REM %%ATTR SERIALIZABLE
REM %%ATTR EXPORT JS
REM %%ATTR EXPORT WASM
REM %%ATTR ROUTE GET "/api/fish/{id}"
REM %%ATTR AUTHOR "Mete"
```

`MIR`, gerçekten MIR/arka uç davranışını etkileyen kayıtlar içindir. Burada hayali komutlar yaratılmamalıdır. 23.09 kaynakta MIR optimizasyonu esas olarak constant-fold ve dead-block geçişlerinden oluşuyor; gerçek bir inliner yoktur. Bu nedenle `REM %%MIR INLINE` gibi bir komut, gerçek tüketicisi yazılmadan "çalışıyor" sayılmamalıdır. Tanınan ama uygulanmayan MIR politikası fail-closed tanı vermelidir:

```text
META_MIR_POLICY_NOT_IMPLEMENTED
```

İlk sürümde MIR politika altyapısı kurulup yalnız gerçekten tüketicisi bulunan politikalar açılmalıdır.

## 6. PreprocessResult ile MetaRegistry ayrılmalı

Mevcut `PreprocessResult` doğru yerde duruyor. Parser/AST/MIR'den bağımsız olması kaynakta özellikle belirtilmiş ve bu korunmalıdır.

Önerilen yeni veri modeli:

```freebasic
Enum UXBMetaDirectiveKind
    UXB_META_ATTR = 1
    UXB_META_MIR  = 2
End Enum

Enum UXBMetaTargetKind
    UXB_META_TARGET_NEXT_DECL = 1
    UXB_META_TARGET_NEXT_STMT = 2
    UXB_META_TARGET_MODULE    = 3
End Enum

Type UXBMetaDirective
    kind As Integer
    nameText As String
    argsText As String

    sourceFile As String
    sourceLine As Integer
    sourceColumn As Integer

    targetKind As Integer
    targetAstNode As Integer
    targetMirKind As Integer
    targetMirIndex As Integer

    statusText As String
End Type

Type UXBMetaRegistry
    items(Any) As UXBMetaDirective
    count As Integer
    diagnostics(Any) As String
    diagnosticCount As Integer
End Type
```

ASTNode'a büyük bir metadata yapısı gömmek gerekmez. AST zaten `sourceFile`, `lineNo`, `family`, `kind`, `symbolName`, `typeName` gibi bağlama için yeterli veriye sahiptir. `MetaRegistry`, AST düğüm numarasını dışarıdan tutabilir. Böylece parser sözleşmesi gereksiz yere şişmez.

## 7. MIR gerçek merkez olmalı, ama hangi MIR?

23.09 kaynakta pratik olarak iki MIR temsili vardır:

- `src/semantic/mir_model.fbs` içindeki `MIRModule/MIRFunction/MIRIRInstruction`: x64, JS ve WASM üreticilerinin doğrudan kullandığı semantik MIR.
- `src/mir/*` canonical kayıtları: doğrulama, JSON ve canonical MIR yorumlayıcı tarafında kullanılır; `semantic_to_canonical_mir_bridge.fbs` semantik MIR'i canonical MIR'e çevirir.

Bu nedenle metadata yalnız canonical MIR'e eklenirse x64/JS/WASM görmez. Yalnız canonical yapıyı değiştirmek yanlış olur.

**21 Ekim düzeltmesi:** bu iki temsili yalnız saran yeni bir katman eklemek
birleşme değildir. Tek yetkili modül/işlem/tip/operand sözleşmesi hedeflenir.
Canonical düz komut dizisi yorumlayıcının türetilmiş çalıştırma görünümüdür;
ayrı özellik geliştirme merkezi yapılmaz. Yeni dosya ağacı veya tek dev dosya
gerekmiyor. Metadata eklenmesi bu yapısal birleşmenin yerine geçmez.

İlk imalat: CLI, canonical görünümü bir kez üretip doğrular; JSON ve yorumlayıcı
aynı örneği kullanır. Tek public yorumlayıcı girişi kullanılır; tekrar dönüşüm ve
OOP metadata kurulumunun ikinci uygulaması kaldırılır. Tam opcode/tip birleşmesi
ve eski semantic MIRRunModule çağrı haritası M2'de açık; hız iddiası ölçüm ister.

**Aşağıdaki metadata şeması hâlâ öneridir, uygulanmış alan değildir.** Yalnızca
gerçek tüketiciye gereken kayıtlar yetkili modüle yan veri olarak bağlanır;
çalıştırma görünümünde karşılığı gerektiğinde taşınır. Her REM satırına veya her
opcode'a ek yük getirmek hedef değildir.

```freebasic
Type MIRMetaRecord
    targetKind As Integer       ' MODULE / FUNCTION / INSTRUCTION / TYPE
    targetIndex As Integer
    keyText As String
    valueText As String
    sourceFile As String
    sourceLine As Integer
End Type

Type MIRModule
    ' mevcut alanlar korunur
    ...
    metaRecords(Any) As MIRMetaRecord
    metaCount As Integer
End Type
```

Her attribute için `MIR_TEST`, `MIR_AUTHOR`, `MIR_SERIALIZABLE` gibi sahte opcode üretmek yanlış olur. Metadata veri olarak kalmalıdır. Ancak bir meta komutu gerçekten çalışma zamanı davranışı gerektirirse normal MIR instruction/runtime çağrısı üretebilir.

## 8. Dört motor/arka uç açısından tek sözleşme

`MIRModule` meta kaydı tek başına semantik eşliği garanti etmez. x64, JS ve WASM aynı semantik modülü, yorumlayıcı bunun düz görünümünü tüketir; ortak işlem/tip sözleşmesi ve gerçek yürütme kabulleri ayrıca gerekir. Canonical bridge aynı kayıtları canonical rapor/yorumlayıcı tarafına taşır. AST yorumlayıcı varsa semantik eşdeğerliği sınamak için referans motor olarak kalabilir; backend'e özgü export/manifest bilgisini kendi başına yeniden yorumlamamalıdır.

Örnek:

```basic
REM %%ATTR TEST
REM %%ATTR EXPORT JS
REM %%ATTR EXPORT WASM
FUNCTION Calculate(x AS F64) AS F64
    RETURN x * x
END FUNCTION
```

MIR tarafı kavramsal olarak:

```text
FUNCTION Calculate(F64) -> F64
  META TEST = TRUE
  META EXPORT.JS = TRUE
  META EXPORT.WASM = TRUE
  ...instructions...
```

JS ve WASM bu kayıtları aynı yerden okur. İmza metni kullanıcıdan tekrar istenmez; semantic/MIR'deki gerçek parametre ve dönüş tiplerinden türetilir. Böylece mevcut `%%EXPORT_BASIC foo AS "..."` hâlâ geriye uyumluluk için kalır, fakat yeni meta biçiminde çift kaynaklı imza hatası önlenir.

## 9. Eski B manifest sistemi atılmamalı; tüketici olarak kullanılmalı

**21 Ekim kaynak/çıktı doğrulaması:** bu bölümün eski tüketici iddiası bütün
anahtarlar için geçerli değildir. Browser yazıcısı blok/asset dizilerini okuyor;
`BUNDLE_NAME/BUNDLE_VERSION` kaydedilse de üretilen browser manifestine
aktarılmıyor (S-283/G-ONISLEM-14; yeni gerçek çıktı kanıtı
`reports/mir_pp_20261020/manifest_consumer4/summary.json`). Bu kayıtlar hâlâ
KAYIT düzeyinde; A/B'nin kaldırılması onları tamamlanmış özellik yapmaz.
META/AST/MIR şeması eklemeden önce mevcut anahtarın gerçek tüketiciye
bağlanması gerekir. Yeni ATTR arayüzü aynı eksikliği ikinci kez uygulamamalı.

`preprocess_web_manifest_commands.fbs` ve `preprocess_manifest_schema.fbs` içinde var olan manifest sözleşmesi, browser çalışma zamanı ve artifact üreticileri tarafından zaten kullanılıyor. Yeni meta sistemi bunu ikinci kez icat etmemelidir.

`REM %%ATTR EXPORT JS` veya `REM %%ATTR ROUTE GET "/x"` MIR'de çözümlendikten sonra `MetaEmitArtifacts()` mevcut manifest anahtarlarını üretmelidir. Böylece `ux_basic_runtime.js`, browser artifact üreticisi, `ux_wasm_bridge.js` ve `ux_localhost_bridge.js` değişmeden veya çok küçük uyarlamalarla kullanılabilir.

Native EXE-browser köprüsünde ilk hedef yeni WebSocket altyapısı yazmak değil, mevcut `ux_localhost_bridge.js` HTTP localhost köprüsünü kullanmaktır. WASM için mevcut `ux_wasm_bridge.js` zaten doğru başlangıç noktasıdır. Akış/olay gerektiren kullanım ortaya çıkarsa WebSocket daha sonra eklenebilir.

## 10. Kütüphane sistemiyle birleşme

`src/semantic/library_type_contract.fbs` zaten kütüphane tipleri için layout, size, alignment, fields ve ayrıca `mirPolicy`, `jsPolicy`, `wasmPolicy`, `nativePolicy` alanlarını tutmaktadır. Meta sistemi ikinci bir kütüphane tip tanım sistemi üretmemelidir.

Örneğin:

```basic
REM %%ATTR SERIALIZABLE
DIM x AS RATIONAL
```

veya reflect edilen bir library type söz konusu olduğunda meta çözümleyici `UXBLibraryTypeContract` içindeki gerçek layout/fields sözleşmesini sorgular. Tip `opaque` ise veya hedef policy `fail_closed` ise meta komutu bunu zorla aşamaz. Hedef desteği yoksa derleme açık hata verir. Bu, mevcut kütüphane güvenlik/fail-closed sözleşmesiyle uyumludur.

## 11. A/B'yi kaldırmak için gerçek kod değişiklikleri

İlk yama semantik değişikliği ile dosya taşıma/rename işini aynı anda yapmamalıdır. `PreproesssorB` yazım hatalı klasör adı ilk yamada yerinde bırakılabilir; fonksiyonları artık "B" olarak düşünülmez. Testler geçtikten sonra `preprocessor/artifact/` gibi bir klasöre taşınabilir.

İlk yama için değişiklik sırası:

| Aşama | Kaynak değişikliği | Sonuç |
|---|---|---|
| 1 | `LexerProcessDirective()` içinde `UXBPreHandleWebManifestDirective()` çağrısını A/B koşulundan çıkar | Eski B komutları her zaman kullanılabilir |
| 2 | `META_NEEDS_PP_B` yolunu kaldır | Tek komut uzayı |
| 3 | `UXBPreTryScanKnownBlock()` çağrısını A/B'den bağımsız yap | Bütün bloklar aynı scanner'dan geçer |
| 4 | JS/WAT/HTML/CSS için yinelenen özel scanner'ları genel scanner'a taşırken mevcut RAW_JS/WAT güvenlik istisnalarını koru | Tek blok motoru |
| 5 | `%%PP A/B`, CLI `--pp`/`--preprocessor` seçeneklerini kaldır | Ortak motor seçicisiz; eski giriş açık tanı ile reddedilir |
| 6 | `UXBPreParseIsUnimplementedCanonicalDirective()` stale kaydını düzelt | EMBEDBASE64/GEN_BLOCK/GEN_END yanlış tanısı biter |
| 7 | `MetaScanExpandedSource()` ve `MetaRegistry` ekle | REM %% meta satırları toplanır |
| 8 | AST sonrası `MetaBindAST()` ekle | Meta doğru sembol/statement'a bağlanır |
| 9 | `MIRModule.metaRecords()` + `MetaBindMIR()` ekle | Ortak backend sözleşmesi oluşur |
| 10 | canonical bridge ve browser manifest üretimine meta kopyası ekle | MIR yorumlayıcı + x64 + JS + WASM aynı metayı görür |

## 12. Çok önemli sınır: REM %% geçmişi sihirli biçimde değiştiremez

`REM %%` komutu AST/MIR oluştuktan sonra AST/MIR bilgisini okuyabilir ve manifest, belge, test listesi, serializer, bridge veya başka artifact üretebilir. Fakat MIR oluştuktan sonra kaynak geçmişine dönüp sınırsız biçimde program yapısını değiştirirse ikinci frontend geçişi gerekir ve döngüsel derleme riski doğar.

Bu nedenle ilk sistemde kesin sınır:

```text
ham %%      = programın kaynağını üretir/değiştirir
REM %%ATTR  = oluşan programı tanımlar
REM %%MIR   = MIR/backend politikasını verir
post-MIR    = bilgi okur ve artifact/manifest/glue üretir
```

AST/MIR bilgisinden yeni executable uXBasic kaynak üretip aynı derlemeye yeniden sokan kontrollü ikinci geçiş, ancak gerçek ihtiyaç ortaya çıkarsa ayrı özellik olarak eklenmelidir. İlk sürümde buna gerek yoktur.

## 13. Örnek birleşik kaynak

```basic
%%DEFINE APP_NAME "FishLab"
%%TARGET BROWSER
%%OUTDIR "dist"
%%BUNDLE_NAME {{APP_NAME}}

%%FOREACH T IN "I32,F64"
REM %%ATTR TEST
FUNCTION Test_{{T}}() AS BOOLEAN
    RETURN TRUE
END FUNCTION
%%ENDFOREACH

REM %%ATTR REFLECT
REM %%ATTR SERIALIZABLE
TYPE FishSample
    id AS I32
    weight AS F64
END TYPE

REM %%ATTR EXPORT JS
REM %%ATTR EXPORT WASM
FUNCTION Calculate(x AS F64) AS F64
    RETURN x * x
END FUNCTION

REM %%ATTR ROUTE GET "/api/fish/{id}"
FUNCTION GetFish(id AS I32) AS DICT
    DIM r AS DICT
    RETURN r
END FUNCTION

%%HTML_BEGIN "index.html" BODY
<div id="app"></div>
%%HTML_END

%%JS_BEGIN "app.js" RUNTIME
// hazır/elle yazılmış JS bölümü
%%JS_END
```

Burada A/B yoktur. `FOREACH` web/manifest komutlarıyla aynı sistemde çalışır. `REM %%` satırları önişlemci genişlemesinden sonra toplanır. Export/route imzaları semantic/MIR bilgisinden çözülür. HTML/JS blokları mevcut artifact sistemiyle devam eder.

## 14. Son mimari

```text
                              .UXB
                               |
                 +-------------+-------------+
                 |                           |
             ham %%                       REM %%
                 |                           |
        BİRLEŞİK PREPROCESSOR          Meta scanner
                 |                           |
         expandedSource --------------------+
                 |
               Lexer
                 |
              Parser
                 |
                AST <------ MetaBindAST
                 |
       Semantic / type / layout / library contracts
                 |
                MIR <------ MetaBindMIR
                 |
       +---------+----------+----------+
       |         |          |          |
   MIR yorum   x64         JS       WAT/WASM
       |         |          |          |
       +---------+----------+----------+
                 |
          MetaEmitArtifacts
                 |
     manifest / HTML / CSS / JS / bridge /
     reflection JSON / test manifest / docs
```

Bu yapı yeni bir dilin üstüne yeni bir dil kurmaz. Mevcut önişlemciyi korur, A/B tarihsel ayrımını kaldırır, REM yorum satırlarını güvenli bir meta taşıyıcı yapar ve uXBasic'in zaten merkezileştirmeye çalıştığı MIR sözleşmesini gerçekten ortak merkez haline getirir.

## 15. Uygulama kapıları

Yama tamamlandı sayılmadan şu testler geçmelidir: PP dışındaki raw `%%` testleri seçicisiz PASS; kaldırılan `%%PP A/B` ve CLI seçenekleri reddedilmeli; `%%FOREACH` içinde eski-B komutları çalışmalı; bütün blok tipleri PP seçmeden taranmalı; `REM %%ATTR` FOREACH/INCLUDE sonrasında doğru AST düğümüne bağlanmalı; aynı meta kaydı semantic MIR ve canonical MIR raporlarında görülmeli; JS/WASM/x64 export kararları aynı kaynaktan gelmeli; library target policy `fail_closed` ise meta bunun üzerinden atlayamamalı; eski browser manifest ve localhost/WASM bridge testleri bozulmamalıdır.

## 16. 20 Ekim 2026 kapsam genişletmesi — ortak komut çekirdeği

**Durum: PLAN / UYGULANMADI.** Mete'nin yeni isteği: META yönergeleri bütün
önişlemci komutlarını kullanabilsin; sistem kendi komutlarını, üreticilerini ve
derleyici geliştirme araçlarını genişletebilsin. Bu ek §16–25 yeni hedef
sözleşmedir; önceki bölümlerin aşama, ad ve kapsam sınırlamalarını gerektiği
yerde tamamlar. Plan yazılması S-136/S-286/S-321/S-405'in kapanışı değildir.

Genel amaçlılık, her uygulama alanına ayrı bir çekirdek komut ekleyerek değil;
ortak programlanabilir çekirdek, tipli veri/sorgular, modüller, üreticiler ve
geçiş eklentileriyle sağlanır. Web/API, oyun/varlık, veri/serileştirme,
kütüphane/FFI, belge/test ve derleyici geliştirme aynı altyapıyı kullanır.

### 16.1 Tek kayıt defteri, tek yürütme sözleşmesi

- `CommandRegistry` PP çıkarılınca kalan124 mevcut ham yönergeyi ve META uzantılarını
  sürümlü kimlikle tanımlar. A/B kullanılabilirlik duvarı kaldırılır.
- `%%DEFINE` ile META içindeki `REM %%DEFINE` aynı komut kimliğine ve aynı
  işleyiciye gider. İkinci bir DEFINE/IF/FOREACH/INCLUDE motoru yazılmaz.
- Ad, takma ad, argüman şeması, semantik sürüm, faz, gereken veri/yetenek,
  okuma/yazma kümesi, çıktı kanalları, tanılar ve pozitif kabul testi kayıtlıdır.
- ATTR adları, MIR politikaları, üreticiler ve sorgu işlevleri ayrı alt
  kayıtlardır; hepsi ortak kayıt defteri hizmetlerinden yararlanır.
- Tanınan adın kaydı olması, gerçek etkisinin uygulanmış olduğu anlamına
  gelmez. `NEXTMETA`, `UNTILMETA` gibi mevcut eksiklerin amaç/argüman/etki
  sözleşmesi de M1 envanterinde tamamlanır; sessiz no-op korunmaz.

### 16.2 META bütün önişlemci komutlarını nasıl kullanır?

İki erişim aynı çekirdeği çağırır:

1. Açık META bloğunda `REM %%IF`, `REM %%FOREACH`, `REM %%TEMPLATE_USE`,
   `REM %%INCLUDE`, `REM %%GEN_BLOCK` gibi mevcut adlar doğrudan kullanılır.
2. `PP_RUN`, bir metni/şablonu veya başlığı ortak önişlemci oturumunda işler;
   `expandedSource`, kaynak birimleri, manifest, varlık, tanı ve kaynak izini
   içeren tipli sonuç döndürür. PP dışındaki124 mevcut ad bu arayüzden de erişilebilir.

Fazlar komutları başka bir A/B benzeri gizli listeye bölmez. Komutun sonucu
hangi fazda tüketilebiliyorsa oraya yönlendirilir. Örneğin MIR sırasında bir
başlık metni PP_RUN ile genişletilip belgeye yazılabilir. Derlenen programa
katılacaksa §21'deki açık kaynak üretim turu gerekir. POST aşamasında geçmiş
AST'nin gizlice değiştirilmesi yerine metin/artifact çıktısı alınır. İmkânsız
bir faz/etki birleşimi, gereken aşamayı söyleyen tanı verir; sessiz atlama yoktur.

Komut sonuçları `MetaDelta` ile taşınır: kaynak parçaları, yeni birimler,
metadata, artifact, tanı, bağımlılık ve isteğe bağlı doğrulanabilir patch.
Dosya/derleyici durumuna değişiklikler uygun commit aşamasında uygulanır.

## 17. Yazım, oturum ve derleme fazları

Mevcut ham `%%` yazımı, planlanmış `REM %%ATTR` ve `REM %%MIR` korunur.
Programlanabilir kullanım için aşağıdaki **hedef yazım** eklenir; bugün çalışmaz:

```basic
%%META_IMPORT "project_codegen.uxmeta" VERSION "1"

REM %%META BEGIN AST_TYPED NAME BuildWrappers
REM %%LET functions = QUERY FUNCTIONS WHERE ATTR("EXPORT")
REM %%FOREACH function IN functions
REM %%GENERATE WRAPPER FOR function TARGET "JS,WASM"
REM %%ENDFOREACH
REM %%META END
```

Bu örneğin imalat ön koşulları: ortak registry, meta blok tarayıcı, tipli QUERY,
FOREACH koleksiyon bağlaması ve gerçek WRAPPER üreticisi. Örnek bir başarı kanıtı
veya çalışan kılavuz örneği olarak etiketlenmez. Buradaki QUERY bir hedef
argüman grameridir; parser/şema ve pozitif test M3 kapısında birlikte tamamlanır.

| Bağlam | Görünür bilgi | İzin verilen temel sonuç |
|---|---|---|
| CONFIG | Modül/komut şemaları, sürümler, hedef/build profili | Komut, üretici, geçiş ve kontrol tanımı |
| PRE | Ham kaynak, makrolar, açık girdi dosyaları | Genişletilmiş kaynak, manifest ve varlık kayıtları |
| AST | Ayrıştırılmış bildirimler/düğümler, kaynak izi | Öznitelik bağlama, yapısal sorgu ve staged kaynak/patch |
| AST_TYPED | Sembol, çözülmüş tip, erişim, yerleşim ve library contract | Tipli üretim, doğrulanacak kaynak/AST patch ve kontroller |
| MIR | Semantik MIR ve bağlanmış tip/etki bilgisi | Gerçek MIR politikası/geçişi, metadata ve staged patch |
| POST | Doğrulanmış snapshot'lar ve gerçek hedef sonuçları | Artifact, rapor, önerilen patch ve bootstrap kontrolü |

`MetaSession` derleme kimliği, registry sürümü, hedef, faz, makro kapsamı,
tipli değerler, kökler, bütçeler, kaynak izi ve bağımlılık defteri taşır.
PRE tanımları sonraki aşamaya açık snapshot olarak geçer. META yerel kapsamı
üzerinde shadow edebilir; geride tamamlanmış PRE işlemini değiştiremez.
`META_EXPORT` ile modül çıktısı açıkça paylaşılır. INCLUDE aynı çeviri biriminin
makrolarını paylaşır; ayrı derlemeler/PreprocessRun oturumları veri sızdırmaz.

Sıradan `REM %%DEFINE` gibi eski açıklama satırları, açık META bloğu dışında
yorum kalır. `REM %%ATTR`, `REM %%MIR` ve `REM %%META` tanınmış meta girişleridir;
bu girişlerde yanlış ad/argüman hata verir. Blok eşleşmesi ve yorum/literal
sınırları lexer sözleşmesidir; dizge içindeki META metni yürütülmez.
Bilinmeyen `REM %%` adı normal yorum sanılıp yutulmaz: `META_UNKNOWN_COMMAND`
veya `META_BLOCK_REQUIRED` tanısı verilir. Yalnız PP dışındaki124 mevcut ham adın blok dışı
yorum örnekleri belgelenmiş uyumluluk istisnasıdır; tanınmayan aile veya
ATTR/MIR adı bu istisnaya girmez.

## 18. Güçlü ifade, veri ve sorgu modeli

- LET/IF/EVAL/ASSERT/FOREACH için ortak ifade hizmeti; tamsayı/ondalık,
  mantıksal/karşılaştırma, metin, liste, map, kayıt, filtreleme ve birleştirme.
  DEFINE/MACRO'nun metinsel rolü korunur; örtük metin→kod eval yapılmaz.
- `META_FUNCTION` tipli parametre ve dönüş, `META_RETURN`, `CALL_META`;
  normal uXBasic ifade/tip kuralları ve saf rutinleriyle ortak altyapı.
  Kaynak, AST veya MIR başvuruları uydurma sayısal pointer'a çevrilmez.
- UTF-8, gömülü NUL ve uzun metinler uzunluklarıyla korunur; hedef ABI ve
  sayı/metin biçimleme kuralları derleyicinin ortak sözleşmesinden okunur.
- `SymbolRef`, `TypeRef`, `AstRef`, `MirRef`, `ArtifactRef`, `OriginRef`,
  `Diagnostic` ve immutable `QueryResult` tipleri vardır. AST/MIR referansı
  modül/kararlı kimlik/revizyon taşır; eski snapshot'a yazma açık hatadır.
- QUERY; işlev/parametre/dönüş, TYPE/UNION/CLASS alanı, yöntem, kalıtım,
  INTERFACE/virtual slot, enum, library type, metadata, MIR blok/komut,
  çağrı/bağımlılık ve hedef desteği üzerinde çalışır. WHERE/SELECT/JOIN/
  GROUP/SORT işlemleri aynı tipli sorgu kütüphanesinin parçalarıdır.
- Alan dolaşımı, karşılaştırma ve sıralama varsayılan olarak deterministiktir;
  varsayılan anahtar kararlı sembol kimliği + kaynak konumudur.
- Opaque library tipi açılmaz; erişim/ownership ve hedef sözleşmeleri sorgu
  sırasında görünür olur. Meta eksik backend özelliğini uygulanmış gösteremez.

Saf metarutinler döngü, çağrı ve iç içe veri işlemleriyle genel amaçlıdır.
Sabit bir şablon listesinin sınırına bağlı değildir. Normal kaynak üretebilir,
üreticiyi çağırabilir veya kontrollü geçişe veri hazırlayabilir.

## 19. Genişletilebilir komut ve modül kayıtları

`META_IMPORT` sürümlü `.uxmeta` modülünü ve açık bağımlılıklarını yükler.
`META_EXPORT` modülün dış sözleşmesini belirtir. `COMMAND_REGISTER` şema ve
işleyiciyi; `COMMAND_ALIAS` aynı kimliğe uyumluluk yazımını kaydeder.
Kayıtlar CONFIG aşamasında hazırlanır; sonra yürütülen bloklar çağırır.
AST henüz yokken modül yüklemek, kullanıcı AST'sini sorgulamayı gerektirmez.

Modül kimliği/sürümü, içerik hash'i, bağımlılık sürümleri, meta ABI sürümü,
komutlar, faz/yetenek/etki ve giriş-çıkış tipleri manifestte bulunur.
Alias çakışması, yeniden tanım, bağımlılık döngüsü ve sürüm uyuşmazlığı tanılıdır.
Üretilen yeni meta modülü yeni registry revizyonunda yüklenir; önce yürütülmüş
komutların anlamı geriye dönük değişmez. Yükleme sırası tesadüfi dosya sırası değildir.

Kendi dilinde yazılan metarutin/üreticiler çekirdek dosyayı değiştirmeden yeni
komut sağlar. İsteğe bağlı derlenmiş sağlayıcılar sürümlü host ABI üzerinden
aynı tip/yetenek/izleme sözleşmesine uyar. Eklenti ayrı bir frontend kurmaz.

Makinece okunabilir plan kataloğu:
`UXB_META_KOMUT_KATALOGU_PLAN_20261020.json`. Bugün kaynaktan sayılan125 ham
ad ile önerilen37 yeni başlık ayrı tutulur. Hepsinin yeni kayıt durumu
`PLAN-NOT-IMPLEMENTED`; alias, ATTR, MIR politikası ve generator sayıları ayrı
sayılır. Bu katalog canlı parser'a37 komut eklemiş sayılmaz.

## 20. Üreticiler ve uygulama alanları

`GENERATOR_REGISTER` giriş şemasını, gereken sorguları, hedefleri ve gerçek
üretici rutinini kaydeder. `GENERATE` kayıtlı üreticiyi çağırır; `DERIVE`
sembole bağlı standart üretim isteğidir. SERIALIZABLE/EXPORT gibi ATTR'lar
aynı üreticiyi ve mevcut browser/FFI manifest tüketicilerini kullanır.

| Alan | Gerekli gerçek üretim/kullanım |
|---|---|
| Veri ve nesne | JSON/binary serializer, EQ/HASH/CLONE, alan doğrulama ve migration |
| API/FFI | Tipli REST handler, route/şema, native/JS/WASM wrapper, ABI/header üretimi |
| Web/oyun | UI/asset manifesti, veri/level/entity tabloları ve normal uXBasic kodu |
| Sayısal/veri işleri | Tip/boyut doğrulamalı rutin uzmanlaştırma ve tablo üretimi |
| Araçlar | Belge, reflection, test runner, istemci/SDK ve IDE şemaları |
| Derleyici | Sözcük/opcode/builtin/ABI kayıtları, ziyaretçiler, verifier ve eşlik testleri |

`EMIT_SOURCE` izlenebilir kaynak parçası; `EMIT_UNIT` adlandırılmış normal
uXBasic modülü; `EMIT_ARTIFACT` belge/manifest/diğer dosya üretir. GEN_BLOCK SOURCE,
GEN_SOURCE_BEGIN/END, GEN_FUNCTION, FUNCTION_META ve FOREACH_FIELD gibi eski
tasarım yazımları aynı ilkelere desugar edilen kayıtlı alias/üretici olur;
birbirinden kopuk motorlara dönüşmez. Ad düzeltme/mangling, çakışma denetimi,
gerçek kaynak haritası ve target/library policy her üretimde zorunludur.

## 21. Kontrollü kaynak üretimi ve AST/MIR dönüşümleri

Bu bölüm §12'de ayrı tutulmuş ikinci frontend turunu, yeni talep kapsamında
**açık ve sınırlı bir hedef özellik** olarak plana alır. Sınırsız geriye dönüş
veya canlı derleyici belleğine serbest yazma yöntemi değildir.

1. PRE üretimi normal genişletilmiş kaynağa katılır. AST/AST_TYPED üretimi
   adlandırılmış GeneratedUnit kuyruğuna girer; lexer/parser/semantic/type/layout
   kapılarından geçer. Var olan bildirim yeni kaynakla gizlice ezilmez.
2. MIR fazında CURRENT kaynak üretimi ancak ilgili geçiş frontend'e yeniden
   giriş etkisini açıkça bildiriyorsa yapılır. Bağımlı AST/sembol/MIR/metadata
   snapshot'ları geçersizleşir; yeniden bağlama ve doğrulama zorunludur.
3. POST'ta kaynak üretimi NEXT_BUILD veya artifact çıktısıdır; bitmiş programın
   anlamı değiştirilmez. PP_RUN sonucu burada da hesaplanabilir ve tüketilebilir.
4. Üretim turu bağımlılık grafiğiyle planlanır. Öz-yakalama ve döngü saptanır;
   `max_rounds`, `max_steps`, derinlik ve çıktı bütçesi build profilinde açıkça
   kayıtlıdır. Aşımda tanı/iz verilir; yarım çıktı başarı olarak yayımlanmaz.

AST/MIR başvuruları immutable görünüm verir. STAGE_AST_PATCH/STAGE_MIR_PATCH;
hedef revizyonu, önceki içerik hash'i, beklenen tip/ABI, okuma/yazma kümesi ve
kaynak gerekçesiyle işlem önerir. CHECK_PATCH çakışma, sözdizimi, tip,
erişim, ownership, kontrol akışı ve hedef politikasını doğrular. COMMIT_PATCH
başarılı kopyayı tek transaction olarak yayınlar; başarısızlıkta eski snapshot
ve başarılı eski artifact'ler korunur. Kısmi AST/MIR yamaları görünmez.

REGISTER_PASS/RUN_PASS; önce/sonra bağımlılığı, fazı, gerekli analizleri,
hangi analizleri bozduğunu ve gerçek dönüşüm tüketicisini tanımlar. Değişen
veri için invalidation otomatik hesaplanır; INVALIDATE_META yalnız kapsamı
genişletebilir, gerekli analizi geçerliymiş gibi işaretleyemez.

Gözlenebilir program davranışını değiştiren üretim AST/kaynak tarafına
bağlanır; AST yorumlayıcısı ve legacy dahil aynı yeni programı görür.
MIR'e özgü dönüşümler anlamı koruyan eniyileme veya açık hedef lowering'idir.
Backend'e özgü export/ABI, ortak metadata + hedef sözleşmesinden türetilir;
yalnız bir motorda sessiz farklı dil anlamı yaratılmaz.

## 22. Kaynak izi, doğrulama, cache ve araç deneyimi

`OriginRef`; özgün dosya/satır/sütun, INCLUDE zinciri, makro/şablon/üretici
çağrı zinciri, generated unit, AST/MIR kimliği ve revizyonu taşır. Aynı FOREACH
satırından üretilen iki ATTR iki ayrı invocation kimliği alır; hash eşitliğiyle
yanlış tekilleştirilmez. Üretim hatası hem üretilen hem asıl kaynağı gösterir.

Semantic MIR ve canonical MIR kayıtları/köprüsü aynı tipli metadata'yı
kayıpsız taşır. Bir pass düğüm/işlev taşır, çoğaltır veya kaldırırsa hedef
eşlemesini ve origin'i de günceller; sarkan kayıt verifier hatasıdır. Reflection
ve binding mevcut type/ABI/library contract tablolarından gelir; ikinci, çelişen
bir tip tanım deposu kurulmaz.

İçerik tabanlı cache; kaynak/INCLUDE/şablon/veri hash'leri, modül ve komut
sürümleri, compiler/meta ABI, hedef, seçenekler, açık ENV/host girdileri,
snapshot ve yetenek/bütçe profilinden türetilir. Dosya/dizin okumaları otomatik
bağımlılık kaydeder. DEPENDS_ON ek bağımlılık; CACHE_KEY yalnız ilave etiket
ekler, motorun zorunlu girdilerini dışlayamaz. Eksik/kararsız bağımlılıkta cache
kullanılmaz. Cache hit ile gerçek yürütme aynı kaynak/metadata/artifact'leri verir.

Cache mümkünse fiziksel out-root yolu yerine mantıksal sonucu saklar; yeni
kökte materialization manifest yollarını şemasına göre yeniden kurar. Taşınamaz
bir artifact için fiziksel kök cache girdisidir ve kökler arası hit vaat edilmez.
Mantıksal karşılaştırmada yalnız belgelenmiş yol-prefix/zaman damgası alanları
ayrı normalize edilir; tam ham hash ve gerçek source origin de saklanır.
Kod, veri, ABI veya davranış farkı eşlik sağlamak için gizlenmez.

Tekrarlanabilir çekirdek; saat/ağ/rastgelelik/OS komutu için gizli girdi almaz.
ENV ve BUILD_ID gibi mevcut işlevlerin girdisi açık build profilinde izlenir.
Dosya/asset işlemleri out-root/path policy ile yönetilir; META CWD'ye örtük
yazmaz. Proje dosyasına yama ve harici araç çalıştırma normal geliştirme/build
sürücüsünün işidir. Çekirdeğe `PYTHON_EXEC`/rastgele SHELL eklenmez; alan
entegrasyonları sürümlü modül/sağlayıcı veya ilan edilmiş build adımıyla yapılır.

Planlanan araç yüzeyi: `uxb meta list/describe/explain/trace/graph/preview/check`.
Listede ad/sürüm, faz, gerçek uygulama durumu ve tüketici görünür. Preview;
üretilecek kaynak, dosyalar, metadata ve patch farkını verir. JSON şemaları ve
aynı registry'den IDE tamamlama/help üretilir. Bu CLI bugün mevcut değildir.

## 23. Yeni komut adaylarının giriş/çıkış sözleşmesi

Aşağıdaki37 başlık §19'daki JSON plan kataloğuyla eşleşir. Argüman şemalarının
tipleri ve tanı kodları M0'da, parser/işleyici kabulü ilgili M aşamasında
tamamlanır. Her satır ayrı komut kaydıdır; aynı satırda görünen hedefler/kipler
yeni ad olarak sayılmaz. Mevcut125 komut bu tabloyla değiştirilmez.

| Başlık | Hedef söz dizimi / esas giriş | Gerçek sonuç / sınır |
|---|---|---|
| META | BEGIN faz NAME ad ... / END | Eşleşen blok ve planlanan yürütme oturumu |
| ATTR | ad argümanlar | Sonraki bildirim/ifade veya açık sembole bağlı tipli öznitelik |
| MIR | politika argümanlar | Kayıtlı gerçek MIR tüketicisine bağlı politika |
| PP_RUN | TEXT ifade veya FILE yol, BASE origin, INTO sonuç | Ortak125 işleyiciden elde edilmiş tipli PPResult; yan etkiler staged |
| LET | ad [AS tip] = ifade | Tipli yerel meta değeri; metin makrosundan ayrı |
| META_FUNCTION | ad(parametreler) AS tip | Saf/tipli metarutin bildirimi |
| END_META_FUNCTION | — | Eşleşen metarutin sonu |
| META_RETURN | ifade | Bildirilen dönüş tipinde sonuç |
| CALL_META | rutin(argümanlar) [INTO ad] | Gerçek rutin çağrısı; doğru argüman/sonuç bağlama |
| META_IMPORT | modül VERSION sürüm [AS alan] | Sürümü çözümlenmiş komut/üretici modülü |
| META_EXPORT | tanım [AS genel_ad] | Modülün açık dış sözleşmesi |
| COMMAND_REGISTER | ad SCHEMA şema HANDLER rutin PHASES fazlar | Gerçek işleyici ve etki şemasıyla komut kaydı |
| COMMAND_ALIAS | alias FOR kayıtlı_ad | Aynı işleyiciye çakışmasız takma ad |
| GENERATOR_REGISTER | ad INPUT şema HANDLER rutin TARGETS hedefler | Tipli girişli gerçek üretici kaydı |
| GENERATE | üretici FOR hedef [WITH değerler] | Kaynak/birim/artifact/metadata delta'sı |
| DERIVE | yetenekler FOR tip_veya_sembol | EQ/HASH/JSON vb. kayıtlı üretici çağrısı |
| QUERY | koleksiyon [WHERE/SELECT/JOIN/GROUP/SORT] | Revizyon bağlı immutable tipli sonuç |
| VALIDATE_META | değer AGAINST şema [MESSAGE metin] | Alan/ABI/hedef/üretim şemasına göre gerçek doğrulama |
| EMIT_SOURCE | metin ORIGIN origin MODE CURRENT veya NEXT_BUILD | Kaynak izi olan ve uygun turda derlenecek parça |
| EMIT_UNIT | ad SOURCE metin [DEPENDENCIES liste] | Kimlikli normal uXBasic birimi; sembol çakışma kontrolü |
| EMIT_ARTIFACT | mantıksal_yol CONTENT içerik TYPE tür | out-root altında transaction ile dosya |
| STAGE_AST_PATCH | hedef EXPECT revizyon PATCH işlemler | Tipli AST patch önerisi; doğrudan canlı yazma yok |
| STAGE_MIR_PATCH | hedef EXPECT revizyon PATCH işlemler | Gerçek opcode/tiplerle MIR patch önerisi |
| CHECK_PATCH | transaction | Yeniden analiz + verifier sonucu ve tanılar |
| COMMIT_PATCH | doğrulanmış_transaction | Güncel ön koşullar da tutuyorsa atomik yeni snapshot |
| REGISTER_PASS | ad HANDLER rutin READS/WRITES/REQUIRES/INVALIDATES | Bağımlılık grafiğine kayıt; bu kümeler zorunlu kayıt şemasıdır |
| RUN_PASS | kayıtlı_ad ON snapshot | İlan edilmiş etkiyle gerçek geçiş çalışması |
| INVALIDATE_META | analizler ON hedef | Otomatik invalidation'a ek kapsam; doğrulamayı atlatamaz |
| DEPENDS_ON | dosya/modül/sembol/pass_kimlikleri | Açık build bağımlılık kenarları |
| CACHE_KEY | ek_bağımlılık_veya_etiket | Zorunlu girdileri koruyan ek cache girdisi |
| TRACE_META | olay [WITH veri] | Invocation/origin/faz içeren iz kaydı |
| EXPLAIN_META | komut/sembol/üretim/transaction | Faz, bağlama ve hedef kararının açıklaması |
| REGISTER_CHECK | ad HANDLER rutin EXPECT şema | Gerçek tasarım/ABI/çıktı kontrolü kaydı |
| RUN_CHECK | kayıtlı_ad ON veri | Ölçülmüş PASS/FAIL/SKIPPED ve kanıt; SKIPPED başarı değildir |
| COMPARE_TARGETS | program TARGETS liste ORACLE sözleşme | Gerçek AST/MIR/native/legacy/JS/WASM çıktıları ve ayrışma |
| PROPOSE_PATCH | mantıksal_hedef DIFF patch ORIGIN origin | Geliştirme sürücüsü için patch artifact'i; canlı binary'yi değiştirmez |
| BOOTSTRAP_CHECK | başlangıç_derleyicisi SOURCE kaynak PROFILE profil | Geliştirme sürücüsüne doğrulama isteği; gerçek aday/yeniden derleme sonucu gelmeden PASS yok |

Geçmişte planlanmış yedi ATTR adı TEST, DEPRECATED, REFLECT, SERIALIZABLE,
EXPORT, ROUTE, AUTHOR korunur. Bunlar37'ye ek canlı komut değildir; ayrı ATTR
kayıtlarıdır. MIR politikalarının sayısı gerçek tüketiciye göre genişler;
INLINE gibi tanınan ama uygulanmamış bir politika no-op olarak kabul edilmez.

## 24. Derleyiciyi ve META sistemini geliştirme çevrimi

Kendi kendini genişletme; yeni meta modülü/üretici/komut yazıp sürümlü registry'ye
yüklemek, onları başka metarutinlerden çağırmak ve aynı şema/izleme ile yeni
modül üretmektir. Kaynak dosyalarını veya kabul edilmiş compiler ikilisini
derleme sırasında kontrolsüz değiştiren bir mekanizma değildir.

Derleyici geliştirme çevrimi:

Bugünkü compiler'ın ana kaynağı FreeBASIC'tir; uXBasic ile kendi kendini
derlediği varsayılmaz. Compiler için `.fbs`, `.cpp`, `.js` veya `.wat` üretimi
normal uXBasic EMIT_UNIT değil, türü belirtilmiş EMIT_ARTIFACT çıktısıdır.
Geliştirme sürücüsü doğru host derleyici/doğrulayıcıyla bunu sınar. Mevcut
release build ve FreeBASIC araç zinciri kullanılarak ayrı adaylar derlenir;
girdi/araç sürümleri ve hash'ler bağımlılık grafiğindedir. uXBasic'te tam
self-hosting bu planın gerçekleşmiş ön koşulu veya vaadi değildir.

1. Tek gerçek keyword/opcode/builtin/type/ABI kayıtlarından parser tabloları,
   ziyaretçiler, binding, doğrulayıcılar, yardım ve bağımsız oracle'lı test
   girdileri üret. Aynı gerçeğin iki farklı elle tutulan kopyası oluşmasın.
2. Type/AST/MIR sorgularından tasarım ihlali, eksik tüketici, target coverage,
   erişilemeyen kayıt ve davranış ayrışması raporla. Kaynakta ad bulmak veya
   bir negatif test geçirmek özelliğin çalıştığı anlamına gelmesin.
3. PROPOSE_PATCH öneriyi out-root altında incelebilir diff/artifact olarak
   çıkarsın. Normal geliştirme sürücüsü ayrı kaynak/adaya uygulasın ve derlesin.
4. Bilinen sağlam bootstrap compiler → aday A → aynı kaynakla aday B.
   Üretilen kaynak/şema/MIR ve gerçek program davranışı karşılaştırılsın.
   PE timestamp gibi izin verilen farklar açık allowlist ile ayrı raporlansın;
   tam binary hash'leri de korunsun, anlamlı kod farkı normalize edilmesin.
5. Üreticinin kendi ürettiği beklenen çıktılar tek oracle olmasın. Sabit dış
   örnekler, metamorfik özellikler, eski sağlam sürüm ve motorlar arası gerçek
   yürütme birlikte kullanılsın. Başarısız aday eski kabulü ezmesin.

Bu, programlanabilir bir compiler geliştirme altyapısıdır; otomatik olarak
her optimizasyonu icat ettiği veya eksik dil özelliklerini kendiliğinden
tamamladığı iddiası değildir. Üretici/eklenti kapsamı alan modülleriyle genişler.

## 25. İmalat sırası ve tamamlanma ölçütleri

| Aşama | İmalat / kaynak noktası | Kapanış kanıtı |
|---|---|---|
| M0 | 125 komut +37 aday için şema, faz/etki, tanı ve test manifesti; `src/meta/` hedef modülleri | Ad/alias/şema tekliği, canlı/plan ayrımı ve hiçbir eksik tüketiciyi implemented göstermeyen envanter |
| M1 | preprocess_selector/engine/parser + B block/manifest adapter'larını birleştir | Seçicisiz ortak motor; PP/CLI seçimleri kaldırılmış; mevcut corpus ve PP dışındaki124 komutun gerçek legal-context etkisi; no-op eksikler kapanmadan tam kabul yok |
| M2 | `meta_registry`, `meta_session`, `meta_scanner`, `meta_eval`, `meta_modules` hedef modülleri; ortak işleyici adapter'ları | META aynı PP çekirdeği; tipli rutin/modül/alias; kapsam, çağrı, döngü, limit ve hata yolları |
| M3 | `MetaBindAST`, typed reflection/query; main_program_entry hook'ları | INCLUDE/FOREACH sonrası doğru AST hedefi, stale ref tanısı, inheritance/visibility/opaque/type testleri |
| M4 | `meta_generators`, `meta_emit`, normal-source birimleri ve bounded yeniden giriş | İlk gerçek tipli wrapper + EQ/HASH/serializer üretimleri; üretilen rutinler gerçek çağrıyla çalışır; kaynak izi ve çakışma testleri |
| M5 | origin/dependency/cache/preview/trace | Aynı girdi aynı çıktı; yalnız ilgili girdide invalidation; cache cold/hit eşliği; CWD/out-root ve paralel oturum izolasyonu |
| M6 | `meta_pass_manager`, AST/MIR transaction ve analiz invalidation | Yanlış patch reddi, rollback, gerçek değişen çıktı; korunması gereken semantik için motor eşliği |
| M7 | check/compare araçları ve bağımsız kabul oracles | Gerçek program çalıştırmaları; timeout/skip/ret başarı diye sayılmaz; eski sağlam sürüm karşılaştırması |
| M8 | Komut/üretici modülü üretimi, compiler tablo/pass/patch geliştirme ve bootstrap sürücüsü | META kendi modülünü genişletir; bağımsız aday A/B ve kaynak/davranış karşılaştırması |
| M9 | MIRModule metaRecords + canonical bridge; AST/legacy/native/JS/WASM gerçek tüketiciler; alan modülleri | Kayıpsız metadata, gerçek export/binding/reflection/serializer/route tüketimi; ABI/ownership/target kuralları |
| M10 | V2/CLI/IDE/şema/örnekler, migration ve sorun bazında final kapılar | Her vaat edilen komut/üretici için pozitif kabul; S/G kayıtları yalnız kanıtlı alt kapsamıyla kapanır |

M numarası tek başına düz çizgi değildir: M3→M4 üretimi AST tip bilgisine;
M3 + M6 + M9 backend ortaklığına; M5 + M7, M8 bootstrap'e ön koşuldur.
MIR snapshot/bridge sözleşmesinin iskeleti M3 ile kurulmalıdır. Bir komutun
katalogdaki owner_milestone alanı tasarım sahibidir, çalıştığına dair kanıt değildir.

İlk küçük generator veya yalnızca registry/scanner eklenmesi genel META
hedefini tamamlamaz. M10 kapanışı için M0 manifestindeki zorunlu kapsamın
tamamı gerçek etki oracles'ıyla doğrulanır. Mevcut generator/type/backend
eksikleri ret testiyle kapatılmaz; ilgili S kaydında açık kalır.

Takip: S-136 ana şemsiye; S-321/G-ONISLEM-15 birleşme; S-286/G-META-1
REM bağlama; S-405/G-HEDEF-15 generator, meta koleksiyonu ve kaynak enjeksiyonu.
S-403/G-HEDEF-13 kütüphane tipi ailesi, S-404/G-HEDEF-14 paket/sağlayıcı
sözleşmesi bağımlılıklarıdır; META görevleri diye yeniden adlandırılmaz. İmalat takip listesi
`../../ai_koordinasyon/META_BIRLESIK_IMALAT_PLANI_20261020.md` içindedir.
Bu plan güncellemesi S-030/S-031 compiler işlerini iptal veya tamam
saymaz; bu tur onların kodlama sırası değiştirilmez. Compiler kodu bu plan güncellemesiyle değiştirilmez.

### 25.1 Somut kabul senaryoları

| Kimlik | Pozitif etki / bağımsız oracle | Hata ve gerileme yolu |
|---|---|---|
| A01 | Raw/PP_RUN/META için aynı komut kimliği ve sürümü; PP dışındaki124 mevcut yönergenin legal-context çıktısı | PP seçimi bulunmaz; kaldırılan girişler reddedilir; kayıt var/işleyici yok destek sayılmaz |
| A02 | META FOREACH+IF+TEMPLATE+INCLUDE birlikte normal kaynak/asset/manifest üretir | Yanlış blok, literal içi yönerge ve eksik girdi kaynak konumuyla tanılıdır |
| A03 | PP_RUN sonucu POST'ta belge, AST_TYPED'da normal GeneratedUnit olur | POST'ta CURRENT yazımı ve ilan edilmemiş reentry hata; sessiz atılan kaynak yok |
| A04 | INCLUDE/FOREACH ile çoğalan ATTR doğru iki ayrı fonksiyona bağlanır | Unknown ATTR/MIR/komut, yanlış hedef veya argüman açık tanı |
| A05 | Meta modülü tipli fonksiyon/komut/alias üretip yeni sürümde gerçekten kullanır | Alias/sürüm/ABI çakışması; modüller/derlemeler arası makro sızıntısı |
| A06 | QUERY gerçek CLASS/TYPE alanı ve işlev imzasını döndürür; sıradan bağımsız beklenen kayıtla eşleşir | Opaque/PRIVATE/yanlış faz/stale ref sorgusu hedef sözleşmesini aşmaz |
| A07 | Tipli wrapper42 verir; EQ/HASH ve serializer çıktısı gerçekten çağrılır, UTF-8/NUL/ondalık gidiş-dönüşü korunur | Beklenti generator'dan kopyalanmaz; çakışma/ABI/ownership ve eksik hedef kabulü engeller |
| A08 | Meta kaydı semantic/canonical MIR, optimize edilmiş hedef ve export manifestte aynı kimlik/origin ile görünür | Kopyalama/taşıma/silmede sarkan meta verifier hatası; sahte opcode kabul edilmez |
| A09 | İlan edilmiş anlam koruyan AST/MIR pass'i gerçek kodu değiştirir ve sonuç eşit kalır | Yanlış tip/CFG/target patch'i rollback; eski snapshot'ın hash'i değişmez |
| A10 | Cache cold/hit aynı kaynak/meta/artifact; bir başlık değişince yalnız bağımlı üretim yenilenir | Sürüm/hedef/ENV/profil değişimi invalidation; cache eksik girdiyi gizleyemez |
| A11 | Aynı girdiden farklı CWD/out-root ve paralel derlemelerde aynı mantıksal artifact hash'leri | CWD'ye yazım, yol kaçışı, oturum sızıntısı veya kaynak izi kaybı başarısızdır |
| A12 | Meta compiler için gerçek opcode/ABI tablosu ve kontrolü üretir; host build ayrı A/B adayları kurar | Tam/normalize hash ve davranış farkı ayrı; generated test tek oracle olamaz |
| A13 | COMPARE_TARGETS üretilen programı AST/MIR/native/legacy/JS/WASM'da gerçekten çalıştırır | Sadece emitter/verify PASS, ret, timeout veya SKIPPED eşlik başarısı değildir |
| A14 | Kayıtlı domain modülü source/manifest/doc/test çıktısını birlikte üretir | Yalnız isim kaydı veya işe yaramayan stub domain özelliğini tamamlamaz |

Tanı sözlüğünün zorunlu aileleri: META_UNKNOWN_COMMAND, META_BLOCK_REQUIRED,
META_UNKNOWN_ATTR, META_MIR_POLICY_NOT_IMPLEMENTED, META_PHASE_UNAVAILABLE,
META_ARG_TYPE, META_REGISTRY_CONFLICT, META_DEP_CYCLE, META_SOURCE_CYCLE,
META_BUDGET_EXCEEDED, META_STALE_REF, META_TARGET_UNSUPPORTED,
META_PATCH_CONFLICT, META_PATCH_INVALID, META_ABI_MISMATCH. Bunlar hedef
tanılardır; bugün compiler tarafından üretildikleri iddia edilmez.


### 25.2 — 20 Ekim son karar: PP seçicileri için uyumluluk yok

Önceki no-op geçiş planı iptal. S-321/M1'de `%%PP A/B`, `--pp`,
`--preprocessor` tamamen kaldırılır; kaynak/test/help/IDE taşıması aynı kabul
parçasıdır. Bugünkü125 raw ad tarihsel/canlı başlangıç envanteri olarak korunur;
PP çıkarılınca ortak API'nin mevcut komut hedefi124 olur. PP_RUN da kaldırılmış
PP komutunu çağıramaz.37 yeni META adayı ve diğer raw komutlar bu kararla silinmez.
S-030 kodlama sırası korunur; META ve preprocessor imalatı sorun sırası geldiğinde.


## 26. 21 Ekim — yapısal sadeleştirme ve uygulama önceliği

Son kullanıcı isteği, önişlemci/MIR yapısal düzeltmesini öne aldı; §25.2'nin
S-030 sonrasını bekleme cümlesi bu dilim için geçersizdir. S-030 kalan görevleri
iptal veya tamam sayılmaz. Takip: ai_koordinasyon/MIR_PP_SADELESTIRME_GOREV_PLANI_20261020.md.

- Tek PP motoru: A/B seçicileri, raw PP başlığı ve iki CLI seçeneği kaldırıldı;
  eski seçimler hata verir. Tarihsel yardımcı klasör ayrı motor anlamına gelmez.
  Beş mükerrer ham blok tarayıcısı ortak tablo tarayıcısına taşındı; kapalı IF
  blokları yan etkisiz tüketilir, JS RUNTIME/GATED hedef politikası korunur.
- MIR: aynı doğrulanmış canonical örnek JSON ve yorumlayıcıda paylaşılır. Bu,
  tekrar işi kaldıran ilk adımdır; bütün veri yapıları birleşmiş değildir.
- Metadata yalnız hata konumu, gerçek test/export/FFI tüketicisi gibi somut
  yarara göre taşınır. ATTR/REM META bugün hâlâ uygulanmış değildir.
- META önce PP'nin aynı işleyicisini kullanan küçük, fazı/etkisi belirli arayüzle
  ilerler. Mevcut 124 tanınan PP başlığı, 124 eksiksiz özellik demek değildir.
- §16–25 ve37 yeni komut adayı ileri hedef olarak korunur. AST/MIR transaction,
  otomatik compiler patch/bootstrap ve bütün domain üreticileri bu ilk imalatın
  kabul kapsamı değildir; somut ihtiyaç ve pozitif yürütme kanıtı olmadan
  implemented sayılmaz. Başka dildeki her meta sözcüğünü kopyalamak ortak bir
  standart oluşturmaz. PP_RUN varsa yetkisiz dosya/yürütme veya yanlış faza
  geçiş arka kapısı olmayacak; güvenli alt küme etki sözleşmesiyle tanımlanacak.

Eleştiride geçen “endüstriyel derleyiciler AST/MIR dönüşümü yapmaz” iddiası doğru
değil: LLVM pass/analysis invalidation ve Rust procedural macro altyapıları var.
Rust'ın kararlı macro arayüzü TokenStream'dir; uXBasic AST belleğini sınırsız
paylaştırmayı haklı çıkarmaz. Önerilen sınırsız kendini değiştirme yerine
tekrarlanabilir kaynak/tablo üretimi ve bağımsız testler önceliklidir.
Kaynaklar: https://llvm.org/docs/NewPassManager.html ve
https://doc.rust-lang.org/reference/procedural-macros.html .

Ayrı aday ve kanıt: reports/mir_pp_20261020/SONUC.md. Ana binary otomatik
üstüne yazılmaz; önceki S-030 kaynak değişiklikleri korunur.
