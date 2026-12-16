# D6 için izole GitNexus indeksi: teknik hazırlık

17 Kasım 2026. Bu teslim hazırlıktır. Yeni indeks oluşturulmadı; eski veritabanı açılmadı, değiştirilmedi, yeniden kaydedilmedi. Registry, MCP sunucusu, AGENTS/CLAUDE yönergeleri, üretim kaynakları, bekçi, eğitim işi ve Chroma süreci değiştirilmedi. Full72 veya RAG işine dokunulmadı.

## Sonuç

Teknik olarak mümkündür: kaynak kökü ile çıktı kökünü ayıran özel script kopyası, mevcut LadybugDB şeması ve CSV yükleyicisiyle bağımsız yeni veritabanı üretebilir. Kaynak dosyaları gerçek canonical uxb kökünden salt okunur alınır; veritabanı ve geçiciler yalnız bu hazırlık klasörünün yeni bir alt dizinine yazılır. İndeksi mevcut MCP'ye bağlamak ayrı iştir ve bu hazırlıkta yapılmaz.

Şimdiki bellek yükünde ağır indeks başlatılmamalı. Salt okunur ölçümlerde toplam fiziksel RAM 16.418.400 KiB, boş RAM önce 552.644 KiB, sonra 1.095.932 KiB idi. Bunlar anlık değerlerdir; güvenli çalışma bütçesi veya kalıcı boş alan değildir.

## İncelenen araçlar

- Asıl FreeBASIC ek indeksleyicisi: `tools/maintenance/uxb_gitnexus_index.mjs`, SHA256 `35927E655F7E0A37E8D2DC9BB6EEDD8F8950807195C24486489CFC16EFC0370D`. Değiştirilmedi.
- Gerçek kurulu runtime 1.4.5: `C:/Users/mete/Zotero/chlorellaOS_migrated/chlorellaOS_20260222_221441/tools/ai-stack/gitnexus-runtime/node_modules/gitnexus`. `C:/Users/mete/AppData/Roaming/npm/gitnexus.cmd` bu dizini çağırıyor; Roaming/npm/node_modules altındaki eksik kopya kullanılmamalı.
- Node: `C:/Program Files/nodejs/node.exe`.
- Bu kurulumda veritabanı sürücüsü `@ladybugdb/core`'dur. Eski Kuzu terimini bütün kurulu API'ler için aynı sanmak doğru değildir.

## Hazırlanan kopya ve CLI

`index_prepared.mjs`, asıl scriptin bu klasördeki kopyasıdır. Eklenen sınırlamalar:

1. `--repo`, `--output`, `--runtime` açıkça verilir; scriptin konumundan yanlışlıkla kaynak kökü türetilmez.
2. Çıktı yolu bu hazırlık klasörünün henüz bulunmayan alt dizini olmalıdır. Var olan çıktı silinmez veya tekrar kullanılmaz.
3. `--register-only` yasaktır; registry işlevi import edilmez.
4. Varsayılan çağrı yalnız hazırlık planını JSON olarak gösterir. GitNexus modülü, native DB veya parse worker başlatılmaz; çıktı dizini dahi oluşturulmaz.
5. `--execute` şimdilik açık hata ile reddedilir. Belleği sınırlı özel adapter ve parse yolu hazırlanıp incelenmeden indeks çalıştırılamaz. Bu kopya henüz çalışır indeks üreticisi diye sunulmaz.

Hafif sözdizimi kontrolü ve aşağıdaki hazırlık çağrısı exit 0 verdi:

```powershell
node --max-old-space-size=512 index_prepared.mjs `
  --repo C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb `
  --runtime C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\ai-stack\gitnexus-runtime\node_modules\gitnexus `
  --output C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\doc\tasarim\UXB_EACH_20261116_KANIT\gitnexus_d6_hazirlik\snapshot_d6_candidate
