# uXBasic Kullanma Kılavuzu

## Kısım 2 Devam — Derin Dil Başvurusu

Bu cilt, Kısım 2'nin (Bölüm 1–13) doğrudan devamıdır; onun yerine geçmez, onu derinleştirir. Kısım 2'de dilin her komutunu bir kullanım düzeyinde tanımıştınız: komutun ne yaptığı, hangi komutun hangi iş için seçileceği. Bu ciltte aynı komutlarla kaynak düzeyinde karşılaşıyorsunuz: derleyicinin **lexer'ı hangi sözcükleri tanır**, **parser her deyimin hangi sözdizimsel biçimlerini kabul eder**, **ön işlemci hangi yönergeleri çalıştırır**, her fonksiyonun ve operatörün **tam olarak ne yaptığıyla** başka hiçbir araçla karışmayan farkı neydir. Her üye; sınıflandırılmış tablolarda, kesin sözdizimi şablonuyla ve tekil davranış notuyla verilmiştir. "Tekil davranış" derken kastımız şudur: o komutu tüm diğerlerinden ayırt eden, komutun kimlik kartındaki imza cümle. Örneğin INT ile FIX ikisi de kayan sayıyı tamsayıya indirir; fakat INT tabana yuvarlarken FIX sıfıra doğru kırpar — işte bu cilt, bu tür ayrımların tümünü tablo tablo kaydeder.

Bu cildin numaralandırması D ile başlar (Devam); Bölüm 1–13 Kısım 2'de, Bölüm 14–28 Kısım 3'te (Kütüphane Başvurusu) kalır. D.12, Kısım 3'ün 14. bölümündeki handle modelini gerçek kod örnekleriyle pekiştiren bir köprü bölümüdür.

İçindekiler (Bu Cilt):

- D.1 Sözcük Dağarcığı: Lexer'ın Tanıdığı Her Şey
- D.2 Ön İşlemci: %% Yönergelerinin Tam Envanteri
- D.3 Bildirim Deyimleri — Derin Başvuru
- D.4 Akış Deyimleri — Derin Başvuru
- D.5 G/Ç, Konsol, Dosya ve Süreç Deyimleri — Derin Başvuru
- D.6 Bellek ve Makine Deyimleri — Derin Başvuru
- D.7 Eşzamanlılık ve Olay Deyimleri — Derin Başvuru
- D.8 Yerleşik Fonksiyonlar — Tam Kategori Envanteri
- D.9 Operatörler — Tam Envanter ve Öncelik
- D.10 Veri Tipleri — Tam Tablo
- D.11 Veri Yapıları — Derin Başvuru
- D.12 Kütüphane Handle Modeli: Örneklerle
- D.13 Dilin Bilinçli Yoklukları

---

# D.1 Sözcük Dağarcığı: Lexer'ın Tanıdığı Her Şey

Her program, derleyicinin gözünde önce sözcüklere ayrılır. Bu işi yapan katman lexer'dır ve uXBasic'te lexer'ın dünyası titizce sınırlanmıştır: tanıdığı her sözcük bir tabloda kayıtlıdır, tanımadığı her dizgi tanıtıcı (ad) sayılır. Bu bölüm o tabloların tam dökümüdür. Sözcükler sekiz sınıfa ayrılır; her sınıfın listesi tamdır, yani burada olmayan hiçbir sözcük anahtar kelime değildir ve değişken adı olarak kullanılabilir (nokta-sonrası istisnası hariç, aşağıda açıklanır).

Sayım şöyledir: lexer'ın anahtar kelime tablosu **239 benzersiz sözcük** içerir; parser'ın yüzey kapsama kapısı 234 sözcüğü sınıflandırır. İkisinin birleşimi **246 sözcüklük resmî dağarcıktır**. Aradaki fark tesadüf değildir ve D.1.3'te tek tek anlatılır.

## D.1.1 Sekiz Sözcük Sınıfı

### Sınıf 1 — Deyim Başı Komutlar (78)

Satır başına geldiğinde deyim ayrıştırmayı başlatan sözcüklerdir. Parser'ın deyim dağıtım tablosu yalnız bu sınıftan beslenir (D.3–D.7'de tek tek işlenir).

| Grup | Sözcükler |
|---|---|
| Bildirim | ALIAS, CLASS, CONST, CONSTRUCTOR, DECLARE, DEFBYT, DEFDBL, DEFEXT, DEFINT, DEFLNG, DEFSNG, DEFSTR, DESTRUCTOR, DIM, ENUM, FUNCTION, INTERFACE, LIBTYPE, METHOD, MODULE, NAMESPACE, NEW, OPERATOR, PROPERTY, REDIM, STATIC, STRUCT, SUB, TYPE, UNION |
| Akış | ASSERT, CONTINUE, EXIT, GOSUB, GOTO, RETURN, THROW |
| G/Ç ve süreç | CALL, CLS, CLOSE, COLOR, GET, IMPORT, INCLUDE, INPUT, LOCATE, OPEN, PRINT, PUT, RANDOMIZE, SEEK, SHELL |
| Bellek | DEC, DELETE, INC, INLINE, MEMCOPYB, MEMCOPYD, MEMCOPYQ, MEMCOPYW, MEMFILLB, MEMFILLD, MEMFILLQ, MEMFILLW, POKE, POKEB, POKED, POKEQ, POKES, POKEW, SETNEWOFFSET, SETSTRINGSIZE |
| Eşzamanlılık | EVENT, OFF, ON, PARALEL, PIPE, SLOT, THREAD, TRIGGER |
| Yapı kapıları | MAIN, USING |
| Ad-tablosu tanımlı | MEMCOPY, MEMFILL — lexer bunları tanıtıcı üretir, parser ad-tablosundan deyim olarak tanır; harfli kardeşleri (B/W/D/Q) lexer anahtarıdır |

### Sınıf 2 — Tip Adları (25)

`AS`'ten sonra gelen ve bir tip sözcüğü olarak ayrışan isimlerdir: ARRAY, BALL, BIGD, BIGF, BOOLEAN, DICT, F128, F32, F64, F80, I16, I32, I64, I8, LIST, OBJECT, PTR, SET, STRING, STRPTR, U16, U32, U64, U8. Bunlara parser'ın tip tablosundaki **eş adlar** (takma yazımlar) eklenir: INTEGER/INT/LONG → I32, SINGLE/SNG → F32, DOUBLE/DBL → F64, EXTENDED/EXT → F80, FLOAT128/QUAD → F128, BIGFLOAT → BIGF, BIGDECIMAL → BIGD, SHORT → I16, USHORT → U16, LONGINT → I64, ULONGINT → U64, UINTEGER/UINT/ULONG → U32, UBYTE → U8, SBYTE/BYTE → I8, ZSTRING → STRING, VAR → VARIANT, HDLL → DLL_HANDLE, HFILE → FILE_HANDLE. Tam eşleme tablosu D.10'dadır.

### Sınıf 3 — Değiştiriciler (27)

Bildirimlerin anlamını niteleyen, tek başına deyim olmayan sözcüklerdir: ABI, ABSTRACT, ALIGN, AS, BYREF, BYVAL, CDECL, DECORATOR, FINAL, FRIEND, IMPLEMENTS, IMMUTABLE, MAGIC, MIXIN, MUTABLE, NATIVE, OVERRIDE, PACK, PRIVATE, PROTECTED, PUBLIC, READONLY, RESTRICTED, SEALED, STATIC, STDCALL, VIRTUAL. ABI, PACK ve ALIGN yalnız STRUCT/UNION bildirim satırında niteleyicidir.

### Sınıf 4 — Sözcük-Operatörler (26)

İfade içinde operatör görevi gören sözcüklerdir: AND, ANDALSO, CIMP, EQA, EQV, IDA, IDB, IFF, IMP, MOD, NAND, NCIMP, NIMP, NOR, NOT, NOTA, NOTB, NXOR, OR, ORELSE, ROL, ROR, SHL, SHR, XNOR, XOR. Bunların dört tanesi kanonikleşir: EQA, EQV, IFF ve NXOR tek operasyona (XNOR) düşer; ANDALSO ile ORELSE kısa devre mantığıdır (D.9'da formülleriyle). Tam öncelik ve formül tabloları D.9'dadır.

### Sınıf 5 — Fonksiyon Anahtarları (47)

Çağrı biçiminde kullanıldığında yerleşik fonksiyon sayılan, lexer'ın da tanıdığı adlardır: ABS, ASC, ATN, CDBL, CHR, CINT, CLNG, CODEPTR, COS, CSNG, EOF, EXP, FIX, GETKEY, INKEY, INT, LCASE, LEN, LOF, LPTR, LTRIM, LOG, MID, OFFSETOF, PEEK, PEEKB, PEEKD, PEEKQ, PEEKS, PEEKW, RND, RTRIM, SADD, SGN, SIN, SQR, SQRT, SPACE, STR, TAN, TIMER, UCASE, VAL, VARPTR, SIZEOF. Bunlara lexer dışından katılanlar vardır: LBOUND, UBOUND, LEFT, RIGHT, INSTR, HEX, OCT, BIN, TRIM, CPLEN, POW, ROL ve ROR'un çağrı biçimleri — bunlar lexer'da anahtar kelime değildir ama parser'ın ve çalışma anının çağrı-adı tablolarında dolu dolu yaşarlar. Yani uXBasic'te "anahtar kelime olmayan yerleşik fonksiyon" diye bir eksiklik yoktur; lexer sıralaması yalnız bir yazım sınıfıdır, fonksiyon kümesinin sınırı değildir.

### Sınıf 6 — Sabitler (4)

TRUE, FALSE, ONE, ZERO. ONE ve ZERO, TRUE ve FALSE'ın kanonik eş adlarıdır (D.10'da). TRUE'nun sayısal değeri −1'dir: tümüyle dolu bit kalıbı. Bu kural karşılaştırma sonuçlarını, mantık formüllerini ve bit düzeyi işleçlerle Boole işleçlerinin aynı genişlikte çalışmasını tek bir karardan bağlar.

### Sınıf 7 — Blok Kelimeleri (31)

Blok açan, kapatan ya da blok içi dallanmayı yöneten yapısal sözcüklerdir: CASE, CATCH, DO, EACH, ELSE, ELSEIF, END, EVENT, FINALLY, FOR, IF, IN, IS, LOCK, LOOP, NEXT, PARALEL, PIPE, SELECT, SLOT, STEP, TASK, TASKGROUP, THEN, THREAD, TO, TRY, UNTIL, WEND, WHILE, UNSAFE. Bunlardan EVENT, PIPE, THREAD, PARALEL ve SLOT ikili rolleri yaşar: hem blok kelimesi hem deyim başı (D.7). IS, SELECT CASE'in karşılaştırma biçimini seçen sözcüktür.

### Sınıf 8 — Kapı Dışı Özel Kelimeler (8)

Lexer bunları tanır ama 234'lük sınıflandırma kapısı dışında kalırlar, çünkü hepsi tek bir komutun iç sözlüğüdür: SPAWN (görev doğuran ifade anahtarı) ile SHELL'in seçenek anahtarları — TIMEOUT, OUTVAR, ERRVAR, CODEVAR, RUNPATH, OUTPATH, ERRPATH.

## D.1.2 Lexer'ın İnce Kuralları

Sözcüklerin birleşmesi yetmez; lexer'ın yazım katmanının tüm kararları şöyledir:

| Kural | Davranış |
|---|---|
| Harf duyarsızlığı | Anahtar kelimeler ve adlar harf boyutundan bağımsız eşlenir: `if`, `If`, `IF` aynı sözcüktür |
| Tanıtıcı kuralları | Harf ya da alt çizgiyle başlar; harf, rakam ve alt çizgiyle sürer. Harf kümesi yalnızca **ASCII**'dir: Türkçe karakterli tanıtıcı geçersizdir |
| Yorum (') | Kesme işaretinden satır sonuna kadar atlanır |
| Yorum (REM) | Yalnız satır ya da deyim başında ve arkasından boşluk/girintü gelirse yorumdur; `remote` gibi adlara karışmaz |
| Deyim ayracı | İki nokta; bir satırda birden çok deyimi birleştirir |
| Satır sonu | LF satır sonudur; CRLF'de CR yutulur; tek başına CR satır sonu sayılmaz |
| Satır devamı | Alt çizgi + opsiyonel yorum + **LF zorunlu**: uzun satır bir sonraki satıra katılır |
| String | Yalnız çift tırnak. Tek kaçış dizisi `""` → `"`'dir; `\n` gibi C kaçışları tanınmaz, ham kalır |
| Sayı ön ekleri | `&H`/`0X` onaltılı, `&O`/`0O` sekizli, `&B`/`0B`/`%B` ikili; harf duyarsız; rakamsız ön ek hatadır |
| Ondalık kayan | Nokta ya da E/e üssü içeren ondalık sayı kayan noktalıdır; `&HFE`'deki E bu karar dışındadır: & ile başlayan sayı asla kayan değildir |
| Sayı sonekleri | Sayıdan hemen sonra gelen harf dizisi sonek alanına yazılır ama anlamsızdır: `10UL` kabul edilir, tipe etkisi sıfırdır. Dil, tipi sonekle değil `AS` ile belirtir |
| Nokta-sonrası istisna | Bir noktadan sonra gelen sözcük anahtar kelime olsa bile tanıtıcıdır: `nesne.then`, `ns.print` geçerlidir |
| Bildirim bağlamı | Bildirim anahtarlarından sonra gelen sözcük değişken adıdır: `DECLARE FUNCTION left` geçerlidir |
| Yasak sözcükler | `threat`, `parallel`, `sihirlimetot` metin içinde kelime olarak aranamaz; lexer bilinçli olarak reddeder (kodda gizli dizi aramayı engelleme tedbiri) |
| Ön işlemci ayrımı | Lexer `%%` satırlarını hiç görmez: ön işlemci önce çalışır, lexer onun çıktısını okur |

Lexer hata kodları beş tanedir: kapanmamış string, geçersiz sayı, yasak kelime, bilinmeyen karakter ve ön işlemci köprü hataları. Her biri satır numarasıyla tanı verir.

## D.1.3 İki Listenin Farkı: Lexer 239, Kapı 234

İki envanter arasındaki fark, dilin kasten tuttuğu bir defterdir ve tek tek şöyledir:

| Sözcük | Nerede | Neden |
|---|---|---|
| ANDALSO, ORELSE | Yalnız lexer'da | Gerçek sözcük-operatörlerdir; yüzey kapısı listesi bunları sembollerle (&&, ||) birlikte kanonik grupta sayar |
| CONTINUE | Yalnız lexer'da | Gerçek deyimdir; kapı listesi onu EXIT'in işleyicisinde değerlendirir |
| SPAWN | Yalnız lexer'da | Deyim değil ifade anahtarıdır; kapı deyim sözlüğünü sayar |
| TIMEOUT, OUTVAR, ERRVAR, CODEVAR, RUNPATH, OUTPATH, ERRPATH | Yalnız lexer'da | SHELL'in özel seçenek anahtarlarıdır |
| LIBTYPE | Yalnız lexer'da | Manifest bildirim deyimidir |
| BYTE, LBOUND, UBOUND, LOCK, UNSAFE, MEMCOPY, MEMFILL | Kapıda var, lexer'da yok | Lexer bunları tanıtıcı üretir; parser'ın ad-tabloları tanır. Yani yazım serbesttir, anlam sabittir |

Bu tablo size pratik bir güvence verir: yukarıdaki yedi ad, anahtar kelime sayılmadığı için üye adı ya da değişken adı olarak da yazılabilir; parser bağlamdan hangi anlamı taşıdığını tek adımda seçer.

## D.1.4 Token Türleri

Lexer'ın ürettiği dokuz token türü vardır: sözcük (KEYWORD), tanıtıcı (IDENT), sayı (NUMBER), dizgi (STRING), operatör (OPERATOR), satır sonu (EOL), dosya sonu (EOF) ve tanınmayan (UNKNOWN). COMMENT türü sabit tabloda tanımlıdır ama hiç üretilmez: yorumlar lexer'ın içinde tamamen yutulur. NUMBER tokeni taban etiketi taşır (DEC/HEX/OCT/BIN), STRING tokeni satır numarasıyla doğar; her ikisi de tanı satırlarında izlenebilir.

---

# D.2 Ön İşlemci: %% Yönergelerinin Tam Envanteri

Kısım 2'nin 12. bölümünde ön işlemciyi bir yazarın aracı olarak tanıtmıştık: kaynağı yazan dil. Burada envanteri tek tek döküyoruz. Ön işlemcinin yönergeleri `%%` önekiyle satır başında yazar ve lexer onlara hiç dokunmaz: ön işlemci önce koşar, kalan satırlar lexer'a gider.

## D.2.1 Küme Seçici: %%PP

Yönergeler iki kümede yaşar. **A kümesi** ana derleme ön işlemesidir: koşullu derleme, makro, döngü, varlık ve çıktı denetimi. **B kümesi** web paket üretimidir: manifest girdileri ve çok satırlı blok sarmalayıcılar. Dosyanın ilk 80 satırında, gerçek koddan önce, `%%PP A` ya da `%%PP B` yazılarak küme seçilir; başka bir değer hatadır. Seçim yapılmazsa A geçerlidir. Seçim, derleyicinin `--pp` komut satırı anahtarıyla aynı kapıya yazar ve sonucun kayıt dosyasına işlenir.

## D.2.2 A Kümesi: Koşullu Derleme (6)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%IF | `%%IF koşul` | Koşul şunlardan biri olabilir: TRUE/FALSE, sayı, makro adı (sıfırdan farklıysa doğru) ya da `lhs==rhs`, `lhs<>rhs` eşitlik denemesi. Koşul çerçevesini başlatan tek temel yönergedir |
| %%IFN | `%%IFN koşul` | Tek sayısal karşılaştırma alır: `>= <= == != > <` operatörlerinden biriyle `makro/TRUE/FALSE` atomları |
| %%IFC | `%%IFC sol, sağ` | Tam bir virgül zorunludur; iki işlenenli, harf duyarsız dizgi eşitlik koşulu |
| %%ELIF | `%%ELIF koşul` | Else-if zinciri; IF/IFN/IFC çerçevesi ister, ELSE'ten sonra gelirse hatadır. Koşulu sayısal ya da dizgi olarak kendisi seçer |
| %%ELSE | `%%ELSE` | İlk değilse dalı |
| %%ENDIF | `%%ENDIF` | Koşul çerçevesini kapatır; iç içe sayım yığınıyla korunur |

Örnek — platforma göre kaynak seçimi:

```text
%%PLATFORM WINDOWS
%%DEFINE AD "cikti.exe"
%%IF PLATFORM == "WINDOWS"
%%DEFINE AYIRICI "\"
%%ELSE
%%DEFINE AYIRICI "/"
%%ENDIF
```

## D.2.3 A Kümesi: Sabit, Makro ve Ad (6)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%DEFINE | `%%DEFINE AD [değer]` | Klasik nesne makrosu; değer yoksa "1" bağlanır, tırnaklar soyulur |
| %%SET | `%%SET AD = değer` | Değeri makroya yazar **ve** sonuç kaydının meta bölümüne anahtar olarak düşürür; "=" yerine boşluk da ayraçtır |
| %%EVAL | `%%EVAL AD = ifade` | Derleme-anı sayısal adlandırma; ifade düz sayı ya da çözülmüş makrodur. Ayrıca satır içi `%%EVAL(AD)` genişletmesi vardır |
| %%ALIAS | `%%ALIAS eski AS yeni` | Metin düzeyi ad değiştirme; döngü denetimiyle korunur (= ve boşluk ayraçları da kabul edilir) |
| %%MACRO | `%%MACRO AD(p1,p2) gövde` | Tek yönergede parametreli (fonksiyon) makro tanımı; parantezsiz yazılırsa %%DEFINE gibi davranır |
| %%UNDEF | `%%UNDEF AD` | Makroyu silmenin tek yolu |

Nesne makroları sonraki **her normal kaynak satırında çıplak tanıtıcı düzeyinde** genişletilir; fonksiyon makroları `AD(arg,...)` biçiminde çağrılır. Bunların dışında makro-sözcük mekanizması yoktur: %%CONST diye bir yönerge dilde bulunmaz, sabit işini %%DEFINE ve %%SET görür.

## D.2.4 A Kümesi: Dahil Etme

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%INCLUDE | `%%INCLUDE "dosya"` | Tek dosya ekler. Yol güvenliği: `..` tırmanması, sürücü harfi ve kabuk ayraçları yasaktır; `.bas/.uxb` kaynak dosyaları bu kapıdan eklenemez, başlık uzantıları (`.uxh/.uxbh/.uxmh`) serbesttir. Çözümleme sırası: dosyanın dizini → düz yol → üst dizin tırmanmaları; derinlik sınırı 16, döngü ve tekrar dahil etme koruması vardır |

Ayrıca `%%`-siz düz `INCLUDE "dosya"` satırları da ön işlemci aşamasında genişletilir; düz biçim kaynak dosyaları da kabul eder. İki kapının ayrımı: %%INCLUDE başlık dünyasındadır, düz INCLUDE her şeyi alabilir.

## D.2.5 A Kümesi: Döngüler (9)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%FOR | `%%FOR d = başla TO bit [STEP adım]` | Tamsayı aralığı döngüsü; gövdede `%%d` ve `{{d}}` yer tutucuları doldurulur; adım 0 geçersiz; yineleme sınırı 100000 |
| %%FOREACH | `%%FOREACH d IN (d1, d2, ...)` | Değer listesi döngüsü; tırnaklı değerler soyulur, parantez isteğe bağlıdır |
| %%REPEAT | `%%REPEAT n` | Gövdeyi n kez yineler; gövdeye hazır `{{INDEX}}` sayacı verir |
| %%ENDFOR | `%%ENDFOR` | %%FOR kapanı; iç içe sayımı destekler |
| %%ENDFOREACH | `%%ENDFOREACH` | %%FOREACH kapanı |
| %%ENDREPEAT | `%%ENDREPEAT` | %%REPEAT kapanı |
| %%BREAK | `%%BREAK` | Döngü gövdesi dışında yazılırsa hatadır |
| %%CONTINUE | `%%CONTINUE` | Yalnız döngü gövdesi içinde etkilidir |

Not: %%NEXTMETA ve %%UNTILMETA kanonik listede yer alır ama hiçbir döngü kapanı olarak işlenmez; kullanıldıklarında başlangıçsız kapanı hatası alırsınız. Bunlar rezerv addır.

Örnek — döngüyle tablo üretimi:

```text
%%FOR i = 1 TO 3
CONST SABIT_%%i AS I32 = %%i * 100
%%ENDFOR
```

Bu üç `CONST SABIT_1..3` satırı üretir; `%%i` hem adın içinde hem ifadede doldurulur.

## D.2.6 A Kümesi: Duraklatma, Hata ve Uyarı (5)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%ENDCOMP | `%%ENDCOMP` | Ön işlemeyi o noktada bitirir; kalan satırlar çıktıya girmez. Sessiz erken duruştur |
| %%ERRORENDCOMP | `%%ERRORENDCOMP [mesaj]` | Aynı durdurma, ama mesajlı derleme hatasıyla |
| %%ASSERT_META | `%%ASSERT_META ifade[, mesaj]` | Koşul %%IF değerlendiricisiyle sınanır; sağlanmazsa derleme hatası |
| %%WARN_META | `%%WARN_META metin` | Tanı listesine uyarı kaydı; derlemeyi durdurmaz |
| %%INFOMETA | `%%INFOMETA metin` | Tanı listesine bilgi kaydı; derlemeyi durdurmaz |

## D.2.7 A Kümesi: Platform ve Çalışma Ortamı (4)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%PLATFORM | `%%PLATFORM AD` | Yürütücü platformu beklenen değilse derleme o noktada durur; PLATFORM makrosunu bağlar |
| %%DESTOS | `%%DESTOS [AD]` | Hedef işletim sistemini DESTOS makrosuna bağlar; boş geçilirse yürütücü alınır |
| %%NOZEROVARS | `%%NOZEROVARS ON|OFF` | Sıfırla-değişken davranışını makro olarak ayarlar |
| %%SECSTACK | `%%SECSTACK ON|OFF` | Güvenli yığın davranışını makro olarak ayarlar |

## D.2.8 A Kümesi: Çıktı ve Üretim Denetimi (8)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%TARGET | `%%TARGET ad` | Üretim hedefini belirler; TARGET makrosu ve kayıt girdisi yazılır. JS kapısı WEB/BROWSER/JS/JAVASCRIPT yazımlarını tanır |
| %%OUTDIR | `%%OUTDIR "dizin"` | Çıktı dizinini kaydın üzerine yazar |
| %%ASSET_ROOT | `%%ASSET_ROOT "kök"` | Varlık kök dizinini belirler |
| %%ALLOW_RAW_JS | `%%ALLOW_RAW_JS ON|OFF` | Ham JS bloklarının (%%JS_BEGIN) tek izin kapısıdır |
| %%ALLOW_RAW_WAT | `%%ALLOW_RAW_WAT ON|OFF` | Ham WAT bloklarının izin kapısıdır |
| %%SAFE_PATHS | `%%SAFE_PATHS ON|OFF` | Yol kaçış engelini açar/kapatır; varsayılan açıktır |
| %%REQUIRE_HOST_BINDING | `%%REQUIRE_HOST_BINDING ON|OFF` | WAT içe aktarımlarının bilinen bağlama düşmesi zorunluluğu; varsayılan açıktır |
| %%EXPANDLIMIT | `%%EXPANDLIMIT n` | Genişleme üst sınırını kayda yazar |

## D.2.9 A Kümesi: Varlık ve Dosya Üretimi

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%ASSET_COPY, %%ASSET_FILE | `%%ASSET_x "kaynak"[, "hedef"]` | Türü FILE olan varlık kaydı |
| %%ASSET_IMAGE | `%%ASSET_IMAGE "kaynak"[, "hedef"]` | Türü IMAGE olan varlık kaydı |
| %%ASSET_AUDIO | `%%ASSET_AUDIO "kaynak"[, "hedef"]` | Türü AUDIO olan varlık kaydı |
| %%ASSET_REQUIRE | `%%ASSET_REQUIRE "kaynak"[, "hedef"]` | Zorunlu varlık: eksikse ihlal kaydıyla derleme uyarır |
| %%COPY_DIR | `%%COPY_DIR "kaynak" TO "hedef"` | Dizin varlığı; TO ya da AS ayracıyla |
| %%EMBEDTEXT | `%%EMBEDTEXT "dosya" AS AD` | Dosyanın metnini makroya gömer |
| %%EMBEDBASE64 | `%%EMBEDBASE64 "dosya" AS AD` | Dosyayı Base64 dizgisine çevirip makroya gömer; ikili okuma sınırı 1 MiB |
| %%HASHFILE | `%%HASHFILE "dosya" AS AD` | Dosyanın FNV-1a 32-bit parmak izini 8 haneli onaltılı olarak makroya yazar |
| %%LICENSEFILE | `%%LICENSEFILE "dosya"` | LICENSE varlığı açar ve kayda zorunlu olarak işler |
| %%CONFIG_FILE | `%%CONFIG_FILE "dosya"` | `KEY=VALUE` ya da `"KEY": "VALUE"` satırlı düz yapılandırma dosyasını makrolara döker |

Örnek — varlık gömme ve parmak izi:

```text
%%EMBEDTEXT "config/default.ini" AS VARSAYILAN_INI
%%HASHFILE "config/default.ini" AS INI_IZ
%%ASSET_IMAGE "assets/logo.png" AS "img/logo.png"
%%ASSET_REQUIRE "assets/yardim.md"
```

## D.2.10 A Kümesi: Meta Kayıt ve Tanı (8)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%LOCK_META | `%%LOCK_META AD` | O anahtara sonraki **tüm** meta yazımlarını kilitler; kilitten sonra yazan her yönerge hatadır |
| %%DUMP_META | `%%DUMP_META "dosya"` | Tüm sonuç modelini JSON olarak dosyaya döker |
| %%SOURCE_MAP | `%%SOURCE_MAP "etiket"` | Kaynak eşleme kaydı |
| %%EMITNOTE | `%%EMITNOTE metin` | Hedefe NOTE bölümü bloğu ekler |
| %%ENV | `%%ENV "ORTAM_DEGISKENI" AS AD` | Ortam değişkeninin değerini makroya bağlar |
| %%PATH_ALIAS | `%%PATH_ALIAS "@ad" AS "yol"` | Include ve varlık yolları için kısaltma tanımlar |
| %%DEPRECATED | `%%DEPRECATED metin` | Kullanımdan kalkma notu kaydı |
| %%PROFILE | `%%PROFILE [ad]` | Derleme profilini makro ve kayda yazar; boşsa DEBUG |

## D.2.11 A Kümesi: Manifest ve Web Üretimi

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%MANIFEST_SET, %%MANIFEST_REQUIRE | `%%MANIFEST_SET "anahtar", "değer"` | Kayıt girdisi yazar; kilit denetiminden geçer |
| %%WAT_IMPORT | `%%WAT_IMPORT "modül", "içeaktarım"[, takma][, "imza"]` | WASM içe aktarım kaydı; bağlama zorunluluğu açıkken yalnız bilinen host işlevleri (ENV/PRINT_I32, ENV/PRINT_F64, ENV/MEMORY) kabul edilir |
| %%WAT_EXPORT | `%%WAT_EXPORT metin` | WAT dışa aktarım bloğu kaydı |
| %%JS_LINE | `%%JS_LINE metin` | Tek satırlık JS üretim bloğu |
| %%HTML_LINE | `%%HTML_LINE metin` | Tek satırlık HTML üretim bloğu |
| %%CSS_LINE | `%%CSS_LINE metin` | Tek satırlık CSS üretim bloğu |
| %%JSON_SET | `%%JSON_SET "anahtar", "değer"` | JSON üretim kaydı |

## D.2.12 A Kümesi: Blok Sarmalayıcılar (5 çift)

Çok satırlı gövdeyi tek bir meta bloğuna toplayan çiftlerdir. Her biri `%%X_BEGIN ... %%X_END` biçiminde yazar:

| Çift | Hedef ve bölüm | Tekil davranış |
|---|---|---|
| %%HTML_BEGIN "dosya" [BÖLÜM] ... %%HTML_END | HTML/BODY | Hedef HTML üretimine gövde ekler |
| %%JS_BEGIN "dosya" ... %%JS_END | JS/RAW | Ham JS gövdesi; %%ALLOW_RAW_JS kapısı açık olmalıdır |
| %%WAT_BEGIN ... %%WAT_END | WAT/RAW | Ham WAT gövdesi |
| %%WASM_HOST_JS_BEGIN ... %%WASM_HOST_JS_END | WASM_HOST_JS/RAW | WASM ana bilgisayar köprüsü JS gövdesi |
| %%CSS_BEGIN ... %%CSS_END | CSS/RAW | Ham CSS gövdesi |

Eşleşmeyen bir `%%X_END` hatadır; sarmalayıcılar iç içe sayımla korunur.

## D.2.13 A Kümesi: Web ve Markdown Yardımcıları (8)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%CSS_RULE | `%%CSS_RULE "seçici", "kural"` | `seçici { kural }` bloğu üretir |
| %%CSS_IMPORT | `%%CSS_IMPORT "dosya"` | `@import url(...)` bloğu üretir |
| %%HTMLIMAGE | `%%HTMLIMAGE "id", "dosya"` | `<img>` bloğu ve IMAGE varlığı birlikte |
| %%HTMLAUDIO | `%%HTMLAUDIO "id", "dosya"` | `<audio>` bloğu ve AUDIO varlığı birlikte |
| %%MD_SAFE | `%%MD_SAFE ON|OFF` | Markdown güvenli mod kaydı; varsayılan açıktır |
| %%MD_CSS | `%%MD_CSS "dosya"` | Markdown CSS kaydı |
| %%MINIFY | `%%MINIFY tür [ON]` | Tür başına küçültme kaydı |
| %%FINGERPRINT_ASSETS | `%%FINGERPRINT_ASSETS ON|OFF` | Varlık parmak izi kaydı; varsayılan açıktır |

## D.2.14 A Kümesi: Şablon (3)

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%TEMPLATE | `%%TEMPLATE metin` | Şablon kaydı |
| %%TEMPLATE_USE | `%%TEMPLATE_USE metin` | Şablon kullanım kaydı |
| %%TEMPLATE_BEGIN/END | çift | A kümesinde gövde toplamaz; toplayıcı B kümesindendir |

Ayrıca A kümesinde tanınan ama gövde toplamayan rezerv kapanlar vardır: %%SECTION/%%ENDSECTION, %%JSON_BEGIN/%%END, %%JSON_ARRAY_BEGIN/%%END, %%MD_BEGIN/%%END, %%WAT_FUNC_BEGIN/%%END. Bunların gerçek sarmalayıcı halleri yalnız B kümesinde çalışır.

## D.2.15 B Kümesi: Paket ve Web Manifest Yönergeleri (23)

B kümesi `%%PP B` seçildikten sonra kullanılabilir; A kümesindeyken yazılan B yönergesi hatadır. Hepsi sonuç kaydının paket bölümüne yazar:

| Yönerge | Şablon | Tekil davranış |
|---|---|---|
| %%BUNDLE_NAME | `%%BUNDLE_NAME "ad"` | Paket adı |
| %%BUNDLE_VERSION | `%%BUNDLE_VERSION "sürüm"` | Paket sürümü |
| %%BUNDLE_ID | `%%BUNDLE_ID "kimlik"` | Paket kimliği |
| %%AUTHOR | `%%AUTHOR "ad"` | Yazar |
| %%LICENSE | `%%LICENSE "metin"` | Lisans |
| %%BUILD_ID | `%%BUILD_ID "kimlik"` | Derleme kimliği |
| %%SANDBOX_ROOT | `%%SANDBOX_ROOT "yol"` | Kum havuzu kökü; yol politikası uygulanır |
| %%BROWSER_ENTRY | `%%BROWSER_ENTRY "yol"` | entries.html girdisi |
| %%SCRIPT_ENTRY | `%%SCRIPT_ENTRY "yol"` | entries.js girdisi |
| %%STYLE_ENTRY | `%%STYLE_ENTRY "yol"` | entries.css girdisi |
| %%DATA_JSON | `%%DATA_JSON "yol"` | files.dataJson girdisi |
| %%CSP | `%%CSP "politika"` | Güvenlik politika satırı |
| %%SECURITY_NOTE | `%%SECURITY_NOTE metin` | Numaralı güvenlik notu |
| %%CAPABILITY | `%%CAPABILITY ad ON|OFF` | Yetenek anahtarı açar/kapatır |
| %%EXPORT_BASIC | `%%EXPORT_BASIC FonksiyonAd AS "İmza"` | BASIC fonksiyonunu JS'e açar; imza örneği `"I32(I32,I32)"` |
| %%API_ENDPOINT | `%%API_ENDPOINT ad METOT "url"` | api.ad.method/url girdisi |
| %%ROUTE | `%%ROUTE ad "yol"` | routes.ad girdisi |
| %%REQUIRE_ASSET | `%%REQUIRE_ASSET "kaynak" [AS "hedef"]` | Zorunlu varlık girdisi |
| %%HOST_IMPORT | `%%HOST_IMPORT mod.ad AS takma SIG "imza"` | Host içe aktarımı; SIG bölümü zorunludur |
| %%GEN_FILE | `%%GEN_FILE "yol" tür` | Üretilmiş dosya girdisi |
| %%FEATURE | `%%FEATURE ad` | Yetenek listesine ad ekler |
| %%TEST_EXPECT | `%%TEST_EXPECT metin` | Numaralı beklenti kaydı |
| %%DOC | `%%DOC anahtar değer` | Belgeleme girdisi |

Örnek — B kümesiyle web paketi bildirimi:

```text
%%PP B
%%BUNDLE_NAME "sayac"
%%BUNDLE_VERSION "1.0"
%%CAPABILITY network OFF
%%EXPORT_BASIC Topla AS "I32(I32,I32)"
%%HOST_IMPORT env.log AS kaydet SIG "VOID(STRPTR)"
```

## D.2.16 B Kümesi: Blok Sarmalayıcılar (12)

B kümesi, A'da rezerv olan sarmalayıcıları gerçek gövde toplayıcıları olarak açar: %%SECTION...%%ENDSECTION, %%JSON_BEGIN...%%JSON_END, %%JSON_ARRAY_BEGIN...%%JSON_ARRAY_END, %%MD_BEGIN...%%MD_END, %%TEMPLATE_BEGIN...%%TEMPLATE_END, %%WAT_FUNC_BEGIN...%%WAT_FUNC_END, %%GEN_BLOCK...%%GEN_END. Şablonları iki biçimdedir: `"dosya" [SECTION bölüm]` ya da `SECTION bölüm "dosya"`. Bölüm sözcükleri: HEAD, BODY, RUNTIME, IMPORTS, MAIN_PRE, RAW, DEFAULT, MODULE, BOOT, AFTER_LOAD. Her hedefin varsayılan çıktı dosyası sabittir: HTML → index.html, JS → program.user.js, WAT → program.wat, WASM_HOST_JS → ux_wasm_host.js, JSON → data.json, MD → README.md, TEMPLATE → template.txt, GEN → generated.txt.

## D.2.17 Meta Blok Hedefleri ve Bölümleri

MetaBlock modelinin hedef kümesi şöyledir: JS, WAT, WASM_HOST_JS, HTML, CSS, WAT_FUNC, JSON, JSON_ARRAY, MD, TEMPLATE, SECTION, GEN; ayrıca WAT_EXPORT ve JSON_SET kayıtları ve EMITNOTE'un NOTE hedefi. Varsayılan bölümler sabittir: HTML → BODY; diğer tüm hedefler → RAW. A kümesi bloklarının bölümleri kilitlidir: HTML → BODY, JS/WAT/WASM_HOST_JS/CSS → RAW.

## D.2.18 Kelimede Olmayan Yönerge Adları

Ön işlemcinin sözlüğü tablolarda biter. Şu adlar yönerge olarak tanınmaz ve yazıldıklarında tanı mesajıyla reddedilir: %%OUTPUT, %%CONST, %%IFDEF, %%IFNDEF, %%ERROR, %%WARNING, %%VERSION, %%META, %%PRAGMA, %%IMPORT, %%LIBRARY. Koşullu derlemede "tanımlı mı" sorusunun biçimi %%IFDEF değildir: makro adını koşul konumuna koyarsınız (`%%IF FLAG`); tanımsız makro sıfır sayılır. Hata durdurma işini %%ERRORENDCOMP görür; %%ERROR diye bir kapı yoktur. Bu tablo, yazım aşamasında harcanacak bir turu kurtarır.
# D.3 Bildirim Deyimleri — Derin Başvuru

Parser'ın deyim dağıtım tablosu 76 girdiden oluşur ve bu bölümde bildirim ailesinin tamamını, her deyimin kesin sözdizimi şablonu ve tekil davranış notuyla döküyoruz. Tablolardaki her satırın kuralı şudur: **sözdizimi şablonu** köşeli parantezle seçimlik parçaları gösterir; **tekil davranış** komutu tüm kardeşlerinden ayıran kuraldır.

## D.3.1 DIM ve Redim Ailesi

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| DIM | `DIM [ATOMIC] ad[(sınır[, sınır...])] AS tip [= ilkdeğer][, ...]` | Sınır ya düz ifadedir ya `a TO b` aralığıdır; ilkdeğer yalnız skaler ve sabit bağlamda ilk atamadır |
| STATIC | `STATIC ad AS tip` | DIM ile aynı işleyiciyi kullanır; işaret DIM düğümüne `STATIC` op'u olarak yazılır: yordam düzeyinde ömrü programın sonuna kadar uzayan yerel |
| REDIM | `REDIM [PRESERVE] ad(sınırlar) AS tip[, ...]` | Diziyi çalışma anında yeniden boyutlar; PRESERVE içerik korur; **başlatıcı almaz** — `REDIM a(5) AS I32 = 3` yazılamaz |
| CONST | `CONST ad [AS tip] = ifade[, ...]` | Tip ad yazımı **opsiyoneldir** ve derleyici ifadeden çıkarır; buna karşılık `=` zorunludur. Virgülle tek satırda birden çok sabit |
| DIM ATOMIC | `DIM ATOMIC x AS I32` | ATOMIC bağlamsal sözcüktür: arkasından tanıtıcı gelmek zorundadır; DIM düğümünün op alanına yazılır |

İki özel tip biçimi DIM'in içine girer: **TASK OF T** (görev tutamacı, `DIM t AS TASK OF I32 = SPAWN İş(1)`) ve geniş kayan tiplerin hassasiyetli yazımı (`DIM b AS BIGF(256)`). Sınır ifadeleri çok boyutlu dizilerde derleme zamanı tamsayı sabiti olmak zorundadır; tek boyutlu dizilerde REDIM ve dizi parametresi güncel sınırın izini taşır (LBOUND/UBOUND kuralları D.11'de).

