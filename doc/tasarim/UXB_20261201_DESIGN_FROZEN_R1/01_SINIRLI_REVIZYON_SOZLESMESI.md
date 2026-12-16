# uXBasic DESIGN-FROZEN — R1 sınırlı revizyon

Tarih: 1 Aralık 2026. Taban: 30 Kasım 2026 DESIGN-FROZEN kullanıcı kararı. Durum: **onaylı hedef sözleşmesine belge eki; compiler uygulama kabulü değildir**.

## Yetki ve değişiklik sınırı

Kullanıcının önceki konuşmadaki “meta sisteminin preprocessor sistemi ile beraber kurulmasını … ve diğer tüm komutları kabul ediyorum” ve “tamam bu meta ve diğer geliştirmeleri dondurulan sisteme ekle” onayı bu ekin yetkisidir. Mevcut istekteki 124 PP + 37 META, CLI/runtime/altı motor ve dil yüzeyi matrisi kapsamı esas alınır. Yeni paradigma, yeni komut ailesi, ikinci tip sistemi veya yeni yol haritası kabul edilmez.

Bu paket **30 Kasım özgün FINAL ZIP'inin yeniden paketlenmiş kopyası değildir**. Konuşmadaki `UXB_20261130_TASARIM_FINAL.zip` bağlantısı okundu; ZIP'in baytları erişilebilir ekler veya yerel arşivler arasında bulunamadı. Erişilebilir beş dosyalı `TASARIM_DENETIMI.zip`, 30 Kasım kaynak ZIP'leri, özgün Ekim META kataloğu ve iki 9 Kasım karar belgesi yeniden açıldı. R1, FINAL paketine uygulanacak bağımsız ek olarak teslim edilir. FINAL içindeki on dosyanın birebir revizyonu ve hash karşılaştırması **bekleyen doğrulamadır**.

Öncelik: güncel açık kullanıcı talimatı → aynı konudaki son kesin kullanıcı kararı → bu yetkiyi kayda geçiren R1 → 30 Kasım dondurma kararının değişmeyen hükümleri → ayrıntılı eski sözleşmeler → öneriler/örnekler. R1 yalnız aşağıdaki konularda açıklama veya sınırlı değişiklik yapar. Diğer D30/F30 maddelerinin tamamının yeniden uzlaştırıldığı iddia edilmez.

## R1-01 — Aidiyet ve numaralar

Karar kimliği yalnız sayı değildir: belge adı + tarih + madde birlikte kullanılır.

| Özgün belge / madde | Korunan anlam | R1 işlemi |
|---|---|---|
| Kısa Karar İlkeleri / 096 | Altı sayısal servis çağrı biçimi | uXm tarihsel kararı; uXBasic çekirdek hedefinden dışla |
| Korunan Kararlar / 064 | Aynı altı biçim | Aynı aidiyet düzeltmesi; özgün satırı silme veya yeniden numaralandırma yok |
| Kısa Karar İlkeleri / 129 | `REM %%` META; `REM @[...]` öğe öznitelikleri | İki kanalın kavramsal ayrımını koru |
| Korunan Kararlar / 084 | Aynı kanal ayrımı | ATTR ile META komutunu veya ham `@` token'ını özdeşleştirme |

uXm'ye ait biçimler: `@N`, `@!N`, `@#`, `@!#`, `@(ADDR)`, `@!(ADDR)`. Kaynak registry'sinde `@` bulunması bunların uXBasic'te kabul edildiğini kanıtlamaz. `CALL(API)`, DLL/FFI, fonksiyon işaretçisi ve `SHADOW` kendi uXBasic sözleşmelerinde kalır. Yeni `SERVICE(...)` çekirdek komutu eklenmez.

