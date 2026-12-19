# Full 139 Win64 kurtarma ve yeniden sınama

Kaynak tabanı bdf89c2d, ilk kurtarma kaydı bd0a1a63. Eski buluttaki
full139.exe ve özel kanıt ZIP'leri bu Git dalından alınamıyor.
Kaynak kimliği aynı olsa da yeniden derlenen ikilinin SHA256 değeri
ayrı tutulur. Uzak sunucudaki eksik kanıt yerine yeni ölçüm yazılmaz.

## Bulut komutları

Depo kökünde Bash kullanın. Mevcut bulut kurulumunda çalışma dizini
`/workspace/scratch/uxbasic`, araç tanımları `activate` dosyasındadır.
FreeBASIC 1.10.1, MinGW-w64 POSIX, Clang 19, NASM, Wine64 ve Node
gereklidir. `prepare` WABT 1.0.42 Win64 arşivini doğrular.

```bash
set -e
D=/workspace/scratch/uxbasic
bash tools/cloud_win64.sh prepare
bash tools/cloud_win64.sh numeric
bash tools/cloud_win64.sh build
bash tools/cloud_win64.sh run --version
python3 -B tests/support/test_guard_linux.py
bash tools/cloud_win64.sh test python3 -B tests/support/resume_parity.py \
  --compiler "$D/compiler" --exe "$D/uxb.exe" --suite tests/r2_sqr \
  --out "$D/check-sqr" --exact-lines
```

Derleme kilidi aynı üretim dizinine eşzamanlı yayını önler. Tek
`.uxb-candidate` dizininde derleme, iki yorumlama ve iki PE çalıştırması
yapılır. Ayrıca yerel DECLARE örneği JS ve WASM olarak üretilip Node ile
çalıştırılır. Sürüm tanınmazsa veya deney başarısızsa EXE değiştirilmez.
Başarıda `compiler-history.jsonl` dosyasına UTC, ad, sürüm ve SHA256 eklenir.
Birden çok dosyanın değiştirilmesi dosya sistemi düzeyinde tek işlem
değildir. Bulut betiği tüm alt komutlarda aynı kilidi kullanır. Yayın
sürerken başlatılan test 75 ile durur. Altı motor raporunda Wine
sarmalayıcısının ve gerçek EXE’nin SHA256 özetleri ayrı tutulur.
Devam sırasında saklanan başarı bilgisi altı sonuçtan yeniden hesaplanır.

Gözetici 2.048 görev veya varsa cgroup sınırının %80'i, cgroup belleğinin
%85'i, disk ve tmpfs için en az %15 boş alan eşiğini izler. Süre sınırı
varsayılan 1.800 saniyedir. Kaynak veya süre nedeniyle durdurma kodu 75.
Yalnız kendi çocuklarını toplar. PID 1'e daha önce bağlanan süreçler
bu kapsamın dışındadır. Her Wine çağrısında yeni sunucu açılmaması için
`test` önce aynı Wine ortamında çıktı borularından bağımsız bir komut çalıştırır.

`resume_parity.py` bir programın altı sonucunu birlikte kaydeder.
`--batch N` en çok N yeni program işler. Devam gerekiyorsa 75 döner.
Aynı komut değişmeyen girdilerle kalan programlardan devam eder. Hatalı
test tamamlanmış hata olarak korunur. Süreç kesilmişse yalnız yarım
program dizini yeniden üretilir. Değişen araç, örnek, beklenen çıktı
veya kanıt dosyası eski başarıyla birleştirilmez. Önce arşivi ve
özetlerini doğrulayın. Ardından sabit çıktı alanını yeniden kullanın.
Bu koşucu örneklere ayrılmış dizinler içindir. Tüm R2 testlerinin
üreteç ve negatif kontrollerini tek başına çalıştırmaz.

## Belge ve kapsam

17 Aralık güncellemeli kılavuzun ayrı kopyası ile analiz.zip içindeki
kopyanın SHA256 değeri e20fd9c29c8c4835f46712c2206698203b0e18583abe96be2b02d7f0022cb67b.
Bölüm 11, 490 öğe için R2 hedef matrisini gösteriyor. Satır kimliği,
ad ve tür 490/490 oranında R2_20261217.tsv ile eşleşti. Ek A ve B'deki
SQRT kayıtları Bölüm 3 ve TIP-P6 ile çelişiyor. Geçerli ad SQR.
Kılavuzdaki eski motor dondurma notu bu çalışmadaki altı motor
doğrulamasını daraltmıyor. KAPSAM-174 Windows REF kuşak eşliği
konusudur. R2 tablosundaki 174 numaralı FOR EACH satırı ayrı bir kayıttır.

16 Aralık arşivinin oluşturma ve değişiklik sıraları
`doc/inceleme_20261216` altında. İki ilk 50 listesinin birleşimi 86
yoldur. 68 dosya birebir aynı, 16 dosya satır sonu dönüşümüyle eşleşti.
İki dosyanın arşiv özeti eşleşmedi. Yedi ek yol için Git ilk ve son
kayıt zamanları var. Git zamanı özgün dosya oluşum zamanı sayılmaz.
BİS §16 P0–P3 sırası kaynak kanıtı, sayısal kimlikler, sayı çekirdeği
ve LIBTYPE denetimidir. R2 hedef etiketi test başarısı sayılmaz.
