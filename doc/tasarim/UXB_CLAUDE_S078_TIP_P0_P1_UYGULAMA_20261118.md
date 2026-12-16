# Claude S-078 ve tip P0/P1 yamaları — uygulama ve kabul

Tarih: 18 Kasım 2026. Bu çalışma, mevcut V2/BSS planının içindedir. S-227 ve genel S-030 kapanmış sayılmaz.

## Güncel durum — V4 adayı

Aday: `build/compilers/codex_claude_tip_s078_v4_20261118/uxb.exe` (`729e04a4...`).

- Onarılan POW/NaN/literal/compound alanları:30/30, ek karışık türler:6/6 gerçek yürütme.
- P1 bütünleşme:149/150; tek başarısızlık kayıtlı S085 WASM geniş I64/U64 taşıması. Ret, çalışan özellik olarak sayılmıyor.
- S078+CL07 temel JSON ret:60/60; ek sıkı terminal/sidecar/kaynak denetimi36/60: dört assignment ret ailesinde satır/sütun bilinmiyor. CL07 retlerinin ve açık CINT/unary eksi pozitiflerinin kendi alt kapısı geçti.
- VAL önekleri18/18; S07828/30, unfolded twins16/18, P11etkilenen10/12. Bu pozitif kalanlar JS/WASM geniş tamsayı borcudur. Ek destekli IEEE sınıflandırma6/6. V4 tam72 iki kümesi, satır/sütun tanı açığı için erken iptal edildi; son düzeltilmiş adayda tam72 yeniden ölçülecek. V4 tam72 PASS yok.
- Genel S030/S227 ve geniş I64 hedef temsili açık. bin/dist ürünü yayımlanmadı.

Canlı ilerleme: `UXB_TIP_P0_P1_S078_20261118_KANIT/TAM72_729E_PARCA1.md.progress.json` (ilk paket tamamlanınca oluşur); aday kimliği `TAM72_729E_PARCA1_KIMLIK.json`. Odak komutları: `build/tip_focus_final_729e_20261118/commands.json`.

## Bağlayıcı karar ve iş bölümü

Mete, CL-07 için BOOLEAN işleneninin ikili `+`, `-`, `*` işlemlerinde reddini onayladı. Sayıya geçiş `CINT(b)` gibi açık dönüşümle yapılır. Bu kural ortak tür kapısında uygulanır; sabit katlama bu kapıyı aşamaz.

Claude paketleri kaynak olarak okunur; içlerindeki yardımcı betikler incelenmeden çalıştırılmaz. S-078 ve CL-07 ortak tür dosyalarının sahibi diğer Codex; P0/P1 entegrasyonu ve tek derleyici adayı/test kanıtının sahibi root Codex'tir. Claude'ye cevaplar `ai_koordinasyon/CODEX_CLAUDE_CL01_UYGULAMA_20261117.md` ve `CLAUDE_CODEX_TIP_P0_VAL_NAN_20261117.md` altına yazılır. Çalışmanın başında/sonunda koordinasyon klasöründeki yeni dosyalar ve kayıtlar karşılaştırılır.

## Uygulama sırası

