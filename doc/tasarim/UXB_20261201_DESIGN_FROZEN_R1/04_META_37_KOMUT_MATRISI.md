# 37 ileri META başlığı: özgün katalogdan tam kapsam

Her ad/kimlik/faz/argüman/sonuç doğrudan 20 Ekim JSON kataloğundan alındı. Tarihsel kayıt `PLAN-NOT-IMPLEMENTED`, `implementation_ref=null` taşır. Kullanıcı onayıyla hedef kapsam R1'e alınmıştır; çalışır compiler durumu değişmiş sayılmaz. Faz listesi çağrı bağlamıdır; gerekli snapshot ve etki kısıtları ayrıca geçerlidir. CONFIG'te QUERY adı çağrılabilmesi, henüz olmayan program AST'sine erişim sağlamaz.

AST/MIR katkı sütunları bu mevcut kapsamın teknik yorumudur. `PP_RUN` özgün sonuç metnindeki “125” yerine ortak **124** işleyici sözleşmesine tabidir. Asıl JSON değiştirilmedi. Kaynak üreticisi, alias ve yedi ATTR adı ayrıca yeni komut sayılmaz.

| No | Başlık | Kimlik | Bağlamlar | Özgün hedef argüman | Özgün çıktı sözleşmesi | AST katkısı | MIR katkısı | Mevcut alt aşama | Durum |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `META` | meta.meta | CONFIG, PRE, AST, AST_TYPED, MIR, POST | BEGIN faz NAME ad ... / END | Eşleşen blok ve planlanan yürütme oturumu | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 2 | `ATTR` | meta.attr | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad argümanlar | Sonraki bildirim/ifade veya açık sembole bağlı tipli öznitelik | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 3 | `MIR` | meta.mir | CONFIG, PRE, AST, AST_TYPED, MIR, POST | politika argümanlar | Kayıtlı gerçek MIR tüketicisine bağlı politika | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M2 | HEDEF / ölçüm yok |
| 4 | `PP_RUN` | meta.pp_run | CONFIG, PRE, AST, AST_TYPED, MIR, POST | TEXT ifade veya FILE yol, BASE origin, INTO sonuç | Ortak125 işleyiciden elde edilmiş tipli PPResult; yan etkiler staged | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 5 | `LET` | meta.let | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad [AS tip] = ifade | Tipli yerel meta değeri; metin makrosundan ayrı | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 6 | `META_FUNCTION` | meta.meta_function | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad(parametreler) AS tip | Saf/tipli metarutin bildirimi | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 7 | `END_META_FUNCTION` | meta.end_meta_function | CONFIG, PRE, AST, AST_TYPED, MIR, POST | — | Eşleşen metarutin sonu | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 8 | `META_RETURN` | meta.meta_return | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ifade | Bildirilen dönüş tipinde sonuç | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 9 | `CALL_META` | meta.call_meta | CONFIG, PRE, AST, AST_TYPED, MIR, POST | rutin(argümanlar) [INTO ad] | Gerçek rutin çağrısı; doğru argüman/sonuç bağlama | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 10 | `META_IMPORT` | meta.meta_import | CONFIG | modül VERSION sürüm [AS alan] | Sürümü çözümlenmiş komut/üretici modülü | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 11 | `META_EXPORT` | meta.meta_export | CONFIG | tanım [AS genel_ad] | Modülün açık dış sözleşmesi | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 12 | `COMMAND_REGISTER` | meta.command_register | CONFIG | ad SCHEMA şema HANDLER rutin PHASES fazlar | Gerçek işleyici ve etki şemasıyla komut kaydı | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 13 | `COMMAND_ALIAS` | meta.command_alias | CONFIG | alias FOR kayıtlı_ad | Aynı işleyiciye çakışmasız takma ad | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M2 | HEDEF / ölçüm yok |
| 14 | `GENERATOR_REGISTER` | meta.generator_register | CONFIG | ad INPUT şema HANDLER rutin TARGETS hedefler | Tipli girişli gerçek üretici kaydı | Yapısal/tipli snapshot üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 15 | `GENERATE` | meta.generate | CONFIG, PRE, AST, AST_TYPED, MIR, POST | üretici FOR hedef [WITH değerler] | Kaynak/birim/artifact/metadata delta'sı | Yapısal/tipli snapshot üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 16 | `DERIVE` | meta.derive | CONFIG, PRE, AST, AST_TYPED, MIR, POST | yetenekler FOR tip_veya_sembol | EQ/HASH/JSON vb. kayıtlı üretici çağrısı | Yapısal/tipli snapshot üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 17 | `QUERY` | meta.query | CONFIG, PRE, AST, AST_TYPED, MIR, POST | koleksiyon [WHERE/SELECT/JOIN/GROUP/SORT] | Revizyon bağlı immutable tipli sonuç | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M3 | HEDEF / ölçüm yok |
| 18 | `VALIDATE_META` | meta.validate_meta | CONFIG, PRE, AST, AST_TYPED, MIR, POST | değer AGAINST şema [MESSAGE metin] | Alan/ABI/hedef/üretim şemasına göre gerçek doğrulama | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M3 | HEDEF / ölçüm yok |
| 19 | `EMIT_SOURCE` | meta.emit_source | PRE, AST, AST_TYPED, MIR, POST | metin ORIGIN origin MODE CURRENT veya NEXT_BUILD | Kaynak izi olan ve uygun turda derlenecek parça | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 20 | `EMIT_UNIT` | meta.emit_unit | PRE, AST, AST_TYPED, MIR, POST | ad SOURCE metin [DEPENDENCIES liste] | Kimlikli normal uXBasic birimi; sembol çakışma kontrolü | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 21 | `EMIT_ARTIFACT` | meta.emit_artifact | PRE, AST, AST_TYPED, MIR, POST | mantıksal_yol CONTENT içerik TYPE tür | out-root altında transaction ile dosya | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M4 | HEDEF / ölçüm yok |
| 22 | `STAGE_AST_PATCH` | meta.stage_ast_patch | AST, AST_TYPED | hedef EXPECT revizyon PATCH işlemler | Tipli AST patch önerisi; doğrudan canlı yazma yok | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 23 | `STAGE_MIR_PATCH` | meta.stage_mir_patch | MIR | hedef EXPECT revizyon PATCH işlemler | Gerçek opcode/tiplerle MIR patch önerisi | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 24 | `CHECK_PATCH` | meta.check_patch | AST, AST_TYPED, MIR | transaction | Yeniden analiz + verifier sonucu ve tanılar | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 25 | `COMMIT_PATCH` | meta.commit_patch | AST, AST_TYPED, MIR | doğrulanmış_transaction | Güncel ön koşullar da tutuyorsa atomik yeni snapshot | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 26 | `REGISTER_PASS` | meta.register_pass | CONFIG | ad HANDLER rutin READS/WRITES/REQUIRES/INVALIDATES | Bağımlılık grafiğine kayıt; bu kümeler zorunlu kayıt şemasıdır | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 27 | `RUN_PASS` | meta.run_pass | CONFIG, AST, AST_TYPED, MIR | kayıtlı_ad ON snapshot | İlan edilmiş etkiyle gerçek geçiş çalışması | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M6 | HEDEF / ölçüm yok |
| 28 | `INVALIDATE_META` | meta.invalidate_meta | CONFIG, AST, AST_TYPED, MIR | analizler ON hedef | Otomatik invalidation'a ek kapsam; doğrulamayı atlatamaz | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M6 | HEDEF / ölçüm yok |
| 29 | `DEPENDS_ON` | meta.depends_on | CONFIG, PRE, AST, AST_TYPED, MIR, POST | dosya/modül/sembol/pass_kimlikleri | Açık build bağımlılık kenarları | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M5 | HEDEF / ölçüm yok |
| 30 | `CACHE_KEY` | meta.cache_key | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ek_bağımlılık_veya_etiket | Zorunlu girdileri koruyan ek cache girdisi | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M5 | HEDEF / ölçüm yok |
| 31 | `TRACE_META` | meta.trace_meta | CONFIG, PRE, AST, AST_TYPED, MIR, POST | olay [WITH veri] | Invocation/origin/faz içeren iz kaydı | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M5 | HEDEF / ölçüm yok |
| 32 | `EXPLAIN_META` | meta.explain_meta | CONFIG, PRE, AST, AST_TYPED, MIR, POST | komut/sembol/üretim/transaction | Faz, bağlama ve hedef kararının açıklaması | Hizmet/oturum/iz üzerinden | Üretim/metadata üzerinden dolaylı | M5 | HEDEF / ölçüm yok |
| 33 | `REGISTER_CHECK` | meta.register_check | CONFIG | ad HANDLER rutin EXPECT şema | Gerçek tasarım/ABI/çıktı kontrolü kaydı | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M7 | HEDEF / ölçüm yok |
| 34 | `RUN_CHECK` | meta.run_check | CONFIG, AST_TYPED, MIR, POST | kayıtlı_ad ON veri | Ölçülmüş PASS/FAIL/SKIPPED ve kanıt; SKIPPED başarı değildir | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M7 | HEDEF / ölçüm yok |
| 35 | `COMPARE_TARGETS` | meta.compare_targets | CONFIG, AST_TYPED, MIR, POST | program TARGETS liste ORACLE sözleşme | Gerçek AST/MIR/native/legacy/JS/WASM çıktıları ve ayrışma | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M7 | HEDEF / ölçüm yok |
| 36 | `PROPOSE_PATCH` | meta.propose_patch | POST | mantıksal_hedef DIFF patch ORIGIN origin | Geliştirme sürücüsü için patch artifact'i; canlı binary'yi değiştirmez | Hizmet/oturum/iz üzerinden | Doğrulanmış MIR/analiz üzerinden | M8 | HEDEF / ölçüm yok |
| 37 | `BOOTSTRAP_CHECK` | meta.bootstrap_check | POST | başlangıç_derleyicisi SOURCE kaynak PROFILE profil | Geliştirme sürücüsüne doğrulama isteği; gerçek aday/yeniden derleme sonucu gelmeden PASS yok | Yapısal/tipli snapshot üzerinden | Doğrulanmış MIR/analiz üzerinden | M8 | HEDEF / ölçüm yok |

