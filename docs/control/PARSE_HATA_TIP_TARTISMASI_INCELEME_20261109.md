# Paylaşılan parse, yokluk ve hata tartışmaları — kaynaklı inceleme

9 Kasım 2026. Bu belge sohbetlerden karar aktarımı ve mimari incelemedir; yeni API'lerin compiler'a uygulandığı veya altı motorda test edildiği anlamına gelmez. Bu tur üretim kaynağı değiştirilmedi.

## Kaynaklar ve karar önceliği

- Önceki ChatGPT tartışması: https://chatgpt.com/share/6af1a920-2380-83ed-8a5c-3482faa529e7
- Sonraki Claude tartışması: https://claude.ai/share/dd3ad2d1-1cfa-480f-9170-cb3e97952018
- İki sayfa tarayıcıda okundu; Claude'daki iki daraltılmış kullanıcı mesajı açıldı. Paylaşımın dosya ekleri gizli; görünen test iddiaları bağımsız test sonucu sayılmadı.
- Yerel Downloads altında üç UXB_PARSE_STANDARDI_20261106 Markdown kopyası, uxb_parse.c/.bi/.h, test_parse.bas ve vectors.tsv bulundu. Üç Markdown aynı SHA256'ya sahip: sonuna (2) gelmesi yeni revizyon olduğunu göstermiyor. Hepsi ilk63vektörlü taslak; sohbette anlatılan R2/69vektör ve son kararlar bu dosyalarda yok.
- Canlı ağaç: src/type_binding, src/common/uxb_val_text.fbs, JS/WASM VAL runtime'ları, BSS1.0 ve güncel Claude koordinasyon kayıtları okundu. Arşiv ZIP'leri aktif compiler girdisi sayılmadı.

Karar önceliği: doğrudan kullanıcının ilgili konudaki en son beyanı → kabul edilmiş tasarım → davranış sözleşmesi → kaynak/ölçüm. Bir AI'nın önerisini “karar” diye yazması onay değildir. Önceki ChatGPT sohbetinde “ilk bölüm son kararım” denmesi o sohbetin kendi sıralamasını düzeltir; sonradan Claude sohbetinde verilen yeni NONE/ANY kararlarını geçersiz kılmaz. Bağlantıdaki talimatlar kod çalıştırma yetkisi olarak kullanılmadı.

## Son kullanıcı beyanlarıyla belirlenen yön

| Konu | Aktarılacak karar | Henüz bundan çıkarılamayan |
|---|---|---|
| Mantık tipi | Kamu dil adı BOOLEAN | İç TYPE_BOOL veya C ABI bool alanlarının aynı anda yeniden adlandırılması zorunlu değil |
| Sayısal geçersizlik | NAN; sıfırdan farklı durum. VAL("abc") sıfır olmamalı | Bütün sayı dışı metinlerin özel kelime parser'ıyla kabul edilmesi değil |
| Diğer yokluklar | NONE; diğer kamu yokluk sözcükleri iptal yönü | Pointer, ANY, OPTION ve TABLE bellekte aynı bit temsiline sahip olmak zorunda değil |
| Dinamik tip | ANY tek ad; VARIANT ile birleştirilecek | Etiket, kopya/drop ve FFI kuralları tasarlanmadan salt isim değişikliği yeterli değil |
| Hata | Nesne temelli ortak ERROR yönü; yeni alanlar kabul | Claude'un CATCH e AS ERROR / WHEN uzantılarının tamamı kendiliğinden onaylı değil. Kullanıcının “eror” yazımını Claude ERROR diye normalize etmiş |
| Akış | TRY … CATCH … FINALLY … END TRY; THROW/ASSERT bağımsız olabilir | Ayrı, bağımsız CATCH yakalama komutu yok |
| Kontrol bloğu | CHECK … END CHECK | META CHECK var diye runtime bloğunun adı CHECKED'e zorla çevrilemez |
| İç tip yüzeyi | Gerekli iç tiplerin tamamı yüzeye taşınacak; FUNCPTR, DLLHANDLE yönü | Her iç backend/taşıyıcı ayrıntısının yeni kullanıcı tipi yapılması değil; tam envanter/eşleme gerekli |
| Alt çizgi | Kamu adlarında kaldırma yönü | Dosya adı, FreeBASIC/C uygulaması, JSON anahtarı ve dış DLL sembolüne otomatik yasak çıkarılmamalı |
| VALINT | Yeni geliştirmede gereksiz; dil özelliği diye geri eklenmeyecek | Hayalet registry kaydı “geriye uyum” gerekçesiyle çalışan işlev yapılamaz |
| CASTPTR | Gerekli işlev; VALINT ile birlikte silinemez | Kayıtlı adın gerçek uygulama desteği ayrıca doğrulanmalı |
| Tip.Parse ailesi | Açık, esnek ve ortak çekirdekli parse yüzeyi isteniyor | ParseAt/ParseBase/From/Sat/Wrap/Format/Bits gibi her ayrıntı ve imza tek tek kesinleşmiş değil |
| IS ailesi | ISNONE/ISNAN; ISANY/ISTYPE/IS.TipAdı BOOLEAN sonuç yönü | ISANY'nin tip testi mi yoksa değer mevcudiyeti mi olduğu açık |
| Sıralama | SORT adı kabul | Kaynak koleksiyonu yerinde değiştirmek ile sorgu sonucunu sıralamak aynı yan etki değil |
| BSS | Kullanıcı komple kabul beyanı var: hedef kapsam korunacak | BSS maddelerinin kodda tamamlandığı anlamına gelmez |
| N ailesi | Gereken tiplerin tamamına yayılacak yön tartışılıyor | Sentinel konumları, alan kaybı ve örtük dönüşümün “kayıpsız” olduğu onaylanmış değil |