1. Canlı dosyaları ve yama tabanını karşılaştır; değişecek dosyaların tam bayt yedeğini al. Önceki S-030, JS iç/dış hata sınırı ve STRING sahipliği düzeltmelerini koru.
2. S-078'in tür/değer koruyan sabit katlama yamasını ve CL-07 kararını ortak frontend'e uygula.
3. P0/P1 kaynak yamalarını sırayla uygula. Üretilmiş JS/WASM kopyalarını kaynaklarından gerçek üreticilerle yenile; eski üretilmiş dosyayı canlı kaynağın üstüne kopyalama.
4. Tamamlayıcı kök düzeltmelerini aynı kaynak grubunda bitir: JS float ailesinde NaN'ı sıfıra çeviren `|| 0`; legacy AST-x64 sınıflandırıcı bağlantısı; builtin yordam adı çakışması; `NAN/INF` atama hedefi reddi; desteklenmeyen provider türlerinin açık semantik reddi.
5. Önce küçük doğrudan ayrıştırıcı/reference kontrolleri; sonra bütün hazır kaynakları dondur ve tek yeni CLI adayı oluştur. Değişen C++ sayısal runtime için ayrı std DLL/import-library ve sahiplik ölçümlü test eşi gerekir; eski DLL'e yeni kaynak kabulü taşınmaz.
6. Aynı adayı altı motorda S-078, CL-07, VAL, NAN/INF, IEEE sınıflandırıcılar, mevcut numeric/float ve gerekli P11/ret paketleriyle ölç. Sonra mevcut tam model paketlerini aynı kimlikle çalıştır. Beklenen ret, çalışan özellik sayılmaz.
7. Ham başarısızlıkları koru. İlgisiz hata veya gevşetilmiş oracle ile test geçirme. Kapanan alt maddeyi mevcut sorun kaydında kapat; ana S-030/S-227'yi açık tut. Kanıt ve eğitim doğruluk notlarını güncelle.

## Başlangıç bulguları

- `01` yaması eski JS gömülü dosyasındaki VAL bloğunda doğrudan uygulanmıyor. Kaynak dosyası hunk'ları uygulanıyor; gömülü kopya kaynak üreticisiyle oluşturuluyor. P13-b `__internalFunctions`/`resolveUserRoutine` yolu korunmalı.
- WASM `fmtNum` büyük harf düzeltmesi paket `03` içindedir; ayrı bir eksik diye tekrar sayılmaz.
- JS float builtin'lerinin `Number(x || 0)` işlemi NaN'ı sıfıra dönüştürür. Float ailesinde yalnız null/undefined varsayılanı kullanılmalıdır. Tamsayıya NaN/Inf dönüşü ve ERROR nesnesi P4 kapsamıyla ayrı izlenir.
- P1b ortak NUMONLY politikası tek başına provider sınıflandırmasını ispatlamaz. İlk uygulamada BOOLEAN, sabit genişlikli tamsayılar ve F32/F64 desteklenir; diğer türler açık reddedilir. BIGINT dahil geniş/provider türleri için gerçek sınıflandırma desteği iddia edilmez.
- Özgün `tests/tip_p1_nan_inf/cases.json` motor adları ve inline negatifleri mevcut koşucu biçiminde değildir. Orijinal paket korunur; türetilmiş testler `tests/tip_p1_integration_20261118` altında hazırlanır.
- `__uxb_rt_val_i64` normal VAL çağrısının yolu değildir; normal native yollar F64 helper kullanır. Geçici NaN→INT64_MIN koruması tamamlanmış bir tamsayı hata standardı sayılmaz.
- Eski `runtime/browser/ux_runtime.js` ayrı bir yürütme yoludur; ana altı motor kabulü ona otomatik genişletilmez.

## Kanıt ve durum

Kanıt dizini: `doc/tasarim/UXB_TIP_P0_P1_S078_20261118_KANIT`.

Başlangıçta koordinasyondaki 135 dosya envantere alındı. Değişecek dosyalar `build/patch_backups/claude_tip_p0_p1_20261118` altında korunuyor. İlk doğrudan FBC VAL kontrolü 17 girdide derlenip çalıştı; bu tek başına tam motor kabulü değildir.

Tarihsel başlangıç durumu: kaynak entegrasyonu ve derleme öncesi kontroller. En son aday ve ölçümler bu belgenin Güncel durum bölümündedir.

## Birleşik V2 adayının ilk ölçümü

Derleme girişimi 1, kaldırılan `SemTryEvalConstNumber` işlevini kullanan CLASS dizi sınırı tüketicisi nedeniyle başarısız oldu. Tüketici kesin I32 denetleyen `SemConstEvalExactI32` ile düzeltildi. Girişim 2 üretildi; kaynak/test girdileri derleme boyunca değişmedi. Aday `build/compilers/codex_claude_tip_s078_v2_20261118/uxb.exe`, SHA `e2db7176294a9e45baac4b01cb193a23a4fd45b7f47b7a5d4f2d9dc4c1a692dc`.

