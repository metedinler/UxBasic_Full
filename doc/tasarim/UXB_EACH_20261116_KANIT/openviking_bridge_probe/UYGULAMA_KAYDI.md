# OpenViking köprüsü — uygulanmış dar düzeltme

17 Kasım 2026. Son kapsam daraltmasından önce tamamlanan değişikliğin kaydıdır. Yeni servis, indeks veya model işi başlatılmaz.

Değişen gerçek dosya: `C:\Users\mete\Zotero\chlorellaOS_migrated\chlorellaOS_20260222_221441\tools\openviking-mcp-bridge\server.js`.

Yedek: `C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\.patch_backup\openviking_bridge_20261117\server.js`. Önceki SHA256: `a6084f24d4f206ae3bdacea62741d3ddb4d1bcfff90514fe270fdd970a565a22`. Uygulanan SHA256: `3d8c297e95f350f1a78d008a39030c6b30525faadae67f67cb20e410603aecb9`.

Sorun: özel köprü Content-Length başlıklı mesaj bekliyor/yazıyordu; kurulu standart MCP istemcisi satır sonlu JSON kullanıyor. Bu yüzden initialize zaman aşımına uğruyordu. Yalnız `writeMessage` ve `processBuffer` değişti. Araç şemaları ve yöntem yönlendirmeleri korundu. Gerçek dosyanın hash'i dört izole denemeden geçen adapter ile aynıdır; `DEPLOYED_ACTUAL.diff` gerçek yedek–deployment farkını içerir.

Gerçek deployment dosyasına kurulu SDK ile initialize ve tools/list gönderildi: **PASS, altı araç**. Ham kayıt: `DEPLOYED_TRANSPORT.json`; ek doğrulama: `UYGULAMA_KAYDI.json`. Backend çağrısı sıfırdır. Backend kapalıdır; Codex host yeniden bağlantısı kanıtlanmamıştır. Bu test, OpenViking semantik aramasının çalıştığını göstermez.

Bridge uygulamasında UXB üretim kaynağına veya başka dış proje dosyasına yazılmadı. Launcher ve SDK'nın önceki hash'leri korundu; paket/config/DB değişmedi. Bu ifade bütün bilgisayarın değişmediği iddiası değildir. Kendi UXB kanıt/rapor dosyaları ayrıca yazılmıştır. Önceki RAG araç geliştirmeleri kendi tarihli kayıtlarında ayrıdır.

GitNexus ön etki incelemesi bu iki fonksiyon için LOW idi. Uygulama sonrası `detect_changes(scope=all)` aynı dış projenin mevcut 39 değişmiş dosyasını,454 sembolünü ve60 sürecini CRITICAL özetledi; bridge hedefi dönen semboller arasında yoktu. Bu genel sonuç iki fonksiyonluk yamaya mal edilmedi ve tüm çalışma ağacının güvenli olduğu söylenmedi. Dar yama için yedek karşılaştırması, adapter byte eşitliği, sözdizimi kontrolü ve gerçek SDK testi kullanıldı. Başka dosya düzeltilmedi, commit yapılmadı.
