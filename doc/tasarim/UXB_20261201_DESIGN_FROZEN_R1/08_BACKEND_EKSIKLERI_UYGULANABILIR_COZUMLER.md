# Backend eksiklerinde uygulanabilir yollar

Bu belge mevcut uXBasic sözleşmesinin nasıl uygulanabileceğini açıklar; yeni dil özelliği kabul etmez. “Uygulanabilir” ile “bu oturumda uygulandı/test edildi” farklıdır. Aşağıdaki yöntemler kaynakta bulunan ortak MIR/runtime/provider mimarisine bağlanacak mühendislik yollarıdır; hiçbir satır yeni PASS değildir.

## Hedefte olmayan komut, dilde olmayan özellik demek değildir

Bir backend'in doğrudan opcode'u yoksa önce ortak lowering, sonra aynı anlamı veren runtime/library yordamı, sonra uygun host/provider değerlendirilir. Yalnız hedefe özgü native kod ve OS yetkileri platform koşulu taşır. Gerçekten karşılanamayan koşul açık tanıyla reddedilir; sıfır/boş sonuç üretmek veya farklı semantik veren fallback kullanmak destek değildir.

| Eksik yüzey / sınır | Uygulanabilir yol | Korunması gereken anlam | Gerçek kabul kanıtı |
|---|---|---|---|
| I64/U64 ve geniş literal JS | BigInt veya mevcut exact integer runtime; width/sign normalizasyonu ve açık dönüşümler | 2^53 üstü exact değer, wrap/CHECK, karşılaştırma ve signed shift | Sınır literal, değişken, unfolded expression, stdout/return oracle |
| I8/I16/I32 ve unsigned işlemler | Ortak promotion + width mask/sign extension; gerektiğinde runtime | JS bitwise coercion veya host int genişliği dili değiştirmez | Bütün operand türleri, negatif/üst sınırlar, CHECK açık/kapalı |
| IFF/XNOR ve diğer logic16 | Ortak truth/bit tablosundan lowering | Ariteye göre tembel IFF ayrı; yan etkili dal bir kez | Doğruluk tablosu, geniş bit değerleri ve yalnız seçilen dal etkisi |
| F32 on JS | Her dilsel yuvarlama noktasında uygun F32 işlem/hizmet; yalnız depoda daraltma yeterli olmayabilir | Ortak F32 ara sonuç ve dönüşüm sözleşmesi | ULP, taşma, signed zero, subnormal, NaN/INF |
| F80/F128 ve BIGI/BIGF/BIGD/BALL | Soft-float/bignum provider'ını native ve JS/WASM hedefe derle veya mevcut provider ABI'sine bağla | Gerçek hassasiyet, özel değer, yuvarlama, copy/drop | F64'ün ayıramadığı girdiler; provider sürüm/hash ve hata/ömür |
| TipN | Tek tagged/encoded sayı sözleşmesi ve ortak aritmetik | NONE/NAN/INF sınıfları ve K-E dönüşüm doygunluğu; erken operand clamp yok | Her tür sınırı ve katlanmış/katlanmamış eşliği |
| STRING/WSTRING/Unicode | Uzunluk taşıyan ortak runtime; UTF-8/UTF-16 dönüşümü yalnız belgeli sınırda | Gömülü NUL, LEN seçicileri, byte ve Unicode farkı | Türkçe harf, combining, astral, invalid sequence ve NUL fixture |
| ARRAY/REDIM/PRESERVE | Rank/bounds/stride/owner descriptor ve ortak veri işlemleri | Aynı indeks, shape, preserve ve hata; JS Array'e kör eşleme yok | Alt/üst sınır, boş/çok boyutlu, managed öğe ve yan etki sırası |
| FOR EACH snapshot / STATIC / DO EACH | Ortak iterator/create-next-close + provider snapshot/live capability | Sığ value snapshot, kopyasız garanti, canlı cursor; çıkışta tam cleanup | Mutasyon, alias, append/silme sınırı, THROW/CANCEL/RETURN ve sayaçlar |
| TYPE/STRUCT/UNION sonuçları | Mevcut layout + owner-aware copy/drop; onaylı internal caller hidden result slot | Caller/callee sahipliği, kısmi rollback, FFI public ABI ayrı | Alan tipleri/STRING içeriği, recursion, error/cancel ve altı motor dönüşü |
| CLASS/INTERFACE/elmas | Ortak layout/type-id/vtable/interface slot ve tek ortak taban | Method dispatch, cast, alias ve DELETE ömrü | Shared G kimliği, ctor/dtor sırası, override ve yaşam testleri |
| BYREF/REF/typed pointer | Addressable cell/descriptor, origin+offset+stride ve uygun adapter | Gerçek alias, evaluate-once, bounds/ömür; JS değer kopyası BYREF değildir | Aynı depoya iki alias, nested call ve managed alan/argüman |
| Native raw pointer / PEEK/POKE | Native yolda gerçek adres; WASM'da açık linear-memory bölgesi, hosta ABI marshalling | Host process adresi ve WASM offset aynı sayılmaz; raw risk kullanıcıda | Erişilebilen bellek bölgesi, width/sign, overflow ve FFI yaşamı |
| CODEPTR/dolaylı çağrı | Native adres; WASM function table/typed import; JS closure/handle adapter | İmza ve callback lifetime; farklı adres uzaylarını eşitleme yok | Callback, wrong signature, module unload ve dangling handle |
| CALL(API)/DLL/FFI | Native gerçek loader/ABI; webde aynı API'nin portu veya açık host import/bridge | Parametre türü, STRING/buffer sahipliği, hata ve side-effect | Gerçek dış çağrı/sonuç; missing provider tanısı ayrı negatif |
| Dosya/konsol/süre | Native OS runtime, uygun WASI/import veya browser host adapter | Programın senkron/yan etki/sıra sözleşmesi; async farkını gizleme yok | İzole geçici dosya/byte içerik, console event, monotonic süre |
| THREAD/PARALEL/TASK/EVENT/PIPE | Host thread/worker ve ortak Model D scheduler/owner hizmetleri | Paylaşım, isolation, cancel/join ve hata gözlemi; kooperatif scheduler eşzamanlılık garantisini taklit etmez | Gerçek iki worker, yarış/owner ve error/cancel; tek thread testi yeterli değil |
| TRY/CATCH/FINALLY | Ortak exception state ve cleanup lowering; gerekirse hedef exception mekanizması | Trap/host exception uXBasic hatasına yalnız belgeli çeviriyle geçer | Hata/return/cancel birleşimi; cleanup bir kez, doğru birincil/ek hata |
| GOTO/GOSUB ve karmaşık CFG | Ortak CFG → structured lowering veya gerekliyse dispatcher/state machine | Atlanmayan finally/owner ve aynı kontrol akışı | İç içe çıkış/geri dönüş, label ve hata yolu |
| Generic/lambda/closure/STREAM | Mevcut specialization/type/capture sözleşmesi; environment ve state machine | BYREF escape, capture lifetime, yield/cancel cleanup | Captured mutable value, recursion, boş/erken kapanış |
| TABLE/SQL ve alan kütüphaneleri | Mevcut provider'ı port et veya aynı schema/semantik adapter'ına bağla | Aynı query/ordering/null/precision; ikinci örtük SQL dili yok | Aynı veri seti, unordered sonuç için belgeli oracle, owner/error |
| META reflection/serializer/test/export | QUERY → kayıtlı üretici → normal kaynak veya gerçek manifest tüketicisi | Erişim/opaque/ABI/origin; yalnız attribute bulunması üretim değildir | Üretilen rutin gerçekten çağrılır; roundtrip/test keşfi/export yüklenir |
| MIR INLINE politikası | Gerçek MIR pass; metadata ve analiz invalidation | Argüman bir kez/sırayla; BYREF/error/ownership ve debugging origin | Dönüşüm öncesi/sonrası aynı davranış; gerçek politika uygulanmış |
| INLINE ... END INLINE x64 assembly | Native assembler; diğer hedefte aynı işi yapan portable kaynak/provider seçimi | x64 komut baytını JS/WASM opcode'uymuş gibi çalıştırma yok | Native gerçek çalışma; diğer hedefte açık ret veya ayrıca kabul edilmiş eşdeğer |

