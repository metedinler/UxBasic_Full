# uXBasic • 16 Aralık 2026 tasarım incelemesi

Kaynak `uxb(ek2_16.12).zip`. 514 dosya doc, 2.012 dosya docs altında. NTFS FILETIME alanlarından UTC+03 ile iki bağımsız sıralama üretildi. Tam eşitlikte diğer zaman, sonra yol kullanıldı. Oluşturma zamanı kopyalama anını gösterebilir. 1 Aralık tarihli bazı R1 ve R2 belgeleri 6 Aralıkta oluşturulmuş görünüyor. Bu nedenle karar önceliği zaman sırasından ayrı değerlendirildi.

Belge kümesi 1.084 Markdown, 188 TXT, 17 DOCX, 3 HTML ve 1 PDF içeriyor. Diğer dosyalar iki CSV'de de yer alıyor. ZIP içindeki alt arşivler ayrıca açılıp sayılmadı. İlk 30 listelerinin kesişimi 7, birleşimi 53 yol. Aynı içeriğin tarihsel kopyalarını yol bazında korudum.

## Tasarım ve kod arasında öncelikli kontroller

1. **MIR.** Kısım 4 §35.2 ve BİS §12 ortak sözleşmenin iki aşamasını tarif ediyor. Semantic MIR → kanonik MIR → doğrulayıcı. AST yorumlayıcısı ve AST-x64 karşılaştırma yolları korunuyor. Kılavuzdaki 272 işlem sabiti ile `src/mir/mir_opcode_catalog.bi` içindeki 763 yazım kaydı farklı birimler. Örneğin % bir yazım, MIR_MOD kanonik karşılık. Sıradaki denetim geçersiz kimlik, kaynak konumu, şema sürümü ve motor eşliğini birlikte kapsamalı.
2. **SLOT.** V2 G-GOREV-4 ile eski S-239 tekrar eden numarayı hata sayıyor. Korunan 078 ve R2 H-005 son kaydı seçiyor. `src/semantic/semantic_pass.fbs` yinelenen kaydı kabul ederken `semantic_trigger_slot.fbs` numarayla çağrıda belirsizlik hatası veriyor. Bu bir uygulama farkı. H-006 kayıtsız hedefe tanı istiyor. Bildirilmiş EVENT’in kendiliğinden kayıt sayılması ayrıca doğrulanmalı. Aynı hedefe iki ayrı numara bağlandığında bağımsız ON/OFF durumu ayrı bir sorun.
3. **Dosya rolleri.** R2-01–14 kapsamında .bas ve .uxb uygulama, .uxbh ve .uxh başlık, .fbs iç FreeBASIC modülü. .uxm ve .uxmh uXm’e ait. Göç öncesi içerik denetlenmeli. Yeni başlık kuralları, eski .bi ve .inc uyumluluğundan ayrı sınanmalı.
4. **Uygulama kanıtı.** R1’deki 124 PP ve 37 ileri META hedefi, R2’deki 490 yüzey satırı ve kütüphane bildirimleri test sonucu sayılmaz. WAT üretimi, WASM doğrulaması ve gerçek yürütme için ayrı kanıt gerekir. Üç Win32 DLL örneğinin Linux tanısı ve Wine çalıştırması farklı kabul ölçütleridir.
5. **Sıra.** BİS P0–P3 kaynak ve karar temelini, kayıt tablolarını, VAL/ROUND/CHECK ve BIG sınırlarını, ardından LIBTYPE v1 ve RATIONAL yaşam döngüsünü kapsıyor. §16.5’teki FIXEDPOINT ve DECIMAL tercihleri onay bekliyor. P11 ortak MIR ve hedeflere bağlı. P13 her aşamada paket ve API envanterini güncelliyor. Yeni önerileri kabul edilmiş dil kararı olarak kullanmadım.

## Belge notları

## Değişiklik zamanına göre son 30

### 1. [uXBasic_Kullanma_Kilavuzu_Kisim4_Derleyici_ve_Motorlar.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/uXBasic_Kullanma_Kilavuzu_Kisim4_Derleyici_ve_Motorlar.md)

