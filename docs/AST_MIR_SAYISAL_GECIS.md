# AST ve MIR sayısal geçişi

Kaynak sürüm metedinler/uXBasic main 171d320 ve 16 Aralık src paketi. Bu çalışma, doc/tasarim altındaki ortak kanonik MIR hedefini esas alır. Derleyicinin farklı hedeflerinde kod üretimi ve çalışma zamanı desteği ayrı ayrı doğrulanmalıdır.

## Bir düğüm veya komut nasıl bulunur?

- AST için `src/parser/ast_kind_table.fbs` dosyasında eski adı veya `UXB_AST_KIND_` sabitini arayın. Mevcut sayıları koruyun. Yeni satırı sona ekleyin ve `ast_kind_index.fbs` içindeki son kimlik sınırını güncelleyin. `kindId` normalize edilmiş adı, `kindExactId` tam yazımı eşleştirir. Bilinmeyen adlar sıfır kimliğine düşer ve özgün yazım korunur.
- MIR için `src/mir/mir_opcode_catalog.bi` dosyasındaki satırda ham yazım, kayıtlı olma durumu, kanonik hedef ve JS, WASM, x64 karşılıkları birlikte bulunur. Örneğin REDIM mevcut diziyi boyutlandırır. ARRAY_NEW farklı bir işlemdir. Bir yazımın tabloda bulunması tek başına yürütme desteği vermez.
- Yeni kimliği UXB_OPID_MAX sınırının bir üstünden atayın, sınırı güncelleyin. Eski kimlikler değişmez. Satırları yazıma göre ASCII sıralı tutun ve son sütundaki arama sırasını 1’den başlayarak yenileyin. Bu iç numaraları dosyaya yazmayın. JSON ve tanılama geriye uyumlu adları kullanır. Dinamik yüzeyler için eski çözümleme yolu sürer.
- `src/mir/mir_instruction_record.fbs` tek komut kaydıdır. UXBMIRInstructionRecord, MIRIRInstruction için uyumluluk adıdır. resultName ve sourceLine gibi alanlar result ve srcLoc verilerine erişir. Semantik geçiş kaydı kopyalar, yürütme türünü ve komutunu çözer. Blok etiketleri ve ABI için gereken dönüşümler köprüde kalır.
- Komut ve düğüm oluştururken opcode ve kind özelliklerine yazın. Geçişlerde opcodeId, UXBMIRCanonicalId ve kindId okuyun. Eski metin alanlarına karşılık gelen özellikler özel yazımları da korur. Eski ikili kayıt yerleşimine bağımlı bileşenler yeniden derlenmelidir.

## Tekrarlanabilir kontroller

FreeBASIC 1.10.1, Python 3, PowerShell ve Node.js ile depo kökünden Linux üzerinde çalıştırın.

