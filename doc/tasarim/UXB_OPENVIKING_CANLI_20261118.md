# OpenViking: çalışan yerel servis ve sorgu kanıtı

18 Kasım 2026. Mevcut kurulum yeniden başlatıldı; yeni AI ortamı veya model kurulmadı. Compiler kaynakları, runtime, compiler testleri ve root'un derleme süreçleri değiştirilmedi.

**Sonraki kontrollü güncelleme:** Aşağıdaki ilk servis onarımı aşamasından sonra yalnız 965.740 baytlık, SHA manifestli v1 delta yeni URI'ye eklendi. Ayrıntı en sondaki “Kontrollü v1 delta” bölümündedir. Tam depo yenilenmedi; sonraki yetkili JS geliştirmeleri nedeniyle bu v1 bütün canlı ağacın son hali diye gösterilmez.

**Önceki dar kaynak güncellemesi:** Sonraki JS freeze'ine ait 725.261 baytlık v2 delta da ayrı URI'ye alındı. Dört JS kaynak ve değişmemiş helper için alım/sorgu/son kontrol hash farkı0; `internalFunctions` ve `resolveUserRoutine` gövdesi gerçekten getirildi. Runtime testi geçtiği bu retrieval sonucundan çıkarılmaz.

**Son kabul: v3/c4 kaynak snapshot'ı.** Yeni510.796bayt delta41/41işlemle ayrıURI'ye alındı; CFFI931 ve JSONbridge3a7 gövdeleri gerçek scopedquery ile getirildi. `LATEST_RESOURCE.json` güncel adresi ve v1/v2/v3 içindeki11canlıSHAeşleşen kaynak eşlemesini verir. Son bölümde sourcequery/runtimeproof ayrımı ve final hashler vardır. Bundan sonra rapor değişti diye sonsuz delta yenilemesi yapılmadı.

**En yeni kabul: v4/6370 ve ayrı güncel yorum eki.** Değişmez V4paketi29/29, küçük yorum eki3/3 işlemle alındı. `declaredResultType`/`declared_type`, bridge'in koruma ataması ve erken TypeIsKnown dönüşü gerçekten getirildi. Güncel bridge kaynağı7dd için lookup ayrı açıklama URI'sine gider; `runtimeTestedExactSha=false`, test edilmiş7c0/6370referansı korunur. Son kaynak haritası13dosyada canlıSHA ile eşleşir. Ürün importer/layout/record yürütmesi bu kabulün kapsamında değildir.

## İlk servis onarımının ölçümü

| Ölçüm | Gerçek sonuç |
|---|---|
| Başlangıç | localhost:1933 bağlantı hatası; dinleyici yok |
| HTTP servis | PID31496, yalnız 127.0.0.1:1933, 1 worker |
| `/health` ve observer/system | HTTP200; `status:ok`, sistem sağlıklı |
| Vektör deposu | context: 1 indeks, 5719 vektör, OK |
| Kuyruk | embedding/semantic pending0, in-progress0, processed0, errors0 |
| Gerçek MCP erişimi | status, ls, tek kelimeli find, grep yanıt verdi |
| Düzeltilmiş gerçek bridge / SDK | initialize ve 6 araç; status, ls, çok kelimeli find/topk3, grep, tree: 5/5 geçti |
| Kaynak tazeliği | Mevcut resource'lar 5–6 Kasım tarihli; bugünkü compiler kapsamı güncel sayılmaz |

Anlamlı sorgu `S-722 FINALLY RETURN STRING sahiplik` üç kaynak döndürdü. İlk sonuç `viking://resources/kasa_uxb_tasarimlar/IMALAT-17-S722-DIM-STRING/...` içindeki BSS17/S-030-A notuydu. Aynı resource içinde `STRING` grep'i gerçek X64EmitDimStmt, snapshot ve RAM açıklamalarını getirdi. Bu, yalnız kurulumun varlığının kontrolü değildir; mevcut veriden gerçek retrieval yapıldı. Eski notların doğruluk/güncellik onayı değildir.

## Gerçekten düzeltilen iki bridge uyumsuzluğu

Mevcut özel bridge `C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\openviking-mcp-bridge\server.js` PATH üzerindeki Python `ov.exe` sarıcısını çağırıyordu. Windows sarıcısı çok kelimeli sorgunun argüman sınırlarını kaybediyor, Rust CLI `unexpected argument 'FINALLY'` diyordu. Ayrıca bridge'in gönderdiği `--topk` kurulu CLI0.2.1'de yok; gerçek seçenek `--node-limit`.

