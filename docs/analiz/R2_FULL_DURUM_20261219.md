# UXBasic Full Windows x64 doğrulama durumu

[490 satırlık matris](R2_FULL_222.tsv) · [71 maddenin takibi](R2_71_TAKIP.tsv) · [Katman denetimi](R2_208_KATMAN.tsv) · [Kapsam dizini](KAPSAM_DIZINI.md) · [Sorun takibi](../../ai_koordinasyon/SORUN_TAKIP.md)

## KAPSAM-222 ölçümü

S-227, DECORATOR ve WHILE LET düzeltmelerini içeren
Win64 derlemesinde altı motorun 1704 yürütme ve 3642 beklenen tanı kontrolü
geçti. Aynı testlerde yazılan 48 dosyanın içeriği de doğrulandı.
Win64 derleyici ve üretilen PE dosyaları Wine, web çıktıları Node,
Canvas testleri Chromium ile çalıştı. AST yorumlayıcısı S-803
uyumluluk sütununda izlenir.

| Sınıf | Satır | Kapsadığı davranış |
| --- | ---: | --- |
| SAMPLE_PASS | 430 | Aynı örnek altı motorda çalıştı |
| REMOVED_PASS | 15 | Kaldırılmış yazım altı motorda reddedildi |
| TOOL_PASS | 3 | Dosya rolü ve yanlış giriş türü |
| DLL_PASS | 15 | Dört Windows yolu çalıştı, iki web yolu sağlayıcı gereksinimini bildirdi |
| x64 | 3 | İki x64 yolu çalıştı, diğer dört yol reddetti |
| BROWSER_PASS | 2 | Aynı örnekte tarayıcı bağlantısı ve piksel ölçümü, dört yerel profilde ret |
| UNMAPPED | 22 | Altı profil için eşleşmiş kanıt yok |

468 satırda sınama kanıtı var. Hedefe bağlı satırlar tüm profillerde
çalışan bir komut gibi sayılamaz. 71 maddelik eski açık listede 49 satır
rapora bağlandı. WEBGPU yalnız kütüphane düzeyinde ölçüldü ve 22 açık
satırdan biri olarak kaldı.

**Ek gruplar** ana koşudan ayrı raporlanır. Aynı kaynak birden fazla
test grubunda kullanılabildiğinden sonuçlar genel toplama eklenmedi.

| Grup | Geçen kontroller |
| --- | --- |
| REF (KAPSAM-209) | 36 yerel kullanım, 72 beklenen ömür hatası, 66 kuşak kontrolü |
| KAPSAM-176–184 | KAPSAM-207 derlemesinde 13 derleyici ve paketleme kontrolü, arşiv, Zstandard, HTTP, QuickJS ve FFI testleri |
| Kütüphaneler | 16 DLL örneği için 64 yürütme ve 128 beklenen tanı |
| Süreçler | EXEC ve RUN için 72 kontrol, 6 PID eşleştirmesi ve 12 sağlayıcısız deneme |
| Bildirimler ve olaylar | DECLARE 48, EVENT ve SLOT 216 |
| Kütüphane ve dil | MIXIN 96, StringX 30, önceki KAPSAM-209 koşusunda Series 24 |
| Canvas | JS ve WASM piksel ölçümü, 6 sağlayıcı reddi, 6 kullanıcı yordamı ve 24 geçersiz çağrı |
| [DERIVE](R2_214_DERIVE.tsv) | TYPE EQ ve CLONE için 42 yürütme, 54 ret, 42 AST ve 35 MIR raporu |
| EFFECTS | 72 yürütme, 132 beklenen ret, 72 AST ve 60 MIR raporu |

Klavye koşusu ayrı çalıştı ve 6/6 temiz kapandı. SWI-Prolog sağlayıcısı için
UXB_SWIPL, kurulu swipl.exe yolunu gösterdi. Sağlayıcı testleri 64/64 geçti.
Win64 derleyici SHA-256 özeti
`5125fe73f3109ed15498f64c15d0192cf3f70109865341be304a0a7e495763d4`.

```bash
python tests/r2_numeric_surface/check_canvas.py COMPILER CANVAS
python tests/r2_numeric_surface/check_canvas_integrity.py CANVAS
python tests/r2_win64_providers/report.py --live --canvas CANVAS RUN PROVIDERS R2_FULL_222.tsv
```

RUN ve PROVIDERS aynı derlemenin [ana koşu](../../tests/r2_numeric_surface/README.md)
ve [DLL](../../tests/r2_win64_providers/README.md) çıktı dizinleridir.

## Açık işler

R2'deki bir satır için tek örneğin çalışması o özelliğin tüm davranışlarını kapsamaz.
Özellikle aşağıdaki maddelere altı motorlu kabul kanıtı bağlanması gerekiyor.

