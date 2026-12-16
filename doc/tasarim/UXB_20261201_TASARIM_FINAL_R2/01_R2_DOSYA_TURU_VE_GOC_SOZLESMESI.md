# R2 — Dosya türleri, uzantı doğrulama ve göç sözleşmesi

Tarih 01.12.2026. Kullanıcı kararları ve uygulama yorumları aşağıda ayrılmıştır. Bu belge kod değişiklik emridir, uygulanmış yama değildir.

| ID | Hüküm | Dayanak |
|---|---|---|
| R2-01 | Doğrudan kaynak girişi yalnız `.bas` ve `.uxb`; uzantı kıyası büyük/küçük harfe duyarsız. | Kullanıcı; kıyas mevcut normalleştirme davranışını korur |
| R2-02 | `.uxbasic` aktif registry ve yardım yüzeyinden kaldırılır; kaynak olarak kabul edilmez. | Kullanıcı |
| R2-03 | `.uxm/.uxmh` aktif uXBasic kaynak/header rolünden çıkar; doğrulanmış uXBasic modülleri `.uxb`, başlıklar `.uxbh` olur. | Kullanıcı |
| R2-04 | `.hx` aktif uXBasic header kayıtlarından kaldırılır. uXm kendi dosya türlerini korur. | Kullanıcı; eski K010 |
| R2-05 | `.uxbh` ve `.uxh` bütün header tüketicilerinde kabul edilir; aynı header rolü, farklı parser yok. `.uxbh` eski `.uxmh` için varsayılan göç hedefidir. | Kullanıcı + iki uzantının aynı semantiği taşıması uygulama yorumu |
| R2-06 | Normal INCLUDE `.uxb/.bas/.uxbh/.uxh` kabul eder. Eski `.bi/.inc` uyumluluğu açıkça kaldırılmadığından korunur; ana giriş değildir. | Kullanıcı + geriye uyumluluk yorumu |
| R2-07 | Ham `%%INCLUDE` ve normal INCLUDE ortak dosya/yol politikası kullanır; mevcut faz ayrımı korunur. | R1 ortak registry; uygulama yorumu |
| R2-08 | Göç içerik doğrulamalı, referanslarla birlikte ve çakışma denetimli olur; gerçek uXm dosyası dönüştürülmez. | Kullanıcı + güvenli imalat yöntemi |
| R2-09 | Tek rol bazlı dosya türü kayıt kaynağı; lexer/parser/PP/CLI/surface/IDE tüketicileri aynı kaynağa bağlanır. | R1 registry ilkesi; uygulama yorumu |
| R2-10 | NASM çıktı yolu hem `.asm` hem `.nasm` kabul eder; ASM/NASM IMPORT mevcut `.asm/.s` yanında `.nasm` kabul edecek. | Kullanıcı + import uyumluluk yorumu |
| R2-11 | `.uxcli` CLI response dosyası olarak surface/help/IDE kayıtlarına eklenir; mevcut bare ve @file davranışı korunur. | Kullanıcı; mevcut kod |
| R2-12 | `--preprocessed-out` çıktı uzantıları tam olarak `.txt/.bas/.uxb/.uxbh`; `.uxh` kendiliğinden eklenmez. | Kullanıcı |
| R2-13 | S-492/D30-30 hedef `--source-kind` seçenekleri `auto|bas|uxb|uxbh|uxh` olarak güncellenir; header rolü execute izni vermez. Header surface çıkışı `.json`. | Mevcut hedefin uyarlanması, bugün çalışan CLI iddiası değildir |
| R2-14 | Kısa kararlar genel+bölüm içi sıra, eski kimlik, durum ve kaynak dayanağıyla tutulur. | Kullanıcı; R1-12 |

## 1. Tarihsel düzeltme ve kapsam sınırı

`docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md` ve `ai_koordinasyon/SORUN_TAKIP.md:6402–6410` (S-492, 25 Mayıs) `.bas` ana, `.uxm` modül, `.uxmh` header tasarımını gerçekten kaydeder. Bu nedenle eski uzantıların tamamını yanlışlıkla eklenmiş saymak doğru olmaz. Son kullanıcı hükmü bunları geçersiz kılar; geçmiş kayıt silinmez. `.hx` için uXm aidiyeti kullanıcı hükmüdür; güncel uXBasic aktif tüketicisi doğrulanmadı. Ayrı uXm parser'ı bu çalışmada yeniden incelenmedi.

