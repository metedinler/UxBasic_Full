# Bekçi, RAG ve yama işletim kontrolü

1 Aralık 2026. Kurulu/yapılandırılmış/çalışan/doğrulanmış durumları ayrı tutulur.

| Bileşen | Gözlem | Sonuç |
|---|---|---|
| Ollama | 11434 dinleyicisi ve /api/tags yanıtı | ERİŞİLİYOR; model cevap doğruluğu/eğitim kabulü değil |
| Hibrit RAG | Gerçek kaynak sorusu, çıkış 0 | UXBPreParseIsCanonicalCommand → src/preprocessor/preprocess_parser.fbs:44 [RG3] |
| Bilgi bekçisi | Python süreçleri arasında bulunmadı; state heartbeat 22 Kasım | ÇALIŞIYOR denmez; eski state canlı sağlık değildir |
| OpenViking | MCP status localhost:1933 bağlantı hatası, HTTP health erişilemiyor, dinleyici yok | ERİŞİLEMİYOR |
| GitNexus MCP | list_repos ve query gerçek yanıt verdi; uxb indeksi 18 Kasım, embedding/process 0 | ERİŞİLİYOR; güncel/tam semantic kaynak grafiği değil |
| Yerel belge indeksi | Mevcut Python search çalıştı; yeni belgelerden sonra build/search yapılacak | Son ham exit ve çıktı DOGRULAMA.json ile indeks günlüklerinde |
| Eğitim verisi | Tarihli JSONL değişiklik/doğruluk notları güncellendi | Veri hazırlığı; model ağırlığı eğitilmedi |
| Belge yaması | Additive Git patch üretildi, özgün katalog/compiler dosyaları kapsam dışında | Check/apply/reverse-check exitleri DOGRULAMA.json içinde |

## Başlatma engeli

Mevcut bilgi bekçisi `--skip-mapping --skip-cloud --interval 300 --budget 4 --quiet 600` ve mevcut OpenViking bootstrap'ı gizli başlatma işlemi denendi. Komut **otomatik onay denetimince “blocked by policy” gerekçesiyle reddedildi**. Ayrıntılı başka gerekçe verilmedi. Başlatma yapılmış sayılmadı; başka araç veya yöntemle aynı işlem yeniden denenmedi. Bu nedenle R1-O01 açık kalır.

Canlı RAG sorgusunun çalışması bütün Chroma kuyruğunun tamamlandığı veya OpenViking'in sağlıklı olduğu anlamına gelmez. Kaynak konumlandırması rg/sembol hattından sonuç verdi; yeni dil özelliği veya model ağırlığı kabulü değildir. Yeni tam mapping, eski vektör deposunu silme/yeniden kurma, dış model/ücretli API, yeni AI oturumu veya GPU notebook koşusu başlatılmadı. Opera'da sayfa açmayı gerektiren bir eğitim koşusu bu belge revizyonunun kabulüne dahil değildir.

## Yama ve eğitim kaydı

Yeni Markdown/katalog kopyaları `doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1` altında additive ek olarak yayımlanır. Mevcut kaynak geliştirme, test sahibi, compiler adayları ve yamalar korunur. Bu patch çalışan compiler'a yeni META komutu eklemez. Kullanıcının “yama sistemini çalışır tut” talimatı için bu ekin Git yama check/apply/ters-check kapısı ölçülür; mevcut tüm eski patch paketleri veya otomatik yama ajanının genel sağlığı test edilmiş sayılmaz.

Koordinasyon güncellemesi DURUM/SORULAR_CEVAPLAR/KARAR_VE_GOREV_DEFTERI ile ilgili özgün S-136/S-286/S-405/S-672 kayıtlarına kapsam notu ekler; uygulama durumunu kapatmaz. Eğitim notları `tekdosyaklsoru/egitim/degisiklik_notlari/20261201-DESIGN-FROZEN-R1.jsonl` altında aynı kayıt kimliğiyle saklanır. Her belge değişikliği yol/SHA/amaç/kanıt türü taşır; eski adapter veya notebook yeni kaynakla eğitilmiş diye yeniden etiketlenmez.
