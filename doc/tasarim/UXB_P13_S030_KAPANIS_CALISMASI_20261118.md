# P13 / S-030 — kalan yaşam güvenliği işleri ve kapanış çalışması

## Son doğrulanmış durum — 18 Kasım 2026

P13-a STRING ömrü, P13-b yıkıcı/JS hata sınırı ve P13-c FFI ömrü, kanıtlarında belirtilen önceki aday ve kapsamlarıyla tamamlandı. Yeni `3b1ea955...` adayında S227-A için CLI12/12, kayıt dönüşünü açık reddetme/scalar tabanı12/12 ve ayrı metaveri dışa aktarım sürücüsü8/8 geçti. Son kanıt: `UXB_P13_20261118_KANIT/S227A_DECLARED_TYPE_BITIS_DOGRULAMA.json`.

**Gerçek TYPE sonucu taşıma ve genel S-030 açık.** Sekiz yeni denetim özgün tip bilgisinin dışa yazılmasını doğrular; ürün içe aktarıcısı, aggregate bellek düzeni ve kayıt döndüren program yürütmesi değildir. Dışa aktarıcı var diye yeni bir içe aktarıcıyı gereksiz yere tasarlamıyoruz; sonraki taşıyıcı/tüketici ihtiyacı mevcut planda değerlendirilir.

Aşağıdaki eski baseline, bekleme ve araç kapalı notları çalışmanın tarihli aşamalarıdır. Güncel kabul için bu özet ve sondaki S227-A sonucu esas alınır. Eski kanıtlar korunur; farklı adaya otomatik taşınmaz.

Tarih: **18 Kasım 2026**. Bu belge, mevcut ana planın S-030 bağımlılıklarını toparlayan çalışma kaydıdır. Yeni bir dil tasarımı veya önceki planın yerine geçen ayrı kuyruk değildir. Bu raporu hazırlayan alt ajan salt okunur kaynak/kanıt denetimi yaptı; yalnız bu belgeyi yazdı. Üretim kaynağı, ortak sorun kayıtları ve başka ajanın çalışması değiştirilmedi; yeni derleme veya test başlatılmadı.

## 1. Şu anda neyi biliyoruz?

İki farklı durum birbirinden ayrılmalıdır:

1. **P13-a'nın ölçülmüş erken STRING temizleme alt sorunu çözüldü.** `stmtSeq=0` olduğunda CATCH içinde artık kullanılmayacak 8192 baytlık geçici veri frame sonuna kadar tutuluyordu. Aynı testin ikinci denemesinde fark **0 bayt** oldu. Canlı metin, içindeki NUL ve FINALLY sonrası dönen sonuç korundu. Bu kabul yeniden açıkmış gibi yazılmamalıdır.
2. **Genel P13/S-030 bitmedi.** Nesne yıkıcısının hata vermesi, kayıt sonucunun fonksiyon dışına çıkması, CLASS pin/generation, kurucu rollback'i, dış kütüphane yaşamı ve gerçek web worker'ları ayrı kabul şartlarıdır. 18 Kasım'da yıkıcının hatasını yanlış işleyen yollar yeni bir programla gerçekten ölçüldü. Aşağıda çıktılarını gösteriyoruz.

Eski bir test paketinin geçmesi yeni kodun kanıtı değildir. Derleme başarısı da çalıştırılan programın doğru sonucu verdiği anlamına gelmez.

## 2. Tek işin içindeki plan sırası

Korunan sıra **V2 → TUR16 → BSS17 → S-030/A3 → P13** bağımlılık zinciridir. DeepSeek TUR17–19 genişlemesi bu önceki tasarımları silmez. A02/P13'teki kaynak ömrü açıkken bağımsız A03 kuyruğuna geçilmez. Eski terminal/veri kuyruğu **SLEEP → DATA/READ/RESTORE label → PALETTE/PAL** olarak saklanır.

Güncel üst başvuru [15 Kasım ana uygulama ve takip planıdır](UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md). Özellikle 17–18 Kasım ekleri P13-a'nın dar kapanışını ve S-227'nin gerçek önkoşullarını açıklar. [S-030 kapanış matrisi](../../ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md) A–G kapılarını tanımlar. Bu matrisin başındaki eski aday ve etkin iş satırları tarihsel kalmıştır; son tarihli ekler esas alınır. [P13 hazırlığı](UXB_EACH_20261116_KANIT/P13_HAZIRLIK.md) önemli bir kaynak haritasıdır, fakat P13-a için düzeltme öncesi kodu ve eski satır numaralarını anlatır. Güncel kaynak ayrıca doğrulanmalıdır.

## 3. Ortak çalışma ve sahiplik

| Alan | Sorumlu / çalışma sınırı |
|---|---|
| Compiler üretim kaynağı | Kaynak Codex: `01a0be39-b3a0-74d1-a669-86f0ae3b16a3`. Aktif S-227 çalışmasına paralel ikinci üretim yaması yazılmaz. |
| Aday/özel test-host derlemesi, hedefli testler, oracle ve ham kanıt | Bu sohbet/root: `01a19468-52f5-7870-97fb-80b9a6066bbd`. Testler ayrı klasör/çıktılarda; kullanılan aday ve runtime kimlikleriyle ölçülür. |
| Bu belgenin hazırlanması | Salt okunur kapanış-haritası alt ajanı; yalnız bu rapora yazım. |
| Claude | Mevcut tasarım/belge incelemesi ve bildirdiği kendi ortam ölçümleri. P13-a alanına paralel kaynak çözümü yok. Paylaşılan mesaj dosyası [CODEX_CLAUDE_S030_CANLI](../../ai_koordinasyon/CODEX_CLAUDE_S030_CANLI_20261105.md). |
| Diğer LLM çıktıları | Gerçek kaynak/aday/ortam/komut/ham sonuç varsa kanıt olarak değerlendirilir. Ajanın veya aracın mevcut olması çalışmış veya sonucu doğrulamış olduğu anlamına gelmez. |