Oluşturma 2026-11-05 22:34:32 · Değişiklik 2026-12-16 20:01:59

§34–35 beş hedefi ve altı motoru ayırıyor. Semantic MIR yüksek düzeyli görev ve tür bilgisini taşır. Kanonik MIR doğrulama sınırıdır. Web üretiminde AST’ye sessiz dönüş yasak. §42 tanı ve program çıktısının ayrılmasını gerektiriyor.

### 2. [UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md)

Oluşturma 2026-12-16 13:43:17 · Değişiklik 2026-12-16 13:43:19

BİS §12 ve §16 ortak tipli MIR, kimlik göçü ve P0–P13 bağımlılıklarını veriyor. P2 sayısal regresyonu P3 LIBTYPE/RATIONAL kanıtından önce konumlandırıyor. §16.5 onay bekleyen yeni kararları ayrıca sayıyor.

### 3. [bedava acik kaynak calistima.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/bedava%20calisma/bedava%20acik%20kaynak%20calistima.md)

Oluşturma 2026-12-16 10:42:09 · Değişiklik 2026-12-16 10:49:15

Açık kaynak projeleri için hizmet ve destek başvurularını tartışıyor. Dil sözleşmesi veya doğrulanmış güncel hizmet garantisi olarak kullanılamaz.

### 4. [uXBasic değerlendirme raporu cagatay.pdf](https://github.com/metedinler/UxBasic_Full/blob/main/doc/uXBasic%20de%C4%9Ferlendirme%20raporu%20cagatay.pdf)

Oluşturma 2026-12-16 10:13:10 · Değişiklik 2026-12-16 10:13:11

Çağatay’ın 14 Aralık tarihli raporu yeniden üretilebilir derleme, motor ayrışması ve katkı sürecine odaklanıyor. x64_build_pipeline.fbs satır 473 bulgusu incelenen Windows sürümüne ait. Linux başarısı aynı Windows sürümünü doğrulamaz.

### 5. [SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md)

Oluşturma 2026-11-05 23:00:32 · Değişiklik 2026-12-12 00:23:03

Dağıtım rehberi derleme ve test kanıtlarını tarihli eklerle topluyor. S-629 sınıf REDIM, S-579 Türkçe INCLUDE ve S-775 dil köprüleri ayrı kapsamlar. Dosya adındaki temmuz tarihi son değişikliği göstermiyor.

### 6. [BELGE_OZETLERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/BELGE_OZETLERI.md)

Oluşturma 2026-12-11 21:56:18 · Değişiklik 2026-12-11 21:56:18

Otomatik dizin 871 benzersiz belge ve 619 kopya bildiriyor. Başlık ve S numarasından asıl metne geçmek için kullanılmalı. Bu sayılar yeni ZIP’in sayımı değil.

### 7. [uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md)

Oluşturma 2026-11-23 15:45:03 · Değişiklik 2026-12-11 14:50:01

V2 çalışan davranış, bilinen hata ve ◇ HEDEF ayrımını koruyor. G-GOREV-4 ve G-HEDEF-6 eski SLOT beklentilerini belgeliyor. H-005 ile çelişen tekrar yasağını doğrudan uygulamamak gerekiyor.

### 8. [UXB_CLI_YENIDEN_TASARIM_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md)

Oluşturma 2026-12-11 11:10:10 · Değişiklik 2026-12-11 11:17:53

CLI yeniden tasarımında Ç1–Ç22, yardım üretimi, kısa adlar ve çıktı önceliği birlikte okunmalı. Açık ayrıntılı seçenek türetilmiş yoldan önce gelir. §10’daki aday durumu §9’da bekleyen kararları topluca kapatmaz.

### 9. [UXB_SRC_CLI_ONERILERI_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_SRC_CLI_ONERILERI_20261210.md)

Oluşturma 2026-12-11 11:10:11 · Değişiklik 2026-12-11 08:05:34

Kaynak incelemesi CLI’den erişilemeyen işlevlerle ortam değişkenine bağlı ayarları ayırıyor. Yeni anahtar eklemeden önce kayıt, yardım ve gerçek tüketici zinciri kontrol edilmeli.

