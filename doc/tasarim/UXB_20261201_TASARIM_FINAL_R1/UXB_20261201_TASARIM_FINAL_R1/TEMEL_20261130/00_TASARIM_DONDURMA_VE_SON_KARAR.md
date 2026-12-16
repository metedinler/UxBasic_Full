# uXBasic — Tasarım dondurma ve nihai uygulama sözleşmesi

**Tarih:** 30 Kasım 2026  
**Basamak:** DESIGN-FROZEN — kullanıcı talimatı doğrultusunda uygulamaya geçiş için sonlu tasarım tabanı  
**Kapsam:** 30 Kasım üç kaynak arşivi + birinci denetim D30-00…31, U001…088, N01…15, A01…20, sorun defteri, eski kararlar, önişlemci/META, kütüphane/provider, OOP ve paradigmalara ait tamamlayıcı hükümler.  
**Yetki:** Kullanıcının "önceki kararları tamamla, çelişkileri kaldır, bir noktada tamam de" talebi. Yeni seçilen teknik ayrıntılar F30 kayıtlarıdır; tarihsel kullanıcı kararları gibi gösterilmez.

## 1. Tasarım için bitiş noktası

Bu belge ile **mevcut hedef kapsam için yeni tasarım turu zorunluluğu kaldırılır**. D30 ana sözleşmesi, bu dosyanın düzeltmeleri ve birlikte verilen kaynak dizinleri imalatın başlangıç normudur. BSS'nin mevcut özellikleri, 23 paradigma, 88 U kartı, 124 PP başlığı ve 37 META adayı kapsamda kalır. Daha fazla özellik listesi, yeni anahtar sözcük kataloğu, yeni motor, yeni kütüphane mimarisi veya yeni bağımsız yol haritası hazırlanmayacaktır.

**Tasarım tamam = uygulanabilir hedef, açık davranış, kaynak/yapı dayanağı ve ölçülebilir kabul şartı.** Uygulama tamam = kod + bağımsız test + gerçek hedef kanıtı. Bunlar ayrı statülerdir. Bu oturumda derleyici yeniden derlenmemiş, bağımsız testler yürütülmemiş, proje kaynakları değiştirilmemiştir. Bu yüzden dilin bütün tasarımları kusursuz ya da uygulaması bitmiş ilan edilmez. Bilinen kapsamın dondurulması, ileride bulunabilecek somut eski karar çelişkilerine kapıyı kapatmaz.

### Karar önceliği

1. Son açık kullanıcı kararı; aynı konuya ilişkin daha eski çelişmeyen kullanıcı hükümleri.
2. Kabul edilmiş özgün karar defteri, mevcut özellik tasarımının bağlayıcı sözleşmesi.
3. Bu F30 düzeltmeleri (yalnız kendi kapsamlarında önceki D30 taslak hükmünü değiştirir).
4. D30 ana sözleşmesi ve var olan ayrıntılı hedef belgeleri (birlikte; çelişki durumunda üst sıra).
5. Mevcut kod ve test raporu: uygulamanın kanıtı, tasarım otoritesi değil.

Yeni mühendislik ayrıntısı için karar defteri bulunmuyorsa, mevcut gözlemlenebilir ve doğru davranışı koru; yeni sözdizimi/ABI icat etme. Aynı kaynak tipinde hedefler farklıysa kanonik semantik üzerinden düzelt. Etki tanımlanmamışsa geçici açık ret ver; **var olan hedef özelliği iptal etme veya ret testini pozitif kabul yerine koyma.** Bir açık mesele yalnız gelecekteki üretici algoritmasının, yapılandırma parametresinin veya ölçüm eşiğinin seçimi ise imalat işidir; genel dili tekrar tasarlama gerekçesi değildir.

## 2. Bu turda bulunan gerçek tarihsel çelişkiler

