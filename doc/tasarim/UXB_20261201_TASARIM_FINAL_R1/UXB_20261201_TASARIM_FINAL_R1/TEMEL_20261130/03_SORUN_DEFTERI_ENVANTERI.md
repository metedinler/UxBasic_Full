# S kayıtları — kaynak defteri envanteri

Kaynak: `ai_koordinasyon/SORUN_TAKIP.md`. Ayrıştırma: `## S-<numara>` ana başlıkları; **724 başlık, 715 farklı S numarası**. Tekrarlanan numaralarda son açıkça biçimlendirilmiş Durum alanı gösterilir, her başlık satırı korunur. Alt düzey başlıklar/ekler bu sayıya dahil edilmez. Bu istatistik eski defter metnidir; gerçek güncel açık sorun sayısı veya yeni test sonucu değildir.

| Arşivdeki durum | Sayı |
|---|---:|
| YAPILDI-DOGRULANDI | 356 |
| ACIK | 234 |
| BELİRSİZ | 29 |
| KISMEN-YAPILDI-DOGRULANDI | 25 |
| YAPILDI | 18 |
| ACIK-TASARIM-KARARI-KAYITLI | 11 |
| KISMEN | 7 |
| KISMEN-YAPILDI | 6 |
| KARAR-BEKLIYOR | 5 |
| ACIK-DENETIM-KANITI | 4 |
| TASARIM | 4 |
| KARAR-VERILDI-POLITIKA-BELGELENDI | 3 |
| DEVAM | 2 |
| SORUN-DEGIL | 1 |
| KARAR-VERILDI | 1 |
| DUZELTILDI-YANLIS-BULGU | 1 |
| ACIK-URUN-TASARIMI | 1 |
| KISMI | 1 |
| ERTELENDI | 1 |
| ACIK-DENETIM-ILERLEDI | 1 |
| KISMEN-DUZELTILDI | 1 |
| ACIK-OLAY-METNI-EKSIK | 1 |
| KISMI-DOGRULANDI | 1 |
| KOPYA | 1 |

## Açıkça KARAR-BEKLIYOR yazan kayıtlar

| S | Defter satırı | Seçilen hüküm |
|---|---:|---|
| S-491 | 6393 | D30-17 |
| S-501 | 6482 | D30-30 |
| S-620 | 7653 | D30-30 |
| S-705 | 8747 | D30-29 |
| S-740 | 9040 | D30-07 |

## Bütün kayıtlar

