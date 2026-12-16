# uXBasic — tasarımdan canlı koda uygulama ve takip planı

**Tarih:** 2026-11-15

**Başlangıç durumu:** Tasarım/kod eşleştirme planı; 15 Kasım'da bu belge hazırlanırken compiler kaynakları değiştirilmedi ve test/build çalıştırılmadı.

**17 Kasım canlı durum (güncel):** P11/P12, CL-01 ve tanı konumu alt kabulleri kendi aday/kanıt raporlarında sınırlı kapsamlarıyla ölçüldü; tam dil/model regresyonu ve JS/WASM geniş tamsayı taşıyıcısı açık kaldı. P13-a `stmtSeq=0` native MIR erken STRING temizliği de attempt2 ile dar kapsamda geçti. Güncel sıra A02/P13 içindeki kalan S-030 kapılarıdır; genel S-030/S-135 açık. Kabul ve aday kimlikleri için [P11/P12 canlı kanıt](UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md) ile [P13-a targeted sonuç](UXB_EACH_20261116_KANIT/P13A_TARGETED_SONUC_20261117.md) esas alınır.

**Aktif kod kökü:** uxb/

**Kapsam:** Tip dönüşümü ve yeni veri tipi tasarımları hariç, tasarım belgelerinde bekleyen dil, compiler, backend, runtime, OOP, kütüphane, CLI ve dokümantasyon işleri.

Bu plan, var olan tasarım belgelerini canlı compiler kaynaklarına bağlar. 9 Kasım birleşik karar belgesini ve 10 Kasım kodlama planını tekrar yazmaz; onların dışında kalan tasarım aileleri için uygulama halkalarını ekler, mevcut sıraya bağlar ve her işin kodda hangi katmanlara ineceğini tanımlar.

## 1. Kapsam, kaynak önceliği ve durum dili

### 1.1 Kapsam sınırı

Bu planın uygulanacak işleri:

- döngüler, FOR EACH/DO EACH ve genel iterator;
- task, sahiplik, cleanup, exception, FFI ve provider ABI;
- terminal, SLEEP, DATA/READ/RESTORE;
- OOP, kurucu/yıkıcı zinciri, çoklu kalıtım ve çağrı çözümleme;
- önişlemci ve META;
- AST/MIR ve backend ortaklaştırma;
- JS/WASM/browser hedefleri ve hata eşliği;
- kütüphane sarmalayıcıları, runtime sağlayıcıları ve paket bağları;
- dil yüzeyi, CLI yardımı, kullanıcı/programcı kılavuzları ve test izlenebilirliği.

Tip dönüşüm ailesi, canonical veri tipi kimlikleri, genel TYPE/CLASS/aggregate layout genişletmeleri, yeni matematiksel veri tipleri, typed pointer ve 6502 adresleme bu uygulama planında kodlanmaz. 16 Kasım son dil sözleşmesi bu tasarımları canlı kaynakla uzlaştırır ve açık kullanıcı kararlarını listeler. Karar kapıları kapanmadan bu planın halkaları dönüşüm/typed-pointer ABI’sini varsayamaz; sonradan ilgili uygulama halkası ana sıraya eklenir.

### 1.2 Kaynakların bağlayıcılık sırası

1. Mete’nin bu çalışma alanındaki açık ve tarihli kararları.
2. Güncel sorun/karar/iş kayıtları: ai_koordinasyon/DURUM.md, SORULAR_CEVAPLAR.md, SORUN_TAKIP.md, KARAR_VE_GOREV_DEFTERI.md.
3. UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md: tasarım tarihçesi ve birleşik karar tabanı.
4. UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md: DR01–DR15 kaynak denetimi.
5. UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md: P00 ve uygulama sırası.
6. BSS 1.0, OOP, META, WASM, S-xxx ve kütüphane yol haritaları: kendi konu alanlarının tasarım girdileri; son kullanıcı kararlarını geçersiz kılamazlar.
7. GitNexus, tekdosyaklsoru ve Obsidian ikinci beyin: konum/tarih/bağlantı bulmak için ikincil kaynaklar. Bunların indeksleri compiler kodunun ya da test kanıtının yerine geçmez.

Belge oluşturulma veya kopyalanma tarihi, tek başına tasarım kararının tarihi değildir. Çakışma görülürse güncel karar günlüğü ve sorun kaydı kontrol edilir; açık karar sessiz varsayımla kapatılmaz.

### 1.3 Takip durumları

| Etiket | Kullanım |
|---|---|
| PLAN-ONLY | Tasarım var; canlı kodda yürütüldüğü gösterilmedi. |
| CODE-PARTIAL | Kodun bir veya daha fazla katmanı var; davranış veya hedef eşliği eksik. |
| CODE-FOUND-VERIFY | İlgili sembol/kod bulundu; çalışan özellik iddiası için güncel hedef doğrulaması bekliyor. |
| VERIFIED-BUG | Canlı kaynak ve mevcut denetim aynı yanlış sonucu gösteriyor; düzeltme halkası açılır. |
| DECISION-GATE | Kullanıcı kararı veya ABI/semantik tercihi bekliyor. |
| SEPARATE-SCOPE | Bu planın dışındaki tip/veri dönüşümü işi; yalnız bağımlılık kaydı tutulur. |
| CLOSED-WITH-EVIDENCE | Yalnız özgün SORUN_TAKIP maddesinde, kaynak kimliği ve gerçek çalışma kanıtı ile kapatılabilir. |

Bir kabul testi yalnız beklenen ret üretiyorsa, olumlu özellik desteği sayılmaz. Kaynakta sembol bulunması da uygulama kanıtı değildir.

## 2. Ürünün bütün halkalarında geçerli kabul sözleşmesi

Mete’nin motorlar arası üretim kararı bütün yeni tasarım halkalarına uygulanır:

1. Her kamu komutu/ifadesi için lexer tanıma, parser/AST oluşturma, semantic/type gate, MIR lowering, AST çalışma yolu, canonical-MIR çalışma yolu, native/x64, JS ve WASM/WAT katmanları tek bir yüzey matrisinde izlenir. Bir feature’ın geçerli olmadığı hedefler de matriste yer alır.
2. Tasarlanan geçerli program, özelliğin desteklendiği bütün hedeflerde aynı kullanıcıya görünen değerleri, sıralamayı, yan etkileri, kontrol akışını ve sahiplik sonucunu verir.
3. Tasarım gereği reddedilen kullanım, hangi motor/komut yolundan girilirse girsin aynı canonical tanı kimliğini, hata sınıfını, kaynak konumunu ve ilgili sembolü verir. Hedef/host adı tanı bağlamı olabilir; aynı hatayı başka bir hata gibi göstermemelidir.
4. Host özelliği olmayan hedefte sessiz noop, sahte başarı veya sıfır sonuç kabul edilmez. Hedef capability kapısında ortak tanı üretilir.
5. Her iş için olumlu çalışma, olumsuz ret, sınır değer, mutasyon/yan etki, hata/erken çıkış ve kaynak/cleanup kapıları ayrı yazılır. Her motorun ölçümü, aday compiler/runtime kimliğiyle kaydedilir.
6. Her uygulama kapanışı, yeni plan maddesine ek olarak asıl SORUN_TAKIP kimliğine işlenir. Yeni numara yalnız gerçekten yeni bir kök neden varsa açılır; benzer görünen işler birleştirilmeden önce kod ve karar kanıtı karşılaştırılır.

## 3. Aktif kaynak alanları ve gerçek kod sahipliği

| Katman | Aktif kaynak alanı | Bu plandaki sorumluluk |
|---|---|---|
| Lexer ve parser | src/parser/lexer.fbs, src/parser/lexer/, src/parser/parser/, parser_stmt_*.fbs | Token/gramer, AST düğümü ve kaynak konumu. Syntax eklemek tek başına feature tamamlamaz. |
| AST sözleşmesi | src/parser/ast_node_kinds.fbs, src/parser/ast_contract_registry.fbs, src/parser/ast_contract_layer_bindings.fbs, src/parser/parser/parser_surface_coverage_gate.fbs | AST kimliği, zorunlu alanlar ve katman yüzeyi kaydı. |
| Semantic ve MIR | src/semantic/, src/type_binding/ | Etki, isim/üye çözümleme, akış, döngü lowering, MIR doğrulama. |
| AST yürütme | src/runtime/exec/, src/interpreter/ast/ | Referans yürütme ve runtime tanıları. |
| Canonical MIR yürütme | src/interpreter/mir/, src/semantic/mir_*.fbs | Canonical program davranışı ve ortak tanı/owner metadata’sı. |
| Native/x64 | src/codegen/x64/, src/target/, native/uxb_runtime/ | Legacy AST-x64 ve MIR-x64 yolları, NASM, native runtime ABI ve gerçek host işlevleri. |
| JavaScript | src/codegen/js/ | JS MIR üretimi, gömülü runtime, host bridge ve browser services. |
| WebAssembly | src/codegen/wasm/ | MIR→WAT/WASM, tip/host import kayıtları, linear-memory runtime, manifest ve browser loader. |
| Kütüphane API’si | include/modules/, libsx/ | Modül imzaları ve uXBasic sarmalayıcıları. |
| Kütüphane sağlayıcısı | runtime_ext/ | C/C++ sağlayıcıları, export/ABI ve host çağrıları. |
| Ürün yüzeyi | docs/, tests/, tools/maintenance/ | Kullanıcı/programcı kılavuzu, doğrulanmış örnek, test matrisi ve dağıtım açıklaması. |