### 10. [UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md)

Oluşturma 2026-12-11 11:10:11 · Değişiklik 2026-12-10 21:17:04

Fiil ile alt seçenek eşlemesini açıklıyor. run varsayılan AST’yi, açık backend seçimi MIR’i çalıştırır. bld için EXE üretimi ile EXE çalıştırma ayrı kanıt ister.

### 11. [UXB OPP SISTEMI TASARIM VE TARTISMALARI.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/tasarim/UXB%20OPP%20SISTEMI%20TASARIM%20VE%20TARTISMALARI.md)

Oluşturma 2026-10-15 22:49:11 · Değişiklik 2026-12-10 20:35:45

OOP metni erişim, çoklu miras, çok biçimlilik ve motor incelemesini birlikte içeriyor. PRIVATE ve PROTECTED denetimleri ile sanal çağrı ve nesne yerleşimi ayrı sınanmalı. UXClazz sonuçları genel sınıf desteğini kanıtlamaz.

### 12. [UXB_FILE_TYPES_AND_INCLUDE_POLICY.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md)

Oluşturma 2026-05-25 12:32:43 · Değişiklik 2026-12-06 21:31:31

R2 kapsamında başlık bildirim taşır. Serbest gövde reddinde UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED ve özgün dosya, satır, sütun korunmalı. İç içe INCLUDE edilen kaynak modülün rolü değişmez.

### 13. [cilt_3_freebasic_ile_derleyici_gelistirme.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/uxbasic_5_cilt/cilt_3_freebasic_ile_derleyici_gelistirme.md)

Oluşturma 2026-07-25 00:46:53 · Değişiklik 2026-12-06 18:04:07

Cilt III derleyici geliştiricisine aşama sınırlarını, derleme süresini, EXE boyutunu ve çıktı yönetimini anlatıyor. Dosya bölmenin etkisi derleme ölçümüyle gösterilmeli.

### 14. [cilt_1_dil_tip_sistemi_ve_arac_zinciri.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/uxbasic_5_cilt/cilt_1_dil_tip_sistemi_ve_arac_zinciri.md)

Oluşturma 2026-07-25 00:42:08 · Değişiklik 2026-12-06 18:04:07

Cilt I dil ve tip açıklamalarını kargo ücreti, paket bayrakları ve önişlemci örnekleriyle bağlıyor. Eski önişlemci A örneği güncel iki motor gereksinimi doğurmaz.

### 15. [UXBASIC_KORUNAN_KARARLAR_20261109.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXBASIC_KORUNAN_KARARLAR_20261109.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Korunan kararlar 078–079 son kaydın önceliğini ve kayıtsız hedefe tanıyı birlikte şart koşuyor. R2 H-005 ve H-006 ile tutarlı.

### 16. [UXBASIC_KISA_KARAR_ILKELERI_20261109.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXBASIC_KISA_KARAR_ILKELERI_20261109.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Kısa kararlar K, H ve öneri sınıflarını ayırıyor. Eski 119–120 numaralarının R2 karşılığı H-005 ve H-006. Sürüm geçişinde eski numarayı silmemek gerekiyor.

### 17. [UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

A/B seçicilerinin ve yinelenen blok taramasının kaldırılması öneriliyor. Ortak önişleme sonucunu META ve MIR’e taşımak için kaynak kökeni ve yan etkiler korunmalı.

### 18. [UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

BSS 1.0 eski V2 ve yeni hedefleri tek inceleme çerçevesinde topluyor. İptal ve FINALLY yolunda sahip olunan alanlar bırakılırken ödünç parametreleri serbest bırakmamak gerekiyor.

### 19. [ONISLEMCI_ETKI_MATRISI_20261025.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/ONISLEMCI_ETKI_MATRISI_20261025.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Etki matrisi kabul edilen yönergenin ilgili fazda gerçek etkisini sorguluyor. Yalnızca ayrıştırıcının bir sözcüğü tanıması yeterli kanıt sağlamaz.

### 20. [META_BIRLESIK_IMALAT_PLANI_20261020.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/META_BIRLESIK_IMALAT_PLANI_20261020.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