Bridge Windows'ta zaten kurulu olan `anaconda3/Lib/site-packages/openviking/bin/ov.exe` native CLI'sini doğrudan çağıracak şekilde düzeltildi. Ortamda `OPENVIKING_CLI` verilirse o açık yol kullanılır; diğer ortamlarda eski `ov` fallback'i korunur. topk parametresi `--node-limit` seçeneğine çevrildi. Yeni harici paket yüklenmedi.

Önceki bridge SHA256: `3d8c297e95f350f1a78d008a39030c6b30525faadae67f67cb20e410603aecb9`.
Yeni SHA256: `1c70afb5cf04f74a9649622ce1eae0322ff6269e627ba5554039f79cc37ceb3e`.

Codex host'un önceden yüklemiş olduğu bridge sürecinin bu son değişikliği yeniden yüklediği **doğrulanmadı**. Onun tek kelimeli sorgusu çalışıyor. Düzeltilmiş dosya bağımsız, kurulu MCP SDK istemcisiyle gerçek backend üzerinde 5/5 doğrulandı; çok kelimeli sorgu/topk düzeltmesinin açık host bağlantısında kullanılması yeniden MCP bağlantısı gerektirebilir. İstemci SDK'sı yamalanmadı.

## Yedek, başlatma ve kanıtlar

Servis başlatılmadan önce seçili `C:\Users\mete\openviking_workspace_uxb` deposunun **5744 dosyası, 40.032.291 baytı** `.patch_backup/openviking_20261118_prestart/workspace` altında korundu. Her dosyanın kaynak/yedek SHA256'sı eşleşti. Configler ve eski bridge de bu kökte korundu; kimlik bilgilerinin içeriği raporlanmadı. Orijinal depo silinmedi veya yeniden yaratılmadı. Manifest SHA256: `7b43bc00a689a27c956b2466c2ddf6ab79aa6dab8e8f9f5a34172b8d91ccfe08`.

Başlatma mevcut Python ile `-m openviking.server.bootstrap --host 127.0.0.1 --port 1933 --workers 1 --config C:\Users\mete\.openviking\ov.conf` argümanlarıyla yapıldı. Windows penceresi gizlidir; stdout/stderr kalıcı dosyalara yönlendirilmiştir. Python `-m` bootstrap için runpy uyarısı yazdı; ardından application startup tamamlandı, gerçek HTTP ve sorgu geçti. Servis loopback üzerindedir. Mevcut config yerel Ollama/all-minilm384 kullanır; VLM sağlayıcısı yapılandırılmamıştır. Ücretli API, model eğitimi veya yeni resource ingestion yapılmadı.

Kanıtlar aynı klasörde:

- `UXB_OPENVIKING_20261118_KANIT/START.json`: gerçek süreç ve log yolları.
- `.../HEALTH.json`: başlangıç sırasında henüz hazır olmayan servis denemeleri; başarısız ara kayıt korunur.
- `.../LIVE_HTTP.json`: son HTTP200, yedek/bridge hashleri ve kapsam; SHA256 `7c365755d388f362a7cbbc0e362444df4d3f72dfb34856bce6de71432df7f3f3`.
- `.../BRIDGE_LIVE.json`: kurulu SDK ve gerçek bridge üzerinden 5 canlı çağrının ham sonuçları.
- `.../server.stdout.log`, `.../server.stderr.log`: başlangıç ve erişim günlüğü.
- `tests/openviking_20261118/probe.mjs`: tekrar kullanılabilir salt-okunur operasyonel kabul.

## Sonraki güvenli kaynak yenilemesi

Root compiler değişikliklerini bitirip kaynak manifestini sabitledikten sonra, **o manifestten üretilmiş doğrulanmış staging** yeni bir resource adıyla eklenmeli; eski resource veya vektör DB silinmemeli. Uygulanabilir native CLI komut biçimi:

```powershell
& 'C:\Users\mete\anaconda3\Lib\site-packages\openviking\bin\ov.exe' add-resource '<hash-dogrulanmis-staging-klasoru>' --to 'viking://resources/uxb_verified_20261118_<kaynak-sha-ilk12>' --include '*.md,*.txt' --wait --timeout 900
```

