# Bekçi / ajan paketi onarımı — 17 Kasım 2026

**Sonuç:** Bekçiyi durduran `KeyError: 'purpose'` giderildi. Mevcut ajan paketi komutu başarıyla tamamlandı. Bekçi bu alt görev tarafından yeniden başlatılmadı; sonraki harita/eğitim/RAG aşamalarının tamamlandığı iddia edilmiyor.

## Hata nasıl oluştu?

Ortak amaç önbelleğinde 7.440 eski kayıt `purpose` alanı kullanıyordu. Gece inceleme işçisi aynı dosyaya 10 yeni kayıt eklemişti; bunlarda aynı amaç metni `amac` alanındaydı. Ajan paketi okuyucusu yalnız `rec["purpose"]` okuyunca, güncel gövde anahtarına uyan ilk yeni kayıtta çöktü. Harita üretimi başarılıydı; hata model çalışması veya derleyici dil kodunda değildi.

Hatanın ilk kanıtı `uxb/reports/knowledge_watch/mapping.log` içindedir: 17 Kasım 00:00:52 haritası tamamlanmış, 00:06:46 ajan paketi adımı eski 133. satırda durmuştu. Bu onarım yalnız araç okuyucusunu değiştirdi.

## Uygulanan küçük düzeltme

`UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools/uxb_ajan_paketi.py:89` içindeki `cached_purpose`, eski `purpose` ve yeni `amac` alanlarını okur. İki alan birlikte varsa farklı metinler sessizce seçilmez. Yanlış türde, boş, belirsiz veya geçerli olarak işaretlenmemiş kayıt amaç başarısı sayılmaz. Kaynaktaki yorum önceliği korunur; geçersiz model kaydı için uydurma amaç üretilmez.

Mevcut güncel gövde SHA1 anahtarı korunmuştur. Yeni şemadaki tam dosya `source_sha256` değeri de güncel dosyayla karşılaştırılır. Dosya değişmişse kayıt korunur fakat kullanılmaz; ret nedeni `purpose_cache_validation.json` dosyasına yazılır ve komut uyarı verir. `ollama` kayıtları yerel, doğrulanmamış taslak sayımına dahil edilir.

Ön kontrol sırasında `'unknown' döndürür` gibi gerçek bir runtime davranışını anlatan cümlelerin belirsiz model cevabı sayılmaması gerektiği görüldü. Denetim yalnız tek başına belirsizlik bildiren cevapları reddedecek şekilde daraltıldı ve bunun için ayrı regresyon eklendi.

## Doğrulama

- Yeni `uxb/tests/knowledge_pipeline/test_agent_purpose_cache.py`: **6/6** geçti. Gerçek iki üretici şeması, bozuk/boş/çakışan kayıt, kesin Boolean geçerlilik işareti, gövde/dosya hash eskimesi, `'unknown'` literalini açıklayan geçerli amaç ve TSV/ret raporu üretimi sınandı. Model/API çağrısı yoktur.
- Mevcut `test_night_knowledge.py`: **6/6** geçti; sağlayıcı isteği yapılmadı.
- Mevcut `python .../tools/uxb_ajan_paketi.py` komutu: **exit 0**. 7.973 rutin kaydı; 7.459 tanım; 514 prototip; 33 modül paketi; 2 tip paketi; 253 dosya özeti; 1.436 soru. Harita sonrasında değişen kaynak dosya **0**. Bunlar envanter/üretim ölçüleridir; açıklamaların anlamsal doğruluğu veya dil özelliklerinin çalışması kanıtı değildir.
- Geçerli eski şemadan 5.936, yeni şemadan 9 amaç kaydı kullanıldı. Kaynak yorumlarıyla birlikte amaçlı tanım 6.679; amacı olmayan 780 tanım açık kalır.
- Yeni şemadaki bir kayıt bilinçli reddedildi: `ExecHandleIfExitRequest`, `uxb/src/runtime/exec/exec_stmt_flow.fbs`, `source_sha256_mismatch`. Aynı dosyanın başka yerleri değiştiğinden, tüm dosyayla hazırlanmış eski model taslağı güncelmiş gibi kullanılmadı. Bu bir yeni derleyici hatası değildir.