```basic
DIM matris(2, 2) AS F64
DIM sayilar(0 TO 4) AS I32
DIM t AS TASK OF I32
DIM hassas AS BIGF(256)
CONST Pi AS F64 = 3.14159265358979
CONST Isim = "uXBasic"
```

## D.3.2 Yordam Bildirimleri: DECLARE, SUB, FUNCTION

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| DECLARE | `DECLARE SUB|FUNCTION ad [CDECL|STDCALL] [LIB "lib"] [ALIAS "ad"] (paramlar) [AS tip]` | Dış rutin bildirimi; niteleyiciler adın önünde ya da ardında tekrarlı kabul edilir; FUNCTION'da `AS` zorunludur. Üst düzey ad, yerleşik ya da ayrılmış olamaz |
| param | `[BYVAL|BYREF] ad AS tip["[]"][TASK OF T]` | Varsayılan BYVAL'dır; dizi parametresi `tip[]` yazımıyla alınır; görev parametresi TASK OF ile |
| SUB | `SUB ad(paramlar)` ... `END SUB` | Değer döndürmeyen yordam; içinden değerli RETURN geçersizdir |
| FUNCTION | `FUNCTION ad(paramlar) AS tip` ... `END FUNCTION` | Dönüş tipi zorunludur ve TASK OF olabilir |

Çağrı tarafının kuralı netttir: parantezsiz ve bağımsız değişkenli çağrı hatadır (`UXB_CALL_PAREN_REQUIRED`); `CALL Ad(args)` ya da kanonik interop biçimi `CALL(Ad, args)` kullanılır. Bu kural, çıplak adın değişken mi çağrı mı olduğu belirsizliğini dil düzeyinde kaldırır.

```basic
DECLARE FUNCTION Topla LIB "libmat.dll" ALIAS "mat_topla" (BYVAL a AS I32, BYVAL b AS I32) AS I32
FUNCTION Kare(ByVal n AS I64) AS I64
    RETURN n * n
END FUNCTION
SUB Yaz(ByVal s AS STRING)
    PRINT s
END SUB
```

## D.3.3 Kullanıcı Tipleri: TYPE, STRUCT, UNION

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| TYPE | `TYPE ad` ... alan ... `END TYPE` | Dilin kendi düzeninde (UX) yerleşen kayıt; **ABI/PACK/ALIGN almaz** — bunlar yalnız STRUCT/UNION'a açıktır |
| STRUCT | `STRUCT ad [ABI C] [PACK n] [ALIGN n]` ... `END STRUCT` | C uyumlu düzen; PACK/ALIGN değeri 1, 2, 4, 8, 16, 32, 64 olabilir; alan düzeni C derleyicileriyle aynıdır |
| UNION | `UNION ad [ABI C] [PACK n] [ALIGN n]` ... `END UNION` | Tüm alanlar **ofset 0**'a yerleşir; kaydın boyutu en geniş alanın boyutudur |
| alan | `ad[(sınırlar)] AS tip` | Alan tipi herhangi bir yerleşik tip ya da başka TYPE olabilir; dizi alanı sınır alır |

Tekil ayrım şudur: TYPE UX düzeninde, derleyicinin kendi hizalama kararlarıyla yerleşir; STRUCT/UNION yalnız C ABI'ında gelir ve FFI alanlarına ham geçirilebilir. Boş bir C ABI kaydı hatadır. Düzenin hesap kuralları D.11.2'dedir.

```basic
TYPE Nokta
    x AS F64
    y AS F64
END TYPE
STRUCT Kayit ABI C PACK 4
    kimlik AS I32
    bayrak AS U8
    dizi(3) AS U8
END STRUCT
```

## D.3.4 ENUM

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| ENUM | `ENUM ad [AS tabantip]` öğe[= ifade][, ...] `END ENUM` | Taban tip opsiyoneldir (`ENUM Renk AS U8`); `=` yoksa öğenin değeri tanımsız kalır — dil otomatik sıralama yapmaz, değeri siz verirsiniz |

```basic
ENUM Renk AS U8
    SIYAH = 0
    BEYAZ = 1
    MAVI = 9
END ENUM
```

## D.3.5 Sınıf Bildirimi: CLASS ve Üyeleri

CLASS, dilin en geniş bildirimi olup üye kümesi kendi içinde beş gruba ayrılır. Başlık şablonu:

`[ABSTRACT|FINAL|SEALED] CLASS ad [EXTENDS taban] [IMPLEMENTS arayüz[, arayüz...]]` ... `END CLASS`

| Üye grubu | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| Erişim bölümü | `PUBLIC|PRIVATE|PROTECTED|RESTRICTED[:]` | Varsayılan PUBLIC'tir; iki nokta opsiyonel görsel ayrıştırıcıdır |
| FRIEND | `FRIEND mod.Ad[, ...]` | Belirli dış modüllere özel erişim açar |
| MIXIN | `MIXIN C1[, C2]` | Sınıfın gövdesine yatay karışım ekler |
| DECORATOR | `DECORATOR ad[(arglar)]` | Sınıfa süsleyici bağlar |
| Alan | `[STATIC] [READONLY|MUTABLE|IMMUTABLE] [DIM] ad[(sınırlar)] AS tip` | DIM sözcüğü opsiyoneldir; IMMUTABLE/READONLY yazmaya kapatır |
| Yordam | `[STATIC] [VIRTUAL|OVERRIDE] METHOD|FUNCTION|SUB|PROPERTY|OPERATOR` | VIRTUAL+OVERRIDE birlikte yazılamaz; OVERRIDE sözleşmesi taban yöntemin VIRTUAL/OVERRIDE olması + imzanın birebir aynı olmasıdır; STATIC+VIRTUAL birleşemez |
| CONSTRUCTOR | `CONSTRUCTOR(paramlar)` gövde | Adsızdır; sınıf adıyla yazılamaz; dönüş tipi yasaktır |
| DESTRUCTOR | `DESTRUCTOR [SınıfAdı]` gövde | Parametre almaz; ad yazılırsa sınıf adıyla birebir eşleşmek zorundadır |
| PROPERTY | `PROPERTY ad AS tip` + GET/SET gövdeleri | Erişici gövdeleri `GET`/`SET` bloklarıyla `END GET`/`END SET`; hiç erişici yazılmazsa ikisi de varsayılan olur |
| OPERATOR | `OPERATOR <op|ad>(paramlar) [AS tip]` | Sınıfa operatör aşırı yükü; MAGIC kancalarıyla birlikte sınıfın operatör yüzeyi |

```basic
CLASS Hesap EXTENDS Temel
    PRIVATE
        bakiye AS F64
    PUBLIC
        CONSTRUCTOR(ilk AS F64)
            bakiye = ilk
        END CONSTRUCTOR
        PROPERTY Bakiye AS F64
        GET
            RETURN bakiye
        END GET
        SET
            bakiye = VALUE
        END SET
        END PROPERTY
        METHOD Cek(ByVal miktar AS F64) AS F64
            bakiye = bakiye - miktar
            RETURN bakiye
        END METHOD
END CLASS
```

## D.3.6 MAGIC Kancaları

