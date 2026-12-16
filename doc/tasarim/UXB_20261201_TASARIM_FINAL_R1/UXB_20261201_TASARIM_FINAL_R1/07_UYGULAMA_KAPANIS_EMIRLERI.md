# R1 — Uygulayıcıya bağlayıcı kapatma emirleri

**Amaç:** Yeni tasarım veya yeni numaralı yol haritası üretmeden, mevcut P0–P8/M0–M10 ve S kuyruğuna R1 kapsamını bağlamak. Önce güncel kaynak kontrolü, sonra en küçük gerekli değişiklik, sonra gerçek test. Bir özellik halihazırda uygulanmışsa yeniden yazma.

| Mevcut kapı | Ek R1 işi | Kabul kanıtı |
|---|---|---|
| P0 / M0 | 124+37 katalog, CLI registry, kaynak yüzeyi, karar aidiyeti; feature/role/signature kimliği | R1 karar eşlemesi, gerçek envanter, A/B removed, 96/64 ayrı |
| P1 / S-030 | META generator/runtime owner ile mevcut hata/cleanup düzenini bağla | Oluşturma, başarısızlık, iptal, RETURN/BREAK, teardown, suppressed error |
| P2 / S-031/S-034 | Ortak iterator ve mandatory MIR verifier, TypeRef/identity | SNAPSHOT/STATIC/LIVE, opcode role/type/CFG/ABI, negatif test |
| P3 | Normal/TipN, BIGI, CHECK, PTR/REF, OOP ve kütüphane sağlayıcısı | Altı motor + oracle; native/web host ve gerçek ABI ayrımı |
| P4 / M1 | 124 PP handler ve A/B tamamen kaldırma | Ham PP komutları gerçek pozitif/negatif etki, block scanner |
| P4 / M2 | MetaSession ve ortak command dispatcher; META rutinleri, PP_RUN | 124 ortak yönerge, açık bloklar, izole session, scope/dependency |
| P4 / M3 | ATTR/MIR bağlama; AST, AST_TYPED, MIR sorgu tipleri | R1-M03…M11; gerçek sembol kimliği, doğru origin, no-op politika ret |
| P4 / M4 | GENERATE, DERIVE, EMIT_SOURCE/UNIT/ARTIFACT | Üretilmiş gerçek kod ve artifact, normal frontend ve semantic |
| P4 / M5 | TRACE/EXPLAIN, source origin, dependency/cache | Değişiklikle invalidate; eski hash sonucu PASS değil |
| P4 / M6 | STAGE/CHECK/COMMIT ve pass manager | Geçerli işlem yeni revision; geçersiz rollback; MIR verifier zorunlu |
| P4 / M7 | REGISTER_CHECK, RUN_CHECK, COMPARE_TARGETS | Altı motorun gerçek sonucu, bağımsız oracle, capability profili |
| P4 / M8 | PROPOSE_PATCH, BOOTSTRAP_CHECK | Yama dosyası ve bağımsız gerçek compiler build/test; canlı kaynak otomatik mutasyon yok |
| P4 / M9 | META politikalarının gerçek tüketicileri | Native, AST, MIR ve web için uygulanabilir politikalar; ham INLINE ayrı |
| P4 / M10 | IDE/CLI, kılavuz, regressions | 161 başlığın her biri tanımlı etki ve kabul testi; 172 CLI kaydı route/removed doğrulaması |
| P5–P8 | D30/F30 ileri dil sistemleri, aynı ortak altyapı | OPTION/RESULT/MATCH, GENERIC, STREAM, TASKSCOPE, TABLE/OBSERVABLE/EFFECTS önceki kabul kapıları |

## İşleyiş emri

- `src/`, `lib/`, `libs/`, `libsx/`, `include/`, `runtime/` ve ilgili manifestlerden gerçek sağlayıcıları bul. Bir katalog satırına göre implementation uydurma. Mevcut LIBTYPE, iterator, memory, runtime ve registry hizmetlerini yeniden kullan.
- 04 tablo E/R/H/A/P/N/C kodlarını test planına çevir. Her çok anlamlı sözcük, operand genişliği ve overload için ayrı test. 05 kütüphane tablosundaki P, belirli API için provider/ABI yükümlülüğüdür; bütün DLL fonksiyonlarının browserda native olarak çalışması gerektiği anlamına gelmez.
- Kaynak komutu ile compiler direktifi ayrımına dikkat et. META, compile-time AST/MIR görüntüsünü sorgular; runtime program kendiliğinden compiler belleğine erişmez. Ham PTR sorumluluğu kuralı değişmez.
- `INLINE ... END INLINE` ve `REM %%MIR INLINE` için ortak sözcük değil iki ayrı kanal ve semantik. Native assembly'yi `MIR INLINE` politikası olarak parse etme. `ATTR TEST` sonrasındaki uygun düğüm bir kez bağlanır; `END ATTR` ekleme.
- Yeni kaynak üretiminde AST ve MIR, eski snapshot/transaction ve tanı kökeni güncellenir. S-034 kapısını geçmeyen IR hiçbir yürütme yoluna verilmez.
- Native, JS Node, browser, WAT/WASM host profilleri aynı fiziki platform kabul edilmez. WAT metin başarısı, WASM gerçek yürütüm başarısı değildir. JS Number ve wasm i64/BigInt dönüşümleri, F80/F128 ve BIGI hassasiyeti, gerçek task/worker ve pointer kökeni test edilir.
- Test sonuçlarını `source_sha256`, compiler/runtime/ABI/target/host/provider hash'i, komut ve actual exit ile kaydet. Sonuç `UNVERIFIED` ise kapanış verme. Unsupported negatif test olumlu uygulama testi yerine geçmez.
- Dondurulmuş tasarımı yalnız kullanıcı yeni karar verir, önceki K ile somut çelişki gösterilir veya tasarım kaynaklı giderilemeyen doğruluk/güvenlik/ABI engeli kanıtlanırsa yeniden aç. Diğer her durum mevcut imalat işidir.

## Kapanış örnekleri

| İş | Olumlu test | Negatif test |
|---|---|---|
| ATTR | FOREACH ile iki TEST, bir işaretsiz rutin | dangling/yanlış target, overload çakışması |
| PP/META paylaşımı | Aynı EVAL/FOREACH handler iki bağlamda | Yanlış phase/etki, A/B removed |
| INLINE | Native assembly bağımsız, normal rutin inline | eksik policy, ham asm web target, gerçek inliner yok |
| CLI | Tüm registry route ve artifact, IDE eşliği | removed/yanlış arg, eski PASS raporu temizliği |
| Runtime | `--max-steps 0`, 1..1024 worker, VIRTUAL reinit | Adım aşımı, worker 0/1025, disk/owner başarısızlığı |
| Matematik | I64/U64 2^53 üstü, TipN sentinel, CINT/FIX/ROUND | taşma, NaN→integer, VAL parse hatası |
| Web provider | Node ve browser ayrı pozitif host capability | DLL/ham OS adresi/yetkisiz dosya ve shell yoksa ret |
| WASM | WAT valid, binary emit ve gerçek host run | yanlış import imzası, unsupported feature, memory range |
| Kütüphane | Gerçek imza ve çağrı, precision, owner ve cleanup | Provider yok, yanlış ABI, yanlış version, çağrı hatası |

**TASARIM BİTTİ.** Bu dosya yeni bir özellik talep etmiyor. Hedef kapsamı tamamlamaya ve kanıtlamaya yönelik iş emirleridir.