20–21 Ekim imalat planı seçicileri kaldırmayı ve görünüm paylaşmayı izliyor. Adaydaki kısmi ortak PP sonucu REM META uygulamasının tamamlandığını göstermiyor.

### 21. [03_SORUN_DEFTERI_ENVANTERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/03_SORUN_DEFTERI_ENVANTERI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

30 Kasım sayımı 724 başlık ve 715 ayrı S numarası veriyor. Tekrarlanan kimlikleri başlık ve konumla ayırmak, açık sayısını güncel defterden çıkarmak gerekiyor.

### 22. [02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

U001–U088 dizini 88 kartı kaynak bağlantılarıyla eşliyor. Her kartın kapsamı ve test durumu ayrı izlenmeli.

### 23. [01_KARAR_SOZLESMESI_20261130.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/01_KARAR_SOZLESMESI_20261130.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

D30 sayısal sistem, operatör, iterator ve metin kurallarını kanıttan ayırıyor. Yeni tasarım ile geriye uyumluluk yorumları F30 ve R1 düzeltmeleriyle okunmalı.

### 24. [00_OKU.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/00_OKU.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

30 Kasım denetim paketinin giriş belgesi karar sözleşmesini, U88 kapsamını ve S envanterini birbirine bağlıyor. Kaynak görüntüsü sonraki değişiklikleri kapsamıyor.

### 25. [13_BEKCI_RAG_VE_YAMA_DURUMU.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/13_BEKCI_RAG_VE_YAMA_DURUMU.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Bekçi ve RAG raporu kurulum, erişim ve çalışma kanıtını ayırıyor. Eski heartbeat veya model listesinin gelmesi canlı doğrulama sağlamaz.

### 26. [11_DIZIN_VE_INCELEME_OZETI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/11_DIZIN_VE_INCELEME_OZETI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Dizin incelemesi Windows kaynak ağacındaki alt toplamları ve klasör rollerini kaydediyor. Yerel yolları ve sayıları bugünkü Linux ağacının sabiti kabul etmemek gerekiyor.

### 27. [10_KULLANICI_VE_PROGRAMCI_KILAVUZU_EKI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/10_KULLANICI_VE_PROGRAMCI_KILAVUZU_EKI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Kılavuz eki REM, PP, META ve ATTR rollerini ayırıyor. Hedef etiketli örnekler için gerçek derleme ve sonuç kaydı gerekiyor.

### 28. [08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Backend raporu host yeteneği ile dil semantiğini ayırıyor. Windows DLL kullanan örnek, tarayıcı ve POSIX için uygun sağlayıcı ya da açık tanı gerektirir.

### 29. [09_KABUL_KAPILARI_VE_SORUN_KAYDI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/09_KABUL_KAPILARI_VE_SORUN_KAYDI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

Kabul kapıları fixture ve beklenen sonuçları tanımlıyor. Bunlar çalıştırma günlüğü yerine geçmiyor. Bulgular aynı S maddesinde kanıtla güncellenmeli.

### 30. [07_KUTUPHANE_HEDEF_MATRISI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/07_KUTUPHANE_HEDEF_MATRISI.md)

Oluşturma 2026-12-01 22:26:08 · Değişiklik 2026-12-01 22:29:15

46 libsx klasöründe 2.423 bildirim veya gövde başlangıcı ve 1.966 benzersiz yazım bulunmuş. Prototip, private yordam ve overload ayrılmadan bunları dış API sayısına çevirmek hatalı.

## Oluşturma zamanına göre son 30

### 1. [UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md)

Oluşturma 2026-12-16 13:43:17 · Değişiklik 2026-12-16 13:43:19

BİS §12 ve §16 ortak tipli MIR, kimlik göçü ve P0–P13 bağımlılıklarını veriyor. P2 sayısal regresyonu P3 LIBTYPE/RATIONAL kanıtından önce konumlandırıyor. §16.5 onay bekleyen yeni kararları ayrıca sayıyor.

### 2. [bedava acik kaynak calistima.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/bedava%20calisma/bedava%20acik%20kaynak%20calistima.md)

