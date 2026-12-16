# CL-01 ret tanıları: kaynak konumu ve kod taşıma izi

Tarih: 17 Kasım 2026. Yalnız mevcut kaynak ve `build/cl01_third_rejections_d6acf1_20261117/results.json` okundu. Yeni derleme, derleyici çalıştırması, test, RAG veya LLM isteği yapılmadı. Üretim kaynakları ve ortak takip belgeleri değiştirilmedi. Bu rapor sorun kapanışı değildir.

## 1. Mevcut D6 kanıtı ne gösteriyor?

Aday SHA256: `d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d`.

| Mevcut ret hücreleri | Sayı | JSON sonucu |
|---|---:|---|
| Parser retleri | 12 | Kaynak konumu biliniyor; `PARSER_DIAGNOSTIC`. |
| Semantic retleri | 66 | Sidecar `source.line=0`, `source.col=0`, `known=false`. |
| Semantic CONST retleri | 12 | İki program × altı motor; kod `UXB_CONST_ASSIGNMENT`. |
| Diğer semantic retleri | 54 | Kod `UXB_SEMANTIC_FAILED`. |

78/78 ret eşliği, konumların doğru olduğu anlamına gelmez. Mevcut koşucu `knownSourceLocations=false` bilgisini kaydediyor; geçme ölçütü ayrı olarak kod/katman/ileti eşliğini denetliyor.

### Terminal JSON için ayrı doğrulama

Yalnız semantic 66 hücrenin mevcut `stage.stdout` JSON'ları okundu. Bunlar sidecar'dan farklı bir üretim yoludur:

- 24 hücre: `code=E.0210`, `layer=AST`; `details` içinde `explicit cast` var.
- 30 hücre: `code=E.0300`, `layer=Semantic`; `explicit cast` yok.
- 12 hücre: `code=UXB_CONST_ASSIGNMENT`, `layer=Semantic`.

Örneğin `global_array_index_range.uxb / AST` hücresi:

```text
stdout.code   = E.0210
stdout.layer  = AST
stdout.details = Semantic gate basarisiz: semantic-step3: type: assignment requires explicit cast TYPE_I32 to TYPE_I8
sidecar.code  = UXB_SEMANTIC_FAILED
sidecar.layer = semantic
```

Bu, yalnız iki kanalın farklı ad kullanması değildir: semantic hata gerçekten terminalde AST hatası sınıfına sokulmuştur. Ortak kök `error_system_adim45.fbs:342` satırındaki `InStr(m, "ast")` kontrolüdür. `cast` sözcüğünün içindeki `ast`, daha sonra gelen semantic kontrolünden önce eşleşir. `UXBErrorLegacyJson45` (`:482–497`) bu sınıflandırıcıyı kullanır. Sidecar kendi stage değerini kullandığı için aynı yanlış sınıfa düşmez.

### Parser terminal akışının tamamlayıcı incelemesi

Önceki alt bölüm yalnız semantic 66 hücreyi ele alıyordu. Parser'ın mevcut 12 hücresinin `stage.stdout` alanı da ayrıca incelendi: `json.JSONDecoder.raw_decode` ile boşluklar geçilerek akıştaki bütün JSON nesneleri sırayla okundu; ilk nesneden sonra kalan veri göz ardı edilmedi. Her hücrede iki nesne, toplam 24 nesne var. Yeni derleyici veya test çalıştırılmadı.

| Parser programı | Motor hücresi | Birinci terminal nesnesi | İkinci terminal nesnesi | Sidecar |
|---|---:|---|---|---|
| `extra_arg.uxb` | 6 | `E.0010 / CLI`, `CDBL expects exactly 1 argument(s)`, gerçek konum metni `1:17` | `E.0010 / CLI`, parse raporunun yazıldığı `.../extra_arg/.../parse_errors.txt` yolu | `PARSER_DIAGNOSTIC / parser`, satır 1, sütun 17, `known=true` |
| `no_arg.uxb` | 6 | `E.0010 / CLI`, `CSNG expects exactly 1 argument(s)`, gerçek konum metni `1:13` | `E.0010 / CLI`, parse raporunun yazıldığı `.../no_arg/.../parse_errors.txt` yolu | `PARSER_DIAGNOSTIC / parser`, satır 1, sütun 13, `known=true` |

