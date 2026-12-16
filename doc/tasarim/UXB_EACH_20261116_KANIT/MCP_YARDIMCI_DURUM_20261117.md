# Yardımcı MCP kaynakları — 17 Kasım 2026

**Sonraki uygulama güncellemesi:** Aşağıdaki salt okunur inceleme ve izole deneyden sonra ana ajan özel köprüyü orijinal dosyada uyguladı. Önceki “orijinal değiştirilmedi / deployment yapılmadı” ifadeleri yalnız o tarihli aşamaya aittir. Güncel kabul ve açık sınırlar en sondaki uygulama ekindedir; backend ve host bağlantısı tamamlanmış sayılmaz.

Bu sınırlı incelemede mevcut kurulum, kaynak, konfigürasyon ve durum/health kontrolleri okundu. Ardından ana ajanın ek açık göreviyle yalnız kanıt klasöründeki özel JS köprü kopyalarında initialize/list transport smoke yapıldı. GitNexus indeksi, registry, OpenViking DB'leri, kurulu paketler, orijinal köprü/launcher/config, üretim kaynakları ve ortak belgeler değiştirilmedi. HTTP servis, queue, yeniden indeksleme, ücretli LLM, cloud semantik hazırlaması veya compiler/model testi başlatılmadı. Rapor ve izin verilen izole transport kanıtları yazıldı.

## Kısa durum

| Bileşen | Kurulu / yapılandırılmış | Gerçek canlı bulgu | Kullanım sınırı |
|---|---|---|---|
| GitNexus MCP | Codex konfigürasyonunda etkin; seçili runtime 1.4.5 | `list_repos` ve `context` yanıt verdi | UXB indeksi 6 Kasım tarihli ve kaynakla farklı |
| OpenViking HTTP | Python paketi ve Windows binary'leri mevcut; port 1933 yapılandırılmış | `/health`, CLI `ov status` başarısız; 1933'te LISTEN yok | Çalışan HTTP backend doğrulanamadı |
| OpenViking MCP köprüsü | Codex konfigürasyonunda etkin özel JavaScript köprüsü | Bu oturumda OpenViking araçları sunulmuyor; kaynakta stdio framing uyumsuzluğu var | Kayıtlı olması canlı bağlantı kanıtı değil |
| Ana UXB RAG/bekçi | Ayrı mevcut hat | Bu görev onun yeniden çalıştırılması değildir | GitNexus/OpenViking health sonucu ana Chroma hattının başarısı yerine kullanılamaz |

## 1. GitNexus — çalışan fakat eski kaynak grafiği

Gerçek MCP `list_repos` çıktısında `uxb` kaydı `C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb` yolunu gösterdi: indeks tarihi **2026-11-06T16:23:42.130Z**, commit `6b7436e707f001b9651e27e6fd1bbf09aef0358f`, 1179 dosya, 12479 düğüm, 32879 kenar; community/process/embedding sayıları sıfır. `context(name="ExecRunForEachStmt", repo="uxb")` gerçek bir sembol ve çağrı adayları döndürdü; yalnız MCP metadata'sına erişimle sınırlı kalınmadı.

`.gitnexus/uxb_coverage.json` içindeki **648 FreeBASIC kaynak hash'i** diskle karşılaştırıldı: **14 değişmiş, 0 kayıp**. Değişenler arasında `exec_stmt_flow.fbs`, EACH emitter/helper, `semantic_step3_gate.fbs`, `iterator_lowering.fbs`, `array_memory_ref.fbs`, JS emitter ve type binding dosyaları var. Örneğin eski grafikte `ExecRunForEachStmt` için `ExecSetVar` / `ExecEvalNode` çağrı adayları görülürken canlı kaynakta typed `ExecSetEachScalarBinding` yolu vardır. Bu eski grafik P11/P12/CL-01 uygulamasını güncelmiş gibi açıklamamalıdır. 648 hash kapsamı ile bekçinin 1195 çok dilli kaynak kapsamı aynı sayım değildir.

