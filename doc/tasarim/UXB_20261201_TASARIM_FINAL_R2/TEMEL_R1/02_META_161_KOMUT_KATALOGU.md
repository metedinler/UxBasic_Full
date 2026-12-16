# META/PP — kabul edilmiş 124 + 37 başlık, R1

Eski 20 Ekim katalog verisi ve 30 Kasım kesin envanteri korunur. Kullanıcı 1 Aralıkta ortak mimariyi ve diğer META komutlarını kabul etti. 37 başlık artık hedef kapsamda açık onaylıdır; `PLAN-NOT-IMPLEMENTED` kaynak etiketi uygulama statüsü olarak aynen korunur. 124 mevcut yönerge, `%%` kanalında veya açık META oturumunda aynı handler üzerinden; PP_RUN ayrı motor değil. Ayrıntılı bağımlılık ve kabul hükümleri özgün plan/katalogda. `REM %%ATTR` / `REM %%MIR` bağlama kuralı 01 belgesinde.

## 37 ileri META komutu — özgün şema

| No | Komut | Faz | M | Etki | Syntax plan | Çıktı | Kaynak statüsü |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | META | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | dispatch | BEGIN faz NAME ad ... / END | Eşleşen blok ve planlanan yürütme oturumu | PLAN-NOT-IMPLEMENTED |
| 2 | ATTR | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | dispatch | ad argümanlar | Sonraki bildirim/ifade veya açık sembole bağlı tipli öznitelik | PLAN-NOT-IMPLEMENTED |
| 3 | MIR | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | dispatch | politika argümanlar | Kayıtlı gerçek MIR tüketicisine bağlı politika | PLAN-NOT-IMPLEMENTED |
| 4 | PP_RUN | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | dispatch | TEXT ifade veya FILE yol, BASE origin, INTO sonuç | Ortak125 işleyiciden elde edilmiş tipli PPResult; yan etkiler staged | PLAN-NOT-IMPLEMENTED |
| 5 | LET | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | session | ad [AS tip] = ifade | Tipli yerel meta değeri; metin makrosundan ayrı | PLAN-NOT-IMPLEMENTED |
| 6 | META_FUNCTION | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | session | ad(parametreler) AS tip | Saf/tipli metarutin bildirimi | PLAN-NOT-IMPLEMENTED |
| 7 | END_META_FUNCTION | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | session | — | Eşleşen metarutin sonu | PLAN-NOT-IMPLEMENTED |
| 8 | META_RETURN | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | session | ifade | Bildirilen dönüş tipinde sonuç | PLAN-NOT-IMPLEMENTED |
| 9 | CALL_META | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M2 | session | rutin(argümanlar) [INTO ad] | Gerçek rutin çağrısı; doğru argüman/sonuç bağlama | PLAN-NOT-IMPLEMENTED |
| 10 | META_IMPORT | CONFIG | M2 | registry | modül VERSION sürüm [AS alan] | Sürümü çözümlenmiş komut/üretici modülü | PLAN-NOT-IMPLEMENTED |
| 11 | META_EXPORT | CONFIG | M2 | registry | tanım [AS genel_ad] | Modülün açık dış sözleşmesi | PLAN-NOT-IMPLEMENTED |
| 12 | COMMAND_REGISTER | CONFIG | M2 | registry | ad SCHEMA şema HANDLER rutin PHASES fazlar | Gerçek işleyici ve etki şemasıyla komut kaydı | PLAN-NOT-IMPLEMENTED |
| 13 | COMMAND_ALIAS | CONFIG | M2 | registry | alias FOR kayıtlı_ad | Aynı işleyiciye çakışmasız takma ad | PLAN-NOT-IMPLEMENTED |
| 14 | GENERATOR_REGISTER | CONFIG | M4 | generation | ad INPUT şema HANDLER rutin TARGETS hedefler | Tipli girişli gerçek üretici kaydı | PLAN-NOT-IMPLEMENTED |
| 15 | GENERATE | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M4 | generation | üretici FOR hedef [WITH değerler] | Kaynak/birim/artifact/metadata delta'sı | PLAN-NOT-IMPLEMENTED |
| 16 | DERIVE | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M4 | generation | yetenekler FOR tip_veya_sembol | EQ/HASH/JSON vb. kayıtlı üretici çağrısı | PLAN-NOT-IMPLEMENTED |
| 17 | QUERY | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M3 | query | koleksiyon [WHERE/SELECT/JOIN/GROUP/SORT] | Revizyon bağlı immutable tipli sonuç | PLAN-NOT-IMPLEMENTED |
| 18 | VALIDATE_META | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M3 | query | değer AGAINST şema [MESSAGE metin] | Alan/ABI/hedef/üretim şemasına göre gerçek doğrulama | PLAN-NOT-IMPLEMENTED |
| 19 | EMIT_SOURCE | PRE, AST, AST_TYPED, MIR, POST | M4 | staged_output | metin ORIGIN origin MODE CURRENT veya NEXT_BUILD | Kaynak izi olan ve uygun turda derlenecek parça | PLAN-NOT-IMPLEMENTED |
| 20 | EMIT_UNIT | PRE, AST, AST_TYPED, MIR, POST | M4 | staged_output | ad SOURCE metin [DEPENDENCIES liste] | Kimlikli normal uXBasic birimi; sembol çakışma kontrolü | PLAN-NOT-IMPLEMENTED |
| 21 | EMIT_ARTIFACT | PRE, AST, AST_TYPED, MIR, POST | M4 | staged_output | mantıksal_yol CONTENT içerik TYPE tür | out-root altında transaction ile dosya | PLAN-NOT-IMPLEMENTED |
| 22 | STAGE_AST_PATCH | AST, AST_TYPED | M6 | transaction | hedef EXPECT revizyon PATCH işlemler | Tipli AST patch önerisi; doğrudan canlı yazma yok | PLAN-NOT-IMPLEMENTED |
| 23 | STAGE_MIR_PATCH | MIR | M6 | transaction | hedef EXPECT revizyon PATCH işlemler | Gerçek opcode/tiplerle MIR patch önerisi | PLAN-NOT-IMPLEMENTED |
| 24 | CHECK_PATCH | AST, AST_TYPED, MIR | M6 | transaction | transaction | Yeniden analiz + verifier sonucu ve tanılar | PLAN-NOT-IMPLEMENTED |
| 25 | COMMIT_PATCH | AST, AST_TYPED, MIR | M6 | transaction | doğrulanmış_transaction | Güncel ön koşullar da tutuyorsa atomik yeni snapshot | PLAN-NOT-IMPLEMENTED |
| 26 | REGISTER_PASS | CONFIG | M6 | pass_manager | ad HANDLER rutin READS/WRITES/REQUIRES/INVALIDATES | Bağımlılık grafiğine kayıt; bu kümeler zorunlu kayıt şemasıdır | PLAN-NOT-IMPLEMENTED |
| 27 | RUN_PASS | CONFIG, AST, AST_TYPED, MIR | M6 | pass_manager | kayıtlı_ad ON snapshot | İlan edilmiş etkiyle gerçek geçiş çalışması | PLAN-NOT-IMPLEMENTED |
| 28 | INVALIDATE_META | CONFIG, AST, AST_TYPED, MIR | M6 | pass_manager | analizler ON hedef | Otomatik invalidation'a ek kapsam; doğrulamayı atlatamaz | PLAN-NOT-IMPLEMENTED |
| 29 | DEPENDS_ON | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M5 | provenance | dosya/modül/sembol/pass_kimlikleri | Açık build bağımlılık kenarları | PLAN-NOT-IMPLEMENTED |
| 30 | CACHE_KEY | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M5 | provenance | ek_bağımlılık_veya_etiket | Zorunlu girdileri koruyan ek cache girdisi | PLAN-NOT-IMPLEMENTED |
| 31 | TRACE_META | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M5 | provenance | olay [WITH veri] | Invocation/origin/faz içeren iz kaydı | PLAN-NOT-IMPLEMENTED |
| 32 | EXPLAIN_META | CONFIG, PRE, AST, AST_TYPED, MIR, POST | M5 | provenance | komut/sembol/üretim/transaction | Faz, bağlama ve hedef kararının açıklaması | PLAN-NOT-IMPLEMENTED |
| 33 | REGISTER_CHECK | CONFIG | M7 | verification | ad HANDLER rutin EXPECT şema | Gerçek tasarım/ABI/çıktı kontrolü kaydı | PLAN-NOT-IMPLEMENTED |
| 34 | RUN_CHECK | CONFIG, AST_TYPED, MIR, POST | M7 | verification | kayıtlı_ad ON veri | Ölçülmüş PASS/FAIL/SKIPPED ve kanıt; SKIPPED başarı değildir | PLAN-NOT-IMPLEMENTED |
| 35 | COMPARE_TARGETS | CONFIG, AST_TYPED, MIR, POST | M7 | verification | program TARGETS liste ORACLE sözleşme | Gerçek AST/MIR/native/legacy/JS/WASM çıktıları ve ayrışma | PLAN-NOT-IMPLEMENTED |
| 36 | PROPOSE_PATCH | POST | M8 | development_artifact | mantıksal_hedef DIFF patch ORIGIN origin | Geliştirme sürücüsü için patch artifact'i; canlı binary'yi değiştirmez | PLAN-NOT-IMPLEMENTED |
| 37 | BOOTSTRAP_CHECK | POST | M8 | development_artifact | başlangıç_derleyicisi SOURCE kaynak PROFILE profil | Geliştirme sürücüsüne doğrulama isteği; gerçek aday/yeniden derleme sonucu gelmeden PASS yok | PLAN-NOT-IMPLEMENTED |