Aktif kaynak düzeni büyük ve bölünmüş olduğundan yeni genel yardımcı açmadan önce aynı işi yapan mevcut semantic, MIR, cleanup, diagnostics, provider veya test aracını bulup kullanmak gerekir. GitNexus ve tek dosya paketlerinin verdiği dosya adları canlı uxb/src ağacında tekrar doğrulanır.

## 4. Var olan karar ve planların kapsama kaydı

### 4.1 Güncel bağlayıcı paket

| Kaynak | Bu plandaki kullanımı | Yeniden yapılmayacak / eklenecek |
|---|---|---|
| doc/tasarim/UXB_SON_DIL_SOZLESMESI_VE_ELESTIREL_TASARIM_DENETIMI_20261116.md | Dönüşüm, veri tipleri, WASM string memory, typed PTR, library type ve BSS karar uyumu için son kullanıcı karar kapısı | N önerileri bağlayıcı karar gibi uygulanmaz; onaylananlar ayrı uygulama halkalarına ve mevcut sorun kimliklerine bağlanır. |
| doc/tasarim/UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md | Tarihçe, karar ve tasarım aileleri; §6–12 ve §14–16 | Tip dönüşüm bölümleri bu planın yürütme kapsamı değil. |
| doc/tasarim/UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md | DR01–DR15 kaynak bulguları ve risk kapıları | Başarısız motor hücreleri kod kapanışı sayılmaz. |
| doc/tasarim/UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md | P00, P11, P12, P13, eski kuyruk, P20, P40, P50, P60, P70 ana sırası | Bu belgenin ayrıntıları ana sıraya ek halkadır; sıra/isim karışıklığı yaratmaz. |
| doc/tasarim/UXB_DENETIM_VE_KODLAMA_DIZINI_20261110.md | Güncel doküman dizini | Bu plana bağlantı eklenir. |
| docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md | U001–U088 sistem tasarımının çalışma kitabı | Her U başlığı kod dosyası ve kabul kapısı olmadan uygulanmış sayılmaz. Type/data-type kapsamı ayrı kalır. |

### 4.2 Ek tasarım kaynaklarının yerleştirilmesi

| Tasarım ailesi | Bağlı belgeler | Uygulama halkası |
|---|---|---|
| Önişlemci ve META | docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md; docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json; birleşik belge §9 ve §18 | M-60: tek command catalog, faz/yetki, effect, sorgu snapshot’ı, transaction ve artifact doğrulaması. |
| Görev/ömrü/paylaşılan veri | docs/tasarim/UXB_S030_FAZ2A_NATIVE_ASYNC_PLANI_20260925_TR.md; docs/tasarim/UXB_S146_GOREV_PAYLASIMLI_VERI_ONERISI_20260925_TR.md; docs/tasarim/UXB_S134_B3_LIFECYCLE_LOWERING_20261014_TR.md; docs/tasarim/UXB_S134_B4_1_PROVIDER_OPERATION_ABI_20261014_TR.md; docs/tasarim/UXB_S134_B4_2_PROVIDER_CAPABILITY_METADATA_20261014_TR.md; birleşik belge §3, §8 | L-13: S030’un gerçek kalan kapıları, görev/provider ABI ve istisna/iptal temizliği. |
| Döngü ve iterator | Birleşik belge §6–8; 10 Kasım P11/P12/P20/P40; S-031/S-034/S-036/S-038/S-107 | I-11/I-12/I-20/I-40: tipli scalar EACH düzeltmesi, genel iterator ve kontrol akışı. |
| Terminal ve veri | Birleşik belge §10–11; docs/tasarim/UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md; terminal eski paket karşılaştırması §19 | H-OLD: SLEEP → DATA/READ/RESTORE → PALETTE/PAL. |
| OOP | docs/OOP_HEDEF_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md; docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md; docs/tasarim/uXBasic_OOP_Tam_Sistem_Denetimi_2026-10-16.md; docs/tasarim/UXB_S483_OOP_SEMANTIK_GUARD_20261013_TR.md; docs/tasarim/UXB_S485_OOP_BASE_CONSTRUCTOR_CHAIN_20261013_TR.md; docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md | O-01…O-05: semantic guard, constructor chain, multiple-inheritance B, runtime lifecycle, all-engine parity. |
| Browser/JS/WASM | docs/BROWSER_TARGET_MASTER_PLAN.md; docs/tasarim/uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md; docs/tasarim/uXBasic WASM hedefi Metinler için doğrusal bellek mimarisi.md; docs/tasarim/UXB_TASARIM_JS_WASM_KUTUPHANE_TIPI_BACKENDLER_20260920_TR.md | W-01: surface/capability/host ABI and actual browser/WASM execution. String layout is a separate data-layout design dependency. |
| FFI/library/provider | docs/tasarim/UXB_S404_MANIFEST_PAKET_STANDARDI_20261011_TR.md; docs/tasarim/UXB_S410_LIBTYPE_TANI_DIKEY_HALKA_20261011_TR.md; docs/tasarim/UXB_S440_ORtak_Cagri_Tanisi_20261013_TR.md; docs/tasarim/UXB_S444_JS_UNCAUGHT_EXCEPTION_BOUNDARY_20261013_TR.md; docs/tasarim/UXB_S445_DLL_ARGUMENT_TYPE_LIST_TANI_20261013_TR.md; docs/tasarim/UXB_S499_LIBTYPE_HEDEF_PROVIDER_KAPISI_20261013_TR.md; docs/tasarim/UXB_S500_LIBTYPE_TANI_SOZLESMESI_20261014_TR.md; root library roadmaps | F-01: shared signature/capability/diagnostic and module facade→provider→target path. Data-type provider behavior remains separately scoped. |
| Older whole-project plans | docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI_REVIZE.md; docs/UXB_ACIK_ISLER_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md; docs/tasarim/UXB_KALAN_ISLER_UYGULAMA_20261007_TR.md; docs/tasarim/UXB_ONERILER_UYGULAMA_20261007_TR.md; docs/codexplan.md; docs/COPILOT_MANDATORY_UXBASIC_PLAN.md | Historical lineage and coverage check. Their old step numbers are not a new priority order. |
| Library roadmaps | docs/UXCOLLECTIONS_ROADMAP.md; docs/UXDATAFRAME_ROADMAP.md; docs/UXDATASET_ROADMAP.md; docs/UXGRAPH_ROADMAP.md; docs/UXMATRIX_ROADMAP.md; docs/UXTENSOR_ROADMAP.md; docs/UXNN*_ROADMAP.md; docs/UXONNX*_ROADMAP.md; terminal comparison in combined design §19 | Library work is mapped to the relevant facade and runtime_ext provider; matrix/tensor/dataframe type-system work is SEPARATE-SCOPE. |
| Pointer and type design | docs/tasarim/UXB_TASARIM_TYPED_POINTER_VE_RAW_PTR_20260920_TR.md; docs/tasarim/UXB_TASARIM_PTR_BYTE_ARITMETIGI_VE_ARRAY_STRIDE_20260920_TR.md; docs/tasarim/UXB_TASARIM_6502_ADRESLEME_VE_PTR_ARITMETIGI_20260920_TR.md; docs/tasarim/UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md; docs/tasarim/UXB_BIRINCI_SINIF_KUTUPHANE_TIPI_TASARIM_PAKETI_20260920_TR.md; type-conversion plans | SEPARATE-SCOPE under the current request; only dependency links are retained here, with no new pointer syntax, data layout, conversion or type ABI decisions. |

## 5. Uygulama halkaları ve dosya bazında işler

### A00 — Ortak izleme tabanı (P00)

**Kaynak:** 10 Kasım planı P00.

**Hedef:** Aday compiler/runtime ve kaynak ağacının kimliğini sabitlemek; kullanıcı kararı, eski davranış, onaylı hedef ve öneriyi ayırmak.
**Dosyalar:** Dört ai_koordinasyon günlüğü, her özgün S maddesi, bu planın kabul matrisi; her kod halkasında değişen canlı source listesi ve build/runtime manifesti.

**Kapanış:** başlangıç kaynak/hash bilgisi, gerçek compiler/runtime çifti, komut/exit/stdout/stderr/diagnostic JSON ve ilgili issue ID yazılıdır. Mevcut worktree değişiklikleri önce okunur; başka bir ajanın aktif dosyası üzerine yazılmaz. Bu çalışma alanı şu anda kirli olduğu için mevcut değişiklikler korunur ve uygulama başlamadan önce dokunulacak dosyalar yeniden kontrol edilir.

### A01 — Scalar EACH tip kaybı (P11/P12, S-107/S-044 bağlantısı)

**Canlı kaynak başlangıç bulgusu (10 Kasım):** src/runtime/exec/exec_stmt_flow.fbs içinde ExecRunForEachStmt scalar yolu `Integer` dizisi ve ExecEvalNode kullanıyordu. Bu, F64 ve STRING scalar-literal yanlışlarıyla eşleşiyordu. src/codegen/x64/code_generator.fbs içindeki X64EmitForEachStmt/X64EmitDoEachStmt ayrı P12 halkasıdır.