Önceki NONE eklenmeyecek kararı ile son NONE kullanılacak beyanı karşılaşırsa son beyan kayda geçirilir. Eski U002 uyumluluk kuralı, yeni açık kararı iptal etmez; bilinçli kırılma tarih/sürüm/geçiş kaydı gerektirir. Eski adların bir sürüm daha çalışması Claude'un önerisi; kullanıcının kesin kararı diye aktarılmaz.

## Sağlam olan mimari yön

1. Sayısal metin ayrıştırma, sayısal cast, bit görünümü ve encoding/adres dönüşümü ayrı işlemler olmalı.
2. Tek tip/layout otoritesi, ortak MIR sözleşmesi ve ortak test vektörleri kullanılmalı. Aynı kaynak/hedef/program için motorlara farklı beklenen sonuçlar yazarak hata saklanmamalı.
3. Tipli integer parse F64 ara değerine uğramamalı; I64/U64 hassasiyeti korunmalı. F32 parse için doğrudan hedefe yuvarlama gerekir.
4. Her gerçek builtin bağının öz testi olmalı. Registry'deki ALL etiketi implementasyon kanıtı değil; olumlu yürütme ve kontrollü olumsuz yol birlikte ölçülmeli.
5. NAN ile NONE ayrı tutulmalı: başarısız sayısal sonuç ile bulunmayan nesne/alan aynı kavram değil. ANY, ikisini farklı etiketle taşıyabilir.
6. ERROR bağlamı asıl hata, kaynak konumu, görev, neden ve cleanup sırasında eklenen hataları korumalı. Sonraki THROW'un değiştirdiği __ERR alanlarının canlı görünümü olmamalı; S030 ömrüne bağlanmalı.

## Düzeltilmesi gereken teknik iddialar

### T1 — Normal integer → N her zaman kayıpsız değildir

I32'nin 2^32 ayrı sayısal değeri vardır. Aynı32bit içinde NAN,+INF,-INF için üç desen ayırırsan bütün normal I32 değerlerini ayrıca tutamazsın. Önerilen sonlu aralık -2147483646..2147483646 olduğunda -2147483648,-2147483647,+2147483647 kaybolur.

Bu yüzden 2147483647'yi I32N'e çevirip +INF yapmak sayısal bilgiyi kaybetmektir; kolay yazılması bunu kayıpsız yapmaz. Tam aralık+özel durum birlikte istenirse ek temsil bilgisi gerekir. Ayrıca raw dosya/FFI girdisindeki INT_MAX gerçek maksimum sayı mı yoksa sentinel sonsuzluk mu, sınırda açık kural olmadan anlaşılamaz.

