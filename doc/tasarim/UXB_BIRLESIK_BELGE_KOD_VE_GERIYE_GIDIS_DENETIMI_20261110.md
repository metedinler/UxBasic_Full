---
tarih: "2026-11-10"
tur: "Kaynak kod ve tasarım denetimi"
ai_uretimi: true
insan_dogrulamasi: "bekliyor"
durum: "Altı motorlu seçili testlerle desteklenmiş inceleme; genel ürün kabulü değil"
---

# Birleşik belgenin iç tutarlılık, kaynak kod ve geriye gidiş denetimi

**Sonuç: Evet, düzeltilmesi gereken anlatım ve sözleşme boşlukları var.** Önceki birleşik belge tarihçe ve kapsam başvurusu olarak kullanılabilir; doğrudan her satırı uygulanacak nihai imalat şartnamesi sayılamaz. Özellikle EACH kaynaklarının aynı davranışa sahipmiş gibi anlatılması mevcut programları değiştirebilir. İnceleme ayrıca mevcut kaynakta iki sessiz yanlış sonuç örüntüsü gösterdi: skaler EACH değerlerinin bozulması ve STRING sabitinin AST yolunda sıfıra dönüşmesi. Bunlar yeni plan uygulanınca oluşmuş hatalar değildir; bugünkü kodda vardır. AST'deki iki örnek aynı tamsayı fallback kökünü, legacy float örneği ayrıca tip bilgisiz yükleme/saklama kökünü işaret ediyor.

Bu rapor, **altı somut bulguyu** ve bunlardan ayrı **dokuz uygulama riskini** kaydeder. Risklerin hepsi “belge yanlış” anlamına gelmez: bir bölümü birleşik belgede doğru biçimde açık bırakılmıştır ve kodlama sırasında korunması gereken kapıdır. Onaylanmış NAN/NONE/ANY yönünü iptal etmiyorum; temsil, ABI ve geçiş kuralları tamamlanmadan mekanik değişiklik yapılmasının tehlikesini gösteriyorum.

Kodlama için ayrı plan: [uygulama planı](UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md).

## 1. İncelenen sürüm, kaynak ve yöntemin sınırı

İncelenen belge: [9 Kasım birleşik dil gelişimi belgesi](UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md). İçerik SHA-256:

```text
7383a17358d7339fd24bcaec29b1c7e80b993428b1d26ef88aa365542a68b1bb
```

Bu klasördeki kopya, önceki `docs/tasarim` dosyasıyla byte olarak aynıdır. Denetlenen tarihsel içeriği değiştirmedim; düzeltme önerileri bu ayrı rapordadır. Yeni rapor ve planın konumu kullanıcının son talimatına göre **`uxb/doc/tasarim`** olmuştur. Test kaynakları ise çalışma alanı kurallarına uygun `tests/design_review_20261109` altındadır.

Aktif kaynak `uxb/src` ile ilgili native ve kütüphane sağlayıcılarıdır. İncelemede parser, type binding, semantic gate, iterator lowering, AST yürütme, iki native emitter, JS/WASM tip yolları, ABI ve terminal kaynakları doğrudan okundu. `src` içindeki bütün dosyaların bütün satırlarının denetlendiği veya compiler’ın bu tur yeniden derlendiği iddia edilmez.

Çalıştırılan aday `bin/uxb_claude_s739b.exe`; native doğrulamada `build/runtime/codex15` açıkça seçildi. Aday SHA-256:

```text
08450d290fb28126d0306ae0a9747e1d2f6e9b5ac8712cf0802eb1851bd10277
```

Doğru runtime DLL SHA-256:

```text
da533ac75f365e0ad1898f58e6c9a0cff637d30cc334453ec462f7a33354a2fb
```

İlk koşuda native araç varsayılan `bin` runtime’ını seçti. Bunun hash’i farklıydı ve iki VAL sonucu bozuldu. **Bunlar compiler kusuru sayılmadı.** İlk sonuçlar korundu; altı programın iki native motor hücresi açık `UXB_NATIVE_RUNTIME_DIR=.../codex15` ile yeniden ölçüldü. Son tabloda doğru eşleşmeli tekrar kullanıldı.