**Değişecek/yeniden kullanılacak yerler:**

- src/runtime/exec/exec_stmt_flow.fbs: FOR için önceden yakalanan, DO için sırası geldiğinde yakalanan typed ExecValue snapshot/binding.
- src/runtime/exec/exec_state_value_utils.fbs: mevcut typed init/store/declared-type yardımcıları; gerekiyorsa hata iletimini doğrula.
- src/runtime/memory_exec.fbs ve src/runtime/exec/exec_types.fbs: geçici owner/argument ömrünün mevcut sözleşmeye bağlanması.
- src/codegen/x64/code_generator.fbs: X64EmitForEachStmt/X64EmitDoEachStmt içinde kaynak türü, snapshot yuvası ve hedef türünü koruyan typed store/load.
- AST/MIR/JS/WASM yolları: yalnız tanı ve kabul matrisinde; bu dar düzeltme yeni iterator ABI veya yeni dil özelliği eklemez.

**Kabul:** F64 1.25/2.75; STRING literal tek scalar değer; F32, I64/U64, BOOLEAN, NUL string ve iç içe ifade; çağrı bir kez; FOR/DO değerlendirme zamanlaması; RETURN/THROW/BREAK/CONTINUE/cancel cleanup. ARRAY gerçek indis, DICT value binding’i, mevcut snapshot/live ayrımı ve LIST/DICT legacy açık retleri aynı kalır.

**16 Kasım kod ilerlemesi:** AST scalar fallback `ExecValue` snapshot ve typed expression evaluation kullanacak şekilde değiştirildi. FOR listedeki ifadeleri gövde başlamadan birer kez yakalar; DO her ifadeyi sırası geldiğinde değerlendirir. Bağlama `ExecApplyDeclaredType` ve mevcut setter yolunu kullanır; döngü sırası ve ikinci binding korunur. Ayrı aday `build/compilers/codex_p11_20261116/uxb.exe` başarılı derlendi. Çalıştırılabilir davranış testi yapılmadı; bu nedenle P11/S-135 kapanmadı. P12 ve genel S-030 açık kalır.

**17 Kasım canlı güncelleme:** Ortak tek aday `codex_p12_20261116` (`1c265061...`) P11/P12 ve JS STORE_VAR typed bağlamasını içerir. Aynı taban43/48; dört yeni typed program24/24; geniş integer ek program4/6; native STRING ömür9/9. Kaynakta bulunma ile gerçek çalışma ayrımı böylece dar kapsamda kapandı; JS/WASM I64/U64 taşıyıcı ve tam model regresyonu açık. İlk büyük BYREF stresinin yük altındaki iki120sn zaman aşımı aynı adayla yük azalınca55.922/52.484sn'de doğru sonuçla tekrarlandı; ilk ham sonuç korunur. Genel S135/S030 kapanmaz. [Güncel uygulama/kanıt](UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md), [P13 hazırlık alanları](UXB_EACH_20261116_KANIT/P13_HAZIRLIK.md). Kod/derleme ile test/rapor ayrı Codex sahipliğindedir; bu not yeni bağımsız S031 başlangıcı değildir.

### A02 — Genel yaşam, görev, exception ve provider ABI (P13 / S-030)

**Karar:** tracing GC veya yeni public tip eklemek bu halkanın otomatik çözümü değildir. Mevcut owner/frame/slot/cleanup temeli üzerinden her kaynak ve çıkış yolunu kapat.

**İş parçaları:**

1. A01 snapshot geçicileri ve var olan managed değerlerin CLONE/RETAIN/DROP/bitcopy davranışını tek sahiplik sözleşmesine bağla. Tip başına compiler if/else yığını kurma; tür operasyonu sağlayıcı/contract üzerinden çözülüyorsa mevcut contract’ı kullan.
2. BYVAL kopya/borrow kararını çağrı imzasında sabitle; BYREF aliasını kopyaya dönüştürme.
3. RETURN escape, local/frame scope, normal exit, THROW/rethrow, FINALLY, task cancel, worker sınırı ve partial initialization cleanup kenarlarını ayrı kaynak/çıkış grafiğinde takip et.
4. CLASS owner/pin/generation, ctor/dtor ve DELETE zincirini genel S030’un sınıf ömrü kapılarıyla birleştir; OOP halkası O-02/O-04 ile takip edilir.
5. FFI callback, DLL close, buffer/string ownership ve thread-affinity için mevcut ABI descriptor’larını kullan; public ve internal handle anlamlarını karıştırma.
6. JS/WASM provider cleanup ve error transferini native ile aynı semantik kabul tablosuna bağla. Host kaynaklarını yalnız JS kod üretildi diye bırakılmış sayma.

**Başlangıç kaynakları:** src/semantic/mir_exc_pass.fbs, src/semantic/mir_lower_stmt.fbs, src/semantic/mir_lower_stmt_core_split.fbs, src/semantic/mir_model.fbs, src/semantic/mir_sync_pass.fbs; src/runtime/memory_exec.fbs ve src/runtime/string/runtime_string.fbs; src/codegen/x64/mir_x64_task_v2.fbs, src/codegen/x64/helpers/x64_codegen_task_v2.fbs; native/uxb_runtime/uxb_runtime_task_v2.cpp ve ilgili header; JS/WASM runtime bridge ve generated runtime dosyaları. Her alt işte gerçek çağrı zinciri canlı kaynakta yeniden izlenir.

**Önkoşullar/kapanış:** S-030 ana maddesi açık kalır; S-728/729/730/S-734/S-735 gibi dar alt kapanışlar ana işi kapatmaz. S-227 gerçek record escape/return desteklenene kadar mevcut ortak açık ret olarak korunur. Normal, erken return, fault, nested FINALLY, ikinci hata, cancel, borrowed, recursive, callback ve worker testleri; blok/payload/owner sayaçları ayrı raporlanır.

### A03 — Eski terminal ve veri kuyruğu (P13 sonrasındaki zorunlu kuyruk)

Bu sıra 10 Kasım planındaki gibi tutulur: **SLEEP → DATA/READ/RESTORE → PALETTE/PAL**. Eski yama paketi numaraları BSS paket numaralarıyla karıştırılmaz.

| Alt halka | Lexer/parser/semantic | MIR/runtime/backend | Kütüphane/host | Kabul |
|---|---|---|---|---|
| H1 SLEEP | Token/stmt veya builtin formu, arity ve süre sınırları; semantic effect | SLEEP/DELAY sync effect, interpreter, native OS wait ve JS/WASM host wait/unsupported tanısı | uxsystem/uxterminal host sınırı; busy-wait sleep sayılmaz | 0/negatif/birim/süre sınırı, cancellation, CPU ve gecikme; aynı hata kimliği |
| H2 DATA/READ/RESTORE label | DATA/READ/RESTORE grammeri; etiket/constant kayıtları; modül ve task kapsamı | Modül data table, typed READ, label cursor, exhaustion/range/type tanısı, restore entry | Gerekirse compiler artifact/manifestte data table sürümü | Sıralı okuma, etiketli başlangıç, tekrar restore, alt rutin/modül/task, yetersiz veri ve geçersiz dönüşüm |
| H3 PALETTE/PAL | I/O sözleşmesi ve range semantiği; PALETTE ile COLOR ayrımı | Host palette provider, PAL readback, önceki terminal state ile tutarlılık | libsx/uxterminal/uxterminal.bas ve runtime_ext/uxterminal/uxterminal.c; wasm/js host bridge | 0/255, out-of-range, reset, desteklenmeyen host, gerçek ekran etkisi ve readback |

**Kod konumu notu:** mevcut uxterminal facade’da ANSI, cursor, draw, key ve dimensions aileleri var; bu API tek başına 256-entry palette veya konsol COLOR semantiğini kanıtlamaz. DATA/READ/RESTORE belgede hedef olarak tarif edilmiştir; aktif kodda bütün dil motorlarında tamamlandı diye işaretlenmez. İmalat başlarken parser ve emitter dispatch tablosu canlı source üzerinden bulunur.

### A04 — Iterator ve bellek erişiminin genel zemini (P20; S-031/S-034/S-036/S-038/S-107)

**Mevcut temel:** src/semantic/iterator_lowering.fbs ayrı LIST, STRING, ARRAY, DICT ve SET lowering yordamları içeriyor. S-038 kaydında AST/canonical-MIR/native koleksiyon kapsamı tarihsel olarak kısmen doğrulanmış, legacy LIST/DICT/SET açık retleri korunmuş. S-031’de kanonik iterator ABI’si eksik; bu yüzden genel provider/CHAIN/ZIP tamamlandı denmez.

**Uygulama:**

