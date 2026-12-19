# R2-144 EFFECTS

D30-26 kapsamında SUB, FUNCTION ve METHOD imzasının sonuna isteğe bağlı bir
etki üst sınırı yazılır. `EFFECTS PURE` tek başına kullanılır. Diğer adlar
virgülle ayrılır. Bir etkiyi bildirmek işletim sistemi izni vermez. Kullanıcı
yordamı olarak tanımlanmış `Effects` çağrısı geçerlidir.

```basic
SUB SayValue(x AS I32)
    PRINT x
END SUB
SUB Relay() EFFECTS IO
    CALL SayValue(42)
END SUB
CALL Relay()
```

`Relay` içinde PRINT bulunmasa da SayValue çağrısı IO gerektirir. IO yerine
PURE yazılırsa derleyici çağrıyı çalıştırmadan UXB_EFFECTS_VIOLATION verir.
Döngüsel çağrılarda her değişiklik çağıranlara yeniden aktarılır. Alt sınıf
üst sınırı daraltabilir. Yeni bildirim yoksa üst sınıfın sınırını devralır.
Sınıf alanı ve BYREF üzerinden yazma WRITE, dış durum okuması READ gerektirir.

AST ve anlamsal MIR çıktılarında `effects` geçerli üst sınırı,
`inferred_effects` görülen etkileri gösterir. Bilinmeyen dış yordamın
etkisi UNKNOWN kalır. UNKNOWN bir bildirim adı değildir. Çözümlenemeyen
dinamik üye çağrıları için kesin bir alıcı kümesi henüz hesaplanmıyor.
Tüm sağlayıcılar, dolaylı bellek erişimleri, geri çağırmalar ve kapanışlar
için tamlık garantisi yoktur. PURE sonlanmayı veya taşma olmayacağını
garanti etmez.

```sh
python tests/r2_numeric_surface/check_effects.py COMPILER RUN/effects
```

Koşucu 12 program ve 22 ret örneğini altı motorla denetler. Başarılı
programların AST kayıtlarını ve MIR üreten beş yolun anlamsal MIR kayıtlarını
ayrı karşılaştırır. `fx_thread` başlatmayı sınar. İşçinin çıktısı ve görev
iptali ayrı iş parçacığı testlerinin konusudur.
