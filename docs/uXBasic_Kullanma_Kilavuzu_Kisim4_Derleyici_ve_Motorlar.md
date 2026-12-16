# uXBasic Kullanma Kılavuzu

## Kısım 4 — Derleyici ve Motorlar

Bu kısım, Kısım 2 ve Kısım 2 Devam'da tanıdığınız dilin, Kısım 3'te tanıdığınız kütüphanelerin **altındaki** dünyayı açıyor: derleyicinin kendisi. Şimdiye kadar siz dilin kullanıcısıydınız; bu kısımda dilin fabrikasına giriyor, bir kaynak dosyanın derleyicinin içinde hangi kapılardan geçtiğini, her kapının neyi kabul edip neyi geri çevirdiğini, beş çıkış hedefinin (x64, JS, WAT, WASM, tarayıcı) her birinin hangi sözleşmeyle çalıştığını ve tanı — yani hata — sisteminin üç kimlik katmanını tek tek öğreniyoruz. Amacımız şudur: bu kısmı bitiren okuyucu, bir derleme komutu yazdığında ne olacağını tahmin etmek yerine **bilmelidir**; "neden çalışmadı?" sorusunun yanıtını kaynak koda bakmadan önce bu kitapta bulmalıdır.

Bu kısım ayrıca kitabın en pratik bölümüdür. Burada öğrenecekleriniz günlük işinizi doğrudan hızlandırır: hangi fiille neyi derlersiniz, hangi anahtar hangi dosyayı nereye yazar, hangi çıkış kodu hangi hatayı haber verir, `TRY/CATCH`'in değişkenine gerçekte ne düşer, hata mesajının köşeli parantezli numarası ne anlatır. Derleyici kılavuzunu okumak, Araba kullanmayı öğrenmekten farklı değildir: motorun nasıl çalıştığını bilen sürücü, yolda bozulan şeyi de bilir.

Bu kısımdaki bölümler şu düzende ilerler:

| Bölüm | Konu |
|---|---|
| 29 | Derleyici Boru Hattı: Bir Programın Yolculuğu |
| 30 | Komut Satırı: Fiiller |
| 31 | Komut Satırı: Anahtarlar |
| 32 | Çıkış Kodları |
| 33 | Dosya Türleri ve Çıktı Düzeni |
| 34 | Hedefler ve Motorlar: Beş Kapı, Altı Motor |
| 35 | MIR: Ortak Yürütme Sözleşmesi |
| 36 | x64 Yerli Derleme |
| 37 | JS Hedefi ve Host Sözleşmesi |
| 38 | WASM Hedefi: Doğrusal Bellek |
| 39 | Tarayıcı Paketi ve Web Manifest |
| 40 | Tanı Sistemi: Üç Kimlik Katmanı |
| 41 | Çalışma Anı Hata Modeli: TRY/CATCH'ın İçyüzü |
| 42 | Hata Mesajı Sözlüğü, i18n ve Günlükler |

### Okuma kuralları

Komut satırı yazımları kitap boyunca şu biçimde verilir:

```text
uxbasic <fiil> [anahtarlar] <kaynak.dosya>
```

Burada `uxbasic`, derleyici yürütülebilir dosyanızın yerini tutan kısaltmadır; kaynaktan derlediğinizde bu dosya `uxb\build\uxb_main_64.exe` adıyla üretilir. Anahtarlar iki biçimde yazılabilir: `--anahtar değer` veya `--anahtar=değer` — ikisi de aynıdır. Köşeli parantez içindekiler seçimlidir; dikey çubuk `|` "şunlardan biri" demektir. Bir anahtarın aldığı değer kümesi tabloda "Değerler" sütununda sıralanır; tabloda "Varsayılan" sütunu boş olan anahtarların etkisi bayrak etkidir: yazıldığında açılır, yazılmadığında kapalı kalır.

Kod örneklerinde üç tür blok görürsünüz: `basic` blokları uXBasic kaynak kodudur, `text` blokları komut satırı veya çıktıdır, `json` blokları derleyicinin ürettiği rapor dosyalarıdır. Bölüm 30 ve 31'deki her fiilin ve anahtarın davranışı, derleyicinin kendi yardım metni ve kayıt defteri ile karşılaştırılarak doğrulanmıştır; bir yerde bu kitapla yardım metni farklı söz söylerse, kitabı esas alın — tuzaklar ayrıca "Dikkat" kutularıyla işaretlenmiştir.

---

# Bölüm 29 — Derleyici Boru Hattı: Bir Programın Yolculuğu

## 29.1 On üç kapılı fabrika

Bir uXBasic kaynak dosyası derleyiciye girdiğinde, on üç sıralı kapıdan geçer. Her kapı bir öncekinin çıktısını alır, kendi işini yapar ve sonucu bir sonrakine teslim eder. Bu düzende istisna yoktur: web hedefi bile önce aynı yolu yürür, yalnızca sonunda kendi kapısına sapar. Aşağıdaki tablo tüm hattı baştan sona verir; sağdaki sütun, o aşamanın diske bıraktığı izlenebilir ürünü gösterir.

| # | Aşama | Girdi | Çıktı | Diskte gördüğünüz |
|---|---|---|---|---|
| 0 | CLI | komut satırı | fiil + genişletilmiş anahtarlar | — |
| 1 | SOURCE_LOAD | kaynak yol | kaynak metni | — |
| 2 | PREPROCESSOR | kaynak metni | genişletilmiş kaynak + manifest | `--preprocessed-out` ile yazılabilir |
| 3 | LEXER | genişletilmiş kaynak | token dizisi | `--tokens-json-out` |
| 4 | PARSER | token dizisi | AST | `--parser-ast-json-out` |
| 5 | SEMANTIC | AST | doğrulanmış AST + tip/yerleşim | `--semantic-diagnostics-json-out` |
| 6 | Raporlar | AST | AST/HIR envanterleri | `--ast-json-out`, `--hir-json-out` |
| 7 | MIR_BUILD | AST | semantic MIR + kanonik MIR | `--mir-full-json-out`, `--semantic-mir-json-out` |
| 8 | X64 policy | MIR | üretim yolu kararı (MIR/AST) | `--x64-codegen-policy-json-out` |
| 9 | WEB pipeline | doğrulanmış MIR | JS/WAT/WASM/browser ürünleri | `--js-out`, `--wat-out`, `--wasm-out` |
| 10 | INTERPRETER | AST veya kanonik MIR | program çıktısı | `--ast-stdout-out`, `--mir-stdout-out` |
| 11 | INTEROP | kaynak | INCLUDE/IMPORT çözümü, FFI ürünleri | `import/` alt kümesi |
| 12 | X64_EMIT/BUILD | MIR veya AST | ASM → OBJ → EXE | `--emit-x64-nasm-out`, `--build-x64-out` |
| 13 | Raporlar/kapılar | her şey | çalışma raporu, birleşik tanılar | `--run-report-json-out`, `--all-diagnostics-json-out` |

Bu tabloyu ezberlemek zorunda değilsiniz; ama yapısını kavrayın, çünkü kitabın geri kalanındaki her konu bu tablonun bir satırına denk düşer: ön işlemci Kısım 2 Devam'daki D.2 bölümünde, lexer ve parser tanıları 40. bölümde, MIR 35. bölümde, hedefler 34. ve 36-39. bölümlerdedir.

Aşamaların her biri çalışırken katman olayı (layer event) üretir: `BEGIN|KATMAN|...` ile açılır, `END|KATMAN|durum|detay` ile kapanır. Bu olaylar `layer_events.log` dosyasına yazılır ve biçimi sabittir: ayraçlar dikey çubuktur, ilk alan olay türüdür. Bir derlemeyi "nerede durdu?" sorusuyla incelerken önce bu günlüğe, sonra 32. bölümdeki çıkış koduna bakarsınız.

## 29.2 Aynı program, üç yolculuk

Aynı kaynak dosya, verdiğiniz anahtarlara göre üç farklı yolculuk yapar. Üçünü de görmek, hattın içgüdüsel olarak yerleşmesini sağlar. Şu programı ele alalım:

```basic
CONST CARPAN = 7
DIM i AS I32
DIM toplam AS I64 = 0
FOR i = 1 TO 10
    toplam = toplam + i * CARPAN
NEXT i
PRINT "Toplam: "; toplam
```

Birinci yolculuk, **çalıştırmak**tır. Fiil `run`, derleyiciye `--execmem` anahtarını ekler; hattın 12 numaralı kapısı (x64 üretimi) atlanır, program doğrudan yorumlayıcıda yaşar:

```text
uxbasic run toplam.uxb
Toplam: 385
```

Yorumlayıcının kendisinin iki motoru vardır: AST yorumlayıcı ve MIR yorumlayıcı. `--interpreter-backend` anahtarıyla seçilir; `BOTH` verirseniz ikisi de çalışır, çıktılar karşılaştırılır ve uyuşmazlık 25 numaralı çıkış koduyla bildirilir. Bu, programınızın iki motor arasında aynı davrandığını kanıtlamanın en pratik yoludur:

```text
uxbasic run toplam.uxb --interpreter-backend BOTH
Toplam: 385
```

İkinci yolculuk, **yerli EXE üretmek**tir. Fiil `bld`, hattı sonuna dek yürütür: semantic geçer, MIR kurulur ve doğrulanır, NASM metni yazılır, `nasm` çağrılır, bağlayıcı EXE'yi verir:

```text
uxbasic bld toplam.uxb --build-x64-out dist
dist\program.exe
Toplam: 385
```

Üçüncü yolculuk, **web'e göndermek**tir. Fiil `jsw`, doğrulanmış MIR'den JavaScript üretir:

```text
uxbasic jsw toplam.uxb
build\<run_id>\web\js\output.js
```

Üç yolculuğun ortak paydasına dikkat edin: hiçbirinde kaynak dosya doğrudan motora verilmez. Her yol önce aynı ön işlemciden, aynı lexer'dan, aynı parser'dan, aynı semantic kapılarından geçer. Dilin "tek otorite zinciri" bu ortak paydadan gelir: sözdiziminin otoritesi AST'dir, tiplerin otoritesi semantic'tir ve hedef ne olursa olsun, yürütme sözleşmesi kanonik MIR'dir. Bu yüzden aynı program beş motorda aynı değeri, aynı hatayı verir; bu sözleşmenin ayrıntısı 34. bölümde açılır.

## 29.3 Fail-close ilkesi: kapalı kapı sessiz kapanmaz

Hattın en önemli yönetişim kuralı **fail-close** ilkesidir: desteklenmeyen bir şey, sessizce atlanmaz; ya açık hata üretilir ya da açıkça tanımlanmış bir çalışma anı çağrısına devredilir. Bu ilkenin göründüğü başlıca yerler şunlardır:

| Kural | Ne demek | Sonucu |
|---|---|---|
| Web hedefi yalnız doğrulanmış MIR'den beslenir | JS/WAT/WASM/tarayıcı üretimi, MIR doğrulaması geçmeden başlamaz; AST'den web'e düşüş yasaktır | `--codegen-source AST` ile web hedefi istenirse derleme 2 numarayla durur |
| Yerel-yüzey taraması | DLL çağrıları, INLINE ASM, FFI gibi yalnız yerli hedefte yaşayan yüzeyler JS/WASM'de derlemede yakalanır | Derleme hatası `NATIVE_ONLY` sınıfından gelir (34. bölümde tablo) |
| MIR doğrulayıcısı | Tipi bilinmeyen, yerleşimi olmayan veya fail-closed opkod taşıyan MIR yürütülemez | Derleme MIR_BUILD kapısında durur |
| LIBTYPE sağlayıcı kapısı | Kütüphane tipinin hedef için sağlayıcısı kayıtlı değilse derleme durur | `UXB_LIBTYPE_PROVIDER_UNAVAILABLE` |

Bu tabloyu okuyan okuyucu şunu hatırlasın: uXBasic'te "başka motorda sessizce farklı davrandı" cümlesi kurmak zordur, çünkü sessizlik tasarım gereği yoktur. Bir davranış farkı görüyorsanız, farkı görünür kılan bir tanı da vardır; 40-42. bölümler o tanıları okumayı öğretir.

## 29.4 Derleme kültürü: küçük kapılar, büyük dosyalar

Kısım 2 Devam'da ön işlemcinin 125 kanonik komutunu görmüştünüz; burada onun hattaki yerini özetleyelim. Ön işlemci, lexer'dan **önce** çalışır ve kaynak metni üç şeyle terk eder: genişletilmiş kaynak, koşullu derleme kararları ve bir web manifest'i (B kümesi kullanıldıysa). Bu sıralamanın sizin için iki pratik sonucu vardır. Birincisi: `%%` komutlarının ürettiği satırlar lexer'a girdiğinde artık sıradan kaynak kabul edilir; lexer'ın tanıdığı her kural onlar için de geçerlidir. İkincisi: `--preprocessed-out` anahtarı size genişletilmiş kaynağı diske verir; makrolarınızın neye genişlediğini görmek istediğinizde debugger'a değil, bu dosyaya bakarsınız:

```text
uxbasic run sablon.uxb --preprocessed-out genis.uxb
```

Aynı kültür token düzeyinde de geçerlidir: `--debug-token-dump` anahtarı, lexer'ın ürettiği token akışını `logs/token_dump.txt` dosyasına döker. Kısım 2 Devam'daki D.1 bölümünde öğrendiğiniz kelime dağarcığı kurallarının (türkçe harf yasağı, `""` kaçışı, sayı ön ekleri) programınızda nasıl uygulandığını görmek istediğinizde, ilk adresiniz bu dökümdür. Derleyici kılavuzunun altın kuralı şudur: **aradaki her katmanın çıktısını diske alabilirsiniz; bir hata gördüğünüzde, hatayı hangi katmanın ürettiğini katman çıktılarından okursunuz.** Bu, tahmin yerine gözlem demektir ve bu kitabın bütün yöntemi zaten gözlem demektir.

---
# Bölüm 30 — Komut Satırı: Fiiller

## 30.1 Fiil nedir, ne yapmaz?

Derleyicinin komut satırı ilk argüman olarak bir **fiil** (verb) kabul eder. Fiil, "bu derlemeden ne istiyorum?" sorusunun tek kelimelik yanıtıdır: `run` çalıştır, `bld` EXE üret, `mir` ara dili kur ve doğrula. Fiil yazmazsanız derleyici bunu yardım istemek olarak okur; argümansız çağrı ile `uxbasic hlp` aynı sonucu verir. Fiilin arkasına anahtarlar ve kaynak dosyası yazılır; bazı fiiller kendi anahtarlarını kendisi ekler — örneğin `run` fiili `--execmem`'i sizin yerinize yazar, `x64` fiili MIR üretim yolunu zorunlu kılar.

Yirmi bir fiilin tamamı aşağıdaki tablodadır. "Eklediği anahtarlar" sütunu, fiilin sizin yerinize yazarak hataya kapattığı anahtarları gösterir: bu yüzden aynı işi fiille yapmak, anahtarları elle yazmaktan hem kısa hem güvenlidir. Yardım alias'ları dikkat çekicidir: `help`, `yardim` ve `?` hepsi `hlp`'ye; `version` ve `surum` hepsi `ver`'e çözülür — Türkçe adlar birinci sınıf vatandaştır.

| Fiil | Yaptığı iş | Eklediği anahtarlar |
|---|---|---|
| `hlp` | yardım metnini basar, 0 ile çıkar | `--help` |
| `ver` | sürüm satırını basar, 0 ile çıkar | `--version` |
| `lex` | kaynak token'lara ayrılır, döküm alır | `--debug-token-dump`, `--token-json-out` |
| `par` | kaynak ayıştırılır (parser çalışır) | `--parser-json-out` |
| `ast` | AST sözleşme denetimi | `--ast-contract-check`, `--ast-json-out` |
| `sem` | semantic geçişi çalışır | `--semantic`, `--semantic-json-out` |
| `hir` | semantic + HIR envanteri | `--semantic`, `--hir-json-out` |
| `mir` | MIR kurulur ve doğrulanır | `--mir-verify`, `--codegen-source MIR`, `--mir-full-json-out` |
| `int` | AST yorumlayıcısıyla çalıştırır | `--execmem` (backend verilmediyse AST) |
| `run` | programı çalıştırır | `--execmem` |
| `x64` | NASM üretimi (MIR yolu) | `--emit-x64-nasm`, `--codegen-source MIR`, `--x64-mode` (varsayılan MIR) |
| `jsw` | JS hedefi üretimi | `--emit-js`, `--target-js` |
| `wat` | WAT hedefi üretimi | `--emit-wat`, `--target-wat` |
| `bld` | tam EXE hattı (asm→obj→exe) | `--build-x64`, `--build-x64-out`, `--x64-mode` (varsayılan MIR) |
| `chk` | toplu doğrulama kapısı | `--validate-all`, `--mir-verify`, `--ast-contract-check` |
| `mtx` | beş yüzey matrisi JSON'u üretir | `--emit-surface-matrices` |
| `fmt` | rota kaydı fiili | `--format-check` |
| `map` | rota kaydı fiili (kaynak eşleme) | `--source-map`, `--source-map-json-out` |
| `doc` | rota kaydı fiili (dok üretimi) | `--doc`, `--doc-json-out` |
| `rel` | rota kaydı fiili (sürüm kapısı) | `--release-gate`, `--release-json-out` |
| `x86` | **hata verir**: hedef emekli edildi | `CLI_TARGET_RETIRED` mesajı |