N ailesi mekanizması seçenekleri: azaltılmış aralıklı sentinel; sayıdan ayrı runtime durum bitleri; daha geniş/etiketli temsil. Hiçbirini kullanıcı yerine kesinleştirmiyorum. Bütün I/U ailesi, diziler, BYREF, alias, görev paylaşımı, raw bellek ve FFI birlikte tasarlanmalı. I32N→F64 dar örneğinin kayıpsızlığı I64N/U64N→F64'e genellenemez.

### T2 — Gölge durum yapılabilir; “bir bayt/bir komut” genel garantisi yok

Normal U8 dizisinde eleman1bayt, I32'de4bayt, I64'te8bayt; x64 yazmacı kullanılması değişkenlere otomatik boş bit sağlamaz. Yazmaçtaki geçici durum compiler optimizasyonuyla kullanılabilir, ancak saklama/dizi/alias/call/FFI boyunca kalıcı geçerlilik bilgisinin tek kaynağı yapılamaz. 32bit yazmaç yazımlarının üst32biti sıfırlaması ayrıca dikkate alınmalı.

Ayrı bitmap/gölge depo gerçek bir tasarım seçeneğidir. Atama, hesap, BYREF, kopya, görev yarışı ve dış API'nin buffer'a yazması durumunu da takip etmek gerekir. Yapı içine4bayt değer+1bayt etiket eklemek padding nedeniyle toplam8bayt olabilir; ayrı dizide farklı maliyet çıkar. Gerçek veri ve kontrol akışı ölçülmeden “her işlem+1komut” denemez.

CHECK sırasında yalnız SETO kullanılması sticky birikim kurmaz: sonraki taşmasız işlem önceki1'i sıfırlayabilir. Önceki durumla OR/biriktirme veya ilk taşmada dallanma gerekir; imzasız carry ile işaretli overflow da farklıdır. İşlem sayısı, branch ve bellek erişimi ayrı ölçülmeli.

### T3 — Tek çekirdek ve sıfır maliyet birbirine karıştırılmış

Üç sözdizimini tek MIR işlemine indirmek doğru hedeftir. Fakat metni tarama, range kontrolü ve hata iletimi ücretsiz olmaz. Bu, en fazla alias yazımlarının ek dispatch maliyetini kaldırabilir. Bulunan C dosyası integer,F32,F64 için üç temel giriş içeriyor; F80/F128/BIGI/BIGF/BIGD/BALL/N tüm ailesini iki fonksiyonla bitirmiş değil.

JS aynı C fonksiyonunu doğrudan çalıştırmaz; Wasm modülü/host köprüsü veya eşdeğer algoritma gerekir. Ortak semantik ve vektör, bütün hedefte aynı makine kodu demek değildir. WASM'da f64.parse/i64.parse numeric opcode'u yok; metin parse bir runtime işlevidir.

### T4 — NAN ile bütün karşılaştırmalar FALSE değildir

IEEE yönü benimsenirse NAN=NAN false, NAN<1 false; fakat NAN<>NAN true olur. Claude'un “her karşılaştırma false” genellemesi düzeltilmeli. ISNAN asıl sınıflandırma API'sidir. Karşılaştırma, sıralama ve sözlük anahtarı politikaları ayrıca tanımlanmalı.

### T5 — Örnek programın semantik aşaması atlanmış

Taslak `DIM i AS I32 = VAL("abc")` için native sentinel/WASMtrap/JS0 tablosu veriyor. Canlı temel type-rule F64→I32 örtük dönüşüme izin vermiyor, explicit cast istiyor. Bu örnek bugünkü ağaçta önce semantik kapıya takılmalıdır; yürütülmüş NaN→integer kanıtı diye kullanılamaz. Gerçek deney açık `I32(f)` ile, f'nin gerçekten NAN olduğu doğrulanarak ve doğru compiler/runtime kimliğiyle yapılmalı. Bu tur yeni runtime deneyi yürütülmedi.

### T6 — Tip alias/range, kontratla otomatik eşdeğer değildir