`REM @[...]` tarihsel öznitelik kanalı olarak kaydedilir. Ayrıntılı bağımsız grameri ve çalışan tüketicisi bu incelemede doğrulanmadı. R1 bu yazımı sessiz alias yapmaz, kaldırmaz ve hazır özellik olarak kılavuza koymaz. Uygulama için ayrıntılı belgelerdeki `REM %%ATTR ...` bağlama sözleşmesi kullanılır; tarihsel kanal ile aynı tipli attribute kaydını kullanması, varsa açık uyumluluk eşlemesinin ayrıca belgelenmesi gerekir. Bu bir yeni sözdizimi icadı değildir.

## R1-02 — Bir ortak PP/META çekirdeği

124 kanonik PP başlığı ile 37 ileri META başlığı hedef kapsamda korunur. Fiziksel dosya kopyalarıyla iki ayrı DEFINE/IF/FOREACH/INCLUDE motoru kurulmaz. Ham `%%X`, açık META oturumundaki `REM %%X` ve `PP_RUN` aynı komut kimliğini ve işleyicisini çağırır; oturum, faz ve çıktı tüketimi farklı olabilir.

Ortak kayıt ad/kimlik/sürüm, argüman şeması, geçerli faz/veri/yetenek, okuma/yazma kümesi, çıktı, tanı, origin ve gerçek pozitif etki oracle'ı taşır. ATTR adları, MIR politikaları, generator adları ve QUERY işlevleri ayrı alt kayıtlardır. Yedi tarihsel ATTR adı veya bir alias, 37 sayısına ek komut olarak sayılmaz.

`%%PP A/B`, `--pp`, `--preprocessor` kaldırılmış hedef yüzeydir; no-op uyumluluk seçicisi olarak geri getirilmez. Denetim D30-31'deki “selector migration profile” cümlesi, 20 Ekim son kullanıcı kararı/§25.2–26 ve 30 Kasım dondurma onayına aykırı ölçüde **uygulanmaz**. Tarihsel `PreproesssorB` klasör adı ikinci motorun korunması gerekçesi değildir.

124 tanınan başlık = 124 tam çalışan özellik değildir. PP_RUN da kaldırılmış PP seçicisine veya yasak faz etkisine kaçış yolu açamaz. Ayrıntılı eski sözleşmede kalan “125” sözleri tarihsel kalıntıdır; özgün dosyalar değiştirilmeden korunur, normatif güncel sayı 124'tür.

## R1-03 — Açık oturum, faz ve kaynak üretimi

| Faz | Mevcut olabilecek veri | Sonucun tüketimi |
|---|---|---|
| CONFIG | Registry, modüller, build/hedef profili | Komut/generator/pass/check kaydı |
| PRE | Ham metin, makrolar, dosyalar | Genişletilmiş kaynak ve PPResult |
| AST | Ayrıştırılmış yapı ve kaynak konumu | Bağlama, yapısal sorgu, staged üretim |
| AST_TYPED | Çözülmüş sembol/tip/erişim/layout/provider | Tipli sorgu, kaynak/birim ve denetlenmiş patch |
| MIR | Doğrulanmış MIR ve bağlı analizler | Politika, analiz, anlam koruyan dönüşüm |
| POST | Son snapshot ve gerçekten üretilmiş hedef sonuçları | Belge/artifact, NEXT_BUILD, patch önerisi |

Ham komutların META'dan erişilebilirliği korunur; bu her komutun her fazda geçmiş programı değiştirebileceği anlamına gelmez. MIR'de INCLUDE/PP_RUN metin üretirse sonuç artifact olabilir; programa katılacaksa ilan edilmiş frontend yeniden giriş turundan geçer. TARGET bir metin/sonraki derleme isteği üretebilir; tamamlanmış native yerleşimini kendiliğinden WASM ABI'sine çeviremez. POST bitmiş AST'ye gizlice yazmaz.

`REM %%DEFINE` gibi 124 eski ham adın blok dışı yorum örnekleri ayrıntılı §17'deki uyumluluk istisnasında kalır. Açık `REM %%META BEGIN ...` içinde gerçek komut olur. `REM %%ATTR`, `REM %%MIR`, `REM %%META` girişleri ve yanlış yeni ad/argümanlar sessiz yorum olarak yutulmaz. Dizge içindeki metin yürütülmez. Blok `REM %%META END` ile eşleşir.