Son satır bir kural örneğidir: emekli bir hedefe fiille istek göndermek, sessizce yutulmaz; derleyici `CLI_TARGET_RETIRED` ile açıkça yanıtlar. Bu, 29.3'teki fail-close ilkesinin komut satırındaki yüzüdür.

## 30.2 Fiil sözdizimi şablonları

Her fiilin en sık kullanılan üç yazımını kalıp halinde veriyoruz; bunları ezberlemek yerine kendi iş akışınıza göre altı-şerit kart yapın:

```text
uxbasic run oyun.uxb
uxbasic run oyun.uxb --interpreter-backend MIR
uxbasic run oyun.uxb --interpreter-backend BOTH --max-steps 1000000
```

```text
uxbasic bld oyun.uxb
uxbasic bld oyun.uxb --build-x64-out c:\projeler\oyun\bin
uxbasic bld oyun.uxb --x64-mode BOTH
```

```text
uxbasic jsw oyun.uxb
uxbasic wat oyun.uxb --wat-out web\output.wat
uxbasic x64 oyun.uxb --emit-x64-nasm-out asm\output.asm
```

`int` fiilinin `run`'dan farkı incedir ve bilinmesi gerekir: `int`, yorumlayıcı backend'i açıkça verilmediğinde **AST yorumlayıcısına kilitlenir**. `run` ise backend'i sizin `--interpreter-backend` seçiminize bırakır. Yani `run oyun.uxb --interpreter-backend MIR` ile `int oyun.uxb --interpreter-backend MIR` aynıdır; ama `int oyun.uxb` her zaman AST motorunu kullanır. Hangi motoru kullandığınızı kuşkulanıyorsanız, `--ast-exec-result-json-out` ve `--mir-exec-result-json-out` raporları hangi zarfın dolduğunu söyler.

## 30.3 Yanıt dosyası: @ ile toplu anahtarlar

Uzun derleme komutları tekrar ediliyorsa, anahtarları bir metin dosyasına yazıp `@` işaretiyle derleyiciye verebilirsiniz. Dosya uzantısı denetlenmez; herhangi bir metin dosyası geçerlidir. Kurallar şunlardır: her satır bir ya da birden çok anahtar taşıyabilir; `#` ile başlayan satırlar yorumdur; tırnak içinde boşluklu yollar verilebilir; `@` en fazla sekiz derinlikte iç içe açılabilir.

```text
uxbasic @derle.uxcli oyun.uxb
```

`derle.uxcli` dosyasının içeriği şöyle olabilir:

```text
# üretim derlemesi profili
--execmem
--message-lang tr
--error-limit 50
--all-diagnostics-json-out build\tani.json
--error-log-out build\hatalar.log
```

Yanıt dosyasının değeri şudur: ekibinizin her üyesi aynı anahtar kümesini tek dosyadan paylaşır; "bende çalıştı, sende çalışmadı" sorusunun cevabı dosya karşılaştırmasına iner. Dikkat edilecek tek nokta, `@` işaretinin yalnız anahtar taşımak zorunda olmamasıdır — kaynak dosyasını da yanıt dosyasına yazabilirsiniz; derleyici komut satırını ve dosyayı tek akışta birleştirir.

---

# Bölüm 31 — Komut Satırı: Anahtarlar

## 31.1 Genel kurallar: üç cümlede komut satırı

Komut satırının tümü üç kuralla özetlenir. **Birincisi**, bilinmeyen `--` anahtarı hatadır: derleyici "Bilinmeyen CLI secenegi" der ve 20 numarayla çıkar; yazım hatası sessizliğe gömülmez. **İkincisi**, çıktı alan bir anahtarın yolu çıktı sözleşmesine uymak zorundadır: dosya adı tanımlı uzantılardan biriyle bitmeli (`.json`, `.js`, `.wat`, `.wasm`, `.html`, `.asm`, `.exe`, `.txt`, `.log`) ve yol içinde `..` geçemez; ihlal `CLI_OUTPUT_CONTRACT` hatasıyla 20 numarayı verir. **Üçüncüsü**, art alan (`--out-root`) altındaki çıktılar, kaynak ağacını kirletemez: derleyici ürünleri `build/<run_id>/<tür>/` düzenine yerleşir, kaynak dosyalarınızın yanına dağınık yazılmaz.

Aşağıdaki tablolar 169 etkin anahtarı işlev ailelerine ayırır. Aile mantığı şudur: bir derlemede hangi anahtarların bir arada anlamlı olduğu, hangi aşamayı ilgilendirdiğiyle belirlenir; "Kaynak ve Çalıştırma" ailesi 10. kapıyı, "x64" ailesi 12. kapıyı, "Web Hedefi" ailesi 9. kapıyı, "Günlük ve Tanı" ailesi 13. kapıyı besler.

## 31.2 Kaynak ve çalıştırma anahtarları

| Anahtar | Değerler | Varsayılan | Ne yapar |
|---|---|---|---|
| `--source` / `-s` | yol | ilk girdi dosyası | kaynak dosyayı açıkça verir; en yüksek önceliğe sahiptir |
| `--execmem` | bayrak | kapalı | bellek-içi yürütme: programı yorumlayıcıda çalıştırır |
| `--interpreter-backend` | `AST` `MIR` `BOTH` | AST | yorumlayıcı motorunu seçer; dışındaki değerler 2 ile durur |
| `--max-steps` | ≥0 tamsayı | 0 (sınırsız) | yorumlayıcı adım bütçesi; sonsuz döngüyü kelepçeler |
| `--task-workers` | 1..1024 | AUTO | yerli hedefte SPAWN işçi sayısı; `UXB_TASK_WORKERS` ortam değişkeni önceliklidir |
| `--virtual` | `RAM[,DISK]` | çalışma anı varsayılanı | VIRTUAL bellek alanının başlangıç boyutu, örn. `2M,16G` |
| `--console-mode` | `DIRECT` `CAPTURE` `VIRTUAL` | DIRECT | konsol çıktı modu; `--stdout-out` verilirse CAPTURE'a zorlanır |
| `--interop` | bayrak | kapalı | INCLUDE/IMPORT çözümleme + interop ürünleri; `--execmem` ile birleşemez (2 ile durur) |
| `--extract-src` | bayrak | kapalı | test iskeletleri içinden `SRC=` bloğunu kaynak olarak çıkarır |
| `--final-screen-json-out` | .json | — | program bitiminde ekran/bellek dökümü raporu |

Bu ailenin iki anahtarı günlük hayatta başrol oynar. `--max-steps`, yorumlayıcının kaç adım atacağına üst sınır çeker: öğrenci kodunda sonsuz döngü kaçınılmazdır ve `--max-steps 5000000` gibi bir bütçe, "program kilitlendi" korkusunu "program bütçesi tükendi" tanısına çevirir. `--virtual`, Kısım 2 Devam'daki D.6 bölümünde gördüğünüz VIRTUAL bellek modelini program başlamadan boyutlandırır; değer grameri `K/M/G/T` soneklerini kabul eder ve virgülden sonraki ikinci değer disk backing alanıdır.

## 31.3 x64 derleme anahtarları

| Anahtar | Değerler | Varsayılan | Ne yapar |
|---|---|---|---|
| `--build-x64` | bayrak | kapalı | tam EXE hattı: NASM + OBJ + LINK |
| `--build-x64-out` | yol | `exeRoot/x64_build` | `.exe` ile biterse o dosya adı; klasörse içine `program.exe` yazılır |
| `--codegen` / `--x64` | bayrak | kapalı | x64 kod üretimini açar (NASM metni yazar, bağlamaz) |
| `--emit-x64-nasm` / `--x64gen` | bayrak | kapalı | NASM emit modu: yalnız `.asm` dosyası üretir |
| `--emit-x64-nasm-out` / `--x64gen-out` | .asm yol | `asmRoot/x64/output.asm` | NASM çıktı dosyası |
| `--x64-mode` | `AST` `MIR` `BOTH` | `--enable-mir-x64` varsa MIR, yoksa AST | üretim yolu; BOTH iki rota ASM'ini üretir ve karşılaştırır |
| `--codegen-source` | `AST` `MIR` | AST (web hedefte MIR) | x64 üretiminin kaynağı; web hedefte AST yasaktır |
| `--enable-extfp-runtime` | bayrak | kapalı | ExtFP (F80/F128) çalışma anı DLL desteğini açar |
| `--extfp-strict` | bayrak | kapalı | FP80/FP128 DLL yoksa derleme 21 ile durur |
| `--extfp-runtime-dir` | klasör | otomatik sonda | ExtFP DLL arama dizini |
| `--extfp-diagnostics` | bayrak | kapalı | ExtFP tanı çıktısı |
| `--extfp-policy-json-out` | .json | — | ExtFP politika raporu |

`--build-x64` ile `--emit-x64-nasm` farkı, 36. bölümün konusudur; burada tek cümleyle şöyle özetlenir: ilki **ürün** (EXE) üretir, ikincisi **aradeğer** (ASM metni). ASM metnini incelemek öğrenme açısından altın değerdedir: Win64 ABI'ının kayıt kullanımını, gölge alanı yerleşimini ve derleyicinin çağrı düzenini kendi programınız üzerinde okursunuz.

`--x64-mode BOTH` üzerine bir cümle: bu mod, aynı programı hem AST hem MIR yoluyla NASM'a indirir, iki ASM'i satır düzeyinde karşılaştırır ve ayrıca her ikisini gerçekten çalıştırıp çıktıları kıyaslar. Karşılaştırma uyuşmazlığı EXE üretimini engellemez; derleyici uyuşmazlığı rapora yazar — çünkü kararınızı vermeniz için kanıtı göstermeye çalışır.

## 31.4 Web hedefi anahtarları

| Anahtar | Değerler | Varsayılan | Ne yapar |
|---|---|---|---|
| `--emit-js` / `--target-js` | bayrak | kapalı | JS hedefi üretimi |
| `--emit-wat` / `--target-wat` | bayrak | kapalı | WAT (WebAssembly metni) üretimi |
| `--emit-wasm` / `--target-wasm` | bayrak | kapalı | WASM ikilisi; `wat2wasm` araç gerektirir |
| `--emit-browser` / `--target-browser` | bayrak | kapalı | tarayıcı paketi (HTML + JS + runtime dosyaları) |
| `--js-out` | .js | `webRoot/js/output.js` | üretilen program JS'i |
| `--js-runtime-out` | .js | `<js-out dizini>ux_runtime.js` | host sözleşmesi çekirdeği |
| `--wat-out` | .wat | `webRoot/wasm/output.wat` | WAT çıktısı |
| `--wasm-out` | .wasm | `webRoot/wasm/...` | WASM ikilisi |
| `--wasm-wat-out` | .wat | — | WAT çıktısı (takma ad) |
| `--html-out` / `--browser-index-out` | .html | `browserIndex` / `webRoot/browser/index.html` | tarayıcı paketi giriş sayfası |
| `--manifest-out` | .json | `webRoot/browser/manifest.json` | web manifest raporu |
| `--wat2wasm` | yol | PATH / `UXB_WAT2WASM` | wat2wasm aracının yolu |

Web ailesinde üç kuralı ezberleyin. **Bir:** `--emit-wasm` ikili üretir ve ikili üretim için `wat2wasm` aracı zorunludur; araç bulunamazsa derleme durur — salt `--emit-wat` isteklerinde ise yalnız uyarı verilir, WAT yine üretilir. **İki:** web hedefleri doğrulanmış MIR'den beslenir; `--codegen-source AST` ile web hedefi birleştirilemez. **Üç:** tarayıcı paketi birden çok dosyadır — HTML, program JS'i, runtime JS'leri; dosyaların birbirini bulması yollarla sağlanır, yani paketi taşıyorsanız klasör yapısını birlikte taşırsınız. Bu üç kuralın ayrıntısı 37-39. bölümlerdedir.

## 31.5 Ön işlemci ve ara katman anahtarları

| Anahtar | Değerler | Varsayılan | Ne yapar |
|---|---|---|---|
| `--pp` / `--preprocessor` | `A` `B` | A | ön işlemci seçici; dışındaki değerler 2 ile durur |
| `--preprocessed-out` | .bas/.uxb | `frontend/preprocess/preprocessed.uxb` | genişletilmiş kaynağı diske yazar |
| `--preprocess-result-json-out` | .json | `frontend/preprocess/preprocess_result.json` | ön işlemci sonucu (şema `uxb.preprocess.result.v1`) |
| `--tokens-json-out` | .json | `frontend/lexer/tokens.json` | token akışı raporu |
| `--debug-token-dump` | bayrak | kapalı | token dökümü (`--debug` ile `logs/token_dump.txt`) |
| `--mir-verify` | bayrak | kapalı | MIR doğrulamasını zorunlu kılar |
| `--ast-contract-check` | bayrak | kapalı | AST sözleşme denetimi; başarısızlık 17 ile biter |
| `--semantic` | bayrak | kapalı | semantic geçişini zorunlu kılar (emit modlarında zaten zorunlu) |
| `--enable-mir-x64` | bayrak | — | `--x64-mode MIR` için geçiş köprüsü |

Kısım 2 Devam'daki D.2 bölümünde A/B kümesi ayrımını görmüştünüz: A kümesi klasik derleme yönergelerini (makro, koşul, dosya), B kümesi web/manifest yönergelerini taşır. Komut satırındaki `--pp B` yazımı, tam olarak o dünyayı açar. Kural basittir: kaynağınızda `%%PP B` pragması varsa seçici bunu görür ve B'ye geçer; komut satırı seçimi ilk 80 satırdaki pragmaya ek ikinci bir kapıdır.

## 31.6 Rapor, günlük ve tanı anahtarları

| Anahtar | Değerler | Varsayılan | Ne yapar |
|---|---|---|---|
| `--out-root` | klasör | `build` | çıktı kökü; altına `<run_id>/{json,asm,obj,exe,dll,web}` açılır |
| `--run-id` | simge | tarih+saat | çalışma kimliği; çıktı yollarının ortak öneki |
| `--json-out` | .json | — | fiile göre ilgili `--*-json-out`'a enjekte edilir |
| `--run-report-json-out` | .json | — | çalışma raporu (şema `uxb.run_report.v1`) |
| `--artifact-report-json-out` | .json | — | üretilen tüm artifactlerin listesi |
| `--all-diagnostics-json-out` | .json | `diagnostics/all_diagnostics.json` | tüm katmanların birleşik tanı dökümü |
| `--error-summary-json-out` | .json | `diagnostics/error_summary.json` | hata özeti |
| `--vscode-diagnostics-json-out` | .json | `live/vscode_diagnostics.json` | VS Code uyumlu tanı listesi |
| `--program-output-out` | .txt | — | programın ham stdout'u |
| `--stdout-out` / `--stderr-out` | .txt | — | genel akış yönlendirme; `run` ile `--stdout-out` programın kendi çıktısını (PRINT) yalnız dosyaya yazar, terminal boş kalır (AST ve MIR, S-782); `bld` ile birlikte verilirse açık hata (rc=22) |
| `--quiet` | bayrak | kapalı | günlükleri kapatır, yalnız hata kalır |
| `--trace` | bayrak | kapalı | derleyici adım izi |
| `--debug` | bayrak | kapalı | derleyici iç ayıklama çıktısı |
| `--debug-log-out` | .log | `build/logs/uxbasic_debug.log` | ayıklama günlüğü |
| `--log-out` | .log | `build/logs/uxbasic.log` | genel derleyici günlüğü |
| `--layer-timing-json-out` | .json | `live/layer_timing.json` | katman süre ölçümü |
| `--error-limit` | 1..1000000 | 20 | bildirilecek en fazla hata sayısı |
| `--error-log-out` / `-elo` | .log | `build/logs/uxbasic.hata.log` | hata günlüğü (rotasyonlu) |
| `--error-language-file` / `-elf` | .csv | gömülü katalog | harici hata mesajı dil dosyası |
| `--error-to-terminal` / `-ett` | bayrak | kapalı | hataları terminale de yansıtır |
| `--diag-format` | `text` `json` | text | terminal tanı biçimi |
| `--message-lang` / `--language` | `tr` `en` (+eş adlar) | en | mesaj dili |
| `--validate-all` | bayrak | kapalı | toplu doğrulama kapısını çalıştırır |
| `--validate-all-fail-fast` | bayrak | kapalı | ilk hatada dur |
| `--validate-all-report-json-out` | .json | `reports/system_health_report.json` | sistem sağlık raporu |

Rapor ailesinin organizasyonu şudur: her katmanın kendi JSON'u varken, `--all-diagnostics-json-out` hepsini tek zarfta toplar. Bir derlemeyi otomatik test etmeniz gerektiğinde (bu kitabın yazarı bunu her gün yapar) imza komut şudur:

```text
uxbasic bld oyun.uxb --quiet --all-diagnostics-json-out tani.json --run-report-json-out rapor.json
```

Çıkış koduna (32. bölüm) bakar, `tani.json`'ı okursunuz; terminali hiç okumadan karar verirsiniz. `--diag-format json` bu alışkanlığı terminal taşır: tanıları JSON olarak terminale basar, insan-okur metni sessizleşir — CI boru hatları için tasarlanmıştır.

## 31.7 Kaldırılmış yazımlar ve dikkat kutuları