GitNexus sorgusu ve `MIRLowerArrayEachLoop` context çağrısı kullanıldı. Sorgu çalışır program akışı döndürmedi; sembol ve aday bağlantılar verdi. Context içinde ilgisiz `uxtensor:Dim` bağlantısı da vardı. Graph sonucu otomatik doğru çağrı grafiği sayılmadı; dosya ve gerçek lowering kodu esas alındı.

## 2. Yeni canlı testin özeti

Sekiz olumlu program × altı motor = **48 benzersiz motor hücresi**: **40 doğru çalışma, 8 başarısız hücre**. Sekiz başarısız hücrenin **beşi mevcut destek/bağlama eksikliği**, **üçü sessiz yanlış sonuç**. Ayrıca üç olumsuz program AST ve MIR’de ölçüldü: **6/6 beklenen ret**.

| Program | AST | MIR | MIR-x64 | AST-x64 | JS | WASM |
|---|---|---|---|---|---|---|
| Keyfî alt indis: `array_index` | Doğru | Doğru | Doğru | Doğru | Doğru | Doğru |
| Dizi öğesini gövdede değiştirme: `array_mutation` |10,99 |10,99 |10,99 |10,99 |10,99 |10,99 |
| DICT anahtar/değer: `dict_pair` | Doğru | Doğru | Doğru | Açık ret | Host bağı eksik | DICT_NEW bağı eksik |
| DO EACH sırasında ekleme: `do_append` | Doğru | Doğru | Doğru | Açık ret | Doğru | LIST_NEW bağı eksik |
| F64 scalar listesi: `scalar_float` | **1,3 yanlış** | Doğru | Doğru | **Ham bitler yanlış** | Doğru | Doğru |
| Integer snapshot/live: `scalar_timing` | Doğru | Doğru | Doğru | Doğru | Doğru | Doğru |
| STRING sabiti: `string_literal` | **0,0 yanlış** | Doğru | Doğru | Doğru | Doğru | Doğru |
| Eski VAL sözleşmesi: `val_legacy` | Doğru | Doğru | Doğru | Doğru | Doğru | Doğru |

Buradaki “Doğru” ilgili fixture’ın beklenenine göredir; yeni tasarımın tamamına değildir. Özellikle `array_mutation` mevcut davranışı saptar; bütün diziler için yeni snapshot kararı verilmiş olduğu anlamına gelmez. `string_literal` oracle’ı birleşik belgedeki literal=tek scalar anlatımıyla ve çalışan beş motorla aynıdır.

Olumsuz örnekler: `CDBL(1,2)` ve `CSNG()` parser’da arity hatası verdi; `FALSE ANDALSO CINT("5")` kısa devreye rağmen derleme zamanında ortak metin tür hatası verdi. Sonuncusu çalışma anı kısa devreyle derleme zamanı denetiminin ayrı olduğunu gösterir.

Makine kanıtı: [CANLI_TEST_SONUCLARI.json](UXB_DENETIM_20261110_KANIT/CANLI_TEST_SONUCLARI.json). Ham komut/exit/çıktılar `build/design_review_20261109_*` sonuç dosyalarında saklanır. Hiçbir başarısız hücre doğru sonuç gibi sayılmadı. Genel S030 veya ürün kapanışı yapılmadı.

## 3. Altı somut bulgunun listesi

| Kimlik | Tür | Etki | Yer |
|---|---|---|---|
| DR01 | Belge/kod anlam farkı | Dizi indisi ve DICT değeri yanlış bağlanabilir | Birleşik belge §7.1; gerçek EACH bağlama |
| DR02 | Mevcut/gelecek davranışın karışması | Canlı okuma, sınırsız kaynak büyümesi sanılabilir | §7.2; LIST iterator uzunluğu |
| DR03 | Yetersiz snapshot ayrımı | Dizi çıktısı ve RAM maliyeti sessiz değişebilir | §7.2; ARRAY ve LIST farklı yolları |
| DR04 | Doğrulanmış kaynak kusuru | F64 skaler liste AST/native legacy’de bozuluyor | AST `feValues`, legacy RAX yolu |
| DR05 | Doğrulanmış kaynak kusuru | STRING sabiti AST’de sıfıra dönüşüyor | AST scalar fallback |
| DR06 | Terim/anlatım belirsizliği | Kısa devrede derleme denetimi atlanabilir sanılıyor | §3.2’de “parse işlemi gerçekleşmez” |

### DR01 — İkinci EACH değişkeninin her yerde “sıra numarası” olması yanlış

