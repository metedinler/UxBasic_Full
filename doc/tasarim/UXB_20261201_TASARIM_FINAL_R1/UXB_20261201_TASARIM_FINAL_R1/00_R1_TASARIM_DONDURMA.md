# uXBasic — DESIGN-FROZEN R1

**Tarih:** 1 Aralık 2026  
**Temel:** 30 Kasım 2026 DESIGN-FROZEN (D30 ve F30)  
**Revizyon:** R1 — kullanıcının açık META ve hedef eşliği onayının işlenmesi  
**Durum:** Hedef tasarım dondurulmuştur; uygulama ve test devam edecektir.

Bu revizyon yeni bir genel tasarım turu değildir. Kullanıcının 1 Aralıkta ortak PP/META sistemini ve 37 ileri META komutunu kabul etmesi, diğer tasarım ilkelerinin, CLI ve motor hedeflerinin sözleşmeye eklenmesini istemesi üzerine yapılan sınırlı bir eklemedir. `TEMEL_20261130/` altındaki on dosya değişmeden korunmuştur. Eski kararları bir daha yeniden tasarlamak veya kapsam dışına çıkarmak için yetki vermez.

## 1. Normatif okuma sırası

1. Bu dosyanın R1 hükümleri, `01_META_INLINE_ATTR_SOZLESMESI.md` ve `06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` (yalnız belirtilen kapsamda değişiklik).
2. `TEMEL_20261130/00_TASARIM_DONDURMA_VE_SON_KARAR.md` — F30 düzeltmeleri.
3. `TEMEL_20261130/01_KARAR_SOZLESMESI_D30.md` — D30-00…31.
4. Bunlarla çelişmeyen özgün kabul edilmiş karar ve ayrıntılı hedef tasarımlar; 124 PP/37 META için özgün Ekim kataloğu ve imalat planı.
5. Kaynak/test belgeleri, uygulamanın kanıtıdır; tarihsel bir yanlışlık kendiliğinden dil kararı olmaz.

R1 ile revize edilen kısa/korunan kararlar iki ayrı dosyadadır; numaraları korunmuştur. 96/64 aidiyet kaydı silinmiş gibi numaralar yeniden sıralanmaz. Orijinaller `TARIHSEL/` klasöründe bulunur. R1 hükümleriyle çelişmeyen bütün önceki kararlar yürürlükte kalır. Kullanıcının yeni açık bir kararı bundan sonra yine tarihli sürüm ekinde işlenir.

## 2. R1 karar kayıtları

| ID | Bağlayıcı hedef hüküm | Önceki dayanak / etkisi |
|---|---|---|
| R1-01 | 124 ortak PP + 37 ileri META başlığının tamamı hedef kapsamdır; mevcut işleyiciler paylaşılır, bağımsız PP kopyası yazılmaz. A/B ve CLI PP seçicileri geri gelmez. | F30-02/03, D30-31, 20–25 Ekim belgeleri, 1 Aralık kullanıcı onayı |
| R1-02 | `REM %%ATTR` ve `REM %%MIR` açık meta girişleridir; prefix kayıt bir uygun bildirime/öğeye bir kez bağlanır, kapsam içinde tüketilir. Yeni `END ATTR` yoktur. | 129/84 düzeltmesi; Ekim planı §4, 5, 17, 23 |
| R1-03 | Normal `INLINE ... END INLINE` ham x64 kod bloğudur; `REM %%MIR INLINE` yordamın derleme optimizasyon politikasıdır. İkisi farklı semantik, aynı adlı bağlamsal sözcüktür. Mevcut ham INLINE değişmez; gerçek inliner yoksa tanı. | Kaynak `parser_stmt_basic.fbs:55–115`, `inline_backend.fbs:65–127,183–255`; META §5 |
| R1-04 | AST/AST_TYPED/MIR sorguları değişmez, revizyonlu ve tipli görüntülerdir. Kaynak üretimi normal frontend'den, IR dönüşümü staged transaction ve kanonik doğrulamadan geçer. | D30-31, özgün §18–23 |
| R1-05 | 096/064 altı sayısal servis biçimi uXm aidiyet kaydıdır; uXBasic çekirdek hedefi değildir. Başka `@` bağlamlarını yasaklamaz; SERVICE veya yeni uXm API eklenmez. | Kullanıcının sağladığı tarihsel aidiyet incelemesi ve önceki sorgulama |
| R1-06 | AST, MIR, AST-x64, MIR-x64, JS, WAT/WASM altı ürün yolu korunur. WAT metin ve WASM binary aynı hedef ailesidir, ikisi de doğrulanır. | F30-01, S-409, Kısa 131–136 |
| R1-07 | Taşınabilir dil davranışları bütün altı yolda uygulanacaktır. Native/host kısıtlı işlerde önce uygun ortak runtime, provider, ABI bridge veya kanıtlanmış emülasyon; imkânsız veya yetkisiz işte açıklayıcı ret. Ret olumlu destek değildir. | F30-01/03/09/10, D30-17/18/21, kullanıcı isteği |
| R1-08 | CLI, IDE ve çalışma zamanı ayarları tek gerçek registry/route/policy kaydına bağlıdır; kaynak koddan çıkarılmış CLI envanteri kapsamdır, removed adlar canlandırılmaz. Eski yardım metniyle registry farkı onarım işidir. | D30-21, CLI registry 172 kayıt, CLI route, S-666 |
| R1-09 | Derleme zamanı ile program çalışma zamanı ayarları, görev ve recursion limitleri, native ve sanal bellek alanı ayrı; varsayılan genel 40.000 sınırı yok; 255 etkin iç içe kullanıcı rutin çağrısı korunur. | Kısa 17/43/44/74–89, D30/F30, CLI help |
| R1-10 | Tip, parser, semantic, AST/MIR, emitter, runtime, library provider, CLI ve test kayıtları birbiriyle izlenebilir; aynı adın farklı rolü ayrı kabul testi taşır. Tek mekanik surface sayımı public dil sayısı değildir. | Kısa 130–142, S-034, D30-21/28 |
| R1-11 | 30 Kasım matrisi ve geçmiş test statüleri kanıt izi olarak saklanır; yeni PASS yalnız aynı compiler/runtime/host/profile hash'inde gerçek testle verilir. Altı hedefin aynı yanlış sonucu üretmesi geçerli kabul değildir. | D30-28, N02/N12, META COMPARE_TARGETS |
| R1-12 | P0–P8 ve META M0–M10 imalat sırası korunur; R1 yeni yol haritası değildir. Açık kod işini yeni özellik tasarımı sayma. Bilinmeyen ayrıntı için mevcut doğru sözleşmeyi koru; çelişki/güvenlik/ABI engeli dışında tasarımı yeniden açma. | F30 dondurma, kullanıcı 30 Kasım/1 Aralık onayı |