Mevcut ek indeks, 7298 rutin ve 17018 **lexical çağrı adayı** bildirmiş. FreeBASIC grammar/type çözümlemesi değildir; BYREF, macro ve dynamic dispatch çözülmüş sayılmaz. MCP yanıtındaki `processes=[]` de yürütme akışı kapsamının tamamlandığı anlamına gelmez. Sembol bulmaya yardımcı olabilir; dosya/satır ve çağrılar canlı kaynakta tekrar doğrulanmalıdır.

### Hangi CLI ve hangi DB?

- Codex'in seçtiği launcher: `C:\Users\mete\.local\bin\gitnexus.cmd`; argüman `mcp`.
- Bu launcher'ın sabit runtime'ı: `C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\ai-stack\gitnexus-runtime\node_modules\gitnexus` (**1.4.5**).
- PATH üzerindeki `gitnexus.cmd` ayrıca `AppData\Roaming\npm` altında bulundu; iki yol aynı kurulum varsayılmamalı. Bu incelemede kurulum veya sürüm değiştirilmedi.
- Seçili runtime'ın `dist/storage/repo-manager.js:17–27` kodu depoyu `<repo>/.gitnexus`, DB'yi `<repo>/.gitnexus/lbug` olarak türetiyor.

### Alternatif güvenli snapshot/index yolu var mı?

UXB'nin `tools/maintenance/uxb_gitnexus_index.mjs` dosyasında **`--output`, `--storage` veya `--repo` seçeneği yok**. Repo, script dosyasının konumundan hesaplanıyor; mevcut DB varsa otomatik yeniden yapmayı reddediyor (`:11–24`). `--register-only` yalnız mevcut metadata'yı global registry'ye kaydeder; eski indeksi güncellemez. Bu seçenek de çalıştırılmadı. Script SHA256: `35927e655f7e0a37e8d2dc9bb6eedd8f8950807195c24486489cfc16efc0370d`.

Standart CLI `analyze [path]` bağımsız bir Git çalışma-kopyasını hedefleyebilir; ancak yerel UXB scriptinin FreeBASIC ek çözümlemesini kendiliğinden sağlamaz. Ayrıca `dist/cli/analyze.js:186–195` hedefin mevcut DB/WAL/lock dosyalarını kaldırır; daha sonra registry ve AI-context dosyalarını yazar (`:279`, `:297`). Bu yüzden orijinal UXB üzerinde `analyze --force` güvenli bir salt okunur yenileme değildir ve çalıştırılmadı. Aynı kodun commit karşılaştırmasıyla “Already up to date” demesi de kirli çalışma ağacının güncel olduğu kanıtı olmaz; bu incelemedeki 14 raw SHA farkı somut karşı kanıttır.

Gelecekte orijinali koruyan uygulanabilir yol, **canlı çalışma ağacının değişmemiş hash manifestli bağımsız bir kopyasında**, aynı göreli konumdaki UXB scriptini ve yeni/boş `.gitnexus` hedefini kullanmaktır. Script böyle bir kopyada kendi repo yolunu kopyadan türetir; eski DB'ye dokunmaz. Sonradan ayrı snapshot adı/registry kaydı gerekecektir. Yalnız HEAD arşivi, henüz commit edilmemiş güncel kaynakları atlayabilir. Bu turda kopya, yeni index, registry işlemi veya script değişikliği yapılmadı. Mevcut canlı repoyu okuyup alternatif DB'ye yazmak için scriptin açık bir çıktı/kaynak seçeneğine ayrıca ihtiyacı var; şu anda varmış gibi komut verilmemelidir.

## 2. OpenViking HTTP — mevcut kurulum ve kapalı servis

Kurulu Python dağıtımı: **OpenViking 0.2.6**, `C:\Users\mete\anaconda3\Lib\site-packages`. Windows `ov.exe`, `agfs-server.exe`, `libagfsbinding.dll` ve vectordb `engine.cp312-win_amd64.pyd` dosyaları mevcut. Wheel içindeki gerçek Rust CLI `C:\Users\mete\anaconda3\Lib\site-packages\openviking\bin\ov.exe --version` exit 0 ile **0.2.1** bildirdi. Bu iki sürüm farklılığı tek başına uyumsuzluk kanıtı değildir; çalışan server ile uçtan uca uyum henüz doğrulanmadı.

`C:\Users\mete\.openviking\ov.conf` şu depoyu seçiyor:

- Workspace: `C:/Users/mete/openviking_workspace_uxb`.
- Vektör deposu: bu workspace altındaki `vectordb/context`.
- Kaynak ağacı: `viking/default/resources`.
- Embedding: yerel Ollama OpenAI uyumlu `http://localhost:11434/v1`, `all-minilm`, **384 boyut**. Anahtar içeriği raporlanmadı.
- `ovcli.conf` URL'si: `http://localhost:1933`.

Ollama model listesine salt okunur erişildi ve `all-minilm:latest` mevcut görüldü; embedding üretilmedi. Bu OpenViking deposu, ana UXB Chroma `nomic-embed-text` **768 boyutlu** indeksiyle ayrı bir depodur; bunların verileri/ayarları birleştirilmemelidir. Ayrıca eski `C:\Users\mete\openviking_workspace` deposu da mevcut; config onu seçmiyor. İkisi de korundu.

Gerçek kontroller: `127.0.0.1:1933/health`, `/healthz` ve `/openapi.json` bağlantı reddi verdi. Gerçek `ov status` exit 1 ile `http://localhost:1933/api/v1/observer/system` isteğinde network error verdi. Son TCP durum kontrolünde 1933 için **LISTEN yoktu**. `openviking-server.exe --version` bilgi komutu 15 saniyede zaman aşımına uğradı; servis başlatma parametresi verilmedi. Bu timeout, kendi başına bir crash nedeni veya kalıcı kurulum arızası olarak etiketlenemez.

Mevcut `...\tools\ai-stack\AIStack-ControlPanel.ps1:32–35` yalnız `Start-Process openviking-server -WindowStyle Minimized` çağırıyor. Açık config/interpreter yolu, kalıcı service yönetimi, stdout/stderr kaydı veya başlamanın ardından health kontrolü yok. Bu launcher'ın “process açıldı” demesi server'ın sağlıklı kaldığını kanıtlamaz. Şu anda HTTP daemon yoktur; geçmişte neden çıktığını açıklayan bir startup traceback bulunmadı. “Paket bozuk” veya “yanlış embedding modeli yüzünden durmuş” sonucu çıkarılmadı.

### Localhost yeniden başlatmanın somut sınırı

Mevcut kurulumdaki açık komut yolu, **henüz çalıştırılmamış** olarak:

```text
C:\Users\mete\anaconda3\Scripts\openviking-server.exe --host 127.0.0.1 --port 1933 --workers 1 --config C:\Users\mete\.openviking\ov.conf
```

Config ve server kaynağı bu parametreleri destekliyor; mevcut workspace yukarıdaki UXB deposu olur. Fakat bu işlem salt okunur değildir: `openviking/server/app.py:61–66` hizmeti oluşturur/initialize eder; `service/core.py:110–141` AGFS, DB ve queue'ları açar. `storage/queuefs/queue_manager.py:126–144` embedding/semantic queue'larını kurup worker'ları başlatır. Eski bekleyen işlerin bulunmadığı veya hiçbir model/DB işlemi başlamayacağı henüz doğrulanmadı. Bu nedenle yalnız localhost seçmek yeterli “DB'ye dokunmadan health” garantisi vermez. Yeniden başlatma öncesinde kullanılan workspace, queue durumu, worker/concurrency ve log hedefi ana ajan tarafından ayrıca değerlendirilmelidir. Servis veya queue bu turda başlatılmadı.

## 3. OpenViking MCP köprüsü — tam yol ve I/O kanıtı

Bu köprü **özel JavaScript** dosyasıdır; Python köprüsü değildir:

`C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\openviking-mcp-bridge\server.js`

Orijinal SHA256: **`a6084f24d4f206ae3bdacea62741d3ddb4d1bcfff90514fe270fdd970a565a22`**.

Host launcher `C:\Users\mete\.local\bin\openviking-mcp.cmd`, satır 2:

```text
"C:\Program Files\nodejs\node.exe" "C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\openviking-mcp-bridge\server.js"
```