Birleşik belge §7.1, V2’den ikinci değişkenin 0’dan başlayan sıra numarası olduğu anlatımını taşıyor. Hemen yanındaki genel kaynak listesi bu cümleyi bütün kaynaklara genişletmeye elverişli. Canlı kaynak daha farklı:

| Kaynak | Birinci değişken | İkinci değişken |
|---|---|---|
| ARRAY | Öğe | **Gerçek dizi indisi**; alt sınır 2 ise 2’den |
| LIST | Öğe |0’dan başlayan sıra |
| SET | Üye |0’dan başlayan sıra |
| DICT | Anahtar | **İlgili değer**, sıra değil |
| STRING değişkeni | Kod noktası metni |0’dan başlayan karakter sırası |
| Virgüllü scalar listesi | Değer |0’dan başlayan sıra |

Kaynak: `src/runtime/exec/exec_stmt_flow.fbs:833` içinde `idxValue.intValue = rawIndex`; aynı dosya 1032 sonrasındaki DICT kolunda ikinci değişkene `itemValue` atanıyor. MIR tarafında `src/semantic/iterator_lowering.fbs:286` indexName’i; DICT kolu 362 sonrasında `DICTVALUEAT` sonucunu kullanıyor.

Canlı fixture:

```basic
DIM a(2 TO 3) AS I32
a(2) = 10
a(3) = 20
DIM x AS I32
DIM i AS I32
FOR EACH x, i IN a
    PRINT i
    PRINT x
NEXT
```

Altı motorda çıktı `2,10,3,20`.0,10,1,20 değil. DICT fixture’ı destekleyen üç motorda `a,40,b,50` verdi; ikinci değişken 40/50’dir.

**Geriye gidiş tehlikesi:** Tek iterator adapter’ında her ikinci değişkeni ordinal yaparsak çalışan array-index kullanan kod ve DICT key/value programı bozulur. Çözüm, descriptor’da `second_binding_role` anlamını kaynak türüyle taşımaktır. Mevcut indeks/değer yerine sessiz ordinal getirilmemeli. Yeni genel iterator’ün ayrıca sıra istemesi farklı, açık bir API tasarımıdır.

### DR02 — Mevcut DO EACH, LIST büyüdükçe sonsuza kadar ilerlemiyor

§7.2’deki “gövdede sürekli eleman eklenirse bitmeyebilir” cümlesi, genel canlı iterator riskini anlatırken bugünkü DO EACH’e aitmiş gibi okunabiliyor. Mevcut LIST/DICT/SET yolunda öğe sayısı girişte bir kez alınır. Değerler DO’da canlı okunur; **gezi uzunluğu sabittir**.

Kaynak: `exec_stmt_flow.fbs:1032` → itemCount; ardından `For itemPos=0 To itemCount-1`. MIR `iterator_lowering.fbs:78` → LISTLEN srcLen başta; döngü koşulu hep aynı srcLen’i kullanıyor. STRING ise başta alınmış değer üzerinden geziliyor; DO’da değişkeni tekrar atamak metni yeniden okumuyor.

`do_append.uxb`: başlangıçta 10,20 olan LIST’in ilk turunda 30 eklenir. Destekleyen AST/MIR/MIR-x64/JS yolları `10,20,2,3` verdi: iki gövde çalıştı, kaynak uzunluğu 3 oldu. Yeni eklenen 30 bu turda gezilmedi.

**Düzeltilecek sözleşme:** “Mevcut DO EACH: başlangıç sayısı sabit, öğe içeriği canlı. Gelecek producer/stream iterator’ünde bitiş davranışı provider tarafından ayrıca tanımlanır.” Her Next’te LISTLEN’i yeniden hesaplamak bug fix değil, bitiş anlamı değişikliğidir. Açık karar ve geçiş kuralı olmadan yapılmamalı.

### DR03 — ARRAY ile LIST’in snapshot davranışı şu anda aynı değil

§7.2 snapshot ayrımını tartışıyor ama bugünkü ARRAY özel yolunu somutlaştırmıyor. Mevcut FOR EACH ARRAY sonraki öğeyi gövde bittikten sonra okur; başta değer kopyası oluşturmaz. LIST’in FOR yolu ise öğeleri ayrı snapshot’a alır.

