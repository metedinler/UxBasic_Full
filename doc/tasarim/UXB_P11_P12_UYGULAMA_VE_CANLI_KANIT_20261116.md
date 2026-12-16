# P11/P12 — tipli EACH uygulaması ve canlı kanıt

Başlangıç: 16 Kasım 2026. Son güncelleme: **17 Kasım 2026**. **Son D6ACF1 adayında yeni kök kabulü 51/51: ARRAY kapsam/dönüşüm30/30, STRING çıkarımı12/12, STRING ömrü9/9. Sidecar JSON ret eşliği78/78; terminal katman/konum açıkları§14.2.** Geniş karşılaştırma122/129: aynı beş LIST/DICT desteği ve iki büyük tamsayı web açığı kaldı. Yeni bir tip/komut eklenmedi. Eski1c tam koşusu40/72 paketle **CANCELLED_SUPERSEDED** olarak ayrı korunur; yeni adaya kabul aktarılmaz. **D6 tam regresyonu07:21'de tamamlandı:72/72paket,4707/4707kontrol,çıkış0;19/19kimlik ve72günlük doğrulandı.** [Tam test sonucu](UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_20261117.md). Sonradan hazırlanan tanı kaynakları bu sonuçta ölçülmez. Genel S030/S135 açıktır.

**Sonraki dar tanı düzeltmesi de ölçüldü:** Ayrı 889360 adayında mevcut 78 ret kontrolü ve değişmemiş terminal/gerçek konum denetimi **78/78** geçti. Önceki 00e5 adayındaki 72/78 başarısız kabul ayrı saklandı; kalan altı CINT konumu gerçek AST düğümü taşınarak düzeltildi. D6 tam test sonucu yeni adaya aktarılmaz. [Ayrıntı, FreeBASIC düzeltmesi ve kanıtlar](UXB_EACH_20261116_KANIT/DIAG_JSON_KANIT_20261117.md). Genel kod özgüllüğü ve S030/S135 açık; §15.

**17 Kasım yaklaşık05:02 tarihli kapsam güncellemesi:** Son kullanıcı kapsamı kaynak sahibi sohbetten iletildi: bu halkada yalnız sabit D6 tam72 testi ve kanıtları izlenir. Otomatik RAG bekçisi31424 idle/işçi-yok denetiminden sonra durduruldu; tam test master30404 o aşamada çalışmaya devam etti ve sonra normal bitti. Yeni indeks, model veya bulut veri hazırlığı başlatılmadı. Aşağıdaki RAG hazırlık/çalıştırma sonuçları tarihli kanıtlardır; bekçinin şimdi çalıştığı veya son rapor değişikliklerinin veri paketine yeniden alındığı iddia edilmez. [D6 tam test durumu](UXB_EACH_20261116_KANIT/D6_TAM_TEST_DURUMU.md). Bekçi durdurma kanıtı: `BEKCI_KAPSAM_GEREGI_DURDURMA.json`.

Kapsam daraltmasından önce UXB dışındaki özel OpenViking köprüsünün iki mesajlaşma fonksiyonu yedekli düzeltildi. Gerçek dosya, eski/yeni hash, altı araç listeleme testi ve sınırlar [uygulama kaydındadır](UXB_EACH_20261116_KANIT/openviking_bridge_probe/UYGULAMA_KAYDI.md). Backend kapalı; Codex host yeniden bağlantısı kanıtlanmadı. Bu dış dosya D6 üretim kaynak parmak izine dahil değildir.

**D6 ölçümü / sonraki kaynak ayrımı:** Kaynak sahibi son iş bölümüne göre tanı düzeltmesini çalışma ağacında ayrıca hazırlayacağını bildirdi. D6 EXE, seçilen runtime, test dosyaları ve ölçüm öncesi `CL01_D6ACF1_KAYNAK_SNAPSHOT.json` korunur; bu koşu o yeni kaynak kodunu ölçmez. Snapshot dosya SHA256 `a0f70663fb85f4940d0dfffb5d1f1796094347192e69ee633052f615023b0aab`,1195 kaynak parmak izi `93ce5739ed8d76d2d25654e820805bd1f864f07a04057a0caf2b9f606646c17b` olarak kayıtlıdır. Bundan sonra “mevcut çalışma ağacı donuk” iddiası yerine D6 adayının ve tarihli kaynak kaydının sabitliği esas alınır. Yeni üretim kodu için ayrı aday ve ayrı test kanıtı gerekir; bu tam koşuda yeni derleme/test başlatılmaz.

**D6 tam regresyon sonucu —17 Kasım07:21:**72/72paket,4707/4707 ölçülen kontrol geçti; süreç çıkışı0, bildirilen süre15804s(4s23dk24sn). Son denetimde EXE,11stagedDLL,2metadata,4runtime/probe dosyası ve kaynak snapshot'ı olmak üzere19/19kimlik eşleşti;72 günlük dosyası mevcut. Çalışma ağacı farkı yalnız sonradan bildirilen7 tanı dosyasıdır; beklenmeyen mevcut kaynak farkı0. Master ve D6/wrapper çocukları normal bitiş sonrası yoktur. [Tam test raporu](UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_20261117.md), [son kimlik/log kanıtı](UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_BITIS_DOGRULAMA.json), [bağımsız denetim](UXB_EACH_20261116_KANIT/FULL72_KANIT_DENETIMI.md). Bu kabul, yeni tanı kaynaklarına aktarılmaz. Beklenen retler olumlu özellik desteği sayılmaz; yedi odak açığı ve D6 tanı katman/konum/kod özgüllüğü açıkları sürer. GenelS030/S135 kapanmadı.

## 1. İş bölümü ve kaynak tabanı

Ana sıra 15 Kasım planındaki A00/P00 → P11 → P12 → P13/S-030'dur. Yeni iterator veya yeni dönüşüm standardı eklenmez. `docs` tarihsel belge tabanı, `doc/tasarim` güncel rapor/plan konumudur.

- `Tip işlemlerini MIR’e indir` Codex sohbeti (`01a0be39-b3a0-74d1-a669-86f0ae3b16a3`): P12 üretim kaynakları ve **tek aday derlemesi**. Dosyalar `src/codegen/x64/code_generator.fbs` EACH emitter'ları ve `src/codegen/x64/helpers/x64_codegen_runtime_emit_helpers.fbs` EACH yerel ön tahsisi. Aynı dosyalara bu sohbetten paralel yama yazılmaz.
- `Mete-Beyin` Codex sohbeti (`01a19468-52f5-7870-97fb-80b9a6066bbd`): gerçek yürütme, sahiplik ölçümü, eski/yeni belge uzlaştırması ve eğitim kanıtı. Başlatılan mükerrer `codex_each_live_20261116` derlemesi, yalnız kendi FBC PID/yolu doğrulanarak durduruldu; tamamlanmış aday sayılmaz.
- İki inceleme alt ajanı salt okunur kaynak/tasarım ve mevcut Kimi/Claude erişimini araştırdı. Kimi model listesine erişildi; tek inceleme isteği `JSONDecodeError` ile başarısız oldu, güncel Kimi onayı sayılmadı. İlk araştırmada Claude kanalı doğrulanamamıştı; ardından17Kasım ortak defterinde Claude'un bulut/Wine AST/MIR/JS incelemesi doğrulandı. CL-01 atama kapısı ve CL-04 path düzeltmesi bu ortak çalışmada ele alındı (§10). Eski erişim raporu tarihli ilk araştırmadır: [ortak inceleme](UXB_EACH_20261116_KANIT/ortak_inceleme/SONUC.md).