- Önce iterator descriptor sözleşmesini belirle: source kind, element type, actual index/key/value binding roles, lower-bound/rank/stride, başlangıç uzunluğu, snapshot/live değeri, owner/borrow lease, mutation epoch, reopen/one-shot ve target capability.
- Her mevcut lowering’i descriptor’a bir defada taşımak yerine, sırayla mevcut sonuçlarını sabitleyip yeni adapter’ı kaynak ailesi başına devreye al. Desteklenmeyen provider semantic kapıda aynı canonical diagnostic verir.
- NEXT sonucu item/end/error olarak ayrılır. Provider hatası normal son gibi gösterilmez. CLOSE normal bitiş, erken exit, RETURN, THROW, cancel ve partial create-failure’da tam bir kez işletilir.
- ARRAY ve LIST snapshot/live semantiğini aynılaştırma; bunu değiştirmek ayrı, kullanıcı onaylı uyumluluk geçişi olur.
- İkinci EACH değişkeninin rolü kaynağa göre saklanır: ARRAY gerçek indis, LIST/SET/scalar list sıra, DICT karşılık gelen value, STRING kararındaki karakter sırası. Evrensel ordinal’a dönüştürülmez.
- CHAIN/ZIP/user iterator yalnız mevcut source-kind semantiği korunduktan sonra. ZIP kısa kaynağın sonunda bitme/STRICT uzunluk uyuşmazlığı gibi mevcut tasarım sözleşmeleri yeniden kararlaştırılmadan değiştirilmez.
- S-036 MemoryRef için ResolveMemoryRef tek semantic giriş olma hedefi, AST/MIR/native/JS/WASM gerçek address/stride kaynaklarıyla ayrı doğrulanır. Sabit 1MiB sanal alan, native adres ve array backing aynı depoymuş gibi birleştirilmez.

**Kod alanı:** src/semantic/iterator_lowering.fbs, src/semantic/mir_lower_stmt_core_split.fbs, src/semantic/semantic_pass_tail.fbs, src/semantic/memory_ref_lowering.fbs; src/runtime/exec/exec_stmt_flow.fbs; src/codegen/x64/code_generator.fbs ve MIR opcode surface; src/codegen/js/js_wasm_bridge_emit.fbs; src/codegen/wasm/imports/wasm_runtime_imports.fbs. S-034 verifier çağrı noktası her build/semantic gate’de gerçekten tüketiliyor mu diye ayrıca incelenir.

**Kabul:** boş/tek/çok öğe; alt indisli/dinamik array; her koleksiyon; STRING Unicode ve NUL; kaynak ifadesi tek kez; gövdede ekleme/silme/değer değiştirme; ikinci binding; yanlış provider; partial-open failure; close error; erken çıkış ve cancel. Ölçümde sonuç, tanı, close sayısı ve ek snapshot belleği ayrı tutulur.

### A05 — OOP hedef tasarımı ve canlı motor eşliği (O-01…O-05)

OOP tasarım yönü ayrı bir ürün ailesidir. OOP_HEDEF_TASARIM_VE_UYGULAMA_PLANI, 16 Ekim tam OOP denetimi, S-483/S-485 ve onaylı S-555 birlikte kullanılır. S-555 için Mete’nin 16 Ekim B kararı geçerlidir: gerçek çoklu durum kalıtımı; elmas halinde ortak taban tek depolama; sessiz üye birleştirme yok; çakışma tanısı ve açık çözüm cümleleri.

| Halka | Kod işi ve başlıca kaynak | Bağımlılık/ölçüt |
|---|---|---|
| O-01 Semantic guard | src/parser/parser/parser_stmt_decl_class_method.fbs, src/parser/parser/parser_stmt_dispatch_class_access.fbs, src/semantic/semantic_base_ctor.fbs ve live class semantic gates | S-483’teki geçersiz görünürlük/override/kapsam durumları her motorda aynı compile diagnostic; geçerli örnekler korunur. |
| O-02 Constructor chain | src/semantic/semantic_base_ctor.fbs, src/semantic/mir_lower_stmt_core_split.fbs, AST/MIR object creation/destruction yolları | Parametresiz zincir tarihsel kabulini koru; parametreli SUPER(...) ve ara sınıfta ctor bulunmaması ayrı test edilir; taban kurucu sırası tasarım belgesine uyar. S-485/S-487 kapatılır. |
| O-03 Çoklu kalıtım | S-555’in parser, inheritance graph, member resolution, field layout ve SUPER[Base] tasarım adımlarını uygula | M0 ambiguity/collision, M1 tek tabanlı geriye uyum, M2 iki taban, M3 diamond; OVERRIDE/PREFER/RENAME AS/EXCLUDE; UXB_AMBIGUOUS_MEMBER tanısı. |
| O-04 Nesne ömrü ve virtual dispatch | src/runtime/exec/exec_class_layout_helpers.fbs, src/semantic/mir_lower_stmt_core_split.fbs, src/codegen/x64/mir_x64_type_class_ffi_* ve JS/WASM object/runtime provider yolları | Base-typed DELETE’te gerçek türe göre yıkıcı; ctor partial failure’da ters cleanup; virtual/interface çağrı hedefi; S030 pin/generation ve ownership. |
| O-05 Parity ve kılavuz | tests/oop, oop_parity, oop_remaining ve OOP kılavuz bölümleri | Her aşama AST, canonical MIR, MIR-x64, legacy AST-x64, JS, WASM’da çalışır veya ortak ret verir; kod/test görmeden hedef kılavuzuna mevcut özellik yazılmaz. |

**Önemli:** 16 Ekim ölçümleri ve sonraki tarihli Claude kayıtları eski compiler adaylarına aittir. Bugünkü kaynak durumu yeniden ölçülmeden S-483/S-485/S-555 kapanmış varsayılmaz; aktif Claude çalışmasının claim/çıktıları değiştirilmez.

### A06 — Döngü sonucu, MATCH ve ortak kontrol akışı (P40)

**Tasarım girdisi:** birleşik belgenin §6 ve §8’i; 10 Kasım planı P40; BSS’nin kontrol akışı maddeleri.

**Kod akışı:** parser flow/dispatch ve AST sözleşmesi → semantic target/label ve result-type gate → mir_lower_stmt ve loop context → mir exception/cleanup pass → AST/MIR yürütme → x64/JS/WASM branch ve return emitters.

**İş:**

- Klasik FOR/WHILE/DO ailelerini ve mevcut BREAK/CONTINUE/EXIT/RETURN davranışını sabitle; yeni değer döngüsünü klasik döngüye yanlışlıkla indirme.
- BREAK/CONTINUE hedefi, etiket, ELSE normal bitişi, BREAKVALUE normal sonucu, RETURN, THROW ve cancel completion kind olarak ayrılır.
- Normal sonuç yolu veri akışı denetiminden geçer; yanlış/eksik tür gizli ANY veya sahte sıfıra dönüşmez. ELSE yalnız normal bitişte çalışır.
- FINALLY, owner cleanup ve iterator close kontrol aktarımına bağlanır. Erken çıkışta CLOSE/cleanup atlanmaz.
- OPTION/RESULT/MATCH’in yeni veri varyantları ve type inference ayrıntıları SEPARATE-SCOPE; MATCH/WHILE-LET gramer ve akış planı bu bağımlılığa açık olur.

**Kabul:** başlangıç koşulu false, doğal bitiş, BREAKVALUE, normal ELSE, eksik/uyuşmayan sonuç, nested routine/lambda sınırı, etiketli çıkış, owned STRING, THROW/cancel ve cleanup sırasında ikinci hata. Her hedef aynı sonucu ya da aynı canonical compile diagnostic’i vermeli.

### A07 — AST/MIR kimlikleri, metadata ve tanı kapısı (P50)

**Dosyalar:** src/parser/ast_node_kinds.fbs, src/parser/ast_contract_registry.fbs, src/semantic/mir_model.fbs, src/semantic/mir.fbs, MIR import/export JSON, src/codegen/x64/cg_context.fbs ve codegen contexts, JS/WASM surface contracts, diagnostic schema.

**İş:** AST node kind, MIR opcode, canonical type ve service/ABI identity ayrı domain olarak kalır; ortak sürümlü metadata ile bağlanır. String JSON adı ve eski artifact importer’ı adapter’dan geçer. Kaynak span, origin, owner/borrow, try/cancel target, finally depth, stmt sequence ve ABI metadata’sı kaybolmaz. Internal enum sıra numarası dış ABI olmaz. gX64LastEmitNode gibi global emitter state’i ancak dar değişiklik ve impact ölçümüyle context’e taşınır.

**Kabul:** eski artifact/import roundtrip, kararlı JSON adı, tanı konumu, source origin, cleanup/task metadata, eski açık ret kapıları ve AST/MIR/JS/WASM yüzey eşliği. Büyük tek seferlik refactor yapılmaz.

### A08 — Tek önişlemci/META sistemi (P60)

**Mevcut durum:** preprocess_engine.fbs aktif ve birçok %%/META işleyicisi içeriyor; dosya içinde farklı tarihli/helper nesilleri bulunması tek, sürümlü command/effect sisteminin tamamlandığını göstermiyor. META kataloğu uygulama kanıtı değildir.

**Uygulama sırası:**