```basic
DIM a(2 TO 3) AS I32
a(2) = 10
a(3) = 20
DIM x AS I32
FOR EACH x IN a
    PRINT x
    a(3) = 99
NEXT
```

**Altı motorda 10,99** ölçüldü. Tam value snapshot olsaydı 10,20 beklenirdi. AST her tur ExecGetArrayElement; MIR her tur LOAD_INDEXED üretiyor. LIST’teki ayrı snapshot algoritmasını ARRAY’e otomatik kopyalamak çıktıyı ve RAM maliyetini değiştirir.

BSS’nin yeni sığ snapshot hedefi korunabilir. Ancak bunun mevcut ARRAY davranışından ayrıldığı açık yazılmalıdır. “Eski sistemi bozmadan” ile “bütün ARRAY’ler artık başta kopyalansın” aynı anda kendiliğinden sağlanamaz. İstenen yeni semantik, bir sürüm/özellik geçişi olarak ele alınmalı; bu rapor yeni kamu profili adı icat etmiyor.

RAM: mevcut sayısal dizi dolaşımı esasen cursor durumudur; baştan n×stride snapshot eklemek O(n) ek depo ve managed öğelerde owner tutma maliyeti getirir. Bu maliyetin ölçülmeden bütün eski FOR EACH’e yüklenmesi geriye gidiş olabilir.

### DR04 — F64 scalar EACH listesi gerçekten bozuluyor

```basic
DIM x AS F64
FOR EACH x IN 1.25, 2.75
    PRINT x
NEXT
```

Beklenen 1.25/2.75. AST 1/3 verdi; AST-x64 yaklaşık `4.94e-324 / 1.48e-323` verdi. MIR/MIR-x64/JS/WASM doğru.

**AST kökü:** `exec_stmt_flow.fbs:1165` içindeki `feValues(Any) As Integer`, `ExecEvalNode` ve `ExecSetVar` sayısal değeri daha gövde başlamadan integer’a indiriyor. DO EACH’in scalar fallback’i de integer değişken ve ExecEvalNode kullanıyor; bu ikinci yol kaynakta aynı risk taşır, bu tur için DO-F64 ayrıca yürütülmüş sayılmıyor.

**Legacy kökü:** `code_generator.fbs:6713` içindeki X64EmitForEachStmt her scalar öğeyi X64EmitExprToRax ile alıp tipli yükleme/saklama yerine genel geçicilere koyuyor. Sonra F64 hedefe bu ham integer sözleri taşınıyor. 1 ve 3 bit desenlerinin double gibi okunması görülen çok küçük sayıları açıklar. DO yolu 6795 sonrasında aynı genel RAX yaklaşımında.

**Doğru düzeltme yönü:** AST snapshot’ı Integer dizisi değil, mevcut ExecValue tipli değerleri taşımalı; target binding mevcut declared-type kuralına bağlanmalı. Legacy yolunda source type, snapshot slot type ve target type birlikte korunmalı; F32/F64 yükleme/saklaması mevcut typed helper’larla yapılmalı. Float’ı bir defa kesip “artık doğru I32” demek bu programı düzeltemez.

Bu bir yeni dil tipi gerektirmez. Pair benzeri yeni builtin ekleme yoktur. Mevcut F64 değeri kaybedilmeden taşınmalıdır. STRING aynı fallback’i kullandığı için aşağıdaki bulguyla ortak kök olarak kapatılmalıdır.

### DR05 — STRING sabiti AST’de tek scalar yerine sıfır oluyor

```basic
DIM c AS STRING
DIM i AS I32
FOR EACH c, i IN "ab"
    PRINT c
    PRINT i
NEXT
```

Birleşik belgedeki tarihsel literal=tek scalar anlatımı ve çalışan beş motor `ab,0` sonucunu veriyor. AST `0,0` verdi. Bu örnek `STRING değişkenini karakter karakter dolaşma` örneği değildir; kaynak bir literal’dir.

AST’nin `ExecEachSingleStringValue` yordamı yalnız basit değişken adlarını tanıyor. Literal buradan geçmeyip Integer scalar fallback’e düşüyor. STRING’den tamsayıya iç dönüşüm sıfır üretince kullanıcı STRING döngü değişkenine gerçek metin ulaşmıyor.