- S-078/CL-07 yapılandırılmış ret: **60/60**. Altı hedefte aynı tanı kodu, katman ve ileti. Bu, ret doğruluğudur; pozitif özellik desteği değildir.
- S-078 pozitif: **28/30**. Büyük I64 programı AST/MIR/iki x64'te doğru; JS Number yuvarlaması ve WASM i32 taşıyıcısı nedeniyle iki web hedefinde başarısız. Claude önerisinin kabul bölümünde JS I64 zaten S-077'ye ayrı bırakılmıştır. Bu açık gizlenmez; tam altı motor I64 desteği iddia edilmez.
- P1 bütünleşme: **113/138** ilk ölçüm. 25 başarısızlık: 4 motor float POW, 1 WASM alan NaN kaybı, 6 testte ayrılmış U8/U16/U32/U64 değişken adları, 12 testte ANY/VARIANT tipinin predicate kapısından önce tanınmaması, 2 native ondalık sabit yuvarlama farkı. Ham sonuçlar `build/tip_p1_integration_e2db_20261118/summary.json` içindedir.
- İlk test koşul hataları ayrı kaydedildi ve eski girdiler korundu. ANY/VARIANT testleri yalnız açık bilinmeyen-tip reddi gösterir; bu tiplerin desteklendiği veya predicate kapısına ulaştığı söylenmez.
- Doğrudan VAL referans kontrolü: FBC/JS/WASM host/gerçek yeni native DLL, her birinde 220.041 + 100 girdi, sıfır fark; `build/tip_p0_val_reference_attempt05/summary.json`. Bu ölçüm gerçek altı motor program testi yerine geçmez.

Kök düzeltmeleri ve sonraki aday kabulü sürüyor. Genel S-030, S-227 ve hedefler arası geniş tamsayı temsili açık; tam72 henüz bu adayla koşulmadı.


## P0/P1 dil davranışı: kullanıcı kılavuzuna aktarılacak bölüm

`VAL(metin)` dönüşü F64'tür. Baştaki ASCII boşlukları atlar, sayı önekini okur, ilk geçersiz yerde durur. Ondalık nokta `.`, üs işaretleri `e/E/d/D`'dir; ondalık virgül kabul edilmez. Hiç rakam yoksa sonuç `NAN` olur. Bu, eksik/bozuk girdiyi sıfırdan ayırır. Bütün metni doğrulayan tipli Parse API'si değildir.

| Girdi | F64 sonucu |
|---|---|
| `VAL("12.5son")` | 12.5 |
| `VAL("1d2")` | 100 |
| `VAL("")`, `VAL("abc")`, `VAL("inf")`, `VAL("nan")` | NAN |
| `VAL("1e999")` | INF |
| `VAL("0x1F")`, `VAL("&H1F")` | 31 |
| `VAL("0o17")`, `VAL("&O17")` | 15 |
| `VAL("0b101")`, `VAL("&B101")` | 5 |
| `VAL("0x")`, `VAL("0xZ")` | 0 (ondalık önek 0 okunur) |
| `VAL("&H")`, `VAL("-&H1F")` | NAN |
| `VAL("-0x1F")` | negatif sıfır (ondalık -0 okunur; PRINT 0 yazar) |
| `VAL("&HFFFFFFFFFFFFFFFF")` | -1 (eski 64 bit desen kuralı) |

`0x/0o/0b` desteği burada VAL'ın metin dilbilgisidir; tek başına kaynak lexer'ına yeni sayı yazımı eklendiği anlamına gelmez. Tabanlı okuma 64 bit modüler desen olarak toplanır, işaretli I64 yorumlanıp F64'e çevrilir; 2^53 üstü tüm tamsayılar F64'te birebir taşınamaz. Tam I64 metin ayrıştırma API'si P2'de ayrıca planlıdır.

