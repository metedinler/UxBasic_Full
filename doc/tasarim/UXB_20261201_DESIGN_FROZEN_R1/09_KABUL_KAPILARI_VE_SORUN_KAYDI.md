# Kabul kapıları ve aynı maddede sorun takibi

R1 belge revizyonu, compiler imalatından ayrıdır. Aşağıdaki fixture/oracle listesi **çalıştırılacak kabul sözleşmesidir**; test kaynakları veya çalışmış PASS raporu değildir. Bu oturumda compiler build'i ve altı motor program testi başlatılmadı. Kaynak/test sahibi düzeni ve mevcut adaylar korunur.

## Mevcut issue zinciri

| Kayıt | Yeniden okunan durum | R1 etkisi |
|---|---|---|
| S-136 | META/generator registry ve normal kaynak üretimi açık | Ortak 124+37 hedefi belgelendi; uygulama kapanmaz |
| S-286 | REM ATTR/MIR'nin yorum olarak kalması ve tüketici eksiği açık | Bağlama/yanlış ad/gerçek tüketici kabulü tanımlandı; kapanmaz |
| S-321 | 21 Ekim adayında dar A/B-selector alt kapısı tarihsel kapanmış | Bu dar kapanış korunur; yeni runtime PASS veya genel META kapanışı yapılmaz |
| S-405 | Generator/query/source üretimi açık | Hedef tabloya alındı; gerçek çağrı/üretim ölçülmeden kapanmaz |
| S-672 / S-283 | S-672 özgün maddesi 25 Ekim uygulamasıyla YAPILDI-DOGRULANDI; S-283 tüketici sınırı ayrıca | Tarihsel S-672 kapanışı korunur, yeniden açılmaz; bu tur yeni “124 komut tamam” ölçümü yok |
| S-114 / S-134 / S-227 / S-135 / S-030 | Provider/lifecycle/aggregate/EACH/genel yaşam alanları | Hedef yol gösterildi; bu belge ile kapanmaz |

S-672'nin özgün kaydı 64 eski KAYIT yönergesinin etkilerinin 25 Ekim'de uygulandığını bildirir. Bu tarihli kayıt bugünkü yeniden çalıştırma değildir; açık ileri META işleriyle karıştırılıp S-672 otomatik yeniden açılmaz. İlk R1 koordinasyon notundaki genel AÇIK/KISMEN ifadesi bu maddeye uygun değildi; aynı not düzeltilerek özgün durumun korunduğu yazıldı.

## META ve PP kabul seti

| Kabul | Pozitif oracle | Negatif oracle / sınır |
|---|---|---|
| A01 Ortak kayıt | 124 raw ad ve META çağrısı aynı command-id/handler sürümüne gider | Kopya ikinci handler/alias çakışması tanılı |
| A02 124 gerçek etki | Her başlık için kaynağı/çıktıyı/dependency/manifesti gerçekten değiştiren beklenen etki | No-op kayıt başarılı sayılmaz; yanlış argüman ve geçersiz blok ret |
| A03 Selector kaldırma | PP seçmeden eski A/B işlevleri birlikte çalışır | %%PP A/B, --pp, --preprocessor reddedilir |
| A04 ATTR tüketimi | TEST yalnız ilk fonksiyona; ikinci fonksiyonda yok | Sahipsiz/uygunsuz hedef/yanlış ad tanılı; END ATTR gerekmez |
| A05 Genişleme/origin | FOREACH/INCLUDE iki ayrı fonksiyon ve iki ayrı attr kimliği üretir | Aynı metin hash'iyle yanlış birleştirme veya kaynak kaybı ret |
| A06 İki INLINE | Assembly bloğu eski native anlamında; politika gerçek fonksiyona bağlı | Politika tüketicisi yoksa açık tanı; yanlış END INLINE beklentisi yok |
| A07 Snapshot/query | AST/type/MIR doğru sembol ve revizyonla sorgulanır | Stale/opaque/yanlış faz ref kullanımı tanılı |
| A08 Tipli değer | LET, IF, FOREACH, CALL_META aynı tip/ifade kuralıyla gerçek sonuç verir | DEFINE metninin örtük kod eval'ına dönüşmesi yok |
| A09 Kaynak üretimi | Normal frontend'den geçen gerçek üretilmiş rutin çağrılır | Ad çakışması, üretim döngüsü, bütçe aşımı; yarım çıktı yayınlanmaz |
| A10 Faz güvenliği | MIR'de PP_RUN rapor metni üretir; CURRENT açık reentry'den geçer | TARGET geçmiş ABI'yi değiştiremez; POST bitmiş AST'ye yazamaz |
| A11 Metadata köprüsü | AST → semantic MIR → canonical MIR aynı owner/argüman/origin | Taşıma/silmede sarkan metadata verifier hatası |
| A12 Cache | Cold/hit aynı mantıksal kaynak/metadata/artifact; girdi değişince doğru invalidation | Eski source/provider/ENV cache'i geçerli görünmez |
| A13 Transaction | Gerçek patch doğrulanıp tek commit ile yeni snapshot verir | Hatalı veya stale patch rollback; önceki snapshot/hash aynı |
| A14 Pass sırası | READS/WRITES/REQUIRES/INVALIDATES grafiği doğru çalışır | Döngü/eksik analiz tanılı; invalidate doğrulamayı bypass etmez |
| A15 Hedef karşılaştırma | Aynı kaynak altı motorda bağımsız beklenen çıktı/etkiyi verir | SKIPPED/UNSUPPORTED/derleme ret çalışma PASS sayılmaz |
| A16 Bootstrap/patch | Önerilen patch artifact'i, gerçek aday build ve bağımsız davranış kıyası | Çalışan compiler belleğini değiştirme veya kendi oracle'ını tek kanıt sayma yok |
| A17 CLI/IDE/kılavuz | Aynı registry sürümüyle help/şema/tamamlama; örnekler kimlikli kanıt taşır | Hedef örnek “bugün çalışır” etiketlenmez |

