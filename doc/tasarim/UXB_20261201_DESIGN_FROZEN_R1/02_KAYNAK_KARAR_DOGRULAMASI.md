# Kaynak kararların yeniden açılması ve kanıt sınırı

1 Aralık 2026. Bu rapor kaynak metni, onaylı hedefi ve yürütme kanıtını ayrı tutar.

## Yeniden açılan özgün kaynaklar

| Kaynak | Doğrudan gözlem | Sonuç |
|---|---|---|
| Önceki konuşma, `6b0ca3f5-a45c-83eb-95b3-5fa774f445fd` | 10 turluk okuma, sayfalama sonu; onay ve dondurma mesajları alındı | Kullanıcı onayı mevcut; önceki asistanın test iddiaları yeni test değildir |
| `UXB_20261130_TASARIM_DENETIMI.zip` | Beş dosya yeniden açıldı; D30-00…31, U001…088 ve kaynak manifesti saklandı | FINAL ile aynı arşiv değildir |
| Yerel `uxb(30.11).zip`, `uxb(30.11_2).zip`, `src(30.11).zip` | ZIP üye envanterleri okundu | Aktif kaynak ağacına eski kaynaklar kopyalanmadı |
| 20 Ekim META JSON kataloğu | `existing_raw.names`, 37 kayıt, fazlar, şema ve implementation_ref alanları okundu | Liste 124; 37 kayıt PLAN-NOT-IMPLEMENTED, implementation_ref null |
| 24 Eylül adlı belgenin arşivdeki güncellenmiş sürümü | §1–26; özellikle §16.1, §17, §21–26 yeniden açıldı | Yalnız 15 bölüm varmış gibi değerlendirilmedi; 20–21 Ekim ekleri korundu |
| 9 Kasım Kısa Karar İlkeleri | Satır 122 / 096; satır 164 / 129 | Aidiyet ve kanal ayrımı özgün metinden doğrulandı |
| 9 Kasım Korunan Kararlar | Satır 89 / 064; satır 118 / 084 | Karşılık gelen eski numaralar doğrulandı |
| META Birleşik İmalat Planı, 20 Ekim | M0–M10 ve son selector kaldırma kararı | Yeni yol haritası açılmadı |
| Önişlemci Etki Matrisi, 25 Ekim | S-672, P/E etkileri ve gerçek çıktı oracle'ları | Kayıtlı yönergeyle çalışan etki ayrıldı |
| Aktif kaynak | PP parser, surface registry, builtin/type/lexer, CLI, INLINE parser/backend | Dosya + satır + SHA izleri manifest ve matrislerde |

Özgün dosyalar `kaynaklar/` altında baytları korunarak bulunur; kopya kimlikleri `KAYNAK_MANIFESTI.json` içindedir. Kaynaktaki eski sayı/öneriler editlenerek tarih silinmedi. Yeni normatif düzeltmeler R1 dosyalarındadır.

## 96/64 ve 129/84 birbirinin yerine kullanılamaz

096 ↔ 064 eşlemesi iki farklı belge içindeki altı servis çağrısı maddesidir. 129 ↔ 084 eşlemesi iki farklı belge içindeki META/öznitelik maddesidir. Örneğin Kısa Kararlar'ın kendi 064 veya 084 maddesi başka konudadır; yalnız sayıyla küresel değiştirme yapmak yanlıştır.

uXm aidiyeti, güncel açık kullanıcı talimatı ve önceki konuşmada verilen tarihsel düzeltme olarak korunur. Bu turda 7/12/16 Mayıs tarihli özgün görüşmeler veya `Uxmv33 Detaylı Mimari Analiz Raporu.docx` yeniden elde edilmedi. Bu yüzden onların bağımsız olarak tekrar doğrulandığı veya altı uXm biçiminin bugün çalıştığı yazılmaz. Doğrudan doğrulanan: iki Kasım kataloğunda aynı altı yazımın yanlış uXBasic sınıflandırmasıyla bulunmasıdır.