```sh
python3 tools/audit_numeric_ir.py --strict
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

## İkinci geçiş ve denetim

* ASTNode.opId tam yazımı temsil eder. Kayıtlı işlem yazımları metin kopyası tutmaz. Küçük harfli veya özel bir yazım özgün haliyle saklanır. Token.tokKind farklı bir sözlüktür. Parser bu alanı TOK_IDENT, TOK_OPERATOR ve diğer TOK sabitleriyle karşılaştırır.
* UXBAstExactKindId ve UXBExactOpcodeId harf büyüklüğünü ve boşlukları korur. Her iki dizin de çakışmalarda bir sonraki yuvayı arar ve eşleşen yazımı kontrol eder. Metinden sayıya geçişte bu kontrol gerekir. MIR sıralama sütunu çalışma zamanında aranmaz.
* ast_legacy_keys.bi ve op_legacy_keys.bi, eski kod yollarında karşılaşılan 45 düğüm ve 83 işlem ya da kip yazımı için negatif eşleştirme anahtarları verir. Bunlar yürütülebilir MIR komutları değildir. Yeni kayıt eklerken dizin alt sınırını ve kapasite kontrolünü güncelleyin. Aynı yazım iki tabloda bulunmamalıdır.
* MIR komutunu sabitle kurmak için SetOpcodeId kullanın. Bu yöntem önceki özel yazımı temizler. Geçersiz kimlik sıfıra döner. MIR komut grubu ve yorumlayıcının yürütme kararı sayısaldır. Bileşik atama işlemleri temel işlem kimliğine tek tablodan çevrilir. Kaynak etiketi okunurken sourceTag üretilir ve tanılama için özgün metin tutulur.
* 1cee499 ile karşılaştırmada 763 yazım ile boş girdi hem özgün biçimiyle hem de küçük harfe çevrilip boşluk eklenerek sınandı. 1.528 satırda grup, doğrulama kuralı, sonuç türü, yan etki, çalışma zamanı ve yerleşim gereksinimi, yorumlayıcı kararı, işleyici, kategori ve beklenen operand sayısı eşleşti.

Denetim betiği Git dizinindeki dosyaları okur. FreeBASIC kaynaklarında çok satırlı koşulları birleştirir. Sabit AST ve MIR adlarıyla karşılaştırma, Case ve alan erişimi kalıplarını arar. --strict tanınan yönlendirme kalıpları için hata kodu verir. Kaynak metaverisi, katman adları ve özgün yazım testleri inceleme çıktısında kalır. Bu statik kontrol, dolaylı metin akışını veya üretilen kodu kanıtlamaz.

16 Aralık ek arşivlerinde src2 altındaki çalışma zamanı kaynakları depoyla eşleşti. src3 içindeki 93 eski .uxbh dosyasının .uxmh karşılıkları uzantılar uyarlanarak doğrulandı. Derleyicinin dosya türü kaydı .uxbh kabul ettiği için bu yollar da eklendi. .uxmh kopyaları geriye uyumluluk için korundu. i18n ve IDE sözleşmesi eklendi. Windows ikilileri ve derleme günlükleri taşınmadı.

## Kalan kapsam

Komut ve düğüm yönlendirmesi, alan taraması ve temel tür doğrulaması sayısal kimlikler kullanıyor. Kaynak metin çözümleme, dinamik yüzeyler, bazı yerel yardımcılar, imza kuralları, kullanıcı tanımlı operatörler ve sembol başvurularında metin yolları sürüyor. Tam bir sayısal ikili MIR biçimi veya tüm sembollerin küresel numaralandırılması bu sürümde yoktur.

## Tasarım notlarının sonraki aşamalara etkisi

Yeni bir işlem için önce mevcut sözlük ve takma adlar taranır. Kimlik sıralama konumundan bağımsız kalır. Yeni bir hedef, işlem anlamını yeniden tanımlamadan aynı kaydı tüketir. Hedefte desteklenmeyen işlem açık hata vermelidir.

Bir sonraki geçişte sembol, geçici değer ve çalışma zamanı hizmeti için ayrı kimlik alanları gerekir. Sembolün kapsamı ve bildirildiği tür, değerin ömrü ve hizmetin çağrı sözleşmesi ayrı doğrulanmalıdır. BYREF için adreslenebilirlik ve özgün tür korunmalıdır. Kaynak konumu ve yazım tanı ile dışa aktarma için saklanır.

System V ve Windows çağrı kuralları hedef katmanında ele alınır. Linux ELF programlarının Ranix üzerinde sınanması ayrı bir uyumluluk kontrolüdür. MIR üzerinden C üretimi bu geçişin bağımlılığı değildir.

## Ek test paketi ve çalışma zamanı

uxwasmrt arşivinde 339 dosya bulundu. Depodaki 315 dosyanın içerikleriyle karşılaştırıldı. 24 ek dosya Windows ikilileri, bağlantı dosyaları ve Wasmtime dağıtım arşividir. Wasmtime 45.0.3 paketinin SHA-256 özeti wasm.lock.resolved.json kaydıyla eşleşti. Harici ikililer kaynak sürümüne eklenmedi.

xtestx/_runners/run_xtestx_expected_tests.py ile generated_expected_surface/_expected/expected_manifest.json içindeki 142 örnek çalıştırılabilir. Çalışma dizini depo kökü olmalıdır. Beklenen değerler korunmuştur. Başlık dosyalarına işlev gövdesi konulamadığından GEN_ADD tanımı common_math.uxb dosyasına ayrıldı. Bu örnekler ile genel başlık örneği mevcut dosya türü sözleşmesine uyarlandı.

MIR, DIM için dizi adımını yalnızca DIM_BOUNDS varsa sorgular. Bu denetim BIGF(256), BIGD(80), BALL(256) gibi duyarlığı belirtilmiş skaler türleri dizi elemanı gibi işlemeyi önler. x64 çağrı hazırlığında parser ile aynı sayısal çağrı kuralı kullanılır. Windows x64 çağrı testinde beşinci argüman ilk yığın yuvasını kullanır. Altıncı argüman ile hizalanmış alan 56 bayta çıkar.

uxr_runner_package dizininde özgün manifest ve tanımladığı 24 dosya bulunur. Paket içindeki araçlar ve örnekler kendi sürümlerine aittir. Tohum manifesti beş örnek yol tanımlar. Ayrı tests arşivinin tamamı bu paketle gelmez.

## 16 Aralık kaynak paketiyle ikinci doğrulama

AST türünü bilen çağrılar çocuk araması için `UXBAstFirstChildById` kullanır.
Dördüncü parametre 1 olduğunda `kindExactId` aranır. Öntanımlı arama
`kindId` kullanır. Arama en çok havuzdaki düğüm sayısı kadar adım atar.
Bilinmeyen uzantıların adlarını sıfır kimliğiyle birbirine eşitlemeyin.
AST yorumlayıcısının rutin, görev, kontrol akışı ve hizmet seçimleri de
`UXB_AST_KIND_*` sabitlerini kullanır.

MIR yorumlayıcısı kanonik opcode metnini her komut için saklamaz.
Grup ve yürütme kararı sayısal kimliklerden gelir. Kayıt dışı komutların
tanı yolu, kaynak etiketleri, dışa aktarma ve eski dosya biçimleri için
metin desteği sürer. `python3 tools/audit_numeric_ir.py --strict` sabit adla
çocuk aramalarını ve eski ASTK sabitleriyle seçimleri de denetler. Bu statik
tarama dinamik metin kullanımının tümü için bir ispat değildir.

## Linux üzerinde Windows x64 denemesi

Full deposunda FreeBASIC 1.10.1, Clang 19, MinGW-w64 POSIX, NASM ve Wine64
kullanıldı. FreeBASIC kaynak dizininde Windows çalışma zamanını oluşturun.

```sh
make CFLAGS="-O2 -DDISABLE_FFI" TARGET=x86_64-w64-mingw32 lib/freebasic/win64/fbrt0.o lib/freebasic/win64/libfb.a
```

Full depo kökünde bu dizini gösterip boş bir çıktı dizini seçin.

```sh
export FB_WIN64_LIB=/path/to/freebasic/lib/freebasic/win64
FBC=fbc UXCLANG=clang-19 WINE=wine64 tools/linux_win64_smoke.sh /tmp/uxb-win64
```

Betik `uxb.exe` ve standart `uxb_runtime.dll` üretir. ADIM17 hello ve math
örneklerini önce yorumlar, sonra MIR üzerinden NASM çıktısı alır. NASM ile
nesne dosyalarını oluşturur, MinGW ile bağlar ve iki EXE çıktısını Wine ile
sınar. Bu yöntem Windows üzerinde doğrudan çalıştırmayı veya FreeBASIC
ThreadCall desteğini doğrulamaz. Linux ELF için Linux deposundaki
`linux/build_linux.sh`, `linux/test_numeric_ir.sh`, `linux/test_elf64.sh`
ve `linux/run_tests.sh` kullanılır.

## MIR örnekleri ve beklenen tanılar

Linux deposunda `python3 tools/check_mir_cases.py` komutu 159 örneği
ayrı geçici dizinlerde işler. Full deposunda aynı denetimi çalıştırmak için
`--compiler ../uXBasiC-Linux/linux/run_uxb.sh` eklenebilir.
`tests/compiler_consolidation/mir_cases.tsv` içinde OK yalnızca MIR üretimi
ve doğrulamasını ifade eder. Örneğin çalışma sırasında sözleşme ihlali
oluşturan üç programın MIR üretimini geçmesi gerekir.

40 ret için hem hata çıkışı hem tanı metni aranır. Bu liste dil tasarımının
yerine geçmez. Özellikle `typed_ptr_literal.uxb` için arşiv koşucusunda
açık beklenti bulunmadığından I32 sabitinden PTR TO I32 türüne örtük
atamanın reddi mevcut davranış olarak kaydedildi. Özyinelemeli TYPE örneği
LOOP anahtar sözcüğüne takılmadan doğrudan değer döngüsünü sınar.

`linux/run_tests.sh tests/r2_contracts tests/r2_typed_collections` ile
sözleşmeler ve tür parametreli koleksiyonlar AST, MIR ve JS üzerinde
denetlenir. Hata örnekleri sıfırdan farklı çıkış ve eşleşen tanı gerektirir.
Koleksiyon tanılarında argümanlar kaynak çağrısındaki sıraya göre 1'den başlar.

## AST ve MIR kimliklerini yeniden kullanma

Kanonik bir AST düğümünde tür kararı için doğrudan `kindId`, operatörün
tam yazımı için `opId` kullanılabilir. Kayıtlı MIR komutunda `opcodeId`
zaten kırpılmış ve büyük harfe çevrilmiş adın kimliğidir. Karar verirken
komut metnini okuyup aynı adı tekrar aramak gerekmez.

Eski çağrıların yazım kurallarını koruyan AST özellikleri aşağıdadır.
Bu özellikler kayıt boyutunu değiştirmez.

| Özellik | Önceki eşleştirme |
|---|---|
| kindUpperId | Türü boşluklarını koruyarak büyük harfe çevir |
| kindNormalizedId | Türü kırp, büyük harfe çevir, eski negatif anahtarları da tanı |
| opUpperId | Operatörü boşluklarını koruyarak büyük harfe çevir |
| opTrimmedId | Operatörü yalnızca kırp |
| opNormalizedId | Operatörü kırp ve büyük harfe çevir |

Kanonik olmayan yazımlarda gerektiğinde özgün metin kullanılır. Örneğin
`" add "` için yalnızca kırpma ve yalnızca büyük harfe çevirme ADD
kimliğini üretmez. İkisini birlikte uygulayan özellik ADD kimliğini verir.
`tests/compiler_consolidation/numeric_ir.bas` bu özellikleri katalog boyunca
eski eşleştirme sonuçlarıyla karşılaştırır. Statik tarama doğrudan alan
üzerinden yapılan tekrar aramalarını da bildirir. Yerel değişkenlere
aktarılan tüm metinlerin kaynağını izleyen bir veri akışı analizi içermez.