| F30 | Önceki risk | Kaynak dayanağı | Bağlayıcı sonuç |
|---|---|---|---|
| 01 | D30-28/önceki konuşmadaki AST-x64 dondurma veya emeklilik önerisi | `ai_koordinasyon/SORUN_TAKIP.md` S-004, S-409; 15 Eylül ve 11 Ekim açık kullanıcı kararları | Altı kullanıcı yolu korunur. Yalnız eski iç referans yürütücüleri özgün S-004 politikasıyla sınırlanır. |
| 02 | D30-31 eski PP seçicileri için migration profile | `META_BIRLESIK_IMALAT_PLANI_20261020.md` son karar; ana META planı §25.2–26 | `%%PP A/B`, `--pp`, `--preprocessor` tamamen kaldırılmış hedef yüzey; compatibility no-op yok. |
| 03 | S-672 için A/B/C seçimi veya bazı yönergeleri kaldırma | `ONISLEMCI_KAYIT_YONERGELERI_KARAR_20261024.md` ve bir gün sonraki `ONISLEMCI_ETKI_MATRISI_20261025.md` | Kullanıcı 25 Ekim'de A seçti; 124 başlığın tamamı gerçek etki taşıyacak, eski 64 KAYIT başlığı silinmez. |
| 04 | OOP deneysel S-590–593 yeniden onay bekliyor ya da kapsam dışı | S-590…593 güncellemeleri, `OOP_HEDEF_IMALAT_VE_KABUL_20261018.md`, `SORULAR_CEVAPLAR.md` 18 Ekim | Kullanıcı tamamını hedef olarak kabul etti. Nominal + yapısal arayüz, ACTOR CLASS, DATA_PARALLEL, OWNED/BORROWED korunur. |
| 05 | Eski cep kitabındaki kaldırılmış adların tekrar canlı sayılması | `docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER/KESIN_KARARLAR_VE_IPTALLER.md` | `PARALEL`, `THREAD`, `MAGIC` kanonik. `PARALLEL`, `THREAT`, `SIHIRLIMETOT` yeniden alias yapılmaz. |
| 06 | IMPORT ile dış çalışma zamanı çağrısı karıştırılıyor | Aynı kesin karar belgesi ve S-272 | `IMPORT(C/CPP/ASM,...)` build source; DLL/API `DECLARE ... LIB ... ALIAS` / `CALL(DLL/API,...)`. |
| 07 | D30'da kapatılmış VAL tasarımı ile eski registry maddeleri çelişiyor | `src/type_binding/type_builtin_registry.fbs:30–31,136–166`; D30-06 ve Tip P6 | `VAL` tipsiz ve `VALINT` eski registry kalıntıları public başarı anlamına gelmez; tipli VAL tek okuyucu; `_UXB_VAL*` iç adlar korunabilir. |
| 08 | S-135 eski takipte snapshot yok; yeni kaynak var | 29.11 uzlaştırma; D30-09 ve güncel parser/MIR | Karar kapalı, düzeltme/performans/parity açık; STATIC'yi yeniden tasarlama. |
| 09 | RATIONAL manifestin örnek paketi gerçek bağımlılık paketi sayılması | `manifests/library_types/uxmath/rational.library_type.json` (`package_search_test`, `status`); S-112/114/115/134 | Manifest, provider ve gerçek paket kabulü ayrı. Örnek fixture üretim paketi olarak yayımlanmaz. |
| 10 | Kütüphane API'lerini çekirdek komut ve generic tip gibi yeniden üretme | `libs/uxb_library_registry.*`, `libsx/uxcollections/uxcollections.bas`, `library_type_contract.fbs` | Wrapper/ABI/provider ayrımı korunur. Hedef tip binding aynı çekirdek TypeRef üzerinden; kütüphane sembol isimleri uyum adına otomatik değiştirilmez. |
| 11 | Eski NONE/NODE ve NULL/NOTHING kararı | S-554'te 15 Ekim eski karar; D30-06'nın daha yeni 22 Kasım NONE kaydı | Son NONE kararı geçerli; eski ret kararı NONE için geçersiz, NODE çekirdeğe eklenmez. |
| 12 | Klavye sistemi yeni tasarım gerekiyor | V2 kılavuz §13, S-701; eski kesin karar ve `exec_eval_builtin_categories.fbs:1003+` | INKEY yoklama, GETKEY bekleme; imalat hedefi ve aşağıdaki flags/state sözleşmesi. |

### F30-01 — Motorlar ve canonical MIR

Altı ürün yolu: AST, canonical MIR, MIR-x64, AST-x64, JS, WAT/WASM (WAT metin çıktısı ve WASM ikili aynı hedef ailesi). Bunlar kullanıcının S-409 açık kararına göre korunur. S-004'te adı geçen iki ek **iç test/referans** kümesi (semantic `mir_evaluator*.fbs`, `src/interpreter/ast/*` public API) altı ürün yolunun yerine geçmez ve ölü kod değildir. İlki yalnız referans/test gereğinde, ikincisi public contract smoke gereğinde değiştirilir. AST-x64 yeni özelliklerden genel olarak mahrum bırakılmaz. D30'un olası emeklilik hükmü iptal. S-409'un ortak hedef dışı tanı politikası sürer. WAT bağımsız yeni semantik motor değildir; geçerli WAT ve dönüştürülmüş WASM davranışının gerçek doğrulaması gerekir. Kaynak/AST/MIR/hata verisi her hedefte ortak; hedefin gerçek native/host yeteneği farklı olabilir, bu fark explicit capability'dir. C/C++ üretim ayrı önceki hedef olarak kalır, mevcut altıya zorunlu yeni yedinci motor sayılmaz.

### F30-02/03 — Önişlemci ve META dondurma kararı

124 mevcut yönerge ile 37 ileri META başlığı `02_PP_META_KESIN_ENVANTER.md` dosyasında ayrılmıştır. Parser tanıması veya geçmiş 133 test raporu güncel başarı değildir. Kullanıcı 25 Ekim'de A seçti: 124 başlıktan görevini yapmayanlar **işlevlendirilecektir**. A/B seçimi geri eklenmeyecektir. Kaynak `PreproesssorB/` klasör adının kalması tek motor sözleşmesiyle çelişmez; bu yardımcı modül klasörü olabilir. Yeni PP motoru yazılmaz. Önceki 37 adayın bütün başlıkları ileri hedef kalır; hiçbiri sırf katalogda bulundu diye lexer'a no-op olarak eklenmez.