Amaç önbelleği SHA256 değeri işlem öncesi ve sonrasında aynı kaldı: `462e431f0cdee9a483080d7d197a3dedbf22e5c0a89eb26e054ce4a327d86148`. Eğitim satırları silinmedi, dönüştürülmedi veya yeniden etiketlenmedi. Eski paket sayfaları mevcut komutun arşiv davranışıyla korundu.

Kanıtlar: `manifest.json`, `ajan_paketi.log`, `regresyon.log`, `purpose_cache_validation.json`, `agentpack_kapsam.md`. Üretim derleyicisi/JS kaynakları, ana DURUM/SORUN kayıtları ve RAG yapılandırması bu alt görevde değiştirilmedi. GPU/model eğitimi yapılmadı.

## Sonraki RAG aşaması — Chroma `_type` hatası için salt okunur teşhis

Ajan paketi onarımı sonrasında ana bekçi paketleme ve eğitim verisi hazırlığını geçip Chroma aşamasında durdu. `reports/knowledge_watch/rag.log` içindeki bu yeni hata, yukarıdaki amaç alanı hatasından ayrıdır.

| Çalıştırıcı | Python | Chroma | Mevcut koleksiyon ayar JSON'unu ayrıştırma |
|---|---|---|---|
| `C:\Users\mete\anaconda3\python.exe` | 3.12.7 | 0.6.3 | `KeyError: '_type'` yeniden üretildi |
| `C:\Users\mete\AppData\Local\Programs\Python\Python312\python.exe` | 3.12.10 | 1.5.9 | Aynı JSON başarıyla ayrıştırıldı |

Kök: normal `31_core_indexle.bat`, PATH üzerindeki Python 3.12.10/Chroma 1.5.9'u kullanıyor. Bekçi `sys.executable` üzerinden başlatıldığı Anaconda Python'u alt sürece aktarıyor; burada Chroma 0.6.3 var. `requirements.txt` sürüm sabitlemiyor. Eski okuyucu eski `_type` alanlı yapı beklerken mevcut koleksiyonun `config_json_str` alanı `{}`; gerçek yeni ayarlar `schema_str` sütununda bulunuyor. Veritabanına yapay `_type` eklemek veya koleksiyonu yeniden oluşturmak çözüm değildir.

Orijinal `index/chroma_db_core/chroma.sqlite3` yalnız SQLite `mode=ro` ve `query_only=ON` ile okundu. Koleksiyon: `uxb_hybrid_v4_core_nomic`; boyut 768; sysdb son migration 10; `embeddings` tablosu 24.363 satır. DB SHA256 işlem öncesi ve sonrasında aynı: `d4d39fb22483ef470dfa908d278f5500db2a2b3068a0552607de7be60ebd363e`. İlk teşhiste hiçbir `PersistentClient` açılmadı: bu API'nin başlangıçta migrasyon/yazma yapmayacağı garantisi bulunmadığından doğrudan orijinal DB üzerinde denenmedi. Aşağıdaki sonraki deneme yalnız tam kopyada yapıldı.

**En küçük güvenli araç düzeltmesi önerisi:** Bekçiye yalnız Chroma alt süreci için açık `--rag-python` / `UXB_RAG_PYTHON` seçimi eklemek; mevcut Python 3.12.10 yolunu bu seçimle vermek. Paketi/derleyiciyi ve diğer araçların Python'unu topluca değiştirmemek. Çalıştırıcıyı ve `chromadb` sürümünü günlüğe yazmak; yanlış sürümde DB açmadan anlaşılır hata vermek. Bu alt görevde öneri henüz uygulanmadı.

Uygun mevcut komutun çalıştırıcı kısmı `C:\Users\mete\AppData\Local\Programs\Python\Python312\python.exe tools\uxb_chroma_index.py --config config.core.json --max-chunks 8` olur; V4 kökünden çalıştırılmalıdır. **Bu indeksleme komutu bu alt görevde çalıştırılmadı**, çünkü DB'ye yazacaktır. Ayrıştırma uyumu, gerçek vektör arama veya güncel indeks başarısı olarak sayılmamalıdır. Başka kurulum, güncelleme, indeks/model silme veya model eğitimi yapılmadı.