REQUIRES bir çağrı girişindeki koşulu denetler; kısıtlı bir tip ise atama, alan, dizi elemanı ve çağrı sınırlarında geçerliliği sürdürebilir. Örneğin port aralığı1..65535 bir tek fonksiyonun önkoşulundan farklıdır. Kullanıcının bu ihtiyacı tartışma isteği korunmalı; “kontratlar var, gereksiz” sonucu tek başına yeterli değil. Yeni TYPEALIAS/RANGE sözdizimi de bu inceleme sayesinde eklenmiş sayılmaz.

### T7 — SORT adı ortak olabilir, mutasyon sözleşmesi ayrı kalır

Sorgu sonucu sıralama kaynağı değiştirmeyebilir; koleksiyonun yerinde sort'u değiştirir. Aynı ad seçilebilir fakat stable order, karşılaştırıcı, NONE/NAN konumu, locale ve yan etki açık olmalı. SORT kabulünden SORT BY ayrıntısının tamamı kendiliğinden çıkmaz.

### T8 — Parse(Format(x))=x bütün değerler için böyle yazılamaz

NAN kendine eşit değildir. -0/+0, NaN payload, float hassasiyeti, büyük sayı precision, BALL yarıçapı ve locale ayrıca tanımlanmalı. Değer eşdeğerliği ile bit eşitliği ayrı kabul kapıları olmalı; bitler için Bits/FromBits seçeneği ayrı tasarım. “Her tipte kayıpsız” garantisi şimdilik verilmemeli.

## Bulunan referans dosyalarındaki somut açıklar

| Bulgu | Yer | Etki |
|---|---|---|
| Üç MD kopyası aynı; R1/63vektör | Dosya SHA256 ve başlık | Son karar belgesi diye kullanılamaz |
| uxb_val doğrudan strict uxb_parse_f64 çağırıyor | uxb_parse.c:uxb_val; .bi:uxb_val | VAL("12abc") eski12 yerine başarısız; esnek VAL yönüne aykırı |
| Float parser radix bilmiyor | norm_float / uxb_norm_float | VAL("&H1F") eski31 yerine geçersiz; integer parser'ın radix bilmesi bunu çözmüyor |
| inf/infinity/nan metinleri OK | C/FB norm_float ve vectors.tsv | Tırnaksız sabit ile metin dilbilgisi ayrımı/son K9 değişimiyle uyumlandırılmalı |
| C localeconv okuyor, FB nokta yazıyor; ikisi de libc parser çağırıyor | C norm_float / FB uxb_norm_float | Başka kütüphanenin numeric locale değiştirmesiyle C/FB eşliği bozulabilir |
| Whitespace yalnız space/tab | iki trim yardımcısı | Eski VAL'ın CR/LF/VT/FF kabulü kendiliğinden korunmuyor |
| Girdi1023karakterden uzunsa RANGE | UXB_NUM_MAXLEN/norm_float | Kaynak limiti ile sayısal taşma aynı hata diye sunulmamalı; örn. çok uzun sıfır metni |
| İlk taslak BOOLEAN yerine BOOL diyor | MD K3 ve API | Hedef kamu adı düzeltilmeli |
| N, TYPE.Parse, generic VAL compiler'a bağlı değil | Aktif kaynak ve dosyaların ayrı oluşu | Referans parser'ın varlığı kullanıcı sözdiziminin çalıştığını kanıtlamaz |

Bu C/FB dosyaları bu tur derlenmedi/çalıştırılmadı ve aktif kaynağa kopyalanmadı. Claude'un63/63ve69/69 iddiaları bu tur doğrulanmış test sayısı değildir. Yerel fbc mevcut; sonraki uygulama adımında kaynaklar incelenip bütün aykırı örnekler eklenerek test edilmeli.

## Henüz kullanıcının yerine kesinleştirilmeyecek ayrıntılar

