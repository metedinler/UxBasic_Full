# uXBasic — denetim ve kodlama belgeleri

16 Kasım 2026. Bu çalışma için güncel rapor, plan ve açıklama metinlerinin konumu **`uxb/doc/tasarim`**.

1. [Birleşik dil gelişimi belgesi](UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md): kaynak tarihçesi, dönüşümler, döngüler, META ve terminal. Önceki `docs/tasarim` kopyasıyla aynı içerik; tarihsel inceleme girdisi.
2. [Kaynak kod ve geriye gidiş denetimi](UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md): altı somut bulgu, dokuz uygulama riski, örnek programlar ve yeni ölçümler.
3. [Kodlama ve kabul planı](UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md): dosyalar, algoritma, sahiplik, sıra ve kapanış testleri.
4. [Canlı test kanıtı](UXB_DENETIM_20261110_KANIT/CANLI_TEST_SONUCLARI.json): 48 benzersiz olumlu motor hücresi, 40 doğru çalışma, 5 destek eksikliği, 3 sessiz yanlış sonuç; ayrıca 6/6 beklenen ret.
5. [Tasarımdan canlı koda uygulama ve takip planı](UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md): 9 Kasım birleşik karar belgesinin ve 10 Kasım ana sırasının dışındaki OOP, iterator, META, terminal, JS/WASM, provider/library, CLI ve dil yüzeyi/kılavuz işlerini gerçek kaynak dosyalarına bağlar; halkaları, önkoşulları ve kapanış kanıtlarını tanımlar. Tip dönüşümü ve yeni veri tipi tasarımları kapsam dışıdır.
6. [Son dil sözleşmesi ve eleştirel tasarım denetimi](UXB_SON_DIL_SOZLESMESI_VE_ELESTIREL_TASARIM_DENETIMI_20261116.md): güncel komut/işlev/işleç, tip/dönüşüm, veri yapısı, EACH, OOP, görev, birinci sınıf kütüphane tipi, PTR/6502 ve JS/WASM hedefini canlı kaynakla karşılaştırır. 82 builtin registry kuralını, 124 PP adını, 37 META adayını, 46 kütüphane klasörünü, BSS K/N karar ayrımını ve açık çelişkileri içerir.

Yeni tasarım halkasını kodlamadan önce 6. belgedeki karar kapıları Mete ile tartışılır. Sonra kaynak/geriye gidiş denetimi ve ana kodlama planı okunur. Birleşik belgedeki belirsizlikler somut kaynak bulgularıyla değerlendirilir. Genel S030 açık; bu tasarım denetimi yeni compiler imalatı kapanışı değildir.

Kaynak test programları `tests/design_review_20261109` altında; ham yürütme çıktıları `build/design_review_20261109_*` altında kalır. Bunlar tasarım metni değil, tekrar üretim girdisi ve araç çıktısıdır. Yeni plan/rapor Markdown dosyaları `src` içine yazılmadı; kullanıcının son konum talimatı uygulandı.

Yeni uygulama planı tasarım izleme belgesidir; kod düzeltmesi, yeni test çalıştırması veya build sonucu değildir. Uygulama başlarken her halka canlı kaynaktan tekrar doğrulanmalı, mevcut issue maddesi aynı kimlikle güncellenmeli ve aynı derleyici/runtime adayı üzerinde tüm hedefler için kapanış kanıtı üretilmelidir.

7. [P11/P12 uygulaması ve canlı kanıt](UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md): tek derleme sahibiyle ortak çalışma, güncel runtime, AST düzeltmesinin 42/48 ara ölçümü, yeni EACH/STRING ömür testleri ve eski/yeni belge farkları. Genel S030/S135 kapanışı değildir; güncel kabul kutuları bu belgededir.


## 2026-11-29 güncel birleşik sözleşme takibi

24 Kasım dil sözleşmesi ve paylaşılan karar konuşmasının kaynak/kod çaprazlaması: [Birleşik Sözleşme Kod Uzlaştırma ve Takip](UXB_BIRLESIK_SOZLESME_KOD_UZLASTIRMA_VE_TAKIP_20261129_TR.md). Bu kayıt K kararlarını korur, açık A kararlarını bağlayıcı saymaz ve S-112/S-113/S-114/S-115/S-134/S-135 durumlarını canlı kod kanıtından ayrı tutar.