## 2. Kullanıcıya somut açıklama

```basic
DIM x AS F64
FOR EACH x IN 1.25, 2.75
    PRINT x
NEXT
```

Beklenen `1.25` ve `2.75`. Eski AST fallback'i kaynak değerini FreeBASIC `Integer` taşıyıcıya alıyordu; ondalık bilgi kayboluyor, çıktı `1` ve `3` oluyordu. P11 `ExecValue` taşıyıcısı ve `ExecEvalExpression` kullanır; hedefin bildirilen tipine mevcut dönüşüm yardımcısıyla bağlar. P11 adayı gerçek AST testinde doğru çıktı verdi.

Eski AST-x64'ün ayrı sorunu, sayıyı integer/RAX yolundan geçirip F64 değişkenine ham bit olarak yazmasıydı. P11 derleyici adayında legacy çıktı `4.940656458412465e-324` ve `1.48219693752374e-323`; bu sayılar istenen hesap sonucu değildir. Diskteki P12 düzeltmesi float kaynaklarını XMM yolunda saklayıp kaynak/hedef genişliğine göre bağlar. **Kaynakta bulunması çalışma kanıtı sayılmaz; P12 adayını ayrıca sınamak gerekir.**

FOR bütün ifadeleri gövdeden önce birer kez yakalar; DO her ifadeyi kendi turunda hesaplar. Bu nedenle gövdenin değiştirdiği kaynak FOR'un sonraki yakalanmış değerini değiştirmez, DO'nun sonraki ifadesine görünür. Dizi, STRING değişkeni ve koleksiyon özel yolları bu skaler liste yolundan ayrıdır.

## 3. Tarihli ilk ölçümler

Derleyici: `build/compilers/codex_p11_20261116/uxb.exe`; SHA-256 `5ec82df708f65d30b86df6bb391e14b8cc6b63e0eec5adad5f642889697613be`.

Runtime: mevcut üreticiyle yeni, izole `std` DLL ve import kütüphanesi `build/runtime/codex_each_20261116` altında üretildi (`-SkipPublish`); `bin/dist` yayımlanmadı. Önce kullanılan eski `build/runtime/codex15` klasörü artık yoktu. Eksik import kütüphanesinden kaynaklanan üç build başarısızlığı yeni compiler hatası sayılmadı; doğru çiftle tekrarlandı.

| Ölçüm | Gerçek sonuç | Sınırı |
|---|---|---|
| Tarihsel 10 Kasım, 8 program × 6 motor | 40/48 doğru | Başlangıç kanıtı; bugünkü adayın sonucu değildir. |
| P11 adayı + güncel izole runtime, aynı 48 hücre | **42 PASS / 6 FAIL** | AST float ve STRING literal düzeldi. Legacy float hâlâ yanlış; diğer beş hücre eski LIST/DICT hedef/host destek eksikliği. |
| Dört yeni typed fixture, AST ve eski adayın legacy yolu | AST 4/4; legacy 0/4 | Legacy hücreleri yeni P12 kaynaklarını içermeyen P11 adayıdır; P12 sonucu sayılmaz. |

Ham kanıt: `build/each_p11_runtime_20261116/results.json`, `build/each_typed_start_20261116/results.json`. İlk eksik-runtime denemesi `build/each_p11_start_20261116/results.json` içinde korunur.

Yeni testler `tests/each_typed_20261116` altında: F32/F64 kaynak/hedef ve sıra tipi; STRING/NUL ve FOR/DO zamanı; özyinelemeli çağrı snapshot'ı; çağrı sayısı ve CONTINUE/EXIT. `ownership` altındaki iki test, test amaçlı runtime'ın gerçek STRING sahiplik deposundan allocation sayısı/bayt farkını sorgular. Normal bitiş, EXIT, RETURN, THROW ve çalışan görev iptalinde farkın sıfır olması beklenir. Test runtime'ı `build/runtime/ownership_probe/each_20261116` altında üretildi ve kendi smoke testi geçti; bu, henüz dil testlerinin geçtiği anlamına gelmez.

## 4. Eski ve yeni belgeler arasındaki düzeltme notları

1. Eski 9 Kasım birleşik belgesi §7.2'de DO koleksiyonuna sürekli eklemenin bitmeyebileceğini söylüyor. Canlı uygulama ve son sözleşme başlangıç tur sayısını sabit tutar, mevcut öğeyi canlı okur; `do_append` çıktısı `10,20,2,3` altı motorun desteklenen yollarında korunur. Eski cümle yeni uygulama talimatı yapılmaz. Tarihsel belge/kaynak hashleri korunur.
2. Son sözleşmenin STRING satırı, yalnız STRING/WSTRING değişkeninin kod noktası dolaşımı olduğunu açıklamalıdır. Skaler listedeki STRING sabiti `"ab"` tek metin değeridir; iki karaktere çevirmek yeni ve izinsiz anlam değişimi olur.
3. 10/15/16 Kasım belgelerindeki `Integer` veya yalnız RAX teşhisi başlangıç durumudur. P11 typed AST ve P12 typed legacy kaynakları bugün bulundu. İşaret `kod var / yürütme doğrulaması bekliyor` olmalıdır; tekrar sıfırdan yazılmaz.
4. SET STRING üyelerine örtük VAL ile sayısal bağlama, S-738 katı dönüşüm kararıyla ayrı açık çelişkidir. P11/P12 ile ilgisiz davranış kararı gizlice verilmez.

## 5. Kapanış kapısı

- [x] Eski çalışma ağacı ve diğer Codex'in P12 işi korundu; tek derleme sahibi belirlendi.
- [x] P11 adayıyla AST float/STRING sessiz yanlışları gerçek yürütmeyle giderildi.
- [x] İzole güncel runtime ve bağımsız ownership test runtime'ı üretildi.
- [x] Diğer Codex'in son P12 adayı/hashleri alındı ve canlı kaynağa eşlendi.
- [x] Aynı 48 hücrede 43 doğru ve yalnız beş görünür destek eksikliği kaldı.
- [x] Yeni tip/zaman/çağrı/özyineleme testleri ve owner hata/iptal testleri gerçek çalıştı; geniş integer iki web hücresi açık ayrıldı.
- [ ] Gerekli model regresyonları son adayla tamamlandı; eski 4705/4705 yeni adaya mal edilmedi.
- [x] S-135 aynı alt kaydı, plan durumları ve eğitim kanıtı güncellendi; indeksin kısmi durumu ayrıca kaydedildi.
- [ ] CL-01: normal atama/EACH aynı statik tür kapısında; düzeltilecek pozitifler ve beklenen-retler yeni adayla aynı standardı doğruladı.

Bu kapılar sağlansa bile CLASS/FFI/imported MIR/kaçan owner/web worker gibi ayrı S-030 kapsamı kapanmış sayılmaz. Sahiplik sayacının sıfır olması bütün RAM türleri için genel sızıntısızlık kanıtı değildir.

## 6. 17 Kasım — son adayın gerçek sonucu

Son aday `build/compilers/codex_p12_20261116/uxb.exe`: SHA-256 `1c2650616d9340d31cbba3be37f0c05672f2e25a4062d3d9d9e320b20bc84b1a`. Tek derleme sahibi diğer Codex'tir; son JS düzeltmesini içeren derlemesi exit 0, 101.104 saniye. Her native olumlu hücrede programın yanındaki DLL SHA'sı seçilen std/probe DLL ile karşılaştırıldı; eşleşmeyen DLL artık test koşucusunda başarı sayılamaz.