Beş eski yazım kayıt defterinde "kaldırıldı" etiketiyle durur: `--ayikla`, `--sessiz`, `--semantik`, `--emit-x86`, `--target-x86`. Bunlar yazıldığında derleyici komutu reddetmez — ama hiçbir işleyici de okumaz; komut fiilen etkisizdir. Bu davranışı bilmenin değeri şudur: eski derleme betiklerinizde bu yazımlar varsa, betik sessizce "işini yapıyormuş gibi" çalışır; asıl karar, etkin anahtarlarınkindir. Kuralımız her zaman aynıdır: **bir anahtarın etkisini tablodan doğrulayın, betikten değil.**

**Dikkat:** `--emit-nasm` adı aldatıcıdır. Yardım metni onu "üretimi tetikler" diye tanıtır, ancak derleyici bu anahtarı **çıktı-yol takma adı** olarak okur ve emit modunu tek başına açmaz. NASM üretiminin doğru anahtarı `--emit-x64-nasm`, doğru çıktı anahtarı `--emit-x64-nasm-out`'tur. Benzer biçimde `hlp` çıktısında geçen `--verbose` gibi, kayıt defterinde olmayan bir anahtar yazarsanız derleyici 20 numarayla durur — yardım metni bir öneri listesi, kayıt defteri ise yasa kitabıdır.

---
# Bölüm 32 — Çıkış Kodları

## 32.1 Neden çıkış kodu tablosu?

Derleyici işini bitirdiğinde işletim sistemine bir sayı bırakır ve bu sayı, derlemenin sağlık raporunun en kısa biçimidir. Betik yazan biri için çıkış kodu, bin satırlık günlük okumaktan hızlıdır: `if errorlevel 2 goto hata` derken neye referans verdiğinizi bilmeniz gerekir. uXBasic'in çıkış kodları aşama düzenine göre numaralanmıştır: düşük numaralar genel yapılandırma hatalarıdır, yüksek numaralar belirli kapıların başarısızlığıdır. Aşağıdaki tablo tamamıdır.

## 32.2 Tam tablo

| Kod | Anlam | Kapatılan kapı |
|---|---|---|
| 0 | başarı; yardım ve sürüm; matris üretimi | hepsi geçti |
| 1 | ayıştırma (parser) hatası; semantic kapısı; library_type hedefi; yerli-yüzey web kapısı | PARSER / SEMANTIC |
| 2 | genel CLI/yapılandırma hatası: geçersiz değerli anahtar, kaynak yolu yok, uzantı desteklenmiyor, `--execmem`+`--interop` çakışması, ön işlemci başarısızlığı, web hedefinde AST yasağı | CLI / hat girişi |
| 3 | interop manifest çözümlemesi başarısız | INTEROP |
| 4 | interop artifact / FFI x64 yazımı başarısız | INTEROP |
| 5 | AST yorumlayıcı başarısız | INTERPRETER |
| 6 | x64 NASM üretimi başarısız (AST veya MIR yolu) | X64_EMIT |
| 7 | NASM dosya yazımı / asm rota raporu yazılamadı | X64_EMIT |
| 8 | HIR envanter JSON'u yazılamadı | Raporlar |
| 9 | MIR opkod JSON'u yazılamadı | Raporlar |
| 10 | pipeline JSON'u yazılamadı | Raporlar |
| 11 | MIR kurulumu başarısız | MIR_BUILD |
| 12 | MIR optimizasyonu başarısız | MIR_BUILD |
| 13 | MIR yorumlayıcı başarısız | INTERPRETER (MIR) |
| 14 | AST JSON yazılamadı; x64 derlemesinin herhangi bir aşaması başarısız | X64_BUILD |
| 15 | çalışma/artifact raporu JSON'u yazılamadı | Raporlar |
| 16 | MIR modül/semantic MIR JSON yazılamadı; konsol boşaltılamadı | Raporlar |
| 17 | AST sözleşme denetimi başarısız | AST sözleşme |
| 18 | MIR doğrulama/kanonik köprü JSON'u başarısız | MIR_BUILD |
| 19 | x64 politika / zorunlu opkod kapısı | X64 policy |
| 20 | CLI kurulum hatası: bilinmeyen seçenek, çıktı sözleşmesi ihlali, yanıt dosyası hatası | CLI |
| 21 | ExtFP katı mod: FP80/FP128 DLL eksik | X64_BUILD (extfp) |
| 22 | birleşik çıktı sözleşmesi artifact'i yazılamadı; tanı günlüğü yazılamadı | Raporlar |
| 23 | web backend hattı başarısız | WEB |
| 24 | çalışma anı servis matrisi/kapısı başarısız | WEB / RUNTIME |
| 25 | BOTH yorumlayıcı: PASS değil veya çıktılar uyuşmuyor | INTERPRETER (karşılaştırma) |
| 26 | x64 AST/MIR karşılaştırma raporu hatası | X64 policy |
| 27 | ADIM25/26/27 kapanış kapısı başarısız | Kapı |
| 28 | tanı/kaynak-eşleme kapısı başarısız | Raporlar |

## 32.3 Tabloyu kullanma alışkanlığı

Tabloyu okumak için üç kalıbınız olsun. Birincisi: 2 numara görüyorsanız sorunu komut satırınızda arayın — anahtar değeri, yol, uzantı; kodun kendisi mesajda hangi anahtarın reddedildiğini söyler. İkincisi: 5, 13, 25 numaraları **program**ınızın hatasıdır (yorumlayıcı); 6, 7, 14 numaraları **üretim** hatasıdır (toolchain); ikisini karıştırmayın — birincide kaynak kodunuzu, ikincide NASM/bağlayıcı kurulumunuzu düzeltirsiniz. Üçüncüsü: 22 numara genellikle "yazma izni" sorunudur: `--out-root` altındaki klasör kilitliyse veya disk doluysa derleme işini bitirmiştir ama raporunu diske bırakamamıştır.

Toplu doğrulama anahtarı `--validate-all` için özel bir kural geçerlidir: alt kapının ürettiği sıfır-olmayan kod olduğu gibi iletilir. Yani `chk` zincirinden gelen her sayı, zincirin bir yerindeki gerçek başarısızlığın kendi numarasıdır; betiğinizde "sıfır değilse dur" yazmanız yeterlidir, numara ayrımını size tanı raporu söyler.

---

# Bölüm 33 — Dosya Türleri ve Çıktı Düzeni

## 33.1 Girdi dosyaları: hangi uzantı derleyiciye girer?

Derleyicinin kaynak olarak kabul ettiği uzantı listesi kısadır ve kodda nettir: `.bas`, `.uxb`, `.uxm`. Üçüncüsü proje manifest'idir; ilk ikisi kaynak koddur ve aynı katmanlardan geçer. `.uxmh` başlık dosyaları doğrudan çalıştırılamaz: verirseniz derleyici "başlık doğrudan çalıştırılamaz; include edilmelidir" der — çünkü `uxmh` dosyaları bir INCLUDE hedefidir, bir program girişi değil. Diğer her uzantı reddedilir.

| Uzantı | Sahibi | İçerik | Derleyiciye girdi mi? |
|---|---|---|---|
| `.bas` | BASIC kaynak | program kodu | evet |
| `.uxb` | uXBasic kaynak | program kodu | evet |
| `.uxm` | proje manifesti | proje ayarları | evet |
| `.uxmh` | uXBasic başlık | bildirimler, INCLUDE hedefi | hayır (INCLUDE ile) |
| `.bi` | FreeBASIC include | bildirimler | hayır (yerli taraf) |
| `.h` | C başlığı | bildirimler | hayır (yerli taraf) |
| `.hx` | kütüphane sarmalayıcı başlığı | imzalar | hayır (kütüphane bağlama) |
| `.json`, `.mir.json`, `.ast.json` | araç artifacti | veri | hayır (araç girdi/çıktı) |
| `.wat` | WebAssembly metni | WAT | hayır (web hattı) |
| `.wasm` | WebAssembly ikilisi | ikili | hayır (web hattı) |
| `.js` | JavaScript çıktısı/runtime | JS | hayır (web hattı) |

Bu tabloya üç yardımcı araç dosyasını ekleyelim. `.uxclz`, UXClazz profil kaynak dosyasıdır: `tools/uxclazz/uxclazz.py` aracı onu `.uxb`'ye çevirir ve derleyici yalnızca üretilen `.uxb`'yi görür. `.uxdll.json`, uxbdll bildirim dosyasıdır: C modülünüzden yüzey dosyaları üreten otomasyonun girdisidir; alanları Kısım 3'ün 28. bölümünde birebir verilmişti. `include/modules/*.uxmh` dosyaları ise kütüphane başlıklarıdır: her biri `libsx/<ad>/<ad>.bas` sarmalayıcısını işaret eder.

## 33.2 Çıktı düzeni: `build/<run_id>/` şehri

Her derleme, `--out-root` altında kendi çalışma kimliğine (`--run-id`, verilmezse tarih+saat) ait bir klasör açar ve ürünlerini türüne göre alt klasörlere dizer:

```text
build\
  <run_id>\
    json\      raporlar (run manifesti, tanılar, backend raporları)
    asm\       NASM çıktıları (asm\x64\output.asm)
    obj\       derlenmiş nesne dosyaları (obj\program.obj)
    exe\       yürütülebilir ürünler (x64_build\program.exe)
    dll\       kütüphane DLL kopyaları
    web\       web ürünleri (web\js, web\wasm, web\browser)
  logs\        uxbasic.log, uxbasic.hata.log, uxbasic_debug.log, parse_errors.txt
```

Bu düzenin sizin için üç yararı vardır. **Bir:** her çalışmanın ürünü kendi klasöründe yaşar; dün geceki derlemeyi bu sabahkinden ayırmak klasör adına bakmaktır. **İki:** `logs/` klasörü, hata günlüğünün (42. bölüm) ve `parse_errors.txt`'nin evidir; "derleme neden başarısız?" sorusunun ilk adresi budur. **Üç:** temizlik tek klasördür — `build` klasörünü silmek kaynaklarınızdan hiçbir şey götürmez.

## 33.3 EXE derlemesinin ürettiği dosyalar

`--build-x64` çalıştığında çıktı klasörüne yerleşen dosya seti şudur; 36. bölüm bu dosyaların her birinin içeriğini açar, burada adlarını ve görevlerini tanıyalım:

| Dosya | Görevi |
|---|---|
| `program.asm` | NASM kaynak metni — derleyicinin ürettiği yerli kod |
| `obj\program.obj` | `nasm -f win64` ürünü nesne dosyası |
| `program_link_args.rsp` | bağlayıcı yanıt dosyası — obj + kütüphanelerin listesi |
| `build_program.bat` | ASM'i OBJ'e derleyen betik |
| `link_program.bat` | OBJ'i EXE'ye bağlayan + DLL'leri kopyalayan betik |
| `build_all.bat` | derle + bağla tek adım |
| `exe_artifact_manifest.json` | üretim kaydı: NASM ve bağlayıcı komutlarının tam metni |
| `interop\` (varsa) | `import_build_manifest.csv`, `import_link_args.rsp`, `build_import.bat`, `link_command.bat`, `makefile`, `toolchain.env.bat` |
| `inline\` (varsa) | INLINE x64 bloklarının doğrulanmış kopyaları |

Bu setin en değerli üyesi belki de `exe_artifact_manifest.json`'dur: EXE'nizin hangi komutlarla, hangi araç sürümleriyle üretildiğini kayıtlı tutar. "Geçen hafta derlenen sürüm çalışıyordu" diyebilmek için üretim kaydını bilmeniz gerekir; uXBasic bu kaydı sizden istemeden tutar.

## 33.4 Derleyicinin kendi ürünleri

Kaynaktan derlenen derleyicinin ürünleri de aynı disiplinde yaşar. `build_64.bat`, FreeBASIC derleyicisiyle (`tools/FreeBASIC-1.10.1-win64/fbc.exe`) `uxb\compiler\wrappers\uxb_main_wrapper.bas`'ı derler ve `uxb\build\uxb_main_64.exe`'yi üretir; `build_compiler_64.bat` EXE varsa atlar, zorlama için `UXB_FORCE_REBUILD=1` ortam değişkenini kullanır. Çalıştırıcı betikler fiillerin hazır paketleridir: `run_uxb_ast.bat` programı AST yorumlayıcısıyla (`--execmem --interpreter-backend AST --console-mode direct`), `run_uxb_mir.bat` MIR yorumlayıcısıyla (`--execmem --interpreter-backend MIR --mir-verify --console-mode direct`) çalıştırır. Günlük işinizde bu üç betiği kullanmak, uzun komut satırlarını yazmaktan hem hızlıdır hem de yanlış anahtar riskini sıfırlar.

---
# Bölüm 34 — Hedefler ve Motorlar: Beş Kapı, Altı Motor

## 34.1 Beş hedef

uXBasic'in hedef kayıt defterinde beş canlı hedef vardır: `x64`, `js`, `wat`, `wasm`, `browser`. Her hedefin kendi ürün türü, kendi araç zinciri ve kendi yetenek sınırı vardır; ama hepsi aynı kaynak, aynı ön işlemci, aynı parser, aynı semantic kapılarından geçer. Bu ortak payda sayesinde hedef değiştirmek, programınızı değiştirmek değildir — yalnızca ürün türünü değiştirmektir.

| Hedef | Ürün | Araç zinciri | Ne için |
|---|---|---|---|
| `x64` | `.asm` → `.obj` → `program.exe` | NASM + bağlayıcı (`%UXB_LINK_CMD%`) | hızlı, bağımsız, masaüstü yerli çalıştırma |
| `js` | `output.js` + `ux_runtime.js` | derleyicinin JS üreticisi | Node ve QuickJS ortamları, metin/iş mantığı |
| `wat` | `output.wat` | derleyicinin WAT üreticisi | WebAssembly metni: okunabilir ara ürün |
| `wasm` | `output.wat` → `output.wasm` | WABT `wat2wasm` + wasmtime (uxwasmrt) | tarayıcı içi hesap çekirdeği, izole yürütme |
| `browser` | `game.js` + runtime JS'leri + `index.html` | JS üreticisi + tarayıcı paketi | tuval, giriş, ses ile tam web uygulaması |

Hedef adlarının takma adlarını da bilin: `native`, `win64`, `amd64` → `x64`; `javascript`, `node` → `js`; `webassembly` → `wasm`; `web`, `html` → `browser`. Komut satırında hangi eş adı yazarsanız yazın, kayıt defterindeki beş kapıdan birine açılır. Altıncı hedef — `x86` — bilinçli olarak emekli edilmiştir; fiille istek göndermek `CLI_TARGET_RETIRED` hatası verir (30. bölümde gördünüz).

## 34.2 Altı motor ve parite sözleşmesi

Hedef, ürünün türüdür; motor, kodun gerçekten çalıştığı yerdir. uXBasic'te altı motor vardır: AST yorumlayıcısı, kanonik MIR yorumlayıcısı, MIR-x64 üreticisi, AST-x64 üreticisi (uyumluluk rotası), JS/Node çalışma anı ve WASM/WAT çalışma anı. "Aynı program altı motorda aynı davranır" cümlesi bir hayal değil, bir **sözleşmedir** ve sözleşmenin maddeleri şunlardır:

| Madde | İçerik |
|---|---|
| Tek otorite zinciri | sözdiziminin otoritesi AST'dir; tiplerin otoritesi semantic'tir; kanonik MIR opkod/operand biçimi tüm backend'lerin tek yürütme sözleşmesidir |
| Kayıt zorunluluğu | her yeni dil özelliği için AST düğümü + semantic kural + kanonik opkod + doğrulayıcı + altı motor rotası + hata kodu birlikte tanımlanır |
| Tek parite kanıtı | her özellik için tüm motorlarda çalışan tek karşılaştırma kanıtı tutulur |
| BOTH kapıları | yorumlayıcı çifti (`--interpreter-backend BOTH`) ve x64 çifti (`--x64-mode BOTH`) motorlar arası eşitliği çalışırken kanıtlar |

Bu sözleşmenin size doğrudan değinen iki sonucu vardır. Birincisi: bir davranışı hangi motorda öğrenirseniz diğerlerinde de geçerlidir; "yerlide böyle ama webde öyle" cümlesi kural dışıdır ve kural dışı davranış derlemede yakalanır. İkincisi: motorlar arası karşılaştırma araçları (`BOTH` modları) sizin regresyon testlerinizin hazır altyapısıdır — kritik programınızı bir kez `BOTH` ile çalıştırmak, iki motorun uzlaşmasını kanıtlar; uzlaşmazsa 25 numaralı çıkış koduyla haber verir.

## 34.3 Hedef destek kuralları: hangi yüzey hangi kapıda?

Hedeflerin yetenek farkı rastgele değildir; tablolaşmış bir karar sistemidir. Aşağıdaki tablo, dil yüzeyi sınıflarının hedeflere göre durumunu verir: **IMPLEMENTED** doğrudan hedef işlemi demektir; **RUNTIME_CALL** çalışma anı servis çağrısına düşer; **WASM_IMPORT** tarayıcı/host tarafına devredilir; **NATIVE_ONLY** yalnız yerli hedefte yaşar; **BROWSER_ONLY** yalnız tarayıcı hedefinde yaşar; **WASM_UNSUPPORTED** WASM'de yasaktır.

| Yüzey sınıfı | x64 | JS/browser | WASM/wat |
|---|---|---|---|
| Saklama, aritmetik, ifade, akış | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| Host/dosya/çalışma anı/metin/builtin servisleri | RUNTIME_CALL | IMPLEMENTED | WASM_IMPORT |
| Dosya hizmeti (OPEN/GET/PUT/SEEK) | RUNTIME_CALL | RUNTIME_CALL | RUNTIME_CALL (tarayıcıda BROWSER_ONLY) |
| Bellek (PEEK/POKE/MEMCOPY) | IMPLEMENTED | RUNTIME_CALL | RUNTIME_CALL — NATIVE modu `unreachable` |
| CALL_DLL / CALL_API / IMPORT C | RUNTIME_CALL | NATIVE_ONLY | WASM_UNSUPPORTED |
| JS_CALL / BROWSER_CALL / WASM_IMPORT | BROWSER_ONLY | IMPLEMENTED | WASM_IMPORT |
| INLINE / ASM | IMPLEMENTED | NATIVE_ONLY | WASM_UNSUPPORTED |
| TYPE/OBJECT/CLASS düğümleri | IMPLEMENTED | RUNTIME_CALL | WASM_UNSUPPORTED |
| THREAD/EVENT/SLOT/PIPE/TRIGGER | RUNTIME_CALL | RUNTIME_CALL | RUNTIME_CALL |

Bu tablo okunurken şu cümleyi aklınızda tutun: **hesap her yerde yerlidir, servis her yerde çağrıdır.** Tamsayı ve kayan aritmetik, karşılaştırma, döngü, dizi erişimi — bunlar beş hedefte de doğrudan hedef dilin işlemidir. Dosya, konsol, DLL, ağ — bunlar çalışma anı servisleridir ve WASM gibi izole ortamlarda import köprüsüne biner. Tablodaki her satır bu ikili düzenin bir yansımasıdır.

## 34.4 Yerli-yüzey kısıtları ve fail-close tanıları

34.3'teki tablonun "yasak" hücreleri derlemede nasıl görünür? Cevap: açık tanı olarak. JS/WAT/WASM/tarayıcı hedefleri istendiğinde, derleyici kaynak ve MIR üzerinde bir **yerli-yüzey taraması** çalıştırır; DLL çağrısı, INLINE ASM, C/ASM import gibi yerli-yüzey bulgularını iki noktada (semantic sonrası ve backend öncesi) yakalar ve `NATIVE_ONLY_UNSUPPORTED_ON_JS` / `NATIVE_ONLY_UNSUPPORTED_ON_WASM` sınıfı tanılarla derlemeyi durdurur. Aşağıdaki tablo en sık karşılaşacağınız kısıtları derler:

| Özellik | Kısıtlı hedef | Davranış |
|---|---|---|
| CALL(DLL) / CALL API / IMPORT C/ASM | js, wat, wasm, browser | derleme hatası (yerli-yüzey taraması) |
| INLINE x64 blokları | js, wasm | derleme hatası |
| LPTR / CODEPTR / OFFSETOF | MIR yorumlayıcısı | `UXB_INTERP_ERR_NATIVE_ONLY` — gerçek adreslenebilir nesne gerektirir, handle 0 yasak |
| NATIVE bellek modu (PEEK/POKE NATIVE) | wasm | `unreachable` — WASM'de süreç belleği yoktur |
| VIRTUAL bellek | wasm | 1 MiB kum havuzuna sıkıştırılır (38. bölüm) |
| F80/F128 (ExtFP) | x64 katı mod | `--extfp-strict` açıkken DLL eksikse 21 ile durur |
| LIBTYPE kütüphane tipi | hepsi | hedef için sağlayıcı kayıtlı değilse `UXB_LIBTYPE_PROVIDER_UNAVAILABLE` |
| BROWSER_CALL / JS_CALL | x64, wasm | BROWSER_ONLY sınıfı |

Bu tablonun pratik öğüdü şudur: **hedefi programın başında seçin, sonunda değil.** Ortasında DLL çağıran bir programı web hedefine taşıyamazsınız; bunu planın başında bilmek, mimariyi (servis katmanı ayırma) baştan doğru kurmanızı sağlar. Kitap bunu Kısım 3'te hep söyledi: kütüphane çağrılarınızı bir sarmalayıcı ad alanında toplayın; hedef değişince yalnızca sarmalayıcıyı değiştirin.

## 34.5 Aynı programın beş yüzü

Parite sözleşmesinin somut yüzünü küçük bir programla görelim:

```basic
CLASS Hesap
    PUBLIC bakiye AS I32
    PUBLIC SUB Ekle(miktar AS I32)
        bakiye = bakiye + miktar
    END SUB
