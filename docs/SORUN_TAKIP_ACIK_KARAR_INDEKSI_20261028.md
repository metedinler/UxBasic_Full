# SORUN TAKİP – AÇIK / KARAR BEKLEYEN KAYITLAR (28.10.2026)

**Kaynak:** `ai_koordinasyon/SORUN_TAKIP.md` (27 Ekim 21:45 kaynak arşivi).
**Yöntem:** `## S-NNN` başlıkları altında ilk `**Durum:**` etiketi esas alınarak **statik** envanter çıkarıldı. Sonradan gelen tarihli güncellemeler, farklı kapsamlardaki kapanışlar ve yinelenen S kimlikleri bu ilk etiketi geçersiz kılabilir. Bu dosya *yeniden test edilmiş güncel iş durumu* veya *otomatik kapanış kaydı* değildir. `###` tarihsel alt başlıklar ayrı sayılamamıştır.

- İncelenen üst düzey başlık: **668**
- Açık, kısmi, devam veya tasarım statüsünde bulunan satırlar: **324**
- Yalnızca `KARAR-BEKLIYOR`: **4**
- Açık statülü satırlar içinde yinelenebilen benzersiz kimlik: **324**
- İlk durum etiketi bulunmayan başlıklar (elle kontrol): **27**

**Önemli:** Proje içindeki `CANLI_TAKIP.md`, daha kapsamlı mekanik denetimin `reports/coordination_status/status.json` dosyasında olduğunu söylüyor; bu arşivde `reports/` yoktur. Buradaki sayıları resmî toplam veya başarı oranı saymayın.

## Özellikle DECLARE, SHADOW ve kapsam tasarımıyla ilgili açık iş sırası

| S | İlk kayıt durumu | Bu incelemeyle ilişkisi |
|---|---|---|
| S-223 | `ACIK` | Rutin aşırı yüklemede motor ayrışması; ileride tam-imza çözümleme. |
| S-271 | `ACIK` | Birden çok USING ile aynı adlı rutin sessizce ilkini seçiyor. |
| S-288 | `KARAR-BEKLIYOR` | Yerleşik LEFT adını kullanıcı rutiniyle paylaşma; OF SHADOW kararı bekliyor. |
| S-306 | `ACIK` | PIPE işlevi gibi çağrılınca rota farkı. |
| S-329 | `ACIK` | Tanımsız çağrı için ortak derleme-zamanı tanısı eksik. |
| S-338 | `ACIK` | PIPE özyinelemesi ve THREAD doğrudan çağrısı tutarsız. |
| S-354 | `ACIK` | İç içe MODULE/NAMESPACE nitelikli çağrı bozuk. |
| S-395 | `ACIK` | DECLARE EVENT/THREAD/PIPE/PARALEL (+SLOT?) henüz parserda yok. |
| S-400 | `ACIK` | FFI THREADSAFE/THREADAFFINE/GUARDED sözleşmesi yok. |
| S-620 | `KARAR-BEKLIYOR` | Dondurulmuş UXOTCC Stage-0, yeni DECLARE kuralı ve sözcük değişimleriyle derlenmiyor. |
| S-239 | `ACIK` | SLOT kimlik çakışması / semantik kontrol. |
| S-241 | `ACIK` | EVENT ve çoklu SLOT yürütme beklentisi. |
| S-166 | `KISMEN-YAPILDI-DOGRULANDI` | Dönüş tipi ve RETURN kontrolünün bazı motor/kapsamları kısmi. |
| S-030 | `BELIRTILMEMIS` | Task / worker asenkron sağlayıcı genel hedefi kısmen/açık. |

## Karar bekleyen dört kayıt (başlık etiketi)

