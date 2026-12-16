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