Oluşturma 2026-12-16 10:42:09 · Değişiklik 2026-12-16 10:49:15

Açık kaynak projeleri için hizmet ve destek başvurularını tartışıyor. Dil sözleşmesi veya doğrulanmış güncel hizmet garantisi olarak kullanılamaz.

### 3. [uXBasic değerlendirme raporu cagatay.pdf](https://github.com/metedinler/UxBasic_Full/blob/main/doc/uXBasic%20de%C4%9Ferlendirme%20raporu%20cagatay.pdf)

Oluşturma 2026-12-16 10:13:10 · Değişiklik 2026-12-16 10:13:11

Çağatay’ın 14 Aralık tarihli raporu yeniden üretilebilir derleme, motor ayrışması ve katkı sürecine odaklanıyor. x64_build_pipeline.fbs satır 473 bulgusu incelenen Windows sürümüne ait. Linux başarısı aynı Windows sürümünü doğrulamaz.

### 4. [BELGE_OZETLERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/docs/BELGE_OZETLERI.md)

Oluşturma 2026-12-11 21:56:18 · Değişiklik 2026-12-11 21:56:18

Otomatik dizin 871 benzersiz belge ve 619 kopya bildiriyor. Başlık ve S numarasından asıl metne geçmek için kullanılmalı. Bu sayılar yeni ZIP’in sayımı değil.

### 5. [UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md)

Oluşturma 2026-12-11 11:10:11 · Değişiklik 2026-12-10 21:17:04

Fiil ile alt seçenek eşlemesini açıklıyor. run varsayılan AST’yi, açık backend seçimi MIR’i çalıştırır. bld için EXE üretimi ile EXE çalıştırma ayrı kanıt ister.

### 6. [UXB_SRC_CLI_ONERILERI_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_SRC_CLI_ONERILERI_20261210.md)

Oluşturma 2026-12-11 11:10:11 · Değişiklik 2026-12-11 08:05:34

Kaynak incelemesi CLI’den erişilemeyen işlevlerle ortam değişkenine bağlı ayarları ayırıyor. Yeni anahtar eklemeden önce kayıt, yardım ve gerçek tüketici zinciri kontrol edilmeli.

### 7. [UXB_CLI_YENIDEN_TASARIM_20261210.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md)

Oluşturma 2026-12-11 11:10:10 · Değişiklik 2026-12-11 11:17:53

CLI yeniden tasarımında Ç1–Ç22, yardım üretimi, kısa adlar ve çıktı önceliği birlikte okunmalı. Açık ayrıntılı seçenek türetilmiş yoldan önce gelir. §10’daki aday durumu §9’da bekleyen kararları topluca kapatmaz.

### 8. [UXBASIC_KORUNAN_KARARLAR_20261201_R1.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/UXBASIC_KORUNAN_KARARLAR_20261201_R1.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

R1 korunan kararlar, tarihsel kimlikleri koruyarak sınırlı değişiklikleri işaretliyor.

### 9. [UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

R1 kısa kararlar eski numaraları izlemeyi sağlıyor. R2 uzantı farkları ayrıca uygulanır.

### 10. [03_YUZEY_VE_KUTUPHANE_ENVANTERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/03_YUZEY_VE_KUTUPHANE_ENVANTERI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

Yüzey envanterindeki 115 yerleşik tip kuralı ve 88 deyim satırı sürüme bağlı ölçümlerdir.

### 11. [03_SORUN_DEFTERI_ENVANTERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/03_SORUN_DEFTERI_ENVANTERI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

D30 sorun envanteri tekrar eden S kimliklerini koruyor.

### 12. [02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

U88 kart dizini kapsam izleme ve kaynak eşleştirme içindir.

### 13. [02_PP_META_KESIN_ENVANTER.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/02_PP_META_KESIN_ENVANTER.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

PP ve META sayımında ortak hizmet ile ayrı girişlerin ayrımı önemlidir.

### 14. [00_TASARIM_DONDURMA_VE_SON_KARAR.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/00_TASARIM_DONDURMA_VE_SON_KARAR.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

