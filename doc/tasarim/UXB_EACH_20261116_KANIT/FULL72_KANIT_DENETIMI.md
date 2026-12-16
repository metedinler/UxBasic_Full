# Sabit D6 full72: ilk 32 paket için bağımsız kanıt denetimi

17 Kasım 2026. Salt okunur denetimdir. Yeni test, build, servis, RAG, indeks, bridge veya model çalıştırılmadı. Üretim kaynakları, asıl rapor, progress JSON ve ortak planlar değiştirilmedi. Yalnız bu kanıt notu yazıldı.

## Denetlenen anlık kesit

`TAM_MODEL_D6ACF1_20261117.md.progress.json` içinde başlangıç `2026-11-17T02:58:05.3299907+03:00`, güncelleme `2026-11-17T05:10:25.8940673+03:00`; ilk 32 paket toplam **2968/2968**, sıfır kalan kontrol. İstenen paket sayısı 72. Bu, tamamlanmış full72 sonucu değildir. Sonraki progress güncellemeleri bu kesite geriye dönük eklenmez.

Master PID 30404'ün salt okunur süreç kaydındaki komutu D6 aday yolunu, `UXB_NATIVE_RUNTIME_DIR=build/runtime/codex_each_20261116` seçimini ve bu full72 rapor yolunu açıkça içeriyordu. Süreç başlatılmadı, durdurulmadı veya değiştirilmeye çalışılmadı.

Seçilen beş paketin toplamı 1398 kontroldür: compiler_consolidation 268, oop_parity 780, task_loader_contract 24, turkce_ad 150, declare_siki 176. Beşinin de kendi D6 `.logs` çıktısı tamamlanmış ve progress özetiyle eşleşmektedir.

## Kimlik zinciri

Güncel dosyaların SHA256 değerleri başlangıç manifestiyle eşleşti:

| Nesne | SHA256 |
|---|---|
| D6 `uxb.exe` | `d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d` |
| Seçili std `uxb_runtime.dll` | `de02ee5c0ab0a0b980e01dd947e5775a1b5f97b61e57b79fec6e2480055a0e20` |
| Seçili `libuxb_runtime.dll.a` | `28860b26cbe2e2850de0a5f7c22ecb7cefe2ac3cf9653be02a662f9f0bc244ce` |
| Canlı full72 `uxb_wrap.cmd` | `d4bf1510cf980d2b35cace00874221e054c2c2270b5aa2339f595ae5f925de57` |

Wrapper gerçek yolu: `C:/Users/mete/AppData/Local/Temp/uxb_model_runs_caf1fa80/uxb_wrap.cmd`. Oluşturulma ve son yazılma zamanı 02:58:05. İçeriği D6 EXE'nin mutlak yolunu çağırıyor, aynı scratch altına `--out-root` ekliyor ve `%ERRORLEVEL%` değerini döndürüyor.

Önemli ayrım: Türkçe ad paketinin `summary.json` ve `run_identity.json` dosyalarındaki `d4bf1510...` hash'i **EXE hash'i değildir**, çağrılan CMD wrapper'ın hash'idir. Canlı wrapper içeriği ve hash'i eşleştiği için wrapper → D6 bağı doğrulandı. Bu fark eski aday kullanımı diye sınıflandırılmadı.

## Beş paketin izi ve kanıt sınırı

### compiler_consolidation — 268/268

Kanıt dizini: `reports/compiler_consolidation/20261117_025805_5086`.

- `language.json`: D6 gerçek EXE yolu ve SHA'sı kayıtlı; 238 sonuç, tamamı PASS. Bunların 56'sı nonzero exit ile beklenen hata kontrolüdür. Koşucu `EXPECTED_ERROR` için nonzero exit + hata parçası, olumlu örnek için exit 0 + tam çıktı şartı kullanır.
- `matrices.json` üç, `diagnostics.json` 27 sonuç içerir; böylece toplam 268 olur. Bunların hepsi dil özelliği yürütmesi değildir: tanı şeması, rapor sınırı ve benzeri denetimler de vardır.
- Native artifact kayıtlarındaki runtime hash'lerinin tamamı seçili std `de02ee5c...` değeridir.
- İlk dil örneği `ffi_optional_metadata.uxb` için kaydedilmiş source hash'i canlı dosyayla ayrıca eşleşti. Bu seçilmiş hash kontrolüdür; bütün test corpus'u yeniden taranmadı.
- Kanıt dizini ve log tarihleri D6 başlangıcından sonradır; bu koşuda oluşturulmuş zamanlı native build yolları bulunur. REUSE/resume kanıtı bulunmadı.