1. Gerçek canonical directive setini, mevcut aliasları ve 124 başlıkla katalog farkını canlı parser üzerinden çıkar.
2. Her directive için phase, permissions/effects, argument schema, source range, output artifact ve diagnostic identity içeren tek registry kur. Katalogdaki 37 öneriyi yalnız karar/onay ve gerçek consumer bulunduğunda ekle.
3. PreprocessResult ile runtime metadata ayrımını koru; MetaRegistry/MetaSession state’ini compilation unit’e bağla. Kaynak dosya içeriğini runtime’da tekrar yorumlama.
4. Phase order ve read/write permissions doğrula. Bilinmeyen directive, yanlış faz ve yetkisiz yan etki açık hata verir.
5. Kaynak/artifact üretimini hash, provenance ve dependency graph’ıyla kaydet; tekrar üretilebilir build.
6. AST/MIR query snapshot/revision ve transaction işlerini gerçek okuyucu/yazıcı consumer olmadan tamamlandı sayma. Patch hedefi/source revision değiştiğinde invalidation ve rollback tanımla.
7. Mevcut PP A/B kaldırma ve canonical MIR paylaşılmış kısmı yeniden iş olarak açılmaz.

**Dosya alanı:** src/preprocessor/preprocess_engine.fbs ve preprocessor alt modülleri; lexer/preprocessor entegrasyonu; src/common diagnostic/manifest; CLI build ve ilgili tests/preprocessor_unified. Gerçek bölme noktaları P60 imalatından önce symbol/include zinciriyle doğrulanır.

### A09 — JavaScript, WebAssembly ve browser yürütme (W-01)

**Tasarım girdileri:** BROWSER_TARGET_MASTER_PLAN.md, 18.09 JS/WASM tam yüzey matrisi, WASM linear-memory text design, birleşik belge §12. Tasarımdaki mevcut JS, WASM ve browser hedef adları, aktif parser/CLI seçimiyle birebir eşlenir; eski MVP kapsamı bugünkü tamamlanma ölçüsü yapılmaz.

**JS kod alanı:** src/codegen/js/uxb_js_surface_contract.fbs, src/codegen/js/js_emitter.fbs, src/codegen/js/js_mir_runtime_emit.fbs, src/codegen/js/runtime/js_runtime_services.fbs, src/codegen/js/runtime/js_runtime_host_bridge.fbs, src/codegen/js/runtime/js_runtime_embedded_generated.fbs ve src/codegen/js/browser/js_browser_runtime_bindings.fbs.

**WASM kod alanı:** src/codegen/wasm/uxb_wasm_surface_contract.fbs, src/codegen/wasm/wasm_emitter.fbs, src/codegen/wasm/wasm_codegen_registry.fbs, src/codegen/wasm/wasm_mir_opcode_coverage_adim26.fbs, src/codegen/wasm/wasm_type_emit.fbs, src/codegen/wasm/wasm_typed_instructions.fbs, src/codegen/wasm/imports/wasm_runtime_imports.fbs, src/codegen/wasm/imports/wasm_host_import_registry.fbs, src/codegen/wasm/wasm_host_imports.fbs, src/codegen/wasm/wasm_manifest_emit.fbs, src/codegen/wasm/runtime/wasm_runtime_bridge.fbs, src/codegen/wasm/runtime/wasm_string_runtime_generated.fbs, src/codegen/wasm/runtime/wasm_browser_loader.fbs.

**Uygulama işleri:**

- Her parser surface kaydı için semantic/MIR lowering, emitter case, runtime/helper, host import ve generated artifact bağını kur.
- WASM host import ve browser-loader failure’larını ortak tanı kimliği/kaynağıyla raporla; build başarıyla bitse bile gerçek WAT validation ve browser/wasm runtime çalışması olmadan positive kabul yok.
- JS, WAT/WASM ve native ABI’lerini tek kaynak semantiğine bağla; her hedefe özel farklı string, number, exception veya task davranışı gizli kabul edilmez.
- WASM linear-memory string belgesi tip/layout tasarımı olduğundan bu plan string descriptor’ını yeniden seçmez. Bu halkada yalnız mevcut ABI’nin allocator, load/store, slicing, output ve cleanup tüketicilerine nerede bağlanacağı çizilir.
- Hedef capability kayıtları kodda bulunan opcode’lardan ve gerçek çalıştırma paketlerinden üretilir; statik surface matrix kapanış kanıtı değildir.

**Kabul:** aynı valid program native/JS/WASM’da çalışır; aynı invalid program aynı hata ailesi ve kaynak konumuyla reddedilir. WASM dosyası doğrulanır, browser loader host importları gerçek çağrıyla sınanır; yalnız WAT metninin üretilmesi yeterli olmaz.

### A10 — Kütüphane facade/provider/host sözleşmesi (F-01)

uXBasic çekirdeği bir kütüphanenin matematiksel veya alan-özel davranışını isim adına göre if/else ile bilmez. Compiler’ın bildiği ortak katman; modül kaydı, public imza, argüman/return ABI, owner/copy/drop, capability, tanı ve provider çözümlemesidir.