Buradaki staging ve SHA yer tutucudur; henüz bu komut çalıştırılmadı. `*.txt` kaynak paketleri özgün göreli yol, kaynak SHA ve sınırlarını korumalı; belgeler mevcut/hedef/kanıt durumunu ayırmalı. FreeBASIC için özel bir AST çözümleyici desteği iddia edilmez. Önce küçük bir güncel belge/paket, sonra queue0/errors0 ve yeni resource içinde grep/find kontrolü; ancak bundan sonra kalan paketler sırayla. Tam indeksleme compiler ölçümüyle aynı anda başlatılmadı. Eğitim verisi hazırlamak model ağırlığı eğitmek değildir.

## Kontrollü v1 delta — dondurulmuş kaynak gerçekten sorgulandı

Ana ajan onayıyla yalnız `tekdosyaklsoru/guncel_delta_20261118` paketi alındı. Tüm paket 965.740 bayt; 36 içerik girdisi, README dahil, ve provenans manifesti için **37 resource kökü** yeni `viking://resources/uxb_delta_20261118_b3308ee17e61` altında oluşturuldu. Eski kaynaklar değiştirilmedi veya silinmedi. README ilk dar kabulünden sonra kalan 36 giriş birer birer, her işlem tamamlanması beklenerek alındı; 36/36 CLI exit0 ve queue error0. Bu işlem compiler testi veya model ağırlığı eğitimi değildir.

Manifest SHA256 `252abb90f53d9cfe00b9f5542c26335170652daaccc14e54ada0d4a61ec7dc8d`; overlay fingerprint `b3308ee17e61d7ace0c4e94b7ccdff55fd54e738ea8fa6084d22474ecbd2b31b`; dondurulmuş kaynak fingerprint'i `d3a2b50374ce3518cef3cb446bc586f26d92c7898c8fe12cb9c7d4597f4b0455`. Alım öncesinde 36/36 paket SHA'sı ve 7/7 production dosyasının canlı SHA'sı eşleşti. Tarihli `BILGI_ARACLARI_CANLI_20261118.md` belgesine daha sonra ek yapılmış olduğu ayrıca kaydedildi; paket içindeki kopyası tarihli snapshot olarak alındı.

Gerçek sorgu üç ayrı şeyi gösterdi:

- Yeni URI'deki README/TRAINING_TRUTH kaynak SHA256 `832ac5d37e2b46dac1616d694c75baf6a19d0046d2fc538fd78ba3aaca454971` değerini döndürdü.
- Yalnız yeni `src__codegen__x64__mir_x64_codegen.fbs` URI'sinde `MIRX64StringTempLiveFromBlock` grep'i tanımı `mir_x64_codegen_11.md` satır83, çağrıyı `_18.md` satır49 olarak getirdi. Bunlar resource chunk satırlarıdır; özgün compiler dosyası satırı değildir.
- Aynı yeni kaynak içinde `branchIndex` grep'i `_12.md` satır6–15'te yeni branch hedefi ve `queue(tail) = branchIndex` kodunu döndürdü. Böylece yalnız eski ada rastlanmadı; yeni dal işleme gövdesi gerçekten getirildi. Çok kelimeli semantic find, aynı yeni helper URI'sinde üç chunk döndürdü. Tanım chunk'ını ilk üçe sıralamadığı için semantik sıralama kesin sembol çözümü diye sunulmaz; doğru sembol ve gövde kanıtı deterministic grep'tir.

Sorgular PATH'teki Python sarıcısı yerine kurulu native `openviking/bin/ov.exe` ile yapıldı; `--uri` yeni kaynakla sınırlandı. Host'un eski bridge bağlantısının yenilendiği hâlâ iddia edilmez.

Son sağlık: **5719 → 6194 vektör**, 475 embedding işlemi, pending/in-progress/error0, aktif transaction yok. 256 MiB disk rezervi her dosya öncesinde ve işlem sırasında denetlendi; kaydedilmiş en düşük boş alan yaklaşık4,7GB, rezerv ihlali yok. Yeni DB yedeği veya tam repo kopyası oluşturulmadı.

