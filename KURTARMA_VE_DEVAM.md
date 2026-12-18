# uXBasic Full 139 kurtarma ve devam amacı

Önce buluttaki eski çalışma alanından kaybolabilecek proje dosyalarını kurtar. Yerel bilgisayardaki mevcut dosyaları değiştirme. Eski ortamı silme. Bağlantı yoksa kurtarılamayanları açıkça listele ve yeni bulut ortamında bağımsız işlemleri sürdür.

## Kurtarma noktaları

- Full main 0f7b4ba89fecd87848adaee23d8730567737bc60
- Linux main 4585bfc98fa513cdfd4c78fff34b14656eb04938 (beklemede)
- Full 139 derleyici kaynakları bdf89c2d. Sonraki df36a060 takip kaydı, 468d530c Win64 derleme günlüğü, 0f7b4ba8 süreç ve bellek izleme. Son iki değişiklik çalıştırılarak doğrulanmadı.
- ai_koordinasyon/SORUN_TAKIP.md ve docs/analiz/R2_20261217.tsv dosyalarını oku. Full 137 tablosunda 404 örnek, 15 kaldırılmış ad, 71 eşleşmemiş madde var. 139 ilk koşu 1687/1698, sekiz programın tekrarı 48/48, negatifler 3618/3618. GETKEY ve INKEY tekrarları kesildi. AUTO görev kapanışı ve Windows CI açık.

## Eski ortam erişilebilirse

/workspace/UxBasic_Full içinde gönderilmemiş değişiklik ve izlenmeyen kaynak ara. /workspace/scratch içinde analiz, full139-evidence.zip, full137-bigfp-evidence.zip, uxb-test-archives, full139.exe, wincompiler139, winrt138, derleme ve test betiklerini kontrol et. /dev/shm geçicidir. Bunlar arama yollarıdır, bu dalda yedeklendikleri anlamına gelmez. Parola, anahtar, erişim belirteci, kişisel bilgi ve dağıtımı kısıtlı bağımlılıkları ayır. Uygun kaynakları ayrı GitHub dalına, özel kanıt ve ikilileri indirilebilir arşive al. SHA-256 ve arşiv bütünlüğünü doğrula. Son çalışan EXE ve bağımlılıklarını koru. Yedek doğrulanmadan temizlik yapma.

## Yeni ortamda

Disk, RAM, tmpfs, süreçler, zombi sayısı ve üst süreçlerini ölç. Küçük tekrarlarla artış nedenini bul. Derlemeyi tek sabit konumda tut. Tarih, saat, EXE adı, iç sürüm ve SHA-256 kaydı al. Eski ara çıktıları ve gereksiz raporları temizle. Son çalışan EXE'yi yalnızca yenisi doğrulanınca değiştir. Artefakt doğrulaması gereken paketlerde --compact kullanma.

Önce Full Windows x64. Linux ELF64 ve KAPSAM-174 beklesin. Yalnız SQR geçerli, SQRT TIP-P6 ile reddedilsin. 17 Aralık kılavuzunu ve tasarım kararlarını esas al. 490 maddeyi AST, MIR, AST-x64, MIR-x64, JS ve WASM üzerinde gerçek pozitif ve negatif testlerle doğrula. Sayısal AST ve MIR kimliklerini koru. Eksikleri gider, ilk hata ve tekrarları ayrı raporla, sorun takibini güncelle ve doğrulanmış düzeltmeleri GitHub'a gönder.