END CLASS
MAIN
    DIM h AS Hesap = NEW Hesap()
    h.Ekle(10)
    h.Ekle(32)
    PRINT h.bakiye
END MAIN
```

Bu program beş ürün türünde aynı sonucu (`42`) verir: AST yorumlayıcıda ve MIR yorumlayıcısında `42` satırı basılır; MIR-x64 EXE'si `42` yazar; JS hedefi `ux.print` üzerinden `42`'yi konsola taşır; WASM hedefi hesabı yerli opkodlarla yapar, PRINT'i host import'una devreder; tarayıcı paketi aynı `42`'yi `<pre id="uxb-console">` içine yazar. Sınıf yönetimi yukarıdaki tabloya göre hedefe göre farklılaşır (x64'te yerli vtable, JS'te `ux.registerClass`, WASM'de host import), ama **davranış** aynıdır: kurucu zinciri, alan saklaması, sanal çağrı — hepsi altı motorda aynı sözleşmeyle çalışır. Kitabın işte bu yüzden Kısım 2'de dili tek bir kaynakta, motor ayrımı yapmadan anlatması doğruydu: dil taktırılmaz, motorlara iner.

---

# Bölüm 35 — MIR: Ortak Yürütme Sözleşmesi

## 35.1 Neden ara dil?

Bir derleyici neden her hedef için doğrudan kaynak koddan üretim yapmaz? Cevap üç kelimedir: tekrar, tutarlılık, kanıt. Tekrar olmasın diye: kaynak → hedef çifti sayısı çarpımla büyürken kaynak → MIR → hedef çifti toplanır. Tutarlılık olmasın diye: tiplerin, dönüşümlerin, bellek düzeninin tek bir karar noktası olur. Kanıt olmasın diye: "aynı program altı motorda aynı" iddiası, ancak tüm motorların aynı ara biçimi yürütmesiyle doğrulanabilir. uXBasic'in MIR'ı (Ortak Ara Temsil) tam bu üç ihtiyaç için kurulmuştur ve parite sözleşmesinin ortak yürütme katmanıdır.

## 35.2 İki MIR katmanı

MIR'ın iki katmanı vardır ve ikisinin görevini ayırt etmek gerekir. **Semantic MIR**, AST'ten inen ilk ara temsildir: tip bilgisiyle yüklüdür, kilit/görev/slot gibi yüksek düzey kavramları kendi opkodlarıyla taşır. **Kanonik MIR**, semantic MIR'ın doğrulanabilir, hedef-bağımsız sözleşme biçimidir: opkod kümesi, operand biçimi ve doğrulama kuralları burada sabittir; tüm backend'ler bu katmandan beslenir. Köprü, semantic MIR'dan kanonik MIR'a çeviren tek yönlü dönüşümdür; dönüşüm çıktısı doğrulayıcıya verilir ve doğrulama geçmeden hiçbir backend başlamaz.

Bu iki katmanlı düzenin kullanıcıya görünen yüzü şudur: `--semantic-mir-json-out` ile ilk katmanı, `--mir-full-json-out` (ya da `--canonical-mir-json-out`) ile ikinci katmanı diske alabilirsiniz. İkisini yan yana okumak, derleyicinin yüksek düzey kavramları nasıl indirdiğini gösterir: örneğin `SPAWN` deyimi semantic MIR'da görev tutamacı üreten bir düğümdür, kanonik MIR'da `TASK_SPAWN` opkodudur ve MIR yorumlayıcısında gerçek bir görev örneğine dönüşür.

## 35.3 Opkod envanteri: 272 sabit

Kanonik MIR'ın opkod kümesi 272 sabitten oluşur: 77'si eski adlarla (ADD, PRINT, OPEN...) gelen miras küme, 195'i kanonik `MIR_*` kümesidir. Aşağıdaki tablo kümenin grup haritasıdır; her grup için adet ve temsilci opkodlar verilmiştir. Bu envanteri ezberlemeniz gerekmez; ama bir hata iletisinde `MIR_STR_CONCAT` gibi bir opkod adı gördüğünüzde, hangi ailenin işinde olduğunuzu bilmeniz gerekir.

| Grup | Adet | Temsilciler |
|---|---|---|
| Aritmetik + bileşik atama | ~50 | ADD/SUB/MUL/DIV/IDIV/MOD, FADD..FNEG, POW, SHL/SHR/ROL/ROR, `*_ASSIGN` ×11, USHR/UIDIV/UMOD/ULT..UGE |
| Mantık on altılı aile | 16+NOT | AND OR XOR NAND NOR XNOR IMP CIMP NIMP NCIMP IDA IDB NOTA NOTB |
| Karşılaştırma | 6 | EQ NE LT LE GT GE |
| Denetim akışı | ~15 | LABEL JMP JZ JNZ JMP_IF_TRUE/FALSE GOTO GOSUB FOR_EACH_BEGIN/NEXT UNTIL_CHECK |
| Çağrı ailesi | 9 | CALL, CALL_BUILTIN/RUNTIME/EXTERNAL/DLL/API, METHOD_CALL, VIRTUAL_CALL, LIBRARY_CALL |
| Metin | 9+ | STR_NEW/ASSIGN/CONCAT/LEN/LEFT/RIGHT/MID/COMPARE, ASC/CHR/VAL/STR/HEX/OCT/BIN/TRIM |
| Dizi/alan/nesne | 8+ | ARRAY_NEW/LOAD/STORE/SIZEOF/LBOUND/UBOUND, OBJECT_NEW, DELETE_OBJECT |
| Bellek | 11 | MEM_LOAD/STORE/COPY/FILL, MEMORY_READ/WRITE_SEQUENCE, MEMORY_REF, PEEK/POKE, MEMCOPY/MEMFILL |
| Dosya | 8 | FILE_OPEN/CLOSE/READ/WRITE/SEEK/DELETE/EOF/LOF |
| Web/host | 4+ | WASM_IMPORT/EXPORT, JS_CALL, BROWSER_CALL, HOST_CALL |
| Giriş/çıkış | — | PRINT INPUT CLS COLOR LOCATE OPEN CLOSE GET PUT SEEK |
| Fail-closed | 6 | MIR_NATIVE_ONLY, MIR_WASM_UNSUPPORTED, MIR_DIAGNOSTIC_ONLY, MIR_RESERVED_NODE, MIR_BROKEN_NODE, MIR_METADATA_ONLY |

Mantık on altılı aile Kısım 2 Devam'daki D.9 bölümünde formülleriyle verilmişti; burada onun ara temsilde de birinci sınıf opkod olduğunu görmek, o ailenin "sonradan eklenmiş şeker" olmadığını gösterir. Aynı gözlem fail-closed kümesi içindir: bu altı opkod, yürütülemeyecek bir şeyin yürütülmüş gibi görünmesini imkânsız kılar — doğrulayıcı onları gördüğünde ya durumu açıkça bildirir ya da yolu kapatır.

## 35.4 Doğrulayıcı: MIR'ın hukuk sistemi

MIR doğrulayıcısı, kanonik MIR'ın kurallarını uygulayan katmandır. Kuralları üç başlıkta özetleyelim: **tip bütünlüğü** — bilinmeyen tip, eksik yerleşim veya hatalı tip taşıyan düğüm yürütülemez; **opkod geçerliliği** — her opkodun operand biçimi sözleşmeye uymalıdır; **hedef desteği** — hedefin desteklemediği opkod, hedefe inmeden yakalanır. `--mir-verify` anahtarı bu doğrulamayı isteme anahtarıdır; x64 ve web üretimlerinde doğrulama zaten zorunludur — 29.3'teki fail-close ilkesinin opkod düzeyindeki yüzü.

Pratikte doğrulayıcı ne zaman işinize yarar? Programınız doğru ayıştırılıyor (`par` temiz) ama çalıştırırken garip davranıyorsa, `mir` fiili + `--mir-verify` + `--mir-verify-json-out` üçlüsü sorunu MIR düzeyinde gösterir: hangi opkod, hangi operand, hangi kural. Kısım 2 Devam'daki DEF* gerçekliği gibi "kayıt var, davranış yok" durumlarını ayırt etmek istediğinizde de MIR JSON'unu okursunuz — ara temsil, sizin için derleyicinin şeffaf penceresidir.

---
# Bölüm 36 — x64 Yerli Derleme

## 36.1 Win64 ABI: derleyicinin el sıkışma kuralları

Yerli kodun Windows dünyasında yaşayabilmesi için, fonksiyon çağrılarının işletim sisteminin diğer koduyla aynı el sıkışmayı yapması gerekir. Bu el sıkışmanın adı Win64 ABI'dır ve uXBasic'in x64 üreticisi onu harfiyen uygular. Kuralları tabloda toplayalım; bu tablo 36.5'teki ASM okuma alışkanlığınızın sözlüğüdür.

| Kural | İçerik |
|---|---|
| Tamsayı/işaretçi argümanlar | sırayla RCX, RDX, R8, R9 kayıtlarına yerleşir |
| Kayan nokta argümanları | sırayla XMM0..XMM3 kayıtlarına yerleşir |
| Gölge alan (shadow space) | her çağrıda yığında 32 bayt ayrılır; çağrılan fonksiyonun dört kayıt yedeği için rezerve alandır |
| Yığın hizası | çağrı anında 16 bayta hizalı; yerel alan boyutu 16'ya yuvarlanır |
| 5. ve sonrası argüman | yığına: `stack + (i-4)*8 + 32` adresi |
| Dönüş değeri | kayan tipler XMM0'da, ötekiler RAX'ta |

Bu tablodaki her satır, sizin uXBasic fonksiyonlarınızın C DLL'leriyle ve işletim sistemiyle sorunsuz konuşabilmesinin garantisi altındadır. Kısım 3'te `CALL(DLL)` ile çağırdığınız her C fonksiyonunu hatırlayın: `CDECL` imzasıyla verdiğiniz argümanlar, işte bu kuralların süzgecinden geçerek kayıtlara ve yığına yerleşir. Yerli EXE üretmek, aynı kuralların kendi kodunuza uygulanmasıdır.

## 36.2 Üretim hattı: ASM'den EXE'ye on adım

`--build-x64` çalıştığında, 29.1'deki hattın x64 kolunda şu on adım sırayla yaşanır:

1. Semantic geçer; x64 üretimi semantic'siz başlamaz.
2. MIR kurulur ve zorunlu doğrulayıcıdan geçer (`--x64-mode BOTH` ise ikinci AST rotası da kurulur).
3. NASM metni üretilir: MIR rotası `MIRX64EmitModule`, AST rotası `GenerateX64Code` ile `program.asm`'i yazar.
4. Çıktı iskeleti açılır: `outDir`, `obj`, `interop`, `inline` klasörleri.
5. Çalışma anı ihtiyacı saptanır: ASM içinde çalışma anı çağrıları varsa `uxb_runtime`, büyük sayı çağrıları varsa `uxb_bigfp` kütüphanesi eklenir.
6. Interop manifesti çözülür: kaynak + INCLUDE/IMPORT grafiği özyinelemeli gezilir; araç zinciri (`cc=gcc`, `asm=nasm`, `linker=gcc`) ya ortam değişkenlerinden ya varsayılandan seçilir.
7. FFI ve INLINE ürünleri yamalanır: FFI stub'ları ASM'e eklenir, INLINE blokları doğrulanıp `inline/` altına yazılır.
8. Bağlama yanıt dosyası (`program_link_args.rsp`) yazılır: obj dosyaları + gerekiyorsa `uxb_runtime` ve `uxb_bigfp` import kütüphaneleri.
9. Betikler üretilir: `build_program.bat` (NASM çağrısı), `link_program.bat` (bağlama + DLL kopyaları), `build_all.bat` (ikisi birden) — ve `cmd /c build_all.bat` çalıştırılır.
10. Ürün denetlenir: `obj\program.obj` ve EXE varlığı kontrol edilir; `exe_artifact_manifest.json` yazılır.

Dokuzuncu adımda üretilen `link_program.bat`'ın kopyaladığı DLL listesini bilin, çünkü "EXE çift tıklamayla açılmıyor" sorununun cevabı çoğu zaman buradadır: standart yol `uxb_runtime.dll`, `libwinpthread-1.dll`, `libuv-1.dll`, `libtbb12.dll`, `libgcc_s_seh-1.dll`, `libstdc++-6.dll`; büyük sayı yolunda ayrıca `uxb_bigfp.dll`, `libmpfr-6.dll`, `libgmp-10.dll`. EXE'nizi dağıtırken bu DLL'leri yanında taşırsınız; `link_program.bat` zaten bunları hedef klasöre kopyalar.

## 36.3 Üretilen ASM'i okumak

`--emit-x64-nasm` ile diske inen ASM dosyasının üç bölümü vardır: `section .data` (sabitler), `section .bss` (sıfırlanmış saklama) ve `section .text` (kod); giriş noktası `global main` olarak ihraç edilir. Dosyayı baştan sona satır satır ezberlemek gerekmez; üreticinin her yerde kullandığı üç örüntüyü tanımak yeterlidir ve bu örüntüler, 36.1'deki tablonun satır satır uygulayışıdır.

Birinci örüntü, fonksiyon girişindeki çerçeve kurulumudur: yığın tabanı kaydedilir, yerel hesapların referans noktası kurulur:

```text
    push rbp
    mov rbp, rsp