## Fayda, zorluk ve kalite

| Grup | Pratik kazanç | Başlıca maliyet/risk | Mevcut plana göre yaklaşım |
|---|---|---|---|
| Oturum/değer/rutin | PP tekrarını azaltır, aynı ifade kuralları | Kapsam sızıntısı, metin ile tipli değerin karışması | M2; paylaşılan işleyici, ayrı oturum |
| Modül/registry | Sürüm kontrollü genişleme | Çakışma, yükleme sırası, uyumsuz ABI | CONFIG, açık dependency ve şema |
| QUERY/VALIDATE | Tek type/layout/ABI kaynağından üretim | Stale ref, opaque veri, yanlış faz bilgisi | M3; immutable revizyonlu snapshot |
| GENERATE/DERIVE/EMIT | Serializer, wrapper, test/kılavuz üretimi | Kaynak patlaması, tekrar tanım ve target farkı | M4; sınırlı frontend turu, gerçek ilk tüketici |
| Patch/pass | Analiz ve dönüşümlerde tutarlı kontrol | Owner/CFG/ABI bozma ve eksik invalidation | M6; stage/check/commit, rollback |
| Dependency/cache/trace | Tekrarlanabilir ve açıklanabilir build | Gizli ENV/I/O veya stale cache | M5; zorunlu girdiler ve origin |
| Check/compare/bootstrap | Motor farklarını görünür kılma | Kendi ürettiği yanlış beklentiyi oracle sayma | M7/M8; bağımsız oracle, gerçek candidate/host |

Bu gruplar genel programlamayı kolaylaştırır; bütün ileri dönüşümleri ilk küçük PP/META arayüzüne yüklemek maliyeti artırır. §26 küçük gerçek tüketiciyi önceleyip 37 hedefi korur. Kapsam azaltma veya yeni roadmap yoktur.