Birinci nesnede CLI sınıfı gerçek bir sınıflandırma hatasıdır: bozuk bir CLI seçeneği değil, programın ilk satırındaki builtin çağrısının argüman sayısı reddedilmektedir. `error_system_adim45.fbs:334`, `InStr(m, "cli") Or InStr(m, "arg")` eşleşmesini parser kontrolünden (`:341`) önce yapar. İlk mesajdaki `argument(s)` içindeki `arg`, sınıfı CLI'a çevirir. Parser mesajında `parse` ve `[PARSER_STMT_FAIL]` de bulunmasına rağmen sonraki kontrole sıra gelmez.

İkinci nesne ayrı bir parser kusuru değildir: `main_program_entry.fbs:856–858` önce parsing failure mesajını, sonra raporun yazıldığı yol mesajını iki ayrı `UxbError` çağrısıyla basar. İkinci mesajın yolundaki `extra_arg` / `no_arg` da aynı `arg` eşleşmesini tetikler. Bu kayıt, rapor adresini bildiren ek terminal mesajıdır; ikinci bağımsız derleme hatası veya ikinci ret hücresi olarak sayılmamalıdır. Bir stdout alanında iki JSON nesnesi olması, tek başına bu raporda bir JSON biçim hatası ilan edilmemiştir; mevcut akış iki mesajı taşımaktadır.

`PARSER_DIAGNOSTIC` ile `E.0200` gibi genel legacy parser kodlarının farklı olması tek başına kusur değildir. Benzer şekilde `semantic` ile `Semantic` harf farkı ve `phase=legacy` tek başına yanlış katman sayılmadı. Buradaki kanıt, kaynak programın parser hatasının gerçekten **CLI** diye etiketlenmesidir; kod adı eşitliği zorlanarak bulunmuş bir fark değildir.

### 78 hücre için kesin yanlış-katman kapsamı

Sayım, her hücrenin asıl hata mesajı olan ilk terminal diagnostic'ini esas alır; ek parse raporu adresi mesajları ayrıca yeni hücre sayılmaz.

| Asıl ret katmanı | İncelenen hücre | Terminalde yanlış katman | Somut neden |
|---|---:|---:|---|
| Semantic | 66 | 24 | `explicit cast` → `ast` alt dizesi → AST |
| Parser | 12 | 12 | `argument(s)` → `arg` alt dizesi → CLI |
| Toplam | 78 | 36 | İki ayrı mesaj-tahmini çakışması |

Bu toplam, 66 semantic hücrenin kaynak konumu kaybından ayrı bir ölçüdür. Sidecar'ın 78 hücredeki beklenen layer eşliği korunurken, terminalin 36 asıl hata nesnesi yanlış katmandadır. İkinci parser mesajlarındaki 12 CLI etiketi gözlenmiştir fakat toplamı 48'e şişirmek için kullanılmamıştır. Üretim düzeltmesinden sonra terminal ve sidecar aynı yapılandırılmış diagnostic'i kullanmalı; rapor adresi mesajı da asıl kaynak diagnostic'inden ayrı tutulmalıdır.

## 2. AST'de konum var; hangi noktada kayboluyor?

| Aşama | Gerçek yol | Taşınan / kaybedilen bilgi |
|---|---|---|
| Parser | `src/parser/parser/parser_shared.fbs:645–650` `MakeNodeFromToken` → `ASTNewNode` | Token'ın dosyası, satırı, sütunu, offset'i, uzunluğu ve metni AST'ye aktarılır. |
| AST | `src/parser/ast.fbs:47–75`, `:534–536` `ASTSourceLocationOf` | `sourceFile/lineNo/colNo/sourceLength/sourceOffset/lexemeSnippet` hazırdır; mevcut ortak `SourceLocation` üretilebilir. |
| EACH kontrolü | `src/semantic/semantic_step3_gate.fbs:1607–1711` | `eachNode`, `sourceNode`, `bindingIndex` ve resolved declaration biliniyor; başarısızlık yalnız `errText` ve `Return 0` ile çıkıyor. Konum taşıyıcısı doldurulmuyor. |
| Atama helper'ı | `Step3CheckAssignmentExpression` (`:1481–1495`), `type_check_assign.fbs:5–18`, `type_coercion.fbs:13–27` | Literal aralığı / tür uyuşmazlığı / açık cast gerektiği yalnız metin olarak döner. Genel type helper'ının AST bilmemesi doğrudur; çağıran gate bu metni gerçek düğüme bağlamalıdır. |
| Semantic geçiş | `semantic_pass_tail.fbs:1899–1902` | `semantic-step3:` öneki eklenir; düğüm/span eklenmez. |
| Gate sonucu | `semantic_gate_orchestrator.fbs:19–28`, `:60–66` | `UXBSemanticGateResult` yalnız `errorText` ve durum bayrakları taşır; diagnostic/span alanı yoktur. |
| CLI | `main_program_entry.fbs:889–901` | Ortak hata builder'ına yalnız stage, mesaj ve ana kaynak yolu verilir; `ps` veya hata düğümü verilmez. |
| Failure builder | `main_output_contract_bridge.fbs:682–716`, `:759–774` | Mesaj içindeki eski `@satır:sütun` / `[satır:sütun]` biçimleri aranır. EACH iletisinde bunlar olmadığından 0/0 kalır. Ana kaynak dosyası ve sabit uzunluk 1 ile `SourceLocation` yapılır. |
| Ortak diagnostic | `common/diagnostic.fbs:119–156` | Gelen konum alanlarını aynen saklar. Burada satır 0'a çevrilmiyor. |
| JSON yazıcı | `common/diagnostic.fbs:183–197` | Saklanan satır/sütunu aynen yazar; ikisi pozitif değilse dürüstçe `known=false` üretir. Konum kaybının kökü exporter değildir. |