| Son adayla ayrı ölçüm | Sonuç | Açıklama |
|---|---:|---|
| Tarihsel 8 program, altı motor | **43/48** | Başlangıçtaki üç sessiz yanlış giderildi; eski beş LIST/DICT destek/host açığı görünür. |
| Dört typed EACH programı, altı motor | **24/24** | F32/F64, I32 bağlama, ordinal, kaynak çağrı sayısı, FOR/DO zamanı, CONTINUE/EXIT, recursive frame, STRING/NUL korunuyor. |
| I64/U64/I8/BOOLEAN ek programı, altı motor | **4/6** | AST/MIR/iki native doğru. JS geniş integer temsilini kaybediyor; WASM büyük sabiti yanlış i32.const üretiyor. |
| Normal/CONTINUE/EXIT/RETURN, FINALLY ve scoped cancel, iki native | **6/6** | Her testin kapsamı bitince STRING owner ve byte farkı 0. |
| Capture ve gövde THROW, MIR-x64 | **3/3** | Üçüncü FOR ifadesi hata verince gövde 0 kez; ikinci DO ifadesi hata verince önceki gövde 1 kez; yordam çıkışından sonra owner/byte 0/0. |

Son ölçüm toplamı **87 hücre: 80 doğru, 7 açık**. Ayrı ret denemelerinde üç legacy S160-L reddi bulunur; bunlar bu 87 olumlu hücreye dahil edilmez. Tam model regresyonu ayrı kapıdır ve bu tabloya henüz eklenmemiştir. Ham raporlar: `build/each_baseline_final_20261117/results.json`, `build/each_typed_final_20261117/results.json`, `build/each_owner_final_20261117/results.json`, `build/each_owner_throw_final_20261117/results.json`. Kimlik ve hashler [doğrulama manifestinde](UXB_EACH_20261116_KANIT/DOGRULAMA_MANIFESTI.json).

### 6.1 FreeBASIC düzeltmesinde hangi parça ne işe yarıyor?

AST `exec_stmt_flow.fbs` artık şu mevcut tipli yolu kullanır:

```freebasic
Dim feValues(Any) As ExecValue
' FOR: bütün kaynak ifadeleri bu diziye gövdeden önce alınır.
If ExecEvalExpression(ps, exprNode, es, feValues(i), errText) = 0 Then Return 0
' Bağlama: bildirilen hedef tipi mevcut dönüşüm kuralıyla uygulanır.
If ExecApplyDeclaredType(sourceValue, es.vars(varIdx).declType, declaredValue, errText) = 0 Then Return 0
ExecSetVarValue es, nameText, declaredValue
```

Buradaki `ExecValue`, metni `stringValue`, ondalığı `floatValue`, unsigned değeri kendi yüküyle taşıyan mevcut özel derleyici yapısıdır. Dilin kullanıcıya açık tip listesine yeni tip eklenmedi. DO aynı evaluator'ı her ifadenin sırası gelince çağırır.

Eski AST-x64 `code_generator.fbs` float kaynak için `X64EmitExprToXmm0As` → `X64EmitStoreXmm0ToFloatVarAs` kullanır; kaynak ve hedef F32/F64 genişliği farklıysa uygun SSE dönüşümü üretir. Integer hedefte mevcut trunc/daraltma, integer kaynaktan float hedefte signed/unsigned dönüşümü uygulanır. `x64_codegen_runtime_emit_helpers.fbs` yordamın EACH bağlayıcılarını ve snapshot yuvalarını önceden ayırır. STRING snapshot mevcut `str_store` ile kendi kopyasını alır; prolog sıfır değerle başlatır, ortak epilog sahibini bırakır. Recursive çağrı kendi frame yuvalarını kullanır.

JS `js_stmt_emit.fbs` içindeki `STORE_VAR` yalnız F32'yi normalleştiriyordu. Yeni `float_bindings` testi I32 döngü değişkeninde `1.75` bırakıldığını gösterdi. Kod sahibi, hedefin statik tipini fonksiyon/modül metadata'sından çözüp mevcut `UXBJsScalarCastExpression` yardımcısını uyguladı; örnek artık diğer motorlar gibi `1` ve `-2` verir. Bu, yeni bir yuvarlama standardı değildir.

### 6.2 RAM ve iptal testinin doğru okunması

Sayısal snapshot için her öğede heap kutusu üretilmez; mevcut değer/frame yuvası kullanılır. STRING snapshot bağımsız kopyasının metin boyutu kadar RAM kullanır; bu kopya sonraki kaynak ifadesi veya gövde değişikliğiyle bozulmaz. Test sayacı yalnız native STRING sahiplik deposunu ölçer; CLASS, FFI lease veya bütün işletim sistemi heap'ini ölçmez.

İlk `string_cancel` denemesi MIR-x64'te 5 owner/53 byte gösterdi. Üretilen MAIN MIR'inde beş FFI metin geçicisi bulundu: `kernel32.dll`, `WaitForSingleObject`, `I32`, `STDCALL`, `I64,U32`. Sıfır sonlandırıcıları dahil toplamları tam 53 bayttır. Bunlar ana programın kapsamı henüz bitmediği sırada ölçüme dahildir. Aynı bekleme çağrısını `WaitStarted` fonksiyonuna alan `string_cancel_scoped_wait` ile o kapsam önce biter; ardından çalışan EACH görevi iptal edilir ve **iki native motorda da 0/0** ölçülür. İlk ham FAIL korunur. Bu ayrım, kullanıcıya ait hâlâ canlı kapsamı zorla boşaltıp gerçek veriyi bozmayı önler; genel geçici son-kullanım optimizasyonu ayrıca değerlendirilebilir.

### 6.3 Açık geniş integer kapısı

`integer_boolean.uxb` içindeki `9007199254740993` dört motor yolunda tam korunur. JS'nin Number taşıyıcısı `9007199254740992` üretir; U64 maksimumunun Number üzerinden yeniden 64 bite daraltılması 0 verir. WASM `i32.const` içine bu büyüklükte değer yazdığı için wat2wasm reddeder. Bu durumlar `docs/control/TIP_DONUSUM_AILELERI_20261106.md` §10–11'deki mevcut geniş carrier borcuyla uyumludur; yeni keşfedilmiş P12 frame hatası değildir. DON-04/07 bağımlılıklarına somut test eklendi; kullanıcı kararı bekleyen INT/FIX/CINT/CLNG dönüş genişliği değiştirilmedi. P11/P12 bütün tip/hedef uç kabulü bu kapılar geçmeden tam kapalı sayılamaz.

## 7. Bilgi sistemi, eğitim verisi ve yama kontrolü