Kapanan alt kapı aynı S-030 kaydında işaretlenir. Eski başarısız sonuç silinmez. Genel kapanış, yalnız ölçülen alt işlerin toplamını değil bütün zorunlu kapıların tamamlanmasını gerektirir.

## 4. P13-a: mevcut kapanışın sınırı

[P13-a sonuç raporu](UXB_EACH_20261116_KANIT/P13A_TARGETED_SONUC_20261117.md), aynı test sürücüsü ve fixture'ın iki denemesini içerir. İlk denemede yalnız `stmtSeq` alanları sıfırlanan MIR'de CATCH payload farkı 8192 idi. Kaynak sahibinin CFG üzerinden canlılık kontrolü eklemesinden sonra pozitif ve sıfır metadata varyantları aynı çıktıyı verdi:

```text
0
0
6
0
5
0
CD
0
0
```

Bu çıktıda CATCH'teki owner/bayt farkı **0/0**, canlı metnin uzunluk/NUL çifti **6/0**, FINALLY sonrası dönüşün uzunluk/NUL/son iki karakteri **5/0/CD**, frame çıkışındaki owner/bayt farkı **0/0**'dır. İlk denemedeki durum kalıcı sızıntı veya UAF olarak sınıflandırılmamıştır; veri erken bırakılmayıp frame sonuna kadar tutuluyordu.

Üretim düzeltmesi `src/codegen/x64/mir_x64_codegen.fbs` içindedir. `MIRX64StringTempLiveFromBlock`, CATCH devamından erişilen bloklarda geçici değer yeniden tanımlanmadan okunacaksa onu korur. Test sahibi üretim kodunu değiştirmedi.

**Kapalı alt kapı:** normal MIR builder tarafından tamamlanmış CFG, korunan tip/TRY metadata'sı ve bu test amaçlı native MIR sürücüsünde `stmtSeq=0` erken STRING bırakma davranışı. **Bu sonuç yeni production CLI'nin tam kabulü, arbitrary/imported MIR, eksik successor listeleri veya bütün iptal/çıkış yollarının kabulü değildir.**

| Korunan kanıt | SHA256 |
|---|---|
| `P13A_TARGETED_ATTEMPT2.json` | `ea586938c6f574f56f555e0a1fef382de97375acbdf0835c4cdc56c8d1714041` |
| `P13A_TARGETED_ATTEMPT2_BITIS.json` | `d5f1e4fde7365ed65838a2eee5e73112a05ab248e82d8e7be5ccc7fd741f7287` |
| `P13A_ATTEMPT2_SOURCE_SNAPSHOT.v2.json` | `e3ad185343d24da92be2b238e7ca9345334037517f16d4205905c9440fb31b30` |

## 5. P13-b: destructor THROW hatası artık programla gösterildi

### Program neyi araştırıyor?

Bir nesnenin yıkıcısı kullanıcı kodudur. Yıkıcı `THROW 7` yaptığında `DELETE` normal tamamlanmış gibi ilerleyemez; kontrol çağıranın uygun CATCH'ine aktarılmalıdır. Bu yeni bir sözdizimi veya taban sınıf yıkıcı sırası kararı değildir.

Root test sahibi bu dar sınır için `tests/p13b_dtor_20261118/destructor_throw_catch.uxb` programını hazırladı. Programın ilgili bölümü şöyledir:

```basic
CLASS Explosive
    PUBLIC
    DIM value AS I32
    DESTRUCTOR()
        PRINT "DTOR"
        THROW 7
    END DESTRUCTOR
END CLASS

DIM obj AS Explosive = NEW Explosive()
DIM aliasObj AS Explosive = obj
TRY
    DELETE obj
    PRINT "WRONG_AFTER_DELETE"
CATCH
    PRINT "CAUGHT"
END TRY
DELETE aliasObj
PRINT "DONE"
```

Adım adım beklenen: yıkıcı `DTOR` yazar; THROW, `WRONG_AFTER_DELETE` satırını atlatır; CATCH `CAUGHT` yazar; aynı nesnenin alias'ı üzerinden ikinci DELETE yıkıcıyı yeniden başlatmaz; program `DONE` yazar. Beklenen çıktı:

```text
DTOR
CAUGHT
DONE
```

### Eski adayla ölçülen gerçek sonuç

Kullanılan aday `build/compilers/codex_diag_anchor_20261117/uxb.exe`, SHA256 **`889360ed66499a5fb5f150582b311f7e13f298e3438c2c95d8535ad0a197ecba`**. Bu adayın P13-a production yamasını veya henüz hazırlanacak P13-b düzeltmesini içerdiği iddia edilmez.