`UXBSemanticDiagnostic` zaten `code/message/astNode/severity` alanlarına sahiptir (`semantic_diagnostics.fbs:4–16`). Ancak CL-01 çıkışında kullanılmaz. `UXBSemanticFail` bile (`:18–20`) yalnız kodu mesajın başına ekleyip metin döndürür; diagnostic nesnesini iletmez.

## 3. CONST özel kodu niçin korunuyor?

EACH CONST guard'ı `UXB_CONST_ASSIGNMENT:` ile başlayan metin üretir (`semantic_step3_gate.fbs:1630–1633`). `UXBOutputContractFailureCode` (`main_output_contract_bridge.fbs:743–756`) bu işareti açıkça tanır. Diğer atama helper'ları `type: assignment ...` gibi metinler döndürür; aynı whitelist'te bunların yapısal kodu yoktur. Sonuç `UXB_` + stage + `_FAILED`, yani `UXB_SEMANTIC_FAILED` olur.

Dolayısıyla iki ayrı taşıma eksiği var:

1. Gerçek düğüm/span, gate ile CLI arasında metne indirgeniyor.
2. Tip hatasının yapısal nedeni de metne indirgeniyor; özel işaret tanınırsa kod kurtuluyor, tanınmazsa genel stage kodu kullanılıyor.

Parser'ın bu koşuda konumu bilmesi bütün parser yolunun zaten yapısal olduğunu göstermez. `parser_diagnostic_bridge_adim16.fbs:12–40`, mevcut `[satır:sütun]` mesajını çözüyor; `:44–65` parseErrors listesinden bu mesajları alıyor. Bu koşudaki parser arity mesajları konum metni içerirken EACH semantic mesajları içermiyor.

## 4. Mevcut kapsama özgü küçük ortak çözüm taslağı

### A. Konumu üreticide yakala, ortak taşıyıcıdan geçir

Atama helper'larına AST bağımlılığı ekleme. EACH gate, helper `0` döndürdüğünde zaten bildiği gerçek düğümle hata bağlamı oluştursun. Yeni bir paralel hata sistemi yerine mevcut `UXBSemanticDiagnostic` ve `SourceLocation` kullanılmalı. Bu bağlam `SemanticAnalyze` → `UXBSemanticGateResult` → CLI boyunca açıkça taşınmalı; önceki derlemeden kalabilecek gizli global “son düğüm” alanına güvenilmemeli. Mevcut string dönüşü uyumluluk için korunabilir.

Konum seçimi:

- Scalar öğenin türü veya literal aralığı hatalıysa `ASTSourceLocationOf(ps.ast, sourceNode)`.
- ARRAY öğesiyle hedef bağlama uyuşmuyorsa gerçek EACH kullanım düğümü; ilgili declaration ayrıca ilişkilendirilebilir. Declaration satırını yanlışlıkla hatanın asıl kullanım yeri yapma.
- CONST hedef veya ikinci ordinal/cursor bağlayıcısı hatalıysa gerçek `eachNode` konumu. Parser şu anda bağlayıcı adlarını `value/op` içinde saklıyor; ayrı item/index token düğümü tutmuyor. Bu nedenle eldeki doğru FOR/DO span'ı kullanılabilir; isim sütunu tahmin edilmemeli.
- Düğüm veya kaynak eşlemesi gerçekten yoksa konum bilinmeyen kalmalı. Satır 1, son okunan token, en yakın isim eşleşmesi veya ana dosyadaki tahmini satır kullanılmamalı.