```

İkinci örüntü, çalışma anı çağrısının kendisidir: ilk argüman RCX'e taşınır, gölge alanı 32 bayt açılır, çağrı yapılır, alan kapatılır. Tamsayı PRINT için çağrılan sembol `__uxb_rt_print_i64`'tür; üretici, dosyanın başına `extern` satırlarıyla kullandığı sembolleri de bildirir:

```text
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline
```

```text
    mov rcx, <deger>
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
```

Üçüncü örüntü satır sonudur: argümansız bir `PRINT`, `__uxb_rt_print_newline` sembollü argümansız çağrıya iner (`sub rsp, 32` / `call` / `add rsp, 32`). Kayan nokta PRINT'i ayrı sembollerdir: değer XMM0'da taşınır, `__uxb_rt_print_f64` F64'ü, `__uxb_rt_print_f32` ise tek hassasiyeti (yedi anlamlı basamak) basar. Metin PRINT'i `__uxb_rt_print_cstr` sembolüne iner. Yani PRINT'ın altı motordaki tek davranışı, x64'te dört ayrı çalışma anı sembolünün üzerine kurulmuş tek bir sözleşmedir — hangi sembolün seçildiği, operand tipine göre derleyicinin kararıdır.

Bu üç örüntüyü tanıdıktan sonra ASM okuma alışkanlığınız şu soruya döner: "derleyici benim adıma hangi kararları verdi?" Sabit ifadelerin katlanıp katlanmadığını, ara değerlerin kayıtta mı yığında mı yaşadığını, PRINT çağrısından önce hangi taşımaların yapıldığını — hepsini kendi programınızın ASM'inden okursunuz. Yöntem her zaman aynıdır: `--emit-x64-nasm` ile metni diske alın, üç örüntüyü işaretleyin, kalan satırlar sizin programınızın özel kararlarıdır. Bu cevap, performansı anlamanın ve derleyiciye güvenmenin başlangıcıdır.

## 36.4 Araç zinciri ortam değişkenleri

x64 hattı, araç zincirini ortam değişkenlerinden okur; varsayılanlar muhafazakârdır: `cc=gcc`, `cxx=g++`, `asm=nasm`, `linker=gcc`, `arch=x64`. Ortam değişkenleri şunlardır: `UXB_CC`, `UXB_CXX`, `UXB_ASM`, `UXB_LINK` (araç adları) ve `UXB_CC_PATH`, `UXB_CXX_PATH`, `UXB_ASM_PATH`, `UXB_LINK_PATH` (tam yollar); mimari `UXB_TARGET_ARCH` ile bildirilir. `interop/` altında üretilen `toolchain.env.bat`, bu değişkenleri betiklerin kullanacağı `UXB_*_CMD` biçimine sabitler. Kısacası: PATH'inizde NASM ve bir C bağlayıcısı varsa hattı hiç dokunmadan çalıştırırsınız; yoksa dört ortam değişkeni ile yolları verirsiniz.

## 36.5 Bir tam derleme

Baştan sona bir derlemeyi gözleyelim. Kaynak dosyamız `hesap.uxb` olsun; 34.5'teki sınıf örneğini kullanıyoruz. Komut:

```text
uxbasic bld hesap.uxb --build-x64-out bin
```

Ekranda gördüğünüz şey minimaldir; asıl hikâye disktedir. `bin/program.exe` üretilir; `build/<run_id>/` altında ASM ve OBJ yaşar; `exe_artifact_manifest.json` üretim kaydını tutar. Programı çalıştırırken DLL bağımlılıklarını hatırlayın: `bin/` klasöründe `link_program.bat`'ın kopyaladığı DLL'ler hazır bulunur; EXE'yi başka yere taşırsanız onları birlikte taşırsınız. Üretim başarısız olursa (36.2'nin hangi adımı olursa olsun) çıkış kodu 6, 7 veya 14 olur; `build/<run_id>/logs/` altındaki günlükler adımın nerede durduğunu söyler.

Bir de `--x64-mode BOTH` deneyin: derleyici hem AST hem MIR rotasından ASM üretir, iki ASM'i satır satır karşılaştırır ve her ikisini gerçekten çalıştırıp çıktıları kıyaslar. Uyuşmazlık EXE'yi engellemez ama rapora yazılır — siz de o raporu okuyarak hangi rotanın hangi kararları verdiğini görürsünüz. Bu, 34.2'deki parite sözleşmesinin gözle görülür kanıtlanmasıdır ve derleyiciye güven duymak için en iyi alışkanlıklardan biridir.

---

# Bölüm 37 — JS Hedefi ve Host Sözleşmesi

## 37.1 JS hedefi ne üretir?

`jsw` fiili, doğrulanmış MIR'dan iki dosya üretir: programınızın kendisini taşıyan `output.js` ve host sözleşmesi çekirdeğini taşıyan `ux_runtime.js`. Program dosyası MIR'ın JS'e inmiş halidir: fonksiyonlar JS fonksiyonu, sınıflar `ux.registerClass` çağrılarıyla kaydedilen vtable'lı yapılar, kontrol akışı bloklaştırılmış sıralı kod. Çekirdek dosyası ise 37.2'de tanımlanacak `globalThis.uxb` dünyasını kurar. Tarayıcı hedefi (`--emit-browser`) aynı program dosyasına, donanım servislerini taşıyan ek runtime dosyalarını (`ux_canvas2d.js`, `ux_input.js`, `ux_audio.js`, `ux_ai_bridge.js`, `ux_wasm_bridge.js`, `ux_loader.js`) ve bir `index.html` giriş sayfası ekler.

Üretilen program dosyasının sonunda `globalThis.uxbMain` tanımlanır ve `uxb.autoRun` değeri `false` değilse `main()` çağrılır. Bu davranış bilinçli bir sözleşme noktasıdır: QuickJS gibi programı dış host'un başlatmasını isteyen ortamlarda provider `autoRun=false` yapar ve programı host elle çağırır; tarayıcıda ise autoRun açık kalır ve sayfa yüklendiğinde program kendiliğinden koşar.

## 37.2 globalThis.uxb: sözleşme tablosu

JS hedefinin kalbi, `ux_runtime_core.js` dosyasıyla kurulan `globalThis.uxb` nesnesidir. Bu nesne bir **host sözleşmesidir** (sürüm 1): hangi ad alanlarının zorunlu olduğu, hangi davranışların hangi imzayla çağrıldığı sabittir. Tablo tamamıdır; ürettiğiniz JS kodunun hangi uxb alanını kullandığını buradan okursunuz:

| Alan | Tür | Görevi |
|---|---|---|
| `uxb.contractVersion` | sayı = 1 | sözleşme sürümü; provider'lar bunu doğrular |
| `uxb.autoRun` | mantıksal = true | false ise üretilen JS `main()`'i kendiliğinden çağırmaz |
| `uxb.provider` | donmuş nesne | bağlı sağlayıcının adı, sürümü, yetenekleri; varsayılan "unbound" |
| `uxb.exports` | nesne | BASIC yordamlarının JS'e ihraç edildiği tablo |
| `uxb.console` | servis | `setSink/print/println/formatF32/clear/lines` |
| `uxb.time` | servis | `now()` (ms) ve `timer()` (saniye) |
| `uxb.random` | servis | `seed/u32/next` |
| `uxb.lang` | servis | `typeOf/sizeOf/offsetOf/pointerOf/builtin` |
| `uxb.data` | servis | dizi kurulumu, yeniden boyutlama, yükleme/saklama, sınırlar |
| `uxb.collections` | servis | LIST/DICT/SET tutamaçları (`c<n>`) |
| `uxb.memory` | servis | 1 MiB doğrusal bellek: `load/store/copy/fill/readSequence/writeSequence` |
| `uxb.object` | servis | nesne kurulumu, sınıf kaydı, alan erişimi, sanal çağrı |
| `uxb.canvas` | servis | `screen/clear/fillRect/text` |
| `uxb.json` | servis | `parse/stringify` |
| `uxb.host` | servis | `install(callFunction)` — host çağrı köprüsü |
| `uxb.input.prompt` | async fonksiyon | INPUT sorusunun host'a taşınması |
| `uxb.system/file/net/storage/audio/input/ai/wasm` | ad alanları | sözleşmede zorunlu; provider doldurur |
| `uxb.compat` | donmuş uyum nesnesi | eski `ux` yüzeyi: print/input/cls/color/locate/rnd/... |
| `globalThis.ux` | takma ad | `uxb.compat`'a geçiş köprüsü |

Sözleşmenin fail-close ruhu burada da vardır: `uxb.lang.builtin` tablosunda tanınmayan bir yerleşik adı `UXB_JS_BUILTIN_UNSUPPORTED` hatası verir; tanımsız bir servise çağrı sessiz `undefined` dönmez, host köprüsüne (`ux.callHost`) veya hataya gider. Yani JS hedefinde "hiçbir şey olmadı" tanısı yoktur — 29.3'teki ilkenin JS yüzü.

## 37.3 uxb.lang.builtin: JS tarafındaki yerleşikler

Kısım 2 Devam'daki D.8 bölümünde 98 yerleşik çağrı adını görmüştünüz; JS hedefi bunların hesaplayan bölümünü doğrudan JS matematiğiyle yerine getirir. Aşağıdaki tablo `uxb.lang.builtin`'ın taşıdığı çekirdek kümedir — her satırda davranış, JS karşılığıyla birlikte verilmiştir:

| Ad | Davranış |
|---|---|
| `ABS(x)` | `Math.abs` |
| `SQR(x)` / `SQRT(x)` | `Math.sqrt` |
| `SIN/COS/TAN/ATN(x)` | `Math.sin/cos/tan/atan` |
| `LOG(x)` / `EXP(x)` | `Math.log` / `Math.exp` |
| `FIX(x)`, `INT(x)`, `CINT(x)`, `CLNG(x)` | kesme: `Math.trunc` |
| `CSNG(x)`, `CDBL(x)`, `VAL(x)` | sayıya çevirme: `Number(x)` |
| `SGN(x)` | `Math.sign` |
| `RND()` | `uxb.random.next()` |
| `TIMER()` | `uxb.time.timer()` |
| `ASC(s)` | ilk karakterin kodu; boş dize 0 |
| `CHR(n)` | `String.fromCharCode` |
| `STR(x)` | 16 anlamlı basamaklı sayı biçimi; F32 için 7 basamak |
| `LEN(s)` | dize uzunluğu |
| `CPLEN(s)` | UTF-16 vekil çifti duyarlı kod noktası uzunluğu |
| `LEFT(s,n)` / `RIGHT(s,n)` / `MID(s,st[,len])` | `substring`; MID 1-tabanlı |
| `INSTR(a,b)` | `indexOf+1` |
| `LCASE/UCASE/LTRIM/RTRIM/TRIM(s)` | JS dize metotları |
| `SPACE(n)` | `" ".repeat(n)` |
| `HEX/OCT/BIN(n)` | 16/8/2 tabanına yazım |
| `ROL(v,n)` / `ROR(v,n)` | 32-bit döndürme |
| `POW(a,b)` | `Math.pow` |
| `BIGINIT(kind,val)` | yalnız BIGI/BIGINT → `BigInt`; ötekiler büyük sayı DLL ister |

Büyük sayı davranışı dikkat gerektirir: JS hedefinde `BIGINIT` yalnız tamsayı ailesini (BIGI/BIGINT) `BigInt` ile karşılar; BIGF/BIGD/BALL hesapları çalışma anı büyük sayı DLL'ine aittir ve JS'te `UXB_BIG_RUNTIME_REQUIRED` ile bildirilir. Bu, 34.3'teki "hesap yerli, servis çağrı" kuralının büyük sayı ailesindeki yansımasıdır.

`uxb.lang.sizeOf` tablosu da sözleşmenin parçasıdır: `I8/U8/BOOLEAN` 1, `I16/U16` 2, `I32/U32/F32` 4, `I64/U64/F64/PTR` 8, `ANY/BIGINT` 16, `BIGF/BIGD` 32 bayt. Yerleşim kaydı olmayan bir tip için `UXB_SIZEOF_LAYOUT_MISSING` hatası verilir; `offsetOf` ve `pointerOf` JS hedefinde bilinçli olarak reddedilir (`UXB_OFFSETOF_METADATA_REQUIRED`, `UXB_POINTER_UNAVAILABLE`) — çünkü JS ortamında gerçek adres kavramı yoktur ve adres taklidi yapmak, 29.3'ün yasakladığı sessizlik olurdu.

## 37.4 Bellek ve konsol sözleşmesi

JS hedefinin bellek modeli, 1 MiB'lik bir `Uint8Array` üzerinde kuruludur: `uxb.memory.size = 1048576`. PEEK/POKE ailesinin JS eşleniği `load(mode, addr, width)` / `store(mode, addr, value, width)` çiftidir; genişlikler 1/2/4/8 bayttır ve okumalar little-endian'dır. `AUTO` ve `VIRTUAL` modları bu bellek üzerinde serbesttir; `NATIVE` modu JS hedefinde anlamlı değildir ve `UXB_JS_NATIVE_MEMORY_UNAVAILABLE` hatası verir — süreç belleği diye bir şey yoktur ve uydurulmaz. Sınır dışı erişim `UXB_MEMORY_RANGE` hatasıdır. Dizi-bellek köprüsü `memoryRefArray` ile kurulur: dizinin bellek görünümü, element boyutu ve uzunluğu taşıyan bir referans nesnesi üretilir; `load/store/copy/fill` bu referansları anlayıp doğrudan dizinin üstünde çalışır.

Konsol sözleşmesi üç halkalı bir zincirdir: üretilen JS'te `PRINT`, `ux.print(...)` çağrısına iner; `ux`, `uxb.compat`'ın takma adıdır ve çağrıyı `uxb.console.print`'e taşır; konsol servisi metni önce kendi tamponuna (`pending`) yazar, satır sonu geldiğinde tüm satırı çıkış kanalına iter. Çıkış kanalı bir **sink**'tir: `write` veya `writeLine` metodu taşıyan her nesne sink olabilir (`uxb.console.setSink`); sink yoksa tarayıcıda `<pre id="uxb-console">` elemanı, Node/QuickJS'te standart konsol kullanılır. Bu zincirin size sunduğu yetenek şudur: programınızın PRINT çıktısını kendi uygulamanızın içine yönlendirmek için bir sink yazmanız yeterlidir — derleyici tarafında hiçbir şey değişmez.

## 37.5 Hata akışı ve QuickJS provider

TRY/CATCH/THROW/ASSERT'ın JS karşılığı iki gizli değişkenle taşınır: `__mir_exc_active` ve `__mir_exc_value`. Yükseltilmiş bir THROW, fonksiyonun dönüş noktasında `throw new Error(String(__mir_exc_value))`'e dönüşür; yakalanmamış hata, `main().catch(...)` zarfıyla "uXBasic runtime error:" önekli mesaja ve konsola taşınır. GOSUB derinliği 16384'te sınırlanır (`UXB_GOSUB_STACK_LIMIT`). Bu düzenin anlamı şudur: Kısım 2'de öğrendiğiniz istisna modeli, JS hedefinde de aynı semantiği taşır — hangi hata kodunun (1001 THROW, 1002 ASSERT) hangi `__ERR_*` alanına düştüğü 41. bölümde açılan tablodur ve JS hedefi bu tabloya uyar.

JS hedefinin tarayıcı dışı yurdu QuickJS'tir. `runtime_ext/uxjsruntime` kütüphanesi QuickJS'i yerleştirir (sürüm kilidi `quickjs.lock.json` ile sabit) ve üç adımlı bir kurulum yapar: önce C host `__uxbNative` köprüsünü kurar, sonra `ux_runtime_core.js`'i çalıştırıp `globalThis.uxb`'yi kurar, en son QuickJS provider'ı (`ux_runtime_quickjs.js`) bağlanır. Provider `uxb.provider` alanını `{name:"quickjs", apiVersion, capabilities:["console","time","random","jobs","json"]}` olarak dondurur, `autoRun`'u `false` yapar ve konsolu native host'a bağlar. Host çağrıları JSON zarfıyla gidip gelir: `nativeHost.hostCall(name, jsonArgs)` → `{ok, value|error}`. Yani QuickJS'te çalışan bir program, tarayıcıdaki aynı programdır; yalnız provider değişmiştir ve provider farkı `uxb.provider` alanından okunur.

---

# Bölüm 38 — WASM Hedefi: Doğrusal Bellek

## 38.1 Hattın dört durağı

WASM hedefi dört duraklı bir hattır: **MIR → WAT → wat2wasm → çalışma anı**. Derleyici doğrulanmış MIR'ı WAT metnine indirir (`--emit-wat` bu metni diskte görmenizi sağlar); ikili `.wasm` isteniyorsa WABT araç setinin `wat2wasm` aracı WAT'ı derler (`--wat2wasm <yol>` veya `UXB_WAT2WASM` ortam değişkeniyle konum verilir; ikisi de yoksa PATH'te aranır); üretilen ikili ya tarayıcıda `WebAssembly.instantiate` ile ya da yerli tarafta `uxwasmrt` kütüphanesiyle (wasmtime v45.0.3 çalışma anı) yürütülür. Kural nettir: `--emit-wasm` ikili ister ve ikili için `wat2wasm` zorunludur — araç yoksa derleme durur; salt `--emit-wat` isteklerinde araç aranmaz, WAT metni yeterlidir.

WAT'ı bir ara ürün olarak değerlendirmeyi öğrenin. `.wat` dosyası, WASM'ın insan-okur metin biçimidir; dosyayı açtığınızda derleyicinin hesap çekirdeğini hangi ayrıntıyla indirdiğini görürsünüz: `i32.add`, `i64.load`, `f64.mul` gibi işlemler, `br_if` döngü atlama kararları, `call` ile host import çağrıları. 34.3'teki tabloyu hatırlayın: hesap yerlidir (WAT'ta doğrudan işlem), servis çağrıdır (WAT'ta import). WASM hedefi bu bölünmenin en temiz sergilendiği yerdir.

## 38.2 Doğrusal bellek haritası

WASM'ın belleği, büyüklüğü sayfa (64 KiB) biriminde belirtilen tek bir doğrusal alandır. uXBasic'in WASM hedefi 20 sayfalık (1,25 MiB) bir bellek açar ve bu alanı üç bölgeye böler:

| Sayfalar | Bölge | Görevi |
|---|---|---|
| 0-15 | VIRTUAL kum havuzu (1 MiB) | VIRTUAL bellek modunun alanı; `$uxb_mem_virtual_size` globali sınırı tutar |
| 16 | okuma dizisi tamponu (64 KiB) | toplu bellek okuma (read-sequence) aradeğeri |
| 17-19 | UNION hücreleri | her biri 256 bayt; UNION değeri saklama bölgesi (taban adres 1114112) |

Sınır denetimi `uxb_mem_check` yardımcısıyla yapılır: her erişim kendi bölgesinin sınırları içinde mi diye bakılır, dışarı taşma trap üretir. Bellek modlarının WASM'deki davranışı 34.4'te tabloya bağlanmıştı; burada tek satırla pekiştirelim: `AUTO` ve `VIRTUAL` bu harita üzerinde çalışır, `NATIVE` ise WASM'de yoktur ve gerçeklemesi `unreachable` (trap) olur — çünkü WASM ortamında süreç belleği kavramı bulunmaz ve uydurulması, sessiz yanlış davranış olurdu.

VIRTUAL boyut gramerini Kısım 2 Devam'daki D.6 bölümünde görmüştünüz: `2M`, `16G` gibi K/M/G/T sonekli yazımlar. WASM hedefinde bu yazımın ayrıştırıcısı motor başına ayrı çalışır ve değeri 1 MiB kum havuzuna sıkıştırır; yani WASM'de VIRTUAL programınızın "disk backing'li dev alanı" değil, "1 MiB'lik güvenceli alan"dır. Hedef farkını tasarımın başında bilin: bellek açlığı olan işleri yerli hedefte planlayın.

## 38.3 Metin modeli: 16 baytlık tanımlayıcı

WASM'ın belleğinde metnin temsili kesin bir sözleşmeye bağlıdır: her metin **16 baytlık bir tanımlayıcıyla** yaşar — dört adet 32-bit alan: işaretçi (ptr), bayt uzunluğu (byte_len), kapasite (capacity) ve bayraklar (flags). Metnin kendisi UTF-8 olarak bellekte durur. Bu sözleşmenin üstünde çalışma anı metin fonksiyonları dizisi yer alır: tahsis (ALLOC), kapasite rezervi (RESERVE), atama (ASSIGN), klon (CLONE), ekleme (APPEND), dilim (SLICE), karşılaştırma (COMPARE), serbest bırakma (RELEASE) ve UTF-8 geçerlilik denetimi (UTF8_VALIDATE).

Bu modelin size iki pratik sonucu vardır. Birincisi: `LEN`'in metinlerin **kod noktası** saydığını, bayt saymadığını biliyorsunuz (Kısım 2 Devam, D.8); WASM'de metin belleği bayt bazlıdır ve tanımlayıcının `byte_len` alanı bayt uzunluğudur — iki kavramı karıştırmamak için `CPLEN` (kod noktası) ve `LEN`'i davranışına göre kullanın. İkincisi: WASM adresi yerli x64 işaretçisi değildir; `VARPTR`/PEEK/POKE adresleri hedefin kendi adres modeline tabidir ve hedefler arasında sayı olarak aktarılmaz. Kısım 2 Devam'daki D.6 bölümünde "adres hedefe aittir" kuralını görmüştünüz; WASM bu kuralın en sıkı uygulandığı hedeftir.

## 38.4 Import köprüsü: host_call4 ve host_call16

WASM modülü dış dünyayla yalnız **import** yoluyla konuşur. uXBasic'in WASM üreticisi her modüle şu import satırlarını yazar:

```text
(import "ux" "host_call4")   (import "ux" "host_call16")
(import "ux" "print_i32")    (import "ux" "print_f64")
```

`host_call4` küçük servisler için numara tabanlı bir dağıtıcıdır; `host_call16` nesne işlemleri için ikisiyle çalışır. İki tabloyu da bilmek, JS köprüsünün ne yaptığını okumanızı sağlar:

| host_call4 numarası | Servis |
|---|---|
| 1 | PRINT tamsayı (`print_i32`) |
| 1000 | satır sonu |
| 3 / 4 / 5 | TIMER / RND / tohumlama |
| 10-17 | ABS, SQR, SIN, COS, TAN, ATN, LOG, EXP |
| 80-84 | dizi işlemleri: ARRAY_NEW/LOAD/STORE/LBOUND/UBOUND |

| host_call16 numarası | Servis |
|---|---|
| 90 | OBJECT_NEW — kurucu zinciriyle nesne kurulumu |
| 91 / 92 | FIELD_LOAD / FIELD_STORE |
| 94 | sanal çağrı (vtable slotuyla) |
| 95 | DELETE — yıkıcı zinciriyle nesne ömrünün kapanışı |

JS tarafında bu import'ları sağlayan köprü `globalThis.uxbWasmImports` tablosudur; tabloya bağlanmayan bir numara, host'un kendi `uxbHostCall4` fonksiyonuna düşer, o da yoksa hatayla biter — fail-close yine yanımızda. Bu tabloların pedagojik değeri şudur: WASM'de bir PRINT ne demektir? Cevap: modülün `print_i32` import'una `42` ile çağrı yapmak ve JS host'unun o sayıyı konsola yazması. Aritmetik modülün içindedir; dünya dışarıdadır. WASM hedefini anlamanın tümü budur.

## 38.5 Yerli tarafta çalıştırma: uxwasmrt

Üretilen `.wasm` dosyasını tarayıcı dışında çalıştırmak için `uxwasmrt` kütüphanesi vardır: wasmtime v45.0.3 çalışma anının C API'sini saran bir köprü. Yüzeyi kısadır ve adları görevini söyler: dosya doğrulama (`validate_file`), açma (`open_file`), ihraç denetimi (`has_export`), çağrı (`call_i32_0..call_i32_4` — argüman sayısına göre beş biçim) ve son hata metni (`last_error`). Bağımlılık sürümleri `wasm.lock.json` ile sabitlenmiştir (wasmtime v45.0.3, wabt 1.0.41). Bu kütüphane Kısım 3'ün 24. bölümünde handle disipliniyle tanıtılmıştı; burada onun WASM hattındaki yerini gördünüz: aynı ikili, iki farklı yurtta (tarayıcı ve yerli süreç) iki farklı çalışma anıyla yaşar ve hangi yurtta olduğunuzu, hangi host import'larının karşılandığından okursunuz.

---

# Bölüm 39 — Tarayıcı Paketi ve Web Manifest

## 39.1 %%PP B dünyası: manifest komutları

Kısım 2 Devam'daki D.2 bölümünde ön işlemcinin B kümesini listelemiştik; bu bölüm o listeyi iş yapar hale getiriyor. `%%PP B` seçildiğinde, kaynak dosyanızın içine yazdığınız yönergeler bir **web manifest'i** doldurur ve tarayıcı paketi o manifest'e göre kurulur. Manifest komutları tablodadır; "Yazdığı alan" sütunu, komutun manifest'te doldurduğu anahtarı gösterir:

| Komut | Yazdığı alan | Görevi |
|---|---|---|
| `%%BUNDLE_NAME ad` | `bundle.name` | paket adı |
| `%%BUNDLE_VERSION v` | `bundle.version` | paket sürümü |
| `%%BUNDLE_ID id` | `bundle.id` | paket kimliği |
| `%%AUTHOR ad` | `bundle.author` | yazar |
| `%%LICENSE metin` | `bundle.license` | lisans |
| `%%BUILD_ID id` | `bundle.buildId` | derleme kimliği |
| `%%SANDBOX_ROOT yol` | `sandbox.root` | kum havuzu kökü (yol normalleştirilir) |
| `%%BROWSER_ENTRY yol` | `entries.html` | giriş HTML dosyası |
| `%%SCRIPT_ENTRY yol` | `entries.js` | giriş JS dosyası |
| `%%STYLE_ENTRY yol` | `entries.css` | giriş CSS dosyası |
| `%%DATA_JSON yol` | `files.dataJson` | veri dosyası |
| `%%CSP metin` | `security.csp` | içerik güvenlik politikası |
| `%%SECURITY_NOTE metin` | `security.note.<n>` | güvenlik notu |
| `%%CAPABILITY ad ON/OFF` | `capabilities.<ad>` | yetenek anahtarı |
| `%%EXPORT_BASIC fn AS "imza"` | `exports.<fn>` | BASIC fonksiyonunu JS'e ihraç |
| `%%API_ENDPOINT takmaad method url` | `api.<takmaad>` | API uç noktası bildirimi |
| `%%ROUTE ad yol` | `routes.<ad>` | rota bildirimi |
| `%%REQUIRE_ASSET kaynak AS hedef` | asset kaydı | zorunlu varlık |
| `%%HOST_IMPORT mod AS takmaad SIG "imza"` | `hostImports.<mod>` | host fonksiyonu importu |
| `%%GEN_FILE yol tür` | `files.generated.<yol>` | üretilecek dosya |
| `%%FEATURE ad` | `features.<ad>` | özellik bayrağı |
| `%%TEST_EXPECT değer` | `tests.expect.<n>` | test beklentisi |
| `%%DOC anahtar değer` | `docs.<anahtar>` | belge alanı |

Manifestin güvenlik anlık görüntüsü her komut sonrası güncellenir: `security.rawJs`, `security.rawWat`, `security.safePaths`, `security.requireHostBinding`, `security.programmerResponsible`. Varsayılanlar güveni koda değil disipline yükler: `safePaths=1`, `requireHostBinding=1`. Bu alanların anlamı şudur: ham JS veya ham WAT gövdesi taşımak için kapılar vardır (aşağıda), ama her kapı güvenlik anlık görüntüsünde görünürdür — paketi inceleyen biri, hangi gövdenin ham olduğunu manifest'ten okur.

## 39.2 Blok komutları: gövde yakalama

Manifest komutları tek satırlık bildirimlerdi; **blok komutları** ise çok satırlı gövdeleri yakalar. Kapanış kuralları sabittir: her `..._BEGIN` kendi `..._END`'i ile kapanır; kapanışsız blok `META_BLOCK_END_MISSING` tanısı verir. Tablo tamamıdır:

| Komut | Hedef | Varsayılan bölüm | Kapanış |
|---|---|---|---|
| `%%HTML_BEGIN` | HTML | BODY | `%%HTML_END` |
| `%%CSS_BEGIN` | CSS | RAW | `%%CSS_END` |
| `%%JS_BEGIN` | JS | RAW | `%%JS_END` |
| `%%WAT_BEGIN` | WAT | RAW | `%%WAT_END` |
| `%%WAT_FUNC_BEGIN` | WAT_FUNC | RAW | `%%WAT_FUNC_END` |
| `%%WASM_HOST_JS_BEGIN` | WASM_HOST_JS | RAW | `%%WASM_HOST_JS_END` |
| `%%JSON_BEGIN` / `%%JSON_ARRAY_BEGIN` | JSON / JSON_ARRAY | RAW | `%%JSON_END` / `%%JSON_ARRAY_END` |
| `%%MD_BEGIN` | MD | RAW | `%%MD_END` |
| `%%TEMPLATE_BEGIN` | TEMPLATE | RAW | `%%TEMPLATE_END` |
| `%%SECTION` | SECTION | RAW | `%%ENDSECTION` |
| `%%GEN_BLOCK` | GEN | DEFAULT | `%%GEN_END` |

Bölüm sütunu, blok içeriğinin HTML'de hangi yuvara yerleşeceğini özetleyen kategori adlarındandır: HEAD, BODY, RUNTIME, IMPORTS, MAIN_PRE, RAW, DEFAULT, MODULE, BOOT, AFTER_LOAD. Ham gövde kapıları iki kurala bağlıdır: JS ve WASM_HOST_JS gövdeleri `allowRawJs`, WAT ve WAT_FUNC gövdeleri `allowRawWat` izni ister; izin yoksa `RAW_JS_PAYLOAD_NOT_ALLOWED_FOR_TARGET` / `RAW_WAT_PAYLOAD_NOT_ALLOWED_FOR_TARGET` tanısı alır. Yani ham JavaScript gömmek teknik olarak mümkündür ve istisna olarak tasarlanmıştır — kural, istisnayı gizlemeyi değil, görünür kılmayı sever.

## 39.3 Üretilen sayfanın yükleme sırası

Tarayıcı paketi üretildiğinde, `index.html` şu sırayla yükler; bu sıra, sayfada bir sorun göründüğünde nereye bakacağınızı belirler:

1. `<pre id="uxb-console">` çıktı elemanı ve CSS (%%CSS_BEGIN gövdeleri dahil) yerleşir; %%HTML_BEGIN gövdeleri HEAD/BODY bölümlerine yazılır.
2. `<script src=".../ux_runtime_core.js">` yüklenir — `globalThis.uxb` sözleşmesi kurulur.
3. `<script src=".../program.js">` yüklenir — üretilen program; açılışında `const uxb = globalThis.uxb` denetimi yapılır, sözleşme yoksa `UXB_GLOBALTHIS_UXB_RUNTIME_MISSING` hatası verilir.
4. WASM ürünü varsa `globalThis.uxbWasmPath` ayarlanır ve ikili `WebAssembly.instantiate` ile yüklenip `globalThis.uxbWasm`'a bağlanır.
5. Satır içi script blokları yazılır: JS gövdeleri + WASM_HOST_JS gövdeleri.
6. Program dosyasının sonu yürütülür: yordamlar `uxb.exports`'a yazılır, sınıflar `ux.registerClass` ile kaydedilir, `uxbMain` tanımlanır ve autoRun açıksa `main().catch(...)` çağrılır.
7. `%%GEN_BLOCK` ürünleri diske yazılır; manifest JSON'u (`target`, `html`, `runtime_js`, `js`, `wat`, `wasm`, blok ve varlık listeleri) kaydedilir.

Sırayı okumanın pratik değeri şudur: "sayfam bomboş" şikâyeti çoğu zaman 2. veya 3. adımdadır — runtime dosyası yolu yanlış ya da program dosyası eksik; "konsol çıktısı gelmiyor" 1. adımdadır — `<pre id="uxb-console">` elemanı CSS ile gizlenmiş olabilir. Yükleme sırasını bilmek, tarayıcı paketini karne değil harita gibi kullanmanızı sağlar.

## 39.4 Tam bir örnek

Şimdi B kümesini baştan sona kullanan gerçek bir paket kaynağı görelim — komutlar, bloklar ve BASIC kodu aynı dosyada yaşar:

```basic
%%PP B
%%TARGET WEB
%%BUNDLE_NAME sayac
%%BUNDLE_VERSION 1.0.0
%%CAPABILITY console ON
%%EXPORT_BASIC ToplaToplam AS "I32(I32,I32)"
%%HOST_IMPORT env.print_i32 AS host_print SIG "I32(I32)"
%%HTML_BEGIN
<div id="baslik">Sayac Paketi</div>
%%HTML_END
%%JS_BEGIN
console.log("JS govdesi: paket yukleniyor");
%%JS_END
DIM girdi AS I32 = 20
PRINT "uXBasic tarafindan: "; girdi
FUNCTION ToplaToplam(a AS I32, b AS I32) AS I32
    RETURN a + b