Önce mevcut PP, sonra M2–M10; tek `MetaSession` + kayıt/etki yönlendirmesi. Eski `%%` direktiflerinin `_` içeren kanonik isimleri META/PP sözleşmesidir; çekirdeğin ad kuralını uygulamak için 124 adı topluca yeniden adlandırma. `REM %%` eski yorum ile yeni gerçek meta oturumu ayrımı ana plan §17'deki özel kurallarla yürür. CLI ve parser yönlendirmesi sadece hedef/işleyici destekliyse başarı; hedefe uymayan gerçek security/optimization istekleri ortak tanıyla reddedilir. Özellikle `NOZEROVARS` ve `SECSTACK` mevcut kaynakta hedefe özgü olduğundan bunları olmayan hedefte başarılı güvenlik garantisi diye raporlama. AÇIK nitelik gerçekten uygulanmalı; OFF doğal kapalı durumdur. Doğrulanmış hedeflerde yerel kapsamla sınırlı gerçek etki, diğerlerinde açık target not supported. Bu, S-672'nin "görevi olmayan komut yok" kararı ve S-409'la uyumlu kapatmadır; eski 25 Ekim uygulama notunda bazı hedeflerde yok sayılması artık pozitif destek sayılmaz.

`%%SOURCE_MAP` eski kararın **kaynak etiketi** görevidir; standart debugger source map çıktısı vaat etmez. `MINIFY` davranışı bozmayan dönüşüm, bozuluyorsa başarısızlık; `MD_SAFE` dar HTML escaping politikası, genel web sandbox garantisi değildir. `ENV`, dosya okuma ve host import açık girdiler/bağımlılık/izin modeli ile; kullanıcı kaynak kodunun build root dışına yanlışlıkla yazması engellenir. Bu kurallar S-672'nin görevini gerçekleştirmesini engellemez, doğru yerde denetim sağlar.

### F30-04 — OOP'de kalan dört tasarım artık açık soru değil

Kaynak: 18.10 `ai_koordinasyon/OOP_HEDEF_IMALAT_VE_KABUL_20261018.md` ve S-590…593. Aşağıdaki maddeler o belgenin ilk uygulanabilir önerisini hedef olarak seçer. Yeni bir OOP sistemi yoktur. P3/P7/S-030 bağımlılıkları korunur.

**Yapısal arayüz (S-590).** Açık `IMPLEMENTS` normal nominal denetim olarak kalır; ayrıca arayüzün bütün PUBLIC instance metotlarının **tam imzaları** mevcut sınıfta karşılanıyorsa explicit IMPLEMENTS olmadan da arayüz uyumu mümkündür. STATIC/PRIVATE eşleşme değildir. Kalıtılan yöntem gerçek sahibi ve taban ofsetiyle bağlanır. Kovaryans/örtük sayısal dönüşüm ile yapısal eşleşme ilk sözleşmede yok. Aynı kimlik korunur, wrapper nesnesi zorunlu yaratılmaz. Örnek (hedef sözdizimi):

```basic
INTERFACE IOlculen
    METHOD Deger() AS F64
END INTERFACE
CLASS Sensor
PUBLIC
    METHOD Deger() AS F64
        RETURN 22.5
    END METHOD
END CLASS
FUNCTION Oku(s AS IOlculen) AS F64
    RETURN s.Deger()
END FUNCTION
DIM s AS Sensor = NEW Sensor()
PRINT Oku(s)  ' 22.5 — yapısal arayüz eşleşmesi
```

S-577'nin eski nominal ret testi korunmuş tarihsel kanıttır; yeni destek geldiğinde gerçek pozitif yapısal fixture ekle. Yanlış imza, eksik metot, erişilemez metot, yanlış BYREF ret testleri kalır. `IS` / denetimli `AS` (S-587) nominal ve yapısal arayüz bağlamında bu ortak eşlemeyi tüketir. `SELECT CASE s ... CASE IS k AS Sensor ... CASE NONE ... END SELECT` (S-588) yeni NONE kararıyla uyumludur; mevcut `CASE IS > 5` karşılaştırması ayrı parser koludur. `AS` başarısız dönüşümde `UXB_BAD_CAST`, `IS` FALSE; `NONE` için instance testi FALSE. S-589 `USING f AS Akis = NEW Akis() ... END USING` kapsam kaynak sahibi, `USING Ns` namespace import; `AS` ile ayrıştır. Normal/RETURN/BREAK/THROW/CANCEL yıkım bir kez; N04 uygulanır.