- Bekçinin ilk gerçek koşusu kaynak haritasını üretti, sonra `uxb_ajan_paketi.py` eski `purpose` / yeni `amac` önbellek şeması ayrımında çöktü. Araç okuyucusu onarıldı; 6 yeni + 6 mevcut test geçti, canlı ajan paketi komutu exit 0. Eski dosya hash'li model taslağı açıkça reddediliyor; önbellek değişmedi. [Onarım raporu](UXB_EACH_20261116_KANIT/rag_onarim/SONUC.md).
- RAG `config.core.json` kaynak ve Chroma kökleri `uxb/doc/tasarim` içermiyordu; iki listeye bu konum eklendi. Önceki ayar `.patch_backup/rag_core_20261117` altında korundu. Ayar eklenmesi vektör indeksinin tamamlandığı anlamına gelmez.
- Yeniden başlayan paketleyici 1.195 modülü 8 birleşik dosyada, her biri en çok 2 MB olarak yazdı; diskten kaynak baytlarıyla geri karşılaştırmada eksik/çift/bozuk/kesik/sınır aşımı 0. Kütüphane kaynakları ayrıca kendi paket alanlarındadır. Genel harita, modül analizi ve eğitim verisi üretimi bekçi kaydından izlenir; vektör RAG durumu ayrıca doğrulanacaktır.
- Bekçide göreli `--compiler` yolu, alt araç farklı çalışma klasöründe açılmadan mutlak yola çevriliyor; kilit dosyası normal/hatalı çıkışta `finally` ile kapatılıyor. 5/5 birim testi ResourceWarning hata olarak açıkken geçti. Mevcut retrieval sözleşmesi 7/7 ve indeks devam/arıza sözleşmesi 2/2 geçti; bunlar gerçek vektör indekslemesi veya LLM cevap doğruluğu kanıtı değildir.
- `tests/support/run_six_engine_parity.py` seçilen DLL/import-library çiftinin eksikliğini başta reddeder ve program yanındaki DLL SHA'sını her olumlu native hücrede doğrular.
- Eğitim güncellemesi 87 hücrelik, kaynak/derleyici/runtime/kanıt hash'li [JSONL](UXB_EACH_20261116_KANIT/EGITIM_CANLI_KANIT.jsonl). Aynı içerik `tekdosyaklsoru/egitim/degisiklik_notlari/20261117-EACH-canli-kanit.jsonl` içinde doğrulandı. Bu ek dosyanın modele/bulut eğitim yükleyicisine alındığı iddia edilmez; otomatik üretilen train/valid paketi ayrı adımda yenilenir. GPU/model ağırlığı eğitimi yapılmadı.
- Mevcut `uxb_local_patch_agent.py --patch-file ...` kuru kontrolü `PATCH_CHECK_OK files=1` verdi. Örnek yama uygulanmadı, hedef test dosyasının oluşturulmadığı doğrulandı. Başka kaynaklara model yaması uygulanmadı.

## 8. Tam regresyonun açık sonucu

Tam koşu rapor yolu [TAM_MODEL_20261117.md](UXB_EACH_20261116_KANIT/TAM_MODEL_20261117.md); komut `tests/run_all_model_tests.ps1 -Uxb build/compilers/codex_p12_20261116/uxb.exe -ReportPath doc/tasarim/UXB_EACH_20261116_KANIT/TAM_MODEL_20261117.md`, `UXB_NATIVE_RUNTIME_DIR` yukarıdaki izole std runtime'ın mutlak yoludur. İlk paketin hücre bazlı atomik kaydı `reports/compiler_consolidation/20261117_000932_6430/language.json` içindedir.

İlk 146/146 ara kontrol geçtikten sonra `stable_cells_byref_pointer` AST hücresi **120.094 saniyede TIMEOUT**, exit `-999` oldu; ilk koşuda beklenen `23,23,23` elde edilmedi. MIR yolu da 120.157 saniyede zaman aşımı verdi. Aynı sırada eğitim verisinin dört işçili semantic denetimi çalışıyordu. İlk paket ham sonucu266/268'dir ve korunur. `large_local_frame` iki native'de `20` ile geçti.

Yük azaldıktan sonra **aynı kaynak ve aynı son aday**, AST'de55.922sn ve MIR'de52.484sn içinde `23,23,23` verdi. Tekrar koşucusunda420sn tavan seçilmiş olsa da her iki gerçek süre ilk120sn sınırının altındadır; başarısız değer toleransı veya oracle gevşetilmedi. [Tekrar kanıtı](UXB_EACH_20261116_KANIT/STABLE_SESSIZ_TEKRAR.json). Native aynı stresin programını239.985sn'de derleyip0.109sn'de doğru çalıştırdı. Önceden iki adaya yapılan20sn'lik yalnız-semantic yoklama da lexer/parser'dan sonra semantic aşamasında kalmıştı; yavaşlığın başlığı sırf EACH çalışma zamanı veya yeni GC sızıntısı değildir. Bu yoklama tek başına performans kökünü kesinleştirmez. Tam ilk koşu yeşil sayılmaz; ham iki timeout ve doğru tekrarlar birlikte değerlendirilir. Diğer paketler sürüyor, eski4705/4705 devralınmıyor.

## 9. RAG ve sonraki S030 halkasının güncel teslimi

Bulut veri hazırlığı son aday kimliğiyle bitti: train7.788,valid384;1.314semantic kaynağın1.165'i kabul edildi,149ret corpus dışında; source/response/group overlap0, snapshot stale dosya0. Paket `tekdosyaklsoru/egitim/bulut/egitim_bulut.zip`; SHA256`5428a0b1b0cab63d0319c7c7048d41e9e45997a862510a27a1623e5e230cb8e8`. Mevcut model ağırlığı bu yeni verilerle eğitilmiş sayılmaz.

Vektör arızasının nedeni veri bozulması değil, Anaconda Chroma0.6.3 ile mevcut Chroma1.x DB şema uyuşmazlığıydı. Varolan Python3.12.10/Chroma1.5.9 seçimi, bekçinin `--rag-python`, `UXB_RAG_PYTHON` veya kalıcı `config.chroma_python` ayarıyla yalnız RAG alt işlemine uygulanır. Compiler/source paketleme ortamı değişmez. Bekçi7/7birim testi geçti. Orijinal indexin602.782.112bayt tam yedeği alındı; yalnız kopyada24.363kayıt/768boyut/0.0mesafeli arama ve migration doğrulandı. Kopya testi orijinal altı dosyanın hiçbirini değiştirmedi. Sonra orijinalde gerçek incremental indeksleme başarıyla çalıştı.

Küçük bütçenin bütününü eski Temmuz rehberi tüketmesin diye üç güncel rapor config'de öncelikli sıraya alındı; diğer dosyalar kuyrukta kalır. Bu sıra ve arıza/tekrar sözleşmesi3/3test geçti. Uygulama raporunun11parçası için gerçek Nomic embedding + Chroma query yapıldı; sonuçlar sorgu sırasında diskteki kaynak hash'iyle eşleşti. [Canlı sorgu](UXB_EACH_20261116_KANIT/RAG_CANLI_SORGU.json). Bu kayıt LLM yanıt üretimi veya bütün indeksin güncelliği iddiası değildir; indeks genel durumu **PARTIAL** kalır ve yeni belge revizyonları tekrar sıraya girer.

Sonraki üç kaynaklı S030 inceleme halkası [P13 hazırlık raporunda](UXB_EACH_20261116_KANIT/P13_HAZIRLIK.md): (a) stmtSeq=0/CFG hata geçicisi sınırı, (b) DELETE_OBJECT kullanıcı çağrısı istisna kenarı ve dtor fault sonlandırması, (c) gerçek FFI çağrısı boyunca token/DLL lease'i. Raporda mevcut kod, kısmi kaynak riski ve çalışma kanıtı eksikliği ayrı yazılır. Core CLASS generation/pin, constructor rollback ve web worker bu hazırlıkla bitmiş sayılmaz. Mevcut doğru kod yeniden yoktan yazılmaz; genel S030 ve S135 açık kalır.

## 10. Claude ortak incelemesi — CL-01 ile kabul ölçütünün düzeltilmesi

Claude'un güncel bulut/Wine oturumu artık ortak defter üzerinden doğrulandı. Aynı `1c265061...` Windows EXE hash'iyle Wine AST/MIR/JS sonuçlarını kaydetti; native/WASM ve owner sayaçları bu ikinci ortamda ölçülmedi. Önceki “Claude canlı kanalı doğrulanamadı” satırları daha önceki araştırmanın tarihli sonucudur. Yeni not `ai_koordinasyon/CLAUDE_P11_DOGRULAMA_VE_YENI_BULGULAR_20261117.md` ve ortak defterin17Kasım00:55 bölümündedir.

