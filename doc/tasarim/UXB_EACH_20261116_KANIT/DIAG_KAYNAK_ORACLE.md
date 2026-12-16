# 13 ret programı için bağımsız kaynak konumu oracle'ı

17 Kasım 2026. Bu oracle yalnız mevcut D6 ret kanıtındaki 13 benzersiz programın fiziksel metninden türetildi. Yeni tanı uygulaması veya kaynak sahibinin seçtiği hata konumları okunup beklentiye dönüştürülmedi. Derleyici, build, test, RAG veya servis çalıştırılmadı. Mevcut test/manifest/üretim dosyaları değiştirilmedi.

Başvuru: `build/cl01_third_rejections_d6acf1_20261117/results.json`. Okunan 13 programın güncel SHA256'ları bu D6 kanıtındaki sourceSha256 değerleriyle 13/13 eşleşti.

Makinece okunur eşlikçi: `DIAG_KAYNAK_ORACLE.json`. Anahtarlar D6 kanıtındaki mutlak kaynak yollarıyla aynıdır; her kayıt sourceSha256, allowedSites ve reason içerir.

## Kabul edilebilir fiziksel konumlar

Satır ve sütunlar 1 tabanlıdır. Aralık uçları dahildir; son sütun fiziksel satır uzunluğu + 1 olabilir. Bu son nokta kapanıştan sonraki token/EOL konumu içindir, yeni bir kaynak satırı değildir.

Semantic EACH hatalarında hedef bağlayıcısına, kaynak öğesine veya gerçek EACH deyimine işaret etmek mümkündür. Bu nedenle sütunu gereksiz yere tek bir token'a kilitlemeden **hatalı EACH satırının tamamı** kabul edilir. Doğru satır zorunludur; yorum, geçerli bildirim veya gövdenin PRINT satırı primary hata yeri sayılmaz. İlgili declaration ayrı related location olarak gösterilebilir.

| Program | Beklenen primary satır | Kabul edilen sütun | Kaynaktan gerekçe |
|---|---:|---:|---|
| assignment_scopes/negative/global_array_index_range.uxb | 5 | 1–41 | Gerçek dizi indisi I8 ikinci hedefe bu EACH kullanımında bağlanıyor. Global dizi bildirimi geçerlidir. |
| assignment_scopes/negative/param_shadow_narrow.uxb | 3 | 1–23 | Yerel I32 parametreye 1.25 bağlanıyor. Aynı adlı global F64 bildirimi hata yeri değildir. |
| assignment_scopes/negative/duplicate_array_names.uxb | 7 | 1–28 | İkinci rutinin F64 dizisi I32 hedefe bağlanıyor. İlk rutinin I32 dizisine işaret edilmemeli. |
| assignment_scopes/negative/global_string_array.uxb | 4 | 1–28 | STRING dizi öğesi I32 döngü hedefine bağlanıyor. |
| assignment_scopes/negative/const_value.uxb | 2 | 1–24 | CONST frozen'a yazma girişimi FOR EACH satırında; satır 1 bildirimi hatalı değildir. |
| assignment_scopes/negative/const_ordinal.uxb | 3 | 1–30 | CONST frozen ikinci DO EACH hedefidir; sıra yazma girişimi bu satırdadır. |
| karar_bekleyen/f64_i32.uxb | 3 | 1–36 | F64 öğeler I32 hedefe açık dönüşümsüz bağlanıyor. Satır 1 yalnız tarihsel açıklamadır. |
| karar_bekleyen/metin_sayi.uxb | 3 | 1–22 | Metin öğesi "12", I32 hedefe örtük bağlanıyor. |
| karar_bekleyen/sayi_metin.uxb | 3 | 1–27 | Sayısal öğe STRING hedefe örtük bağlanıyor. |
| karar_bekleyen/u8_tasma.uxb | 3 | 1–23 | 300 sabiti U8 aralığı dışındadır; 255 öğesi geçerlidir. |
| design_review/negative/dead_branch_text.uxb | 1 | 21–30 | Geçersiz çağrı CINT("5")'tir. FALSE ANDALSO, metin argümanının statik tür hatasını kaldırmaz. |
| design_review/negative/extra_arg.uxb | 1 | 7–17 | CDBL(1, 2) çağrısındaki fazla argüman; çağrı, ikinci argüman, kapanış veya sonraki EOL konumu kabul edilir. |
| design_review/negative/no_arg.uxb | 1 | 7–13 | CSNG() çağrısında gerekli argüman yok; çağrı/kapanış/EOL konumu kabul edilir. |

Yol kısaltmalarının kökleri:

- `assignment_scopes/...`: `tests/each_typed_20261116/assignment_scopes/...`
- `karar_bekleyen/...`: `tests/p11_scalar_each_typed/karar_bekleyen/...`
- `design_review/...`: `tests/design_review_20261109/...`

Son üç program zaten tek satırlıdır; bunlarda yalnız satır 1 istemek sahte `known=true, line=1, col=1` sonucunu yakalayamaz. Bu nedenle onların sütun aralığı bütün PRINT satırı değil, gerçek CINT/CDBL/CSNG çağrısından sonraki EOL'a kadardır. Çağrı adının, argümanın veya kapanış token'ının seçilmesini gereksiz yere daraltmaz; PRINT anahtar sözcüğünü yanlış hata noktası yapmayı reddeder.

## Yeni adayın denetiminde kullanılacak sınır

1. Kaynak hash'i oracle ile eşleşmeli; test metni değiştiyse eski satır beklentisi otomatik kullanılmamalı.
2. Primary diagnostic'in dosyası o gerçek programı göstermeli. Aynı basename'e sahip başka dosya yeterli değildir.
3. known=true, pozitif satır/sütun ve allowedSites içinde bir nokta birlikte aranmalı. Sadece known bayrağı başarı değildir.
4. Gerçek hata satırı dışında kalan geçerli declaration/yorum/PRINT satırı kabul edilmez. İkincil related declaration, primary kaydın yerine konamaz.
5. Parser'ın ek "rapor dosyası yazıldı" terminal mesajı, kaynak hata diagnostic'i yerine oracle'a sokulmamalı.
6. Bu oracle konumu sınar; hata kodu, katman, mesaj ve nonzero çıkış için var olan ret beklentileri ayrıca korunmalıdır. Konum eşleşmesi, doğru tür/arity reddinin yerine geçmez.

Burada birden fazla fiziksel hata satırı gerektiren mevcut program yoktur; 13 kaydın her biri tek bir kullanım satırına bağlanır. Bu, gelecekte çok satırlı ifadelerin tek satıra zorlanacağı anlamına gelmez. Böyle bir fixture eklenecekse ilgili gerçek kaynak satır kümesi ayrıca yazılmalıdır; bugünkü 13 program değiştirilmedi.

## Kimlik

`DIAG_KAYNAK_ORACLE.json` SHA256:

`c8b6e69b5ac780a901d9740cc205cb4223f1ac3ccdb6aa4fc46a30b78f0017d9`

Bu dosyalar yeni adayın ölçüm sonucu değildir; root'un tek yürütücü olarak yapacağı mevcut 13×6 ret kontrolü için bağımsız beklentidir.