Yeni kanıtlar: `chroma_readonly.json` ve `chroma_old_parser.json`. Eski ve yeni ayrıştırıcı aynı RO sorgudan alınan ayar metniyle karşılaştırıldı; DB'nin kendisi değiştirilmedi.

## Tam yedek ve yalnız kopyada gerçek Chroma denemesi

Ana ajanın açık göreviyle, önce boyut ve boş alan sınırı doğrulandı: 6 dosya toplam **602.782.112 bayt**; C diskinde kopya başlamadan önce **8.571.453.440 bayt** boştu. Kaynak 1 GiB altında ve boş alan kaynak boyutunun üç katından fazlaydı. Hedef dizin mevcut değildi. Orijinal DB, bütün HNSW segment dosyalarıyla `UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/.patch_backup/chroma_core_20261117` altına normal dosya kopyası olarak alındı. Taşıma, silme veya hardlink kullanılmadı.

Kaynakta WAL/SHM dosyası yoktu. Kopyalama öncesi ve sonrası kaynak hash'leri ile ilk hedef hash'leri altı dosyanın tamamında eşitti; bu nedenle aynı statik SQLite/segment anı kopyalandı. Kaynak daha sonra Chroma istemcisiyle açılmadı. `chroma_backup_manifest.json` her dosyanın kaynak/ilk-kopya/test-sonrası hash'lerini ayrı saklar.

**Gerçek kopya denemesi geçti:** mevcut Python 3.12.10 + Chroma 1.5.9, `migrations='validate'`, telemetri kapalı. `get_collection` ve `count()` 24.363 kayıt gördü. Bir doküman ve onun 768 boyutlu kayıtlı embedding'i okundu; bu embedding ile HNSW sorgusu bir sonuç ve **0.0 mesafe** verdi. Süre 2.125 saniye. Model veya embedding sağlayıcısı çağrılmadı. Bu mevcut tarihli indeksin okunabildiğini kanıtlar; yeni kaynakların indekslendiğini kanıtlamaz.

SQLite `quick_check` test öncesi ve sonrası `ok`; migration listesi aynı. Orijinalin altı dosyasının SHA256 değerleri test sonrasında da değişmedi. Kopyada ise yalnız `chroma.sqlite3` hash'i değişti: `acquire_write` tablosu 3.661 satırdan 3.662'ye çıktı. Diğer bütün tablo satır sayıları, ölçülen metadata tablolarının hash'leri ve HNSW dosyaları aynı kaldı. **Yalnız okuma amaçlı `PersistentClient` çağrısı bile bu dahili kilit kaydını yazabildiğinden**, orijinal DB üzerinde salt okunur olduğu varsayılmamalıdır. Yedek test sonrasında kullanılabilir durumdadır; ilk byte eşitliği ve testin bu tek metadata farkı manifestte açıkça ayrılmıştır.

Ek kanıtlar: `chroma_copy_smoke.json`, `chroma_copy_metadata_comparison.json`, `chroma_backup_manifest.json`. Yeni Python seçimi ve asıl indekslemeyi ana ajan ayrı işlem olarak yürütür; bu alt görev orijinal indekse yazmadı.

17 Kasım ek CPU düzenlemesi: `tools/maintenance/uxb_cloud_training.py` içindeki anlamsal ön denetim havuzu sabit dört işçi yerine `build(..., semantic_workers=1)` ve CLI `--semantic-workers {1,2,3,4}` ile ayarlanır; arka plan varsayılanı **1**, seçilen değer hazırlama raporunda `semantic_workers` alanına yazılır. Gerekçe: aynı anda dört hazırlama denetimi ve tam model paketi çalışırken 1.500 DIM stresinin AST/MIR hücreleri 120 saniyede zaman aşımına uğramış; hazırlama bittikten sonra aynı aday tek başına yaklaşık 55/52 saniyede geçmişti (ana ajanın ölçümü). Dil davranışı, test son süresi, başarı beklentisi ve veri kabul/SHA/split filtreleri değiştirilmedi. `py_compile` ve `--help` exit 0; geçersiz `--semantic-workers 0` exit 2 verdi. Veri seti yeniden üretilmedi, derleyici/model çalıştırılmadı. Kaynak SHA256: `27148a0cef1a68819414502f8c9101beb4faeb174453bd87e735bcb7a9c72b0c`; kontroller `semantic_workers_checks.json` içindedir.