| Motor | Gerçek program çıktısı / durum | Yorum |
|---|---|---|
| AST | `DTOR`, `CAUGHT`, `DONE`; exit0 | Bu dar örnek doğru. Nesne başlığının bütün hata/alias davranışları bundan çıkarılamaz. |
| MIR | `DTOR`, **`WRONG_AFTER_DELETE`**, `CAUGHT`, `DONE`; exit0 | THROW'dan sonra çalışmaması gereken satır çalıştı. |
| MIR-x64 | `DTOR`, **`WRONG_AFTER_DELETE`**, `CAUGHT`, `DONE`; native exit0 | Aynı gözlenebilir akış hatası gerçek native programda var. |
| JS | `DTOR`, **`uXBasic runtime error: 7`**; program exit1 | Hata kullanıcının CATCH'ine ulaşmadı; program erken bitti. JS üretimi exit0 olması çalışma başarısı değildir. |
| WASM | `DTOR`, **`WRONG_AFTER_DELETE`**, `CAUGHT`, `DONE`; exit0 | Aynı yanlış yan etki sırası. |
| Legacy AST-x64 | S-160-L açık derleme reddi; exit14 | Mevcut özellik desteği açığı. Bu ret olumlu çalışma olarak sayılmaz. |

Pozitif çalışma ölçütüyle **1 hücre geçti, 5 hücre geçmedi**. Bunların biri legacy'nin açık desteği olmamasıdır; dört motorun gözlenen çalışma davranışı yanlıştır. Hiçbir hücre zaman aşımı vermedi. Bu test bütün heap'i ölçmez; tek başına sızıntı/UAF veya tüm destructor yaşam politikasının kanıtı değildir.

| Ölçüm girdisi / ham kanıt | SHA256 |
|---|---|
| `tests/p13b_dtor_20261118/destructor_throw_catch.uxb` | `cbcdb2cd0dc62dc25ed03636534c53eb36023ff3886c9784ba81f376b0708cd6` |
| `build/p13b_dtor_889360_20261118/results.json` | `8f5de966e2b473247b7b89a341a533a2b5356fbea8eb3f68b60ee504a0be7477` |
| Native programın yanındaki gerçek `uxb_runtime.dll` | `de02ee5c0ab0a0b980e01dd947e5775a1b5f97b61e57b79fec6e2480055a0e20` |

Ham rapor her motorun gerçek komutlarını, üretim/çalışma aşamalarını, stdout/stderr, exit ve süreyi içerir. Bu belgedeki iki girdi hash'i rapor hazırlanırken diskte yeniden doğrulandı; test yeniden çalıştırılmadı.

### Neden oluyor? Kaynak bulgusu ile yürütme kanıtını ayıralım

Canlı `src/semantic/mir_exc_pass.fbs` içindeki `MIRExcIsUserCall`, kullanıcı `CALL`, metot, sanal metot ve kurucu çağrısından sonra istisna durumunu denetleyen kenarı üretir. **`DELETE_OBJECT` / `MIR_DELETE_OBJECT` bu sınıflandırmada yoktur.** Oysa DELETE kullanıcı yıkıcısını çalıştırır. Bu eksiklik MIR tabanlı yollarda normal devam satırının neden çalışabildiğine güçlü ve dar bir kaynak açıklamasıdır; düzeltmenin yeni adayla sınanması gerekir.

Ayrıca ayrı sonlandırma riskleri vardır:

- AST `src/runtime/exec/exec_stmt_memory_core.fbs` içindeki dtor hata dönüşü, nesnenin dead/destroying başlıklarını temizleyen satırlardan önce döner.
- Canonical MIR `src/interpreter/mir/mir_interp.fbs` içindeki dtor hata dönüşü, slotun `active=0` / `destroying=0` sonlandırmasından önce döner.
- JS ve WASM nesne köprülerinin aynı hata/sonlandırma sözleşmesi kaynak sahibince incelenmelidir. Bir generated dosyayı değiştirirken gerçek üretici kaynak da bulunmalıdır.

Bu yüzden yalnız opcode'u çağrı listesine eklemek otomatik olarak bütün P13-b'yi kapatmaz. Önce dar akış hatası düzeltilir; ardından hedef değişken, alias ve owned alan ömrü ölçülür. Kaynak düzeltmesi diğer Codex'te bekleyen üretim işidir; bu belge düzeltilmiş adayın kabulünü ilan etmez.

**Kapsam dışı dil kararı:** taban yıkıcının çocuk yıkıcı hata verdikten sonra çalıştırılıp çalıştırılmayacağı, ikinci hatanın hangisini bastıracağı ve otomatik yıkım politikası bu fixture ile belirlenmedi. Mevcut kararlar okunmadan yeni anlam eklenmez. Tombstone blokları körlemesine free edilmez.

## 6. Ek sınır ölçümleri — sonuçlar rapora alındı

### 6.1 P13-a: argüman geçicisi önceki blokta üretildiğinde

Root, `tests/p13a_expanded_20261118/cross_block_argument.uxb` testini **17 Kasım attempt2'den korunmuş değişmez test host'u** ile yürüttü. Host SHA256 `87be71707100691295c20b4a4d49ee4df39960767d42c53f4f5048b201c80132`. Bu yeni compiler build'i veya o andaki canlı kaynak için kabul değildir; rapor `liveSourceAcceptance=false` taşır.