## 30 Kasım envanteri (değişmeden; R1 üst hükmü geçerli)

# PP ve META — dondurulan 124 + 37 kayıt

Kaynak: `src/preprocessor/preprocess_parser.fbs` kanonik Case listesi; `docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json`; `ai_koordinasyon/ONISLEMCI_ETKI_MATRISI_20261025.md` (25.10 kullanıcı A kararı). Tam 124 raw başlık eşleşti. Aşağıdaki satırlar statik kaynak işaretleri, geçmiş hedefler ve kabul yükümlülükleridir; yeni çalışma testi değildir. 37 ileri aday kanonik hedef olarak saklanır, live parser kabulü değil. `PP` ve CLI seçicileri kapsam dışıdır (F30-02).

## 1. Aile düzeyinde sabit görevler

| Aile | Faz | Sözleşme ve kabul |
|---|---|---|
| Sembol ve ifade | P | Kaynak makro/değer/alias, tanımlı config/env veya tanı snapshot. ALIAS {old} AS {new}; SET/EVAL ad = ifade; UNDEF/LOCK_META ad. Kullanılan değer değişince genişleme değişir; kilit/çevrim/yanlış argüman reddi. |
| Koşul | P | IF/IFN/IFC koşul; ELIF koşul; ELSE/ENDIF. Açık dal seçilir, kapalı dal yan etkisiz; dengesiz blok ret. |
| Döngü | P | FOR ad = ilk TO son [STEP adım] / ENDFOR veya NEXTMETA; FOREACH ad IN liste / ENDFOREACH veya NEXTMETA; REPEAT [n] / ENDREPEAT (n gerekli) veya UNTILMETA koşul. BREAK/CONTINUE yalnız loop. EXPANDLIMIT n (1..10000000); sınır ve eşleşme tanısı. |
| Dosya ve yol | P/E | Kaynak/çıktı kökü ve exact kopya/hash. 25.10 etki matrisi kanonik; PATH_ALIAS "@ad" AS "yol"; HASHFILE/EMBEDTEXT/EMBEDBASE64 "dosya" AS ad. Required yoksa hata; optional asset yoksa uyarı; kök dışı ret. |
| Tanı ve meta kayıt | P/E | ASSERT_META koşul; WARN_META/INFOMETA/EMITNOTE "metin"; DEPRECATED "eski"[,"yeni"]; SOURCE_MAP "etiket". Gerçek tanı veya hedef yorum/etiketi; false assert ret. |
| Hedef/derleyici ilkeleri | P/E | TARGET/PLATFORM/DESTOS hedef değeri; ON/OFF policy, MINIFY JS\|CSS\|HTML ON; MD_CSS "dosya". ENDCOMP/ERRORENDCOMP kaynak sonlandırma sözleşmesi. 25.10 etkisi ve F30 target gating; yanlış/unsupported kip açık tanı. |
| Şablon ve bölüm | P/E | SECTION ad ... ENDSECTION; TEMPLATE ad "dosya" veya TEMPLATE_BEGIN ad ... TEMPLATE_END; TEMPLATE_USE ad [INTO "dosya"]. Şablon açılır, {{ANAHTAR}} yerine geçer; yanlış kapama/eksik şablon ret. |
| Ham blok | P/E | BEGIN hedef/bölüm/yol argümanı ilgili mevcut scanner şemasına göre; eşleşen END. JSON_ARRAY_BEGIN ad, WAT_FUNC_BEGIN ad, GEN_BLOCK dosya. Ham içerik izinli hedefe yazılır; yanlış kapanış/izin/JSON/WAT doğrulaması ret. |
| Tek satır çıktı | E | *_LINE metin; JSON_SET anahtar "değer"; WAT_IMPORT/WAT_EXPORT gerçek import/export; HTMLIMAGE/AUDIO/CSS_* ilgili asset/tag/rule. Hedef artifact içeriği ve bağlama doğrulanır. |
| Paket manifest | P/E | 25.10 etki matrisi exact yazımları, manifest/HTML/JS/WAT tüketicisi. Özellikle MANIFEST_REQUIRE yoksa ret, EXPORT_BASIC imza kontrolü, FEATURE makro + artifact. Metadata ancak gerçek tüketicisine ulaşınca kabul. |

