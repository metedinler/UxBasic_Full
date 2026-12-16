# P13 / S-030 hazırlık denetimi

Tarih: 17 Kasım 2026. Bu çalışma salt okunur kaynak incelemesidir; derleyici/runtime kaynağı, süreçler ve asıl takip belgeleri değiştirilmedi. Yeni build, motor yürütmesi, LLM/API isteği veya RAM ölçümü yapılmadı. Aşağıdaki riskler yürütülmüş yeni kusur diye sunulmaz. Devam eden genel regresyonun sonucu bu belgeye varsayımla yazılmadı.

## 1. Yetkili sıra ve sınır

`doc/tasarim/UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md:141–156` P13'ü mevcut owner/frame/slot/cleanup üzerinden tarif eder. Yeni tracing GC, yeni public OWNED/BORROWED syntax'ı veya tüm nesneleri otomatik yıkma kararı verilmiş değildir. S-227 record return açık ret olarak kalır. `ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md:18–31` A3/B/C/D/E'nin ayrı kapılar olduğunu belirtir; P11/P12 dar kabulü bunları kapatmaz.

## 2. Canlı kaynakta gerçekten bulunanlar ve kalanlar

| Alt alan | Sınıf | Bulunan kod ve açık sınır |
|---|---|---|
| A3 scalar STRING/dizi/TYPE frame cleanup | Kod var; tarihli ve P11/P12 dar test kanıtları var | `src/codegen/x64/mir_x64_codegen.fbs:1915` frame slot başlangıcı; `:2081–2135` STRING owner hücreleri ve sayısal backing blok temizliği. `src/semantic/mir_lower_stmt.fbs:759–776` managed library type yerelleri ve BYVAL parametreler için mevcut DROP çağrılarını üretir. Bunları henüz yazılmamış saymak yanlış. |
| A3 normal provider copy/drop sözleşmesi | Kod var; genel kapsam kısmi | `src/semantic/library_type_contract.fbs:459–493` BITCOPY/CLONE/RETAIN/FORBIDDEN ve provider DROP doğrulaması; `:532–540` managed DROP gereksinimi. Provider hook adının olması bütün escape/exception yollarında yaşam kanıtı değildir. |
| A3 faulting ifade geçicisi | Kısmi | `src/codegen/x64/mir_x64_codegen.fbs:1287–1318`, yalnız pozitif stmtSeq'li hata JMP'sinde, private `__T` STRING owner için bütün fonksiyonu tarar; başka statement kullanımını gördüğü değeri bırakmaz. Bu, CFG üzerinde kesin last-use analizi değildir. `stmtSeq=0` için bu dar erken temizleme yolu çalışmaz; frame sonu temizliği bundan ayrıdır. |
| A3 exception/cancel metadata | Kod var; sınır testi eksik | `src/semantic/mir_model.fbs:16–20` stmtSeq/try/cancel/finally alanları; `mir_exc_pass.fbs:61–64` üretilen kenara bunları kopyalar. `mir_full_exporter_json.fbs:642–644` try/cancel/finally'ı dışa verir. İncelenen kaynaklarda kamuya açık JSON→MIR ownership/liveness yeniden kurucusu bulunmadı. Bu nedenle “imported MIR tamam” ya da “imported MIR her zaman bozuk” denemez; metadata'sız programatik MIR için test gerekir. |
| A3 kaçan kayıt sonucu | Açık ret | S-227'deki ortak semantic ret korunur; gerçek record return/escape desteği yerine ret testini başarı diye göstermemek gerekir. |
| B CLASS DELETE / alias güvenliği | Kısmi; önemli alt korumalar var | `mir_x64_codegen.fbs:1511–1552` gerçek sınıf vtable destructor thunk'ı, atomik `lock cmpxchg` ile tek yıkıcı kazananı ve 1=destroying/0=dead başlıkları kullanır. `src/runtime/exec/exec_stmt_memory_core.fbs:1120–1148`, canonical `src/interpreter/mir/mir_interp.fbs:431–478`, JS embedded `:623–626`, WASM bridge `:49` benzer dead/reentrant DELETE davranışına sahiptir. |
| B CLASS pin/generation ve geri kazanım | Genel çözüm kaynakta yok; mevcut korumadan ayrı | Native NEW `mir_x64_codegen.fbs:1571–1611` calloc ile blok ayırır; DELETE açıklaması `:1517–1523` bloğun bilerek free edilmediğini söyler. Bu eski S-574 kararını koruyan tombstone çözümüdür, tekrar kullanılabilir generation handle veya kullanım süresini örten pin değildir. `src/interpreter/common/interp_heap.fbs:20–45` slotta active/destroying vardır; generation/pin yoktur. |
| C normal ctor/dtor ve STATIC_INIT | Kod var; hata kapıları kısmi | `src/runtime/exec/exec_class_layout_helpers.fbs:278,318,370,394` kurucu/yıkıcı çağrı ve zincirleri; `semantic_static_locals.fbs:75–157` STATIC'i lock + READY guard'a indirger, READY yalnız initializer assignment'tan sonra yazılır. Başarılı static-once testi rollback/THROW/cancel testinin yerine geçmez. |
| C dtor hata sonlandırması | Kaynakta somut açık kenarlar | AST `exec_stmt_memory_core.fbs:1139` dtor hatasında dead/reset satırlarından önce döner. Canonical `mir_interp.fbs:462` dtor hatasında active/destroying sonlandırmasından önce döner. JS embedded `:626` ve WASM bridge `:49` dtor çağrısından sonra dead/delete yapar; native host exception'ı için finally yoktur. Bunların uXBasic THROW'a görünür etkisi gerçek motor testiyle ayrılmalıdır. |
| D FFI token/STRING güvenliği | Kod var; yaşam sözleşmesi kısmi | `runtime_ext/uxffi/uxffi.c:110–150,177–195` generation token ve stale sınıflaması; `:292–337` kilitli STRING kopyası ve token release; `:498–519` STRPTR sonucunu sahipli kopyaya dönüştürme var. “FFI hiç sahiplik denetlemiyor” yanlış. |
| D FFI call süresi ve unload/retained callback | Kısmi / ileri sözleşme yok | `uxffi.c:184–190` pointer çözümleme kilidi ffi_call'dan önce bırakılır; `:468–490` çözülmüş PTR ile çağrı yapılır. `:322–337` release ile `:351–363` shutdown/FreeLibrary çağrı süresini örten aktif-call lease tutmaz. Bu kaynak riski eşzamanlı rendezvous testi olmadan doğrulanmış UAF diye kaydedilmez. İncelenen ABI'de retained/async callback owner descriptor'ı bulunmadı. |
| E gerçek JS/WASM worker | İncelenen üretilen provider'da yok; host capability/fallback var | `src/semantic/mir_lower_expr.fbs:784–848` canonical TASK_SPAWN üretir. Native `mir_x64_task_v2.fbs:485–518` gerçek runtime task çağrılarına bağlar. JS `js_stmt_emit.fbs:398–436` bilinmeyen runtime çağrısını callHost'a bırakır; embedded `:718` eksik host binding'i açık hata yapar. JS/WASM üretim kaynaklarında Worker/worker_threads/SharedArrayBuffer/Atomics tabanlı task provider bulunmadı. Generic host bridge varlığı gerçek worker uygulaması değildir; dış host'un ayrıca bağladığı olası provider bu taramayla reddedilmez. |