F30, D30 üzerindeki düzeltmeleri belirliyor. Üst sürümde değişmeyen hükümler sürüyor.

### 15. [01_KARAR_SOZLESMESI_D30.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/01_KARAR_SOZLESMESI_D30.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

D30 temel kararları ve kanıt sınırlarını bir araya getiriyor.

### 16. [uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:07:18

18 Eylül web matrisi o kaynak görüntüsünün ölçümüdür. Yeni JS ve WASM kabulü için yeniden koşum gerekir.

### 17. [UXBASIC_KORUNAN_KARARLAR_20261109.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_KORUNAN_KARARLAR_20261109.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:07:18

Eski K listesi tarihsel dayanakları koruyor.

### 18. [UXBASIC_KISA_KARAR_ILKELERI_20261109.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_KISA_KARAR_ILKELERI_20261109.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:07:18

Eski kısa karar listesi önerileri korunan hükümlerden ayırıyor.

### 19. [UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:07:18

24 Kasım dil sözleşmesi D30 öncesi dil ve uyumluluk karşılaştırması için dayanak sunuyor.

### 20. [UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

Önişlemci ve MIR yapılandırmasındaki tarihsel A/B ayrımının nedenlerini kaydediyor.

### 21. [ONISLEMCI_ETKI_MATRISI_20261025.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/ONISLEMCI_ETKI_MATRISI_20261025.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

Yönerge etkisi ilgili derleme fazında gözlemlenmelidir.

### 22. [META_BIRLESIK_IMALAT_PLANI_20261020.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/META_BIRLESIK_IMALAT_PLANI_20261020.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

Ekim imalat planı R1’deki ortak PP hizmetinin geçmişini gösteriyor.

### 23. [07_UYGULAMA_KAPANIS_EMIRLERI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/07_UYGULAMA_KAPANIS_EMIRLERI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:19:54

R1 imalat hükümleri mevcut P0–P8 ve M0–M10 işlerine bağlanıyor. Güncel kaynaktaki mevcut davranış önce sınanır.

### 24. [06_MOTOR_CLI_RUNTIME_SOZLESMESI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/06_MOTOR_CLI_RUNTIME_SOZLESMESI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:19:54

Tek doğrulama otoritesi ve ortak tür, simge, operand kayıtları gerekiyor. AST-x64 karşılaştırma yolu korunuyor.

### 25. [04_MOTOR_TAM_YUZEY_MATRISI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/04_MOTOR_TAM_YUZEY_MATRISI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:19:54

WAT ve WASM ayrı ürün kontrolleridir. Tek yürütme ailesi olarak sayılır.

### 26. [03_CLI_TAM_ENVANTER.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/03_CLI_TAM_ENVANTER.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:19:54

CLI sayaç değeri 171 iken 0–171 aralığında 172 kayıt var. Kayıt, yardım ve dispatch eşliği ayrıca sınanmalı.

### 27. [02_META_161_KOMUT_KATALOGU.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/02_META_161_KOMUT_KATALOGU.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:12:16

161 maddelik katalog 124 PP ve 37 ileri META işlevini kapsıyor. Her yönergeye ayrı MIR opcode gerekmez.

### 28. [00_R1_TASARIM_DONDURMA.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/00_R1_TASARIM_DONDURMA.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:17:34

R1 yalnız belirtilen konularda F30 ve D30’u güncelliyor. Tasarımın dondurulması imalatın bitmesi anlamına gelmiyor.

### 29. [01_META_INLINE_ATTR_SOZLESMESI.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/01_META_INLINE_ATTR_SOZLESMESI.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 19:17:34

INLINE çakışması, ATTR bağlama ve PP_RUN oturum yalıtımı tek hizmetin farklı girişlerinde ele alınıyor.

### 30. [UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md](https://github.com/metedinler/UxBasic_Full/blob/main/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md)

Oluşturma 2026-12-06 11:23:45 · Değişiklik 2026-12-01 21:10:44

R2 durumları K, K/R2, H, U ve E. 397 kısa kayıt ile 374 aktif korunan veya hedef hüküm ayrı sayımlardır.

