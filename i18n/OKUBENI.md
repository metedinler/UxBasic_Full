# i18n — iletiler ve hata kataloğu

| Dosya | Durum | Ne işe yarar |
|---|---|---|
| `hata_katalogu.csv` | **KULLANILIYOR** (S-771, sürüm 0.2.0) | Derleyicinin bütün tanı/hata kodlarının iki dilli metni. Biçim: UTF-8 (BOM yok), ayraç `;`, başlık `kod;sinif;en;tr`. Derleyici `UXB_HOME\i18n\hata_katalogu.csv` dosyasını kendiliğinden okur (`src/common/error_system_adim45.fbs` `UXBErrorDefaultCatalogPath45`). Dosya yoksa kaynağa gömülü asgari katalog kullanılır. |
| `en.json`, `tr.json` | **ATIL** (2026-05-25) | Hiçbir kod okumuyor; içlerindeki 10 iletinin karşılığı `hata_katalogu.csv`'de var. "Belge silinmez" kuralı gereği yerinde bırakıldı. |

## Kural (bütün yapay zekalar ve geliştiriciler)

- Kaynağa yeni bir hata kodu (`"UXB_..."` ya da `"E.dddd"`) eklenince **aynı adımda** bu katalogda iki dilli satırı yazılır.
- Denetim: `python tools/maintenance/uxb_hata_kodlari.py --denetle`. Kaynakta olup katalogda olmayan kod, yinelenen kod ya da boş çeviri varsa çıkış kodu 1 olur.
- Test: `pwsh tests/hata_katalogu/run_hata_katalogu_tests.ps1 -Uxb bin/uxb.exe`.
- Kullanıcı kendi çevirisini `--error-language-file <dosya.csv>` ile verebilir. Aynı biçimdedir ve bu kataloğun üstüne yüklenir.