**OWNED/BORROWED (S-593).** Var olan parametre nitelikleri ve owner modeli kullanılır. `SUB Isle(BORROWED n AS Nokta)` çağrı boyunca borrow; okuma ve normal nesne alanı yazma mümkün, DELETE/kaçış/owner transfer yasak. `SUB Al(OWNED n AS Nokta)` sahipliği devralır; çağrı kaynağı aktarılmış ve artık kullanılamaz. Sahiplik transferi örtük sıradan atama değildir; BSS/Model D mevcut `MOVE` yolu kullanılır; explicit transfer ancak geçerli owner lvalue ile. Hedef örnek:

```basic
SUB Isle(BORROWED n AS Nokta)
    n.x += 1
END SUB
SUB Tuket(OWNED n AS Nokta)
    PRINT n.x
END SUB
```

Callee taşınmamış owner'ı normal ve hata bitişinde bir kez bırakır. BYREF ile OWNED/BORROWED farklı eksen; ham PTR için garanti yok; REF yönetilen ömür ayrı. DLL sahipliği explicit ABI açıklaması olmadan çıkarılmaz. Borrow taşıyan closure/task kaçışı izinli owner/lease olmadan reddedilir. S-574 ve S-030 kabul edilmeden yüzeyin çalıştığı ilan edilmez.

**DATA_PARALLEL (S-592).** Eski hedef `CLASS DATA_PARALLEL Parcacik` bağlamsal niteliktir, çekirdek fonksiyon adı değil. Yeni kanonik nitelik üretme zorunluluğu yok; önceki yüzey kullanıcı tarafından kabul edilmiş olduğundan aynen korunur. Dizide alan başına SoA tamponu; elemana erişim owner+indis+generation görünümü. Örnek:

```basic
CLASS DATA_PARALLEL Parcacik
PUBLIC
    x AS F64
    y AS F64
END CLASS
DIM p(0 TO 99) AS Parcacik
p(0).x = 10.0
PRINT p(0).x
```

İlk uygulama düz sabit sayısal alanlar. Managed metin/nesne, kalıtım ve virtual alanlar, daha önce kabul edilmiş kapsam olarak korunur; mevcut owner/layout çözümünü tüketir. FFI AoS isteyen API için açık paketleme/geri yazma; VARPTR ile bitişik AoS varmış gibi davranılmaz. REDIM sonrası view generation, sınır, DELETE ve alias testleri. SIMD mecburiyet değil optimizasyon; `PARALEL` ile veri yarışı yaratılmaz. Ölçülmemiş hız vaadi yok.

**ACTOR CLASS (S-591).** Mevcut TASK/PIPE/owner altyapısını kullanan gerçek tek tüketicili posta kutusu. Dışarıdan alan erişimi yok; normal dış yöntem çağrısı mesaj olarak yürütülür ve yanıtı bekler; sınıf içinde `THIS` çağrısı doğrudan. Aynı gönderen FIFO; gönderenler arasında genel sıralama yok. Default kuyruk 256 öğe (N09 ile aynı başlangıç kapasitesi; bu turdaki F30 uygulama seçimi), doluysa cooperative bekleme/iptal, sessiz drop yok. `SPAWN` mevcut task mekanizması ile çağrı sonucu asenkron alınabilir, yeni SEND keyword gerekmez. Değiştirilebilir borrow aktör sınırını geçmez; value copy veya owner MOVE. Hata yanıtla çağırana; stop/DELETE bekleyen çağrıları iptal eder, yürüyeni işbirlikçi kapatır, join sonrası yıkıcı bir kez. Döngüsel bekleyiş diagnostic; actor scheduler gerektirmeyen CLASS'a indirgenmez.

```basic
ACTOR CLASS Sayac
PRIVATE
    n AS I32
PUBLIC
    METHOD Artir() AS I32
        n += 1
        RETURN n
    END METHOD
END CLASS
```

İlk kapsam bu biçimde sabittir. `UXClazz` ACTOR üretimi gerçek message lowering/provider geldikten sonra yapılır. D30-16 `VALUE/DATA/ENTITY/ACTOR/COMPONENT/NATIVE`, `USES`, `ADAPT/INJECT` hedefleri korunur. `MIXIN ... END MIXIN` ve başlık MIXIN listesi (S-594) ortak sınıf yerleşimi/çakışma modelini tüketir; tek tabanmış gibi gizlice dönüştürülmez. `PREFER/RENAME/EXCLUDE` ve tek paylaşılan G (S-555/595, D30-15) aynen kalır. Bu kararlar S-590–593 için yeniden tasarım onayı istemeyi gereksiz kılar; imalat ve gerçek motor kabulü açık.

### F30-05/06 — Dil yüzeyi ve geriye uyum