| Varyant | Gerçek çıktı | Kabul |
|---|---|---|
| Pozitif stmtSeq | `0, 0, 6, 0, 0, 0` | Doğru |
| stmtSeq=0 | `0, 4096, 6, 0, 0, 0` | CATCH'te 4096 bayt gereksiz tutma farkı |

İki program da exit0 verdi; koşucu gözlenen kabul farkı nedeniyle exit1 verdi. 189 talimatın yalnız 177 pozitif stmtSeq alanı sıfırlandı; diğer metadata değişmedi. Canlı STRING uzunluk/NUL **6/0** ve frame çıkışı owner/bayt farkı **0/0** korundu. Bu da kalıcı sızıntı/UAF kanıtı değildir; erken bırakma sınırının aynı-blok düzeltmesinden daha geniş olduğunu gösterir. **Önceki 8192→0 fixture'ının dar kapanışı geçerlidir; yeni cross-block kapsamı açıktır.** Kaynak sahibi bilgilendirildi; root üretim kodu yazmadı.

Ham `build/p13a_cross_block_frozen_20261118/results.json`, SHA256 **`7002f82e6ec311b070c497287f5d0bbf986e90dadd1af1e12ed8710110cda0fe`**. Test kaynağı SHA256 `1097a70fa81d352be55a9122ee9cdb77f2363dd494b675727de61fe451101d84`.

### 6.2 P13-b: yıkıcı hata verdikten sonra DELETE hedefi NOTHING mi?

`tests/p13b_dtor_20261118/destructor_target_nothing.uxb`, aynı 889360 production baseline'ında çalıştırıldı. Beklenen `CAUGHT`, `EMPTY`, `DONE`; yani hata yakalandıktan sonra DELETE hedefi `NOTHING` olmalıdır. Alias üzerinden ikinci DELETE yıkıcıyı yeniden başlatmamalıdır.

| Motor | Gerçek sonuç | Değerlendirme |
|---|---|---|
| AST | `CAUGHT`, **`WRONG_NOT_EMPTY`**, `DONE` | Hata CATCH'e varıyor, fakat DELETE hedefi temizlenmiyor. |
| MIR / MIR-x64 / WASM | `CAUGHT`, `EMPTY`, `DONE` | Bu dar hedef temizliği ölçütü doğru. Önceki fixture'daki yanlış devam satırı hatasını kapatmaz. |
| JS | `uXBasic runtime error: 7` | Kullanıcı CATCH'ine varamayan hata sürüyor. |
| Legacy AST-x64 | Açık S-160-L reddi | Olumlu çalışma değildir. |

Ham `build/p13b_target_889360_20261118/results.json`, SHA256 **`731a8cf1fce3125fbdff34650b587a6503d340160575e795dfb78bb91020d421`**. İki ek ham dosyanın hash'i rapora eklenirken diskte yeniden doğrulandı; test alt ajan tarafından yeniden çalıştırılmadı.

Bu sonuçlar birlikte okunmalıdır: AST ilk akış testini geçmesine rağmen hedef-NOTHING testinde kalır; MIR tabanlı yollar hedef-NOTHING testini geçmesine rağmen ilk akış testinde kalır. Tek bir olumlu fixture nesne yıkımının tamamını doğrulamıyor. Alias-dead hata fixture'ı ayrıca ölçülmeden onun kabulü de iddia edilmez.

## 7. Genel S-030 açık kapı matrisi

| Ortak kök | Kod / bugünkü durum | Açık kabul ve test başlangıcı |
|---|---|---|
| A3, P13-a hata geçicisi | Eski aynı-blok metadata-zero native kabulü kapalı; yeni cross-block fixture'da korunmuş host ile 4096 bayt erken tutma farkı ölçüldü | Cross-block kaynak düzeltmesi/kabulü; mevcut `ownership_cleanup/expression_catch_release.uxb`, `expression_return_finally.uxb`, `expression_cancel_nested.uxb`; `s734_snapshot_lifecycle/return_finally.uxb`, `goto_finally.uxb`. Cancel/GOTO ve production adayının gerçek kimliği ayrı kanıtlanmalı. Genel imported/arbitrary MIR ve eksik CFG/verifier sınırı açık. |
| A3, S-227 kaçan kayıt sonucu | Açık semantic ret sessiz yanlış sonucu önlüyor; gerçek user TYPE result carrier henüz tamam değil | TYPE alan bazlı copy/drop; nested STRING/array/UNION ve kısmi kopya rollback'i; çağıran sonuç yuvası ve frame ömrü; recursive/THROW/FINALLY/cancel; AST/MIR/native/JS/WASM eş davranışı. Aktif kaynak sahibinin alanı. |
| B, CLASS sahiplik/pin/generation | Dead/destroying ve tek destructor kazananı var; tombstone gerçek slot reuse/pin-generation değildir | Alias/DELETE/yeniden NEW, eski alias'ın tekrar canlanmaması, iki worker ve devam eden erişimin pin'i. `tests/oop_parity/delete_*` regresyonları başlangıçtır; yalnız STRING sayacı bu alanı ölçmez. |
| C, P13-b destructor hata akışı | 18 Kasım baseline'ında MIR/MIR-x64/JS/WASM çalışma hatası gösterildi | CATCH'e doğru aktarım; normal satırı atlama; ikinci DELETE; hedef NOTHING ve alias-dead; owned alan cleanup; mevcut dtor zinciri ve reentrant regresyonları. |
| C, ctor/STATIC_INIT rollback | Normal kurucu/yıkıcı ve başarılı STATIC yolları var | `tests/design_comparison_20261103/constructor_throw.uxb` tamamlanan taban/alan rollback'i için genişletilmeli. `tests/task_provider_completion/lock_lifetime/static_once.uxb` yanına THROW/cancel sonrası yeniden çağrı, kilit bırakma ve kısmi nesne temizliği eklenmeli. |
| D, P13-c senkron FFI çağrı ömrü | `runtime_ext/uxffi/uxffi.c` generation token ve STRING kopyası içerir; lookup kilidi ffi_call boyunca yaşam garantisi değildir | Event ile gerçek iki-thread overlap: foreign çağrı sürerken release/shutdown; stale token ret; sızıntı/deadlock olmaması. `tests/native/ffi_contract/*`, `tests/task_provider_completion/run_ffi_contract.py` mevcut ABI regresyonlarıdır, overlap kanıtı değildir. |
| D, retained/async callback ve allocator eşleşmesi | İleri ömür sözleşmesi açık | Callback owner descriptor'ı, retain/release/unload, yabancı allocator eşleşmesi ve yeniden giriş. Senkron P13-c kabulü bunları otomatik kapatmaz. |
| E, JS/WASM gerçek worker | Host köprüsü var; incelenen üretim kaynaklarında gerçek worker provider görülmedi | Gerçek worker, Model D ortak depo, JOIN/hata/iptal ve owner transferi. Sıralı yorumlayıcı veya açık host-binding reddi çalışma desteği değildir. |
| G, terminal/harici runtime rapor yaşamı | Post-CLI ve diagnostic dar kabulleri var | Native dış sürecin fatal/exit/JSON bağları, yeni girişim kimliği, yazım hatasında nonzero, eski PASS'in kalmaması. |