**Kod akışı:** include/modules/*.uxmh → libsx/<module>/*.bas facade → compiler import/manifest/link contract → runtime_ext/<module> provider → native/JS/WASM host adapter → runtime cleanup ve diagnostic.

**Uygulama:**

1. UXB_S404 manifest, S410 libtype gate/diagnostics, S440 call diagnostics, S444 JS exception boundary, S445 DLL argument diagnostics ve S499/S500 provider/diagnostic kontratlarını aynı güncel registry’ye bağla; var olan ayrı kayıtları kaynağı kanıtlamadan ikinci registry’ye kopyalama.
2. Her export için ABI id/version, target capability, calling convention, arg/return types, ownership, error result, thread-affinity, required dependency ve provider source belirle.
3. Native başarılı link, JS bridge ve WASM import tek matris hücresi değildir; her biri gerçek provider çağrısıyla doğrulanır. Provider olmayan hedefte aynı canonical missing-provider tanısı verilir.
4. Var olan kütüphaneler için önce şu paketleri bağla: uxcollections iterator provider; uxterminal host I/O; uxsystem/uxfs süre ve host resource; uxregex CALL(DLL)/buffer/handle yaşamı; uxjsruntime/uxwasmrt target boundary. Bunlar mevcut module listesine göre aday sırasıdır; manifest ve source doğrulanmadan tamamlanmış sayılmaz.
5. uxmatrix/uxtensor/uxdataframe/uxdataset/uxgraph/uxnn ve benzeri veri-kütüphanesi yol haritaları bu core planına yeni veri tipi tasarımı olarak alınmaz. Bir facade/provider bugı bulunursa yalnız genel ABI/lifecycle bağlantısı burada izlenir, tip/layout işi kendi planında kalır.

**Kabul:** doğru/yanlış imza, eksik DLL/provider, kapalı handle, null/length, callback, task/thread-affinity, error conversion ve owner release bütün hedeflerde sınanır; kılavuz örneği yüklenebilir gerçek modülle derlenir.

### A11 — P70 ileri dil aileleri; önkoşullu kayıt

Bu ailelerde tasarım metni vardır; kodlama yalnız aşağıdaki bağımlılıklar geçildikten sonra başlar. Type/data-type içeren parçalar ayrı planla eşgüdümlenir.

| Aile | Önkoşul | Kod katmanları | Giriş kabulü |
|---|---|---|---|
| Lambda/capture/closure | P13 cleanup ve P50 metadata | parser expression, AST capture info, semantic escape/lifetime, MIR closure object, AST/MIR/x64/JS/WASM runtime | by-value/by-reference capture, dönüş/escape, recursion, error/cancel cleanup |
| STREAM/MAP/FILTER/TAKE/SKIP/REDUCE | P20 iterator ve uxcollections provider | expression grammar, lowering, library facade, iterator lifecycle | lazy/eager, source evaluation once, early stop, owner/close |
| TASKGROUP/FOR AWAIT/SUPERVISOR | S030 task/provider ABI | parser, task scope, join/cancel, native/JS/WASM provider, exception propagation | join, fail-fast/collect, cancel, worker host, cleanup |
| PIPE ve anonim blok | TASK/provider lifetime, P40 completion | parser, AST scope, semantic result, MIR closure/dispatch, runtime | output/return, backpressure, ownership and error |
| REQUIRES/ENSURES/INVARIANT/OLD | diagnostics and expression snapshot | parser contract nodes, semantic validation, MIR/runtime enforcement per chosen profile | entry/exit failures, source range, no hidden cleanup skip |
| TABLE query | iterator and dataframe provider; data schema tracked separately | parser/query AST, semantic columns, lowering/planner, library/provider | filter/select/join/group/order results and target capability |
| OBSERVABLE/SUBSCRIBE | S030 owner/reentrancy | API facade, subscription handle, task/reentrancy runtime | unsubscribe, nested callback, cancel, lifetime |
| EFFECTS/capability | P50 versioned metadata, P60 phase/effect registry | semantic effect graph, library manifest, target capability gates | forbidden effect rejected at compile boundary with common code |
| Generic routine/type constraints | Type system plan | parser/type binding/monomorphization/MIR cache | SEPARATE-SCOPE for generic type semantics; generic runtime metadata can be a dependency only |
| OPTION/RESULT/ERROR/NONE variants | Type/data-type plan and S030 value lifecycle | no new layout is planned here | SEPARATE-SCOPE; this plan only requires common diagnostics/control-flow integration |

### A12 — Lexer/parser yüzeyi, CLI ve kılavuz kapanışı

**Kod/metadata:** src/parser/ast_node_kinds.fbs, src/parser/ast_contract_registry.fbs, src/parser/parser/parser_surface_coverage_gate.fbs, src/codegen/x64/mir_x64_keyword_surface.fbs, src/codegen/js/uxb_js_surface_contract.fbs, src/codegen/wasm/uxb_wasm_surface_contract.fbs; CLI help and diagnostic schema.

**Dokümantasyon:** mevcut uXBasic kullanıcı kılavuzu bölümleri, programcı/derleyici kılavuzu, language surface registry, CLI help ve module reference. Her accepted/experimental/rejected surface için tek trace row bulunur:

**ad | yazım | lexer | parser/AST | semantic | MIR | AST | MIR-x64 | AST-x64 | JS | WASM/WAT | host/provider | tanı kodu | örnek/test | kullanıcı kılavuzu | programcı kılavuzu**

Kod testle kabul edilmeden “mevcut” bölümüne taşınmaz. Hedef syntax “tasarım/plan” etiketiyle ayrılır. Eski kılavuz örnekleri derlenerek destek durumuna göre düzeltilir; yanlış örneği gizlemek için beklenti düşürülmez. Ürün kapanışı için lexer ve parser’ın tüm kamu token/surface’leri, operatör öncelikleri, bağlamlı anahtar sözcükleri, arity/gramer, diagnostics ve hedef sınırlamaları kullanıcı ve programcı kılavuzlarında yer alır.

## 6. Uygulama sırası ve bağımlılık haritası

Ana sıra 10 Kasım planından korunur:

| Sıra | Halka | Başlamadan önce | Çıktı / kapı |
|---:|---|---|---|
| 0 | A00/P00 baseline | Güncel çalışma ağacı, karar ve claim sınırı | Kaynak/compiler/runtime kimliği ve issue bağı. |
| 1 | A01/P11 sonra P12 | Güncel fixture ve doğru runtime eşleşmesi | AST typed scalar EACH, sonra legacy AST-x64 typed snapshot. |
| 2 | A02/P13/S030 | A01 owner geçicileri aynı cleanup graph’ına bağlı | Genel S030 kapılarının ayrı ayrı kanıtı; ana S030 açık kalabilir. |
| 3 | A03 eski kuyruk | Hedef ve host/diagnostic sözleşmesi | SLEEP → DATA/READ/RESTORE → PALETTE/PAL. |
| 4 | A04/P20 | İlgili S030 create/close/owner kapıları | S031/S034/S036 ve genel iterator/MemoryRef aşamaları. |
| 5 | A05 OOP ve A06/P40 | S030 owner/cleanup; açık OOP kararları güncel defterde çözülmüş | Constructor/dtor, multiple inheritance, control-flow/cleanup. |
| 6 | A07/P50 sonra A08/P60 | Dar semantik halkalar kanıtlı | Versioned metadata ve tek META effects/phase consumer. |
| 7 | A09 JS/WASM parity ve A10 library provider | Her dilimle paralel; paket düzeyinde son kabul | Gerçek target/provider çalışması ve common diagnostics. |
| 8 | A11/P70 | Önkoşul aileleri kapalı veya açıkça onaylı | Yeni feature family’leri küçük, bağımsız dikey dilimler halinde. |
| 9 | A12 docs/product gate | Feature kabul kanıtları | Tüm yüzeyler kılavuzlarda ve CLI’de doğru durum etiketiyle. |

A05 OOP tasarım eşlemesi A02 ile eşzamanlı yapılabilir; ctor/dtor ve DELETE değişiklikleri S030’un sahiplik/cleanup kabulinden bağımsız kapatılamaz. A09/A10 hedef ve kütüphane ölçümleri her halkada yürür; son faza bırakılmaz. P30 conversion ve yeni type workstream’leri bu sıralamanın dışında kalır.

## 7. Bilinen semantik çatışma ve koruma kapıları

| Konu | Bağlayıcı mevcut bilgi | Planın koruması |
|---|---|---|
| FOR EACH x IN a,b,c | Named arrays/collections için çok kaynak biçimi kabul edilmez; virgüllü scalar expression list ayrı sözleşmedir. | CHAIN/ZIP kütüphane/provider iterator API’si olarak daha sonra tasarlanır; parser’ın eski ret kapısı noop başarıya çevrilmez. |
| EACH ikinci değişken | ARRAY gerçek index, DICT value, LIST/SET/scalar sıra; kaynak tipine göre rol değişir. | Descriptor role metadata taşır; evrensel ordinal dönüşümü yasak. |
| DO EACH uzunluğu | Başlangıç öğe sayısı sabit; değerler kaynak türüne göre canlı okunabilir. | Her NEXT’te uzunluk tekrar hesaplanmaz; yeni stream davranışı ayrı API olur. |
| ARRAY/LIST snapshot | ARRAY ve LIST mevcut FOR snapshot davranışı farklıdır. | O(n) snapshot maliyeti/çıktı değişikliği onaysız yayılmaz. |
| ANDALSO/ORELSE | Çalışma anında seçilmeyen dal eval edilmez; kaynak yine parse ve type-check edilir. | Semantic hata kısa devre bahanesiyle atlanmaz. |
| Runtime ERROR / TYPE_ERROR | Kullanıcı hata değeri ile compiler internal invalid-type sentinel farklı kimliktir. | Error-object/data-type tasarımı ayrı iş olsa da diagnostic/runtime ayrımı korunur. |
| --max-steps 0 / MAX_ITER 0 | Instruction budget ile loop iteration guard ayrı ölçüdür; sıfır anlamları eşitlenmez. | CLI ve source guard ayrı ayar/diagnostic ve test matrisi taşır. |
| COLOR/PALETTE/RGBA | Konsol attribute, palette index ve packed graphics color aynı representation değildir. | uxterminal ANSI maskesi palette provider diye sunulmaz. |
| AST/MIR/META identity | AST node, MIR opcode, type ve service identity ayrı domain’lerdir. | JSON adı/version adapter korunur; tek enum zorlaması yok. |
| OOP çoklu kalıtım | Mete’nin 16 Ekim B kararı ve S555 tasarımı bağlayıcıdır. | Eski tek-base parser/lookup davranışıyla sessiz uyuşmazlık yok; çakışma, linearization, storage/ctor sıra açık test edilir. |
| JS/WASM yüzey matrisi | Tasarım tablosu statik iddia; gerçek host/runtime çalışması değildir. | Her destek hücresi gerçek üretim çıktısı ve çalıştırmayla kapanır. |
| Veri tipi/tip dönüşümü | Bu plan dışı; bazı işlerle ömür/provider bağı vardır. | İlgili issue ve tasarım linki dependency olarak kalır; burada yeni semantics/ABI seçilmez. |

## 8. Bu çalışmada doğrulanan başlangıç noktası

- Aktif compiler uxb/ altında; workspace’de var olan çok sayıda değişiklik korunuyor. Bu plan kaynak/test dosyalarına müdahale etmedi.
- Canlı scalar EACH kodunda AST scalar değer listesi Integer’a indiriliyor; 10 Kasım denetimi F64 ve STRING literal için yanlış sonuç kaydetmiş. Bu ilk uygulama dilimidir.
- Iterator lowering canlı kaynakta collection türüne göre ayrı yordamlarla mevcut. S-031 canonical iterator ABI’si ve genel provider işi açık; S-038/S-107 partial durumları özgün issue kayıtlarında izlenir.
- S-030’un birçok dar alt kapısı tarihsel olarak kapanmış; genel owner/escape/CLASS/FFI/JS/WASM işi açık. Her tarihli compiler/runtimeden gelen ölçümler bugünkü kaynak için yeniden koşu değildir.
- OOP için özel parser, semantic base-ctor, layout helper ve x64 type/class/FFI modülleri bulunuyor. Bunlar çoklu kalıtımın veya tüm hedeflerde OOP parity’nin tamamlandığını kanıtlamaz.
- META aktif preprocess_engine’da çok sayıda gerçek handler içeriyor; tek registry/effect/session/query/transaction hedefleri ayrı uygulama halkaları olarak kalıyor.
- JS ve WASM gerçek source/emitter/runtime/host import dosyalarına sahip. Bu, bütün 18.09 yüzey matrisi veya BROWSER_TARGET planının tamamlandığı anlamına gelmez.
- libsx ve runtime_ext çok sayıda kütüphane modülünü içeriyor. Facade bulunması provider ABI’si, error/owner parity ve gerçek hedef çalışması kanıtı değildir.
- GitNexus uxb indeksi 2026-11-06 tarihli, processes=0 ve embeddings=0; bu nedenle arama sonucu sadece yön bilgisi olarak kullanıldı. Tekdosyaklsoru 2026-11-06 üretimi; ilişki/modül haritası canlı kaynakla yeniden doğrulanır.
- OpenViking CLI 0.2.1 mevcut, fakat local service localhost:1933 üzerinde çalışmıyor; bu yüzden OpenViking üzerinden retrieval yapılamadı. Bu iş için RAG/eğitim başlatılmadı.
- Obsidian Mete-Beyin uXBasic proje sayfası şu an boş INDEX. Ayrı uXBasic ikinci-beyin snapshot’ı 2026-11-01 tarihli statik kaynaktır; kendi indeksindeki kod commit’i de 6b7436e. Oradaki tarih/tema bağlantıları kullanıldı, current code/decision kanıtı sayılmadı.
- Root AGENTS.md okundu; repo kökünde agents.md/CLAUDE.md bulunmuyor. Vendored third-party Claude talimatı proje kuralı olarak kullanılmadı.

## 9. Bir halka nasıl kapatılacak

Her implementasyon görevi şu kayıt şablonuyla aynı iş maddesine bağlanır:

1. **Kaynak tasarım:** belge adı/bölüm ve karar tarihi.
2. **Issue:** özgün SORUN_TAKIP ID; yeni ID ancak yeni kök için.
3. **Başlangıç kanıtı:** source paths/symbols, compiler/runtime kimliği, çalışma ağacı ve test kimliği.
4. **Değiştirilen katmanlar:** lexer, parser/AST, semantic, MIR, interpreter, x64, JS, WASM/WAT, runtime/provider, libsx facade, kılavuz.
5. **Kabul matrisi:** olumlu/olumsuz/host sınırı, bütün hedefler, aynı tanı kodu/kaynak konumu.
6. **Ömür/yan etki:** owner/copy/drop, BYVAL/BYREF, normal/error/cancel, callback/host resource.
7. **Gerçek sonuç:** command, exit, stdout/stderr, JSON diagnostic, binary/runtime hash, ölçüm.
8. **Kapanış:** yalnız özgün sorun maddesinde ve yalnız kapsam ölçütleri geçince CLOSED-WITH-EVIDENCE; kalan target/decision açıkça listelenir.
9. **Kılavuz:** current-vs-target etiketi, lexer/parser formu, bütün target notları, çalışan örnek ve örneğin hangi testle doğrulandığı.

Sorun kapanmadan yeni büyük özellik halkası açılacaksa bağımlılık kaydı açıkça yazılır; genel S030, OOP, iterator veya target parity’nin tamamlandığı izlenimi verilmez.

## 10. Sonraki uygulama başlangıcı

Tasarım dokümanlarını mevcut koda uygulamaya geçişte başlangıç işi 10 Kasım planındaki A00/P00 kaynak+runtime tabanını tazelemek; ardından A01’de P11 AST typed scalar EACH, sonra P12 legacy AST-x64 typed snapshot düzeltmesidir. Bunu genel S030/A02 izler. Aynı anda yeni type conversion, type layout veya RAG/eğitim işi açılmaz. Test/build onayı yalnız planın yazılmasına dayanarak varsayılmaz.

### 17 Kasım 2026 güncellemesi — A02/P13-a sonrası sıradaki iş
P13-a `stmtSeq=0` native MIR hata-kenarı erken STRING temizliği attempt2 ile dar kapsamda geçti: CATCH owner/payload farkı 0/0; canlı STRING/NUL, FINALLY RETURN snapshot'ı ve frame sonu temizliği doğru. Attempt1'de görülen 8192 bayt payload farkı sıfırlandı. Kanıt/kimlik ve sınırlar [P13-a targeted sonuç raporunda](UXB_EACH_20261116_KANIT/P13A_TARGETED_SONUC_20261117.md).
Bu kapanış production CLI/full regresyonu, imported/arbitrary MIR veya genel P13/S-030 kabulü değildir. Sıradaki iş A02/P13 içindeki kalan gerçek yaşam yollarını kaynakla eşleştirmektir: A3'te kaçan/değer olarak dönen aggregate ve imported MIR sınırı; B/C'de CLASS owner/pin/destructor/DELETE ve kısmi kurulum; D'de FFI callback/resource ömrü; E'de JS/WASM gerçek worker hata/iptal aktarımı. İlk kod halkası, mevcut S-227 fail-closed kayıt dönüşü ve mevcut TYPE copy/drop/RET ABI'nin kaynak denetiminden sonra seçilecek; yeni kayıt-return semantiği ancak bu denetim gösterirse kodlanacak. S-227'nin sessiz yanlış sonucu açık semantic ret ile önlenmiştir; bu mevcut davranış feature desteği değildir.



### P13-a kapanış ve sonraki bağımlılık — 17 Kasım 2026
P13-a native MIR stmtSeq=0 hata-kenarı erken cleanup alt kapısı hedefli kabulden geçti (P13A_TARGETED_SONUC_20261117.md ve ATTEMPT2_BITIS kanıtları). İlk ölçümde görülen8192byte payload hold sıfırlandı; live NUL/FINALLY RETURN ve frame cleanup korundu. Bu, genel P13/S-030'u kapatmaz. Test edilmiş CFG normal MIRBuild ile finalize edilmiştir; imported/arbitrary MIR ve eksik successor metadata için garanti iddia edilmez.
Sıradaki uygulama, A02/P13 içindeki kalan S-030 kapılarıdır (kaçan değer/imported MIR, CLASS/ctor-dtor/DELETE, FFI/callback/resource ve JS/WASM/worker owner/error transferi; S-227 kayıt dönüşü açık ret). A03 SLEEP→DATA/READ/RESTORE→PALETTE/PAL kuyruğu genel P13/S-030 önkoşulları tamamlanmadan başlatılmaz. Her alt kapı aynı S-030 maddesinde ölçülür; yeni syntax/ABI kararı gerekiyorsa uygulanmadan önce ayrı onaylanır.

### S-227 kaynak gerçekliği ve uygulama önkoşulu — 17 Kasım 2026
S-227 için yalnız semantic ret kapısını kaldırmak yasaktır. `src/semantic/semantic_step3_gate.fbs` kullanıcı `TYPE` sonucu için derleme motorlarına ulaşmadan açık `UXB_RECORD_RETURN_UNSUPPORTED` verir; bu, mevcut sessiz sıfır davranışına karşı fail-closed korumadır. `src/semantic/mir_lower_expr.fbs` içindeki `MIRPrepareManagedReturnValue` yalnız `UXBLibraryTypeNeedsManagedCopy` ve manifestteki transfer sağlayıcısı üzerinden kayıtlı kütüphane tiplerini kopyalar; kullanıcı `TYPE` için genel alan ömrü/transfer işlemi sağlamaz. AST `ExecValue` skaler, STRING ve dış handle taşır; inline kullanıcı kaydı için owning result carrier değildir. MIR `RET`/`__result__` ve mevcut x64 sonuç yolu da genel inline TYPE taşıma sözleşmesi kurmuyor. Dolayısıyla guard'ı kaldırmak, belgelenmiş hatayı yeniden sessiz bozuk sonuca çevirir.

İlk gerçek S-227 kod halkası şu bağımlılık sırasını izlemelidir: (1) mevcut TYPE layout'undan kaynak ve hedef alanları eşleyen tek sahipli transfer planı; STRING/nested TYPE/array/UNION alanlarında copy/drop ve başarısız kısmi kopya rollback'i; (2) kaynak fonksiyondaki yerel değerin frame cleanup'ından önce sonuca devri veya kopyalanması; (3) caller sonucu alanını çağrıdan önce kurma ve hata halinde temizleme; (4) AST, canonical MIR yorumlayıcı, native x64, JS ve WASM sonuç taşıyıcılarının aynı gözlenebilir değeri/diagnostic'i uygulaması; (5) eski AST-x64 desteklemiyorsa sessiz sonuç yerine aynı açık ret; (6) altı motorlu olumlu ve fail-closed test, alias/tekrar dönüş/THROW/FINALLY/cancel/recursive testleri ve kılavuz. **18 Kasım kararı:** internal uXBasic çağrılarında caller-allocated hidden result slot kullanılacak; dış C/FFI ABI'si değişmeyecek. Bu önkoşullar tamamlanana kadar S-227'nin semantic reddi korunur.

18 Kasım'da onaylanan gizli sonuç yuvasının ilk kaynak adımı olarak `semantic_to_canonical_mir_bridge.fbs` içindeki function kaydı semantic MIR'den gelen gerçek `fn.returnType` değerini taşır; canonical JSON üreticisi `functions` altında `name`, `return_type`, block/parameter/local sayılarını da yazmalıdır. Önceden yalnız `function_count` serileştiriliyordu. `tests/cli_mir_semantic/run_tests.py`, `function_parameter.uxb` içindeki `Echo AS I32` dönüş türünün canonical JSON'da kaybolmadığını tüm CLI rotalarında kontrol eder. Bu adım MIR imza metadata'sıdır; hidden-slot CALL/RET lowering'i, sahipli TYPE transferi veya record-return desteği değildir. Semantic ret korunur. Kaynak ve test değişiklikleri tek doğrulama sahibinin sonraki ayrı compiler adayında ölçülecek; P13-c sabit adayı bunları içermez. P13-a dar kabulü kapalı, genel S-030/P13 ve S-227 açıktır.

### 18 Kasım 2026 — P13-b DELETE ve P13-a sıfır stmtSeq yeni üretim düzeltmeleri
P13-b immutable baseline `889360ed...` ölçümünde AST doğru çıktı; MIR/MIR-x64/WASM DELETE sonrasındaki satırı yanlış çalıştırdı; JS yakalama yerine sonlandırılmayan `THROW` ile çıktı; eski AST-x64 S-160-L açık ret verdi. Üretim yaması DELETE_OBJECT'i MIR exception split noktasına alır ve lowering'in hemen ardından ürettiği hedefi sıfırlama işlemini pending-exception kontrolünden önce uygular. Böylece normal ve hata yolunda silinen değişken NOTHING olur; alias nesnenin dead işaretini görür. AST/MIR doğrudan destructor hatasında dead/target finalizasyonu yapar. JS runtime canonical kaynağı `runtime/js/common/ux_runtime_core.js` ile generated FBS senkronlandı; destroy bayrakları `finally` ile sonlandırılır. Sınıf zinciri değiştirilmedi.

Ayrı P13-a cross-block fixture, sıfır stmtSeq MIR'de CATCH'e sıçramadan önceki blokta tanımlanmış STRING argüman tempinin 4096 baytının bırakılmadığını kanıtladı; normal stmtSeq pozitif varyantı 0 fark verdi. Native hata-edge emitter, artık temp tanımını hata hedefi bloğuna gelen bütün yollar için güvenli biçimde garanti eden (unique definition + CFG dominance) durumda sahibi sayıp mevcut catch-CFG liveness kontrolü tempin kullanılmadığını gösterirse bırakır; bypass/çoklu definition/bozuk CFG belirsizliğinde korumacı olarak bırakır. Bu kod henüz derlenip ölçülmedi. Tek doğrulama sahibi yeni source snapshot ile tek CLI adayında P13-b target/alias/THROW, P13-a cross-block, eski attempt2 cancellation/RETURN/GOTO kapılarını, ayrıca branch-before-kill direct-helper kontrolünü ölçmeden bu alt kapılar kapanmaz. S-030/P13 açık kalır.

### Sonraki ölçülmüş kapı: P13-c FFI yaşam süresi (18 Kasım 2026)
Değiştirilmemiş compiler/runtime/DLL kimlikleriyle alınan baseline'da quiescent senaryo geçti; gerçek in-flight foreign call sırasında owner token bırakılıp bloklanmış çağrı devam edince `ReadProcessMemory` invalid `-4` verdi; shutdown'da DLL detach foreign call dönmeden gerçekleşti. Ham kanıt `build/tests/p13c_889360_baseline_20261118_a/results.json` SHA256 `72962ef2df7d037545d0a9d2694f1f7bdca9e914d84dbeb9d9ecef6cef05101e`; runtime DLL SHA256 `50af7fa7344c1932818a9fd7199bd3e80a070e5225763806af134bbf7b843147`. Bu bulgu S-030 D/FFI kapısını açık tutar. Per-token/module lease ve deferred shutdown önerisi read-only inceleniyor; P13-a/b kaynak adayı doğrulanmadan FFI production files değiştirilmeyecek.

### P13-a unit'te bulunan branch-before-kill riski — 18 Kasım
Gerçek `MIRFinalizeCfgForFunction` kullanan sentetik graph, koşullu dallanma hedefi `__T77` değerini daha sonra yeniden tanımlayan aynı block'ta iken, diğer branch yolunda eski değerin okunabildiğini gösterdi. Önceki helper 0 / oracle 1 verdi. Bu yalnız helper graph kanıtıdır; source generated reachable liveness/UAF kabulü değildir. Helper, branch hedefini JZ/JNZ anında kuyruğa ekleyip fallthrough kill'i ayrı uygular; JMP/RET yönlendirmesiyle ve unknown-target konservatizmiyle güncellendi. Yeni exact-source unit + P13-a/P13-b tek CLI ölçümü bekleniyor. S-030 açık.

### S-227 — metadata ve fail-closed taban kapıları PASS (18 Kasım 2026)
Aday `codex_s227meta_20261118/uxb.exe` SHA `09bf7292a8841fbf00bb8f30ae642a6aa4c8f90459818334c667c75899201b82` ve kaynak snapshot SHA `cc76bc509336ca23b0a3d94b0262c04976fe1e0dc2946a2db197a21797763d82` ile iki dar paket tamamlandı. Canonical function signature JSON CLI route paketi 12/12 PASS (`build/s227_meta_json_09bf_v2_20261118/summary.json`, SHA `277f718ee11ee3dd2265b832cd7532e8924ea7e6f969501a4c90298c5a9c725f`); düzeltilmiş test runner SHA `3954274cbe67049802a8e859763d43d6c16a1c8d180bf8534adb5d6bd3c4bb67`, fixture SHA `e093a838d18ee3f9b97612cfec843d286264b32430b05442da1f0e0d9c6cd094`. Dört CLI rotası ECHO/I32 canonical metadata'sını doğrular. İlk 8/12 casing test oracle hatasıydı ve korunmuş eski rapor olarak superseded.

Record guard paketi 12/12 PASS (`build/s227_record_guard_09bf_20261118/summary.json`, SHA `c6fb2769111d8bebfd2077c18f4baa623a35378ef594f14969d86887408e8ce5`; identity compiler `09bf...`, case SHA `aa1fe43fa545dfcbaa1360bb05b5d17156456f3315c005ec3cf98bf7087f1521`, runtime SHA `de02ee5c0ab0a0b980e01dd947e5775a1b5f97b61e57b79fec6e2480055a0e20`). `FUNCTION ... AS TYPE` altı motorun tümünde `SEM_E_BAD_RETURN_TYPE` ile fail-closed kaldı; altı motor skaler sonuç oracle'larını geçti. Bunlar S-227 metadata preservation + mevcut ret/scalar parity alt kapılarını kapatır; TYPE result çalıştırması değildir.

S-227'nin sonraki uygulama halkaları açık: caller-allocated hidden slot için ortak MIR CALL/RET transport, owner-aware recursive TYPE/STRING copy/drop ve partial rollback, callee/caller lifetime, AST/MIR/native/JS/WASM gerçek sonuç parity ve error/cancel/recursive coverage. Bu nedenle S-227 ana issue ve genel S-030 açık; test owner tek adayın final hash/input proof'ını derliyor.

### S-227 metadata + fail-closed guard alt kapıları — FINAL PROOF PASS (18 Kasım 2026)
Final proof `doc/tasarim/UXB_P13_20261118_KANIT/S227_METADATA_BITIS_DOGRULAMA.json` SHA256 `dab1719471457906a7eca9c197c7fb4b3cb7d6dd92dbcfa99861b11796167893`. Compiler SHA `09bf7292a8841fbf00bb8f30ae642a6aa4c8f90459818334c667c75899201b82`; exact source count1223, source drift0, private dependency drift0. Corrected runner SHA256 `3954274cbe67049802a8e859763d43d6c16a1c8d180bf8534adb5d6bd3c4bb67`; test oracle revision proof and both metadata/record-guard summaries bound. Canonical metadata 12/12, record guard 12/12, four CLI routes agree ECHO:I32. Record guard is six semantic `UXB_RECORD_RETURN_UNSUPPORTED` rejections plus six actual scalar executions (5/NUL0/42); it does not execute a TYPE return. Original 8/12 casing-oracle run retained; corrected 12/12 rerun retained. **Only S-227 metadata preservation and fail-closed/scalar-baseline subgates are closed. Full S-227 remains open** for hidden-slot MIR CALL/RET, owner-aware aggregate copy/drop/rollback, frame escape and AST/MIR/native/JS/WASM real record return/error parity. General S-030 remains open; proof explicitly says so.

### 18 Kasım 2026 — S-227 gizli sonuç yuvası uygulama halkaları
Canlı kaynak denetimi için ayrıntılı sözleşme: `doc/tasarim/UXB_S227_GIZLI_SONUC_YUVASI_CANLI_UYGULAMA_SOZLESMESI_20261118.md`. ABI kararının önkoşulu olan ortak AST/MIR record taşıyıcısı, owner-aware transfer/rollback ve hedef backend slot sözleşmeleri kaynak alanlarıyla eşlendi. Kodda `UXB_RECORD_RETURN_UNSUPPORTED` korundu. Bu kayıtta üretim uygulaması veya doğrulama iddiası yoktur. Uygulama sırası: S227-A mevcut `CALL.result/resultType` ile function `returnType` bağını gerçek record-result MIR round-trip'te doğrulama; yalnız kayıp alan varsa JSON/import köprüsünü düzeltme; S227-B layout lifecycle transfer planı; S227-C interpreter/AST value slot; S227-D x64/JS/WASM lowering; S227-E yalnız eşlenik bütün-motor kanıtından sonra dar semantic gate açılışı. Her halka ayrı kaynak snapshot ve tek verifier ölçümüne bağlanır.

S227-A kaynağında exact bildirilen tür `declaredResultType` / JSON `declared_type` olarak saklanıyor; eski execution `resultType` değişmedi. Verifier proof `9dcd7a19...` ile scalar CLI12/12, fail-closed/scalar guard12/12 ve same-TU export probe8/8 geçti. Ölçüm: bare `Point→POINT`, prefixed `TYPE_Point→TYPE_OBJECT`, parsed `TPOINT→TPOINT`; dolayısıyla tüm named type'ların OBJECT'e indiği iddiası yanlıştır. Bu yalnız metadata export'tur; product JSON importer, record-result import round-trip, layout transfer veya aggregate execution test edilmedi. S227-A export alt kapısı PASS, round-trip ve tüm S-227 açık. Bridge'deki geniş yorum proof sonrası comment-only düzeltildi; yeni hash sonraki verifier source freeze'e aittir.
