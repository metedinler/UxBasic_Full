# uXBasic — 30.11.2026 denetim paketi

## Okuma sırası

1. `01_KARAR_SOZLESMESI_20261130.md` — yeni kararlar, eski K hükümleri, kaynak çelişkileri, hedef yazımlar, imalat sırası.
2. `02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md` — BSS'nin 88 kartı; davranış ve kabul ölçütleri, kaynak yolu ve karar bağlantısı.
3. `03_SORUN_DEFTERI_ENVANTERI.md` — 724 ana başlık / 715 benzersiz S numarası, arşivde kayıtlı durumlar, karar bekleyen 5 kayıt.
4. `04_ARSIV_KAYNAK_MANIFESTI.json` — üç orijinal ZIP, SHA-256, 4505 farklı dosya yolu, 634 ortak yol ve dosya boyutu/CRC kontrolü; çıkarılmış 3837 metin dosyası için SHA-256.

## Denetim sınırı

Arşivlerdeki kaynak üzerinde statik inceleme; kaynak değiştirilmedi. Gerçek yerel bilgisayar/derleyici/test koşusu erişimi yok. Bin/build/test/log eksikliği nedeniyle eski PASS sayıları yeni doğrulama değildir. 88 kart ve 715 S numarasının indekslenmesi, her birinin satır satır kaynak veya çalışma doğrulaması demek değildir. A01–A20, N01–N15 ve açıkça KARAR-BEKLIYOR biçiminde kaydedilen beş ana S kaydı için normatif hedef seçimleri yazıldı. Ayrıntılı META grammar, bütün tarihi kararların karşılaştırması, bütün kütüphane ve tüm S kayıtlarının bağımsız audit'i sonraki inceleme kapsamıdır.

Dosyalar doğrudan `doc/tasarim/` altına aktarılabilecek tasarım teslimidir; mevcut karar defterinin üzerine otomatik yazılmamalıdır. Önce D30 hükümlerini ilgili mevcut K/N/S kayıtlarıyla eşleştirin; ardından kaynak uygulamasını bağımsız kabul testleriyle kapatın.