### oop_parity — 780/780

D6 paket logu 04:19:16'da yazılmış; 780 benzersiz motor/program PASS satırı var. Bunların 223'ü ilgili motorun `expected/*.contains.txt` hata/diagnostic oracle'ına, 557'si tam çıktı oracle'ına bağlıdır. Dosyanın yalnız varlığı sayılmadı; engine anahtarının gerçekten eşleşmesi esas alındı. Boş hata iğnesi bulunmadı.

Mevcut `run_oop_parity_tests.ps1`, verilen wrapper'ı doğrudan çağırır; JS/WASM için yeni GUID'li geçici klasör üretir. Native yol, o çağrının `build tamamlandi` çıktısındaki dosyayı çalıştırır. Eski sonuç dosyası yükleyen bir resume/cache yolu yoktur.

Sınır: bu eski PowerShell koşucusu satır başına ham exit, EXE/runtime hash'i veya tam komut saklamıyor; metin oracle'ından PASS üretir. Güncel master → wrapper → D6 zinciri ve kendi yeni paket logu doğrulanmıştır, fakat bu 780 satır için ayrıca per-cell kriptografik kimlik kanıtı varmış gibi sunulamaz. 223 diagnostic kontrolü çalışan özellik sayısı değildir.

### task_loader_contract — 24/24

Kanıt dizini: `test_results/task_loader_contract/2808e32a0f094c0eac45462ec39cd9cf`, oluşturulma 04:43:27.

- `incdec_sync/summary.json`: D6 yolu/hash'i, 16/16; `run_identity.json` aynı D6 ve std runtime hash'ini taşır. İlk `integer_updates.uxb` source hash'i ayrıca canlı dosyayla eşleşti.
- `native_loader/summary.json`: D6 yolu/hash'i ve kullanılan DLL hash'leri açık; 8/8. Dört olumlu çalıştırma, dört kasıtlı build/loader hata kontrolü vardır. Copy-fault çıkış 1 ve missing-once-export çıkış 14, başarıyla çalışan program diye sayılmadı.
- `dynamic_package_system_only_PATH` testi bilinçli olarak `native/uxb_runtime/build/uxb_runtime_full.dll` varyantını kullanır; hash `c4e57609d1b37064ff74c8e4d2df77b741e662b75a766be1ae7eb7713cffb617` ayrıca kayıtlıdır. Bu fixture varyantı, genel std runtime kimliğiyle aynı sanılmadı veya yanlışlıkla eski runtime seçimi ilan edilmedi.

### turkce_ad — 150/150

Kanıt dizini: `reports/turkce_ad_20261117_050254`; paket logu 05:07:09.

150 satırın 112'si olumlu çalışma, 38'i beklenen ret olarak mevcut `cases.json` üzerinden ayrıldı. Olumlu 112 son adım exit 0, ret 38 son adım nonzero. `reused_from_previous_attempt` işaretli sonuç yok. Mevcut runner çağrısında `--resume` kullanılmamış; fresh çıktı dizini açılmıştır.

Wrapper hash'i D4BF...; kaydedilmiş runtime hash'i std DE02... değeridir. İlk `tr01_degiskenler.uxb` source hash'i ayrıca canlı dosyayla eşleşti. `tr13_byref` gibi bazı hedeflere özgü beklenen retler, tüm hedeflerde BYREF desteği diye sayılmadı.

### declare_siki — 176/176

D6 paket logu 04:59:00'da yazılmıştır. 176 benzersiz PASS satırının 24'ü ilgili engine için gerçek contains-oracle, 152'si tam çıktı oracle'ıdır. Yalnız `neg_` dosya adına bakarak sınıflandırma yapılmadı: tarihsel `neg_declare_ileri_kullanim` artık `7` üreten olumlu testtir; `.contains.txt` dosyasında sadece açıklama vardır, hata iğnesi yoktur.

Paket mevcut OOP PowerShell koşucusunu farklı TestRoot ile çağırır; aynı ham exit/hash kayıt sınırlarına sahiptir. Bu 24 hata kontrolü, eksik DECLARE gövdelerinin çalışan desteği değildir; doğru ret standardının korunmasıdır.

## Eski kanıt veya cache sonucu aktarımı bulundu mu?

Seçilmiş beş pakette **bulunmadı**. D6 manifesti, gerçek binary/runtime hash'leri, bugünkü wrapper kimliği, zamanlı yeni kanıt dizinleri ve ham loglar birbirini destekliyor. Eski 1C adayı veya eski full72 raporundan sonuç alan bir kanıt görülmedi.