Eski cep kitabında geçen `THREAT`, `SIHIRLIMETOT`, `PARALLEL` ve `IMPORT(DLL/API/LIB,...)` yeni belgede canlı özellik sayılmaz. `PARALEL`, `THREAD`, `MAGIC`, normal IMPORT kaynak ekleme ve `CALL(DLL/API,...)` ayrımı korunur. **Yerleşik adlar case-insensitive, `_` ve tür soneki yok.** Kütüphane export/FFI/ABI, PP isimleri ve iç semboller bu yasaktan farklıdır. S-177 eski `$` sonekli adlar kaynakta kanonik destek talebi değildir; doküman dönüştürme/migration ile kanonik adlar kullanılır. `LEFT$` yerine `LEFT`, `STR$` yerine `STR` vb.; otomatik yeni alias ekleme yok. S-185 ve V2 §IFF çift kullanım kararı korunur: `a IFF b` mantıksal XNOR; `IFF(kosul,a,b)` üç argümanlı tembel koşullu ifadedir. Yalnız seçilen dal değerlendirilir; `?:` ile ortak semantik kullanır. 7 Ekim S-185 kaydı küçük tamsayı/yan etki için altı, metin/karışık float için dört motor doğrulaması bildirir; aggregate ve kütüphane tipi dallarının sahipliği uygulama kabul işidir. Yeni bir işlev icat edilmiyor, mevcut iki bağlam korunuyor.

Türkçe tanımlayıcıların kaynakta bulunan S-579 kuralı korunur: ASCII I/i eşleşmesi, Türkçe İ/i ve ı ayrı harf; `kisa` ve `kısa` farklı ad. `lexer_keyword_table.fbs` ve `common/ident_names.fbs` aynı kanonikleştirmeyi kullanır. D30-30 tanı metni UTF-8 hedefi bu ad kimliğini değiştirmez. Backend ASCII mangling'de çakışma önlenir ve kullanıcıya gerçek ad gösterilir.

### F30-07 — Sayı/VAL registry uzlaştırması

115 kayıtlı tip kuralı vardır; bu sayı 115 public komut demek değildir. `type_builtin_registry.fbs` iç `_UXB_VAL_*` taşıyıcıları, tipsiz VAL/VALINT eski kayıtları, TipN parse kayıtlarının normal I/U dönüş tipi etiketleri ve ROUND/LEN yeni hedefleri aynı yüzeyde birlikte görülür. D30-01…08 semantik otorite; registry hedef/argüman/TypeId drift uygulama işi. Özellikle `VALI8N` ve benzerleri için internal taşıyıcı I8 olabilir, fakat source expression TypeId I8N olarak korunmalıdır; sentinel kaybı yaratacak normal I8 semantiği yasaktır. `VAL(OF T,s)` typed parse lowering; tipsiz çağrı public ret. `ROUND` yeni D30 hedefi, eski registry'de olmaması onu yeni bir tasarım sorusu yapmaz. CHECK 6105, K-E doygunluğu, aritmetikte erken doygunluk yasağı, BIGI explicit, F*N ve I128/U128 ret aynen.

### F30-08 — Iterator ve yapı yaşamı

Son 30 Kasım kullanıcı hükmü, 29 Kasım eski belirsizlikten önceliklidir: `FOR EACH` tam bağımsız sığ değer snapshot, `FOR EACH STATIC` mevcut depolama + kullanıcı garantisi, `DO EACH` live. D30-09/10 kanonik. Managed öğe normal value/copy/retain; CLASS referansını yakala, derin clone yok. STATIC veri kopyası yok; bariz yazmalar/REDIM/mutator compile tanısı; raw PTR/FFI zorunlu izleme yok. Iterator state/owner temizlenmesi sistem görevi. K-01 için tekrar tasarım toplantısı yok. ARRAY eski live okuma davranışı bilinçli semantik düzeltme, kullanıcı live istiyorsa DO EACH. S-135 tamamlanmış sayılmaz. S-030/S-227 eski FAIL-CLOSED alt kabulü gerçek TYPE RETURN değildir; D30-13'teki caller slot/owner sözleşmesine göre uygulama devam eder.

### F30-09/10 — Kütüphaneler ve sağlayıcılar: son karar

46 `libsx` klasörü birer yeni dil ailesi değildir. `03_YUZEY_VE_KUTUPHANE_ENVANTERI.md` her klasördeki kaynakları ve BASIC imzalarını, `04_KAYNAK_IMZALARI.tsv` dosya/satır seviyesinde deklarasyonları indeksler. D30-17/18'deki ortak TypeRef/ABI/owner modeli dışında ikinci tip mekanizması kurma.

S-112/113/114/115/134/403/404 için hedef ve imalat sırası kesin: RATIONAL ilk provider, sonra COMPLEX/POLYNOMIAL, sonraki domain tipleri mevcut library backlog sırasıyla. Eski manifest v1 ve B4.1 üç kontrol kapısı korunur: hedef/provider → type → operation. `RATIONAL.CMP/HASH` manifestte ilan edilmiş fakat B4.1 raporunda provider eksik. Gerçek çalışma yapılıncaya kadar `UXB_LIBTYPE_PROVIDER_OPERATION_UNAVAILABLE`; yeni primitive opcode veya F64 approximasyonu yok. D30-18'deki normalize/gcd, pozitif den, 0/1 ve exact aralık kuralları uygulanır. `library_type_contract.fbs` v1 `version`, `dependencies`, `capabilities` string olarak parse ediyor; v2 gerektiren generic/layout resolver ayrı sürüm olarak eklenir. Yeni genel package manager şart değildir.