### Birbirine karıştırılmaması gereken ayrı altyapılar

- `runtime_ext/uxclz/src/uxclz.cpp:65,184–226,410–417` generation handle içerir. Bu ayrı kütüphane `include/modules/uxclz.uxmh` ve `uxclz_object.uxmh` üzerinden sunulur. Core CLASS NEW/DELETE yolu bu kütüphaneye otomatik bağlanmış değildir.
- `runtime_ext/uxffi/uxffi.c` token generation'ı FFI adreslerinin kimliğidir; core CLASS pin/generation kapısını kapatmaz.
- `src/common/memory_ref.fbs:38–39` generation ve tombstone taşısa da raw address yeniden canlanması eski alias'ın kimliğini tek başına kanıtlamaz. B grubuna otomatik güvenlik sertifikası değildir.
- JS GC, WASM host Map ve native STRING owner registry farklı depolardır. Native owner sayacı 0 olması web nesne Map'inin boş olduğunu kanıtlamaz.

## 3. İlk üç küçük ortak kök halkası

Bunlar tüm P13'ü tek seferde bitirme önerisi değildir. Her halkada önce mevcut adayla başarısızlık/eksik kanıt ölçülür; yeni kullanıcı dil kararı gerektiren bölüm bu dar halkanın dışında tutulur.