## Güncel üç belgenin bulut hazırlama hattına bağlanması

17 Kasım sonraki dar araç değişikliği, yalnız açık whitelist'teki `UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md`, `P13_HAZIRLIK.md` ve `CODEX_CLAUDE_CL01_UYGULAMA_20261117.md` belgelerini kapsar. Tam yollar araçtaki `DATED_REFERENCE_DOCUMENTS` içindedir; klasör, yeni JSONL veya manuel 87 hücrelik örnek listesi taranmaz. `current_reference_records` bu belgeleri **`tarihli_proje_bilgisi`** türüyle ve **`source=current`, `runtime=not_claimed`** doğrulama alanlarıyla hazırlar. Her yanıtta tasarım/ölçüm/açık işin kendi tarih, aday, hash ve kapsamıyla okunacağı; eski oracle/PASS sayısının güncel dil yasallığı veya yeniden yürütülmüş test olmadığı açıkça yazılır. Bu metinler `program` türüne veya semantik olarak geçmiş pozitif örneğe dönüştürülmez.

Bölüm alt sınırı 100 karakter, açıklama bildirimi dahil yanıt üst sınırı 16.000 karakterdir. Boş, geçersiz UTF-8, secret örüntülü veya doldurulmamış şablon bölümleri dışarıda kalır; retler mevcut sayaç raporuna girer. Kaynak SHA256 değeri mevcut snapshot'a eklenir, eski bir hash üzerine yeni etiket yazılmaz. Dosya hazırlanırken değişirse mevcut son snapshot kontrolü yayını durdurur. Yeni kayıtlar da mevcut kaynak/yanıt bağlı bileşenleri, tekrar denetimi ve sızıntı kontrollerinden geçer; proje başvuruları V2 hedef metinleri gibi eğitim tarafında aynı bütün kaynak grubuyla tutulur. Mevcut program/tür kabul filtreleri ve `semantic_workers=1` değişmedi. Ham train/valid dosyalarının aynı içerikle okunması sırasında dosya tanıtıcıları ayrıca açık context manager ile kapatılır.

Yeni izole `tests/knowledge_pipeline/test_cloud_current_references.py` **5/5** geçti: whitelist dışını ve eski 87 hücre dosyasını almama; boş/secret/uzun/şablon retleri; eski hash'i değiştirmeden reddetme; gerçek küçük build/split hattında dört kaynaktaki aynı yanıtı tek grupta tutma; belge okunduktan sonra değişirse train/ZIP yayınını durdurma. Bu testlerde gerçek compiler subprocess'i yasaklandı; source/response/group kesişimleri sıfırdı. Araç ve test `py_compile` kontrolünden geçti.

Üç gerçek belge yalnız salt okunur helper ön izlemesine verildi: **35** tarihli başvuru bölümü (17 + 9 + 9); en uzun yanıt 5.240 karakter; ret yok. Bu sayı tam bulut corpusunun yeniden üretildiği anlamına gelmez. Asıl train/valid/ZIP çıktısı, 1.314 örneklik semantik tarama, derleyici derlemesi veya model eğitimi bu alt görevde çalıştırılmadı. Üç kaynak belge değiştirilmedi. Güncel araç SHA256: `7955ef5087ff2b98ef0d4613d6b3c7895519d0888456e6f385ccb8ac16022322`; test SHA256 ve tarihli kaynak hash'leri `current_references_preview.json` içindedir. Önceki CPU kontrolünün yukarıdaki hash'i önceki sürüme aittir; bu sonraki sürümün yerine kullanılmamalıdır.
