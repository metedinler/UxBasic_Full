# 19 Aralık R2 uyumluluk notu

B-031 uyarınca `-2 ** 2` artık `-4` verir. Tabanın negatif olması
amaçlanıyorsa `(-2) ** 2` yazın. Üs sağdan bağlanır. Düz tamsayı taban
ve sıfırdan küçük ondalık tamsayı sabiti için kesirli sonuç korunur.
Örneğin `2 ** -2` değeri `0.25` olur. Değişken üs bu örneğin dışındadır.

`NOT 12` ve `!12` artık aynı mantıksal sonucu verir. Bir bit maskesini
tersine çevirmek için `~I32(12)` yazın. Kaynağın tamamında otomatik
değiştirme yapılmamalı. AND, OR, XOR, Logic16 adları ve ONE korunmuştur.

`I32 + U32` ve tersi, CHECK içinde ve dışında I64 verir. İşaretli
tamsayı değişkeniyle U64 değişkeninin ortak tamsayı türü yoktur.
`UXB_NO_COMMON_INTEGER` alırsanız aralığı kontrol edip dönüşümü açıkça
yazın. Karşılaştırmalar bu aritmetik kuralın dışındadır.

`python tests/r2_v5/operator_inventory.py` kaynaklardaki aday yazımları
ve dosya sayısını verir. b4e78df0 tabanındaki 4296 dosyada NOT için 56
aday (44 dosya), ** için 32 aday (11 dosya) bulundu. Bu sözcüksel sayım
her kullanımın davranış değiştirdiği anlamına gelmez.

```powershell
python tests/r2_numeric_surface/check_v5.py bin/uxb.exe build/v5
python tests/r2_numeric_surface/check_v5_numeric.py bin/uxb.exe build/v5-numeric
```

Her komut için yeni bir çıktı dizini kullanın. Altı motorun olumlu
sonuçları tam satırlarla karşılaştırılır. Ret kontrollerinde sıfırdan
farklı çıkış, beklenen tanı ve zaman aşımı olmaması birlikte aranır.

KAPSAM-204 ile SHL ve SHR işlemleri 8 ve 16 bitlik tam sayı sonuçlarını
sol terimin genişliğine geri getirir. ISTYPE kaydırma ve döndürmede sağdaki
sayacın türünü kullanmaz. `python tests/r2_numeric_surface/check_v5_width.py bin/uxb.exe build/v5-width`
ayrıca altı canlı tür raporundaki LEN, ROUND ve SQR imzalarını doğrular.

## KAPSAM-208 katman denetimi

Altı motorun aynı çıktıyı vermesi tek başına doğru bağlanma kanıtı
sağlamaz. Aşağıdaki koşu, aynı derleyiciyle oluşturulan AST ve kanonik
MIR dosyalarındaki işlem sırasını ve türleri de sınar. Her dizin yeni
olmalıdır.

```powershell
python tests/r2_numeric_surface/check_v5.py bin/uxb.exe build/audit/v5
python tests/r2_numeric_surface/check_v5_numeric.py bin/uxb.exe build/audit/v5_numeric
python tests/r2_numeric_surface/check_v5_width.py bin/uxb.exe build/audit/v5_width
python tests/r2_numeric_surface/check_v5_layers.py bin/uxb.exe build/audit build/layers.tsv
```

* `flags & bits == 0` önce eşitliği sınar. Maskenin sıfır olup
  olmadığını sınamak için `(flags & bits) == 0` yazın.
* `NOT a = b` önce a değerinin mantıksal tersini alır.
  Karşılaştırmanın tersini almak için `NOT (a = b)` yazın.
* `-bits ** 2` sırasıyla POW ve NEG, `(-bits) ** 2` ise NEG ve POW
  üretir. U8 SHR işlemi MIR_USHR ile işaretsiz kaydırır.
* S-803 uyumluluk yolu AST yorumlayıcısı için MIR hücresi boş kalır.
  Diğer beş yol için aynı derlemenin kanonik MIR raporu okunur.
  Bu rapor tek başına hangi kod üreticisinin çalıştığını göstermez.

KAPSAM-209 ile `check_v5_width.py`, yuvarlamanın hem sonucunu hem de
`ISTYPE` ile ilk argümandan gelen türü sınar. F32, CSNG ve iç içe
ROUND örnekleri ile eski D-035 olumlu ve olumsuz kaynakları da çalışır.