**Eksik kabul kontrolü:** Önceki pozitif testimde EACH gövdesinin hangi sayıyı ürettiğini sınadım; aynı değerin normal atamada yasal olup olmadığını önce karşılaştırmadım. Bu nedenle bazı örtük daralmaları ve I8 literal sarmasını olumlu oracle'a koymuş oldum. Claude karşılaştırması şunu gösterdi:

```basic
DIM i AS I32
i = 2.75                  ' Mevcut normal atama: explicit cast hatası.
FOR EACH i IN 2.75         ' Eski EACH kapıyı atlayıp kabul ediyordu.
    PRINT i
NEXT
```

Bu hata yalnız “JS de2yazsın” ile kapanmaz. EACH bağlayıcısı normal atamanın mevcut statik denetimini kullanmalıdır. Kaynak öğe yasal değilse aynı tanı backend'den önce üretilir. Ortak notta Mete'nin17Kasım00:47 CL-01 kabulü kayıtlı; kaynak sahibi de bunu mevcut dil kuralının tutarlılık düzeltmesi olarak uygulamaya aldı. Yeni bir örtük dönüşüm standardı verilmedi.

`I8 ←128` normal atamada aralık hatasıdır; `BOOLEAN ←I32` ve `I32 ←F64` açık dönüşüm ister; STRING↔number normal atama kapısı da EACH tarafından atlanmamalı. F32/F64 arası ve izinli widening yine mevcut atama kuralını izler. Skaler liste ve statik ARRAY öğeleri ortak köktür; ARRAY ikinci bağlayıcısı gerçek indis olarak kalır. LIST/DICT/SET ve STRING-değişken özel yollarına bu dar halkada yeni anlam eklenmez.

**Test girdisi düzeltmesi:** Eski `float_bindings` ve `integer_boolean` kaynak/oracle kopyaları `tests/each_typed_20261116/historical_before_cl01` içinde hash'leriyle korunur. Yeni pozitif dosyalarda I32 dönüşümü açık `I32(1.75)`/`I32(-2.75)`, I8 sarması açık `I8(128)`/`I8(255)`, BOOLEAN kaynağı TRUE/FALSE olur. Oracle değerleri değişmedi; kabul edilmesi gereken yol açıkça yazıldı. Örtük eski biçimler Claude'un ret paketine alınacak. `CINT` banker yuvarlaması ile I32 scalar trunc kuralı aynıymış gibi kullanılmadı.

Eski87hücre/80beklenen-çıktı sonucu **1c adayının tarihli davranış ölçümüdür**; hepsi artık geçerli pozitif kaynak programı diye sunulmaz. F64→F64 ve literal STRING kaybının düzeldiği somut sonuçlar korunur; eksik EACH atama kapısı bu sonuçlardan ayrı açık köktür. Eğitim ek notları da bu ayrımı taşımalıdır. Yeni kapı adayı ayrı kimlikte teslim edilecek; sürmekte olan full72koşusunun1cEXE'si değiştirilmeyecek ve eski full sonuçları yeni adaya mal edilmeyecek.

**CL-06:** JS STORE_VAR I64 MAX değerinde yalnız hassasiyet kaybetmekle kalmayıp işareti çevirebiliyor; U64 MAX→0 ile aynı Number→64bit sarma kökü. S077/DON-04/07 altında önceki yaklaşık değer ile yeni yanlış işaret ayrı tutulmalı. Kalıcı tam taşıyıcı hazır olana kadar sessiz yanlış sonuç yerine mevcut hedef-yetenek hata düzeni değerlendirilir; bu rapor yeni BigInt/ABI tasarımını onaylanmış saymaz.

**CL-04:** Aynı1cadayını Windows'ta iç test klasöründen `--out-root ..\out` ile çağırdım: process exit6, `PATHNORMALIZE` satır400 array bounds hatası yeniden üretildi. Kök, `partCount=0` iken FreeBASIC `And`'in `parts(partCount-1)` ifadesini de değerlendirmesi; Claude'un mevcut `AndAlso` kaynak yaması bunu kısa devreyle korur. Kaynak dosyası17Kasım00:09:49'da değişmiş, aday daha önce derlenmişti. Yeni adayda tekrar sınanmadan kapandı denmez. Kanıt [Windows relative-path denemesi](UXB_EACH_20261116_KANIT/CL04_WINDOWS_1C265.json). Kaynak sahibinin alanına paralel yama yazılmadı.


## 11. Aynı adlı iki dizi — doğrulanan eski kök hata

`tests/each_typed_20261116/assignment_scopes/duplicate_arrays_ok.uxb` iki ayrı SUB içerir. Birincide `items(0 TO 1) AS I32`, ikincide `items(2 TO 3) AS F64` tanımlanır. Bunlar aynı isimde olsalar da iki ayrı yerel değişkendir. Beklenen çıktı sırasıyla `10,20,2,1.25,3,2.75` satırlarıdır; ikinci yordamın gerçek indisleri 2 ve 3'tür.

**Gerçekte ne oldu?** Donmuş eski `1c265061…` adayında AST doğru sonuç verdi. MIR, MIR-x64, AST-x64, JS ve WASM önce `10,20` yazıp ikinci yordamda dizi sınır hatası verdi: **1/6 geçti, 5/6 kaldı**. Geri çekilen `6c39f2d3…` ara CL-01 adayında da aynı beş motor aynı biçimde başarısız oldu. Ham kayıtlar `build/cl01_scope_baseline_1c_20261117/results.json` ve `build/cl01_scopes_6c39_20261117/results.json` içindedir. Dolayısıyla sorun yeni gate ile ortaya çıkmış değildir; yeni kapsam testi eski kusuru görünür kılmıştır.

**Neden?** Çalışma zamanı diziyi bulmak ile derleyicinin dizi için sınır/eleman bilgisi bulması ayrı işlemlerdir. Ada göre ilk `items` bildirimini seçen metadata araması, ikinci SUB için de birinci SUB'ın 0..1 sınırını ve I32 eleman bilgisini verebiliyordu. AST etkin çalışma kapsamındaki değişken yuvasını kullandığı için bu örnekte doğru kalıyordu. Sadece semantik ret kapısını düzeltmek yürütmedeki yanlış bildirimi düzeltmez.

**FreeBASIC kaynak çözümü:** Kaynak sahibi ortak `UXBArrayMemoryInfoForDecl` / `UXBArrayMemoryDeclaredTypeForDecl` yardımcılarını ve `MIREachSingleArrayInfo`, `X64TryDetectArrayEachInfo` çağrı yollarını gerçek kapsamda çözülen bildirim düğümüne bağladı. İsim bir arama anahtarı olarak kalabilir; tip, sınır ve adres adımı aynı gerçek bildirime ait olmalıdır. Yakın kapsamdaki skaler/parametre global ARRAY'i gölgeliyorsa global diziye geri düşülmez. Bu paragraf kaynak uygulamasını kaydeder; **nihai adayın altı motor kabulü henüz yoktur**.

Ara `6c39f2d3…` adayı kaynak sahibi tarafından geri çekildi. Bu adayın tamamlanan testleri silinmedi; final kabul yerine kullanılmaz. Yeni yolun diskte bulunması veya zaman damgasının değişmesi yeterli değildir: kaynak sahibi nihai SHA-256'yı yayımladıktan sonra ölçüm yapılacaktır.