END FUNCTION
```

Bu kaynak `--emit-browser` ile paketlendiğinde: manifest, `bundle`, `capabilities.console`, `exports.ToplaToplam` (JS'ten çağrılabilir, imza `I32(I32,I32)`) ve `hostImports.env` kayıtlarını taşır; HTML gövdesi `<div id="baslik">`'ı sayfaya yazar; JS gövdesi satır içi script olarak yazdırılır; BASIC programı `output.js`'te derlenir ve konsola `uXBasic tarafindan: 20` yollar. `%%EXPORT_BASIC` sayesinde web sayfanızın kendi JS'i `uxb.exports.ToplaToplam(2, 3)` ile BASIC fonksiyonunuzu çağırabilir; `%%HOST_IMPORT` sayesinde WASM hedefi `ux.host_call4` importunu `host_print` takma adıyla kullanabilir. İki yönlü köprü — JS'ten BASIC'e ihraç, BASIC'ten JS'e import — tek dosyada, tek manifest'te kurulur; bu, tarayıcı paketinin tüm mimarisinin özüdür.

---
# Bölüm 40 — Tanı Sistemi: Üç Kimlik Katmanı

## 40.1 Üç katmanlı kimlik

uXBasic'te her hata, kimliğini üç katmandan birinde taşır ve üçünü de ayırt etmek, hata okuma becerisinin temelidir. **Katman bir: aşama kodları** — hangi kapının söylediği: `LEX_*` (lexer), `PARSER_ERROR`/`PARSER_STMT_FAIL` (parser), `SEM_E_*` (semantic). **Katman iki: mesaj kataloğu kodları** — mesaj merkezinin numaraları: `E.xxxx` aralığı ve adlandırılmış `UXB_*` kodları (`UXB_CALL_PAREN_REQUIRED` gibi). **Katman üç: çalışma anı sayısal kodları** — program koşarken üretilen sayılar: THROW 1001, ASSERT 1002, dosya hataları 7xxx, yorumlayıcı kodları 5101-5117. Bir hatayı ele aldığınızda önce hangi katmanda olduğunu okursunuz; katman, sorumlunun kim olduğunu söyler: derleyicinin hangi kapısı, mesaj merkezi mi, programınızın çalışma anı mı.

Bu bölüm katman bir ve ikiye, 41. bölüm katman üçe ayrılır. 42. bölümde ise gerçek mesaj metinlerinin sözlüğüyle kitabı kapatıyoruz. Üç bölümün ortak amacı tek cümledir: **hatayı yazı olarak değil, kuralları bilerek okuyun.**

## 40.2 Lexer tanıları: altı kod

Lexer'ın dünyası küçüktür ve tanı kümesi de öyledir: altı kod. Token'ın dilbilgisiyle ilgili her sorun bu altıya indirgenir; aşağıdaki tablo her kodun tam olarak ne zaman üretildiğini ve mesaj metnini verir:

| Kod | Ne zaman | Mesaj |
|---|---|---|
| `LEX_UNTERMINATED_STRING` | çift tırnaklı dize satır sonunda kapanmadan biter | `unterminated string literal` |
| `LEX_INVALID_NUMBER` | sayı ön eki (`&H`, `&O`, `0X`, `&B`, `%B`, `0B`) basamaksız biter | `numeric/binary literal requires digits` |
| `LEX_FORBIDDEN_KEYWORD` | yasak tanıtıcı formu yazılır | `forbidden keyword form: <s>` |
| `LEX_UNKNOWN_CHAR` | tanınmayan karakter (Türkçe harf, `$` vb.) | `unknown character: <ch>` |
| `LEX_PREPROCESS_LEGACY_DEPRECATED` | eski doğrudan lexer giriş yolu çağrılır | kullanım uyarısı |
| `LEX_PREPROCESS_FAILED` | ön işlemci başarısız; detay motordan taşınır | `preprocess fail [dosya:satır] detay` |

Altı kodun size söylediği meta-kural şudur: lexer'ın bir sorunla karşılaştığında kendi turunu bitirdiğini, yani karakter düzeyindeki sorunların parser'a sızmaması gerektiğini. Kısım 2 Devam'daki D.1 bölümünde lexer'ın kurallarını (yalnız çift tırnak, yalnız `""` kaçışı, ASCII tanıtıcı yasası, sayı ön ek tabloları) vermiştik; bu altı kod o kuralların ihlal dedektörleridir. Örneğin `DIM ßey AS I32` yazdığınızda alacağınız `unknown character` mesajı, D.1'deki "tanıtıcıda yalnız ASCII harf, rakam ve alt çizgi" kuralının işletilmesidir.

## 40.3 Parser tanıları: biçim okuma sanatı

Parser hatalarının hepsi tek bir zarf biçimi taşır; bu biçimi bir kez çözen okuyucu, ömrü boyunca her parser hatasını söker:

```text
[KOD] [satır:sütun] detay near TÜR('lexeme') @satır:sütun
```

Dört alanı tek tek okuyalım. **KOD**: boşsa varsayılan `PARSER_ERROR` gelir; deyim düzeyinde başarısızlıklar `PARSER_STMT_FAIL` zarfıyla sarılır; dört adet adlandırılmış kod (`UXB_CALL_PAREN_REQUIRED`, `UXB_CONST_ASSIGNMENT`, `UXB_MIXED_STRING_NUMERIC`, `UXB_FFI_ARGUMENT_TYPE_LIST`) özel kuralların dedektörleridir. **[satır:sütun]**: köşeli parantez içinde, hatanın algılandığı konum. **detay**: kuralın kendisi — "missing THEN", "DIM: identifier expected" gibi. **near TÜR('lexeme') @satır:sütun**: hatanın görüldüğü token'ın türü, metni ve konumu.

Gerçek bir örnek üzerinde dörtlüyü parçalayalım:

```text
[PARSER_STMT_FAIL] [1:13] CONST: missing = near KEYWORD('AS') @1:13
```

Okunuşu şöyledir: deyim düzeyinde bir kural ihlali var; 1. satır 13. sütunda algılandı; kural şuydu "CONST'ta = eksik"; neden gördü çünkü orada `AS` anahtar kelimesi vardı. Yani kodunuzu değil, **beklenen ile bulunanın farkını** okudunuz: derleyici `=` bekliyordu, `AS` buldu. Parser mesajlarının tümü bu fark diliyle konuşur — 42. bölümdeki sözlük, bu dilin kelime listesidir.

Hata limiti kuralını da bilin: derleyici varsayılan olarak en çok 20 hata bildirir (`--error-limit` ile 1..1000000 arası ayarlanır); limit dolduğunda bildirim durur ve mesaj özeti "kaç hata, ilki neydi" bilgisini verir. İlk hata çoğu zaman sonraki alanı da düzeltir: `missing END IF` bir düzeltmeyle üç kaybolan hatayla sonuçlanır. Bu yüzden alışkanlık şudur: **limit bitse de ilk hatadan başlayın.**

## 40.4 Semantic tanıları: SEM_E kodları

Semantic kapılarının tanıları `SEM_E_*` kodlarıyla etiketlenir ve mesajların başına `semantic-step3: ` öneki biner. Yirmi kodun tamamı aşağıdadır; her satırda kodun ne için üretildiği verilmiştir:

| Kod | Üretildiği durum |
|---|---|
| `SEM_E_INVALID_CALL` | slot/THREAD/PIPE hedefi yok, slot numarası 0..255 dışında, SHELL seçenek ihlali, kapalı dosyaya PRINT#, boş çağrı hedefi |
| `SEM_E_UNKNOWN_TYPE` | çözülemeyen tip başvurusu; kütüphane tipi manifesti include edilemedi |
| `SEM_E_TYPE_MISMATCH` | atama/parametre tip uyuşmazlığı; CATCH değişkeni tipi; ENUM taban/değer ihlali |
| `SEM_E_UNKNOWN_SYMBOL` | bilinmeyen sembol: tanımsız değişken, bilinmeyen etiket, eksik enum üye adı |
| `SEM_E_DUPLICATE_SYMBOL` | aynı adın ikinci tanımı: enum üyesi, enum değeri, ad çatışması |
| `SEM_E_TYPE_UNKNOWN_LEAK` | çıkarılan tipi belirsiz düğümden sızan bilinmeyen tip |
| `SEM_E_TYPE_ERROR_LEAK` | hatalı tip taşıyan düğümün başka kapıya sızması |
| `SEM_E_MISSING_LAYOUT` | bellek yerleşimi olmayan tipin kullanımı |
| `SEM_E_NATIVE_ONLY_TARGET` | yalnız yerli hedefte serbest bir düğümün yabancı hedefte görünmesi |
| `SEM_E_SCOPE_ESCAPE` | kapsam kaçışı (ayrılmış kod) |
| `SEM_E_INVALID_CAST` | geçersiz dönüştürme (ayrılmış kod) |
| `SEM_E_UNKNOWN_FIELD` | bilinmeyen alan (ayrılmış kod) |
| `SEM_E_UNKNOWN_METHOD` | bilinmeyen metot (ayrılmış kod) |
| `SEM_E_BAD_ARG_COUNT` | argüman sayısı uyuşmazlığı (ayrılmış kod) |
| `SEM_E_BAD_RETURN_TYPE` | dönüş tipi uyuşmazlığı (ayrılmış kod) |
| `SEM_E_WASM_UNSUPPORTED` | WASM'de desteklenmeyen düğüm (ayrılmış kod) |
| `SEM_E_RESERVED_NODE` | rezerv düğüm (ayrılmış kod) |
| `SEM_E_DIAGNOSTIC_ONLY_NODE` | yalnız tanı taşıyan düğüm (ayrılmış kod) |
| `SEM_E_INVALID_SLOT_RANGE` | slot aralığı ihlali (ayrılmış ad; bugünkü eş mesaj `SEM_E_INVALID_CALL` ile verilir) |

Tabloyu okumanın bir çıkarımı şudur: etkin üretimi olan dokuz kod, semantic'in gerçek dedektörleridir; "ayrılmış kod" işaretli on kod, kimlik sisteminin sabit altyapısıdır ve günlük hayatta eşdeğer mesajları başka kodla taşınır (örneğin slot aralığı ihlali `SEM_E_INVALID_CALL` etiketiyle gelir). Bu ayrımı bilmek, hata raporundaki bir kodu ararken yanlış gölgeye düşmenizi önler.

Semantic kapısı başarısız olduğunda terminal çıktısı `Semantic gate basarisiz: <yerelleştirilmiş mesaj>` biçimindedir ve çıkış kodu 1'dir; ayrıca `UXB_SEMANTIC_FAILED` birleşik tanısı birleşik döküme yazılır. Adlandırılmış özel kodlar da bu katmandan geçer: örneğin `UXB_CONST_ASSIGNMENT: cannot assign to CONST X` — sabite atama kuralının dedektörü.

## 40.5 Çalışma anı sayısal kodları: aralıklar

Program koşarken üretilen hataların kimliği sayıdır ve sayılar aralıklara bölünmüştür; aralığı bilmek, kodu görür görmez ailesini tanımanızı sağlar:

| Aralık/değer | Aile | Örnekler |
|---|---|---|
| 1001 / 1002 / 1099 | istisna durumu kodları | THROW=1001, ASSERT=1002, genel RUNTIME=1099 |
| 5101-5117 | yorumlayıcı hataları | `DIVIDE_BY_ZERO`, `IO_ERROR`, `EXECUTION_LIMIT` |
| 5198 / 5199 | kilit ve program sonu | `LOCK_FATAL`; 5199 hata değil, bitiş sinyalidir |
| 5201-5209 | çalışma anı servisleri | servis düzeyi başarısızlıkları |
| 7000-7999 | dosya işlemleri | 7012 dosya bulunamadı, 7006 okunabilir olmayan mod |
| 1001-1008 | MIR doğrulayıcı | MIR kurallarının ihlalleri |

Dosya ailesinin mesajları hem sayı hem metin taşır: `exec: OPEN failed (7012) file not found` — parantez içindeki sayı kimlik, sonraki metin tanımdır. 5199'un "hata değil sinyal" olduğunu özellikle not edin: programın bitişi bir hata koduyla temsil edilir ama TRY/CATCH onu hata olarak görmez; bu, 41. bölümdeki istisna durumunun tasarım detayıdır.

## 40.6 Birleşik tanı zarfı: uxb.diagnostics.v1

Tüm katmanların tanıları tek bir veri modelinde toplanır: `UXBDiagnostic` kaydı. Alanları şunlardır: `code`, `severity` (1 bilgi, 2 uyarı, 3 hata, 4 ölümcül), `layer`, `phase`, `messageTr`, `messageEn`, `sourceFile`, `lineNo`, `colNo`, `length`, `relatedSurface`, `hintTr`, `hintEn`, `occurrences`. Aynı tanı birden çok kez üretilirse yeni satır açılmaz, `occurrences` sayacı artar — tekrar eden yüz hata, raporda tek satırdır. Bu modelin JSON karşılığı şema adıyla teslim edilir: `uxb.diagnostics.v1`:

```json
{
  "schema": "uxb.diagnostics.v1",
  "count": 1,
  "error_count": 1,
  "error_limit": 20,
  "error_limit_reached": false,
  "strict": false,
  "diagnostics": [
    {
      "code": "LEX_UNKNOWN_CHAR",
      "severity": "error",
      "layer": "lexer",
      "phase": "lex",
      "occurrences": 1,
      "message_tr": "bilinmeyen karakter",
      "message_en": "unknown character",
      "source": { "file": "oyun.uxb", "line": 3, "col": 7, "length": 1, "known": true },
      "related_surface": "",
      "hint_tr": "",
      "hint_en": ""
    }
  ]
}
```

Bu zarfın size sunduğu imkân şudur: tanı sistemini kendi araçlarınızın parçası yapabilirsiniz. `--all-diagnostics-json-out` ile zarfı alın, `diagnostics` dizisini süzün, `source` alanıyla satır numarasını editörünüze taşıyın. VS Code için hazır biçim de vardır: `--vscode-diagnostics-json-out` satır/sütun değerlerini 0-tabanlıya çevirip `range` alanlı liste üretir; editör eklentisi bu dosyayı doğrudan tüketir. Tanı sisteminin açık biçimi, onu sadece okunabilir değil, **bağlanabilir** kılar.

---

# Bölüm 41 — Çalışma Anı Hata Modeli: TRY/CATCH'ın İçyüzü

## 41.1 CATCH değişkenine ne düşer?

Kısım 2'de TRY/CATCH'ı dil yapısı olarak öğrendiniz; şimdi o yapıya gerçekte ne düştüğünü öğrenme zamanı. Sorunun cevabı çoğu BASIC kullanıcısını şaşırtır: **CATCH değişkenine hata mesajı düşmez; değişken 1 değerini taşır** — "hata yakalandı" bayrağı. Gerçek hata verileri, on bir adet `__ERR_*` gizli değişkenine yazılır. Şu program iki gerçeği de gösterir:

```basic
TRY
    THROW 404
