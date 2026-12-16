# Kullanıcı ve programcı kılavuzu eki — META/PP ve motor kapsamı

Bu ek 1 Aralık 2026 R1 hedef sözleşmesini anlatır. Bu belgede **HEDEF** etiketi taşıyan örnekler çalışan compiler örnekleri sayılmaz. Sürüm bazında gerçek destek için compiler/build/runtime kimliği ve örneğin test kanıtı gerekir. Önceki kitaplar silinmez; bu ek onaylanan son kapsamı açıklar.

## Kullanıcı için: REM, önişlemci ve META

Normal REM satırı açıklamadır. Ham `%%DEFINE`, `%%IF`, `%%FOREACH` ve diğer 124 yönerge önişlemci kaydındaki işleyicilerle kaynak/çıktı üretir. A/B seçimi kullanılmaz. Bütün komut adları ve amaç grupları [124 PP matrisi](03_PP_124_KOMUT_MATRISI.md) içindedir.

Açık META oturumu aynı PP işleyicilerini kullanır; ayrıca programın AST/tip/MIR bilgilerini sorgulayabilir ve izinli fazda üretim yapabilir. [37 META kataloğu](04_META_37_KOMUT_MATRISI.md) hedef kapsamın tam listesidir. İsim listesi komutların bu sürümde uygulandığının göstergesi değildir.

```basic
REM %%META BEGIN AST_TYPED NAME DokumUret
REM %%LET functions = QUERY FUNCTIONS WHERE ATTR("EXPORT")
REM %%FOREACH function IN functions
REM %%GENERATE WRAPPER FOR function TARGET "JS,WASM"
REM %%ENDFOREACH
REM %%META END
```

**HEDEF örnek.** Ayrıntılı Ekim sözleşmesindeki bu biçim ortak oturum, tipli QUERY, FOREACH ve kayıtlı WRAPPER üreticisi gerektirir. Bu gereksinimler yoksa örnek çalışmış sayılmaz. Dizgenin içinde yazılmış REM/META metni komut değildir. Eski ham komut adlarının blok dışı REM örnekleri ayrıntılı uyumluluk istisnasında yorum kalabilir; ATTR/MIR/META girişlerindeki yanlış ad/argüman sessizce yutulmaz.

## ATTR neden kapanmıyor?

```basic
REM %%ATTR TEST
FUNCTION TestToplama() AS BOOLEAN
    RETURN (2 + 2) == 4
END FUNCTION

FUNCTION Topla(a AS I32, b AS I32) AS I32
    RETURN a + b
END FUNCTION
```

**HEDEF örnek.** ATTR, bir blok açmaz. TEST kaydı sonraki TestToplama fonksiyonuna bağlanıp tüketilir. Fonksiyonun gövdesini END FUNCTION kapatır. Topla'ya TEST geçmez; END ATTR yazılmaz. TestToplama adındaki Test sözü ayrı bir test keşif kuralı değildir: fonksiyonun kimliği ad, test rolü attribute'tur.

TEST yalnız işaret koymakla test çalıştırmış olmaz. Gerçek test runner'ın işareti okuyup fonksiyonu çalıştırması ve sonucu raporlaması gerekir. Uygun olmayan hedef, sahipsiz kayıt ve bilinmeyen öznitelik açık tanı verir. FOREACH ile üretilmiş iki fonksiyon iki ayrı işaret ve origin taşır.

## INLINE neden iki yerde var?

`INLINE ... END INLINE`, mevcut kaynakta x64 makine kodu bloğudur; başlığı mimari/assembler/tür/ABI politikalarını taşır. Platforma özgü assembly'nin bütün hedeflerde çalışması beklenmez.

```basic
REM %%MIR INLINE
FUNCTION Kare(x AS F64) AS F64
    RETURN x * x
END FUNCTION
```

**HEDEF örnek.** MIR INLINE bir derleyici politikasıdır; Kare fonksiyonuna bağlanır. Assembly bloğu açmaz ve END INLINE istemez. Gerçek politika tüketicisi/inliner yoksa compiler tanı vermelidir; yorum olarak görüp başarı yazması veya hiçbir şey yapmadan uygulandı demesi doğru değildir. Fonksiyonun adı bu politikayı kendiliğinden belirlemez.

## Hangi motorda ne beklemeliyim?