**Paket çözümleme F30 tamamlayıcı seçim:** v1'de boş version/dependency alanı sadece bağımlılıksız yerel legacy manifest için okunur. Yeni dağıtımda `version` üç bileşenli sabit semantik sürüm; v1 `dependencies` virgülle ayrılmış `package@major.minor.patch` listesi; boş liste geçerli; sürüm aralığı, `latest` ve otomatik ağ indirmesi yok. Paket adı case-insensitive uXBasic registry kimliği; gerçek dosya yolu platformun dosya sistemi kurallarına tabidir. Manifesti bildiren modülün yolu ve explicit include/library roots dışında arama yok; root başına exact package/version çözümü, aynı kimlikle farklı içerik varsa hata. Lock kaydında manifest/provider kimlik ve SHA-256, ABI revizyonu, hedef; döngü/missing dependency/ABI mismatch açık tanı. Eksik lock/build aşamasında ancak tüm bağımlılıklar gerçekten çözülmüşse üretilir, çalışma zamanı kendiliğinden sürüm seçmez. Bu exact sürüm sözleşmesi D30-18'i tamamlar; mevcut JSON v1 string şemasını bozmaz. Örnek **hedef**:

```json
{
  "schema": "uxb.library_type.contract.v1",
  "type": "RATIONAL",
  "package": "uxmath",
  "version": "1.0.0",
  "dependencies": "",
  "capabilities": "MIR_PROVIDER",
  "layout": "record",
  "size_bytes": 16,
  "align_bytes": 8,
  "fields": "NUM:I64,DEN:I64",
  "storage_model": "value",
  "copy_model": "bitcopy",
  "clone_model": "bitcopy",
  "drop_model": "none"
}
```

Bu kısaltılmış JSON gerçek tam manifest değildir; eksiksiz mevcut manifestteki operation ve target policy alanları ayrıca korunur. v1 mevcut lifecycle model adları (`VALUE/REFERENCE`, `BITCOPY/CLONE/RETAIN/FORBIDDEN`, clone/drop provider) B1'den gelir. D30'daki ileri owner modelleri yalnız yeni v2 destek kapısıyla kullanılabilir; v1'e geriye dönük COW/MOVE_ONLY ekleme zorunlu değil.

**Kütüphane uygulama politikası:** Her public wrapper'ın imza, DLL adı/export, parametre genişliği, calling convention, handle/ownership, hata statusu, target policy ve sonucu doğrulanır. `uxcollections.ListNew() AS U64` gibi var olan handle API'yi `LIST OF T` diye yeniden etiketleme; generic adapter üstünde TypeRef/lifecycle ile bağlanır. C API string buffer ve callback'leri managed nesne değildir; S-491/PTR programcı sözleşmesi korunur. `uxstats` / `uxstats2`, `uxnn` / `uxnn2` / `uxnn3`, `uxonnx` / `uxonnx2`, `uxmath` / `uxmathcore` ve `uxraylib` sürüm yüzeyleri otomatik birleştirilmez; kayıtlı public adlar var olduğu sürece korunur. Yeni istatistik/matematik API'si ancak gerçek ihtiyaçta kütüphane işi; çekirdek tasarımı yeniden açılmaz. 46 klasörün kaynak imzalarını toplu taramak native ABI veya sayısal algoritma doğruluğunu kanıtlamaz. Her kütüphane kendi gerçek oracle ve provider testiyle kabul edilir.

### F30-12 — Konsol, klavye ve hedef sözleşmesi

Kaynak: `docs/uXBasic_Kullanma_Kilavuzu_Kisim2_Dil_Basvurusu.md` §13 ve V2 kılavuz `INKEY(flags[, state])`, S-701. `GETKEY() AS I32` gerçek tuşu bekler ve tüketir. `INKEY(flags[,state]) AS I32` beklemeden bir tuşu tüketir, boşsa 0; ikinci değişken tuş varlığı için **I32 1/0** (eski açık kılavuz), BOOLEAN döndürülüyorsa normal TRUE=-1'e dönüştürülür. Bu I32 durum protokolü BOOLEAN'ın temsilini değiştirmez. `INKEY(0)` ve tarihsel örnek `INKEY(1,st)` aynı temel queue poll kipinde çalışır. Diğer flag değerleri için eski belgelerde bağlayıcı bir bit/işlev matrisi bulunmadığından F30 seçimi: 0/1 dışı değerler açık desteklenmeyen kip hatası; yeni keycode/Unicode veya modifier bitleri bu sürümde icat edilmeyecek. Eski `INKEY(10)` gibi anlamı tanımlanmamış kitap örnekleri düzeltilir. Başlangıçtaki 0…255 kod sözleşmesi korunur; extended/Unicode klavye provider genişlemesi varsa ayrı açık API olarak mevcut provider sözleşmesini kullanır. GETKEY boş debug kuyruğunda 0 dönerek başarılı bekleme taklidi yapmaz; gerçek host varsa bekleme, kapalı/iptal durumda açık tanı veya cancellation. Lock CONSOLE altında engelleyici bekleme ile deadlock oluşturulmaz. JS/WASM host gerçekte gereken giriş protokolünü sunmuyorsa target diagnostic; sahte tuş üretilmez. Bu turda native flags/state testleri çalıştırılmamıştır.