Modülün namespace, public/private, fonksiyon/sub, tip ve açıkça izin verilen initialization sözleşmesi uzantı değişse de korunur. `.uxbh/.uxh` başlıklar arayüz, DECLARE, TYPE/ENUM, CONST, ALIAS, USING, namespace ve FFI bildirimlerine ayrılır. S-492 serbest çalışma zamanı PRINT/INPUT/LOOP, dosya G/Ç ve MAIN gövdesini başlıktan yasaklar. R2 yeni bir header gövde özelliği eklemez; eski bildirim odaklı sözleşme korunur. Gövdeli modüller yanlışlıkla header olarak adlandırılmışsa salt uzantı değiştirmek yerine gerçek rolüne göre `.uxb` yap veya bildirim/gövdeyi ayır. Başlık içinde izin verilen bildirimlerin kapsamı mevcut S-492/D30 hedefiyle sınanır; tüm rutin gövdeleri otomatik kabul edilmez.

## 2. Faz ve yol ayrımı

Normal INCLUDE kaynak ve header kabul eden dil işlemi; raw `%%INCLUDE` erken metin işleme yoludur. Mevcut `LexerPathIsBasicSourceInclude` `.bas/.uxb` yolunu raw PP'de engelleyen kontrol içerir. R2 bu faz kuralını kendiliğinden kaldırmaz. `.uxbh/.uxh` header rolü her iki uygun tüketicide tanınır. PP'de sırf bir uzantının `LexerPathIsBasicSourceInclude` fonksiyonundan false dönmesi, genel whitelist doğrulaması anlamına gelmez. Normal INCLUDE erken prelexer tarafından tüketilirse parser doğrulamasını bypass edebilir: ortak kontrol gerçek tüketim noktasına da bağlanır. INCLUDE ile alakasız EMBEDTEXT, ASSET_FILE, belge/dosya okuma gibi artifact işlemlerinin uzantıları bu kaynak kısıtlamasıyla yasaklanmaz.

Dosya arama güvenliği, cycle, include-once, köken ve PATH_ALIAS davranışları korunur. D30-30'un deterministik kaynak dizini/declared roots hedefiyle mevcut working-directory/ancestor fallback arasındaki fark mevcut imalat kuyruğunda doğrulanır; R2 sessizce yeni arama algoritması seçmez. Reddedilen uzantı için dosya içeriğini başka parser'a geçirme veya no-op başarı yasaktır.

## 3. Kaynak değişikliği için emirler (henüz uygulanmadı)

| Tüketici / gerçek kaynak | İmalat görevi |
|---|---|
| `src/build/main_cli_runtime_helpers.fbs:329–344` | `UXBValidateSourcePathPolicy`: `.uxm` çıkar, yalnız `.bas/.uxb` aktif giriş; iki header için uygun ret. |
| `src/parser/parser/parser_path_validation_helpers.fbs:22–63` | INCLUDE ve IMPORT rol listeleri ortak kayıtla değiştir; `.uxmh` çıkar, `.uxh` ve `.nasm` doğru role girer; yol güvenliğini bozma. |
| `src/parser/parser/parser_stmt_decl_core.fbs:21–47` ve ilgili IMPORT helper | İkinci doğrulama listesi ortak kaynağa delege edilir. |
| `src/preprocessor/preprocess_engine.fbs:1307–1324,1357–1459,2670,3111–3117,3313` | Gerçek INCLUDE açma noktasında role/faza göre doğrula. Ham PP ayrımı, cycle ve source origin korunur. |
| `src/cli/cli_output_contract_adim41.fbs:40–51,68–81` | Tek beklenen suffix yerine seçenek başına izinli suffix seti. NASM için asm/nasm; preprocessed için txt/bas/uxb/uxbh. Diğer çıktıların kısıtları genişletilmez. |
| `src/cli/cli_registry_adim41.fbs:411,605,1005` | `--emit-x64-nasm-out`, `--preprocessed-out`, `--x64gen-out` kayıtları, help, actual output validator uyumlu olsun. Alias aynı işleve yönelsin. |
| `src/main_output_contract_bridge.fbs:257,438–439,485–486` | Gerçek writer, varsayılan `preprocessed.uxb`, metadata ve doğrulama eşlenir. |
| `src/runtime/project_output_policy.fbs:76–77` | `.asm/.nasm` çıktı güvenliğini koru; burada tanınması diğer validator'da kabul kanıtı değildir. |
| `src/surface/uxb_surface_registry.fbs:53–67,683–690,1010–1017` ve `src/mir/mir_surface_registry.fbs:18–20` | Eski uzantı kayıtları aktif yüzeyden çıkar. Tüm layer bridge/registry tüketicilerine ortak role metadata ver; ayrı liste sürdürme. |
| `src/cli/cli_response_file.fbs:60–66` | `.uxcli` meta kaydı, mevcut ayrıştırma davranışı ve depth korunur; dosya program olarak parse edilmez. |
| D30-30 CLI hedefi | `--source-kind`, `--include-path`, `--emit-header-surface-json-out` destek durumunu kaynakla sınayıp hedef sözleşmeyi tamamla. Eski selector değerlerini kaldır. |
| IDE, build scripts, manifest, docs, test fixture | Yeni dosya adları ve aktif örnekler eşleştirilir; tarihsel kanıt metinleri değiştirilmez. |