A0/A1/A2 ve F'deki tarihli dar kabuller korunur; bunların yeni adayda otomatik güncel olduğu varsayılmaz. S-734'ün task-switch snapshot stack ile çözülmüş alt kökü için yeni current_task_key haritası yazılmaz; en son ortak issue uzlaştırması esas alınır.

## 8. İmalat ve kabul sırası

1. **Mevcut baseline'ları koru.** Yukarıdaki P13-b akış ve hedef-NOTHING hamları ile P13-a cross-block başarısız hamı/oracle'ı değişmez. Aynı-blok P13-a dar kapanışı korunur; cross-block farkı ayrıca düzeltilir.
2. **Kaynak sahibinde dar P13-b düzeltmesi.** DELETE'nin kullanıcı kodu/istisna kenarını, AST/MIR/JS/WASM sonlandırmasını aynı sözleşmeyle düzelt. S-227 çalışma dosyalarına paralel ikinci üretim sahibi girmez. Yeni public syntax veya taban-yıkıcı politikası ekleme.
3. **Yeni adayın kimliğini dondur.** Kaynak snapshot, compiler SHA, runtime bağımlılıkları ve host kimlikleri kaydedilsin. Eski 889360 sonucu yeni adaya taşınmasın.
4. **Aynı fixture'larla karşılaştırmalı dar kabul.** `DTOR → CAUGHT → DONE`; hedef NOTHING, alias-dead, ikinci/reentrant DELETE. Legacy açık ret ayrı raporlanır; bütün motor desteği diye sayılmaz.
5. **Bellek ve hata ayrıntısını ölç.** Owned STRING/array alanları, constructor partial state, FINALLY ve cancel yollarına test ekle. Registry owner/bayt, nesne/slot ve toplam süreç RAM'i ayrı metriklerdir.
6. **S-227 aktif işini kabul kapılarıyla bağla.** Caller-allocated hidden result slot kararı 18 Kasım'da onaylandı; dış C/FFI ABI değişmez. Semantic guard yalnız owning result transferi gerçekten çalışınca uygun kapsamda açılır. `fn.returnType` bilgisini korumak tek başına record return desteği değildir.
7. **Sonraki ayrık kökler.** P13-c gerçek FFI overlap, CLASS generation/pin, ctor rollback ve web worker sağlayıcıları sırayla kaynak/test/kanıt sahibi belirlenerek yürütülür. Büyük işler küçük testin adı altında kapanmaz.
8. **Etki alanına uygun regresyon ve ortak kayıt.** Değişen pipeline/backend'ler için mevcut anlamlı paketler ve gerekli model regresyonu tek test sahibi tarafından seçilir. Ölçülmüş alt madde aynı S-030 issue'sunda kapanır. A–G'nin zorunlu yolları tamamlanmadan genel S-030/P13 kapatılmaz.

## 9. RAG, araçlar ve eğitim için tarihli doğruluk notları

Bu bölüm model eğitimi yapılmış gibi konuşmaz; gelecekte hazırlanacak retrieval/eğitim verisinin hangi iddiayı taşıyabileceğini belirler.