## 3. Daha önce açık görünen kayıtların uygulanabilir kapanışı

A01–A20, N01–N15 ve 5 açıkça KARAR-BEKLIYOR kayıt D30'da seçilmişti. Bu ikinci tur ayrıca S-590–593'ü F30-04'te kapattı. S-115 ürün tasarımı zaten RATIONAL-first kararı; F30-09/10 bunu tamamlıyor. Diğer 11 ACIK-TASARIM-KARARI-KAYITLI kayıtlar yeni onay gerektirmez; ilgili D30/F30 hükmüne bağlanır.

| Kayıt | Tasarım dayanağı | Şu andan sonra yapılacak iş |
|---|---|---|
| S-113/114/115/134 | D30-17/18 + F30-09/10 | Provider, pointer, package/lifecycle pozitif kabul |
| S-135/136 | D30-09/10/31 + F30-02/03 | Iterator ve META imalatı |
| S-550/551 | D30-12 | DATA/literal parser, runtime, test |
| S-555/595 | D30-15 + F30-04 | Paylaşılan G, layout, member resolution |
| S-587/588/589 | F30-04, D30-20/23 | IS/AS, pattern, kaynak USING |
| S-590/591/592/593/594 | F30-04 | Önceden kabul edilen OOP gerçek uygulaması |
| S-491/501/620/705/740 | D30-17/30/29/07 | Pointer, tanı, bootstrap, gölgeleme, DIM sınırı |
| S-672 | F30-02/03 | 124 başlık için gerçek oracle, eksik etki düzeltmesi |
| S-004/409 | F30-01 | Altı yol ve referans kapsamının korunması |
| S-554 | D30-06 + F30-11 | Son NONE kararı ile registry/doc paritesi |
| S-701 | F30-12 | Gerçek keyboard provider, flag/state parity |

Önceki S envanterindeki BELİRSİZ satırları "29 açık tasarım" demek değildir: bazı kayıtlar özet/alt başlık, bazıları açık durum alanı bulunmayan eski tanı. 05_SORUN_KAPANIS_YONLENDIRMESI.tsv her ana kayıt için orijinal durumu saklar. Tasarım statüsü seçilmiş S-issue, çalıştırılmamış olsa da implementasyon kuyruğuna gider; eski PASS durumu korunur ama yeniden doğrulanmış sayılmaz. Çakışan S numaraları aynı kök olduğu ispatlanmadıkça birleştirilmez; eski kayıtlar silinmez.

### 3.1 23 paradigmanın birleşim kuralları

Kaynak: `docs/tasarim/UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md` §2.4. Kapsam aynı 23 paradigmadır; ayrı motor tasarlanmaz. Aşağıdaki birleşimler mevcut altyapıların tek otoritesiyle sağlanır.

| Paradigma | Ortak dayanak | Kritik birleşim testi |
|---|---|---|
| Prosedürel | TypeRef/CALL/RETURN | BYVAL/BYREF/owned, overloaded routine |
| Yapısal | CFG, scope/loop | BREAK/CONTINUE/RETURN + FINALLY |
| Özyinelemeli | frame ve 255 limit | hata/iptal/managed dönüşte cleanup |
| Nesne yönelimli | layout, identity, virtual | çoklu kalıtım + TYPE/CLASS owner |
| Olay güdümlü | EVENT/SLOT | payload, detach, hata |
| Eşzamanlı | Model D TASK | gerçek worker + shared resource |
| Veri akışı | PIPE | producer/consumer, sonuç ve close |
| Sistem | PTR/REF/FFI | native ABI, ham/yönetilen sorumluluk |
| Bilimsel | numeric/provider | TipN/BIGI/F80/F128 ve ROUND, exact oracle |
| Veri odaklı | ARRAY/LIST/DICT/SET | typed snapshot/live and mutation |
| Meta | tek PP/MetaSession | source origin, real generated code |
| Modüler | namespace, LIBTYPE | shadow, dependency ve ABI identity |
| Web/host | target profile | gerçek JS/WASM host; unsupported native API |
| Fonksiyonel | lambda/closure | capture/escape, evaluation order |
| Hata güvenli | OPTION/RESULT/ERROR | eksik değer ile NaN ayrımı, suppressed |
| Jenerik | canonical TypeRef | generic + overload, owner ve cache |
| Asenkron | TASK/STREAM | AWAIT, iptal ve error, FOR AWAIT |
| Yapılandırılmış eşzamanlı | TASKSCOPE | çocuk owner, join/cancel, orphan yok |
| Reaktif | OBSERVABLE/EVENT | queue, subscriber ömrü, backpressure |
| Kontrat | REQUIRES/ENSURES/OLD | normal çıkış, hata ve değer snapshot |
| Tablo | TABLE/provider | typed schema, NONE, aggregate ve sıra |
| Etki/yetenek | EFFECTS ve target gates | PURE annotation, unknown extern, no forced raw check |
| Pipeline blok | PIPE/normal dil | ortak evaluation, VALUE/RETURN, ownership |