**Tehlikeli çözüm:** Sadece literal’i karakter iterator yoluna almak; böyle yapılırsa “abtek öğe” olan diğer beş yol ve mevcut sözleşme değiştirilir. Önce scalar fallback tipli yapılmalı. Gelecekte bütün STRING ifadeleri kod noktası kaynağı yapılacaksa bu ayrıca dil kararı ve geçiştir. Kaynak türü ile kaynak yazım biçimi şu anda ayrı dispatch’e etki ediyor; parser/type planı bunu açık yazmalıdır.

### DR06 — Kısa devre çalışma anını etkiler; parser/type denetimi atlanmaz

§3.2’deki “seçilmeyen dalın parse işlemi … gerçekleşmez” cümlesi belirsiz. Eğer `Tip.Parse` runtime çağrısı kastediliyorsa doğru; compiler’ın kaynak parse/semantic analizi kastediliyorsa yanlış.

`PRINT FALSE ANDALSO CINT("5")` AST ve MIR girişinde aynı semantic hatayla reddedildi. FALSEolduğu için runtime sağ taraf çalışmaz; fakat kaynak grameri ve türleri derleme sırasında denetlenir. Parser’ın sağ tarafı token olarak atlaması bozuk söz dizimini/hatalı tipi gizler ve frontend bütünlüğünü geriye götürür.

**Önerilen cümle:** “ANDALSO/ORELSE’nin seçilmeyen tarafı çalışma anında değerlendirilmez; kaynak normal biçimde parse ve type-check edilir. O taraftaki Tip.Parse/I/O/task çağrısı runtime’da yapılmaz.”

## 4. Dokuz uygulama riski ve geçilmesi gereken kapılar

### DR07 — Runtime ERROR ile compiler’ın TYPE_ERROR sentinel’i aynı şey değil

`src/type_binding/type_kinds.fbs:46` civarında TYPE_ERROR zaten var. Bu, tip çıkarımındaki hata/sentinel bilgisidir; kullanıcıya ait ERROR nesnesinin payload/layout’ı değildir. `type_rules.fbs` bu özel canonical değeri tanıyor. Son hedefte ERROR public hata nesnesi olacak diye bütün TYPE_ERROR kullanımlarını nesneye çevirmek type-check başarısızlığını normal veri sanmaya yol açabilir.

Kamu ERROR adı, canonical runtime-error-value kimliği ve compiler-internal invalid-type durumu ayrı tutulmalı. Yeni enum/kimlik tasarımında da bu iki alan karıştırılmamalı. Bu ayrım birleşik belgede yeterince somut kaynak eşlemesiyle açıklanmamıştı. Karar kapısı yalnız yazım değil; nesnenin copy/drop/snapshot/INNER/ek-hata ömrüdür.

### DR08 — ANY/NONE/BOOLEAN geçişi salt toplu yeniden adlandırma olamaz

TYPE_ANY ve TYPE_VARIANT şu anda farklı canonical kimlikler. NULL/NOTHING TYPE_NULL üzerinden yalnız belirli reference/pointer hedeflerine örtük geçebiliyor. Public BOOLEAN adı hâlihazırda mevcut; BOOL aliası da var. Son kullanıcı tek ad yönünü belirlemiş olduğundan hedef yanlış değildir. Ancak iç ABI ve public ad aynı anda değişmek zorunda değildir.

NONE’ı bütün eski 0 değerleriyle değiştirmek, boş STRING ile yok değer ayrımını veya PTRnull sınırını bozabilir. ANY adı altında birleşim de tag/payload/owner ve eski MIR serileştirmesinin sürümünü gerektirir. Eski adların ne zaman reddedileceği son karara göre açıkça uygulanmalı; kullanıcı adına gizli sonsuz uyumluluk veya yeni aliaslar eklenmemeli.

**Sabit korunacak:** numeric NAN ile diğer yokluk NONE farklı; iç hata sentinel’i normal ANY değeri değil; dış DLL sembolleri ve JSON anahtarları public alt çizgi kuralından otomatik değiştirilmez.

### DR09 — FILEHANDLE için I32 hedefiyle mevcut internal genişlik ayrılıyor

Birleşik belge I32 filehandle yönünü kaydediyor; kaynakta TYPE_FILE_HANDLE canonical yolu pointer-like, `type_rules.fbs:201` ve `type_abi.fbs:42` civarında 8 byte sınıfında. Legacy type-name eşlemesi POINTER döndürebiliyor. Bu mevcut model ile hedef rolün aynı olmadığı somut noktadır.

