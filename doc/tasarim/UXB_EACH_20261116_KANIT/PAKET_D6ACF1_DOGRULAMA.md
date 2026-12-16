# D6ACF1 — salt okunur paket kabulü

Sonuç: **GEÇTİ**. Tarih: 17 Kasım 2026.

Kaynak parmak izi denetim öncesi ve sonrasında aynı: `93ce5739ed8d76d2d25654e820805bd1f864f07a04057a0caf2b9f606646c17b`. Bekçinin `mapped_source` değeriyle eşleşiyor; **1195 kaynak dosyası** sabit kaldı.

| Ölçüm | Gerçek sonuç |
|---|---|
| Ana kaynak paketleri | 8 paket; 14,363,375 bayt toplam |
| Ana paket üst sınırı | En büyük 2,091,361; sınır 2.097.152 bayt |
| Ana kaynak kapsamı | 1195/1195; eksik 0, çift 0, bozuk/kesik gövde 0 |
| Modül TXT varlık denetimi | Eksik veya boş 0; bu alt denetim tek başına TXT gövde doğruluğu değildir |
| Ayrı kütüphaneler | 54 grup, 623 kaynak, 56 paket |
| Kütüphane paket üst sınırı | En büyük 2,067,997; bütün paketler sınır içinde |
| Kaynak / paket MANIFEST hash denetimi | 623 kaynak ve 56 paket SHA256/boyut eşleşti |
| Kütüphane kapsamı | Güncel uygun kaynaklar MANIFEST ile aynı; eksik/ek/çift 0 |
| Grup manifestleri | 54/54 bireysel MANIFEST ana MANIFEST ile aynı; listelenmemiş etkin grup/paket yok |

Mevcut `paketleyici31.dosya_listesi` ve `dogrula` fonksiyonları disk üzerindeki mevcut paketlere uygulandı. `paketle` veya başka bir üretici çalıştırılmadı. Ana paketlerin 1195 ve ayrı kütüphane paketlerinin 623 kaynak gövdesi ayrıca geri çıkarılıp mevcut kaynaklarla tam byte/SHA256 karşılaştırmasından geçti. 623 kütüphane kaynağı, 1195 toplam kaynağın alt kümesidir; bunlar ek 623 benzersiz kaynak değildir.

**Metin ve byte ayrımı:** `dogrula`, UTF-8 strict çözülmüş metni karşılaştırır. `_oku` içindeki `newline=""` satır sonlarını dönüştürmez; BOM ve CR/LF dizileri korunur. Paket başlığı ve iki çerçeve LF ayrıldıktan sonra elde edilen kaynak gövdesi yeniden UTF-8 kodlandı; bu ek denetimde orijinal ham kaynak byte dizileriyle ve SHA256 değerleriyle eşitlik görüldü. Dolayısıyla yalnız normalize edilmiş metin eşitliği raporlanmıyor. MANIFEST kaynak hashleri ham kaynak dosyasına; paket hashleri başlıklar dahil bütün paket dosyasına aittir.

Bu, paket kapsamı/bütünlüğü ve boyut kabulüdür; uXBasic semantik doğruluğu, D6ACF1 derleyici kabulü, full72 sonucu, bulut corpus tazeliği, GPU/model eğitimi veya Chroma tamamlığı kanıtı değildir. Yeniden paketleme, LLM, cloud semantik tarama, Chroma yazımı veya compiler/model testi yapılmadı. Üretim, ortak belge ve araç dosyaları değiştirilmedi; çalışan full72 işine müdahale edilmedi.

Ayrıntılı ham doğrulama: `PAKET_D6ACF1_DOGRULAMA.json` (SHA256 `7df3dae610324a21a11ef1f00a0449872498400fde4b47a80a8c0a61d6f0c928`). Dosya, bütün kaynak/paket hashlerini ve her grubun tekrar hesaplanmış doğrulamasını içerir.