Bu tablo, 23×6×46 her kombinasyon için ayrı uygulama zorunluluğu değildir. Ortak semantik geçişleri, her hedefin gerçek yetenekleri ve ilgili kütüphane sözleşmeleri sınanır. Kritik çiftler için entegrasyon testleri var olan paketlere eklenir.

## 4. İmalat başlama ve bitiş kapıları

**Yeni P planı yok.** Mevcut P0–P8 ve S öncelik sırası yürür; P0 kapsam dondurma işi bu belgeyle başlatılabilir. P0 gerçek build ve test baseline'ı henüz alınmadığı için uygulama kapısı açık. Güncel `doc/tasarim/UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md` ve S-030/P13 alt halkaları korunur; sırayı sıfırlama.

| Kapı | Gerekli sonuç | Başarı sayılmayacak |
|---|---|---|
| G0 tasarım | K, D30/F30 ve özgün hedef belge; açık etki/kabul | Yeni fikir listesi, sürekli yeniden analiz |
| G1 kaynak | doğru canlı giriş, diff, registry, canonical MIR, negatif tanı | yalnız token veya parse kabulü |
| G2 üretim | sabit compiler/runtime kimliği, gerçek build | eski EXE veya test edilmiş başka hash |
| G3 işlev | bağımsız oracle, gerçek stdout/exit, tip/ABI, kaynak ömrü | yalnız derleme, no-op, beklenen ret ile pozitif PASS |
| G4 hedef | altı ürün yolu; target-specific ret ayrı | sahte motor yönlendirmesi; skip PASS |
| G5 regresyon | mevcut paketler ve değişen alanın bağımlı testleri | her küçük düzeltme için yeni mimari veya tüm proje refactor |
| G6 belge | issue kimliğine gerçek kanıt, kullanıcı kılavuzuna güncel destek durumu | eski PASS'ı yeni build'e taşımak |

**İmalatın kapanma koşulu:** hedef özellik kendi kapsamındaki pozitif/negatif testlerden geçer, mevcut kabul edilen davranış gerilemez, hedef dışı durum doğru tanılanır, owner/ABI bozulmaz. Bir özellik için bu kanıt varsa, yalnız daha iyi olabileceği düşüncesiyle yeniden açılmaz. Optimizasyonlar ölçülmüş ciddi darboğaz veya doğruluk problemi olmadıkça sonraki sürüm işi. Yeni test eklendi diye eski testin oracle'ı keyfî değiştirilmez.

### 4.1 Tasarım değişikliği yalnız şu koşullarda açılır

- Somut bir eski kullanıcı kararıyla çelişki bulunduğunda (belge/satır gösterilir).
- İki mevcut ve bağlayıcı davranışın birlikte uygulanmasının mantıksal olarak mümkün olmadığı kanıtlandığında.
- Yanlış sonuç, bellek/ABI bozulması veya güvenlik kusuru tasarım hükmünün kendisinden kaynaklanıyorsa; basit kod hatası olarak çözülemiyorsa.
- Kullanıcı açıkça yeni özellik veya davranış değişikliği istediğinde.

Bunlar dışındaki yeni fikirler mevcut sürümü bloke etmeyen sonraki sürüm listesine girer. Bir hatayı düzeltmek için gereken yerel algoritma/işleyici seçimi yeni dil tasarımı sayılmaz. **Önceki 88 özellikten veya META 37'den birinin eksik uygulanması tasarım yeniden açma nedeni değildir.**

## 5. Teslim ve doğruluk sınırı

Bu tur özgün karar belgeleri ve mevcut kaynak arşivinin statik karşılaştırmasına dayanır. PP parserındaki 124 başlık, eski META planındaki 37 aday, builtin tip kaydı, statement dispatch ve MIR surface kayıtları kaynak metninden mekanik olarak çıkarılmıştır. 46 klasörün kaynak deklarasyonları taranmıştır. Katalog ve kaynak karşılaştırması bir compiler build veya test sonucu değildir; gerçek API/ABI ve bütün tarihsel alt kararların her satırının eksiksiz doğrulandığı iddiası yoktur. Eski D30 ana dosyasını ve sorun defterini değiştirmeden bu düzeltme katmanı eklenmiştir. Tasarımın sonsuza dek kusursuz olduğu değil, **şu anda bilinen kapsam için imalata yeterli bir dondurulmuş referans oluşturulduğu** kararı verilir.

**SON KARAR: TASARIM DONDURULDU. KODLAMA, TEST VE GERÇEK KABUL AŞAMASI DEVAM EDECEK.**