**Tazelik sınırı:** Root, production freeze'i gerçek CLI77a ve özel host ölçümü tamamlandıktan sonra kaldırdığını; kaynak sahibi Codex'in JS ctor/method/dtor dispatch düzeltmesine yetkili olarak başladığını bildirdi. Bu nedenle alım sonrası denetimde JS kaynaklarında yeni hash farkları görüldü. Bu yeni çalışma eski immutable77a kanıtını geçersiz yapmaz; v1 delta dondurulmuş tutarlı snapshot'tır. Helper832ac5 sorgu öncesi/sonrası ve son kontrolde aynıydı. Bütün canlı ağaç güncel diye PASS verilmedi; source owner'ın sonraki JS freeze'i gelince yalnız yeni küçük v2 delta ayrı URI'ye alınacak. v1'e yazılmayacak.

Ham kayıtlar `UXB_OPENVIKING_20261118_KANIT` altında:

| Kayıt | SHA256 / sonuç |
|---|---|
| `DELTA_PREFLIGHT.json` | paket36/36, başlangıç production7/7 |
| `DELTA_SEED.json` | README dar alımı exit0 |
| `DELTA_INGEST.json` | `4c4d113c677f70a8116a560eae4bd479ac69f8adf0492408c2df4f8842b97c04` |
| `DELTA_HELPER_QUERY.json` | `dddbb5ae86bff4f225851d7c472c2f48c4f03b2bfb12175d14657fa04eca8cce` |
| `DELTA_FINAL.json` | `829cee21af25232d2bfe0949b06f1cb253c8a46f69e5f49b472974e00e4507c0`; frozen alım geçti, son canlı JS drift'i açık |

## Kontrollü v2 — yeni JS dispatch kaynağı ve aynı helper

Root'un sonraki kaynak freeze'i `a3e0909a4a51d48f5baa846aa4784853dba9c4bdf240b3889a0c48174977b9cc` için yalnız **725.261 baytlık** `tekdosyaklsoru/guncel_delta_20261118_v2` paketi alındı. Kaynak manifesti1223girdi kapsamını açıkça bildirir; v1'deki eski1219etiketi v2 doğruluk notunda düzeltilir. Buradaki retrieval denetimi bütün1223dosyayı indekslediği anlamına gelmez: yeni4JSdosyası, değişmemiş helper ve seçili tarihli plan/test/kanıt girdileridir.

Yeni URI: `viking://resources/uxb_delta_20261118_v2_ada9d54baad9`.

Manifest SHA256 `9b17f4034b71637d3a47d3c8999c3a0e92823d1589f8f76441782b96c568b789`; overlay fingerprint `ada9d54baad907c6e608b00505fb68462eef40b1b7d07cec89818816347ed552`. Başlangıçta32/32payloadSHA ve bütün canlı origin dosyaları eşleşti. Kaynak5lisi (4JS+helper) her alım öncesi ve finalde yeniden eşleşti; sorgu boyunca hash farkı0. V1manifesti değişmedi; v1URI'ye yazılmadı.

32içerik+provenans manifesti için **33/33 işlem exit0**, queueerror0. İşlemler sırayla `--wait` ile beklendi. Vektör sayısı6194→6538 (+344); pending/in-progress/errors0, aktif transaction yok. VLMtokenkullanımı yok; yerel all-minilm embedding kullanıldı. 256MiB rezerv korunarak en düşük kayıtlı boş alan3.914.272.768bayt oldu. Servis yeniden başlatılmadı; yeni yedek/tam repo kopyası oluşturulmadı.

Kaynakla sınırlanmış gerçek sorgu sonuçları:

- `.../runtime__js__common__ux_runtime_core.js/ux_runtime_core_11.md` satır7–8: `globalObject.uxb.__internalFunctions` denetimi ve `const fn = globalObject.uxb.__internalFunctions[key]` getirildi.
- Aynı chunk satır5: `resolveUserRoutine(name, internal = false)`; satır20: constructor'ın `this.resolveUserRoutine(cur.ctor, internal)` kullanımı. `_13.md`/`_14.md` içinde method ve destructor çağrıları da gerçekgrep sonucundadır.
- `internal user routine dispatch constructor method destructor exception exported wrapper` semantik sorgusu, yalnız yeni JS URI'sinde tam ilgili `_11.md` ve `_14.md` chunk'larını ilk iki sonuç olarak döndürdü.
- Aynı v2URI'sindeki manifest/README helper832ac5 SHA'sını, helper resource'u yeni `branchIndex` gövdesini döndürdü.