## 12. Tam regresyonun yeni bulguları ve koşucu ayrımı

Eski adaydaki 27/72 paket anlık ölçümünde 2.594/2.597 hücre geçti; ayrıca `task_loader_contract` koşucu hatası nedeniyle 0/0'dır ve bu toplama başarı olarak eklenmez. İki hücre önceki AST/MIR timeout'larıdır; üçüncü hücre `declare_siki` içindeki `neg_declare_sinif_icinden` JS örneğidir. Program `7` yazdıktan sonra `NaN cannot be converted to a BigInt` hatası vermiştir. Aynı kaynak diğer beş motorda geçer. Yeni STORE_VAR değişikliğinin nesne başvurusu/temizliğiyle etkileşimi kaynak sahibine iletildi; yeni adayda ayrı regresyon kapısıdır.

Loader hatası ise dil programı sonucu değildir: koşucu, statik C++ runtime ile üretilen minimal pakette de `libstdc++-6.dll` bulunacağını varsayıp dosya hash'inde durdu. Paketleyicinin gerçek PE import kapanışında bu DLL gerekmeyebilir. Test düzeltmesi bu ayrımı korumalı; eksik-export fault testi, gerçekten o export'u ithal eden dinamik runtime paketiyle sınanmalı, gerekli olmayan DLL'yi kopyalayarak veya olumsuz vakayı atlayarak yeşile çevrilmemelidir. İlk ham hata korunur.


### ARRAY öğesinde sayı dönüşümü: ikinci bağımsız eski kusur

`assignment_scopes/array_widening.uxb` normal atamanın izin verdiği I32→F64, F32→F64 ve U8→U32 dönüşümlerini hem FOR hem DO içinde sınar. Donmuş1c sonucu **4/6**: AST, MIR, MIR-x64 ve JS doğru; AST-x64 ve WASM yanlış. Legacy çıktıdaki I32 -1'in `nan`, I32 2'nin `9.8813…e-324` olması, tamsayı bitlerinin F64 sayıymış gibi saklanmasına uyar. F32 1.25/2.75 değerleri `5.27…e-315`/`5.32…e-315`; U8 250/255 ise yanlış işaret genişletme nedeniyle 4294967290/4294967295 olur. WASM aynı F32 değerlerini1/2 yapar, diğer alt örnekleri doğru verir. Ham dosya `build/cl01_array_widen_baseline_1c_20261117/results.json`.

Burada gereken işlem “daha büyük alana aynı bitleri taşı” değildir. Örneğin F32 1.25'in 32-bit IEEE temsilini F64 alanına aynen koymak F64 1.25 üretmez; float dönüşüm talimatı gerekir. Benzer biçimde U8 250, signed I8 -6 değildir; sıfırla genişletilmelidir. Bu fixture yasal widening'i sınar, yeni örtük daralma kuralı önermez. İki motorun kusuru kaynak sahibine iletildi; nihai aday henüz ölçülmedi.

Loader koşucu onarımı eski1c ile **8/8** gerçek kontrol geçti: iki native'de minimal std pozitif, gerçekten gereken DLL'nin kilitlenmesiyle kopyalama hatası, ayrı full/TBB dinamik kapanışta pozitif ve gerçek C++ export bozulmasıyla win32=127 ret. Missing-export vakası atlanmadı. Bu sonuç test altyapısını doğrular; yeni compiler adayının kabulü değildir. İlk FileNotFound ham kaydı ve eski koşucu yedeği `UXB_EACH_20261116_KANIT/loader_onarim` altında korunur.

Bekçi17Kasım02:04'te mevcut araçla sürekli çalışacak biçimde başlatıldı:300sn aralık,16chunk bütçe,180sn kaynak sessizliği. Şu aşamada compiler parametresi verilmedi; final kaynak/aday doğrulanmadan otomatik semantic corpus yenilemesi yapmaz. Kaynak haritası ve incremental RAG kuyruğu güncellenir; eski cloud snapshot'ın stale dosyaları durum dosyasında açıkça görünür. PID ve heartbeat `reports/knowledge_watch/state.json` içindedir. Tekrar oturum açılışında kendiliğinden başlayacak bir görev kurulmuş sayılmaz.


`source_shadow.uxb` bu kökün ters yönünü sınar: global `items` dizisi varken parametre veya yerel skaler de `items` adını taşır. Doğru çıktı `7,7,9,9,100,200` olmalıdır; yakın kapsamda görünen skaler, tek öğelik kaynaktır. Eski1c'de AST doğru; MIR/MIR-x64 global100,200'ü yanlışlıkla dört kez dolaşır. Legacy doğru ilk skalerin arkasından ilgisiz bellek değerleri okur; JS açık “array target is not an array”, WASM `UXB_WASM_ARRAY_MISSING:7` verir. Sonuç1/6, ham `build/cl01_source_shadow_baseline_1c_20261117/results.json`. Kaynak sahibi yeni scope-first algılayıcıyı bu testle de doğrulayacak.

Ret ölçümü için `tests/each_typed_20261116/run_assignment_rejections.py` eklendi; mevcut six-engine koşucusunun süreç/süre/hash yardımcılarını kullanır. Sadece nonzero exit yeterli değildir: beklenen mesaj, beklenen katman ve AST ile aynı JSON code/layer/message gerekir. Eski NOTTEXT+arity protokolü18/18 bu biçimde geçti (`build/cl01_diag_protocol_fixed_1c_20261117/results.json`). İlk araç yoklamasında arity hataları için yanlışlıkla semantic katmanını şart koşmuştum; arity mevcut parser sorumluluğudur. Manifestte bu iki vaka parser olarak düzeltildi, ilk ham6/18 kaydı korundu. Bu bir compiler düzeltmesi değildir. NOTTEXT semantic JSON'u kaynak satırını hâlâ0/known=false bildirir; ret eşliği geçti diye konum tanısı tamamlandı sayılmaz.


## 13. İki yeni adayın karşılaştırması ve sıradaki dar düzeltme

İlk `1F2287` adayının bütün odak sonuçları ve alt vaka tabloları [ilk aday raporunda](UXB_EACH_20261116_KANIT/CL01_ODAK_1F2287_SONUCU.md), ikinci EC001D ölçümleri [ikinci aday manifestinde](UXB_EACH_20261116_KANIT/CL01_ODAK_EC001D_MANIFESTI.json). Her rapor EXE, test kaynağı, runtime DLL/import library ve ham çıktı kimliklerini ayrı taşır.

| Grup | İlk `1F2287` | İkinci `EC001D` | Açıklama |
|---|---:|---:|---|
| ARRAY kapsam ve izinli dönüşümler |28/30|30/30|Aynı adlı diziler, PARAM/yerel skaler gölgelemesi, gerçek indis ve signed/float widening altı motorda doğru.|
| Sıradan/EACH STRING constructor |İki minimal sem programı ret|11/12|EACH altı motorda doğru; sıradan concat yalnız WASM'da açık hata.|
| STRING owner/byte ömrü |6/9|9/9|RETURN+FINALLY ve capture failure artık kaynak değiştirmeden çalışıyor; bütün dokuz hücre 0 owner / 0 byte farkı.|
| Ortak JSON ret kapısı |78/78|78/78|Geçersiz atama/CONST/arity doğru katmanda, aynı code/layer/message ile ret.|
| Eski davranış tabanı |43/48|43/48|Aynı beş LIST/DICT destek/host açığı.|
| Tipli scalar paket |28/30|28/30|Aynı JS geniş tamsayı ve WASM i32 literal açıkları.|

