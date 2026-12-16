# Birleşik META ve önişlemci — imalat takip planı

Tarih20 Ekim2026. Sahip Codex. **KISMEN: ortak PP ve MIR görünüm paylaşımı adayda; REM META uygulaması açık.**
Kullanıcı gereksinimi: META mevcut önişlemci komutlarını kullanacak; genel
amaçlı, genişletilebilir, kendi modüllerini ve compiler araçlarını geliştirebilen
sistem hedeflenecek. Komut adları/gramer ayrıntıları bu talep için hazırlanmış
tasarım önerisidir, bugün uygulanan dil yüzeyi olarak sunulmaz.

Tek normatif kaynak: [ana plan §16–25](../docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md).
Makine kataloğu: [124 mevcut /37 ileri aday](../docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json).
§26 son kullanıcı önceliği ve yapısal sadeleştirme kararıdır; §16–25 ileri hedefleri korur.

| İş | Durum | Teslim ve bağımlılık | Kabul kanıtı |
|---|---|---|---|
| M0 | PLAN | Tek kayıt şeması;125 mevcut komutun gerçek durum/faz/etki listesi;37 aday argümanı | Eksik/kısmi kaydın implemented görünmemesi; ad/alias/şema ve per-command oracle |
| M1 | KISMEN: seçiciler kapandı;124 etki matrisi açık | A/B engeli ve çift scanner kaldırma; %%PP A/B ve --pp/--preprocessor seçimlerini tamamen kaldırma | Seçicisiz ortak komut uzayı; kaldırılan girişlere açık tanı; PP dışındaki124 mevcut işlevin gerçek legal etkisi |
| M2 | PLAN | Ortak MetaSession/Registry, PP_RUN, bloklar, tipli rutin ve modül | Aynı çekirdek; kapsam, sıfırlama, çağrı, döngü ve hata yolları |
| M3 | PLAN | AST/AST_TYPED binding/query; MIR veri/köprü şeması iskeleti | Doğru node/symbol, iki MIR temsili, stale/opaque/visibility tanıları |
| M4 | PLAN | Kaynak/unit/artifact, gerçek generator, bounded yeni frontend turu | Wrapper/EQ/HASH/serializer pozitif çağrıları; çakışma/origin |
| M5 | PLAN | Otomatik dependencies/cache/invalidation/trace/preview | Cold/hit çıktı eşliği; küçük girdi değişimi; out-root/paralel izolasyon |
| M6 | PLAN | AST/MIR transaction ve pass manager | Doğru patch gerçek etki; yanlış patch rollback; analiz geçersizleştirme |
| M7 | PLAN | Check/target compare, sabit bağımsız oracles | Gerçek AST/MIR/native/legacy/JS/WASM yürütme; skip/ret PASS sayılmaz |
| M8 | PLAN | Modül/komut üretimi, compiler tabloları, patch ve bootstrap | Yeni meta modülü kullanılır; adayA/B kaynak/davranış karşılaştırması |
| M9 | PLAN | Gerçek ortak tüketiciler ve alan üreticileri | Export/route/reflection/ABI/ownership; hiçbir hedefte sahte destek yok |
| M10 | PLAN | CLI/IDE/V2/migration ve bütün kapsamın kapanışı | M0 zorunlu manifestinin pozitif etki kapıları; S/G kayıtlarının kanıtlı kapanışı |

M0 tasarımı/şeması, M2 runtime işleyicisinin bittiği anlamına gelmez. M4 için
M3; M6/M9 için typed snapshot; M8 için M5+M7 gerekir. M9 şemasının iskeleti
M3'te kurulur. Bütün37 adayın catalog implementation_ref alanı şu an null'dır.

İlk uygulama adımı: yeni özellik varmış gibi parser'a no-op eklemek yerine
M0 envanteri + M1 ortak125 komut aktarımı ve A/B eşlik testi. Sonra M2/M3
META yürütme ve bağlama; M4 ilk gerçek üreticiyi bütün desteklenen hedeflerde
çağırarak kanıtla. Minimal ilk generator, genel planın kapanışı değildir.

S-136 şemsiye; S-321/G-ONISLEM-15 birleşme, S-286/G-META-1 REM meta,
S-405/G-HEDEF-15 üretici/sorgu/kaynak üretimi. S-403/G-HEDEF-13 kütüphane
tipi ailesi ve S-404/G-HEDEF-14 paket/sağlayıcı standardı bağımlılıklarıdır;
onların başlıkları veya kısmi/açık durumları META adına değiştirilmez. Bu planlama isteği ele alındı; compiler imalatında önceki S-030/S-031
kuyruğu iptal/tamam sayılmaz. Bu tur compiler kodu ve aktif binary değişmez.

İzlenecek kanıtlar: komut manifesti, source/metadata/artifact hash, orijin,
actual backend exits/outputs, cache provenance, patch/rollback ve bootstrap
adayları. Eski450 kontrol yeniMETA özelliğinin kanıtı değildir.

## 20 Ekim yeni kullanıcı kararı — seçiciler kaldırılacak

Mete: `%%PP A/B` ve CLI seçim seçenekleri kaldırılsın; eski kullanıcı/uyumluluk
gereksinimi yok. Önceki no-op/deprecation uyumluluk kararı yürürlükten kalktı.
S-321/M1 sırasında PP başlığı komut kataloğundan, `--pp` ve `--preprocessor`
seçenekleri CLI parser/help/IDE/kılavuzdan kaldırılacak. B'ye kapalı komutların
hepsi ortak motor üzerinden seçicisiz çalışacak. Test/örnekler seçicisiz taşınacak;
eski girişlerin kabul edilmemesi ayrıca ölçülecek.125 bugün tanınan adın kaynak
envanteridir; hedef mevcut küme PP çıkarılınca124'tür. META'nın37 yeni adayı
ayrı kalır. Bu kayıt kodda kaldırma yapıldığı iddiası değildir.
Uygulama sırası kullanıcı isteğiyle S-030 ve artan açık S kuyruğunda korunur;
META/preprocessor işlerinin kendi sırası geldiğinde bu son karar uygulanır.


## 21 Ekim güncel uygulama sırası

Önceki S-030'ı kesmeme notu son kullanıcı yapısal düzeltme isteğiyle bu dilim
özelinde güncellendi. Ortak PP/selector kaldırma ve canonical görünümün tek
oluşturulması adayda uygulandı; kayıt/durum raporu mir_pp_20261020 altındadır.
M0'ın124 komut için eksiksiz etki matrisi hâlâ açık. M2 REM ortak işleyici küçük
ilk teslimdir. M3/M6/M8 geniş AST/MIR müdahalesi ve bootstrap ileri aşamadır;
şimdilik yeni37 komut parser'a eklenmez. Hepsinin implementation_ref=null
kalır. “Güvenli PP” başına göre değil, dosya/ortam/kod üretme etkisi ve fazına
uygun yetkiyle tanımlanır. Ayrı bir META motoruyla PP yeniden uygulanmaz.

Takip alt adımları: MIR_PP_SADELESTIRME_GOREV_PLANI_20261020.md.
S-030/T2.6 ve sonrası açık işler bu dilimin ardından sürdürülecek.
