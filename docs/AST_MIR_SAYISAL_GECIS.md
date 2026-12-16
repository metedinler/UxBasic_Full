# AST ve MIR sayısal geçişi

Kaynak sürüm metedinler/uXBasic main 171d320 ve 16 Aralık src paketi. Bu çalışma, doc/tasarim altındaki ortak kanonik MIR hedefini esas alır. Derleyicinin farklı hedeflerinde kod üretimi ve çalışma zamanı desteği ayrı ayrı doğrulanmalıdır.

## Bir düğüm veya komut nasıl bulunur?

- AST için `src/parser/ast_kind_table.fbs` dosyasında eski adı veya `UXB_AST_KIND_` sabitini arayın. Mevcut sayıları koruyun. Yeni satırı sona ekleyin ve `ast_kind_index.fbs` içindeki son kimlik sınırını güncelleyin. `kindId` normalize edilmiş adı, `kindExactId` tam yazımı eşleştirir. Bilinmeyen adlar sıfır kimliğine düşer ve özgün yazım korunur.
- MIR için `src/mir/mir_opcode_catalog.bi` dosyasındaki satırda ham yazım, kayıtlı olma durumu, kanonik hedef ve JS, WASM, x64 karşılıkları birlikte bulunur. Örneğin REDIM mevcut diziyi boyutlandırır. ARRAY_NEW farklı bir işlemdir. Bir yazımın tabloda bulunması tek başına yürütme desteği vermez.
- Yeni kimliği UXB_OPID_MAX sınırının bir üstünden atayın, sınırı güncelleyin. Eski kimlikler değişmez. Satırları yazıma göre ASCII sıralı tutun ve son sütundaki arama sırasını 1’den başlayarak yenileyin. Bu iç numaraları dosyaya yazmayın. JSON ve tanılama geriye uyumlu adları kullanır. Dinamik yüzeyler için eski çözümleme yolu sürer.
- `src/mir/mir_instruction_record.fbs` tek komut kaydıdır. UXBMIRInstructionRecord, MIRIRInstruction için uyumluluk adıdır. resultName ve sourceLine gibi alanlar result ve srcLoc verilerine erişir. Semantik geçiş kaydı kopyalar, yürütme türünü ve komutunu çözer. Blok etiketleri ve ABI için gereken dönüşümler köprüde kalır.
- Komut ve düğüm oluştururken opcode ve kind özelliklerine yazın. Geçişlerde opcodeId, UXBMIRCanonicalId ve kindId okuyun. Eski metin alanlarına karşılık gelen özellikler özel yazımları da korur. Eski ikili kayıt yerleşimine bağımlı bileşenler yeniden derlenmelidir.

## Tekrarlanabilir kontroller

FreeBASIC 1.10.1 ile depo kökünden Linux üzerinde çalıştırın.

```sh
fbc -exx -i . tests/compiler_consolidation/numeric_ir.bas -x /tmp/uxb_numeric_ir
/tmp/uxb_numeric_ir
pwsh -NoProfile -File tools/validate_test_naming.ps1
node tests/libraries/uxwasmrt/browser_bridge_smoke.mjs .
```

Sayısal test 218 AST türünü ve 763 MIR yazımını ve 33 yürütme türünü dolaşır. Eski adlar, bilinmeyen girdiler, çocuk araması, kayıt kopyası, son operand, kaynak konumu ve hedef yönlendirmesi denetlenir. WebAssembly testi mevcut örneği çalıştırır.

Geçiş sırasında ayrı bir karşılaştırma çalışmasında 738 girdinin eski ve yeni tanınma durumu, kanonik adı, grubu, sonuç türü ve üç hedef eşlemesi aynı çıktı. Eksik file_type_registry.fbs nedeniyle bu karşılaştırmada iki tarafta dosya uzantısı algılama kapsam dışı tutuldu. Eski ve yeni aritmetik ve karşılaştırma yolları 738 yazım, üç sayı türü bileşimi ve iki işlem ailesinde karşılaştırıldı. 4.428 karşılaştırma aynı sonucu verdi. Test girdileri 7 ve 2 ile 7,25 ve 2,5 değerlerinden seçildi. Bildirilen türe daraltma bu çalışmaya dahil edilmedi.

## 16 Aralık kaynak birleştirmesi

İlk arşivdeki 34 ek FreeBASIC modülü ve değişen 17 dosya karşılaştırıldı. Eski rapordaki 29 eksik include tamamlandı. İki üretilmiş .asm ve .o dosyası alınmadı. S-766 ad dizinleri korundu. AST tek argümanlı bir yöntem çağrısını dizi erişimi olarak ele almadan önce yerleşim bilgisinden alanı doğrular. Böylece yan etkili argüman iki kez çalıştırılmaz.

Yürütme türlerinin tek sayısal kaynağı src/mir/mir_type_catalog.bi dosyasıdır. Doğrulayıcı resultTypeId ve operandTypeIds kullanır. Bildirilen tür adları, işaretçi hedefleri, kullanıcı türleri ve dışa aktarılan özgün yazımlar saklanır. NAMED tek bir taşıyıcı sınıfıdır. Sembol tablosundaki farklı kullanıcı tipleri bu sınıf üzerinden eşit kabul edilmemelidir.

Linux ve Win64 hedefleri için FreeBASIC ile kaynak denetimi yapıldı. Win64 üzerinde bağlama ve çalıştırma ayrıca yapılmalıdır. Linux uyumluluk kodu ve ELF hedefi uXBasiC-Linux deposunda tutulur.

## Kalan kapsam

Komut ve düğüm yönlendirmesi, alan taraması ve temel tür doğrulaması sayısal kimlikler kullanıyor. Kaynak metin çözümleme, dinamik yüzeyler, bazı yerel yardımcılar, grup ve imza kuralları, operatörler ve sembol başvurularında metin yolları sürüyor. Tam bir sayısal ikili MIR biçimi veya tüm sembollerin küresel numaralandırılması bu sürümde yoktur.

## Tasarım notlarının sonraki aşamalara etkisi

Yeni bir işlem için önce mevcut sözlük ve takma adlar taranır. Kimlik sıralama konumundan bağımsız kalır. Yeni bir hedef, işlem anlamını yeniden tanımlamadan aynı kaydı tüketir. Hedefte desteklenmeyen işlem açık hata vermelidir.

Bir sonraki geçişte sembol, geçici değer ve çalışma zamanı hizmeti için ayrı kimlik alanları gerekir. Sembolün kapsamı ve bildirildiği tür, değerin ömrü ve hizmetin çağrı sözleşmesi ayrı doğrulanmalıdır. BYREF için adreslenebilirlik ve özgün tür korunmalıdır. Kaynak konumu ve yazım tanı ile dışa aktarma için saklanır.

System V ve Windows çağrı kuralları hedef katmanında ele alınır. Linux ELF programlarının Ranix üzerinde sınanması ayrı bir uyumluluk kontrolüdür. MIR üzerinden C üretimi bu geçişin bağımlılığı değildir.