İç handle kimliği, kullanıcı dosya kanal numarası ve native işletim sistemi handle’ı birbirinin yerine geçirilemez. 8 byte’ı 4 byte yapmak yalnız variable declaration değişikliği değildir; parametre, alan/dizi stride, MIR taşıyıcı, FFI return/arg ve eski artifact sürümü gerekir. “Dosya numarası I32 olsun” kararının bu alanlardan hangisine karşılık geldiği eşleme tablosunda yazılmalıdır. Keyfî bir I32’yi geçerli dosya kaynağı saymak da doğru değildir.

### DR10 — Ortak conversion çekirdeği farklı numeric anlamları birleştirmemeli

CINT/CLNG en yakına; FIX ve tip adıyla integer cast sıfıra; INT aşağı yuvarlar. Kaynakta MIR native `cvtsd2si` / `cvttsd2si` ayrımı ve INT için ek floor düzeltmesi var (`mir_x64_builtins.fbs:108`). Legacy’de de ayrı yol mevcut. INT bildirim aliası olarak I32’ye denk gelebilir; **INT(x) çağrısı I32(x) ile aynı anlamda değildir**.

N ailesi için sentinel alan kaybı ve ek durum bitinin maliyeti birleşik belgede doğru biçimde uyarılmıştı; bu kısmı hatalı saymıyorum. Tehlike, ileride tek dispatcher kurulurken rounding/overflow/invalid-state/target-width alanlarını kaybetmektir. I64/U64 typed parse F64 ara değer kullanmamalı. NAN/Inf integer hedefte nasıl temsil edilecek kararı kapanmadan I32.Parse’a sessiz yeni tip sonucu yazılmamalı.

Bu kapı checked, wrap, clamp ve trunc anlamlarının birbirine çevrilmesini engeller. CINT taşmasını düzeltirken bütün scalar cast’lere yeni 64 bit sonuç standardı verilmez. DON-04 ve S740 ayrı kalır.

### DR11 —256 renk palette ile eski COLOR ve kütüphane rengi tek temsil değil

Native `__uxb_rt_color` (`uxb_runtime_mir.cpp:466`) düşük 4 bitleri konsol attribute’una taşır. `uxterminal.c` ANSI indekslerini `&255` ile maskeler. `ColorRGBA/GetColor` başka packed U 32 sözleşmesidir. Yeni PALETTE 256 giriş hedefi bu yolların hiçbirinde kendiliğinden oluşmaz.

Birleşik belge bu ayrımı çoğunlukla doğru söylüyor. İmalatta ayrıca eski COLOR indeks anlamı, palette sınırları, PAL readback, gerçek host etkisi ve önceden çizilmiş hücrelerin yeniden boyanması ayrı kabul edilmeli. Host’u olmayan yerde yalnız tabloya yazıp “renk değişti” denmemeli. Yeni range-error kuralını bütün eski `uxterminal` maskelemesine onaysız yaymak da uyumluluk değişikliğidir.

### DR12 — `--max-steps 0` ile `MAX_ITER 0` aynı şey değil

`main_program_entry.fbs:468` sonrasında mevcut CLI `--max-steps` ve 0=sınırsız standardı var; kaynak yorumu bunun AST/MIR yorumlayıcı bütçesi olduğunu açıklıyor. Yeni MAX_ITER 0 ise gövdeye sıfır giriş hedefidir. Birindeki 0 değerini ötekine kopyalamak ters davranış üretir.

Instruction budget, iteration limit, zaman limiti ve kaynak boyutu ayrı birim taşımak zorunda. Yeni guard eklemek için eski isteğe bağlı bütçe kaldırılmaz veya bütün motorlarda zaten aynı kapsamdaymış gibi gösterilmez. Saat kontrolünü 64 turda amortize etmek gerçek kesilebilir deadline değildir. Bu uyarı birleşik belgede yerinde; kodlama planında CLI/PP öncelik ve profil kaydıyla somutlaştırılmalıdır.

### DR13 — Değer-WHILE, owner scope ve FINALLY birlikte değişmeli