`REM @[...]` öğe kanalı ile `REM %%` META kanalı ayrı tarihsel kayıtlardır. `REM %%ATTR TEST` ise ayrıntılı META sözleşmesindeki somut attribute girişidir. Bu üç gözlemi “@N uXBasic META komutudur” diye birleştirmek hatalıdır. Kaynak registry'sinde `@` veya `.UXM` bulunması aidiyeti değiştirmez.

## Sayı ve sürüm düzeltmeleri

Katalogdaki `recognized_count=124` ve gerçek ad listesi esastır. `PP_RUN.output_contract` içindeki “Ortak125” ile eski uyarı cümlesindeki “125” tarihsel kalıntıdır. Ayrıntılı §19 ve M0 açıklamalarında da eski 125 sözleri vardır. 20 Ekim son kararı kaldırılan `PP` sonrası 124 hedefini açıklar; bu R1 yalnız bu sayısal tutarsızlığı düzeltir. 37 yeni başlık bu sayıya katılmaz.

Eski 18 Eylül 125 yönerge sayısı önceki konuşmada belirtilmiştir. O bağımsız belgenin özgün ek baytlarına bu turda erişilemedi; 125→124 gerekçesi yeniden açılan Ekim planı/§25.2 ve güncel parser listesiyle doğrulandı. Kaynağı olmayan bağımsız belgeye satır atfı uydurulmadı.

30 Kasım konuşmasındaki 341 surface, 268 MIR surface ve 115 builtin sayıları başlangıç iddialarıdır. Bu paketin otomatik sayımları ayrı kaydedilir. Registry listeleri; tüm overload'lar, tüm gramer üretimleri veya bütün provider API'leriyle aynı evren değildir. Kütüphane FUNCTION/SUB bildirim/gövde kayıtları eşsiz public API sayısı diye sunulmaz.

## Dondurmanın korunan hükümleri

Altı motor/AST-x64, 124+37 kapsamı, isteğe bağlı DECLARE, kanonik PARALEL/THREAD/MAGIC, iki IFF anlamı, tek ortak elmas tabanı, FOR EACH snapshot/STATIC/DO EACH ayrımı, ham bellekte programcı sorumluluğu, mevcut CHECK, BIGI ile geniş tamsayı, F32N–F128N eklememe, LIBTYPE ve 255 etkin kullanıcı rutin çağrısı ile P0–P8 hedefleri korunur. R1 bu konularda alternatif semantik seçmez.

## Erişim ve doğrulama açıkları

| Kimlik | Bulgu | Bu paketteki durum |
|---|---|---|
| R1-E01 | Özgün 10 dosyalı FINAL ZIP baytları yok | AÇIK: additive ek teslim edildi; birebir FINAL merge/hash kabulü yok |
| R1-E02 | Önceki uzun asistan cevabı read_thread'de 20.000 karakterde kesiliyor | AÇIK erişim sınırı; eksik kalan iddialar yeniden açılan özgün kataloglarla ele alındı |
| R1-E03 | İlk Mayıs uXm kaynak görüşmeleri/raporu yok | AÇIK bağımsız kaynak zinciri; kullanıcı aidiyet kararı geçerli |
| R1-E04 | ROOT AGENTS okundu; aktif kök/uxb için CLAUDE.md bulunmadı | DOSYA-YOK olarak kaydedildi; üçüncü taraf llama CLAUDE dosyası proje kuralı yapılmadı |
| R1-E05 | GitNexus indeksi 18 Kasım tarihli; akış/embedding sayıları sıfır | Güncel uygulama/tam çağrı grafiği kanıtı sayılmadı; canlı kaynak kontrol edildi |

Bu açıklar gizlenerek “tüm tarihsel kaynaklar bağımsız doğrulandı” veya “30 Kasım FINAL'in on dosyası güncellendi” denmez. R1'in bağımsız kullanılabilir sözleşme ve kapsam tabloları bu sınırla teslim edilir.