### P13-a — Hata kenarında private STRING geçicisinin yaşamını metadata sınırında doğrula

**Neden ilk:** Son P11/P12 ömür kabulünün hemen devamıdır; CLASS/FFI ABI tasarımını beklemez. Mevcut stmtSeq taraması iki zıt riski dengeliyor: geçiciyi erken bırakmak ve CATCH içinde artık gerekmeyen büyük geçiciyi frame bitene kadar tutmak.

**Dosya alanı:** `src/codegen/x64/mir_x64_codegen.fbs:1287–1318`; `src/semantic/mir_exc_pass.fbs:61–64,137–161`; metadata/verifier gerekiyorsa `src/semantic/mir_model.fbs` ve `mir_verifier.fbs`. Bu halka legacy EACH helper'ını yeniden yazmaz.

**Hazır anlamlı testler:** `tests/task_provider_completion/ownership_cleanup/expression_catch_release.uxb`, `expression_return_finally.uxb`, `expression_cancel_nested.uxb`; `tests/s734_snapshot_lifecycle/return_finally.uxb`, `goto_finally.uxb`. Bunlar tutulması gereken RETURN snapshot'ı ile bırakılması gereken argüman geçicisini ayırır.

**Eklenecek en küçük sınır testi:** aynı MIR davranışını pozitif stmtSeq ve stmtSeq=0 ile programatik oluştur; başka basic block'ta kullanılan STRING snapshot'ını ve hata kenarında artık kullanılmayan STRING'i ayrı test et. Metadata yoksa güvenli fallback veya açık doğrulama tanısı gerekir; bütün private STRING'leri körlemesine bırakma. Kamu MIR importer'ı varmış gibi CLI icat etme.

**Kapanış:** CATCH içindeki ikinci turdan itibaren kalan owner/bayt artışı 0; bekletilen NUL içeren RETURN sonucu doğru; normal/cancel/THROW dış kenarları doğru; gerekli metadata kaybı görünür. S030/A3 genel kapanmaz, yalnız bu sınır alt maddesi kanıtlanır.

### P13-b — Destructor user-code çağrısını exception sınırı ve nesne sonlandırmasıyla birleştir

**Somut ortak kök:** `src/semantic/mir_exc_pass.fbs:32–43` kullanıcı kodu çalıştıran METHOD_CALL/MIR_VIRTUAL_CALL/MIR_OBJECT_NEW/CALL'u sınıflar; DELETE_OBJECT/MIR_DELETE_OBJECT bu listede yoktur. Native DELETE ise doğrudan vtable dtor thunk'ı çağırır (`mir_x64_codegen.fbs:1544`). Destructor yeni THROW üretebildiğinden bu bir normal kullanıcı çağrısı gibi hata devam kenarı gerektirebilir. Bu salt kaynak bulgusudur; ikinci bir exception sistemi ekleme gerekçesi değildir.

**Dosya alanı:** önce `mir_exc_pass.fbs` ve mevcut DELETE_OBJECT lowering/dispatch; ardından aynı sözleşmenin AST `exec_stmt_memory_core.fbs:1139`, canonical `mir_interp.fbs:462`, JS generated `:623–626`, WASM bridge `:49` karşılıkları. Üretilen JS dosyasına değişiklik gerekiyorsa asıl runtime kaynak/generator zincirini önce bul; sadece generated kopyayı düzeltme.

**Hazır test:** `tests/design_comparison_20261103/destructor_throw.uxb`; geriye uyum için `tests/oop_parity/delete_real_type.uxb`, `delete_order_chain3.uxb`, `delete_double.uxb`, `delete_reentrant.uxb`, `delete_alias_not_nothing.uxb`, `no_auto_destroy_at_exit.uxb`.