Satırlar resource chunk satırlarıdır. Bu sonuç **kaynak imalatı doğru anlık görüntüden sorgulanabiliyor** demektir; yeni CLI/constructor/method/dtor programları çalıştı anlamına gelmez. V2 paketi yakalandığında productionacceptancepending olarak işaretlenmiştir; sonraki compiler çalışma kabulü ana test sahibinin ayrı kanıtıdır. Model ağırlığı eğitilmedi.

| V2 kanıtı | SHA256 |
|---|---|
| `DELTA_V2_PREFLIGHT.json` | paket32/32, başlangıç canlıorigin fark0 |
| `DELTA_V2_INGEST.json` | `bfd0190d4222b1bd8cf1a08e8190fb28605ffddbd838ad714eee80618e655994` |
| `DELTA_V2_SOURCE_QUERY.json` | `f94f292ca7e23af6e75e51855e215334915a1a66edbdad8c0a01582d97687464` |
| `DELTA_V2_FINAL.json` | `94f9c3bce7379ccc4e0fa30cf7f20ba22e040dc7d76292064638f249cd0791b8` |

## Eski host bridge bağlantısı — güvenli yeniden bağlanma sınırı

Açık host bağlantısında çok kelimeli find hâlâ eski sarıcının `unexpected argument branchIndex` hatasını verdi (`HOST_OLD_BRIDGE_PROBE.json`). Bu yüzden “reload doğrulanmadı” sınırı, son kontrolde **eski bağlantı henüz yenilenmemiş** olarak netleşmiştir. Diskteki düzeltilmiş bridge dosyası, bağımsız kurulu SDK bağlantısında5/5 çalışır; nativeCLI yeni v1/v2 kaynak sorgularını tamamlar. Host status/ls/tek kelimeli find/grep çalışması korunur.

Salt okunur denetimde mevcut araç envanterinde per-server yeniden bağlanma eylemi bulunmadı. Yerel `codex mcp --help` list/get/add/remove/login/logout/help komutlarını gösterdi. Özel bridge yalnız initialize/ping/tools/list/tools/call protokol yöntemlerini sunuyor. Altı aktif bridge süreci farklı parent'lara bağlı; körlemesine process sonlandırılmadı. İncelenen [resmî MCP belgesi](https://learn.chatgpt.com/docs/extend/mcp?surface=cli), masaüstü ayarlarında sunucuyu kaydettikten sonra Restart adımını anlatıyor; bu oturumdan çağrılabilecek güvenli per-server hot-reload API'si doğrulanamadı. Bu, hiçbir istemci arayüzünün reconnect sunmadığı iddiası değildir.

Ana ajanın talimatıyla Codex/diğerLLM/bridge/servis yeniden başlatılmadı, config veya Pythonpaketi/ov.exe yamalanmadı. `HOST_RECONNECT_AUDIT.json` bu salt-okunur denetimi kaydeder. Mevcut çalışma sırasında doğru, kanıtlanmış yol nativeCLI ve kaynak URI'sine sınırlı sorgudur.

## Son v3 kabulü — CFFI ömrü ve function.return_type metadata'sı

Root'un c4 kaynak freeze'i için yalnız `tekdosyaklsoru/guncel_delta_20261118_v3` alındı:510.796bayt,40içerik+manifest için **41/41 CLI exit0**, queueerror0. YeniURI `viking://resources/uxb_delta_20261118_v3_724dae61b0af`. Kaynak fingerprint'i `c4cae1f523fbe072a2db3134096940a56420d0dc2385649ded0b513287bf48c4`, manifestSHA `e8f6e7de447c53db101db37b3d8b031b2898890265c834defe687a085d1faabf`. Tam1223kaynağın yeniden indekslenmesi yapılmadı;1223sayısı bağlı compiler snapshot kapsamıdır.

Değişen CFFI kaynağı `runtime_ext/uxffi/uxffi.c` SHA93126aa8... ve `semantic_to_canonical_mir_bridge.fbs` SHA3a7ee364... ile değişmemiş FFIheader alım öncesi/sonrası ve sorgu boyunca eşleşti. V1/V2 üzerine yazılmadı. Katmanlı kaynak haritası v1/v2/v3 içinden en yeni kopyayı seçerek11dosyada canlıSHA eşleşmesini tekrar doğruladı; helper832 ve dört JS kaynağı da aynıdır.

Gerçek kaynak sorgusu sonuçları:

- CFFI resource'unda `uint8_t live`, `pins == 0 && !live`, aktif çağrı varsa detach işlemini durduran `active_calls != 0` ve `finish_deferred_unload` tanımı/çağrıları getirildi. Scoped semantik arama doğru deferred-unload chunk2/5'i döndürdü.
- JSONbridge resource'unda `return_type` alanının `r.functions(fi).returnType` üzerinden yazılması gerçekgrep ile `_10.md` satır39'da getirildi. Bu chunk satırıdır; özgün dosya satırı değildir. Genel semantik sıralamanın ilk sonucunu kesin JSONwriter yeri diye göstermiyoruz; exactgrep ayrı kanıttır.
- Yerel nativeCLI ve açık `--uri` kullanıldı; host'un eski çok kelimeli bridge bağlantısı yenilenmedi.

Son servis ölçümü **6827vektör** (v2sonrasına+289), pending/in-progress/error0, aktif transaction yok. Alım sırasında en düşük kaydedilmiş boş alan3.812.945.920bayt;256MiB rezerv ihlali yok. Modelağırlığı eğitimi, ücretli sağlayıcı, servis/LLM yeniden başlatma ve yeni büyük yedek/kopya yok.

### Kaynak sorgusu ile çalışma kanıtı farklı kayıtlardır

V3, root'un gerçek çalışma kanıtlarını da tarihli/hashli belge olarak içerir; bu alt görev onları yeniden çalıştırmadı:

- `P13C_FFI_BITIS_DOGRULAMA.json` SHA `31ab2cfe4c0f56fcc81155bc707bde37931f9a140ae10dc43244424fee0ea905`: aynı kaynaklı pairedprobe6/6, ABI6/6, compilerCLI6/6; normal DLL'nin tek başına ledger ölçümü **5PASS+1INCONCLUSIVE** olarak korunur. Sayaçsız normal test6/6 diye değiştirilmez.
- `S227_METADATA_BITIS_DOGRULAMA.json` SHA `dab1719471457906a7eca9c197c7fb4b3cb7d6dd92dbcfa99861b11796167893`: metadata12/12 ve guard12/12; compiler09bf7292.../sourcec4. Guard6recordret reddi+6gerçek scalar yürütmedir. **Record FUNCTION dönüşü desteklenmiyor; semantic fail-closed engeli sürüyor.**
- Eski8/12 metadata sonucu, Echo/ECHO testadı hatasının revizyonkanıtı, eski exactda1runner ve düzeltilmiş395runner V3'te ayrı tutulur. Compilerprebuild test kimlikleri geriye dönük değiştirilmez.

Root sonradan eğitim notuna13.maddeyi ve kapanış raporunu ekledi. Paket manifest anındaki tutarlı tarihlisnapshot olarak korunur; son denetimdeki3rapor/izleme değişikliği `DELTA_V3_FINAL.json` içinde ayrı listelendi. Production/source hashleri aynı kaldı. Bu sonraki metin ekleri yüzünden paket tekrar üretilmedi veya sonsuz yenidenindeksleme yapılmadı.

| Son dosya | SHA256 |
|---|---|
| `DELTA_V3_INGEST.json` | `cb550173fa74b35b88d4b74349ef315d51e56f763a1c1ea75aa8861639d6c40c` |
| `DELTA_V3_SOURCE_QUERY.json` | `8ecc8710aeaa04a5cac397674b0aff4f2ce3495518346b979cb9a765369617c6` |
| `DELTA_V3_FINAL.json` | `5923f6ed343fdfb054b9615603e87fe42584b3baa4f8edaef41c4af45f0877b8` |
| `LATEST_RESOURCE_V3_C4.json` — önceki pointer'ın korunmuş kopyası | `a3e51dd9901fd277b0f3a0da9cb38d2ecc093bdeacadcd1c1ba9ed70d3750d40` |

Bu dosyalar `doc/tasarim/UXB_OPENVIKING_20261118_KANIT` altındadır. `LATEST_RESOURCE.json` en son sourcefingerprint/URI'yi ve önceki kaynakların yerini gösterir; global model veya bütün dil özelliği kabulü değildir. Genel S-030 kapanışının kapsamını ana ajan kendi plan/kanıt kaydında belirler.

## V4 ve güncel açıklama eki — son operasyonel kapanış