Bu, bütün 72 paket için bağımsız denetim veya “hiçbir koşucu hiçbir koşulda stale artifact kullanamaz” garantisi değildir. Özellikle OOP/DECLARE paketleri yalnız metin özetli eski koşucu sınırını taşır. Bu tur koşucu değiştirilmedi veya yeni doğrulama testi istenmedi.

İlk 32 paketin 2968 PASS sayısı; olumlu dil çalışmaları, beklenen retler, tanı/şema/altyapı kontrollerinin birleşimidir. 2968 ayrı tamamlanmış özellik anlamına gelmez. Genel S030 veya full72 kapanışı çıkarılamaz.

## Seçilen sabit paket loglarının hash'leri

Tümü `TAM_MODEL_D6ACF1_20261117.md.logs` altındadır:

| Log | SHA256 |
|---|---|
| compiler_consolidation | `536407afc2707cbe5d84b6a735430a30659b0ff3185cfc399807ad1c0a19bce6` |
| oop_parity | `49ed0883506a7427959000849fcd1931febdfdaf72758f7dc946ef5b4f4f5e79` |
| task_loader_contract | `3b3f1c090294386f0a9169d5cabb01879f2ae3b6e79f154cc648e24697bcea1e` |
| turkce_ad | `41ea93d9bf9ff2479db8151677449cf8559f52f2cc794dc29a85db14e2a89a2d` |
| declare_siki | `0f2572e8f940da1b12e2e9620fd6f6561f3df50b490d170e2753c4387892e176` |

## Final ek — 17 Kasım 2026, 07:21 tamamlanma kesiti

Önceki bölümler, full72 sürerken alınan ilk 32 paket kesitidir; o tarihli kanıt ve sınırlar korunmuştur. Bu ek yalnız tamamlanan sabit D6 koşusunun son rapor/progress/log tutarlılığını denetler. Yeni test, build, servis veya RAG işi çalıştırılmadı; asıl raporlar değiştirilmedi.

Son Markdown raporunun tarihi `2026-11-17T07:21:29`; progress güncellemesi `2026-11-17T07:21:28.8371857+03:00`. Salt okunur yeniden sayım:

| Denetim | Sonuç |
|---|---|
| Progress paket sayısı / benzersiz ad | 72 / 72 |
| Progress toplam / geçen / kalan | 4707 / 4707 / 0 |
| Progress durumları | 72 adet GECTI |
| Markdown paket sayısı / benzersiz ad | 72 / 72 |
| Markdown satır toplamları | 4707 / 4707 / 0 |
| Markdown–progress satır farkı | 0 |
| Beklenen / bulunan paket logu | 72 / 72 |
| Eksik / fazladan log | 0 / 0 |
| Her logun Toplam/PASS/FAIL özeti ile progress farkı | 0 |

Raporun genel satırı `4707 / 4707 ölçülen kontrol geçti; 72 / 72 paket temiz` diyor. Aday yolu sabit `build/compilers/codex_cl01_mirbuiltin_20261117/uxb.exe`. Yeni tanı kaynaklarının bu koşuda ölçüldüğünü veya genel S030'un kapandığını iddia eden bir metin bulunmadı. Bu denetim rapor tutarlılığı içindir; 4707 kontrolün her birinin ham adımlarını yeniden inceleme değildir. Beklenen retlerin özellik desteği sayılmaması yönündeki önceki bölüm geçerlidir.

`D6_SONRASI_KAYNAK_AYRIMI.json` ayrıca okundu: yeni tanı kaynaklarında ilk edit 05:25:36 olarak kayıtlı; değişen yedi dosya listelenmiş; `full72MeasuresNewSource=false`, `newSourceBuildOrTestDuringFull72=false`. Çalışan D6 SHA'sı ve eski 1195 dosyalık kaynak snapshot kimliği ayrı korunuyor. Dolayısıyla final full72 kabulü bu yeni yedi dosyaya aktarılmaz; onların sonraki aday kimliği ve ölçümleri gerekir.

Bu ek, yeni tanı kaynaklarının doğrulandığını söylemez. Parent görev ayrı olarak EXE/runtime/yan DLL/metadata/snapshot kimliklerinin final kontrolünü yapmaktadır; burada o ayrı hash denetimi yeniden yapılmış gibi sunulmadı.

Finalde okunan sabit rapor kimlikleri:

- `TAM_MODEL_D6ACF1_20261117.md`: `ccdfe68663d2a93aa0909a037980edb69eac32e50e67fc263d1ee28f298f4529`
- `.progress.json`: `ddf73e1c3da2a4b662511c6db63a80fa2613aa4c7113d5e4cc1dea0c92329c48`