## Host profilleri ayrı raporlanır

JS için browser ile native JS host aynı yeteneklere sahip değildir. WASM için browser import seti, gömülü runtime ve WASI ortamı ayrı profildir. Bir WASI dosya çağrısı browser'da kendiliğinden bulunmaz; bir browser DOM hizmeti bare WASM'da yoktur. Runtime adapter platform farkını yönetebilir, platformun sunmadığı yetkiyi yaratamaz.

WAT çıktısının doğrulanması, WASM binary'sinin yüklenmesi ve aynı host/profile altında gözlenebilir etki üretmesi ayrı testlerdir. Windows DLL'yi bir web hedefine taşımak için JS/WASM portu veya dış host köprüsü gerekir. Köprü native kodun hostta çalıştığını açıkça raporlar; aynı mimaride tamamen yerel browser çalışması diye gösterilmez. Başka makineye ağ servisi eklemek bu paketle yeni kabul edilmiş dağıtım tasarımı değildir.

META, backend eksiklerini bulup wrapper/test/kod üretebilir; gerçek provider'ı veya ownership/ABI uygulamasını yoktan var olmuş sayamaz. Şimdilik açık tanı verilmesi sağlıklı ara durum olabilir; taşınabilir çekirdek özelliklerin nihai tamamlanma hedefinden çıkarılması anlamına gelmez.

## Teknik dayanak ve çıkarım sınırı

WebAssembly'nin resmi çekirdek tanımı sayısal tipleri, linear memory, function tables ve host imports'ı açıklar; dosya/OS hizmetleri için seçili embedder gerekir. Bu, yukarıdaki marshalling/provider önerisinin dayanağıdır; uXBasic implementasyonu için doğrudan test kanıtı değildir. [WebAssembly Core Overview](https://webassembly.github.io/spec/core/intro/overview.html).

ECMAScript Number güvenli tamsayı sınırı ve BigInt modeli, JS'de I64/U64 için exact taşıyıcı ihtiyacını destekler. Bütün I64 işlemlerini yalnız Number'a bırakmama sonucu bu kaynaklardan yapılan teknik çıkarımdır. [ECMAScript Number.MAX_SAFE_INTEGER](https://tc39.es/ecma262/multipage/numbers-and-dates.html#sec-number.max_safe_integer), [ECMAScript Numeric Types](https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html#sec-numeric-types).

WASI yeteneklerini seçili runtime/host izinleriyle açmak gerekir; mevcut CLI örnekleri uXBasic'te belirli bir WASI sürümünün veya import adapter'ının uygulandığını kanıtlamaz. [Wasmtime CLI seçenekleri](https://docs.wasmtime.dev/cli-options.html).

Bu dış kaynaklar 1 Aralık 2026'da açıldı. Paket uXBasic hedeflerini bu kaynakların sürümüne göre genişletmez. Yeni C/C++ backend, yeni servis numarası sözdizimi, yeni optimizer politikası veya yeni numeric tip eklenmez.