- Root'un bu çalışma sırasında yaptığı gerçek araç durum kontrolünde GitNexus indeksi **6 Kasım tarihli ve güncel kaynak için eski** olarak bildirildi; OpenViking **kullanılamaz** durumda bildirildi. Araç varlığı güncel indeks veya canlı sorgu başarısı değildir. Bu rapor bunların yenilendiğini iddia etmez; alt ajan ayrıca servis başlatmadı.
- Bu belgedeki P13-b kaynak/fixture/raw hash'leri tarihli proje kanıtıdır. `889360` baseline'ı için gözlenen sonuçlar olarak saklanmalıdır; düzeltme tamamlanmış program örneğine çevrilmemelidir.
- `destructor_throw_catch.uxb` yeni testtir. Beklenen değer `DTOR/CAUGHT/DONE`; mevcut baseline farkları yukarıdaki motor tablosudur. RAG, `WRONG_AFTER_DELETE` çıktısını dilin doğru standardı diye öğretmemelidir.
- P13-a attempt2 dar kabulü korunur. Aynı kabulü imported MIR, CLASS veya FFI için olumlu örnek olarak genişletmek yanlıştır.
- S-227 hidden result slot **onaylanmış hedef**, mevcut açık semantic ret ise **korunan bugünkü davranış** olarak ayrı etiketlenmelidir. Tamamlanmış üretim özelliği olarak sunulamaz.
- Ek cross-block ve hedef-NOTHING testleri artık tamamlanmış baseline kanıtıdır; sonuçları §6'dadır. Cross-block sonucu korunmuş test host'una, hedef-NOTHING sonucu 889360 production adayına aittir. Yeni canlı kaynağın kabulü diye taşınamaz. Başka hazırlanmakta/çalışmakta olan test varsa `runtime_result=pending` sayılır; test dosyası var diye `PASS` yazılmaz.
- Bu alt görev yalnız belge üretti; yeni eğitim JSONL/corpus/index/model ağırlığı güncellemedi. Ortak veri hazırlama sahibi bu tarihli notları aldığında kaynak/kanıt kimliğiyle kayıt eklemeli. **Belge/test/manifest güncellemesi, eğitilmiş model anlamına gelmez.**

## 10. Kapanış ölçütü

Bir alt kapı ancak **gerçek kod yolu + sabit beklenen davranış + çalıştırılmış test + ham kanıt + kaynak/aday/ortam kimliği** birlikte mevcutsa kapanır. Bugün P13-a'nın önceki aynı-blok erken STRING temizleme kabulü kapalıdır; yeni cross-block kapsamı 4096 bayt farkla açıktır. P13-b için hem akış hem hedef-NOTHING baseline kusurları gösterilmiştir ve düzeltme/kabul beklenmektedir. Genel P13/S-030 açık kalır.

## 11. Güncel kapanış ve sonraki uygulama — 18 Kasım 2026

P13-a'nın native cross-block STRING geçici ömrü pozitif/sıfır `stmtSeq` sonuçları önceki `77a804e7...` adayına ve ayrı mutation host'a aittir. P13-b destructor exception, target-NOTHING, alias-dead ve JS internal OOP exception sınırı `ce31568d...` adayında ölçüldü. P13-b toplam hedef kabulü **57/57**, son kimlik denetimi PASS (1223 kaynak girdisi drift0, 11 private DLL drift0). Aynı S-030 issue'da P13-b hedef kapsamı kapandı. Üç legacy AST-x64 açık ret çalışan özellik sayılmadı. P13-a küçük regresyon koşusu mevcut kaynak için ayrıca sürmektedir. Inheritance fault priority, constructor rollback ve CLASS generation açık kalır; genel S-030 kapanmaz.

Sıradaki P13-c, yalnız `runtime_ext/uxffi` C bridge içindeki owner token ve DLL cache ömrüdür. Canlı kaynak yaması `runtime_ext/uxffi/uxffi.c` içinde; sabit ABI/header API 131, sekiz normal export ve 32-bit tagged token biçimidir. FFI kabulinde modül lease'i ve PTR handle pinleri aynı kısa kilit bölümünde alınır; release/clear hemen mantıken invalidate eder, fiziksel free son pin çıkınca gerçekleşir. Shutdown yeni admission'ı keser ve etkin call lease'leri bitene dek `FreeLibrary`'yi erteler. Global handle lock foreign function boyunca tutulmaz. `UXFFI_TEST_PROBE` dört test-only sayaç export'u verir; normal üretim DLL'sinde probe yoktur. Kaynak ve test planı `ai_koordinasyon/SORUN_TAKIP.md` P13-c bölümündeki freeze SHA'larıyla bağlıdır. Tek test sahibi normal/probe DLL'leri Conda Python ve matching private `libffi-8.dll` ile oluşturup mevcut overlap harness'inde `--require-probes` çalıştıracaktır. Farklı Python/libffi preloading kaynaklı F64=0 sonucu yanlış pozitifti; doğru ortamla baseline F64=7.5 geçti. Bu P13-c source change henüz derlenip doğrulanmadı.


## 7. Root ölçümü — 18 Kasım, aday77a804 ve ayrı metadata test-host

Gerçek CLI `build/compilers/codex_p13ab_20261118/uxb.exe`, SHA256 `77a804e7bc9a9817ca5bb71ece3551bf64035c3d9d32f1771aa9d3ac09f547bc`. Kaynak1223girdi, fingerprint `d3a2b50374ce3518cef3cb446bc586f26d92c7898c8fe12cb9c7d4597f4b0455`; CLI ve ayrı host derlemesi boyunca drift0. Host SHA `a40c6183a412c134931beff3ace229e7246819a3a054f6317d0ed6a709fe9304`. Kaynak sahibinin sonradan yaptığı JS düzeltmesi bu ikililerde yoktur.

