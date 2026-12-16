# CLI, çalışma anı ve altı motor sözleşmesi

Bu belge mevcut kabul edilmiş mimariyi R1'e bağlar. Kaynakta görülen seçenekler, hedef özellikler ve yeni ölçüm birbirinden ayrıdır. Ayrıntılı seçenek listesi `05A_CLI_KAYNAK_ENVANTERI.md` içindedir.

## Motorlar ve gösterimler

| Motor | Girdi ve ana yol | Ortak anlam yükümlülüğü | Bu oturumun yürütme kanıtı |
|---|---|---|---|
| AST | Kaynak → PP → parser/semantic → AST interpreter | Tip, sıra, hata, owner, meta üretilmiş program | YOK |
| MIR | Aynı frontend → semantic/canonical MIR → MIR interpreter | Aynı program semantiği; verifier ve metadata | YOK |
| AST-x64 | AST tabanlı eski native emitter → assembler/linker/runtime | Kabul edilmiş eski yol korunur; yeni dil hedefi dışında bırakılmaz | YOK |
| MIR-x64 | Canonical MIR → native emitter/runtime | Aynı ABI/owner/error ve sayısal sözleşme | YOK |
| JS | Frontend/MIR → JS + runtime/provider + seçili host | NUMBER/BigInt ve host farkları ortak dil kurallarına uyarlanır | YOK |
| WASM | Frontend/MIR → WAT/WASM + runtime/import/provider | Scalar/aggregate/owner ve host contract | YOK |

WAT bir çıktı gösterimidir: WAT üretimi, araçla binary doğrulama ve WASM yürütmesi üç ayrı kapıdır. WAT sütununun varlığı motor sayısını yedi yapmaz. `.ast.json` ve `.mir.json` üretimi de program yürütmesi değildir.

## CLI'dan kaynakta doğrulanan yollar

`src/cli/cli_route_matrix.fbs` içinde `lex`, `par`, `ast`, `sem`, `hir`, `mir`, `int`, `x64`, `jsw`, `wat`, `bld`, `run`, `chk`, `fmt`, `map`, `doc`, `rel`, `mtx`, `hlp`, `ver` route kayıtları vardır. `x86` emekli hedef olarak tanılıdır; korunacak altı motordan biri değildir.

`int` satırı AST yorumlayıcısını; MIR seçimi `--interpreter-backend MIR` veya ilgili MIR yürütme akışını belirtir. `x64` adı tek başına AST-x64/MIR-x64 kanıtı vermez: `--codegen-source`, `--x64-mode` ve gerçek backend raporu birlikte kaydedilir. `mtx` mevcut surface raporlarını üretebilir; otomatik dolu registry hücresi gerçek test geçişi değildir. `chk/rel` komutunun tanınması da sürümün tüm özelliklerinin kabulü demek değildir.

## Ayarların derleme ve çalışma anında sahipliği

| Alan | Tek bağlamda tutulacak bilgi | Korunan kural / kabul |
|---|---|---|
| Kaynak ve @response | Asıl yol, argüman kökeni, kaynak hash'i, include zinciri | Response dosyasıyla direkt CLI aynı seçimi vermeli |
| Hedef/motor/ABI | Hedef, emitter, interpreter backend, host, pointer/handle modeli | Uyumsuz seçim tanılı; sessiz başka motora kaçış yok |
| Çıktı | `--out-root`, `--artifact-root`, `--run-id`, açık `*-out` yolları | Paralel derlemeler ve CWD bağımsızlığı; eski çıktı yeni PASS yapılmaz |
| PP/META | Registry sürümü, faz, profil, SOURCE_MAP, dependency, bütçe | A/B seçici yok; bloke faz gizlice atlanmaz |
| Tanı | `--diag-format`, dil, hata sınırı, error log/sidecar | Kod/severity/span/origin eşliği; ret ile çalışma ayrılır |
| Yorumlayıcı | `--max-steps`, motor seçimi, virtual/memory profili | Testte kullanılan değer kaydedilir; varsayılanlara evrensel yeni limit eklenmez |
| Görevler | `--task-workers`, Model D, scheduler/host kimliği | Worker ve event ownership; timeout kill/drop yetkisi değildir |
| Sayısal | CHECK, dönüşüm/yuvarlama, TipN, geniş sayı provider'ı | META ayrı aritmetik sistemi kurmaz; F80/F128 F64'e sessiz daralmaz |
| Dış runtime | `--extfp-runtime-dir`, DLL/import library, provider hash ve ABI | Dosya varlığı gerçek loader/çağrı kabulünden ayrıdır |
| Konsol/dosya | Console mode, host binding, çalışma yolu ve yan etkiler | PRINT/INPUT/FILE anlamı platform adapter'ında korunur |
| İzleme | Trace/time/pass/surface/JSON seçenekleri | Kapalı izleme gereksiz runtime mekanizması eklemez; maliyet ölçülür |