Yeni STRING örneği `STRING(16,65)` ile 16 adet A üretir; `+CHR(0)` eklenince uzunluk 17 ve son karakter kodu 0 olmalıdır. İlk aday sıradan initializer'ı da OBJECT→STRING sanıyordu; eksik built-in imzası ortak registry'de düzeltildi. İkinci aday semantic aşamayı geçiyor, fakat WASM `WASM text operator requires two strings` ile build reddi veriyor. Kaynak sahibi kökü ayrıca saptadı: generic MIR CALL sonucu yalnız kullanıcı rutini ve bazı sabit numeric adlardan tip alıyor; kayıtlı STRING/CHR built-in sonuç tipi metadata'ya taşınmıyor. Son kaynak, dolu library/FFI/kullanıcı dönüşünü koruyup yalnız boş sonuçta ortak builtin registry'ye başvuruyor. Bağımsız salt kaynak incelemesi bu sırayı ve MIR canonical type normalleştirmesini doğruladı; **üçüncü adayda çalışma kabulü henüz yok**.

`return_finally` örneğinde son baytı NUL olan 4.097 baytlık metin döner; FINALLY içinde 300 geçici metin üretilir. İkinci aday iki native motorda uzunluk 4.097, son karakter kodu 0, sonrasında sahiplik ve bayt farkı0 verdi. Capture failure'da FOR gövdesi 0 kez, DO gövdesi 1 kez çalıştı; THROW sonrası fark 0/0. Sayaç production owned STRING kayıtlarını ölçer; bu sonuç bütün heap/CLASS/FFI yaşam sürelerinin veya genel GC'nin kapandığı anlamına gelmez. P13'teki dtor fault/liveness/FFI lease alt kökleri açıktır.

Bilgi tarafında üç güncel rapor açık whitelist ile bulut corpus hazırlayıcısına bağlandı: bu ana rapor, P13 hazırlığı ve CL01 ortak uygulama notu. İzole 5/5 test ve gerçek belgelerin 35 bölümlük salt okunur ön izlemesi geçti. Bunlar `tarihli_proje_bilgisi`, source=current/runtime=not_claimed olarak alınır; raporda geçmiş PASS yazması yeni program kabulü yapılmaz. Eski 87 hücre JSONL'si kendiliğinden pozitif program corpusuna katılmaz. Asıl semantic corpus bu araç değişikliğinden sonra henüz yenilenmedi, model ağırlıkları eğitilmedi.

Bekçi halen sürekli çalışıyor. Kaynak düzenlenirken haritayı tekrar tekrar üretmemesi için tamamlanmış idle aşamasında yalnız kendi süreci değiştirilerek 600 sn kaynak sessizliği, 300 sn aralık, 16 chunk bütçe seçildi; compiler parametresi henüz verilmedi. Yeni PID 32344, güncel heartbeat `reports/knowledge_watch/state.json` içindedir. Son RAG turu ana raporun 19/19 parçasını o andaki hash'le tamamladı; sonradan değişen rapor tekrar kuyruğa girer. Genel indeks PARTIAL; bulut snapshot'ın stale dosyaları açıkça listelenir. Kurulu eski model yeni corpusla eğitilmiş sayılmaz.


## 14. Son D6ACF1 adayının dar kabulü ve tam regresyona geçiş

EXE SHA256: `d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d`. [Odak manifesti](UXB_EACH_20261116_KANIT/CL01_ODAK_D6ACF1_MANIFESTI.json), yeni kökler51/51 ve daha geniş pozitif program hücreleri122/129 sonucunu ayrı verir. JSON ret78/78 olumlu özellik desteği sayılmaz. Kaynak sahibinin yayımlamasından sonra1.195dosya hash snapshot'ı alındı; fingerprint `93ce5739ed8d76d2d25654e820805bd1f864f07a04057a0caf2b9f606646c17b`, test öncesi ve full başlatmadan önce yeniden aynı bulundu. Bu snapshot compiler başlatılmadan önce alınmış gibi sunulmaz; EXE kimliği ayrıca sabittir.11stagedDLL, seçili std/probe DLL ve import library, test kaynakları ve ham sonuç dosyaları manifestte ayrı hash'lenir.

Şu eski kökler son adayda giderildi: EACH'in normal atama kapısını atlaması; global/yerel/PARAM/CONST çözümleme farkları; aynı adlı dizilerin tip/sınır karışması; legacy signed/float dizi öğesi bağlaması; MIR ARRAY öğe tipi kaybı; var olan STRING fonksiyonunun eksik dönüş tipi kaydı; registry'deki built-in sonucunun generic MIR CALL'a taşınmaması. Son iki adım yeni fonksiyon/tip eklemez, mevcut fonksiyonun bilinen tipini ortak kayıttan yürütme katmanına taşır. Önceki adayların kusurları ve ilk hatalı oracle'lar tarihleriyle korunur.

Kod konumları: `src/semantic/semantic_step3_gate.fbs` (ortak atama/kapsam kapısı), `src/common/array_memory_ref.fbs` (bildirime bağlı bilgi), `src/semantic/iterator_lowering.fbs` (MIR ARRAY sınır ve öğe tipi), `src/codegen/x64/code_generator.fbs` ve `stmt_emitters/x64_codegen_indexed_access.fbs` (legacy adres/typed öğe), `src/type_binding/type_builtin_registry.fbs` (STRING dönüşü), `src/semantic/mir_lower_expr.fbs` (CALL metadata). P11 typed interpreter ve P12 scalar snapshot/ordinal/sahiplik değişiklikleri önceki bölümlerde kayıtlıdır. Üretim kaynağı/tek compiler derlemesi kaynak sahibi Codex'te kaldı; test sohbeti aynı kaynaklara paralel yama yazmadı.

**Eski full durumu:** Başlangıçta37paket görülmüştü; durdurma kimliği alınana kadar task_sync112/112, routine_scope16/16 ve exceptions_cross20/20 tamamlandı. Son orijinal progress esas alındı: **40/72 paket,3380/3383 ölçülen hücre**, ayrıca loader0/0 koşucu hatası. Uxgsl paketi tamamlanmadan durduruldu. `CANCELLED_SUPERSEDED`; tamamlandı veya yeni compiler yeşil diye yazılmaz. Master PID28368 ve kendi çocuk ağacı executable path/commandline ile doğrulandı. İlk taskkill nonzero, o sırada kapanan çocuklar için hata bildirdi; ayrıca master ve bütün bilinen çocukların yokluğu tekrar doğrulandı. Hiçbir dosya silinmesi istenmedi. Orijinal progress/loglar değişmeden, durum ve süreç kimliği yan dosyalarda korunur. [Eski kısmi rapor](UXB_EACH_20261116_KANIT/TAM_MODEL_20261117.md).

**Yeni full durumu:** Ortak açık kararla eski süreçlerin kapandığı doğrulanınca yalnız D6ACF1 için mevcut `run_all_model_tests.ps1`72paketi başlatıldı. Yeni master PID30404, başlangıç17Kasım02:58:03. [Başlatma kimliği](UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_BASLATMA_MANIFESTI.json), [yeni çalışma raporu](UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_20261117.md). İki full koşu çakışmaz. İlk ağır consolidation bitene kadar bulut semantic corpus hazırlığı başlatılmaz; sonra tek işçiyle yürütülecek. Bütün72bitmeden tam regresyon sonucu veya genel kapanış yoktur.