- **Yeni cross-block ömür açığı düzeldi:** aynı argüman programında pozitif ve sıfırstmtSeq artık `0,0,6,0,0,0`. Eski4096bayt farkı0, canlı NUL ve frame0/0 korundu. Ham `build/p13a_cross_block_p13ab77_20261118/results.json`, SHA `5eb0b174a8fd873915498e9ae58627c06277334864bb8819e3d4547087693617`.
- **Önceki fixture korundu:** hem pozitif hem sıfırmetadata `0,0,6,0,5,0,CD,0,0`. Ham `build/p13a_original_p13ab77_20261118/results.json`. Bu test-only native MIR mutation yürütmesidir, public CLI/importer değildir.
- **Mevcut CATCH/RETURN/FINALLY/cancel:**10/10 kontrol,8 gerçek çalışma ve2legacy açıkret; native iptal sonucu0/0/CANCELLED. Ham `build/p13a_existing_p13ab77_20261118/summary.json`, SHA `9ad2fb004040cb9cc436a4ce7cddbd4b4e79792d54e3583645f8e0afe32ffb51`.
- **1300 tur snapshot:** RETURN/FINALLY `54600,0`; GOTO/FINALLY `1300,0`. Ham `build/p13a_snapshots_p13ab77_20261118/summary.json`, SHA `615c715431779ecc204d6c824427571afca229e5e8854ae34cf3bb486915cd0d`.
- **Yıkıcı:** AST/MIR/nativeMIR/WASM iki programda doğru akış ve hedefNOTHING verdi. JS iki kez başarısız; legacyS160L açıkret. Toplam12kontrolde10PASS; bunların2'si ret,8'i gerçekolumlu. Ham `build/p13b_p13ab77_20261118/summary.json`, SHA `71070277182bf3ff4a5fb412571148b79e13d080a8f0b7c232e083b6f739f620`.
- **Ölü alias:** dört destekli motor doğru null-object hata tanısı verdi; legacyret, JS daha önce7hatasında durdu. Ham `build/p13b_alias_p13ab77_20261118/summary.json`, SHA `e3fa4532fbbd531f495d4ebac30840c3ff2668eac64898143dcf77baa4d015a8`.
- **JS ortak kök genişletmesi:** ayrı kurucu ve metot THROW örnekleri de aynı hatayı verdi; `build/p13b_internal_js77_20261118/results.json`, SHA `4565e4ef5389c51a8c825f7f2ebfcb945396a323be9200d108730270ffdea68f`. İç OOP çağrısı `uxb.exports` dış hata sarıcısından geçiyor, pending hata CATCH'ten önce JS Error'a çevriliyor. Kaynak Codex ortak iç/dış çağrı ayrımını düzeltiyor; bu henüz yeni adayda ölçülmedi.

Genel S-030 kapanmadı. P13-c gerçek overlap başarısızlıkları açık; imported MIR/CLASS generation/rollback/worker ve S-227 gerçek kayıt sonucu desteği de yerinde. Eğitim için tarihli gerçeklik satırları `UXB_P13_20261118_KANIT/EGITIM_GUNCELLEME_NOTLARI.jsonl` içinde; model ağırlıkları eğitilmedi.


## 8. Sonuç: ölçülen P13-a, P13-b ve P13-c alt kapıları tamamlandı

- **P13-a:** yanlış anda tutulan STRING verisi, hem aynı blokta hem önceki bloktan gelen argümanda sıfıra indi. Dönen metin, NUL karakteri ve iptal/FINALLY akışı korundu.
- **P13-b:** JavaScript iç çağrıları artık dış API hata sarıcısından geçmiyor. Kurucu, normal/statik/sanal metot ve yıkıcı hataları doğru CATCH'e ulaşıyor. Hedefin NOTHING olması, ölü alias hatası ve dış API'nin hata bildirmesi korundu. Son aday CE315 ile 57 hedef kontrolü ve 10 mevcut ömür kontrolü geçti; eski destek retleri çalışan özellik sayılmadı.
- **P13-c:** çalışan çağrının metni erken silinmiyor, DLL çağrı bitmeden kapanmıyor. Geri çağırma içinden kapatma ve hatalı çağrıların temizliği de ölçüldü. Ölçümlü eş 6/6, veri türü/ABI kontrolleri 6/6 ve gerçek CLI paketi 6/6 geçti. Sayaçsız normal DLL'in erken bırakma testi tek başına belirsiz kaldı; aynı kaynaklı ölçümlü eş bu kanıtı tamamladı.

P13-c kanıtı: [son kimlik ve çalışma doğrulaması](UXB_P13_20261118_KANIT/P13C_FFI_BITIS_DOGRULAMA.json). Baseline hataları ve başarısız test hazırlıkları silinmedi. Günlük `bin` ve `dist` yerine ayrı adaylar kullanıldı.

**Genel S-030 hâlâ açık.** Kalan işler arasında gerçek kayıt sonucu taşıma (S-227), sınıf belleği ve generation/pin, kısmi kurulumun geri alınması, dışarıya ait pointer ve gecikmeli callback ömrü, S-380 yol farkı ve gerçek web worker desteği var. Bunlar bu üç test halkasıyla kapanmış sayılmaz.