Mevcut parser lexical CONTINUE hedefini ancestor zinciriyle arıyor (`parser_stmt_dispatch.fbs:47`); task/function sınırında duruyor. Yeni etiketli BREAK/VALUE ve ELSE LET kuralı için yalnız token eklemek yetmez. Kontrol hedefi, completion kind, normal sonuç yolu ve cleanup kenarı birlikte doğrulanmalıdır.

RETURN rutin hedefini korur. THROW/cancel/dışa atlama için sahte normal 0 sonucu oluşturulmaz. BREAK erken biterken ELSE çalıştırılmaz; bu, owner scope join/cleanup sorumluluğunu kaldırmaz. Yeni owner-scope yasaklarını eski TASK dönüşlerine toptan uygulamak mevcut görev ABI’sini bozabilir; yeni scope yüzeyiyle eski görev modeli eşlenmelidir.

S734 mark/save/discard ve S735 iptal FINALLY düzeltmeleri korunacak tabandır. Yeni ERROR snapshot’ı aynı ömre bağlanmalı; eski canlı snapshot’ları kapasite bahanesiyle atmak veya cleanup’ı baştan bağımsız GC’ye taşımak bu denetimin çözümü değildir.

### DR14 — Enum/IR refaktörü anlamı ve destek kapılarını silmemeli

`gX64LastEmitNode` globali ve string node/op kontrolleri kaynakta hâlâ var. Context ve sürümlü kimlik tablosu doğru adaydır. Fakat AST node kind ile MIR opcode farklı domain’lerdir. Aynı enum tablosuna zorla tek numara vermek gerekli değildir. JSON adları, origin, source span, ownership ve ABI kaybolmadan köprü kurulur.

Mevcut S 159 L/S 160 L/S 167 L açık ret kapıları, gerçek destek tamamlanmadan kaldırılmaz. Kaynakta arity denetimi yalnız registry’de değil, `parser_shared.fbs:536` ValidateCoreIntrinsicCall içinde de var. CDBL/CSNG eksik/fazla argüman gerçekten reddedildi. “Registry uygulamıyor, hiçbir yerde denetlenmiyor” diyerek ikinci arity sistemi yazmak gereksiz tekrardır.

Canonical MIR’in JSON veyorumlayıcıda paylaşılması yapılmış bir adımdır. Bütün semantic/canonical/backendyapılarının birleştiği sonucu çıkmaz. Metadata kaybettiren büyük tek-sefer refaktör, sızıntı ve tanı sorunlarını artırabilir.

### DR15 — META kataloğu ve RAG bağlamı imalat kanıtı değildir

Canlı PP parser’ında 124 canonical başlık var; plan kataloğundaki setle karşılaştırılmalıdır.37 yeni META girdisinin nullimplementation_refdurumu korunuyor. Katalogdaki PP_RUN açıklamasında kalan 125 ifadesi, belgenin sonundaki düzeltme notuyla çözülmüş olsa da ayrı RAGchunk’ına düşerse yeniden yanlış bilgi olabilir. Normalize edilmiş kullanım metni 124 demeli; özgün tarihsel metin arşivde kalmalıdır.

Aktif META bloğu dışındaki REM yorumlar çalıştırılmaz. UNKNOWN aktif komut, yanlış faz ve yetkisiz etki açık tanıdır. Typed QUERYsnapshot/revision, transaction, invalidation ve gerçek tüketici kanıtı olmadan AST/MIR patchkomutu yapılmış sayılmaz. Kamu alt çizgi kararı kesin kapsamına bağlanmadan 37 komut otomatik yeniden adlandırılmamalı.

Eğitim kaydı yalnız `implementation_verified:false` taşımakla bütün riski çözmez; hangi paragrafın kullanıcı kararı, eski davranış veya öneri olduğu yerel bağlamda da görünmelidir. Bu denetimin eğitim kayıtları belge hedefini çalışan özellik yapmayacak ayrı etiketlerle hazırlanmıştır.

## 5. Hata diye yazılmaması gereken üç şey

