# Güncel bridge yorumu — 18 Kasım 2026

Bu küçük ek, source owner'ın ölçüm bittikten sonra yaptığı yorum açıklamasını tarihler. Değişmez V4/6370 paketi korunur. Güncel kaynak ararken aşağıdaki canlı dosya kullanılır; compiler çalışma kanıtı kendi test edilmiş dosya kimliğine bağlı kalır.

- Dosya: `src/semantic/semantic_to_canonical_mir_bridge.fbs`
- Current source SHA256: `7dd25b02ba6add7dfac3b7bc75dac79d6c8acc53208387c3da6ca3f572d43b03`
- runtimeTestedExactSha: **false**
- Tested source SHA256: `7c0a9a4d0eb37ea8a5b03f37c80965d910d1cfa346d8467d37b9d49147d527ec`
- Tested compiler SHA256: `3b1ea955be59eae8961f439dc9a9fb0357db58e42e2a5816af014263488a26d6`
- Tested source snapshot fingerprint: `6370f509660d9262cc2f69e96facb637c2483c2436bda2f3ac95e1ea87a905ed`
- Test proof SHA256: `9dcd7a19b9b9e90cbd7c1d5baaf301f371dca84e7ad24ffeb7127c9c74ce8a63`

Kaynak sahibi bu değişikliği yalnız yorum açıklaması olarak bildirdi. Bağımsız dosya karşılaştırmasında boş olmayan, tam satır yorum olmayan satırlar aynı sırada eşleşti; ham diff `DELTA_V4_COMMENT_ONLY_DRIFT.json` içindedir. Güncel7dd dosyasına eski7c0 runtime kabulü aktarılmaz.

## Doğru metadata açıklaması

`UXBSemanticMIRExecutionType`, `UXBMIRStep4TypeIsKnown(canonicalType)` doğruysa mevcut kanonik türü erken döndürür. Bu yüzden bütün named TYPE etiketlerini OBJECT sayan eski genel yorum güncel açıklama olarak kullanılmamalıdır.

Ölçülen metadata gözlemleri:

- Bare `Point` etiketi → execution `POINT`; declared `Point` korunur.
- Sentetik `TYPE_Point` etiketi → koşullu execution `TYPE_OBJECT`; declared `TYPE_Point` korunur.
- Gerçek parse edilmiş `TYPE TPOINT` bildirimi ve testin eklediği sentetik `LOAD_VAR` metadata'sı → execution/declared `TPOINT`.
- Bu etiket deneyi yeni BASIC sözdizimi veya kayıt dönüşü yürütmesi değildir.

`declaredResultType` kanonik kayıtta bildirilen semantik türü saklar; JSON'da `declared_type` olarak yazılır. Ürün canonical importer'ı, ürün import round-trip'i, aggregate layout transferi ve record RETURN yürütmesi bu kabulde yoktur. S227-A'nın ürün round-trip kapısı açık; semantic fail-closed kayıt dönüşü engeli korunur. S227B copy/drop/rollback ve hidden-slot aktarımı ayrı açık iştir.

Bu ek ve kaynak araması model ağırlığı eğitimi değildir. V1/V2/V3/V4 tarihli paketler değiştirilmez; en yeni kaynak URI eşlemesi `LATEST_RESOURCE.json` içindedir.