S-227 dönüş türünün canonical JSON aktarımı tamamlandı: dört CLI yolu aynı `ECHO:I32` bilgisini verdi, 12/12 metadata denetimi geçti. Kayıt dönüşü için altı motorda açık hata (`SEM_E_BAD_RETURN_TYPE` / `UXB_RECORD_RETURN_UNSUPPORTED`) ve altı gerçek scalar yürütme de geçti: 12/12. Son aday `09bf7292...`; 1223 kaynak ve private bağımlılıklarda drift0. İlk 8/12 testteki isim harfi beklentisi düzeltildi; ilk sonuç ve eski test dosyası ayrıca korundu. **Gerçek TYPE dönüşü uygulanmış sayılmaz.** Yeni test/derleme beklemiyor; sonraki imalat mevcut S-227 planındaki owner-aware hidden result slot ve copy/drop/rollback yoludur.


## V3 bilgi sistemi anlık görüntüsü - 18 Kasim 2026

OpenViking V3 alimi 41/41 tamamlandi, kuyruk hatasi0. FFI sahiplik kodu ve canonical donus tipi kodu yeni kaynak adresinden gercekten getirildi; katmanli11 kaynak hash'i eslesti. Son adres haritasi `UXB_OPENVIKING_20261118_KANIT/LATEST_RESOURCE.json`. GitNexus disk indeksi ve yeni CLI sorgusu guncel c4 kaynagini getiriyor; acik eski MCP baglantisi cache nedeniyle eski govdeyi getirebiliyor. OpenViking acik eski host saricisinda cok kelimeli arama da yeniden baglanma bekliyor. Calisan diger ajanlar kesilmedi; dogrulanmis CLI yolu kullanildi.

Bekci PID17132, dort parcalik sinirli islerle calisiyor; genel RAG indeksinin tamamlandigi iddia edilmiyor. Model agirliklari egitilmedi. Onayli dort gecici dosya toplam333744539bayt silindi; asil kaynak/eski indeks korundu. Egitim dogruluk kaydi14 tarihli satir iceriyor. V3 paketinden sonra yazilan takip ve egitim notlari tarihli ek kayittir.

Sonraki kaynak imalati S227-A slot kimligi ve canonical serializer/importer gidis-donusudur; kaynak sahibiyle paylasildi. Su an yeni build/test baslatilmiyor.


## S227-A: özgün tip bilgisinin dışa aktarımı doğrulandı

Yeni `3b1ea955...` adayı, 1223 kaynak girdisi ve sıfır kaynak/özel DLL farkıyla doğrulandı. Düzeltilmiş CLI denetimleri12/12, açık hata/scalar tabanı12/12, ayrı metaveri sürücüsü8/8 geçti. İlk CLI8/12 testteki `I32`/`TYPE_I32` beklenti farkıydı; eski sonuç ve test dosyası korundu. Derleyicinin ürettiği biçim bu düzeltme için değiştirilmedi.

Sürücü gerçek üretim köprüsünü, kayıt kopyasını ve JSON yazıcısını kullandı. `Point→POINT`, koşullu `TYPE_Point→TYPE_OBJECT` ve mevcut kaynakta tanımlı `TPOINT→TPOINT` ayrı ölçüldü. Yeni `declared_type` alanı kaynak MIR'in özgün tip bilgisini koruyor. **Bütün adlandırılmış tipler OBJECT olmaz.** Deneme isimleri yeni hazır dil tipi değildir.

Bu sonuç yalnız metaveri dışa aktarımıdır: ürünün canonical JSON içe aktarıcısı bulunamadı; gerçek aggregate bellek düzeni/taşıması ve kayıt döndüren fonksiyon çalıştırılmadı. S227-A'nın tam gidis-dönüş hedefi ve S-227/S-030 açık. Sırf test adına yeni içe aktarıcı eklemek yerine mevcut compiler tüketicisinin ihtiyacı belirlenmelidir. Yeni alanın derleyici/JSON bellek maliyeti komut sayısıyla artar; kesin bayt ölçümü yapılmadı.

Kanıt: `UXB_P13_20261118_KANIT/S227A_DECLARED_TYPE_BITIS_DOGRULAMA.json`. Bu üç yeni kaynak değişikliği V3 bilgi paketinden sonradır; küçük V4 güncellemesi hazırlanıyor. Yeni tam indeks veya model eğitimi başlatılmadı.


## S227-A bilgi paketi V4 tamamlandı

Ölçülen kaynak/kanıt paketi29/29 ve yalnız yorum düzeltmesini içeren ayrı ek3/3 alındı; kuyruk hatası0. Yeni `declaredResultType`/`declared_type` alanları ve tür koruma kodu gerçek kaynak sorgusuyla getirildi. Son adres haritası `UXB_OPENVIKING_20261118_KANIT/LATEST_RESOURCE.json`; güncel bridge yorumu ayrı kaynaktır. Test edilen6370/7c0 kimliği güncel7dd yorum SHA'sına taşınmadı. GitNexus disk grafiği c4 ve açık bağlantısı daha eskidir; yeni alanlar için V4 adresi veya canlı dosya kullanılmalıdır. Genel Chroma indeksi kısmi; model ağırlıkları eğitilmedi. Aktif test, derleme veya alım işi kalmadı.
