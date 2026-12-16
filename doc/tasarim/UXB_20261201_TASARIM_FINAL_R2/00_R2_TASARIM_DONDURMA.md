# uXBasic — DESIGN-FROZEN R2

**Tarih:** 01.12.2026 | **Tür:** Sınırlı karar revizyonu, kaynak kod yaması değildir.

R1 dondurulmuş kapsamının tamamı `TEMEL_R1/` altında byte düzeyinde korunur. Bu revizyon yalnız kullanıcının açık uzantı kararları, bunların uygulanabilmesi için gereken uyumluluk yorumları ve kısa karar defterinin kaynak/tarihsel kayıtlarla genişletilmesidir. R1 META 124+37, altı motor, P0–P8, M0–M10 ve diğer bağlayıcı hükümler aynen sürer. D30-30/S-492/R1 içindeki eski uzantı hükümlerinin yalnız çelişen kısımları R2 ile hükümsüzdür. uXm ayrı dildir.

## Okuma ve uygulama sırası

1. `01_R2_DOSYA_TURU_VE_GOC_SOZLESMESI.md`: R2-01–R2-14 hükümleri, yorumlar, kaynak bağlantıları, kabul testleri ve göç planı.
2. `UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md`: 397 kısa kayıt; genel ve bölüm içi sıra.
3. `UXBASIC_KORUNAN_KARARLAR_20261201_R2.md`: 374 aktif K/K-R2/H hedef hükmü; uygulama gözlemleri ve tarihsel kayıtlar dışarıda. H kayıtları doğrudan kullanıcı kararıyla eş tutulmaz.
4. `10_LIMIT_VE_IC_ICE_YAPI_DENETIMI.md`: çalışma limitleri ve gerçek kaynak gözlemleri.
5. `03_CLI_VE_YUZEY_R2_DEGISIKLIKLERI.tsv`, `04_MOTOR_TAM_YUZEY_MATRISI_R2.tsv`: R1 CLI/motor tablolarına bağlayıcı R2 farkı. Eski tablo R1 altında tarihsel; 490 aktif yüzey satırı PASS sayısı değildir.
6. `02_KARAR_KIMLIK_ESLEMESI.tsv`: genel/bölüm kimlikleri, eski ID, durum, dayanak ve cümle.
7. `05_UZANTI_REFERANSLARI.tsv`, `05B_DOSYA_GOC_ADAYLARI.tsv`: geniş tarama ve iki fiziksel göç adayı. İlk dosya toplu değiştirme listesi değildir.
8. `06_KAYNAK_KARAR_ADAYLARI.tsv`, `07_BELGE_TARAMA_ADAYLARI.tsv`, `08_TARAMA_DOSYA_INDEKSI.tsv`, `09_TARAMA_OZETI.json`: yeniden denetlenebilir tarama izi. Regex adayları tek başına kesin karar değildir.

## Kapsam ve kanıt

30 Kasım üç arşivinin birleşiminde 4505 benzersiz dosya yolu var; ortak yolların CRC/boyut çelişkisi yok. Seçilen 3664 metin dosyası tarandı: kaynak/yardımcı grup 1292, doküman/koordinasyon 2372 (doc 208, docs 1959, ai_koordinasyon 205). Bu, her satırın bağımsız semantik veya çalışma testi değildir. Seçili kaynak fonksiyonları ve tarihli kararlar ayrıntılı karşılaştırıldı. Tarama dışında kalan ikili dosyalar, oyun ve diğer seçilmeyen kökler ile yüklenmemiş include/modules, test, toolchain/çıktı dizinleri hakkında tamamlanmışlık iddia edilmez.

397 kayıt = 126 K + 10 K/R2 + 238 H + 21 U + 2 E. Bunlar 397 bağımsız yeni kullanıcı kararı değildir; aynı hükmün ilgili bölümde tekrarı olabilir. Mevcut arşivdeki eski 142 kısa karar kimliği eşleme tablosunda korunur. Yeni sıra numarası geçmiş S/D30/F30/R1 kimliklerini değiştirmez.

**Durum:** DESIGN-FROZEN R2. Yeni genel mimari tasarım döngüsü açılmaz. Uygulama ve test işleri mevcut plana eklenir. Kaynaklar, fiziksel uzantılar ve yerel proje dosyaları bu çalışmada değiştirilmemiştir. Derleme, yürütme veya altı motor parite testleri yapılmamıştır.