## 3. Değişen ve değişmeyenler

- D30-31'in selector migration/no-op ifadesi yerine F30-02 zaten geçerliydi; R1 bunu yeniden teyit eder.
- Tarihsel `REM @[...]` için bağımsız işlev sözleşmesi doğrulanamadı. R1 yeni kod üretiminde doğrulanmış `REM %%ATTR` biçimini normatif alır; mevcut bağımsız bir `REM @[...]` uygulaması ileride kanıtlanırsa aidiyeti ve semantiği incelenir. İkinci parser, otomatik alias veya geri uyumluluk adına hayali uygulama yapılmaz.
- 37 başlık artık kullanıcı tarafından açıkça kabul edilmiş hedef kapsamdır. Özgün JSON'daki `PLAN-NOT-IMPLEMENTED` bir uygulama durumu olup kullanıcı onayıyla `IMPLEMENTED` yapılmaz.
- `FOR EACH` tam sığ snapshot, `FOR EACH STATIC` programcı garantisiyle kopyasız, `DO EACH` canlı. Ham bellek sorumluluğu programcıda. `CHECK ... END CHECK`, TipN K-E, BIGI, ^ XOR/** kuvvet, 255 recursion, paylaşılan G, DECLARE isteğe bağlı, S-146 Model D ve eski altı ürün yolu korunur.
- Yeni runtime sayı tipi, yeni motor, yeni bağımsız PP/AST/MIR/META sistemi veya uXm servis çağrısı eklenmez. `I128/U128` ve `F32N…F128N` eklenmez.

## 4. Paket içeriği ve uygulama kullanımı

| Dosya | Amaç |
|---|---|
| `01_META_INLINE_ATTR_SOZLESMESI.md` | Fazlar, tek handler, ATTR bağlama, INLINE ayrımı, sorgu ve işlem güvenliği, örnek ve test |
| `02_META_161_KOMUT_KATALOGU.md` | 124 PP ve 37 META özgün syntax/etki/kapsam kayıtları |
| `03_CLI_TAM_ENVANTER.md` | 172 kaynak seçeneği, gerçek route tablosu, mevcut ve hedef ayrımı |
| `04_MOTOR_TAM_YUZEY_MATRISI.md` ve `.tsv` | Her envanter öğesi için geçmiş durum ve altı hedefte gerekli destek yolu |
| `05_KUTUPHANE_HEDEF_MATRISI.tsv` | 2.505 kaynak deklarasyonu; provider/ABI kabul yükümlülüğü |
| `06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` | CLI, native/web host, runtime seçenekleri, aktarılabilirlik, kabul kapıları |
| `07_UYGULAMA_KAPANIS_EMIRLERI.md` | Mevcut P/M/S kuyruklarına bağlanmış uygulama emirleri; yeni plan değil |
| `UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md` ve `UXBASIC_KORUNAN_KARARLAR_20261201_R1.md` | Numara korunarak aidiyet ve META düzeltmeleri |
| `TEMEL_20261130/` | Önceki tam dondurma paketi, byte düzeyinde değiştirilmeden |
| `KAYNAK/`, `KAYNAK_MATRISLERI/`, `TARIHSEL/` | Özgün kaynak belgeleri ve eski statik matrisler |

## 5. İnceleme ve kabul sınırı

30 Kasım kaynak arşivleri ile dondurma ZIP'i tekrar açıldı. Registry, lexer, parser-dispatch, builtin, tip ve CLI kayıtları ile tarihsel hedef matrisi mekanik olarak karşılaştırıldı. Kütüphane deklarasyonları önceki statik kaynak indeksinden alındı. Bu revizyon bir kaynak kod yaması, derleme veya gerçek altı motor testi değildir. 487 ad/biçimden oluşan ilk birleştirilmiş matris, public API sayısı değil, bilinen kayıtlar ile açık hedeflerin birleşimidir. Çok rollü öğeler için ayrıca kullanım biçimi testleri zorunludur; her olası overload/FFI kombinasyonu test edilmiş değildir. 715 S kaydının tek tek yeniden kapanışı bu çalışmanın konusu değildir. META ileri sistemlerinin ve provider'ların uygulanmış olduğunu iddia etmez. Fiziksel bilgisayardaki çalışma ağacına erişilmedi, orada değişiklik yapılmadı.

**TASARIM DURUMU: DESIGN-FROZEN R1 — 01.12.2026.** Tasarım kapsamı kapanmıştır. İmalat ve ölçülebilir kabul işi açıktır.
