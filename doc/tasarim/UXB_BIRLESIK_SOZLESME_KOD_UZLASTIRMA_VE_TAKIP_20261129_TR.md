# Birleşik Dil Sözleşmesi: Karar, Kod ve Uygulama Takibi

Tarih: 29.11.2026  
Kapsam: 24 Kasım birleşik sözleşmesi, bağlantılı karar konuşması ve uXBasic canlı kaynak/izleme kayıtlarının uzlaştırılması.  
Bu belge yeni dil kararı vermez; bağlayıcı kararları, önerileri, açık soruları ve kod kanıtını ayrı tutar.

## 1. Kaynaklar ve karar önceliği

- Ana tasarım kaynağı: [`UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md`](UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md).
- Paylaşılan karar konuşması: [Tasarım kararları konuşması](https://chatgpt.com/share/6b0c8dfe-52b0-83eb-8d44-d1f6462121cf).
- Birinci sınıf kütüphane tipi planı: [`PLAN_BIRINCI_SINIF_KUTUPHANE_TIPI_20260925_TR.md`](../../ai_koordinasyon/PLAN_BIRINCI_SINIF_KUTUPHANE_TIPI_20260925_TR.md).
- Sorun kanıtı ve kapanışlar: [`../ai_koordinasyon/SORUN_TAKIP.md`](../../ai_koordinasyon/SORUN_TAKIP.md).

Karar seviyesi korunur: en son açık kullanıcı kararı > önceki çelişmeyen kullanıcı kararı > K/B sözleşmesi > teknik öneri. `R` kod/test iddiası yeniden doğrulanmadan güncel kabul edilmez. `T` öneridir; `A` açık karardır; `E` elenmiştir. Ekli dosya ve paylaşılan konuşmadaki eski “yap” ifadeleri tek başına yeni izin veya bağlayıcı karar sayılmaz.

## 2. Kullanıcı kararları ve mevcut kodla ilişkisi

| Karar | Sözleşme hükmü | Canlı kaynak/iz kaydı | Durum |
|---|---|---|---|
| K-01 | `FOR EACH` sığ değer snapshot; `FOR EACH STATIC` kopyasız ve programcı değişmezlik garantili; `DO EACH` live | Kullanıcı 30.11.2026’da ekli üç tasarım metnini kabul etti. AST ARRAY snapshot yaması yazıldı; parser STATIC, MIR ve diğer backend parity açık. | **Karar kesin; S-135 uygulama/parity açık** |
| K-02 | Değer listesi kalır; iterable kaynaklar için keyfî üçlü sınır yok; çok kaynaklı iterable ayrı çözülür | Eski kararda `FOR EACH x IN a,b` iterable zinciri kabul edilmemiş, açık `CHAIN/ZIP` ertelenmiştir. | Karar korunuyor; current parity yeniden ölçülmeli |
| K-03 | `^` XOR, `**` kuvvet | Parser/JS eşlemesi ve `tests/operators_codex2` girdileri mevcut. Bu turda derleme/yürütme yapılmadı. | Kaynak izi var; güncel kabul yok |
| K-04 | `TYPE`, `STRUCT`, `UNION` ayrı; STRUCT ABI ayarları korunur | Sözleşmede bağlayıcı; tüm motor layout/parity’si bu uzlaştırmada taranmadı. | Karar korunuyor; kapsam denetimi sürüyor |
| K-05 | Data-bearing çoklu kalıtım ve seçici kalıtım hedefi korunur | `BASE`/`SUPER` yeni yazımları A-02 önerisidir; eski/çalışan yazımların yerine geçirilmez. | Hedef K; yeni sözdizimi A |
| K-06 | Raw `PTR` kalır; güvenli `REF` yanına eklenir | Raw byte aritmetiği ile `PTR TO T` ayrımı S-113’te ayrıca izleniyor. | Raw PTR korunur; typed pointer tasarımı açık |
| K-07 | BOOLEAN ve `TRUE=-1`/`FALSE=0`; tırnaksız NAN/INF | Eski karar kayıtları ve kaynak izleri var; bu turda çalıştırma yok. | Karar korunuyor |
| K-08/K-09 | TipN yalnız I/U; I128/U128 yok, büyük kesin tamsayı BIGI | Tip dönüşüm planına uygulanacak; burada tür registry’si değiştirilmedi. | Karar korunuyor |
| K-10 | Klasik dönüşüm adları (CLNG/CSNG/CDBL vb.) kaynak uyumu için korunur | Mevcut registry ve test geçmişiyle uyumlu. | Karar korunuyor |
| K-11 | Kullanıcı komut/işlev adlarında `_` ve tür soneki yok; case-insensitive | İç runtime/Win32/DLL adları kapsam dışıdır. | Karar korunuyor |
| K-12 | Canonical MIR, ortak tanı, sessiz yanlış sonuç üretmeme | Birinci sınıf tip lowering’i backend’e özel tip dalı açmadan ortak MIR çağrısına inmeli. | Mimari ilke korunuyor |

## 3. Açık kararlar: kodda kesinleşmiş gibi kullanılmayacaklar

Birleşik sözleşmenin A-01…A-20 cetveli halen yetkili açık karar listesidir. Özellikle:

- A-01/A-02: elmas kalıtımında tek ortak taban varsayılanı ve `BASE(d,A)` / `SUPER[A.G]` yazımları henüz kabul edilmiş parser sözleşmesi değildir.
- A-03: `VALUE` / `BREAK VALUE` ile değer üreten WHILE yüzeyi, eski `ELSE YIELD` ile çatışır.
- A-04: `LEN` seçicileri öneridir; eski `LEN(s)` davranışı korunur.
- A-05: `LIST/DICT/SET OF` generic yazımı ve ABI/layout geçişi açık tasarımdır.
- A-06…A-09: ROUND varsayılanı, integer overflow politikası, SATURATE ve T→TN dönüşümü yeni karar olmadan değiştirilmez.
- A-10…A-20: overload sırası, REF ABI, STRUCT endian/bitfield, çok boyutlu EACH/CHAIN, TABLE/EFFECTS grameri, hata kodları, sayısal yükseltme, TASK scope ve closure/snapshot tahsisleri açık kalır.

Bu maddelerin varlığı kodlama engeli değildir: bağlayıcı K kararları ve mevcut dil davranışı uygulanabilir. Ancak bu A maddelerinden birini gerektiren yeni bir sentaks/ABI seçimi öncesinde Mete’ye seçenek ve sonucu iletilir. K-01’in önceki açık sorusu 30.11.2026 kararıyla kapanmıştır; artık A maddesi değildir.

## 4. Birinci sınıf kütüphane tipi: tasarım ile canlı kodun eşlemesi

Amaç, `RATIONAL`, `COMPLEX`, `MATRIX`, `TENSOR` gibi tipler için derleyici çekirdeğine türe özel dallar eklememektir. Tip descriptor/manifesti yerleşim, operatör ve MAGIC üyeleri, dönüşümler, lifecycle, ABI ve hedef provider politikasını taşır. Type binding `a + b` ifadesini seçilmiş sağlayıcı çağrısı olarak **canonical MIR `CALL`** biçimine indirir; backend bu çağrıyı uygular veya hedef adıyla fail-closed reddeder. `TYPE_OP` olası ileriki MIR genişlemesidir, mevcut zorunlu ABI değildir.

Kaynak okumasında mevcut altyapı şu halkaları içeriyor:

1. `src/semantic/library_type_contract.fbs`: manifest modeli, registry, provider/lifecycle alanları ve RATIONAL referans sözleşmesi.
2. Parser/semantic/type-binding: `LIBTYPE`, kayıtlı kütüphane tipi adının görünürlüğü, layout ve operatör çözümleme.
3. `src/semantic/mir_lower_expr.fbs` ile MIR kütüphane tipi çağrı yolu: kullanıcı operatöründen sağlayıcı çağrısına lowering.
4. MIR interpreter sağlayıcısı: RATIONAL için gerçek aritmetik/karşılaştırma örneği ve owned payload altyapısı.
5. Lifecycle: manifest model kontrolleri, kopya çağrıları ve fonksiyon cleanup için MIR DROP ekleyen yardımcılar kaynakta var.

Bu liste **kaynak varlığı** kanıtıdır, güncel derlenebilirlik veya hedef parity kanıtı değildir. Bu turda derleyici/test çalıştırılmadı. Son ölçümlü/izleme kayıtlarındaki sınırlar:

| Issue/plan | Gerçekleşmiş parça | Açık kalan parça |
|---|---|---|
| S-112 | Manifest/registry, LIBTYPE ve RATIONAL operator lowering/MIR sağlayıcısı tarihsel ölçümlerde var. | Yeni tip paketlerinin (COMPLEX/POLYNOMIAL/MATRIX) gerçek sağlayıcıları; derleme raporu/paket keşfi; taze kabul. |
| S-134 B3 | Lifecycle metadata, implicit copy lowering, BYVAL/RETURN ve bazı RETURN/THROW cleanup kapıları geçmişte kanıtlanmış. | Nested managed field/array, BYREF/escape, cleanup hata zinciri ve tam yaşam döngüsü matrisi yeniden doğrulanmalı. S-134 genel iş açık. |
| S-134 B4 | Provider/target/type/operation/capability denetimlerinin bazı alt kapıları geçmişte kapanmış. | Paket bağımlılığı/sürüm çözümleme ve tüm ABI/lifecycle operasyonlarının provider kaydıyla uyumu. |
| S-114 / B5 | Descriptor hedef politikası ve kontrollü unsupported davranış izleri var. | JS, WASM ve native gerçek provider execution parity’si; ölçüm yoksa tamamlandı denemez. |
| S-115 / B7 | RATIONAL referans tipi mevcut. | İlk gerçek dışı-çekirdek matematik paketi ve ardından COMPLEX/POLYNOMIAL vb. |

## 5. Kaydedilen karar ve uygulama farkı

K-01 artık açık karar değildir. 30.11.2026 tarihli kullanıcı kararıyla üç kip kesinleşmiştir: `FOR EACH` sığ değer snapshot'ı, `FOR EACH STATIC` kopyasız dolaşım ve programcı değişmezlik garantisi; doğrudan statikçe görülen yazma, REDIM ve bilinen mutator çağrıları semantic hata; `DO EACH` canlı dolaşım. Derin kopya kendiliğinden yapılmaz. Raw PTR/typed PTR/FFI yazıları için derleyici zorunlu izleme veya copy-on-write maliyeti kurmaz; güvenli container ve REF kendi sözleşmelerini korur. Ekli metinler bu izleme dosyasına bağlı tasarım belgelerine eksiksiz eklenmiştir.

S-135 bu nedenle karar çatışması değil, mevcut kodun hedef sözleşmeye uyup uymadığını kapatma sorunudur. Kaynak incelemesi parser'da `FOR EACH STATIC` kipinin olmadığını, ARRAY MIR yolunun öğeleri döngü içinde okuduğunu gösteriyor. Ölçüm sahibi diğer ajan olduğundan Codex derleme/test başlatmaz; kaynak kodda kanonik AST/iterator kipini ve lowering'i tamamlar, sonra tek kabul sahibine aktarır. Kapanış için tüm motorlarda aynı test kümesi ve hata tanıları gerekir.

`CALL(API)` ve `CALL(DLL)` ikisi de AST/MIR ve FFI yolunda açıkça bulunuyor. Native/runtime API biçimi uzantısız kütüphane adına `.dll` ekliyor; diğer imza/argüman doğrulamaları ortaktır. Tasarım metninde bu fark ve API örneği korunmalı. Önişlemci `ALIAS` metin genişletmesidir; normal dil `ALIAS` sembole alternatif addır; `SHADOW` ad gölgeleme politikasıdır. Bunlar ayrı katmanlardır. Tüm motor sonuçları tek kabul sahibi tarafından ölçülmelidir.

## 6. Uygulama sırası ve sahiplik

1. **Karar/kod çapraz tablosu:** K/B/R/T/A/E ayrımını her değişiklikte koru; S-112/113/114/115/134/135 kayıtlarını aynı issue altında güncelle.
2. **S-134 lifecycle:** önce kaynakta mevcut COPY/CLONE/RETAIN/DROP ve cleanup yollarını inceleyip eksik halkayı belirle; çözümü canonical MIR’de tut; test/derleme yalnız tek kabul sahibinde çalışsın.
3. **S-134 B4 provider ABI:** sürüm/dependency grammar’ı tasarım kararı gerektirdiğinden sürüm karşılaştırma kuralı ve package root netleşmeden sessiz kural uydurma.
4. **S-114 B5:** Antigravity’nin JS/WAT/WASM işi ile aynı descriptor ve provider ABI’yi paylaş; bağımsız backend semantiği ekleme.
5. **S-115 B7:** yeni tip paketi ancak RATIONAL referans sözleşmesi ve hedef davranışları ölçüldükten sonra; tip özel primitive ekleme.
6. **S-135 / K-01:** kararı uygulamaya geçir: parser/AST `STATIC` kipini taşır; snapshot/live/no-copy semantiği canonical MIR sözleşmesine bağlanır; tek kabul sahibi tüm motorları ölçer.

Codex kaynak değişikliklerini ve ortak iş planını yönetir. Bir kişi/ajan derleme ve bütünleşik kabulü yürütür. Claude/Antigravity/Gemini yamaları amaçları ve dosya çakışmaları anlaşılmadan uygulanmış sayılmaz; kayıtları bu belge ve mevcut ortak defterlerle eşleştirilir. RAG/eğitim burada çalıştırılmaz.

## 7. Bu uzlaştırmanın sonucu

- Yerel sözleşme ve paylaşılan karar konuşması tasarım izleme zincirine eklendi.
- Bağlayıcı K kararları değiştirilmedi; T/A maddeleri kabul kararı yapılmadı.
- Birinci sınıf kütüphane tipi tasarımının önemli çekirdeği (manifest/registry → type binding → canonical MIR CALL → provider) kaynakta mevcut; S-112/S-134/S-114/S-115 bütünü kapalı değil.
- Belirlenen somut uyumsuzluk K-01/S-135’tir; ölçüm ve “snapshot” kapsamı netleşmeden davranış değiştirilmeyecek.
- Tasarım kararları güncellendi ve üç kullanıcı metni ilgili belgelere birebir eklendi. Kod tarafında K-01/S-135 uygulaması sıradaki aktif halkadır; derleme/test bu çalışma turunda çalıştırılmayacaktır.