Bu liste başlangıç noktasıdır. `05_UZANTI_REFERANSLARI.tsv` içindeki 4210 satırın tamamı düzenlenecek kod değildir; tarihsel metin, harici kaynak ve yanlış pozitifler ayrıca sınıflandırılır. Yerel ağacın eksik kısımlarında da aynı arama yapılır.

## 4. Göç planı

Arşivde iki `.uxm` dosyasının içerikleri uXBasic FUNCTION kodudur:

- `docs/uxbasic_5_cilt/examples/cilt3/03_wasm_sayisal_modul.uxm` → `.uxb`
- `docs/uxbasic_5_cilt/examples/projects/hibrit_pano/01b_wasm_skor_modulu.uxm` → `.uxb`

Tam yol, hedef varlığı ve SHA-256 `05B_DOSYA_GOC_ADAYLARI.tsv` içinde. Fiziksel göç yapılmadı. Bu arşivlerde `.uxmh` fiziksel dosyası yok; çok sayıda `include/modules/*.uxmh` referansı mevcut, ancak include/modules dizini verilmemiş. Tam yerel ağaçta her `.uxmh` içerik rolü kontrol edilerek `.uxbh` yapılır; yanlış etiketlenmiş gövdeli kaynak ayrılır. `.uxh` alternatif yeni header uzantısıdır; hangi eski header'ın ona dönüşmesi gerektiği ayrıca gerekçelendirilmedikçe `.uxbh` kanonik göç hedefidir.

1. Önce yalnızca aday listesi ve içerik/target collision raporu üret. Git izlenen dosyalarda rename kullan. Aynı adlı hedef varsa otomatik ezme.
2. Gerçek uXm kaynaklarını, vendored harici kodu, tarihsel arşivi dışarıda bırak.
3. Aktif referansları, include yollarını, script ve IDE ayarlarını, manifestleri, fixture'ları atomik değiştir.
4. Ortak registry ve doğrulayıcıyı aynı değişiklikte güncelle. Deprecated uzantıya sessiz fallback yok.
5. Kabul testleri ve tüm backend kapıları doğrulanmadan S-492 veya ilgili issue kapatılmaz.

## 5. Kabul testleri (hedef, çalıştırılmadı)

| Test | Beklenti |
|---|---|
| `uxb` ana giriş `.bas`, `.uxb`, büyük harfli eşleri | Geçerli içerikte kabul |
| Ana giriş `.uxbh/.uxh/.bi/.inc/.uxm/.uxmh/.uxbasic/.hx/.uxcli` | Kaynak olarak ret; `.uxcli` CLI giriş rotası bundan ayrıdır |
| Normal INCLUDE `.bas/.uxb/.uxbh/.uxh`; legacy `.bi/.inc` | Geçerli içerikte kabul; header yan etkileri ayrı ret |
| Normal ve erken INCLUDE eski `.uxm/.uxmh/.hx/.uxbasic` | Aktif uXBasic kaynak/header rolünde açık ret |
| Raw PP INCLUDE `.bas/.uxb` | Eski faz kısıtı korunur |
| Raw PP header `.uxbh/.uxh` | Aynı rol ve mevcut güvenli yol kuralları |
| Header serbest MAIN/PRINT/OPEN | S-492 header policy tanısı; çıktı suffix'inden izin türemez |
| `--preprocessed-out` dört suffix | Dosya doğru içerikle yazılır; diğer suffix ret |
| `--emit-x64-nasm-out` / `--x64gen-out` `.asm/.nasm` | Aynı NASM artifact; başka suffix ilgili policy ile ret |
| ASM/NASM IMPORT `.asm/.s/.nasm` | Rol doğrulaması geçer; assembler sonucu ayrıca doğrulanır |
| `.uxcli` ve `@file` | Mevcut argv ayrıştırması, nested file sınırı, hatalar |
| Source-kind/actual role çelişkisi | Açık tanı; header execute bypass olmaz |
| Göçten sonra eski aktif referans | Sıfır; tarihsel belgedeki eski uzantılar korunur |
| INCLUDE cycle, missing, relative escape | Var olan güvenlik/diagnostic sözleşmesi korunur |
| AST/MIR/iki x64/JS/WAT-WASM | Aynı kaynak kabulü ve gözlenebilir dil davranışı; hedefe özgü unsupported ayrı tanı |

Testler burada tarif edildi; hiçbir compiler binary çalıştırılmadı. R2'nin tamamlanması kaynak uygulayıcısının işidir.