```

Hazırlık JSON'u `executionReady=false`, `originalDatabaseOpened=false`, `registryWrites=false`, `sourceWrites=false` bildirdi. Çağrıdan sonra `snapshot_d6_candidate` hâlâ yoktu. Bu kontrol bir indeks çalışması veya sorgu başarı kanıtı değildir.

## İndeks çalıştırılmadan tamamlanması gereken özel kopya

### Depo / çıktı / kaynak URI ayrımı

Kurulu `dist/storage/repo-manager.js:17–28` içindeki `getStoragePaths(repo)` canonical kök altındaki `.gitnexus` yolunu seçer. Yeni kopyada bu işlev kullanılmaz. `saveMeta(storagePath, meta)` ise açıkça verilen çıktı dizinine yazar; `registerRepo` ayrıca çağrılmadığı sürece registry güncellenmez.

Yeni veritabanı yolu yalnız `snapshot_d6_candidate/lbug`; CSV ve diğer geçiciler aynı çıktı ağacında olmalıdır. Önce bütün çıktı dizini exclusive biçimde oluşturulmalı; gerçek parent yolu kontrol edilmeli ve symlink/junction üzerinden eski `.gitnexus`'a kaçış reddedilmelidir. Var olan çıktı veya kısmi veritabanı üzerine yazılmaz; başarısız iş ayrı FAIL kanıtıyla bırakılır.

Node'ların `filePath` değerleri `src/...` gibi canonical köke göre göreli kalır; `meta.repoPath` gerçek `C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb` olur. Hazırlık klasörü kaynak kökü veya yeni proje URI'si yapılmaz. Bu şekilde ilerideki sorgu tüketicisi gerçek dosyaya dönebilir. Sahte kopya repo oluşturmaya gerek yoktur.

### D6 snapshot kimliği

Başvuru `CL01_D6ACF1_KAYNAK_SNAPSHOT.json`: 1.195 dosya, fingerprint `93ce5739ed8d76d2d25654e820805bd1f864f07a04057a0caf2b9f606646c17b`, compiler `d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d`. Bu manifest postpublish kaynak snapshot'ıdır; derleme öncesi toplanmış gibi yeniden adlandırılmaz.

İndeks öncesi ve sonrası manifestteki gerçek kaynak hash'leri kontrol edilmeli. Değişmiş veya kayıp dosya varsa yeni indeks D6 diye etiketlenmemeli. Sadece commit SHA'sı yeterli değildir; canlı ağaçta commit edilmemiş D6 değişiklikleri vardır.

Asıl özel script yalnız `src/compiler/libsx` altındaki `.fbs/.bas/.bi` dosyalarını ek tarar. Bu kapsamın tamamlanması 1.195 dosyanın her dilde indekslenmesi anlamına gelmez. Native diller için var olan parse pipeline'ı ayrıca devreye alınacaksa kaynak listesi manifestle sınırlandırılmalı; build/test/generated/doc klasörlerindeki yeni kanıtlar yanlışlıkla D6 kaynak snapshot'ına katılmamalıdır. FreeBASIC-only ilk çıktı mümkündür ama kapsamı açıkça böyle yazılmalıdır.

### Şema ve yükleme

`dist/core/lbug/schema.js` mevcut File/Folder/Function/Class/Method/Interface/Community/Process ve diğer tip tablolarını, `CodeRelation` ilişkisini tanımlar. Kaynak filePath ve symbol id üretiminde canonical göreli yollar korunabilir. Mevcut `loadGraphToLbug(graph, repo, storagePath)` CSV üretim/yükleme için depo ile çıktı yolunu ayrı kabul eder.

FreeBASIC çağrı kenarları hâlâ lexical adaydır: unique 0.8, ambiguous 0.4; BYREF, macro, overload veya dinamik dispatch kesin çözümü değildir. Yeni community/process üretimi yapılırsa aynı yaklaşık kenarlardan türetilmiş sezgisel görünüm olarak sunulmalıdır; gerçek compiler çağrı grafiği diye adlandırılmaz. Model/API çağrısı gerekmez.

### Bellek ve yan etki sınırları

- Kurulu adapter `dist/core/lbug/lbug-adapter.js:96` üzerinde `new Database(dbPath)` kullanır; Node heap sınırı native buffer havuzunu sınırlamaz.
- Kurulu sürücünün `@ladybugdb/core/database.js:30–39` imzası ikinci argümanda `bufferManagerSize` kabul eder. Özel adapter kopyasında başlangıç önerisi 512 MiB buffer havuzudur. `connection.js:19` ikinci argümanda sorgu thread sayısını kabul eder; başlangıç 1 thread olabilir. Bunlar toplam süreç RSS garantisi değildir.
- Özel adapter kurulu schema/CSV modüllerini mutlak module URL'leriyle salt okunur import edebilir. Kurulu paketin veya orijinal adapter'ın kendisi değiştirilmez. Eski DB'ye yönelen bir yol hiçbir durumda kabul edilmez.
- `lbug-adapter.js:70–88` mevcut symlink/dizin DB yolunu silen dallar içerir. Yeni özel kopyada bu dallar kaldırılmalı; var olan herhangi bir DB girişimi açık hata olmalıdır.
- Pipeline `CHUNK_BYTE_BUDGET=20 MiB`, AST cache 50 ve varsayılan en fazla 8 parse worker kullanır. Bunun üstüne community grafiği ve CSV yükleyici belleği gelir. Özel native pipeline kopyası tek worker/sequential ve daha küçük chunk ile hazırlanmalı veya ilk iş yalnız FreeBASIC grafiğiyle sınırlanmalıdır. Sadece `skipGraphPhases` seçeneği parse worker sayısını sınırlamaz.
- `createFTSIndex` içindeki `loadFTSExtension` (`lbug-adapter.js:665–673`) `INSTALL fts` çağırır. Bu çalışma kurulum yapmayacak. Gelecekte özel adapter yalnız mevcut eklentiyi LOAD etmeli veya FTS'yi açıkça eksik durum olarak kaydetmelidir; hazır kod olduğu gibi çağrılarak gizli kurulum başlatılmamalıdır.
- Önerilen yürütme önkoşulu en az 3 GiB serbest RAM ve ayrı süreç bellek izlemesidir; bu eşik başarı garantisi değildir. Artan bellek basıncında yalnız bu indeks işi durdurulur ve eski indeks kullanılmaya devam eder. Full72/RAG işi durdurulmaz. Şimdiki ~0.5–1.1 GiB boş bellekle yürütme açılmamıştır.

## Tamamlandı denebilecek sınır

Yeni çıktı ancak kaynak hash'leri D6 ile eşleştiğinde, DB yüklemesi ve salt okunur örnek sorgular geçtiğinde, kayıtlı kapsam/uyarılar doğru olduğunda hazır sayılır. Yeni CL-01 sembolünün güncel dosya/satırı ve lexical incoming/outgoing adayları denetlenmeli; kayıp kaynak ve FTS durumu açıkça yazılmalıdır. Bu doğrulama bile yeni indeksi mevcut MCP'ye yayımlamak değildir. Bind/register/publish/restart ayrı yetkili adım olarak kalır.

## Korunan kimlikler

Hazırlık sonunda asıl script SHA256'sı başlangıçla aynı kaldı. Aşağıdakiler yalnız okundu:

| Dosya | SHA256 |
|---|---|
| Asıl custom script | `35927E655F7E0A37E8D2DC9BB6EEDD8F8950807195C24486489CFC16EFC0370D` |
| `.gitnexus/meta.json` | `FD584D95B4AD3C85623708E9F6333EEAF8D0A3ED268518E32CB9D8984E70A8FC` |
| `.gitnexus/uxb_coverage.json` | `50F77354410634E2C420CD928ADC0D87B32D2BC54796CBC1E8B4527430E89F9E` |
| `C:/Users/mete/.gitnexus/registry.json` | `9065EF008A8045BC6505941B71AAF8D2351C7103BE20B0B5CDB6D12927666647` |
| Hazırlık script kopyası | `AB00AA392B90BCA32D7B072DAAA5F49591DF4C770437E7853585557F9C764FE9` |

Eski 109 MB civarındaki `lbug` dosyası indeksleme için açılmadı veya hash taramasına alınmadı. Bu teslimde yalnız kendi hazırlık klasörüne iki dosya yazıldı: bu belge ve script kopyası.
