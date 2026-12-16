# TIP P1 entegrasyon kabul girdileri — 18 Kasım 2026

Durum: **HAZIRLANDI, ÇALIŞTIRILMADI**. Bu klasör çalışma sonucu veya üretim kabul kanıtı değildir. Üretim dosyası değiştirilmedi. Derleme ve test çalıştırma sahibi root Codex'tir.

`tests/turkce_ad/run_tests.py --test-root tests/tip_p1_integration_20261118` biçimiyle uyumludur. Aday derleyici `--uxb`, ayrı kanıt klasörü `--output` ile verilmelidir. Motor adları bu koşucuya göre `AST`, `MIR`, `x64`, `AST-x64`, `JS`, `WASM` yazıldı. 20 program × 6 motor = 120 planlanan ölçüm: 4 normal çalışma, 16 hata reddi.

## Kaynak ve beklenen sonuçlar

- `nan_inf_ieee.uxb`, `ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests/tip_p1_nan_inf/nan_inf_ieee.uxb` dosyasının aynı baytlı kopyasıdır. Beklenen çıktı özgün `cases.json` içinden aynen alındı; yalnız motor adları koşucuya uyarlandı. Özgün paket değiştirilmedi.
- Diğer üç normal program bu görev için türetildi. NaN'ın CSNG/CDBL/ABS/SQR/SQRT/SIN/COS/TAN/ATN/LOG/EXP ve üs işleminde korunması, F32/F64 fonksiyon/dizi/sınıf alanlarından okunması, BOOLEAN saklama/döndürme ve iç içe predicate kullanımı denetlenir. Tamsayı döndüren Tick çağrısı her predicate için tam bir kez çalışmalıdır; `hits` sonucu 3 olmalıdır.
- Üs testi kaynak dilde `**` kullanır. `^` XOR'dur; bu belge kayıtlı olmayan bir `POW()` kullanıcı komutu varsaymaz. POW-NAN etiketi iç işlem ailesini anlatır.
- Sınıf/alan ve fonksiyon/dizi sözdizimi mevcut `tests/turkce_ad/tr07_sinif.uxb`, `tests/turkce_ad/tr11_dizi.uxb`, `tests/wasm_types/float_functions.uxb`, `tests/wasm_types/float_class_array.uxb` örneklerinden alınmıştır. Bu, yeni testlerin altı motorda geçtiği anlamına gelmez.
- Normal sonuç dosyaları ayrıca `expected/*.txt` altında bulunur. BOOLEAN sonuçlar toplama gibi aritmetik işlemle sınanmaz; IF dallarıyla okunur.

## Hata oracle'larının sınırı

`ret_isnan_metin` ve argüman sayısı retleri, özgün paketin iki inline kaynağını dosyaya dönüştürür. Hata metni canlı parser ve ortak tip denetimindeki somut metinden alındı. S-288 rutin adı retleri yalnız üst düzey FUNCTION için üç yeni adın korunmasını sınar.

Provider retleri F80/F128/BIGINT/BIGF/BIGD/BALL/PTR/ANY/OBJECT/VARIANT değişkenlerini bildirir. Beklenen hata **ilgili ISNAN/ISINF/ISFINITE çağrısının** `requires BOOLEAN, fixed-width integer, F32 or F64 operand` tanısıdır. Bildirim/parsing/provider DLL hatası bu testi geçiremez. Desteklenmeyen bir değere sessizce finite sonucu üretmek de geçiş değildir. Bu sınırlama diğer komut ailelerinin veya bu tiplerin genel desteğini kaldırmaz; yalnız yeni IEEE predicate ailesinin ortak kapsamıdır.

**Açık oracle uyuşmazlığı: `ret_nan_atama`.** Özgün pakette `NAN = 5` için parse hatası isteniyor; bu istek korunarak `parse failed` oracle'ı yazıldı. Ancak hazırlık anındaki kaynak, NAN'ı `CALL_EXPR VAL` yapıp bu satırı karşılaştırma içeren `EXPR_STMT` olarak kabul edebilir (`parser_stmt_registry.fbs` ParseExpressionStatement). Bu nedenle kaynakta mevcut bir reserved-constant atama hata mesajı varmış gibi yeni metin uydurulmadı. Bu test tasarım niyetini taşır; çalıştırıldığında başarısız olabilir. Root'a bildirildi. Yalnız hatayı susturmak için başarı beklentisine çevrilmemelidir; üretim politikası netleştiğinde açık tanı ve oracle birlikte gözden geçirilmelidir.

## Eğitim/RAG doğruluk notu

Bu veri **çalıştırılmamış test girdisi ve beklenen davranıştır**. Üretim PASS, tam IEEE uyumu, bütün provider desteği veya yeni derleyicinin başarılı olduğu etiketiyle eğitim verisine alınamaz. PROVENANCE.json kaynakların hazırlık anındaki SHA256 değerlerini ve test girdilerinin kimliklerini kaydeder; daha sonraki kaynak değişikliği bu tarihli kimliği kendiliğinden güncellemez. Gerçek kabul için root koşucusunun aday derleyici SHA'sı ve ham sonuçları ayrıca bağlanmalıdır.


## Root additions before compiler freeze

Current suite:23programs/138enginecells. Added six actually observed ULP witnesses (literal/VAL/fold), explicit CINT arithmetic (corrected third oracle to-2; original expected retained), and S505 unary-BOOLEAN compatibility plus numeric parent expressions. Original20-program provenance remains historical; these later additions have separate root proof/witness records.


## V2 ölçümü ve sonraki girdiler

V2 `e2db7176...` ile ilk23program/138hücre:113PASS25FAIL. Hamkanıt `build/tip_p1_integration_e2db_20261118/summary.json`. Yukarıdaki HAZIRLANDI etiketi tarihsel hazırlık durumudur; son ölçüm onu günceller. ANY ve VARIANT bildirimleri bu adayda bilinmeyen tip olarak parserda reddedilir; onların iki testi artık yalnız tip kullanılabilirliği reddidir, predicate operand kapısı kanıtı değildir. Geçersiz U8/U16/U32/U64 değişken adları düzeltildi; çıktı beklentisi değişmedi. Orijinaller tests/tip_p0_p1_20261118/historical altında korunur. GenişI64/U64 WASM önkoşulu S085 nedeniyle ayrıca açık, bu testin başarısızlığı saklanmaz.

24.program `float_power_and_virtual_return`: değişkenF64 üslerinde negatif/kesirli üs ve negatif taban; virtualF64metot NaN dönüşü. Yeni toplam24program/144hücre. Girdiler sonraki adayda ölçülecek; V2sonucuna eklenmez.

## KAPSAM-067 güncellemesi

P6 adlandırması ve 24 Kasım dil sözleşmesindeki `DIM x AS ANY`
bildirimi uygulanınca `ret_provider_any` yeniden ISINF operand denetimine
ulaşır. Bu yüzden güncel cases.json yalnız ISINF tür tanısını kabul eder.
`ret_provider_variant` ise P6 gereği hâlâ ayrıştırıcıda reddedilir.
PROVENANCE.json ilk teslimin tarihsel kaydıdır. Yeni testler
`tests/any_binding` ve `tests/p1b_ieee_provider_guard` altındadır.