**Kapanış:** dtor THROW asıl CATCH'e ulaşır; normal gövdenin sonraki satırı çalışmaz; ikinci DELETE dtor'u yeniden başlatmaz; kalan alias ölü nesne erişim hatası alır. Taban yıkıcının hata halinde çağrılıp çağrılmayacağı ve ikincil hata önceliği mevcut karar/issue'dan kesinleştirilmeden yeni anlam dayatılmaz. Başlık sonlandırma ve owned alan cleanup sayaçları ayrı ölçülür. Tombstone blokları bu halkada kör free edilmez; B grubunun generation sorunu çözülmüş sayılmaz.

### P13-c — Senkron FFI çağrısı boyunca token ve DLL yaşamını koru

**Somut ortak kök:** `uxffi.c:177–195` lookup anında doğrulanan pointer'ın, `:490` ffi_call tamamlanana kadar yaşadığı ayrı garanti değildir. Aynı shared-lock sınırından sonra release/shutdown gelebilir. STRING dönüş kopyasını koruyan mevcut `g_string_call_lock`, bütün PTR çağrılarını ve module unload'u otomatik korumaz.

**Dosya alanı:** yalnız `runtime_ext/uxffi/uxffi.c` ve gerekiyorsa `uxffi.h`; `src/runtime/ffi/runtime_ffi.fbs:358–382` bridge unload akışıyla sınır kontrolü. Core CLASS, task scheduler, EACH veya source metadata alanına dokunmaz. Aktif geliştirme yokluğu koordinasyon dosyasından tekrar doğrulanır.

**Hazır testler:** `tests/native/ffi_contract/test_uxffi_contract.py`, `test_uxffi_pointer_classify.py`, `uxb_ffi_token_test.c`; `tests/libraries/ffi_final/test_uxffi_uxconfig_roundtrip.py`; `tests/task_provider_completion/run_ffi_contract.py`. Sonuncusu ABI argüman/sonuç testidir, async retained lifetime kanıtı değildir.

**Eklenecek en küçük sınır testi:** test DLL'i çağrı içinde event ile beklerken ikinci OS thread release veya shutdown ister; çağrı gövdesi hâlâ geçerli token/module kullanabilmeli veya çağrı başlamadan kararlı açık ret almalı. Ölü token yeniden verilince stale ret korunmalı; çağrıdan sonra lease kalmamalı. Global mutex'i tüm foreign call boyunca tutmak reentrant callback deadlock'u doğurabilir; aktif-call sayacı/lease ve kapanış protokolü mevcut recursive çağrı testleriyle ölçülmeli.

**Kapanış:** gerçek overlap, iki iş parçacığında çağrı/release/shutdown sınırları; borrowed raw adres owner'ı ile bridge-owned token farklı; sızıntı ve deadlock yok; mevcut ABI dönüşleri ve raw-pointer band sınıflaması korunur. Async retained callback/foreign allocator eşleşmesi hâlâ D'nin ayrı açık alt kapısıdır.

## 4. Daha büyük işlerin küçük kabul gibi sunulmaması

CLASS generation/pin ve slot reuse, constructor partial-initialization ledger/rollback, host worker task provider ve async retained callback descriptor'ı bu üç dar kökün ardından ayrı imalat gerektirir. Bunlar için mevcut normal ctor/dtor/STATIC kodu korunur; yeni gövde yazmadan önce gerçek testte hangi sınırın eksik olduğu ölçülür.

`tests/design_comparison_20261103/constructor_throw.uxb` ve `tests/task_provider_completion/lock_lifetime/static_once.uxb` başlangıç fixture'larıdır. İlki tamamlanmış taban parçasının rollback'i için genişletilmeli; ikincisine initializer THROW/cancel sonrası ikinci çağrı ve kilit bırakma testi eklenmeli. “STATIC lock kodu var, bütün C kapandı” sonucu çıkarılamaz.

Bu denetim yeni sorun numarası açmaz. Her uygulama, asıl S030/A3/B/C/D/E ve ilgili S574/S734/S735/S227 kayıtlarında aynı alt kapsamda izlenmelidir. Testin beklediği eski ret, çalışan özellik sayılmaz.