MAGIC, sınıfın dile bağlanan gizli operatörleridir. Sözdizimi `MAGIC ad[(paramlar)] [AS tip]` gövde `END MAGIC` biçimindedir; ad yazımı kanonikleşir: `__x` ve `MAGIC_x` aynı kancadır. Bilinen kanca kümesi otomatik tetiklenir; bilinmeyen ad `MAGIC_<AD>` adına düşer ve yalnız elle çağrılabilir. Kanca kümesi:

| Kanca grubu | Adlar | Tetikleyici |
|---|---|---|
| Erişim | GET, SET, CALL | Üye okuma, üye yazma, nesne çağrısı |
| Dizgi | TOSTRING (STR kanonik adı) | STR()/dizgiye dönüşüm bağlamı |
| Aritmetik | ADD, SUB, MUL, DIV, MOD ve tamsayı kardeşleri | İlgili operatörün sınıf tipi üzerindeki çağrısı |
| Bit düzeyi | AND, OR, XOR, NOT, SHL, SHR, ROL, ROR | Bit operatörleri sınıf tipiyle karşılaşınca MAGIC rotasına gider |
| Karşılaştırma | EQ, NE, LT, LE, GT, GE | `= <> < <= > >=` operatörleri |

Kancaların dilde oynadığı rol şudur: operatör tablosuna yeni bir operasyon **ekleyemezsiniz**; yalnız sınıf tipi için mevcut operatörün anlamını devralırsınız. Bu sınır, `a AND b` gibi bir ifadenin hem bit düzeyi hem sınıf kanca rotasında çalışmasını tek karara bağlar.

## D.3.7 INTERFACE, NAMESPACE, MODULE, MAIN

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| INTERFACE | `INTERFACE ad` METHOD satırları `END INTERFACE` | İçinde **yalnız METHOD imzaları** kabul edilir; başka üye reddedilir; imza düğümleri korunur |
| NAMESPACE | `NAMESPACE a.b` ... `END NAMESPACE` | Nitelikli ad alır (`a.b`) ve iç içe girebilir; ad alanı düzeyi DIM'ler `NS.AD` deposuna yeniden yazılır — içerideki çıplak `ad`, dışarıdaki `ns.ad` ve `ns.dizi(i)` erişimi **aynı depo adına** dönüşür |
| MODULE | `MODULE ad` ... `END MODULE` | Ad alanının birim biçimi; üyeleri modül adıyla nitelenir |
| MAIN | `MAIN` ... `END MAIN` | Yalnız genel kapsamda; NAMESPACE/MODULE içinde yazılamaz; iç içe MAIN hatadır; programın çalışması buradan başlar |
| USING | `USING ad.ad[, ad.ad...]` | Nitelemesiz erişim açar |
| ALIAS | `ALIAS ad = hedef` (ya da `ALIAS ad AS hedef`) | Hedef satır sonuna dek ham metin olarak alınır |

## D.3.8 DEF Ailesi, SETSTRINGSIZE, INCLUDE, IMPORT, LIBTYPE

| Komut | Sözdizimi şablonu | Tekil davranış |
|---|---|---|
| DEFINT/DEFLNG/DEFSNG/DEFDBL/DEFEXT/DEFSTR/DEFBYT | `DEFxxx aralık[, aralık...]` | Harf aralığı bildirimi: aralık tek harf ya da `A-B` biçimindedir; başka ifade reddedilir. DEFEXT 80-bit geniş kayanı, DEFBYT 1 baytlık I8'i bağlar |
| SETSTRINGSIZE | `SETSTRINGSIZE ifade` | String üretiminin uzunluk ölçüsünü ayarlar; tek sayısal ifade alır, dizgi reddedilir; varsayılan ölçü 255'tir |
| INCLUDE | `INCLUDE "yol"` | Uzantı .bas/.uxb/.uxbh/.bi/.inc olmalıdır; yol güvenliği denetimi: `:`, baştaki `\`/`/`, `/../` ve denetim karakterleri yasaktır |
| IMPORT | `IMPORT(C|CPP|ASM, "dosya")` | Uzantı dile göre zorlanır: C için .c, CPP için .cpp/.cc/.cxx, ASM için .asm/.s; kaynak düzeyi yabancı birim bildirimi |
| LIBTYPE | `LIBTYPE "manifest.library_type.json"` | Kütüphane tip sözleşmesini derleme anında okur ve tip adını kaydeder; **yerleşik tip adını gölgelemek hatadır** |

DEF ailesinin çalışma modeli şudur: bildirim, harf→tip eşlemesi olarak derleyicinin tip kayıt katmanına yazılır ve üç motor da bu kaydı taşır. Dilin genel kuralı unutulmamalıdır: `DIM` ile bildirilen her değişken `AS` ister ve açık tip yazımı, DEF aralığından önceliklidir. Bu yüzden kılavuz stili DEF aralıklarını belge başı tip sözleşmesi olarak kullanır; kritik değişkenlerde her zaman açık DIM yazar.

```basic
DEFSTR s
DEFLNG k-n
LIBTYPE "manifests/library_types/uxmath/rational.library_type.json"
```

## D.3.9 Etiketler ve Etiket Kuralı

Etiket, satır başında yazılan bir tanıtıcı ya da **sayı**dan ve iki noktadan oluşur: `tekrar:` ya da `100:`. Etiket tanıma kuralı deyim dağıtım tablosunun ayrı bir kapısındadır: satırın ilk belirteci tanıtıcı/sayı ve ikinci belirteç `:` ise etiket düğümü kurulur. Etiketler yalnız GOTO ve GOSUB'un hedefidir ve aynı ad alanını paylaşırlar. Yapısal akışta etikete ihtiyaç kalmaz; etiket, makine düzeyi akış (D.6) ve yordam içi kısa sıçramaların aracıdır.

---

# D.4 Akış Deyimleri — Derin Başvuru

## D.4.1 IF

| Biçim | Şablon | Tekil davranış |
|---|---|---|
| Tek satır | `IF koşul THEN st [ELSE st]` | ELSE tek satırlı IF'e bağlanır; ikiden fazla deyim iki noktayla zincirlenir |
| Blok | `IF koşul THEN` ... [`ELSEIF koşul THEN`] ... [`ELSE`] ... `END IF` | ELSEIF'in THEN'i zorunludur; zincir yukarıdan aşağı ilk doğru koşulda durur |

## D.4.2 SELECT CASE

Şablon: `SELECT CASE ifade` [CASE ...] ... `END SELECT`. CASE satırlarının üç biçimi ve karşılaştırma operatörü kümesi şöyledir:

| Biçim | Şablon | Tekil davranış |
|---|---|---|
| IS | `CASE IS op ifade[, IS op ifade...]` | op kümesi `= <> < <= > >=` ile sınırlıdır; tek satırda birden çok IS koşulu virgülle |
| TO | `CASE a TO b` | Aralık testi; iki uç dâhildir |
| Değer listesi | `CASE e1[, e2...]` | Eşitlik testi listesi |
| ELSE | `CASE ELSE` | Hiçbir CASE eşleşmezse dal |

Tekil davranış: **ilk eşleşen blok çalışır ve düşüş yoktur** — C'nin switch'indeki fall-through uXBasic'te bulunmaz. Eşleşme dizi düzeyinde dolaşılır; bu yüzden CASE satırlarının sırası anlamlıdır ve örtüşen aralıklarda ilk satır kazanır.

```basic
SELECT CASE puan
    CASE IS >= 90
        PRINT "Pekiyi"
    CASE 70 TO 89
        PRINT "Iyi"
    CASE 50, 55, 60
        PRINT "Gecti"
    CASE ELSE
        PRINT "Kaldi"
END SELECT
```

## D.4.3 FOR, FOR EACH, WHILE, DO

| Komut | Şablon | Tekil davranış |
|---|---|---|
| FOR | `FOR ad = başl TO son [STEP adım]` ... `NEXT [ad]` | Adım yoksa 1 sentezlenir; adım 0 çalışma anı hatasıdır; koşul ilk yinelemeden **önce** sınanır; NEXT'te ad yazılırsa FOR değişkeniyle birebir eşleşmek zorundadır |
| FOR EACH | `FOR EACH öğe[, dizin] IN kaynak[, kaynak...]` ... `NEXT [öğe]` | Dört kaynak türü kendi döngüsüne iner (tablo aşağıda) |
| WHILE | `WHILE koşul` ... `WEND` | Ön koşullu döngünün klasik biçimi; DO'nun WHILE_WEND modu olarak kanonikleşir |
| DO | `DO [WHILE|UNTIL koşul]` ... `LOOP [WHILE|UNTIL koşul]` | **Beş mod**: DO WHILE (ön-true), DO UNTIL (ön-false), LOOP WHILE (arka-true), LOOP UNTIL (arka-false), koşulsuz (sonsuz). Koşul konumu gövdeyi indeksler |
| DO EACH | `DO EACH öğe[, dizin] IN ...` ... `LOOP` | FOR EACH'in simetrik ikizidir: ikinci değişken LIST/SET'te 0 tabanlı sıra, DICT'te değerdir |

FOR EACH'in kaynak tablosu, dilin koleksiyon görüşünün özetidir:

| Kaynak | Öğe değişkeni alır | İkinci değişken (dizin) |
|---|---|---|
| Dizi | Eleman (tek boyut) | Canlı sınırlardaki konum |
| STRING | UTF-8 kod noktası | Bayt ofseti |
| LIST | Eleman | Anlık görüntüdeki sıra (0 tabanlı) |
| DICT | **Anahtar** | Anahtarın değeri |
| SET | Üye | Anlık görüntüdeki sıra (0 tabanlı) |

DICT'te öğe değişkeninin anahtar taşıması kuralı, `DICTGET` çağrısını çoğu yerde gereksiz kılar: `FOR EACH k, v IN sozluk` yazımı anahtar ve değeri birlikte verir.

```basic
FOR EACH harf IN "selam"
    PRINT harf; " ";
NEXT
FOR EACH k, v IN sozluk
    PRINT k; "="; v
NEXT
```

## D.4.4 EXIT ve CONTINUE

| Komut | Şablon | Tekil davranış |
|---|---|---|
| EXIT | `EXIT [FOR|DO|WHILE|IF]` | Ayraçsız EXIT en yakın bloktan çıkar (ANY anlamı); IF yalnız EXIT için geçerlidir |
| CONTINUE | `CONTINUE [FOR|DO|WHILE]` | CONTINUE IF geçersizdir; komut çıkış isteğini `CONTINUE:mod` olarak taşır |

## D.4.5 TRY, CATCH, FINALLY, THROW, ASSERT

Şablon: `TRY` ... `CATCH [değişken]` ... [`FINALLY`] ... `END TRY` ve `THROW ifade`. Kurallar:

| Kural | Davranış |
|---|---|
| En az biri | CATCH ve FINALLY'den en az biri yazılmalıdır |
| İlk CATCH | Çalışma anı yalnız **ilk** CATCH düğümünü bağlar: tip seçmeli CATCH zinciri yoktur, ayrım değişkenin değerinden yapılır |
| Yakalanamayanlar | SELF_DEADLOCK, LOCK_DEADLOCK ve TASK_WAIT_CYCLE dışa sızamaz; TRY bunları yakalayamaz |
| FINALLY | Bekleyen bir akış transferini (EXIT/RETURN/THROW) saklar, gövdeyi çalıştırır, transferi yeniden kurar |
| THROW | İfadesiz THROW hatadır; ifade herhangi bir tipte değer olabilir |
| ASSERT | `ASSERT koşul[, mesaj]`; koşul yanlışsa mesajlı tanı üretir |

```basic
TRY
    OPEN "veri.dat" FOR INPUT AS #1
    GET #1, , deger
    CLOSE #1
CATCH hata
    PRINT "Okuma basarisiz: "; hata
FINALLY
    CLOSE