Codex `mcp_servers.openviking` bu `.cmd` yolunu, boş argüman listesi ve ek environment ataması olmadan etkin gösteriyor. Launcher SHA256: `812eb82ece2179567142e36707e27415d466993404b905958eca372a6e12a0cd`. Köprünün `runOv` fonksiyonu satır 21–33'te `execFileAsync("ov", args, ...)` ile PATH üzerindeki CLI'yi çağırır; doğrudan HTTP backend veya model barındırmaz.

Kaynak düzeyinde şu protokol farkı bulundu:

| Dosya / satır | Gerçek davranış |
|---|---|
| Özel bridge `server.js:7–10` | `writeMessage`, `Content-Length: ...\r\n\r\n<JSON>` yazar |
| Özel bridge `server.js:159–176` | `processBuffer`, girişte aynı Content-Length başlığını bekler |
| Özel bridge `server.js:195` | `initialize` yanıtı yalnız bu eski framing çözüldükten sonra üretilebilir |
| Kurulu MCP SDK `stdio.js:9–19` | `readMessage`, `\n` ile sonlanan JSON satırını okur |
| Kurulu MCP SDK `stdio.js:28–29` | `serializeMessage`, `JSON.stringify(message) + '\n'` yazar |

Karşılaştırılan kurulu SDK dosyası:

`C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\ai-stack\gitnexus-runtime\node_modules\@modelcontextprotocol\sdk\dist\esm\shared\stdio.js`

SDK dosya SHA256: `623597232e07a70f5c1a5976cb70363e266c373a0a77d64a4482b6a1334a2bb7`.

Standart newline JSON istemcisi bu özel köprüye initialize gönderdiğinde, köprü Content-Length başlığı bekler; köprünün ürettiği Content-Length satırı da newline JSON okuyucusu için JSON değildir. Bu somut uyumsuzluk aşağıdaki izole SDK denemesinde yeniden üretildi. Host'un bu oturumdaki asıl initialize hata günlüğü elde olmadığı için diğer host başlangıç koşulları hakkında genelleme yapılmadı.

Üçüncü parti SDK patch'i önerilmiyor ve yapılmadı. Ana ajan JS kopyası için de açık görev verdi: yalnız giriş/çıkış framing fonksiyonları kanıt klasöründeki kopyada newline JSON'a uyarlandı. HTTP backend kapalıyken framing düzelse bile `status/find/ls` gibi backend araçlarının ayrıca başarısız olabileceği unutulmamalıdır.

Köprü, launcher ve karşılaştırılan SDK **UXB reposunun dışındadır**. Bekçinin üretim parmak izi alanı `src/include/libsx/compiler/native/runtime_ext` kökleridir; bu dış dosyalar 1195 kaynaklı üretim fingerprint'ine girmez. İleride özel köprü değişirse ayrı SHA/deployment kaydı gerekir; compiler source pin'inin bunu kapsadığı varsayılmamalıdır.

### İzole standart MCP denemesi — 4/4

Mevcut kurulu MCP SDK **1.27.1** istemcisi kullanıldı; paket kurulmadı/değiştirilmedi. `openviking_bridge_probe/server_original.mjs`, orijinal JS dosyasının aynı byte/SHA256 kopyasıdır. `server_ndjson.mjs` yalnız `writeMessage` ve `processBuffer` fonksiyonlarında farklıdır; bu ikisi dışındaki kodun eşitliği ayrıca kontrol edildi. Yöntem yönlendirmeleri, araç tanımları, JSON-RPC result/error/id mantığı değiştirilmedi.

| Deneme | Gerçek sonuç |
|---|---|
| Orijinal Content-Length kopyası + standart SDK newline istemcisi | Beklenen başarısızlık yeniden üretildi: initialize timeout, MCP `-32001`, RX boş |
| NDJSON kopyası + aynı SDK | Initialize ve tools/list başarılı; altı araç metadata'sı alındı |
| NDJSON kopyası + SDK, parçalı input / CRLF / boş satırlar | Initialize ve tools/list başarılı; altı araç metadata'sı alındı |
| Byte byte input, CRLF/boş satır, sayısal `0` ve Unicode string `istek-İ-ç` id'leri | İki yanıt doğru id ve method sonucuyla geldi; tools/list altı araç verdi |