| S | Başlık satırları | Defterdeki son biçimli durum | Başlık |
|---|---|---|---|
| S-001 | 104 | YAPILDI-DOGRULANDI | Tipli parametre bildirilen tipe daraltılmıyor |
| S-002 | 145 | YAPILDI-DOGRULANDI | Test koşucusu yanlış sonucu PASS sayıyordu |
| S-003 | 160 | YAPILDI-DOGRULANDI | `INPUT` / `OUTPUT` adlandırma çakışması |
| S-004 | 188 | KARAR-VERILDI-POLITIKA-BELGELENDI | Motor sayısı ve mimarisi |
| S-005 | 232 | YAPILDI-DOGRULANDI | `LONG` kaç bit çelişkisi |
| S-006 | 248 | YAPILDI-DOGRULANDI | `FUNCTION` içinde `PRINT parametreAdi` hata veriyor |
| S-007 | 269 | YAPILDI-DOGRULANDI | `CLNG` ve `FIX` iki motorda farklı sonuç veriyor |
| S-008 | 301 | SORUN-DEGIL | Kısa tip adlarının parantezli kullanımı |
| S-009 | 310 | KARAR-VERILDI | Görev dağılımı belirsizliği |
| S-010 | 326 | YAPILDI-DOGRULANDI | `AS LONG` ve diğer uzun tip adları bildirimde reddediliyor |
| S-011 | 358 | YAPILDI-DOGRULANDI | AST yorumlayıcı `I32()` dönüşümünde 32-bit daraltma yapmıyordu |
| S-012 | 387 | YAPILDI-DOGRULANDI | `TASKIN`/`TASKOUT` ortak adı derleyiciye dahil edilmemiş |
| S-013 | 412 | YAPILDI-DOGRULANDI | AST `PRINT` normal kullanıcı `FUNCTION`ını iki kez çağırıyordu |
| S-014 | 448 | YAPILDI-DOGRULANDI | `PRINT` çoklu-listesinde string literal, noktalı modül çağrısıyla kayboluyor |
| S-015 | 483 | YAPILDI-DOGRULANDI | AST-x64 ana yordamı son `VOID` DLL çağrısının kayıt değerini çıkış kodu yapıyordu |
| S-016 | 501 | YAPILDI-DOGRULANDI | Canonical-MIR yorumlayıcı `I32` daraltmasında 64-bit kaynağı `-1/1`e düşürüyor |
| S-017 | 540 | YAPILDI-DOGRULANDI | Eski AST-direct x64'te görev bağlam değişkenleri bağlı değil |
| S-018 | 583 | YAPILDI-DOGRULANDI | `SBYTE` yalnız bir dönüşüm tablosunda görünen yetim tür adı |
| S-019 | 610 | YAPILDI-DOGRULANDI | Yerleşik LIST/DICT/SET komutlarının native x64 destek sözleşmesi |
| S-030 | 2785 | BELİRSİZ | `THREAD`/`PARALEL` gerçek eşzamanlılık: sözleşme + MIR tasarımı (Faz 1: kontrat, senkron referans uygulama) |
| S-046 | 1697 | YAPILDI-DOGRULANDI | Canonical-MIR yorumlayıcı `DICTHAS`/`SETHAS` TRUE için `1` veriyor, AST `-1` veriyor |
| S-047 | 1745 | YAPILDI-DOGRULANDI | Native F64 DICT/SET anahtarlarında hassasiyet kaybı ve sessiz veri ezilmesi |
| S-051 | 1856 | YAPILDI-DOGRULANDI | JS backend'de BYREF parametreler sessiz yanlış sonuç veriyor |
| S-052 | 1922 | KISMEN-YAPILDI-DOGRULANDI | uxraylib/uxsdl3 kütüphaneleri "dinlenme noktası"nda kaldı, hiç geri dönülmedi |
| S-053 | 1929 | YAPILDI-DOGRULANDI | uxterminal kütüphanesi manifestteki "terminal-ui" tier'i için aşırı dar yüzeyli |
| S-054 | 1940 | YAPILDI-DOGRULANDI | İki arka-plan görevinin sonucu hiç bu konuşmaya geri bildirilmedi |
| S-055 | 1957 | YAPILDI-DOGRULANDI | Kilitli bellek tasarımının Q ailesi (PEEKQ/POKEQ/MEMCOPYQ/MEMFILLQ) hiç yazılmadı |
| S-056 | 1970 | KISMEN-YAPILDI-DOGRULANDI | `MemoryRef` birleşik soyutlaması (Codex önerisi, kabul edildi) |
| S-057 | 1771 | YAPILDI-DOGRULANDI | Native x64 VIRTUAL bellek sınır-dışı erişimde sessizce `0` dönüyor |
| S-058 | 1786 | DUZELTILDI-YANLIS-BULGU | AST'nin NATIVE bellek adres/uzunluk tipleri 32-bit, canonical-MIR 64-bit — tutarsız |
| S-059 | 1795 | YAPILDI-DOGRULANDI | NATIVE `POKES`/`PEEKS` üç backend'de farklı kabul ediliyor |
| S-060 | 1809 | YAPILDI-DOGRULANDI | MIR verifier width=8 kabul ediyor, x64 emitter'lar yalnız 1/2/4 destekliyor |
| S-061 | 1825 | YAPILDI-DOGRULANDI | Negatif DWORD PEEK sonucu üç motorda farklı görüntüleniyor (unsigned vs signed) |
| S-062 | 1836 | YAPILDI-DOGRULANDI | Legacy AST-direct x64 backend'in mod-farkında olmayan PEEK/POKE'si VIRTUAL sınırını hiç kontrol etmiyor (potansiyel keyfi adres erişimi) |
| S-063 | 1814 | YAPILDI-DOGRULANDI | Native x64'te VIRTUAL'ı ikinci kez çağırmak gerçek çökme veriyordu (stack hizalama hatası) |
| S-064 | 1980 | YAPILDI-DOGRULANDI | Native x64: F64/STRING tipli dizi elemanları PRINT/LOAD_INDEXED ile okunduğunda çöp değer veriyor |
| S-065 | 1851 | YAPILDI-DOGRULANDI | Legacy AST-direct x64: STRING dizi elemanı PRINT'te ham adres/handle basıyordu |
| S-066 | 2056 | YAPILDI-DOGRULANDI | Native x64'te (varsayılan MIR-x64) AUTO bellek modu ile açık VIRTUAL modu GERÇEKTE farklı adreslere çözümleniyor |
| S-067 | 2069, 2089 | YAPILDI-DOGRULANDI | Native x64'te açık `SUB MAIN()` varken üst-seviye (SUB dışı) kod, MAIN'in kendi RET'inden SONRA (ölü kod olarak) ekleniyor |
| S-068 | 2095 | YAPILDI-DOGRULANDI | Dizi-tipli parametreler (`arr AS TYPE[]`) AST'de fonksiyon/sub gövdesi içinde HİÇ İNDEKSLENEMİYOR |
| S-069 | 2110 | YAPILDI-DOGRULANDI | AUTO/VIRTUAL/NATIVE/EXTERNAL bellek modeli: AUTO "kökene bakan çözümleyici" olarak tasarlanmıştı, şu an ham-sayı = VIRTUAL ofseti olarak uygulanıyor; S-066'nın çerçevesi düzeltildi |
| S-070 | 2127 | YAPILDI-DOGRULANDI | WASM/WAT: `VIRTUAL` deyimi geçersiz WAT üretiyor; VIRTUAL sınır kontrolü yok; Q (8 bayt) sessizce trap'e düşüyor |
| S-071 | 2136, 2171 | YAPILDI-DOGRULANDI | EK (2026-09-19) — skaler `VARPTR` "tipli depolama" (dış incelemenin P0 iddiası DOĞRULANDI, düzeltildi) |
| S-072 | 2147 | ACIK-DENETIM-KANITI | Kapı (gate) altyapısı ve tek tek kapı bulguları (denetim programının ilk çalıştırması) |
| S-073 | 2154 | YAPILDI-DOGRULANDI | canonical-MIR yorumlayıcısı VIRTUAL deyimi olmadan PEEK/POKE yapamıyordu (AST yapabiliyordu) |
| S-074 | 2159, 2178, 2181 | YAPILDI-DOGRULANDI | KAPANIŞ (2026-09-20) — canonical-MIR çıktısı artık canlı akıyor; DLL çıktısıyla sıralama farkı kapandı |
| S-075 | 2164 | KISMEN-YAPILDI-DOGRULANDI | `uxgsl` smoke testleri "stale or invalid pointer handle token" ile düşüyor; ADIM25 kapısı yalnız-POKED programda düşüyor |
| S-076 | 2219 | KISMEN-YAPILDI-DOGRULANDI | `SADD`/`STRPTR`/`WSTRPTR`/`LPTR`/`CODEPTR` gerçek adres vermiyor; `SETNEWOFFSET` motorlar arası farklı |
| S-077 | 2228 | YAPILDI-DOGRULANDI | `U64` işaretsiz anlambilimi dört motorda da yok: yazdırma, karşılaştırma, aritmetik işaretli |
| S-078 | 2245 | KISMEN-YAPILDI-DOGRULANDI | 2^53 üstü tam sayı literalleri AST/MIR'de `Double` üzerinden ayrıştırılıyor; MIR-x64 `&h…` onaltılık literal 32-bit üstünü tanımıyor |
| S-079 | 2275 | KISMEN-YAPILDI-DOGRULANDI | `SIZEOF` native x64'te bağlı değil, MIR'de F80'i bilmiyor; F80 boyutu katmanlar arasında 10/8/16 |
| S-080 | 2282 | YAPILDI-DOGRULANDI | STRUCT-array alanına bileşik atama (`pts(i).X += v`) canonical-MIR ve native x64'te SESSİZCE YANLIŞ sonuç veriyor |
| S-081 | 2287 | YAPILDI-DOGRULANDI | `VARPTR(a(i))` (dizi elemanının adresi) desteklenmiyor |
| S-082 | 2298 | YAPILDI-DOGRULANDI | canonical-MIR yorumlayıcısı `MIR_ARRAY_SIZEOF`'u yürütmüyor |
| S-083 | 2301 | YAPILDI-DOGRULANDI | Tek satırlık `IF koşul THEN a ELSE b` HER İKİ dalı da çalıştırıyor (tüm motorlar) |
| S-084 | 2305 | YAPILDI-DOGRULANDI | Değişken adı bir tür adıyla çakışınca (`DIM i64 AS I64`) MIR ve native x64 değeri değil TÜR ADINI yazdırıyor |
| S-085 | 2309 | KISMEN-YAPILDI | JS ve WASM hedeflerinde 64-bit tamsayı modeli yok (JS: Number/53 bit; WASM: yalnız i32) |
| S-086 | 2316 | ACIK | Legacy AST-x64: tamsayı `/` tamsayı bölme yapıyor; `CDBL/CSNG` yok; U64→F64 dönüşümü işaretli |
| S-087 | 2321 | YAPILDI-DOGRULANDI | native x64 `STR(u)` U64 ≥ 2^63'ü işaretli yazıyor; AST'de `HEX` yok |
| S-088 | 2331 | YAPILDI-DOGRULANDI | Tasarım kararı bekliyor: 64 bit altı işaretsiz geçici sonuçlar (`U32 - U32`) yalnızca ATAMADA sarılıyor |
| S-089 | 2334 | KISMEN-YAPILDI | AST tamsayı çekirdeğinde 32-bit kırpan tüketiciler için denetim gerekiyor |
| S-090 | 2337 | ACIK-DENETIM-KANITI | AST yorumlayıcısı çok yavaş: 300 000 yinelemelik basit döngü ≈ 2 dakika |
| S-091 | 2340 | ACIK | Legacy AST-x64: F80/F128 değer YAZDIRMA `uxb_f80_to_str` bağlanamıyor (çalışma zamanı kütüphanesi bağlama planında yok) |
| S-092 | 2345 | ACIK-DENETIM-KANITI | AST yorumlayıcısı F80 dizi elemanını 8 baytlık `Double` olarak saklıyor (x87 10 baytlık yük DEĞİL) |
| S-093 | 2348 | YAPILDI-DOGRULANDI | Legacy AST-x64: `DIM a(N)` N eleman ayırıyor (N+1 olmalı); `a(N)` sıradaki değişkenle çakışıyor |
| S-094 | 2351 | ACIK | MemoryRef v1'in kapsamadıkları (S-056'nın kalan işleri) |
| S-095 | 2357 | YAPILDI-DOGRULANDI | TYPE (struct) alanları F64/F32/I64/U64/I8 için yanlış: AST 32 bit'e kırpıyor, native x64 ve legacy float alanı bozuyor, MIR U64 alanı işaretli gösteriyor |
| S-096 | 2360 | KISMEN-YAPILDI-DOGRULANDI | `arr AS I32[]` dizi parametresi gövde içinde gerçek dizi gibi kullanılamıyor; WAT canonical array op'larını eksik bağlıyor |
| S-097 | 2369 | KISMEN-YAPILDI-DOGRULANDI | Dizi sınır dışı erişimi motorlar arasında farklıydı: AST sessizce yutuyor/bayat indekse yazıyordu, MIR belirsiz iletiyle, native x64 ve legacy denetimsiz |
| S-098 | 2381 | YAPILDI-DOGRULANDI | Legacy AST-x64: rutin çerçeve boyutu gövde üretilmeden ÖNCE hesaplanıyordu; `FOR` vb. deyimlerin tembel geçici yuvaları rsp'nin ALTINDA kalıyordu |
| S-099 | 2384 | YAPILDI-DOGRULANDI | Dizi eleman okuma işaret genişletmesi yanlıştı (MIR-x64 hepsini sıfırla, legacy hepsini işaretle); float dizi elemanı aritmetiği tamsayı ADD üretiyordu |
| S-100 | 2387 | YAPILDI-DOGRULANDI | WASM/WAT: bir işlev global diziye erişemiyor (geçersiz WAT: `undefined local variable "$G"`) |
| S-101 | 2390 | KISMEN-YAPILDI-DOGRULANDI | `LBOUND/UBOUND` dilde tanımlı değil: dizi parametresi kendi sınırlarını öğrenemiyor |
| S-102 | 2398 | KISMEN-YAPILDI-DOGRULANDI | Repodaki WASM çalıştırıcı (`dist/wasm`) eski: WASM çıktısını gerçekten çalıştıran güvenilir koşucu yok |
| S-103 | 2401 | KISMEN-YAPILDI-DOGRULANDI | TYPE elemanlı dizi parametresi (`arr AS Pt[]`): AST sessizce `0`, native derleme kapısı hatası; callee'de `REDIM` anlamı belirsiz |
| S-104 | 2092 | YAPILDI-DOGRULANDI | `MAIN ... END MAIN` bloğunun anlamı motorlar arasında farklı: bloktan SONRAKİ üst düzey deyimler AST/legacy'de çalışıyor, canonical-MIR ve native x64'te atlanıyor |
| S-109 | 2184 | YAPILDI-DOGRULANDI | canonical-MIR yorumlayıcısı kullanılamayacak kadar yavaştı (boş bir FOR turu ~25 ms; 2000 PRINT = 5 dk) ve bellek/disk taşırdı |
| S-110 | 2197 | YAPILDI-DOGRULANDI | canonical-MIR yorumlayıcısı 250 000. adımda "step limit exceeded" diye kesiyor (AST/native'de böyle sınır yok) |
| S-111 | 2202 | KISMEN-YAPILDI-DOGRULANDI | Ön uç ölçeği: 1000 deyimlik program `sem` aşamasında 13,7 sn (deyim başına ~12 ms) |
| S-112 | 2550, 2564 | KISMEN-YAPILDI-DOGRULANDI | Birinci sınıf kütüphane tipi manifest/registry ve operator sözleşmesi yok |
| S-113 | 2615 | ACIK-TASARIM-KARARI-KAYITLI | Raw `PTR` ile `PTR TO T` typed pointer ayrımı dil yüzeyinde yok |
| S-114 | 2624 | ACIK-TASARIM-KARARI-KAYITLI | JS/WASM için hedef bağımsız kütüphane tipi ABI/manifest sözleşmesi yok |
| S-115 | 2633 | ACIK-URUN-TASARIMI | UBASIC matematiksel kavramları için çekirdeksiz ilk kütüphane tipi paketi yok |
| S-116 | 2214 | YAPILDI-DOGRULANDI | `uxb help` bilinmeyen fiil olarak kaynak dosyası sanılıyor (yanıltıcı hata); yardım fiili `hlp`/`--help` |
| S-117 | 2422 | KISMEN-YAPILDI | Her `uxb` çağrısı `build\<zaman>\` klasörü açıyor: 12 033 klasör / 588 bin dosya / 19,1 GB; her yerel derleme ≥53 MB DLL kopyalıyor; disk dolma riski |
| S-118 | 2414, 2768 | YAPILDI-DOGRULANDI | uXBasic Birleşik Yüzey Kayıt Defteri ve Otomatik JS/WASM Backend Matris Sistemi |
| S-119 | 2409 | YAPILDI-DOGRULANDI | Sınıf yönteminde ÇIPLAK alan adı (`n = n + 1`, `THIS.` olmadan): yalnız AST doğru; canonical-MIR, native x64 ve legacy sessizce YANLIŞ |
| S-120 | 2432 | YAPILDI-DOGRULANDI | WASM/WAT: modül düzeyindeki değişkenler (skaler ve dizi) HER FONKSİYONDA ayrı, sıfırlı bir yerel olarak açılıyordu (S-100'ü kapsar) |
| S-121 | 2437 | YAPILDI-DOGRULANDI | WASM/WAT: kullanıcı SUB/FUNCTION çağrıları HİÇ `call` üretmiyordu (SUB gövdeleri çalışmıyor, FUNCTION sonucu hep 0); PRINTLN iki karakter `\n` yazıyordu |
| S-122 | 2440 | KISMEN-YAPILDI | WASM/WAT: BYREF parametre DEĞERLE geçiyordu (çağırana yazmıyordu) — sessiz yanlış |
| S-123 | 2443 | KISMEN-YAPILDI-DOGRULANDI | WASM/WAT: GOSUB/RETURN geçersiz WAT üretiyordu (`undefined local variable "$ETIKET"`) |
| S-124 | 2449 | YAPILDI-DOGRULANDI | AST yorumlayıcı: `PRINT nesne.Metot(…)` metodu İKİ KEZ çalıştırıyordu (yan etki çoğalıyor); `NEW` de iki kez kuruluyordu |
| S-125 | 2454 | YAPILDI-DOGRULANDI | Metot çağrısı sonuç TİPİ taşımıyordu: native x64 `PRINT obj.Metin()` STRING'i sayı (işaretçi) olarak yazıyordu; legacy x64 tek argümanlı metot çağrısını dizi-alan okuması sanıp derlemiyordu |
| S-126 | 2459 | YAPILDI-DOGRULANDI | Canonical-MIR yorumlayıcı: hiç yazılmamış sınıf alanı `PRINT` ile BOŞ satır basıyordu (diğer motorlar `0`) |
| S-127 | 2462 | YAPILDI-DOGRULANDI | UTF-8 BOM'lu kaynak dosya (Notepad, PowerShell `-Encoding utf8`) "Lexer diagnostic bridge hata buldu: 3" ile reddediliyordu |
| S-128 | 2492 | YAPILDI-DOGRULANDI | Anahtar sözcük / yerleşik işlev adıyla anılan değişken ve parametreler motorlar arasında TUTARSIZ (`DIM eof AS I32 : eof = 7 : PRINT eof + 1`) |
| S-129 | 2489 | YAPILDI-DOGRULANDI | WASM/WAT: `PRINT SIZEOF(dizi)` sessizce `0` yazıyordu (AST/MIR/native/JS gerçek bayt uzunluğu) |
| S-130 | 2473 | YAPILDI-DOGRULANDI | Sınıf ALANINA bileşik atama (`obj.n += 5`) ve `++/--` (`obj.n++`, `THIS.n++`, `p.x++`): canonical-MIR ve native SESSİZCE yazmıyor; AST/legacy/native ++ ise derleme/çalışma hatası |
| S-131 | 2470 | YAPILDI-DOGRULANDI | Native x64: sınıf alanı yazma/okuma her alanı 8 BAYTLIK hücre sayıyordu; iki I32 alanlı sınıfta bir alanı yazmak KOMŞUYU ezerek sıfırlıyor/bire dolduruyordu (sessiz veri bozulması); legacy: U32 alan işaretli okunuyordu |
| S-132 | 2466 | YAPILDI-DOGRULANDI | F32 (`SINGLE`) değişkene/alana sıfırdan farklı değer atanamıyor: `x = 2.5` da `x = CSNG(2.5)` de "assignment requires explicit cast TYPE_F64 to TYPE_F32" ile reddediliyor |
| S-133 | 2476 | YAPILDI-DOGRULANDI | KRİTİK: dize karşılaştırması dört yerde ayrı ayrı bozuktu — `IF s = "x" THEN` HER ZAMAN doğru sanılıyordu (AST), `<`/`>`/`<=`/`>=` hiç dize dalı yoktu (AST+MIR, hep yanlış), legacy x64 işaret genişletme hatasıyla `<`/`>` yanlış veriyordu |
| S-134 | 2642, 3279, 3302 | KISMEN-YAPILDI-DOGRULANDI | Birinci sınıf kütüphane tiplerinde lifecycle / ownership / copy modeli eksik |
| S-135 | 2662 | ACIK-TASARIM-KARARI-KAYITLI | Genel iterator sözleşmesi, `MAGIC ITER`, `CHAIN` ve `ZIP` yok |
| S-136 | 2723 | BELİRSİZ | Meta/generator registry ve normal-source üretim akışı resmileştirilmedi |
| S-137 | 2509 | YAPILDI-DOGRULANDI | AST yorumlayıcı: ondalık (F64) değerler tamsayı değerlendirici yolunda YUVARLANIYOR/kırpılıyordu — `SQR(2.75)`=2, `SIN(2.75)`=0, `INT(2.75)`=3, `INT(x*100)`=300, `VAL("2.75")`=2, `IF x < 2.65` (x=2.6) YANLIŞ |
| S-138 | 2514 | YAPILDI-DOGRULANDI | canonical-MIR: kullanıcı FUNCTION'ının bildirilen dönüş tipi HİÇ bulunamıyordu (parser `RETURN_TYPE` çocuğu koyar, arama `TYPE_REF` arıyordu) → `Half() * 5` tamsayı `MUL` (IEEE bit desenleri çarpılıyor); native x64 çöp |
| S-139 | 2519 | YAPILDI-DOGRULANDI | semantik kapı: tipsiz `CONST K = 5` TYPE_OBJECT sayılıyordu → `flags AND K`, `K AND 3`, `flags OR K` derleme hatası ("integer or Boolean operands required for bit logic"); yalnız `+` işe yarıyordu (yalnız `CONST K AS I32 = 5` çalışıyordu) |
| S-140 | 2524 | YAPILDI-DOGRULANDI | CONST kapsamı: modül düzeyi ve NAMESPACE sabitleri MAIN'in yerel değişkeniydi — native x64'te fonksiyon içinde ÇÖP (tamsayı sabit → çöp, STRING sabit → yabani işaretçi, F64 sabit → denormal gürültü); AST'de namespace sabiti namespace fonksiyonunda "Tanımlanmamış değişken: K" ya da SESSİZ 0; legacy'de STRING/F64 sabit çöp, namespace sabitli `FOR i = 1 TO K` SONSUZ DÖNGÜ |
| S-141 | 2529 | YAPILDI-DOGRULANDI | NAMESPACE içinde AYNI namespace'in başka rutinine niteliksiz çağrı (`Both(v) = Twice(v) + 1`) yalnız AST'de çalışıyordu: canonical-MIR yorumlayıcı "no bound implementation: RT_LIBRARY_CALL", native x64 "CALL target 'TWICE' is neither a known runtime call nor a function in the MIR module", legacy "symbol `twice' not defined" |
| S-142 | 2534 | YAPILDI-DOGRULANDI | native x64: `STR(F64)` ham IEEE bit desenini yazıyor; `PRINT "lit" + STR(n)` işaretçi sayısı yazıyor; F64 argümanlı `SQR/SIN/...` ve `STR(SQR(x))` tamsayı sonuç veriyor |
| S-143 | 2554 | YAPILDI-DOGRULANDI | Değişken TİPİ kapsam karışması: legacy AST-x64 program-çapında İLK bildirime bakıyordu (`FUNCTION F(a AS I32)` + `DIM a AS I64` in MAIN → I64 32 bite kırpılıyordu; `SUB S(w AS F64)` + `DIM w AS I64` → I64 float basılıyordu); native x64 parametre/yerel, aynı adlı modül düzeyi değişkenin tipiyle yorumlanıyordu (`SUB S2(w AS F64) : PRINT w` → `4612811918334230528`) |
| S-144 | 2559 | YAPILDI-DOGRULANDI | legacy AST-x64: `CALL(DLL, ..., I32, ...)` negatif dönüşü işaret genişletilmiyordu (`-1` → 4294967295); iç içe çağrıda hizasız yığın (`"x=" + STR(7)` ÇÖKÜYOR, `PRINT "x=" + STR(7)`, üç parçalı birleştirme); `INSTR` hiç yoktu (`symbol 'instr' not defined`) |
| S-145 | 2542 | KISMEN-YAPILDI-DOGRULANDI | FFI'de BOŞ METİN argümanı motorlar arasında farklı: AST/canonical-MIR yorumlayıcıları NULL işaretçi geçiriyor, native x64 ve legacy gerçek boş C metni (`uxsdl3.PrefPath("", "x")`: yorumlayıcılar `""`, native/legacy `C:\Users\...\Roaming\x\` yolunu OLUŞTURUYOR) |
| S-146 | 2951 | KISMI | SPAWN sınırında paylaşılan veri modeli: `SHARED/ATOMIC/MUTEX/LOCK` + MemoryRef |
| S-147 | 2956 | ERTELENDI | `TASKGROUP.JOINALL()` → `LIST` sonuç sözleşmesi |
| S-148 | 2961 | YAPILDI-DOGRULANDI | `DIM x AS T = ifade` ilk değer ataması tip denetiminden geçmiyor |
| S-149 | 2973 | KISMEN-YAPILDI-DOGRULANDI | TASK sonucunun statik tipi yok: `n = t.JOIN()` açık cast istiyor |
| S-150 | 2992 | KISMEN | WASM F32/F64: geçmiş ret kapısı ve 19 Ekim gerçek tipli yürütme kabulü; geniş tip kapsamı açık |
| S-151 | 3009 | YAPILDI-DOGRULANDI | native x64 `OBJECT_NEW`: `malloc` kullanıyordu — nesne alanları SIFIRLANMIYOR; okunmamış alan çöp veriyordu (`PRINT b.N` 1570229858) |
| S-152 | 3014 | YAPILDI-DOGRULANDI | canonical-MIR yorumlayıcısı doğruluk değerini `TRUE/FALSE` yazıyordu; AST, native x64, legacy ve JS `-1/0` yazıyor (`PRINT a > b`, `DIM b AS BOOLEAN : PRINT b`) |
| S-153 | 3019 | ACIK | Birleşik yüzey matrisi (S-118 Antigravity) gerçek bir denetim değil: 35 sabit öğe, elle yazılmış "PASS" |
| S-154 | 3045 | ACIK | Eski ada-göre tip kayıt defteri: DLL_HANDLE / FILE_HANDLE / FUNCTION_PTR `"POINTER"`a iniyor |
| S-155 | 3066 | YAPILDI-DOGRULANDI | `ast` komutunun AST sözleşme denetimi gerçek AST biçimiyle uyuşmuyordu (en basit `DIM x AS I32 = 1` bile düşüyordu) |
| S-156 | 3087 | YAPILDI-DOGRULANDI | `END` bir rutin içinde çalışınca MIR ve native programı bitirmiyordu; AST iç içe ifadede sahte değer basıyordu |
| S-157 | 3104, 3110 | ACIK | L — Legacy AST-x64: aynı halka hatası + TYPE/CLASS STRING alanı hiç desteklenmiyor (adres sayısı basıyor) |
| S-158 | 3116 | YAPILDI | AST: TYPE/CLASS STRING alanı metni sayıya çeviriyordu (`k.ad = "abc"` → 0) |
| S-159 | 3119 | YAPILDI | TYPE değişkenine bütün olarak atama (`k2 = k`) hiçbir motorda kopyalamıyor, hata da vermiyor |
| S-160 | 3122 | YAPILDI | THROW rutin sınırını geçmiyor: çağırandaki TRY yakalamıyor (MIR yorumlayıcısı hata verip duruyor, native değeri basıp devam ediyor) |
| S-161 | 3128 | ACIK | Aynı ifadede global okuma ile o globali değiştiren çağrının sırası AST ile MIR/native'de farklı |
| S-162 | 3133 | KISMEN-YAPILDI | NAMESPACE değişkenleri: atama semantikte reddediliyor, rutin içinden okuma AST'de ve native'de çalışmıyor |
| S-163 | 3139 | YAPILDI | RND/RANDOMIZE üç motorda üç farklı biçimde bozuk |
| S-164 | 3144 | YAPILDI | MIR yorumlayıcısında COLOR ve INPUT uygulanmamış; AST'de INPUT borudan (stdin) gelen girdiyi okumuyor |
| S-165 | 3155 | YAPILDI | Native x64: metin dosyası hiç çalışmıyordu (OPEN kipi fopen'a ham veriliyordu; PRINT # ve INPUT # yoktu) |
| S-166 | 3148 | KISMEN-YAPILDI-DOGRULANDI | FUNCTION/THREAD'in bildirilen dönüş tipi RETURN'de denetlenmiyor ve uygulanmıyor (native'de çöp değer) |
| S-167 | 3159 | YAPILDI | BYREF yorumlayıcılarda kopyala/geri-yaz; native gerçek başvuru (motorlar farklı sonuç veriyor) |
| S-168 | 3164 | YAPILDI | Rutin yereli/parametresi aynı adlı globali gölgelemiyor (MIR yorumlayıcısı ve native x64) |
| S-169 | 3168 | ACIK-DENETIM-ILERLEDI | Native x64: uxraylib_math_smoke erişim ihlaliyle çöküyor (C0000005, hiç çıktı yok) |
| S-170 | 3188 | ACIK | `uxb mtx` (`--emit-surface-matrices`) hiçbir dosya yazmıyor ama "PASS: 5 JSON matris dosyasi uretildi" diyor |
| S-171 | 3194 | BELİRSİZ | AST: döngü gövdesindeki `DIM x AS I32 = i` ikinci turda "DIM: duplicate variable X" (MIR/native doğru) |
| S-172 | 3197 | BELİRSİZ | `SELECT CASE` aralığı (`CASE 4 TO 6`) hiçbir motorda eşleşmiyor |
| S-173 | 3200 | BELİRSİZ | AST: `SELECT CASE` metinde eşleşmeyen değer ilk CASE'e giriyor |
| S-174 | 3203 | BELİRSİZ | `CONTINUE` / `CONTINUE FOR` yok |
| S-175 | 3206 | BELİRSİZ | F64 yazdırmada son basamak motorlara göre farklı |
| S-176 | 3209 | BELİRSİZ | Dar tamsayı tipleri (I8/U8/I16/U16) sabitle doğrudan başlatılamıyor (gerileme); `I32(2.7)` motorlarda farklı |
| S-177 | 3212 | BELİRSİZ | `$` ekli yerleşik adlar (`LEFT$`, `STR$`, `CHR$` …) lexer hatası veriyor |
| S-178 | 3215 | BELİRSİZ | `&B101` ve `&O17` sayı sabitleri tanınmıyor (yalnız `&H` çalışıyor) |
| S-179 | 3218 | YAPILDI-DOGRULANDI | Native: `VAL(metin)` anlamsız sayı döndürüyor |
| S-180 | 3225 | YAPILDI-DOGRULANDI | `PRINT a, b` (virgül sütun ayırıcı) yalnız AST'de çalışıyor |
| S-181 | 3233 | BELİRSİZ | `EOF`: native `-1` yerine `1` döndürüyor (NOT EOF döngüsü sonsuz); MIR'de EOF ve LOF yok |
| S-182 | 3236 | BELİRSİZ | `MID(s, 2, 2) = "XY"` deyimi sessizce hiçbir şey yapmıyor (üç motor) |
| S-183 | 3239 | BELİRSİZ | Native: `INSTR(baslangic, s, aranan)` üç argümanlı biçim boş çıktı veriyor |
| S-184 | 3242 | BELİRSİZ | `STRING(n, karakter)` MIR ve native'de yok |
| S-185 | 3245 | BELİRSİZ | `IFF(kosul, a, b)` hiçbir motorda çalışmıyor |
| S-186 | 3249 | BELİRSİZ | `STATIC` yerel değişken ve `PROPERTY` ataması tipsiz (TYPE_OBJECT) kalıyor |
| S-187 | 3252 | BELİRSİZ | `DECLARE FUNCTION` ileri bildirimi + aynı fonksiyonun tanımı → "duplicate overload signature" |
| S-188 | 3256 | BELİRSİZ | `DEFINT A-Z` harf aralığı çalışmıyor ("unknown symbol: z") |
| S-189 | 3259 | BELİRSİZ | ENUM tip olarak kullanılamıyor (`DIM r AS Renk`) |
| S-190 | 3262 | BELİRSİZ | AST: `OCT` ve `BIN` de yok (S-087'nin AST `HEX` eksiğine ek) |
| S-191 | 3272 | ACIK | `uxraylib_math_smoke.uxb` (raymath duman testi, ~700 satır / ~300 `CALL(DLL)`) AST/MIR yorumlayıcılarında aşırı yavaş (tek başına, başka iş yokken bile AST ~150+ sn CPU); kök neden doğrulanmadı |
| S-192 | 3376 | YAPILDI-DOGRULANDI | Win64 callee saved GPR koruması eksik |
| S-193 | 3386 | KISMEN-DUZELTILDI | Hata merkezi çift dil ve süreç hata yolları birleşik değil |
| S-194 | 3399 | ACIK-OLAY-METNI-EKSIK | Kullanıcının derleme sonrası bellek uyarısı henüz ilişkilendirilemedi |
| S-195 | 3410 | YAPILDI-DOGRULANDI | AST 257 değişkende dizi sınırı abort'u merkezi tanıdan kaçıyor |
| S-196 | 3423 | ACIK | Yüzey kaydı (uxb_surface_registry.fbs) yeni komutları kapsamıyor; kapsam kapısı eksikleri yakalayamıyor |
| S-197 | 3464 | YAPILDI-DOGRULANDI | ABS'nin F64 türü MIR'da korunmuyor; açık I32 çevriminde native sonuç 0 |
| S-198 | 3487 | YAPILDI-DOGRULANDI | Kural belgesi örneklerinden çıkan üç açık: CALL(API) native x64'te BUILDFAIL; `STR(nesne)` MAGIC TOSTRING'i kullanmıyor; `a + b` MAGIC ADD dönüşünü I32 sayıyor |
| S-199 | 3516 | BELİRSİZ | Sayısal koşul yolu tipli dönüşümü atlıyor |
| S-200 | 3509 | BELİRSİZ | STRING bileşik atama ve legacy geçici metinler |
| S-201 | 3551 | BELİRSİZ | SDL RETURN sözleşmesi ve çalışma dizininden bağımsız DLL dağıtımı |
| S-202 | 3577 | BELİRSİZ | TASK dönüşünün kanonik MIR metadata adı |
| S-203 | 3595 | ACIK | x64: programda ASSERT/TRY/THROW varken, bir çağrıdan sonra gelen `DIM dizi(n)` "array not declared" ile derlenmez (AST/MIR doğru) |
| S-204 | 3621 | ACIK | Kılavuz V2 sınır kataloğu: 169 kusur ayrı kayıt olarak sıraya alındı (S-205 … S-373) |
| S-205 | 3626 | ACIK | [G-CLI-2] `--source-map-json-out`, `--doc-json-out`, `--release-json-out` hata vermeden 0 baytlık dosya yazar (map, doc, rel) |
| S-206 | 3636 | ACIK | [G-CLI-4] Yardım metni "terminale basar" der; terminale hiçbir şey yazılmaz, yalnız JSON dosyaları yazılır (--dump-ast, --dump-mir, --debug-token-dump) |
| S-207 | 3644 | ACIK | [G-CLI-5] Her değeri (uydurma bir ad bile) sessizce kabul eder ve etkisizdir; aşamayı fiil belirler (--stop-after) |
| S-208 | 3653 | ACIK | [G-CLI-6] Yardım metni anar ama bu adlar kayıtlı değildir; INFO satırları basılmaya sürer (--sessiz, --ayikla) |
| S-209 | 3661 | ACIK | [G-CLI-9] Hata vermeden hiçbir dosya yazmaz (--json-out) |
| S-210 | 3669 | YAPILDI-DOGRULANDI | [G-DIL-4] İlk değeri verilmeyen `STRING` değişken AST'de `0` ile başlar; MIR ve x64'te boş metindir (AST) |
| S-211 | 3678 | YAPILDI-DOGRULANDI | [G-DIL-5] Eksik ifade (`PRINT (1 +`, `PRINT 1 +`) hata vermez, boş satır yazar, çıkış kodu 0'dır (üç motor) |
| S-212 | 3688 | YAPILDI-DOGRULANDI | [G-DIL-6] Aynı değişkeni iki kez `DIM` etmek yalnız AST'de "duplicate variable" hatasıdır; MIR ve x64 kabul eder (MIR, x64) |
| S-213 | 3700 | ACIK | [G-DIL-8] `5 + "a"` ve `"a" + 5` hata vermez, `5a` / `a5` üretir (üç motor) |
| S-214 | 3709 | ACIK | [G-TIP-1] `DIM g AS BIGINT = 1` ile başlatılan değişken `I64` gibi davranır (25! → 7034535277573963776) (AST, MIR, x64 (BIGINT)) |
| S-215 | 3718 | ACIK | [G-TIP-2] `I32` taşması sarmaz (2147483647 + 1 → 2147483648) (JS) |
| S-216 | 3727 | ACIK | [G-TIP-3] `U32` alt taşması işaretli yazdırılır (0 - 1 → -1; beklenen 4294967295) (WASM) |
| S-217 | 3736 | YAPILDI-DOGRULANDI | [G-TIP-5] `CINT(3.5)` 3, `INT(-3.1)` -3 verir (yerel motorlar 4 ve -4): yuvarlama ve taban yerine kesme yapılır (JS) |
| S-218 | 3747 | ACIK | [G-TIP-6] Eski tip adları kabul edilir (LONG, INTEGER → I32; SHORT → I16; BYTE → I8; UBYTE → U8; UINT, ULONG → U32; LONGINT → … (üç motor) |
| S-219 | 3756 | YAPILDI-DOGRULANDI | [G-ISLEC-1] `ROL`/`ROR` dar tiplerde döndürme değil kaydırma gibi çalışır (U8 129 ROL 1 → 258); U32'de AST ve MIR farklı sonuç … (AST, MIR, x64) |
| S-220 | 3776 | YAPILDI-DOGRULANDI | [G-METIN-4] `INSTR` sonucu AST'de metin gibi davranır: `k = INSTR(1, "abc", "b")` sonra `k + 6` → `26` (MIR ve x64: `8`), `IF k = …` (AST) |
| S-221 | 3786 | ACIK | [G-KOLEKSIYON-3] `FOR EACH v IN ifade` ifade bir değişken değilse (`LISTGET(dis, 0)` ya da nesne alanı `s.urunler`) koleksiyonu … (AST, MIR, x64, JS) |
| S-222 | 3795 | ACIK | [G-KOLEKSIYON-5] `LISTADD(l, kayit)` ile `LIST` içine `TYPE` kaydı koymak hata vermez, ama `FOR EACH q IN l` ile okunan kaydın … (AST, MIR, x64, JS) |
| S-223 | 3803 | YAPILDI-DOGRULANDI | [G-YORDAM-1] Aşırı yükleme (aynı ad, farklı parametre sayısı): AST "duplicate routine" der, MIR ve JS yanlış sonuç verir, x64 … (AST, MIR, x64, JS) |
| S-224 | 3817 | YAPILDI-DOGRULANDI | [G-YORDAM-2] `RETURN`'süz biten `FUNCTION`: AST ve MIR `0`, x64 rastgele bir değer döndürür (AST, MIR, x64) |
| S-225 | 3827 | ACIK | [G-YORDAM-3] `I32` parametreye metin vermek (`P("a")`) hata değildir: AST ve MIR `0`, x64 çöp sayı kullanır (AST, MIR, x64) |
| S-226 | 3837 | ACIK | [G-YORDAM-4] `I32` parametreye `2.5` vermek: AST ve MIR sessizce keser (2), x64 `0` kullanır; oysa atamada açık dönüşüm şarttır (AST, MIR, x64) |
| S-227 | 3846 | YAPILDI-DOGRULANDI | [G-VERI-3] `FUNCTION … AS TYPE` (kayıt döndüren işlev): alanlar sıfırlanır; hiçbir motorda doğru değildir (AST, MIR, x64) |
| S-228 | 3855 | YAPILDI-DOGRULANDI | [G-VERI-4] Tüm diziyi kopyalama `b = a`: MIR kopyalar, AST ve x64 kopyalamaz (AST, x64) |
| S-229 | 3865 | KISMEN-YAPILDI-DOGRULANDI | [G-VERI-6] Kaydı bir işleve **değerle** geçirmek (`FUNCTION T(p AS N) AS I32: RETURN p.x + p.y`, çağrı `T(a)`): AST ve MIR … (AST, MIR, JS, x64) |
| S-230 | 3874 | ACIK | [G-VERI-9] Kayıt (`TYPE`) içinde sınıf tipli alan (`m AS Motor`): `k.m = NEW Motor(90)` ya da yerel değişkenle atama hata … (AST, MIR, x64, JS) |
| S-231 | 3882 | YAPILDI-DOGRULANDI | [G-NESNE-1] `STATIC` üye: AST "field root variable missing" hatası verir, MIR `0` yazar, x64 doğru (`2`) çalışır (AST, MIR) |
| S-232 | 3892 | ACIK | [G-NESNE-2] `PRIVATE` ve `PROTECTED` alanlara dışarıdan erişim denetlenmez (`k.gizli = 5` çalışır) (AST, MIR, x64) |
| S-233 | 3900 | YAPILDI-DOGRULANDI | [G-NESNE-4] Nesneyi doğrudan `PRINT n` ile yazdırmak motorlara göre `0`, `OBJECT#0` ya da çöp sayı verir (AST, MIR, x64) |
| S-234 | 3911 | ACIK | [G-NESNE-8] `VIRTUAL METHOD … AS F64` x64'te `0`/çöp döndürür; ondalıklı alana tamsayı sabiti (`d.en = 3`) yazmak da çöp üretir (x64) |
| S-235 | 3920 | ACIK | [G-NESNE-10] Sınıf tipli alan (bir sınıfın içinde başka sınıf tipli `DIM m AS Motor`): `THIS.m = NEW Motor(90)`, `a.m = NEW …` (AST, MIR, x64, JS) |
| S-236 | 3928 | YAPILDI-DOGRULANDI | [G-NESNE-11] Sınıf içindeki `TYPE` alanına **metot içinden** erişim: AST doğru (`30`, `12`); MIR okuduğunda `0`, yazdığında … (MIR, x64, JS) |
| S-237 | 3937 | ACIK | [G-NESNE-9] Bir işlevin ya da MAGIC işlecin döndürdüğü nesne AST'de ardışık çağrılar arasında paylaşılır: `x = Yap(2)` ve `y = …` (AST) |
| S-238 | 3946 | ACIK | [G-GOREV-3] `THREAD` içinde `TASKOUT = …` yazıp dışarıda `PRINT TASKOUT` okumak AST'de hata, MIR'de `taskout` metni, x64'te çöp … (AST, MIR, x64) |
| S-239 | 3955 | ACIK | [G-GOREV-4] Aynı SLOT numarasının iki kez kullanılması kabul edilir (tasarım: derleme hatası) (AST, MIR, x64) |
| S-240 | 3964 | ACIK | [G-GOREV-10] `TASK OF I32` tutamacıyla aritmetik (`a + 1`) derleme hatası vermez; tutamaç sayısını kullanır (AST, MIR, x64) |
| S-241 | 3973 | ACIK | [G-GOREV-11] Bir `EVENT`'e birden çok `SLOT` bağlandığında işleyici bir kez çalışır (tasarım: her bağlama için) (AST, MIR, x64) |
| S-242 | 3982 | YAPILDI-DOGRULANDI | [G-JS-1] `&H`, `&O`, `&B` sabitleri `undefined` yazdırır (JS) |
| S-243 | 3992 | YAPILDI-DOGRULANDI | [G-JS-2] Bir yordamdan fırlatılan `THROW`, çağıranın `TRY`'ı tarafından yakalanmaz (beklenen `yakalandi`, çıktıda yok) (JS) |
| S-244 | 4003 | YAPILDI-DOGRULANDI | [G-JS-3] `INTERFACE` üzerinden çağrılan metot `nan` döndürür (beklenen 14) (JS) |
| S-245 | 4012 | ACIK | [G-JS-4] `I64`/`U64` değerler `Number`'a düşer: 9223372036854775807 → 9.223372036854776e+18; 18446744073709551615 → … (JS) |
| S-246 | 4028 | YAPILDI-DOGRULANDI | [G-JS-5] `DICT`/`SET` sorgularında `TRUE` değeri -1 yerine `1` yazdırılır (JS) |
| S-247 | 4037 | YAPILDI-DOGRULANDI | [G-JS-6] `INSTR(başlangıç, …)` başlangıç verilince 0 döner (beklenen 4) (JS) |
| S-248 | 4047 | YAPILDI-DOGRULANDI | [G-JS-9] `GOTO` ile geriye atlama (etiket) sonsuz döngü üretir (beklenen `bas`, `son`; çıktı `bas` sonsuz tekrar) (JS) |
| S-249 | 4057 | ACIK | [G-JS-12] Sınıf alanındaki `DICT` (kurucuda `DICT_NEW()` ile üretilmiş): iki `DICTSET` sonrası `DICTLEN` `1` (beklenen `2`), … (JS) |
| S-250 | 4065 | YAPILDI-DOGRULANDI | [G-WASM-1] `NEW` ile oluşturulan nesnenin alanları `0` okunur (beklenen 33 / 66) (WASM) |
| S-251 | 4074 | YAPILDI-DOGRULANDI | [G-WASM-2] `PRINT a, b` virgül bölgesini uygulamaz, iki ayrı satır yazar (WASM) |
| S-252 | 4087 | ACIK | [G-WASM-3] `DICT` ve `SET` boş satırlar ve `0` yazar (WASM) |
| S-253 | 4095 | ACIK | [G-WASM-4] `HEX`/`OCT`/`BIN` metin işlevleri boş ya da `0` üretir (WASM) |
| S-254 | 4103 | ACIK | [G-WASM-5] `ATOMIC` işlemleri boş ya da `0` üretir (WASM) |
| S-255 | 4111 | ACIK | [G-WASM-6] `MAGIC` ile tanımlı `+` işleci `0` döndürür (beklenen 4) (WASM) |
| S-256 | 4121 | ACIK | [G-KUT-1] `uxpath` işlevlerinden `FileName`, `DirectoryName`, `Stem`, `IsInside` ayırıcılı yollarda yanlış sonuç verir … (AST, MIR, x64) |
| S-257 | 4129 | ACIK | [G-KUT-6] `uxtensor`: hatalı boyutta (`Create2D(0, 3)`, `Create1D(-5)`) ya da uyumsuz işlemde (2x3 ile 2x3 `MatMul`) tutamaç … (AST, MIR, x64) |
| S-258 | 4137 | ACIK | [G-KUT-7] `uxdatetime.ParseUtc` yalnız `YYYY-AA-GGTSS:DD:SSZ` biçimini ve üç haneli `.mmm` kesrini doğru okur (AST, MIR, x64) |
| S-259 | 4145 | ACIK | [G-KUT-8] `uxdatetime`: 1970'ten önceki tarihlerde `ParseUtc` çöp sayı döndürür (`1969-12-31T00:00:00Z` → 1844674320970955) … (AST, MIR, x64) |
| S-260 | 4153 | ACIK | [G-KUT-11] `uxhttp` dönüş değerleri tek tip değildir: `SetUrl`/`SetMethod`/`AddHeader`/`SetBody` başarıda `1` döndürür, … (AST, MIR, x64) |
| S-261 | 4161 | ACIK | [G-KUT-12] `uxjsruntime`: `JsBootstrapUxb` çağrılmadan `JsResultJson` sessizce boş metin döndürür (hata iletisi yoktur) (AST, MIR, x64) |
| S-262 | 4169 | ACIK | [G-KUT-13] `uxpython`: `PythonInt` int64'e sığmayan sayıda (örn (AST, MIR, x64) |
| S-263 | 4177 | ACIK | [G-KUT-15] `uxstats2`: geçersiz girdi çoğu işlevde `nan` verir (boş vektör, serbestlik derecesi 0 ya da eksi, oran p0 = 1.5) ama … (AST, MIR, x64) |
| S-264 | 4185 | ACIK | [G-KUT-16] `uxmathcore`: tamponun tipine sığmayan değer sessizce bozulur (I32 tamponuna `3000000000` → `-2147483648`; … (AST, MIR, x64) |
| S-265 | 4193 | ACIK | [G-KUT-17] `uxnn3`: `Init` ve `TrainDataset`'e aynı tohum verilse de aynı işlemde ikinci kez eğitilen aynı yapılandırma farklı … (AST, MIR, x64) |
| S-266 | 4201 | ACIK | [G-KUT-19] `uxmath`: `UXMATH_VecSet(v, 9, x)` vektörün sonundan ötesine yazarsa vektörü sessizce büyütür (3 elemanlı vektör 10 … (AST, MIR, x64) |
| S-267 | 4209 | ACIK | [G-KUT-20] `uxuuid` yalnız Windows GUID biçimini, yani süslü parantezli `{8-4-4-4-12}` yazımını geçerli sayar (AST, MIR, x64) |
| S-268 | 4217 | ACIK | [G-KUT-22] `uxregex.Compile` geçersiz desende ve `uxsqlite.Open` açılamayan dosyada `0` döner, ama asıl neden okunamaz: iletiyi … (AST, MIR, x64) |
| S-269 | 4225 | ACIK | [G-KTIP-2] AST `RATIONAL`'ı kesin kesir olarak değil ondalık sayı olarak hesaplar ve yazar: H(5) için `137/60` yerine … (AST) |
| S-270 | 4234 | YAPILDI-DOGRULANDI | [G-MODUL-1] `CONST` bir `MODULE` içinde tanımlanıp aynı modülün işlevinde okunursa AST "Tanımlanmamış değişken" der, MIR `0` … (AST, MIR, x64) |
| S-271 | 4246 | YAPILDI | [G-MODUL-3] Aynı adlı işlev iki modülde varsa ve ikisi de `USING` ile açıldıysa çağrı hata vermez, ilk açılan modülün işlevine … (AST, MIR, x64) |
| S-272 | 4257 | ACIK | [G-DIS-1] `IMPORT(C, "yol")`, `IMPORT(CPP, …)`, `IMPORT(ASM, …)` yalnız yolu çözer ve doğrular (proje kökünün dışına çıkan yol … (AST, MIR, x64) |
| S-273 | 4265 | ACIK | [G-DIS-7] `"F64"` olarak bildirilen argümana tamsayı verilirse (`CALL(DLL, …, "F64", 4)` ya da `I32` değişken) AST ve MIR … (x64) |
| S-274 | 4274 | ACIK | [G-ONISLEM-1] `%%IF` yalnız şunları bilir: `TRUE`/`FALSE`, sayı, makro adı (değeri 0 değilse doğru) ve `==`, `!=`, `<>`, `=` … (önişlemci) |
| S-275 | 4282 | ACIK | [G-ONISLEM-2] Döngü değişkeni `%%AD` biçiminde yazılırsa, adı bir yönerge adının başıyla çakışan değişken o yönergeyi bozar (`%%I` … (önişlemci) |
| S-276 | 4290 | ACIK | [G-ONISLEM-3] Dengesiz `%%IF` / `%%ELSE` / `%%ENDIF` (eksik ya da fazladan `%%ENDIF`, tek başına `%%ELSE`) hata vermez (önişlemci) |
| S-277 | 4298 | ACIK | [G-ONISLEM-4] `%%CONFIG_FILE` dosyayı bulamazsa derlemeyi durdurmaz; yalnız önişlemci tanı listesine "failed" yazar (önişlemci) |
| S-278 | 4306 | ACIK | [G-ONISLEM-5] `%%LOCK_META` kilidini bozan `%%SET`/`%%DEFINE` reddedilir ama yalnız tanı listesine yazılır; derleme sürer (önişlemci) |
| S-279 | 4314 | YAPILDI-DOGRULANDI | [G-ONISLEM-6] `%%PATH_ALIAS`, `%%OUTDIR`, `%%ASSET_ROOT`, `%%COPY_DIR`, `%%ASSET_*`, `%%LICENSEFILE`, `%%MANIFEST_*`, `%%MINIFY`, … (önişlemci) |
| S-280 | 4324 | YAPILDI-DOGRULANDI | [G-ONISLEM-18] `%%OUTDIR` ve `%%TARGET WEB` ile bile `jsw --emit-browser` çıktıyı `--html-out`/`--js-out` ile verilen yola yazar; … (önişlemci) |
| S-281 | 4334 | YAPILDI-DOGRULANDI | [G-ONISLEM-7] `%%ASSET_COPY "a" "b"` (boşlukla ayrılmış) hata vermez ama iki yolu tek kaynak gibi okur; ayraç virgüldür: `"a", "b"` (önişlemci) |
| S-282 | 4344 | ACIK | [G-ONISLEM-20] Yönerge satırının sonuna yazılan `'` yorumu makro değerine girer: `%%DEFINE X 3 ' not` sonra `PRINT X; " tamam"` … (önişlemci) |
| S-283 | 4352 | YAPILDI-DOGRULANDI | [G-ONISLEM-14] Web/paket bildirimleri (`BUNDLE_*`, `AUTHOR`, `LICENSE`, `SANDBOX_ROOT`, `BROWSER_ENTRY`, `SCRIPT_ENTRY`, … (önişlemci) |
| S-284 | 4372 | ACIK | [G-ONISLEM-16] Blok yönergelerinin gövdesinde (`HTML_BEGIN` … ) `{{AD}}` makroları açılmaz; gövde olduğu gibi çıktıya girer (önişlemci) |
| S-285 | 4380 | YAPILDI-DOGRULANDI | [G-ONISLEM-17] `NOZEROVARS`, `SECSTACK`, `DEPRECATED`, `SOURCE_MAP`, `WARN_META`, `INFOMETA` ve `WAT_BEGIN` bloğu kabul edilir; … (önişlemci) |
| S-286 | 4391 | BELİRSİZ | [G-META-1] `REM %%ATTR …` ve `REM %%MIR …` satırları yalnız yorumdur: ad yanlış da yazılsa (`REM %%ATTR BU_YOK`) hata verilmez, … (tüm motorlar) |
| S-287 | 4411 | ACIK | [G-KUT-9] `uxnn`: `NetworkAddLayer` ile ağa eklenen katmanın sahibi ağdır (MIR, x64) |
| S-288 | 4419 | YAPILDI-DOGRULANDI | [G-DIL-9] Yerleşik işlevle aynı adı taşıyan kullanıcı işlevi (`FUNCTION Left`) AST'de yerleşiğe çarpar ("LEFT expects 2 … (AST) |
| S-289 | 4434 | ACIK | [G-TIP-4] `STRING` bir UTF-8 bayt dizisidir: `LEN("çğaö")` = 7 (JS'te 4); `LEFT`, `MID`, `ASC`, `CHR`, `INSTR` bayt temellidir, … (AST, MIR, x64 ↔ JS) |
| S-290 | 4442 | YAPILDI-DOGRULANDI | [G-METIN-1] `MID(s, 0, n)`: AST "MID start must be >= 1" hatası verir, MIR boş metin, x64 "ab" döndürür (AST, MIR, x64) |
| S-291 | 4451 | ACIK | [G-METIN-2] `VAL("&HFF")`: AST ve MIR 255, x64 0 verir (x64) |
| S-292 | 4461 | YAPILDI-DOGRULANDI | [G-METIN-3] `INSTR(s, "b", 3)` (başlangıç sonda) AST ve MIR'de 0 verir, x64'te ikinci değer yazılmaz; doğru yazım başlangıcı ilk … (AST, MIR, x64) |
| S-293 | 4472 | ACIK | [G-KOLEKSIYON-1] `LISTADD(l, "elma")` sonra `PRINT LISTGET(l, 1)`: AST `0`, MIR doğru, x64 çöp sayı yazar (`DICTSET`/`DICTGET` için de … (AST, MIR, x64) |
| S-294 | 4481 | YAPILDI-DOGRULANDI | [G-AKIS-1] `FOR x = 0 TO 1 STEP 0.25` (ondalıklı sayaç): AST "FOR step cannot be zero" der; MIR ve x64 doğru çalışır (AST) |
| S-295 | 4491 | ACIK | [G-AKIS-2] `FOR i = 1 TO n` gövdesinde `n` değişirse AST bitişi bir kez hesaplar (BASIC anlamı); MIR ve x64 her turda yeniden … (AST ↔ MIR, x64) |
| S-296 | 4500 | ACIK | [G-YORDAM-5] Özyineleme derinliği: AST 100'den az ("call stack limit exceeded"), MIR 50'den az (FreeBASIC "stack overflow"), x64 … (AST, MIR, x64) |
| S-297 | 4510 | YAPILDI-DOGRULANDI | [G-VERI-1] Kayıt dizisinde eleman takası (`t = k(j)`, `k(j) = k(j+1)`): AST'de etkisiz, MIR doğru, x64 (STRING alanlıysa) … (AST, x64) |
| S-298 | 4520 | KISMEN-YAPILDI-DOGRULANDI | [G-VERI-2] `BYREF` kayıt parametresi (`SUB Art(BYREF p AS N)` içinde `p.x = p.x + 1`): AST doğru (`4`), MIR ve JS değişikliği … (MIR, JS, x64) |
| S-299 | 4531 | YAPILDI-DOGRULANDI | [G-NESNE-3] Yalnız okunur `PROPERTY … GET`: AST yazmayı "property SET accessor denied" ile reddeder; MIR ve x64 sessizce yazar (MIR, x64) |
| S-300 | 4543 | YAPILDI-DOGRULANDI | [G-HATA-1] `TRY` içindeki `RETURN`: AST `FINALLY`'yi çalıştırır, MIR ve x64 çalıştırmaz (MIR, x64) |
| S-301 | 4556 | ACIK | [G-HATA-2] Çalışma anı hataları (dizi sınırı, sıfıra bölme, boş nesne) `TRY` ile yalnız AST'de yakalanır; MIR ve x64'te program … (MIR, x64) |
| S-302 | 4567 | YAPILDI-DOGRULANDI | [G-HATA-3] `CATCH` içinden yeniden `THROW` edilirse aynı `TRY`'ın `FINALLY` bloğu MIR ve x64'te atlanır (MIR, x64) |
| S-303 | 4578 | ACIK | [G-DOSYA-1] `INPUT #n, sayiDegiskeni`: AST yalnız tamsayı okur, x64'te sayı değişkenine okuma bozuktur (AST, x64) |
| S-304 | 4587 | ACIK | [G-DOSYA-2] İkili dosya (`FOR BINARY`, `GET`, `PUT`, `SEEK`) yalnız AST'de çalışır; MIR `RT_LIBRARY_CALL`, x64 yanlış sonuç verir (MIR, x64) |
| S-305 | 4601 | YAPILDI-DOGRULANDI | [G-DOSYA-3] Kanalsız `CLOSE`: AST kabul eder, MIR "CLOSE channel required" der, x64 derlemez (AST ↔ MIR, x64) |
| S-306 | 4611 | ACIK | [G-GOREV-1] `PIPE`'ı işlev gibi çağırmak (`PRINT Ikile(3)`) yalnız AST'de çalışır; MIR `RT_LIBRARY_CALL`, x64 "CALL target … is … (MIR, x64) |
| S-307 | 4620 | ACIK | [G-GOREV-5] `SLOT … OFF` başlangıç durumunu yalnız AST uygular; MIR ve x64 yok sayar (MIR, x64) |
| S-308 | 4629 | ACIK | [G-GOREV-8] Görev hatası `JOIN`'de MIR ve x64'te ölümcüldür (program durur); AST'de `TRY` ile yakalanır (MIR, x64) |
| S-309 | 4638 | ACIK | [G-GOREV-9] `ERRORTEXT` metninin tam biçimi motora göre değişir (AST satır ve rutin bilgisi ekler) (AST, MIR, x64) |
| S-310 | 4646 | ACIK | [G-WASM-11] `ux_wasm_runtime.js` sayıyı yazdırırken `process` tanımlıysa (node) doğrudan standart çıktıya yazar ve … (WASM (node ve tarayıcı)) |
| S-311 | 4654 | ACIK | [G-KUT-4] Üçüncü taraf DLL'lere bağımlı kütüphaneler (DuckDB için `duckdb.dll`, SDL3, raylib, curl …) x64 `.exe` içinde ancak … (x64) |
| S-312 | 4663 | ACIK | [G-KUT-10] Kapatılmış tutamacın yeniden kullanılması: AST ve MIR açık hata verir (`stale or invalid pointer handle token`), x64 … (AST, MIR, x64) |
| S-313 | 4672 | ACIK | [G-KUT-21] `uxllama` sarmalayıcısında `Prompt` ve `PromptFile` işlevlerinin parametre adları (`prompt`, `promptFile`) işlev … (AST) |
| S-314 | 4680 | ACIK | [G-MODUL-4] Modül içindeki `CLASS` `USING` ile kullanılınca AST "missing runtime vtable" der, MIR ve x64 çalışır; modül içindeki … (AST, MIR, x64) |
| S-315 | 4688 | ACIK | [G-DIS-3] `CALL(DLL)` izin listesi (`build/manual/config/ffi_allowlist.txt`, başlık `UXB_FFI_ALLOWLIST_V1`) yalnız … (AST, MIR, x64) |
| S-316 | 4696 | ACIK | [G-DIS-5] Argümansız DLL işlevinde tip listesi **hiç yazılmaz** (`CALL(DLL, "d", "f", I32, CDECL)`); boş metin yazılırsa (`…, …` (AST, MIR, x64) |
| S-317 | 4704 | ACIK | [G-DIS-9] DLL'den dönen işaretçiye sayı eklemek (`taban + satir * 32`) yalnız x64'te çalışır; AST ve MIR bu işaretçileri opak … (AST, MIR) |
| S-318 | 4712 | ACIK | [G-ONISLEM-8] `%%DEFINE` ve `%%SET` değerin başındaki ve sonundaki çift tırnağı atar (`%%DEFINE ADI "Ece"` → `Ece`) (önişlemci) |
| S-319 | 4720 | YAPILDI-DOGRULANDI | [G-ONISLEM-12] Döngü sınırı sabit 100 000 turdur (`PREPROCESSOR_FOR_ITERATION_LIMIT`); `%%EXPANDLIMIT` uygulanmaz (önişlemci) |
| S-320 | 4730 | ACIK | [G-ONISLEM-13] `%%CONFIG_FILE` ve `%%EMBEDTEXT` yolu **derleyicinin çalıştığı klasöre** göre çözülür; `INCLUDE` ise kaynak dosyanın … (önişlemci) |
| S-321 | 4738 | BELİRSİZ | [G-ONISLEM-15] Komutlar iki kümeye ayrılmıştır: A (varsayılan) ve B (web/paket) (önişlemci) |
| S-322 | 4772 | YAPILDI-DOGRULANDI | [G-CLI-1] Program parametreli bir işlev içeriyorsa `uxb mir` "type: unknown symbol: x" ile düşer (mir) |
| S-323 | 4789 | ACIK | [G-CLI-3] `tools\run_validate_all_gate.ps1` aranır; dosya `tool_py\tools\` altında olduğu için fiil başarısız olur (chk) |
| S-324 | 4797 | ACIK | [G-CLI-7] "Bilinmeyen CLI seçeneği: --verbose" ile reddedilir; oysa yardım metni bunu önerir (hlp --verbose) |
| S-325 | 4806 | YAPILDI-DOGRULANDI | [G-CLI-8] Yanıt dosyası "Desteklenmeyen kaynak dosya uzantisi: .uxcli" ile reddedilir (kod yazılı ama çağrı yoluna bağlı değil) (@dosya.uxcli) |
| S-326 | 4816 | ACIK | [G-DIL-1] `DIM dizi(SABIT_AD - 1)`: x64 yalnız sayısal sabit sınır kabul eder ("DIM array bounds must be compile-time integer … (x64) |
| S-327 | 4825 | ACIK | [G-DIL-2] Blok yorum `/' … '/` yok ("statement parse failed near OP('/')") (üç motor) |
| S-328 | 4833 | ACIK | [G-DIL-3] `? ifade` kısayolu yüzey kaydında vardır ama çözümleyici reddeder ("statement parse failed near OP('?')") (üç motor) |
| S-329 | 4841 | YAPILDI | [G-DIL-7] Tanımsız işlev çağrısı (`PRINT Bilinmeyen(3)`) AST ve MIR'de ancak çalışma anında hata verir (öncesinde çıktı … (AST, MIR) |
| S-330 | 4856 | ACIK | [G-ISLEC-2] `@x` adres işleci çalışmaz (AST "NATIVE PEEKD out of range", x64 derlenmez); `x AND= 3`, `x OR= 3` ve `INC x, 5` … (AST, x64) |
| S-331 | 4864 | ACIK | [G-KOLEKSIYON-4] Koleksiyon tipli dizi elemanı (`DIM dz(2) AS LIST`) ve sınıf alanı (`DIM urunler AS LIST` sınıf içinde) otomatik … (AST, MIR, x64, JS) |
| S-332 | 4872 | ACIK | [G-VERI-5] `UNION` içinde dizi alanı (`bayt(3) AS U8`) "method call on a null object reference" hatası verir (AST, MIR, x64) |
| S-333 | 4880 | YAPILDI-DOGRULANDI | [G-VERI-7] Kayıt dizisinde alanı **sabit indisle** atayıp **sabit indisle** okumak (`d(0).a = 1` ardından `PRINT d(0).a + …` (x64, JS) |
| S-334 | 4891 | ACIK | [G-VERI-8] Kaydın içinde kayıt dizisi alanı (`TYPE Sekil: kose(3) AS Nokta`) "assignment requires explicit cast TYPE_I32 to … (AST, MIR, x64, JS) |
| S-335 | 4899 | ACIK | [G-NESNE-5] `RETURN THIS` ile kendi tipini döndürmek (yöntem zinciri) "explicit cast TYPE_OBJECT to …" hatası verir (AST, MIR, x64) |
| S-336 | 4907 | YAPILDI-DOGRULANDI | [G-NESNE-7] Orta sınıfın `OVERRIDE`'ını alt-alt sınıfta yeniden yazmadan kullanmak MIR'de "MIR method target not found" verir (MIR) |
| S-337 | 4920 | ACIK | [G-NESNE-12] Sınıf içinde dizi alanı (`DIM d(3) AS I32`) tanımlanır ama metot içinde `d(i) = v` "assign lhs must be ident, indexed … (AST, MIR, x64, JS) |
| S-338 | 4929 | ACIK | [G-GOREV-2] `PIPE` kendini çağıramaz ("numeric operands required"); `THREAD` doğrudan çağrılamaz ("call in expression requires … (AST, MIR, x64) |
| S-339 | 4938 | ACIK | [G-GOREV-6] Hiçbir görev yapısı çalışmaz; ret derlemede değil yürütme anında gelir: "UXB host binding missing: SLOT_DEF / … (JS) |
| S-340 | 4947 | ACIK | [G-GOREV-7] Görev yapıları açıkça reddedilir (metin ve görev altyapısı yok) (WASM) |
| S-341 | 4956 | ACIK | [G-JS-7] Derlemede ret yerine **yürütme anında** "UXB host binding missing: X": dosya G/Ç (`OPEN`), `SHELL … OUTVAR`, … (JS) |
| S-342 | 4967 | YAPILDI-DOGRULANDI | [G-JS-8] `PRINT a, b` (virgül bölgesi) yürütme anında "host binding missing: PRINT_SEP_COMMA" verir; öncesinde yazılan kısım … (JS) |
| S-343 | 4980 | ACIK | [G-JS-10] Yerel bellek yüzeyi (`VARPTR`, `PTR` bayt aritmetiği) "NATIVE_ONLY_UNSUPPORTED_ON_JS" ile derlemede açıkça reddedilir (JS) |
| S-344 | 4989 | KISMEN | [G-WASM-7] WASM ondalık tip modeli: temel F32/F64 kabul edildi; F80/F128 açık |
| S-345 | 5007 | KISMEN | [G-WASM-8] WASM STRING linear-memory descriptor imalatı kabul edildi; tam metin/ownership yüzeyi açık |
| S-346 | 5030 | ACIK | [G-WASM-9] Geçersiz WAT üreten durumlar (hata derleyicide değil, dış araçta `wat2wasm`'da görünür): `U64` sabiti (`invalid …` (WASM) |
| S-347 | 5045 | ACIK | [G-WASM-10] uXBasic'in ürettiği her WASM modülü, kullanılmasalar bile dört `ux` içe aktarması taşır (`host_call4`, `host_call16`, … (WASM) |
| S-348 | 5053 | ACIK | [G-KUT-2] `uxlogic.dll` içinde `uxlogic_prolog_query_ex` dışa aktarılmamıştır, ama sarmalayıcı bu işlevi anar (x64) |
| S-349 | 5061 | ACIK | [G-KUT-3] `uxcapi.dll` yüklenemiyor (`WinError 127: Belirtilen yordam bulunamadı`, bir bağımlılık uyuşmazlığı); bu yüzden … (tüm motorlar) |
| S-350 | 5069 | ACIK | [G-KUT-5] Kütüphane işlev adıyla aynı adlı değişken (büyük/küçük harf farksız) atama hatası verir: `DIM det AS F64` + `det = …` (AST, MIR, x64) |
| S-351 | 5077 | ACIK | [G-KUT-14] `uxaimath`: kaynaktaki yorum tensör köprüsünün isteğe bağlı olduğunu söylese de `uxtensor` önce `INCLUDE` edilmezse … (AST, MIR, x64) |
| S-352 | 5085 | ACIK | [G-KTIP-1] Kütüphane tiplerinin sağlayıcısı (RATIONAL, TEXT_VALUE, TEXT_REF …) yalnız MIR'dedir (x64, JS, WASM, AST) |
| S-353 | 5094 | ACIK | [G-KTIP-4] `LIBTYPE` bildirimli programı x64'e derlerken `uxb bld` yığın taşmasıyla çöker ("Aborting : stack overflow … … (x64 derleme) |
| S-354 | 5102 | ACIK | [G-MODUL-2] İç içe `MODULE`/`NAMESPACE` (`Dis.Ic.F()`, `Dis.Ic.v`) çalışmaz: AST "field root variable missing", MIR boş nesne … (AST, MIR, x64) |
| S-355 | 5113 | ACIK | [G-DIS-2] `DECLARE FUNCTION f LIB "x.dll" ALIAS "f" (…)` yalnız bildirimdir: bildirilen adı doğrudan çağırmak (`PRINT f(2, 3)`) … (AST, MIR, x64) |
| S-356 | 5121 | YAPILDI-DOGRULANDI | [G-DIS-4] `uxb bld … --interop` FreeBASIC çalışma anı hatasıyla çöker ("Aborting due to runtime error 2 (file not found) … … (x64 derleme) |
| S-357 | 5131 | ACIK | [G-DIS-6] `INLINE` blokları hiçbir motorda çalışan sonuç vermez: başlık ve ilke denetimi gerçektir (`ABI=WIN64`, `PRESERVE=`, … (AST, MIR, x64) |
| S-358 | 5139 | ACIK | [G-DIS-8] `CODEPTR(Fonksiyon)` bir uXBasic işlevinin gerçek makine kodu adresini verir (C kütüphanesine geri çağrı olarak … (AST, MIR) |
| S-359 | 5148 | ACIK | [G-KOLEKSIYON-2] `LISTGET`/`DICTGET` sonucunu `LIST`, `DICT`, `SET`, nesne ya da kayıt değişkenine atamak (`geri = LISTGET(dis, 0)`, … (üç motor + JS) |
| S-360 | 5156 | KISMI-DOGRULANDI | [G-NESNE-6] `ABSTRACT`, `FINAL`, `SEALED` ve `MIXIN` ayrıştırıcıda tanınmaz (üç motor) |
| S-361 | 5165 | ACIK | [G-HATA-4] `CATCH e` biçimi hata değerini bir değişkene vermez; `ERR`, `ERRORTEXT` gibi yerleşik adlar yoktur (üç motor) |
| S-362 | 5173 | ACIK | [G-DOSYA-4] `LINE INPUT`, `FREEFILE`, `KILL`, `MKDIR`, `NAME`, `DIR`, `WRITE #` yoktur (üç motor) |
| S-363 | 5183 | ACIK | [G-JS-11] `uxb jsw --emit-browser` HTML kabuğuna `<pre id="uxb-console"></pre>` yazar ama hiçbir şey bu öğeye bağlanmaz: … (JS (tarayıcı)) |
| S-364 | 5191 | ACIK | [G-KUT-18] `uxarchive` (libarchive 3.8.7): dosya ya da klasör adında Latin-1 dışındaki harfler (ğ, ı, ş, Ğ, İ, Ş, €, д, 日) varsa … (AST, MIR, x64) |
| S-365 | 5199 | ACIK | [G-KTIP-3] Kesir sabiti ve kurucu yoktur: `a = 1 / 3`, `a = 2.5`, `RATIONAL(1, 3)`, `RATIONAL.FROM_I64(5)` hata verir; kesir … (AST, MIR, x64) |
| S-366 | 5207 | ACIK | [G-KTIP-5] Genel `CLONE`/`RETAIN`/`DROP` indirgemesi yoktur: dinamik yüklü bir manifest (`DYNAMIC_PAYLOAD`) "library type … (tüm motorlar) |
| S-367 | 5216 | ACIK | [G-ONISLEM-9] Makro değeri ya da gövdesi içindeki başka makro adları açılmaz (tek geçiş): `%%DEFINE B A` sonra `B` → `A` kalır; … (önişlemci) |
| S-368 | 5224 | YAPILDI-DOGRULANDI | [G-ONISLEM-19] Makrolar dosya sınırını aşmaz: katılan dosyada tanımlanan makro katan dosyada, katan dosyanın makrosu da katılan … (önişlemci) |
| S-369 | 5242 | ACIK | [G-ONISLEM-10] `%%EVAL AD = ifade` hesap yapmaz; yalnız sayı sabitini ya da bir makro değerini kopyalar (`2 + 3` metin olarak kalır) (önişlemci) |
| S-370 | 5250 | KISMEN | [G-ONISLEM-11] `%%NEXTMETA` ve `%%UNTILMETA` tanınır ama döngü kapatmaz; `%%FOREACH` için `"a,b"` biçiminde tırnaklı tek liste de … (önişlemci) |
| S-371 | 5260 | ACIK | [G-HIZ-1] Yorumlayıcılar yerel koddan çok yavaştır ve birbirlerinden de farklıdır (AST, MIR) |
| S-372 | 5269 | ACIK | [G-HIZ-2] Kütüphane (DLL) çağrıları yorumlayıcılarda pahalıdır: 100 çağrı AST'de ≈ 9 sn (çağrı başına ≈ 90 ms, her çağrı ayrıca … (AST, MIR) |
| S-373 | 5278 | ACIK | [G-HIZ-3] Kütüphane başlığı yükleme süresi işlev sayısıyla orantılı artar (AST, MIR, x64 derleme) |
| S-374 | 5287 | ACIK | Kılavuz V2 sınır kataloğu: 2 kusur ayrı kayıt olarak sıraya alındı (S-375 … S-376) |
| S-375 | 5292 | ACIK | [G-NESNE-13] Nesne listesini taban tipli bir döngü değişkeniyle gezmek (`DIM s AS Sekil` .. (AST) |
| S-376 | 5300 | ACIK | [G-GOREV-12] Kütüphane tipi görev sınırından geçemez: `THREAD … AS RATIONAL` ve `DIM t AS TASK OF RATIONAL` anlam çözümlemede … (üç motor + JS) |
| S-377 | 5308 | ACIK | [G-TIP-7] Tipli işaretçi yazımı `DIM p AS PTR TO I32` hata vermez ama ham `PTR` gibi davranır: `p + 1` bir bayt ilerler (`q - …` (AST, MIR, x64) |
| S-378 | 5317 | ACIK | [G-NESNE-14] Tanınmayan `MAGIC` adı hata vermez: `MAGIC BU_YOK() … END MAGIC` ve `MAGIC ITER() … END MAGIC` kabul edilir, hiçbir … (AST, MIR, x64) |
| S-379 | 5325 | YAPILDI-DOGRULANDI | [G-NESNE-17] Sınıfın `BOOLEAN` alanını `STR(alan)` ile metne çevirmek AST'de `255` verir (MIR, x64 ve JS `-1`); düz `BOOLEAN` … (AST) |
| S-380 | 5334 | ACIK | [G-DIS-10] `CALL(DLL, "C:\yol\x.dll", …)` mutlak yol: AST "CALL(DLL) library must not be absolute path (9208)" ile reddeder; MIR … (AST ↔ MIR, x64) |
| S-381 | 5347 | ACIK | [G-NESNE-15] Tasarım kılavuzundaki `OPERATOR +(o AS T) AS T … END OPERATOR` bloğu ayrıştırılır ama işleci bağlamaz: `c = a + b` … (AST, MIR, x64) |
| S-382 | 5355 | YAPILDI-DOGRULANDI | [G-NESNE-16] Aynı sınıfın iki metodunda aynı adlı ama farklı tipli parametre geçerli programı reddettirir (`METHOD SetS(v AS …` (AST, MIR, x64) |
| S-383 | 5365 | ACIK | [G-ARAC-1] `tools/uxbdll/uxbdll.py` derleyicinin bugünkü x64 çıktısında rutin etiketlerinin `uxb_fn_<AD>` adını taşıdığını … (uxbdll) |
| S-384 | 5373 | ACIK | [G-ARAC-2] `tools/uxclazz/uxclazz.py` ürettiği kodu hiç gerçek derleyiciyle derlememiştir (araç belgesi bunu söyler): `DERIVE …` (uxclazz) |
| S-385 | 5381 | ACIK | [G-DIL-11] `ERASE dizi` deyimi yoktur ("unknown symbol: erase"); tasarım belgeleri `REDIM`/`ERASE` sonrası eski işaretçinin … (üç motor + JS) |
| S-386 | 5390 | ACIK | [G-TIP-8] Tasarımdaki 35 kanonik tipten `FUNCTION_PTR`, `DLL_HANDLE`, `FILE_HANDLE`, `JS_OBJECT`, `WASM_EXTERNREF`, `WSTRING`, … (üç motor + JS) |
| S-387 | 5400 | ACIK | [G-TIP-9] Geniş sayı ailesi yalnız AST'de kısmen çalışır: `F128("1.5")` AST'de "unsupported call F128", MIR'de … (AST, MIR, x64, JS) |
| S-388 | 5410 | ACIK | [G-KOLEKSIYON-6] Ortak yineleyici sözleşmesi (`ITER_CREATE/NEXT/CLOSE`), `MAGIC ITER`, `FOR EACH x IN CHAIN(a, b)` ve `FOR EACH x, y …` (AST, MIR, x64, JS) |
| S-389 | 5419 | ACIK | [G-VERI-10] Tasarım kılavuzundaki STRUCT yazımı (gövdede `ABI CDECL`, `PACK 8`, `ALIGN 8` satırları) ayrıştırılamaz ("STRUCT: … (üç motor + JS) |
| S-390 | 5427 | ACIK | [G-ARAC-3] UXClazz yalnız bir kaynak üreticisidir; `CLAZZ` satırı derleyiciye doğrudan verilirse ayrıştırılamaz ("END: … (uxclazz) |
| S-391 | 5435 | ACIK | [G-HEDEF-1] Tasarım (20.09 PTR/6502 belgeleri, 23.09 kararları): `ADDR(taban, indeks, ölçek, kayıklık)` genel etkin adres işlevi … (üç motor + JS + WASM) |
| S-392 | 5444 | ACIK | [G-HEDEF-2] Tasarım (V1 kılavuz §11): UXClazz üst katmanı (`CLAZZ VALUE/DATA/ENTITY/ACTOR/COMPONENT/NATIVE`, `DERIVE …` (üç motor + JS + WASM) |
| S-393 | 5452 | ACIK | [G-HEDEF-3] Tasarım (V1 kılavuz §10): `PROPERTY … GET … END GET SET(v) … END SET` blok biçimi ayrıştırılamaz (üç motor + JS + WASM) |
| S-394 | 5460 | ACIK | [G-HEDEF-4] Tasarım (15.09 OOP planı, 24.09 uzlaştırma denetimi): genel (generic) tipler (`Polynomial<F64>`), … (üç motor + JS + WASM) |
| S-395 | 5468 | ACIK | [G-HEDEF-5] Tasarım (24.09 görev kararları): `DECLARE THREAD`, `DECLARE EVENT`, `DECLARE PIPE`, `DECLARE PARALEL` ile görev … (üç motor + JS + WASM) |
| S-396 | 5480 | ACIK | [G-HEDEF-6] Tasarım (24.09 görev kararları): `TRIGGER SlotAdı, arg`, `TRIGGER SLOT 3, arg`, `ON SLOT ad` / `OFF SLOT ad` ile … (üç motor + JS + WASM) |
| S-397 | 5489 | ACIK | [G-HEDEF-7] Tasarım (24.09 görev kararları, K1–K8): `KILL TASK t`, `PAUSE TASK t`, `RESUME TASK t` (işbirlikçi … (üç motor + JS + WASM) |
| S-398 | 5498 | ACIK | [G-HEDEF-8] Tasarım (S-146 Model D, adım 4): `DIM SHARED x AS T` (genel ve yerel), `BYSHARED` parametre, `PIN`, THREAD `BYREF` … (üç motor + JS + WASM) |
| S-399 | 5507 | ACIK | [G-HEDEF-9] Tasarım (S-146 Model D, adım 5): `LIST`, `DICT`, `SET`, dizi, `CLASS` nesnesi ve kütüphane tipinin görev sınırından … (üç motor + JS + WASM) |
| S-400 | 5516 | ACIK | [G-HEDEF-10] Tasarım (S-146 Model D, adım 6): dış (FFI) işlevler için iş parçacığı üst verisi: `DECLARE … THREADSAFE \| …` (üç motor + JS + WASM) |
| S-401 | 5525 | ACIK | [G-HEDEF-11] Tasarım (S-146 Model D, adım 7): işaretçilerin ve MemoryRef bölgelerinin görevler arası paylaşımı (sahiplik, kuşak, … (üç motor + JS + WASM) |
| S-402 | 5534 | ACIK | [G-HEDEF-12] Tasarım (S-030 faz 3-4, 18.09 yüzey matrisi, S-146 D5): JS'te Worker havuzu ve `SharedArrayBuffer`/`Atomics` ile … (JS, WASM) |
| S-403 | 5543 | BELİRSİZ | [G-HEDEF-13] Tasarım (20.09 ve 23.09 kütüphane tipi belgeleri, UBASIC karşılaştırması): `COMPLEX`, `POLYNOMIAL`, `MATRIX`, … (üç motor + JS + WASM) |
| S-404 | 5567 | BELİRSİZ | [G-HEDEF-14] Tasarım (23.09 kararları, Halka C-D): kütüphane tipi paket standardı … (üç motor + JS + WASM) |
| S-405 | 5593 | BELİRSİZ | [G-HEDEF-15] Tasarım (23.09 kararları Halka G, S-136): üretici (generator) kayıt defteri: `%%DERIVE JSON, EQ, HASH FOR T`, … (önişlemci) |
| S-406 | 5613 | ACIK | [G-HEDEF-16] Tasarım (24.09 web köprüsü ve yama kararları): `%%BRIDGE_BEGIN/HOST/PORT/TRANSPORT/PROTOCOL/END` (yerel EXE ↔ … (önişlemci) |
| S-407 | 5622 | ACIK | [G-HEDEF-17] Tasarım (18.09 yüzey matrisi, "zorunlu kapanış kuralı", S-153, S-118): her yüzey öğesi tam bir teslim sınıfı taşır … (JS, WASM) |
| S-408 | 5631 | ACIK | [G-HEDEF-18] Tasarım (18.09 yüzey matrisi, 2026-10-06 karar önerisi T08): JS'te `I64`/`U64` için BigInt, `F80`/`F128`/`BIG*` için … (JS, WASM) |
| S-409 | 5640 | KARAR-VERILDI-POLITIKA-BELGELENDI | [G-HEDEF-19] Tasarım (2026-10-10 motor sadeleştirme değerlendirmesi, T09; öneridir, karar değildir): AST ön uç ve meta kaynağı … (üç motor + JS + WASM) |
| S-410 | 5650 | KISMEN-YAPILDI | [G-HEDEF-20] Tasarım (2026-10-06 karar önerileri H01-H03, S-193): tek yapılandırılmış tanı kaydı (sabit kod, önem, katman, aşama, … (CLI, tüm motorlar) |
| S-411 | 5661 | ACIK | [G-NESNE-18] `PRIVATE` bölümünde kısa `PROPERTY ad AS T` bildirimi sınıfın metotlarında çıplak adla alan gibi kullanılınca (`deger …` (MIR, x64, JS) |
| S-412 | 5670 | YAPILDI-DOGRULANDI | [G-JS-13] Bir `METHOD` içinde sınıf alanına yazmak (çıplak ad ya da `THIS.`) JS'te alanı bozar: `deger = deger + d` ya da … (JS) |
| S-413 | 5680 | ACIK | [G-ARAC-4] Üst düzey deyimi olmayan bir modülde hiçbir yerde başvurulmayan ve parametreden kopyalanan bir nesneyi `DELETE` eden … (x64 derleme (uxbdll modülleri)) |
| S-414 | 5688 | ACIK | [G-NESNE-19] `RESTRICTED` bölümündeki metoda dışarıdan çağrı AST'de çalışma anı hatasıdır ("access denied KUTU.GIZLI … (AST ↔ MIR, x64) |
| S-415 | 5697 | ACIK | [G-TIP-10] `F128` değişkenine ondalık değer atamak MIR ve x64'te kesir kısmını sessizce atar: `a = 1.5: PRINT a` → AST ve JS … (MIR, x64) |
| S-416 | 5705 | ACIK | [G-TIP-11] `BIGF`, `BIGD` ve `BALL` değişkenleri sıradan sayı atamasıyla kullanılınca: MIR'de çıplak `PRINT a` hiçbir şey yazmaz … (MIR, x64) |
| S-417 | 5713 | YAPILDI-DOGRULANDI | [G-ISLEC-5] Bir karşılaştırmanın sonucunun tekli eksisi (`-(z = 0)`, `z` değişken) x64'te `-1` verir; AST, MIR ve JS `1` verir … (x64) |
| S-418 | 5722 | ACIK | [G-WASM-16] Tamsayı **değişkenlerle** `/` ve `**`: `PRINT a / b` (7 / 2) ve `PRINT a ** b` (7 ** 2) boş satır ve `0` yazar (çıkış … (WASM) |
| S-419 | 5730 | ACIK | [G-WASM-17] `NOT x` ve `~x` bit tersi değil mantıksal değil gibi çalışır: `NOT 0` → `1` (beklenen `-1`), `NOT 7` → `0` (beklenen … (WASM) |
| S-420 | 5738 | ACIK | [G-WASM-18] Karşılaştırma, `&&` ve `ANDALSO` sonucu doğruysa `1` verir (öbür dört motor `-1`): `PRINT a > b` → `1`; `(a > b) + 5` … (WASM) |
| S-421 | 5746 | ACIK | [G-WASM-19] `SGN(x)` boş satır ve `0` yazar (beklenen `-1`, `0`, `1`); tanımsız ya da gerçeklenmemiş bir işlev çağrısı (örneğin … (WASM) |
| S-422 | 5754 | ACIK | [G-WASM-20] `F128`, `BIGINT`, `BIGF`, `BIGD` ve `BALL` değişkenleri WASM'da reddedilmez, `i32` gibi işlenir: `+`, `-`, `*` … (WASM) |
| S-423 | 5762 | ACIK | [G-WASM-13] Sanal bellek sınırının (1 MiB) dışına yazmak ya da okumak: AST (çıkış kodu 5), MIR (13), x64 (1) ve JS (1) ayrı da … (WASM) |
| S-424 | 5770 | ACIK | [G-TIP-12] `F80` aritmetiği (`+`, `*`, `/` …) yalnız AST'de çalışır; MIR, x64, JS ve WASM'da derlemede "mir: F80 arithmetic not … (MIR, x64, JS, WASM) |
| S-425 | 5778 | ACIK | [G-ISLEC-3] Tekli `+x` ve `!x` bir **değişken** işlenenle x64, JS ve WASM'da derlenmez ("ADIM25 AST->MIR coverage failed: UNARY: … (x64, JS, WASM) |
| S-426 | 5786 | ACIK | [G-ISLEC-4] Bir karşılaştırmanın sonucunu doğrudan `-`, `*`, `/` ya da `**` işlecinin işleneni yapmak (`(z = 0) * 3`, `3 - (a > …` (tüm motorlar) |
| S-427 | 5794 | ACIK | [G-WASM-12] Skaler `BYREF` parametre derlemede reddedilir ("WASM backend does not support BYREF parameter X of ARTIR (WAT … (WASM) |
| S-428 | 5802 | ACIK | [G-WASM-14] 8 baytlık (`Q`) bellek erişimi (`PEEKQ`/`POKEQ`) derlemede reddedilir ("WASM MEMORY_STORE: 8-byte (Q) access is not … (WASM) |
| S-429 | 5810 | ACIK | [G-WASM-15] `PTR` tipine dönüşüm (`PTR(100)`) "WASM CAST target type is not supported by the i32 model: PTR" ile; `I64(x)`, … (WASM) |
| S-430 | 5818 | ACIK | [G-HEDEF-21] Tasarım (20.09 JS/WASM kütüphane tipi arka uçları belgesi, 47 modül taraması): bir modülün hedefe göre farklı … (x64, JS, WASM) |
| S-431 | 5826 | YAPILDI-DOGRULANDI | [G-NESNE-20] `DELETE o` sonrasında `o.v` okumak MIR'de silinmiş nesnenin eski değerini verir (`3`); JS `undefined` yazdırır; AST … (MIR, JS) |
| S-432 | 5836 | ACIK | [G-HATA-6] Sınır dışı erişim JS'te hata vermez: dizi okuma `0` döndürür, dizi yazma sessizce yok sayılır, negatif indeks `0` … (JS) |
| S-433 | 5844 | YAPILDI-DOGRULANDI | [G-HATA-8] Tamsayı sıfıra bölme JS'te hata vermez: `5 \ 0` → `inf`, `5 MOD 0` → `nan`; program yazmaya devam eder (çıkış kodu 0) (JS) |
| S-434 | 5853 | ACIK | [G-DOSYA-5] Olmayan dosyayı `OPEN … FOR INPUT` ile açmak ve olmayan bir klasöre `OPEN … FOR OUTPUT` ile yazmak x64'te hata … (x64 (FARK: AST, MIR)) |
| S-435 | 5862 | ACIK | [G-ISLEC-6] `1 SHL s` (`s` bir `I32` değişken, 40): AST, MIR ve JS `1099511627776` (64 bit sonuç) verir, x64 `0` verir (x64) |
| S-436 | 5870 | ACIK | [G-METIN-5] `VAL("abc")` AST, MIR ve x64'te `0`, JS'te `nan` verir (JS) |
| S-437 | 5878 | KISMEN | [G-HATA-5] Ondalık alan hataları: `f / 0` (F64), `SQR(-1)` ve `LOG(0)` AST ve MIR'de çalışma anı hatasıyla durur ("sıfıra … (AST, MIR ↔ x64, JS) |
| S-438 | 5888 | ACIK | [G-HATA-7] Aynı çalışma anı hatası için çıkış kodu ve ileti motora göre değişir: AST çıkış 5, MIR 13, x64 1 ya da 2 (bazen ileti … (tüm motorlar) |
| S-439 | 5896 | ACIK | [G-HATA-9] Tamsayı sıfıra bölmede (`5 \ 0`, `5 MOD 0`) x64 hiçbir ileti yazmadan çıkış kodu 2 ile durur; AST çıkış kodu 5 ve MIR … (x64) |
| S-440 | 5904 | YAPILDI-DOGRULANDI | [G-YORDAM-6] **Parantezsiz `SUB` çağrısı sessizce hiçbir şey yapmaz:** `Selam`, `Selam "Ayse"`, `Yaz k`, `Artir n` (BYREF) ve … (AST, MIR, x64, JS) |
| S-441 | 5913 | YAPILDI-DOGRULANDI | [G-DIL-12] **`CONST` değerine yazmak hata vermez:** `A = 4`, `A += 1`, yordam içinde `A = 99` ve `BYREF` parametreyle geçirip … (tüm motorlar) |
| S-442 | 5921 | KISMEN-YAPILDI-DOGRULANDI | [G-VERI-11] **`UNION` alanları yalnız AST'de aynı belleği paylaşır:** `u.i = 258` sonra `u.b` (U8) AST `2` verir; MIR `0`, JS … (MIR, JS (x64: AÇIK)) |
| S-443 | 5949 | YAPILDI-DOGRULANDI | [G-NESNE-21] Derleyicinin tanıdığı ama çalışmayan `MAGIC` kancaları: `MAGIC AND`, `OR`, `XOR` ile `c = a AND b` (iki nesne) hata … (AST, MIR, x64, JS) |
| S-444 | 5964 | YAPILDI-DOGRULANDI | [G-JS-14] Yakalanmayan `THROW` ve başarısız `ASSERT` JS'te programı iletisiz ve başarı koduyla durdurur (JS) |
| S-445 | 5973 | YAPILDI-DOGRULANDI | [G-DIS-11] `CALL(DLL, …)` tip listesinde bilinmeyen bir simge (`"BILINMEZ"`) x64'te ABI'ye sızıyordu |
| S-446 | 5981 | YAPILDI-DOGRULANDI | [G-TIP-13] `F32` (4 baytlık ondalık) motorlara göre farklı davranır: `DIM f AS F32 = 16777217` yazdırınca AST ve JS `16777217` … (AST, MIR, x64, JS) |
| S-447 | 6005 | ACIK | [G-CLI-10] Yardım metni "Değişken, işlev ve kapsam (sembol) tablosu" ile "tip matrisi ve kullanıcı tipleri" der, seçeneğin … (--symbol-table-json-out, --type-table-json-out) |
| S-448 | 6014 | ACIK | [G-CLI-12] `uxb bld` bu değişkenleri okuyup `interop\toolchain.env.bat` dosyasına yazar; ama aynı dosyadaki gömülü satırlar (`if …` (UXB_ASM_PATH, UXB_LINK_PATH, UXB_CC_PATH, UXB_CXX_PATH) |
| S-449 | 6022 | YAPILDI-DOGRULANDI | [G-CLI-13] `UXB_TARGET_ARCH=x86` `toolchain.env.bat` dosyasına yazılır ama `uxb bld` yine x64 EXE üretir (PE makine alanı … (UXB_TARGET_ARCH) |
| S-450 | 6031 | YAPILDI-DOGRULANDI | [G-CLI-14] Mutlak yol verilince rapor yazılamaz (`Join-Path $root $ReportPath` geçersiz bir yol üretir, "Dosya adı, dizin adı … (tests\run_all_model_tests.ps1 -ReportPath) |
| S-451 | 6039 | KISMEN | [G-CLI-15] Kökteki `build_64.ps1`, alttaki betiğe her zaman `-SkipX86` geçirir; bu yüzden `$env:UXB_BUILD_X86 = '1'; …` (build_64.ps1, UXB_BUILD_X86) |
| S-452 | 6048 | ACIK | [G-CLI-11] Var olmayan kaynak dosya (uzantısı `.uxb` bile olsa) "Desteklenmeyen kaynak dosya uzantisi:  (.bas/.uxm/.uxb … (kaynak yolu (olmayan dosya)) |
| S-453 | 6057 | ACIK | [G-CLI-16] `jsw` fiiliyle `--emit-browser` olmadan `--manifest-out dosya.json` verilirse dosya yazılmaz ve uyarı çıkmaz (çıkış 0) (--manifest-out) |
| S-454 | 6065 | ACIK | [G-CLI-17] İkisi de adıyla ve açıklamasıyla ("hangi yüzeyin hangi hedefte desteklendiğini gösteren arka uç matrisi") vaat ettiği … (--backend-matrix-json-out, --backend-report-json-out) |
| S-455 | 6073 | ACIK | [G-CLI-19] `--diag-format xyz` gibi tanınmayan bir değer hata vermeden metin kipine düşer (çıkış 0, `INFO` satırları yazılır); … (--diag-format (geçersiz değer)) |
| S-456 | 6081 | ACIK | [G-HATA-10] Her tanının kodu ve katmanı, ileti metnindeki sözcüklerin sıralı alt dize aramasıyla tahmin edilir (`UXBErr45Infer`, … (AST, MIR (tanı kodu ve katmanı)) |
| S-457 | 6089 | ACIK | [G-CLI-18] Çıktı tek bir JSON belgesi değil, ayraçsız art arda yazılmış JSON nesneleridir (dizi değil) (--diag-format json) |
| S-458 | 6097 | ACIK | [G-CLI-20] Derleyicinin bütün iletileri (`INFO`, `ERROR`, tanılar) ve çalıştırılan programın çıktısı **stdout'a** yazılır, … (uxb çıkış akışları) |
| S-459 | 6105 | KISMEN-YAPILDI-DOGRULANDI | [G-DIL-14] Ondalık sayı ile metin karışık işlemi motorlara göre farklı sonuç verir: `2.5 + "a"` (`F32`/`F64` değişken ya da … (AST, MIR, x64, JS) |
| S-460 | 6115 | KISMEN-YAPILDI-DOGRULANDI | [G-DIL-13] Sayı ile metni karıştıran işlemler x64'te erişim ihlaliyle (`0xC0000005`, çıkış 3221225477) çöker, hiçbir şey yazmaz; … (x64) |
| S-461 | 6124 | ACIK | [G-CLI-21] Klasör bileşeni olmayan EXE yolu (`--build-x64-out ilk.exe`, `.\ilk.exe`) çıkış 14 ve `build_all.bat failed with exit …` (bld --build-x64-out (yalın dosya adı)) |
| S-462 | 6132 | ACIK | [G-CLI-23] Programı çalıştırmayan fiillerde (`lex`, `par`, `ast`, `sem`, `hir`, `mir`, `x64`, `bld`, `jsw`, `wat`) bu seçenekler … (--program-output-out, --program-output-json-out, --final-screen-json-out) |
| S-463 | 6140 | ACIK | [G-CLI-25] Her fiil ve bağlamda (hatalı program, `--parse-only`, `--x64-mode AST`, `bld` dahil) hata vermeden çıkış verir ama … (--parser-json-out, --error-summary-json-out, --active-bind-plan-txt-out, --x64-ast-report-json-out) |
| S-464 | 6148 | ACIK | [G-CLI-26] AST ve MIR yorumlayıcısını birlikte çalıştırıp karşılaştırır; ama sonuçlar ayrışsa bile çıkış kodu 0 kalır, konsola … (--interpreter-backend BOTH) |
| S-465 | 6156 | ACIK | [G-CLI-27] Hata vermeden kabul edilir ve hiçbir etkisi yoktur: altı fiilde (`run`, `x64`, `jsw`, `wat`, `mir`, `bld`) konsol … (--format-check, --strict, --time-passes, --parse-only, --ast-contract-check, --trace, --hook-trace, --trace-json, --enable-extfp-runtime, --extfp-strict, --extfp-diagnostics, --validate-all-fail-fast, --emit-nasm) |
| S-466 | 6164 | YAPILDI-DOGRULANDI | [G-CLI-22] Göreli ya da klasörlü yolla verilince (`--parser-surface-contract-json-out e.json`) ve … (--parser-surface-contract-json-out) |
| S-467 | 6174 | YAPILDI-DOGRULANDI | [G-CLI-28] `run` dışındaki fiillerde (`x64`, `bld`, `jsw`, `wat`, `mir`) derleyicinin kendisi FreeBASIC çalışma anı hatasıyla … (--interop) |
| S-468 | 6184 | ACIK | [G-CLI-24] Kayıt ölçütü "schema/status alanı olacak" der; ama şu çıktıların ikisi de yoktur: `--ast-json-out`, `--hir-json-out`, … (rapor JSON'ları (24 seçenek)) |
| S-469 | 6192 | ACIK | [G-CLI-30] `--codegen-source xyz` geçersiz değeri reddetmez (`x64` fiilinde `AST`, `MIR` ve `xyz` aynı `Codegen route: MIR …` (--codegen-source, --x64gen-out) |
| S-470 | 6200 | ACIK | [G-CLI-29] Var olmayan ve adı **tam iki karakter** olan göreli çıktı kökü oluşturulamaz: `--out-root k1` (ya da `ab`, `12`, … (--out-root, --artifact-root, --run-id) |
| S-471 | 6208 | ACIK | [G-CLI-31] Yardım metni ayrı raporlar vaat eder ama şu gruplar bayt bayt aynı dosyayı yazar: `--token-json-out` = … (aynı içeriği yazan seçenekler) |
| S-472 | 6216 | YAPILDI-DOGRULANDI | [G-NESNE-22] `DELETE` yalnız verilen değişkeni boşaltır ve yıkıcıyı çalıştırır; aynı nesneye başka bir değişkenle erişim hata … (AST, MIR, x64, JS) |
| S-473 | 6226 | YAPILDI-DOGRULANDI | [G-NESNE-23] Yıkıcının kaç kez çalışacağı motora göre değişir: aynı değişkene iki kez `DELETE` yazınca AST yıkıcıyı bir kez, MIR, … (AST, MIR, x64, JS) |
| S-474 | 6236 | ACIK | [G-KTIP-6] `RATIONAL` tipli bir `TYPE` alanı AST'de kesri tamsayıya yuvarlar: `t.r = a / b` (1/3) sonra `PRINT t.r` → `0` (3/2 … (AST) |
| S-475 | 6244 | ACIK | [G-HEDEF-22] Üretilen x64 EXE bağımsız (tek dosyalık) değildir: en küçük program bile (`PRINT 42`, 64 KB) yanında … (x64) |
| S-476 | 6252 | ACIK | [G-CLI-32] Yazım hatalı ya da eksik fiil (`uxb rnu k.uxb`, `uxb mtx k.uxb`, `uxb k.uxb`) tek satır `INFO: uXBasic started` yazıp … (bilinmeyen fiil, fiilsiz çağrı) |
| S-477 | 6260 | ACIK | [G-CLI-33] `--wasm-out` verilmezse `.wasm` ikilisi ve `run_wasm.js` hiç yazılmaz; hata ya da uyarı olmadan çıkış 0 verilir ve … (wat --emit-wasm (--wasm-out yok)) |
| S-478 | 6268 | ACIK | [G-BELGE-1] İki eski örnek proje kılavuz ikilisinde çalışmaz (docs\uxbasic_5_cilt\examples\projects) |
| S-479 | 6276 | YAPILDI-DOGRULANDI | Ana derleme kırık: `exec_types.fbs` çalışma ağacı değişikliği `routineIndex*` alanlarını silmiş, `exec_eval_support_helpers.fbs` hâlâ kullanıyor (derleyici ikilisi güncellenemiyor) |
| S-480 | 6283 | KISMEN-YAPILDI-DOGRULANDI | [GERİLEME] 2026-10-13 onarımı üç AST çalışma zamanı dosyasını HEAD'den eski sürüme döndürmüş: AST'de sınır dışı dizi yazması başka hücreyi eziyor ve çok boyutlu dizi çalışmıyor |
| S-481 | 6298 | ACIK | [G-HEDEF-23] Tasarım önerisi (`uXBasic WASM hedefi Metinler için doğrusal bellek mimarisi.md`, 2026-10-13; belge bunun doğrulanmış … (WASM) |
| S-482 | 6307 | ACIK | [G-HEDEF-24] Tasarım önerisi (aynı belge, "Türkçe karakterler ve LEN meselesi"): `LEN` Unicode kod noktası sayar, yeni `BYTELEN` … (AST, MIR, x64, JS, WASM) |
| S-483 | 6316 | YAPILDI-DOGRULANDI | [G-NESNE-28] OOP tasarımının hata saydığı yazımlar bugün sessizce kabul edilir (OOP planı §3.3, §5, §9): (1) taban ve türetilmiş … (AST, MIR, x64, JS) |
| S-484 | 6327 | YAPILDI-DOGRULANDI | [G-NESNE-24] Taban sınıfın bir metodunun içinden sanal bir metot çağrılınca sonuç motora göre değişir (AST (öbür üç motordan farklı)) |
| S-485 | 6338 | YAPILDI-DOGRULANDI | [G-NESNE-25] Kalıtımda taban sınıfın kurucusu AST ve MIR'de **hiç çalışmaz**, x64 ve JS'te çalışır (AST, MIR (x64 ve JS'ten farklı)) |
| S-486 | 6349 | YAPILDI-DOGRULANDI | [G-NESNE-26] Taban tipli değişkenle tutulan türetilmiş nesneyi silmek (`DIM x AS A = NEW B()` ardından `DELETE x`): AST önce … (AST (MIR, x64 ve JS'ten farklı)) |
| S-487 | 6359 | YAPILDI-DOGRULANDI | [G-NESNE-27] Tabana kurucu çağrısı `SUPER(değer)` yoktur ve motorlar anlamlı bir ileti vermez: AST "object is not callable; … (AST, MIR, x64, JS) |
| S-488 | 6369 | ACIK | [G-HEDEF-25] Tasarım (15.09 OOP hedef tasarımı ve uygulama planı, §3–§10; belge "tasarım önerisi v1"dir ve `THIS`'in doğrudan … (üç motor + JS + WASM) |
| S-489 | 6377 | ACIK | [G-KUT-23] Pencere ve oyun kütüphanelerinin yazılmamış yüzeyleri vardır (x64 (AST, MIR)) |
| S-490 | 6385 | ACIK | [G-HEDEF-26] Tasarım izi (15.09 tüm sistem kod denetimi; OOP planı §3.3): genel lambda / kapanış (closure) grameri ve sözcüksel … (AST, MIR, x64, JS, WASM) |
| S-491 | 6393 | KARAR-BEKLIYOR | [G-DIS-12] DLL'den dönen `PTR` değeri yorumlayıcılarda 31 bitlik **etiketli bir tutamaçtır**, x64'te gerçek adrestir (ABI10 … (AST, MIR ↔ x64) |
| S-492 | 6402 | ACIK | [G-HEDEF-27] Tasarım (`docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md`, 2026-05-25): üç kaynak türü vardır: `.bas` (ana program, tüm … (AST, MIR, x64, JS, WASM) |
| S-493 | 6410 | ACIK | [G-ARAC-5] Politika belgelerinin atıf yaptığı üç Python aracı kaynak ağacında yoktur: `tools/uxb_keyword_layer_matrix.py` ile … (araçlar) |
| S-494 | 6418 | ACIK | [G-DOSYA-6] `INPUTF [#]kanal, hedef[, …]` deyimi (dil yüzeyi analizi, 2026-07-02: deyim kaydında vardır, sözcük tablosunda … (AST, MIR, x64, JS) |
| S-495 | 6426 | ACIK | [G-HEDEF-28] Tasarım (`docs/FP_EXTENSION_ROADMAP_AFTER_STAGE4.md`): `F80` korunur ve harici bir kayan nokta çalışma zamanıyla … (MIR, x64, JS, WASM) |
| S-496 | 6434 | ACIK | [G-HEDEF-29] Kütüphane yol haritalarında (`docs/UX*_ROADMAP.md`, 2026-05-25) "sonraki paket" diye yazılıp kütüphanelerde … (AST, MIR, x64) |
| S-497 | 6442 | YAPILDI-DOGRULANDI | [G-ISLEC-7] Bir `TYPE` ya da `CLASS` **alanına** atanan ve en üst düzeyi `AND`, `OR`, `XOR` ya da `ANDALSO` olan parantezsiz … (AST, MIR, x64, JS) |
| S-498 | 6450 | YAPILDI-DOGRULANDI | [G-HATA-11] Çalışma anı hataları `--all-diagnostics-json-out` dosyasına (varsayılan yol … (AST, MIR (yapılandırılmış tanı dosyaları)) |
| S-499 | 6460 | YAPILDI-DOGRULANDI | [G-KTIP-7] Sağlayıcısı yalnız MIR'de olan bir değer tipini (`RATIONAL`) taşıyan program, 20261013_1341 ve sonrası derlemelerde … (AST-x64, WAT/WASM) |
| S-500 | 6471 | KISMEN-YAPILDI-DOGRULANDI | [G-HATA-13] Aynı kod ailesi (`UXB_LIBTYPE_PROVIDER_*`) iki yoldan iki ayrı kayıt biçimiyle yazılır (CLI, tüm motorlar (tanı kayıt biçimi)) |
| S-501 | 6482 | KARAR-BEKLIYOR | [G-HATA-12] Türkçe tanı metinleri Türkçe harfsiz, ASCII'ye indirgenmiş yazılır: ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u (tüm motorlar (Türkçe tanı iletileri)) |
| S-502 | 6492 | YAPILDI-DOGRULANDI | [G-TIP-16] Eski AST-x64 yolunda bir `F32` dizi elemanı doğrudan yazdırma ya da dönüştürme bağımsız değişkeni olunca yanlış … (AST-x64) |
| S-503 | 6503 | YAPILDI-DOGRULANDI | [G-TIP-15] `F32` tek duyarlık yuvarlaması (S-446) her saklama yerine uygulanmıyor (AST, MIR, x64, JS (F32 başlangıç değeri ve dizi elemanı)) |
| S-504 | 6514 | YAPILDI-DOGRULANDI | [G-ISLEC-8] **Gerileme (20261013_1704 ve _1808; 20261007 ile 20261013_1341/_1514/_1614 doğruydu):** bir **ondalık işlenenli … (MIR-x64 (varsayılan x64 yolu)) |
| S-505 | 6525 | YAPILDI-DOGRULANDI | [G-ISLEC-9] Bir karşılaştırmaya tekli eksi uygulamak (`-(x > 1)`; doğru karşılaştırma `-1` olduğundan beklenen `1`) yollara göre … (AST, MIR, x64, JS) |
| S-506 | 6537 | YAPILDI-DOGRULANDI | [G-TIP-17] **Gerileme (20261013 ve sonrası; 20261007 doğruydu; S-480'in C belirtisi yalnız `I32` için kapatıldı):** AST'de bir … (AST) |
| S-507 | 6548 | YAPILDI-DOGRULANDI | [G-KTIP-8] `RATIONAL` bölmesinde payda sıfırsa eski AST-x64 yolunda üretilen EXE **hata iletisi vermeden çöker**: `DIM a, b, c …` (AST-x64) |
| S-508 | 6558 | YAPILDI-DOGRULANDI | [G-TIP-18] `FIX(x)` sonucu tür denetleyicisi için `TYPE_OBJECT` sayılır; bu yüzden yalnız doğrudan `PRINT FIX(p)` ile … (AST, MIR, x64, JS) |
| S-509 | 6566 | YAPILDI-DOGRULANDI | [G-TIP-19] `F32` dizi elemanını **okuyan her ifade** bozuk sonuç verir; hata ve uyarı yoktur, çıkış 0 (MIR-x64) |
| S-510 | 6578 | YAPILDI-DOGRULANDI | [G-TIP-20] `F32` değeri MIR yorumlayıcıda tek duyarlığa **yuvarlanmaz**; yazdırma yedi haneye kısaldığı için hata görünmez (MIR) |
| S-511 | 6588 | YAPILDI-DOGRULANDI | [G-TIP-21] `F32(x)` açık dönüşümünün sonucu MIR-x64'te (yerel x64) aritmetik işlenen olunca bozulur; hata ve uyarı yoktur, çıkış … (MIR-x64) |
| S-512 | 6598 | YAPILDI-DOGRULANDI | [G-TIP-22] Eski AST-x64 yolunda bir `F64` **değişkenden** başlatılan `F32` değişken aritmetikte bozulur; hata ve uyarı yoktur, … (AST-x64) |
| S-513 | 6608 | YAPILDI-DOGRULANDI | [G-WASM-21] `SHR` (sağa kaydırma) işaretsiz tamsayı tiplerinde (`U8`, `U16`, `U32`) hep `0` verir; hata ve uyarı yoktur, çıkış 0 (WASM) |
| S-514 | 6620 | YAPILDI-DOGRULANDI | [G-WASM-22] `ROL` ve `ROR` (bit döndürme) WASM'da hiçbir tamsayı tipiyle çalışmaz, hep `0` verir; hata ve uyarı yoktur, çıkış 0 (WASM) |
| S-515 | 6632 | YAPILDI-DOGRULANDI | [G-TIP-23] Bir yordamın (`SUB`/`FUNCTION`) **içindeki yerel** `F32` değişkene yazılan değer MIR yorumlayıcıda tek duyarlığa … (MIR) |
| S-516 | 6643 | YAPILDI-DOGRULANDI | [G-TIP-24] `F32` **alanı** (`TYPE` üyesi) aritmetik işlenen olunca MIR-x64'te (yerel x64) bozulur; hata ve uyarı yoktur, çıkış 0 (MIR-x64) |
| S-517 | 6654 | YAPILDI-DOGRULANDI | [G-TIP-25] Bir yordam içinden **genel** `F32` değişkene yapılan atama MIR-x64 ve JS'te tek duyarlığa yuvarlanmaz: `DIM gl AS …` (MIR-x64, JS) |
| S-518 | 6665 | YAPILDI-DOGRULANDI | [G-TIP-26] `BYVAL` `F32` parametreye giren değer JS'te tek duyarlığa yuvarlanmaz: `SUB B(BYVAL p AS F32)` içinde `PRINT p - …` (JS) |
| S-519 | 6676 | YAPILDI-DOGRULANDI | [G-TIP-27] `F32` aritmetik **ara sonucu** AST'de tek duyarlığa yuvarlanmaz, öteki dört yol yuvarlar: `DIM u AS F32 = 16777216` … (AST) |
| S-520 | 6687 | YAPILDI-DOGRULANDI | [G-ISLEC-10] `ROL=` ve `ROR=` bileşik atamaları döndürme değil kaydırma yapar ve açık yazımla (`a = a ROL 1`) aynı sonucu vermez; … (AST, MIR, MIR-x64, eski AST-x64, JS) |
| S-521 | 6698 | YAPILDI-DOGRULANDI | [G-DIL-16] `STRING` değişkene sayıyı **bileşik atamayla** eklemek (`s += 7`) `UXB_MIXED_STRING_NUMERIC` kapısından geçer; açık … (AST, MIR, MIR-x64, eski AST-x64, JS) |
| S-522 | 6709 | ACIK | [G-HEDEF-30] Tasarım (`docs/tasarim/UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md`, … (üç motor + JS + WASM) |
| S-523 | 6718 | YAPILDI-DOGRULANDI | [G-NESNE-29] **Gerileme:** `MAGIC TOSTRING()` tanımlı bir sınıfın sayısal dönüşlü metodunun sonucu bir **değişkene** yazılınca … (AST) |
| S-524 | 6727 | YAPILDI-DOGRULANDI | [G-ISLEC-11] `F64` ya da `F32` **değişkenin** tekli eksisi (`-x`) bit düzenini tamsayı gibi eksiltir; hata ve uyarı yoktur, çıkış 0 (eski AST-x64) |
| S-525 | 6750 | YAPILDI-DOGRULANDI | [G-ISLEC-12] İki tamsayı değişkenin bölümü ondalık olması gerekirken tamsayı bölme yapar (eski AST-x64) |
| S-526 | 6761 | YAPILDI-DOGRULANDI | [G-TIP-28] Bir rutinin (`SUB`/`FUNCTION`) **içinde bildirilen** tamsayı değişken (`I32`, `I64`) ondalık işlemde dönüştürülmeden … (eski AST-x64) |
| S-527 | 6771 | YAPILDI-DOGRULANDI | [G-YORDAM-7] Rutin içindeki yerel değişken sıfırlanmaz, önceki çağrıdan kalan yığın değerini taşır; hata ve uyarı yoktur (eski AST-x64) |
| S-528 | 6781 | YAPILDI-DOGRULANDI | [G-METIN-6] `STR(...)` ya da bir kütüphane işlevinin metin sonucu bir `STRING` değişkene doğrudan atanınca bir sonraki metin … (eski AST-x64) |
| S-529 | 6793 | YAPILDI-DOGRULANDI | [G-VERI-13] `REDIM` ile büyütülen dizi gerçekte büyümez; yeni elemanlar komşu değişkenlerin ve metin sabitlerinin belleğine … (eski AST-x64) |
| S-530 | 6803 | YAPILDI-DOGRULANDI | [G-AKIS-3] `F64` `FOR` sayacı tamsayı gibi artırılır; hata ve uyarı yoktur (eski AST-x64) |
| S-531 | 6813 | YAPILDI-DOGRULANDI | [G-MODUL-5] `MODULE` içinde bildirilen değişkenin değeri okunamaz, adres benzeri bir sayı gelir; hata ve uyarı yoktur (eski AST-x64) |
| S-532 | 6823 | YAPILDI-DOGRULANDI | [G-AKIS-4] Bir döngünün (`FOR`, `DO WHILE`, `WHILE … WEND`) içinden `GOSUB` çağrılırsa AST'de `RETURN` döngüyü de bitirir; hata … (AST) |
| S-533 | 6831 | YAPILDI-DOGRULANDI | [G-ISLEC-13] İçinde `PRINT` (ya da `PRINT` yapan bir `SUB` çağrısı) olan bir işlevin çağrısı tamsayı ikili işlemin **sağ** … (eski AST-x64) |
| S-534 | 6841 | YAPILDI-DOGRULANDI | [G-DOSYA-7] `PRINT #n` ile tamsayı yazmak erişim ihlaliyle çöker (çıkış `3221225477`, hiçbir çıktı yazılmaz) (eski AST-x64) |
| S-535 | 6851 | YAPILDI-DOGRULANDI | [G-DIS-13] **Gerileme:** AST'de `CALL(DLL, …)` bağımsız değişkeni olarak boş metin (`""`) geçirmek AST'yi `segmentation …` (AST) |
| S-536 | 6860 | YAPILDI-DOGRULANDI | [G-DOSYA-8] `PRINT #n` satırları `LF` ile sonlandırır; öteki yollar `CR LF` yazar (kitap örneği `LOF` için "satır sonu CR+LF … (eski AST-x64) |
| S-537 | 6870 | YAPILDI-DOGRULANDI | [G-AKIS-5] Önceden `GOSUB` yapılmamış bir `RETURN` yollara göre farklı davranır (AST, MIR, MIR-x64, eski AST-x64, JS, WASM) |
| S-538 | 6880 | KISMEN | [G-HATA-14] Eski AST-x64 desteklemediği yerleşik ve özellikleri anlaşılır bir "desteklenmiyor" iletisiyle değil, **assembler ya … (eski AST-x64) |
| S-539 | 6892 | YAPILDI-DOGRULANDI | [G-MODUL-6] **Gerileme:** AST'de `NAMESPACE`/`MODULE` içinde bildirilen **dizi** değişkenine dışarıdan nitelikli erişim … (AST) |
| S-540 | 6901 | YAPILDI-DOGRULANDI | [G-DIL-17] **Gerileme:** AST 1024'ten fazla değişkeni olan programı reddeder: `exec: variable storage capacity exceeded (max …` (AST) |
| S-541 | 6921 | YAPILDI-DOGRULANDI | [G-MODUL-7] `NAMESPACE`/`MODULE` içindeki bir işlevde, o ad alanının **dizi** elemanı doğrudan atama ya da `RETURN` kaynağı … (AST, MIR, MIR-x64, JS) |
| S-542 | 6929 | YAPILDI-DOGRULANDI | [G-ARAC-6] `-ReportPath` olarak **mutlak** yol verilince betik bütün paketleri koşturur ama rapor dosyasını yazamaz: satır … (tests\run_all_model_tests.ps1) |
| S-543 | 6937 | YAPILDI-DOGRULANDI | [G-YORDAM-8] **Gerileme (20261014_0253):** MIR yorumlayıcıda derinliği 50'yi aşan özyineleme programı iletisiz erişim ihlaliyle … (MIR) |
| S-544 | 6945 | YAPILDI-DOGRULANDI | [G-YORDAM-9] İsteğe bağlı DECLARE, ileri çağrı ve yazılmış bildirimin imza/tanım sözleşmesi |
| S-545 | 6962 | YAPILDI-DOGRULANDI | [G-WASM-23] Tanımsız bir işlev ya da `SUB` çağrısı WASM'da derleme hatası vermez ve sessizce hiçbir şey yapmaz (WASM) |
| S-546 | 6974 | ACIK | [G-VERI-17] Kayıt (`TYPE`) dizisinin adresinden eleman alanına yazmak motorlara göre değişir (VARPTR (kayıt dizisi)) |
| S-547 | 6982 | ACIK | [G-NESNE-36] `INSTANCEOF(nesne, Sinif)` yalnız AST'de çalışır (`-1`); MIR çalışma anı hatası verir (`runtime library service has …` (INSTANCEOF (AST dışı)) |
| S-548 | 6990 | YAPILDI-DOGRULANDI | [G-DOSYA-9] `FREEFILE` yoktur: `DIM f AS I32 = FREEFILE` altı yolda `type: unknown symbol` ile reddedilir (dosya kanalları (altı yol)) |
| S-549 | 7001 | YAPILDI-DOGRULANDI | [G-DOSYA-10] Tipli dosya tutamacı yoktur; kanal yalnız sayıdır (dosya kanalları (altı yol)) |
| S-550 | 7012 | ACIK-TASARIM-KARARI-KAYITLI | [G-VERI-14] `DATA`, `READ` ve `RESTORE` deyimleri yoktur: `DATA 10, 20, 30`, `READ a` ve `RESTORE` altı yolda … (DATA, READ, RESTORE (altı yol)) |
| S-551 | 7021 | ACIK-TASARIM-KARARI-KAYITLI | [G-VERI-15] Python tarzı sabitler yoktur: dizi, `LIST`, `DICT`, `SET` ve demet değerini kaynakta doğrudan yazmanın yolu bulunmaz (sabit biçimleri (altı yol)) |
| S-552 | 7031 | ACIK | [G-VERI-16] `TUPLE` ve `DATAFRAME` çekirdek tipi yoktur: `DIM df AS DATAFRAME` `unknown type: DATAFRAME [canonical=DATAFRAME]`, … (TUPLE, DATAFRAME (altı yol)) |
| S-553 | 7040 | ACIK | [G-TIP-29] `NAN` ve `INF` sabiti, `ISNAN()` ve `ISINF()` işlevi yoktur: `PRINT NAN` `type: unknown symbol` ile reddedilir; … (NAN, INF (altı yol)) |
| S-554 | 7049 | KARAR-VERILDI-POLITIKA-BELGELENDI | [G-TIP-30] `NONE` ve `NODE` tip adı olarak tanınmaz (`unknown type: NONE`, `unknown type: NODE`) ve iç karşılıkları da yoktur: … (NONE, NODE tip adları (altı yol)) |
| S-555 | 7061 | ACIK-TASARIM-KARARI-KAYITLI | [G-NESNE-30] Çoklu kalıtım yoktur: `CLASS C EXTENDS A, B` altı yolda ayrıştırma hatasıyla reddedilir (CLASS ... EXTENDS (altı yol)) |
| S-556 | 7073 | ACIK | [G-NESNE-31] Arayüz mirası yoktur: `INTERFACE IB EXTENDS IA` altı yolda ayrıştırma hatasıyla reddedilir; bir arayüz başka bir … (INTERFACE ... EXTENDS (altı yol)) |
| S-557 | 7081 | ACIK | [G-NESNE-32] Bir sınıfın içinde başka sınıf tanımlamak (`CLASS Dis`, içinde `CLASS Ic … END CLASS`) altı yolda ayrıştırma … (iç içe sınıf (altı yol)) |
| S-558 | 7089 | ACIK | [G-NESNE-33] Sınıf içinde `CONST` (`CLASS K`, içinde `CONST SINIR = 10`) altı yolda ayrıştırma hatasıyla reddedilir (sınıf sabiti (altı yol)) |
| S-559 | 7097 | ACIK | [G-NESNE-34] Arayüzde varsayılan metot gövdesi yazılamaz: `INTERFACE IA` içinde `METHOD F() AS I32` ve altına `RETURN 1 … END …` (arayüzde gövdeli metot (altı yol)) |
| S-560 | 7106 | ACIK | [G-NESNE-35] Bir sınıfta birden çok `CONSTRUCTOR` tanımlanamaz: parametresiz `CONSTRUCTOR()` ile parametreli `CONSTRUCTOR(a AS …` (kurucu aşırı yükleme (altı yol)) |
| S-561 | 7114 | ACIK | [G-YORDAM-10] Varsayılan (isteğe bağlı) parametre değeri yoktur: `FUNCTION Topla(a AS I32, b AS I32 = 10) AS I32` altı yolda … (SUB, FUNCTION parametreleri (altı yol)) |
| S-562 | 7122 | YAPILDI-DOGRULANDI | [G-DIL-18] `0x1F` biçimi hata vermez ve yanlış değer üretir: `DIM a AS I32 = 0x1F`, `PRINT a` → AST, MIR ve eski AST-x64 `0`, … (0x önekli sayı (altı yol)) |
| S-563 | 7130 | YAPILDI-DOGRULANDI | [G-WASM-24] Tek başına duran onaltılık, ikili ya da sekizli sabit WASM'da derlenmez: `PRINT &H44`, `DIM a AS I32 = &B1010`, … (WASM) |
| S-564 | 7138 | YAPILDI-DOGRULANDI | [G-TIP-31] `NULL`, `NOTHING` ve `NIL` boş değer sabitleri yüzeyde yoktur: `PRINT NULL`, `DIM p AS PTR` sonra `p = NOTHING` ve … (NULL, NOTHING, NIL (altı yol)) |
| S-565 | 7150 | YAPILDI-DOGRULANDI | [G-WASM-25] `CONST` adıyla ya da ifadesiyle sınırı verilen dizinin `UBOUND`'u, dizi başka yerde kullanılmıyorsa WASM'da hata … (WASM) |
| S-566 | 7159 | YAPILDI-DOGRULANDI | [G-AKIS-6] Bir `SUB` içinde tanımlı etikete aynı `SUB` içinden `GOTO` yazmak AST'de çalışma anı hatası verir: `exec: GOTO target …` (AST) |
| S-567 | 7167 | YAPILDI-DOGRULANDI | [G-AKIS-7] Bir `RETURN` satırından sonra gelen etiketli satır, `GOTO` ile ulaşılabilir olsa da derleme hatasıyla reddedilir: … (SUB, FUNCTION (altı yol)) |
| S-568 | 7175 | YAPILDI-DOGRULANDI | [G-VERI-18] Dizi bildiriminde skaler başlangıç değeri hata vermez ama motorlara göre farklı davranır: `DIM a(2) AS I32 = 7` AST, … (dizi bildirimi (altı yol)) |
| S-569 | 7184 | YAPILDI-DOGRULANDI | [G-KOLEKSIYON-7] `DICTHAS(d, anahtar)` ve `SETHAS(s, x)` doğru değerini yazdırınca AST, MIR ve MIR-x64 `-1`, JS `1` verir (`IF` içinde … (JS ↔ AST, MIR, x64) |
| S-570 | 7192 | YAPILDI-DOGRULANDI | [G-NESNE-37] Boş (`NULL`) bir sınıf değişkeni üzerinden alan okumak ya da yazmak, program başka bir nesne yaratmışsa MIR'de … (MIR (AST, x64, eski AST-x64 doğru)) |
| S-571 | 7201 | YAPILDI-DOGRULANDI | [G-JS-15] JS'te bir `METHOD` çağrısında (doğrudan, sanal ya da `STATIC`) argümanlar çağrılana **ulaşmaz**; parametre … (JS (AST, MIR, x64, eski AST-x64 doğru)) |
| S-572 | 7211 | YAPILDI-DOGRULANDI | [G-NESNE-38] `ABSTRACT CLASS`, `FINAL CLASS` ve `SEALED CLASS` ayrıştırılamaz: `ABSTRACT CLASS Sekil` altı yolda «CLASS: missing … (altı yol) |
| S-573 | 7220 | YAPILDI-DOGRULANDI | [G-JS-16] JS'te boş (`NULL`) ya da `DELETE` edilmiş bir sınıf değişkeninden alan okumak hata vermez, `undefined` verir: `DELETE …` (JS (AST, x64, eski AST-x64 doğru)) |
| S-574 | 7229 | YAPILDI-DOGRULANDI | [G-HEDEF-31] Tasarım (OOP planı §9; Mete'nin tasarım konuşması: «`DELETE k` sonrası `k = NOTHING`»; denetim K-01, K-02, K-10): … (AST, MIR, x64, eski AST-x64, JS, WASM) |
| S-575 | 7239 | YAPILDI-DOGRULANDI | [G-WASM-26] WASM'da nesne alanları yazılamaz, kurucu argümanları ve sanal çağrı argümanları kaybolur (G-WASM-1'in kök nedeni): … (WASM) |
| S-576 | 7249 | YAPILDI-DOGRULANDI | [G-NESNE-40] Kurucuda sanal çağrı kuralı yalnız `ME.` önekini yakalar: sanal **olmayan** `ME.Duz()` bile «semantic: ME virtual … (AST, MIR, x64, JS, WASM, eski AST-x64) |
| S-577 | 7259 | YAPILDI-DOGRULANDI | [G-NESNE-41] `IMPLEMENTS` yazmamış bir sınıfın nesnesini arayüz tipli parametreye vermek derleme kapısında kabul edilir ve … (AST ↔ MIR, x64, JS, WASM, eski AST-x64) |
| S-578 | 7268 | YAPILDI-DOGRULANDI | [G-NESNE-42] Eski AST-x64'te arayüz tipli `SUB`/`FUNCTION` parametresi derlenmez: `SUB Yaz(k AS IKonum)` içinde `k.GetX()` … (eski AST-x64) |
| S-579 | 7278 | YAPILDI-DOGRULANDI | [G-DIL-19] Tanımlayıcıda Türkçe harf (`ğ ü ş ı ö ç İ`) kullanılamaz: `DIM sür AS I32 = 3` ve `METHOD Sür()` altı yolda «Lexer … (altı yol) |
| S-580 | 7288 | YAPILDI-DOGRULANDI | [G-NESNE-43] Native x64'te bir metot aynı ifadede **iki F64 alan** okuyunca yanlış sonuç verir: `k = 5.0` iken `RETURN k + k`, … (x64 (AST, MIR, JS, eski AST-x64 doğru)) |
| S-581 | 7297 | YAPILDI-DOGRULANDI | [G-NESNE-44] Eski AST-x64'te `CONSTRUCTOR(a AS F64)` içinde alana yazılan değer çöp olur: `NEW T1(7.5)` sonrası `PRINT t.k` … (eski AST-x64 (AST, MIR, x64, JS doğru)) |
| S-582 | 7305 | YAPILDI-DOGRULANDI | [G-TIP-32] MemoryRef tablosu 4096 canlı bölgede dolar ve sonraki diziler **korumasız** kalır; hata ya da uyarı yoktur (AST ↔ MIR) |
| S-583 | 7314 | YAPILDI-DOGRULANDI | [G-HIZ-4] MIR yorumlayıcısında nesne ayırma, nesne sayısıyla aşırı doğrusal yavaşlar: `FOR` ile N nesne yaratmak N=8000'de 4,8 … (MIR) |
| S-584 | 7323 | YAPILDI-DOGRULANDI | [G-NESNE-45] `DIM` ile sınıf değişkenine başlangıç değeri yalnız `NEW` olabilir: `DIM v3 AS Vektor2D = v1 + v2`, `DIM a AS Kutu = …` (altı yol) |
| S-585 | 7332 | YAPILDI-DOGRULANDI | [G-MODUL-8] Eski AST-x64'te `NAMESPACE Ng … END NAMESPACE` içindeki `SUB` ve ardından `USING Ng` ile niteliksiz çağrı derlenmez … (eski AST-x64) |
| S-586 | 7341 | YAPILDI-DOGRULANDI | [G-WASM-27] `ME.Metot()` ve `SUPER.Metot()` WASM'da geçersiz WAT üretir (`local.get $ME`, `local.get $SUPER`); hata derleyicide … (WASM) |
| S-587 | 7350 | ACIK-TASARIM-KARARI-KAYITLI | [G-HEDEF-32] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, eksik standart özellikler; denetim K-02): tür … (altı yol) |
| S-588 | 7359 | ACIK-TASARIM-KARARI-KAYITLI | [G-HEDEF-33] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, desen eşleme): `SELECT CASE s … CASE IS k AS …` (altı yol) |
| S-589 | 7367 | ACIK-TASARIM-KARARI-KAYITLI | [G-HEDEF-34] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, `USING`/RAII): `USING f AS Akis = NEW Akis() … …` (altı yol) |
| S-590 | 7375 | TASARIM | [G-HEDEF-35] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): yapısal arayüz, yani … (altı yol) |
| S-591 | 7384 | TASARIM | [G-HEDEF-36] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): `ACTOR CLASS` (nesne durumu … (altı yol) |
| S-592 | 7394 | TASARIM | [G-HEDEF-37] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): `CLASS DATA_PARALLEL` … (altı yol) |
| S-593 | 7403 | TASARIM | [G-HEDEF-38] Tasarım önerisi (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, deneysel): sahiplik açıklamaları `OWNED` … (altı yol) |
| S-594 | 7412 | ACIK-TASARIM-KARARI-KAYITLI | [G-HEDEF-39] Tasarım (`docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md`, karışımlar): `MIXIN Ad … END MIXIN` bloğu, … (altı yol) |
| S-595 | 7421 | ACIK-TASARIM-KARARI-KAYITLI | [G-HEDEF-40] Tasarım (`docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md`, Mete'nin 2026-10-16 fikri): iki … (altı yol) |
| S-596 | 7430 | YAPILDI-DOGRULANDI | [G-NESNE-46] AST yorumlayıcıda bir sanal metodun çağrıldığı alıcı `= NEW X` ile kurulmuş bir değişken değilse (taban sınıf tipli … (AST (MIR, x64, JS, WASM, eski AST-x64 doğru)) |
| S-597 | 7439 | YAPILDI-DOGRULANDI | [G-YORDAM-11] Gövdesinde hiç deyim olmayan bir rutin beş yolda bozuktur (AST, MIR, x64, JS, eski AST-x64 (WASM'da boş SUB/FUNCTION doğru)) |
| S-598 | 7448 | YAPILDI-DOGRULANDI | [G-JS-17] JS'te bir sınıf nesnesinin hiç yazılmamış alanı `undefined` okunur: `CLASS Kutu` (`DIM v AS I32`, `DIM f AS F64`), `x …` (JS (AST, MIR, x64, WASM, eski AST-x64 doğru)) |
| S-599 | 7457 | YAPILDI-DOGRULANDI | [G-YORDAM-12] Sonucu atanmadan biten bir `FUNCTION` ya da değer döndüren `METHOD` motora göre farklı değer verir: `FUNCTION F(x AS …` (native x64, JS, WASM, eski AST-x64 (AST, MIR doğru)) |
| S-600 | 7467 | YAPILDI-DOGRULANDI | [G-NESNE-47] AST yorumlayıcı, `RETURN` yazmayan bir `VIRTUAL` ya da `OVERRIDE` metodu gövdesinin son satırına kadar çalıştırınca … (AST (MIR, x64, JS, WASM, eski AST-x64 doğru)) |
| S-601 | 7476 | YAPILDI-DOGRULANDI | [G-NESNE-48] Bir sınıf metodunun KENDİ sınıfının metodunu `CALL` deyimiyle çağırması beş yolda çalışmaz (AST, MIR, x64, JS, WASM (eski AST-x64 yalnız niteliksiz `CALL`'da)) |
| S-602 | 7485 | YAPILDI-DOGRULANDI | [G-JS-18] JS'te bir metodun `BYREF` parametresi çalışmaz: `METHOD Artir(BYREF n AS I32)` içinde `n = n + 1`, çağıran … (JS (AST, MIR, x64 doğru; WASM ve eski AST-x64 açık ret)) |
| S-603 | 7494 | YAPILDI-DOGRULANDI | [G-NESNE-49] Eski AST-x64 sınıf adıyla çağrılan `STATIC METHOD`'u derlemez: `CLASS Yardim` (`STATIC METHOD Kare(n AS I32) AS I32` … (eski AST-x64 (AST, MIR, x64, WASM doğru; JS ve MIR için S-571 / S-604)) |
| S-604 | 7503 | YAPILDI-DOGRULANDI | [G-NESNE-50] MIR yorumlayıcıda argüman alan bir `STATIC METHOD` yanlış değerlerle çalışır: `STATIC METHOD Topla(a AS I32, b AS …` (MIR (AST, native x64, WASM, eski AST-x64 doğru)) |
| S-605 | 7512 | YAPILDI-DOGRULANDI | [G-NESNE-51] Bir `STATIC METHOD` içinde sınıfın ÖRNEK alanının adını yazmak hiçbir motorda hata vermez, her motor başka şey yapar: … (tüm motorlar (her biri başka sonuç)) |
| S-606 | 7521 | YAPILDI-DOGRULANDI | [G-NESNE-52] Sınıf adıyla çağrılan bir ÖRNEK metodu yalnız AST çalıştırır, öbür beş yol reddeder: `CLASS Say` (`METHOD Dort() AS …` (AST (MIR, x64, JS, WASM, eski AST-x64 açık ret verir)) |
| S-607 | 7530 | YAPILDI-DOGRULANDI | [G-NESNE-53] Sınıfın kendi içinde bir STATIC metodu niteliksiz adıyla çağırmak (aynı sınıfın başka statik metodundan, bir örnek … (AST, MIR, x64, JS, eski AST-x64 (WASM sessizce yanlış)) |
| S-608 | 7539 | YAPILDI-DOGRULANDI | [G-NESNE-54] Bir STATIC metodu nesne değişkeniyle çağırmak (`DIM x AS Say = NEW Say()`, `PRINT x.Iki()`) native x64'te «MIR x64 … (native x64 (eski AST-x64 yalnız ara sürümde; AST, MIR, JS, WASM doğru)) |
| S-609 | 7548 | YAPILDI-DOGRULANDI | [G-NESNE-55] Eski AST-x64'te STRING döndüren bir STATIC metodun sonucu `PRINT` ile sayı olarak yazılır: `STATIC METHOD Selam(ad AS …` (eski AST-x64 (AST, MIR, native x64, JS doğru; WASM metin yazamaz)) |
| S-610 | 7557 | YAPILDI-DOGRULANDI | [G-NESNE-56] Bir STATIC metodun `BYREF` parametresi native x64'te programı çökertir: `STATIC METHOD Artir(BYREF n AS I32)` → `n = …` (native x64 (MIR: S-604, JS: S-602; WASM ve eski AST-x64 açık ret)) |
| S-611 | 7566 | YAPILDI-DOGRULANDI | [G-NESNE-57] Bir sınıfın bütün üyelerinin (yöntem, kurucu, yıkıcı, işleç, özellik erişimcisi, arayüz yöntemi) parametreleri ve … (tüm motorlar (derleme geçidi; altı yolda aynı ret)) |
| S-612 | 7575 | YAPILDI-DOGRULANDI | [G-YORDAM-13] Parametresi, işlevin ya da yöntemin KENDİ adını taşıyan rutin parametre değerini görmez: `FUNCTION Topla(topla AS …` (AST (ölçüm ikilisinde); MIR, native x64, JS, WASM (S-599'un ilk sürümünde, aynı turda düzeltildi)) |
| S-613 | 7584 | YAPILDI-DOGRULANDI | [G-NESNE-58] Boş bir nesne başvurusu (atanmamış sınıf değişkeni, ya da `NOTHING` yazılabilir olunca `NOTHING`) sınıf ya da arayüz … (MIR (AST, native x64, eski AST-x64, JS, WASM doğru)) |
| S-614 | 7593 | YAPILDI-DOGRULANDI | [G-WASM-28] WASM'da boş (atanmamış) bir nesne değişkeninden alan okumak ya da ona metot çağırmak hata ile durur, ama ileti yalnız … (WASM (öbür yollar ileti verir)) |
| S-615 | 7602 | YAPILDI-DOGRULANDI | [G-NESNE-59] `DELETE` yalnız düz bir değişken adı alırdı: bir nesnenin alanındaki alt nesneyi silmek (`DELETE c.ic`) ve sınıfın … (tüm motorlar (derleme geçidi; altı yolda aynı ret)) |
| S-616 | 7613 | YAPILDI-DOGRULANDI | [G-NESNE-60] Yıkıcının içinde, yıkılmakta olan nesneyi gösteren başka bir değişkeni `DELETE` etmek yıkıcıyı sonsuza dek yeniden … (altı yol (her biri başka biçimde; ölçüm ikilisinde AST ve eski AST-x64)) |
| S-617 | 7622 | YAPILDI-DOGRULANDI | [G-NESNE-61] Sınıf tipli elemanları olan dizi (`DIM arr(2) AS Ic`) altı yolda altı ayrı davranır; yalnız MIR çalışır (altı yol (her biri başka biçimde)) |
| S-618 | 7635 | YAPILDI-DOGRULANDI | Eski AST-x64'te işlevin sonuç yuvası (S-599) özyinelemeli çağrıyı dizi indeksi sanıyordu ve program başına değişken tablosundan bir girdi tüketiyordu (eski AST-x64; yalnız ara ikililer) |
| S-619 | 7644 | YAPILDI-DOGRULANDI | [G-NESNE-62] `NEW` argüman sayısı kurucunun parametre sayısıyla uyuşmadığında motorlar ayrışır (AST, MIR, native x64 (eski AST-x64, JS, WASM da farklı)) |
| S-620 | 7653 | KARAR-BEKLIYOR | [G-ARAC-8] Dondurulmuş sürüm paketindeki `tools/uxotcc_final_release/src/uxotcc.uxb` (UXOTCC'nin uXBasic Stage-0 bootstrap … (tools/uxotcc_final_release/src/uxotcc.uxb (altı yol)) |
| S-621 | 7662 | YAPILDI-DOGRULANDI | [G-DOSYA-11] Bir rutinde `OPEN` ile açılan dosya kanalı MIR yorumlayıcısında rutin dönünce kaybolur: `SUB Ac()` içinde `OPEN "x" …` (MIR (AST, native x64, eski AST-x64 doğru)) |
| S-622 | 7671 | YAPILDI-DOGRULANDI | [G-DOSYA-12] AST yorumlayıcısında `OPEN`un dosya adı yalnız metin sabiti olabilir: `OPEN ad FOR OUTPUT AS #1` (`ad` bir `STRING` … (AST (MIR, native x64, eski AST-x64 doğru)) |
| S-623 | 7680 | YAPILDI-DOGRULANDI | [G-DOSYA-13] Programın 255 dosya kanalının hepsi açıkken MIR yorumlayıcısı kendi kayıtlarını yazamaz (kullanıcı kanalları … (MIR (AST, native x64, eski AST-x64 doğru)) |
| S-624 | 7691 | YAPILDI-DOGRULANDI | [G-DIL-20] `TIMER` değeri motorlara göre farklı bir zaman başlangıcı ve tür kullanır: AST sistem açılışından beri saniye … (altı yol (AST/MIR ile native x64/eski AST-x64/JS farklı)) |
| S-625 | 7702 | ACIK | [G-DOSYA-14] Dosya kanalı numarası 1 … 255 dışındaysa motorlar ayrışır: `OPEN … AS #256`, `#0` ve `#-1` AST'de «OPEN failed (7001) … (MIR, native x64, eski AST-x64 (AST doğru)) |
| S-626 | 7918 | YAPILDI-DOGRULANDI | [G-DIL-21] Türkçe adın ASCII kodlaması kullanıcı adıyla çakışıyor |
| S-627 | 7925 | YAPILDI-DOGRULANDI | [G-TIP-33] Arayüz yöntemi sonucu genel FUNCTION dönüşünde yanlış türleniyor |
| S-628 | 7933 | YAPILDI-DOGRULANDI | [G-WASM-29] Karşılaştırmalar uXBasic TRUE maskesi -1 yerine 1 üretiyor; NOT bit terslemesi yerine sıfır sınaması yapıyor (WASM) |
| S-629 | 7944 | YAPILDI-DOGRULANDI | [G-NESNE-63] Çok boyutlu CLASS dizisinde AST iki temel örneği çalıştırırken MIR ve üretim yolları indexed field root expects one … (altı motor) |
| S-630 | 7966 | YAPILDI-DOGRULANDI | [G-METIN-7] Yerel x64 metin birleştirmesi embedded NUL baytını kaybediyor |
| S-631 | 7994 | ACIK-DENETIM-KANITI | Legacy AST-x64 VIRTUAL deyimi eksik |
| S-632 | 8009 | YAPILDI-DOGRULANDI | INCLUDE makro tablosu çağıran dosyadan kopuyor |
| S-633 | 8072 | ACIK | Native derleme Türkçe --out-root yolunda NASM nesne dosyasını açamıyor |
| S-634 | 8094 | YAPILDI-DOGRULANDI | INCDEC dizi/alan hedefi birden çok kez değerlendirilir |
| S-635 | 8115 | YAPILDI-DOGRULANDI | Legacy INCDEC sayısal dizi/alan aritmetiği tipini korumaz |
| S-636 | 8136 | YAPILDI-DOGRULANDI | MIR INCDEC eski F32 değeri ve TYPE alan işleminde tip metadatası eksik |
| S-637 | 8157 | YAPILDI-DOGRULANDI | MIR sınıf dizisi alanı INCDEC sonucu gerçek alana yazılmaz |
| S-638 | 8178 | YAPILDI-DOGRULANDI | PROPERTY SET gövdesindeki örtük VALUE parametresi semantik kapsamda yok |
| S-639 | 8201 | YAPILDI-DOGRULANDI | MIR-native TYPE dizisinin F32/F64 alanında tipli load/store dönüşümü eksik |
| S-640 | 8222 | YAPILDI-DOGRULANDI | MIR property çağrısında statik denetim alıcı tipini boşaltır |
| S-641 | 8244 | YAPILDI-DOGRULANDI | PROPERTY accessor dönüş/parametre tipi ve legacy kayan noktalı SET çağrı ABI'si eksik |
| S-642 | 8267 | YAPILDI-DOGRULANDI | AST→MIR kapsama tablosu gerçek aggregate/property yollarını eksik tanır |
| S-643 | 8290 | YAPILDI-DOGRULANDI | MIR kayan nokta seçimi bağlanmış örtük parametre tipini yok sayar |
| S-644 | 8311 | YAPILDI-DOGRULANDI | SET VALUE parametresi aynı adlı CLASS alanına yanlış bağlanır |
| S-645 | 8333 | YAPILDI-DOGRULANDI | AST bileşik alan ataması hedefi yeniden çözer |
| S-646 | 8354 | YAPILDI-DOGRULANDI | Legacy bileşik dizi/alan ataması indeksini tekrar çağırır ve RHS sırasını bozar |
| S-647 | 8375 | YAPILDI-DOGRULANDI | Legacy ortak dizi bileşik ataması kullanıcı beklemesinden önce eski değeri okur |
| S-648 | 8399 | YAPILDI-DOGRULANDI | JS/WASM TYPE dizisi alanı load/store bağlanmamış |
| S-649 | 8420 | YAPILDI-DOGRULANDI | MIR bileşik atama sonucu hedef dar tipe dönüştürülmüyor |
| S-650 | 8441 | YAPILDI-DOGRULANDI | Legacy aggregate RHS planı INCDEC yazısının üzerinden çağrı taşır |
| S-651 | 8460 | YAPILDI-DOGRULANDI | [G-DIL-22] `TIMER` birimli biçimleri (`TIMER("ms")`, `TIMER(başlangıç, bitiş, "s")`) yalnız AST'de çalışır; MIR argümanları yok sayar, native ve eski AST-x64 çöp verir (altı yol) |
| S-652 | 8468 | YAPILDI-DOGRULANDI | [G-KOLEKSIYON-8] `SETADD`, `SETREMOVE`, `SETCLEAR` ve `DICTSET` sonuç değerleri motorlara göre farklıdır (AST/MIR her zaman `-1`, native `1`, JS boyut/`1-0`/`0`) |
| S-653 | 8476 | YAPILDI-DOGRULANDI | [G-DIS-14] `uxffi.dll` 32 bit aralığında `0x40000000–0x7FFFFFFF` bandına düşen GERÇEK bir işaretçiyi (`VARPTR`, heap adresi) "işaretçi belirteci" sayar; geçerli `CALL(DLL, …)` `stale or invalid pointer handle token` ile düşer (MIR; AST aynı DLL'i kullanır) |
| S-654 | 8484 | KOPYA | [G-NESNE-64] Bir sınıf örneğini doğrudan yazdırmak (`PRINT nesne`) beş yolda beş farklı çıktı verir: AST sayı (`MAGIC TOSTRING` varsa `0`), MIR `OBJECT#0`, native adres, eski AST-x64 adres, JS `[object Object]` |
| S-655 | 8492 | YAPILDI-DOGRULANDI | [G-ARAC-9] Tam model koşusunda altı paket taban ikilisinde de düşer: iki WASM hücresi, `task_model`/`task_sync`/`exceptions_cross` eski AST-x64 sütunları ve `s219_rotate_width` WAT/WASM |
| S-656 | 8506 | YAPILDI-DOGRULANDI | Ortak runner varsayılan proje kökü üç üst dizine çıkıyor |
| S-657 | 8512 | YAPILDI-DOGRULANDI | Native STRING çağrı sonucu sonraki argümanın geçici metin halkasıyla bozuluyor |
| S-658 | 8520 | YAPILDI-DOGRULANDI | STRING saklama geçerli self-assignment için başarısızlık kodu döndürüyor |
| S-659 | 8526 | YAPILDI | Araçların genel süreç yolu sorgusu derleme/temizlik kontrolünü gereksiz yavaşlatıyor |
| S-660 | 8532 | YAPILDI-DOGRULANDI | Ortak koşucuda --temp-builds açıkken bile program.exe/DLL ve web çıktıları reports altında kalıyor |
| S-661 | 8538 | YAPILDI-DOGRULANDI | CLI ileti dili yardımcıları genişletilmiş listenin yalnız ilk64 argümanını okuyor |
| S-662 | 8543 | YAPILDI-DOGRULANDI | CLI ham argüman sınırını aşınca son bağımsız değişkenler sessizce düşürülüyor |
| S-663 | 8548 | YAPILDI-DOGRULANDI | .uxcli içinde sözcüğe bitişik # yorumundan sonra satırlar birleşiyor |
| S-664 | 8553 | YAPILDI-DOGRULANDI | İkili temizlik denetimi her olayda büyüyen kayıt dosyasını yeniden açıyor |
| S-665 | 8559 | YAPILDI-DOGRULANDI | Çalışan compiler'ın dizin koruması kullanılmayan bütün kardeş EXE'leri de koruyor |
| S-666 | 8565 | DEVAM | x86'e ait her şey emekli edilecek (AST yorumlayıcı ve AST-x64 KALIR): ölü x86 FFI kodu, 32 bit çalışma zamanı zinciri, hedef kabul listeleri, 32 bit derleme betikleri |
| S-667 | 8580 | YAPILDI-DOGRULANDI | Model D ortak STRING argümanı sonraki kullanıcı çağrısından önce kopyalanıyor |
| S-668 | 8588 | YAPILDI-DOGRULANDI | MIR sıralama geçişi saf STRING builtin çağrısını kullanıcı çağrısı bariyeri sayıyor |
| S-669 | 8602 | YAPILDI-DOGRULANDI | [G-ONISLEM-11] `%%NEXTMETA` ve `%%UNTILMETA` kanonik listede ama hiçbir döngüyü kapatmıyor (`PREPROCESSOR_FOR_NOT_CLOSED` / `PREPROCESSOR_REPEAT_NOT_CLOSED`) |
| S-670 | 8611 | YAPILDI-DOGRULANDI | [G-ONISLEM-21] `%%BREAK` / `%%CONTINUE` `%%IF` içinde koşula bakmadan çalışır: koşullu kullanımda döngüyü ilk turda bitirir |
| S-671 | 8619 | YAPILDI-DOGRULANDI | [G-ONISLEM-15] `%%PP A/B` küme seçimi kuralı ve kalıntıları kaldırıldı: tek ortak komut uzayı, görevsiz komut yok |
| S-672 | 8634 | YAPILDI-DOGRULANDI | [G-ONISLEM-22] Önişlemcide 64 yönerge "KAYIT" durumunda: kabul edilir ve kaydedilir ama çıktıyı değiştirmez (görevi olmayan komut kümesi) |
| S-673 | 8595 | YAPILDI-DOGRULANDI | MIR doğrulama JSON yazıcısı eksik/geçersiz üst dizinde ham FreeBASIC hatasıyla çıkıyor |
| S-674 | 8627 | YAPILDI-DOGRULANDI | Çağrılan yordam çağıranın aynı adlı yerel STRING deposuna erişiyor |
| S-675 | 8642 | YAPILDI-DOGRULANDI | [G-HATA-15] Eski AST-x64 `ab_testi_karari` örneğinde derleme nedeni söylemeden durur: `ERROR: x64 build basarisiz:` (boş ileti) |
| S-676 | 8648 | YAPILDI-DOGRULANDI | Consolidation koşucusu geçici modda probe DLL'sini raporda ve üretilen test kaynağını TEMP'te tutuyor |
| S-677 | 8654 | YAPILDI-DOGRULANDI | OutputPath özel compiler hedefi yorumlayıcı uxffi/libffi bağımlılıklarını paketlemiyor |
| S-678 | 8660 | YAPILDI-DOGRULANDI | Loader/diagnostic kabulü seçilmiş runtime paketini kullanmıyor |
| S-679 | 8665 | YAPILDI-DOGRULANDI | Bir paket throw verdiğinde bütün model koşusu raporsuz kesiliyor |
| S-680 | 8670 | YAPILDI-DOGRULANDI | Diagnostic koşucusu test kaynaklarını ve yardımcı EXE/object dosyalarını rapora bırakıyor |
| S-681 | 8674 | YAPILDI-DOGRULANDI | STRING aggregate güncellemesi hedefi iki kez çözüyor ve ortak RMW kilidini atlıyor |
| S-682 | 8680 | YAPILDI-DOGRULANDI | TYPE dizisinin STRING alanı MIR-x64/JS/WASM üreticilerinde eksik |
| S-683 | 8686 | YAPILDI-DOGRULANDI | Boş STRING dizi elemanları AST/MIR/JS'de sayısal0 başlatılıyor |
| S-684 | 8692 | YAPILDI-DOGRULANDI | [G-HATA-16] Eski AST-x64: yordam adı bir NASM önek sözcüğüyse (`Rep`, `Repe`, `Lock`, `Bnd`, `A32`) assembler `expression syntax error` verir |
| S-685 | 8701 | YAPILDI-DOGRULANDI | Özel compiler paketi kütüphane DLL kapanışını taşımıyor; temiz CWD'de host/native yükleme düşüyor |
| S-686 | 8707 | YAPILDI-DOGRULANDI | [G-HEDEF-27] x86 emekli olduğu hâlde `--emit-x86`, `--target-x86` ve `--target x86\|win32\|…` sessizce kabul ediliyordu; `bld --target x86` x64 EXE üretiyordu |
| S-687 | 8713 | YAPILDI | Kılavuz 2.3: derleme komutları ve giriş kaynağı var olmayan `compiler/wrappers/uxb_main_wrapper.bas` yolunu gösteriyordu |
| S-688 | 8719 | YAPILDI-DOGRULANDI | Adim13 native backend hattı (`UXBBackendRunPipeline` ve bağlı dosyalar) hiçbir yerden çağrılmıyor |
| S-689 | 8725 | YAPILDI-DOGRULANDI | `CATCH` gövdesinde kullanıcı rutini çağrısı ya da `CATCH` içinden `RETURN`, yakalanmış istisnayı "yakalanmamış"a çevirir (MIR, MIR-x64, JS, WASM) |
| S-690 | 8732 | YAPILDI-DOGRULANDI | Bekleyen istisna varken `FINALLY` içinde kullanıcı rutini çağrısı `FINALLY`'nin kalanını atlar (MIR, MIR-x64, JS, WASM) |
| S-691 | 8739 | YAPILDI-DOGRULANDI | Kayan nokta sıfıra bölme: AST ve MIR hata verir, MIR-x64, eski AST-x64, JS ve WASM `inf` yazar |
| S-692 | 77 | DEVAM | S-030 eski AST-x64 Model D kapısı ve STATIC başlangıç kilidi gerçek görev havuzuyla çelişiyor |
| S-693 | 65 | YAPILDI-DOGRULANDI | AST ATOMIC CAS alıcısını argüman yan etkilerinden önce okuyor |
| S-694 | 71 | YAPILDI-DOGRULANDI | Native PRINT bağlamı görev yerine OS thread'e bağlı, legacy PRINT CONSOLE kilidini atlıyor |
| S-695 | 59 | YAPILDI-DOGRULANDI | Eski AST-x64 RND/RANDOMIZE ortak görev PRNG'si yerine C rand/srand kullanıyor |
| S-696 | 47 | YAPILDI-DOGRULANDI | Eski AST-x64 görevlerinde FILE yardımcılarının ortak geçici yuvaları ve sayı metni yarışıyor |
| S-697 | 53 | YAPILDI-DOGRULANDI | Eski AST-x64 görev alt rutininden THROW bütün süreci bitiriyor |
| S-698 | 41 | YAPILDI-DOGRULANDI | Görevin yerel LIST gövdesi eski AST-x64'te başlatılmıyor ve LISTADD/LISTLEN çözülemiyor |
| S-699 | 35 | YAPILDI-DOGRULANDI | Ortak STRING ifadesi PRINT/koşul/RETURN tüketiminde Model D çağrı sırasını atlıyor |
| S-700 | 29 | YAPILDI-DOGRULANDI | Eski AST-x64 STRING RETURN değeri FINALLY içindeki geçici metin halkasında eziliyor |
| S-701 | 23 | YAPILDI-DOGRULANDI | Eski AST-x64 konsol yardımcıları gerçek etki yerine RET veya sıfır döndürüyor |
| S-702 | 17 | YAPILDI-DOGRULANDI | Başka namespace'in yordam dönüş tipi yerleşik çağrıya sızıyor |
| S-703 | 10 | YAPILDI-DOGRULANDI | Belge indeks aracı Word sahiplik kilit kaydını DOCX sanıp bütün güncellemeyi durduruyor |
| S-704 | 3 | YAPILDI-DOGRULANDI | Özel compiler/izole CWD konumunda F80/F128 import library ve DLL çözümü yanlış kökü arıyor |
| S-705 | 8747 | KARAR-BEKLIYOR | Yerleşik adlı kullanıcı işlevi (`NAMESPACE S … Left`): `USING` ile açıldığında ve sarmalayıcı içinde yalın çağrıda altı yol dağılıyor; `OF SHADOW` ve `BUILTIN.` yok (tüm yollar) |
| S-706 | 8761 | YAPILDI | DECLARE politikası: Mete'nin "altı yordam türü için zorunlu ön bildirim" isteği ile 28 Ekim'de kayıtlı "DECLARE isteğe bağlı" kararı çelişiyor; görev ailesinde DECLARE sözdizimi yok |
| S-707 | 8777 | ACIK | Kılavuz paketi (`docs/uXBasic_Kullanma_Kilavuzu_Kisim2…5*.md`): canlı derleyiciyle çelişen dört anlatım |
| S-708 | 8785 | ACIK | `docs/` algoritma ve laboratuvar paketi (28 algoritma + 36 laboratuvar programı + 13 başlık): canlı derleyicide 64/64 DERLENMEZ |
| S-709 | 8795 | YAPILDI-DOGRULANDI | Eski AST-x64 görev hata tanısı kanonik ad yerine küçük harfli lexer adını yayımlıyor |
| S-710 | 8800 | YAPILDI-DOGRULANDI | İlk yama paketindeki EXIT SUB/FUNCTION yüzeyi ve rutin çıkışı temizliği |
| S-711 | 8806 | YAPILDI-DOGRULANDI | Sıradan yordam-yerel DIM dizisi MIR local metadata’dan düşüyor; recursive native/JS/WASM paylaşımı |
| S-712 | 8812 | YAPILDI-DOGRULANDI | Değersiz FUNCTION RETURN gerçek tipli sonuç yerine __result__/sayısal0 okuyor |
| S-713 | 8818 | YAPILDI-DOGRULANDI | Legacy dinamik diziyle aynı adlı T[] parametre yuvası inline descriptor sanılıyor |
| S-714 | 8824 | ACIK | `USING` ile açılan iki namespace'te aynı adlı, farklı parametre sayılı işlevler: arite aşırı yüklemesi hiçbir yolda doğru çalışmıyor; MIR ve JS sessizce YANLIŞ sonuç veriyor |
| S-715 | 8838 | ACIK | AST yorumlayıcı: `NAMESPACE A` içindeki yalın işlev çağrısı, kendi namespace'i yerine üst düzeydeki `USING B`'nin aynı adlı işlevine gidiyor (MIR, MIR-x64, JS, WASM kendi namespace'ine gider) |
| S-716 | 8853 | YAPILDI-DOGRULANDI | CSRLIN/POS güncel konsol konumu; LOCATE/CLS ve PRINT bölgelerinin aynı durumu kullanması |
| S-717 | 8860 | YAPILDI-DOGRULANDI | Ham stdout kabul koşucusu tek CR karakterini veri okunurken LF'ye dönüştürüyor |
| S-718 | 8867 | ACIK | Bayat test: `tests/adim36_full_surface/positive/68_adim43_plain_include.uxb` (ve `tests/enum_tests/...` kopyası) var olmayan `ADIM42_ADD` işlevini çağırıyor; beklenen çıktı dosyası da koşucu betiği de yok |
| S-719 | 8875 | YAPILDI-DOGRULANDI | Native STRING uzunluk kaydı ile byte kopyası arasında sahipli verinin bırakılabilmesi |
| S-720 | 8880 | YAPILDI-DOGRULANDI | Ayrılmamış legacy scalar dizi üst=-1 aralığı unsigned karşılaştırmada geçerli sanılıyor |
| S-721 | 8885 | YAPILDI-DOGRULANDI | TUR10 DIM işareti denetiminde And ile boundsNode=-1 dizi erişimi |
| S-722 | 8895 | YAPILDI-DOGRULANDI | AST-x64 DIM STRING başlangıcında ortak kaynak tüketimi çağrı/snapshot planını atlıyor |
| S-723 | 8903 | YAPILDI-DOGRULANDI | Legacy STRING owner frame ve tekrar DIM pointer kaybı |
| S-724 | 8907 | YAPILDI-DOGRULANDI | JSON raporunda NUL/kontrol byte kaybı veya geçersiz JSON |
| S-725 | 8911 | YAPILDI-DOGRULANDI | Başarısız compiler girişimi eski PASS raporunu yerinde bırakıyor |
| S-726 | 8916 | YAPILDI-DOGRULANDI | Başarısız ifade STRING geçicileri ve nested native iptal yayılımı |
| S-727 | 8924 | YAPILDI-DOGRULANDI | Native catch reserved VALUE_TEXT görünümünde gerçek STRING payload paritesi |
| S-728 | 8932 | YAPILDI-DOGRULANDI | Owned STRING dizi/TYPE frame ve tekrarlı DIM sahipliği |
| S-729 | 8938 | YAPILDI-DOGRULANDI | REDIM taşınan STRING owner adresi, boş DIM pointer kaybı ve allocator sınırı |
| S-730 | 8957 | YAPILDI-DOGRULANDI | S-030/A3: metinsiz yerel dizi bloğu rutin çıkışında bırakılmıyor |
| S-731 | 8972 | ACIK | AST düğüm türü ve MIR opcode kimlikleri metin; altı motorda tek sayısal kayıt tablosu yok (M2'nin aracı) |
| S-732 | 8984 | YAPILDI-DOGRULANDI | CATCH değişkenleri (`CATCH hata` bayrağı ve on `__ERR_*`) MIR tabanlı dört motorda yok; native motor çöp bellek okuyor (S-727'nin kökü) |
| S-733 | 8992 | YAPILDI-DOGRULANDI | WASM sayısal THROW değeri reddediliyor (`UXB_WASM_NUMERIC_EXCEPTION_UNSUPPORTED`); altı motor paritesi eksik |
| S-734 | 8997 | YAPILDI | Native istisna durumu görev anahtarı yerine yalnız iş parçacığı başına (iç içe bekleyen işçi) |
| S-735 | 9007 | YAPILDI-DOGRULANDI | S-030/A3: çalışan görev iptali kullanıcı FINALLY bloklarını atlıyor |
| S-736 | 9012 | YAPILDI-DOGRULANDI | JS `VAL(metin)` sayısal öneki okumuyor: `VAL("ic")` NaN, `VAL("12abc")` NaN |
| S-737 | 9017 | YAPILDI | `VAL("&H1F")` radix önekleri JS ve WASM'da 0 / NaN; AST/MIR 31 |
| S-738 | 9025 | YAPILDI | `CDBL`/`CINT`/`CLNG` metin argümanını sessizce kabul ediyor; altı motor altı farklı sonuç veriyor |
| S-739 | 9032 | YAPILDI | `ABS/SIN/COS/TAN/ATN/LOG/EXP/SQR/SQRT/SGN` metin argümanını sessizce kabul ediyor (NUMERIC:1 ilkesi uygulanmıyor); altı motor dört ayrı sonuç veriyor |
| S-740 | 9040 | KARAR-BEKLIYOR | Ondalık (F64) değerli DIM sınırı altı motorda farklı: native x64 çalışma hatası/BUILDFAIL, eski AST-x64 hata ya da 0, MIR yuvarlar ↔ AST kesme, JS çalışma hatası |
| S-741 | 9047 | YAPILDI | `SGN(ondalık ifade)` yanlış: eski AST-x64'te ifade/VAL, native x64'te F32; ham IEEE bitleri tamsayı işaret yardımcısına gidiyordu |
| S-742 | 9053 | YAPILDI-DOGRULANDI | Alan ilk değeri (`TYPE/STRUCT/CLASS` alanı `ad AS T = sabit`) dilde yoktu; ayrıştırıcı yanıltıcı "field identifier expected" veriyordu |
| S-743 | 9059 | YAPILDI-DOGRULANDI | MIR: çok boyutlu kayıt dizisinin öğe alanı (`m(i, j).x`) derlenmiyordu ("indexed field root expects one index") |
| S-744 | 9063 | YAPILDI-DOGRULANDI | Kayıt alanı ENUM/BOOLEAN tipinde: MIR tabanlı yollar yaprağı kurmuyor (MIR-x64 "unknown operand P.R") |
| S-745 | 9068 | YAPILDI-DOGRULANDI | Eski AST-x64: dinamik (REDIM'li) kayıt dizisi düz dizi yoluna düşüp yanlış değer ve çıkışta page fault veriyordu |
| S-746 | 9072 | ACIK | JS ve WASM: `CATCH e AS ERROR` alanları (`e.Code`, `e.Message`, `e.Name`) çalışmıyor |
| S-747 | 9077 | YAPILDI-DOGRULANDI | Gömülü çalışma zamanı üreticileri eski kaynakla yeni gömülü dosyanın üzerine sessizce yazabiliyordu |