## 2. 124 mevcut yönerge: tek kayıt, tek işlev

Kaynak ipucu sütunu, Case/alıntı adın ilk geçtiği satırları gösterir; tam yürütme izi değildir. Kaynakta doğrudan adı bulunmayan kapatıcı, tarayıcı veya tüketici sözleşmesi üzerinden denetlenir. Eski kitapta listelenen fakat 124 listesinde olmayan adlar otomatik geri eklenmez.

| No | Direktif | Aile | Eski kitapta yazım/görev (varsa) | Kaynak ipucu |
|---:|---|---|---|---|
| 1 | `%%DEFINE` | Sembol ve ifade | legacy textual define / boolean symbol | preprocess_engine.fbs:2093 |
| 2 | `%%MACRO` | Sembol ve ifade | single-line macro/function macro | preprocess_engine.fbs:2098 |
| 3 | `%%UNDEF` | Sembol ve ifade | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2121 |
| 4 | `%%IF` | Koşul | conditional source selection | preprocess_engine.fbs:2126 |
| 5 | `%%IFN` | Koşul | %%IFN WIDTH >= 800 | preprocess_engine.fbs:2371 |
| 6 | `%%IFC` | Koşul | textual conditional compare | preprocess_engine.fbs:2139 |
| 7 | `%%ELIF` | Koşul | %%ELIF TARGET == \WEB\"" | preprocess_engine.fbs:2380 |
| 8 | `%%ELSE` | Koşul | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2157 |
| 9 | `%%ENDIF` | Koşul | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2170 |
| 10 | `%%INCLUDE` | Dosya ve yol | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2173 |
| 11 | `%%ALIAS` | Sembol ve ifade | single-line text alias: %%ALIAS {old} AS {new} | preprocess_engine.fbs:2200 |
| 12 | `%%SET` | Sembol ve ifade | meta variable assignment | preprocess_engine.fbs:2214 |
| 13 | `%%EVAL` | Sembol ve ifade | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2219 |
| 14 | `%%PROFILE` | Sembol ve ifade | %%PROFILE DEBUG | preprocess_engine.fbs:1878 |
| 15 | `%%CONFIG_FILE` | Sembol ve ifade | %%CONFIG_FILE \build.json\"" | preprocess_engine.fbs:2409 |
| 16 | `%%PATH_ALIAS` | Dosya ve yol | %%PATH_ALIAS \@assets\" AS \"assets\"" | preprocess_engine.fbs:2412 |
| 17 | `%%LOCK_META` | Sembol ve ifade | %%LOCK_META TITLE | preprocess_engine.fbs:2415 |
| 18 | `%%DUMP_META` | Sembol ve ifade | %%DUMP_META \reports/meta.json\"" | preprocess_engine.fbs:2422 |
| 19 | `%%SOURCE_MAP` | Tanı ve meta kayıt | %%SOURCE_MAP \main.uxb:html-head\"" | preprocess_engine.fbs:2440 |
| 20 | `%%EMITNOTE` | Tanı ve meta kayıt | %%EMITNOTE \Generated by uXBasic\"" | preprocess_engine.fbs:2447 |
| 21 | `%%ENV` | Sembol ve ifade | %%ENV \PATH\" AS PATH_VALUE" | preprocess_engine.fbs:1637 |
| 22 | `%%DEPRECATED` | Tanı ve meta kayıt | %%DEPRECATED \OLD_FN\" | preprocess_engine.fbs:2459 |
| 23 | `%%TEMPLATE` | Şablon ve bölüm | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2479; preprocess_block_scanner.fbs:36 |
| 24 | `%%TEMPLATE_BEGIN` | Şablon ve bölüm | %%TEMPLATE_BEGIN CARD | preprocess_block_scanner.fbs:36 |
| 25 | `%%TEMPLATE_END` | Şablon ve bölüm | %%TEMPLATE_END | preprocess_block_scanner.fbs:53 |
| 26 | `%%TEMPLATE_USE` | Şablon ve bölüm | %%TEMPLATE_USE CARD INTO \index.html\"" | preprocess_engine.fbs:2513 |
| 27 | `%%MINIFY` | Hedef/derleyici ilkeleri | %%MINIFY JS ON | preprocess_engine.fbs:2518 |
| 28 | `%%FINGERPRINT_ASSETS` | Dosya ve yol | %%FINGERPRINT_ASSETS ON | preprocess_engine.fbs:2542 |
| 29 | `%%HASHFILE` | Dosya ve yol | %%HASHFILE \a.png\" AS A_HASH" | preprocess_engine.fbs:2550 |
| 30 | `%%COPY_DIR` | Dosya ve yol | %%COPY_DIR \assets\" TO \"dist/assets\"" | preprocess_engine.fbs:2553 |
| 31 | `%%EMBEDTEXT` | Dosya ve yol | %%EMBEDTEXT \shader.wgsl\" AS SHADER" | preprocess_engine.fbs:2563 |
| 32 | `%%EMBEDBASE64` | Dosya ve yol | %%EMBEDBASE64 \icon.png\" AS ICON64" | preprocess_engine.fbs:2566 |
| 33 | `%%LICENSEFILE` | Dosya ve yol | %%LICENSEFILE \LICENSE.txt\"" | preprocess_engine.fbs:2569 |
| 34 | `%%HTMLIMAGE` | Tek satır çıktı | %%HTMLIMAGE \player\" | preprocess_engine.fbs:2025 |
| 35 | `%%HTMLAUDIO` | Tek satır çıktı | %%HTMLAUDIO \music\" | preprocess_engine.fbs:2577 |
| 36 | `%%CSS_RULE` | Tek satır çıktı | %%CSS_RULE \#app\" | preprocess_engine.fbs:2580 |
| 37 | `%%CSS_IMPORT` | Tek satır çıktı | %%CSS_IMPORT \reset.css\"" | preprocess_engine.fbs:2583 |
| 38 | `%%MD_SAFE` | Hedef/derleyici ilkeleri | %%MD_SAFE ON | preprocess_engine.fbs:2586 |
| 39 | `%%MD_CSS` | Hedef/derleyici ilkeleri | %%MD_CSS \doc.css\"" | preprocess_engine.fbs:2594 |
| 40 | `%%BREAK` | Döngü | %%BREAK | preprocess_engine.fbs:2622 |
| 41 | `%%CONTINUE` | Döngü | %%CONTINUE | preprocess_engine.fbs:2622 |
| 42 | `%%INFOMETA` | Tanı ve meta kayıt | %%INFOMETA \message\"" | preprocess_engine.fbs:2638 |
| 43 | `%%ALLOW_RAW_JS` | Hedef/derleyici ilkeleri | allow raw JS blocks | preprocess_engine.fbs:2325 |
| 44 | `%%ALLOW_RAW_WAT` | Hedef/derleyici ilkeleri | allow raw WAT blocks | preprocess_engine.fbs:2332 |
| 45 | `%%SAFE_PATHS` | Hedef/derleyici ilkeleri | path safety policy | preprocess_engine.fbs:2339 |
| 46 | `%%REQUIRE_HOST_BINDING` | Hedef/derleyici ilkeleri | require host binding for WAT imports | preprocess_engine.fbs:2346 |
| 47 | `%%ASSERT_META` | Tanı ve meta kayıt | fail compile-time if condition false | preprocess_engine.fbs:2353 |
| 48 | `%%WARN_META` | Tanı ve meta kayıt | emit compile-time warning | preprocess_engine.fbs:2364 |
| 49 | `%%TARGET` | Hedef/derleyici ilkeleri | select active artifact target | preprocess_engine.fbs:2236 |
| 50 | `%%OUTDIR` | Dosya ve yol | set artifact output directory | preprocess_engine.fbs:2243 |
| 51 | `%%ASSET_ROOT` | Dosya ve yol | set asset root | preprocess_engine.fbs:2255 |
| 52 | `%%EXPANDLIMIT` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2224 |
| 53 | `%%ASSET_COPY` | Dosya ve yol | copy/register asset | preprocess_engine.fbs:1568 |
| 54 | `%%ASSET_FILE` | Dosya ve yol | register generic file asset | preprocess_engine.fbs:1569 |
| 55 | `%%ASSET_IMAGE` | Dosya ve yol | register image asset | preprocess_engine.fbs:1570 |
| 56 | `%%ASSET_AUDIO` | Dosya ve yol | register audio asset | preprocess_engine.fbs:1571 |
| 57 | `%%ASSET_REQUIRE` | Dosya ve yol | Aile + 25.10 etki matrisi | preprocess_engine.fbs:1572 |
| 58 | `%%MANIFEST_SET` | Paket manifest | set build manifest key/value | preprocess_engine.fbs:2279 |
| 59 | `%%MANIFEST_REQUIRE` | Paket manifest | declare required artifact/binding | preprocess_engine.fbs:2279; preprocess_package.fbs:544 |
| 60 | `%%WAT_IMPORT` | Tek satır çıktı | declare WAT host import | preprocess_engine.fbs:2294 |
| 61 | `%%WAT_EXPORT` | Tek satır çıktı | declare WAT export | preprocess_engine.fbs:2305 |
| 62 | `%%JS_LINE` | Tek satır çıktı | capture one JS line | preprocess_engine.fbs:2310 |
| 63 | `%%HTML_LINE` | Tek satır çıktı | capture one HTML line | preprocess_engine.fbs:2313 |
| 64 | `%%CSS_LINE` | Tek satır çıktı | capture one CSS line | preprocess_engine.fbs:2316 |
| 65 | `%%JSON_SET` | Tek satır çıktı | set JSON key/value | preprocess_engine.fbs:2319; preprocess_package.fbs:966 |
| 66 | `%%SECTION` | Şablon ve bölüm | set current artifact section | preprocess_engine.fbs:2600; preprocess_block_scanner.fbs:143 |
| 67 | `%%ENDSECTION` | Şablon ve bölüm | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2614 |
| 68 | `%%JS_BEGIN` | Ham blok | capture JS block | preprocess_block_scanner.fbs:29 |
| 69 | `%%JS_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:46 |
| 70 | `%%WAT_BEGIN` | Ham blok | capture WAT block | preprocess_block_scanner.fbs:30 |
| 71 | `%%WAT_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:47 |
| 72 | `%%WAT_FUNC_BEGIN` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:31 |
| 73 | `%%WAT_FUNC_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:48 |
| 74 | `%%WASM_HOST_JS_BEGIN` | Ham blok | capture WASM host JS glue | preprocess_block_scanner.fbs:32 |
| 75 | `%%WASM_HOST_JS_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:49 |
| 76 | `%%HTML_BEGIN` | Ham blok | capture HTML block/file | preprocess_block_scanner.fbs:27 |
| 77 | `%%HTML_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:44 |
| 78 | `%%CSS_BEGIN` | Ham blok | capture CSS block/file | preprocess_block_scanner.fbs:28 |
| 79 | `%%CSS_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:45 |
| 80 | `%%JSON_BEGIN` | Ham blok | capture JSON block/file | preprocess_block_scanner.fbs:33 |
| 81 | `%%JSON_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:50 |
| 82 | `%%JSON_ARRAY_BEGIN` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:34 |
| 83 | `%%JSON_ARRAY_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:51 |
| 84 | `%%MD_BEGIN` | Ham blok | capture markdown block | preprocess_block_scanner.fbs:35 |
| 85 | `%%MD_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:52 |
| 86 | `%%FOR` | Döngü | compile-time numeric loop | preprocess_engine.fbs:2630 |
| 87 | `%%FOREACH` | Döngü | compile-time list loop | preprocess_engine.fbs:2630 |
| 88 | `%%ENDFOR` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2634 |
| 89 | `%%ENDFOREACH` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2634 |
| 90 | `%%NEXTMETA` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2634 |
| 91 | `%%REPEAT` | Döngü | compile-time fixed repeat | preprocess_engine.fbs:2630 |
| 92 | `%%ENDREPEAT` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2634 |
| 93 | `%%UNTILMETA` | Döngü | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2634 |
| 94 | `%%PLATFORM` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:1467 |
| 95 | `%%DESTOS` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:1476 |
| 96 | `%%NOZEROVARS` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:1482 |
| 97 | `%%SECSTACK` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:1490 |
| 98 | `%%ENDCOMP` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2178 |
| 99 | `%%ERRORENDCOMP` | Hedef/derleyici ilkeleri | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2184 |
| 100 | `%%BUNDLE_NAME` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:52 |
| 101 | `%%BUNDLE_VERSION` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:54 |
| 102 | `%%BUNDLE_ID` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:56 |
| 103 | `%%AUTHOR` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:58 |
| 104 | `%%LICENSE` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2573; preprocess_web_manifest_commands.fbs:60; preprocess_package.fbs:905 |
| 105 | `%%BUILD_ID` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:62 |
| 106 | `%%SANDBOX_ROOT` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:65 |
| 107 | `%%BROWSER_ENTRY` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:70 |
| 108 | `%%SCRIPT_ENTRY` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:74 |
| 109 | `%%STYLE_ENTRY` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:78 |
| 110 | `%%DATA_JSON` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:82 |
| 111 | `%%CSP` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:87 |
| 112 | `%%SECURITY_NOTE` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:89 |
| 113 | `%%CAPABILITY` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:92 |
| 114 | `%%EXPORT_BASIC` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:100 |
| 115 | `%%API_ENDPOINT` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:108 |
| 116 | `%%ROUTE` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:115 |
| 117 | `%%REQUIRE_ASSET` | Dosya ve yol | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:120 |
| 118 | `%%HOST_IMPORT` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:131 |
| 119 | `%%GEN_FILE` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:145 |
| 120 | `%%FEATURE` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_engine.fbs:2065; preprocess_web_manifest_commands.fbs:152 |
| 121 | `%%TEST_EXPECT` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:155 |
| 122 | `%%DOC` | Paket manifest | Aile + 25.10 etki matrisi | preprocess_web_manifest_commands.fbs:158 |
| 123 | `%%GEN_BLOCK` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:37 |
| 124 | `%%GEN_END` | Ham blok | Aile + 25.10 etki matrisi | preprocess_block_scanner.fbs:54 |

## 3. 37 ileri META başlığı (özgün plan; yeni başlık yok)

Tam gramer referansı: `docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md` §17–25. Mevcut kayıt defteri şemaları kullanılacak. Her başlık gerçek işleyici + faz/etki/origin + pozitif ve negatif oracle ile kabul edilir. Kaynakta hazır olmayan bir başlık parsera no-op eklenmez.

| No | Başlık | Faz | Hedef yazım | Sonuç | İş |
|---:|---|---|---|---|---|
| 1 | `META` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | BEGIN faz NAME ad ... / END | Eşleşen blok ve planlanan yürütme oturumu | M2 |
| 2 | `ATTR` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad argümanlar | Sonraki bildirim/ifade veya açık sembole bağlı tipli öznitelik | M2 |
| 3 | `MIR` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | politika argümanlar | Kayıtlı gerçek MIR tüketicisine bağlı politika | M2 |
| 4 | `PP_RUN` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | TEXT ifade veya FILE yol, BASE origin, INTO sonuç | Ortak125 işleyiciden elde edilmiş tipli PPResult; yan etkiler staged | M2 |
| 5 | `LET` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad [AS tip] = ifade | Tipli yerel meta değeri; metin makrosundan ayrı | M2 |
| 6 | `META_FUNCTION` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ad(parametreler) AS tip | Saf/tipli metarutin bildirimi | M2 |
| 7 | `END_META_FUNCTION` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | — | Eşleşen metarutin sonu | M2 |
| 8 | `META_RETURN` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ifade | Bildirilen dönüş tipinde sonuç | M2 |
| 9 | `CALL_META` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | rutin(argümanlar) [INTO ad] | Gerçek rutin çağrısı; doğru argüman/sonuç bağlama | M2 |
| 10 | `META_IMPORT` | CONFIG | modül VERSION sürüm [AS alan] | Sürümü çözümlenmiş komut/üretici modülü | M2 |
| 11 | `META_EXPORT` | CONFIG | tanım [AS genel_ad] | Modülün açık dış sözleşmesi | M2 |
| 12 | `COMMAND_REGISTER` | CONFIG | ad SCHEMA şema HANDLER rutin PHASES fazlar | Gerçek işleyici ve etki şemasıyla komut kaydı | M2 |
| 13 | `COMMAND_ALIAS` | CONFIG | alias FOR kayıtlı_ad | Aynı işleyiciye çakışmasız takma ad | M2 |
| 14 | `GENERATOR_REGISTER` | CONFIG | ad INPUT şema HANDLER rutin TARGETS hedefler | Tipli girişli gerçek üretici kaydı | M4 |
| 15 | `GENERATE` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | üretici FOR hedef [WITH değerler] | Kaynak/birim/artifact/metadata delta'sı | M4 |
| 16 | `DERIVE` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | yetenekler FOR tip_veya_sembol | EQ/HASH/JSON vb. kayıtlı üretici çağrısı | M4 |
| 17 | `QUERY` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | koleksiyon [WHERE/SELECT/JOIN/GROUP/SORT] | Revizyon bağlı immutable tipli sonuç | M3 |
| 18 | `VALIDATE_META` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | değer AGAINST şema [MESSAGE metin] | Alan/ABI/hedef/üretim şemasına göre gerçek doğrulama | M3 |
| 19 | `EMIT_SOURCE` | PRE, AST, AST_TYPED, MIR, POST | metin ORIGIN origin MODE CURRENT veya NEXT_BUILD | Kaynak izi olan ve uygun turda derlenecek parça | M4 |
| 20 | `EMIT_UNIT` | PRE, AST, AST_TYPED, MIR, POST | ad SOURCE metin [DEPENDENCIES liste] | Kimlikli normal uXBasic birimi; sembol çakışma kontrolü | M4 |
| 21 | `EMIT_ARTIFACT` | PRE, AST, AST_TYPED, MIR, POST | mantıksal_yol CONTENT içerik TYPE tür | out-root altında transaction ile dosya | M4 |
| 22 | `STAGE_AST_PATCH` | AST, AST_TYPED | hedef EXPECT revizyon PATCH işlemler | Tipli AST patch önerisi; doğrudan canlı yazma yok | M6 |
| 23 | `STAGE_MIR_PATCH` | MIR | hedef EXPECT revizyon PATCH işlemler | Gerçek opcode/tiplerle MIR patch önerisi | M6 |
| 24 | `CHECK_PATCH` | AST, AST_TYPED, MIR | transaction | Yeniden analiz + verifier sonucu ve tanılar | M6 |
| 25 | `COMMIT_PATCH` | AST, AST_TYPED, MIR | doğrulanmış_transaction | Güncel ön koşullar da tutuyorsa atomik yeni snapshot | M6 |
| 26 | `REGISTER_PASS` | CONFIG | ad HANDLER rutin READS/WRITES/REQUIRES/INVALIDATES | Bağımlılık grafiğine kayıt; bu kümeler zorunlu kayıt şemasıdır | M6 |
| 27 | `RUN_PASS` | CONFIG, AST, AST_TYPED, MIR | kayıtlı_ad ON snapshot | İlan edilmiş etkiyle gerçek geçiş çalışması | M6 |
| 28 | `INVALIDATE_META` | CONFIG, AST, AST_TYPED, MIR | analizler ON hedef | Otomatik invalidation'a ek kapsam; doğrulamayı atlatamaz | M6 |
| 29 | `DEPENDS_ON` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | dosya/modül/sembol/pass_kimlikleri | Açık build bağımlılık kenarları | M5 |
| 30 | `CACHE_KEY` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | ek_bağımlılık_veya_etiket | Zorunlu girdileri koruyan ek cache girdisi | M5 |
| 31 | `TRACE_META` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | olay [WITH veri] | Invocation/origin/faz içeren iz kaydı | M5 |
| 32 | `EXPLAIN_META` | CONFIG, PRE, AST, AST_TYPED, MIR, POST | komut/sembol/üretim/transaction | Faz, bağlama ve hedef kararının açıklaması | M5 |
| 33 | `REGISTER_CHECK` | CONFIG | ad HANDLER rutin EXPECT şema | Gerçek tasarım/ABI/çıktı kontrolü kaydı | M7 |
| 34 | `RUN_CHECK` | CONFIG, AST_TYPED, MIR, POST | kayıtlı_ad ON veri | Ölçülmüş PASS/FAIL/SKIPPED ve kanıt; SKIPPED başarı değildir | M7 |
| 35 | `COMPARE_TARGETS` | CONFIG, AST_TYPED, MIR, POST | program TARGETS liste ORACLE sözleşme | Gerçek AST/MIR/native/legacy/JS/WASM çıktıları ve ayrışma | M7 |
| 36 | `PROPOSE_PATCH` | POST | mantıksal_hedef DIFF patch ORIGIN origin | Geliştirme sürücüsü için patch artifact'i; canlı binary'yi değiştirmez | M8 |
| 37 | `BOOTSTRAP_CHECK` | POST | başlangıç_derleyicisi SOURCE kaynak PROFILE profil | Geliştirme sürücüsüne doğrulama isteği; gerçek aday/yeniden derleme sonucu gelmeden PASS yok | M8 |

## 4. Özgün 25.10 etki matrisi — doğrudan dayanak

Aşağıdaki özgün metin tarihsel uygulama sonucu içerir. Eski PASS sayıları yeni ölçüm değildir. F30-02/03 hükümleri çelişen geçiş/unsupported yorumlarına üstün gelir.

# Önişlemci yönergeleri: etki matrisi ve işlevlendirme planı — 2026-10-25 (Claude, S-672)

**Karar (Mete, 2026-10-25):** "A seçiyorum: ne gerekiyorsa ve nerede gerekiyorsa tamamı işlevlendirilecek." İlke:
**görevi olmayan yönerge olmayacak.** Bu belge, önceki 64 "KAYIT" yönergesinin her biri için *ne yapacağını, nerede
yapacağını ve nasıl sınanacağını* tanımlar. Kaynaklar: `docs/uxbasic kitap/pck2g.md` (komut başına tek satırlık görev),
`docs/uxb_pck_book/docs_src/24_preprocessor_referansi_genis.md` ve `30_preprocessor_a_b_ve_hedefli_derleme.md`,
`src/preprocessor/PreproesssorB/preprocess_manifest_schema.fbs` ("manifest bölümleri: schema, bundle, entries, files,
assets, blocks, exports, api, routes, capabilities, security, sandbox, wasm, hostImports, features, tests, docs"),
`ai_koordinasyon/META_BIRLESIK_IMALAT_PLANI_20261020.md` (M0: 124 komutun gerçek etki matrisi), `reports/mir_pp_20261020/SONUC.md`
(S-283 tüketici sınırı: "önce kayıtları mevcut gerçek çıktıya bağlamak"), ve S-279/280/281/283/285/319 kayıtları.

## Mimari (neden bu yerlerde?)

Önişlemci iki aşamada iş görür:

* **P — önişlemci zamanı** (`src/preprocessor/preprocess_engine.fbs`): makro/koşul/döngü, dosya okuma, tanı. Yönergenin etkisi kaynak metni ya da
  terminal çıktısı ise burada gerçekleşir.
* **E — çıktı zamanı** (`src/codegen/browser/uxb_browser_artifact_adim14.fbs` ve `jsw --emit-browser` hattı, `wat`/WASM yazıcıları):
  `PreprocessResult` (bloklar, varlıklar, manifest girdileri) paket dosyalarına dönüşür. **S-283'ün tüketici açığı buradadır**: şimdiye
  dek yalnız bloklar ve varlık listesi manifeste yazılıyordu; `manifest` girdileri hiçbir çıktıya girmiyordu.

Yeni ortak parçalar: (1) `PreprocessResult` genişlemesi (kaynak etiketi, bölüm yığını, takma yol tablosu, küçültme/parmak izi bayrakları,
şablonlar, tanı kuyruğu), (2) E aşamasında tek giriş `UXBPreMaterializePackage` (varlık kopyası, veri/JSON/MD/WAT dosyaları, iç içe manifest),
(3) test paketi `tests/preprocessor_effects` (her yönerge için çıktıda gözlenen etki = oracle).

## Etki matrisi

Sütunlar: **Aşama** (P/E), **Etki** (ne olur), **Sınama** (oracle). Yol kuralları: göreli yol, `..` ve sürücü harfi `SAFE_PATHS` ile reddedilir;
`%%OUTDIR` çıktı köküne (`--out-root`) göredir; kaynak dosyalar `%%ASSET_ROOT` (yoksa programın klasörü) altından okunur.

### 1. Tanı
| Yönerge | Aşama | Etki | Sınama |
|---|---|---|---|
| `WARN_META "ileti"` | P | Terminale `WARN: ...` yazar (kaydın yanında) | stdout `WARN` satırı |
| `INFOMETA "ileti"` | P | Terminale `INFO: ...` yazar | stdout `INFO` satırı |
| `DEPRECATED "eski"[, "yeni"]` | P | Genişletilmiş kaynakta `eski` sözcüğü kullanılırsa her satır için uyarı: `DEPRECATED: eski ... yeni kullanın` | kullanılan/kullanılmayan program |
| `EXPANDLIMIT n` | P | FOR/FOREACH/REPEAT tur sınırını `n` yapar (varsayılan 100 000) | `n` altı ok, üstü `PREPROCESSOR_*_ITERATION_LIMIT` |

### 2. Yol ve dosya
| Yönerge | Aşama | Etki | Sınama |
|---|---|---|---|
| `PATH_ALIAS "@ad" AS "yol"` | P | `@ad/...` ile başlayan her yol (`INCLUDE`, `EMBEDTEXT`, `EMBEDBASE64`, `HASHFILE`, `CONFIG_FILE`, `ASSET_*`, `COPY_DIR`, `LICENSEFILE`, `TEMPLATE`) çözülür | `INCLUDE "@lib/x.uxbh"` gerçekten ekler |
| `OUTDIR "klasör"` | E | Paket kökü `<out-root>/<klasör>` olur (`browser/`, `js/`, `wasm/`, `assets/` altında); CLI'daki açık `--html-out` vb. kazanır | dosyalar o klasörde |
| `ASSET_ROOT "klasör"` | P/E | Göreli varlık kaynaklarının okunacağı kök | varlık kök altından kopyalanır |
| `ASSET_COPY/FILE/IMAGE/AUDIO "kaynak"[, "hedef"]` | E | Dosya `browser/<hedef>` altına (sayfanın yanına; `HTMLIMAGE` bağlantıları böyle çalışır) kopyalanır; hedef yoksa kaynağın yolu kullanılır; manifestte `preprocess_assets[]` (`kind,source,target,alias,required,status,final,bytes,hash`); kaynak yoksa uyarı | kopya var, baytlar eşit |
| `ASSET_REQUIRE "kaynak"[, "hedef"]` ve `REQUIRE_ASSET` | E | Kopyalar; kaynak yoksa derleme hatası `ASSET_REQUIRED_MISSING` | eksik dosyada ret |
| `COPY_DIR "kaynak" TO "hedef"` | E | Klasör ağacını `browser/<hedef>` altına özyinelemeli kopyalar | iç içe dosya kopyalanır |
| `LICENSEFILE "dosya"` | E | Paket köküne `LICENSE` olarak kopyalar; manifest `bundle.licenseFile` | dosya var |
| `FINGERPRINT_ASSETS ON` | E | Kopyalanan varlık adlarına içerik parmak izi eklenir (`logo.<fnv8>.png`); manifest özgün→parmak izli eşleme; HTMLIMAGE/AUDIO bağlantıları güncellenir | ad değişir, içerik aynı |
| `MINIFY JS|CSS|HTML ON` | E | İlgili çıktıda yorum/boş satır/baştaki boşluklar atılır (dizgi içi korunur) | boyut küçülür, davranış aynı |

### 3. Paket bildirimleri (manifest + kabuk)
Manifest iç içe JSON olur (`bundle`, `entries`, `files`, `exports`, `api`, `routes`, `capabilities`, `security`, `sandbox`, `features`, `tests`, `docs`, `hostImports`, `assets`, `blocks`).
| Yönerge | Aşama | Etki | Sınama |
|---|---|---|---|
| `BUNDLE_NAME/VERSION/ID`, `AUTHOR`, `LICENSE`, `BUILD_ID` | E | Manifest `bundle.*`; HTML `<title>` ve `<meta name="author|version|license|build-id">` | manifest + HTML |
| `BROWSER_ENTRY "f.html"` | E | HTML giriş dosyasının adı | dosya adı |
| `SCRIPT_ENTRY "f.js"` | E | Kullanıcı JS dosyasının adı ve `<script src>` | dosya adı + etiket |
| `STYLE_ENTRY "f.css"` | E | Toplanan CSS bu dosyaya yazılır, `<link rel=stylesheet>` eklenir | dosya + etiket |
| `DATA_JSON "f.json"` | E | `JSON_SET`/`JSON_ARRAY` verisi bu dosyaya yazılır; kabukta `globalThis.uxbDataPath` | dosya içeriği |
| `CSP "politika"` | E | `<meta http-equiv="Content-Security-Policy">` | HTML etiketi |
| `SECURITY_NOTE "not"` | E | Manifest `security.note[]` (kod anahtarı `security.note.<n>`); HTML yorumu | manifest |
| `SANDBOX_ROOT "klasör"` | E | Paket girdileri (`ASSET_*`, `COPY_DIR`, `LICENSEFILE`) yalnız bu klasörden (programın klasörüne göre) okunabilir; dışarıdaki kaynak `ASSET_SANDBOX_ESCAPE` ile reddedilir (`..` zaten `SAFE_PATHS` ile engelli). Karar: yazma tarafı zaten paket köküne bağlı olduğundan sandbox okuma sınırı olarak uygulandı | dışarıdaki kaynakta ret |
| `CAPABILITY ad ON|OFF` | E | Manifest `capabilities`; kabukta `globalThis.uxbCapabilities` | nesne |
| `EXPORT_BASIC Ad AS "imza"` | E | Kullanıcı işlevi JS'te `globalThis.uxbExports.Ad`, WASM'da `(export "Ad")`; işlev yoksa/ imza uyuşmazsa hata | dışa açılmış |
| `HOST_IMPORT mod.ad AS takma SIG "imza"` | P/E | `WAT_IMPORT` ile aynı kayıt (WASM içe aktarımı) + JS ana makine tablosu | WAT'ta import |
| `API_ENDPOINT Ad YÖNTEM url` | E | Manifest `api`; kabukta `globalThis.uxbApi.Ad(veri)` (`fetch`) | yardımcı işlev |
| `ROUTE ad /yol` | E | Manifest `routes`; kabukta `globalThis.uxbRoutes` ve `uxbRoute(ad)` | tablo |
| `FEATURE ad` | P/E | `FEATURE_AD=1` makrosu (sonraki `%%IF` görür); manifest `features`; `globalThis.uxbFeatures` | makro + manifest |
| `TEST_EXPECT "çıktı"` | E | Manifest `tests.expect[]` ve paket köküne `expect.txt` (beklenen çıktı satırları; dış test sürücüsü bunu okur) | dosya |
| `DOC anahtar "metin"` | E | Manifest `docs`; `README.md` üretilir; `description` → `<meta name="description">` | dosya + meta |
| `GEN_FILE "yol" TÜR` | E | Dosyayı tür doğrulamasıyla bildirir; `GEN_BLOCK` içeriği bu dosyaya yazılır; blok yoksa boş dosya + uyarı | dosya |
| `MANIFEST_SET anahtar = "değer"` | E | Manifeste iç içe yazılır | manifest |
| `MANIFEST_REQUIRE ad` | E | Anahtar yoksa derleme hatası `MANIFEST_REQUIRED_MISSING` | eksikte ret |
| `JSON_SET anahtar "değer"` | E | Veri JSON'una anahtar yazar | dosya |

### 4. Ham bloklar ve şablonlar
| Yönerge | Aşama | Etki | Sınama |
|---|---|---|---|
| `WAT_BEGIN "f.wat"` … `WAT_END` | E | Ham WAT metni `wasm/<f.wat>` dosyasına yazılır (`ALLOW_RAW_WAT`) | dosya |
| `WAT_FUNC_BEGIN ad` … `WAT_FUNC_END` | E | İşlev metni üretilen `output.wat` modülünün içine eklenir | WAT'ta işlev |
| `WAT_EXPORT ad` | E | `(export "ad" (func $ad))` üretilen WAT'a eklenir | WAT'ta export |
| `JSON_BEGIN "f.json"` … `JSON_END` | E | Metin dosyaya yazılır; geçersiz JSON reddedilir | dosya |
| `JSON_ARRAY_BEGIN ad` … `JSON_ARRAY_END` | E | Her satır bir eleman; veri JSON'una `ad` dizisi olarak girer | dizi |
| `MD_BEGIN "f.md"` … `MD_END` | E | `f.md` ve görüntülenebilir `f.html` (başlık, liste, kod, vurgu, bağlantı) yazılır | HTML |
| `MD_SAFE ON|OFF` | E | AÇIK iken Markdown içindeki ham HTML kaçışlanır | `<script>` kaçışlı |
| `MD_CSS "f.css"` | E | Üretilen Markdown HTML'ine bağlanır | `<link>` |
| `SECTION ad` … `ENDSECTION` | P | İçerideki blokların varsayılan bölümü `ad` olur (yığın); içerik normal işlenir | blok `section` |
| `TEMPLATE ad "dosya"` | P | Şablon gövdesi dosyadan yüklenir (dosyasız `TEMPLATE ad` hatadır) | `TEMPLATE_USE` açar |
| `TEMPLATE_BEGIN ad` … `TEMPLATE_END` | P | Gövde şablon olarak saklanır (kaynağa girmez) | — |
| `TEMPLATE_USE ad [INTO "dosya"]` | P/E | `{{ANAHTAR}}` makrolarla doldurulur; `INTO` yoksa kaynakta yerine konur, varsa o dosyaya blok olarak yazılır | çıktı |
| `EMITNOTE "not"` | E | Geçerli hedefin çıktısına yorum olarak yazılır (HTML `<!-- -->`, JS `//`, WAT `;;`) | çıktı |
| `SOURCE_MAP "etiket"` | E | Sonraki blokların çıktısının başına kaynak etiketi yorumu; manifest `blocks[].sourceTag` | yorum |