V4snapshot423.474bayt,28içerik+manifest için29/29exit0 ile `viking://resources/uxb_delta_20261118_v4_22d6ed91a3e5` URI'sine alındı. Manifest `07333bac280d88dcfe32b31c911104da46a7f0af7785714ab07118fc5bf82fe2` değişmedi. Üç üretim kaynağı root'un `FROZEN_SOURCE_CHANGED_FILES` altındaki6370testsnapshot byte'larıyla eşleşti. Root'un sonraki iki takip/rapor eklemesi tarihli snapshot sınırı olarak kaydedildi; paket yeniden üretilmedi.

Root ölçümden sonra yalnız bridge açıklama yorumunu düzeltti: eski7c0→güncel7dd. Boş olmayan, tam satır yorum olmayan satırlar aynı sırada eşleşti; ham diff saklandı. Güncel yorum gövdesinin eski geniş ifadeyi taşımaması için küçük ayrı ek alındı: `viking://resources/uxb_comment_clarification_20261118_7dd25b02ba6a`. Bu3resource güncel bridge40KB, datedaçıklama ve comment-onlydiffkanıtıdır. Eski V1/V2/V3/V4 üzerine yazılmadı.

Gerçek scopedgrep:

- V4instruction: `declaredResultType As String` ve factory'nin `ins.declaredResultType = resultTypeText` satırları.
- V4writer: JSON `declared_type` alanının `ins.declaredResultType` üzerinden yazılması.
- **Güncel7dd açıklama URI'si:** bridge'in `outInst.declaredResultType = declaredResultType` ataması, `If UXBMIRStep4TypeIsKnown(canonicalType) <> 0 Then Return canonicalType` erken dönüşü ve `bare tags (Point/TPoint) can retain their extension-name carrier` açıklaması.
- EkREADME: `runtimeTestedExactSha: false`. V4testkanıtı: `productCanonicalImporterFound: false` ve barePoint→POINT gözlemi.

Semantik arama güncel kaynakta cevap verdi; ilkiki sonuç kesin helper/yorum yeri olarak sunulmaz. Yukarıdaki kaynak satırlarının kanıtı deterministicgrep'tir. S227Arootkanıtı9dcd7a19... externalJSONparse dahil8/8metadataexport, düzeltilmişCLI12/12 ve guard12/12 ölçümünü tarihler. Kayıt layout'u, ürün canonicalimporter'ı, ürün import-roundtrip'i ve recordRETURN yürütmesi yapılmış sayılmaz. `TYPE_Point` yalnız sentetik metadata etiket yoludur; yeni dil sözdizimi değildir.

`LATEST_RESOURCE.json` V4testsnapshot fingerprint'i6370'yi, ayrı güncel yorum ekiURI'sini ve13dosyanın en yeni kaynak adresini içerir. Bridge lookup7dd'ye yönlenir; `runtimeTestedExactSha=false`, `testedSourceSha256=7c0...` ve test edilmiş V4kaynağının URI'si açık tutulur.7dd'ye eski executablekabulü veya6370tam-bytefingerprint'i aktarılmaz. V3pointer'ın eski byte'ları `LATEST_RESOURCE_V3_C4.json` içinde korundu.

Son servis:7084vektör, pending/in-progress/errors0, aktif transaction yok. V4/ek için32alımın tamamı başarılı; minimumkayıtlıboşalan3.701.125.120bayt,256MiBrezerv korundu. Compilerderleme/testi, modelağırlığıeğitimi, tamyenidenindeksleme ve servis/LLM/hostrestart yapılmadı. Eskihostbridge çokkelimelifind sınırlaması sürer; kurulu nativeCLI scopedlookup çalışır. Aktifingest işi yoktur.

| Son V4 kanıtı | SHA256 |
|---|---|
| `DELTA_V4_FINAL.json` | `50d265bfeafc13df655b46f53dfe1a386347bd0ba8697795ddc23ce69e93b33e` |
| `DELTA_V4_SOURCE_QUERY.json` | `748049a738cac05ed763b7bbd70a425f9ff04581e4c8332afa3630b4609c2fa0` |
| `DELTA_V4_INGEST.json` | `9f4df6215f83155e2f7e68f900eff3adb337569ec3a84fcb7945908ae9ff6a4b` |
| `COMMENT_ADDON_INGEST.json` | `72d0a7d309fba69e113c6373063b3a1019d09a556651c106dd0674643c62babc` |
| `LATEST_RESOURCE.json` | `d7de1484111d75e6634c0622e6720029eba42bc2e9d837ac9be5b72d4bc30a1a` |