Her fixture için compiler/runtime/provider/source/host kimliği, ayarlar, raw çıktı ve oracle korunur. NUL ve binary değerler text normalizasyonunda kaybolmaz. Yol/zaman gibi yalnız belgeli alanlar kıyaslamada normalize edilebilir. Sahiplik/cleanup testleri normal, erken dönüş, hata ve iptal yollarını kapsar. Kombinasyonlar risk temelli seçilir; sadece komut adlarının Kartezyen çarpımına PASS yazılmaz.

## Bu revizyonda bulunan sorunlar

### R1-D01 — 96/64 yanlış dil aidiyeti

Durum: **BELGE DÜZELTMESİ KAPANDI**. İki özgün katalog satırı tekrar açıldı. Yeni R1'de uXm kapsamına ayrıldı; özgünler silinmedi/numaralandırılmadı. İlk Mayıs kaynaklarının bağımsız yeniden erişimi R1-E03 altında açık; bu kapanış onu kapsamaz.

### R1-D02 — 129/84 ile ATTR kanalını birleştirme riski

Durum: **BELGE AYRIMI KAPANDI**. Tarihsel öğe özniteliği kanalı, REM META komut kanalı ve ayrıntılı ATTR girişinin ilişkisi açıklandı. REM @[...] yürütme/alias kabulü yapılmadı. S-286 uygulaması açık.

### R1-D03 — 125/124 sayı kalıntısı

Durum: **REVİZYON METNİNDE KAPANDI**. Liste/benzersizlik/sıra 124 olarak ölçüldü; eski JSON ve metinler aynı baytlarla tarihsel kopyadır. Özgün dosyalardaki tarihsel sözler silinmedi. 37 komut ayrı hedef tablosunda.

### R1-D04 — 344 görünümü 344 dil öğesi sayma

Durum: **SAYIMDA KAPANDI**. MAGIC/PARALEL/THREAD tekrarları ayrıldı: 344 görünüm → 341 benzersiz ad. Compiler kodundaki tekrarlar değiştirilmedi; yeni davranış problemi kanıtlanmadı.

### R1-D05 — CLI count/doldurma sınırı

Durum: **STATİK İNCELEME KAPANDI; İŞLEV HATASI DOĞRULANMADI**. RegistryCount 171, doldurulan indisler 0..171 (172 kayıt). Devam incelemesinde ShortToLong/LongKnown/ExpectedExt yordamlarının satır 1958/1968/1978'de LBound..UBound ile bütün diziyi dolaştığı, Count yordamının src içinde çağrılmadığı görüldü. Eski sayı metadata tutarsızlığıdır; bu nedenle son seçeneğin atlandığına dair çalışma hatası kaydı açılmaz. Gerçek --task-workers yürütmesi bu tur test edilmedi; bu statik kapanış runtime kabulü değildir. Kaynak değiştirilmedi.

### R1-D06 — Eski 2505 library sayısının kapsamı

Durum: **AÇIK KAPSAM UZLAŞTIRMASI**. Bu tur libsx FUNCTION/SUB satır taraması 2423 kayıt / 1966 benzersiz ad üretti. Tarihsel 2505'in parser/kapsam/tekrar kuralları elde değil. Bu fark API kaybı diye raporlanmadı; özgün sayıya zorla eşitlenmedi.

### R1-D07 — Eski PP test tarifinde atlanan araç denetiminin geçti sayılması

Durum: **AÇIK KANIT SINIRI**. 25 Ekim etki matrisi test açıklaması Node/wabt yoksa ilgili denetimlerin atlanıp geçti sayılabildiğini bildirir. Böyle bir tarihsel toplam, gerçek JS parse/WAT validation/WASM execution sayısıyla özdeş değildir. S-672'nin tarihsel kaydı silinmez veya otomatik yeniden açılmaz; bu tur eski runner yeniden çalıştırılmadı/değiştirilmedi. Yeni kabul kayıtlarında SKIPPED ile gerçek PASS ayrılmalıdır.

### R1-O01 — Bekçi ve OpenViking çalışmıyor

Durum: **AÇIK İŞLETİM ENGELİ**. Eski state kaydı 22 Kasım heartbeat'i taşıyor; canlı watcher süreci gözlenmedi, 1933 dinleyicisi/health erişimi yok. Mevcut bekçi + OpenViking'i gizli başlatma işlemi otomatik onay denetimince “blocked by policy” gerekçesiyle reddedildi. Alternatif yoldan başlatılmadı. Ollama erişimi ve canlı kaynak RAG sorgusu ayrı başarılıdır; bu bekçi/OpenViking sağlığı veya tüm vektör indeksinin güncelliği değildir.

### R1-E01 — Özgün FINAL ZIP erişimi

Durum: **AÇIK**. 10 özgün FINAL dosyası bayt düzeyinde yok. Revizyon additive sözleşme olarak hazırlanmıştır. Dosyalar erişildiğinde R1 önceliklerine göre orijinal dosyaların merge/diff/hash kabulü yapılmalıdır; bu paketi o işlemin yapılmış hali diye adlandırma yoktur.

Kapanışlar yalnız aynı maddenin Durum/Kapanış alanında tutulur. Eski başarısız ölçüm veya kaynak sınırı silinmez. Compiler issue'larının açık/kapalı durumları bu yerel R1 belge sorunlarından ayrı kalır.