### 5. Derleyici ilkeleri
| Yönerge | Aşama | Etki | Sınama |
|---|---|---|---|
| `NOZEROVARS ON` | E (kod üretimi) | Yerel değişkenlerin sıfırlanması atlanır (yerel x64: MIR-x64 ve eski AST-x64); manifest `security.programmerResponsible=true` | üretilen assembler'da sıfırlama yok |
| `SECSTACK ON` | E (kod üretimi) | Her rutin çıkışında yığın çerçevesi sıfırlanır (sızıntı önleme) | assembler'da silme var, sonuç aynı |

## Uygulama sonucu (2026-10-25, Claude)

Her satırın etkisi uygulandı ve `tests/preprocessor_effects` (133 vaka) ile sınanıyor; paket `tests/run_all_model_tests.ps1` içinde kayıtlıdır.
Kodun yeri:

| Parça | Dosya |
|---|---|
| Model genişlemesi (şablon, bölüm yığını, bayraklar, varlık sonuçları) | `src/preprocessor/preprocess_meta_model.fbs` |
| P aşaması: tanılar, takma yol, SECTION/TEMPLATE/SOURCE_MAP/MINIFY bayrakları, `MANIFEST_REQUIRE` denetimi | `src/preprocessor/preprocess_engine.fbs`, `PreproesssorB/preprocess_block_scanner.fbs`, `PreproesssorB/preprocess_web_manifest_commands.fbs` |
| E aşaması: varlık kopyası, veri/JSON/Markdown/WAT dosyaları, README/expect.txt, iç içe manifest, küçültme, kabuk parçaları, WAT/JS süsleme | `src/preprocessor/preprocess_package.fbs` (yeni) |
| `OUTDIR`, `BROWSER_ENTRY`, `GEN_FILE` | `src/main_output_contract_bridge.fbs` |
| Sayfa kabuğu, manifest, paketin yazılması, `GEN_BLOCK` yeri | `src/codegen/browser/uxb_browser_artifact_adim14.fbs` |
| `EXPORT_BASIC` denetimi, JS süsleme | `src/backend/backend_web_pipeline.fbs` |
| WAT içe aktarım/işlev/dışa aktarım/not ekleme | `src/codegen/wasm/wasm_emitter.fbs` (çağrı), `preprocess_package.fbs` (metin) |
| `NOZEROVARS` / `SECSTACK` | `src/semantic/mir_lower_stmt_core_split.fbs` (işaretli sıfır başlangıcı `__nzv_`), `src/codegen/x64/mir_x64_codegen.fbs`, `src/codegen/x64/code_generator.fbs` |