CATCH hata
    PRINT "bayrak: "; hata
    PRINT "kod: "; __ERR_CODE
    PRINT "mesaj: "; __ERR_MESSAGE
    PRINT "satir: "; __ERR_LINE
END TRY
```

Çıktı:

```text
bayrak: 1
kod: 404
mesaj: THROW 404
satir: 2
```

On bir gizli değişkenin tam tablosu şudur; bu tablo hata işleme kodunuzun sözlüğüdür:

| Değişken | Tipti | Taşıdığı |
|---|---|---|
| `__ERR_THROWN` | sayı | 1 = THROW ile yükseltildi, 0 = motor üretti |
| `__ERR_CODE` | sayı | hata kodu: THROW'un sayı değeri, THROW'da 1001, ASSERT'te 1002 |
| `__ERR_LINE` | sayı | hatanın satırı |
| `__ERR_COL` | sayı | hatanın sütunu |
| `__ERR_VALUE` | sayı | THROW payload'ının tamsayı değeri |
| `__ERR_IS_STRING` | sayı | payload metin mi (1) sayı mı (0) |
| `__ERR_KIND` | metin | `THROW` / `ASSERT` / `RUNTIME` |
| `__ERR_MESSAGE` | metin | hata mesajının tam metni |
| `__ERR_ROUTINE` | metin | hatanın üretildiği yordamın adı |
| `__ERR_VALUE_TYPE` | metin | payload'ın tipi: `INTEGER`, `STRING` veya `FLOAT` (ASSERT'te `INTEGER`) |
| `__ERR_VALUE_TEXT` | metin | payload'ın metin karşılığı |

CATCH değişkeninin neden bayrak olduğunu anlamak için tasarımın zihnine girin: mesaj metnini değişkene koysaydınız, tip sistemi metin/sayı ayrımını CATCH başına elle yönetmek zorunda kalırdı. Bayrak + alan tablosu düzeni, tip sistemini sabit tutar ve hata verisini adıyla okunabilir kılar: `__ERR_MESSAGE` mesajdır, `__ERR_CODE` koddur — adları kendilerini anlatır. Semantic tarafı da bu düzeni korur: CATCH değişkeni örtük olarak `I32` bağlanır; onu başka tiple bildirmek isterseniz `SEM_E_TYPE_MISMATCH: CATCH variable type mismatch` tanısı alırsınız.

## 41.2 THROW ve ASSERT'ın sayısal kimliği

`THROW`'un davranışı payload tipine bağlıdır ve kural ikiliklidir: sayı verirseniz o sayı hata kodudur (`THROW 404` → `__ERR_CODE = 404`); metin verirseniz kod sabit 1001 olur (`__ERR_CODE = 1001`, `__ERR_IS_STRING = 1`). Kayan değer verilirse tamsayıya kırpılır. Mesaj metni `THROW <değer>` şablonuyla kurulur. `ASSERT` başarısızlığı ise kod 1002 ile taşınır ve mesajı `ASSERT failed` ya da kullanıcı mesajı yazıldıysa `ASSERT failed: <mesaj>` biçimindedir.

Üç istisna kuralını da bilin. **Bir:** TRY bloğunda birden çok CATCH yazabilirsiniz, yalnız **ilk CATCH işlenir** — değişken adı o ilk düğümden okunur; ikinci ve sonrakiler sessizce yok sayılır. **İki:** FINALLY, bekleyen EXIT/CONTINUE transferini saklar ve gövdesi tamamıyla çalışır; FINALLY'nin kendi transferi, saklanan transferin yerine geçer — yani FINALLY her koşulda bütünüyle çalışır. **Üç:** kilit ölümcülleri (`SELF_DEADLOCK`, `LOCK_DEADLOCK`) TRY ile yakalanamaz; kilit hataları programın süreklilik varsayımını bozan ölümcül sınıftandır. Bu üç kural, Kısım 2'de verilen TRY/CATCH kurallarının çalışma anı gerekçeleridir.

## 41.3 Motorlar arası taşınma

İstisna modelinin hedefi, parite sözleşmesine uymaktır: aynı TRY/CATCH kodu motorlarda aynı semantiği taşır. Bu iddianın gerçek kapsamı şudur (S-732, 2026-11-05 öncesinde MIR tabanlı motorlar `CATCH hata` bayrağını ve on `__ERR_*` değişkenini hiç yayınlamıyordu; AST yorumlayıcı ve legacy AST-x64 doğruydu): şimdi altı motor `tests/catch_ozel_degisken` paketinde aynı çıktıyı verir; iki bilinen sınır vardır — WASM sayısal THROW değerini taşıyamaz (`UXB_WASM_NUMERIC_EXCEPTION_UNSUPPORTED`, açık ret) ve legacy AST-x64 rutin sınırını aşan istisnayı yakalayamaz (S-160-L, açık ret). Yöntem şudur: istisna durumu iki gizli değişkenle (`__mir_exc_active`, `__mir_exc_value`) temsil edilir; THROW/ASSERT noktası ayrıca CATCH'te okunan ayrıntıları `__mir_exc_info_<alan>` değişkenlerine yazar (alan tablosu `src/mir/mir_exc_fields.fbs`; native x64'te bu alanlar iş parçacığına özel çalışma zamanı tablosundadır, eşzamanlı görevler birbirinin bilgisini ezmez); THROW/ASSERT kullanan programda her çağrı sonrası aktiflik denetimi MIR'a iner — `__mir_exc_active` doluysa akış CATCH bloğuna atlanır. x64 üretimi aynı denetimi yerli kodda yazar; JS hedefi `throw new Error(...)`'e indirger. Yakalanmayan hataların metinleri motorlarda aynı bilgiyi farklı zarfla verir — küçük bir THROW 5 programının beş motor koşusunun beklenen satırları şöyledir:

```text
AST:      THROW 5
MIR:      uncaught THROW/ASSERT 5
x64:      5
```

Aynı programın beş motor koşusunun beklenen çıktısını test ağacında karşılaştırabilirsiniz: `tests/exceptions_cross/` klasörü, THROW/ASSERT'ın motorlar arası taşınmasının kanıt dosyalarını taşır. Görev (task) hataları için ayrı bir kural geçerlidir: görev gövdesindeki hata gövdede kalır ve çağırana sızmaz; görevin başarısızlığını `TASK` yöntemleri (`WAIT/JOIN/RESULT/ERRORTEXT`) üzerinden okursunuz — Kısım 2 Devam'daki D.7 bölümünde verilen eşzamanlılık tablosunun istisna tarafı budur.

## 41.4 Hata mesajının anatomisi

Çalışma anı mesajlarının zarf biçimi sabittir; biçimi çözmeniz, mesajı parçalamanızı sağlar:

```text
exec: KIND(kod) mesaj [line satır:sütun] [routine YORDAM]
```

Alanların davranışı şudur: `KIND` boşsa `ERROR` yazılır; mesaj boşsa `execution error` yazılır; satır bilgisi sıfırsa konum parçası hiç eklenmez; rutin bilgisi varsa köşeli parantezli son parça gelir. Dosya hatası örneğiyle okuyalım: `exec: OPEN failed (7012) file not found` — önek `exec:` motorun zarfı, `OPEN failed` mesaj başlığı, `(7012)` sayısal kimlik (40.5'teki 7xxx dosya ailesi), `file not found` tanım. Bu zarfı tanımak size şu beceriyi verir: herhangi bir çalışma anı hatasının, hangi motorda üretildiğini (önek), hangi aileden olduğunu (sayı) ve ne dediğini (metin) üç saniyede ayırmanız.

---

# Bölüm 42 — Hata Mesajı Sözlüğü, i18n ve Günlükler

## 42.1 Gerçek mesaj sözlüğü

Bu bölüm, derleyicinin ve çalışma anının ürettiği gerçek mesajların sözlüğüdür; metinler dağıtım günlüklerinden ve test beklentilerinden aynen alınmıştır. Sözlüğü kullanma yönteminiz şudur: terminalinizde bir mesaj gördüğünüzde bu listede arayın; listede olmayan mesajda biçim kurallarını (40.3, 41.4) uygulayın. Mesajlar üç gruptadır: parser, semantic ve çalışma anı.

**Parser mesajları** (`[KOD] [satır:sütun] ...` zarfıyla):

| Mesaj | Ne demek, neyi düzeltirsiniz |
|---|---|
| `CONST: missing = near KEYWORD('AS')` | CONST bildiriminde `=` eksik; `CONST x AS I32 = 5` düzenini tamamlayın |
| `DECLARE: expected SUB or FUNCTION near IDENT('function')` | DECLARE sonrası SUB/FUNCTION bekleniyordu; yazımı büyük/küçük harfe dikkat edin |
| `INCLUDE: unsafe or unsupported path near STRING('...')` | INCLUDE yolu güvenlik politikası dışında; 14. bölümdeki yol kurallarını gözden geçirin |
| `missing END IF near EOF('')` | IF bloğu kapanmadı; dosya bitti ama `END IF` gelmedi |
| `THREAD: unexpected trailing tokens near KEYWORD('SLOT')` | THREAD bildiriminde fazladan token var; bildirim şablonunu kısaltın |
| `expression expected near OP('=')` | ifadenin başlayacağı yerde `=` bulundu; atamanın sağ/sol düzenini kontrol edin |
| `statement parse failed near UNKNOWN('$')` | tanınmayan karakter deyimi bozdu; lexer'ın D.1 kurallarına dönün |
| `CLASS: duplicate member name: X` | sınıfta aynı ad iki üyede kullanılmış |
| `UXB_CALL_PAREN_REQUIRED: CALL: missing ( after X; use X(...)` | CALL çağrısı parantezsiz yazılmış |
| `UXB_MIXED_STRING_NUMERIC: string and numeric operands cannot be mixed; use STR or VAL` | metin ve sayı karıştırılmış; açık dönüşüm kullanın |

**Semantic mesajları** (`semantic-step3: ` önekiyle):

| Mesaj | Ne demek, neyi düzeltirsiniz |
|---|---|
| `SEM_E_INVALID_SLOT_RANGE: slot index out of range: 300` | slot numarası 0..255 aralığında değil |
| `type: assignment cannot convert TYPE_STRING to TYPE_I32` | atama dönüşümü otomatik değil; `VAL` ile çevirin |
| `type: assignment requires explicit cast TYPE_OBJECT to TYPE_BIGD` | açık cast gerektiği yerde örtük atama yapılmış |
| `type: unknown symbol: notdeclaredvariable` | tanımsız ad; DIM/FUNCTION bildirimini ekleyin |
| `assign: left side is not writable: CALL_EXPR` | atamanın sol tarafı yazılabilir bir saklama değil; çağrı sonucuna atama yapılamaz |
| `UXB_CONST_ASSIGNMENT: cannot assign to CONST X` | sabite atama yasak |

**Çalışma anı mesajları** (`exec:` önekli):

| Mesaj | Ne demek, neyi düzeltirsiniz |
|---|---|
| `exec: Expression: Tanımlanmamış değişken: RND` | yerleşik adı parantezsiz kullanım; `RND()` yazın |
| `exec: OPEN failed (7012) file not found` | dosya yolu yok; yolu ve çalışma dizinini doğrulayın |
| `exec: INPUT# failed (7006) mode not readable` | kanal okuma modunda açılmamış; OPEN modunu INPUT yapın |
| `exec: unsupported statement kind WHILE_STMT` | kullanılan motor bu deyimi tanımıyor; deyim listesiyle motora bakın |
| `ASSERT failed: <mesaj>` | ASSERT koşulu 0 oldu; mesajı sizi gerçek kaynağa götürür |

Üç grubun ortak dersini bir cümleyle saklayın: **mesaj, sorunun adresidir, olayın değil.** "missing END IF" size sorunun satırını değil, kuralın ihlal edildiği anı söyler; gerçek kaynak çoğu zaman birkaç satır yukarıdadır. Konum bilgisiyle kural bilgisi birlikte okunur: `[3:1] missing END IF` derken 3. satırda bloğun kapanması bekleniyordu; `IF`'in başladığı satırı siz bulun.

## 42.2 Mesaj dili: i18n

Tanı mesajları iki dilde üretilir: Türkçe (`messageTr`) ve İngilizce (`messageEn`). Dil seçimi komut satırından yapılır: `--message-lang` veya `--language`; geçerli adlar `tr/turkish/turkce` ve `en/english` ailesidir; varsayılan `en`'dir. Desteklenmeyen bir dil adı yazılırsa derleyici İngilizce'ye düşer ve `UXB_I18N_LANG_UNSUPPORTED` uyarısı basar — sessiz düşüş yoktur. Türkçe tercihi için hem `--language tr` hem `--language=tr` biçimleri geçerlidir.

Mesaj kataloğunun iki katmanı vardır. Gömülü katalog, `E.0001`-`E.0800` aralığındaki kodlar ve adlandırılmış `UXB_*` kodları için iki dilli metin taşır. Üstüne, `--error-language-file` (kısaltması `-elf`) ile CSV katmanı ekleyebilirsiniz: biçim `code;class;message_en;message_tr`, `#` ile başlayan satırlar yorumdur, kod eşleştiğinde gömülü metnin üzerine yazılır. Şablonu depoda hazır bulunur: `src/error_i18n_template.csv`. Bu katmanın size sunduğu imkân şudur: ekibinizin terminolojisini (örneğin "yordam" yerine "prosedür" diyorsanız) derleyicinin mesajlarına yansıtabilirsiniz — derleyiciyi kendi sözlüğünüze alıştırırsınız.

Terminal biçimini de bilin: `--diag-format text` (varsayılan) tanıları insan-okur metinle basar; `--diag-format json` tanıları JSON ile basar ve terminal yansımasını kapatır — CI boru hatları için tasarlanmıştır. Çalışma anı mesajlarının Türkçe sözlüğü de vardır: dosya hata metinleri (`file not found` → `Dosya bulunamadi` gibi) ve terminal zarf kalıpları (`Parsing failed:` → `Ayristirma basarisiz:`) yerelleştirilir; 41.4'teki zarf biçimi değişmez, yalnız metin dil değiştirir.

## 42.3 Günlükler: nereye ne yazılır?

Derleyicinin yazılı kalıcı izlerini tek tabloda toplayalım; her satır, bir soruşturmanın ilk adresidir:

| Günlük/dosya | Yol | Ne taşır |
|---|---|---|
| Genel günlük | `build/logs/uxbasic.log` (`--log-out`) | derlemenin anlatımı |
| Hata günlüğü | `build/logs/uxbasic.hata.log` (`--error-log-out`) | tüm tanıların kalıcı kaydı |
| Ayıklama günlüğü | `build/logs/uxbasic_debug.log` (`--debug-log-out`) | iç ayıklama çıktısı |
| Parser hata listesi | `build/<run_id>/logs/parse_errors.txt` | parser tanılarının metin dökümü |
| Katman olayları | `layer_events.log` | `BEGIN/END|KATMAN|durum|detay` kayıtları |
| Token dökümü | `logs/token_dump.txt` (`--debug-token-dump`) | lexer token akışı |
| Birleşik tanılar | `diagnostics/all_diagnostics.json` | `uxb.diagnostics.v1` zarfı |
| VS Code tanıları | `live/vscode_diagnostics.json` | editör uyumlu liste |

Hata günlüğünün kendi kuralları vardır ve bilmeye değer: günlük 60 KB'a ulaşınca içeriği `.bak` dosyasına döndürülür (rotasyon); satır biçimi sabittir — `[tarih saat] [SEV] [KOD] class=... source_file=... source_line=n source_col=n ... msg=...` — yani günlüğü sed/grep ile tarayabilirsiniz. Günlük yazılamazsa (klasör kilitli, disk dolu) derleyici `UXB_DIAGNOSTIC_LOG_WRITE_FAILED` tanısıyla 22 numarayla çıkar: tanı sistemi, kendi başarısızlığını da tanı olarak bildirir.

## 42.4 Tanı kalıcılığı: yorumlayıcı çöküşü dosyaya iner

Yorumlayıcıda (AST veya MIR) çalışma anında patlama olduğunda, tanı yalnız terminalde kaybolmaz: `all_diagnostics.json` ve `vscode_diagnostics.json` dosyalarına yazılır ve çıkış kodu korunur. Bu kuralın size getirdiği alışkanlık şudur: otomatik testlerinizde yorumlayıcı koşusunun sonucunu terminalden değil, JSON'dan okursunuz; çöküş anı da raporun içinde, eksik bir satır olarak değil, tam bir tanı olarak durur. Yerli EXE ve web programları ayrı süreçte koştuğu için bu dosyaların kapsamı dışındadır — onların kaydını kendi stdout/stderr yönlendirmelerinizle (`--program-output-out`, `--stdout-out`) alırsınız.

## 42.4b Program bağımsız değişkenleri, ortam değişkenleri ve çıktı kanalları (S-779, S-781, S-782)

**Programa bağımsız değişken vermek.** Yorumlayıcıyla çalıştırırken programa ait sözcükler `--` işaretinden sonra yazılır; `--` sonrasını derleyici okumaz, hepsi programa gider:

```
uxb run rapor.uxb -- girdi.csv "iki kelime" --quiet
```

Burada `--quiet` derleyicinin değil programın bağımsız değişkenidir. Derlenmiş EXE (`uxb bld`) bağımsız değişkenlerini doğrudan alır: `rapor.exe girdi.csv "iki kelime"`.

**Yerleşikler** (AST, MIR, native x64, eski AST-x64; JS/WASM ◇ HEDEF):

| Yerleşik | Döndürür | Açıklama |
|---|---|---|
| `ARGC()` | I32 | programa verilen bağımsız değişken sayısı (yoksa 0) |
| `ARGV(i)` | STRING | `i = 0` program yolu, `1..ARGC()` bağımsız değişkenler; aralık dışı `""` |
| `ENVIRON(ad)` | STRING | programı çalıştıran makinedeki ortam değişkeni; yoksa `""`; Türkçe karakterler UTF-8 gelir |

```
FOR i = 1 TO ARGC()
    PRINT i; ": "; ARGV(i)
NEXT i
PRINT "Kullanıcı: "; ENVIRON("USERNAME")
```

Yanlış biçim derleme anında tek hatayla durur: `ENVIRON(5)` (metin ister), `ARGV("x")` (sayı ister), `ARGC(1)` (bağımsız değişken almaz), parantezsiz `ARGC`. Önişlemcideki `%%ENV` farklıdır: değeri **derleyen** makineden alıp programa gömer; `ENVIRON` ise **çalıştıran** makineden, çalışma anında okur.

**Çıktı kanalları.** Programın kendi çıktısı (PRINT) stdout'a, derleyicinin ve çalışma zamanının tanı iletileri (`INFO:`, `WARN:`, `ERROR:`, `--diag-format json` dahil) stderr'e gider ve ayrıca `logs/uxbasic.hata.log` dosyasına yazılır. Böylece `uxb run p.uxb > out.txt` yalnız program çıktısını yakalar; tanılar ekranda kalır. `--quiet` ekrandaki `INFO`/`WARN` satırlarını susturur. Kabuk yönlendirmesi yerine `--stdout-out out.txt` de kullanılabilir.

Testler: `tests/program_env/run_program_env_tests.ps1 -Uxb <exe> [-RuntimeDir <dir>]` (olumlu ve olumsuz, 49 kontrol).

## 42.5 Kısım 4'ü kapatırken

Dört bölümlük bu yolculuğun başında bir vaat vermiştik: derleme komutu yazdığınızda ne olacağını tahmin değil, bilgiyle bileceksiniz. Şimdi envanteri çıkaralım. Boru hattının on üç kapısını (29), fiil ve anahtar sözlüğünü (30-31), çıkış kodlarını (32), dosya düzenini (33), beş hedef ve altı motorun sözleşmesini (34), MIR'ın 272 opkodluk ortak dilini (35), x64'ün Win64 ABI'ını (36), JS hedefinin host sözleşmesini (37), WASM'ın doğrusal belleğini (38), tarayıcı paketinin manifest komutlarını (39), tanı sisteminin üç katmanını (40), TRY/CATCH'ın on bir değişkenli içyüzünü (41) ve gerçek mesaj sözlüğünü (42) öğrendiniz.

Bu bilgilerin kitaptaki yeri, kitabın kalan planını da belirler: **Kısım 5** bu altyapıyla kurulacak uygulamalı projelerdir — her proje, hangi fiille derlendiğini, hangi hedefe gittiğini ve hangi tanılarla sınandığını gösterecek. **Kısım 6** sorun giderme rehberidir — bu kısmın öğrettiği çıkış kodları ve günlük dosyaları, o kısmın soruşturma yönteminin araçları olacaktır. **Ekler** ise tamamlayıcı başvuru tablolarıdır. Kısım 4'ün size bıraktığı en kalıcı alışkanlık şudur: uXBasic'te her katmanın çıktısını diske alabilirsiniz; şüphe anında kaynak koda değil, katman çıktısına bakın — derleyici zaten size bakmanız gereken yeri, kendi raporlarıyla göstermiştir.

---