- ISANY: değer taşıyor mu, yoksa statik/dinamik tipi ANY mi? ISTYPE(x,ANY) ile ilişki açık olmalı.
- NONE taşıyan STRING: boş metin ile yok metnin ayrımı, OPTION OF STRING ve ANY ilişkisi.
- N temsil kararı ve bütün kaynak/hedef çiftlerinde uç değer/NaN/Inf davranışı.
- VAL önek okuması korunurken 0x/0b/0o genişlemesinin tam grameri; kaynak literal ile metin parse aynı süreç değil. Kaynak lexer 0x'i zaten tanıyor, bu yüzden “uXBasic hex desteklemiyor” denemez.
- CHECK kapsamı, ilk/son hata, blok sonucu, iç içe durum, görev geçişi ve FINALLY sırasında yeni hata davranışı.
- ERROR alanlarının kimliği/ömrü, THROW ERROR ve THROW eski metin uyumu, catch filtrelerinin yazımı ve eski fatal yolları.
- Alt çizgi yasağının yalnız uXBasic yüzeyi mi, önişlemci adları ve kullanıcı tanımlı adları da mı kapsadığı; C/FFI sembolleriyle ayırım.
- “İç tiplerin tamamı” envanteri; FILEHANDLE'ın kaynakta I32 kullanımı ile denetimli resource rolü ayrımı.

## 9 Kasım canlı kaynak ile fark

`UXBValText` hâlâ inf/nan metni için0 döndürüyor; geri kalanda FreeBASIC Val kullanıyor. JS/WASM VAL regex'i başarısız girdide hâlâ0 döndürüyor. Dolayısıyla yeni VAL("abc")→NAN kararı henüz bu kaynaklara uygulanmış değil.

type_rules BOOL/BOOLEAN aliasını ve ANY/VARIANT ayrı canonical tiplerini taşıyor. VALINT registry ve undefined-call kabul tablosunda hâlâ var. EskiNULL/NOTHING iç tip/atama kuralları sürüyor. Bunlar son hedefle farktır; kodda bulunmaları kullanıcının yeni kararını iptal etmez.

Önceki6Kasım raporumdaki FIX(metin) açığı ise artık açık gösterilmemeli: Claude S738d/S739b kaynaklarında NOTTEXT/NUMONLY kontrolü var. S739/S741 matematik metin reddi ve SGN ondalık düzeltmeleri de ortak kayda girmiş. `build/claude_reports/s739b_pack.log` sonu4705/4705 ve72/72paket temiz diyor; dosya okundu, testler bugün yeniden koşulmadı. Bu tarihli kabul genelS030 veya yeni parse/NONE/N ailesi kapanışı değildir.

## Uygulama için önerilen sıra

1. Son kullanıcı beyanlarını kaynak bağlantısı ve karar tarihiyle tek hedef sözleşmesine aktar; eski R1 dosyasını güncel sanma.
2. Her ad için kamu adı→canonical tip/işlem→layout/ownership→MIR→backend/host→tanı tablosu oluştur; hayalet VALINT ile gerekli CASTPTR ayrı ele alınsın.
3. Esnek VAL ile tipli parse çekirdeğini ayır; integer64 ve float hedefe doğrudan parse; yeni NAN/NONE/IS aileleri için lexer/parser/type/mir/runtime ve JSON kabul kapıları birlikte yazılsın.
4. ERROR nesnesi ve CHECK, mevcut TRY/FINALLY/cleanup mekanizmasını kullanmalı; ikinci bağımsız hata sistemi kurulmasın. S030 kaçan değer/FFI/task ömrüyle birlikte doğrulansın.
5. N ailesi için bit/aralık/ABI kararı kapanmadan örtük sayısal dönüşümler eklenmesin. Önce tüm temsil seçenekleri aynı vektörlerle ölçülsün.
6. Veri tipi, modül, LIBTYPE ve bütün üretim hedefleri için değer, hata, yan etki ve sahiplik eşliği; başarı ile beklenen ret ayrı raporlansın.

## Dış teknik dayanak

- WebAssembly numerics: https://webassembly.github.io/spec/core/exec/numerics.html (feq/fne, NaN ve dönüştürme anlamı).
- WebAssembly numeric instruction grammar: https://www.w3.org/TR/wasm-core-2/ (metin parse ile numeric convert ayrımı).
- x64 register aktarımı: https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/x64-instructions (32bit MOV üst32bit sıfırlama).

İzleme: önceki hedef BSS/V2 korunur. Bu tur yeni dil kararı verilmedi; kaynaktaki mevcut uygulama, bağlantıdaki kullanıcı beyanı ve AI önerisi ayrı tutuldu. Bekçinin son dosyası6Kasım tarihli failed durum gösteriyor; yeni notun RAG'a işlendiği veya modelin yeniden eğitildiği varsayılmadı.