| Alan | R2 satırları | İlk ölçülebilir kontrol |
| --- | --- | --- |
| Sahiplik ve üretim | BORROWED, OWNED | Sahipten kısa ömürlü kullanım, geçersiz aktarım reddi ve üretilen üye çakışması |
| Tür ve çağrı sınırları | VARIANT, FUNCTION_PTR, DLL_HANDLE, JS_OBJECT, WASM_EXTERNREF | Tür doğrulama, uygun sağlayıcıyla gerçek çağrı, yanlış imza ve geçersiz ömür reddi |
| Sınıf ve sözleşmeler | ADAPT, INJECT | Kalıtım yolu, üye seçimi, yordam öncesi ve sonrası durum, eksik veya çelişen tanım |
| İterasyon ve akış | FOR AWAIT, YIELD, STREAM, STREAM OF T, OBSERVABLE, OBSERVABLE OF T, TABLE, TABLE OF T | Bir kez değerlendirme, boş ve hatalı akış, erken çıkış, iptal sonrası sahiplik |
| Eşzamanlılık | ACTOR CLASS, TASKSCOPE, DATA_PARALLEL | Gerçek işçi, iptal, hata yayılımı, kapsamdan çıkışta bekleme ve veri tutarlılığı |
| Sağlayıcılar | SERVER, WEBGPU | Dil üzerinden gerçek sağlayıcıya ulaşma ve sağlayıcı olmadığında açık ret |

## R2 dışındaki ve kısmi işler

* WHILE LET ölçümü OPTION OF I32 ile sınırlı. DECORATOR, CLASS
  üzerindeki sabit değerli etiketleri kapsıyor.

* [EFFECTS](R2_210_EFFECTS.tsv) için dinamik alıcılar, kapanışlar ve tüm sağlayıcı etkileri açık.
* KAPSAM-174 için geçerli ve geçersiz REF örnekleri bulunuyor. Eşzamanlı yeniden
  boyutlandırma, bellek ayırma başarısızlığı ve dış tanımlayıcılar açık.
* MIXIN örnekleri doğrudan üyeler ve çakışmalarla sınırlı. Çoklu kalıtım elmasında
  tek fiziksel ortak taban ve iç çağrıların yeniden adlandırılması ayrıca sınanmalı.
* V5 için `==>` lambda, yakalanan değerlerin ömrü, gerçek tuple türü ve
  seriden ayrımı açık. [Series](../../tests/r2_series/README.md) satır sıralı
  LIST OF I32 kullanır. Genel tensör ve grafemler üzerinde operatör eşliği henüz yok.
* Dinamik anahtar hatasında eski DICT hedefi korunuyor. Geçici sahiplik sayacı
  ve tüm anahtar türleri sınanmalı. Farklı kaydırma miktarları ayrı ölçüm gerektiriyor.
* B-030 ile mevcut `^` ve `XOR` öncelik tablosu ayrışıyor. AND/OR/XOR
  sözcüklerinin maske davranışı, Logic16 adları ve ONE değiştirilmedi.
* WebGPU çalışma zamanı testi tarayıcı modülünü doğrudan çağırıyor.
  Fiziksel GPU, tüm ekran sürücüleri ve BASIC dilinden WebGPU çağrısı açık.
* KAPSAM-176–184 için depo testleri bağımsız Daybreak tekrar taraması yerine geçmez.
  Genel sürüm yayımlanmadı.

## KAPSAM-209 ek ölçümü

KAPSAM-209, ROUND sonucunun ISTYPE ile sorgulanmasını ve F32/CSNG tür
bilgisini düzeltti. Bu derlemede 366 hedefli kontrol, altı canlı CSV
raporu, 204 AST ve 170 MIR karşılaştırması ile iki Chromium çizimi
başarılı oldu. Toplu koşu KAPSAM-209 derlemesinde tekrarlandı.
[Önceki rapor](R2_FULL_207.tsv) ile aynı 490 sınıflandırma elde edildi.
KAPSAM-209 Win64 derleyicisinin SHA-256 özeti
`3a3b91f57a7c51b14e57cc547f08781c4f7686913cf191a1b9284031fd984621`.


## KAPSAM-214 ile yinelenen hedefli ölçümler

[Önceki matristen](R2_FULL_210.tsv) tek fark R2-128 DERIVE örnekleridir.
CLASS, HASH, TOSTRING ve JSON üretimi açık kalıyor.
KAPSAM-213 için NOT kaynak konumları ve sıfırla karşılaştırma işlemi
24 kontrolde doğrulandı.

* [KAPSAM-211](R2_211_US.tsv) kapsamında dinamik işaretli üslerin F64
  dönüşümü sınandı. Sayısal ve koleksiyon testleri 54 ve 90, kaydırmalar
  42, eski yuvarlama 12, v5 işlemleri 78 ve bağlanma 18 kontrol geçti.
  Ayrıca 270 AST ve 225 MIR karşılaştırması başarılı oldu.