Ayar önceliği için eldeki gerçek tüketiciler esastır. Örneğin 25 Ekim PP etki matrisinde açık CLI `--html-out` gibi yolların PP OUTDIR'a üstün olduğu kayıtlıdır. R1 bütün seçeneklere kaynaksız bir genel öncelik dizisi icat etmez. Her bağdaşmaz seçim tüketici kaydında açıklanmalı ve test edilmelidir.

`--task-workers` kaydının kaynak açıklaması native x64 worker sayısının 1..1024 olduğunu; verilmezse mantıksal CPU sayısının kullanıldığını, runtime `UXB_TASK_WORKERS` değişkeninin gömülü değerden önce geldiğini ve senkron referans yorumlayıcılarda bu ayarın etkisiz kaldığını belirtir. Bu **kaynakta gözlenen mevcut uygulama ayrımıdır**; altı motorda gerçek thread/worker parity hedefinin sağlandığını göstermez.

## META CLI hedefi ile bugünkü CLI ayrımı

Eski ayrıntılı plandaki `uxb meta list/describe/explain/trace/graph/preview/check` **hedef araç yüzeyidir**. Bugünkü registry'de bunların tamamının çalıştığı bu oturumda doğrulanmadı. Listeleme gelecekte kayıtlı ad/sürüm/faz/schema, uygulama durumu, gerçek tüketici ve kanıtı aynı yerden göstermelidir. Preview değişiklikleri; explain bağlama/faz/target kararını; check doğrulama sonucunu gösterir. Yeni kısaltma veya komut ailesi tanımlanmaz.

Runtime reflection ile derleme zamanı QUERY farklıdır: QUERY derleyicinin snapshot'ını sorgular; program çalışırken erişilecek reflection verisi için gerçek runtime tüketicisi ve artifact gerekir. RAG indeksinden çıkan açıklama ne lexer/semantic kuralı ne de runtime yeteneğidir.

## Kabul için tutulacak kayıt

Her koşuda kaynak, compiler binary ve runtime/provider SHA-256; kaynak sözleşme sürümü; CLI/ENV/profil; AST/MIR schema/ABI; motor/host; üretilen dosyalar ve hash'leri; exit/stdout/stderr; test oracle kimliği saklanır. Parse/semantic/lower/emit/execute/test ayrı alanlardır. Beklenen ret, atlanan host, WAT üretimi ve gerçekten doğru çalışmış örnek ayrı sayılır.

255 etkin kullanıcı rutin çağrısı hedefi ile compiler'ın PP/META üretim turu, generic instantiation derinliği ve CLI adım sınırı aynı sayaç değildir. Sağlayıcısı olmayan OS/FFI özelliği açık tanı verir; çekirdeğin taşınabilir hesap özellikleri için gerçek lower/runtime desteği tamamlanır. Bu hedefler P0–P8 içinde izlenir; motor kaldırma veya yeni plan açma gerekçesi yapılmaz.
