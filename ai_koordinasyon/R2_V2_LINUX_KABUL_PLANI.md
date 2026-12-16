# R2/V2 uygulama ve doğrulama sırası

16 Aralık kaynakları için bu sıra [R2/V2](R2_V2_UYGULAMA_YOL_HARITASI_20261210.md), [BIS birleşim kaydı](UXB_BIS_20261216_UYGULAMA_PLANI.md), [sorun takibi](SORUN_TAKIP.md) ve [sayısal IR](../docs/AST_MIR_SAYISAL_GECIS.md) ile birlikte kullanılmalıdır. Aynı sorun numarasının geçmiş ve güncel ölçümleri ayrıdır. Karar bekleyen öneriler dil sözleşmesine eklenmez. Birleşik 16 Aralık BIS tasarımının tam metni bu depoda bulunmadığından P0–P13 eşlemesi birleşim kaydına dayanıyor.

| Sıra | İş | Kabul ölçümü |
|---|---|---|
| 0 | Arşiv, kaynak ve araç hatalarını ayır. S-718 ve C1 için INCLUDE örneklerini düzelt. | 93 paket yeniden koşulur. Dört pozitif örnek AST/MIR ile aynı çıktıyı verir. Eski uzantının reddini sınayan testler korunur. |
| 1 | S-467 ve çıktı yolları. Linux'ta mutlak dizinler, karşılaştırma raporu ve WAT dönüşümü. | CLI paketi, boşluk ve tek tırnak içeren dizinde gerçek JS ve WASM çalıştırması. Windows PE için DLL ve import kitaplığı ayrıca doğrulanır. |
| 2 | AST/MIR kararları ve BIS P0/P1. Dolaylı ad çözümlemelerini veri girişinden ayır. | Sayısal katalog, sıkı tarama ve aynı girdinin AST/MIR çıktıları. Op adı, kaynak etiketi ve rapor alanı karıştırılmaz. |
| 3 | B1, B3, A2, A3 ve A5. MID/ASC, dizi uzunluğu, DATA akışı ve koleksiyon türleri. | Her motor için pozitif çıktı, tip hatası ve sınır aşımı ayrı ölçülür. |
| 4 | P2–P4 ve A1. BIGINIT, BIGI, BIGD, F80, ROUND, RATIONAL ve sağlayıcı yaşam döngüsü. | Gerçek hedefte yuvarlama, sıfır payda, sahiplik ve ABI ölçümleri. Yeni sağlayıcı kayıt defteri oluşturulmaz. |
| 5 | A6 ve görev modeli. OPTION/RESULT alan yerleşimi, variant değerleri, MATCH, hata ve iptal. | Bildirim, değer oluşturma, kopyalama, temizleme ve tüm dalların kapsanması sınanır. |
| 6 | Sınıflar, generic, sözleşmeler, akışlar ve TABLE. | Onaylanmış her dil öğesi için parser, semantik, MIR, yürütme ve olumsuz test kanıtı gerekir. |
| 7 | P11–P13. Linux ELF, paylaşımlı kitaplıklar ve Ranix. | Linux üzerinde geçerli ELF örnekleri Ranix QEMU içinde tekrar çalıştırılır. Yerel Ranix derlemesi ayrı ölçülür. UX-COBOL ayrı ön uçtur. |

## Koşuları tekrarlama

Linux deposu kökünde derleyici üretildikten sonra aşağıdaki komutlar çalıştırılır. Tam PowerShell paketi yüklenen tests arşivindeki koşucuya ihtiyaç duyar. Koşucu içeren paket sayısı kaynak dosyası sayısından farklıdır. Kaynak koşucusu tek bir programın birden çok evresini sayabilir. Beklenen çıktı koşucusu ise her programı seçilen motorda bir kez sayar.

```sh
u="$PWD/linux/run_uxb.sh"
python3 tools/count_test_print.py tests xtestx
python3 tools/audit_numeric_ir.py --strict
python3 xtestx/_runners/run_xtestx_source_tests.py --uxb "$u"
for engine in AST MIR; do
    python3 xtestx/_runners/run_xtestx_expected_tests.py --uxb "$u" --backend "$engine"
    for folder in tests xtestx; do
        python3 xtestx/_runners/run_xtestx_expected_tests.py --uxb "$u" --backend "$engine" --tests "$folder" --manifest "$PWD/xtestx/_meta/include_expected.json"
    done
done
pwsh -NoProfile -File tests/uxb_test.ps1 -Uxb "$u" -Paralel 5 -ZamanSiniri 180 -Zorla
```

PRINT sayımı .bas ve .uxb uzantılı dosyaları kapsar. Metin sabitleri, tek tırnaklı yorumlar ve REM satırları dışarıda bırakılır. Aynı kaynağın farklı klasörlerdeki kopyaları ayrı sayılır. Sonuç statik bir tahmindir.

## 16 Aralık koşu kaydı

- Yüklenen kaynak koşusunda 562 adımın 499'u geçti. INCLUDE örnekleri güncellenince 511 adım geçti. Kalan 51 adıma tek tek bakılmalı. Beklenen sonuç koşusu AST ve MIR için ayrı ayrı 142/142 geçti.
- PowerShell koşusu, arşivdeki 93 paketin 19'unu tamamen geçirdi. 74 paketin en az bir adımı başarısız oldu. Hiçbir paket önbellekten gelmedi. Windows PE araçları, eksik destek dosyaları ve hedef farkları sonuçları etkiliyor. CLI bayrakları 58/59 geçti. Kalan adım Windows runtime import kitaplığını arıyor.
- S-718 ve C1 pozitif örnekleri için iki klasördeki dört kaynağın AST ve MIR çıktıları eşleşti. Arşivdeki eski enum_tests kopyası için 42 doğrulandı.
- LEN seçicileri koşucusu eksik bir Windows derleyicisiyle boş çıkış kodlarını başarı sayıyordu. Artık AST/MIR üzerinde 9, 5, 4, 4 sayılarını ve ASCII çalışma zamanı hatasını kontrol ediyor. OPTION/RESULT koşucusunun depodaki sürümü 15/15 geçti.
- Tam koşudan sonra S-031 LIST canlı okuma düzeltildi. DO EACH başlangıç sayısını koruyarak değişen öğeyi okuyor. FOR EACH başlangıç değerini koruyor. İki örnek dört motorda 8/8 geçti. Arşivden beklenen çıktısı olan 24 R2 programı AST/MIR/JS/WASM hedeflerinde 92/96 geçti. raw_payload ve peekq_unsigned için JS/WASM, NATIVE_ONLY_UNSUPPORTED tanısı verdi. Bu dört sonuç pozitif başarı sayılmadı.