Altı motor AST, MIR, AST-x64, MIR-x64, JS ve WASM'dır. WAT, WASM metnidir. Portable çekirdekte aynı program aynı dil anlamını vermelidir. Dosya/OS/FFI/ekran/worker gibi özellikler seçili host ve provider gerektirir. Geniş sayılar yazılım sağlayıcısıyla aynı hassasiyette taşınabilir. Native pointer veya x64 assembly, tarayıcıdaki bir sayı ya da WAT metniyle doğrudan aynı şey değildir.

- [Dil komutları/işleçler/builtin matrisi](06_DIL_YUZEYI_HEDEF_MATRISI.md)
- [Tipler, veri yapıları, gramer ve 88 özellik kartı](06A_TIP_GRAMER_U88_MATRISI.md)
- [46 kütüphanenin gözlenen rutin kayıtları](07_KUTUPHANE_HEDEF_MATRISI.md)
- [Eksik backend işlevini gerçekleştirme yolları](08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md)

Bu matrislerde T/R/H/N/C kodları hedef yolu açıklar; PASS anlamına gelmez. Test U işareti bu oturumda programın çalıştırılmadığını belirtir. Açık unsupported tanısı iyi bir negatif kontrol olabilir; istenen işlevin çalıştığına kanıt değildir.

## Programcı için: faz, üretim ve tipler

PRE metni genişletir. AST programın yapısını, AST_TYPED çözülmüş tip ve sembolleri, MIR işlemleri ve bağlı analizleri verir. CONFIG kayıtları yükler; POST sonuçları raporlar. Çıplak AST'de kesin ABI varmış gibi davranılmaz. QUERY'nin verdiği program referansları snapshot/revizyona bağlıdır; doğrudan değiştirilebilir host pointer'ları değildir.

DEFINE/MACRO metin genişletir; LET tipli değer taşır. Kaynak ALIAS, dil ALIAS, COMMAND_ALIAS ve SHADOW farklı görevlerdir. 129/84'teki tarihsel REM @[...] öğe özniteliği kanalı ayrı kaydedilir; bu ek onun doğrulanmamış gramerini veya otomatik alias'ını öğretmez. 96/64'teki altı sayısal servis biçimi uXm tarihsel kapsamıdır; uXBasic çekirdek komutu olarak kullanılmaz.

Üretilen uXBasic kaynak normal lexer/parser/semantic/type/layout yoluna girer. MIR'de metin üretmek geçmiş parser kararını değiştirmez; programa katmak açık yeniden giriş ve invalidation gerektirir. POST'ta NEXT_BUILD/artifact çıktısı alınır. Öznitelik ile üretilen kodun owner/origin ilişkisi geçişlerde korunur.

## Programcı için: patch ve test

AST/MIR değişikliği stage → check → commit ile yayımlanır. Yanlış tip, owner, CFG, ABI veya eski revizyon işlemi reddeder; eski snapshot korunur. Generator bir çalışma zamanı eksikliğine “supported” işareti ekleyerek onu tamamlayamaz. Karşılaştırma aracı aynı compiler/runtime/source/provider/host kimliğiyle gerçek çıktı ve yan etkiyi bağımsız oracle'a göre ölçmelidir.

Compiler'ı geliştiren META ve RAG eğitim sistemi farklıdır. RAG'e belge/JSONL eklemek model ağırlığını eğitmiş olmak değildir; META'nın AST/MIR sorgulaması da model eğitimi değildir. Bu revizyonda eğitim doğruluk notları güncellenir, bir GPU/model eğitim koşusu yapılmaz.

## Kılavuz tamlık kabulü

Her lexer/parser yüzeyi, komut, fonksiyon, işleç, tip ve veri yapısı için kanonik yazım, bağlam/argüman, tip/dönüşüm, değerlendirme sırası, hata/owner, hedef-host koşulu, olumlu örnek ve ayrı olumsuz örnek belgelenmelidir. Registry kelime tablosu bunun başlangıcıdır; bütün overload ve birleşimlerinin tamamlanmış açıklaması değildir.

Kullanıcı kılavuzu “nasıl kullanılır / bu sürümde hangi hedefte çalışır” bilgisini; programcı kılavuzu ortak semantic/lowering/runtime ve ABI sözleşmesini taşır. Üretilen help/IDE tamamlaması aynı registry sürümüne bağlanır. Kılavuz örneğinin compiler/source/runtime hash'i ve test kaydı olmadan ürünün bütün yüzeyinin tamamlandığı söylenmez. Bu R1 mevcut kitapların tamamının yeniden yazıldığı iddiasını taşımaz; onaylanan kapsamın aktarılacak ekidir.
