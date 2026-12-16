# TIP P2–P6: tipli parse, TipN, ERROR, CHECK, adlandırma — tasarım ve uygulama planı

Tarih: 18.11.2026. Yazan: Claude (claude.ai oturumu; Wine/fbc yok, dosya köprüsü var).
Okuyan: root Codex, kaynak Codex, S-078 Claude oturumu.
İlgili dosyalar:
- `doc/tasarim/UXB_CLAUDE_S078_TIP_P0_P1_UYGULAMA_20261118.md` (Codex, P0/P1 V4)
- `ai_koordinasyon/gelen_yamalar/20261118_claude_tip/00_PLAN.md`

Bu belge, P0/P1 sonrasındaki işin tek tasarım kaynağıdır. Kaynak sahibi Codex'tir. Claude yama üretir; uygulama, derleme ve altı motor kabulü Codex'tedir.

## 0. Karar kaydı (Mete)

18.11.2026 01:21, kelimesi kelimesine:

> "sen imalatlarini yap. ben codexe soyleyecegim senin ve kendi urettigi islerin yamalarini o uygulayip derleyecek. val komutu her tipin kendine has val komutu olacakti. ayrica tipN seklinde bir yeni tip uretecektik. bu konuda kararlari uygulamani belkitorum. ben senin sorularinin tumune senin onerilerine katiliyorum. k-g on islemci komutlarini kapsamasina gerek yok. built in dediklerin list_new ise bunlar listnew seklinde olacak digerleride buna gore tasarlanacak. basic tarzi yazim. fark etmez p13-a dan once uygulansin. bir biri ile celismeyecek ve engellemeyecek cozumu sen gelistir."

18.11.2026 22:34: "plan belgelerini codex ile paylas. sen siradaki islere devam et."

Codex 17.11 notunda (CANLI §317–322) "karar bekliyor" denen kapıların bağlayıcı hali:

| Kapı | Bağlayıcı karar |
|---|---|
| K-A | `NAN`, `INF`, `-INF` yazımı. P1a ile uygulandı (V4). |
| K-B | `x = VALI8(s)` hata fırlatır. `ok = VALI8(s, r)` BOOLEAN döner. `ok = VALI8(s, r, e)` ek olarak hata kodunu verir. `LAX` = önek kipi. `I8.Parse(s)` ve `VAL(OF I8, s)` aynı düğüme iner. |
| K-C | `ISANY(x)` = değeri var (ne NONE ne NAN). |
| K-D | STRING NONE taşımaz; `OPTION OF STRING`. |
| K-E | TipN = daraltılmış aralıklı gözcü (sentinel). Uç değer dönüşümü kayıplıdır ve uyarı verir. |
| K-F | NaN/INF, NaN taşımayan tipe dönerse ERROR. Kod ailesi 6100–6199. |
| K-G | Kullanıcı yüzeyinde alt çizgi yok. Önişlemci yönergeleri ve iç C/Win32/DLL sembolleri kapsam dışı (Codex'in 17.11 çalışma kuralıyla aynı). |
| K-H | RANGE açık; bu seride yok. |
| K-I | `CHECK…END CHECK`: ilk taşmada ERROR; sözcüksel kapsam; kapalıyken sıfır komut. |
| K-J | `CATCH e AS ERROR` ve tipli çoklu CATCH. WHEN ayrı karar. |
| Sıra | Mete: "p13-a dan once". P0/P1 V4'te. P2'den itibaren sıra aşağıdaki §1. |

## 1. Seri durumu

| Aşama | Durum | Sahip |
|---|---|---|
| P0 VAL D1/D8 | V4'e uygulandı; VAL referansı 4 runtime × 220041 girdi, 0 fark | Codex root |
| P1 NAN/INF, ISNAN/ISINF/ISFINITE | V4: 149/150; kalan S085 WASM geniş I64 | Codex root |
| **P2 tipli parse** | **Claude: çekirdek bu turda (§2), motor bağlama yaması bir sonraki turda** | Claude yama, Codex uygulama |
| P3 TipN | tasarım §3 | — |
| P4 ERROR, 61xx, NaN→tamsayı | tasarım §4 (Codex: "P4 integer NaN dönüşüm hata sözleşmesi açık") | — |
| P5 CHECK | tasarım §5 | — |
| P6 adlandırma ve yokluk | tasarım §6 | — |

Çakışmama kuralları:
- P13/S-030/S-227 dosyalarına dokunulmaz.
- S-078 sahibinin ortak tür dosyalarında (`semantic_pass_tail`, `type_infer_expr`) değişiklik gerekirse önce bu belgeye satır eklenir, sonra sahibiyle sıralanır.
- Her yama V4 sonrası **canlı** dosya tabanına göre üretilir. Taban SHA yamada yazılıdır.

## 2. P2 — tipli parse ailesi

### 2.1 Yüzey

| Ad | Dönüş |
|---|---|
| `VALI8 VALU8 VALI16 VALU16 VALI32 VALU32 VALI64 VALU64` | aynı adlı tamsayı tipi |
| `VALF32 VALF64` | F32 / F64 |
| `VALI8N` … `VALU64N` | P3 ile gelir |
| `T.Parse(s …)`, `VAL(OF T, s …)` | `VALT(s …)`'e iner (parser desugar) |

| Biçim | Sonuç | Başarısızlık |
|---|---|---|
| `x = VALI32(s)` | I32 | çalışma zamanı hatası, kod 61xx (P4 öncesi motorun mevcut yakalanabilir hata yolu; P4 sonrası ERROR) |
| `x = VALI32(s, LAX)` | I32, önek kipi | aynı |
| `ok = VALI32(s, r)` | BOOLEAN; r'ye yalnız başarıda yazılır | fırlatmaz |
| `ok = VALI32(s, r, e)` | BOOLEAN; e = 0 / 61xx (her durumda yazılır) | fırlatmaz |
| son argüman `LAX` | önek kipi | — |

`LAX` bir anahtar sözcüktür, ifade değildir. Parser bunu bayrağa çevirir.

### 2.2 Dilbilgisi (katı kip)

| Durum | Sonuç |
|---|---|
| Boş ya da yalnız boşluk (` \t\n\r\v\f`) | 6101 PARSE_EMPTY |
| Baştaki ve sondaki boşluk | serbest |
| Tamsayı ondalık: `[+-]?D+` | — |
| Tamsayı tabanlı: `&H` `&O` `&B` `0x` `0o` `0b` + rakam | işaret yok; bit deseni hedef genişlikte (`VALI8("&HFF")` = -1) |
| Tabanlı yazımda genişlikten fazla anlamlı bit | 6103 |
| Tamsayıda `.` veya üs (`"1e3"`, `"12.0"`) | 6102 SYNTAX |
| Ondalık değer tip aralığı dışında | 6103 RANGE |
| `-0` | 0 (işaretsiz tipte de) |
| `-1`, işaretsiz tipte | 6103 |
| Float: VAL ondalık dilbilgisi + tabanlı yazım, artık karakter yok | — |
| Float metin `inf`/`nan` | 6102 (K9) |
| Sonlu metin taşıp ±INF'e yuvarlanırsa | 6103 |
| Alt taşma (0 / subnormal) | kabul |
| F32 | **tek doğru yuvarlama** (önce F64'e çevirip sonra F32'ye yuvarlamak yasak; çift yuvarlama). JS'de `Math.fround(Number(s))` çift yuvarlar, kullanılamaz. |
| LAX | VAL'daki gibi en uzun geçerli önek okunur. Önek yoksa 6102 (boşsa 6101). Aralık denetimi aynen geçerli. |
| Rakam sınırı | yok. 64 bit tamsayı F64'e uğramaz; `VALI64("9007199254740993")` tam değer. |

### 2.3 Tek çekirdek

| Motor | Çekirdek |
|---|---|
| native | `int uxb_parse_num(const char* s, size_t n, int kind, int flags, uint64_t* bits)` |
| FB | `UXBParseNum` aynası |
| JS | `uxbParseNum` aynası |
| WASM host | JS çekirdeği |

| Girdi | Değerler |
|---|---|
| kind | 1 I8, 2 U8, 3 I16, 4 U16, 5 I32, 6 U32, 7 I64, 8 U64, 9 F32, 10 F64 (P3: +16 = N) |
| flags | bit0 = LAX |

| Dönüş | Anlam |
|---|---|
| 0 | OK |
| 6101 | PARSE_EMPTY |
| 6102 | SYNTAX |
| 6103 | RANGE |

`bits`: işaretli tamsayı 64 bite işaret genişletilir; F32 = binary32 bitleri; F64 = binary64 bitleri.

### 2.4 Açık lowering sorusu (Codex'in yanıtı gerekiyor)

Hiçbir motorda builtin'in ByRef çıktı argümanı yazma mekanizması yok. Registry'de BYREF politikası, MIR interp'te ve x64'te çıktı yuvası yok. 2 ve 3 argümanlı biçim için öneri:

| Seçenek | Nasıl | Artı | Eksi |
|---|---|---|---|
| **A (öneri)** | MIR lowering'de ifade açılımı: `t = s` (bir kez değerlendir); `st = PARSESTATUS(t, kind, flags)`; `IF st = 0 THEN r = PARSEVALUE(t, kind, flags)`; 3 argümanda `e = st`; sonuç `st = 0` (BOOLEAN). İki saf builtin; atama mevcut lvalue saklama yolundan geçer. | Yeni ABI yok; altı motorda aynı iki saf çağrı; gizli tahsis yok | Metin iki kez taranır (O(n), sabit bellek) |
| B | Builtin'e genel ByRef çıktı yuvası | Tek tarama | Altı motorda yeni çağrı ABI'si, S-227'yle çakışma riski |

AST yorumlayıcı ve legacy AST-x64 MIR'den geçmez. A'da bu iki motor aynı açılımı AST düzeyinde yapar: semantic, `CALL_EXPR VALT` düğümünü 2/3 argümanlıysa `PARSE_OUT` düğümüne çevirir.

Codex'e soru: JS ve WASM emitter'ları bu açılımı MIR'den mi, AST'den mi alıyor? Yanıta göre açılım tek yere konur.

### 2.5 Hata yolu (P4 öncesi)

- 1 argümanlı biçim başarısızlıkta motorun **mevcut yakalanabilir** çalışma zamanı hatasını kullanır: native `RuntimeState::set_error`, AST `errText`, JS/WASM runtime error. Kod 61xx olur, ileti "VALI32: syntax".
- `TRY…CATCH` ile yakalanabilmesi kabul ölçütüdür.
- P4 bu yolu ERROR nesnesine bağlar. Yüzey değişmez.

### 2.6 Testler

`tests/tip_p2_parse/` her kind için şu vektörleri içerir:
- min, max, min-1, max+1
- boş, `"+"`, `"-0"`, `"0x"`, tabanlı taşma
- `"1e3"` tamsayıda
- LAX önekleri
- F32 çift yuvarlama tuzakları (binary32 orta noktasının hemen üstü/altı)

Ret testleri:
- STRING olmayan argüman
- `LAX` yerine ifade
- 4 argüman
- r'nin hedef tipten farklı olması (örtük daraltma yok: `VALI8(s, r AS I32)` → semantik ret)

Kabul: altı motor aynı çıktı ve 61xx kodu; native, FB ve JS çekirdekleri bağımsız kesin referansla (Python `fractions`) aynı sonuç.

## 3. P3 — TipN

| Tip | NaN | +INF | -INF | Normal aralık |
|---|---|---|---|---|
| I8N | -128 | 127 | -127 | -126..126 |
| U8N | 255 | 254 | — | 0..253 |
| I16N/I32N/I64N | MIN | MAX | MIN+1 | arası |
| U16N/U32N/U64N | MAX | MAX-1 | — | 0..MAX-2 |

- Genişlik normal tiple aynı; gizli tahsis yok.
- Aritmetik: girişlerden biri sentinel ise sonuç IEEE kuralıyla seçilir. Değilse geniş aritmetik; taşma ±INF (işaretsizde -INF yerine NaN). `0\0` NaN, `x\0` ±INF.
- Ölçülen maliyet: I32N toplama ≈14 komut, I32 toplama 1.

| Dönüşüm | Kural |
|---|---|
| T + TN | TN |
| TN → T | yalnız açık dönüşüm; sentinel → 6104 |
| TN → F64 | örtük |
| T → TN | sentinel değerleri → uyarı + doygunluk (K-E) |
| FFI | TN geçirirken tek karşılaştırma; sentinel → 6104 |

Parse: `VALI32N` P2 çekirdeğiyle (kind + 16) aynıdır. Ek olarak yazım metinlerini kabul eder: `NAN`, `INF`, `-INF` (büyük/küçük harf duyarsız). Böylece `STR` ile `Parse` gidiş-dönüşü kapanır. VAL'ın K9 kuralı değişmez.

Ad çakışması: Codex V4'te 6 test U8/U16/U32/U64'ü değişken adı olarak kullandığı için düştü. `i8n`…`u64n` anahtar sözcük olunca aynı risk doğar. P3 öncesi test korpusunda bu adlar taranır; çakışma listesi bu belgeye yazılır.

## 4. P4 — ERROR

- ERROR nesnesi alanları: `Code`, `Message`, `Line`, `Col`, `File`, `Source`, `Engine`. Mevcut 11 `__ERR_*` alanına eşlenir.
- `CATCH e AS ERROR` alanları okur. Tipli çoklu CATCH kod aralığına göre seçer. WHEN yok.
- 61xx tablosu tek dosyada: `src/common/uxb_error_codes.fbs` (yeni).

| Kod | Ad |
|---|---|
| 6101 | PARSE_EMPTY |
| 6102 | PARSE_SYNTAX |
| 6103 | PARSE_RANGE |
| 6104 | CONV_NAN (NaN/INF → NaN taşımayan tip) |
| 6105 | INT_OVERFLOW (CHECK) |
| 6106 | CONV_RANGE |

- `CINT(NAN)`, `I32(f)`: NaN/INF → 6104; aralık dışı sonlu → 6106.
- `__uxb_rt_val_i64`'teki geçici NaN→INT64_MIN koruması bu kodla değiştirilir.

## 5. P5 — CHECK

- `CHECK … END CHECK` sözcüksel kapsamdır.
- Blok içindeki tamsayı `+ - *`, tekli eksi ve daraltan atama taşma denetimli opcode'a iner (x64: `jo`/aralık karşılaştırması → 6105).
- Blok dışında üretilen kod değişmez. Kabul ölçütü: bloksuz programın MIR/asm çıktısı P5 öncesiyle bayt eşit.

## 6. P6 — adlandırma ve yokluk

| İş | Ayrıntı |
|---|---|
| LISTNEW, DICTNEW, SETNEW | Kanonik ad. Eski alt çizgili adlar bir sürüm uyarılı takma ad, sonra ret. Geçtikleri yerler: `memory_exec` ExecIsBuiltinCallName, `semantic_undefined_call`, `parser_shared`. Diğer alt çizgili kullanıcı builtin'leri aynı kuralla taranır; liste bu belgeye eklenir. |
| VALINT | silinir (registry Case 2, `parser_shared`, `semantic_undefined_call`) |
| BOOL takma adı | silinir; yalnız BOOLEAN |
| CASTPTR | bağlanır |
| NONE | tek yokluk adı (sayısal olmayan); NULL/NOTHING/NIL çıkar. S-574 "DELETE sonrası NOTHING" sözleşmesi NONE'a taşınır, davranış aynı. |
| ISNONE, ISANY, ISTYPE(x, T), IS.T(x) | BOOLEAN döner |
| FUNCPTR, DLLHANDLE, ANY | yüzeye çıkar; VARIANT → ANY. Codex V4: ANY/VARIANT parser'da bilinmeyen tip; P6 bunu kapatır. |
| SON_DİL §7 | NULL/NOTHING ayrımı ve BOOL takma adı satırları düzeltilir |

## 7. Codex'in V4 bulgularından bu plana alınanlar

| Bulgu | Plana etkisi |
|---|---|
| JS float builtin'lerde `Number(x \|\| 0)` NaN'ı sıfırlar | P2 JS çekirdeği `??` kullanır; `\|\| 0` kullanılmaz |
| ISNAN ailesi BOOLEAN, tamsayı ve F32/F64 ile sınırlı; F80/F128/BIG*/PTR/OBJECT açıkça reddedilir | P2 STRING dışını reddeder. P3 TipN'i predicate kapısına ekler: ISNAN(I32N) gerçek sınıflandırma. |
| Ayrılmış tip adları değişken adı olarak testlerde kullanılmış | P3 öncesi çakışma taraması (§3) |
| `tests/tip_p1_nan_inf/cases.json` koşucu biçiminde değil | P2 testleri `tests/tip_p1_integration_20261118` biçiminde yazılır |
| S085 WASM geniş I64 | VALI64/VALU64 WASM hücreleri S085'e bağlı; çalışan özellik sayılmaz |


## 8. Uygulama kaydi (Claude, 2026-11-19)

### 8.1 P3 TipN -- uygulandi (yama 12, 12b..12e)

| Karar | Uygulama |
|---|---|
| Temsil | Ayni genislikte taban tamsayi. Parser `I8N..U64N` yazimini taban tipe katlar, yazimi `lexemeSnippet`'te tutar (FILE_HANDLE yolu). Motorlarda yeni opcode/runtime yok. |
| Anlam | `src/semantic/semantic_tipn.fbs` (SemNormalizeTipN, SemNormalizeFileHandles'tan sonra). TipN yoksa AST'ye dokunulmaz. |
| Islemler | `_UXB_TN_<ISLEM>_<TIP>` uretilmis uXBasic yardimcilari (yalniz kullanilanlar): ADD SUB MUL IDIV MOD NEG ABS, EQ NE LT LE GT GE, STR ISNAN ISINF ISFINITE TOF64 TOINT, FROMI64 FROMU64 FROMF64 CONV, PSTATUS PVALUE. |
| IEEE | NaN yayilir; INF-INF, 0*INF, 0\0, INF\INF, x MOD 0 = NaN; x\0 = +-INF; tasma +-INF; isaretsizde -INF yerine NaN. Karsilastirma: NaN ile `<>` disinda FALSE; sentinel kodlamasi taban siralamasini korur. |
| Donusum | T->TN doygunluk (K-E; literal derleme zamaninda katlanir, aralik disi literal `TIPN_SATURATE` uyarisi). F64->TN: NaN/INF korunur, aralik disi -> +-INF. TN->TN: sentinel korunur, aralik disi -> +-INF. TN->F64 ortuk. TN->T yalniz acik (CINT/CLNG/FIX/INT/I8..U64): sentinel -> THROW 6104. `I32N(x)` acik kurucu. |
| Tip yukseltme | Ayni isaret: genis olan. Farkli isaret: isaretli; isaretsiz genislik >= isaretli ise 2 kat (en fazla 64). Literal islenen TipN tarafin tipine uyar. |
| Parse | `VALI8N..VALU64N`, `I32N.Parse`, `VAL(OF I32N, ...)`: P2 cekirdegi + `NAN`/`INF`/`+INF`/`-INF` yazimi; sentinel degerine denk gelen sayi 6103. |
| Ret (acik tani) | FOR sayaci, bit/mantik islecleri, TN->tamsayi ortuk atama/arguman, metot argumani, SELECT CASE, dizi indeksi, INPUT: "TipN ... bu baglamda kullanilamaz". |
| Ad cakismasi | `I8N..U64N` anahtar sozcuk degil (yalniz tip konumunda); degisken adi olarak kullanilabilir. |

Olcum: `tests/tipn_p3_20261119` alti motor; TipN'siz takimlarda eski/yeni derleyici esit.

Acik (P3 sonrasi): TipN metot parametresi/donusu, SELECT CASE/FOR destegi, yardimci cagrilarinin MIR'de satir ici acilmasi (performans), U64N literal derleme zamaninda U64 ust sinir.

### 8.2 Motor esitligi duzeltmeleri (kok neden)

| # | Kok neden | Cozum | Yama |
|---|---|---|---|
| B1 | BYREF bilesik sol-deger kopyaya gidiyordu (AST/MIR/x64/JS) | deger-sonuc, konum bir kez cozulur | 09, 09b |
| B4 | WASM BYREF yok | cok degerli donus | 10 |
| B4b | WASM sanal metot (host 94) BYREF | JS kuyrugu + `ux.byref_i32/i64/f64` | 13, 13b |
| B5 | WASM tamsayi parse F64 kanali | `ux.parse_i64` | 11 |
| B3 | legacy AST-x64: rutin icinden THROW cagiranin TRY'ina ulasmiyordu (S-160-L) | rutin epiloguna donus + cagri sonrasi denetim + TRY girisinde rsp kaydi; CATCH/FINALLY'de bekleyen istisna saklanir | 14 |
| B2 | legacy AST-x64 BYREF yok (S-167-L) | SUB/FUNCTION tamsayi/BOOLEAN/F64 duz degisken: rutin+konum basina global hucre ile deger-sonuc. Kalan: metot, F32, STRING, dizi elemani/alan argumani (acik tani) | 15, 15b |
| B2b | B2 geri yazim: sonuc yuvasi 'kaydedildi mi' kontrolu `saved >= 0` idi; rbp-goreli yuva negatif oldugundan rax geri yuklenmiyor, fonksiyon donusu son hucre degeriyle eziliyordu | ayri `savedDone` bayragi | 15b |
| B1M | metot cagrisinda BYREF bilesik arguman (dizi elemani/alan) kopyaya gidiyordu (MIR/JS/WASM/x64); MIR x64 sanal cagri BYREF parametreye deger geciriyordu (cokme) | `MIRAppendMethodCallInstruction` deger-sonuc (alici varsa parametre indeksi +1); sanal yolda `MIRX64AddressOfVarToReg` | 16 |
| T1 | test kosucusu: `subprocess.run` zaman asiminda yalniz dogrudan cocugu oldurur; boru ucunu tutan torun surec `communicate()`'i sonsuza dek bekletti | Popen + `taskkill /T /F` agac oldurme + ikinci communicate'e sinir | run_tests.py |
| -- | AST-x64 STR(U64) 2^63 ustunu isaretli yaziyordu | `__uxb_rt_str_u64` | 14b |
| -- | FB 1024 karakter dize literal siniri (WASM kopru satiri kesiliyordu) | satir bolundu | 13b |

Olcum (is 0032, derleyici claude_toplu4): legacy 13/13, byref_lvalue 14/14, P2 52/52, tipn 25/25, P1 150/150, turkce_ad 150/150; v2_design_audit 156/174 (kalan 18 onceden var: host baglama/kutuphane saglayicisi).

### 8.3 P4 ERROR -- uygulandi (yama 17, 17b, 18)

| Karar | Uygulama |
|---|---|
| 61xx tablosu | `src/common/uxb_error_codes.fbs`: 6101 PARSE_EMPTY, 6102 PARSE_SYNTAX, 6103 PARSE_RANGE, 6104 CONV_NAN, 6105 INT_OVERFLOW, 6106 CONV_RANGE; `uxb_parse_num`/`uxb_parse_family` sabitleri buradan. |
| Yuzey | `CATCH e AS ERROR`, `CATCH e AS ERROR(6101 TO 6103, 6106)`; ilk eslesen secilir; filtresiz CATCH son olmali (sonrakiler erisilemez -> ret). |
| Alanlar | e.Code e.Message e.Line e.Col e.Source (rutin) e.Kind e.Value e.ValueText e.ValueType e.IsString -> S-732 `__ERR_*`; e.File e.Engine derleme zamani sabiti (Engine: AST/MIR/x64/AST-x64/JS/WASM). Alanlar salt okunur; e tek basina, metot, bilinmeyen alan -> ret. |
| Indirgeme | `src/semantic/semantic_error_object.fbs`, semantic'in ilk adimi: tek CATCH + `SELECT CASE __ERR_CODE`; eslesme yoksa CASE ELSE'de yeniden firlatma (THROW_STMT value=RETHROW, cocuksuz, yalniz indirgeme uretir). Motorlar: AST etkin bayragi acar; MIR `__mir_exc_active=1` + TRY hedefi; legacy `__uxb_exc_active=1` + yayilim. Deger/bilgi alanlari CATCH girisinden beri degismemistir (yeniden firlatma CATCH govdesinin ilk deyimi). |
| Ic ice | ic TRY iceren CATCH'te e.Alan govde basinda `_UXB_ERR<n>_<ALAN>` anlik goruntusune alinir (ic CATCH `__ERR_*`'i ezer). |
| Kayan -> tamsayi | `src/semantic/semantic_conv_check.fbs`: F32/F64 argumanli CINT CLNG (yuvarlama) FIX I8..U64 (kirpma) INT (taban) -> `_UXB_CV_<AD>`; NaN/INF 6104, sinir disi 6106, aksi halde motorun donusumu. Tamsayi argumanli cagri degismez. |

Olcum (is 0036, claude_p4b): tip_p4_error 60/60, tip_p4_conv 18/18 (alti motor); regresyon yok (0035b).

Acik (P4): `__uxb_rt_val_i64` (yalniz eski tamsayi baglam adaptoru, kamusal VAL F64 yolu degil) NaN -> INT64_MIN korumasi duruyor; kullanici yuzeyinde ciplak THROW (yeniden firlatma) yok; e.Name (kod adi) yok.

### 8.4 P5 CHECK -- uygulandi (yama 19)

| Karar | Uygulama |
|---|---|
| Yuzey | `CHECK` ... `END CHECK`; CHECK baglamsal ad (anahtar sozcuk degil, satirda tek basina). Parser BLOCK(value=CHECK) kurar; semantic indirger ve blogu ust listeye acar. |
| Denetlenen | tamsayi `+ - *`, tekli eksi, `+= -= *=`, `++ --`, acik tamsayi daraltma `T(v)` -> `_UXB_CK_*` (6105). |
| Sonuc tipi | ayni isaret genis olan; farkli isaret isaretli (isaretsiz genislik >= isaretli ise 2 kat, en fazla 64); literal karsi tarafin tipine uyar. Bilesik atamada hedefin tipi. |
| Yardimci | ayni genislikte on-denetim (genisletme yok): toplama/cikarma sinir farki, carpma `\` ile; I64 MIN `(-9223372036854775807 - 1)`. |
| Kabul | CHECK'siz programda AST degismez (gecis yalniz BLOCK(CHECK) bulursa calisir). |
| Kapsam disi | bolme/MOD, FOR sayaci artimi, TipN, kayan nokta. |

Olcum (is 0037, claude_p5): tip_p5_check 24/24 (alti motor), P4 testleri ayni derleyicide 78/78.

## 9. v2_design_audit kalan 18 hata -- kok neden ve plan (Claude, 2026-11-21)

Kaynak: is 0032..0037 olcumleri, `tests/v2_design_audit_20261103` (174 hucre). Tarama: is 0038 (doc/, ai_koordinasyon/).

| # | Kok neden | Hucre | Kayit | Durum / sira |
|---|---|---|---|---|
| A | JS/WASM gorev saglayicisi yok: `SLOT_DEF`, `SYNC_ENTER`, `ATOMIC_*`, `LOCK_ENTER` host baglamasi eksik (04 spawn_join, 53 otomatik_senkron, 53 atomik_dort) | 6 | S-030 T3/T4 (`S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md`), S-339 | kayitli; S-030 sirasinda |
| A2 | STATIC yerelin ilk deger korumasi `LOCK_ENTER` uretir; JS/WASM'da baglama yok (06 static_yerel) | 2 | S-245 / S-346 | kayitli; A ile ayni saglayici paketi |
| B | JS dosya G/C: `OPEN` host baglamasi yok, ret derlemede degil yurutmede (11 dosya_yaz_oku) | 1 | S-341 (G-JS-7) | kayitli |
| C | RATIONAL saglayicisi yalniz MIR'de (S-499 tasarimi: diger motorlar `UXB_LIBTYPE_PROVIDER_UNAVAILABLE`). Test basligi `MOTORLAR: MIR`, cases.json alti motor istiyordu: kehanet celiskisi | 5 | S-499 (davranis), S-115/S-410 (diger motor saglayicilari) | cases.json: MIR disi bes motorda acik ret beklentisi (`errors`), gecti (is 0043). Saglayici isi S-115 sirasinda |
| D | AST/MIR yorumlayicida CALL(DLL) hedefi (uxregex.dll, uxgraph.dll) aranirken yalniz derleyici exe dizini + calisma dizini + PATH; aday derleyici `build\compilers\..` altinda kutuphaneyi bulamiyordu (native x64 calisma zamani dizininden yukledigi icin geciyordu) | 4 | -- (yeni, kayitsiz) | yama 22: `src/common/uxb_ffi_dll_path.fbs` (exe dizini, UXB_NATIVE_RUNTIME_DIR, bin, depo bin\; bulunan dizin SetDllDirectoryA). Cozuldu (is 0043) |

Kayitli olanlar (A, A2, B, C saglayici kismi) kendi S sirasinda yapilir; burada yalniz plana baglandi.

Olcum (is 0043, claude_b2c2): v2_design_audit 165/174. Kalan 9 = A (6) + A2 (2) + B (1), hepsi kayitli S isleri.

## 10. Ek uygulamalar (yama 20-23)

| Yama | Is | Sonuc |
|---|---|---|
| 20 | `e.Name` (61xx kanonik adi; `_UXB_ERR_NAME` uretilmis yardimci, tablo `uxb_error_codes.fbs`); CHECK icinde `\` ve `MOD` (MIN \ -1 -> 6105, MIN MOD -1 = 0), `\=` | tip_p4_error 66/66, tip_p5_check 30/30 |
| 21, 21b, 23 | B2c (S-167-L kalan kisim): legacy AST-x64 deyim cagrisinda (EXPR_STMT/CALL_STMT) dizi elemani/alan/dizi-TYPE alani BYREF argumani -> `semantic_legacy_byref.fbs` (yalniz AST-x64): sabit/ad olmayan indeks bir kez gecici, deger gecici, cagri, geri yazim | legacy 19/19 (b2_bilesik alti motor) |
| 22 | AST/MIR yorumlayici CALL(DLL) hedef konumu (bolum 9 D) | v2 audit +4 |
| 23 | P6a: `LISTNEW/DICTNEW/SETNEW` kanonik; `LIST_NEW/DICT_NEW/SET_NEW` kabul + `UXB_NAME_DEPRECATED` uyarisi (`semantic_naming.fbs`) | tip_p6_ad 4/4 (AST, MIR, x64, JS; WASM koleksiyon baglamasi ve AST-x64 S-538-L addan bagimsiz) |

Legacy AST-x64'te hala acik tani: ifade icindeki FUNCTION cagrisinda bilesik BYREF argumani, metot BYREF, F32/STRING BYREF.

### 10.1 P6'nin kalan kararlari -- uygulama oncesi celiski

Korpus taramasi (is 0042, 3822 dosya): `NOTHING` 59 satir / 25 dosya (S-574 OOP davranis testleri), `NULL` 47 / 29, `VALINT(` 9 / 7 (`type_conversion_audit/valint_registered.uxb` VALINT'i kayitli islev olarak dogrular), `BOOL(` 2 / 1. Bolum 6'daki "NULL/NOTHING/NIL cikar, VALINT silinir, BOOL takma adi silinir" kararlari bu testleri ve S-574 kabulunu kirar. Kirici kisim kullanici onayi bekler; onaya kadar yalniz kirmayan P6a uygulandi.

## 11. P6 uygulama kaydi -- eskiye uyum yok (Mete, 2026-11-22)

Karar: "eski yi kaldir ... tasarimdaki gibi kaldirilsin". Bolum 10.1'deki celiski bu kararla kapandi; kirici kisim uygulandi, korpus cevrildi.

### 11.1 Kaldirilan yuzey (derleme hatasi, uyari yok)

| Eski | Yeni | Nerede reddedilir | Ileti |
|---|---|---|---|
| `VAL(s)`, `VAL(OF T, s)` | `VALF64` / `VALI8..VALU64`, `VALF32` | parser (`parser_expr.fbs`) | `VAL kaldirildi; VALF64 ...` |
| `SQRT(x)` | `SQR(x)` | parser (`parser_shared.fbs`) | `SQRT kaldirildi; SQR kullanin` |
| `VALINT(s)` | `VALI32(s)` | semantic (`semantic_naming.fbs`) | `VALINT kaldirildi; VALI32 kullanin` |
| `BOOL(x)` | `x <> 0` / `BOOLEAN` | semantic | `BOOL kaldirildi; BOOLEAN kullanin` |
| `AS BOOL`, `AS VARIANT` | `BOOLEAN`, (ANY: bolum 11.4) | parser tip tablosu | `unknown type: BOOL/VARIANT` |
| `LIST_NEW/DICT_NEW/SET_NEW()` | `LISTNEW/DICTNEW/SETNEW()` | semantic | `LIST_NEW kaldirildi; LISTNEW kullanin` |
| `NULL`, `NOTHING`, `NIL` | `NONE` | semantic (`semantic_null_literal.fbs`) | `<AD> kaldirildi; yokluk adi NONE` |

Ic adlar (motorlar degismedi): `LIST_NEW/DICT_NEW/SET_NEW` (kanonik ad semantic'te ic ada iner), NAN/INF'in ic `VAL("")/VAL("1e999")` dugumu (parser dogrudan kurar, kullanici yolundan gecmez). Bu nedenle ic adlar global rutin adi olarak ayrilmis kalir (S-288 listesi); kanonik adlar da eklendi: `LISTNEW DICTNEW SETNEW ISNONE ISTYPE` (yama 26).

### 11.2 Yeni yuzey

| Yuzey | Indirgeme | Tip |
|---|---|---|
| `NONE` | NUMBER 0, tip `TYPE_NULL` | yokluk |
| `ISNONE(x)` | `x = NONE` | BOOLEAN |
| `ISTYPE(x, T)` skaler T | derleme zamani sabiti (x'in statik tipi `SemTnPlainClass`); tip bilinmiyorsa derleme hatasi | BOOLEAN |
| `ISTYPE(x, Sinif)` | `INSTANCEOF(x, Sinif)` | BOOLEAN |
| `IS.T(x)` | `ISTYPE(x, T)` (parser `CALL_EXPR v="IS.T" op="." left=KEYWORD_REF IS`; yama 24d onek duzeltmesi) | BOOLEAN |

Kullanici ayni adla rutin tanimladiysa (S-288) o rutin kastedilir (yalniz ayrilmamis adlar icin).

### 11.3 Yamalar ve olcum

| Yama | Is |
|---|---|
| 24 | kaldirma + ISNONE/ISTYPE/IS.T; korpus 165 dosya cevrildi (`p6_testler_yeni2.zip`: NOTHING/NULL/NIL -> NONE, SQRT -> SQR, VAL( -> VALF64(, VAL(OF T, -> VALT ailesi, LIST_NEW -> LISTNEW; VAL hata semantigi testleri `TRY ... CATCH e AS ERROR(6101 TO 6106)` ile) |
| 24b | IS.T noktali ad dali; olu BOOL/VARIANT TYPE_REF denetimi silindi |
| 24c | B3: legacy AST-x64 `DELETE` sonrasi istisna denetimi (yikicidaki THROW TRY'a ulasir) |
| 24d | IS.T op "." dalinda deger "IS.T" geliyordu -> `Mid(nm, 4)` |
| 25, 25b | R1 (asagida) |
| 26 | kanonik adlar ayrilmis |

Olcum (is 0061, `claude_p6c_20261122`):

| Takim | Sonuc |
|---|---|
| tip_p6_ad | 78/78 |
| v2_design_audit | 165/174 (kalan 9 = bolum 9 A/A2/B, kayitli S isleri) |
| libraries/uxgsl | 32/32 |
| tip_p4_error | 66/66 |
| tip_p2_parse | 52/52 |
| turkce_ad | 150/150 |
| legacy_astx64 | 19/19 |
| p13b_dtor | 12/12 |
| oop_parity | OOP_SONUC |

### 11.4 R1 -- dosya acma hatasi `-e` bayragina bagliydi (gerileme kok nedeni)

| | |
|---|---|
| Belirti | `INCLUDE "include/modules/uxregex.uxmh"` sonrasi `unknown symbol: uxregex` (v2 audit regex/graf 8 hucre, libraries/uxgsl 32 hucre). Ilk yorum yama 24'tu; dogrudan `.bas` INCLUDE'u ve ayni kodun satir ici hali calisiyordu, AST JSON 158 KB -> 4 KB (INCLUDE icerigi yok) |
| Kok neden | yayin derlemesinden `-exx` cikarildi (diger oturum, bolum 13.1 `build_uxb_main_64.ps1`; exe 14,3 -> 10,9 MB, `-lfbmt` -> `-lfb`). FreeBASIC'te `On Error GoTo` yalniz `-e/-ex/-exx` ile tetiklenir. `LexerReadTextFile` deyim bicimi `Open` + `On Error GoTo` kullaniyordu: yoksa olan ilk aday yol (kaynak dizinine gore) "acildi" sayildi, `EOF` dogru -> bos metin, basari dondu; arama hic sonraki adaya (proje kokune tirmanma) gecmedi |
| Cozum | `On Error` ile korunan 22 deyim (13 dosya) islev bicimine: `If Open(... As #f) <> 0 Then GoTo <etiket>`, `If Kill(p) <> 0 Then ...` -- islev bicimi hata kodunu bayraktan bagimsiz dondurur, `Err` yine dolar. Yerel metin tanimini atlayan dal (FB error 105) `error_system_adim45.fbs`'te `Exit Sub` ile (25b) |
| Kapsam disi (bilerek) | `On Error`'suz ~55 deyim bicimi `Open` (rapor/JSON yazicilari): `-exx`'li derlemede derleyiciyi dusururdu, simdi sessiz; cogu `Err` denetliyor (`ffi_signer`, `preprocess_package`, `meta_eval`, `js_emitter`, `exec_ffi_runtime`, `file_io` kullanici OPEN'i). Ayri is: denetimsiz yazicilar |
| Dogrulama | olmayan INCLUDE artik `LEX_INCLUDE_FAILED` |

### 11.5 Yapilmayanlar (plan, sira bekler)

| Konu | Durum | Plan |
|---|---|---|
| ANY dinamik tip, `ISANY` | yok | tasarim bolum 6: ANY = (tip etiketi, 8 bayt yuk) acik yerlesim; `ISANY(x)` derleme zamani (x'in statik tipi ANY mi). Gizli ayirma yok: STRING yuku tutamac, sahiplik acik |
| FUNCPTR / DLLHANDLE / CASTPTR yuzeyi | yok | P7 ile (FFI imza tablosu uzerinden) |
| INSTANCEOF | yalniz AST ve AST-x64 | MIR/x64/JS/WASM'da sinif kimligi (vtable isaretcisi) karsilastirmasi; `ISTYPE(x, Sinif)` bu motorlarda su an derleme hatasi -- yeni kayit |
| `__uxb_rt_val_i64` NaN korumasi | acik | native VALI64 yolunda NaN -> 6104 |