Üretilen kaynak normal lexer/parser/semantic/type/layout kapılarından geçer. MetaDelta; kaynak/birim, metadata, artifact, tanı, bağımlılık ve staged patch taşır. Üretim turu/derinliği/çıktı bütçeleri ayrıntılı eski plana göre sınırlıdır; runtime 255 etkin kullanıcı çağrısı limitiyle karıştırılmaz.

## R1-04 — ATTR kapsamı

```basic
REM %%ATTR TEST
FUNCTION TestToplama() AS BOOLEAN
    RETURN (2 + 2) == 4
END FUNCTION

FUNCTION Topla(a AS I32, b AS I32) AS I32
    RETURN a + b
END FUNCTION
```

Bu **hedef sözleşme örneğidir; bu oturumda compiler ile çalıştırılmadı**. TEST, izin verilen sonraki bildirimin AST/symbol kimliğine bir kez bağlanır; bekleyen kayıt tüketilir. TestToplama'nın gövde sınırı END FUNCTION'dır. Topla TEST almaz. `END ATTR` eklenmez. Boş satır/normal yorum yeni bildirim oluşturmaz; uygunsuz hedef veya dosya/oturum sonunda sahipsiz kayıt tanılıdır. Öznitelik bir sonraki uygun olmayan deyimi gizlice atlayarak uzaktaki fonksiyona sıçramaz.

Makro/INCLUDE/FOREACH genişlemesi sonrası her invocation ayrı origin ve ayrı bildirim kimliği taşır. İki aynı metin hash'i tek attribute kabul edilmez. Adı `Test...` olan fonksiyon kendiliğinden TEST sayılmaz; isimden keşif açık runner tercihi olursa ayrı belgelenir. Fonksiyonun adı kimliği, TEST ise rolüdür. `DECLARE` prototipi ile gövde eşlemesi aynı sembol çözümleme hizmetini kullanır; iki test kaydı üretilmez.

AST'den semantic MIR'e ve canonical MIR'e geçerken attribute sahibi, argümanları, origin ve revizyon kaybolmaz. Pass kopyalama/silme/taşıma yaparsa owner eşlemesini günceller; sarkan metadata verifier hatasıdır. Bir attribute'un kaydı, test/export/serializer tüketicisi yoksa gerçek etki kabulü değildir.

## R1-05 — İki INLINE anlamı

Kaynakta `parser_stmt_basic.fbs::ParseInlineStmt`, `INLINE_STMT` düğümü ve `END INLINE` sınırı vardır. `codegen/x64/inline_backend.fbs::InlineValidateBlock`, x64 mimari, assembler ve WIN64 ABI/register/stack politikalarını denetler. Bu yüzey satır içi makine kodu bloğudur.

```basic
REM %%MIR INLINE
FUNCTION Kare(x AS F64) AS F64
    RETURN x * x
END FUNCTION
```

Buradaki INLINE, sonraki fonksiyonun MIR inlining politikasının adıdır; assembly bloğu açmaz, END INLINE istemez ve fonksiyon adından çıkarılmaz. Aynı sözcük farklı giriş kanallarında bulunduğu için lexer/parser çakışması zorunlu değildir. Ortak amaçlı alt hizmetler paylaşılır; assembly işleyicisi ile fonksiyon inliner'ı aynı işlem diye birleştirilmez.

Gerçek inliner ve politika tüketicisi doğrulanmadan `REM %%MIR INLINE` başarılı no-op sayılmaz. Eski planın `META_MIR_POLICY_NOT_IMPLEMENTED` tanı ailesi geçerlidir. Gerçekleştirilen inlining; değerlendirme sırası, yan etkiler, BYREF alias, hata/FINALLY, ownership ve rekürsiyon semantiğini korumalıdır. R1 yeni ALWAYS/NEVER/threshold sözdizimi tanımlamaz. Ham x64 assembly'nin JS/WASM'da kendiliğinden çalışması vaat edilmez.