1. **N/NaNboxing eleştirisi:** Birleşik belge tam-aralık+sentinel kaybını zaten açıkça söylüyor. Bu, yanlış tasarımı teşvik eden değil, uygulamayı durduran doğru bir uyarı. Yeni karar gerektiren alanı kapalı iş saymamak gerekir.
2. **Olumsuz parser kapıları:** CDBL fazla argüman ve CSNG boş argüman retleri çalışıyor. Arity yalnız type registry’de görünmüyor diye eksik değildir; parser’daki gerçek tüketici bulundu. Aynı şekilde desteksiz legacy LIST/DICT retleri sessiz yanlış sonuçtan koruyor; bunları geçiren noop yazmak ilerleme olmaz.
3. **Yanlış runtime ile VAL sapması:** Doğru runtime 15 tekrarında iki native yol da `0,0,12,31` verdi. İlk varsayılan DLL sapması yeni VAL bugdiye kaydedilmedi. Native aday/runtimekimliği raporun zorunlu parçasıdır.

## 6. Doğrudan belgeye uygulanabilecek düzeltme metni

### §7.1 için

“İkinci EACH değişkeninin anlamı kaynağa bağlıdır: ARRAY’de gerçek indis, LIST/SET ve scalar listede 0 tabanlı sıra, DICT’te değer, STRING’de 0 tabanlı kod noktası sırası. Genel iterator bu rolü descriptor üzerinden taşır. Ortak ordinal varsayılmaz.”

### §7.2 için

“Mevcut DO EACH koleksiyon boyutunu girişte bir kez alır, öğe değerlerini sırası geldiğinde okur. Büyüyen kaynağın yeni öğelerini takip eden producer/stream semantiği ayrı hedef capability’sidir. Mevcut FOR EACH ARRAY öğeleri canlı okur; LIST snapshot’ı ile aynı değildir. Yeni bütün-kaynak snapshot standardı uygulanacaksa mevcut çıktı ve RAM farkı açık geçiş olarak tanımlanır.”

### §3.2 için

“Kısa devre seçilmeyen tarafın runtime değerlendirmesini engeller; compiler’ın parse ve tür denetimini engellemez. Tip.Parse gibi çalışma anı çağrıları bu taraf seçilmedikçe yapılmaz.”

### §13’e ek durum

“DR04/DR05: scalar EACH typed değer taşımada mevcut AST ve legacy farkları doğrulandı. F64 örneğinde iki motor hücresi, STRING literalörneğinde bir motor hücresi sessiz yanlış. Bunlar açık; genel iterator kapsamıyla birlikte özgün S107/S044/S135 kayıtlarına bağlı alt kök olarak izlenecek.”

Bu metinler ayrı rapordaki öneridir. Birleşik tarihsel dosyanın hash’ini değiştirip eski test/manifesti geçersiz bırakacak otomatik üstüne yazma yapılmadı. Sonraki belge revizyonunda kaynak snapshot’ı, eğitim hash’leri ve kasa kopyası birlikte yenilenmelidir.

## 7. Kapanış ve uygulamaya geçiş ölçütü

Bu raporun belge denetimi kapanabilir; **kaynak kusurları açık**. DR04/DR05 için mevcut tipli değer modelini kullanan düzeltme, scalar timing/snapshot/owner/CONTINUE/RETURN/THROW/cancel regresyonlarıyla yapılmalıdır. DICT/LIST destek eksiklikleri ve S030 kalıntıları ayrı kapılardır.

İlk imalat hedefi: yeni komut eklemeden tip kaybını gidermek. Sonra eski kaynak davranışlarının dondurulmuş matrisiyle ortak iterator/MIR/AST-x64 düzeni kurulur. Yeni parse/NONE/ERROR, değer-WHILE ve META/terminal hedefleri kendi karar ve ABI kapılarıyla ilerler. Ayrı [kodlama planı](UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md) bu sırayı dosya ve test düzeyinde açar.

## 8. Yeniden üretim

Üretim binary’sinin üzerine yazmadan, mevcut koşucu kullanıldı. Örnek doğru runtime seçimi:

```powershell
$env:UXB_NATIVE_RUNTIME_DIR = 'C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\build\runtime\codex15'
C:\Users\mete\anaconda3\python.exe tests\support\run_six_engine_parity.py `
  --compiler bin\uxb_claude_s739b.exe `
  --suite tests\design_review_20261109 `
  --out build\design_review_yeni_benzersiz_klasor `
  --timeout 45
```

Koşucu her koşu için yeni çıktı klasörü ister. Eski kanıt klasörünün üzerine yazılmamalıdır. Sonuç beklenenini mevcut yanlış çıktıya göre değiştirip PASS yapmak yasaktır. Native DLL/import library birbirine ve compiler ABI’sine uygun seçilmelidir.