Sapmalar ve açık kalanlar:
1. `NOZEROVARS` yalnız açıkça tipi verilmiş sayısal tek değişkenin `DIM` anındaki sıfırlamasını atlar (dizi, metin, nesne, ilk değerli bildirim hariç); yorumlayıcılar/JS/WASM sıfırlamayı sürdürür.
2. `SECSTACK` yerel yuvaları çıkışta sıfırlar; bu "yığının tamamı" değil, derleyicinin izlediği yerel yuvalardır (çağrılan başka işlevlerin kendi çerçeveleri kendi çıkışında silinir).
3. `HOST_IMPORT` bağlama işlevini yazmaz: konak, `globalThis.uxbHostImports["modül.ad"]` altına kendi işlevini koyar; tabloyu ve WASM içe aktarma nesnesini sayfa kurar.
4. Markdown yalnız küçük bir alt kümedir; ham HTML'i `MD_SAFE ON` kaçışlar.
5. Eski AST-x64 yolunda yordam adı `rep` gibi bir NASM öneki ise derleme çöker (S-684); bu önişlemciden bağımsızdır.

## Sınama aracı: `tests/preprocessor_effects`

* **Amaç:** her önişlemci yönergesinin etkisini, derleyicinin ürettiği dosya/çıktı üzerinden sınamak ("görevi olmayan yönerge" geri gelmesin).
* **Girdi:** `run_effects.py` içindeki `case(ad, kaynak, verb=…, files=…, args=…, **beklenti)` kayıtları; her vaka kendi geçici klasöründe koşar.
* **Aşamalar (`verb`):** varsayılan `lex` (P: önişlemci zamanı), `jsw --emit-browser [--emit-wat]` (E: paket), `jsw`; yerel x64 / yorumlayıcı / JS / WASM karşılaştırması için `native=`, `interp=`, `web=` beklentileri.
* **Beklentiler:** `expanded` (genişletilmiş kaynak), `error` (reddedilmeli, tanı kodu geçmeli), `out_has`/`out_lacks` (terminal), `out_files`/`out_files_absent` (çıktı kökü altında desen + bayt), `out_text_has`/`out_text_lacks`, `out_json` (JSON yolu), `cwd_files` (çalışma klasörü altı), `node_check` (`node --check`), `wat2wasm`, `json` (önişlemci sonuç JSON'u).
* **Çalıştırma:** `pwsh -File tests\preprocessor_effects\run_effects_tests.ps1 -Uxb .\bin\uxb_<ad>.exe [-Only <vaka adı parçası>]`; tüm model paketlerinde `tests\run_all_model_tests.ps1 -Only preprocessor_effects`.
* **Çıktı:** terminalde `PASS/FAIL ad` ve `Toplam: n PASS: n FAIL: n`; `reports\preprocessor_effects_<guid>\summary.json` ölçümü (düşen vakaların dosyaları aynı klasöre kopyalanır). Node ve wabt yoksa ilgili denetimler atlanır (geçti sayılır), metin denetimleri sürer.

## Karar noktaları (Mete itiraz edebilir; varsayılanlar uygulandı)

1. `OUTDIR` çıktı köküne (`--out-root`) göredir (CWD'ye değil): çıktı yalıtımı bozulmaz. 2. Eksik varlık: `ASSET_REQUIRE/REQUIRE_ASSET` hata, diğerleri uyarı.
3. `SECTION` artık ham blok yakalamaz, varsayılan bölüm belirler (içerik kaynak olarak işlenir). 4. `TEMPLATE ad` dosyasız hatadır.
5. `NOZEROVARS`/`SECSTACK` yalnız yerel x64 yollarında gerçek etki alır; yorumlayıcılar ve JS/WASM'da yok sayılır (kılavuza yazılır).
6. Markdown yalnız küçük bir alt küme (başlık, paragraf, liste, kod, vurgu, bağlantı) üretir.