## R1-06 — Sorgu, üretim ve patch

AST öğrenme = yapı, bildirim ve kaynak izi sorgulama; typed AST öğrenme = çözülmüş tip/sembol/layout bilgisi; MIR öğrenme = işlem/operand/CFG/call ve bağlı ownership/ABI analizleridir. Bu “öğrenme”, RAG model ağırlığı eğitimi değildir. Çıplak AST'den çözülmüş ABI uydurulmaz.

QUERY referansları immutable ve revizyona bağlıdır. DEFINE metinsel makro, LET tipli meta değerdir. ALIAS kaynak makrosu, dil ALIAS simge takma adı, COMMAND_ALIAS registry takma adı, SHADOW isim gölgelemesidir. Opaque library içeriği QUERY ile açılmaz.

STAGE_AST_PATCH/STAGE_MIR_PATCH → CHECK_PATCH → COMMIT_PATCH; kaynak/revizyon/hash önkoşulu, type/ownership/CFG/ABI/target kontrolü ve atomik yayın korunur. Başarısız veya arada eskimiş transaction eski snapshot'ı değiştirmez. Pass READS/WRITES/REQUIRES/INVALIDATES kümeleriyle sıralanır. Invalidation gerekli analizi geçerli ilan etmek için kullanılamaz.

Gözlenebilir program anlamı üreten META, AST yorumlayıcısı ve AST-x64 dahil aynı programa yansır. MIR'e özgü eniyileme anlamı korur; yalnız MIR motoruna ek bir dil davranışı yaratılmaz. PROPOSE_PATCH artifact üretir; BOOTSTRAP_CHECK gerçek build/kanıt gerektirir. Çalışan derleyici belleğini/modeli kendi kendine değiştirme izni değildir.

## R1-07 — CLI, runtime ve altı motor

Altı motor korunur: AST yorumlayıcı, MIR yorumlayıcı, AST-x64, MIR-x64, JS, WASM. AST-x64 kaldırılmaz. WAT, WASM'ın metinsel gösterimidir; yedinci motor değildir. AST/MIR yapı adları ve aynı adlı yürütme yolları raporda ayrılır.

CLI seçenekleri, kaynak direktifleri ve runtime ayarları tek derleme/yürütme bağlamında kaydedilir. Eski çalışan CLI registry ve route'lar yeni META araç yüzeyiyle karıştırılmaz. `uxb meta list/describe/explain/trace/graph/preview/check` ayrıntılı eski planın hedefidir; mevcut CLI kabulü değildir. Çelişen hedef/ABI/çıktı seçimleri tanılıdır; çalışan programın anlamı sessiz fallback ile değiştirilmez.

Her özellikte parse → semantic → lower → provider/emit → execute → oracle durumları ayrıdır. Bir katmanın bulunması diğer katmanı kanıtlamaz. Eksik provider'a açık ret bir negatif kabulüdür; olumlu çalışma değildir. Matris kodları hedef uygulama yolunu belirtir, PASS değildir.

## R1-08 — Kapanış sınırı

P0–P8 ana imalat planı ve eski M0–M10 META alt sırası korunur. §26 uyarınca önce ortak küçük PP arayüzü ve gerçek tüketiciler uygulanır; 37 komut adı hedefte kalır fakat hepsi ilk dilimde yapılmış sayılmaz. Yeni yol haritası veya tüm açık sorunları bu belgeyle kapatma yoktur.

R1 belge kabulü; orijinal katalog karşılaştırması, madde aidiyeti, satır bazlı hedef matrisleri, doküman bağlantıları ve paket bütünlüğüdür. Dil sürümünün kabulü ise altı motor gerçek testleri, provider/ABI/ownership/parity, CLI ve kılavuz örnekleriyle yapılır. R1 hazırlanması S-136/S-286/S-405/S-672, genel S-030 veya ürün sürümünü kapatmaz.