- **S-288** (kaynak satırı 4197): S-288 — [G-DIL-9] Yerleşik işlevle aynı adı taşıyan kullanıcı işlevi (`FUNCTION Left`) AST'de yerleşiğe çarpar ("LEFT expects 2 … (AST)
- **S-491** (kaynak satırı 6139): S-491 — [G-DIS-12] DLL'den dönen `PTR` değeri yorumlayıcılarda 31 bitlik **etiketli bir tutamaçtır**, x64'te gerçek adrestir (ABI10 … (AST, MIR ↔ x64)
- **S-501** (kaynak satırı 6228): S-501 — [G-HATA-12] Türkçe tanı metinleri Türkçe harfsiz, ASCII'ye indirgenmiş yazılır: ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u (tüm motorlar (Türkçe tanı iletileri))
- **S-620** (kaynak satırı 7393): S-620 — [G-ARAC-8] Dondurulmuş sürüm paketindeki `tools/uxotcc_final_release/src/uxotcc.uxb` (UXOTCC'nin uXBasic Stage-0 bootstrap … (tools/uxotcc_final_release/src/uxotcc.uxb (altı yol))

## ACIK (247 başlık)

- **S-086** · satır 2200: S-086 — Legacy AST-x64: tamsayı `/` tamsayı bölme yapıyor; `CDBL/CSNG` yok; U64→F64 dönüşümü işaretli
- **S-091** · satır 2224: S-091 — Legacy AST-x64: F80/F128 değer YAZDIRMA `uxb_f80_to_str` bağlanamıyor (çalışma zamanı kütüphanesi bağlama planında yok)
- **S-094** · satır 2235: S-094 — MemoryRef v1'in kapsamadıkları (S-056'nın kalan işleri)
- **S-097** · satır 2251: S-097 — Dizi sınır dışı erişimi motorlar arasında farklıydı: AST sessizce yutuyor/bayat indekse yazıyordu, MIR belirsiz iletiyle, native x64 ve legacy denetimsiz
- **S-153** · satır 2813: S-153 — Birleşik yüzey matrisi (S-118 Antigravity) gerçek bir denetim değil: 35 sabit öğe, elle yazılmış "PASS"
- **S-154** · satır 2839: S-154 — Eski ada-göre tip kayıt defteri: DLL_HANDLE / FILE_HANDLE / FUNCTION_PTR `"POINTER"`a iniyor
- **S-157** · satır 2904: S-157-L — Legacy AST-x64: aynı halka hatası + TYPE/CLASS STRING alanı hiç desteklenmiyor (adres sayısı basıyor)
- **S-161** · satır 2922: S-161 — Aynı ifadede global okuma ile o globali değiştiren çağrının sırası AST ile MIR/native'de farklı
- **S-170** · satır 2982: S-170 — `uxb mtx` (`--emit-surface-matrices`) hiçbir dosya yazmıyor ama "PASS: 5 JSON matris dosyasi uretildi" diyor
- **S-191** · satır 3065: S-191 — `uxraylib_math_smoke.uxb` (raymath duman testi, ~700 satır / ~300 `CALL(DLL)`) AST/MIR yorumlayıcılarında aşırı yavaş (tek başına, başka iş yokken bile AST ~150+ sn CPU); kök neden doğrulanmadı
- **S-196** · satır 3216: S-196 — Yüzey kaydı (uxb_surface_registry.fbs) yeni komutları kapsamıyor; kapsam kapısı eksikleri yakalayamıyor
- **S-203** · satır 3388: S-203 — x64: programda ASSERT/TRY/THROW varken, bir çağrıdan sonra gelen `DIM dizi(n)` "array not declared" ile derlenmez (AST/MIR doğru)
- **S-204** · satır 3414: S-204 — Kılavuz V2 sınır kataloğu: 169 kusur ayrı kayıt olarak sıraya alındı (S-205 … S-373)
- **S-205** · satır 3419: S-205 — [G-CLI-2] `--source-map-json-out`, `--doc-json-out`, `--release-json-out` hata vermeden 0 baytlık dosya yazar (map, doc, rel)
- **S-206** · satır 3429: S-206 — [G-CLI-4] Yardım metni "terminale basar" der; terminale hiçbir şey yazılmaz, yalnız JSON dosyaları yazılır (--dump-ast, --dump-mir, --debug-token-dump)
- **S-207** · satır 3437: S-207 — [G-CLI-5] Her değeri (uydurma bir ad bile) sessizce kabul eder ve etkisizdir; aşamayı fiil belirler (--stop-after)
- **S-208** · satır 3446: S-208 — [G-CLI-6] Yardım metni anar ama bu adlar kayıtlı değildir; INFO satırları basılmaya sürer (--sessiz, --ayikla)
- **S-209** · satır 3454: S-209 — [G-CLI-9] Hata vermeden hiçbir dosya yazmaz (--json-out)
- **S-210** · satır 3462: S-210 — [G-DIL-4] İlk değeri verilmeyen `STRING` değişken AST'de `0` ile başlar; MIR ve x64'te boş metindir (AST)
- **S-213** · satır 3492: S-213 — [G-DIL-8] `5 + "a"` ve `"a" + 5` hata vermez, `5a` / `a5` üretir (üç motor)
- **S-214** · satır 3501: S-214 — [G-TIP-1] `DIM g AS BIGINT = 1` ile başlatılan değişken `I64` gibi davranır (25! → 7034535277573963776) (AST, MIR, x64 (BIGINT))
- **S-215** · satır 3510: S-215 — [G-TIP-2] `I32` taşması sarmaz (2147483647 + 1 → 2147483648) (JS)
- **S-216** · satır 3519: S-216 — [G-TIP-3] `U32` alt taşması işaretli yazdırılır (0 - 1 → -1; beklenen 4294967295) (WASM)
- **S-218** · satır 3539: S-218 — [G-TIP-6] Eski tip adları kabul edilir (LONG, INTEGER → I32; SHORT → I16; BYTE → I8; UBYTE → U8; UINT, ULONG → U32; LONGINT → … (üç motor)
- **S-221** · satır 3578: S-221 — [G-KOLEKSIYON-3] `FOR EACH v IN ifade` ifade bir değişken değilse (`LISTGET(dis, 0)` ya da nesne alanı `s.urunler`) koleksiyonu … (AST, MIR, x64, JS)
- **S-222** · satır 3587: S-222 — [G-KOLEKSIYON-5] `LISTADD(l, kayit)` ile `LIST` içine `TYPE` kaydı koymak hata vermez, ama `FOR EACH q IN l` ile okunan kaydın … (AST, MIR, x64, JS)
- **S-223** · satır 3595: S-223 — [G-YORDAM-1] Aşırı yükleme (aynı ad, farklı parametre sayısı): AST "duplicate routine" der, MIR ve JS yanlış sonuç verir, x64 … (AST, MIR, x64, JS)
- **S-225** · satır 3614: S-225 — [G-YORDAM-3] `I32` parametreye metin vermek (`P("a")`) hata değildir: AST ve MIR `0`, x64 çöp sayı kullanır (AST, MIR, x64)
- **S-226** · satır 3623: S-226 — [G-YORDAM-4] `I32` parametreye `2.5` vermek: AST ve MIR sessizce keser (2), x64 `0` kullanır; oysa atamada açık dönüşüm şarttır (AST, MIR, x64)
- **S-227** · satır 3632: S-227 — [G-VERI-3] `FUNCTION … AS TYPE` (kayıt döndüren işlev): alanlar sıfırlanır; hiçbir motorda doğru değildir (AST, MIR, x64)
- **S-228** · satır 3640: S-228 — [G-VERI-4] Tüm diziyi kopyalama `b = a`: MIR kopyalar, AST ve x64 kopyalamaz (AST, x64)
- **S-229** · satır 3649: S-229 — [G-VERI-6] Kaydı bir işleve **değerle** geçirmek (`FUNCTION T(p AS N) AS I32: RETURN p.x + p.y`, çağrı `T(a)`): AST ve MIR … (AST, MIR, JS, x64)
- **S-230** · satır 3657: S-230 — [G-VERI-9] Kayıt (`TYPE`) içinde sınıf tipli alan (`m AS Motor`): `k.m = NEW Motor(90)` ya da yerel değişkenle atama hata … (AST, MIR, x64, JS)
- **S-231** · satır 3665: S-231 — [G-NESNE-1] `STATIC` üye: AST "field root variable missing" hatası verir, MIR `0` yazar, x64 doğru (`2`) çalışır (AST, MIR)
- **S-232** · satır 3674: S-232 — [G-NESNE-2] `PRIVATE` ve `PROTECTED` alanlara dışarıdan erişim denetlenmez (`k.gizli = 5` çalışır) (AST, MIR, x64)
- **S-234** · satır 3693: S-234 — [G-NESNE-8] `VIRTUAL METHOD … AS F64` x64'te `0`/çöp döndürür; ondalıklı alana tamsayı sabiti (`d.en = 3`) yazmak da çöp üretir (x64)
- **S-235** · satır 3702: S-235 — [G-NESNE-10] Sınıf tipli alan (bir sınıfın içinde başka sınıf tipli `DIM m AS Motor`): `THIS.m = NEW Motor(90)`, `a.m = NEW …` (AST, MIR, x64, JS)
- **S-236** · satır 3710: S-236 — [G-NESNE-11] Sınıf içindeki `TYPE` alanına **metot içinden** erişim: AST doğru (`30`, `12`); MIR okuduğunda `0`, yazdığında … (MIR, x64, JS)
- **S-237** · satır 3718: S-237 — [G-NESNE-9] Bir işlevin ya da MAGIC işlecin döndürdüğü nesne AST'de ardışık çağrılar arasında paylaşılır: `x = Yap(2)` ve `y = …` (AST)
- **S-238** · satır 3727: S-238 — [G-GOREV-3] `THREAD` içinde `TASKOUT = …` yazıp dışarıda `PRINT TASKOUT` okumak AST'de hata, MIR'de `taskout` metni, x64'te çöp … (AST, MIR, x64)
- **S-239** · satır 3736: S-239 — [G-GOREV-4] Aynı SLOT numarasının iki kez kullanılması kabul edilir (tasarım: derleme hatası) (AST, MIR, x64)
- **S-240** · satır 3745: S-240 — [G-GOREV-10] `TASK OF I32` tutamacıyla aritmetik (`a + 1`) derleme hatası vermez; tutamaç sayısını kullanır (AST, MIR, x64)
- **S-241** · satır 3754: S-241 — [G-GOREV-11] Bir `EVENT`'e birden çok `SLOT` bağlandığında işleyici bir kez çalışır (tasarım: her bağlama için) (AST, MIR, x64)
- **S-245** · satır 3793: S-245 — [G-JS-4] `I64`/`U64` değerler `Number`'a düşer: 9223372036854775807 → 9.223372036854776e+18; 18446744073709551615 → … (JS)
- **S-249** · satır 3838: S-249 — [G-JS-12] Sınıf alanındaki `DICT` (kurucuda `DICT_NEW()` ile üretilmiş): iki `DICTSET` sonrası `DICTLEN` `1` (beklenen `2`), … (JS)
- **S-252** · satır 3868: S-252 — [G-WASM-3] `DICT` ve `SET` boş satırlar ve `0` yazar (WASM)
- **S-253** · satır 3876: S-253 — [G-WASM-4] `HEX`/`OCT`/`BIN` metin işlevleri boş ya da `0` üretir (WASM)
- **S-254** · satır 3884: S-254 — [G-WASM-5] `ATOMIC` işlemleri boş ya da `0` üretir (WASM)
- **S-255** · satır 3892: S-255 — [G-WASM-6] `MAGIC` ile tanımlı `+` işleci `0` döndürür (beklenen 4) (WASM)
- **S-256** · satır 3902: S-256 — [G-KUT-1] `uxpath` işlevlerinden `FileName`, `DirectoryName`, `Stem`, `IsInside` ayırıcılı yollarda yanlış sonuç verir … (AST, MIR, x64)
- **S-257** · satır 3910: S-257 — [G-KUT-6] `uxtensor`: hatalı boyutta (`Create2D(0, 3)`, `Create1D(-5)`) ya da uyumsuz işlemde (2x3 ile 2x3 `MatMul`) tutamaç … (AST, MIR, x64)
- **S-258** · satır 3918: S-258 — [G-KUT-7] `uxdatetime.ParseUtc` yalnız `YYYY-AA-GGTSS:DD:SSZ` biçimini ve üç haneli `.mmm` kesrini doğru okur (AST, MIR, x64)
- **S-259** · satır 3926: S-259 — [G-KUT-8] `uxdatetime`: 1970'ten önceki tarihlerde `ParseUtc` çöp sayı döndürür (`1969-12-31T00:00:00Z` → 1844674320970955) … (AST, MIR, x64)
- **S-260** · satır 3934: S-260 — [G-KUT-11] `uxhttp` dönüş değerleri tek tip değildir: `SetUrl`/`SetMethod`/`AddHeader`/`SetBody` başarıda `1` döndürür, … (AST, MIR, x64)
- **S-261** · satır 3942: S-261 — [G-KUT-12] `uxjsruntime`: `JsBootstrapUxb` çağrılmadan `JsResultJson` sessizce boş metin döndürür (hata iletisi yoktur) (AST, MIR, x64)
- **S-262** · satır 3950: S-262 — [G-KUT-13] `uxpython`: `PythonInt` int64'e sığmayan sayıda (örn (AST, MIR, x64)
- **S-263** · satır 3958: S-263 — [G-KUT-15] `uxstats2`: geçersiz girdi çoğu işlevde `nan` verir (boş vektör, serbestlik derecesi 0 ya da eksi, oran p0 = 1.5) ama … (AST, MIR, x64)
- **S-264** · satır 3966: S-264 — [G-KUT-16] `uxmathcore`: tamponun tipine sığmayan değer sessizce bozulur (I32 tamponuna `3000000000` → `-2147483648`; … (AST, MIR, x64)
- **S-265** · satır 3974: S-265 — [G-KUT-17] `uxnn3`: `Init` ve `TrainDataset`'e aynı tohum verilse de aynı işlemde ikinci kez eğitilen aynı yapılandırma farklı … (AST, MIR, x64)
- **S-266** · satır 3982: S-266 — [G-KUT-19] `uxmath`: `UXMATH_VecSet(v, 9, x)` vektörün sonundan ötesine yazarsa vektörü sessizce büyütür (3 elemanlı vektör 10 … (AST, MIR, x64)
- **S-267** · satır 3990: S-267 — [G-KUT-20] `uxuuid` yalnız Windows GUID biçimini, yani süslü parantezli `{8-4-4-4-12}` yazımını geçerli sayar (AST, MIR, x64)
- **S-268** · satır 3998: S-268 — [G-KUT-22] `uxregex.Compile` geçersiz desende ve `uxsqlite.Open` açılamayan dosyada `0` döner, ama asıl neden okunamaz: iletiyi … (AST, MIR, x64)
- **S-269** · satır 4006: S-269 — [G-KTIP-2] AST `RATIONAL`'ı kesin kesir olarak değil ondalık sayı olarak hesaplar ve yazar: H(5) için `137/60` yerine … (AST)
- **S-271** · satır 4027: S-271 — [G-MODUL-3] Aynı adlı işlev iki modülde varsa ve ikisi de `USING` ile açıldıysa çağrı hata vermez, ilk açılan modülün işlevine … (AST, MIR, x64)
- **S-272** · satır 4035: S-272 — [G-DIS-1] `IMPORT(C, "yol")`, `IMPORT(CPP, …)`, `IMPORT(ASM, …)` yalnız yolu çözer ve doğrular (proje kökünün dışına çıkan yol … (AST, MIR, x64)
- **S-273** · satır 4043: S-273 — [G-DIS-7] `"F64"` olarak bildirilen argümana tamsayı verilirse (`CALL(DLL, …, "F64", 4)` ya da `I32` değişken) AST ve MIR … (x64)
- **S-274** · satır 4052: S-274 — [G-ONISLEM-1] `%%IF` yalnız şunları bilir: `TRUE`/`FALSE`, sayı, makro adı (değeri 0 değilse doğru) ve `==`, `!=`, `<>`, `=` … (önişlemci)
- **S-275** · satır 4060: S-275 — [G-ONISLEM-2] Döngü değişkeni `%%AD` biçiminde yazılırsa, adı bir yönerge adının başıyla çakışan değişken o yönergeyi bozar (`%%I` … (önişlemci)
- **S-276** · satır 4068: S-276 — [G-ONISLEM-3] Dengesiz `%%IF` / `%%ELSE` / `%%ENDIF` (eksik ya da fazladan `%%ENDIF`, tek başına `%%ELSE`) hata vermez (önişlemci)
- **S-277** · satır 4076: S-277 — [G-ONISLEM-4] `%%CONFIG_FILE` dosyayı bulamazsa derlemeyi durdurmaz; yalnız önişlemci tanı listesine "failed" yazar (önişlemci)
- **S-278** · satır 4084: S-278 — [G-ONISLEM-5] `%%LOCK_META` kilidini bozan `%%SET`/`%%DEFINE` reddedilir ama yalnız tanı listesine yazılır; derleme sürer (önişlemci)
- **S-282** · satır 4122: S-282 — [G-ONISLEM-20] Yönerge satırının sonuna yazılan `'` yorumu makro değerine girer: `%%DEFINE X 3 ' not` sonra `PRINT X; " tamam"` … (önişlemci)
- **S-284** · satır 4150: S-284 — [G-ONISLEM-16] Blok yönergelerinin gövdesinde (`HTML_BEGIN` … ) `{{AD}}` makroları açılmaz; gövde olduğu gibi çıktıya girer (önişlemci)
- **S-286** · satır 4169: S-286 — [G-META-1] `REM %%ATTR …` ve `REM %%MIR …` satırları yalnız yorumdur: ad yanlış da yazılsa (`REM %%ATTR BU_YOK`) hata verilmez, … (tüm motorlar)
- **S-287** · satır 4189: S-287 — [G-KUT-9] `uxnn`: `NetworkAddLayer` ile ağa eklenen katmanın sahibi ağdır (MIR, x64)
- **S-289** · satır 4207: S-289 — [G-TIP-4] `STRING` bir UTF-8 bayt dizisidir: `LEN("çğaö")` = 7 (JS'te 4); `LEFT`, `MID`, `ASC`, `CHR`, `INSTR` bayt temellidir, … (AST, MIR, x64 ↔ JS)
- **S-290** · satır 4215: S-290 — [G-METIN-1] `MID(s, 0, n)`: AST "MID start must be >= 1" hatası verir, MIR boş metin, x64 "ab" döndürür (AST, MIR, x64)
- **S-291** · satır 4223: S-291 — [G-METIN-2] `VAL("&HFF")`: AST ve MIR 255, x64 0 verir (x64)
- **S-292** · satır 4233: S-292 — [G-METIN-3] `INSTR(s, "b", 3)` (başlangıç sonda) AST ve MIR'de 0 verir, x64'te ikinci değer yazılmaz; doğru yazım başlangıcı ilk … (AST, MIR, x64)
- **S-293** · satır 4242: S-293 — [G-KOLEKSIYON-1] `LISTADD(l, "elma")` sonra `PRINT LISTGET(l, 1)`: AST `0`, MIR doğru, x64 çöp sayı yazar (`DICTSET`/`DICTGET` için de … (AST, MIR, x64)
- **S-295** · satır 4261: S-295 — [G-AKIS-2] `FOR i = 1 TO n` gövdesinde `n` değişirse AST bitişi bir kez hesaplar (BASIC anlamı); MIR ve x64 her turda yeniden … (AST ↔ MIR, x64)
- **S-296** · satır 4270: S-296 — [G-YORDAM-5] Özyineleme derinliği: AST 100'den az ("call stack limit exceeded"), MIR 50'den az (FreeBASIC "stack overflow"), x64 … (AST, MIR, x64)
- **S-297** · satır 4280: S-297 — [G-VERI-1] Kayıt dizisinde eleman takası (`t = k(j)`, `k(j) = k(j+1)`): AST'de etkisiz, MIR doğru, x64 (STRING alanlıysa) … (AST, x64)
- **S-298** · satır 4289: S-298 — [G-VERI-2] `BYREF` kayıt parametresi (`SUB Art(BYREF p AS N)` içinde `p.x = p.x + 1`): AST doğru (`4`), MIR ve JS değişikliği … (MIR, JS, x64)
- **S-301** · satır 4324: S-301 — [G-HATA-2] Çalışma anı hataları (dizi sınırı, sıfıra bölme, boş nesne) `TRY` ile yalnız AST'de yakalanır; MIR ve x64'te program … (MIR, x64)
- **S-303** · satır 4346: S-303 — [G-DOSYA-1] `INPUT #n, sayiDegiskeni`: AST yalnız tamsayı okur, x64'te sayı değişkenine okuma bozuktur (AST, x64)
- **S-304** · satır 4355: S-304 — [G-DOSYA-2] İkili dosya (`FOR BINARY`, `GET`, `PUT`, `SEEK`) yalnız AST'de çalışır; MIR `RT_LIBRARY_CALL`, x64 yanlış sonuç verir (MIR, x64)
- **S-305** · satır 4363: S-305 — [G-DOSYA-3] Kanalsız `CLOSE`: AST kabul eder, MIR "CLOSE channel required" der, x64 derlemez (AST ↔ MIR, x64)
- **S-306** · satır 4372: S-306 — [G-GOREV-1] `PIPE`'ı işlev gibi çağırmak (`PRINT Ikile(3)`) yalnız AST'de çalışır; MIR `RT_LIBRARY_CALL`, x64 "CALL target … is … (MIR, x64)
- **S-307** · satır 4381: S-307 — [G-GOREV-5] `SLOT … OFF` başlangıç durumunu yalnız AST uygular; MIR ve x64 yok sayar (MIR, x64)
- **S-308** · satır 4390: S-308 — [G-GOREV-8] Görev hatası `JOIN`'de MIR ve x64'te ölümcüldür (program durur); AST'de `TRY` ile yakalanır (MIR, x64)
- **S-309** · satır 4399: S-309 — [G-GOREV-9] `ERRORTEXT` metninin tam biçimi motora göre değişir (AST satır ve rutin bilgisi ekler) (AST, MIR, x64)
- **S-310** · satır 4407: S-310 — [G-WASM-11] `ux_wasm_runtime.js` sayıyı yazdırırken `process` tanımlıysa (node) doğrudan standart çıktıya yazar ve … (WASM (node ve tarayıcı))
- **S-311** · satır 4415: S-311 — [G-KUT-4] Üçüncü taraf DLL'lere bağımlı kütüphaneler (DuckDB için `duckdb.dll`, SDL3, raylib, curl …) x64 `.exe` içinde ancak … (x64)
- **S-312** · satır 4424: S-312 — [G-KUT-10] Kapatılmış tutamacın yeniden kullanılması: AST ve MIR açık hata verir (`stale or invalid pointer handle token`), x64 … (AST, MIR, x64)
- **S-313** · satır 4433: S-313 — [G-KUT-21] `uxllama` sarmalayıcısında `Prompt` ve `PromptFile` işlevlerinin parametre adları (`prompt`, `promptFile`) işlev … (AST)
- **S-314** · satır 4441: S-314 — [G-MODUL-4] Modül içindeki `CLASS` `USING` ile kullanılınca AST "missing runtime vtable" der, MIR ve x64 çalışır; modül içindeki … (AST, MIR, x64)
- **S-315** · satır 4449: S-315 — [G-DIS-3] `CALL(DLL)` izin listesi (`build/manual/config/ffi_allowlist.txt`, başlık `UXB_FFI_ALLOWLIST_V1`) yalnız … (AST, MIR, x64)
- **S-316** · satır 4457: S-316 — [G-DIS-5] Argümansız DLL işlevinde tip listesi **hiç yazılmaz** (`CALL(DLL, "d", "f", I32, CDECL)`); boş metin yazılırsa (`…, …` (AST, MIR, x64)
- **S-317** · satır 4465: S-317 — [G-DIS-9] DLL'den dönen işaretçiye sayı eklemek (`taban + satir * 32`) yalnız x64'te çalışır; AST ve MIR bu işaretçileri opak … (AST, MIR)
- **S-318** · satır 4473: S-318 — [G-ONISLEM-8] `%%DEFINE` ve `%%SET` değerin başındaki ve sonundaki çift tırnağı atar (`%%DEFINE ADI "Ece"` → `Ece`) (önişlemci)
- **S-320** · satır 4491: S-320 — [G-ONISLEM-13] `%%CONFIG_FILE` ve `%%EMBEDTEXT` yolu **derleyicinin çalıştığı klasöre** göre çözülür; `INCLUDE` ise kaynak dosyanın … (önişlemci)
- **S-323** · satır 4550: S-323 — [G-CLI-3] `tools\run_validate_all_gate.ps1` aranır; dosya `tool_py\tools\` altında olduğu için fiil başarısız olur (chk)
- **S-324** · satır 4558: S-324 — [G-CLI-7] "Bilinmeyen CLI seçeneği: --verbose" ile reddedilir; oysa yardım metni bunu önerir (hlp --verbose)
- **S-326** · satır 4577: S-326 — [G-DIL-1] `DIM dizi(SABIT_AD - 1)`: x64 yalnız sayısal sabit sınır kabul eder ("DIM array bounds must be compile-time integer … (x64)
- **S-327** · satır 4586: S-327 — [G-DIL-2] Blok yorum `/' … '/` yok ("statement parse failed near OP('/')") (üç motor)
- **S-328** · satır 4594: S-328 — [G-DIL-3] `? ifade` kısayolu yüzey kaydında vardır ama çözümleyici reddeder ("statement parse failed near OP('?')") (üç motor)
- **S-329** · satır 4602: S-329 — [G-DIL-7] Tanımsız işlev çağrısı (`PRINT Bilinmeyen(3)`) AST ve MIR'de ancak çalışma anında hata verir (öncesinde çıktı … (AST, MIR)
- **S-330** · satır 4613: S-330 — [G-ISLEC-2] `@x` adres işleci çalışmaz (AST "NATIVE PEEKD out of range", x64 derlenmez); `x AND= 3`, `x OR= 3` ve `INC x, 5` … (AST, x64)
- **S-331** · satır 4621: S-331 — [G-KOLEKSIYON-4] Koleksiyon tipli dizi elemanı (`DIM dz(2) AS LIST`) ve sınıf alanı (`DIM urunler AS LIST` sınıf içinde) otomatik … (AST, MIR, x64, JS)
- **S-332** · satır 4629: S-332 — [G-VERI-5] `UNION` içinde dizi alanı (`bayt(3) AS U8`) "method call on a null object reference" hatası verir (AST, MIR, x64)
- **S-334** · satır 4648: S-334 — [G-VERI-8] Kaydın içinde kayıt dizisi alanı (`TYPE Sekil: kose(3) AS Nokta`) "assignment requires explicit cast TYPE_I32 to … (AST, MIR, x64, JS)
- **S-335** · satır 4656: S-335 — [G-NESNE-5] `RETURN THIS` ile kendi tipini döndürmek (yöntem zinciri) "explicit cast TYPE_OBJECT to …" hatası verir (AST, MIR, x64)
- **S-337** · satır 4677: S-337 — [G-NESNE-12] Sınıf içinde dizi alanı (`DIM d(3) AS I32`) tanımlanır ama metot içinde `d(i) = v` "assign lhs must be ident, indexed … (AST, MIR, x64, JS)
- **S-338** · satır 4685: S-338 — [G-GOREV-2] `PIPE` kendini çağıramaz ("numeric operands required"); `THREAD` doğrudan çağrılamaz ("call in expression requires … (AST, MIR, x64)
- **S-339** · satır 4694: S-339 — [G-GOREV-6] Hiçbir görev yapısı çalışmaz; ret derlemede değil yürütme anında gelir: "UXB host binding missing: SLOT_DEF / … (JS)
- **S-340** · satır 4703: S-340 — [G-GOREV-7] Görev yapıları açıkça reddedilir (metin ve görev altyapısı yok) (WASM)
- **S-341** · satır 4712: S-341 — [G-JS-7] Derlemede ret yerine **yürütme anında** "UXB host binding missing: X": dosya G/Ç (`OPEN`), `SHELL … OUTVAR`, … (JS)
- **S-343** · satır 4736: S-343 — [G-JS-10] Yerel bellek yüzeyi (`VARPTR`, `PTR` bayt aritmetiği) "NATIVE_ONLY_UNSUPPORTED_ON_JS" ile derlemede açıkça reddedilir (JS)
- **S-346** · satır 4786: S-346 — [G-WASM-9] Geçersiz WAT üreten durumlar (hata derleyicide değil, dış araçta `wat2wasm`'da görünür): `U64` sabiti (`invalid …` (WASM)
- **S-347** · satır 4801: S-347 — [G-WASM-10] uXBasic'in ürettiği her WASM modülü, kullanılmasalar bile dört `ux` içe aktarması taşır (`host_call4`, `host_call16`, … (WASM)
- **S-348** · satır 4809: S-348 — [G-KUT-2] `uxlogic.dll` içinde `uxlogic_prolog_query_ex` dışa aktarılmamıştır, ama sarmalayıcı bu işlevi anar (x64)
- **S-349** · satır 4817: S-349 — [G-KUT-3] `uxcapi.dll` yüklenemiyor (`WinError 127: Belirtilen yordam bulunamadı`, bir bağımlılık uyuşmazlığı); bu yüzden … (tüm motorlar)
- **S-350** · satır 4825: S-350 — [G-KUT-5] Kütüphane işlev adıyla aynı adlı değişken (büyük/küçük harf farksız) atama hatası verir: `DIM det AS F64` + `det = …` (AST, MIR, x64)
- **S-351** · satır 4833: S-351 — [G-KUT-14] `uxaimath`: kaynaktaki yorum tensör köprüsünün isteğe bağlı olduğunu söylese de `uxtensor` önce `INCLUDE` edilmezse … (AST, MIR, x64)
- **S-352** · satır 4841: S-352 — [G-KTIP-1] Kütüphane tiplerinin sağlayıcısı (RATIONAL, TEXT_VALUE, TEXT_REF …) yalnız MIR'dedir (x64, JS, WASM, AST)
- **S-353** · satır 4850: S-353 — [G-KTIP-4] `LIBTYPE` bildirimli programı x64'e derlerken `uxb bld` yığın taşmasıyla çöker ("Aborting : stack overflow … … (x64 derleme)
- **S-354** · satır 4858: S-354 — [G-MODUL-2] İç içe `MODULE`/`NAMESPACE` (`Dis.Ic.F()`, `Dis.Ic.v`) çalışmaz: AST "field root variable missing", MIR boş nesne … (AST, MIR, x64)
- **S-355** · satır 4868: S-355 — [G-DIS-2] `DECLARE FUNCTION f LIB "x.dll" ALIAS "f" (…)` yalnız bildirimdir: bildirilen adı doğrudan çağırmak (`PRINT f(2, 3)`) … (AST, MIR, x64)
- **S-357** · satır 4886: S-357 — [G-DIS-6] `INLINE` blokları hiçbir motorda çalışan sonuç vermez: başlık ve ilke denetimi gerçektir (`ABI=WIN64`, `PRESERVE=`, … (AST, MIR, x64)
- **S-358** · satır 4894: S-358 — [G-DIS-8] `CODEPTR(Fonksiyon)` bir uXBasic işlevinin gerçek makine kodu adresini verir (C kütüphanesine geri çağrı olarak … (AST, MIR)
- **S-359** · satır 4903: S-359 — [G-KOLEKSIYON-2] `LISTGET`/`DICTGET` sonucunu `LIST`, `DICT`, `SET`, nesne ya da kayıt değişkenine atamak (`geri = LISTGET(dis, 0)`, … (üç motor + JS)
- **S-361** · satır 4920: S-361 — [G-HATA-4] `CATCH e` biçimi hata değerini bir değişkene vermez; `ERR`, `ERRORTEXT` gibi yerleşik adlar yoktur (üç motor)
- **S-362** · satır 4928: S-362 — [G-DOSYA-4] `LINE INPUT`, `FREEFILE`, `KILL`, `MKDIR`, `NAME`, `DIR`, `WRITE #` yoktur (üç motor)
- **S-363** · satır 4938: S-363 — [G-JS-11] `uxb jsw --emit-browser` HTML kabuğuna `<pre id="uxb-console"></pre>` yazar ama hiçbir şey bu öğeye bağlanmaz: … (JS (tarayıcı))
- **S-364** · satır 4946: S-364 — [G-KUT-18] `uxarchive` (libarchive 3.8.7): dosya ya da klasör adında Latin-1 dışındaki harfler (ğ, ı, ş, Ğ, İ, Ş, €, д, 日) varsa … (AST, MIR, x64)
- **S-365** · satır 4954: S-365 — [G-KTIP-3] Kesir sabiti ve kurucu yoktur: `a = 1 / 3`, `a = 2.5`, `RATIONAL(1, 3)`, `RATIONAL.FROM_I64(5)` hata verir; kesir … (AST, MIR, x64)
- **S-366** · satır 4962: S-366 — [G-KTIP-5] Genel `CLONE`/`RETAIN`/`DROP` indirgemesi yoktur: dinamik yüklü bir manifest (`DYNAMIC_PAYLOAD`) "library type … (tüm motorlar)
- **S-367** · satır 4971: S-367 — [G-ONISLEM-9] Makro değeri ya da gövdesi içindeki başka makro adları açılmaz (tek geçiş): `%%DEFINE B A` sonra `B` → `A` kalır; … (önişlemci)
- **S-369** · satır 4997: S-369 — [G-ONISLEM-10] `%%EVAL AD = ifade` hesap yapmaz; yalnız sayı sabitini ya da bir makro değerini kopyalar (`2 + 3` metin olarak kalır) (önişlemci)
- **S-371** · satır 5015: S-371 — [G-HIZ-1] Yorumlayıcılar yerel koddan çok yavaştır ve birbirlerinden de farklıdır (AST, MIR)
- **S-372** · satır 5024: S-372 — [G-HIZ-2] Kütüphane (DLL) çağrıları yorumlayıcılarda pahalıdır: 100 çağrı AST'de ≈ 9 sn (çağrı başına ≈ 90 ms, her çağrı ayrıca … (AST, MIR)
- **S-373** · satır 5033: S-373 — [G-HIZ-3] Kütüphane başlığı yükleme süresi işlev sayısıyla orantılı artar (AST, MIR, x64 derleme)
- **S-374** · satır 5042: S-374 — Kılavuz V2 sınır kataloğu: 2 kusur ayrı kayıt olarak sıraya alındı (S-375 … S-376)
- **S-375** · satır 5047: S-375 — [G-NESNE-13] Nesne listesini taban tipli bir döngü değişkeniyle gezmek (`DIM s AS Sekil` .. (AST)
- **S-376** · satır 5055: S-376 — [G-GOREV-12] Kütüphane tipi görev sınırından geçemez: `THREAD … AS RATIONAL` ve `DIM t AS TASK OF RATIONAL` anlam çözümlemede … (üç motor + JS)
- **S-377** · satır 5063: S-377 — [G-TIP-7] Tipli işaretçi yazımı `DIM p AS PTR TO I32` hata vermez ama ham `PTR` gibi davranır: `p + 1` bir bayt ilerler (`q - …` (AST, MIR, x64)
- **S-378** · satır 5072: S-378 — [G-NESNE-14] Tanınmayan `MAGIC` adı hata vermez: `MAGIC BU_YOK() … END MAGIC` ve `MAGIC ITER() … END MAGIC` kabul edilir, hiçbir … (AST, MIR, x64)
- **S-379** · satır 5080: S-379 — [G-NESNE-17] Sınıfın `BOOLEAN` alanını `STR(alan)` ile metne çevirmek AST'de `255` verir (MIR, x64 ve JS `-1`); düz `BOOLEAN` … (AST)
- **S-380** · satır 5088: S-380 — [G-DIS-10] `CALL(DLL, "C:\yol\x.dll", …)` mutlak yol: AST "CALL(DLL) library must not be absolute path (9208)" ile reddeder; MIR … (AST ↔ MIR, x64)
- **S-381** · satır 5096: S-381 — [G-NESNE-15] Tasarım kılavuzundaki `OPERATOR +(o AS T) AS T … END OPERATOR` bloğu ayrıştırılır ama işleci bağlamaz: `c = a + b` … (AST, MIR, x64)
- **S-383** · satır 5114: S-383 — [G-ARAC-1] `tools/uxbdll/uxbdll.py` derleyicinin bugünkü x64 çıktısında rutin etiketlerinin `uxb_fn_<AD>` adını taşıdığını … (uxbdll)
- **S-384** · satır 5122: S-384 — [G-ARAC-2] `tools/uxclazz/uxclazz.py` ürettiği kodu hiç gerçek derleyiciyle derlememiştir (araç belgesi bunu söyler): `DERIVE …` (uxclazz)
- **S-385** · satır 5130: S-385 — [G-DIL-11] `ERASE dizi` deyimi yoktur ("unknown symbol: erase"); tasarım belgeleri `REDIM`/`ERASE` sonrası eski işaretçinin … (üç motor + JS)
- **S-386** · satır 5139: S-386 — [G-TIP-8] Tasarımdaki 35 kanonik tipten `FUNCTION_PTR`, `DLL_HANDLE`, `FILE_HANDLE`, `JS_OBJECT`, `WASM_EXTERNREF`, `WSTRING`, … (üç motor + JS)
- **S-387** · satır 5149: S-387 — [G-TIP-9] Geniş sayı ailesi yalnız AST'de kısmen çalışır: `F128("1.5")` AST'de "unsupported call F128", MIR'de … (AST, MIR, x64, JS)
- **S-388** · satır 5159: S-388 — [G-KOLEKSIYON-6] Ortak yineleyici sözleşmesi (`ITER_CREATE/NEXT/CLOSE`), `MAGIC ITER`, `FOR EACH x IN CHAIN(a, b)` ve `FOR EACH x, y …` (AST, MIR, x64, JS)
- **S-389** · satır 5168: S-389 — [G-VERI-10] Tasarım kılavuzundaki STRUCT yazımı (gövdede `ABI CDECL`, `PACK 8`, `ALIGN 8` satırları) ayrıştırılamaz ("STRUCT: … (üç motor + JS)
- **S-390** · satır 5176: S-390 — [G-ARAC-3] UXClazz yalnız bir kaynak üreticisidir; `CLAZZ` satırı derleyiciye doğrudan verilirse ayrıştırılamaz ("END: … (uxclazz)
- **S-391** · satır 5184: S-391 — [G-HEDEF-1] Tasarım (20.09 PTR/6502 belgeleri, 23.09 kararları): `ADDR(taban, indeks, ölçek, kayıklık)` genel etkin adres işlevi … (üç motor + JS + WASM)
- **S-392** · satır 5193: S-392 — [G-HEDEF-2] Tasarım (V1 kılavuz §11): UXClazz üst katmanı (`CLAZZ VALUE/DATA/ENTITY/ACTOR/COMPONENT/NATIVE`, `DERIVE …` (üç motor + JS + WASM)
- **S-393** · satır 5201: S-393 — [G-HEDEF-3] Tasarım (V1 kılavuz §10): `PROPERTY … GET … END GET SET(v) … END SET` blok biçimi ayrıştırılamaz (üç motor + JS + WASM)
- **S-394** · satır 5209: S-394 — [G-HEDEF-4] Tasarım (15.09 OOP planı, 24.09 uzlaştırma denetimi): genel (generic) tipler (`Polynomial<F64>`), … (üç motor + JS + WASM)
- **S-395** · satır 5217: S-395 — [G-HEDEF-5] Tasarım (24.09 görev kararları): `DECLARE THREAD`, `DECLARE EVENT`, `DECLARE PIPE`, `DECLARE PARALEL` ile görev … (üç motor + JS + WASM)
- **S-396** · satır 5228: S-396 — [G-HEDEF-6] Tasarım (24.09 görev kararları): `TRIGGER SlotAdı, arg`, `TRIGGER SLOT 3, arg`, `ON SLOT ad` / `OFF SLOT ad` ile … (üç motor + JS + WASM)
- **S-397** · satır 5237: S-397 — [G-HEDEF-7] Tasarım (24.09 görev kararları, K1–K8): `KILL TASK t`, `PAUSE TASK t`, `RESUME TASK t` (işbirlikçi … (üç motor + JS + WASM)
- **S-398** · satır 5246: S-398 — [G-HEDEF-8] Tasarım (S-146 Model D, adım 4): `DIM SHARED x AS T` (genel ve yerel), `BYSHARED` parametre, `PIN`, THREAD `BYREF` … (üç motor + JS + WASM)
- **S-399** · satır 5255: S-399 — [G-HEDEF-9] Tasarım (S-146 Model D, adım 5): `LIST`, `DICT`, `SET`, dizi, `CLASS` nesnesi ve kütüphane tipinin görev sınırından … (üç motor + JS + WASM)
- **S-400** · satır 5264: S-400 — [G-HEDEF-10] Tasarım (S-146 Model D, adım 6): dış (FFI) işlevler için iş parçacığı üst verisi: `DECLARE … THREADSAFE | …` (üç motor + JS + WASM)
- **S-401** · satır 5273: S-401 — [G-HEDEF-11] Tasarım (S-146 Model D, adım 7): işaretçilerin ve MemoryRef bölgelerinin görevler arası paylaşımı (sahiplik, kuşak, … (üç motor + JS + WASM)
- **S-402** · satır 5282: S-402 — [G-HEDEF-12] Tasarım (S-030 faz 3-4, 18.09 yüzey matrisi, S-146 D5): JS'te Worker havuzu ve `SharedArrayBuffer`/`Atomics` ile … (JS, WASM)
- **S-403** · satır 5291: S-403 — [G-HEDEF-13] Tasarım (20.09 ve 23.09 kütüphane tipi belgeleri, UBASIC karşılaştırması): `COMPLEX`, `POLYNOMIAL`, `MATRIX`, … (üç motor + JS + WASM)
- **S-405** · satır 5341: S-405 — [G-HEDEF-15] Tasarım (23.09 kararları Halka G, S-136): üretici (generator) kayıt defteri: `%%DERIVE JSON, EQ, HASH FOR T`, … (önişlemci)
- **S-406** · satır 5361: S-406 — [G-HEDEF-16] Tasarım (24.09 web köprüsü ve yama kararları): `%%BRIDGE_BEGIN/HOST/PORT/TRANSPORT/PROTOCOL/END` (yerel EXE ↔ … (önişlemci)
- **S-407** · satır 5370: S-407 — [G-HEDEF-17] Tasarım (18.09 yüzey matrisi, "zorunlu kapanış kuralı", S-153, S-118): her yüzey öğesi tam bir teslim sınıfı taşır … (JS, WASM)
- **S-408** · satır 5379: S-408 — [G-HEDEF-18] Tasarım (18.09 yüzey matrisi, 2026-10-06 karar önerisi T08): JS'te `I64`/`U64` için BigInt, `F80`/`F128`/`BIG*` için … (JS, WASM)
- **S-411** · satır 5409: S-411 — [G-NESNE-18] `PRIVATE` bölümünde kısa `PROPERTY ad AS T` bildirimi sınıfın metotlarında çıplak adla alan gibi kullanılınca (`deger …` (MIR, x64, JS)
- **S-413** · satır 5428: S-413 — [G-ARAC-4] Üst düzey deyimi olmayan bir modülde hiçbir yerde başvurulmayan ve parametreden kopyalanan bir nesneyi `DELETE` eden … (x64 derleme (uxbdll modülleri))
- **S-414** · satır 5436: S-414 — [G-NESNE-19] `RESTRICTED` bölümündeki metoda dışarıdan çağrı AST'de çalışma anı hatasıdır ("access denied KUTU.GIZLI … (AST ↔ MIR, x64)
- **S-415** · satır 5445: S-415 — [G-TIP-10] `F128` değişkenine ondalık değer atamak MIR ve x64'te kesir kısmını sessizce atar: `a = 1.5: PRINT a` → AST ve JS … (MIR, x64)
- **S-416** · satır 5453: S-416 — [G-TIP-11] `BIGF`, `BIGD` ve `BALL` değişkenleri sıradan sayı atamasıyla kullanılınca: MIR'de çıplak `PRINT a` hiçbir şey yazmaz … (MIR, x64)
- **S-418** · satır 5470: S-418 — [G-WASM-16] Tamsayı **değişkenlerle** `/` ve `**`: `PRINT a / b` (7 / 2) ve `PRINT a ** b` (7 ** 2) boş satır ve `0` yazar (çıkış … (WASM)
- **S-419** · satır 5478: S-419 — [G-WASM-17] `NOT x` ve `~x` bit tersi değil mantıksal değil gibi çalışır: `NOT 0` → `1` (beklenen `-1`), `NOT 7` → `0` (beklenen … (WASM)
- **S-420** · satır 5486: S-420 — [G-WASM-18] Karşılaştırma, `&&` ve `ANDALSO` sonucu doğruysa `1` verir (öbür dört motor `-1`): `PRINT a > b` → `1`; `(a > b) + 5` … (WASM)
- **S-421** · satır 5494: S-421 — [G-WASM-19] `SGN(x)` boş satır ve `0` yazar (beklenen `-1`, `0`, `1`); tanımsız ya da gerçeklenmemiş bir işlev çağrısı (örneğin … (WASM)
- **S-422** · satır 5502: S-422 — [G-WASM-20] `F128`, `BIGINT`, `BIGF`, `BIGD` ve `BALL` değişkenleri WASM'da reddedilmez, `i32` gibi işlenir: `+`, `-`, `*` … (WASM)
- **S-423** · satır 5510: S-423 — [G-WASM-13] Sanal bellek sınırının (1 MiB) dışına yazmak ya da okumak: AST (çıkış kodu 5), MIR (13), x64 (1) ve JS (1) ayrı da … (WASM)
- **S-424** · satır 5518: S-424 — [G-TIP-12] `F80` aritmetiği (`+`, `*`, `/` …) yalnız AST'de çalışır; MIR, x64, JS ve WASM'da derlemede "mir: F80 arithmetic not … (MIR, x64, JS, WASM)
- **S-425** · satır 5526: S-425 — [G-ISLEC-3] Tekli `+x` ve `!x` bir **değişken** işlenenle x64, JS ve WASM'da derlenmez ("ADIM25 AST->MIR coverage failed: UNARY: … (x64, JS, WASM)
- **S-426** · satır 5534: S-426 — [G-ISLEC-4] Bir karşılaştırmanın sonucunu doğrudan `-`, `*`, `/` ya da `**` işlecinin işleneni yapmak (`(z = 0) * 3`, `3 - (a > …` (tüm motorlar)
- **S-427** · satır 5542: S-427 — [G-WASM-12] Skaler `BYREF` parametre derlemede reddedilir ("WASM backend does not support BYREF parameter X of ARTIR (WAT … (WASM)
- **S-428** · satır 5550: S-428 — [G-WASM-14] 8 baytlık (`Q`) bellek erişimi (`PEEKQ`/`POKEQ`) derlemede reddedilir ("WASM MEMORY_STORE: 8-byte (Q) access is not … (WASM)
- **S-429** · satır 5558: S-429 — [G-WASM-15] `PTR` tipine dönüşüm (`PTR(100)`) "WASM CAST target type is not supported by the i32 model: PTR" ile; `I64(x)`, … (WASM)
- **S-430** · satır 5566: S-430 — [G-HEDEF-21] Tasarım (20.09 JS/WASM kütüphane tipi arka uçları belgesi, 47 modül taraması): bir modülün hedefe göre farklı … (x64, JS, WASM)
- **S-432** · satır 5584: S-432 — [G-HATA-6] Sınır dışı erişim JS'te hata vermez: dizi okuma `0` döndürür, dizi yazma sessizce yok sayılır, negatif indeks `0` … (JS)
- **S-434** · satır 5601: S-434 — [G-DOSYA-5] Olmayan dosyayı `OPEN … FOR INPUT` ile açmak ve olmayan bir klasöre `OPEN … FOR OUTPUT` ile yazmak x64'te hata … (x64 (FARK: AST, MIR))
- **S-435** · satır 5610: S-435 — [G-ISLEC-6] `1 SHL s` (`s` bir `I32` değişken, 40): AST, MIR ve JS `1099511627776` (64 bit sonuç) verir, x64 `0` verir (x64)
- **S-436** · satır 5618: S-436 — [G-METIN-5] `VAL("abc")` AST, MIR ve x64'te `0`, JS'te `nan` verir (JS)
- **S-438** · satır 5636: S-438 — [G-HATA-7] Aynı çalışma anı hatası için çıkış kodu ve ileti motora göre değişir: AST çıkış 5, MIR 13, x64 1 ya da 2 (bazen ileti … (tüm motorlar)
- **S-439** · satır 5644: S-439 — [G-HATA-9] Tamsayı sıfıra bölmede (`5 \ 0`, `5 MOD 0`) x64 hiçbir ileti yazmadan çıkış kodu 2 ile durur; AST çıkış kodu 5 ve MIR … (x64)
- **S-447** · satır 5753: S-447 — [G-CLI-10] Yardım metni "Değişken, işlev ve kapsam (sembol) tablosu" ile "tip matrisi ve kullanıcı tipleri" der, seçeneğin … (--symbol-table-json-out, --type-table-json-out)
- **S-448** · satır 5762: S-448 — [G-CLI-12] `uxb bld` bu değişkenleri okuyup `interop\toolchain.env.bat` dosyasına yazar; ama aynı dosyadaki gömülü satırlar (`if …` (UXB_ASM_PATH, UXB_LINK_PATH, UXB_CC_PATH, UXB_CXX_PATH)
- **S-452** · satır 5796: S-452 — [G-CLI-11] Var olmayan kaynak dosya (uzantısı `.uxb` bile olsa) "Desteklenmeyen kaynak dosya uzantisi:  (.bas/.uxm/.uxb … (kaynak yolu (olmayan dosya))
- **S-453** · satır 5805: S-453 — [G-CLI-16] `jsw` fiiliyle `--emit-browser` olmadan `--manifest-out dosya.json` verilirse dosya yazılmaz ve uyarı çıkmaz (çıkış 0) (--manifest-out)
- **S-454** · satır 5813: S-454 — [G-CLI-17] İkisi de adıyla ve açıklamasıyla ("hangi yüzeyin hangi hedefte desteklendiğini gösteren arka uç matrisi") vaat ettiği … (--backend-matrix-json-out, --backend-report-json-out)
- **S-455** · satır 5821: S-455 — [G-CLI-19] `--diag-format xyz` gibi tanınmayan bir değer hata vermeden metin kipine düşer (çıkış 0, `INFO` satırları yazılır); … (--diag-format (geçersiz değer))
- **S-456** · satır 5829: S-456 — [G-HATA-10] Her tanının kodu ve katmanı, ileti metnindeki sözcüklerin sıralı alt dize aramasıyla tahmin edilir (`UXBErr45Infer`, … (AST, MIR (tanı kodu ve katmanı))
- **S-457** · satır 5837: S-457 — [G-CLI-18] Çıktı tek bir JSON belgesi değil, ayraçsız art arda yazılmış JSON nesneleridir (dizi değil) (--diag-format json)
- **S-458** · satır 5845: S-458 — [G-CLI-20] Derleyicinin bütün iletileri (`INFO`, `ERROR`, tanılar) ve çalıştırılan programın çıktısı **stdout'a** yazılır, … (uxb çıkış akışları)
- **S-461** · satır 5872: S-461 — [G-CLI-21] Klasör bileşeni olmayan EXE yolu (`--build-x64-out ilk.exe`, `.\ilk.exe`) çıkış 14 ve `build_all.bat failed with exit …` (bld --build-x64-out (yalın dosya adı))
- **S-462** · satır 5880: S-462 — [G-CLI-23] Programı çalıştırmayan fiillerde (`lex`, `par`, `ast`, `sem`, `hir`, `mir`, `x64`, `bld`, `jsw`, `wat`) bu seçenekler … (--program-output-out, --program-output-json-out, --final-screen-json-out)
- **S-463** · satır 5888: S-463 — [G-CLI-25] Her fiil ve bağlamda (hatalı program, `--parse-only`, `--x64-mode AST`, `bld` dahil) hata vermeden çıkış verir ama … (--parser-json-out, --error-summary-json-out, --active-bind-plan-txt-out, --x64-ast-report-json-out)
- **S-464** · satır 5896: S-464 — [G-CLI-26] AST ve MIR yorumlayıcısını birlikte çalıştırıp karşılaştırır; ama sonuçlar ayrışsa bile çıkış kodu 0 kalır, konsola … (--interpreter-backend BOTH)
- **S-465** · satır 5904: S-465 — [G-CLI-27] Hata vermeden kabul edilir ve hiçbir etkisi yoktur: altı fiilde (`run`, `x64`, `jsw`, `wat`, `mir`, `bld`) konsol … (--format-check, --strict, --time-passes, --parse-only, --ast-contract-check, --trace, --hook-trace, --trace-json, --enable-extfp-runtime, --extfp-strict, --extfp-diagnostics, --validate-all-fail-fast, --emit-nasm)
- **S-468** · satır 5932: S-468 — [G-CLI-24] Kayıt ölçütü "schema/status alanı olacak" der; ama şu çıktıların ikisi de yoktur: `--ast-json-out`, `--hir-json-out`, … (rapor JSON'ları (24 seçenek))
- **S-469** · satır 5940: S-469 — [G-CLI-30] `--codegen-source xyz` geçersiz değeri reddetmez (`x64` fiilinde `AST`, `MIR` ve `xyz` aynı `Codegen route: MIR …` (--codegen-source, --x64gen-out)
- **S-470** · satır 5948: S-470 — [G-CLI-29] Var olmayan ve adı **tam iki karakter** olan göreli çıktı kökü oluşturulamaz: `--out-root k1` (ya da `ab`, `12`, … (--out-root, --artifact-root, --run-id)
- **S-471** · satır 5956: S-471 — [G-CLI-31] Yardım metni ayrı raporlar vaat eder ama şu gruplar bayt bayt aynı dosyayı yazar: `--token-json-out` = … (aynı içeriği yazan seçenekler)
- **S-474** · satır 5984: S-474 — [G-KTIP-6] `RATIONAL` tipli bir `TYPE` alanı AST'de kesri tamsayıya yuvarlar: `t.r = a / b` (1/3) sonra `PRINT t.r` → `0` (3/2 … (AST)
- **S-475** · satır 5992: S-475 — [G-HEDEF-22] Üretilen x64 EXE bağımsız (tek dosyalık) değildir: en küçük program bile (`PRINT 42`, 64 KB) yanında … (x64)
- **S-476** · satır 6000: S-476 — [G-CLI-32] Yazım hatalı ya da eksik fiil (`uxb rnu k.uxb`, `uxb mtx k.uxb`, `uxb k.uxb`) tek satır `INFO: uXBasic started` yazıp … (bilinmeyen fiil, fiilsiz çağrı)
- **S-477** · satır 6008: S-477 — [G-CLI-33] `--wasm-out` verilmezse `.wasm` ikilisi ve `run_wasm.js` hiç yazılmaz; hata ya da uyarı olmadan çıkış 0 verilir ve … (wat --emit-wasm (--wasm-out yok))
- **S-478** · satır 6016: S-478 — [G-BELGE-1] İki eski örnek proje kılavuz ikilisinde çalışmaz (docs\uxbasic_5_cilt\examples\projects)
- **S-481** · satır 6046: S-481 — [G-HEDEF-23] Tasarım önerisi (`uXBasic WASM hedefi Metinler için doğrusal bellek mimarisi.md`, 2026-10-13; belge bunun doğrulanmış … (WASM)
- **S-482** · satır 6054: S-482 — [G-HEDEF-24] Tasarım önerisi (aynı belge, "Türkçe karakterler ve LEN meselesi"): `LEN` Unicode kod noktası sayar, yeni `BYTELEN` … (AST, MIR, x64, JS, WASM)
- **S-488** · satır 6115: S-488 — [G-HEDEF-25] Tasarım (15.09 OOP hedef tasarımı ve uygulama planı, §3–§10; belge "tasarım önerisi v1"dir ve `THIS`'in doğrudan … (üç motor + JS + WASM)
- **S-489** · satır 6123: S-489 — [G-KUT-23] Pencere ve oyun kütüphanelerinin yazılmamış yüzeyleri vardır (x64 (AST, MIR))
- **S-490** · satır 6131: S-490 — [G-HEDEF-26] Tasarım izi (15.09 tüm sistem kod denetimi; OOP planı §3.3): genel lambda / kapanış (closure) grameri ve sözcüksel … (AST, MIR, x64, JS, WASM)
- **S-492** · satır 6148: S-492 — [G-HEDEF-27] Tasarım (`docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md`, 2026-05-25): üç kaynak türü vardır: `.bas` (ana program, tüm … (AST, MIR, x64, JS, WASM)
- **S-493** · satır 6156: S-493 — [G-ARAC-5] Politika belgelerinin atıf yaptığı üç Python aracı kaynak ağacında yoktur: `tools/uxb_keyword_layer_matrix.py` ile … (araçlar)
- **S-494** · satır 6164: S-494 — [G-DOSYA-6] `INPUTF [#]kanal, hedef[, …]` deyimi (dil yüzeyi analizi, 2026-07-02: deyim kaydında vardır, sözcük tablosunda … (AST, MIR, x64, JS)
- **S-495** · satır 6172: S-495 — [G-HEDEF-28] Tasarım (`docs/FP_EXTENSION_ROADMAP_AFTER_STAGE4.md`): `F80` korunur ve harici bir kayan nokta çalışma zamanıyla … (MIR, x64, JS, WASM)
- **S-496** · satır 6180: S-496 — [G-HEDEF-29] Kütüphane yol haritalarında (`docs/UX*_ROADMAP.md`, 2026-05-25) "sonraki paket" diye yazılıp kütüphanelerde … (AST, MIR, x64)
- **S-522** · satır 6453: S-522 — [G-HEDEF-30] Tasarım (`docs/tasarim/UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md`, … (üç motor + JS + WASM)
- **S-546** · satır 6714: S-546 — [G-VERI-17] Kayıt (`TYPE`) dizisinin adresinden eleman alanına yazmak motorlara göre değişir (VARPTR (kayıt dizisi))
- **S-547** · satır 6722: S-547 — [G-NESNE-36] `INSTANCEOF(nesne, Sinif)` yalnız AST'de çalışır (`-1`); MIR çalışma anı hatası verir (`runtime library service has …` (INSTANCEOF (AST dışı))
- **S-552** · satır 6771: S-552 — [G-VERI-16] `TUPLE` ve `DATAFRAME` çekirdek tipi yoktur: `DIM df AS DATAFRAME` `unknown type: DATAFRAME [canonical=DATAFRAME]`, … (TUPLE, DATAFRAME (altı yol))
- **S-553** · satır 6780: S-553 — [G-TIP-29] `NAN` ve `INF` sabiti, `ISNAN()` ve `ISINF()` işlevi yoktur: `PRINT NAN` `type: unknown symbol` ile reddedilir; … (NAN, INF (altı yol))
- **S-556** · satır 6813: S-556 — [G-NESNE-31] Arayüz mirası yoktur: `INTERFACE IB EXTENDS IA` altı yolda ayrıştırma hatasıyla reddedilir; bir arayüz başka bir … (INTERFACE ... EXTENDS (altı yol))
- **S-557** · satır 6821: S-557 — [G-NESNE-32] Bir sınıfın içinde başka sınıf tanımlamak (`CLASS Dis`, içinde `CLASS Ic … END CLASS`) altı yolda ayrıştırma … (iç içe sınıf (altı yol))
- **S-558** · satır 6829: S-558 — [G-NESNE-33] Sınıf içinde `CONST` (`CLASS K`, içinde `CONST SINIR = 10`) altı yolda ayrıştırma hatasıyla reddedilir (sınıf sabiti (altı yol))
- **S-559** · satır 6837: S-559 — [G-NESNE-34] Arayüzde varsayılan metot gövdesi yazılamaz: `INTERFACE IA` içinde `METHOD F() AS I32` ve altına `RETURN 1 … END …` (arayüzde gövdeli metot (altı yol))
- **S-560** · satır 6846: S-560 — [G-NESNE-35] Bir sınıfta birden çok `CONSTRUCTOR` tanımlanamaz: parametresiz `CONSTRUCTOR()` ile parametreli `CONSTRUCTOR(a AS …` (kurucu aşırı yükleme (altı yol))
- **S-561** · satır 6854: S-561 — [G-YORDAM-10] Varsayılan (isteğe bağlı) parametre değeri yoktur: `FUNCTION Topla(a AS I32, b AS I32 = 10) AS I32` altı yolda … (SUB, FUNCTION parametreleri (altı yol))
- **S-625** · satır 7442: S-625 — [G-DOSYA-14] Dosya kanalı numarası 1 … 255 dışındaysa motorlar ayrışır: `OPEN … AS #256`, `#0` ve `#-1` AST'de «OPEN failed (7001) … (MIR, native x64, eski AST-x64 (AST doğru))
- **S-633** · satır 7812: S-633 — Native derleme Türkçe --out-root yolunda NASM nesne dosyasını açamıyor
- **S-655** · satır 8232: S-655 — [G-ARAC-9] Tam model koşusunda altı paket taban ikilisinde de düşer: iki WASM hücresi, `task_model`/`task_sync`/`exceptions_cross` eski AST-x64 sütunları ve `s219_rotate_width` WAT/WASM

## ACIK-DENETIM-ILERLEDI (1 başlık)

- **S-169** · satır 2962: S-169 — Native x64: uxraylib_math_smoke erişim ihlaliyle çöküyor (C0000005, hiç çıktı yok)

## ACIK-DENETIM-KANITI (5 başlık)

- **S-072** · satır 2066: S-072 — Kapı (gate) altyapısı ve tek tek kapı bulguları (denetim programının ilk çalıştırması)
- **S-090** · satır 2221: S-090 — AST yorumlayıcısı çok yavaş: 300 000 yinelemelik basit döngü ≈ 2 dakika
- **S-092** · satır 2229: S-092 — AST yorumlayıcısı F80 dizi elemanını 8 baytlık `Double` olarak saklıyor (x87 10 baytlık yük DEĞİL)
- **S-118** · satır 2284: S-118 — Özyineleme derinliği: AST 64. çağrıda "call stack limit exceeded", canonical-MIR yorumlayıcısı ~100. seviyede ÇÖKÜYOR (stack overflow); native 1000+ sorunsuz
- **S-631** · satır 7734: S-631 — Legacy AST-x64 VIRTUAL deyimi eksik

## ACIK-OLAY-METNI-EKSIK (1 başlık)

- **S-194** · satır 3192: S-194 — Kullanıcının derleme sonrası bellek uyarısı henüz ilişkilendirilemedi

## ACIK-TASARIM-KARARI-KAYITLI (12 başlık)

- **S-113** · satır 2482: S-113 — Raw `PTR` ile `PTR TO T` typed pointer ayrımı dil yüzeyinde yok
- **S-114** · satır 2491: S-114 — JS/WASM için hedef bağımsız kütüphane tipi ABI/manifest sözleşmesi yok
- **S-135** · satır 2529: S-135 — Genel iterator sözleşmesi, `MAGIC ITER`, `CHAIN` ve `ZIP` yok
- **S-136** · satır 2538: S-136 — Meta/generator registry ve normal-source üretim akışı resmileştirilmedi
- **S-550** · satır 6752: S-550 — [G-VERI-14] `DATA`, `READ` ve `RESTORE` deyimleri yoktur: `DATA 10, 20, 30`, `READ a` ve `RESTORE` altı yolda … (DATA, READ, RESTORE (altı yol))
- **S-551** · satır 6761: S-551 — [G-VERI-15] Python tarzı sabitler yoktur: dizi, `LIST`, `DICT`, `SET` ve demet değerini kaynakta doğrudan yazmanın yolu bulunmaz (sabit biçimleri (altı yol))
- **S-555** · satır 6801: S-555 — [G-NESNE-30] Çoklu kalıtım yoktur: `CLASS C EXTENDS A, B` altı yolda ayrıştırma hatasıyla reddedilir (CLASS ... EXTENDS (altı yol))
- **S-587** · satır 7090: S-587 — [G-HEDEF-32] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, eksik standart özellikler; denetim K-02): tür … (altı yol)
- **S-588** · satır 7099: S-588 — [G-HEDEF-33] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, desen eşleme): `SELECT CASE s … CASE IS k AS …` (altı yol)
- **S-589** · satır 7107: S-589 — [G-HEDEF-34] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, `USING`/RAII): `USING f AS Akis = NEW Akis() … …` (altı yol)
- **S-594** · satır 7152: S-594 — [G-HEDEF-39] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, karışımlar): `MIXIN Ad … END MIXIN` bloğu, … (altı yol)
- **S-595** · satır 7161: S-595 — [G-HEDEF-40] Tasarım (`docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md`, Mete'nin 2026-10-16 fikri): iki … (altı yol)

## ACIK-URUN-TASARIMI (1 başlık)

- **S-115** · satır 2500: S-115 — UBASIC matematiksel kavramları için çekirdeksiz ilk kütüphane tipi paketi yok

## DEVAM (8 başlık)

- **S-666** · satır 8299: S-666 — x86'e ait her şey emekli edilecek (AST yorumlayıcı ve AST-x64 KALIR): ölü x86 FFI kodu, 32 bit çalışma zamanı zinciri, hedef kabul listeleri, 32 bit derleme betikleri
- **S-667** · satır 8314: S-667 — Model D ortak STRING argümanı sonraki kullanıcı çağrısından önce kopyalanıyor
- **S-668** · satır 8321: S-668 — MIR sıralama geçişi saf STRING builtin çağrısını kullanıcı çağrısı bariyeri sayıyor
- **S-674** · satır 8359: S-674 — Çağrılan yordam çağıranın aynı adlı yerel STRING deposuna erişiyor
- **S-681** · satır 8405: S-681 — STRING aggregate güncellemesi hedefi iki kez çözüyor ve ortak RMW kilidini atlıyor
- **S-682** · satır 8410: S-682 — TYPE dizisinin STRING alanı MIR-x64/JS/WASM üreticilerinde eksik
- **S-683** · satır 8415: S-683 — Boş STRING dizi elemanları AST/MIR/JS'de sayısal0 başlatılıyor
- **S-685** · satır 8429: S-685 — Özel compiler paketi kütüphane DLL kapanışını taşımıyor; temiz CWD'de host/native yükleme düşüyor

## ERTELENDI (1 başlık)

- **S-147** · satır 2750: S-147 — `TASKGROUP.JOINALL()` → `LIST` sonuç sözleşmesi

## KARAR-BEKLIYOR (4 başlık)

- **S-288** · satır 4197: S-288 — [G-DIL-9] Yerleşik işlevle aynı adı taşıyan kullanıcı işlevi (`FUNCTION Left`) AST'de yerleşiğe çarpar ("LEFT expects 2 … (AST)
- **S-491** · satır 6139: S-491 — [G-DIS-12] DLL'den dönen `PTR` değeri yorumlayıcılarda 31 bitlik **etiketli bir tutamaçtır**, x64'te gerçek adrestir (ABI10 … (AST, MIR ↔ x64)
- **S-501** · satır 6228: S-501 — [G-HATA-12] Türkçe tanı metinleri Türkçe harfsiz, ASCII'ye indirgenmiş yazılır: ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u (tüm motorlar (Türkçe tanı iletileri))
- **S-620** · satır 7393: S-620 — [G-ARAC-8] Dondurulmuş sürüm paketindeki `tools/uxotcc_final_release/src/uxotcc.uxb` (UXOTCC'nin uXBasic Stage-0 bootstrap … (tools/uxotcc_final_release/src/uxotcc.uxb (altı yol))

## KISMEN (7 başlık)

- **S-150** · satır 2786: S-150 — WASM F32/F64: geçmiş ret kapısı ve 19 Ekim gerçek tipli yürütme kabulü; geniş tip kapsamı açık
- **S-344** · satır 4745: S-344 — [G-WASM-7] WASM ondalık tip modeli: temel F32/F64 kabul edildi; F80/F128 açık
- **S-345** · satır 4763: S-345 — [G-WASM-8] WASM STRING linear-memory descriptor imalatı kabul edildi; tam metin/ownership yüzeyi açık
- **S-370** · satır 5005: S-370 — [G-ONISLEM-11] `%%NEXTMETA` ve `%%UNTILMETA` tanınır ama döngü kapatmaz; `%%FOREACH` için `"a,b"` biçiminde tırnaklı tek liste de … (önişlemci)
- **S-437** · satır 5626: S-437 — [G-HATA-5] Ondalık alan hataları: `f / 0` (F64), `SQR(-1)` ve `LOG(0)` AST ve MIR'de çalışma anı hatasıyla durur ("sıfıra … (AST, MIR ↔ x64, JS)
- **S-451** · satır 5787: S-451 — [G-CLI-15] Kökteki `build_64.ps1`, alttaki betiğe her zaman `-SkipX86` geçirir; bu yüzden `$env:UXB_BUILD_X86 = '1'; …` (build_64.ps1, UXB_BUILD_X86)
- **S-538** · satır 6624: S-538 — [G-HATA-14] Eski AST-x64 desteklemediği yerleşik ve özellikleri anlaşılır bir "desteklenmiyor" iletisiyle değil, **assembler ya … (eski AST-x64)

## KISMEN-DUZELTILDI (1 başlık)

- **S-193** · satır 3179: S-193 — Hata merkezi çift dil ve süreç hata yolları birleşik değil

## KISMEN-YAPILDI (8 başlık)

- **S-074** · satır 2097: S-074 GÜNCELLEME (2026-09-19) — MIR kısmi çıktı düzeltildi
- **S-085** · satır 2197: S-085 — JS ve WASM hedeflerinde 64-bit tamsayı modeli yok (JS: Number/53 bit; WASM: yalnız i32)
- **S-089** · satır 2218: S-089 — AST tamsayı çekirdeğinde 32-bit kırpan tüketiciler için denetim gerekiyor
- **S-117** · satır 2289: S-117 — Her `uxb` çağrısı `build\<zaman>\` klasörü açıyor: 12 033 klasör / 588 bin dosya / 19,1 GB; her yerel derleme ≥53 MB DLL kopyalıyor; disk dolma riski
- **S-122** · satır 2307: S-122 — WASM/WAT: BYREF parametre DEĞERLE geçiyordu (çağırana yazmıyordu) — sessiz yanlış
- **S-162** · satır 2927: S-162 — NAMESPACE değişkenleri: atama semantikte reddediliyor, rutin içinden okuma AST'de ve native'de çalışmıyor
- **S-404** · satır 5315: S-404 — [G-HEDEF-14] Tasarım (23.09 kararları, Halka C-D): kütüphane tipi paket standardı … (üç motor + JS + WASM)
- **S-410** · satır 5398: S-410 — [G-HEDEF-20] Tasarım (2026-10-06 karar önerileri H01-H03, S-193): tek yapılandırılmış tanı kaydı (sabit kod, önem, katman, aşama, … (CLI, tüm motorlar)

## KISMEN-YAPILDI-DOGRULANDI (22 başlık)

- **S-052** · satır 1843: S-052 — uxraylib/uxsdl3 kütüphaneleri "dinlenme noktası"nda kaldı, hiç geri dönülmedi
- **S-056** · satır 1891: S-056 — `MemoryRef` birleşik soyutlaması (Codex önerisi, kabul edildi)
- **S-075** · satır 2083: S-075 — `uxgsl` smoke testleri "stale or invalid pointer handle token" ile düşüyor; ADIM25 kapısı yalnız-POKED programda düşüyor
- **S-111** · satır 2121: S-111 — Ön uç ölçeği: 1000 deyimlik program `sem` aşamasında 13,7 sn (deyim başına ~12 ms)
- **S-076** · satır 2133: S-076 — `SADD`/`STRPTR`/`WSTRPTR`/`LPTR`/`CODEPTR` gerçek adres vermiyor; `SETNEWOFFSET` motorlar arası farklı
- **S-078** · satır 2157: S-078 — 2^53 üstü tam sayı literalleri AST/MIR'de `Double` üzerinden ayrıştırılıyor; MIR-x64 `&h…` onaltılık literal 32-bit üstünü tanımıyor
- **S-079** · satır 2163: S-079 — `SIZEOF` native x64'te bağlı değil, MIR'de F80'i bilmiyor; F80 boyutu katmanlar arasında 10/8/16
- **S-096** · satır 2242: S-096 — `arr AS I32[]` dizi parametresi gövde içinde gerçek dizi gibi kullanılamıyor; WAT canonical array op'larını eksik bağlıyor
- **S-101** · satır 2267: S-101 — `LBOUND/UBOUND` dilde tanımlı değil: dizi parametresi kendi sınırlarını öğrenemiyor
- **S-102** · satır 2270: S-102 — Repodaki WASM çalıştırıcı (`dist/wasm`) eski: WASM çıktısını gerçekten çalıştıran güvenilir koşucu yok
- **S-103** · satır 2273: S-103 — TYPE elemanlı dizi parametresi (`arr AS Pt[]`): AST sessizce `0`, native derleme kapısı hatası; callee'de `REDIM` anlamı belirsiz
- **S-123** · satır 2310: S-123 — WASM/WAT: GOSUB/RETURN geçersiz WAT üretiyordu (`undefined local variable "$ETIKET"`)
- **S-145** · satır 2409: S-145 — FFI'de BOŞ METİN argümanı motorlar arasında farklı: AST/canonical-MIR yorumlayıcıları NULL işaretçi geçiriyor, native x64 ve legacy gerçek boş C metni (`uxsdl3.PrefPath("", "x")`: yorumlayıcılar `""`, native/legacy `C:\Users\...\Roaming\x\` yolunu OLUŞTURUYOR)
- **S-112** · satır 2431: S-112 — Birinci sınıf kütüphane tipi manifest/registry ve operator sözleşmesi yok
- **S-134** · satır 2509: S-134 — Birinci sınıf kütüphane tiplerinde lifecycle / ownership / copy modeli eksik
- **S-149** · satır 2767: S-149 — TASK sonucunun statik tipi yok: `n = t.JOIN()` açık cast istiyor
- **S-166** · satır 2942: S-166 — FUNCTION/THREAD'in bildirilen dönüş tipi RETURN'de denetlenmiyor ve uygulanmıyor (native'de çöp değer)
- **S-442** · satır 5669: S-442 — [G-VERI-11] **`UNION` alanları yalnız AST'de aynı belleği paylaşır:** `u.i = 258` sonra `u.b` (U8) AST `2` verir; MIR `0`, JS … (MIR, JS (x64: AÇIK))
- **S-459** · satır 5853: S-459 — [G-DIL-14] Ondalık sayı ile metin karışık işlemi motorlara göre farklı sonuç verir: `2.5 + "a"` (`F32`/`F64` değişken ya da … (AST, MIR, x64, JS)
- **S-460** · satır 5863: S-460 — [G-DIL-13] Sayı ile metni karıştıran işlemler x64'te erişim ihlaliyle (`0xC0000005`, çıkış 3221225477) çöker, hiçbir şey yazmaz; … (x64)
- **S-480** · satır 6031: S-480 — [GERİLEME] 2026-10-13 onarımı üç AST çalışma zamanı dosyasını HEAD'den eski sürüme döndürmüş: AST'de sınır dışı dizi yazması başka hücreyi eziyor ve çok boyutlu dizi çalışmıyor
- **S-500** · satır 6217: S-500 — [G-HATA-13] Aynı kod ailesi (`UXB_LIBTYPE_PROVIDER_*`) iki yoldan iki ayrı kayıt biçimiyle yazılır (CLI, tüm motorlar (tanı kayıt biçimi))

## KISMI (1 başlık)

- **S-146** · satır 2745: S-146 — SPAWN sınırında paylaşılan veri modeli: `SHARED/ATOMIC/MUTEX/LOCK` + MemoryRef

## KISMI-DOGRULANDI (1 başlık)

- **S-360** · satır 4911: S-360 — [G-NESNE-6] `ABSTRACT`, `FINAL`, `SEALED` ve `MIXIN` ayrıştırıcıda tanınmaz (üç motor)

## TASARIM (4 başlık)

- **S-590** · satır 7115: S-590 — [G-HEDEF-35] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): yapısal arayüz, yani … (altı yol)
- **S-591** · satır 7124: S-591 — [G-HEDEF-36] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): `ACTOR CLASS` (nesne durumu … (altı yol)
- **S-592** · satır 7134: S-592 — [G-HEDEF-37] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): `CLASS DATA_PARALLEL` … (altı yol)
- **S-593** · satır 7143: S-593 — [G-HEDEF-38] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): sahiplik açıklamaları `OWNED` … (altı yol)

## Durumu belirtilmeyenler (27 başlık)

Bu kayıtlar açık diye etiketlenmedi; S kimliklerinin nihai durumu tek tek kontrol edilmeli.

- S-112 · satır 2417: S-112 — Birinci sınıf kütüphane tipi manifest/registry ve operator sözleşmesi yok
- S-030 · satır 2594: S-030 — `THREAD`/`PARALEL` gerçek eşzamanlılık: sözleşme + MIR tasarımı (Faz 1: kontrat, senkron referans uygulama)
- S-171 · satır 2988: S-171 — AST: döngü gövdesindeki `DIM x AS I32 = i` ikinci turda "DIM: duplicate variable X" (MIR/native doğru)
- S-172 · satır 2991: S-172 — `SELECT CASE` aralığı (`CASE 4 TO 6`) hiçbir motorda eşleşmiyor
- S-173 · satır 2994: S-173 — AST: `SELECT CASE` metinde eşleşmeyen değer ilk CASE'e giriyor
- S-174 · satır 2997: S-174 — `CONTINUE` / `CONTINUE FOR` yok
- S-175 · satır 3000: S-175 — F64 yazdırmada son basamak motorlara göre farklı
- S-176 · satır 3003: S-176 — Dar tamsayı tipleri (I8/U8/I16/U16) sabitle doğrudan başlatılamıyor (gerileme); `I32(2.7)` motorlarda farklı
- S-177 · satır 3006: S-177 — `$` ekli yerleşik adlar (`LEFT$`, `STR$`, `CHR$` …) lexer hatası veriyor
- S-178 · satır 3009: S-178 — `&B101` ve `&O17` sayı sabitleri tanınmıyor (yalnız `&H` çalışıyor)
- S-181 · satır 3027: S-181 — `EOF`: native `-1` yerine `1` döndürüyor (NOT EOF döngüsü sonsuz); MIR'de EOF ve LOF yok
- S-182 · satır 3030: S-182 — `MID(s, 2, 2) = "XY"` deyimi sessizce hiçbir şey yapmıyor (üç motor)
- S-183 · satır 3033: S-183 — Native: `INSTR(baslangic, s, aranan)` üç argümanlı biçim boş çıktı veriyor
- S-184 · satır 3036: S-184 — `STRING(n, karakter)` MIR ve native'de yok
- S-185 · satır 3039: S-185 — `IFF(kosul, a, b)` hiçbir motorda çalışmıyor
- S-186 · satır 3043: S-186 — `STATIC` yerel değişken ve `PROPERTY` ataması tipsiz (TYPE_OBJECT) kalıyor
- S-187 · satır 3046: S-187 — `DECLARE FUNCTION` ileri bildirimi + aynı fonksiyonun tanımı → "duplicate overload signature"
- S-188 · satır 3049: S-188 — `DEFINT A-Z` harf aralığı çalışmıyor ("unknown symbol: z")
- S-189 · satır 3052: S-189 — ENUM tip olarak kullanılamıyor (`DIM r AS Renk`)
- S-190 · satır 3055: S-190 — AST: `OCT` ve `BIN` de yok (S-087'nin AST `HEX` eksiğine ek)
- S-134 · satır 3072: S-134/B6 Codex Addendum — 2026-09-27
- S-134 · satır 3095: S-134/B3-B4 Codex Addendum - 2026-09-29
- S-200 · satır 3302: S-200 — STRING bileşik atama ve legacy geçici metinler
- S-199 · satır 3309: S-199 — Sayısal koşul yolu tipli dönüşümü atlıyor
- S-201 · satır 3344: S-201 — SDL RETURN sözleşmesi ve çalışma dizininden bağımsız DLL dağıtımı
- S-202 · satır 3370: S-202 — TASK dönüşünün kanonik MIR metadata adı
- S-321 · satır 4499: S-321 — [G-ONISLEM-15] Komutlar iki kümeye ayrılmıştır: A (varsayılan) ve B (web/paket) (önişlemci)

## `### S-...` tarihsel/alt başlık ek taraması (42 başlık)

Bu başlıklar ana `##` envanterine dahil edilmedi; aralarında bağımsız S sorunları kadar tarihli kapsam güncellemeleri de bulunur. Özellikle S-030 ana canlı takipte AÇIK, S-049 alt başlıkta ACIK-YAPILIYOR. Son durum yetkili günlük ve kanıtla kontrol edilmelidir.

- **S-020** · `BELIRTILMEMIS` · satır 583: S-020 — AST/MIR `BOTH` karşılaştırması yanlış negatif üretiyor
- **S-021** · `YAPILDI-DOGRULANDI` · satır 624: S-021 — MIR memory width operandı yanlış biçimde lower ediliyor
- **S-022** · `BELIRTILMEMIS` · satır 638: S-022 — JS yerleşik çağrı köprüsü kullanılmıyor
- **S-023** · `YAPILDI-DOGRULANDI` · satır 687: S-023 — WAT memory yardımcıları sentaks olarak geçersiz
- **S-024** · `YAPILDI-DOGRULANDI` · satır 706: S-024 — `mir` verb'i semantic gate'i atlayabiliyor
- **S-025** · `BELIRTILMEMIS` · satır 727: S-025 — `x64-mode BOTH` textual assembly karşılaştırması anlamsız
- **S-026** · `BELIRTILMEMIS` · satır 790: S-026 — WAT hedef adı/CLI normalizasyonu tutarsız
- **S-027** · `YAPILDI-DOGRULANDI` · satır 818: S-027 — web MIR “passed” alanı gerçek yürütme değil
- **S-028** · `YAPILDI-DOGRULANDI` · satır 838: S-028 — preprocessor `--out-root` sözleşmesini ihlal ediyor
- **S-029** · `YAPILDI-DOGRULANDI` · satır 872: S-029 — native ABI'de PARALLEL kalıntısı canlı
- **S-030** · `KISMEN-YAPILDI-DOGRULANDI` · satır 882: S-030 — typed görevler gerçek asenkron/oneTBB yolu değil
- **S-031** · `BELIRTILMEMIS` · satır 893: S-031 — PATCH-5'in kanonik iterator ABI'si canlı kaynakta yok
- **S-032** · `YAPILDI-DOGRULANDI` · satır 914: S-032 — Function-local array bağlama/atama yolu kırık
- **S-033** · `YAPILDI-DOGRULANDI` · satır 961: S-033 — `MIR_MEMORY_REF` opcode imzası ile lowering çelişiyor
- **S-034** · `KISMEN-YAPILDI` · satır 1016: S-034 — Step-4 özel MIR verifier kümesi derleniyor ama çağrılmıyor
- **S-035** · `YAPILDI-DOGRULANDI` · satır 1050: S-035 — `REDIM PRESERVE` canonical MIR ve MIR-x64'te çalışmıyor
- **S-036** · `KISMEN-YAPILDI-DOGRULANDI` · satır 1119: S-036 — `SIZEOF(array)` ve array `MEMCOPYD` rotalar arasında eşdeğer değil
- **S-049** · `ACIK-YAPILIYOR` · satır 1166: S-049 — S-036 mimari devamı: native x64 width hatası + struct-array senkron + yeni VIRTUAL deyimi
- **S-050** · `YAPILDI-DOGRULANDI` · satır 1193: S-050 — Canonical-MIR: dizi-of-TYPE (struct) alan erişimi değişken indeksle çalışmıyordu
- **S-037** · `KISMEN-YAPILDI-DOGRULANDI` · satır 1204: S-037 — OOP yüzeyi yalın alan erişimi dışında rota-eşdeğer değil
- **S-105** · `BELIRTILMEMIS` · satır 1228: S-105 — OOP: legacy AST-x64'te arayüz dağıtımı yok; üye erişim VARSAYILANI belgede tanımsız
- **S-108** · `YAPILDI-DOGRULANDI` · satır 1231: S-108 — Sınıf tipli `DIM a AS Animal` (atamasız): AST ve legacy varsayılan nesneyi AYIRIYOR, canonical-MIR ve native null bırakıyor
- **S-106** · `YAPILDI-DOGRULANDI` · satır 1234: S-106 — Değişken adı, sınıf adıyla (büyük/küçük harf duyarsız) çakışınca yöntem çağrısı "sınıf adı üzerinden çağrı" sanılıyor
- **S-038** · `KISMEN-YAPILDI-DOGRULANDI` · satır 1237: S-038 — P3/P4 koleksiyon `EACH` yalnız AST yorumlayıcıda çalışıyor
- **S-107** · `KISMEN-YAPILDI-DOGRULANDI` · satır 1242: S-107 — `FOR EACH` üzerinde string ve çok kaynaklı biçimler: motorlar sessizce farklı/yanlış
- **S-039** · `BELIRTILMEMIS` · satır 1318: S-039 — Tarihsel “kapanış” belgeleri güncel kabul raporu olarak yanlış
- **S-040** · `BELIRTILMEMIS` · satır 1332: S-040 — Tam-coverage aracı `--src` kapsamını korumuyor
- **S-041** · `BELIRTILMEMIS` · satır 1345: S-041 — FFI denetleyicileri aynı sözleşmeyi denetlemiyor; eski mixed fallback derlenmeye devam ediyor
- **S-042** · `BELIRTILMEMIS` · satır 1372: S-042 — JS runtime'ın “kaynak” ve emitter'a gömülü kopyası ayrışmış
- **S-043** · `BELIRTILMEMIS` · satır 1442: S-043 — Ortak sorun defterinin açık kalan işi ile güncel kabul kanıtı ayrılmalı
- **S-044** · `YAPILDI-DOGRULANDI` · satır 1461: S-044 — AST-direct x64 `FOR EACH`/`DO EACH` gerçek dizi üzerinde sessiz yanlış sonuç veriyor
- **S-045** · `YAPILDI-DOGRULANDI` · satır 1508: S-045 — AST-direct x64 indeksli dizi erişimi 0 dışı alt sınırı yok sayıyor: OOB yazma/okuma
- **S-142** · `BELIRTILMEMIS` · satır 2406: S-142b — ondalık sayı metni: her motor tipin izin verdiği hane kadar, ilave sıfır yok · `YAPILDI-DOGRULANDI` (2026-09-24, Claude 1; **karar Mete**)
- **S-134** · `BELIRTILMEMIS` · satır 3107: S-134/B3-B6 Guncelleme — 2026-09-29
- **S-134** · `BELIRTILMEMIS` · satır 3123: S-134/B4 ABI tipi guncellemesi — 2026-09-29
- **S-404** · `BELIRTILMEMIS` · satır 3133: S-404 — 2026-10-11 Codex metadata halkasi
- **S-174** · `BELIRTILMEMIS` · satır 3317: S-174 / S-176 / S-189 / S-182 / S-186 / S-193 kapsam güncellemesi
- **S-199** · `BELIRTILMEMIS` · satır 3327: S-199 kapanış ve S-186 kapsam kanıtı — 2026-10-07 Codex
- **S-198** · `BELIRTILMEMIS` · satır 3353: S-198 ve S-200 numara ayrımı
- **S-198** · `BELIRTILMEMIS` · satır 3361: S-198 / S-201 kapanış kapsamı — 2026-10-07 Codex
- **S-202** · `BELIRTILMEMIS` · satır 3379: S-202 son doğrulama
- **S-410** · `BELIRTILMEMIS` · satır 7491: S-410 Codex ara uygulama - 2026-10-11
