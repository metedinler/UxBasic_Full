# uXBasic — DESIGN-FROZEN R1 belge eki

1 Aralık 2026 · 30 Kasım dondurmasına onaylı sınırlı revizyon.

**Kapsam:** INLINE/ATTR bağlama ve ayrımı; ortak 124 PP + 37 META; CLI/çalışma anı/altı motor; gözlenen dil ve kütüphane yüzeyinin hedef destek tabloları; backend eksiklerini mevcut mimariyle giderme yolları; kılavuz, kabul, sorun ve eğitim kayıtları.

**Teslim türü:** özgün 30 Kasım FINAL paketine uygulanacak bağımsız Markdown ekidir. Özgün FINAL ZIP baytları erişilebilir kaynaklar arasında bulunmadığından on dosyalı FINAL'in birebir güncellenmiş kopyası olduğu iddia edilmez. Denetim ZIP'i ve özgün karar/katalog kopyaları yeniden açılıp korunmuştur. Son kullanıcı onayıyla bağlayıcı hale gelen hedefler burada kayıtlıdır; compiler uygulama ve test kabulü ayrı kalır.

## Belgeler

| Belge | İçerik |
|---|---|
| [01 Sınırlı revizyon](01_SINIRLI_REVIZYON_SOZLESMESI.md) | R1-01…08, yetki/öncelik, INLINE/ATTR, 124+37, faz ve motor hükümleri |
| [02 Kaynak ve karar doğrulaması](02_KAYNAK_KARAR_DOGRULAMASI.md) | 96/64 uXm; 129/84 öznitelik kanalı; orijinal sürüm/sayı farkları ve erişim sınırları |
| [03 PP 124](03_PP_124_KOMUT_MATRISI.md) | Her başlık; AST/MIR/META katkısı, etki/faz ve kabul türü |
| [04 META 37](04_META_37_KOMUT_MATRISI.md) | Her özgün kimlik, faz, gramer/çıktı sözleşmesi ve uygulama alt aşaması |
| [05 CLI/runtime/motorlar](05_CLI_RUNTIME_VE_ALTI_MOTOR.md) | Motor/host/ABI/ayar sorumlulukları |
| [05A CLI kaynak kayıtları](05A_CLI_KAYNAK_ENVANTERI.md) | 172 doldurulmuş seçenek kaydı, satırlar ve tarihsel statü |
| [06 Dil yüzeyi](06_DIL_YUZEYI_HEDEF_MATRISI.md) | 341 benzersiz surface, 115 builtin kuralı; lexer/işleç/contextual ekleri |
| [06A Tip/gramer/U88](06A_TIP_GRAMER_U88_MATRISI.md) | 41 iç tip sabiti, 117 gözlenen AST düğümü, 88 özellik kartı ve kritik birleşik gramer |
| [07 Kütüphane matrisi](07_KUTUPHANE_HEDEF_MATRISI.md) | 46 libsx klasöründen 2423 FUNCTION/SUB bildirim/gövde kaydı |
| [08 Backend çözüm yolları](08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md) | Lowering/runtime/provider/host ve fiziksel hedef sınırları |
| [09 Kabul ve sorunlar](09_KABUL_KAPILARI_VE_SORUN_KAYDI.md) | Gerçek pozitif/negatif oracle'lar, açık issue ve aynı maddede kapanışlar |
| [10 Kılavuz eki](10_KULLANICI_VE_PROGRAMCI_KILAVUZU_EKI.md) | Hedef örneklerin kapsamı, kullanıcı ve uygulayıcı açıklamaları |
| [11 Dizin özeti](11_DIZIN_VE_INCELEME_OZETI.md) | Bütün üst dizinler ve dokümantasyon alt dizinleri; inceleme sınırı |
| [12 Eğitim/doğruluk notları](12_EGITIM_DOGRULUK_NOTLARI.jsonl) | Her teslim belgesinin değişikliği ve öğrenilecek kaynak/hedef/test ayrımı |
| [13 İşletim kontrolü](13_BEKCI_RAG_VE_YAMA_DURUMU.md) | Ollama/RAG sorgusu, bekçi/OpenViking engeli, additive yama ve indeks durumu |

## Doğrulama sonucu nasıl okunmalı?

124 PP adı özgün katalogla **isim ve sıra bakımından 124/124 eşleşti**. Katalogdaki 37 META kaydının özgün uygulama durumu PLAN-NOT-IMPLEMENTED'dır; kullanıcı onayı tasarım hedefini kabul eder, çalışan kod kanıtını üretmez. 11 odak kaynak dosyası canlı ağaç ile 30 Kasım kaynak ZIP'i arasında SHA-256 bakımından aynıdır. Bunlar compiler'ın bütün bağımlılıklarının dondurulduğu anlamına gelmez.

Surface registry'de 344 görünüm / 341 benzersiz ad vardır. 2423 library kaydı ile eski konuşmadaki 2505 sayısı farklı çıkarım kapsamlarıdır; fark açık kaydedilmiştir. WAT bir WASM gösterimidir, yedinci motor değildir. Tablolar **hedef uygulama yolunu** gösterir; bu oturumda bütün motor hücrelerinin test durumu U'dur.

Özgün belgeler `kaynaklar/`, kaynak kimlikleri `KAYNAK_MANIFESTI.json`, yeniden ölçülen sayılar `SAYIM_VE_KAYNAK_KARSILASTIRMA.json`, tam dokümantasyon dosya envanteri `BELGE_DOSYA_ENVANTERI.json` içindedir. Tarihsel kaynak dosyalarındaki eski karar/öneriler R1'den üstün değildir; kopyalar tarihsel doğrulama içindir.

## Yamanın kapsamı

`REVIZYON_EKI.patch` yalnız `doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/` altında yeni belge/kanıt dosyaları ekler. Mevcut compiler, kitap veya tarihsel katalog dosyasını değiştirmez. Özgün FINAL'e içerik bazında merge yapmış bir patch değildir. `git apply --check` ve uygulama/ters kontrol sonuçları teslim kanıtında ayrı yazılır. `TESLIM_MANIFESTI.json` dosyaları, `DOGRULAMA.json` kabul sonucunu taşır.

Özgün kaynak kopyalarının satır sonlarını ve JSON dosya sonlarını bayt düzeyinde korumak için bu belge yamasını aşağıdaki şekilde uygulayın; açık olan core.autocrlf ayarı komut kapsamında devre dışı bırakılır, kalıcı Git ayarı değiştirilmez:

```powershell
git -c core.autocrlf=false apply --check "REVIZYON_EKI.patch"
git -c core.autocrlf=false apply "REVIZYON_EKI.patch"
```

Tasarım kapsamı dondurulmuş olarak kalır. Bu revizyon yeni yol haritası veya ürünün bitmiş sürüm ilanı değildir. Mevcut P0–P8 ve M0–M10 içinde uygulama, test ve kılavuz kabulü tamamlanacaktır.