* [KAPSAM-212](R2_212_KARSILASTIRMA.tsv) işaretli tamsayı ve U64
  karşılaştırmasını düzeltti. 24 yürütme, 18 ret, 24 AST ve 20 MIR
  imzası geçti. KAPSAM-214 derlemesinde 42 kontrol tekrar geçti.

## KAPSAM-215 ve 216 ek ölçümleri

[CLASS INVARIANT](R2_215_INVARIANT.tsv) için 72, [BASE](R2_216_BASE.tsv)
için 66, önceki sözleşmeler için 102 kontrol geçti. Bu iki satırla
birlikte 71 maddeden 47’sinde en az bir örnek doğrulandı. 24 madde
halen eşleşmedi. İki örnek [214 ölçümüne](R2_FULL_214.tsv) göre yeni eşleşti. Tam dil ve profil kapsamı açık.

### KAPSAM-218

[DERIVE ve tutamaç regresyonları](R2_218_DERIVE.tsv) altı motorda
90 yürütme ve 192 ret ile geçti. Düz TYPE için TOSTRING eklendi.
DERIVE zaten örnekle eşleştiğinden bu ilerleme 490 satırın sayısını
değiştirmedi. Ayrı S-227 koşusunda dizi alanı sorunları görüldü.

### KAPSAM-219

[Dizi alanlı kayıtlar](R2_219_KAYIT.tsv) için 120 kontrol geçti.
KAPSAM-218 sonunda kalan 16 yürütme hatası giderildi.

### KAPSAM-220

[DECORATOR](R2_220_DECORATOR.tsv) için 48/48 kontrol geçti.
Sınıf etiketleriyle birlikte 71 maddenin 48'inde bağımsız örnek var.
23 maddeye henüz örnek bağlanmadı. Bu ölçüm KAPSAM-222 koşusunda tekrarlandı. İlk ölçümde işaretli sayı reddi görüldü.
Düzeltme sonrası örnek ve tanılar aynı derleyici ile yeniden çalıştırıldı.

### KAPSAM-220 yeniden ölçümü

Dizi alanı düzeltmesini içeren, işaretli etiket düzeltmesinden önceki
Win64 derlemesinde ana grup yeniden 5346/5346 geçti. Dosya içerikleri,
DLL ve Canvas sınamaları da geçti. İlk klavye koşusu çıktıları doğru
üretse de alt süreçlerin kapanması zaman aşımına uğradı. Ayrı tekrarda
altı çıktı da doğruydu ve süreçler kapandı. 490 satırın TSV çıktısı
KAPSAM-218 ile bayt düzeyinde aynı kaldı.

### KAPSAM-221

[WHILE LET](R2_221_WHILE_LET.tsv) için 60 yürütme ve 96 ret geçti.
OPTION OF I32 örneğiyle eski 71 maddeden 49'u ayrı ölçümlerde
kanıtlandı. Bu sayıya henüz eşleşmeyen 22 satır dahil değil.

### KAPSAM-222

[Unicode grafemler](R2_222_GRAFEM.tsv) için 54/54 kontrol geçti.
FOR EACH ve DO EACH metin parametrelerinde düzeltildi. StringX
kütüphanesindeki iki işlev altı motorda aynı grafemleri taşıdı.
Sınamalar birleştirici işaret, bayrak, emoji, Hangul, Hint yazısı,
CRLF, geçersiz dolgu ve I64 uzaklık sınırlarını içeriyor.
Kütüphane ölçümü 490 satıra ek bir komut olarak sayılmadı.

### KAPSAM-223

[MATCH ve OPTION](R2_223_MATCH.tsv) için 126 kontrol geçti.
MATCH önceden açık değer aralığıyla eşleştiği için yeni satır
eklenmedi. Ayrı AST komutu için 10 WHILE LET ve OPTION, 9 MATCH
örneği doğrulandı.

### KAPSAM-224

[Sonlu akış ve YIELD](R2_224_STREAM.tsv) için aynı 150 kontrol
STREAM, STREAM OF T ve YIELD satırlarını I32 örneğiyle sınadı.
Ayrı ölçümlerde eski listenin 52/71 maddesine örnek bağlandı.
19 satır eşleşme bekliyor. Üstteki tek derleme tablosu bu üç
satırı henüz içermiyor.

### KAPSAM-225

[Eşzamanlı abonelikler](R2_225_OBSERVABLE.tsv) I32 ve F64 ile
132/132 geçti. OBSERVABLE ve OBSERVABLE OF T aynı örnek grubunu
kullanıyor. Ayrı ölçümlerde eski listenin 54/71 maddesine örnek
bağlandı. 17 satır eşleşme bekliyor.