EACH düğümü `parser_stmt_flow.fbs:370` ve `:507` içinde FOR/DO token'ıyla kurulur. Bu gerçek kullanım çapasıdır; tek başına bağlayıcı adının tam sütunu olduğu iddia edilmemelidir. INCLUDE/makro durumunda AST'nin `sourceFile` değeri korunmalı; her hataya ana `sourcePath` zorla yazılmamalıdır.

### B. JSON'a ulaşınca konumu yeniden mesajdan arama

CLI, yapılandırılmış bağlam varsa mevcut `UXBDiagnosticPushBilingual` işlevini gerçek `SourceLocation` ile kullansın. `UXBOutputContractPushFailureDiagnostic` içindeki eski mesaj çözümleme yolu yalnız yapılandırılmış konum sunmayan eski üreticilerin uyumluluk fallback'i olarak kalsın.

Bu ilk dar değişiklikte mevcut kamu kodları korunarak konum kaybı giderilebilir; yeni hata adı veya yeni kullanıcı dil kararı gerekmez. Daha ayrıntılı type kodu taşınacaksa mevcut `SEM_E_INVALID_CAST` / `SEM_E_TYPE_MISMATCH` gibi semantic kodlar üreticide yapısal olarak seçilip taşınmalıdır. Yeni bir mesaj-substring tablosu bu kökü çözmez. Bu ayrıntılandırma eski kod beklentileriyle açıkça uzlaştırılmadan 78 hücrenin geçmiş sonucu yeniden adlandırılmamalıdır.

### C. Terminal ve sidecar aynı diagnostic'i kullansın

CL-01 semantic çıkışında terminal JSON'u `UxbError` üzerinden yeniden tahmin ettirmek yerine ortak diagnostic nesnesiyle mevcut `UXBErrorStructuredJson45` / yapılandırılmış error-center yoluna bağlamak en küçük ortak çözümdür. Böylece `explicit cast` içindeki `ast` sözcük parçası katman seçemez. Eski metin terminali için mevcut okunabilir mesaj korunabilir. Yalnız sınıflandırıcı sırasını değiştirmek konum taşıma eksiğini çözmez.

## 5. Sonraki uygulama için kabul ölçütleri

Bu raporda çalıştırılmadı; yeni aday gerektiğinde uygulanacak denetimlerdir:

- Mevcut 78 ret, ret olarak kalır; konum düzeltmesi programı kabul ettirmez.
- 66 semantic hücrede gerçek hatalı ifade/EACH kullanımından gelen dosya, satır ve sütun doğrulanır; bütün motorlar aynı kaynağa bağlanır.
- Çok satırlı scalar liste ve INCLUDE örneği, yalnız ana dosya/satır 1 yazan sahte çözümü yakalar.
- Düğümsüz hata için `known=false` korunur; önceki testin konumu yeni hataya sızmaz.
- `explicit cast` içeren semantic hatanın terminal JSON'unda `layer=AST` olmaması ayrıca denetlenir. Sidecar ile terminal aynı yapısal hata bağlamını taşımalıdır.
- JSON yazıcısı ve mevcut dedup/occurrences davranışı korunur. Ham eski 0/0 ve yanlış AST sınıfı kanıtları silinmez.

## 6. İnceleme kimlikleri

| Dosya | SHA256 |
|---|---|
| `build/cl01_third_rejections_d6acf1_20261117/results.json` | `BFAC6F148B4C4D9B18BC4DD6508B92365879F020E84E39CF2295C71BB8295F68` |
| `src/semantic/semantic_step3_gate.fbs` | `174E59FE224F38B4FBBD368065E697A080D5715C9A122621611DDA52635E66F4` |
| `src/semantic/semantic_diagnostics.fbs` | `EA45722C9FCDFCA4FDB75B3F079019C415AFDF9FE1E5CD19218145E40072BF09` |
| `src/semantic/semantic_gate_orchestrator.fbs` | `932E4012130CF925050603734CBBE61BBF49CFFEAD84E7948D03EE49AC5E57B4` |
| `src/main_output_contract_bridge.fbs` | `7EF0E9C22783344653D79500804D163BE7E6F00333D7A295BB9CC9791F16CA7E` |
| `src/common/diagnostic.fbs` | `A791381A17914D64EB0D6060F787F65192F016A4151A845B13FD44046FF22415` |
| `src/common/error_system_adim45.fbs` | `0B671A17F218DEB7F26481E84C1C383109365842F454EFF6E1D06A8D5B826CBC` |