END TRY
```

## D.4.6 GOTO, GOSUB, RETURN, END, DELETE

| Komut | Şablon | Tekil davranış |
|---|---|---|
| GOTO | `GOTO etiket` | Etiket tanıtıcı **veya sayı** olabilir |
| GOSUB | `GOSUB etiket` | Yığın tabanlı alt yordam sıçraması; RETURN'e bağlanır |
| RETURN | `RETURN [ifade]` | Çağrı bağlamında değer döndürür; bağlam yoksa GOSUB dönüşüdür; iki ve üzeri bağımsız değişken hatadır |
| END | `END` | Programı bitirir (blok kapısı olmayan biçim); `END X` biçimleri D.3–D.7'deki blokları kapatır |
| DELETE | `DELETE ifade` | Nesne/bellek ömrünü bitirir; hedef ifadedir |

## D.4.7 LOCK ve UNSAFE

| Komut | Şablon | Tekil davranış |
|---|---|---|
| LOCK | `LOCK hedef[, hedef...]` ... `END LOCK` | Hedef tanıtıcıdır; MUTEX ve CONSOLE dahil anahtar sözcükleri de geçerlidir; bağlamsal tanınır — arkasından ad gelmezse deyim değildir. LOCK altında SPAWN beklemeye ertelenir |
| UNSAFE | `UNSAFE` ... `END UNSAFE` | Satırda tek başına yazılmalıdır (ardından EOL ya da `:`); doğrulanmış bölge işaretçisidir |

Ölüm kilitleri tanı düzeyinde yakalanır: kendi kendine kilit (SELF_DEADLOCK) ve kilit döngüsü (LOCK_DEADLOCK) TRY'dan geçemez (D.4.5).

## D.4.8 Atama Ailesi

Atama, dilin en geniş operatör ailesidir ve 16 biçimi tablo tablo şöyledir. Hedef: ad, dizi elemanı `a(i)`, alan `a.b`, alan elemanı `a.b(i)`.

| Operatör | Tekil davranış |
|---|---|
| `=` | Atama; deyim bağlamında atama, ifade bağlamında eşitlik testi — bağlam tek kararla ayrılır |
| `+=` | Toplama ataması; **STRING'te birleştirme** yapar |
| `-=` | Çıkarma ataması |
| `*=` | Çarpma ataması |
| `/=` | Bölme ataması; sonuç **her zaman FLOAT**'tur |
| `\=` | Tamsayı bölme ataması |
| `%=` | Kalan ataması; sağ işlenen sıfır hatadır |
| `&=` | Bit düzeyi AND ataması |
| `|=` | Bit düzeyi OR ataması |
| `^=` | XOR ataması |
| `<<=`, `>>=` | Kaydırma ataması; `>>=` işaret duyarlıdır: U tiplerinde mantıksal, işaretlilerde aritmetik kaydırma; kaydırma miktarı 31'e maskelenir |
| `**=` | Kuvvet ataması; tamsayı negatif üs hatadır |
| `ROL=`, `ROR=` | Döndürmeli kaydırma ataması |
| `=+` | **Toplama ataması değildir**: düz atamadır (`a =+ b` ⇒ `a = b`) |
| `=-` | Sağ işlenenin **negatifini** atar (`a =- b` ⇒ `a = -b`) |

İki özel atama biçimi daha vardır: `MID(a, i, j) = x` (string parça ataması, ayrı düğüm: a'nın i. karakterinden j karakter uzunluğundaki alana x yazılır) ve PIPE gövdesindeki `OUTPUT = x` (PIPE üretim ataması; `pipeAd = x` ile eşdeğerdir ve gövdede son atama kazanır). Sınıf ve arayüz tipi hedeflerde bileşik operatör reddedilir: sınıf ataması yalnız `=`'dir; bu kural, aşırı yüklenmiş operatör zincirlerinin atamaya karışmasını engeller. Çıplak çağrı satırı (`Ad` tek başına) ifade deyimine düşmez; parantez hatası verir (D.3.2).

---

# D.5 G/Ç, Konsol, Dosya ve Süreç Deyimleri — Derin Başvuru

## D.5.1 PRINT ve INPUT

| Komut | Şablon | Tekil davranış |
|---|---|---|
| PRINT | `PRINT [#h,] e1[,|; e2]...` | `,` bir bölge atlar (bölge genişliği 14'tür); `;` bitişik yazar; satır sonu ayraçla bitmezse imleç iner; `#h` dosya formu düğümü ayrı op'tur |
| INPUT | `INPUT [istem][;|,] hedef[, hedef...]` | İstem dizgisi iki ayraca göre hizalanır; **hedef tanıtıcı olmak zorundadır** — ifadelere yazılamaz. STRING hedef metni aynen alır; sayısal hedef sayısal çözümlemeden geçer |
| INPUT # | `INPUT #h[, hedef...]` | Dosyadan satır okur; bilinmeyen değişken örtük sayısal kurulur |
| INPUTF | `INPUTF #h[, hedef...]` | INPUT # ile aynı gramer, ayrı düğüm adı; kanal tabanlı alan okuma biçimi |

## D.5.2 Dosya Kanalları: OPEN, CLOSE, GET, PUT, SEEK

| Komut | Şablon | Tekil davranış |
|---|---|---|
| OPEN | `OPEN dosya FOR mod AS [#]h [LEN = n]` | Mod yazımları ve takma adları: `INPUT|IN|I`, `OUTPUT|OUT|O`, `APPEND|A`, `BINARY|BIN|B`, `RANDOM|RAND|R`. Kanal numarası 1..255'tir; LEN 0'dan büyük olmak zorundadır |
| CLOSE | `CLOSE` ya da `CLOSE [#]h[, #h...]` | **Ayraçsız CLOSE tüm kanalları kapatır** — tekil davranışı budur; numaralı biçim yalnız seçili kanalları kapatır |
| GET | `GET [#]h[, [konum][, bayt]] hedef` | 2–4 bağımsız değişken; bayt 1, 2 ya da 4 olabilir; **konum 0'dan küçükse sıralı okuma** yapılır; hedef tanıtıcıdır |
| PUT | `PUT [#]h[, [konum][, bayt]] ifade` | GET'in yazan kardeşi; bayt alanı BINARY modun alanıdır |
| SEEK | `SEEK [#]h[, konum]` | **1 tabanlıdır**; konumsuz biçim geçerli konumu döndürür; konum < 1 hatadır |
| LOF | `LOF(k)` | Kanalın uzunluğunu verir; kanal 1..255 dışında hatadır |
| EOF | `EOF(k)` | Dosya sonunda −1, değilse 0 |

```basic
OPEN "puan.dat" FOR OUTPUT AS #1
PRINT #1, "Ali"; ","; 90
CLOSE #1
OPEN "puan.dat" FOR INPUT AS #1
INPUT #1, ad, puan
CLOSE #1
PRINT ad; ": "; puan
```

## D.5.3 Konsol ve Süreç

| Komut | Şablon | Tekil davranış |
|---|---|---|
| LOCATE | `LOCATE satır, sütun` | Virgül zorunludur; tekil form yoktur |
| COLOR | `COLOR ön, arka` | İki ifade de zorunludur |
| CLS | `CLS` | Bağımsız değişken **reddedilir** — ekran temizleme tek biçimdir |
| SHELL | `SHELL komut [seçenek]...` | Seçenek anahtarları tablo aşağıda; varsayılan TIMEOUT 0'dır |

SHELL'in seçenek anahtarları, lexer'ın 8. sınıfındaki özel kelimelerdir:

| Seçenek | Anlamı |
|---|---|
| NOWAIT | Beklemeden başlatır; çıkış kodu yoktur |
| TIMEOUT e | Milisaniye e kadar bekler; süre dolarsa dönüş kodu **124**'tür ve native yolda özel işaret sayılır |
| RUNPATH e | Çalışma dizinini değiştirir |
| OUTPATH e / ERRPATH e | Standart çıktı/hata akışını dosyaya yazar |
| OUTVAR ad / ERRVAR ad | Çıktı/hata akışını ad dizgisine alır; ad boşsa geçici dosya silinir |
| CODEVAR ad | Dönüş kodunu ad değişkenine yazar |

```basic
SHELL "ping -n 1 host" TIMEOUT 2000 OUTVAR cevap CODEVAR kod
IF kod = 0 THEN PRINT "cevap var"
```
# D.6 Bellek ve Makine Deyimleri — Derin Başvuru

uXBasic'in bellek ailesi, makineye yaklaşan üç kapıdan oluşur: sanal havuz işlemleri, ham bellek işlemleri ve işaretçi okumaları. Bu bölümde deyimler işlenir; PEEK okuma fonksiyonları D.8'de, işaretçi tipleri D.10'dadır.

## D.6.1 POKE Ailesi

| Komut | Şablon | Tekil davranış |
|---|---|---|
| POKEB | `[NATIVE|VIRTUAL] adres, değer` | 1 bayt yazar |
| POKEW | `[NATIVE|VIRTUAL] adres, değer` | 2 bayt yazar |
| POKED, POKE | `[NATIVE|VIRTUAL] adres, değer` | 4 bayt yazar; **POKE, POKED'ın yazım kardeşidir** ve aynı düğüme düşer |
| POKEQ | `[NATIVE|VIRTUAL] adres, değer` | 8 bayt yazar |
| POKES | `[NATIVE|VIRTUAL] adres, metin[, uzunluk]` | String baytlarını adresle yazar; uzunluk 2–3 (modlu 3–4) bağımsız değişken alır; uzunluk kaynak uzunluğundan büyükse hatadır |

Mod öneki kuralı tüm ailede aynıdır: ilk bağımsız değişken NATIVE ya da VIRTUAL anahtar kelimesi ise modu seçer ve arite bir artar. Mod yoksa yazım **sanal havuza** gider. NATIVE mod, gerçek makine adresine yazar ve okuma/yazma öncesi adres aralığı denetiminden geçer.

## D.6.2 MEMCOPY ve MEMFILL Aileleri

| Komut | Şablon | Tekil davranış |
|---|---|---|
| MEMCOPYB/W/D/Q | `[NATIVE|VIRTUAL] hedef, kaynak, sayı` | Eleman boyutu 1/2/4/8 bayttır; taşınan toplam `sayı × eleman boyutu`'dur; sıra **hedef önce** (kaynak sonra) |
| MEMFILLB/W/D/Q | `[NATIVE|VIRTUAL] adres, değer, sayı` | Sayı adet elemanı değerle doldurur |

Dizi tarafının kuralı: dizi elemanına işaret eden her biçim NATIVE moda zorlanır; sanal havuz doğrudan dizinin gölgesine girmez.

## D.6.3 Sanal Havuz: VIRTUAL, SETNEWOFFSET

| Komut | Şablon | Tekil davranış |
|---|---|---|
| VIRTUAL | `VIRTUAL ramBoyut[, diskBoyut]` | Sanal havuzu kurar; boyutlar **yalnız sayı + K/M/G/T ekidir** (ifade değildir): `VIRTUAL 64M`. RAM sınırı 64K..2G'dir |
| SETNEWOFFSET | `SETNEWOFFSET hedef[, ] yeniadres` | Hedefin ofsetini yeniden bağlar; virgül opsiyoneldir — iki yazım da geçerlidir |

## D.6.4 INC, DEC ve ++/-- Operatörleri

| Biçim | Şablon | Tekil davranış |
|---|---|---|
| Deyim | `INC ad` / `DEC ad` | Yalnız tanıtıcı alır; sonda ek token reddedilir |
| Operatör | `ad++` / `ad--` | Ayrı düğüm; çalışma anında **dizi elemanı ve alan** da destekler |
| Genişlik | — | Artırım/azaltım **64-bit'tir**: 32-bit sarmalama yoktur |

## D.6.5 RANDOMIZE, SETSTRINGSIZE, DELETE, VIRTUAL Bellek Örneği

| Komut | Şablon | Tekil davranış |
|---|---|---|
| RANDOMIZE | `RANDOMIZE [tohum]` | Tohumsuz biçim saate göre tohumlar; durum **görev başınadır** — SPAWN ile doğan görev kendi üreticisini taşır |
| SETSTRINGSIZE | `SETSTRINGSIZE ifade` | String ölçüsünü ayarlar (D.3.8) |
| DELETE | `DELETE ifade` | Nesne ya da bellek ömrünü bitirir (D.4.6) |

Örnek — sanal havuz kurup yazmak ve okumak:

```basic
VIRTUAL 16M
DIM adres AS U32
adres = 4096
POKEB adres, 65
POKEW adres + 8, 12345
POKEQ adres + 64, 987654321
PRINT PEEKB(adres)
PRINT PEEKW(adres + 8)
```

## D.6.6 İşaretçi Okumaları: VARPTR, SADD, STRPTR, LPTR, CODEPTR

| Fonksiyon | Şablon | Tekil davranış |
|---|---|---|
| VARPTR | `VARPTR(ad)` | Değişkenin gerçek adresini verir; değişken **sabitlenir** (pin) — adres sonradan kaymaz; dizi verilirse `i × elemanAdımı` formülüyle eleman adresi alınır |
| SADD | `SADD(s)` | String'in **NUL ekli gerçek veri adresini** verir; string sabitlenir |
| STRPTR | `STRPTR(s)` | String veri göstergesi; NATIVE çalışma anının tipidir |
| LPTR | `LPTR(etiket)` | Etiketin kod adresi; **yalnız x64 yolda** anlamlıdır, yorumlayıcı reddeder |
| CODEPTR | `CODEPTR(rutin)` | Rutinin kod adresi; LPTR ile aynı çalışma anı kuralına tabidir |
| @ | `@ad` | Tekil & operatörünün adres okuması: tanıtıcının adresini verir |

Bu kapıların ortak sözleşmesi şudur: adresler tek motorda değil **beş motorda aynı sayılmalıdır**; bu yüzden yorumlayıcıda kod adresi almak hatadır — yorumlayıcının kodu yoktur. LPTR/CODEPTR'i yalnız native hedefte ve geri çağrı sözleşmeleriyle kullanın.

## D.6.7 INLINE: Gömülü x64

Şablon: `INLINE( hedef, sözdizimi, ABI=WIN64 ) gövde END INLINE`. Gövde ham token akışıdır; eski gömülü biçim adları reddedilir. Tekil davranış: gövde, x64 hedefte doğrudan yan yana kod (sidecar) olarak yayılır ve WIN64 çağrı kuralıyla kayıt sırası (rcx, rdx, ...) geçerlidir. INLINE yalnız x64 hedefte anlam taşır; diğer motorlarda bildirim düzeyinde korunur.

```basic
FUNCTION IkiKat(ByVal n AS I64) AS I64
    INLINE(x64, nasm, ABI=WIN64)
        mov rax, rcx
        add rax, rcx
        ret
    END INLINE
END FUNCTION
```

---

# D.7 Eşzamanlılık ve Olay Deyimleri — Derin Başvuru

uXBasic'in eşzamanlılık modeli beş bildirimsel soyutlama üstüne kurulur: TASK (görev tutamacı), EVENT (olay), PIPE (değer üretici), THREAD ve PARALEL (görev hedef biçimleri), SLOT (tablo ve anahtar). Tümü dil düzeyinde bildirimle yazılır ve SPAWN ile doğar.

## D.7.1 Görev Bildirimleri: EVENT, PIPE, THREAD, PARALEL

| Bildirim | Şablon | Tekil davranış |
|---|---|---|
| EVENT | `EVENT ad[(paramlar)][, üstbilarglar]` [gövde] `END EVENT` | **AS dönüş tipi yasaktır** — olay değer üretmez, bildirir; END EVENT yazılırsa görev kapsamlı ad kazanır |
| PIPE | `PIPE ad[(paramlar)] AS tip` ya da `PIPE ad girdi[AS tip] AS tip` | PIPE **değer üretir**: dönüş tipi zorunludur; parantezsiz biçim çıplak girdi paramı kabul eder. Gövdede `OUTPUT = x` üretim atamasıdır |
| THREAD | `THREAD ad[(paramlar)] [AS tip]` | SPAWN'un hedef tipidir; AS opsiyoneldir |
| PARALEL | `PARALEL ad[(paramlar)] [AS tip]` | THREAD ile aynı imza kuralı; paralel hedef bildirimi |

SPAWN bir **ifadedir**, deyim değil: `DIM t AS TASK = SPAWN İş(1)` ya da tip belirtmeli `DIM t AS TASK OF I32 = SPAWN İş(1)`. Kural: SPAWN'un hedefi THREAD ya da PARALEL bildirimi olmalıdır; BYREF ya da dizi parametreli görev hatası SPAWN'a mal edilir. Görev doğduğunda rastgele üreticisi atasının sıradaki 64 bitiyle tohumlanır (D.8.5).

## D.7.2 SLOT: Üç Biçim

| Biçim | Şablon | Tekil davranış |
|---|---|---|
| Tablo | `SLOT` satırlar `END SLOT` | Tablo 0..255 anahtar taşır; satır `ad id ON|OFF [EVENT|PIPE|THREAD|PARALEL] hedef` biçimindedir |
| Denetim | `SLOT ad ON|OFF` | Tek bir slot anahtarını açar/kapatır |
| Ayırma | `SLOT EVENT|PIPE|THREAD|PARALEL [<I8|U8 n>|n]` | Yeni slot ayırır; `<I8|U8>` bayt ek açıklaması yalnız I8/U8'de geçerlidir |

## D.7.3 ON, OFF, TRIGGER

| Komut | Şablon | Tekil davranış |
|---|---|---|
| ON | `ON EVENT|PIPE|THREAD|PARALEL hedef [SLOT <I8|U8 n> | SLOT n]` | Olayı/hedefi açar; SLOT eki opsiyoneldir |
| OFF | `OFF ...` | Aynı hedef kapatma biçimi |
| TRIGGER | `TRIGGER hedef[, veri...]` ya da `TRIGGER EVENT|PIPE|THREAD|PARALEL hedef[, veri...]` | Kısa biçim slot tablosundan çözülür; uzun biçim doğrudan hedefe tetik verir |

## D.7.4 LOCK ve Görevlerin Bekleyişi

LOCK (D.4.7) eşzamanlılığın kilit taşıdır. Tekil kuralları: LOCK altında SPAWN beklemeye ertelenir (PENDING); kendi kendine kilit ve kilit döngüsü tanı düzeyinde yakalanamaz hatalardır (TRY'ı geçmez); görevlerin birbirini beklemesi döngüye girerse TASK_WAIT_CYCLE ile durur.

## D.7.5 TASKGROUP

TASKGROUP bir **tip**'tir: `DIM g AS TASKGROUP` ile görev tutamağı grubu taşınır. Grupta `.ADD(t)` ile tutamaç toplanır ve `.JOIN()` ile toplu bekleme yapılır; üye sonuçları `.RESULT` ile tek tek okunur. Deyim biçimi yoktur — grup, SPAWN'dan dönen tutamaçlarla doldurulur. Görev tutamacının metot kümesi şöyledir: `.WAIT()` (argümansız bekleme), `.JOIN()` (katılma), `.CANCEL()` (iptal), `.RESULT` (sonuç), `.ERRORTEXT` (hata metni); TASKGROUP'ta `.ADD` ve `.JOIN`.

Örnek — üç görev doğurup toplu beklemek ve sonuçları okumak:

```basic
THREAD Worker(x AS I32)
    RETURN x * 2
END THREAD
DIM g AS TASKGROUP
DIM t1 AS TASK = SPAWN Worker(1)
DIM t2 AS TASK = SPAWN Worker(2)
g.ADD(t1)
g.ADD(t2)
g.ADD(SPAWN Worker(3))
g.JOIN()
PRINT t1.RESULT
PRINT t2.RESULT
```

Örnek — PIPE üreticisi ve |> ile taşınan değer:

```basic
PIPE Sayac() AS I32
    DIM i AS I32
    FOR i = 1 TO 3
        OUTPUT = i
    NEXT
END PIPE
MAIN
    DIM x AS I32
    x = Sayac() |> Sayac()
    PRINT x
END MAIN
```

---

# D.8 Yerleşik Fonksiyonlar — Tam Kategori Envanteri

Kısım 2'nin 9. bölümünde yerleşik fonksiyonları kategorilerle tanıştırmıştık; burada envanter tamamlanır ve her fonksiyonun imzası ile tekil davranışı kayıt altına alınır. Çağrı adı sayısı **98**'dir; ad tablosu harf duyarsızdır ve sondaki `$` yazımı yok edilir: `LEFT$` ≡ `LEFT`. Yönlendirmenin ilk kuralı: on altı matematiksel ad (ABS, INT, SGN, VAL, CINT, CLNG, CDBL, CSNG, FIX, SQR, SIN, COS, TAN, ATN, EXP, LOG) **tam değerle** değerlendirilir — tamsayı kısayolu yoktur; `SQR(2.75)` kökünü bozmak diye bir kural bulunmaz. Metin fonksiyonları sayısal yolda 0 döndürür ve değerleri metin değerlendiriciden gelir.

## D.8.1 Matematik ve Dönüşüm

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| ABS | `ABS(x)` → F64/I | İşaret kaldırır; tam değerle çalışır |
| SGN | `SGN(x)` → I32 | −1/0/+1 üçlü işareti |
| SQR, SQRT | `SQR(x)` → F64 | Aynı fonksiyonun iki adı; negatif bağımsız değişken alan hatasıdır |
| SIN, COS, TAN, ATN | `(x)` → F64 | Radyan temelli dört trigonometrik temel |
| LOG | `LOG(x)` → F64 | Doğal logaritma; x ≤ 0 alan hatasıdır |
| EXP | `EXP(x)` → F64 | e'nin kuvveti |
| INT | `INT(x)` → I | **Tabana yuvarlar** (floor); tamsayı sınıfı bağımsız değişken değişmeden geçer |
| FIX | `FIX(x)` → I | **Sıfıra doğru kırpar** (truncate); INT'in payı farklı tek kardeşidir |
| CINT | `CINT(x)` → I32 | **Çift'e yuvarla** (banker's) kuralı; ±2³¹'e kırpılır |
| CLNG | `CLNG(x)` → I32 | CINT ile aynı yuvarlama kuralı; ad long anlamına gelir |
| CDBL | `CDBL(x)` → F64 | Çift duyarlığa çevirir; U64 tam genişlikte korunur |
| CSNG | `CSNG(x)` → F32 | Tek duyarlığa çevirir |
| VAL | `VAL(s)` → F64 | Dizgiden sayı; tam sayı sonucu ve 9×10¹⁸ altı değer tamsayı olarak taşınır |
| VALINT | `VALINT(s)` → I32 | Dizgiden I32 |
| STR | `STR(x)` → STRING | Sayıdan dizgi |
| ASC | `ASC(s)` → I32 | İlk baytın kodu; boş dizgi hata sayılır |
| CHR | `CHR(k)` → STRING | 0..255 kodu bayta çevirir; dışı hatadır |

## D.8.2 Metin

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| LEFT | `LEFT(s, n)` → STRING | Soldan n bayt; `$`'li yazım aynı fonksiyondur |
| RIGHT | `RIGHT(s, n)` → STRING | Sağdan n bayt |
| MID | `MID(s, baş[, uzunluk])` → STRING | **1 tabanlıdır**; baş < 1 hatadır; baş > uzunluk → boş; uzunluktasız biçim satır sonuna dek okur |
| MID ataması | `MID(a, i, j) = x` | Okuma değil **yazma** biçimi: a'nın i'den j baytına x'i yazar |
| INSTR | `INSTR([baş,] saman, iğne)` → I32 | 2–3 argüman; 3 argümanlıda baş < 1 → 1 kabul edilir; bulunamazsa 0 |
| UCASE, LCASE | `(s)` → STRING | Harf büyütme/küçültme |
| TRIM, LTRIM, RTRIM | `(s)` → STRING | Boşluk kırpmayı üç konumda yapar |
| SPACE | `SPACE(n)` → STRING | n adet boşluk; üretim sınırı 0..65535'tir |
| STRING | `STRING(n, ch)` → STRING | ch ya 0..255 koddur ya da dizginin **ilk baytı**; dışı hatadır |
| HEX | `HEX(x)` → STRING | Onaltılı; negatifte **64-bit ikiye tümleyen** yazım |
| OCT | `OCT(x)` → STRING | Sekizli; negatif kuralı HEX ile aynı |
| BIN | `BIN(x)` → STRING | İkili; baştaki sıfırlar baskılanır, boşsa "0" |
| CPLEN | `CPLEN(s[, ofset])` → I32 | UTF-8 kod noktasının **bayt genişliği**: baş bayta göre 1..4 verir; 0 tabanlı bayt ofsetinden okur |

## D.8.3 Bellek ve İşaretçi

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| PEEKB/W/D/Q | `PEEKx [NATIVE|VIRTUAL] adres` | 1/2/4/8 bayt okur; **dönüşler işaretsizdir** — PEEKD U32, PEEKQ U64 döndürür; hiçbir motorda negatif dönmeme sözleşmesi |
| PEEK | `PEEK [NATIVE|VIRTUAL] adres` | 4 bayt; PEEKD ile aynı |
| PEEKS | `PEEKS [NATIVE|VIRTUAL] adres, uzunluk` → STRING | Adresten uzunluk bayt okuyup string döndürür |
| VARPTR, SADD, STRPTR, LPTR, CODEPTR | D.6.6 | Adres okumaları |
| SIZEOF | `SIZEOF(x)` → I32 | Önce **dizi** bakılır (çalışma anı sınırlarından); sonra tip adı düzen boyutu; dinamik sınırlı dizide derleme sabiti istenir |
| OFFSETOF | `OFFSETOF(tip, "yol")` → I32 | Alanın düzen ofseti; ikinci bağımsız değişken **string olmak zorundadır** |
| INSTANCEOF | `INSTANCEOF(nesne, Sınıf)` → I32 | Sınıf soy ağacında türetme yürüyüşü; eşleşme −1, değil 0; ağaç üst sınırı 64 adımdır |
| TYPEOF | `TYPEOF(x)` → STRING | Değerin tip adı |

## D.8.4 Koleksiyonlar

Koleksiyon fonksiyonları handle üstünde çalışır; handle aslında dahili dizi dizinidir ve `+1`'lidir: bu, sıfır handle'ın "geçersiz" sayılmasını tek karara bağlar. Uye erişimi **serbest çağrı** biçimindedir (`LISTGET(h, i)`), `h.Get(i)` biçimi değil — koleksiyonlar tip değil değer taşıyıcısıdır. Tam üye tabloları ve örnekler D.11.3'te.

## D.8.5 Zaman ve Rastgele

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| RND | `RND` ya da `RND(x)` → F64 | Üreteç xoshiro256'dır; SplitMix64 tohumlama; varsayılan tohum sabittir. **RND(x<0)**: x ile tohumlayıp yeni değer verir; **RND(0)**: son değeri tekrar eder; tamsayı bağlamında [0,1)'in tamsayı kısmı alınır |
| TIMER | `TIMER` → F64 | Gece yarısından bu yana geçen süre (saniye) |
| TIMER | `TIMER("birim")` → F64 | Birim ölçekli süre; birimler ve katsayılar tablo aşağıda |
| TIMER | `TIMER(baş, son, "birim")` → F64 | İki damga arasını birime çevirir: (son−baş) × katsayı |

| Birim | Katsayı (1 bölü) |
|---|---|
| ns | 1×10⁹ |
| us | 1×10⁶ |
| ms | 1×10³ |
| s | 1 |
| min | 60 |
| h | 3600 |
| day | 86400 |
| year | 31557600 (Jülyen yıl: 365,25 gün) |

## D.8.6 Dosya ve Klavye

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| LOF | `LOF(k)` → I32 | Kanal uzunluğu; kanal 1..255 dışı hatadır |
| EOF | `EOF(k)` → I32 | Dosya sonu −1/0 |
| INKEY | `INKEY(duyarlık[, durum])` | Klavye kuyruğundan çeker; ikinci bağımsız değişken **değişken olmak zorundadır** ve basılış varsa 1/yoksa 0 alır |
| GETKEY | `GETKEY()` | Bloklayan tek tuş okuma |

## D.8.7 Geniş Sayı Ailesi: BIGINIT ve Kurucu Çağrıları

Geniş kayan sayılar dilin iki farklı taşıma modeliyle yaşar ve bu ayrım tablonun anahtarıdır:

| Ad | Model | Varsayılan hassasiyet | Tekil davranış |
|---|---|---|---|
| BIGINIT | Çağrı | — | `BIGINIT(kind, değer[, hassasiyet])`; kind yazımları: BIGI/BIGINT/BIGINTEGER, BIGF/BIGFLOAT, BIGD/BIGDECIMAL, BALL; genel kurucu |
| BIGF | Tip + çağrı | 256 bit | Handle modeli: 8 baytlık tanıtıcı; dizi hücresi 16 bayt |
| BIGD | Tip + çağrı | 80 bit | Handle modeli; ondalık (decimal) aile |
| BALL | Tip + çağrı | 256 bit | Handle modeli; genel amaçlı büyük sayı |
| BIGI/BIGINT | Çağrı | — | Hassasiyetsiz tamsayı; bölme tdiv_q kuralıyla; MOD yalnız BIGI'de vardır |
| F80 | **Tip** | 80 bit | Sabit-değer tipi: 16 bayt depolama, 10 bayt payload; `DIM x AS F80` biçiminde |
| F128 | **Tip** | 128 bit | Sabit-değer tipi: 16 bayt depolama |
| FP80, FP128, EXTFP | Çağrı | 80/128 | `FP80(v[,p])` BIGF türüyle 80 bit hassasiyetli değer üretir; F80 tipinin çağrı yüzeyi |

İkili işlemler (+, −, *, /, \, MOD) geniş ailede doğrudan çalışır: sembol çözümlemesi `uxb_<kind>_<işlem>` köprüsüne gider, sonuç hassasiyeti iki işlenenin **büyüğüdür**, karşılaştırma −1/0/1 üçlüsü döndürür. Tip yükseltme sıralaması sabittir: BALL > BIGD > BIGF > F128 > F80 > F64 > F32 > U64/I64 > U32/I32. Tekil yasak: **BIGD ile ikili kayan sayı karıştırılamaz** — açık cast zorunludur.

Örnek:

```basic
DIM a AS BIGF(256)
DIM b AS BIGF(256)
a = BIGF("123456789012345678901234567890")
b = BIGF(2)
PRINT a * b
PRINT a / b
```

## D.8.8 FFI: CALL, DLL, API

Şablon: `CALL(DLL "lib", "sembol", SIG "imza" [, CONV] bağımsız...)`. İmza kelime kümesi: VOID, I32, U32, I64, U64, F64, PTR, STRPTR, BYREF, BYVAL, CDECL, STDCALL — **F32 imza kelimesi yoktur**; tek duyarlık FFI yüzeyinden geçmez. Konvansiyon CDECL|STDCALL'dir, varsayılan CDECL. `API` noktasız ad alır ve otomatik `.dll` eki yazar; `BYREF` adreslenebilir hedef ister. İmza dışı bağımsız değişkenler kalıt tamsayı çağrı yoluna düşer.
# D.9 Operatörler — Tam Envanter ve Öncelik

Operatör tablosu dilin hukuk sistemidir: hangi işlem önce bağlanır, hangisi sağdan sola okunur, hangisi kısa devre yapar — tümü tek bir sözleşmede yazılıdır. Bu bölüm o sözleşmenin tam dökümüdür.

## D.9.1 Öncelik Tablosu

Öncelik sayısı büyüdükçe bağ kuvveti artar. Bağlam kuralı tablonun kalbindedir: `=` deyim bağlamında atama, ifade bağlamında eşitlik testidir; tek token, iki anlam.

| Öncelik | Operatörler | İlişkisellik |
|---|---|---|
| 150 | `.` üye erişimi, CALL, INDEX, POST++/-- | — |
| 145 | Tekil: `+`, `-`, `@`, `!`, `~`, `NOT`, ön ++/-- | — |
| 140 | `**` kuvvet | Sağdan |
| 120 | `*`, `/`, `\` tamsayı bölme, `%`, MOD | Soldan |
| 110 | `+`, `-` | Soldan |
| 100 | `<<`, `>>`, SHL, SHR, ROL, ROR | Soldan |
| 90 | `=`, `<>`, `<`, `<=`, `>`, `>=` | Soldan |
| 80 | `&` bit AND | Soldan |
| 60 | `|` bit OR | Soldan |
| 50 | AND, ANDALSO, NAND, NIMP, NCIMP | Soldan |
| 45 | XOR, XNOR | Soldan |
| 40 | OR, ORELSE, NOR, IMP, CIMP, IDA, IDB, NOTA, NOTB | Soldan |
| 30 | `\|>` boru | Soldan |
| 20 | `?:` üçlü koşul | Sağdan |
| 10 | Atamalar: `= += -= *= /= \= %= &= |= ^= <<= >>= **= ROL= ROR= =+ =-` | Sağdan |

Tablonun iki imza kuralı: **`^` XOR operatörüdür** (kuvvet değildir; kuvvet `**`'dir) ve `**` sağ ilişkili olduğundan `2 ** 3 ** 2` = 2 ** 9'dur. Tekil operatörün önceliği `**`'den yüksektir; bu yüzden `-2 ** 2` = `(-2) ** 2` = 4'tür — bu kural dilin belgelenmiş davranışıdır ve imza üslubuna girer.

## D.9.2 Kanonikleşen Yazımlar

Bazı tokenler ayrıştırıcıya girmeden kanonik adlarına düşer:

| Yazım | Kanonik anlam |
|---|---|
| `==` | `=` eşitlik |
| `!=` | `<>` eşitsizlik |
| `&&` | ANDALSO |
| `\|\|` | ORELSE |
| NXOR, EQA, EQV, IFF | XNOR |
| ZERO / ONE | FALSE / TRUE |

## D.9.3 Sözcük-Operatörler ve Logic16 Formülleri

Bit düzeyi ve mantıksal sözcük-operatörlerin tam formül tablosu şöyledir. Tümü **tam genişlikte** çalışır: Boole değerleri −1 (tümüyle dolu bit) taşır, dolayısıyla `NOT 0 = −1` ve formüller aynı kararın altında birleşir.

| Operatör | Formül | Tekil davranış |
|---|---|---|
| AND | `A And B` | Bit düzeyi; sınıf tipiyle karşılaşınca MAGIC rotası |
| OR | `A Or B` | Bit düzeyi |
| XOR, `^` | `A Xor B` | Bit düzeyi; `^` aynı operasyondur |
| NAND | `Not(A And B)` | Ve-Değil |
| NOR | `Not(A Or B)` | Veya-Değil |
| XNOR | `Not(A Xor B)` | Aynı-XNOR; EQV/EQA/IFF/NXOR yazımları buraya düşer |
| IMP | `(Not A) Or B` | Kapsama: A ise B |
| CIMP | `A Or (Not B)` | Ters kapsama: B ise A |
| NIMP | `A And (Not B)` | Kapsama değil |
| NCIMP | `(Not A) And B` | Ters kapsama değil |
| IDA | `A` | Sol işleneni bırakır |
| IDB | `B` | Sağ işleneni bırakır |
| NOTA | `Not A` | Sadece solun değilini alır |
| NOTB | `Not B` | Sadece sağın değilini alır |
| NOT, ~, BNOT | `Not A` | Tekil bit değil |
| ANDALSO, `&&` | kısa devre ve | Sol 0 ise sağ **değerlendirilmez**, 0 döner; iki taraf da sıfırdan farklıysa −1 |
| ORELSE, `\|\|` | kısa devre veya | Sol sıfırdan farklıysa sağ **değerlendirilmez**, −1 döner; değilse sağın doğruluğu |

AND ile ANDALSO arasındaki fark, dilin en çok sınanan ayrımıdır: AND her zaman iki tarafı hesaplar ve bit düzeyi formül verir; ANDALSO kısa devre yapar ve yalnız doğruluk üretir. Yan etkili çağrılar içeren koşullarda fark görünür olur: `IF x <> 0 ANDALSO 10 / x > 1 THEN` sıfıra bölmeyi asla çalıştırmaz.

## D.9.4 Kaydırma ve Döndürme

| Operatör | Formül | Tekil davranış |
|---|---|---|
| `<<`, SHL | `A Shl (B And 31)` | Soldan sıfır doldurma; miktar 31'e maskelenir |
| `>>`, SHR | `A Shr (B And 31)` | U tiplerinde mantıksal, işaretlilerde aritmetik |
| ROL, ROR | bit döndürme | Baytların ucu dolaşır; atama biçimleri `ROL=`, `ROR=` |

## D.9.5 Üçlü Koşul: `?:`

Şablon: `koşul ? doğruİfade : yanlışİfade`. Tekil davranış: sağ ilişkilidir; zincirleme kullanım (`a ? x : b ? y : z`) sağdan çözülür. Koşul sıfırdan farklıysa doğru dal seçilir. IF deyiminin ifade dünyasındaki ikizidir ve koşullu başlangıç değerlerinde kullanılır:

```basic
DIM hedef AS I32 = puan >= 50 ? 1 : 0
```

## D.9.6 Boru Operatörü: `|>`

Şablon: `değer |> PIPE-çağrısı`. Tekil davranış: sol değeri sağdaki PIPE çağrısının **girdisi yapar** — boru, üretici çağrısına değer taşımaya yarar. Deyim düzeyinde PIPE üreticisi `OUTPUT = x` ile üretir (D.7.1); `|>` ise değeri hat boyunca ileten oktur.

```basic
x = 5 |> Ciftle()
```

## D.9.7 Diğer Simge Operatörler

| Simge | Rolü |
|---|---|
| `.` | Üye erişimi (önceliğin tepesi) |
| `,` `;` | PRINT alan ayırıcıları ve liste ayracı |
| `:` | Deyim ayracı ve etiket kapanı |
| `(` `)` `[` | Çağrı ve indeks |
| `#` | Dosya kanalı işareti (PRINT #, INPUT #, OPEN ... AS #) |
| `@` | Adres okuması (D.6.6) |
| `!` | Tekil mantıksal değil: 0 → −1, değil 0 |
| `~` | Tekil bit değil |
| `+x` | Değiştirmez (kimlik) |
| `-x` | Tekil eksi; 64-bit tam genişlik negasyondur |

---

# D.10 Veri Tipleri — Tam Tablo

## D.10.1 Tip Türleri ve ABI Tablosu

Dilin tip dünya görüşü tek bir ABI tablosundan geçer: her tipin yük (payload), hizalama (align) ve adım (stride — dizi hücresi) ölçüsü sabittir. Stride kuralı: `stride = hizalanmış(payload, align)`.

| Tip ailesi | Yazımlar | Payload | Align | Stride |
|---|---|---|---|---|
| 1 baytlık | I8, U8, BYTE, SBYTE, BOOLEAN | 1 | 1 | 1 |
| 2 baytlık | I16, U16, SHORT, USHORT | 2 | 2 | 2 |
| 4 baytlık | I32, U32, F32, INTEGER, LONG, UINT, SINGLE | 4 | 4 | 4 |
| 8 baytlık | I64, U64, F64, DOUBLE, LONGINT, ULONGINT | 8 | 8 | 8 |
| Geniş kayan | F80 (EXTENDED/EXT) | **10** | **16** | **16** |
| Dört kat kayan | F128 (FLOAT128/QUAD) | 16 | 16 | 16 |
| Büyük sayı handle'ları | BIGF, BIGD, BALL, BIGI | 8 (tanıtıcı) | 8 | **16** |
| Gösterge ve tutamaçlar | PTR, STRPTR, OBJECT, VARIANT, ANY, TASK, TASKGROUP, MUTEX, FILE_HANDLE, DLL_HANDLE | 8 | 8 | 8 |
| Koleksiyon tipleri | LIST, DICT, SET | 8 | 8 | 8 |
| STRING | STRING | 8 | 8 | 8 |

Tekil satır F80'dir: payload 10 bayt (x87 genişletilmiş kayan) ama hizalama 16'dır; bu yüzden F80 dizisi hücre başına 16 bayt taşır. BIG ailesi handle modeli 8 baytlık tanıtıcı taşır ama 16 baytlık hücreyle diziye girer — tanıtıcı ve değer depolaması ayrıdır.

## D.10.2 Takma Yazımlar (Eş Adlar)

| Yazım | Kanonik tip |
|---|---|
| INTEGER, INT, LONG | I32 |
| SINGLE, SNG, FLOAT | F32 |
| DOUBLE, DBL, DBLE | F64 |
| EXTENDED, EXT | F80 |
| FLOAT128, QUAD | F128 |
| BIGFLOAT | BIGF |
| BIGDECIMAL | BIGD |
| SHORT | I16 |
| USHORT | U16 |
| LONGINT | I64 |
| ULONGINT | U64 |
| UINTEGER, UINT, ULONG | U32 |
| UBYTE | U8 |
| BYTE, SBYTE | I8 |
| ZSTRING | STRING |
| VAR | VARIANT |
| HDLL | DLL_HANDLE |
| HFILE | FILE_HANDLE |

## D.10.3 Yükseltme Sıralaması

Karma ifadelerde tip yükseltmesi tek bir sıra çizgisine bağlıdır:

`I32/U32 (100) < I64/U64 (200) < F32 (300) < F64 (400) < F80 (500) < F128 (600) < BIGF (700) < BIGD (800) < BALL (900)`

Tekil yasak: BIGD ikili kayan ailesiyle (F32/F64) doğrudan karışamaz; açık cast zorunludur. Bu yasak, ondalık aritmetiğin kayan nokta yuvarlamasından sızmasını kapatır.

## D.10.4 Boole'ların Sayısal Yüzü

TRUE = −1 (tümüyle dolu bit), FALSE = 0; ONE ve ZERO kanonik eş adlarıdır. Karşılaştırma operatörleri −1/0 üretir; mantık formülleri D.9.3'te bu genişlik üzerinden tanımlıdır. Sonuç: `NOT 0 = −1`, `x <> 0` ile `x`'in doğruluğu aynı genişlikte taşınır.

## D.10.5 STRING'lerin Davranış Kuralları

| Kural | Değer |
|---|---|
| Ölçü | Varsayılan string ölçüsü 255'tir; SETSTRINGSIZE ile değişir |
| Üretim sınırı | STRING/SPACE üretim sayısı 0..65535 aralığındadır |
| Birleştirme | `+` iki taraf string ise birleştirir |
| Karşılaştırma | `= <>` eşitlik; `< <= > >=` **sözlükbilimsel**dir — bayt sırasına göre |
| Kod gezinimi | FOR EACH string'i UTF-8 kod noktalarında yürür; CPLEN bayt genişliğini verir |
| Kaçış | Yalnız `""` → `"`; C kaçışları yoktur |
| MID ataması | String parçası yerinde yazılır (D.8.2) |

## D.10.6 DEF Harf Tablosu

DEF ailesi harf aralığını tip kayıt katmanına yazar. Yedi komut ve eşlediği tip adları:

| Komut | Harf → tip |
|---|---|
| DEFINT | I → INTEGER (I32) |
| DEFLNG | L → LONG (I32) |
| DEFSNG | S → SINGLE (F32) |
| DEFDBL | D → DOUBLE (F64) |
| DEFEXT | E → EXTENDED (F80) |
| DEFSTR | T → STRING |
| DEFBYT | B → I8 |

Arka plan kuralı: aralıklar derleyicinin tip kayıtlarına yazılır ve açık DIM her zaman önceliklidir. Tipi örtük kalan değişken yoktur — dil DEF'i tip sözleşmesi belgesi olarak tutar, tespit aracı olarak değil.

## D.10.7 LIBTYPE ile Gelen Tipler

LIBTYPE manifest'i yüklendiğinde tip adı derleyicinin ad kaydına düşer. Kural: **yerleşik tip gölgelenemez** — manifest'teki tip adı I8..F128, BIGF/BIGD/BALL, EXTENDED, BOOLEAN, STRING, OBJECT, ARRAY, LIST, DICT, SET, PTR, TASK, TASKGROUP, MUTEX kümesiyle çakışırsa derleme reddedilir. Manifest şeması tipin paketini, sürümünü, düzen ölçülerini (size_bytes, align_bytes, fields), operatör ve yaşam döngüsü sözleşmesini, motor politikalarını (native/mir/js/wasm provider) taşır. Böylece kütüphane tipi dilin kendi tipi gibi tip çıkarımına girer.
# D.11 Veri Yapıları — Derin Başvuru

## D.11.1 Diziler

| Kural | Değer | Not |
|---|---|---|
| Boyut üst sınırı | 255 boyut | Dilin adım hesabı yığın tamponuyla sınırlıdır; gerçek sınır bellektir |
| Tek sınır | `DIM a(5)` → alt 0, üst 5 | 0 tabanlıdır; `a TO b` iki sayı sabiti ister |
| Sınır sabitliği | Çok boyutlu sınırlar derleme zamanı tamsayı sabiti | REDIM tek boyutta sınırları değiştirir |
| Yerleşim | Tek düz dizi; **satır-major** | Son boyutun adımı 1'dir; toplam boyut boyut uzantılarının çarpımıdır |
| LBOUND/UBOUND | `LBOUND(d[, dim])` / `UBOUND(d[, dim])` | dim **sayısal literal** olmak zorundadır (değişken kabul edilmez), 1 tabanlı, varsayılan 1; tek boyutlu dizide **güncel** sınırlar (REDIM sonrası ve dizi parametresinde), çok boyutluda beyan sınırları |
| REDIM | `REDIM [PRESERVE] a(sınırlar) AS tip` | PRESERVE içerik korur; başlatıcı yoktur |
| Koleksiyon tipleri | `DIM x AS LIST|DICT|SET` | Koleksiyon tip adları DIM'e doğrudan geçer |

## D.11.2 TYPE/STRUCT/UNION Düzen Hesabı

Düzen tablosunun kararları şöyledir; her satır tek bir hukuk maddesidir:

| Kural | Davranış |
|---|---|
| Alan yerleşimi | STRUCT: alan sırayla ve `hizala(ofset, etkinHiza)` ile yerleşir |
| UNION ofseti | **Tüm alanlar ofset 0**'da; kaydın boyutu en geniş alan |
| Etkin hizalama | `etkinHiza = min(alanHizası, PACK)`; PACK verilmezse alan hizası |
| Hiza üst sınırı | İlk aşamada maxAlign **8'e kırpılır**, açık ALIGN ile yükseltilebilir; en az 1 |
| Toplam boyut | `hizala(curOffset, maxAlign)` |
| CLASS alanı | 8/8 referans taşır — nesne alanı gövdeyi değil tutamacı taşır |
| C ABI kayıtları | İç içe C ABI kayıt alanı değere göre düşer (FFI); **boş C ABI kaydı hatadır** |
| UNION erişimi | Alan okuma/yazma ayrı UNION düğümleriyle taşınır — aynı belleğin farklı gözleri |

## D.11.3 Koleksiyonlar: LIST, DICT, SET — Tam Üye Envanteri

Koleksiyon üç tip ve 18 fonksiyondan oluşur. Ortak sözleşme: handle `+1`'li dizi dizinidir; sıfır handle geçersizdir; tip eşleşmesi zorunludur (LIST handle'ına DICTGET yazılmaz); indeksler **0 tabanlıdır**; üye erişimi serbest çağrı biçimindedir.

### LIST

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| LIST_NEW | `LIST_NEW()` → LIST | Yeni liste handle'ı |
| LISTLEN | `LISTLEN(h)` → I32 | Eleman sayısı |
| LISTGET | `LISTGET(h, i)` | i. eleman; dışı "LIST index out of range" hatası |
| LISTSET | `LISTSET(h, i, v)` → BOOL | i. elemanı üzerine yazar; başarısızlıkta −1 |
| LISTADD | `LISTADD(h, v)` → BOOL | Sona ekler |
| LISTREMOVE | `LISTREMOVE(h, i)` → BOOL | i'den itibaren kaydırarak siler; liste boşalınca taşınan dizi silinir |
| LISTCLEAR | `LISTCLEAR(h)` → BOOL | İçini boşaltır; handle kalır |

### DICT

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| DICT_NEW | `DICT_NEW()` → DICT | Yeni sözlük handle'ı |
| DICTLEN | `DICTLEN(h)` → I32 | Girdi sayısı |
| DICTHAS | `DICTHAS(h, k)` → BOOL | Anahtar varlığı; varlık araması doğrusaldır |
| DICTGET | `DICTGET(h, k)` | Anahtarın değeri; yoksa "DICT key not found" hatası |
| DICTSET | `DICTSET(h, k, v)` → BOOL | Var olanı üzerine yazar; **yoksa ekleme sırasına ekler** — sözlük, eklenme sırasını asla kaybetmez |
| DICTCLEAR | `DICTCLEAR(h)` → BOOL | İçini boşaltır |

### SET

| Fonksiyon | İmza | Tekil davranış |
|---|---|---|
| SET_NEW | `SET_NEW()` → SET | Yeni küme handle'ı |
| SETLEN | `SETLEN(h)` → I32 | Üye sayısı |
| SETHAS | `SETHAS(h, k)` → BOOL | Üye varlığı |
| SETADD | `SETADD(h, k)` → BOOL | **Etkisizdir (idempotent)**: üye zaten varsa hiçbir şey yapmaz ve başarı döner |
| SETREMOVE | `SETREMOVE(h, k)` → BOOL | Üye yoksa sessizce başarı döner — küme, olmayanı silmenin hatası değildir |
| SETCLEAR | `SETCLEAR(h)` → BOOL | İçini boşaltır |

Koleksiyonların gezinme sözleşmesi D.4.3'teki tabloya bağlıdır: DICT anahtar/değer **paralel dizileriyle** eklenme sırasını korur ve FOR EACH bu sırayla yürür; LIST ve SET anlık görüntü (snapshot) verir — gezinirken yapılan eklemeler gezinmeyi etkilemez.

```basic
DIM l AS LIST
l = LIST_NEW()
LISTADD(l, 10)
LISTADD(l, 20)
PRINT LISTLEN(l)
PRINT LISTGET(l, 1)
DIM d AS DICT
d = DICT_NEW()
DICTSET(d, "ad", "Metin")
DICTSET(d, "surum", 2026)
FOR EACH k, v IN d
    PRINT k; ": "; v
NEXT
DIM s AS SET
s = SET_NEW()
SETADD(s, "kirmizi")
SETADD(s, "kirmizi")
PRINT SETLEN(s)
```

---

# D.12 Kütüphane Handle Modeli: Örneklerle

Kısım 3'ün 14. bölümü handle modelini sözleşme olarak vermişti: handle U64 (ya da kütüphane bazında I64/I32) tipinde sıfırdan farklı bir kimliktir; her açan fonksiyonun bir kapatıcısı vardır; geçersiz handle güvenli nötr değerle döner. Bu bölüm, o sözleşmenin **çalışan örneklerini** verir: tüm kodlar deponun test ağacındaki gerçek programlardan alınmış ve kütüphane yüzey dosyalarındaki imzalarla birebir eşleştirilmiştir. Her örnek başlığında üç bilgi vardır: hangi kütüphane, hangi sahiplik deseni, yaşam döngüsünün omurgası.

## D.12.1 Desen A: "Çıktıyı Sen Aç"

Desen A'da sonuç, **sizin önceden açtığınız** hedefe yazılır. Kütüphane bellek ayırmaz; sizin hazneni doldurur.

Örnek 1 — uxgsl: Matris çarpımını önceden açılmış hedefe yazmak. Kendini hedefleyen çarpım (`leftMatrix → leftMatrix`) reddedilir ve `LastStatus` 8 (boyut uyumsuz) üretir:

```basic
INCLUDE "include/modules/uxgsl.uxmh"
MAIN
    DIM leftMatrix AS U64
    DIM rightMatrix AS U64
    DIM productMatrix AS U64
    leftMatrix = uxgsl.MatrixCreate(2, 2)
    rightMatrix = uxgsl.MatrixCreate(2, 2)
    productMatrix = uxgsl.MatrixCreate(2, 2)
    ASSERT uxgsl.MatrixSet(leftMatrix, 0, 0, 1.0) = 1
    ASSERT uxgsl.MatrixSet(rightMatrix, 0, 0, 5.0) = 1
    ASSERT uxgsl.MatrixMultiply(leftMatrix, rightMatrix, productMatrix) = 1
    ASSERT uxgsl.MatrixGet(productMatrix, 0, 0) = 19.0
    ASSERT uxgsl.MatrixMultiply(leftMatrix, rightMatrix, leftMatrix) = 0
    ASSERT uxgsl.LastStatus() = 8
    uxgsl.MatrixFree(productMatrix)
    uxgsl.MatrixFree(rightMatrix)
    uxgsl.MatrixFree(leftMatrix)
END MAIN
```

Yaşam döngüsü: üç matris, üç sahiplik, üç MatrixFree. Desen A'nın disiplini şudur: hedefi açmayı unutmak çağrıyı geçersiz kılar; kütüphane sizin adınıza açmaz.

## D.12.2 Desen B: "Sonuç Yeni Handle"

Desen B'de fonksiyon sonucu **yeni handle** olarak döndürür ve sahipliği size devreder. Her yeni handle tam olarak bir kapatıcıyla yok edilir.

Örnek 2 — uxmatrix: `Mul(a, b)` yeni matris üretir; kapatıcı adı `Free`'dir:

```basic
INCLUDE "include/modules/uxmatrix.uxmh"
DIM A AS U64
DIM B AS U64
DIM C AS U64
A = uxmatrix.Create(2, 2)
B = uxmatrix.Create(2, 2)
uxmatrix.Set(A, 0, 0, 1.0)
uxmatrix.Set(A, 1, 1, 4.0)
uxmatrix.Set(B, 0, 0, 5.0)
uxmatrix.Set(B, 1, 1, 8.0)
C = uxmatrix.Mul(A, B)
PRINT uxmatrix.Get(C, 0, 0)
PRINT uxmatrix.Trace(A)
uxmatrix.Free(A)
uxmatrix.Free(B)
uxmatrix.Free(C)
```

Örnek 3 — uxcompress: Blob ailesi; her blob için bir `BlobFree`. `CompressText` ilk blob'u, `Decompress` ikinci blob'u açar:

```basic
INCLUDE "include/modules/uxcompress.uxmh"
MAIN
    DIM packed AS U64
    DIM unpacked AS U64
    DIM text AS STRING
    text = "uXBasic cbase smoke"
    packed = uxcompress.CompressText(text, 3)
    ASSERT packed <> 0
    unpacked = uxcompress.Decompress(uxcompress.BlobData(packed), uxcompress.BlobSize(packed), LEN(text))
    ASSERT unpacked <> 0
    ASSERT uxcompress.BlobSize(unpacked) = LEN(text)
    uxcompress.BlobFree(unpacked)
    uxcompress.BlobFree(packed)
END MAIN
```

Örnek 4 — uxdataframe: Desen B **zinciri**. Her dönüşüm yeni handle üretir; kapanış doğuşun tersi sıradadır:

```basic
INCLUDE "include/modules/uxdataframe.uxmh"
MAIN
    DIM frame AS U64
    DIM selected AS U64
    DIM matrix AS U64
    frame = uxdataframe.LoadCSV("dist/runtime_ext/uxdf_probe.csv", 1)
    ASSERT frame <> 0
    selected = uxdataframe.SelectCols(frame, "x,y")
    ASSERT selected <> 0
    matrix = uxdataframe.ToF64Matrix(selected)
    ASSERT matrix <> 0
    ASSERT ABS(uxdataframe.MatrixGet(matrix, 0, 0) - 1.0) < 0.000001
    uxdataframe.MatrixFree(matrix)
    uxdataframe.Free(selected)
    uxdataframe.Free(frame)
END MAIN
```

Örnek 5 — uxregex: Derle, kullan, serbest bırak. Eşleşme 1/0 döner; hata metni ayrı kapıdadır:

```basic
INCLUDE "include/modules/uxregex.uxmh"
MAIN
    DIM rx AS U64
    rx = uxregex.Compile("^[A-Z]+[0-9]+$", 0)
    ASSERT rx <> 0
    ASSERT uxregex.IsMatch(rx, "ABC123") = 1
    ASSERT uxregex.IsMatch(rx, "abc123") = 0
    uxregex.Free(rx)
END MAIN
```

## D.12.3 Katmanlı Handle'lar: Kapanış Sırası Tersine

Handle'lar üst üste binerse — bağlantı içinde deyim, pencere içinde çizici — kapanış **doğuşun tersi** sıradadır.

Örnek 6 — uxsqlite: db + stmt iki katmanı. `Finalize` (iç) önce, `Close` (dış) sonra:

```basic
INCLUDE "include/modules/uxsqlite.uxmh"
MAIN
    DIM db AS U64
    DIM stmt AS U64
    db = uxsqlite.OpenMemory()
    ASSERT db <> 0
    ASSERT uxsqlite.Exec(db, "CREATE TABLE t(x INTEGER)") = uxsqlite.SQLITE_OK
    ASSERT uxsqlite.Exec(db, "INSERT INTO t VALUES(1),(2),(3)") = uxsqlite.SQLITE_OK
    stmt = uxsqlite.Prepare(db, "SELECT SUM(x) FROM t")
    ASSERT stmt <> 0
    ASSERT uxsqlite.Step(stmt) = uxsqlite.SQLITE_ROW
    ASSERT uxsqlite.ColumnI64(stmt, 0) = 6
    uxsqlite.Finalize(stmt)
    uxsqlite.Close(db)
END MAIN
```

Örnek 7 — uxsdl3: pencere → çizici → doku zinciri; handle tipi burada I64'tür ve kapanış DestroyTexture → DestroyRenderer → DestroyWindow → Quit sırasıyla tersine sarılır:

```basic
INCLUDE "include/modules/uxsdl3.uxmh"
MAIN
    DIM win AS I64
    DIM r AS I64
    DIM tex AS I64
    uxsdl3.SetHint("SDL_VIDEO_DRIVER", "dummy")
    ASSERT uxsdl3.Init(uxsdl3.INIT_VIDEO) = 1
    win = uxsdl3.CreateWindow("cizim sinavi", 64, 48, uxsdl3.WINDOW_HIDDEN)
    ASSERT win <> 0
    r = uxsdl3.CreateRenderer(win, "software")
    ASSERT r <> 0
    tex = uxsdl3.CreateTexture(r, 8, 8, uxsdl3.TEXTUREACCESS_STATIC)
    ASSERT tex <> 0
    ASSERT uxsdl3.TextureFill(tex, uxsdl3.PackRGBA(0, 255, 0, 255)) = 1
    ASSERT uxsdl3.RenderTexture(r, tex, 20, 20, 8, 8) = 1
    uxsdl3.DestroyTexture(tex)
    uxsdl3.DestroyRenderer(r)
    uxsdl3.DestroyWindow(win)
    uxsdl3.Quit()
END MAIN
```

Örnek 8 — uxcapi: üç handle, üç kapatıcı (Call, Callback, Event). Olay, geri çağrı tetiklendiğinde **yeni handle** olarak çıkar ve kendi kapatıcısı EventFree ile yok edilir:

```basic
INCLUDE "include/modules/uxcapi.uxmh"
MAIN
    DIM cb AS U64
    DIM c AS U64
    DIM eventValue AS U64
    cb = uxcapi.CallbackNew(uxcapi.KIND_I32, 7, 0.0)
    ASSERT cb <> 0
    ASSERT uxcapi.CallbackAddArg(cb, uxcapi.KIND_I32) = 1
    ASSERT uxcapi.CallbackAddArg(cb, uxcapi.KIND_STRPTR) = 1
    ASSERT uxcapi.CallbackBuild(cb) = 1
    c = uxcapi.CallNew("uxcapi_test.dll", "uxc_test_call_callback", uxcapi.KIND_I32, 0, 3)
    ASSERT uxcapi.ArgPtr(c, uxcapi.CallbackPointer(cb)) = 1
    ASSERT uxcapi.ArgI32(c, 42) = 1
    ASSERT uxcapi.Invoke(c) = 1
    ASSERT uxcapi.ResultI32(c) = 7
    uxcapi.CallFree(c)
    eventValue = uxcapi.CallbackNext(cb)
    uxcapi.EventFree(eventValue)
    uxcapi.CallbackFree(cb)
END MAIN
```

## D.12.4 Sahiplik Devri ve Ödünç Referans

İki özel kural, handle modelinin ince hattıdır:

**Devir** — Nesne bir sahibine geçtiğinde kapatma yükümlülüğü de geçer. uxnn'de `DenseLayerCreate` ile açtığınız katman `NetworkAddLayer` ile **ağın malı olur**; sonra `LayerFree` çağrısı aynı handle'ı ikinci kez kapatmak olur:

```basic
INCLUDE "include/modules/uxnn.uxmh"
DIM net AS U64
DIM l1 AS U64
DIM l2 AS U64
uxnn.Seed(1234)
net = uxnn.NetworkCreate()
l1 = uxnn.DenseLayerCreate(2, 4, uxnn.ACT_RELU)
l2 = uxnn.DenseLayerCreate(4, 1, uxnn.ACT_SIGMOID)
uxnn.LayerInit(l1, uxnn.INIT_XAVIER, 0.0)
uxnn.LayerInit(l2, uxnn.INIT_XAVIER, 0.0)
uxnn.NetworkAddLayer(net, l1)
uxnn.NetworkAddLayer(net, l2)
PRINT uxnn.NetworkLayerCount(net)
uxnn.NetworkFree(net)
```

Bu örnekte tek kapanış NetworkFree'dir: test bilinçli olarak LayerFree çağırmaz — devir sözleşmesinin kanıtıdır.

**Ödünç** — Bazı handle'lar sahiplik taşımaz; kapatıcı yoktur, kütüphane ömrü sahibinden alır. uxjson'da `Root/ObjectGet/PointerGet` döndürdüğü değer handle'ları **dokümana ödüncüktür**; yalnız doküman kapatılır:

```basic
INCLUDE "include/modules/uxjson.uxmh"
MAIN
    DIM doc AS U64
    DIM jsonRoot AS U64
    DIM value AS U64
    doc = uxjson.Parse("{""name"":""uXBasic"",""n"":3}")
    ASSERT doc <> 0
    jsonRoot = uxjson.Root(doc)
    value = uxjson.ObjectGet(jsonRoot, "name")
    ASSERT uxjson.GetString(value) = "uXBasic"
    value = uxjson.PointerGet(doc, "/n")
    ASSERT uxjson.GetI64(value) = 3
    uxjson.Free(doc)
END MAIN
```

Ödünç handle'a Free uygulanmamalıdır; kapatıcı yalnız sahibi olan handle içindir.

## D.12.5 En Yalın Çift: uxconfig

Modelin en temiz örneği tek açma-tek kapatmadır. `GetString`'in son parametresi varsayılan değerdir; böylece eksik anahtar ayrı bir hata kapısı gerektirmez:

```basic
INCLUDE "include/modules/uxconfig.uxmh"
MAIN
    DIM cfg AS U64
    DIM value AS STRING
    cfg = uxconfig.Open("build\ffi_final_roundtrip.ini")
    ASSERT cfg <> 0
    ASSERT uxconfig.SetString(cfg, "main", "name", "uXBasic") = 1
    value = uxconfig.GetString(cfg, "main", "name", "missing")
    ASSERT value = "uXBasic"
    uxconfig.Close(cfg)
    PRINT "UXB_FFI_FREEBASIC_ROUNDTRIP_PASS"
END MAIN
```

## D.12.6 Oyun Tarafı: I32 Handle ve Sıfır Koruma

uxraylib dokuları I32 taşır ve yüklenemeyen varlık 0 döndürür; çizim öncesi sıfır koruması desendir:

```basic
INCLUDE "include/modules/uxraylib.uxmh"
MAIN
    DIM playerTexture AS I32
    DIM enemyTexture AS I32
    DIM gameFont AS I32
    uxraylib.InitWindow(960, 540, "uXBasic Sprite Collision Game")
    uxraylib.SetTargetFPS(60)
    playerTexture = uxraylib.LoadTexture("assets/player.png")
    enemyTexture = uxraylib.LoadTexture("assets/enemy.png")
    gameFont = uxraylib.LoadFont("assets/game.ttf")
    WHILE uxraylib.WindowShouldClose() == 0
        uxraylib.BeginDrawing()
        uxraylib.ClearBackground(20, 30, 48, 255)
        uxraylib.EndDrawing()
    WEND
    IF gameFont <> 0 THEN uxraylib.UnloadFont(gameFont)
    IF enemyTexture <> 0 THEN uxraylib.UnloadTexture(enemyTexture)
    IF playerTexture <> 0 THEN uxraylib.UnloadTexture(playerTexture)
    uxraylib.CloseWindow()
END MAIN
```

## D.12.7 Hata Bildirim Desenleri

Kütüphaneler hata bildirimini beş desende taşır; hangi kütüphanenin hangi desende olduğu yüzey dosyalarından birebir doğrulanmıştır:

| Desen | Kütüphaneler | Kapı fonksiyonları |
|---|---|---|
| Kütüphane-başı hata metni | uxconfig, uxjson, uxsqlite, uxregex, uxhttp, uxcrypto | `ErrorText()` / `ErrorText(h)` / `ErrorText(db)` / `ErrorText(rx)` |
| `LastError()` yazımı | uxgsl, uxsdl3, uxcapi | `LastError()`, uxsdl3'te `ClearError()` |
| Çağrı-başı hata | uxcapi | `CallError(callHandle)` — hatanın tekil nesneye bağlanması |
| Nötr dönüş (sessiz) | uxsdl3, uxnn, uxmatrix, uxtensor, uxgraph, uxdataframe, uxdataset, uxllama, uxcompress | Geçersiz handle: 0 / "" / −1 / NAN döner; program çökmez |
| NAN + durum kodu | uxgsl | `LastStatus()` 0..9 ölçeği (1 argüman, 3 yabancı handle, 4 aralık, 8 boyut), `StatusText(s)`, NAN sınaması `failedValue <> failedValue` |

uxgsl'in NAN disiplini tekil bir özellik taşıdır: sayısal fonksiyonlar hata da NAN döndürür; NAN'ın kendisiyle eşitsizlik sınaması (NAN ≠ NAN) hatayı yakalamanın dil düzeyi yoludur ve durum kodu nedeni söyler.

---

# D.13 Dilin Bilinçli Yoklukları

uXBasic'in kelime dağarcığı, eski BASIC geleneğinin her aracını devralmaz. Aşağıdaki adlar lexer'ın sözlüğünde **bulunmaz**; bu bir eksiklik değil, dilin açık yazım kararına bağlı bir tercihtir. Her yokluğun yerine dilin eşdeğer aracı verilmiştir:

| Klasik araç | uXBasic'te durumu | Yerine geçen araç |
|---|---|---|
| Satır numaraları | Yok | Etiketler (`tekrar:`) yalnız GOTO/GOSUB için; yapısal akış blokları |
| Değişken sonekleri ($ % ! &) | Yok | `AS` ile açık tip; `LEFT$` yazımı LEFT ile aynı anlama gelir ve `$`'siz biçim önerilir |
| DEF FN | Yok | FUNCTION/SUB blokları |
| DATA/READ/RESTORE | Yok | CONST sabitleri ve koleksiyon başlangıç desenleri |
| PRINT USING | Yok | PRINT `;`/`,` ayraçları + STR/FORMAT dizgi araçları |
| LINE INPUT, WRITE | Yok | INPUT ve INPUT # |
| ON ERROR | Yok | TRY/CATCH/FINALLY/THROW ailesi |
| WHILE...DO biçimi | Yok | DO ... LOOP WHILE (arka koşullu mod) |
| ON ERROR RESUME NEXT | Yok | TRY blokları + ASSERT tanıları |

Bir de ters yönlü yokluk vardır: dilin **yasakladığı kelimeler**. `threat`, `parallel`, `sihirlimetot` dizgileri kelime olarak kaynakta geçemez; lexer bilinçli olarak reddeder. Amaç kaynak kodda gizli dizi aratmaktır: arama araçları bu kelimeleri bulamaz çünkü derleyici daha kapıdayken durur.

Bu bölüm, cildin kapanış sözüdür: uXBasic'in dağarcığı 246 sözcüktür; her sözcüğün bir tablo satırı, her kuralın bir kaynak kaydı vardır. Bundan sonrası Kısım 3'ün kütüphane dünyasıdır: dilin konuştuğu 48 kütüphane, handle'ları, tipleri ve fonksiyonlarıyla.