207tarihli odak hücresi `EGITIM_CL01_D6ACF1_CANLI_KANIT.jsonl` ile eğitim değişiklik notlarına aynı hash'le yazıldı; olumlu yürütme, beklenen ret ve açık hata ayrı durumdur. Bu dosya model ağırlık eğitimi değildir ve otomatik yasal program corpusuna katılmaz. Üç whitelist proje belgesi yeni cloud hazırlamasında tarihli kaynak olarak alınacaktır. Son kaynak haritası aynı1.195dosya fingerprint'ine ulaştı; global RAG hâlâPARTIAL.


### 14.1 Son MIR düzeltmesinin gerçek FreeBASIC karşılığı

`src/semantic/mir_lower_expr.fbs` içindeki çağrı sonucunda şu sıra korunur:

```freebasic
If callResultType = "" Then MIRFindFunctionReturnType ps, callName, callResultType
If callResultType = "" Then UXBStep3BuiltinReturnType(callName, callResultType)
```

İlk satır kullanıcı fonksiyonunun bildirilmiş dönüşünü bulur. Önceki library/FFI yolu veya bu satır tipi zaten doldurduysa ikinci satır onu değiştirmez. Sonuç hâlâ boşsa ikinci satır ortak built-in tablosuna bakar: STRING ve CHR için STRING sonucunu MIR'e taşır. Sonraki eski numeric fallback de korunur. Böylece ön yüzün metin olarak bildiği değer, WASM'a giderken tipsiz bir sayı gibi ele alınmaz. Bu seçim derleme aşamasındadır; programın döngü zamanına yeni bir tarama eklenmez.

Somut uXBasic örneği:

```basic
DIM text AS STRING = STRING(16, 65) + CHR(0)
PRINT LEN(text)                '17: sıfır baytı da verinin parçasıdır.
PRINT ASC(MID(text, 17, 1))    '0
```

Eski sıradan initializer önce OBJECT→STRING statik reddine takılıyordu. STRING imzası eklenince bu engel kalktı, fakat ikinci adayın WASM yolu hâlâ “iki metin gerekir” hatası verdi. Yukarıdaki MIR metadata aktarımıyla üçüncü adayda aynı kaynak altı motorda doğru çalıştı. Test kaynağını cast ile gizlemedik; eksik ortak bilgiyi tamamladık. Ham12/12 sonuç `build/cl01_third_strings_d6acf1_20261117/results.json` içindedir.


### 14.2 Ret eşliği ile tanının bütünlüğü aynı kabul değildir

78/78 ölçümü, altı frontend'in aynı **sidecar JSON** kod/katman/mesajla doğru reddi verdiğini gösterir. Terminaldeki eski JSON yolu ve kaynak konumu ayrıca incelendi; bütün tanı standardı tamamlandı denmez. [Kaynak izi ve gerçek D6 örnekleri](UXB_EACH_20261116_KANIT/JSON_KONUM_IZI.md).

- 66 semantic hücre gerçek kaynak satırını0/known=false bildirir; AST'de span vardır, fakat gate→orchestrator→CLI zinciri yalnız hata metnini taşıdığı için builder'a ulaşmaz. Exporter elindeki0'ı dürüstçe yazar; uydurma satırla kapatılmamalı.
- 24 semantic hücrenin terminal JSON'u `E.0210/layer=AST` diye yanlış sınıflanır. Kaynak `error_system_adim45.fbs` içindeki alt dize araması, `explicit cast` ifadesinin `cast` sözcüğündeki `ast` parçasına takılır. Sidecar aynı hatayı semantic diye doğru etiketler. Bu yalnız eski/yeni kod adının farklılığı değildir; katman yanlış seçilir.
- 12 CONST hücresinde özel `UXB_CONST_ASSIGNMENT` korunur; diğer 54 semantic hücre genel `UXB_SEMANTIC_FAILED` kullanır. Parser arity 12 hücre bilinen konum bildirir. Ancak bu12parser hücresinin asıl terminal JSON'u da yanlış `CLI` katmanındadır: `argument(s)` içindeki `arg`, parser kontrolünden önce CLI sınıfına eşleşir. Her stdout'taki ikinci JSON rapor adresi bildirimidir; yeni ret hücresi sayılmaz. Kesin asıl tanı katman hatası **24/66semantic +12/12parser =36/78** hücredir. Kod alias, büyük/küçük harf veya `legacy` faz farkı kusur diye sayılmadı.

Bu paragraf D6 ölçümünün tarihli sınırıdır: bu iki tanı kökü D6 üretim kaynağında kapatılmamıştı. Sonraki ayrı adayın ölçülmüş düzeltmesi §15'tedir. Error mesajı metninden sahte span çıkarma veya yeni dil kuralı kullanılmadı. Genel S030/S135 açık kalır.

## 15. D6 sonrası tanı katmanı ve kaynak konumu düzeltmesi

Kaynak sahibi üretim kodu ve tek derlemeyi, bu sohbet tek test yürütücüsü olarak aynı 13 hatalı kaynak × 6 motor yolunu ele aldı. Başka olumlu paket veya tam 72 koşu eklenmedi.

| Aday | Ret mesajı/katmanı | Terminal + gerçek kaynak kabulü | Sonuç |
|---|---:|---:|---|
| D6 korunmuş hamları | 78/78 sidecar | 0/78 yeni sıkı kapıda, yeniden compiler çalıştırılmadı | Tarihli bilinen kusurlar |
| 00e5b9 | 78/78 | 72/78 | Kabul edilmedi; altı NOTTEXT kaynak konumu eksik |
| 889360 | 78/78 | 78/78 | Yalnız ölçülen tanı alt kapsamı doğrulandı |

Son EXE SHA256 `889360ed66499a5fb5f150582b311f7e13f298e3438c2c95d8535ad0a197ecba`. V2 build manifest SHA256 `ea989c129d64c0f3413c34d4003a3b11841ff479d0533602a20e1d172ddbfef2`. Ölçüm sonunda 17 artifact kimliği, V2 manifest, oracle ve denetleyici değişmedi. 1219 kaynak ve önceki kayıttaki 9 derleme/aracı girdisi yeniden kontrol edildi: fark sıfır. 78 yan JSON dosyasının hash'leri son kanıtta kayıtlıdır.

Örnek: `PRINT FALSE ANDALSO CINT("5")` statik tip hatası olmayı sürdürür. Eski 0:0 konumu yerine altı motor yolunda aynı semantic tanı, gerçek 1. satır 21. sütun, uzunluk 4 verilir. FreeBASIC'teki `Step3ValidateExpressionsCore`, hata metniyle beraber gerçek ifade düğümü `i` bilgisini `UXBSemanticDiagnostic` kaydına geçirir. Main aynı kaydı terminal ve yan JSON için kullanır. Parser rapor adreslerinin 12 ek bildirimi INFO olur; yeni hata sayılmaz.

54 semantik hücrede genel `UXB_SEMANTIC_FAILED` kodu sürmektedir; daha özgül hata nedenleri ayrı açık konudur. Yedi önceki LIST/DICT ve geniş tamsayı web açığı, P13/S030 ve genel S135 bu tanı ölçümüyle kapanmadı. Önceki başarısız aday/hamlar korundu; oracle gevşetilmedi.

[Tanı raporu ve gerçek FreeBASIC bölümü](UXB_EACH_20261116_KANIT/DIAG_JSON_KANIT_20261117.md) · [78/78 sıkı kabul](UXB_EACH_20261116_KANIT/DIAG_889360_TERMINAL_KONUM_KABUL.json) · [son kimlik ve 78 yan JSON hash kanıtı](UXB_EACH_20261116_KANIT/DIAG_889360_BITIS_DOGRULAMA.json).