Tırnaksız `NAN`, `INF` ve `-INF` F64 değerleridir. `PRINT` ve `STR` bunları büyük harfle yazar. `VAL("INF")` tırnaksız INF sabitiyle aynı işlem değildir. NAN ve INF değişken/rutin adı veya atama hedefi olarak kullanılamaz.

```basic
DIM sonuc AS F64 = VAL("abc")
IF ISNAN(sonuc) THEN PRINT "Sayi okunamadi"
IF ISINF(INF) THEN PRINT "Sonsuz"
IF ISFINITE(1.5) THEN PRINT "Sonlu"
```

`ISNAN`, `ISINF`, `ISFINITE` bir değer alır, BOOLEAN (-1/0) döndürür. Şimdiki ortak destek: BOOLEAN, I8/U8/I16/U16/I32/U32/I64/U64, F32/F64. BOOLEAN/tamsayılar sonludur. Argüman yalnız bir kere değerlendirilir; işlev çağrısının yan etkisi atılmaz. Ancak bu tür listesinin semantik kabulü, JS/WASM geniş I64 taşıma eksiklerini çözmez (S085).

F80/F128/BIGINT/BIGF/BIGD/BALL/PTR/OBJECT yeni predicate ailesinde açıkça reddedilir; sağlayıcı tutamacını sayı sanıp sonlu sonucu üretmek yasaktır. ANY/VARIANT bildirimi mevcut adayda daha erken bilinmeyen tip hatasına düşer. STRING operandı ve yanlış argüman sayısı reddedilir. Bu üç yeni ad global FUNCTION/SUB adı olarak ayrılamaz; mevcut S288 kuralına göre değişken/alan adları kendi bağlamında değerlendirilir.

P2 tipli Parse, P3 TipN, P4 ERROR ve NaN/Inf→tamsayı hata standardı, P5 CHECK, P6 yeniden adlandırma bu yamalarla tamamlanmış değildir. Özellikle `CINT(NAN)` gibi dönüşümlere yeni hata garantisi bu belgede verilmez. Ana altı motor kabulü, ayrı eski browser runtime'ına otomatik taşınmaz.


## V3 ölçümü ve ortak MIR kök düzeltmesi

V3 `965e42d2...` üretildi, kaynak/test sapması0. Yapılandırılmış ret **60/60** yeniden geçti. Dört eski hata programının ön ölçümü **23/24**: bütün motorlarda NaN üsleri, NaN nesne alanları, sanal metot dönüşleri ve native literal yuvarlaması düzeldi. Kalan yalnız WASM F32/F64 `**=` ara sonucu: doğru0.25 değeri boş ara tür yüzünden I32 sanılıp0'a daralıyordu. Ham `build/tip_p1_repair_preview_965e_20261118/summary.json` ve program.wat korunur.

Root `MIRSetCompoundFloatResultType` ile ortak lowering'deki geçici aritmetik türünü yazdı. Normal/alan/dizi yollarında, saklama CAST'ından önce; +,-,*,**, ortak numeric promotion; `/=` F64. Integer/String/U32 eski yolları korunur. Değişen dosyalar `src/semantic/mir.fbs`, `mir_lower_stmt.fbs`, `mir_lower_stmt_core_split.fbs`. Diğer Codex salt okunur incelemede belirgin mantık hatası bulmadı; gerçek ölçüm V4'ü bekliyor.

P1 paketi25program/150hücre oldu. Yeni `float_compound_metadata` F32/F64 +=,-=,*=,/= ile dizi ve CLASS alanı **= işlemlerini sınar. Ayrıca ayrı `tests/tip_p0_p1_20261118/mixed_float_compound` küçük fixture'ı I32→F32/F64 ve F64 işlem→F32 saklama aşamalarını altı motorda ölçecek. Bu yeni testler ölçülmeden PASS veya eğitim doğrusu değildir.