Son sınır denemesi yalnız RPC id/UTF-8 doğruluğu için ham initialize/list mesajları kullanır; ilk üçü gerçek SDK istemcisidir. SDK'nın otomatik `notifications/initialized` mesajı dışında yalnız `initialize` ve `tools/list` gönderildi; **tools/call yok**. Köprü stdout'u yalnız protokol mesajlarıydı; stderr dört vakada da boştu. Çocuk PATH'i System32 ile sınırlandı; `ov` backend komutu çalıştırılmadı. Deneme yalnız kendi child süreçlerini kapattı.

Adapter SHA256: `3d8c297e95f350f1a78d008a39030c6b30525faadae67f67cb20e410603aecb9`. Probe SHA256: `98ae54d1881f2cad8908b345eb261fa38faa5ee9c5e0baff859a895ae649aacc`. Orijinal bridge'in deneme sonu hash'i hâlâ `a6084f24d4f206ae3bdacea62741d3ddb4d1bcfff90514fe270fdd970a565a22`; orijinale deployment yapılmadı. Kanıtlar `openviking_bridge_probe/protocol_results.json` (TX/RX/byte chunk'ları), `ISOLATION.json`, `adapter.diff` ve üç izole `.mjs` dosyasıdır. Bu klasör de `doc/tasarim` altında olduğundan üretim fingerprint'ine girmez.

## 4. Yeni küçük backend workspace'i — yalnız kaynak incelemesi

Eski workspace/queue'yu açmadan **ayrı bir health denemesi tasarlanabilir**, fakat bu turda servis veya çalışma alanı oluşturulmadı. Mevcut konfigürasyon sınıfları şu açık ayrımı destekliyor:

1. Gelecekte kullanılacak config kopyasında `storage.workspace`, eski iki OpenViking deposundan farklı, yeni ve mutlak bir dizin olmalı; örneğin UXB `build` altında ayrı bir probe dizini. `storage_config.py:49–60` bu alanla AGFS/vectordb yollarını yeniden türetiyor. Bu sınıfı yalnız doğrulama amacıyla instantiate etmek bile `mkdir` yapabildiği için bu turda çağrılmadı.
2. `storage.agfs.mode="binding-client"`, `storage.agfs.backend="local"` ve `storage.vectordb.backend="local"` açık seçilebilir; kurulu Windows binding DLL mevcuttur. Böylece başka bir AGFS HTTP portunu/eskiden kalan servisi yeniden kullanmaya gerek kalmaz. Fresh workspace kendi `viking` ve `vectordb` alanlarını oluşturur; eski dizinler config'e alınmamalıdır.
3. Server `127.0.0.1:1933`, tek worker; config kopyasında `embedding.max_concurrent=1`, `vlm.max_concurrent=1` seçilebilir. Embedding aynı yerel `all-minilm` / 384 boyut / `http://127.0.0.1:11434/v1` olur. Bu, ana Chroma'nın 768 boyutlu kaydını açmak veya dönüştürmek değildir.
4. Launcher'a açık `--config <yeni-kopya>` verilmelidir. İstemciyi global ayarı değiştirmeden yeni `ovcli.conf` kopyasına yöneltmek için kurulu kaynakta `OPENVIKING_CLI_CONFIG_FILE` destekleniyor. Health endpoint `/health`; CLI status `/api/v1/observer/system`; tek doküman arama endpoint'i `/api/v1/search/find`.

**Tek doküman semantik sorgusu için önemli somut sınır:** mevcut `ov add-resource --help` çıkışı `--no-index` veya `--no-semantic` seçeneği sunmuyor. HTTP `AddResourceRequest` (`server/routers/resources.py:23–42`) da `build_index/summarize` alanlarını dışarı açmıyor. İç `ResourceService.add_resource` varsayılanı `build_index=True`; `utils/resource_processor.py:195–223` bu durumda `summarize=False` olsa bile Summarizer'a gider. Bu yüzden yalnız embedding ayarını kopyalayıp “LLM çağrısı olmadan tek doküman index+find kesin çalışır” denemez. Başarı yanıtındaki olası auto-index warning'i gerçek arama başarısı sayılmamalıdır.

Yeni boş workspace ile health, eski pending queue'ları taşımaz; ancak servis kendi boş worker/DB metadata'sını kurar. Doküman için semantik adım gerekirse, gelecekte yalnız loopback API base kullanan, zaten kurulu çok küçük yerel model (örneğin model listesinde görülen `smollm:360m`) ayrıca açık VLM config'iyle seçilebilir. VLM sınıfı `provider/model/api_base/max_concurrent/max_retries` alanlarını destekler; geçerli yerel ayarla tek worker ve tekrar sınırı konabilir. Bu bir mevcut çalışma kanıtı veya yapılmış model çağrısı değildir; token/timeout sınırları sağlayıcıda ayrıca doğrulanmadan kesin maliyet/süre iddiası yapılmaz. Ücretli/uzak endpoint kullanılmasına gerek yoktur. Sıfır LLM şartı korunacaksa mevcut CLI ile index+find desteği bu incelemeyle kanıtlanmış değildir; yalnız health ve ayrı filesystem okuması başka kabullerdir.

Bu backend planı için yeni workspace, config kopyası veya test dokümanı oluşturulmadı; servis, queue veya model çalıştırılmadı. Önce ana ajan değerlendirecek; taşıma/silme/force-rebuild önerilmiyor.

## Sonraki çalışma sınırı

Ana RAG/guard hattı için bu iki yardımcıya zorunlu otomatik bağ kurulmuş görünmüyor; watcher'ın mevcut işi kaynak paketi, cloud hazırlığı ve Chroma aşamalarına ayrıdır. GitNexus'un tarihli grafiği salt başvuru, OpenViking ise şu anda kapalı/bağlantısı doğrulanmamış yardımcıdır. İkisinin bulunması veya config kaydı, ana RAG'nin güncel olduğu kanıtı değildir; ana RAG'nin çalışması da bu yardımcıları kendiliğinden yenilemez.

Bu incelemede yeni paket/CLI kurulmadı; `npx ...@latest`, `analyze --force`, register-only, OpenViking server/queue start veya veri ekleme komutu çalıştırılmadı. Full72, manuel cloud hazırlığı, compiler kaynak sahibi ve çalışan RAG guard süreçleri değiştirilmedi. Yeni izin/kurulum/onay akışı eklenmedi; bulgular ana ajanın sonraki dar uygulama kararına sunuldu.

## 17 Kasım 2026 — Sonraki dar köprü uygulaması

Ana ajan, izole deneyden sonra aynı NDJSON transport düzeltmesini aşağıdaki **gerçek deployment dosyasına** uyguladı:

`C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\openviking-mcp-bridge\server.js`

Eski dosya `.patch_backup/openviking_bridge_20261117/server.js` altında korundu; yedek kimliği ve tam yolu `openviking_bridge_probe/BACKUP.json` içindedir. Eski SHA256 `a6084f24d4f206ae3bdacea62741d3ddb4d1bcfff90514fe270fdd970a565a22`; yeni deployment SHA256 **`3d8c297e95f350f1a78d008a39030c6b30525faadae67f67cb20e410603aecb9`** ve izole adapter ile aynıdır.

Ana ajanın `openviking_bridge_probe/DEPLOYED_TRANSPORT.json` kanıtına göre `node --check` geçti; gerçek deployment dosyası mevcut SDK istemcisiyle initialize + tools/list denemesinde **altı araç** döndürdü. Bu ölçüm yalnız izole kopyaya değil, artık deployment dosyasına aittir. Üçüncü parti SDK değiştirilmedi; backend çağrısı **0**, backend başlatılması **false**, host registration doğrulaması **false**.

Dolayısıyla güncel durum **“özel MCP transport düzeltmesi uygulandı ve dosya üzerinden doğrulandı”**dır. OpenViking HTTP backend hâlâ **OFF**; masaüstü/Codex host'unun yeniden bağlandığı veya bu oturumda yeni araç listesini sunduğu kanıtlanmadı. `status/find/addResource` gibi backend işlemleri çalışmış sayılmaz. Canlı host bağlantısı, boş workspace/backend health ve gerçek retrieval kabulleri ayrı açık adımlardır.

Bu eki yazan alt görev yeni servis, indeks, model veya MCP çağrısı yapmadı; ortak donmuş belgeleri veya üretim kaynaklarını değiştirmedi. Yukarıdaki önceki deney bulguları tarihçe olarak korundu.
