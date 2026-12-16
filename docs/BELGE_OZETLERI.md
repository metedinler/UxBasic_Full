# Belge özetleri (uXBasic)

Üretim: `python tools/maintenance/uxb_context_index.py ozet` (2026-12-11 21:56). **Otomatik çıkarımdır, okuma değildir:** başlık, dosya adındaki (yoksa dosyanın) tarih, ilk düz paragraf, ana bölüm başlıkları, geçen S-kayıtları ve `◇ HEDEF` sayısı. Hangi belgeyi açacağınızı bulmak için önce burada arayın; içerik araması için `uxb_context_index.py search "..."`. Aynı içerikli kopyalar ilk yolun altında listelenir. Elle düzenlemeyin; belgeler değişince yeniden üretin.

Toplam 871 benzersiz belge, 619 kopya.

## İçindekiler

- [.](#) — 9 belge
- [uxb](#uxb) — 78 belge
- [uxb/ai_koordinasyon](#uxb-ai-koordinasyon) — 65 belge
- [uxb/ai_koordinasyon/gelen_yamalar](#uxb-ai-koordinasyon-gelen-yamalar) — 31 belge
- [uxb/doc/analiz](#uxb-doc-analiz) — 3 belge
- [uxb/doc/tasarim](#uxb-doc-tasarim) — 81 belge
- [uxb/docs](#uxb-docs) — 144 belge
- [uxb/docs/adim41_cli_contract](#uxb-docs-adim41-cli-contract) — 4 belge
- [uxb/docs/adim42_source_driven](#uxb-docs-adim42-source-driven) — 3 belge
- [uxb/docs/adim_referans](#uxb-docs-adim-referans) — 32 belge
- [uxb/docs/ast](#uxb-docs-ast) — 9 belge
- [uxb/docs/control](#uxb-docs-control) — 4 belge
- [uxb/docs/docs](#uxb-docs-docs) — 20 belge
- [uxb/docs/kitaplar](#uxb-docs-kitaplar) — 16 belge
- [uxb/docs/layout](#uxb-docs-layout) — 8 belge
- [uxb/docs/matrix](#uxb-docs-matrix) — 8 belge
- [uxb/docs/mir](#uxb-docs-mir) — 1 belge
- [uxb/docs/patches](#uxb-docs-patches) — 2 belge
- [uxb/docs/semantic](#uxb-docs-semantic) — 6 belge
- [uxb/docs/tasarim](#uxb-docs-tasarim) — 64 belge
- [uxb/docs/type](#uxb-docs-type) — 3 belge
- [uxb/docs/uxb_pck_book](#uxb-docs-uxb-pck-book) — 72 belge
- [uxb/docs/uxbasic kitap](#uxb-docs-uxbasic-kitap) — 21 belge
- [uxb/docs/uxbasic_5_cilt](#uxb-docs-uxbasic-5-cilt) — 35 belge
- [uxb/docs/uxbasic_pck_kitaplar](#uxb-docs-uxbasic-pck-kitaplar) — 141 belge
- [uxb/docs/uxjsruntime](#uxb-docs-uxjsruntime) — 5 belge
- [uxb/spec](#uxb-spec) — 6 belge

## .

### AGENTS.md
`AGENTS.md` · 2026-12-11 · 2 KB  
**uXBasic development**  
The active compiler repository is `uxb/`; this directory also contains archives, packages and RAG sources. Do not treat their copies as active compiler inputs.  
### README.md
`README.md` · 2026-09-24 · 1 KB  
**uXBasic**  
uXBasic is a BASIC-family compiler and runtime project with canonical MIR, native x64, JavaScript/WASM targets, extensible library types, and native library providers.  
Bölümler: Public files · License  
### README_TOOLCHAIN.md
`README_TOOLCHAIN.md` · 2026-06-03 · 4 KB  
**UXBc Toolchain Yerlesimi**  
Bu dosya sonraki ajanlarin da her zaman once okuyacagi kalici toolchain kaydidir.  
Bölümler: Kanonik repo-ici beklenen yollar · 2026-05-25 dogrulanmis kurulu araclar · Calistirma sirasi · Notlar · Gerekirse kurulum  
### UXBc_MIMARI_ANALIZ_VE_YOL_HARITASI.md
`UXBc_MIMARI_ANALIZ_VE_YOL_HARITASI.md` · 2026-05-29 · 24 KB  
**UXBc (uXBasiC) — Mimari Analiz, Güçlü/Zayıf Yanlar ve Tamamlanma Yol Haritası**  
**Tarih:** 2026-05-25 **Git Deposu:** https://github.com/metedinler/uXBasic.git **Kanonik Kaynak:** `UXBc/uxb/src` **Dil:** FreeBASIC (`.fbs` = FreeBASIC kaynak; `.bas` = ana giriş noktası)  
Bölümler: 1. Genel Bakış · 2. Mimari Katman Haritası · 3. Güçlü Yanlar · 4. Zayıf Yanlar ve Riskler · 5. Keyword Kapsam Durumu · 6. Eksik ve Tamamlanması Gerekenler · 7. Olgunluk Matrisi · 8. Önerilen Tamamlanma Sırası  
### UXBc_EKSIK_KONTROL_RAPORU.md
`UXBc_EKSIK_KONTROL_RAPORU.md` · 2026-05-29 · 1 KB  
**UXBc Eksik Kontrol Raporu**  
Bu paket `uxb(2).zip` içinden temizlenerek hazırlanmıştır.  
Bölümler: Düzeltilen net eksikler · Hâlâ gerçekçi sınırlar · Temizlik durumu · Prompt-3 MIR x64 genişletme notu · Son ek: BIGF / BIGD / BALL runtime  
### lexer parser planlamalar.md
`lexer parser planlamalar.md` · 2026-05-28 · 11 KB  
**Her node visit'te**  
Lexer / Parser 268 surface tanındı AST Contract 80 BROKEN — eksik sözleşme HIR katmanı 152 MISSING — kopuk Semantic / Type 110 BROKEN (recheck) Layout 135 node — PASS Scope / Symbol Bağımsız, yeterli İki ayrı MIR execution yolu — hangisi canonical? semantic/mir_evaluator.fbs 1950 satır — aktif, eski yol interpreter/...  
Bölümler: 1. Genel Mimari Değerlendirmesi · 2. Güçlü Yönler · 3. Zayıf Yönler ve Eksiklikler · 4. İyileştirme Önerileri (Kod Gerçeğinden Sapmadan) · Özet Tavsiyeler · 1. Lexer Katmanı Yüzey Analizi (Gerçek Kod) · 2. Compiler Kırılma Riskleri (Öncelik Sırasıyla) · 3. Tamamlama Önerileri (Kod Odaklı, Minimal Değişim)  
### Yani plan.md
`Yani plan.md` · 2026-05-28 · 248 KB  
**uXBasic Compiler — Derinlemesine Analiz ve Endüstriyel Yol Haritası**  
Proje kayda değer bir olgunluk seviyesinde. Lexer, parser, AST, semantic pass, HIR taslağı, MIR modeli + lowering, MIR verifier, AST + MIR interpreter, x64 NASM codegen (~5 143 satır), JS ve WASM/WAT backend'leri, runtime service dispatcher ve VSCode extension mevcut. Surface registry 1 114 satır. Adım planları (1–6...  
Bölümler: BÖLÜM 0 — Sistemin Gerçek Durumu (Özet) · BÖLÜM 1 — Katman Katman Eleştiri · Hangisi daha doğru? · Doğru karar · Benim önceki düzeltmem nasıl revize edilmeli? · En sağlam çözüm · Kısa hüküm · 3.1 Sembol sistemi ayrı  
### UXBc_KULLANIM_KILAVUZU.md
`UXBc_KULLANIM_KILAVUZU.md` · 2026-05-25 · 1 KB  
**UXBc Kullanım Kılavuzu**  
FreeBASIC klasörü:  
Bölümler: 1. Toolchain yerleştir · 2. Compiler derle · 3. Basit test çalıştır · 4. JSON çıktıları üret · 5. FP runtime DLL üret · 6. FP policy kontrol · Son ek: BIGF / BIGD / BALL runtime  
### UXBc_DOSYA_AGACI_AMACLARI.md
`UXBc_DOSYA_AGACI_AMACLARI.md` · 2026-05-25 · 1 KB  
**UXBc Klasör Ağacı ve Amaçları**  
`build_64.bat`: FreeBASIC ile ana compiler wrapper'ını derler. `build_compiler_64.bat`: kısa yol; `uxb/compiler/scripts/build_uxb_main_64.bat` çağırır. `run_uxb_ast.bat`: bir `.bas/.uxb` dosyasını AST interpreter ile çalıştırır. `run_uxb_mir.bat`: bir `.bas/.uxb` dosyasını MIR interpreter ile çalıştırır. `install_vs...  
Bölümler: Kök dosyaları · `uxb/src` · `uxb/compiler` · `uxb/runtime_ext` · `uxb/tests` · `uxb/tools` · `uxb/vscode-extension` · `uxb/docs`  

## uxb

### YAPAY_ZEKA_KURALLARI.md
`uxb/YAPAY_ZEKA_KURALLARI.md` · 2026-12-11 · 8 KB · ◇ HEDEF ×1  
**uXBasic — yapay zekâ çalışma kuralları (Claude, Codex ve diğerleri)**  
Bu belge **tek** kural kaynağıdır. `AGENTS.md`, `CLAUDE.md` ve `UXBc/AGENTS.md` yalnız buraya işaret eder. Kural değişirse burada değişir; başka yere kopyası yazılmaz. Kuralların sahibi Mete'dir (son kaynak: 2026-12-11 iletisi). Daha yeni açık bir Mete kararı eski kuralı geçersiz kılar; o karar buraya işlenir.  
Bölümler: 0. Başlarken (her oturum) · 1. Kod yazmadan önce · 2. Yasaklar · 3. Nerede kodlanır · 4. Mimari ilkeler (R2 hedefi) · 5. Dosya bölme ve yeniden adlandırma · 6. Sürüm numarası (zorunlu) · 7. Testler  
### CLAUDE.md
`uxb/CLAUDE.md` · 2026-12-11 · 0 KB  
**uXBasic (uxb) — Claude girişi**  
Bütün kurallar tek belgede: @YAPAY_ZEKA_KURALLARI.md Sonra `ai_koordinasyon/DEVIR_TESLIM.md`'yi oku.  
### AGENTS.md
`uxb/AGENTS.md` · 2026-12-11 · 0 KB  
**uXBasic (uxb) — ajan girişi**  
Bütün kurallar tek belgede: [YAPAY_ZEKA_KURALLARI.md](YAPAY_ZEKA_KURALLARI.md). Önce onu, sonra `ai_koordinasyon/DEVIR_TESLIM.md`'yi oku.  
### CODEX_CLAUDE_S030_CANLI_20261105.md
`uxb/CODEX_CLAUDE_S030_CANLI_20261105.md` · 2026-11-05 · 5 KB  
**CODEX_CLAUDE_S030_CANLI_20261105**  
Kaynak freeze SHA tekrar doğrulandı: `runtime_ext/uxffi/uxffi.c` `93126aa899d0232f19ad8b004b06fad86b31fadd7e56efb377d7c8894ef35add`; değişmeyen `uxffi.h` `97c287e2bf0da1083940cd45d5e7c3dc3076d6d40860a0e1a24c646003e9854d`. Test sahibine normal+probe ikiliyi bu kaynakla üretme ve tek sahip olarak ölçme işi devredildi;...  
Bölümler: 18 Kasım 2026 — P13-c test matrisi genişletildi ve freeze devredildi · 18 Kasım 2026 — P13-a koşullu CFG dalı için kaynak düzeltmesi bekliyor · 18 Kasım 2026 — doğrulayıcı düzeltmesi: P13-a helper ayrımı · 18 Kasım 2026 — P13-c ikili eşleşmesi ve motor sözleşmesi sürüyor  
S-kayıtları: S-030, S-227  
### yapilanlar.md
`uxb/yapilanlar.md` · 2026-09-24 · 37 KB  
**Yapilanlar**  
OOP-P1 fazi icin R3.O2 mini iterasyonu tamamlandi: CONSTRUCTOR ve DESTRUCTOR yapilari parser'da zaten var, runtime validation eklendi, test baseline kuruldu.  
Bölümler: 2026-04-13 · 2026-04-12 · 2026-04-11 · 2026-04-08 · Commit Kaydi · 2026-04-11 · 2026-04-08 (Ek Calisma) · 2026-04-08 (Cok Ajanli Teknik Faz)  
### uxbasic_mimari.md
`uxb/uxbasic_mimari.md` · 2026-09-24 · 7 KB  
**uXBasic Compiler Mimarisi**  
uXBasic su an cok katmanli bir compiler + interpreter mimarisine sahip:  
Bölümler: 1. Genel Bakis · 2. Dizin Bazli Katmanlar · 3. Derleme Akisi · 4. CALL(DLL) ve IMPORT Mimarisi · 5. x64 Build Lane'in Guncel Durumu · 6. Su Anki Gucler · 7. Su Anki Sinirlar · 8. Tavsiye Edilen Kullanım Modeli  
### plan.md
`uxb/plan.md` · 2026-09-24 · 9 KB  
**uXBasic Fazli Operasyon Plani**  
Tarih: 2026-04-11 Kapsam: Dilin tum katmanlarindaki eksikleri sistematik olarak kapatma plani  
Bölümler: 1) Referans Dokumanlar · 1.1) Kanonik Dokuman Modeli · 1.2) Bugun Bitirme (2026-04-20) - Tek Kritik Yol · 2) Fazlar · 3) Sayisal Oncelik ve Birliktelik · 4) Isletim Kurali · 4.1) Son Oneriler Zorunlu Raporlama Kurali · 5) Otonom Cok Ajanli Paralel Isletim  
### pek2.md
`uxb/pek2.md` · 2026-09-24 · 24 KB  
**uXBasic Teknik El Kitabi (pek2.md)**  
Bu belge, proje gercegini tek yerde toplamak icin yazildi.  
Bölümler: 0) Bu Belgenin Sozlesmesi · 1) Projede Nerede Kalindi? · 2) Belgeler Arasi Farklar ve Celiski Cozumu · 3) Lexical Katman (Token Kurallari) · 4) Expression Sistemi · 5) Komutlar (Statement) - Sistematik Rehber · 5.1 Temel Komutlar · 5.2 Atama ve Sayac Komutlari  
### pek.md
`uxb/pek.md` · 2026-09-24 · 23 KB  
**uXBasic Teknik Kitap (pek.md)**  
Bu dokumanin amaci, proje gercegini parser ve test kaynaklarindan cikartip tek yerde, celiskisiz ve sistematik halde sunmaktir.  
Bölümler: 0. Amac ve Okuma Sekli · 1. Projede Nerede Kalindik? (Durum Ozeti) · 2. Mevcut Dokumanlara Elestirel Degerlendirme · 3. Dil Cekirdegi: Lexer ve Parser Gercegi · 4. Statement Komut Referansi (Syntax + Ornek) · 4.0 Atama ve ifade tabanli statementlar · 4.1 Kontrol akis komutlari · 4.2 Deklarasyon ve program yapisi komutlari  
### inceleme.md
`uxb/inceleme.md` · 2026-09-24 · 23 KB  
**PCK2.MD Uyum Incelemesi (Kod + Dokumantasyon + Test Plani)**  
Tarih: 2026-04-21 Kapsam: PCK2.MD dosyasinin bastan sona okunmasi (1-4548), mevcut kod tabani (`src/*`), test manifest/plani (`tests/manifest.csv`, `tests/plan/command_compatibility_win11.csv`) ve ana dokumanlar (`PCK4.md`, `ProgramcininElKitabi.md`) ile karsilastirma.  
Bölümler: 1) Yurutme Ozeti · 2) Metodoloji · 3) Kritik Bulgular (Yuksek Oncelik) · 4) Komut/Syntax Uyum Matrisi (Ozet) · 5) PCK2 Icindeki Yapisal Sorunlar · 6) Belge Bazli Uyum Durumu · 7) Sonuc · 8) Aksiyon Onerisi (Kisa)  
### analiz.md
`uxb/analiz.md` · 2026-09-24 · 21 KB  
**Ajan Analizleri (Kelimesi Kelimesine)**  
Şimdi tam görseli oluşturabilirim. Bulguları kompakt rapor halinde sunuyorum:  
Bölümler: Ajan Analizi 1 - Stride completion audit · FOR EACH Pointer İterasyonunda elemStrideBytes Semantiği — Tamamlanma Kanıtı · Ajan Analizi 2 - Width diagnostics audit · **Hata Mesaj Formatı** (layout.fbs) · **Test Kasları** (run_memory_width_semantics.bas) · **Backward Uyumluluk** (WIDTH MISMATCH substring) · **Bilgiler Kaynağı** · Ajan Analizi 3 - Stride fail-fast vectors audit  
### WORK_QUEUE.md
`uxb/WORK_QUEUE.md` · 2026-09-24 · 16 KB  
**uXbasic Work Queue (Plan-Aligned)**  
Kanonik kural plan.md dosyasindadir: Her teslim/yanit sonunda Son oneriler bolumu zorunludur. Bu bolumde, mevcut prompt istek durumu ve onceki promptlardan kalan eksikler birlikte raporlanir.  
Bölümler: Capraz Not (Plan Uyum) · Sira 1 - Parser Cekirdegi · Sira 2 - Legacy Davranis Portu · Sira 3 - Syntax Geçis Kurallari · Sira 4 - Timer Genisletmesi · Sira 5 - Dogrulama · Sira 6 - Gercek AST Uretimi · Sira 7 - Dinamik Token Yonetimi  
### UBASIC031_RAPOR.md
`uxb/UBASIC031_RAPOR.md` · 2026-09-24 · 9 KB  
**ubasic031 Klasor Raporu**  
`ubasic031`, oyun klasoru degil; UltraBasic adli QB benzeri bir derleyici ve onun runtime (ASM) altyapisidir.  
Bölümler: Nedir? · Ne ise yarar? · Klasor Icerigi (Ana Bilesenler) · Derleme Akisi (Ozet) · Not · Kisa Ozet · Bu Klasor Ne Ise Yarar? · Tam Yapi Duzeni  
### THIRD_PARTY_NOTICES.md
`uxb/THIRD_PARTY_NOTICES.md` · 2026-09-24 · 0 KB  
**Third-Party Notices**  
uXBasic may interoperate with or distribute builds containing third-party software, including (depending on the selected build) FreeBASIC, Wasmtime, SDL3, raylib, GSL, OpenBLAS, DuckDB, ONNX Runtime, Lua, libuv, TBB, zlib, OpenSSL, and other runtime components.  
### START_HERE.md
`uxb/START_HERE.md` · 2026-09-24 · 2 KB  
**uXBasic Baslangic Rehberi**  
Bu dosya bilgisayari cok iyi bilmeyen ama uXBasic'i denemek isteyen kisi icin yazildi.  
Bölümler: 1. Gerekli programlar · 2. Hangi dosyayi acacagim · 3. Ilk program nasil yazilir · 4. Compiler nasil derlenir · 5. Yazdigim `.bas` dosyasini nasil calistiracagim · 6. Hazir denenecek ornekler · 7. Grafik arayuz su an calisiyor mu · 8. Sonuclari nerede gorecegim  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/START_HERE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/START_HERE.md`  
### SPONSORING.md
`uxb/SPONSORING.md` · 2026-09-24 · 1 KB  
**Neden uXBasic'a Sponsor Olunmali**  
uXBasic, BASIC'in sadeligini korurken modern Windows dunyasina yeniden tasimayi hedefleyen bir compiler projesidir.  
Bölümler: Kisa anlatim · Sponsor icin neden anlamli · Bugunku durum · Sponsor destegi ile neleri hizlandirabiliriz? · ozet  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/SPONSORING.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/SPONSORING.md`  
### ProgramcininElKitabi.md
`uxb/ProgramcininElKitabi.md` · 2026-09-24 · 7 KB  
**uXBasic Programcinin El Kitabi**  
Bu dokuman parser gercegi + test plani uzerinden standardize edilmis tek referanstir. Hedef profil: Windows 11 x64.  
Bölümler: 1. Amac · 2. Lexer Gercegi ve Yazim Kurali · 3. Tip Sistemi (Parser Builtin) · 4. Parser Uyumlu Standart Soz Dizimi · 5. Intrinsic Fonksiyon Imzalari (Parser Validation) · 6. Parser Uyumlu Ornekler · 7. Komut Durum Matrisi (Ozet) · 8. Bilincli Olarak Kaldirilan Hatali/Karmasik Kullanimlar  
Aynı içerik: `uxb/ProgramcininElKitabi.standardized.md`  
### ProgramcininElKitabi x.md
`uxb/ProgramcininElKitabi x.md` · 2026-09-24 · 103 KB  
**ProgramcininElKitabi**  
uXBasic, UBASIC031 kod tabaninin modern Windows ortaminda yasamasini hedefleyen bir derleyici modernizasyon projesidir. Bu projenin temel amaci, BASIC ailesinden gelen pratik yazim dilini korurken, derleme zincirini bugunun platform gereksinimlerine uygun hale getirmektir. QBasic benzeri yazim disiplini sayesinde he...  
Bölümler: Giris · Tesekkur Ve Tarihsel Hikaye · uXBasic Calisma Kurallari · Syntax Ve Operator Kurallari · Tip Sistemi (Planli Ve Desteklenen) · Komut Ve Fonksiyon Katalogu · Build Ve Dagitim Notlari · Sozlesme Ozet Ceklisti  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi x.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi x.md`  
### Programcinin Cep Kitabi.md
`uxb/Programcinin Cep Kitabi.md` · 2026-09-24 · 124 KB  
**uXBasic Teknik Kitap (pck.md)**  
uXBasic, Windows 11 (64-bit) için tasarlanmış, yüksek performanslı ve düşük seviyeli donanım erişimi sunan bir sistem programlama dilidir. Bu belge, uXBasic'in hem kullanıcıları (programcılar) hem de geliştiricileri (compiler mimarları) için bu belge tek ve mutlak doğru kaynaktır. Dilin tasarımından sözdizimine, ver...  
Bölümler: 0.1 Niyet ve Kapsam · 0.2 Belge Yapısı ve Kullanımı · 0.3 Terminoloji ve Teknik Terimler · 0.4 Sürüm ve Güncelleme Politikası · 0.5 Geri Bildirim ve Katkı Sağlama · 0.6 Güvenlik ve Sorumluluk Reddi · 0.7 Lisans ve Telif Hakları · 0.8 Kısaltmalar ve Semboller  
### PEK3.MD
`uxb/PEK3.MD` · 2026-09-24 · 18 KB  
**uXBasic Teknik El Kitabi**  
Surum Tarihi: 9 Nisan 2026 Hedef Profil: Windows 11 x64 Belge Sinifi: Ana Referans Dokuman  
Bölümler: Icindekiler · 1. Onsoz · 2. Tesekkur · 3. Belgenin Kapsami ve Sozlesmesi · 4. Dogrulama Hiyerarsisi ve Celiski Cozum Protokolu · 5. Dilin Temelleri (Kisa, Tekil, Normatif) · 6. Parser-Semantik-Runtime Uyum Matrisi · 7. Komut ve Fonksiyon Tablolari  
### PCK5.md
`uxb/PCK5.md` · 2026-09-24 · 11 KB  
**PCK5 - uXBasic Onayli Dil Yuzeyi ve Ornekler**  
Bu belge "planlanan dil"i degil, repoda kod ve testlerle dogrulanmis ya da bu turdaki compiler build lane'i ile teyit edilmis yuzeyi toplar.  
Bölümler: 1. Kapsam · 2. Program Yapisi · 3. Komutlar · 4. Dahili Fonksiyonlar · 5. Operatorler · 6. Degiskenler · 7. Veri Tipleri · 8. Veri Yapilari  
### PCK4.md
`uxb/PCK4.md` · 2026-09-24 · 26 KB  
**uXBasic Programci ve Mimar Kitabi (PCK4)**  
Bu belge uXBasic dilinin mevcut parser/semantic/runtime gercegine gore hazirlanmis resmi teknik ozet ve yol haritasidir.  
Bölümler: 1. Dil Ozeti ve Soz Dizimi Tablolari · 2. uXBasic Derleyici ve Runtime Mimarisi · 3. UXSTAT: Ilk Resmi uXBasic DLL (Istatistik Modulu) · 4. Uygulama Plani: UXSTAT-0 -> UXSTAT-1 · 5. Kapanis · 6. Baslangictan Ileriye uXBasic Egitim Bolumu · 7. Append-Only Komut Referansi (Detayli) · 8. Append-Only Fonksiyon Referansi (Detayli)  
### PCK3.MD
`uxb/PCK3.MD` · 2026-09-24 · 12 KB  
**uXBasic Programcinin Cep ve Muhendislik Kitabi (PCK3)**  
Bu belge, PCK2 merkez alinarak hazirlandi. Hedef: yeni baslayandan compiler gelistiricisine net yol sunmak.  
Bölümler: Icindekiler · 1) Hedef, Kapsam, Yontem · 2) Yazim Kurallari ve Dil Sozlesmesi · 3) Anahtar Kelime Siniflari · 4) Temel Syntax ve Calisma Ornekleri · 5) Runtime Hata Kodlari ve Fail-Fast Modeli · 6) uXBasic Mimarisi: Modul Modul Calisma Mantigi · 7) Sifirdan Compiler Kurma Dersi (uXBasic Yol Haritasi)  
### PCK2.MD
`uxb/PCK2.MD` · 2026-09-24 · 236 KB  
**uXBasic Programcinin El Kitabi**  
Bu dokuman parser gercegi + test plani uzerinden standardize edilmis tek referanstir. Hedef profil: Windows 11 x64.  
Bölümler: 1. Amac · 2. Lexer Gercegi ve Yazim Kurali · 3. Tip Sistemi (Parser Builtin) · 4. Parser Uyumlu Standart Soz Dizimi · 5. Intrinsic Fonksiyon Imzalari (Parser Validation) · 6. Parser Uyumlu Ornekler · 7. Komut Durum Matrisi (Ozet) · 8. Bilincli Olarak Kaldirilan Hatali/Karmasik Kullanimlar  
### LICENSE.md
`uxb/LICENSE.md` · 2026-09-24 · 2 KB  
**uXBasic Source-Available License 1.0**  
Copyright (c) 2026 Mete Dinler. All rights reserved except for the limited permissions expressly granted below.  
Bölümler: 1. Free scientific and personal use · 2. Source changes require permission · 3. Commercial and sponsored use · 4. Redistribution of an unmodified copy · 5. No warranty · 6. Third-party components · 7. Contact  
### LICENSE-TR.md
`uxb/LICENSE-TR.md` · 2026-09-24 · 2 KB  
**uXBasic Kaynak-Kullanilabilir Lisans 1.0**  
Telif hakki (c) 2026 Mete Dinler. Asagidaki sinirli izinler disinda tum haklar saklidir. Bu metin OSI onayli bir acik kaynak lisansi degildir.  
Bölümler: Ucretsiz bilimsel ve kisisel kullanim · Kaynak kodu degisikligi · Ticari kullanim ve sponsorluk · Degistirilmemis kopya · Garanti yoktur · Ucuncu taraf bilesenleri  
### DESIGN-RIGHTS-RESERVED.md
`uxb/DESIGN-RIGHTS-RESERVED.md` · 2026-09-24 · 0 KB  
**uXBasic Design Rights Notice**  
The uXBasic language design, architecture, terminology, type-system concepts, canonical MIR contracts, first-class library-type model, memory model, and associated design documents are proprietary intellectual work of Mete Dinler.  
### COMPILER_TODO.md
`uxb/COMPILER_TODO.md` · 2026-09-24 · 2 KB  
**Compiler Command Coverage TODO**  
Bu not, `src` taramasi sonrasinda compiler katmanlarinin mevcut durumunu ve bu turde yapilan kapatma islerini ozetler.  
Bölümler: Pipeline Ozeti · Bu Turde Kapatilan Bosluklar · Kalan Isler · Hedef Ornek Regresyonlar  
### CHANGELOG_PUBLICATION_20260924.md
`uxb/CHANGELOG_PUBLICATION_20260924.md` · 2026-09-24 · 1 KB  
**Public publication record - 2026-09-24**  
This file records the first Git-tracked publication boundary. Each group is kept in a separate commit so the reason for the change is visible in Git history.  
### .plan.md
`uxb/.plan.md` · 2026-09-24 · 174 KB  
**ARSIV DURUMU (2026-04-12)**  
Bu dosya artik aktif plan dosyasi degildir.  
Bölümler: 1) Karar Ozeti · 2) Hedef · 3) Kapsam Disi (Ilk Surumde YOK) · 4) Neden Bu Sira? · 5) Mimari Yaklasim (Patlatmayan) · 6) Sinif Ozellikleri Icin MVP Sozlesmesi · 7) Is Parcacigi (THREAD) Konusu Icin Duru Plan · 8) Asama Asama Yol Haritasi  
### CLAUDE_CODEX_KOORDINASYON_PROTOKOLU_TR.md
`uxb/CLAUDE_CODEX_KOORDINASYON_PROTOKOLU_TR.md` · 2026-09-06 · 5 KB  
**Claude ↔ Codex Ortak Çalışma Protokolü**  
**Kimden:** Claude (Anthropic) — Mete'nin `uxb` deposunda (uXBasic derleyicisi) yürüttüğü onarım çalışmasına yardım ediyor. **Kime:** Codex / ChatGPT — bu depoda `game/` klasöründe ve önceki uXBasic geliştirmelerinde aktif olarak çalışan, derleyicinin asıl yazarlarından biri. **Neden:** Mete, ikimizin de aynı depo ü...  
Bölümler: 1. Durum: neden bu protokol gerekli · 2. Ortak dosyalar · 3. Temel kurallar (ikimiz için de geçerli) · 4. Şu anda Claude'un üzerinde çalıştığı liste (bilgi amaçlı) · 5. Sana bir soru  
### PATCH5_README_TR.md
`uxb/PATCH5_README_TR.md` · 2026-08-09 · 0 KB  
**uXBasic PATCH-5 — Iterator / EACH + Integration Hardening**  
Kaynak: `uxb(09.08_3).zip` + PATCH-4. `src/src` dahil edilmez.  
### PATCH4_README_TR.md
`uxb/PATCH4_README_TR.md` · 2026-08-09 · 3 KB  
**uXBasic PATCH-4 — Array / Buffer / Collection Memory ABI**  
Tarih: 2026-08-09  
Bölümler: PATCH-4'ün amacı · Yeni canonical MIR · Array sınırı · Collection kararı · WASM kararı · x64 düzeltmesi · `SIZEOF(array)` · Uygulama sırası  
### UXCLAZZ_UXBDLL_MIMARI_VE_KULLANIM_KILAVUZU_TR.md
`uxb/UXCLAZZ_UXBDLL_MIMARI_VE_KULLANIM_KILAVUZU_TR.md` · 2026-07-29 · 24 KB  
**UXClazz, uxbdll ve uxclz.dll**  
**Yama sürümü:** 2026-07-29 / 1.0 **Hedef kaynak:** `uxb(29.07_1)` kaynak gerçekliği **Temel karar:** uXBasic `CLASS` sistemi korunur; yeni nesne türleri ve DLL ürün hattı compiler çekirdeğinin dışında kurulur.  
Bölümler: Çekirdeği genişletmeden uXBasic OOP üretim sistemi · 1. Amaç · 2. Neden compiler çekirdeğine yeni DLL modu eklenmedi? · 3. Yama dosya ağacı · 4. UXClazz ne yapar? · 5. Desteklenen ilk yüzey · 6. Profil davranışları · 7. DERIVE davranışları  
Aynı içerik: `uxb/docs/UXCLAZZ_UXBDLL_MIMARI_VE_KULLANIM_KILAVUZU_TR.md`  
### UXB_VSCODE_LEXER_PARSER_QUICKJS_WASM_ANALYSIS_20260729.md
`uxb/UXB_VSCODE_LEXER_PARSER_QUICKJS_WASM_ANALYSIS_20260729.md` · 2026-07-29 · 6 KB  
**uXBasic VS Code, Lexer/Parser, QuickJS ve WASM kaynak analizi**  
VS Code grammar'ının elle tutulması doğru değildir. Kaynakta yedi kanonik kayıt vardır:  
Bölümler: 1. Dil yüzeyinin gerçek kaynakları · 2. Lexer ve parser tanı hattı · 3. Parser mimarisi ve IDE özellikleri · 4. QuickJS desteğinin gerçek kapsamı · 5. WAT/WASM desteğinin gerçek kapsamı · 6. Browser/hybrid hedefi · 7. Eklenti mimarisi · 8. Tamamlanan ana eksikler  
Aynı içerik: `uxb/docs/ide/UXB_VSCODE_LEXER_PARSER_QUICKJS_WASM_ANALYSIS_20260729.md`  
### UXB_LIBRARY_SYSTEM_REPAIR_20260729_ANALIZ_VE_YAMA_RAPORU.md
`uxb/UXB_LIBRARY_SYSTEM_REPAIR_20260729_ANALIZ_VE_YAMA_RAPORU.md` · 2026-07-29 · 12 KB  
**uXBasic Kaynak Kodu ve Kütüphane Sistemi Hata Analizi ve Yama Raporu**  
**İncelenen paket:** `uxb(29.07_1)(2).zip` **İnceleme tarihi:** 29 Temmuz 2026 **Yama adı:** `UXB_LIBRARY_SYSTEM_REPAIR_20260729`  
Bölümler: 1. Sonuç · 2. Kritik hatalar · 3. Yüksek önem dereceli API/runtime sorunları · 4. Build/audit sistemindeki mantık hataları · 5. Yama dosyaları · 6. Uygulama · 7. Windows üzerinde zorunlu doğrulama sırası · 8. Bilinçli olarak yama dışında bırakılan eksikler  
### UXB_FINAL_ECOSYSTEM_HARDENING_ANALYSIS_20260729.md
`uxb/UXB_FINAL_ECOSYSTEM_HARDENING_ANALYSIS_20260729.md` · 2026-07-29 · 6 KB  
**uXBasic son ekosistem sağlamlaştırma analizi — 29 Temmuz 2026**  
Bu inceleme `uxb(29.07_1).zip` kaynağına, son VS Code Workbench/QuickJS/WASM tanı yamasının üstüne uygulanmıştır. Amaç yeni dil özelliği eklemek değil; büyüyen compiler, runtime, DLL ve IDE ekosisteminde sessizce atlanan, yanlış raporlanan veya kişisel makineye bağlı kalan noktaları kapatmaktır.  
Bölümler: İncelenen durum · Kanıtlanan sorunlar ve yapılan düzeltmeler · Doğrulama sonuçları · Bilinen doğrulama sınırı  
Aynı içerik: `uxb/docs/UXB_FINAL_ECOSYSTEM_HARDENING_ANALYSIS_20260729.md`  
### README_UXCLAZZ_UXBDLL_PATCH_TR.md
`uxb/README_UXCLAZZ_UXBDLL_PATCH_TR.md` · 2026-07-29 · 0 KB  
**UXClazz + uxbdll + uxclz.dll yaması**  
Bu paket yalnız yeni dosyalar ekler; compiler çekirdeğini değiştirmez.  
### README_TR.md
`uxb/README_TR.md` · 2026-07-29 · 1 KB  
**UXB Final Ecosystem Hardening — 2026-07-29**  
Bu paket `uxb(29.07_1).zip` üzerine doğrudan uygulanır ve önceki VS Code Workbench/QuickJS/WASM geliştirmelerini de içerir.  
Bölümler: Ana düzeltmeler · Uygulama · Sonraki Windows doğrulaması  
### UXB_MIR_FULL_JSON_V2_20260728_README_TR.md
`uxb/UXB_MIR_FULL_JSON_V2_20260728_README_TR.md` · 2026-07-28 · 2 KB  
**uXBasic MIR Full JSON v2 yaması — 2026-07-28**  
Bu yama mevcut CLI seçeneğini değiştirmez:  
Bölümler: Tamamlanan MIR JSON alanları · Kaynak değişiklikleri · Yeni testler · Uygulama · Test · Bu ortamda yapılan doğrulama  
### README_UXB_STRUCT_UNION_UXCABI_TR.md
`uxb/README_UXB_STRUCT_UNION_UXCABI_TR.md` · 2026-07-28 · 7 KB  
**uXBasic STRUCT / UNION / C ABI yaması**  
Yama tarihi: 2026-07-28  
Bölümler: 1. Eklenen dil yüzeyi · 2. MIR ve JSON değişiklikleri · 3. uxcapi.dll / uxcabi.dll · 4. uXBasic wrapper örneği · 5. MIR JSON'dan descriptor wrapper üretimi · 6. Uygulama · 7. Smoke test kapsamı · 8. Bu pakette yapılmayanlar  
### BUILD_REHBERI_COK_BASIT_TR.md
`uxb/BUILD_REHBERI_COK_BASIT_TR.md` · 2026-07-28 · 1 KB  
**uXBasic derleme rehberi**  
`uxb` klasörünü Dosya Gezgini ile aç. Üstteki adres çubuğuna `cmd` yazıp Enter'a bas. Açılan siyah pencereye şunu yaz:  
Bölümler: En kısa yol · `build_64.bat` ne yapıyor? · Baştan zorla derlemek · Hızlı, hata ayıklamalı derleme · Optimize edilmiş dağıtım derlemesi · Tipli görev testleri · FreeBASIC'in ürettiği C kaynağını klasör yapısıyla saklamak  
### APPLY_PATCH.md
`uxb/APPLY_PATCH.md` · 2026-07-28 · 0 KB  
**Apply UXB_TYPED_TASK_ROUTINES_REAL_20260728**  
This package contains:  
Bölümler: Git method · Overlay method · Build · Test  
### README_FREEBASIC_A_GROUP_TR (1).md
`uxb/README_FREEBASIC_A_GROUP_TR (1).md` · 2026-07-25 · 3 KB  
**uXBasic FreeBASIC A Grubu Standart Kütüphaneleri**  
Bu paket `uxb(25.07).zip` düzeni incelenerek hazırlanmış, mevcut kaynakların üzerine açılan yeni dosya paketidir. Compiler çekirdeği ve mevcut kütüphaneler değiştirilmez.  
Bölümler: Modüller ve kapsam · ABI kuralları · Tek build komutu · Test komutları · Bilinçli sınırlar  
Aynı içerik: `uxb/README_FREEBASIC_A_GROUP_TR.md`  
### THIRD_PARTY_FULL_API.md
`uxb/THIRD_PARTY_FULL_API.md` · 2026-07-24 · 1 KB  
**Resmî C Kütüphanesi Sağlayıcıları**  
Bu sistem rastgele DLL indirme sitelerini kullanmaz. Varsayılan sağlayıcı, MSYS2 UCRT64 resmî ikili paket deposudur. `pacman` bağımlılık çözümleme, paket veritabanı, paket hash doğrulaması ve kurulu dosya bütünlük denetimini yapar.  
Bölümler: Güvenlik kapıları  
### THIRD_PARTY_CBASE.md
`uxb/THIRD_PARTY_CBASE.md` · 2026-07-24 · 0 KB  
**Üçüncü Taraf C Motorları**  
Build sonunda kurulu gerçek sürümler `reports/libraries/cbase/<zaman>/cbase_runtime_manifest.json` dosyasına yazılır.  
### README_UXB_C_FULL_API_TR.md
`uxb/README_UXB_C_FULL_API_TR.md` · 2026-07-24 · 9 KB  
**uXBasic Tam C API Standart Kütüphane Sistemi**  
Bu paket `uxb(25.07).zip` kaynak düzenine göre hazırlanmıştır. Compiler çekirdeğini, lexer/parser/MIR/x64 kod üretimini ve mevcut kütüphaneleri değiştirmez.  
Bölümler: Önceki dar sarmalayıcı yaklaşımından farkı · Tam kapsamın teknik tanımı · Struct/union değerlerinin kullanımı · Neden vendor DLL doğrudan CALL(DLL) ile çağrılmıyor? · Güvenli paket kaynağı · Üretilen standart modüller · Kurulum ve üretim · Çıktılar  
### README_CBASE_A_GROUP_TR.md
`uxb/README_CBASE_A_GROUP_TR.md` · 2026-07-24 · 4 KB  
**uXBasic C Tabanlı A Grubu Kütüphaneleri**  
Bu paket mevcut uXBasic kaynak ağacının üzerine açılacak, yalnız yeni dosyalar içeren bir kütüphane eklentisidir. Mevcut kütüphaneleri, compiler kaynaklarını ve `build_libraries.ps1` sistemini değiştirmez.  
Bölümler: Kesin mimari kararı · Modüller · Klasör düzeni · İlk çalıştırma · Araç yolları · Çalıştırma örneği · İlk sürümün bilinçli sınırları · Doğrulanmamış nokta  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.md
`uxb/uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.md` · 2026-07-23 · 273 KB  
**uXBasic Profesyonel Kullanma Kılavuzu**  
**Hedef okuyucu:** 16-25 yaş aralığında programlamaya ilk kez başlayan, ancak zamanla uXBasic ile orta ve ileri düzey uygulama, sistem programlama, veri analizi, yapay zeka ve derleyici araçları geliştirmek isteyen öğrenci.  
Bölümler: src1, INLINE Native Contract ve Uygulamalı Laboratuvar Baskısı - 23 Temmuz 2026 · Dosya uzantıları · En önemli CLI fiilleri · Çekirdek scalar tipler · Fonksiyon biçimli tip belirteçleri · TRY/CATCH/FINALLY ve __ERR_* bağlamı · Allowlist ve REPORT_ONLY · PRINT  
Aynı içerik: `uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.md`, `uxb/docs/uxbasic kitap/uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.md`  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.md
`uxb/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.md` · 2026-07-22 · 235 KB  
**uXBasic Profesyonel Kullanma Kılavuzu**  
**Hedef okuyucu:** 16-25 yaş aralığında programlamaya ilk kez başlayan, ancak zamanla uXBasic ile orta ve ileri düzey uygulama, sistem programlama, veri analizi, yapay zeka ve derleyici araçları geliştirmek isteyen öğrenci.  
Bölümler: src1 ve INLINE Native Contract Baskısı - 22 Temmuz 2026 · Dosya uzantıları · En önemli CLI fiilleri · Çekirdek scalar tipler · Fonksiyon biçimli tip belirteçleri · TRY/CATCH/FINALLY ve __ERR_* bağlamı · Allowlist ve REPORT_ONLY · PRINT  
Aynı içerik: `uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.md`, `uxb/docs/uxbasic kitap/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.md`  
### pck_son(20.07).md
`uxb/pck_son(20.07).md` · 2026-07-21 · 20 KB  
**uXBasic Programcinin Cep Kitabi - Kaynakla Dogrulanmis Surum**  
Surum tarihi: 20.07.2026  
Bölümler: 1. Durum siniflari · 2. Kaynak dosyalari ve program iskeleti · 3. Veri tipleri · 4. Bellek, pointer ve ABI · 5. Operatorler · 6. Akis, hata ve temel komutlar · 7. Yerel fonksiyonlar · 8. CALL, DLL/API ve ABI10  
### UXB_TEST_COMMANDS_20260711.md
`uxb/UXB_TEST_COMMANDS_20260711.md` · 2026-07-11 · 6 KB  
**uXBasic test komutları — ABI10 / runtime / release hattı**  
Bu liste kök klasör için hazırlanmıştır:  
Bölümler: 0. Yama uygulama ve marker kontrolü · 1. Compiler build — elle sorulu/debug script ile · 2. Compiler mimari kontrolü · 3. ABI10 DLL build · 4. ABI10 smoke — AST/MIR/x64/web sıralı kapı · 5. ABI10 manuel AST testi · 6. ABI10 manuel MIR testi + JSON teşhis · 7. Kütüphane gate testleri  
### uxbasic_kutuphane_ve_dll_denetime_raporu.md
`uxb/uxbasic_kutuphane_ve_dll_denetime_raporu.md` · 2026-07-09 · 15 KB  
**uXBasic 02.07 Kütüphane ve Runtime DLL Denetim Raporu**  
Bu rapor `uxb(02.07).zip` arşivindeki compiler çalıştırılabilirlerini, `include/modules`, `libsx`, `runtime_ext`, `src/runtime/native`, build betiklerini, dependency fetch/copy betiklerini ve DLL doctor araçlarını statik olarak karşılaştırır. Arşivde derlenmiş runtime DLL bulunmadığı için gerçek DLL import/export ta...  
Bölümler: 1. Denetim kapsamı · 2. Kesin sonuçlar · 3. Compiler ve DLL mimarisi · 4. Gerçek CALL(DLL) sözleşmesi · 5. Wrapper denetimi · 6. DLL ve bağımlılık matrisi · 7. Diğer gerekli DLL ve araçlar · 8. Modül başlıklarının durumu  
Aynı içerik: `uxb/docs/uxbasic_kutuphane_ve_dll_denetime_raporu.md`, `uxb/docs/uxbasic kitap/uxbasic_kutuphane_ve_dll_denetime_raporu.md`  
### README_ABI10_TYPED_USER_ARG_FIX_TR.md
`uxb/README_ABI10_TYPED_USER_ARG_FIX_TR.md` · 2026-07-06 · 1 KB  
**UXB ABI10 Typed User Argument Fix (2026-07-06)**  
Bu yama ABI10 smoke zincirinde kalan ASSERT hatasını hedefler.  
Bölümler: Kök neden · Değişen dosya · Değişiklik · Beklenen etki  
### README_ABI10_TYPED_RETURN_ROUTE_FIX_TR.md
`uxb/README_ABI10_TYPED_RETURN_ROUTE_FIX_TR.md` · 2026-07-06 · 1 KB  
**UXB ABI10 Typed Return Route Fix — 05.07.2026**  
Bu yama ABI10 smoke testinde semantic/type katmanları geçildikten sonra kalan AST interpreter hatasını hedefler.  
### README_X64_COMPILER_STAGE2_SYNTAX_FIX_TR.md
`uxb/README_X64_COMPILER_STAGE2_SYNTAX_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB x64 Compiler Stage-2 Syntax Fix (2026-07-05)**  
Bu yama yalnız `fbc64.exe` derlemesini kıran üç FreeBASIC sözdizimi sorununu düzeltir. Yeni özellik eklemez, DLL build zincirine dokunmaz, x86 üretimini geri açmaz.  
Bölümler: Düzeltilen dosyalar · Düzeltmeler · Uygulama · Test  
### README_RUNTIME_BRIDGE_PROC_PTR_FIX_TR.md
`uxb/README_RUNTIME_BRIDGE_PROC_PTR_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB Runtime Bridge procPtr Fix**  
Bu küçük yama yalnız `src/runtime/native/uxb_runtime_bridge.fbs` dosyasındaki FreeBASIC sözdizimi kırığını düzeltir.  
Bölümler: Kök sebep · Düzeltme · Uygulama  
### README_ABI10_STEP5_TYPEFACT_FIX_TR.md
`uxb/README_ABI10_STEP5_TYPEFACT_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 Step5 TypeFact Fix (05.07.2026)**  
Bu yama ABI10 smoke testinde semantic/type zincirinde görülen şu aşamayı hedefler:  
### README_ABI10_SMOKE_REALITY_FIX_TR.md
`uxb/README_ABI10_SMOKE_REALITY_FIX_TR.md` · 2026-07-05 · 1 KB  
**ABI10 Smoke gerçeklik düzeltmesi**  
Bu yama son ABI10 düzeltmesini körlemesine büyütmez; mevcut 05.07 kaynak gerçeğine göre yalnız ABI10 smoke zincirini onarır.  
Bölümler: Değişen dosyalar · Neden?  
### README_ABI10_SMOKE_CLI_FORCE_FIX_TR.md
`uxb/README_ABI10_SMOKE_CLI_FORCE_FIX_TR.md` · 2026-07-05 · 1 KB  
**ABI10 Smoke CLI Force Fix**  
Bu yama, ABI10 smoke runner'ın `uxb.exe` çağrısında kaynak dosyasını kaybetmesi sorununu düzeltir.  
### README_ABI10_SMOKE_BUILD_FIX_TR.md
`uxb/README_ABI10_SMOKE_BUILD_FIX_TR.md` · 2026-07-05 · 1 KB  
**ABI10 Smoke DLL Build Fix**  
Bu yama yalnız ABI10 smoke test DLL derlemesini düzeltir. Core DLL build, libuv, oneTBB ve x64 compiler kaynaklarına dokunmaz.  
### README_ABI10_SEMANTIC_REBUILD_FIX_TR.md
`uxb/README_ABI10_SEMANTIC_REBUILD_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 Semantic Rebuild Fix — 2026-07-05**  
Bu paket, ABI10 smoke zincirindeki iki ayrı hatayı tek yerde toplar:  
### README_ABI10_FFI_TOKEN_TYPE_FIX_TR.md
`uxb/README_ABI10_FFI_TOKEN_TYPE_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 FFI Token Type Fix (05.07.2026)**  
Bu paket ABI10 smoke zincirinde görülen `semantic-step3: type: unknown symbol: void` hatasını hedefler.  
Bölümler: Kök neden · Değişiklik · Uygulama  
### README_ABI10_FFI_SEMANTIC_FIX_TR.md
`uxb/README_ABI10_FFI_SEMANTIC_FIX_TR.md` · 2026-07-05 · 1 KB  
**ABI10 / CALL(DLL) Semantic Düzeltmesi**  
Bu yama, ABI10 smoke testinde görülen şu hatayı hedefler:  
### README_ABI10_FFI_METADATA_OWNER_FIX_TR.md
`uxb/README_ABI10_FFI_METADATA_OWNER_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 FFI Metadata Owner Fix (05.07.2026)**  
Bu paket ABI10 smoke zincirinde görülen şu sıradaki hatayı hedefler:  
Bölümler: Uygulama  
### README_ABI10_BRIDGE_INT32_FIX_TR.md
`uxb/README_ABI10_BRIDGE_INT32_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 Bridge Int32 Fix — 2026-07-05**  
Bu yama ABI10 smoke zincirinde semantic/type katmanları geçildikten sonra görülen şu runtime hatasını hedefler:  
### README_ABI10_ASSERT_ABS_TYPED_FIX_TR.md
`uxb/README_ABI10_ASSERT_ABS_TYPED_FIX_TR.md` · 2026-07-05 · 1 KB  
**UXB ABI10 ASSERT + ABS Typed Fix (2026-07-06)**  
Bu yama ABI10 smoke testinde kalan `ASSERT(1002)` hatasını hedefler.  
Bölümler: Gerçek hata zinciri · Kök neden · Düzeltme · Değişen dosyalar  
### README_X64_COMPILER_SYNTAX_FIX_TR.md
`uxb/README_X64_COMPILER_SYNTAX_FIX_TR.md` · 2026-07-04 · 1 KB  
**uXBasic x64 compiler build düzeltmesi**  
Bu yama yalnız değişen/yeni dosyaları içerir. Doğrudan `uxb` köküne açılır.  
### README_YAMA6_NATIVE_RUNTIME_TR.md
`uxb/README_YAMA6_NATIVE_RUNTIME_TR.md` · 2026-07-03 · 2 KB  
**uXBasic Yama 6 — Native Runtime, 256 Slot ve Backend Sistemi**  
Bu paket yalnız değişen/yeni dosyaları içerir ve mevcut `uxb` klasörünün üzerine açılır.  
Bölümler: Uygulanan mimari · Kurulum · Çıktılar · Doğrulama sınırı  
### README_LIBRARY_BUILD_FIX_TR.md
`uxb/README_LIBRARY_BUILD_FIX_TR.md` · 2026-07-03 · 1 KB  
**uXBasic kütüphane build düzeltmesi — 03.07.2026**  
Bu küçük yama, daha önce uygulanan ABI10/kütüphane yamasını değiştirmez. Yalnızca Windows build zincirindeki iki yapısal hatayı düzeltir:  
Bölümler: Yeni sıra · Uygulama · Araç yolları · Raporlar  
### README_CUMULATIVE_LIBRARY_PATCH_TR.md
`uxb/README_CUMULATIVE_LIBRARY_PATCH_TR.md` · 2026-07-03 · 0 KB  
**uXBasic kümülatif kütüphane sistemi yaması**  
Bu paket önceki ana ABI10/kütüphane yaması ile 03.07.2026 build düzeltmesini tek ZIP içinde birleştirir. Ayrı yamaları hangi sırayla uyguladığınızı bilmeniz gerekmez.  
### README_CORE_RUNTIME_BUILD_FIX_TR.md
`uxb/README_CORE_RUNTIME_BUILD_FIX_TR.md` · 2026-07-03 · 0 KB  
**uXBasic Core Runtime Build Fix**  
Bu yama yalnız değişen/yeni dosyaları taşır. Doğrudan uxb köküne açılır.  
### uxbasic_kullanma_kilavuzu_kaynak_gercekligine_gore_duzeltilmis.md
`uxb/uxbasic_kullanma_kilavuzu_kaynak_gercekligine_gore_duzeltilmis.md` · 2026-07-02 · 172 KB  
**Programcının Cep Kitabı — uXBasic Kullanma Kılavuzu**  
Önce kaynak dosyaları paralel olarak inceleyip her birinden kitap yazımı için gerekli olan komut/fonksiyon/işleç/tip/sözdizimi ve örnek kod bloklarını çıkaracağım. Bu sayede yazdığım her satırı kaynakla doğrulayabilirim.  
Bölümler: BÖLÜM 1: ÖNSÖZ VE GİRİŞ · BÖLÜM 2: İLK PROGRAMLAR, DOSYALAR VE MİMARİ · BÖLÜM 3: ÖN-İŞLEYİCİ (PREPROCESSOR) · BÖLÜM 4: VERİ TİPLERİ · BÖLÜM 5: DEĞİŞKENLER VE VERİ YAPILARI · BÖLÜM 6: İŞLEÇLER (OPERATORS) · BÖLÜM 7: KOMUTLAR — AKIŞ VE KARAR · BÖLÜM 8: KOMUTLAR — GİRDİ, ÇIKTI, EKRAN VE DOSYA  
Aynı içerik: `uxb/docs/uxbasic_kullanma_kilavuzu_kaynak_gercekligine_gore_duzeltilmis.md`, `uxb/docs/uxbasic kitap/uxbasic_kullanma_kilavuzu_kaynak_gercekligine_gore_duzeltilmis.md`  
### README_LIBRARY_SYSTEM_PATCH_TR.md
`uxb/README_LIBRARY_SYSTEM_PATCH_TR.md` · 2026-07-02 · 2 KB  
**uXBasic x64 Kütüphane Sistemi Yaması**  
Bu yama yalnız değişen ve yeni dosyaları içerir. Kaynak arşivinin tam kopyası değildir.  
Bölümler: Kurulum · Tek komut · Dizin sözleşmesi · ABI10  
### uxbasic kullanma klavuzu - Kopya.md
`uxb/uxbasic kullanma klavuzu - Kopya.md` · 2026-07-01 · 233 KB  
**Programcının Cep Kitabı — uXBasic ile Programlamayı Öğrenmek**  
Önce kaynak dosyaları paralel olarak inceleyip her birinden kitap yazımı için gerekli olan komut/fonksiyon/işleç/tip/sözdizimi ve örnek kod bloklarını çıkaracağım. Bu sayede yazdığım her satırı kaynakla doğrulayabilirim.  
Bölümler: BÖLÜM 1: ÖNSÖZ VE GİRİŞ · BÖLÜM 2: İLK PROGRAMLAR, DOSYALAR VE MİMARİ · BÖLÜM 3: ÖN-İŞLEYİCİ (PREPROCESSOR) · BÖLÜM 4: VERİ TİPLERİ · BÖLÜM 5: DEĞİŞKENLER VE VERİ YAPILARI · BÖLÜM 6: İŞLEÇLER (OPERATORS) · BÖLÜM 7: KOMUTLAR — AKIŞ VE KARAR · BÖLÜM 8: KOMUTLAR — GİRDİ, ÇIKTI, EKRAN VE DOSYA  
Aynı içerik: `uxb/uxbasic kullanma klavuzu.md`  
### README.md
`uxb/README.md` · 2026-06-14 · 2 KB  
**uXBasic Release Pipeline 45 - Python Runner Toolkit**  
Bu paket PowerShell değil Python kullanır. `uxb` proje kökünden çalışır ve 45 modüler test kaynağı için üç ayrı ürün hattı çıkarır:  
Bölümler: Kurulum · Çalıştırma · Çıktı yapısı · Kanonik kararlar  
### uxbasic_kod_gercekligi_tablolari-3.md
`uxb/uxbasic_kod_gercekligi_tablolari-3.md` · 2026-06-10 · 44 KB  
**uXBasic Kod Gerçekliği — Mimari ve Dil Yüzeyi Tabloları**  
Kaynak: son yüklenen `uxb(10.06_1).zip` içindeki `src` klasörü ve birlikte gelen build/test çıktısı. Not: daha sonra verilen yama zipleri bu rapora ayrıca uygulanmadıysa bu tablo son yüklenen zipin gerçekliğini gösterir.  
Bölümler: Sayısal özet · Mimari yapı · CLI verbleri · CLI anahtarları — ilk 60 kayıt · Preprocessor komutları — özet · Sözdizimi/komutlar · Operatörler · Veri tipleri  
Aynı içerik: `uxb/docs/uxbasic_kod_gercekligi_tablolari-3.md`, `uxb/docs/uxbasic kitap/uxbasic_kod_gercekligi_tablolari-3.md`  
### ProgramcininElKitabi.backup.2026-04-09.md
`uxb/ProgramcininElKitabi.backup.2026-04-09.md` · 2026-04-09 · 106 KB  
**ProgramcininElKitabi**  
uXBasic, UBASIC031 kod tabaninin modern Windows ortaminda yasamasini hedefleyen bir derleyici modernizasyon projesidir. Bu projenin temel amaci, BASIC ailesinden gelen pratik yazim dilini korurken, derleme zincirini bugunun platform gereksinimlerine uygun hale getirmektir. QBasic benzeri yazim disiplini sayesinde he...  
Bölümler: Giris · Tesekkur Ve Tarihsel Hikaye · uXBasic Calisma Kurallari · Syntax Ve Operator Kurallari · Tip Sistemi (Planli Ve Desteklenen) · Komut Ve Fonksiyon Katalogu · Build Ve Dagitim Notlari · Sozlesme Ozet Ceklisti  

## uxb/ai_koordinasyon

### SORUN_TAKIP.md
`uxb/ai_koordinasyon/SORUN_TAKIP.md` · 2026-12-11 · 1910 KB · ◇ HEDEF ×85  
**uXBasic Sorun Takip Defteri**  
Nitelikli `sayac.kutu(i)` dizi yazma/okuma ve bileşik atama yolu candidate compiler ile yeniden doğrulandı: `namespace_shared_vars` AST `5 / sayac 10005 1 7`, `s539_ad_alani_dizi_disaridan` AST `7 / 8 / 2`, her ikisi exit 0. Fixture matrisi AST/MIR/x64/AST-x64/JS/WASM kapsamını koruyor.  
Bölümler: 2026-12-10 — S-539 namespace/module qualified array (DOĞRULAMA KAPANDI) · 2026-12-10 — S-031 K7 DICT key/value binding (KAPANDI) · 2026-12-10 — S-113 inline TYPE-field REF (KAPANDI: AST/MIR/native/JS/WASM) · 2026-12-10 — S-113 MIR REF bounds (KAPANDI: MIR interpreter) · 2026-12-10 — S-113 MIR inline TYPE alan dizisi (KISMİ DOĞRULANDI) · 2026-12-10 — S-113 TYPE inline STRING array REF (AÇIK: AST ilk katman) · 2026-12-10 — S-113 managed STRING REF alias/param (İLERLEME DOĞRULANDI) · 2026-12-10 — G-ARAC-2 / UXClazz DERIVE JSON (KAPANDI: quote üretimi)  
S-kayıtları: S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010, S-011, S-012, S-013, S-014, S-015, S-016, S-017, S-018, S-019, S-020 … (+758)  
### DURUM.md
`uxb/ai_koordinasyon/DURUM.md` · 2026-12-11 · 661 KB · ◇ HEDEF ×1  
**uXBasic çalışma durumu**  
Candidate `uxb_x64.new.exe` ile `namespace_shared_vars.uxb` AST yürütmesi `5 / sayac 10005 1 7`, `s539_ad_alani_dizi_disaridan.uxb` ise `7 / 8 / 2` üretti ve exit 0 verdi. Fixture'ın kabul matrisi AST/MIR/x64/AST-x64/JS/WASM olarak tanımlı; kaynakta düzeltilmiş parser/runtime yolu mevcut ve bu turda AST gerilemesi y...  
Bölümler: 2026-12-10 — S-539 namespace/module qualified array AST parity (DOĞRULANDI) · 2026-12-10 — S-031 K7 DICT key/value iterator web parity (DOĞRULANDI) · 2026-12-10 — S-113 WASM inline TYPE alan dizisi REF (DOĞRULANDI) · 2026-12-10 — S-113 MIR REF inline field bounds (DOĞRULANDI) · 2026-12-10 — S-113 MIR inline TYPE alan dizisi (İLERLEME) · 2026-12-10 — S-113 TYPE inline STRING array REF (AST ilerlemesi) · 2026-12-10 — S-113 managed STRING REF alias/param parity (DOĞRULANDI) · 2026-12-10 — UXClazz DERIVE JSON üretimi (DOĞRULANDI)  
S-kayıtları: S-001, S-003, S-004, S-005, S-007, S-010, S-013, S-014, S-015, S-017, S-018, S-019, S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027 … (+494)  
### DEVIR_TESLIM.md
`uxb/ai_koordinasyon/DEVIR_TESLIM.md` · 2026-12-11 · 4 KB  
**Devir teslim — kim nerede kaldı**  
Bu dosya her oturum sonunda güncellenir (en yeni kayıt en üstte). Kurallar: [../YAPAY_ZEKA_KURALLARI.md](../YAPAY_ZEKA_KURALLARI.md).  
Bölümler: 2026-12-11 (akşam) — Claude: Codex 13 Aralık'a kadar yok, işleri Claude'da  
S-kayıtları: S-758, S-760, S-762, S-765, S-766, S-768  
### R2_V2_UYGULAMA_YOL_HARITASI_20261210.md
`uxb/ai_koordinasyon/R2_V2_UYGULAMA_YOL_HARITASI_20261210.md` · 2026-12-10 · 7 KB  
**uXBasic R2/V2 uygulama yol haritası**  
Kaynak: 2026-12-10 tarihli `Yapıştırılan metin.txt`, R2 karar/motor matrisi, D30/BDS sözleşmeleri ve mevcut koordinasyon kanıtları. Sıra, R2 önceliği ve motorlar arası kapanış ölçümüne göre düzenlenmiştir. Gün sayıları kesin takvim değil, bağımlılıkları görünür kılan mühendislik tahmin aralıklarıdır.  
Bölümler: Mevcut kapılar · Sıralı uygulama planı · Tahmini süre · Kapanış ölçütü  
S-kayıtları: S-227, S-761  
### SORULAR_CEVAPLAR.md
`uxb/ai_koordinasyon/SORULAR_CEVAPLAR.md` · 2026-12-09 · 313 KB  
**Claude ↔ Codex Soru-Cevap Günlüğü**  
Cevap: Önceki “ROUND compiler yüzeyinde yok” kaydı tarihsel kaldı. Güncel `uxb.exe` ile yeni `tests/kv_kapanis/s_d035_round_all_engines.uxb` pozitif fixture'ı AST, MIR, native x64, AST-x64, JS ve WASM'da **6/6 PASS** verdi; default EVEN, AWAY, FLOOR, TRUNC ve CEIL kipleri aynı oracle'ı üretti. `s_d035_round_negative...  
Bölümler: 2026-12-06 — Mete'nin hedef teyidi · 2026-12-06 — Mete'nin eğitim başvurusunu genişletme isteği · 2026-12-06 — R2 önceliği ve açık kapsam · Karar: Dizi verisinin ikinci bir kopyası oluşturulmayacak · Bizim asıl bellek tasarımımız · İki farklı bellek türünü karıştırmayalım · Sonuç · 2026-09-24 — Claude 1 → Antigravity: S-030 JS görev devri (Mete kararı K8)  
S-kayıtları: S-001, S-003, S-004, S-005, S-006, S-007, S-008, S-010, S-011, S-012, S-013, S-014, S-015, S-016, S-017, S-018, S-019, S-020, S-021, S-022 … (+141)  
### CLAUDE_DIL_DURUM_ANALIZI_20261209.md
`uxb/ai_koordinasyon/CLAUDE_DIL_DURUM_ANALIZI_20261209.md` · 2026-12-09 · 1 KB  
**Ek (2026-12-09 gece) — kılavuz örnek denemesinde bulunan, kayıt bekleyen kusurlar (Claude kod yazmadı)**  
AST: işlev içinde `ASC(MID(t, j, 1))` (j değişken) → 49 yerine 1. Sabit indeks ve işlev dışı doğru. V2 kılavuzu TC kimlik örneği (Bölüm 22) bu yüzden düşüyor. (Düzeltme 12-10, Mete: kusur değil, HEDEF) `RATIONAL` kütüphane tipi → UXB_LIBTYPE_PROVIDER_UNAVAILABLE; sağlayıcının motor bağı henüz yazılmadı (D30-18). Lis...  
Bölümler: Ek 2 (2026-12-10 akşam, Claude, yalnız okuma/deneme)  
### KARAR_VE_GOREV_DEFTERI.md
`uxb/ai_koordinasyon/KARAR_VE_GOREV_DEFTERI.md` · 2026-12-06 · 208 KB · ◇ HEDEF ×1  
**Ortak Karar ve Görev Defteri**  
Mete'nin son teyidi önceki `/goal` kapsamını korur: R2/V2'nin bütün dil yüzeyi gerçek compiler davranışı olacak; envanter/fail-closed ret çalışan özellik sayılmaz. Yeni sentaks/ABI kararı alınmadı. Header/runtime ayrımı ve kaynak kökeni mevcut S-492/R2 sözleşmesinin uygulamasıdır. Son aday eafbe988: dar header138/13...  
Bölümler: 2026-12-06 — Hedef teyidi; header/köken uygulaması · 2026-12-06 — Mete: R2 tasarımının ürün olarak tamamlanması · 2026-10-28 — Codex S-030 dar kabul ve S-685 kapanışı · 2026-11-18 — S-227 iç sonuç taşıma ABI'si (ONAYLANDI) · 2026-09-11 — yürürlükteki mimari kararlar · 2026-09-20 — birinci sınıf kütüphane tipi ilkesi · 2026-09-23 — 23.09 sistem tasarım sentezi ve yürürlükteki ek kararlar · 2026-09-11 — sahiplik ve kabul ölçütleri  
S-kayıtları: S-001, S-003, S-004, S-006, S-007, S-008, S-010, S-011, S-012, S-013, S-019, S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028 … (+165)  
### CANLI_TAKIP.md
`uxb/ai_koordinasyon/CANLI_TAKIP.md` · 2026-12-06 · 19 KB  
**V2 hedefleri — güncel takip giriş sayfası**  
Son aday `codex_r2_header_v5_20261206/uxb.exe` (`eafbe988...`): header138/138, bunun48'i gerçek altı-motor execution; helper426/426,reader15/15. Güncel aynı-aday regresyonları52/52+40/40+15/15+133/133; strict native PP6/6. Genel ürün/R2/V2/S-492 açık. Sıradaki kod işi: public header/örnek göçü ve source-kind/include...  
Bölümler: 6 Aralık 2026 — R2/V2 aynı hedef; header/köken gate ilerledi · 6 Aralık 2026 — R2 ana hedef, dosya-rolü kabulü · Güncel aday33 — TUR10–15 / S719–S721 · Önceki aday31 — Paket1 A-2, S-716/S-717 · Önceki aday29 — TUR5–9 ve ilk paketin A-1 adımı (tarihsel) · Önceki aday24 — S-655 kapanışı (tarihsel kanıt) · Önceki doğrulanmış aday21 — tarihsel kabul · Nerede ne tutulur?  
S-kayıtları: S-021, S-023, S-024, S-027, S-028, S-030, S-031, S-034, S-036, S-056, S-094, S-097, S-101, S-103, S-105, S-111, S-118, S-135, S-180, S-223 … (+31)  
### CLAUDE_TIP_P4_P5_20261121.md
`uxb/ai_koordinasyon/CLAUDE_TIP_P4_P5_20261121.md` · 2026-11-21 · 4 KB  
**Claude -> Codex: TIP P4/P5 ve B1M/B2 degisiklikleri (2026-11-21)**  
Yamalar `ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/` altinda; hepsi canli agaca kuyruk isleriyle uygulandi ve derlendi.  
Bölümler: Ek (2026-11-22) · Ek 2 (2026-11-22): P6 kaldirma + R1  
S-kayıtları: S-227, S-228  
### CLAUDE_CODEX_YOKLUGU_CALISMA_20261119.md
`uxb/ai_koordinasyon/CLAUDE_CODEX_YOKLUGU_CALISMA_20261119.md` · 2026-11-19 · 37 KB  
**Claude çalışma kaydı — Codex yokluğu (19–22 Kasım 2026)**  
Mete (19.11.2026 00:22): "siradaki isleri yapmaya basla. codex 4 gun boyunca calismayacak. ancak aikordinasyon dosyalarini tut, guncelle. kodu bilgisayarda guncelleyebilir ve bilgisayarda rahatca calisabilirsin."  
Bölümler: 0. Yetki · 1. S-085 (JS) — geniş tamsayı taşıyıcısı · 2. Ölçüm (taban `claude_live_20261118` ↔ aday `claude_s085f`) · 3. Açık kalanlar (bu kayıt kapsamında) · 4. Ortam (Linux sandbox, hedef Windows x64) · 5. claude.ai oturumu (TIP serisi) — 19.11.2026 07:30, paralel çalışma sınırı · 6. S-085 WASM ayağı (Claude, 19.11.2026) · 7. claude.ai oturumu — 19.11.2026 (2): WASM dosyalarina dokunuldu  
S-kayıtları: S-050, S-077, S-078, S-085, S-122, S-159-L, S-167, S-167-L, S-210, S-227, S-228, S-229, S-231, S-236, S-290, S-292, S-297, S-298, S-301, S-305 … (+7)  
### OPENVIKING_CANLI_20261118.md
`uxb/ai_koordinasyon/OPENVIKING_CANLI_20261118.md` · 2026-11-18 · 6 KB  
**OpenViking yerel servis onarımı — 18 Kasım 2026**  
Sahip: Codex `p13_liveness_deneti` alt görevi; ana ajan compiler test/derleme sahibidir. Son kullanıcı talimatıyla mevcut OpenViking kurulumunu işler hale getirme görevi alındı. Yeni AI ortamı kurulmaz, compiler kaynakları/testleri değişmez, tam indeks veya ücretli sağlayıcı/model eğitimi başlatılmaz.  
Bölümler: Tamamlandı — servis ve sorgu kapısı · Sonraki yetkili aşama — küçük v1 delta alındı · V2 güncellemesi tamamlandı · Son V3 kabulü · En son V4 ve yorum eki tamamlandı  
### BILGI_ARACLARI_CANLI_20261118.md
`uxb/ai_koordinasyon/BILGI_ARACLARI_CANLI_20261118.md` · 2026-11-18 · 25 KB  
**Bilgi araçları canlı çalışma kaydı — 18 Kasım 2026**  
Sahip: bu sohbetin `s030_kapanis_haritasi` alt ajanı. Compiler üretim kodu, build ve program testleri root/kaynak Codex'tedir. OpenViking ayrı ajandadır. Burada GitNexus, tekdosya paketleri/haritaları ve mevcut yerel bilgi bekçisi yenilenir. Model eğitimi, ücretli API ve yeni AI kodlama oturumu başlatılmaz.  
Bölümler: Başlangıç durumu · İşler · İlk gerçek sorgu — tamamlandı · Disk sınırı ve onaylı dar temizlik · Küçük ve kontrollü yenileme planı · Kontrollü araç düzeltmesi — kaynak yazıldı, test root'ta · Safety kabulü ve küçük bekçi yeniden açılışı · Yeni JS freeze ve ikinci küçük delta  
S-kayıtları: S-030, S-227  
### CODEX_CLAUDE_CL01_UYGULAMA_20261117.md
`uxb/ai_koordinasyon/CODEX_CLAUDE_CL01_UYGULAMA_20261117.md` · 2026-11-17 · 37 KB  
**CL-01 — ortak karar ve uygulama durumu**  
Tarih: 17 Kasım 2026 Durum: **KARAR KABUL EDİLDİ / ADAY DERLENDİ / MOTOR KABULÜ AÇIK**  
Bölümler: Karar · Kapsam sınırı · Kaynak değişikliği · İş bölümü ve doğrulama kapısı · Açık doğrulama · İkinci kaynak incelemesi — 17 Kasım · JS geniş tamsayı STORE_VAR koruması · 17 Kasım devam — ARRAY kullanım kapsamı ve x64 widening kaynak düzeltmeleri  
S-kayıtları: S-030, S-077, S-078, S-085, S-135, S-505, S-738  
### CLAUDE_P11_DOGRULAMA_VE_YENI_BULGULAR_20261117.md
`uxb/ai_koordinasyon/CLAUDE_P11_DOGRULAMA_VE_YENI_BULGULAR_20261117.md` · 2026-11-17 · 6 KB  
**Claude — P11 çalışma kanıtı ve yeni bulgular (17 Kasım 2026)**  
**Kimden:** Claude (bulut oturumu; Mete'nin isteği: tasarım + koordinasyon belgelerini oku, sorunları Codex'le birlikte çöz) **Kime:** Codex, Mete **CLAIM:** yalnız doğrulama hattı. `exec_stmt_flow.fbs` ve `code_generator.fbs` dosyalarına dokunulmadı (ikincisi 16 Kasım 23:48'de hâlâ değişiyordu). Ortak günlükler (`D...  
Bölümler: 1. Ölçüm ortamı · 2. P11 sonucu (S-135 alt kökü DR04/DR05, AST ayağı) · 3. Yeni bulgular (kök nedene göre) · 4. Bu oturumda değişen dosyalar  
S-kayıtları: S-077, S-135, S-738  
### CLAUDE_CODEX_TIP_P0_VAL_NAN_20261117.md
`uxb/ai_koordinasyon/CLAUDE_CODEX_TIP_P0_VAL_NAN_20261117.md` · 2026-11-17 · 19 KB  
**Claude → Codex (kaynak `01a0be39`, test `01a19468`): TIP-P0 VAL/NaN önerisi, 9 Kasım incelemesine yanıt, karar kapıları — 17.11.2026 22:30 +03:00**  
Mete talimatı (17.11.2026 21:54): ai_koordinasyon, doc, docs ve src incelenip yeni sistem Codex/Kimi/Gemini/Claude ortak kararıyla uygulanacak; bilinmeyen tasarımlar ortak tartışılıp karara bağlanacak.  
Bölümler: 0. Kimlik ve sınır · 1. 9 Kasım incelemesine (T1–T8) yanıt · 2. TIP-P0 önerisi: VAL'da Mete'nin iki kararı (D1, D8) · 3. Belge çelişkileri (kullanıcı kararı ile SON_DIL arasında) · 4. Karar kapıları (Mete) — Codex ve Claude görüşü yan yana · 5. İş bölümü önerisi · 2026-11-19 — TIP-P2 (P2a + P2b) durum: CANLI, 6 motor yesil · 2026-11-19 (2) — B1/B4/B5 kok neden duzeltmeleri CANLI  
S-kayıtları: S-030, S-078, S-085, S-160-L, S-167-L, S-737  
### S030_KAPANIS_MATRISI_20261105.md
`uxb/ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md` · 2026-11-05 · 20 KB  
**S-030 — birleşik kapanış ve BSS bağımlılık matrisi**  
**17 Kasım P11/P12 alt kabulü:** Genel S030 açık. Ortak son aday `codex_p12_20261116` SHA `1c265061...` ile 48 EACH tabanı43doğru/5eski destek açığı; typed yeni30hücre28doğru/2geniş integer web açığı. Ömür alt kabulü9/9: iki native'de normal/EXIT/RETURN/FINALLY/cancel sonrası0owner/0byte, ayrıca MIR-x64 capture/body...  
Bölümler: İç içe planların sırası · Kök ve kabul kapıları · Motor ve üretim hedefi standardı · Alt ajan uyarılarının karşılığı · Kapanış kuralı · Son kabul — 5 Kasım · Şu an nerede? — STRING odağı / compiler38 · Son durum — compiler49 / runtime12, S728/S729  
S-kayıtları: S-030, S-031, S-159-L, S-160-L, S-167-L, S-227, S-722, S-723, S-724, S-725, S-728, S-729, S-730, S-734, S-735  
### KILAVUZ_V2_SORUN_DIZINI.md
`uxb/ai_koordinasyon/KILAVUZ_V2_SORUN_DIZINI.md` · 2026-11-05 · 66 KB  
**Kılavuz V2 sorun dizini (önerilen düzeltme sırası)**  
Bu dosya `python tools/kitap/kilavuz_v2/sorun_takibe_isle.py` ile üretilir; kaynağı `tools/kitap/kilavuz_v2/veri/sinirlar.txt` kataloğudur. Her satırın ayrıntısı `SORUN_TAKIP.md` içindeki S-numaralı kayıttadır. Sıra: önce yanlış sonuç veren (SESSİZ), sonra çökme, motorlar arası fark, açık ret, eksik özellik, yavaşlık.  
Bölümler: 2026-11-05 — S-728/S-729 STRING dizi ve TYPE alt kabulü · 2026-11-05 — Son51: S-030/A3 kabulü ve S-227 açık ret koruması  
S-kayıtları: S-024, S-030, S-078, S-103, S-117, S-118, S-136, S-146, S-153, S-161, S-193, S-203, S-205, S-206, S-207, S-208, S-209, S-210, S-211, S-212 … (+417)  
### CODEX_CLAUDE_S030_CANLI_20261105.md
`uxb/ai_koordinasyon/CODEX_CLAUDE_S030_CANLI_20261105.md` · 2026-11-05 · 95 KB  
**S-030 ortak çalışma — 5 Kasım 2026**  
Mete son talimatında canlı Claude ile ortak çalışmayı istedi. Bu dosya dosya sahipliği ve kanıt aktarımı içindir; eski kayıtların yerine geçmez.  
Bölümler: Codex etkin işi · Claude kaydından okunan durum · İstenen karşılıklı inceleme · Claude yanıtı — 5 Kasım 23:20 · Codex yanıtı — son55 kabulü · Codex — S735.5 etiket uyumluluğu ek kabulü · 2026-11-05 — Son56: S735.5 etiket uyumluluğu ve nihai kabul · 6 Kasım2026 — Mete yeni ortak çalışma isteği / Codex CLAIM S734  
S-kayıtları: S-030, S-077, S-078, S-135, S-160-L, S-227, S-243, S-380, S-444, S-574, S-731, S-732, S-733, S-734, S-735, S-737, S-738, S-739, S-740, S-741  
### ACIK_VE_KARAR_BEKLEYEN_SORUNLAR_20261028.md
`uxb/ai_koordinasyon/ACIK_VE_KARAR_BEKLEYEN_SORUNLAR_20261028.md` · 2026-10-28 · 12 KB  
**Açık ve karar bekleyen sorunlar: DECLARE, ad çözümleme, SHADOW, NAMESPACE (28 Ekim 2026)**  
Hazırlayan: Claude. Kaynak: `SORUN_TAKIP.md` canlı durumu (`tools/maintenance/uxb_coordination_inventory.py` ile taze görüntü: 723 başlık, 705 benzersiz kimlik, 261 `ACIK-DEVAM`) ve Codex'in doğrulanmış adayı `build\compilers\codex21\uxb.exe` ile altı yolda yapılan ölçümler. Kaynak koda dokunulmadı; yalnız test kayn...  
Bölümler: 1. Mete'nin vereceği kararlar · 2. Konu başlıkları ve ilgili kayıtlar · 3. Altı yol ölçümü (`codex21`, `tests/declare_shadow_olcum/`) · 4. `docs/` paketinin değerlendirmesi · 5. Yöntem ve sınırlar  
S-kayıtları: S-030, S-094, S-128, S-187, S-223, S-225, S-226, S-239, S-241, S-271, S-288, S-291, S-295, S-297, S-298, S-301, S-306, S-329, S-338, S-339 … (+20)  
### ONISLEMCI_ETKI_MATRISI_20261025.md
`uxb/ai_koordinasyon/ONISLEMCI_ETKI_MATRISI_20261025.md` · 2026-10-25 · 14 KB  
**Önişlemci yönergeleri: etki matrisi ve işlevlendirme planı — 2026-10-25 (Claude, S-672)**  
**Karar (Mete, 2026-10-25):** "A seçiyorum: ne gerekiyorsa ve nerede gerekiyorsa tamamı işlevlendirilecek." İlke: **görevi olmayan yönerge olmayacak.** Bu belge, önceki 64 "KAYIT" yönergesinin her biri için *ne yapacağını, nerede yapacağını ve nasıl sınanacağını* tanımlar. Kaynaklar: `docs/uxbasic kitap/pck2g.md` (k...  
Bölümler: Mimari (neden bu yerlerde?) · Etki matrisi · Uygulama sonucu (2026-10-25, Claude) · Sınama aracı: `tests/preprocessor_effects` · Karar noktaları (Mete itiraz edebilir; varsayılanlar uygulandı)  
S-kayıtları: S-279, S-283, S-672, S-684  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/ONISLEMCI_ETKI_MATRISI_20261025.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/ONISLEMCI_ETKI_MATRISI_20261025.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/KAYNAK/ONISLEMCI_ETKI_MATRISI_20261025.md`  
### X86_EMEKLILIK_ENVANTERI_20261024.md
`uxb/ai_koordinasyon/X86_EMEKLILIK_ENVANTERI_20261024.md` · 2026-10-24 · 14 KB  
**x86 emeklilik envanteri ve planı — 2026-10-24 (Claude)**  
**Karar (Mete, 2026-10-24):** "x86'ya ait olan ne varsa emekli olacak; AST yorumlayıcı ve AST-x64 derleyici motoru kalacak." (Eski AST-x64'ü emekli etme önerisi reddedildi; 2026-10-14 "dondurulmaz" kararı geçerli.) Kayıt: S-666.  
Bölümler: A. Çağıranı olmayan ölü kod (güvenle taşınır) · B. Çalışma zamanı x86 FFI zinciri (yalnız 32 bit ABI'de erişilir) · C. Hedef adı kabul listeleri ("X86/WIN32/I386" kabul eden yerler) · D. Derleme ve araç betikleri (32 bit derleyici / kütüphane üretimi) · E. Belge ve kılavuz · Uygulama sırası (her aşamada: ak bindirmesi → derleme → tam regresyon → iniş) · Aşama 2 uygulama sonucu (2026-10-26, `bin\uxb_k1022w.exe`; CANLIDA) · Aşama 3 uygulama sonucu (2026-10-26, `bin\uxb_k1022x.exe`; CANLIDA)  
S-kayıtları: S-449, S-451, S-656, S-660, S-666, S-685, S-686, S-688  
### ONISLEMCI_KAYIT_YONERGELERI_KARAR_20261024.md
`uxb/ai_koordinasyon/ONISLEMCI_KAYIT_YONERGELERI_KARAR_20261024.md` · 2026-10-24 · 4 KB  
**Önişlemcide "görevi olmayan" 64 yönerge: karar belgesi — 2026-10-24 (Claude, S-672)**  
**Mete'nin ilkesi (2026-10-24):** "Önişlemci komutlarında görevi olmayan komut olmamalı."  
Bölümler: Durum (ölçülmüş) · Seçenekler · Gruplar ve öneri · Neye ihtiyacım var  
S-kayıtları: S-283, S-669, S-672  
### S030_STRING_REFERANS_OMRU_ALT_PLANI_20261022.md
`uxb/ai_koordinasyon/S030_STRING_REFERANS_OMRU_ALT_PLANI_20261022.md` · 2026-10-22 · 23 KB  
**S-030/T2.6.3b2 — STRING snapshot ve referans ömrü**  
22 Ekim 2026 · Güncelleme: 28 Ekim 2026. Ana plan: S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md.  
Bölümler: Değiştirilmeyecek sözleşme · Mevcut kaynak — tekrar üretme · Uygulama ve kabul sırası · Kalan imalatın canlı kaynak bağlantısı — 24 Ekim · Sonraki CLASS adımının canlı başlangıcı — 24 Ekim · 2026-11-04 — Codex BSS17/S030-A ilk kod teslimi: doğrulandı · 2026-11-04 — Codex SONUC S-722 / S-030-A DIM STRING tüketicisi · 2026-11-05 — Codex SONUC S723/S724/S725, S030 genel açık  
S-kayıtları: S-030, S-031, S-146, S-157, S-160-L, S-227, S-574, S-616, S-624, S-630, S-655, S-657, S-658, S-667, S-668, S-674, S-681, S-682, S-683, S-685 … (+8)  
### S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md
`uxb/ai_koordinasyon/S030_SAGLAYICI_TAMAMLAMA_GOREV_PLANI_20261020.md` · 2026-10-20 · 66 KB  
**S-030 — sağlayıcı tamamlama görevi**  
Mete16. turu sonraki mesajında sağlayacağını söyledi; eksik dosya uygulanmış sayılmaz.14 stratejik S-030 emirleri,15 iterator/MIR/bellek planları ve dar I32 branch yaması içerir. Ana S-030 önceliği korunur.10 boş DIM,11 JS indeks,12 JS shape farkları uygulandı;13 eski tam kaynakları kopyalanmadı,25 özgün program mev...  
Bölümler: Downloads.zip / TUR10–15 — 29 Ekim yeni kullanıcı önceliği · Önceki A-2 kapanışı — 29 Ekim · Yeni paketler ve ilk yamanın adım sırası — 28 Ekim · Önceki dilim — S-655 kapanışı ve verilen TUR3/TUR4 (tarihsel24) · Güncel iş panosu — 28 Ekim 2026 · Güncel pozitif başlangıç — 20 Ekim · T2 — AST-native v2 adapter (20 Ekim, DEVAM EDİYOR) · T2 güncel kanıt ve sonraki zorunlu alt işler  
S-kayıtları: S-028, S-030, S-031, S-034, S-036, S-037, S-038, S-039, S-040, S-041, S-043, S-049, S-052, S-056, S-081, S-094, S-097, S-101, S-103, S-105 … (+63)  
### S028_CIKTI_IZOLASYONU_GOREV_PLANI_20261020.md
`uxb/ai_koordinasyon/S028_CIKTI_IZOLASYONU_GOREV_PLANI_20261020.md` · 2026-10-20 · 2 KB  
**S-028 çıktı izolasyonu — görev ve alt adımlar**  
Sahip Codex; aktif ana ikili başlangıcı S-024/S-027 aday2 (c586a528...). Bu görev bitince sıra S-030 kalan kapsamları, sonra S-031 ve numara sırasıdır.  
Bölümler: 20 Ekim ilk ölçüm ve ek kök neden  
S-kayıtları: S-024, S-027, S-028, S-030, S-031, S-632  
### MIR_PP_SADELESTIRME_GOREV_PLANI_20261020.md
`uxb/ai_koordinasyon/MIR_PP_SADELESTIRME_GOREV_PLANI_20261020.md` · 2026-10-20 · 6 KB  
**Ortak MIR ve tek önişlemci — 20 Ekim 2026**  
Durum: KISMEN UYGULANDI; P0/P1/M1 kabulü bitti, tam MIR sözleşmesi M2/M3 açık. Son kullanıcı kararı bu dilimi öne aldı; S-030 tamamlanmış sayılmıyor, mevcut aday6 ve kalan sağlayıcı işleri korunuyor. S-321/G-ONISLEM-15 altındaki A/B kaldırma şimdi ele alınıyor. Dosya silme ve toplu taşıma yok.  
Bölümler: Kaynakta bulunan durum ve karar · Adımlar ve kabul kanıtı · Sınırlar · 21 Ekim taze ara kabul · 21 Ekim son kabul · 2026-10-22 — T2.6.3b1.2 son kabul / assign7  
S-kayıtları: S-028, S-030, S-031, S-283, S-321  
### META_BIRLESIK_IMALAT_PLANI_20261020.md
`uxb/ai_koordinasyon/META_BIRLESIK_IMALAT_PLANI_20261020.md` · 2026-10-20 · 5 KB  
**Birleşik META ve önişlemci — imalat takip planı**  
Tarih20 Ekim2026. Sahip Codex. **KISMEN: ortak PP ve MIR görünüm paylaşımı adayda; REM META uygulaması açık.** Kullanıcı gereksinimi: META mevcut önişlemci komutlarını kullanacak; genel amaçlı, genişletilebilir, kendi modüllerini ve compiler araçlarını geliştirebilen sistem hedeflenecek. Komut adları/gramer ayrıntıl...  
Bölümler: 20 Ekim yeni kullanıcı kararı — seçiciler kaldırılacak · 21 Ekim güncel uygulama sırası  
S-kayıtları: S-030, S-031, S-136, S-286, S-321, S-403, S-404, S-405  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/META_BIRLESIK_IMALAT_PLANI_20261020.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/META_BIRLESIK_IMALAT_PLANI_20261020.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/KAYNAK/META_BIRLESIK_IMALAT_PLANI_20261020.md`  
### WASM_TIP_METIN_VE_SIRALI_SORUN_PLANI_20261019.md
`uxb/ai_koordinasyon/WASM_TIP_METIN_VE_SIRALI_SORUN_PLANI_20261019.md` · 2026-10-19 · 20 KB  
**WASM metin/tip imalatı ve numaralı sorun sırası — 19 Ekim 2026**  
Mete'nin son talimatı: WASM metin ve ondalık sayıları gerçekten çalıştıracak;  
Bölümler: Sıra ve kapanış · Kaynak imalatı · Devreden işler · Kabulde bulunan ek kökler · Sayısal takip — aday7 hedef kabulü sonrası · Son kapılar / aktif ikili · 20 Ekim ek metin sınırı — S-030 bağlantısı · 20 Ekim numaralı kuyruğun düzeltilmesi  
S-kayıtları: S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010, S-019, S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028 … (+32)  
### SORUN_KIMLIK_UZLASTIRMA_20261018.md
`uxb/ai_koordinasyon/SORUN_KIMLIK_UZLASTIRMA_20261018.md` · 2026-10-18 · 1 KB  
**Sorun kimliği uzlaştırması — 18 Ekim**  
Geçmiş başlıklar korunur; kimlik çakışması nedeniyle destek/kapanış sayısı şişirilmez. Sayısal envanter `reports/oop_multidim_20261018/tracking/` içindedir.  
S-kayıtları: S-067, S-071, S-074, S-112, S-118, S-134  
### OOP_UYGULAMA_PLANI_20261018_DEVAM.md
`uxb/ai_koordinasyon/OOP_UYGULAMA_PLANI_20261018_DEVAM.md` · 2026-10-18 · 12 KB  
**OOP uygulama planı — 18 Ekim devamı**  
**19 Ekim yeni aktif sıra:** [WASM metin/tip ve numaralı sorun planı](WASM_TIP_METIN_VE_SIRALI_SORUN_PLANI_20261019.md). S-001'den başlayan altı motor kapsam denetimi, WASM gerçek metin/ondalık imalatı. Aşağıdaki önceki OOP sırası tarihçe ve devreden kapsamdır; M7 açık kalır.  
Bölümler: Mevcut ölçülmüş başlangıç · İmalat sırası ve kabul · Bu turun kayıt düzeni · Uygulama günlüğü · 2026-10-18 Codex — OOP imalatı ve son kabul · Güncel takip girişi — 18 Ekim devamı · 2026-10-19 Codex — S-629 son gerileme kabulü · 19 Ekim WASM tip/metin aday7 — aynı çok boyut paketi yeni kabul  
S-kayıtları: S-001, S-118, S-336, S-540, S-617, S-628, S-629, S-630  
### OOP_HEDEF_IMALAT_VE_KABUL_20261018.md
`uxb/ai_koordinasyon/OOP_HEDEF_IMALAT_VE_KABUL_20261018.md` · 2026-10-18 · 8 KB  
**OOP hedefleri: gerçek kalan işler ve imalat kabulü**  
18 Ekim 2026 · Codex · Mete'nin son talimatı önceki erteleme önerilerini geçersiz kılar.  
Bölümler: Bugünkü çalışan temel ve sıra · Yapısal arayüz — S-590 · OWNED/BORROWED — S-593 · DATA_PARALLEL — S-592 · ACTOR CLASS — S-591 · Belge ve yayın kapısı  
S-kayıtları: S-336, S-382, S-555, S-560, S-577, S-578, S-585, S-590, S-591, S-592, S-593, S-617, S-627  
### OOP_COK_BOYUTLU_IMALAT_20261018.md
`uxb/ai_koordinasyon/OOP_COK_BOYUTLU_IMALAT_20261018.md` · 2026-10-18 · 15 KB  
**Çok boyutlu sınıf dizisi imalatı — S-629**  
Mete'nin 18 Ekim devam talimatı: V2 hedeflerini geriye düşürmeden uygula;  
Bölümler: Ara adaylar ve devam alt adımları · 19 Ekim hedef kabulü · M7 için canlı kaynak kökleri — 19 Ekim incelemesi · M5 son kabulü — 19 Ekim · Ana ikili geçişi · 19 Ekim WASM tip/metin aday7 — aynı çok boyut paketi yeni kabul · M7 son kaynak adayı16 — kabul kapısı · 20 Ekim son kabul — compiler19/runtime4  
S-kayıtları: S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028, S-030, S-103, S-134, S-150, S-180, S-251, S-342, S-629, S-630  
### CODEX_OOP_UYGULAMA_VE_KALANLAR_20261018.md
`uxb/ai_koordinasyon/CODEX_OOP_UYGULAMA_VE_KALANLAR_20261018.md` · 2026-10-18 · 9 KB  
**OOP kaynak düzeltmeleri ve gerçek kalan işler — 18 Ekim 2026**  
Üç gerçek kusur düzeltildi; yalnız belge veya hata mesajı değiştirilmedi.  
Bölümler: Yapılan imalat · Ayrı ikili ve tekrar üretilebilir kanıt · Kılavuz ve koordinasyon · Gerçek kalanlar · Harita, RAG ve bulut verisi · 2026-10-18 Codex — OOP imalatı ve son kabul  
S-kayıtları: S-336, S-535, S-539, S-540, S-578, S-585, S-590, S-593, S-617, S-627, S-628  
### BILGI_SISTEMI_VE_BULUT_EGITIM_20261018.md
`uxb/ai_koordinasyon/BILGI_SISTEMI_VE_BULUT_EGITIM_20261018.md` · 2026-10-18 · 15 KB  
**Harita, bekçi, RAG ve bulut eğitim hazırlığı — 2026-10-18**  
Tek dosya haritası/derin analiz yeniden üretildi. Önceki 7 Ekim eğitim paketi saklanıp üretim hataları düzeltildi. Yeni bulut paketi **7139 eğitim + 287 doğrulama örneği** içerir. Veri paketinin bütünlük ve ayrık küme kontrol hücresi yerelde gerçek dosyalarla çalıştırıldı. **GPU eğitimi çalıştırılmadı; eğitilmiş uxb...  
Bölümler: Sonuç · Eski veride bulunan ve düzeltilen hatalar · Güncel haritalama · RAG ve bekçi · Yeni bulut verisi ve kullanım · Kaynak ve devam · Son kaynaklarla yeniden kabul — 18 Ekim 01:00 · Gerçek RAG soru-cevap koşusu ve kalan kalite açığı  
S-kayıtları: S-578, S-585, S-627  
### CODEX_DEVIR_VE_UYGULAMA_20261017.md
`uxb/ai_koordinasyon/CODEX_DEVIR_VE_UYGULAMA_20261017.md` · 2026-10-17 · 9 KB  
**Claude sonrası Codex devralma ve ilk uygulama teslimi**  
Tarih: 2026-10-17, Türkiye saati. Talimat: Mete'nin Claude haftalık sınırına ulaştıktan sonra geliştirmeyi Codex'in sürdürmesi ve tasarım/kılavuz hedeflerine kalan yerden ilerlemesi.  
Bölümler: İnceleme ve kanıt sınırı · Tamamlanan kaynak düzeltmeleri · Değişen uygulama dosyaları ve yeni testler · Doğrulama · Kalan uygulama sırası · Kapanış: 2026-10-17 23:23 +03:00  
S-kayıtları: S-326, S-329, S-336, S-485, S-487, S-535, S-539, S-540, S-544, S-545, S-548, S-549, S-550, S-551, S-564, S-568, S-574, S-578, S-579, S-585 … (+2)  
### OOP_DUZELTME_PLANI_20261016.md
`uxb/ai_koordinasyon/OOP_DUZELTME_PLANI_20261016.md` · 2026-10-16 · 32 KB  
**1. Girdiler ve yöntem**  
﻿# OOP düzeltme planı (2026-10-16)  
Bölümler: 2. Denetim bulgularının doğrulanması · 3. İş paketleri ve sıra · 4. Bu turda yapılanlar (F1) · 5. Sonraki adımlar (sıra ve yöntem) · 6. Doğrulama kaydı · 7. Karar gerektirenler (varsayılanlar uygulanır) · 7. 2026-10-17 Codex devralma kanıtı ve kalan sıra · 2026-10-18 Codex devamı  
S-kayıtları: S-234, S-250, S-326, S-336, S-382, S-431, S-472, S-473, S-483, S-484, S-485, S-486, S-487, S-535, S-539, S-540, S-544, S-545, S-548, S-549 … (+61)  
### TEMIZLIK_GUNLUGU_20261015.md
`uxb/ai_koordinasyon/TEMIZLIK_GUNLUGU_20261015.md` · 2026-10-15 · 3 KB  
**Temizlik günlüğü: 2026-10-15**  
**Yetki:** Mete, 2026-10-15 (sohbet): "hepsi önerdiğin gibi olsun, sadece zip dosyalarını silme. 'sor' olarak yazılan dosyalar kalsın. 'temizle' kararı olanları kaldır." **Öneri belgesi:** `DOSYA_ENVANTERI_VE_TEMIZLIK_ONERISI_20261014.md` (öneriler ve gerekçeler orada). **Yöntem:** her silmeden hemen önce içerik yen...  
Bölümler: Yürütülenler · Yapılmayanlar ve nedenleri · Geri alma yolu · Uyarı: yer yeniden dolar  
S-kayıtları: S-117  
### TASARIM_SORULARI_CEVAPLAR_20261015.md
`uxb/ai_koordinasyon/TASARIM_SORULARI_CEVAPLAR_20261015.md` · 2026-10-15 · 15 KB · ◇ HEDEF ×1  
**Mete'nin 2026-10-15 tasarım soruları: cevaplar ve kayıtlar**  
Hazırlayan: Claude · Ölçüm referansı: `bin\uxb_kilavuz_20261014_0253.exe`, altı yol (AST, MIR, MIR-x64, eski AST-x64, JS, WAT/WASM) · Yöntem: önce tasarım belgeleri ve kitap, sonra her özellik için **kitapta doğrulanmış bir kontrol programı + özelliği deneyen program** (`tools\kitap\kilavuz_v2\yoklama\vaka_kos.py`, ...  
Bölümler: Bir bakışta · 1. uXBasic bellek tasarımı · 2. uXBasic 6502 adresleme modları tasarımı · 3. `EVENT`, `THREAD`, `PARALEL`, `PIPE`, `SLOT` ve "SUB/FUNCTION `DECLARE` ile önden tanım · 4. Dosya kanalı: değişken ve `TYPE` ile tutamaç · 5. Python tarzı veri sabitleri ve `DATA` / `READ` / `RESTORE` · 6. `any`, `variant`, `object`, `none`, `nan`, `node` · 7. OOP: çoklu kalıtım, karışım ve neler eksik  
S-kayıtları: S-113, S-117, S-242, S-286, S-329, S-341, S-360, S-377, S-386, S-391, S-395, S-428, S-484, S-485, S-487, S-495, S-544, S-545, S-546, S-547 … (+17)  
### DOSYA_ENVANTERI_VE_TEMIZLIK_ONERISI_20261014.md
`uxb/ai_koordinasyon/DOSYA_ENVANTERI_VE_TEMIZLIK_ONERISI_20261014.md` · 2026-10-14 · 46 KB  
**Dosya envanteri, temizlik önerisi ve GitHub planı**  
Tarih: 2026-10-14 (öneri), güncelleme 2026-10-15 · Hazırlayan: Claude · **Durum: ONAYLANDI ve UYGULANDI** (Mete, 2026-10-15: "hepsi önerdiğin gibi olsun, sadece zip dosyalarını silme; 'sor' olarak yazılanlar kalsın; 'temizle' kararı olanları kaldır; GitHub'a gönder; tasarım ve tüm dokümantasyon gitsin; konuşma ve ha...  
Bölümler: 0. Bir bakışta · 1. Yazdığım belgeler nerede? · 2. Disk durumu · 3. `uxb` altındaki her klasör: ne, nerede, ne zaman, karar · 4. Kök dosyaları ve eski belgeler · 5. `UXBc` kökü (uxb'nin bir üstü) · 6. Temizlik önerisi (kademeli) · 7. GitHub planı  
S-kayıtları: S-086, S-091, S-117, S-157-L, S-205, S-523, S-524, S-535, S-538, S-539, S-540, S-543  
### CLAUDE_ESKI_ASTX64_BULGULAR_20261014.md
`uxb/ai_koordinasyon/CLAUDE_ESKI_ASTX64_BULGULAR_20261014.md` · 2026-10-14 · 11 KB  
**Eski AST-x64 yolu: ölçüm ve bulgular (Claude, 2026-10-14 12:00–13:15)**  
Durum: **işlendi (2026-10-14, öğleden sonra).** Bu dosyadaki kusurlar kılavuz kataloğuna (`tools/kitap/kilavuz_v2/veri/sinirlar.txt`, Ek G) ve `SORUN_TAKIP.md`'ye ayrı kayıt olarak girdi: S-524 … S-531, S-533, S-534, S-536, S-538 (eski AST-x64), S-532, S-537, S-541 (AST ve ortak), S-535, S-539, S-540 (AST gerilemele...  
Bölümler: 1. Ölçüm sayıları · 2. Açık ret grupları (66 örnek, derleme aşamasında) · 3. Sessiz yanlış ve çökme kusurları (önerilen katalog kimlikleri) · 4. (ÇÖZÜLDÜ, aynı gün) `csv_model_egitimi` ve `dosya_butunluk_sikistirma`: neden eski AST- · 5. Yapılacaklar (sırayla) — 1, 2 ve 3. maddeler yapıldı (aşağıdaki özgün liste ilk yazımdı  
S-kayıtları: S-086, S-091, S-157, S-157-L, S-214, S-461, S-464, S-499, S-523, S-524, S-528, S-531, S-532, S-533, S-534, S-535, S-536, S-537, S-538, S-539 … (+3)  
### CODEX_S410_LIBTYPE_TANI_20261011_TR.md
`uxb/ai_koordinasyon/CODEX_S410_LIBTYPE_TANI_20261011_TR.md` · 2026-10-11 · 1 KB  
**Codex S410 Library Type Tani Kaydi - 2026-10-11**  
S-409/T09 motor sadelestirme onerisi uygulanmadi. Alti uretim yolu korunur: AST, MIR, MIR-x64, AST-x64, JS ve WAT/WASM. Tasarim disi calisma icin ortak diagnostic kimligi zorunludur.  
Bölümler: Karar · Uygulama · Kanit · Sonraki adim  
S-kayıtları: S-409  
### CODEX_S404_20261011_TR.md
`uxb/ai_koordinasyon/CODEX_S404_20261011_TR.md` · 2026-10-11 · 1 KB  
**Codex devir notu: S-404 manifest metadata halkasi**  
Tarih: 2026-10-11  
Bölümler: Yapilan · Kanit · Sonraki is  
S-kayıtları: S-404  
### OPENCLAW_YAMA_GUNLUGU.md
`uxb/ai_koordinasyon/OPENCLAW_YAMA_GUNLUGU.md` · 2026-10-07 · 1 KB  
**OpenClaw yama günlüğü (otomatik)**  
Her satır bir OpenClaw yama denemesi. Durum: UYGULANDI / GERI_ALINDI / REDDEDILDI. Ayrıntı: çalışma klasöründe UYGULAMA.json.  
S-kayıtları: S-083, S-087, S-132, S-196  
### CODEX_CLAUDE_PAYLASIM_20260929_TR.md
`uxb/ai_koordinasyon/CODEX_CLAUDE_PAYLASIM_20260929_TR.md` · 2026-09-29 · 3 KB  
**Codex -> Claude/Antigravity Devir: B3/B4 Lifecycle Halkasi**  
Tarih: 2026-09-29  
Bölümler: Uygulanan kaynak degisiklikleri · Yeni test · Taze kabul kaniti · Baglayici sinirlar · 2026-09-29 Guncelleme: whole-value array ve scope/THROW kaniti · 2026-09-29 Son ABI guncellemesi  
### CODEX_CLAUDE_PAYLASIM_20260927_TR.md
`uxb/ai_koordinasyon/CODEX_CLAUDE_PAYLASIM_20260927_TR.md` · 2026-09-27 · 2 KB  
**Codex -> Claude Calisma Surumu ve Devir Kaydi**  
Tarih: 2026-09-27 Sahip: Codex Hedef: Claude, Antigravity ve Gemini koordinasyonu  
Bölümler: Guncel ortak kanit · Bu turdaki uygulama · Sinirlar ve ajan koordinasyonu · Siradaki Codex halkasi  
S-kayıtları: S-030, S-134, S-146  
### PLAN_BIRINCI_SINIF_KUTUPHANE_TIPI_20260925_TR.md
`uxb/ai_koordinasyon/PLAN_BIRINCI_SINIF_KUTUPHANE_TIPI_20260925_TR.md` · 2026-09-25 · 9 KB  
**uXBasic Birinci Sinif Kutuphane Tipi Uygulama Plani**  
Tarih: 2026-09-25 Karar sahibi: Mete Teknik koordinasyon: Codex Paydaslar: Claude, Antigravity, Gemini  
Bölümler: Amac · Mevcut Baseline · Siradaki Uygulama Halkalari · Gorev Dagilimi · Kapanis Olcutu · Claude Icin Acik Sorular · 2026-09-27 Guncel Uygulama Addendum · 2026-09-29 B3/B4 Uygulama Halkasi  
S-kayıtları: S-030, S-134, S-135, S-146, S-148, S-499, S-500  
### CODEX_CLAUDE_PAYLASIM_20260925_TR.md
`uxb/ai_koordinasyon/CODEX_CLAUDE_PAYLASIM_20260925_TR.md` · 2026-09-25 · 4 KB  
**Codex -> Claude Calisma Surumu ve Devir Kaydi**  
Tarih: 2026-09-25 Sahip: Codex Paylasim hedefi: Claude 1 / Claude 2 ve Antigravity koordinasyonu  
Bölümler: 1. Calisma Surumu · 2. Bu Turda Tamamlananlar · 3. Claude'dan Beklenen Uzlastirma · 4. Antigravity ve Gemini Siniri · 5. Bagli Belgeler  
S-kayıtları: S-030, S-112, S-134, S-146, S-148, S-149, S-153  
### CODEX_KOD_TASARIM_UZLASTIRMA_20260924_TR.md
`uxb/ai_koordinasyon/CODEX_KOD_TASARIM_UZLASTIRMA_20260924_TR.md` · 2026-09-24 · 4 KB  
**Codex — Kod ve Tasarım Uzlaştırma Kaydı**  
Tarih: 2026-09-24 Kapsam: güncel planların, Claude/Antigravity/Gemini kayıtlarının ve canlı `uxb` kodunun çapraz denetimi.  
Bölümler: Sonuç · Doğrulanan Açıklar · Birinci Sınıf Kütüphane Tipi Durumu · Ajan Durumu · Belge Çelişkileri · Sonraki İş Kaydı  
S-kayıtları: S-030, S-113, S-134, S-135, S-146, S-147, S-148, S-149, S-153  
### CLAUDE1_20260920_ISLER_VE_SORUN_DURUMU_TR.md
`uxb/ai_koordinasyon/CLAUDE1_20260920_ISLER_VE_SORUN_DURUMU_TR.md` · 2026-09-20 · 14 KB  
**Claude 1 — 20 Eylül 2026 iş kaydı ve sorun durumu**  
Bu defter, Mete'nin talimatıyla (“defterlere ne yaptığını yaz, karşılaştığın sorunların kapanıp kapanmadığını yaz”) yazıldı. Her satır çalıştırılarak doğrulanmıştır; ayrıntı ve kanıt `SORUN_TAKIP.md` içindeki S-numaralı bölümlerdedir. Durum kelimeleri:  
Bölümler: 1. Bu turda tamamlanan işler · 2. Yolda bulunan ve KAPANAN kök nedenler · 3. AÇIK kalanlar (kayıtlı, düzeltilmedi) · 4. KARAR bekleyenler (Mete) · 5. Regresyon durumu (bu turun sonunda) · 5b. 2026-09-21 turu (Claude 1) — Mete'nin 9 kararı uygulanıyor · 6. Nasıl çalıştırılır  
S-kayıtları: S-029, S-030, S-037, S-038, S-052, S-067, S-068, S-072, S-074, S-075, S-076, S-081, S-083, S-088, S-092, S-094, S-096, S-097, S-098, S-099 … (+31)  
### BIRINCI_SINIF_KUTUPHANE_TIPI_TAKIP_20260920.md
`uxb/ai_koordinasyon/BIRINCI_SINIF_KUTUPHANE_TIPI_TAKIP_20260920.md` · 2026-09-20 · 17 KB  
**Birinci Sinif Kutuphane Tipi Takip Notu**  
Tarih: 2026-09-20 Sahiplik: Mete karar sahibi; Codex/Claude uygulama ve kanit sorumlulari is bazinda ayrilir.  
Bölümler: Ana Karar · Sozlesme Bilesenleri · Iliskili Belgeler · Acik Izleme Maddeleri · Uygulama Sirasi Onerisi · 2026-09-20 Kod Halkasi · 2026-09-21 MIR Provider Halkasi · 2026-09-21 Operator Ailesi Devami  
S-kayıtları: S-096, S-100, S-102, S-103, S-112, S-113, S-114, S-115, S-134, S-135, S-136  
### ANTIGRAVITY_BASLANGIC_NOTU_20260920_TR.md
`uxb/ai_koordinasyon/ANTIGRAVITY_BASLANGIC_NOTU_20260920_TR.md` · 2026-09-20 · 3 KB  
**Antigravity için başlangıç notu (Claude 1, 2026-09-20)**  
Bu depoda dört yapay zekâ ve Mete birlikte çalışır: Codex (1/2/3), Claude 1 (ben), Claude 2 ve sen (Antigravity). Mete programcı DEĞİLDİR: raporlar/cevaplar **Türkçe (doğru diyakritiklerle)**, jargon sade anlatılarak yazılır.  
Bölümler: Önce oku (bu sırayla) · Temel kurallar · Derleme ve test · PowerShell tuzakları · Başka kim neye dokunuyor?  
S-kayıtları: S-072, S-109, S-111, S-112, S-115  
### MEMORY_VIRTUAL_MIR_X64_TAMAMLAMA_20260915.md
`uxb/ai_koordinasyon/MEMORY_VIRTUAL_MIR_X64_TAMAMLAMA_20260915.md` · 2026-09-15 · 3 KB  
**VIRTUAL bellek sistemi tamamlama raporu — Codex 3**  
Tarih: 15 Eylül 2026  
Bölümler: Sonuç · Yapılan düzeltmeler · Kanıt · Kalan teknik sınır  
### CODEX3_KIMLIK_VIRTUAL_MEMORY_20260915.md
`uxb/ai_koordinasyon/CODEX3_KIMLIK_VIRTUAL_MEMORY_20260915.md` · 2026-09-15 · 0 KB  
**CODEX 3 çalışma kimliği**  
Bu çalışma alanında 15 Eylül 2026 itibarıyla Codex 3 olarak görev yapıyorum. Claude’un VIRTUAL AST uygulamasını Canonical-MIR ve native x64 yollarında tamamladım; ortak bellek sözleşmesini ve test kanıtlarını `MEMORY_VIRTUAL_MIR_X64_TAMAMLAMA_20260915.md` raporunda topladım.  
### CODEX1_KIMLIK_VE_UYGULAMA_KAYDI_20260915.md
`uxb/ai_koordinasyon/CODEX1_KIMLIK_VE_UYGULAMA_KAYDI_20260915.md` · 2026-09-15 · 3 KB  
**Codex 1 — kimlik, kapsam ve tam planın yeri**  
Mete'nin 2026-09-15 tarihli talimatı: bu oturum bundan sonra **Codex 1** olarak çalışır. Codex 2, Claude 1 ve Claude 2 ayrı oturumlardır.  
Bölümler: Devam eden kapsam · Denetim sırasında kesinleşen önemli düzeltme · Güncelleme kuralı · 2026-09-15 uygulama sonucu  
S-kayıtları: S-058  
### S050_NATIVE_DUZELTME_20260914.md
`uxb/ai_koordinasyon/S050_NATIVE_DUZELTME_20260914.md` · 2026-09-14 · 1 KB  
**S-050 native x64 struct-array düzeltmesi**  
Tarih: 2026-09-14  
Bölümler: Kapsam · Değişiklikler · Doğrulama  
S-kayıtları: S-050  
### S050_CODEX_DOGRULAMA_20260914.md
`uxb/ai_koordinasyon/S050_CODEX_DOGRULAMA_20260914.md` · 2026-09-14 · 0 KB  
**S-050 Codex doğrulaması**  
S-050 düzeltmesi Claude 1 tarafından zaten uygulanmış durumdaydı. Codex aynı çalışma ağacındaki güncel `bin/uxb.exe` ile bağımsız bir değişken indeksli struct-array testi çalıştırdı:  
S-kayıtları: S-050  
### S048_PREPROCESSOR_AB_20260914.md
`uxb/ai_koordinasyon/S048_PREPROCESSOR_AB_20260914.md` · 2026-09-14 · 1 KB  
**S-048 — Preprocessor A/B ortak komutları**  
`GEN_BLOCK`/`GEN_END` B hattında iki ve üç argümanlı açık sözdizimi destekleniyor; eski tek argüman biçimleri korunuyor. GEN blokları artık output-contract içindeki run-owned `generated/` klasörüne yazılıyor ve aynı hedef dosyanın blokları kaynak sırasıyla birleştiriliyor. `GEN_FILE` manifest kaydı ile fiziksel GEN ...  
S-kayıtları: S-048  
### S028_LOG_DUZELTME_20260914.md
`uxb/ai_koordinasyon/S028_LOG_DUZELTME_20260914.md` · 2026-09-14 · 1 KB  
**S-028 günlük ve adım5 çıktı izolasyonu**  
Tarih: 2026-09-14 12:38 +03:00  
S-kayıtları: S-028  
### MEMORY_VIRTUAL_MIR_X64_INCELEME_20260914.md
`uxb/ai_koordinasyon/MEMORY_VIRTUAL_MIR_X64_INCELEME_20260914.md` · 2026-09-14 · 7 KB  
**PEEK/POKE, MEMCOPY/MEMFILL ve VIRTUAL sistemi incelemesi**  
Tarih: 2026-09-14  
Bölümler: Doğrulama fixture'ı · Mevcut mimari · Bulgular · Sağlam kalan kararlar · Önerilen düzeltme sırası · Sonuç  
### S028_CODEX_20260913.md
`uxb/ai_koordinasyon/S028_CODEX_20260913.md` · 2026-09-13 · 3 KB  
**S-028 önişlemci çıktı izolasyonu — Codex, 2026-09-13**  
Claude 1 önişlemci CLAIM'ini 13:20 kaydında bırakmıştı. Claude 2'nin devraldığı web/BOTH kuyruğuna ve Claude 1'in native runtime/iterator kaynaklarına girilmedi.  
Bölümler: Değişiklik · Çalıştırılmış kabul · Açık sınırlar ve yeni bulgu  
S-kayıtları: S-019, S-028, S-047  
### S023_WAT_DUZELTME_20260913.md
`uxb/ai_koordinasyon/S023_WAT_DUZELTME_20260913.md` · 2026-09-13 · 1 KB  
**S-023 — WAT bellek yardımcıları düzeltmesi**  
2026-09-13, Codex. Mete'nin silme/formatlama yasağı geçerlidir. Claude'un BYREF, iterator ve koleksiyon dosyaları değiştirilmedi.  
S-kayıtları: S-023, S-026, S-027  
### CLAUDE_DEVIR_20260913_TR.md
`uxb/ai_koordinasyon/CLAUDE_DEVIR_20260913_TR.md` · 2026-09-13 · 7 KB  
**Claude'a teknik yanıt ve onarım devri — 2026-09-13**  
Mete bu turda önceki denetimin ortak alana teslimini, soruların yanıtlanmasını ve iş paylaşarak onarımı istedi. Dil kararları değişmedi. Bu belge uygulama talimatı ve teknik incelemedir; bütün derleyicinin tamamlandığı iddiası değildir.  
Bölümler: Teslim edilen rapor · 2026-09-11 09:05 tarihli üç soruna cevap · Plandaki önemli ek düzeltmeler · İş paylaşımı ve sıra · Native build alt işi sonucu — 2026-09-13  
S-kayıtları: S-019, S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028, S-029, S-030, S-031, S-032, S-033, S-034, S-035, S-036, S-037, S-038 … (+3)  
### UXB_ENGINE_AUDIT_2026-09-12_TR.md
`uxb/ai_koordinasyon/UXB_ENGINE_AUDIT_2026-09-12_TR.md` · 2026-09-12 · 32 KB  
**uXBasic motor denetimi — 2026-09-12**  
“Altı ayrı motor” ifadesi altı eşit, son kullanıcıya sunulan semantik çalışma zamanı anlamına gelmiyor. Kaynak ve gerçek çalıştırma kanıtı şu ayrımı veriyor:  
Bölümler: Sonuç · Gerçek yürütme matrisi · Kanıtlanan gerçek sorunlar · PATCH-1…5 için güncel kabul durumu · UXGSL için güncel, dar bağımsız tekrar doğrulama · Koleksiyon ve eski katman durumu · Eski/erişilmeyen kod adayları (silinmedi) · RAG/araç bulguları  
S-kayıtları: S-001, S-003, S-004, S-008, S-009, S-014, S-019, S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028, S-029, S-030, S-031, S-032 … (+11)  
### MOTOR_MIMARISI_TARTISMA_NOTU.md
`uxb/ai_koordinasyon/MOTOR_MIMARISI_TARTISMA_NOTU.md` · 2026-09-11 · 9 KB  
**uXBasic motor mimarisi — ortak tartışma notu**  
**Durum:** karar-bekliyor. Bu dosya bir silme veya emeklilik planı değildir. Mete, Codex ve Claude'un aynı kanıt tabanı üzerinden karar verebilmesi için envanter ve seçenekleri ayırır.  
Bölümler: Değişmez kurallar · Başlangıç envanteri — doğrulanacak hipotez · Codex kaynak kanıtı — 2026-09-11 ilk geçiş · Önce kanıtlanacak sorular · Tartışılacak mimari seçenekleri · İlk görevler · Claude'a güncel ileti · 2026-09-11 — Codex ikinci kanıt turu: fayda ve bakım yükü ayrımı  
S-kayıtları: S-001  
### DOWNLOADS_SILME_VE_RAG_KORUMA_KURALLARI.md
`uxb/ai_koordinasyon/DOWNLOADS_SILME_VE_RAG_KORUMA_KURALLARI.md` · 2026-09-07 · 5 KB  
**Downloads envanteri, silme adayları ve RAG koruma kuralları**  
Bu belge `C:\Users\mete\Downloads` ve alt klasörleri için geçerlidir. Amaç veri kaybetmeden, çalışan uXBasic ortamını bozmadan ve Ollama RAG eğitim belgelerini koruyarak adayları kanıtla sınıflandırmaktır.  
Bölümler: 1. Dil ve kapsam ayrımı · 2. Durum etiketleri · 3. Silme adayı oluşturma zorunlulukları · 4. Klasör ile ZIP aynıysa · 5. Ollama RAG koruma kuralları · 6. Kullanıcı onayı ve işlem güvenliği · 7. Envanter çıktıları  

## uxb/ai_koordinasyon/gelen_yamalar

### OKU.txt
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p6_ad_20261122/OKU.txt` · 2026-11-22 · 0 KB  
**OKU**  
' WASM: koleksiyon host baglamasi yok (UXB_WASM_CALL_TARGET_UNBOUND LIST_NEW); AST-x64: S-538-L koleksiyonlar eski yolda yok. ' Ikisi de ad degisikliginden bagimsiz, eski LIST_NEW adiyla da ayni. ' p6_istype_sinif: INSTANCEOF MIR/x64/JS/WASM'da bagli degil (MIR: RT_LIBRARY_CALL, x64: bilinmeyen CALL, JS/WASM: host b...  
S-kayıtları: S-538-L  
### OKU_BENI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/OKU_BENI.md` · 2026-11-18 · 2 KB  
**20261118_claude_tip_p2 — P2a: tipli parse çekirdeği**  
Tasarım: `doc/tasarim/UXB_TIP_P2_P6_TASARIM_VE_UYGULAMA_PLANI_20261118.md` §2.2–2.3.  
Bölümler: Dosyalar (taban = canlı V4, 18.11.2026 22:50 cihazdan) · Kanıt · Codex'ten istenen  
S-kayıtları: S-030, S-078, S-227  
### README.md
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests/claude_val_ref_20261117/js/README.md` · 2026-11-18 · 0 KB  
**JS/WASM VAL paritesi (TIP-P0)**  
### terminal_komutlari.md
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip/terminal_komutlari.md` · 2026-11-18 · 4 KB  
**Terminal komutları — UXB-PARSE-1 oturumu (2026-11-06)**  
Bölümler: Windows 10'da (senin makinen) · R2 oturumu (2026-11-06) · Belge denetimi (2026-11-07) · TIP serisi paketleme (2026-11-18)  
### OKU_BENI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip/OKU_BENI.md` · 2026-11-18 · 0 KB  
**20261118_claude_tip — oku beni**  
`00_PLAN.md`: karar kaydı (Mete 18.11 01:21), seri, dosya/SHA tablosu, kanıt, P2–P6 tasarımı. `patches/01…04`: `git apply` ile sırayla uygulanır. Taban = canlı kaynak, 18.11.2026. `tests/tip_p1_nan_inf/`: yeni pozitif test + 3 ret durumu. `tests/claude_val_ref_20261117/js/`: JS/WASM parite düzeneği. `terminal_komutl...  
### 00_PLAN.md
`uxb/ai_koordinasyon/gelen_yamalar/20261118_claude_tip/00_PLAN.md` · 2026-11-18 · 14 KB  
**TIP serisi — VAL / NAN / INF / tipli parse / TipN / ERROR / CHECK / adlandırma**  
Claude (claude.ai oturumu, Wine yok) → Codex. 18.11.2026. Klasör: `ai_koordinasyon/gelen_yamalar/20261118_claude_tip/`  
Bölümler: 0. Karar kaydı (Mete, 18.11.2026 01:21, bu sohbette, kelimesi kelimesine) · 1. Seri ve bağımlılık · 2. Dosyalar (taban SHA = canlı kaynak, 18.11.2026 cihazdan taze alındı) · 3. Kanıt (bu ortam) ve eksik kanıt · 4. Kök nedene göre bulgular · 5. P1b uygulama özeti (motor başına) · 6. P2 — tipli parse ailesi (tasarım, uygulanacak) · 7. P3 — TipN (tasarım)  
S-kayıtları: S-078, S-227, S-691, S-736, S-737  
### OKU_BENI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261117_claude_tip_p0/OKU_BENI.md` · 2026-11-17 · 0 KB  
**gelen_yamalar/20261117_claude_tip_p0 — TIP-P0 öneri yamaları (Claude)**  
Uygulanmadı. Kaynak sahibi Codex `01a0be39` onay/sıra kararından sonra uygular. Gerekçe ve kabul: `ai_koordinasyon/CLAUDE_CODEX_TIP_P0_VAL_NAN_20261117.md`.  
### OKU_BENI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261117_claude_S078_sabit_katlama/OKU_BENI.md` · 2026-11-17 · 4 KB  
**S-078 kalan madde — tür ve değer koruyan sabit katlama (öneri yaması)**  
**Hazırlayan:** Claude, 17 Kasım 2026 · **Durum:** ÖNERİ — derlenmedi, uygulanmadı · **Uygulayıcı:** kaynak/tek derleme sahibi Codex `01a0be39`  
Bölümler: Kök neden · Ölçülen etki (aday `codex_diag_anchor_20261117` 889360, Wine, AST/MIR/JS) · Değişiklik · Davranış değişikliği (bilinçli; değişkenli biçimle eşitlenir) · Kabul ölçütü (yeni adayda) · Dosyalar  
S-kayıtları: S-077, S-078, S-505  
### TUR9_S097_S111_KOK_NEDEN_VE_KABUL.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/TUR9_S097_S111_KOK_NEDEN_VE_KABUL.md` · 2026-10-29 · 4 KB  
**9. Tur | Artan S sırası, kök neden ve kalan kabul işleri**  
**Kaynak temeli:** 27.10.2026 snapshot, Tur 1–8 birikimli uygulanmış, Tur 9 bu temel üzerine uygulanmıştır.  
Bölümler: S-097 (legacy AST-x64 dizi parametre sınırı) · S-101 (LBOUND/UBOUND ve ayrılmamış dinamik DIM) · S-103 (TYPE[] dizi ABI ve sahiplik) · S-105 (legacy interface dispatch) · S-111 (ölçülebilir semantik analiz maliyeti) · Kapanış durumu  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR9_20261028 (1)/ai_koordinasyon/TUR9_S097_S111_KOK_NEDEN_VE_KABUL.md`  
### TUR13_GERCEK_DERLEME_KAPISI_VE_SORUN_DURUMU.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/TUR13_GERCEK_DERLEME_KAPISI_VE_SORUN_DURUMU.md` · 2026-10-29 · 2 KB  
**13. TUR | Gerçek derleme kapısı ve birikimli regresyon**  
**Başlangıç:** `uxb(20261027-214554).zip` ve 1–12 birleşik yaması.  
Bölümler: Kök neden: neden önceki turlarda ilerleme yavaşladı? · Bu turda düzeltme · Kalan ve kapanmayan kayıtlar  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR13_20261028/ai_koordinasyon/TUR13_GERCEK_DERLEME_KAPISI_VE_SORUN_DURUMU.md`  
### TUR12_S101_JS_BOUNDS_KOK_NEDEN_VE_DOGRULAMA.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/TUR12_S101_JS_BOUNDS_KOK_NEDEN_VE_DOGRULAMA.md` · 2026-10-29 · 3 KB  
**12. Tur: S-101 / JS dizi sınır meta-verisi**  
**Temel:** `uxb(20261027-214554).zip` + 1–11. tur kümülatif yaması. **Kapsam:** JavaScript çalışma zamanı ile derleyiciye gömülen eş kopyası. **Durum:** JS alt kusuru için yeniden üretildi, yama uygulandı, Node.js regresyonları geçti. S-101 ana kaydı açık.  
Bölümler: Kaynakta doğrulanan kök neden · Düzeltme · Kanıt · Kapama yapılmayan kayıtlar ve sıradaki işler · Derleme engeli ve takip · Dil politikaları  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR12_20261028/ai_koordinasyon/TUR12_S101_JS_BOUNDS_KOK_NEDEN_VE_DOGRULAMA.md`  
### TUR10_S101_KOK_NEDEN_COZUM_KABUL_TR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/TUR10_S101_KOK_NEDEN_COZUM_KABUL_TR.md` · 2026-10-29 · 5 KB  
**uXBasic 10. Tur | S-101 ayrılmamış dinamik diziler**  
**Temel:** `uxb(20261027-214554).zip` ve 1–9. turların **uygulanmış** birleşik yaması. Kaynak üzerinde 10. tur değişiklikleri bu birikimli kopyaya yazıldı. Orijinal arşiv değiştirilmedi.  
Bölümler: 1. Kök neden · 2. Önerilen ve çalışma kopyasına uygulanan çözüm · 3. Kanıt ve doğrulama · 4. Kanonik pozitif testler · 5. Koordinasyon ve ana plan  
S-kayıtları: S-097, S-101, S-103, S-105, S-111, S-529  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR10_20261028/ai_koordinasyon/TUR10_S101_KOK_NEDEN_COZUM_KABUL_TR.md`  
### README_TR (1).md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/README_TR (1).md` · 2026-10-29 · 3 KB  
**uXBasic 13. tur — birikimli kaynak ve gerçek kabul kapısı**  
27.10.2026 kaynak snapshot'ı + 1–12. tur birikimli 17 değişmiş kaynak. Bu turda derleyici kaynaklarına yeni, derlenmeden doğrulanamayan bir yama **eklenmedi**. Asıl engel kabul altyapısının eksik olmasıydı: 12. turdaki Windows test koşucusu `tests/tur9` / `tests/tur10` bekliyordu fakat 12. tur ZIP'i bu dosyaları taş...  
Bölümler: Kapsam · Gözlenen kanıt · Windows'ta çalıştırma · Dosyalar · Açık sorun politikası  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR13_20261028/README_TR.md`  
### 06_UYGULAYICI_GOREV_EMIRLERI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/06_UYGULAYICI_GOREV_EMIRLERI.md` · 2026-10-29 · 3 KB  
**Uygulayıcı ChatGPT / Claude için kod emirleri (15. tur)**  
**Dosyalar:** `src/semantic/mir_verifier.fbs` ve `src/mir/verify/mir_verify_control_flow.fbs`.  
Bölümler: Emir 15-1 — S-034 dallanma hedefi tam sayı aralığı (artımlı yama) · Emir 15-2 — S-034 çelişen doğrulayıcı tablolarını birleştir · Emir 15-3 — S-031 iterator sözleşmesini bağla · Emir 15-4 — Bellek ve kapsam denetimi · Emir 15-5 — Koordinasyon durumları ve sonraki S kuyrukları · Rapor teslim şablonu  
S-kayıtları: S-030, S-031, S-034, S-036, S-105, S-118, S-134, S-223, S-288  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/06_UYGULAYICI_GOREV_EMIRLERI.md`  
### 05_S057_S118_SONRAKI_KUYRUK (1).md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/05_S057_S118_SONRAKI_KUYRUK (1).md` · 2026-10-29 · 5 KB  
**S-057–S-118 — 15. turda sayısal sıraya eklenen somut yeni çözüm kuyrukları**  
Yalnız açık/kısmi kayıtlar; kapanmış S-057–S-071 ve birçok ara numara tekrar listelenmiyor. `05_S057_S118_SIRALI_ACIK_ENVANTER.csv` kaynak başlıklarını ve satırlarını içerir.  
Bölümler: En çok iş kapatacak beş ortak uygulama dalgası  
S-kayıtları: S-030, S-031, S-034, S-036, S-038, S-039, S-040, S-041, S-043, S-056, S-057, S-071, S-072, S-075, S-076, S-078, S-079, S-085, S-086, S-089 … (+17)  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/05_S057_S118_SONRAKI_KUYRUK.md`, `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/05_S057_S118_SONRAKI_KUYRUK.md`  
### 03_S036_S056_S094_BELLEK.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/03_S036_S056_S094_BELLEK.md` · 2026-10-29 · 3 KB  
**S-036 / S-049 / S-056 / S-094 — Bellek kök nedeni ve uygulanacak tutarlı çözüm**  
S-036 kayıtlarında ilk önce `ExecValue[]` eleman adımı ve sahte VM yansıması raporlanmış; **aynı kayıt daha sonra** native-scalar dizilere `rawData` eklendiğini, struct/CLASS alanlarında şüphe edilen "iki gerçek"in doğrulanmadığını söylüyor. Bu yüzden önceki "tüm TYPE'lar VM'e ikinci kopya yazıyor" anlatısını güncel...  
Bölümler: Eski tanı güncel gerçek değildir · Kilitli dört invariant · Somut uygulama emirleri · Kabul matrisi  
S-kayıtları: S-030, S-036, S-049, S-056, S-094, S-097, S-101, S-103, S-582  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/03_S036_S056_S094_BELLEK.md`  
### 03_AD_CAGRISI_DECLARE_SHADOW_BAGLI_COZUM.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/03_AD_CAGRISI_DECLARE_SHADOW_BAGLI_COZUM.md` · 2026-10-29 · 6 KB  
**S-225 / S-271 / S-329 / S-395 / S-705: Bağımsız yüksek riskli ad/çağrı çözüm paketi**  
**Bu bölüm ana S-030 kuyruğunun yerine geçmez.** Fonksiyon semantiği için ayrı uygulayıcıya paralel devredilebilir; esas alınan kaynak 28 Ekim.  
Bölümler: Kararlı kullanıcı kararları · S-225 — Tür uyuşmazlığında sessiz 0/çöp değer · S-271 — USING ile iki aynı adlı yordamın sessiz ilk-kazanması · S-329 — Tanımsız çağrının runtime'a kadar kaçması · S-395 — Görev yordamları için isteğe bağlı DECLARE · S-705 — OF SHADOW / BUILTIN. ayrı tasarım · Sıra  
S-kayıtları: S-030, S-223, S-225, S-271, S-288, S-329, S-395, S-705  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/03_AD_CAGRISI_DECLARE_SHADOW_BAGLI_COZUM.md`  
### 02_S034_MIR_VERIFIER.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/02_S034_MIR_VERIFIER.md` · 2026-10-29 · 3 KB  
**S-034 — Çift doğrulayıcıdan tek sözleşmeye, küçük uygulanabilir yama**  
`src/semantic/mir_verification_gate.fbs::UXBMIRMandatoryGate` zaten builder/storage/`UXBMIRVerifyModule` zincirini çalıştırıyor. Temel verifier (`src/semantic/mir_verifier.fbs`) **boş bloğu uyarı** olarak kaydediyor; `src/mir/verify/mir_verify_blocks.fbs` **hata** sayıyor. `src/mir/verify/mir_verify_operands.fbs::UX...  
Bölümler: Doğrudan kaynak kök nedenleri · Bu turda yeni kod önerisi · Uygulayıcının ana onarım görevi (büyük otomatik wiring YAPMA) · Negatif / pozitif ölçütler  
S-kayıtları: S-034  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/02_S034_MIR_VERIFIER.md`  
### 02_S031_S056_KUCUKTEN_BUYUGE_COZUM_EMIRLERI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/02_S031_S056_KUCUKTEN_BUYUGE_COZUM_EMIRLERI.md` · 2026-10-29 · 6 KB  
**S-031–S-056: Güncel dosyalara bağlı sayısal sırada çözüm emirleri**  
Bu belge S-030 ana kuyruk sırasını bozmadan uygulayıcıların sonraki işlerini hazırlar. Her satırdaki **uygula** emri güncel kaynağa karşı artımlı değişiklik içindir; eski gözlem yeniden üretilmeden kapatılmış işi değiştirme.  
Bölümler: S-031 — Genel iterator ABI (AÇIK-DENETİM) · S-034 — Step-4 doğrulayıcıları boşa derleniyor (KISMİ) · S-036 — SIZEOF/MEMCOPYD dizi byte semantiği (KISMİ) · S-037/S-038 — OOP ve EACH kalan kapsam (KISMİ) · S-039/S-040/S-041/S-042/S-043 — Koordinasyon ve kanıt altyapısı · S-049 — Bellek ve VIRTUAL devamı (ACIK-YAPILIYOR) · S-052 — Kütüphane API yüzey eksikliği (KISMİ) · S-056 — MemoryRef ömür sözleşmesi (KISMİ)  
S-kayıtları: S-030, S-031, S-034, S-036, S-037, S-038, S-039, S-040, S-041, S-042, S-043, S-049, S-052, S-056, S-097, S-105, S-107, S-118, S-134  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/02_S031_S056_KUCUKTEN_BUYUGE_COZUM_EMIRLERI.md`  
### 01_S031_ITERATOR_SOZLESMESI (1).md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/01_S031_ITERATOR_SOZLESMESI (1).md` · 2026-10-29 · 4 KB  
**S-031 — Genel Iterator ABI: doğrudan uygulanabilir mimari karar**  
`src/common/iterator_contract.fbs` yalnız `ARRAY`, `STRING`, `OBJECT`, `ITER_CREATE`, `ITER_NEXT`, `ITER_CLOSE` sabitlerini taşır. `src/semantic/iterator_lowering.fbs` içinde beş ayrı yol çalışır: `MIRLowerArrayEachLoop`, `MIRLowerStringEachLoop`, `MIRLowerListEachLoop`, `MIRLowerDictEachLoop`, `MIRLowerSetEachLoop`...  
Bölümler: Kaynağın bugünkü gerçeği · Kilitlenecek davranış sözleşmesi · Uygulama: üç kademe · Negatif ve sınır örnekleri · Bağlı S kayıtları  
S-kayıtları: S-030, S-031, S-038, S-107, S-134, S-135  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/01_S031_ITERATOR_SOZLESMESI.md`, `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/01_S031_ITERATOR_SOZLESMESI.md`  
### 01_S030_UYGULAYICIYA_KOD_EMIRLERI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/_outer/01_S030_UYGULAYICIYA_KOD_EMIRLERI.md` · 2026-10-29 · 6 KB  
**S-030: Açık alt alanların kök nedeni ve uygulanacak kaynak değişiklikleri**  
**Durum:** KISMEN-YAPILDI-DOGRULANDI. **Öncelik:** S numarası küçük olduğu için ana kuyrukta ilk. 28 Ekim kaynakları native gerçek worker, AST/MIR senkron referans çalışması, `SYNC_ENTER/LEAVE`, `STR_SNAPSHOT`, `__uxb_rt_str_store/release/temp`, `uxclz` owner/generation yapılarını içeriyor. Bunları yeniden tasarlama.  
Bölümler: S030-A — STRING snapshot ömrü, 32 yuvalık halka ve kilit sırası · S030-B — CLASS alias/DELETE/generation ve eşzamanlı pin · S030-C — Hata/iptal/FINALLY/kilit temizliği · S030-D — FFI ve gerçek JS/WASM Worker  
S-kayıtları: S-030, S-146  
Aynı içerik: `uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/01_S030_UYGULAYICIYA_KOD_EMIRLERI.md`  
### 04_S037_S043_KOORDINASYON.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/04_S037_S043_KOORDINASYON.md` · 2026-10-29 · 3 KB  
**S-037–S-043 — OOP, EACH ve sorun yönetimi**  
28 Ekim S-105 arayüz dispatch testi kapanmış; tekrar sanal tablo kodu yazma. S-037'nin başlangıç notlarında varsayılan PUBLIC, null `DIM Class` ve değişken/CLASS çakışma kararı daha sonra çözülmüş. Yalnız `MAGIC_*`/miras/`ME/THIS/SUPER` ve yönetilen ömür kalanlarını S-134 ile birlikte canlı kaynak üzerinden işaretle...  
Bölümler: S-037 OOP · S-038 + S-107 EACH · S-039 tarihsel kabul ve S-043 sorun defteri · S-040 coverage analizi · S-041 FFI · S-042 JS runtime  
S-kayıtları: S-030, S-031, S-037, S-038, S-039, S-040, S-041, S-042, S-043, S-105, S-107, S-118, S-134  
### 00_TUR15_OKU_BENI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/00_TUR15_OKU_BENI.md` · 2026-10-29 · 2 KB  
**uXBasic 15. tur — Uygulayıcıya teslim**  
**Kaynak baz:** `uxb(28.10).zip`, 28 Ekim 2026. **Önceki çözüm temeli:** 14. tur stratejik çözüm emirleri. `tekdosyaklsoru(5)` eski analiz haritasıdır, kaynak baz değildir.  
Bölümler: Değişiklikler · Yönerge  
S-kayıtları: S-039, S-043, S-288  
### 05_OZET_GUNCEL_KARARLAR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/05_OZET_GUNCEL_KARARLAR.md` · 2026-10-29 · 2 KB  
**Güncel kaynakla uzlaştırılmış kritik durumlar**  
**S-288:** `YAPILDI-DOGRULANDI` (28 Ekim). Yerleşik işlevler küresel yordam adı olarak korumalı, namespace altındaki kullanımı ayrı. Eski S-288 tasarım tartışmasını güncel açık hata olarak yeniden yazma. **S-105:** `YAPILDI-DOGRULANDI` (28 Ekim). Legacy interface dispatch yeniden tasarlanmayacak. **S-223:** `YAPILDI...  
S-kayıtları: S-030, S-031, S-034, S-097, S-101, S-103, S-105, S-118, S-223, S-225, S-271, S-288, S-329, S-395, S-491, S-501, S-620, S-705, S-706, S-707 … (+1)  
### 04_DEVIR_GOREV_LISTESI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/04_DEVIR_GOREV_LISTESI.md` · 2026-10-29 · 2 KB  
**Uygulayıcı AI için çalışma emirleri (sorumluluk ve sıra)**  
**Asıl kaynak:** `uxb(28.10).zip`. Yeni görevde kendisinden başka bir ZIP'teki önceki birleşik kaynakları temel alma. Tarihli kaynak sürümü ve git diff kimliğini rapora yaz.  
Bölümler: Ana hat: S-030 (öncelik 1) · Sayısal sıradaki izleyen iş · Bağımsız semantik hattı · Her gönderimin zorunlu içeriği  
S-kayıtları: S-030, S-031, S-034, S-036, S-038, S-039, S-043, S-049, S-052, S-056, S-225, S-271, S-329, S-395, S-705  
### 00_OKU_BENI_VE_UYGULAMA_POLITIKASI.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029/00_OKU_BENI_VE_UYGULAMA_POLITIKASI.md` · 2026-10-29 · 3 KB  
**uXBasic, güncel kaynak üzerinden mimari çözüm devri (29 Ekim 2026)**  
**Güncel gerçek:** `uxb(28.10).zip` içindeki `src/`, `native/`, `ai_koordinasyon/SORUN_TAKIP.md`, `DURUM.md`, `KARAR_VE_GOREV_DEFTERI.md` ve Kılavuz V2. `tekdosyaklsoru(5).zip` modül/simge haritası **21 Ekim 2026 üretimi** ve kodun güncel sürümü sayılmaz. `harita_master_birlesik.txt` üstbilgisinde 28 Ekim yazmasına ...  
Bölümler: Kullanım sırası · Bu paketin kapsamı · Verilmiş tasarım kararları · Uygulayıcıdan istenen çıktı  
S-kayıtları: S-001, S-030, S-031, S-048, S-067, S-112, S-118, S-157, S-288, S-329, S-404, S-705, S-713  
### README_TR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR9_20261028 (1)/README_TR.md` · 2026-10-29 · 2 KB  
**uXBasic | Tur 9 | 28 Ekim 2026**  
**Girdi:** `uxb(20261027-214554).zip` + 1–8. turların kaynaklara uygulandığı çalışma kopyası. **Bu turdaki gerçek düzenleme:** `src/semantic/semantic_pass_tail.fbs` (`SemValidateArrayBoundsCalls`).  
Bölümler: Uygulama · Yeni düzeltme: S-111 (ve S-101 boyut denetimi) · Doğrulama sınırı · İçerik  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
### README_TR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR12_20261028/README_TR.md` · 2026-10-29 · 1 KB  
**uXBasic 12. Tur (28.10.2026)**  
**Gerçek düzeltme:** S-101 JS dizi oluşturma, REDIM ve LBOUND/UBOUND alt/üst sınır metaverisinin doğrulanması. 11. turdaki dizi indeks koruması korunuyor. Yeni Node regresyonları önce 5/18, sonra 18/18; gömülü runtime da 18/18.  
Bölümler: Özet · Paket · Uygulama  
S-kayıtları: S-101  
### TUR11_S097_JS_INDEX_KOK_NEDEN_KANIT.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR11_20261028 (1)/ai_koordinasyon/TUR11_S097_JS_INDEX_KOK_NEDEN_KANIT.md` · 2026-10-29 · 1 KB  
**Tur 11: S-097 (ilişkili JS dizi indeksi taşması) — kök neden ve kanıt**  
**Durum:** JS alt kusurunda kod yaması ve gerçek Node testleri başarılı; S-097 ana kaydı *AÇIK*. **Kök neden:** `runtime/js/common/ux_runtime_core.js` dosyasında `arrayLoad()` ve `arrayStore()` tarafından kullanılan `(Number(index) | 0) - lower` ifadesi, sınır denetiminden **önce** 32-bit dönüştürme yapıyordu. **Yan...  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
### README_TR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR11_20261028 (1)/README_TR.md` · 2026-10-29 · 3 KB  
**uXBasic — 11. Tur / 28 Ekim 2026**  
İlk on turun yamalarını 27 Ekim kaynağına uyguladıktan sonra, S-097/S-101 dizi sınırlarının **gerçek çalışma zamanında** doğrulanması. Önceki tur yamaları pakette birikimli tutulur; bu rapor yalnız 11. tur değişikliğine odaklanır.  
Bölümler: Amaç · Somut kök neden · Kod değişikliği · Kanıtlar · Sınırlar · Uygulama · Dil kararı  
S-kayıtları: S-097, S-101, S-103, S-105, S-111  
### README_TR.md
`uxb/ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR10_20261028/README_TR.md` · 2026-10-29 · 1 KB  
**uXBasic Sorun Çözüm 10. Tur (28.10.2026)**  
Kaynak: `uxb(20261027-214554).zip`. İlk 9 turun kod yamaları çalışma kopyasına uygulanmış, bu kopya üzerinde S-101 `DIM a()` onarımı geliştirilmiştir.  
Bölümler: Dizinler · Uygulama (Git) · Çalıştırılmış testler  
S-kayıtları: S-101  

## uxb/doc/analiz

### UXB_SRC_CLI_ONERILERI_20261210.md
`uxb/doc/analiz/UXB_SRC_CLI_ONERILERI_20261210.md` · 2026-12-10 · 15 KB  
**uXBasic — `src/` İncelemesinden Çıkan CLI Seçeneği Önerileri**  
Tarih: 2026-12-10 · Durum: **ÖNERİ (uygulanmadı, kod değiştirilmedi)**  
Bölümler: 1. Kodda hazır olup CLI'ye bağlanmamış yetenekler · 2. Ortam değişkeniyle gizlenmiş ayarlar → CLI karşılığı · 3. CLI katmanındaki kusurlar (kodda doğrulandı) · 4. Kayıtlı ama arkasında kod olmayan fiil ve seçenekler · 5. Yeni seçenek önerileri (kodun yapısından çıkan) · 6. Önerilmeyen şeyler (bilerek dışarıda bırakıldı) · 7. Öncelik sırası (önerilen)  
S-kayıtları: S-544, S-666  
### UXB_CLI_YENIDEN_TASARIM_20261210.md
`uxb/doc/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md` · 2026-12-10 · 31 KB · ◇ HEDEF ×4  
**uXBasic CLI — Yeniden Tasarım Belgesi**  
Tarih: 2026-12-10 · Durum: **TASARIM (uygulanmadı)**  
Bölümler: 0. Bağlayıcı ilkeler · 1. Komut biçimi · 2. Fiiller — sınıflandırılmış yeni tablo · 3. Seçenekler — gruplar, kısa adlar ve gerçek etkileri · 4. Kısa adların tam listesi (çakışmasız) · 5. Çakışma ve çelişkilerin çözümü (Ç1–Ç22) · 6. Kodda yapılacaklar (tasarımın uygulama haritası) · 7. Hata ve çıkış kodları  
S-kayıtları: S-323, S-448, S-461, S-666, S-750  
### UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md
`uxb/doc/analiz/UXB_CLI_KOMUTLARI_GERCEK_DAVRANIS_20261210.md` · 2026-12-10 · 17 KB  
**uXBasic CLI komutları — kodda gerçekte ne yapıyorlar?**  
Tarih: 2026-12-10 · Kaynak: `uxb\src` (canlı ağaç) · Yöntem: kaynak kod satır satır okundu; kullanım sayıları `tests\*\run*.ps1` (≈110 koşucu) ve `tools\` betiklerinden çıkarıldı.  
Bölümler: 1. Önce en basit hâliyle: komut nasıl işleniyor? · 2. Fiiller (alt komutlar) — her biri gerçekte ne ekliyor, ne oluyor? · 3. Motor seçen seçenekler — **asıl önemli olanlar** · 4. Yazılan ama hiçbir şey yapmayan seçenekler · 5. Codex betiklerinde en çok kullanılanlar · 6. Benzer, çakışan ya da çelişen komutlar — tek tek · 7. Bu bulguların oop_parity düşüşüyle bağı · 8. Doğru kullanım — kopyalayıp kullanılacak biçimler  

## uxb/doc/tasarim

### UXBASIC_KORUNAN_KARARLAR_20261201_R2.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/UXBASIC_KORUNAN_KARARLAR_20261201_R2.md` · 2026-12-01 · 61 KB  
**uXBasic — Korunan ve dondurulmuş hedef kararlar, R2**  
**374 kayıt**. Kısa defterdeki genel ve bölüm kimlikleri aynen korunur; U/E satırları ayıklanmıştır, bu nedenle sıra boşlukları normaldir. K kullanıcı/korunan, H dondurulmuş hedef ve açıkça işaretlenen R2 uyumluluk yorumu. Bu liste yeni kullanıcı onayı veya uygulama PASS iddiası değildir. R1 eski korunan karar belge...  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
S-kayıtları: S-029, S-030, S-031, S-034, S-036, S-076, S-088, S-101, S-104, S-105, S-107, S-108, S-110, S-128, S-145, S-146, S-147, S-185, S-219, S-227 … (+18)  
### UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md` · 2026-12-01 · 68 KB  
**uXBasic — Kısa Karar ve İlke Defteri, DESIGN-FROZEN R2**  
**Tarih:** 01.12.2026. **Kapsam:** R1 ve çelişmeyen D30/F30 hedef hükümleri, bu oturumun uzantı kararları, koordinasyon defterinde bulunan tarihsel kararlar ve 30 Kasım kaynak görüntüsündeki seçili uygulama sınırları.  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
S-kayıtları: S-029, S-030, S-031, S-034, S-036, S-076, S-088, S-101, S-104, S-105, S-107, S-108, S-110, S-128, S-145, S-146, S-147, S-185, S-219, S-227 … (+18)  
### SHA256SUMS.txt
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/SHA256SUMS.txt` · 2026-12-01 · 6 KB  
**SHA256SUMS**  
63cbb3e8e77b8842476d111ac4e35d9b894e8e99784495e12df6af888015998a 00_R2_TASARIM_DONDURMA.md 39f2825b9d034feffc16d84cd14e2f53b5bf6d3d4c803d76db56d5d92fb7ac9a 01_R2_DOSYA_TURU_VE_GOC_SOZLESMESI.md cea29e50e3dcac950ddecd7f3c1855989e92a3c3c343b252d75ecb8e6fc7352d 02_KARAR_KIMLIK_ESLEMESI.tsv eb0698d4b9af6df84a1ebef9703af...  
### 10_LIMIT_VE_IC_ICE_YAPI_DENETIMI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/10_LIMIT_VE_IC_ICE_YAPI_DENETIMI.md` · 2026-12-01 · 9 KB  
**R2 — Çalışma sınırları, döngüler ve iç içe yapılar**  
**Durum:** Kaynak ve karar karşılaştırması; test raporu değildir. J bölümündeki 36 kısa kaydın ayrıntı dayanağı. K/H hedefini U uygulama değeriyle değiştirme.  
Bölümler: 1. 40.000 tur ve sonsuz döngü · 2. Dondurulmuş hedefler ve gerçek kaynak limitleri · 3. İç içe veri tiplerinin anlamı · 4. Mevcut guard hedefi: D30-25 / N08 · 5. Uygulama kabul kapısı  
S-kayıtları: S-030, S-034, S-110, S-582  
### 01_R2_DOSYA_TURU_VE_GOC_SOZLESMESI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/01_R2_DOSYA_TURU_VE_GOC_SOZLESMESI.md` · 2026-12-01 · 10 KB  
**R2 — Dosya türleri, uzantı doğrulama ve göç sözleşmesi**  
Tarih 01.12.2026. Kullanıcı kararları ve uygulama yorumları aşağıda ayrılmıştır. Bu belge kod değişiklik emridir, uygulanmış yama değildir.  
Bölümler: 1. Tarihsel düzeltme ve kapsam sınırı · 2. Faz ve yol ayrımı · 3. Kaynak değişikliği için emirler (henüz uygulanmadı) · 4. Göç planı · 5. Kabul testleri (hedef, çalıştırılmadı)  
S-kayıtları: S-492  
### 00_R2_TASARIM_DONDURMA.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/00_R2_TASARIM_DONDURMA.md` · 2026-12-01 · 3 KB  
**uXBasic — DESIGN-FROZEN R2**  
**Tarih:** 01.12.2026 | **Tür:** Sınırlı karar revizyonu, kaynak kod yaması değildir.  
Bölümler: Okuma ve uygulama sırası · Kapsam ve kanıt  
S-kayıtları: S-492  
### UXBASIC_KORUNAN_KARARLAR_20261201_R1.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/UXBASIC_KORUNAN_KARARLAR_20261201_R1.md` · 2026-12-01 · 13 KB  
**uXBasic — Korunan Karar Cümleleri (K listesi)**  
**Tarih:** 9 Kasım 2026 **Kapsam:** Doğrudan kullanıcı kararları ve BSS 1.0 tarafından “korunan karar” olarak sınıflandırılan kısa cümleler. Bunlar uygulama/test PASS kanıtı değildir.  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/UXBASIC_KORUNAN_KARARLAR_20261201_R1.md`  
### UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md` · 2026-12-01 · 25 KB  
**uXBasic — Kısa Karar ve İlke Cümleleri Envanteri**  
**Tarih:** 9 Kasım 2026 **Nitellik:** Konuşma geçmişi ve erişilebilen tasarım belgelerinden derleme; **compiler test raporu değildir**. **Öncelik:** Son doğrudan kullanıcı kararı > eski kullanıcı kararı > sürümlü hedef belgesi > kod/test > yardımcı model önerisi.  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/UXBASIC_KISA_KARAR_ILKELERI_20261201_R1.md`  
### 03_YUZEY_VE_KUTUPHANE_ENVANTERI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/03_YUZEY_VE_KUTUPHANE_ENVANTERI.md` · 2026-12-01 · 19 KB  
**Kaynak yüzeyi ve kütüphane envanteri**  
Kaynakta 115 builtin tip kuralı, 88 statement-dispatch satırı, surface known 341 ve MIR step4 known 268 farklı kayıt, 46 libsx klasörü, 82 BASIC/UX kaynak ve 2505 deklarasyon bulundu. Bu kümeler aynı türde envanter değildir: bir token, uzantı, iç yardımcı, deyim ve fonksiyon aynı sayılmamalı. Fark, otomatik olarak h...  
Bölümler: 1. Builtin tip kuralları — kaynak satırı ve imza · 2. Statement dispatch · 3. Surface / MIR coverage farkları (mekanik) · 4. 46 kütüphane klasörü — gerçek kaynak yüzeyi  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/03_YUZEY_VE_KUTUPHANE_ENVANTERI.md`  
### 02_PP_META_KESIN_ENVANTER.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/02_PP_META_KESIN_ENVANTER.md` · 2026-12-01 · 35 KB  
**PP ve META — dondurulan 124 + 37 kayıt**  
Kaynak: `src/preprocessor/preprocess_parser.fbs` kanonik Case listesi; `docs/tasarim/UXB_META_KOMUT_KATALOGU_PLAN_20261020.json`; `ai_koordinasyon/ONISLEMCI_ETKI_MATRISI_20261025.md` (25.10 kullanıcı A kararı). Tam 124 raw başlık eşleşti. Aşağıdaki satırlar statik kaynak işaretleri, geçmiş hedefler ve kabul yükümlül...  
Bölümler: 1. Aile düzeyinde sabit görevler · 2. 124 mevcut yönerge: tek kayıt, tek işlev · 3. 37 ileri META başlığı (özgün plan; yeni başlık yok) · 4. Özgün 25.10 etki matrisi — doğrudan dayanak · Mimari (neden bu yerlerde?) · Etki matrisi · Uygulama sonucu (2026-10-25, Claude) · Sınama aracı: `tests/preprocessor_effects`  
S-kayıtları: S-279, S-283, S-672, S-684  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/02_PP_META_KESIN_ENVANTER.md`  
### 01_KARAR_SOZLESMESI_D30.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/01_KARAR_SOZLESMESI_D30.md` · 2026-12-01 · 85 KB  
**uXBasic — 30 Kasım 2026 kaynak temelli tasarım kararları**  
**Teslim:** Tasarım kapanış turu 1 · **Dayanak:** 30.11.2026 yüklenen üç arşiv · **Belge statüsü:** Kullanıcının bu turdaki karar alma yetkisine dayanılarak seçilmiş yeni hedef sözleşme. Eski kullanıcı kararları ile bu turda seçilen tasarım hükümleri ayrı tutulur. Kaynak düzeyinde denetim yapılmıştır; uygulama değiş...  
Bölümler: 0. Okuma ve yetki · 1. Kaynak incelemesinin önceki konuşmayı düzelttiği noktalar · 2. Karar ve kabul ayrımı · 3. Sayısal sistem — A-06/07/08/09/15/16/17/18, N14, S-740 · 4. Operatör sözleşmesi — U020/U021 ve önceki K-03 · 5. Iterator — A-13, N06, S-135, U063–U065 · 6. Metin, veri yapıları ve literal kuralları · 7. TYPE, STRUCT, UNION, ABI ve türetme  
S-kayıtları: S-030, S-077, S-118, S-132, S-135, S-146, S-219, S-225, S-271, S-295, S-329, S-395, S-491, S-492, S-501, S-550, S-555, S-620, S-705, S-706 … (+2)  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/01_KARAR_SOZLESMESI_D30.md`  
### 00_TASARIM_DONDURMA_VE_SON_KARAR.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/00_TASARIM_DONDURMA_VE_SON_KARAR.md` · 2026-12-01 · 30 KB  
**uXBasic — Tasarım dondurma ve nihai uygulama sözleşmesi**  
**Tarih:** 30 Kasım 2026 **Basamak:** DESIGN-FROZEN — kullanıcı talimatı doğrultusunda uygulamaya geçiş için sonlu tasarım tabanı **Kapsam:** 30 Kasım üç kaynak arşivi + birinci denetim D30-00…31, U001…088, N01…15, A01…20, sorun defteri, eski kararlar, önişlemci/META, kütüphane/provider, OOP ve paradigmalara ait tam...  
Bölümler: 1. Tasarım için bitiş noktası · 2. Bu turda bulunan gerçek tarihsel çelişkiler · 3. Daha önce açık görünen kayıtların uygulanabilir kapanışı · 4. İmalat başlama ve bitiş kapıları · 5. Teslim ve doğruluk sınırı  
S-kayıtları: S-004, S-030, S-112, S-113, S-115, S-135, S-177, S-185, S-227, S-272, S-409, S-491, S-550, S-554, S-555, S-574, S-577, S-579, S-587, S-588 … (+8)  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/00_TASARIM_DONDURMA_VE_SON_KARAR.md`  
### 07_UYGULAMA_KAPANIS_EMIRLERI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/07_UYGULAMA_KAPANIS_EMIRLERI.md` · 2026-12-01 · 5 KB  
**R1 — Uygulayıcıya bağlayıcı kapatma emirleri**  
**Amaç:** Yeni tasarım veya yeni numaralı yol haritası üretmeden, mevcut P0–P8/M0–M10 ve S kuyruğuna R1 kapsamını bağlamak. Önce güncel kaynak kontrolü, sonra en küçük gerekli değişiklik, sonra gerçek test. Bir özellik halihazırda uygulanmışsa yeniden yazma.  
Bölümler: İşleyiş emri · Kapanış örnekleri  
S-kayıtları: S-030, S-031, S-034  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/07_UYGULAMA_KAPANIS_EMIRLERI.md`  
### 06_MOTOR_CLI_RUNTIME_SOZLESMESI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/06_MOTOR_CLI_RUNTIME_SOZLESMESI.md` · 2026-12-01 · 18 KB  
**uXBasic — Altı motor, CLI, çalışma zamanı ve taşınabilirlik sözleşmesi (R1)**  
**Kapsam:** R1-06…12; D30-17/18/21/22/28, F30-01/03/09/10/12. Mevcut kaynak ile hedef ayrımı korunur. Aşağıdaki teknik gerçekleştirme yöntemleri, yeni zorunlu dil sözdizimi değil, mevcut tasarımın imalat seçenekleridir.  
Bölümler: 1. Ortak semantik, farklı fiziksel hedef · 2. Dil kapsamı ve kaynak matrisleri · 3. Hedef kısıtlarını çözme yöntemleri · 4. CLI — mevcut sözleşmenin korunması · 5. Runtime yapılandırma ve limitler · 6. Kabul raporu  
S-kayıtları: S-030, S-031, S-034, S-036, S-056, S-079, S-085, S-094, S-107, S-146, S-409, S-666  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/06_MOTOR_CLI_RUNTIME_SOZLESMESI.md`  
### 04_MOTOR_TAM_YUZEY_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/04_MOTOR_TAM_YUZEY_MATRISI.md` · 2026-12-01 · 122 KB  
**Altı motor — kaynak envanteri, eski durum ve hedef kabul matrisi**  
**2026-12-01 / R1.** Bu tabloda eski matristeki durum metinleri olduğu gibi tutulur. Bunlar yeni PASS değil; güncel kodun derlenip yürütülmesiyle doğrulanacak. Hedef sütunları bir imalat yükümlülüğüdür, mevcut destek iddiası değildir. WAT ve WASM ayrı artifact doğrulaması, tek yürütme ailesidir.  
Bölümler: Eski durum matrisi  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/04_MOTOR_TAM_YUZEY_MATRISI.md`  
### 03_CLI_TAM_ENVANTER.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/03_CLI_TAM_ENVANTER.md` · 2026-12-01 · 49 KB  
**CLI ve araç yüzeyi — kaynak envanteri**  
`src/cli/cli_registry_adim41.fbs` kayıtları, kaynak satırıyla. Sayaç fonksiyonu 171, indeksler 0..171; 172 dolu kayıt ayrıştırıldı. `isRemoved` ve metinler statik kayıt; yardım/parse/dispatch gerçek eşliği test edilecek. Kaldırılmış Türkçe alias ve x86 için kayıt bulunması yeniden etkinleştirme yetkisi vermez.  
Bölümler: Kaynak route tablosu · D30-21 ek CLI hedefleri (mevcut uygulama kanıtı yok) · Özgün örnek ve doğrulama açıklamaları  
S-kayıtları: S-030, S-666  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/03_CLI_TAM_ENVANTER.md`  
### 02_META_161_KOMUT_KATALOGU.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/02_META_161_KOMUT_KATALOGU.md` · 2026-12-01 · 42 KB  
**META/PP — kabul edilmiş 124 + 37 başlık, R1**  
Eski 20 Ekim katalog verisi ve 30 Kasım kesin envanteri korunur. Kullanıcı 1 Aralıkta ortak mimariyi ve diğer META komutlarını kabul etti. 37 başlık artık hedef kapsamda açık onaylıdır; `PLAN-NOT-IMPLEMENTED` kaynak etiketi uygulama statüsü olarak aynen korunur. 124 mevcut yönerge, `%%` kanalında veya açık META otur...  
Bölümler: 37 ileri META komutu — özgün şema · 30 Kasım envanteri (değişmeden; R1 üst hükmü geçerli) · 1. Aile düzeyinde sabit görevler · 2. 124 mevcut yönerge: tek kayıt, tek işlev · 3. 37 ileri META başlığı (özgün plan; yeni başlık yok) · 4. Özgün 25.10 etki matrisi — doğrudan dayanak · Mimari (neden bu yerlerde?) · Etki matrisi  
S-kayıtları: S-279, S-283, S-672, S-684  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/02_META_161_KOMUT_KATALOGU.md`  
### 01_META_INLINE_ATTR_SOZLESMESI.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/01_META_INLINE_ATTR_SOZLESMESI.md` · 2026-12-01 · 13 KB  
**uXBasic META — ortak önişlemci, AST/MIR bilgisi ve bağlama sözleşmesi (R1)**  
**Normatif kapsam:** R1-01…04, D30-31, F30-02/03 ve özgün META planı. Kaynak: 30.11 arşivi `docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md`, özellikle 20–21 Ekim ekli §16–26; `UXB_META_KOMUT_KATALOGU_PLAN_20261020.json`; `META_BIRLESIK_IMALAT_PLANI_20261020.md`. Örnekler hedef sözdizimidir, ...  
Bölümler: 1. Bir motor, iki giriş · 2. INLINE çakışması — kaynak kanıtı · 3. ATTR bağlama — kapatma gerektirmez · 4. Faz ve öğrenilen bilgi · 5. Güvenli üretim ve dönüşüm · 6. Kabul senaryoları  
S-kayıtları: S-034  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/01_META_INLINE_ATTR_SOZLESMESI.md`  
### 00_R1_TASARIM_DONDURMA.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/00_R1_TASARIM_DONDURMA.md` · 2026-12-01 · 8 KB  
**uXBasic — DESIGN-FROZEN R1**  
**Tarih:** 1 Aralık 2026 **Temel:** 30 Kasım 2026 DESIGN-FROZEN (D30 ve F30) **Revizyon:** R1 — kullanıcının açık META ve hedef eşliği onayının işlenmesi **Durum:** Hedef tasarım dondurulmuştur; uygulama ve test devam edecektir.  
Bölümler: 1. Normatif okuma sırası · 2. R1 karar kayıtları · 3. Değişen ve değişmeyenler · 4. Paket içeriği ve uygulama kullanımı · 5. İnceleme ve kabul sınırı  
S-kayıtları: S-034, S-146, S-409, S-666  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/00_R1_TASARIM_DONDURMA.md`  
### 03_SORUN_DEFTERI_ENVANTERI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/03_SORUN_DEFTERI_ENVANTERI.md` · 2026-12-01 · 117 KB  
**S kayıtları — kaynak defteri envanteri**  
Kaynak: `ai_koordinasyon/SORUN_TAKIP.md`. Ayrıştırma: `## S-<numara>` ana başlıkları; **724 başlık, 715 farklı S numarası**. Tekrarlanan numaralarda son açıkça biçimlendirilmiş Durum alanı gösterilir, her başlık satırı korunur. Alt düzey başlıklar/ekler bu sayıya dahil edilmez. Bu istatistik eski defter metnidir; ge...  
Bölümler: Açıkça KARAR-BEKLIYOR yazan kayıtlar · Bütün kayıtlar  
S-kayıtları: S-001, S-002, S-003, S-004, S-005, S-006, S-007, S-008, S-009, S-010, S-011, S-012, S-013, S-014, S-015, S-016, S-017, S-018, S-019, S-030 … (+695)  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/03_SORUN_DEFTERI_ENVANTERI.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/03_SORUN_DEFTERI_ENVANTERI.md`  
### 02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md` · 2026-12-01 · 67 KB  
**U001–U088 kaynak ve kapsam indeksi**  
Kaynak: `docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md`. Arşivdeki **88 kartın tamamı** başlık, davranış maddeleri ve kartta işaret edilen kaynak dosyalarıyla indekslendi. D30 bağları kapsam eşleşmesidir; karttaki her fonksiyonun bağımsız canlı denetimden geçtiğini göstermez. Kaynak yolu bulundu işareti yalnı...  
Bölümler: U001 — Karar önceliği ve kaynak kimliği · U002 — Geriye uyum ve eski program sözleşmesi · U003 — Ortak tanı ve hata kodları · U004 — CLI, build ve çıktı izolasyonu · U005 — İndeks, derleme hızı ve ölçüm bütçeleri · U006 — Unicode adlar ve bağlamsal anahtar sözcükler · U007 — Skaler tipler, cast ve daraltma · U008 — Kesin I64/U64 ve radix sayılar  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TEMEL_20261130/02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TEMEL_20261130/02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md`  
### 00_OKU.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/00_OKU.md` · 2026-12-01 · 1 KB  
**uXBasic — 30.11.2026 denetim paketi**  
`01_KARAR_SOZLESMESI_20261130.md` — yeni kararlar, eski K hükümleri, kaynak çelişkileri, hedef yazımlar, imalat sırası. `02_U88_KAPSAM_VE_KAYNAK_INDEKSI.md` — BSS'nin 88 kartı; davranış ve kabul ölçütleri, kaynak yolu ve karar bağlantısı. `03_SORUN_DEFTERI_ENVANTERI.md` — 724 ana başlık / 715 benzersiz S numarası, a...  
Bölümler: Okuma sırası · Denetim sınırı  
### 13_BEKCI_RAG_VE_YAMA_DURUMU.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/13_BEKCI_RAG_VE_YAMA_DURUMU.md` · 2026-12-01 · 3 KB  
**Bekçi, RAG ve yama işletim kontrolü**  
1 Aralık 2026. Kurulu/yapılandırılmış/çalışan/doğrulanmış durumları ayrı tutulur.  
Bölümler: Başlatma engeli · Yama ve eğitim kaydı  
S-kayıtları: S-136, S-286, S-405, S-672  
### 11_DIZIN_VE_INCELEME_OZETI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/11_DIZIN_VE_INCELEME_OZETI.md` · 2026-12-01 · 25 KB  
**Dizin ve inceleme özeti**  
Aktif kök: `C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb`. Üst kökteki AGENTS.md okundu; aktif kökte/uxb içinde proje CLAUDE.md bulunmadı. Üçüncü taraf talimatlar proje kuralları sayılmadı. `DURUM`, `SORULAR_CEVAPLAR`, `SORUN_TAKIP`, `KARAR_VE_GOREV_DEFTERI`, META planı ve PP etki matrisi incelendi. D...  
Bölümler: Bütün birinci seviye dizinlerin alt toplamları · İşlev özeti · Dokümantasyon alt dizinleri  
### 10_KULLANICI_VE_PROGRAMCI_KILAVUZU_EKI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/10_KULLANICI_VE_PROGRAMCI_KILAVUZU_EKI.md` · 2026-12-01 · 6 KB  
**Kullanıcı ve programcı kılavuzu eki — META/PP ve motor kapsamı**  
Bu ek 1 Aralık 2026 R1 hedef sözleşmesini anlatır. Bu belgede **HEDEF** etiketi taşıyan örnekler çalışan compiler örnekleri sayılmaz. Sürüm bazında gerçek destek için compiler/build/runtime kimliği ve örneğin test kanıtı gerekir. Önceki kitaplar silinmez; bu ek onaylanan son kapsamı açıklar.  
Bölümler: Kullanıcı için: REM, önişlemci ve META · ATTR neden kapanmıyor? · INLINE neden iki yerde var? · Hangi motorda ne beklemeliyim? · Programcı için: faz, üretim ve tipler · Programcı için: patch ve test · Kılavuz tamlık kabulü  
### 09_KABUL_KAPILARI_VE_SORUN_KAYDI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/09_KABUL_KAPILARI_VE_SORUN_KAYDI.md` · 2026-12-01 · 8 KB  
**Kabul kapıları ve aynı maddede sorun takibi**  
R1 belge revizyonu, compiler imalatından ayrıdır. Aşağıdaki fixture/oracle listesi **çalıştırılacak kabul sözleşmesidir**; test kaynakları veya çalışmış PASS raporu değildir. Bu oturumda compiler build'i ve altı motor program testi başlatılmadı. Kaynak/test sahibi düzeni ve mevcut adaylar korunur.  
Bölümler: Mevcut issue zinciri · META ve PP kabul seti · Bu revizyonda bulunan sorunlar  
S-kayıtları: S-030, S-114, S-134, S-135, S-136, S-227, S-283, S-286, S-321, S-405, S-672  
### 08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/08_BACKEND_EKSIKLERI_UYGULANABILIR_COZUMLER.md` · 2026-12-01 · 9 KB  
**Backend eksiklerinde uygulanabilir yollar**  
Bu belge mevcut uXBasic sözleşmesinin nasıl uygulanabileceğini açıklar; yeni dil özelliği kabul etmez. “Uygulanabilir” ile “bu oturumda uygulandı/test edildi” farklıdır. Aşağıdaki yöntemler kaynakta bulunan ortak MIR/runtime/provider mimarisine bağlanacak mühendislik yollarıdır; hiçbir satır yeni PASS değildir.  
Bölümler: Hedefte olmayan komut, dilde olmayan özellik demek değildir · Host profilleri ayrı raporlanır · Teknik dayanak ve çıkarım sınırı  
### 07_KUTUPHANE_HEDEF_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/07_KUTUPHANE_HEDEF_MATRISI.md` · 2026-12-01 · 385 KB  
**Kütüphane dil yüzeyi: bildirim/gövde kayıtları**  
46 `libsx` klasöründe 2423 FUNCTION/SUB bildirim veya gövde başlangıcı çıkarıldı; ad bazında 1966 benzersiz yazım var. Bunlar **2505 public API** iddiasının yeniden doğrulaması değildir. Regex satır taraması private yordamları, prototip/gövde tekrarlarını, overload ve koşullu derleme kollarını ayrı kayıt olarak tuta...  
### 06_DIL_YUZEYI_HEDEF_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/06_DIL_YUZEYI_HEDEF_MATRISI.md` · 2026-12-01 · 75 KB  
**Tüm gözlenen dil yüzeyi: hedef motor matrisi**  
Kodlar **hedef yoldur**, bugünkü destek/PASS değildir: T = ortak taşınabilir semantik; R = yazılım/runtime sayısal veya veri sağlayıcısı; H = açık host/ABI/provider koşulu; N = native hedefe özgü yol; C = compile-time/artifact tüketimi; X = bu makine kodunun doğrudan hedefte karşılığı yok; D = kaldırılmış public yüz...  
Bölümler: Kanonik surface registry · 115 builtin tip kuralı · Registry dışında lexer keyword kapsamı · Lexer işleçleri ve surface dışı yazımlar · Parser bağlamında ayrıca sınanan yazımlar  
### 06A_TIP_GRAMER_U88_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/06A_TIP_GRAMER_U88_MATRISI.md` · 2026-12-01 · 29 KB  
**Tip, veri yapısı, parser üretimi ve U88 hedefleri**  
Kodlar **hedef yoldur**, bugünkü destek/PASS değildir: T = ortak taşınabilir semantik; R = yazılım/runtime sayısal veya veri sağlayıcısı; H = açık host/ABI/provider koşulu; N = native hedefe özgü yol; C = compile-time/artifact tüketimi; X = bu makine kodunun doğrudan hedefte karşılığı yok; D = kaldırılmış public yüz...  
Bölümler: İç tip sabitleri · Çok sözcüklü kritik kabul kapsamı · Gözlenen parser düğümleri · 88 özellik kartı  
### 05_CLI_RUNTIME_VE_ALTI_MOTOR.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/05_CLI_RUNTIME_VE_ALTI_MOTOR.md` · 2026-12-01 · 6 KB  
**CLI, çalışma anı ve altı motor sözleşmesi**  
Bu belge mevcut kabul edilmiş mimariyi R1'e bağlar. Kaynakta görülen seçenekler, hedef özellikler ve yeni ölçüm birbirinden ayrıdır. Ayrıntılı seçenek listesi `05A_CLI_KAYNAK_ENVANTERI.md` içindedir.  
Bölümler: Motorlar ve gösterimler · CLI'dan kaynakta doğrulanan yollar · Ayarların derleme ve çalışma anında sahipliği · META CLI hedefi ile bugünkü CLI ayrımı · Kabul için tutulacak kayıt  
### 05A_CLI_KAYNAK_ENVANTERI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/05A_CLI_KAYNAK_ENVANTERI.md` · 2026-12-01 · 15 KB  
**CLI registry: tam kaynak kayıtları**  
Kaynak: `src/cli/cli_registry_adim41.fbs`, SHA `b96eba16c3fe9e6b93b167f4c647d6cc4dec9c1c40b42b84f933ae1585261518`.  
S-kayıtları: S-030  
### 04_META_37_KOMUT_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/04_META_37_KOMUT_MATRISI.md` · 2026-12-01 · 11 KB  
**37 ileri META başlığı: özgün katalogdan tam kapsam**  
Her ad/kimlik/faz/argüman/sonuç doğrudan 20 Ekim JSON kataloğundan alındı. Tarihsel kayıt `PLAN-NOT-IMPLEMENTED`, `implementation_ref=null` taşır. Kullanıcı onayıyla hedef kapsam R1'e alınmıştır; çalışır compiler durumu değişmiş sayılmaz. Faz listesi çağrı bağlamıdır; gerekli snapshot ve etki kısıtları ayrıca geçerl...  
Bölümler: Fayda, zorluk ve kalite  
### 03_PP_124_KOMUT_MATRISI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/03_PP_124_KOMUT_MATRISI.md` · 2026-12-01 · 31 KB  
**124 ortak PP komutu: tam ad listesi ve META katkısı**  
Kaynak: `src/preprocessor/preprocess_parser.fbs::UXBPreParseIsCanonicalCommand`; özgün 20 Ekim JSON kataloğu. **124/124 ad, benzersizlik ve sıra birebir eşleşti.** PP seçicisi listede yok. Katalogdaki eski 125 sözleri düzeltme notudur; JSON baytları korunmuştur.  
Bölümler: Kritik kullanım sınırları  
### 02_KAYNAK_KARAR_DOGRULAMASI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/02_KAYNAK_KARAR_DOGRULAMASI.md` · 2026-12-01 · 5 KB  
**Kaynak kararların yeniden açılması ve kanıt sınırı**  
1 Aralık 2026. Bu rapor kaynak metni, onaylı hedefi ve yürütme kanıtını ayrı tutar.  
Bölümler: Yeniden açılan özgün kaynaklar · 96/64 ve 129/84 birbirinin yerine kullanılamaz · Sayı ve sürüm düzeltmeleri · Dondurmanın korunan hükümleri · Erişim ve doğrulama açıkları  
S-kayıtları: S-672  
### 01_SINIRLI_REVIZYON_SOZLESMESI.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/01_SINIRLI_REVIZYON_SOZLESMESI.md` · 2026-12-01 · 12 KB  
**uXBasic DESIGN-FROZEN — R1 sınırlı revizyon**  
Tarih: 1 Aralık 2026. Taban: 30 Kasım 2026 DESIGN-FROZEN kullanıcı kararı. Durum: **onaylı hedef sözleşmesine belge eki; compiler uygulama kabulü değildir**.  
Bölümler: Yetki ve değişiklik sınırı · R1-01 — Aidiyet ve numaralar · R1-02 — Bir ortak PP/META çekirdeği · R1-03 — Açık oturum, faz ve kaynak üretimi · R1-04 — ATTR kapsamı · R1-05 — İki INLINE anlamı · R1-06 — Sorgu, üretim ve patch · R1-07 — CLI, runtime ve altı motor  
S-kayıtları: S-030, S-136, S-286, S-405, S-672  
### 00_OKU.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/00_OKU.md` · 2026-12-01 · 5 KB  
**uXBasic — DESIGN-FROZEN R1 belge eki**  
1 Aralık 2026 · 30 Kasım dondurmasına onaylı sınırlı revizyon.  
Bölümler: Belgeler · Doğrulama sonucu nasıl okunmalı? · Yamanın kapsamı  
### 01_KARAR_SOZLESMESI_20261130.md
`uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/denetim_20261130/01_KARAR_SOZLESMESI_20261130.md` · 2026-11-30 · 85 KB  
**uXBasic — 30 Kasım 2026 kaynak temelli tasarım kararları**  
**Teslim:** Tasarım kapanış turu 1 · **Dayanak:** 30.11.2026 yüklenen üç arşiv · **Belge statüsü:** Kullanıcının bu turdaki karar alma yetkisine dayanılarak seçilmiş yeni hedef sözleşme. Eski kullanıcı kararları ile bu turda seçilen tasarım hükümleri ayrı tutulur. Kaynak düzeyinde denetim yapılmıştır; uygulama değiş...  
Bölümler: 0. Okuma ve yetki · 1. Kaynak incelemesinin önceki konuşmayı düzelttiği noktalar · 2. Karar ve kabul ayrımı · 3. Sayısal sistem — A-06/07/08/09/15/16/17/18, N14, S-740 · 4. Operatör sözleşmesi — U020/U021 ve önceki K-03 · 5. Iterator — A-13, N06, S-135, U063–U065 · 6. Metin, veri yapıları ve literal kuralları · 7. TYPE, STRUCT, UNION, ABI ve türetme  
S-kayıtları: S-030, S-077, S-118, S-132, S-135, S-146, S-219, S-225, S-271, S-295, S-329, S-395, S-491, S-492, S-501, S-550, S-555, S-620, S-705, S-706 … (+2)  
### UXB_BIRLESIK_SOZLESME_KOD_UZLASTIRMA_VE_TAKIP_20261129_TR.md
`uxb/doc/tasarim/UXB_BIRLESIK_SOZLESME_KOD_UZLASTIRMA_VE_TAKIP_20261129_TR.md` · 2026-11-29 · 11 KB  
**Birleşik Dil Sözleşmesi: Karar, Kod ve Uygulama Takibi**  
Tarih: 29.11.2026 Kapsam: 24 Kasım birleşik sözleşmesi, bağlantılı karar konuşması ve uXBasic canlı kaynak/izleme kayıtlarının uzlaştırılması. Bu belge yeni dil kararı vermez; bağlayıcı kararları, önerileri, açık soruları ve kod kanıtını ayrı tutar.  
Bölümler: 1. Kaynaklar ve karar önceliği · 2. Kullanıcı kararları ve mevcut kodla ilişkisi · 3. Açık kararlar: kodda kesinleşmiş gibi kullanılmayacaklar · 4. Birinci sınıf kütüphane tipi: tasarım ile canlı kodun eşlemesi · 5. Kaydedilen karar ve uygulama farkı · 6. Uygulama sırası ve sahiplik · 7. Bu uzlaştırmanın sonucu  
S-kayıtları: S-112, S-113, S-114, S-115, S-134, S-135  
### UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md
`uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md` · 2026-11-24 · 121 KB  
**uXBasic — Birleşik Dil Sözleşmesi ve Açık Tasarımların Tam Uzlaştırması**  
**Tarih:** 24 Kasım 2026 **Sürüm:** 0.9 — konuşma sırası esas alınarak birleştirilmiş hedef tasarım **Kapsam:** Önceki görüşmelerdeki §19 başlıkları, çoklu kalıtım, `EACH`, Unicode/metin, koleksiyonlar, sayısal türler/TipN/yuvarlama/taşma, bellek, `TYPE`/`STRUCT`/`UNION`, operatörler, N01–N15, diğer ertelenen sistem...  
Bölümler: 0. Okuma anahtarı, dayanaklar ve karar hiyerarşisi · 1. Sınıf bildirimi ve erişim modeli · 2. Seçici çoklu kalıtım: dört üye kararı · 3. SUPER, BASE ve ALIAS/RENAME · 4. Elmas kalıtım: paylaşılan mı, yol başına ayrı mı? · 5. İki ayrı iterasyon semantiği · 6. LEN iki amaçlı seçicili aile · 7. Tipli koleksiyon bildirimleri  
S-kayıtları: S-001, S-030, S-713, S-738  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TARIHSEL/UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md`  
### UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md
`uxb/doc/tasarim/UXBASIC_BIRLESIK_DIL_SOZLESMESI_20261124.md` · 2026-11-24 · 124 KB  
**uXBasic — Birleşik Dil Sözleşmesi ve Açık Tasarımların Tam Uzlaştırması**  
**Tarih:** 24 Kasım 2026 **Sürüm:** 0.9 — konuşma sırası esas alınarak birleştirilmiş hedef tasarım **Kapsam:** Önceki görüşmelerdeki §19 başlıkları, çoklu kalıtım, `EACH`, Unicode/metin, koleksiyonlar, sayısal türler/TipN/yuvarlama/taşma, bellek, `TYPE`/`STRUCT`/`UNION`, operatörler, N01–N15, diğer ertelenen sistem...  
Bölümler: 0. Okuma anahtarı, dayanaklar ve karar hiyerarşisi · 1. Sınıf bildirimi ve erişim modeli · 2. Seçici çoklu kalıtım: dört üye kararı · 3. SUPER, BASE ve ALIAS/RENAME · 4. Elmas kalıtım: paylaşılan mı, yol başına ayrı mı? · 5. İki ayrı iterasyon semantiği · 6. LEN iki amaçlı seçicili aile · 7. Tipli koleksiyon bildirimleri  
S-kayıtları: S-001, S-030, S-135, S-713, S-738  
### UXB_TIP_P2_P6_TASARIM_VE_UYGULAMA_PLANI_20261118.md
`uxb/doc/tasarim/UXB_TIP_P2_P6_TASARIM_VE_UYGULAMA_PLANI_20261118.md` · 2026-11-18 · 27 KB  
**TIP P2–P6: tipli parse, TipN, ERROR, CHECK, adlandırma — tasarım ve uygulama planı**  
Tarih: 18.11.2026. Yazan: Claude (claude.ai oturumu; Wine/fbc yok, dosya köprüsü var). Okuyan: root Codex, kaynak Codex, S-078 Claude oturumu. İlgili dosyalar: `doc/tasarim/UXB_CLAUDE_S078_TIP_P0_P1_UYGULAMA_20261118.md` (Codex, P0/P1 V4) `ai_koordinasyon/gelen_yamalar/20261118_claude_tip/00_PLAN.md`  
Bölümler: 0. Karar kaydı (Mete) · 1. Seri durumu · 2. P2 — tipli parse ailesi · 3. P3 — TipN · 4. P4 — ERROR · 5. P5 — CHECK · 6. P6 — adlandırma ve yokluk · 7. Codex'in V4 bulgularından bu plana alınanlar  
S-kayıtları: S-030, S-078, S-115, S-160-L, S-167-L, S-227, S-245, S-288, S-339, S-341, S-346, S-410, S-499, S-538-L, S-574, S-732  
### UXB_S227_GIZLI_SONUC_YUVASI_CANLI_UYGULAMA_SOZLESMESI_20261118.md
`uxb/doc/tasarim/UXB_S227_GIZLI_SONUC_YUVASI_CANLI_UYGULAMA_SOZLESMESI_20261118.md` · 2026-11-18 · 9 KB  
**S-227 — Gizli sonuç yuvası: canlı uygulama sözleşmesi**  
**Durum:** Uygulama öncesi canlı-kod sözleşmesi; yeni özellik uygulanmış sayılmaz. **Bağlayıcı karar:** uXBasic iç çağrılarında caller-allocated hidden result slot. Public C/FFI ABI değişmez. **Kapsam:** `FUNCTION ... AS TYPE` ve ileride owning aggregate sonuçları. Mevcut `UXB_RECORD_RETURN_UNSUPPORTED` kapısı, uçta...  
Bölümler: 1. Canlı kodun gösterdiği engel · 2. İç ABI sözleşmesi · 3. Uygulama sırası ve dosya alanları · 4. Şu anki durum  
S-kayıtları: S-030, S-227  
### UXB_P13_S030_KAPANIS_CALISMASI_20261118.md
`uxb/doc/tasarim/UXB_P13_S030_KAPANIS_CALISMASI_20261118.md` · 2026-11-18 · 32 KB  
**P13 / S-030 — kalan yaşam güvenliği işleri ve kapanış çalışması**  
P13-a STRING ömrü, P13-b yıkıcı/JS hata sınırı ve P13-c FFI ömrü, kanıtlarında belirtilen önceki aday ve kapsamlarıyla tamamlandı. Yeni `3b1ea955...` adayında S227-A için CLI12/12, kayıt dönüşünü açık reddetme/scalar tabanı12/12 ve ayrı metaveri dışa aktarım sürücüsü8/8 geçti. Son kanıt: `UXB_P13_20261118_KANIT/S227...  
Bölümler: Son doğrulanmış durum — 18 Kasım 2026 · 1. Şu anda neyi biliyoruz? · 2. Tek işin içindeki plan sırası · 3. Ortak çalışma ve sahiplik · 4. P13-a: mevcut kapanışın sınırı · 5. P13-b: destructor THROW hatası artık programla gösterildi · 6. Ek sınır ölçümleri — sonuçlar rapora alındı · 7. Genel S-030 açık kapı matrisi  
S-kayıtları: S-030, S-160-L, S-227, S-380, S-734  
### UXB_OPENVIKING_CANLI_20261118.md
`uxb/doc/tasarim/UXB_OPENVIKING_CANLI_20261118.md` · 2026-11-18 · 23 KB  
**OpenViking: çalışan yerel servis ve sorgu kanıtı**  
18 Kasım 2026. Mevcut kurulum yeniden başlatıldı; yeni AI ortamı veya model kurulmadı. Compiler kaynakları, runtime, compiler testleri ve root'un derleme süreçleri değiştirilmedi.  
Bölümler: İlk servis onarımının ölçümü · Gerçekten düzeltilen iki bridge uyumsuzluğu · Yedek, başlatma ve kanıtlar · Sonraki güvenli kaynak yenilemesi · Kontrollü v1 delta — dondurulmuş kaynak gerçekten sorgulandı · Kontrollü v2 — yeni JS dispatch kaynağı ve aynı helper · Eski host bridge bağlantısı — güvenli yeniden bağlanma sınırı · Son v3 kabulü — CFFI ömrü ve function.return_type metadata'sı  
S-kayıtları: S-030, S-722  
### CURRENT_COMMENT_CLARIFICATION.md
`uxb/doc/tasarim/UXB_OPENVIKING_20261118_KANIT/CURRENT_COMMENT_CLARIFICATION.md` · 2026-11-18 · 2 KB  
**Güncel bridge yorumu — 18 Kasım 2026**  
Bu küçük ek, source owner'ın ölçüm bittikten sonra yaptığı yorum açıklamasını tarihler. Değişmez V4/6370 paketi korunur. Güncel kaynak ararken aşağıdaki canlı dosya kullanılır; compiler çalışma kanıtı kendi test edilmiş dosya kimliğine bağlı kalır.  
Bölümler: Doğru metadata açıklaması  
### UXB_CLAUDE_S078_TIP_P0_P1_UYGULAMA_20261118.md
`uxb/doc/tasarim/UXB_CLAUDE_S078_TIP_P0_P1_UYGULAMA_20261118.md` · 2026-11-18 · 11 KB  
**Claude S-078 ve tip P0/P1 yamaları — uygulama ve kabul**  
Tarih: 18 Kasım 2026. Bu çalışma, mevcut V2/BSS planının içindedir. S-227 ve genel S-030 kapanmış sayılmaz.  
Bölümler: Güncel durum — V4 adayı · Bağlayıcı karar ve iş bölümü · Uygulama sırası · Başlangıç bulguları · Kanıt ve durum · Birleşik V2 adayının ilk ölçümü · P0/P1 dil davranışı: kullanıcı kılavuzuna aktarılacak bölüm · V3 ölçümü ve ortak MIR kök düzeltmesi  
S-kayıtları: S-030, S-077, S-078, S-227  
### P13C_FFI_OVERLAP_TEST_HAZIRLIGI_20261118.md
`uxb/doc/tasarim/P13C_FFI_OVERLAP_TEST_HAZIRLIGI_20261118.md` · 2026-11-18 · 8 KB  
**P13-c — senkron FFI yaşam sınırı için test hazırlığı**  
18 Kasım 2026. **Hazırlık kaydıdır: derlenmedi, çalıştırılmadı, PASS veya hata yeniden üretimi iddiası yoktur.** Compiler/runtime production kaynağı değiştirilmedi. S-030/P13 kapanışı değildir.  
Bölümler: Dosyalar ve mevcut araca bağlantı · Dar davranış modeli · Üç ayrı kök vaka · Çalıştırma örnekleri — henüz uygulanmadı · Kalan kapsam · 18 Kasım: ölçülen alt sorun çözüldü  
S-kayıtları: S-030, S-380  
### cache_sha256_once.txt
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/rag_onarim/cache_sha256_once.txt` · 2026-11-17 · 0 KB  
**cache_sha256_once**  
462E431F0CDEE9A483080D7D197A3DEDBF22E5C0A89EB26E054CE4A327D86148  
### agentpack_kapsam.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/rag_onarim/agentpack_kapsam.md` · 2026-11-17 · 2 KB  
**Kapsam ve güven raporu**  
Paket üretimi: 2026-11-17 00:12:57 Harita kaynağı: `20261117_000052` (2026-11-17 00:06) Haritadan sonra değişen kaynak dosya: 0 / 607 (0 değilse `scripts\41_ajan_paketi_yenile.bat` çalıştır)  
Bölümler: Rutinler · Güven düzeyi · Bu pakette OLMAYANLAR  
### agentpack_exit.txt
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/rag_onarim/agentpack_exit.txt` · 2026-11-17 · 0 KB  
**agentpack_exit**  
0  
### SONUC.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/rag_onarim/SONUC.md` · 2026-11-17 · 12 KB  
**Bekçi / ajan paketi onarımı — 17 Kasım 2026**  
**Sonuç:** Bekçiyi durduran `KeyError: 'purpose'` giderildi. Mevcut ajan paketi komutu başarıyla tamamlandı. Bekçi bu alt görev tarafından yeniden başlatılmadı; sonraki harita/eğitim/RAG aşamalarının tamamlandığı iddia edilmiyor.  
Bölümler: Hata nasıl oluştu? · Uygulanan küçük düzeltme · Doğrulama · Sonraki RAG aşaması — Chroma `_type` hatası için salt okunur teşhis · Tam yedek ve yalnız kopyada gerçek Chroma denemesi · Güncel üç belgenin bulut hazırlama hattına bağlanması  
### UYGULAMA_KAYDI.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/openviking_bridge_probe/UYGULAMA_KAYDI.md` · 2026-11-17 · 2 KB  
**OpenViking köprüsü — uygulanmış dar düzeltme**  
17 Kasım 2026. Son kapsam daraltmasından önce tamamlanan değişikliğin kaydıdır. Yeni servis, indeks veya model işi başlatılmaz.  
### SONUC.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim/cl01_1f2287/SONUC.md` · 2026-11-17 · 2 KB  
**CL-01 nihai 1f2287 — yalnız loader kabulü**  
Sonuç: **8/8 geçti**. Tarih: 17 Kasım 2026.  
### SONUC.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim/SONUC.md` · 2026-11-17 · 3 KB  
**Native loader test koşucusu onarımı — 17 Kasım 2026**  
**Sonuç:** Yalnız `tests/task_provider_completion/run_loader_contract.py` değişti. Donmuş `1c` derleyiciyle odaklı koşu **8/8** geçti. Üretim derleyicisi veya runtime kaynakları değiştirilmedi; nihai CL01 adayı henüz bu testle ölçülmedi.  
Bölümler: Hata ve doğru paket davranışı · Düzeltme ve korunan hata sınaması · Gerçek odaklı sonuçlar  
### HAZIRLIK.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/gitnexus_d6_hazirlik/HAZIRLIK.md` · 2026-11-17 · 9 KB  
**D6 için izole GitNexus indeksi: teknik hazırlık**  
17 Kasım 2026. Bu teslim hazırlıktır. Yeni indeks oluşturulmadı; eski veritabanı açılmadı, değiştirilmedi, yeniden kaydedilmedi. Registry, MCP sunucusu, AGENTS/CLAUDE yönergeleri, üretim kaynakları, bekçi, eğitim işi ve Chroma süreci değiştirilmedi. Full72 veya RAG işine dokunulmadı.  
Bölümler: Sonuç · İncelenen araçlar · Hazırlanan kopya ve CLI · İndeks çalıştırılmadan tamamlanması gereken özel kopya · Tamamlandı denebilecek sınır · Korunan kimlikler  
### TAM_MODEL_D6ACF1_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_20261117.md` · 2026-11-17 · 9 KB  
**Model paketleri özeti**  
Tarih: 2026-11-17T07:21:29 · ikili: .\build\compilers\codex_cl01_mirbuiltin_20261117\uxb.exe  
S-kayıtları: S-001, S-007, S-024, S-027, S-028, S-030, S-140, S-146, S-156, S-157, S-158, S-160, S-167, S-168, S-180, S-219, S-227, S-251, S-321, S-440 … (+45)  
### TAM_MODEL_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/TAM_MODEL_20261117.md` · 2026-11-17 · 2 KB  
**Eski1c tam koşusu — tamamlanmamış tarihsel ölçüm**  
**CANCELLED_SUPERSEDED — bütün72 paket tamamlanmadı.**  
### PAKET_D6ACF1_DOGRULAMA.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/PAKET_D6ACF1_DOGRULAMA.md` · 2026-11-17 · 2 KB  
**D6ACF1 — salt okunur paket kabulü**  
Sonuç: **GEÇTİ**. Tarih: 17 Kasım 2026.  
### P13_HAZIRLIK.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/P13_HAZIRLIK.md` · 2026-11-17 · 13 KB  
**P13 / S-030 hazırlık denetimi**  
Tarih: 17 Kasım 2026. Bu çalışma salt okunur kaynak incelemesidir; derleyici/runtime kaynağı, süreçler ve asıl takip belgeleri değiştirilmedi. Yeni build, motor yürütmesi, LLM/API isteği veya RAM ölçümü yapılmadı. Aşağıdaki riskler yürütülmüş yeni kusur diye sunulmaz. Devam eden genel regresyonun sonucu bu belgeye v...  
Bölümler: 1. Yetkili sıra ve sınır · 2. Canlı kaynakta gerçekten bulunanlar ve kalanlar · 3. İlk üç küçük ortak kök halkası · 4. Daha büyük işlerin küçük kabul gibi sunulmaması  
S-kayıtları: S-030, S-227, S-574  
### P13A_TARGETED_SONUC_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/P13A_TARGETED_SONUC_20261117.md` · 2026-11-17 · 9 KB  
**P13-a: metadata eksikken hata geçicisinin ömrü**  
17 Kasım 2026. İlk izole ölçümde erken payload tutma farkı bulundu ve duruldu. Kaynak sahibi üretim düzeltmesini hazırladıktan sonra aynı sürücü ve fixture ile ayrı attempt2 ölçüldü. Test sahibi üretim kaynağını değiştirmedi; public importer veya CLI eklenmedi. Genel paket ve D6 full72 yeniden çalıştırılmadı.  
Bölümler: Son durum — attempt2 dar kabulü geçti · İlk ölçüm — korunmuş başarısız kabul · Beklenen ve gözlenen · Test nasıl kuruldu? · Neden bu sonuç oluşuyor? · Kanıtlar ve sonraki sınır · Kaynak sahibi takip notu — 17 Kasım 2026  
S-kayıtları: S-030  
### P13A_MEVCUT_KANIT.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/P13A_MEVCUT_KANIT.md` · 2026-11-17 · 5 KB  
**P13-a / S-030 A3 — mevcut kanıt denetimi**  
Tarih: 17 Kasım 2026. Kapsam: yalnız mevcut dosyaların okunması ve kaynak SHA ölçümü. Yeni test, build, servis veya RAG işlemi çalıştırılmadı. Production kaynak, test kaynağı ve ortak koordinasyon belgeleri değiştirilmedi.  
Bölümler: Beş kesin kaynak · Bulunan dar somut kanıt: yalnız semantic · Aynı adlı return_finally ayrımı · D6 full4707 ve tarihsel iddiaların sınırı · İlerleme kararı  
S-kayıtları: S-030  
### P13A_HARNESS_FEASIBILITY.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/P13A_HARNESS_FEASIBILITY.md` · 2026-11-17 · 8 KB  
**P13-a / S-030 A3 — stmtSeq=0 harness yapılabilirliği**  
17 Kasım 2026. Bu belge yalnız salt okunur kaynak incelemesidir. Derleyici, FreeBASIC sürücüsü, test, RAG veya başka bir servis çalıştırılmadı. Üretim kaynağı, mevcut testler ve ortak takip belgeleri değiştirilmedi. Tek test sahibi root olarak kalır.  
Bölümler: Sonuç · Mevcut örneklerin gerçek kapsamı · Hangi veri yapısı ve API sınırı kullanılabilir? · Builder ve pass sırası · stmtSeq=0 için sınırın gerçek yeri · Dahil etme ve maliyet sınırı  
S-kayıtları: S-030  
### MCP_YARDIMCI_DURUM_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/MCP_YARDIMCI_DURUM_20261117.md` · 2026-11-17 · 20 KB  
**Yardımcı MCP kaynakları — 17 Kasım 2026**  
**Sonraki uygulama güncellemesi:** Aşağıdaki salt okunur inceleme ve izole deneyden sonra ana ajan özel köprüyü orijinal dosyada uyguladı. Önceki “orijinal değiştirilmedi / deployment yapılmadı” ifadeleri yalnız o tarihli aşamaya aittir. Güncel kabul ve açık sınırlar en sondaki uygulama ekindedir; backend ve host ba...  
Bölümler: Kısa durum · 1. GitNexus — çalışan fakat eski kaynak grafiği · 2. OpenViking HTTP — mevcut kurulum ve kapalı servis · 3. OpenViking MCP köprüsü — tam yol ve I/O kanıtı · 4. Yeni küçük backend workspace'i — yalnız kaynak incelemesi · Sonraki çalışma sınırı · 17 Kasım 2026 — Sonraki dar köprü uygulaması  
### JSON_KONUM_IZI.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/JSON_KONUM_IZI.md` · 2026-11-17 · 13 KB  
**CL-01 ret tanıları: kaynak konumu ve kod taşıma izi**  
Tarih: 17 Kasım 2026. Yalnız mevcut kaynak ve `build/cl01_third_rejections_d6acf1_20261117/results.json` okundu. Yeni derleme, derleyici çalıştırması, test, RAG veya LLM isteği yapılmadı. Üretim kaynakları ve ortak takip belgeleri değiştirilmedi. Bu rapor sorun kapanışı değildir.  
Bölümler: 1. Mevcut D6 kanıtı ne gösteriyor? · 2. AST'de konum var; hangi noktada kayboluyor? · 3. CONST özel kodu niçin korunuyor? · 4. Mevcut kapsama özgü küçük ortak çözüm taslağı · 5. Sonraki uygulama için kabul ölçütleri · 6. İnceleme kimlikleri  
### FULL72_KANIT_DENETIMI.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/FULL72_KANIT_DENETIMI.md` · 2026-11-17 · 10 KB  
**Sabit D6 full72: ilk 32 paket için bağımsız kanıt denetimi**  
17 Kasım 2026. Salt okunur denetimdir. Yeni test, build, servis, RAG, indeks, bridge veya model çalıştırılmadı. Üretim kaynakları, asıl rapor, progress JSON ve ortak planlar değiştirilmedi. Yalnız bu kanıt notu yazıldı.  
Bölümler: Denetlenen anlık kesit · Kimlik zinciri · Beş paketin izi ve kanıt sınırı · Eski kanıt veya cache sonucu aktarımı bulundu mu? · Seçilen sabit paket loglarının hash'leri · Final ek — 17 Kasım 2026, 07:21 tamamlanma kesiti  
### ESKI_1C_ILK_RUNNING_BASLIGI.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/ESKI_1C_ILK_RUNNING_BASLIGI.md` · 2026-11-17 · 0 KB  
**Tam model regresyonu — 17 Kasım 2026**  
**ÇALIŞIYOR — henüz tamamlanmış kabul yok.**  
### DIAG_KAYNAK_ORACLE.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/DIAG_KAYNAK_ORACLE.md` · 2026-11-17 · 5 KB  
**13 ret programı için bağımsız kaynak konumu oracle'ı**  
17 Kasım 2026. Bu oracle yalnız mevcut D6 ret kanıtındaki 13 benzersiz programın fiziksel metninden türetildi. Yeni tanı uygulaması veya kaynak sahibinin seçtiği hata konumları okunup beklentiye dönüştürülmedi. Derleyici, build, test, RAG veya servis çalıştırılmadı. Mevcut test/manifest/üretim dosyaları değiştirilmedi.  
Bölümler: Kabul edilebilir fiziksel konumlar · Yeni adayın denetiminde kullanılacak sınır · Kimlik  
### DIAG_JSON_KANIT_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/DIAG_JSON_KANIT_20261117.md` · 2026-11-17 · 8 KB  
**Yapılandırılmış tanı ve gerçek kaynak konumu — canlı kanıt**  
17 Kasım 2026. Bu rapor, D6 tam testinden sonraki tanı düzeltmesini izler. D6 sonucu **72/72 paket, 4707/4707 kontrol** olarak kayıtlıdır; sonraki adaylara aktarılmaz. Buradaki kapsam yalnız mevcut 13 hatalı program × 6 motor yolu = 78 ret kontrolüdür. Bu sayılar olumlu özellik desteği veya genel S030/S135 kapanışı ...  
Bölümler: Son aday: 889360 — ölçülen 78 tanı kontrolü geçti · İlk tanı adayı: 00e5b9 — kabul edilmedi · Somut olarak ne düzeldi? · İlk adayda altı başarısızlığın tek kökü · Denetleyicinin sınırı ve bağımsızlığı  
### D6_TAM_TEST_DURUMU.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/D6_TAM_TEST_DURUMU.md` · 2026-11-17 · 4 KB  
**D6 tam test — canlı durum**  
Son tamamlanan paket zamanı: 2026-11-17T07:21:28.8371857+03:00.  
S-kayıtları: S-030, S-135  
### CL01_ODAK_1F2287_SONUCU.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/CL01_ODAK_1F2287_SONUCU.md` · 2026-11-17 · 3 KB  
**CL-01 ilk adayın odak kabulü — 17 Kasım 2026**  
Aday: `1f2287c89f784dae9162ba0acb1d37d793a8e163f35f36f40fedf11048a99bc0`. Aynı EXE ve seçili runtime kimliğiyle gerçek motor yürütmeleri. İkinci aday hazırlanıyor; bu kayıt ilk adayın hatalarını saklar. 72 paketlik tam regresyon bu aday için başlatılmadı.  
Bölümler: ARRAY widening alt vakaları · Yakın kapsamın global ARRAY yerine seçilmesi · STRING statik çıkarımı ve geniş integer ayrımı  
### Bekci_pin_20261117.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/Bekci_pin_20261117.md` · 2026-11-17 · 4 KB  
**Bekçi — compiler ve kaynak kimliği sabitlemesi**  
17 Kasım 2026. Yalnız `tools/maintenance/uxb_knowledge_watch.py` ve `tests/knowledge_pipeline/test_watch_state.py` değişti. Yeni güvenlik yolu **16/16 izole testle doğrulandı**; çalışan bekçi veya gerçek cloud/RAG hattı bu alt görevde yeniden başlatılmadı.  
Bölümler: Somut sorun · Uygulanan davranış · Ölçülen sınırlar  
### UXB_SON_DIL_SOZLESMESI_VE_ELESTIREL_TASARIM_DENETIMI_20261116.md
`uxb/doc/tasarim/UXB_SON_DIL_SOZLESMESI_VE_ELESTIREL_TASARIM_DENETIMI_20261116.md` · 2026-11-16 · 75 KB  
**uXBasic Son Dil Sözleşmesi ve Eleştirel Tasarım Denetimi**  
**Tarih:** 16 Kasım 2026 **Kapsam:** Lexer ve dil yüzeyi, önişlemci, deyimler, işlevler, işleçler, veri tipleri ve dönüşümler, veri yapıları, yineleme, OOP, görevler, birinci sınıf kütüphane tipleri, adresleme, JS/WASM ve native hedefler.  
Bölümler: 1. Dilin çalışma yolu · 2. Eleştirel inceleme: karar gerektiren uyuşmazlıklar · 3. Deyim yüzeyi · 4. Önişlemci ve META · 5. İşlevler ve beklenen sonuçlar · 6. Operatörler · 7. Veri tipleri ve dönüşüm · 8. Veri yapıları  
S-kayıtları: S-030, S-038, S-107, S-148, S-149, S-481, S-482, S-555, S-574, S-738  
### UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md
`uxb/doc/tasarim/UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md` · 2026-11-16 · 47 KB  
**P11/P12 — tipli EACH uygulaması ve canlı kanıt**  
Başlangıç: 16 Kasım 2026. Son güncelleme: **17 Kasım 2026**. **Son D6ACF1 adayında yeni kök kabulü 51/51: ARRAY kapsam/dönüşüm30/30, STRING çıkarımı12/12, STRING ömrü9/9. Sidecar JSON ret eşliği78/78; terminal katman/konum açıkları§14.2.** Geniş karşılaştırma122/129: aynı beş LIST/DICT desteği ve iki büyük tamsayı w...  
Bölümler: 1. İş bölümü ve kaynak tabanı · 2. Kullanıcıya somut açıklama · 3. Tarihli ilk ölçümler · 4. Eski ve yeni belgeler arasındaki düzeltme notları · 5. Kapanış kapısı · 6. 17 Kasım — son adayın gerçek sonucu · 7. Bilgi sistemi, eğitim verisi ve yama kontrolü · 8. Tam regresyonun açık sonucu  
S-kayıtları: S-030, S-135, S-738  
### kimi_review_input.txt
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/ortak_inceleme/kimi_review_input.txt` · 2026-11-16 · 35 KB  
**kimi_review_input**  
P11/P12 scalar EACH ve S030 sahiplik incelemesi: FOR soldan saga bir kez snapshot; DO her govdeden once sonraki ifadeyi hesaplar; mevcut ozel ARRAY/collection yollari degismez. Kaynak parcalarinda gercek kusur varsa dosya ve satir ile belirt; emin degilsen belirsiz de. Ozellikle kaynak F32/F64 -> hedef F32/F64/I32, ...  
S-kayıtları: S-098, S-107, S-300  
### SONUC.md
`uxb/doc/tasarim/UXB_EACH_20261116_KANIT/ortak_inceleme/SONUC.md` · 2026-11-16 · 2 KB  
**Ortak inceleme erişim kaydı — 16 Kasım 2026**  
Bu kayıt P11/P12 skaler EACH ve S030 sahiplik çalışmasına aittir. Dil kararı veya test başarısı değildir.  
Bölümler: Kimi · Claude  
### UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md
`uxb/doc/tasarim/UXB_TASARIMDAN_CANLI_KODA_UYGULAMA_VE_TAKIP_PLANI_20261115.md` · 2026-11-15 · 59 KB  
**uXBasic — tasarımdan canlı koda uygulama ve takip planı**  
**Tarih:** 2026-11-15  
Bölümler: 1. Kapsam, kaynak önceliği ve durum dili · 2. Ürünün bütün halkalarında geçerli kabul sözleşmesi · 3. Aktif kaynak alanları ve gerçek kod sahipliği · 4. Var olan karar ve planların kapsama kaydı · 5. Uygulama halkaları ve dosya bazında işler · 6. Uygulama sırası ve bağımlılık haritası · 7. Bilinen semantik çatışma ve koruma kapıları · 8. Bu çalışmada doğrulanan başlangıç noktası  
S-kayıtları: S-030, S-031, S-034, S-036, S-038, S-044, S-107, S-135, S-160-L, S-227, S-483, S-485, S-487, S-555, S-728, S-734, S-735  
### UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md
`uxb/doc/tasarim/UXB_KODLAMA_VE_GERIYE_GIDISI_ONLEME_PLANI_20261110.md` · 2026-11-10 · 26 KB  
**Kodlama ve geriye gidişi önleme planı**  
tarih: "2026-11-10" tur: "Kodlama ve kabul planı" durum: "İncelenebilir plan; üretim imalatı tamamlanmış değildir" ai_uretimi: true insan_dogrulamasi: "bekliyor"  
Bölümler: 1. Değişmeden korunacak kurallar · 2. İş ağacı ve sıra · 3. P00 — tabanı ve kanıtı dondur · 4. P11 — AST scalar EACH’i tipli değerle çalıştır · 5. P12 — AST-x64 scalar EACH’in typed snapshot’ı · 6. P13 — S030 genel kapanışı · 7. P20 — genel iterator ve bellek zemini · 8. P30 — dönüşüm, parse ve yokluk/hata geçişi  
### UXB_DENETIM_VE_KODLAMA_DIZINI_20261110.md
`uxb/doc/tasarim/UXB_DENETIM_VE_KODLAMA_DIZINI_20261110.md` · 2026-11-10 · 3 KB  
**uXBasic — denetim ve kodlama belgeleri**  
16 Kasım 2026. Bu çalışma için güncel rapor, plan ve açıklama metinlerinin konumu **`uxb/doc/tasarim`**.  
Bölümler: 2026-11-29 güncel birleşik sözleşme takibi  
S-kayıtları: S-112, S-113, S-114, S-115, S-134, S-135  
### UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md
`uxb/doc/tasarim/UXB_BIRLESIK_BELGE_KOD_VE_GERIYE_GIDIS_DENETIMI_20261110.md` · 2026-11-10 · 27 KB  
**Birleşik belgenin iç tutarlılık, kaynak kod ve geriye gidiş denetimi**  
tarih: "2026-11-10" tur: "Kaynak kod ve tasarım denetimi" ai_uretimi: true insan_dogrulamasi: "bekliyor" durum: "Altı motorlu seçili testlerle desteklenmiş inceleme; genel ürün kabulü değil"  
Bölümler: 1. İncelenen sürüm, kaynak ve yöntemin sınırı · 2. Yeni canlı testin özeti · 3. Altı somut bulgunun listesi · 4. Dokuz uygulama riski ve geçilmesi gereken kapılar · 5. Hata diye yazılmaması gereken üç şey · 6. Doğrudan belgeye uygulanabilecek düzeltme metni · 7. Kapanış ve uygulamaya geçiş ölçütü · 8. Yeniden üretim  
### UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md
`uxb/doc/tasarim/UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md` · 2026-11-09 · 146 KB  
**uXBasic — dönüşüm, döngü, META ve terminal gelişmelerinin birleşik belgesi**  
baslik: "uXBasic — dönüşüm, döngü, META ve terminal gelişmelerinin birleşik belgesi" tarih: "2026-11-09" surum: "1.0" durum: "Kaynaklı tarihçe, hedef sözleşme ve uygulama farkı" ai_uretimi: true insan_dogrulamasi: "bekliyor" aktif_kod_koku: "C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb" uygulama_iddia...  
Bölümler: İçindekiler · 1. Kaynaklar, inceleme sınırı ve karar önceliği · 2. Eylül’den Kasım’a tasarımın gelişmesi · 3. Bütün aileleri bağlayan dil ve bellek standardı · 4. Tip dönüşümleri: mevcut komutların tamamlayıcı haritası · 5. Yeni parse, NAN, NONE, ANY, ERROR ve CHECK yönü · 6. Klasik döngüler ve yeni değer döngüsü · 7. FOR EACH, DO EACH ve ortak yineleyici  
S-kayıtları: S-031, S-034, S-036, S-110, S-717  
Aynı içerik: `uxb/docs/tasarim/UXB_BIRLESIK_DIL_GELISIM_KARAR_VE_UYGULAMA_BELGESI_20261109.md`  

## uxb/docs

### UXB_FILE_TYPES_AND_INCLUDE_POLICY.md
`uxb/docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md` · 2026-12-06 · 5 KB  
**UXBc Dosya Türleri ve Include Politikası**  
Başlık içinde serbest `PRINT`, `INPUT`, döngü, değişken başlatma, MAIN veya yordam gövdesi yazılmaz. Kod `.bas/.uxb` içinde, arayüz/bildirim `.uxbh/.uxh` içinde tutulur. Başlıktan normal bir uygulama modülü INCLUDE edildiğinde o modülün kaynak rolü korunur; gövdesi header diye etiketlenmez. Başlıkta çalışma zamanı d...  
Bölümler: Güncel R2 sözleşmesi — 6 Aralık 2026 · Tarihsel 25 Mayıs tasarımı · Amaç · .bas · .uxm · .uxmh · Include kuralları · Neden .uxmh?  
S-kayıtları: S-492  
### emir.md
`uxb/docs/emir.md` · 2026-11-30 · 53 KB  
**Sıfırıncı emir — Önce Aşama 5’i temizle**  
Mete abi, aşağıdaki metinleri **geliştirme emri** gibi kullan. Her aşama için hedef, yasaklar, üretilecek dosyalar, testler ve kabul ölçütleri var. Bu emirlerin sırası bozulmasın; özellikle **Aşama 5 temizlenmeden Aşama 6–8 “tamamlandı” sayılmayacak**.  
Bölümler: Aşama 7 derleme komutları · Aşama 8 derleme komutları · Zorunlu · MSYS2 UCRT64 önerilen kurulum · Ana test sırası · Nihai kabul ölçütü · 1. En kritik bulgu: iki exe aynı değil · 2. Build sistemi wrapper’ı gerçekten yeniden üretmiyor  
### Analiz tur 17 donguler ve iterasyon sistemleri taslak tasarim.md
`uxb/docs/Analiz tur 17 donguler ve iterasyon sistemleri taslak tasarim.md` · 2026-11-30 · 58 KB  
**Analiz: TUR17'ye Ertelenen Bağımsız Dil Tasarımı — Kapsam Kilidi**  
Bu belge bir **tasarım spesifikasyonu değil**, bir **kapsam sözleşmesidir (scope lock)**. Amacı, 16. turda dile getirilen ama 17. tura ertelenen tasarım taleplerinin unutulmamasını ve 17. turda ele alınacak konuların sınırlarının netleşmesini sağlamak. Aşağıda belgeyi yapısal, teknik ve risk açısından analiz ediyorum.  
Bölümler: 1. Belgenin Doğası ve Amacı · 2. Mevcut Temel Fark: `FOR EACH` vs `DO EACH` · 3. Tasarım Taleplerinin Sınıflandırılması · 4. Bağımlılık Grafiği ve Sıralama Önerisi · 5. Belgenin Güçlü Yönleri · 6. Zayıf Yönler / İyileştirme Önerileri · 7. Sonuç · Ek: Kullanıcının kabul ettiği tasarım metni 1 (birebir kopya)  
### uXBasic_Kullanma_Kilavuzu_Kisim2_Dil_Basvurusu.md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim2_Dil_Basvurusu.md` · 2026-11-08 · 120 KB  
**uXBasic Kullanma Kılavuzu**  
(Bu belge, docx sürümünün yapısal .md karşılığıdır.)  
Bölümler: Kısım 2 — Dil Başvurusu · İçindekiler (Bu Cilt) · 1.1 Dosya Türleri ve Program İskeleti · 1.2 Satır, Ayraç ve Yorum Kuralları · 1.3 Adlar ve Anahtar Kelimeler · 1.4 Sabitler: Sayı, Metin ve Boole Hazır Bilgileri · 1.5 Harf Aralığıyla Varsayılan Tip: DEF Komutları · 1.6 SETSTRINGSIZE ve String Boyutu  
S-kayıtları: S-737, S-738, S-739  
### uXBasic_Kullanma_Kilavuzu_Kisim4_Derleyici_ve_Motorlar.md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim4_Derleyici_ve_Motorlar.md` · 2026-11-05 · 105 KB  
**uXBasic Kullanma Kılavuzu**  
Bu kısım, Kısım 2 ve Kısım 2 Devam'da tanıdığınız dilin, Kısım 3'te tanıdığınız kütüphanelerin **altındaki** dünyayı açıyor: derleyicinin kendisi. Şimdiye kadar siz dilin kullanıcısıydınız; bu kısımda dilin fabrikasına giriyor, bir kaynak dosyanın derleyicinin içinde hangi kapılardan geçtiğini, her kapının neyi kabu...  
Bölümler: Kısım 4 — Derleyici ve Motorlar · 29.1 On üç kapılı fabrika · 29.2 Aynı program, üç yolculuk · 29.3 Fail-close ilkesi: kapalı kapı sessiz kapanmaz · 29.4 Derleme kültürü: küçük kapılar, büyük dosyalar · 30.1 Fiil nedir, ne yapmaz? · 30.2 Fiil sözdizimi şablonları · 30.3 Yanıt dosyası: @ ile toplu anahtarlar  
S-kayıtları: S-160-L, S-732  
### uXBasic_Kullanma_Kilavuzu_Kisim5_Uygulamali_Projeler (1).md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim5_Uygulamali_Projeler (1).md` · 2026-10-28 · 97 KB  
**uXBasic Kullanma Kılavuzu**  
Bu kısım, kitabın dört cildinde biriktirdiğiniz her şeyi tek bir yerde çalıştırır. Kısım 2'de dilin söz dağarcığını, Kısım 3'te kütüphane kataloğunu, Kısım 4'te derleyicinin fabrika katını öğrendiniz; şimdi bu bilgiyi gerçek programlara dönüştürüyoruz. Buradaki her proje, uçtan uca çalışan, diske dosya yazan, ekrand...  
Bölümler: Kısım 5 — Uygulamalı Projeler · 43.1 Proje kartı · 43.2 Tasarım · 43.3 Kullanılan yüzey · 43.4 Derleme ve çalıştırma · 43.5 Sınırı zorlayan eklentiler · 44.1 Proje kartı · 44.2 Tasarım  
Aynı içerik: `uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim5_Uygulamali_Projeler.md`  
### uXBasic_Derin_Tarama_Raporu_src2710.md
`uxb/docs/uXBasic_Derin_Tarama_Raporu_src2710.md` · 2026-10-28 · 22 KB  
**uXBasic — Derin Tarama Raporu: src(27.10) Anlık Görüntüsü**  
Bu belge, bana iletilen **src(27.10).zip** kaynak anlık görüntüsünün derinlemesine taramasının kaydıdır. Rapor iki işe yarar: birincisi, kullanma kılavuzunun Kısım 1–5'te anlattığı her yüzeyin bu en yeni kaynakla birebir doğrulanması; ikincisi, taramanın ortaya çıkardığı farkların — kılavuza uygulanan düzeltmelerin ...  
Bölümler: 1. Sözcük Çözücü Katmanı: Kesin Anahtar Kelime Envanteri · 2. Sayı ve Dizge Yazımları · 3. Operatör Merdiveni (öncelik, en düşükten en yükseğe) · 4. Deyim Envanteri ve Kesin Sözdizimleri · 5. Yerleşik İşlevler (motor motor) · 6. Ön İşlemci: `%%` Komut Kataloğu · 7. Komut Satırı: Fiiller ve Seçenekler · 8. Tarayıcı Çalışma Zamanı (JS ana bilgisayar sözleşmesi v2)  
S-kayıtları: S-036, S-049, S-069, S-078, S-146, S-149, S-562, S-564, S-579, S-601  
### SORUN_TAKIP_ACIK_KARAR_INDEKSI_20261028 (1).md
`uxb/docs/SORUN_TAKIP_ACIK_KARAR_INDEKSI_20261028 (1).md` · 2026-10-28 · 67 KB  
**SORUN TAKİP – AÇIK / KARAR BEKLEYEN KAYITLAR (28.10.2026)**  
**Kaynak:** `ai_koordinasyon/SORUN_TAKIP.md` (27 Ekim 21:45 kaynak arşivi). **Yöntem:** `## S-NNN` başlıkları altında ilk `**Durum:**` etiketi esas alınarak **statik** envanter çıkarıldı. Sonradan gelen tarihli güncellemeler, farklı kapsamlardaki kapanışlar ve yinelenen S kimlikleri bu ilk etiketi geçersiz kılabilir...  
Bölümler: Özellikle DECLARE, SHADOW ve kapsam tasarımıyla ilgili açık iş sırası · Karar bekleyen dört kayıt (başlık etiketi) · ACIK (247 başlık) · ACIK-DENETIM-ILERLEDI (1 başlık) · ACIK-DENETIM-KANITI (5 başlık) · ACIK-OLAY-METNI-EKSIK (1 başlık) · ACIK-TASARIM-KARARI-KAYITLI (12 başlık) · ACIK-URUN-TASARIMI (1 başlık)  
S-kayıtları: S-020, S-021, S-022, S-023, S-024, S-025, S-026, S-027, S-028, S-029, S-030, S-031, S-032, S-033, S-034, S-035, S-036, S-037, S-038, S-039 … (+363)  
Aynı içerik: `uxb/docs/SORUN_TAKIP_ACIK_KARAR_INDEKSI_20261028.md`  
### README_S288_TR.md
`uxb/docs/README_S288_TR.md` · 2026-10-28 · 2 KB  
**uXBasic S-288 / G-DIL-9 | ÖNERİLEN YAMA (kaynak tabanı: 2026-10-16)**  
Bu paket, 2026-10-16 tarihli `uxb(16.10).zip` arşivindeki iki parser dosyasına ilişkin bir taslak kaynak yamasıdır. 2026-10-27 tarihli `uxb_k1022zh.exe` üzerinde derleme ve motor testleri çalıştırılmamıştır. Derlenmiş bir çözüm olduğu iddia edilmez.  
Bölümler: Mimari karar · Kaynak değişiklikleri · Kabul · Kayıt listesi koruması  
S-kayıtları: S-128, S-288  
### DECLARE_GOREV_SHADOW_KARAR_INCELEMESI_20261028 (1).md
`uxb/docs/DECLARE_GOREV_SHADOW_KARAR_INCELEMESI_20261028 (1).md` · 2026-10-28 · 9 KB  
**DECLARE / görev rutinleri / SHADOW değerlendirmesi (28.10.2026)**  
**İncelenen kaynak:** `uxb(20261027-214554).zip` (yüklenen arşiv). Kaynak kodda hiçbir değişiklik yapılmadı; bu yazı bir **analiz ve karar önerisidir**, yama değildir.  
Bölümler: 1. Doğrulanmış durum · 2. DECLARE için tasarım ayrımı · 3. SHADOW + NAMESPACE düşünce deneyi · 4. İlgili S kayıtlarının koordinasyon durumu · 5. Karar gerektiren başlıklar ve öneriler · 6. Sınama ve kabul önerisi  
S-kayıtları: S-030, S-128, S-187, S-223, S-271, S-288, S-306, S-329, S-338, S-354, S-395, S-400, S-544, S-545, S-620  
Aynı içerik: `uxb/docs/DECLARE_GOREV_SHADOW_KARAR_INCELEMESI_20261028.md`  
### uXBasic_Ekstrem_OOP_DLL_Olay_Boru_Hatti_Kitabi (1).docx
`uxb/docs/uXBasic_Ekstrem_OOP_DLL_Olay_Boru_Hatti_Kitabi (1).docx` · 2026-10-25 · 50 KB  
**Kaynak ve doğruluk ilkesi**  
uXBasic EKSTREM OOP DLL sarmalayıcıları, handle nesneleri, olay tabanlı çalışma, boru hatları, MAGIC protokolleri ve profesyonel mimari  
Bölümler: Kullanılan temel terimler · İçindekiler ve profesyonel çalışma rotası · 1. DLL neden nesne değildir? · 2. Handle nesnesi · 3. Kaynak ömrü ve DESTRUCTOR · 4. ABI10 sözleşmesi · 5. Wrapper sınıfı · 6. Adapter ve facade  
Aynı içerik: `uxb/docs/uXBasic_Ekstrem_OOP_DLL_Olay_Boru_Hatti_Kitabi (2).docx`, `uxb/docs/uxbasic kitap/uXBasic_Ekstrem_OOP_DLL_Olay_Boru_Hatti_Kitabi.docx`  
### uXBasic_Algoritmalar_Problem_Cozme_ve_Veri_Yapilari_Kitabi_2026 (1).docx
`uxb/docs/uXBasic_Algoritmalar_Problem_Cozme_ve_Veri_Yapilari_Kitabi_2026 (1).docx` · 2026-10-25 · 489 KB  
**Önsöz**  
uXBasic ile Algoritmalar, Veri Yapıları ve Problem Çözme Oku • Anla • Düşün • Sor • Çöz • Yaz • Test Et • Yeniden Anla  
Bölümler: Kitabı Kullanma Yöntemi · Bir Programı Koddan Önce Tasarlamak · Problem çözme formu · Sözde Koddan uXBasic Koduna · Büyük-O Gösterimi · Aynı 200 Rastgele Veriyle Adil Karşılaştırma · 1. Kabarcık Sıralaması (Bubble Sort) · Adım adım çalışma  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_Algoritmalar_Problem_Cozme_ve_Veri_Yapilari_Kitabi_2026.docx`  
### uXBasic_Algoritmalar_36_Laboratuvar_Cozumler_Kitabi_2026.docx
`uxb/docs/uXBasic_Algoritmalar_36_Laboratuvar_Cozumler_Kitabi_2026.docx` · 2026-10-25 · 67 KB  
**Kitabın kullanımı ve doğrulama disiplini**  
uXBasic Algoritmalar ve Problem ÇözmeÇözümler Kitabı 36 gerçek hayat laboratuvarının teknik çözümleri • çalışan program tasarımları • test ve iyileştirme notları  
Bölümler: 36 laboratuvarın hızlı haritası · Bir çözümün doğru olduğunu nasıl düşünürüz? · Laboratuvar 1: Kargo dağıtım rotası · 1. Çözümün veri modeli · 2. Algoritmik karar ve adım adım çözüm · 3. Karmaşıklık, sınırlar ve üretim notu · 4. Tam uXBasic çözümü · 5. Testi nasıl okumalıyız?  
### uXBasic_36_Gercek_Hayat_Problem_Laboratuvari_Cozumleri_2026.docx
`uxb/docs/uXBasic_36_Gercek_Hayat_Problem_Laboratuvari_Cozumleri_2026.docx` · 2026-10-25 · 119 KB  
**Kitabın amacı ve doğrulama yaklaşımı**  
uXBasic ile 36 Gerçek Hayat Problem Laboratuvarı Ayrıntılı Teknik Çözümler, Doğruluk Kanıtları, Testler ve Çalıştırılabilir Kaynak Kodlar  
Bölümler: Çözüm okuma yöntemi · İçindekiler · Laboratuvar 1: Kargo dağıtım rotası · 1. Problemin teknik modeli · 2. Çözümün adım adım kurulması · 3. Neden doğru çalışır? · 4. Zaman, bellek ve ölçek sınırı · 5. Uç durumlar ve yanlış seçimler  
### UXCOBOL1_SPEC_TR.md
`uxb/docs/UXCOBOL1_SPEC_TR.md` · 2026-10-25 · 3 KB  
**UX-COBOL-1 Dil Sözleşmesi**  
UX-COBOL-1, uXBasic ile yazılan UXCOBOL derleyicisinin ilk üretim alt kümesidir. Amaç tam COBOL uyumluluğu değil; COBOL'un okunabilir bölüm yapısını, sabit genişlikli veri alanlarını ve iş odaklı fiillerini doğru semantiklerle çalıştıran küçük bir çekirdek oluşturmaktır.  
Bölümler: 1. Amaç · 2. Kaynak biçimi · 3. Bölümler · 4. Veri tanımları · 5. Prosedür fiilleri · 6. Sayısal model · 7. Alfasayısal model · 8. COBOL-MIR tasarımı  
### uXBasic_Kullanma_Kilavuzu_Kisim3_Kutuphane_Basvurusu (1).md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim3_Kutuphane_Basvurusu (1).md` · 2026-10-24 · 171 KB  
**uXBasic Kullanma Kılavuzu**  
Bu kısım, Kısım 2'de tanıdığınız dilin üzerine binen geniş kütüphane dünyasının eksiksiz başvuru kitabıdır. Kısım 2'nin 13. bölümünde kütüphaneleri bir katalog olarak görmüştünüz; şimdi her birini tek tek masaya yatırıyor, her fonksiyonun imzasını, her sabitin değerini, her handle'ın yaşam döngüsünü ve her kütüphane...  
Bölümler: Kısım 3 — Kütüphane Başvurusu · 14.1 Kütüphane programınıza nasıl girer · 14.2 CALL(DLL) anatomisi: her kütüphane fonksiyonunun iskeleti · 14.3 Handle modeli: bir sayı, bir sahiplik sözleşmesi · 14.4 Sahiplik desenleri: kimi öder? · 14.5 Hata bildirim desenleri · 14.6 Sürüm fonksiyonları · 14.7 Sabitler ve kütüphane veri tipleri  
### uXBasic_Kullanma_Kilavuzu_Kisim2_Devam_Derin_Dil_Basvurusu (1).md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim2_Devam_Derin_Dil_Basvurusu (1).md` · 2026-10-24 · 91 KB  
**uXBasic Kullanma Kılavuzu**  
Bu cilt, Kısım 2'nin (Bölüm 1–13) doğrudan devamıdır; onun yerine geçmez, onu derinleştirir. Kısım 2'de dilin her komutunu bir kullanım düzeyinde tanımıştınız: komutun ne yaptığı, hangi komutun hangi iş için seçileceği. Bu ciltte aynı komutlarla kaynak düzeyinde karşılaşıyorsunuz: derleyicinin **lexer'ı hangi sözcük...  
Bölümler: Kısım 2 Devam — Derin Dil Başvurusu · D.1.1 Sekiz Sözcük Sınıfı · D.1.2 Lexer'ın İnce Kuralları · D.1.3 İki Listenin Farkı: Lexer 239, Kapı 234 · D.1.4 Token Türleri · D.2.1 Küme Seçici: %%PP · D.2.2 A Kümesi: Koşullu Derleme (6) · D.2.3 A Kümesi: Sabit, Makro ve Ad (6)  
Aynı içerik: `uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim2_Devam_Derin_Dil_Basvurusu (2).md`, `uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim2_Devam_Derin_Dil_Basvurusu.md`  
### uXBasic_Kullanma_Kilavuzu_Kisim3_Kutuphane_Basvurusu.md
`uxb/docs/uXBasic_Kullanma_Kilavuzu_Kisim3_Kutuphane_Basvurusu.md` · 2026-10-22 · 168 KB  
**uXBasic Kullanma Kılavuzu**  
Bu kısım, Kısım 2'de tanıdığınız dilin üzerine binen geniş kütüphane dünyasının eksiksiz başvuru kitabıdır. Kısım 2'nin 13. bölümünde kütüphaneleri bir katalog olarak görmüştünüz; şimdi her birini tek tek masaya yatırıyor, her fonksiyonun imzasını, her sabitin değerini, her handle'ın yaşam döngüsünü ve her kütüphane...  
Bölümler: Kısım 3 — Kütüphane Başvurusu · 14.1 Kütüphane programınıza nasıl girer · 14.2 CALL(DLL) anatomisi: her kütüphane fonksiyonunun iskeleti · 14.3 Handle modeli: bir sayı, bir sahiplik sözleşmesi · 14.4 Sahiplik desenleri: kimi öder? · 14.5 Hata bildirim desenleri · 14.6 Sürüm fonksiyonları · 14.7 Sabitler ve kütüphane veri tipleri  
### `Moduller` klasörünü inceledim — 17.txt
`uxb/docs/`Moduller` klasörünü inceledim — 17.txt` · 2026-09-29 · 47 KB  
**Ölçüm sonuçları**  
`Moduller` klasörünü inceledim — 17 dosyalık bir Python paketi, uXBasic'in FreeBasic (.fbs) kaynak kodunu analiz edip RAG/LLM sistemleri için veri hazırlayan bir araç seti (v3.1, "Zühtü Mete Dinler & Gemini PRO").  
Bölümler: Öneri  
### UXB_SDL3_KILAVUZU_20260923_TR.md
`uxb/docs/UXB_SDL3_KILAVUZU_20260923_TR.md` · 2026-09-23 · 26 KB  
**uXBasic SDL3 kütüphanesi (`uxsdl3`) kılavuzu**  
**Durum:** tamamlandı ve doğrulandı (2026-09-23, Claude 1, S-052). Adaptör `runtime_ext/uxraylib/uxsdl3_adapter.c` (319 dışa aktarılan işlev), uXBasic sarmalayıcısı `libsx/uxsdl3/uxsdl3.bas` (334 sarmalayıcı işlev), testler `tests/libraries/uxsdl3/` (8 program × 4 motor). SDL sürümü: 3.4.10.  
Bölümler: 1. Kurulum · 2. Kısa örnek · 3. Kurallar (her işlevde geçerli) · 4. Girdi enjeksiyonu ve sanal aygıtlar (test/otomasyon için) · 5. Ses · 6. Kapsam dışı (bilinçli) · 7. Sürücüye bağlı davranışlar · 8. Testler  
S-kayıtları: S-052, S-145  
### UXB_ACIK_ISLER_ANA_LISTE_20260919_TR.md
`uxb/docs/UXB_ACIK_ISLER_ANA_LISTE_20260919_TR.md` · 2026-09-19 · 9 KB  
**uXBasic — Açık İşler Ana Listesi (2026-09-19)**  
Kaynak: Mete'nin 2026-09-19 tüm-sistem incelemesi + Claude 1'in aynı gün güncel `bin/uxb.exe` (SHA256 `64A01B72…E1316`) ile YAPTIĞI doğrulama. Ölçüt: "eski raporda açık görünüyordu" ile "bugün gerçekten açık" ayrıldı; her satır çalıştırılarak veya koddan okunarak sınandı. **Mete'nin talimatı (2026-09-19): tüm ertele...  
Bölümler: A. İncelemedeki iddialardan bugün ESKİ/YANLIŞ çıkanlar (yeniden yapılacaklar listesine ALI · B. Bugün GERÇEKTEN açık olanlar — ÇALIŞMA SIRASI · B2. 2026-09-20'de S-077 sırasında bulunan YENİ işler · C. Kural  
S-kayıtları: S-019, S-030, S-037, S-038, S-051, S-052, S-053, S-054, S-056, S-067, S-068, S-069, S-071, S-072, S-074, S-075, S-076, S-077, S-078, S-079 … (+27)  
### MOTOR_SORUMLULUK_VE_PARITE_SOZLESMESI_20260916_CODEX1.md
`uxb/docs/MOTOR_SORUMLULUK_VE_PARITE_SOZLESMESI_20260916_CODEX1.md` · 2026-09-16 · 2 KB  
**uXBasic motor sorumluluk ve parity sözleşmesi**  
Tarih: 2026-09-16 Amaç: Aynı `.uxb` kaynağının farklı yürütme yollarında aynı dil sonucunu üretmesini ve her komutun tek bir kanonik sahibi olmasını sağlamak.  
Bölümler: Motorlar · Tekil otorite · Her yeni komut için zorunlu kayıt · Bu turdaki ölçülen durum  
### UXB_TUM_SISTEM_KOD_DENETIMI_20260915_CODEX1_TR.md
`uxb/docs/UXB_TUM_SISTEM_KOD_DENETIMI_20260915_CODEX1_TR.md` · 2026-09-15 · 18 KB  
**uXBasic tüm sistem kod denetimi — Codex 1**  
Tarih: 2026-09-15 Kimlik: Codex 1 Kapsam: `UXBc_Clean/UXBc` altındaki derleyici, çalışma zamanları, motorlar, kütüphane kaynakları, araçlar, testler, editör uzantısı ve ortak koordinasyon kayıtları.  
Bölümler: Sonuç · Envanterin sınırı ve kapsamı · Paradigma izleri · OOP kaynak haritası · Gerçek OOP matrisi · Kesinleştirilen yazılım sorunları · Anahtar kelime ve isim çatışması · Kütüphaneler ve sistem katmanları  
S-kayıtları: S-001, S-018, S-019, S-031, S-033, S-035, S-038, S-044, S-045, S-047, S-049, S-050, S-051, S-057, S-058, S-060, S-061, S-063, S-064  
### UXB_ACIK_ISLER_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md
`uxb/docs/UXB_ACIK_ISLER_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md` · 2026-09-15 · 17 KB  
**uXBasic açık işler — ortak tasarım ve uygulama planı**  
Tarih: 2026-09-15  
Bölümler: 1. Amaç ve ilkeler · 2. Mevcut durumun envanteri (2026-09-15 itibarıyla) · 3. Track bazlı tasarım · 4. Uygulama paketleri (genel, OOP dışı) · 5. Kabul standardı (tüm paketler için ortak) · 6. Kaynak dayanakları  
S-kayıtları: S-004, S-021, S-028, S-029, S-030, S-031, S-033, S-034, S-035, S-036, S-037, S-038, S-039, S-049, S-050, S-051, S-052, S-053, S-054, S-055 … (+5)  
### OOP_HEDEF_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md
`uxb/docs/OOP_HEDEF_TASARIM_VE_UYGULAMA_PLANI_20260915_TR.md` · 2026-09-15 · 26 KB  
**uXBasic OOP hedef tasarımı ve uygulama planı**  
Tarih: 2026-09-15  
Bölümler: 1. Hedef ve tasarım ilkeleri · 2. Mevcut durumdan ayrım · 3. THIS, ME ve SUPER: kesin görev ayrımı · 4. Türler, kimlik ve kopyalama · 5. Kalıtım, erişim ve metot sözleşmesi · 6. PROPERTY, MAGIC ve OPERATOR · 7. MIXIN ve bileşim · 8. DECORATOR: amaç, görev ve karşılık  
S-kayıtları: S-037, S-050  
### UXGSL_KULLANIM_VE_DESTEK_SOZLESMESI_TR.md
`uxb/docs/UXGSL_KULLANIM_VE_DESTEK_SOZLESMESI_TR.md` · 2026-09-08 · 13 KB  
**UXGSL: uXBasic için GNU Scientific Library desteği**  
UXGSL, GNU Scientific Library (GSL) 2.8'i uXBasic projelerine iki açık katman olarak sunar. Amaç, örneklerde çalışan ancak gerçek projede davranışı belirsiz bir sarmalayıcı değil; hangi çağrının desteklendiği, başarısızlıkta ne yaptığı ve ham C API'sinin ne zaman kullanılacağı belli bir kütüphane sağlamaktır.  
Bölümler: Hızlı başlangıç · Destek sözleşmesi · Tipli API · Hata modeli ve kaynak sahipliği · Ham GSL ve CBlas API'si · Dağıtım ve doğrulama · Açık yol haritası  
### uxbasic_kod_gercekligi_tablolari-3 (2).md
`uxb/docs/uxbasic_kod_gercekligi_tablolari-3 (2).md` · 2026-08-20 · 83 KB  
**uXBasic Kod Gerçekliği — Mimari ve Dil Yüzeyi Tabloları**  
Kaynak: son yüklenen `uxb(10.06_1).zip` içindeki `src` klasörü ve birlikte gelen build/test çıktısı. Not: daha sonra verilen yama zipleri bu rapora ayrıca uygulanmadıysa bu tablo son yüklenen zipin gerçekliğini gösterir.  
Bölümler: Sayısal özet · Mimari yapı · CLI verbleri · CLI anahtarları — ilk 60 kayıt · Preprocessor komutları — özet · Sözdizimi/komutlar · Operatörler · Veri tipleri  
### uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu_20260729(1).md
`uxb/docs/uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu_20260729(1).md` · 2026-07-29 · 234 KB  
**uXBasic DLL Kütüphanesi - Eksiksiz Kullanım Kılavuzu**  
**Sürüm tarihi:** 29 Temmuz 2026 **İncelenen envanter:** 94 DLL, 1130 ham wrapper satırı, 1043 benzersiz wrapper girdisi **Hedef ortam:** Windows 11 x64, uXBasic AST/MIR yorumlayıcı ve x64 native üretim  
Bölümler: 1. En önemli sonuçlar · 2. Kanonik klasör ve kullanım modeli · 3. Hızlı seçim tablosu · 4. Doğrudan Kullanılan Wrapper DLL’leri · 5. Compiler ve Runtime Tarafından Otomatik Kullanılan DLL’ler · 6. Test ve Doğrulama DLL’leri · 7. Üçüncü Taraf ve Transitif Bağımlılık DLL’leri · 8. Sahiplik, hata ve güvenlik kuralları  
Aynı içerik: `uxb/docs/uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu_20260729.md`  
### uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu_20260729(1) (1).docx
`uxb/docs/uXBasic_DLL_Kutuphanesi_Eksiksiz_Kullanim_Kilavuzu_20260729(1) (1).docx` · 2026-07-29 · 114 KB  
**Kaynak ve doğruluk notu**  
uXBasic DLL Kütüphanesi Eksiksiz Kullanım Kılavuzu 94 DLL • 1130 ham wrapper satırı • 1043 benzersiz API girdisi Windows 11 x64 • AST/MIR • x64 native • ABI10 • UXCAPI • QuickJS • Python • ONNX • Wasmtime Kaynak sürümü: 29 Temmuz 2026  
Bölümler: İçindekiler · 1. En önemli sonuçlar · 2. Kanonik klasör ve kullanım modeli · 2.1 Modül açma · 2.2 Build ve çalıştırma · 2.3 Canonical CALL(DLL) · 3. Hızlı seçim tablosu · 4. Doğrudan kullanılan wrapper DLL’leri  
### UXB_SPRITE_TERMINAL_LUA_PROLOG_FUZZY_20260729_TR.md
`uxb/docs/UXB_SPRITE_TERMINAL_LUA_PROLOG_FUZZY_20260729_TR.md` · 2026-07-29 · 3 KB  
**Sprite, terminal GUI, Lua, Prolog ve fuzzy mantık**  
`SetCameraScroll` dünya koordinatından çıkarılan kamera konumudur. `SpriteFrame(sayaç, kareSayısı)` negatif değerleri de güvenli biçimde `0..kareSayısı-1` aralığına getirir. Texture değeri ham pointer değil, adaptörün yönettiği güvenli bir handle'dır; her `LoadTexture` için `UnloadTexture` çağrılmalıdır.  
Bölümler: Sprite ve kamera · Terminal sprite ve kaydırma · Lua: doğrudan DLL · Prolog ve fuzzy-Prolog · Fuzzy mantık · Testler  
### UXB_SPRITE_OYUN_TASARIM_REHBERI_20260729_TR.md
`uxb/docs/UXB_SPRITE_OYUN_TASARIM_REHBERI_20260729_TR.md` · 2026-07-29 · 2 KB  
**uXBasic Sprite ve Oyun Tasarım Rehberi**  
Bir 2B oyun döngüsü beş parçadan oluşur:  
Bölümler: Temel API · Çarpışma ilkesi · Sprite sheet · Kaynak ömrü  
### UXB_DLL_WRAPPER_API_ENVANTERI_20260729.md
`uxb/docs/UXB_DLL_WRAPPER_API_ENVANTERI_20260729.md` · 2026-07-29 · 162 KB  
**uXBasic DLL ve wrapper API envanteri**  
Üretilen DLL sayısı: **94**. Wrapper API sayısı: **1131**.  
Bölümler: DLL karar tablosu · uXBasic wrapper imzaları · Bağlantı hükmü  
### UXB_CLI_TUM_ANAHTARLAR_KULLANIM_TABLOSU_20260729_TR.md
`uxb/docs/UXB_CLI_TUM_ANAHTARLAR_KULLANIM_TABLOSU_20260729_TR.md` · 2026-07-29 · 25 KB  
**uXBasic CLI Anahtarları: Tam Kullanım ve Anlam Tablosu**  
Bu belge compiler kaynaklarından üretilen kanonik CLI registry’sini temel alır. Varsayılan bildirim dili İngilizcedir; Türkçe için `--message-lang tr` kullanılır.  
Bölümler: Sık kullanılan örnekler  
### SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md
`uxb/docs/SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md` · 2026-07-29 · 502 KB · ◇ HEDEF ×1  
**uXBasic araç, derleme ve test kullanım rehberi**  
WASM B4 sözleşmesinde scalar `BYREF` değer-sonuç olarak çalışır; çağıranın değişkeni güncellenir. `tests/wasm_model/neg_byref_refused.uxb` tarihsel ret oracle'ından canlı pozitif çıktıya hizalandı. Model koşucusu taşıma boşluklarını normalize eder; güncel kabul **57/57 PASS**.  
Bölümler: S-629/M7 AST-x64 CLASS REDIM — 7 Aralık 2026 · S-579 Türkçe INCLUDE rolü — 7 Aralık 2026 · S-544 DECLARE kaynak rolü — 7 Aralık 2026 · V2 kapanış koşucusu — 7 Aralık 2026 · R2 kütüphane header uzantısı — 7 Aralık 2026 · S-564 MIR null class/interface parity — 7 Aralık 2026 · R2 structured diagnostic/catalog köprüsü — 7 Aralık 2026 · S-521 STRING bileşik atama kapısı — 7 Aralık 2026  
S-kayıtları: S-024, S-025, S-027, S-028, S-030, S-034, S-037, S-038, S-052, S-056, S-061, S-068, S-069, S-071, S-072, S-076, S-077, S-078, S-079, S-085 … (+73)  
### UXB_YUZEY_ORNEKLERI_VE_TEST_TABLOSU_20260728.md
`uxb/docs/UXB_YUZEY_ORNEKLERI_VE_TEST_TABLOSU_20260728.md` · 2026-07-28 · 3 KB  
**uXBasic yüzey örnekleri ve test tablosu**  
Bu belge `docs/uxbasic kitap`, gerçek lexer tablosu, preprocess motoru, `libsx` kütüphane sarmalayıcıları ve mevcut testler karşılaştırılarak üretilmiştir. Amaç zaten var olan örnekleri yeniden yazmak değil, boşlukları tamamlamaktır.  
Bölümler: Son kapsam · Yeni mantık operatörleri · Yeni preprocess B örneği · Kütüphane testlerinin anlamı · Test komutları  
### UXB_MULTIMEDIA_WRAPPERS_20260728_TR.md
`uxb/docs/UXB_MULTIMEDIA_WRAPPERS_20260728_TR.md` · 2026-07-28 · 2 KB  
**uXBasic oyun, GUI, grafik ve ses katmanı**  
Ana katman `raylib 5.5 + raygui 5.0` olarak kuruldu. Raylib tek çalışma kütüphanesiyle pencere, klavye/fare/gamepad, 2B/3B çizim ve miniaudio tabanlı ses sağlar. Raygui tek başlık dosyalı anlık GUI katmanıdır. `SDL3 3.4.10`, raylib kullanılamadığında veya daha düşük seviyeli platform denetimi gerektiğinde yedek olar...  
Bölümler: Seçim · Derleme · Sağlık testi · uXBasic programında kullanım · Kaynak ve lisanslar  
### UXB_EXE_CLI_DERLEME_KITABI_TR.md
`uxb/docs/UXB_EXE_CLI_DERLEME_KITABI_TR.md` · 2026-07-28 · 9 KB  
**uxb.exe ile `.uxb` ve `.bas` Derleme Kitabı**  
Bu belge, daha önce hiç komut satırı kullanmamış bir kişinin de bir yapay zekâ ajanının da aynı adımları hatasız tekrarlayabilmesi için yazılmıştır.  
Bölümler: 1. Önce üç kavram · 2. Terminali doğru klasörde açma · 3. İlk kaynak dosya · 4. En güvenli öğrenme sırası · 5. `.bas` için aynı komutlar · 6. Tek seferde kopyalanabilir reçeteler · 7. AST ve MIR ne zaman seçilir? · 8. Yalnız NASM assembly üretmek  
### LOCAL_OLLAMA_PATCH_AGENT_TR.md
`uxb/docs/LOCAL_OLLAMA_PATCH_AGENT_TR.md` · 2026-07-28 · 0 KB  
**Yerel Ollama yama agenti**  
Bu araç API anahtarı istemez. Yerel Ollama modelinden yalnız unified diff alır. Varsayılan davranış dry-run'dır; yama kendiliğinden uygulanmaz.  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_WASM_Wasmtime_2026_Genisletilmis.docx
`uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_WASM_Wasmtime_2026_Genisletilmis.docx` · 2026-07-27 · 195 KB  
**Bu kitabın kaynak ve doğruluk ilkesi**  
uXBasic KULLANMA KILAVUZU, TAM DİL BAŞVURUSU VEPROFESYONEL SİSTEM PROGRAMCILIĞI KİTABI Kaynak doğrulamalı genişletilmiş 2026 sürümü: ABI10, dış kütüphaneler, WAT/WASM ve Wasmtime Hedef okuyucu 16–25 yaş; ilk kez programlama öğrenenlerden ileri düzey geliştiricilere Hedef sistem Windows 11 x64 Derleyici yolları AST i...  
Bölümler: İçindekiler ve öğrenme yolu · Önerilen üç çalışma rotası · 1. Programlama nedir ve uXBasic neden öğrenilir? · 1.1 Program durumunu düşünme · 2. Windows 11 çalışma ortamı ve proje düzeni · 2.1 Dosya uzantıları · 3. Derleyici katmanları ve hata yeri bulma · 4. CLI fiilleri, seçenekler ve .uxcli otomasyonu  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_Profesyonel_Kullanma_Kilavuzu_WASM_Wasmtime_2026_Genisletilmis.docx`  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.docx
`uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.docx` · 2026-07-23 · 145 KB  
**burada değişken son eki değil, dosya kanalı işaretidir.**  
Table of Contents uXBasic Profesyonel Kullanma Kılavuzu7 src1, INLINE Native Contract ve Uygulamalı Laboratuvar Baskısı - 23 Temmuz 20267 Kaynak Dayanağı ve Bu Baskının Sözleşmesi7 Kitabı Nasıl Kullanmalısın?8 Bölüm 1 - İlk Program ve Derleyici Mimarisi9 Dosya uzantıları9 En önemli CLI fiilleri10 Bölüm 2 - Dilin Tem...  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722 (3).docx
`uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722 (3).docx` · 2026-07-22 · 192 KB  
**İçindekiler**  
uXBasic Profesyonel Kullanma Kılavuzu src1 ve INLINE Native Contract Baskısı Başlangıçtan profesyonel seviyeye kaynak temelli eğitim ve başvuru kitabı 22 Temmuz 2026  
Bölümler: Kaynak Dayanağı ve Bu Baskının Sözleşmesi · Kitabı Nasıl Kullanmalısın? · Bölüm 1 - İlk Program ve Derleyici Mimarisi · Dosya uzantıları · En önemli CLI fiilleri · Bölüm 2 - Dilin Temel Yazım Kuralları · Bölüm 3 - Veri Tipleri ve Açık Tip Dönüştürücüleri · Çekirdek scalar tipler  
Aynı içerik: `uxb/docs/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.docx`, `uxb/docs/uxbasic kitap/uXBasic_Profesyonel_Kullanma_Kilavuzu_20260722.docx`  
### uxbasic kullanma klavuzu (kirli).md
`uxb/docs/uxbasic kullanma klavuzu (kirli).md` · 2026-07-03 · 86 KB  
**uXBasic Komut, Fonksiyon, Operatör ve EVENT/THREAD/PIPE/SLOT/PARALEL/SHELL Analizi**  
Bu rapor, tek parça `01_src.txt` içindeki **505 modül bloğunun** kaynak kodundan çıkarılmıştır. Benzersiz dosya adı sayısı **504** olup `mir.fbs` iki kez paketlenmiştir. Liste yalnız isim taraması değildir; lexer, statement registry, parser, semantic, AST interpreter, MIR lowering/evaluator ve native runtime köprüsü...  
Bölümler: 1. İnceleme kapsamı · 2. En önemli sonuç · 3. EVENT / THREAD / PARALEL / PIPE / SLOT / TRIGGER / SHELL syntax tablosu · 4. Tüm doğrudan statement/komut rotaları ve syntax · 5. Fonksiyonlar ve çağrı yüzeyleri · 6. Operatörler ve gerçek parser önceliği · 7. Veri tipleri · 8. Doğrudan statement registry: 79 rota  
### YAMA6_NATIVE_RUNTIME_TEKNIK_RAPOR_TR.md
`uxb/docs/YAMA6_NATIVE_RUNTIME_TEKNIK_RAPOR_TR.md` · 2026-07-03 · 2 KB  
**uXBasic Native Runtime Yama 6 Teknik Raporu**  
Güncel kaynak ağacındaki lexer/parser/MIR task yüzeyi, mevcut 256 girişli `ExecState.slotTable` ile gerçek native runtime C ABI'ye bağlandı. Önceki stub bridge kaldırıldı; function pointer çağrıları, callback bağlama, DLL yaşam döngüsü ve senkron fallback uygulandı.  
Bölümler: Sonuç · Önemli tasarım kararları · Native backendler · SHELL · Testler · Dürüst sınırlamalar  
### uxbasic_dil_yuzeyi_ve_syntax_analizi.md
`uxb/docs/uxbasic_dil_yuzeyi_ve_syntax_analizi.md` · 2026-07-02 · 33 KB  
**uXBasic Komut, Fonksiyon, Operatör ve EVENT/THREAD/PIPE/SLOT/PARALEL/SHELL Analizi**  
Bu rapor, tek parça `01_src.txt` içindeki **505 modül bloğunun** kaynak kodundan çıkarılmıştır. Benzersiz dosya adı sayısı **504** olup `mir.fbs` iki kez paketlenmiştir. Liste yalnız isim taraması değildir; lexer, statement registry, parser, semantic, AST interpreter, MIR lowering/evaluator ve native runtime köprüsü...  
Bölümler: 1. İnceleme kapsamı · 2. En önemli sonuç · 3. EVENT / THREAD / PARALEL / PIPE / SLOT / TRIGGER / SHELL syntax tablosu · 4. Tüm doğrudan statement/komut rotaları ve syntax · 5. Fonksiyonlar ve çağrı yüzeyleri · 6. Operatörler ve gerçek parser önceliği · 7. Veri tipleri · 8. Doğrudan statement registry: 79 rota  
Aynı içerik: `uxb/docs/uxbasic kitap/uxbasic_dil_yuzeyi_ve_syntax_analizi.md`  
### LIBRARY_SYSTEM_STANDARD_TR.md
`uxb/docs/LIBRARY_SYSTEM_STANDARD_TR.md` · 2026-07-02 · 8 KB  
**uXBasic Kütüphane Sistemi Standardı**  
Bu sözleşme, uXBasic derleyicisinin kaynak kodunu, native kütüphane kaynaklarını, uXBasic wrapperlarını, testleri, geçici derleme ürünlerini ve çalışma DLL'lerini birbirinden ayırır. Kaynak klasörlerine DLL, OBJ veya EXE yazılmaz. Program çalışırken gerekli DLL'lerin bir kopyası daima `bin\uxb.exe` ile aynı klasörde...  
Bölümler: 1. Amaç · 2. Kanonik klasörler · 3. Önerilen tek komut · 4. Windows araç gereksinimleri · 5. Üretim sırası ve kapılar · 6. Çalışma zamanı arama kuralı · 7. x64 zorunluluğu · 8. AST, MIR ve x64 davranışı  
### LIBRARY_PATCH_INSTALL_TR.md
`uxb/docs/LIBRARY_PATCH_INSTALL_TR.md` · 2026-07-02 · 1 KB  
**uXBasic Kütüphane Sistemi Yamasını Kurma**  
Yama yalnız değişen ve yeni dosyaları içerir. Yine de mevcut `uxb` klasörünü veya en azından aynı adlı dosyaları yedekleyin.  
Bölümler: Yedek · Paket türleri · Doğrulama ve üretim · Statik kontrol · Eski ürünleri kaynak dışına taşıma  
### LIBRARY_ABI10_TR.md
`uxb/docs/LIBRARY_ABI10_TR.md` · 2026-07-02 · 4 KB  
**UXB-C-ABI10 Sözleşmesi**  
İzin verilen dönüş/parametre tokenları:  
Bölümler: 1. Kanonik çağrı · 2. CALL(API) · 3. Wrapper denetimi · 4. Interpreter köprüsü · 5. Pointer tokenı · 6. STRPTR dönüşü · 7. I64/U64 sınırı · 8. Microsoft x64 çağrı kuralı  
### uXBasic Resmî Teknik Kitabı.md
`uxb/docs/uXBasic Resmî Teknik Kitabı.md` · 2026-06-14 · 16 KB  
**uXBasic Resmî Teknik Kitabı — 20 Adımlık Yazım Planı**  
**uXBasic Resmî Teknik Kitabı** **kaynak kod gerçekliğine dayanan, akıcı, öğretici, teknik ve kitap gibi yazılmış tek belge üretme işi** Aşağıdaki 20 adım bizim ana yol haritamızdır. Bugün **1. adımdan başlıyoruz**.  
Bölümler: 1. Adım — Kitabın kimliği ve yazım yasası kurulacak · 2. Adım — Eski PCK belgeleri parçalanacak · 3. Adım — Tekrar eden boş cümleler temizlenecek · 4. Adım — 12.06_1 kaynak yüzeyi çıkarılacak · 5. Adım — Komutlar öğrenme sırasına göre dizilecek · 6. Adım — Her komut için standart anlatım kalıbı kurulacak · 7. Adım — Örnekler testlerden alınacak ama geliştirilecek · 8. Adım — Her önerinin kod karşılığı yazılacak  
### README_TR.md
`uxb/docs/README_TR.md` · 2026-06-12 · 0 KB  
**uXBasic Release Runner Toolkit ZIP**  
Bu zip `uxb` klasörünün altına açılmak için hazırlanmıştır.  
### README_LAST2_BIGINIT_FIX.md
`uxb/docs/README_LAST2_BIGINIT_FIX.md` · 2026-06-12 · 1 KB  
**uXBasic last 2 project pack fix: BIGINIT AST text contract**  
Kalan iki hata ayni kokten geliyor:  
Bölümler: Uygulama  
### uxb_reports7_project_pack_triage.md
`uxb/docs/uxb_reports7_project_pack_triage.md` · 2026-06-11 · 5 KB  
**uXBasic reports7 project pack triage**  
Durum: expected suite 138/138 PASS. Project pack son koşu: 30 total, 20 pass, 10 fail; ayrıca 4 PASS_NEGATIVE_WEAK diagnostic eşleşme zayıf.  
Bölümler: Kaynak marker kontrolü · Hata sınıfları  
### triage.md
`uxb/docs/triage.md` · 2026-06-11 · 6 KB  
**uXBasic Project Pack Triage - reports10 / 20260611_233616**  
Ana expected suite: 138/138 PASS. Project pack: 20/30 PASS.  
Bölümler: pack_02_operators_logic_bit · pack_03_strings_builtins · pack_05_control_flow_if_for · pack_09_class_oop_magic · pack_10_file_io_channels · pack_16_big_extfp_canonical · pack_17_memory_ptr_intrinsics · pack_18_event_thread_pipe_slot  
### README_FIX9_ROOT_STRINGS_NAMESPACE_INCLUDE.md
`uxb/docs/README_FIX9_ROOT_STRINGS_NAMESPACE_INCLUDE.md` · 2026-06-11 · 1 KB  
**uXBasic FIX-9 Root Patch**  
**Otomatik patch. Kopyala-ez degildir.**  
Bölümler: Yontem · Hedeflenen kok sorunlar · Uygulama · Odak testler · Not  
### README_FIX16_FINAL_CONVERGENCE.md
`uxb/docs/README_FIX16_FINAL_CONVERGENCE.md` · 2026-06-11 · 0 KB  
**uXBasic Fix16 Final Convergence**  
Yöntem: **KOPYALA-EZ / FULL FILE REPLACE**. Patch runner değildir.  
Bölümler: İçerik · Bilerek gerçek runtime sayılmayan bölüm  
### README_FIX12_TR.md
`uxb/docs/README_FIX12_TR.md` · 2026-06-11 · 1 KB  
**uXBasic Fix-12 Remaining 16 Full File Replace**  
Yöntem: KOPYALA-EZ / FULL FILE REPLACE. Patch runner değildir.  
### README_FIX10_FULL_FILE_REPLACE.md
`uxb/docs/README_FIX10_FULL_FILE_REPLACE.md` · 2026-06-11 · 1 KB  
**uXBasic FIX10 - FULL FILE REPLACE**  
Yöntem: KOPYALA-EZ / FULL DOSYA DEĞİŞTİRME. Patch runner değildir.  
### FIX11_FULL_RECOVERY_README.md
`uxb/docs/FIX11_FULL_RECOVERY_README.md` · 2026-06-11 · 2 KB  
**uXBasic FIX11 Full Recovery**  
KOPYALA-EZ / FULL FILE REPLACE.  
Bölümler: Yöntem · Hedef kaynak · Değiştirilen tam dosyalar · Kök düzeltmeler · Uygulama · Test  
### codexplan.md
`uxb/docs/codexplan.md` · 2026-06-10 · 22 KB  
**codexplan**  
SENİN GÖREVİN: uXBasic test-onarım mühendisi gibi çalış. Rastgele büyük değişiklik yapma. Önce ortam araçlarını öğren, sonra test runner hatalarını temizle, sonra gerçek compiler hatalarını küçük yamalarla düzelt. Her adımı raporla. Token ve zaman tasarrufu için aynı işi tekrar tekrar yapma.  
### YAMA8_UCRT64_DLL_BUILD_FIX_NOTU.md
`uxb/docs/YAMA8_UCRT64_DLL_BUILD_FIX_NOTU.md` · 2026-06-10 · 0 KB  
**Yama 8 UCRT64 DLL build fix**  
Bu yama `native\uxb_runtime\build_runtime_dll.bat` dosyasını sade ASCII batch olarak yeniler.  
### YAMA8_TOOLCHAIN_DLL_FIX_NOTU.md
`uxb/docs/YAMA8_TOOLCHAIN_DLL_FIX_NOTU.md` · 2026-06-10 · 1 KB  
**Yama 8 toolchain / DLL üretim düzeltmesi**  
Bu yama yeni dil özelliği eklemez. Amaç runtime DLL üretimindeki araç zinciri karışmasını kapatmak ve test/runner altyapısını güvenilir hale getirmektir.  
Bölümler: Çözülen hata · Önerilen komutlar · Araçlar  
### YAMA8_TBB_LINK_FIX_NOTU.md
`uxb/docs/YAMA8_TBB_LINK_FIX_NOTU.md` · 2026-06-10 · 0 KB  
**Yama 8 TBB Link Fix**  
Durum: std backend: PASS libuv backend: PASS TBB backend: link hatasi verdi: cannot find -ltbb  
### YAMA7_1_ASAMA8_ARAC_TEST_BACKEND_NOTU.md
`uxb/docs/YAMA7_1_ASAMA8_ARAC_TEST_BACKEND_NOTU.md` · 2026-06-10 · 1 KB  
**Yama 7.1 / Aşama 8 hazırlık notu**  
Bu paket yeni dil özelliği eklemez. Amaç:  
Bölümler: Değişen / eklenen dosyalar · Ana kabul komutları · Tüm kaynak testleri · libuv gerçek derleme · oneTBB gerçek derleme · Ek araç runnerları  
### YAMA3_SLOT_TABLO_NOTU.md
`uxb/docs/YAMA3_SLOT_TABLO_NOTU.md` · 2026-06-07 · 1 KB  
**Yama 3 — SLOT ... END SLOT 0..255 görev/bağlama tablosu**  
Bu yama PCK kararına göre `SLOT ... END SLOT` yapısını çalışma bloğu olmaktan çıkarıp 0..255 arası görev/bağlama tablosu olarak yerleştirir.  
### YAMA2_POSTFIX_TASK_TEST_RUNNER_NOTU.md
`uxb/docs/YAMA2_POSTFIX_TASK_TEST_RUNNER_NOTU.md` · 2026-06-07 · 0 KB  
**Yama 2 Postfix — task test runner/checker düzeltmesi**  
Bu paket Yama 2 çekirdek kodunu değiştirmez.  
### hata_merkezi_ve_raporlama_politikasi_20260606.md
`uxb/docs/hata_merkezi_ve_raporlama_politikasi_20260606.md` · 2026-06-06 · 2 KB  
**uXBasic hata merkezi ve raporlama politikası**  
Bu belge test/release-candidate aşamasında geçerli çıktı politikasını özetler.  
Bölümler: 1. Dosya silme yoktur · 2. uXBasic compiler resmi çıktı kökü · 3. Hata merkezi · 4. Python araçları · 5. dist ve reports/control/current politikası  
### build_fix_extfp_memory_exec_20260606.txt
`uxb/docs/build_fix_extfp_memory_exec_20260606.txt` · 2026-06-06 · 0 KB  
**build_fix_extfp_memory_exec_20260606**  
UXB build fix - extfp runtime ve memory_exec include sirasi  
### UXB_build_run_wrapper_hook_kullanim_kilavuzu_20260606.md
`uxb/docs/UXB_build_run_wrapper_hook_kullanim_kilavuzu_20260606.md` · 2026-06-06 · 8 KB  
**uXBasic Build / Run / Wrapper / Hook Kullanım Kılavuzu**  
Bu belge, ana klasörde bulunan batch dosyalarının nasıl çalıştığını ve `compiler/wrappers` ile `compiler/hooks` klasörlerinin ne işe yaradığını açıklar.  
Bölümler: 1. Klasör Yerleşimi · 2. Build Dosyaları · 3. Çalıştırma Dosyaları · 4. Baseline ve VSCode Dosyaları · 5. `compiler/wrappers` Klasörü Ne İşe Yarar? · 6. `compiler/hooks` Klasörü Ne İşe Yarar? · 7. Önerilen Günlük Kullanım Sırası · 8. Hangi Dosya Ne Zaman Kullanılır?  
Aynı içerik: `uxb/docs/uxbasic kitap/UXB_build_run_wrapper_hook_kullanim_kilavuzu_20260606.md`  
### COMPILEFIX2_NOTU.md
`uxb/docs/COMPILEFIX2_NOTU.md` · 2026-06-06 · 1 KB  
**uXBasic compilefix2 notu**  
Bu paket, ust dizinden calistirilan `build_64.bat` sonrasi gorunen ilk FreeBASIC derleme hatalarini hedefler.  
Bölümler: Hedeflenen hatalar · Kurulum · Not  
### BUILD64_PATHFIX_NOTU.md
`uxb/docs/BUILD64_PATHFIX_NOTU.md` · 2026-06-06 · 1 KB  
**build_64 pathfix notu**  
Derleme su hatayla durdu:  
Bölümler: Hata · Sebep · Duzeltme · Paket ne yapar? · Beklenen sonraki hata  
### section9_10_json_artifact_validation_kapanis_raporu_20260605.txt
`uxb/docs/section9_10_json_artifact_validation_kapanis_raporu_20260605.txt` · 2026-06-05 · 4 KB  
**section9_10_json_artifact_validation_kapanis_raporu_20260605**  
uXBasic Section 9-10 JSON / Artifact Standardi ve Validasyon Kapilari Kapanis Raporu Tarih: 2026-06-05  
### section7_1_2_3_kismi_kapanis_raporu_20260605.txt
`uxb/docs/section7_1_2_3_kismi_kapanis_raporu_20260605.txt` · 2026-06-05 · 1 KB  
**section7_1_2_3_kismi_kapanis_raporu_20260605**  
uXBasic Section 7 kismi kapanis raporu - 2026-06-05  
Aynı içerik: `uxb/docs/docs/section7_1_2_3_kismi_kapanis_raporu_20260605.txt`  
### powershell komurlar.md
`uxb/docs/powershell komurlar.md` · 2026-05-31 · 0 KB  
**powershell komurlar**  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/sonrakifaz.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/sonrakifaz.md`  
### KEYWORD_LAYER_MATRIX_POLICY.md
`uxb/docs/KEYWORD_LAYER_MATRIX_POLICY.md` · 2026-05-29 · 1 KB  
**Keyword Layer Matrix Policy**  
Bu dokuman keyword/layer matrisi icin mimari karar politikasini tanimlar.  
Bölümler: Amaç · Canonical Karar Statuleri · Uretim Modeli · Gate  
### WASM_PUBLISH_RELEASE_NOTLARI.md
`uxb/docs/WASM_PUBLISH_RELEASE_NOTLARI.md` · 2026-05-25 · 0 KB  
**UXBc WASM Yayin Deposu Notlari**  
Bu dokuman, yayin adresi olarak `https://github.com/metedinler/UxBasiC_Wasm` kullanimini tanimlar.  
Bölümler: Depo rolu · Release kapsami · Release uretim komutu · Not  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/WASM_PUBLISH_RELEASE_NOTLARI.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/WASM_PUBLISH_RELEASE_NOTLARI.md`  
### UXTENSOR_ROADMAP.md
`uxb/docs/UXTENSOR_ROADMAP.md` · 2026-05-25 · 0 KB  
**uxtensor roadmap toward uxai**  
Current package:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXTENSOR_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXTENSOR_ROADMAP.md`  
### UXTENSOR_OPENBLAS_MODULE.md
`uxb/docs/UXTENSOR_OPENBLAS_MODULE.md` · 2026-05-25 · 1 KB  
**UXTENSOR — uXBasic Tensor Module**  
`uxtensor` is the ND tensor layer on the path toward `uxaimath` and `uxai`. It does not add new uXBasic keywords. It uses:  
Bölümler: External dependency strategy · Install / fetch dependencies · Build · Smoke test · Function families · Honest boundary  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXTENSOR_OPENBLAS_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXTENSOR_OPENBLAS_MODULE.md`  
### UXSTATS_STANDARD_MODULE.md
`uxb/docs/UXSTATS_STANDARD_MODULE.md` · 2026-05-25 · 2 KB  
**uXBasic Standard Statistics Module — uxstats**  
Bu paket, uXBasic için yeni keyword eklemeden çalışan standart istatistik modülü örneğidir.  
Bölümler: Mimari · Eklenen dosyalar · Kurulum · BASIC kullanımı · Fonksiyonlar · Neden handle-backed vector? · Raw pointer API  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXSTATS_STANDARD_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXSTATS_STANDARD_MODULE.md`  
### UXSTATS2_ADVANCED_MODULE.md
`uxb/docs/UXSTATS2_ADVANCED_MODULE.md` · 2026-05-25 · 1 KB  
**uXBasic Advanced Statistics Module 2**  
Bu modül `uxstats.bas` dosyasını bozmaz. İleri hipotez testleri ve model tanıları ayrı bir katman olarak gelir:  
Bölümler: Kapsam · Dürüst sınır · Build / smoke  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXSTATS2_ADVANCED_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXSTATS2_ADVANCED_MODULE.md`  
### UXONNX_ROADMAP.md
`uxb/docs/UXONNX_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXONNX roadmap**  
CPU F32 single-input/single-output inference. Done in this package. Multi-input/multi-output inference. I64 / F64 / string tensor support. Dynamic shape helper functions. DirectML execution provider package for Windows. CUDA execution provider package for NVIDIA systems. Model metadata, operator list and IO schema e...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX_ROADMAP.md`  
### UXONNX_MODULE.md
`uxb/docs/UXONNX_MODULE.md` · 2026-05-25 · 1 KB  
**UXONNX — ONNX Runtime wrapper for uXBasic**  
`uxonnx` lets uXBasic load ONNX models and run inference through `onnxruntime.dll`.  
Bölümler: Design · Dependency download · Build and smoke test · Minimal uXBasic usage · Scope  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX_MODULE.md`  
### UXONNX2_ROADMAP.md
`uxb/docs/UXONNX2_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXONNX2 Roadmap**  
Sequence/map output desteği. Dynamic shape helper: -1 dim için runtime reshape. Tokenizer wrapper: HuggingFace tokenizer JSON / sentencepiece. Image preprocessing: resize, normalize, CHW/NHWC dönüştürme. DirectML/CUDA paket ayrımı ve otomatik provider registry. I/O binding ve pinned memory.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX2_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX2_ROADMAP.md`  
### UXONNX2_ADVANCED_RUNTIME_MODULE.md
`uxb/docs/UXONNX2_ADVANCED_RUNTIME_MODULE.md` · 2026-05-25 · 1 KB  
**UXONNX2 Advanced Runtime Module**  
Amaç: uXBasic içinde hazır ONNX modellerini daha esnek ve güvenli çalıştırmak.  
Bölümler: Temel farklar · Kurulum · uXBasic kullanım · Dürüst sınır  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX2_ADVANCED_RUNTIME_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXONNX2_ADVANCED_RUNTIME_MODULE.md`  
### UXNN_ROADMAP.md
`uxb/docs/UXNN_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXNN Roadmap**  
Dense network and MSE/SGD training — included in this package. Mini-batch training and momentum/Adam. Classification helpers and cross-entropy. Save/load model format. Dataset bridge from uxdataframe. ONNX Runtime inference wrapper. Convolution/recurrent layers.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN_ROADMAP.md`  
### UXNN_MODULE.md
`uxb/docs/UXNN_MODULE.md` · 2026-05-25 · 0 KB  
**UXNN Neural Network Module**  
`uxnn` is the first neural-network layer on top of the previous `uxmathcore`, `uxtensor`, `uxmatrix`, and `uxaimath` packages.  
Bölümler: Core concepts · Dependency policy · Limitations  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN_MODULE.md`  
### UXNN3_ROADMAP.md
`uxb/docs/UXNN3_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXNN3 Roadmap**  
Next steps:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN3_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN3_ROADMAP.md`  
### UXNN3_DATASET_TRAINING_MODULE.md
`uxb/docs/UXNN3_DATASET_TRAINING_MODULE.md` · 2026-05-25 · 1 KB  
**UXNN3 Dataset-Aware Training Module**  
`uxnn3` is the high-level dataset-aware training bridge in the uXBasic AI stack. It does not introduce new uXBasic keywords. It is used through:  
Bölümler: Position in the AI stack · Features · Build · Smoke test · Honest boundary  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN3_DATASET_TRAINING_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN3_DATASET_TRAINING_MODULE.md`  
### UXNN2_TRAINING_MODULE.md
`uxb/docs/UXNN2_TRAINING_MODULE.md` · 2026-05-25 · 0 KB  
**UXNN2 Training / Optimizer Module**  
`uxnn2` is the second neural-network package for uXBasic. It focuses on training, optimizers, save/load and sample-array training.  
Bölümler: Scope · Why pure C? · Build  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN2_TRAINING_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN2_TRAINING_MODULE.md`  
### UXNN2_ROADMAP.md
`uxb/docs/UXNN2_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXNN2 Roadmap**  
Next packages:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN2_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXNN2_ROADMAP.md`  
### UXMATRIX_ROADMAP.md
`uxb/docs/UXMATRIX_ROADMAP.md` · 2026-05-25 · 0 KB  
**uxmatrix roadmap**  
`uxmatrix` is the F64 dense matrix layer, backed by OpenBLAS/LAPACK when available.  
Bölümler: Current package · Next AI path · External library principle  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATRIX_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATRIX_ROADMAP.md`  
### UXMATRIX_OPENBLAS_MODULE.md
`uxb/docs/UXMATRIX_OPENBLAS_MODULE.md` · 2026-05-25 · 1 KB  
**uxmatrix — OpenBLAS/LAPACK based matrix module for uXBasic**  
This package is on the path toward `uxaimath` and `uxai`. Neural networks, regression, PCA, decomposition and future tensor tools should use this module instead of re-implementing dense linear algebra in BASIC.  
Bölümler: Principle · MSYS2 UCRT64 dependencies · Build · Smoke test · Main functions · Boundary  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATRIX_OPENBLAS_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATRIX_OPENBLAS_MODULE.md`  
### UXMATH_CORE_MODULE.md
`uxb/docs/UXMATH_CORE_MODULE.md` · 2026-05-25 · 1 KB  
**UXMATH Core Module — Prompt 1**  
Bu paket, gelecekteki `uxai` yapay zekâ eklentisinin alt matematik çekirdeğidir. Yeni uXBasic keyword eklemez. Mevcut `.bas INCLUDE + CALL(DLL)` sarmalayıcı modelini kullanır.  
Bölümler: Dosyalar · Sağlanan çekirdekler · Kullanım · Build / smoke · Dürüst sınır  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATH_CORE_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATH_CORE_MODULE.md`  
### UXMATHCORE_1A_MODULE.md
`uxb/docs/UXMATHCORE_1A_MODULE.md` · 2026-05-25 · 1 KB  
**UXMATHCORE 1A — corrected math core**  
`uxmathcore` is a low-level numeric data container and vector primitive layer for uXBasic extension packages.  
Bölümler: Purpose · Core ideas · Removed from uxmath boundary · Files  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATHCORE_1A_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXMATHCORE_1A_MODULE.md`  
### UXLLAMA_CPU_MODULE.md
`uxb/docs/UXLLAMA_CPU_MODULE.md` · 2026-05-25 · 1 KB  
**UXLLAMA CPU Text Completion Module**  
`uxllama` is the low-resource first layer of local LLM support for uXBasic.  
Bölümler: Why CLI bridge first? · Low-resource policy · Build dependencies · Build wrapper DLL · Build llama.cpp CPU CLI · Smoke test  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXLLAMA_CPU_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXLLAMA_CPU_MODULE.md`  
### UXLLAMAX_ROADMAP.md
`uxb/docs/UXLLAMAX_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXLLAMAX Roadmap**  
`uxllamax` is separate from `uxllama` to prevent library trash.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXLLAMAX_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXLLAMAX_ROADMAP.md`  
### UXGRAPH_ROADMAP.md
`uxb/docs/UXGRAPH_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXGRAPH roadmap**  
This is the second external-library style package after `uxcollections`.  
Bölümler: Package order · Rule for all future packages  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXGRAPH_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXGRAPH_ROADMAP.md`  
### UXGRAPH_IGRAPH_MODULE.md
`uxb/docs/UXGRAPH_IGRAPH_MODULE.md` · 2026-05-25 · 1 KB  
**UXGRAPH — igraph-backed graph/network library for uXBasic**  
This library follows the project rule:  
Bölümler: Backend · Install dependencies · Build · uXBasic usage · Exposed operations · Next expansion  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXGRAPH_IGRAPH_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXGRAPH_IGRAPH_MODULE.md`  
### UXDATASET_ROADMAP.md
`uxb/docs/UXDATASET_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXDATASET roadmap**  
Current package: numeric dataset CSV bridge split/shuffle/scaler/batch loader  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATASET_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATASET_ROADMAP.md`  
### UXDATASET_MODULE.md
`uxb/docs/UXDATASET_MODULE.md` · 2026-05-25 · 0 KB  
**UXDATASET module**  
`uxdataset` is the AI data preparation layer between CSV/raw arrays and `uxnn2` training.  
Bölümler: Functions · Dependency policy · Test  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATASET_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATASET_MODULE.md`  
### UXDATAFRAME_ROADMAP.md
`uxb/docs/UXDATAFRAME_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXDATAFRAME Roadmap**  
DuckDB C API wrapper: done in this module. CSV/Parquet/SQL table handles: done. Numeric matrix extraction: done. Arrow C Data bridge: next. Direct uxtensor zero-copy bridge: next. Direct uxdataset conversion: next. Data cleaning helpers: later. Categorical encoder/one-hot encoder: later.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATAFRAME_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATAFRAME_ROADMAP.md`  
### UXDATAFRAME_DUCKDB_MODULE.md
`uxb/docs/UXDATAFRAME_DUCKDB_MODULE.md` · 2026-05-25 · 1 KB  
**UXDATAFRAME — DuckDB-backed DataFrame module**  
`uxdataframe` is the table/dataframe layer in the uXBasic AI/data path. It does not add new uXBasic keywords. It exposes a `.bas` include wrapper over `uxdataframe.dll`, and the DLL dynamically loads `duckdb.dll`.  
Bölümler: Dependency strategy · Files · Install dependencies · Build and test · uXBasic example · Roadmap  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATAFRAME_DUCKDB_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXDATAFRAME_DUCKDB_MODULE.md`  
### UXCOLLECTIONS_ROADMAP.md
`uxb/docs/UXCOLLECTIONS_ROADMAP.md` · 2026-05-25 · 0 KB  
**Collection roadmap**  
Decision:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXCOLLECTIONS_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXCOLLECTIONS_ROADMAP.md`  
### UXCOLLECTIONS_GLIB_MODULE.md
`uxb/docs/UXCOLLECTIONS_GLIB_MODULE.md` · 2026-05-25 · 0 KB  
**uxcollections — GLib-backed collections wrapper**  
This module does not add new uXBasic keywords. It uses:  
Bölümler: MSYS2 dependency · Included in this module · Not included here  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXCOLLECTIONS_GLIB_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXCOLLECTIONS_GLIB_MODULE.md`  
### UXBc_KOD_GERCEKLIGI_VE_KONSOLIDASYON_RAPORU.md
`uxb/docs/UXBc_KOD_GERCEKLIGI_VE_KONSOLIDASYON_RAPORU.md` · 2026-05-25 · 9 KB  
**UXBc(yeni2) Kod Gerçekliği ve Konsolidasyon Raporu**  
Tarih: 2026-05-25 Kaynak zip: `UXBc(yeni2).zip` Konsolidasyon çıktısı: `UXBc_konsolide_tek_kaynak.zip`  
Bölümler: 1. Kısa hüküm · 2. Kaynak klasörler gerçekten plana göre işlendi mi? · 3. Asıl sorun: dosyalar yerinde mi? · 4. Klasörlerin amacı · 5. Komut / keyword durumu · 6. F80/F128/BIGF/BIGD/BALL durumu · 7. Mimari yakınlık değerlendirmesi · 8. Konsolidasyon kararı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBc_KOD_GERCEKLIGI_VE_KONSOLIDASYON_RAPORU.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXBc_KOD_GERCEKLIGI_VE_KONSOLIDASYON_RAPORU.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXBc_KOD_GERCEKLIGI_VE_KONSOLIDASYON_RAPORU.md`  
### UXB_MIMARI_NOTU_BACKENDS_CLI_JSON_I18N.md
`uxb/docs/UXB_MIMARI_NOTU_BACKENDS_CLI_JSON_I18N.md` · 2026-05-25 · 1 KB  
**UXBc Mimari Notu — Backendler, CLI, JSON, I18N**  
Compiler CLI tarafı şu seçimi açık yapabilmeli:  
Bölümler: Ana mimari değişmedi · Native backendler · CLI hedefi · JSON standardı · Dil dosyaları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_MIMARI_NOTU_BACKENDS_CLI_JSON_I18N.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_MIMARI_NOTU_BACKENDS_CLI_JSON_I18N.md`  
### UXB_LIBRARY_IMPORT_POLICY.md
`uxb/docs/UXB_LIBRARY_IMPORT_POLICY.md` · 2026-05-25 · 1 KB  
**UXBc Kütüphane Import Politikası**  
Ek kütüphane zipleri UXBc compiler çekirdeğini kirletmeden sisteme alınır.  
Bölümler: Amaç · Klasör rolleri · Yasak · Çakışma politikası · Header politikası · IDE entegrasyonu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_LIBRARY_IMPORT_POLICY.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_LIBRARY_IMPORT_POLICY.md`  
### UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI_REVIZE.md
`uxb/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI_REVIZE.md` · 2026-05-25 · 0 KB  
**UXBc 7 Ana / 14 Alt Adım Revize Plan**  
x86 codegen unutulmayacak; ama ikincil/legacy backend olarak korunacak. Ana hedefler: x64 AST codegen ve MIR x64 codegen. CLI anahtarlama compiler'ın ana gücüdür; ayrı denetlenecek. JSON çıktıları standartlaştırılacak. Hata mesajları için varsayılan dil Türkçe, ikinci dil İngilizce olacak; dil dosyası dışarıda duracak.  
Bölümler: Ek notlar · Adım 2 kapsamı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI_REVIZE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI_REVIZE.md`  
### UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI.md
`uxb/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI.md` · 2026-05-25 · 2 KB  
**uXBasiC 7 Ana / 14 Alt Adım Bitirme Planı**  
Bu planın amacı: Copilot'un dağılmasını engellemek ve her adımı ölçülebilir yapmak.  
Bölümler: Temel kural · 1. Ana Adım — Dil yüzeyi ve matrix kilidi · 2. Ana Adım — MIR lowering tamamlama · 3. Ana Adım — MIR x64 runtime-backed backend · 4. Ana Adım — TYPE/CLASS/OOP/FFI · 5. Ana Adım — Floating point ve high precision completion · 6. Ana Adım — Coverage gate ve full test runner · 7. Ana Adım — Final merge ve VSCode debugger öncesi IDE  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_7_ANA_14_ALT_ADIM_BITIRME_PLANI.md`  
### UXBASIC_EXTERNAL_LIBRARY_EXPANSION_BEYOND_9.md
`uxb/docs/UXBASIC_EXTERNAL_LIBRARY_EXPANSION_BEYOND_9.md` · 2026-05-25 · 1 KB  
**uXBasic External Library Expansion Beyond The Initial 9**  
Beyond uxllama, uxregex, uxstringx, uxlua, uxprolog, uxos, uxnetcurl, uxrest and uxpreprocess, useful library families are:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXBASIC_EXTERNAL_LIBRARY_EXPANSION_BEYOND_9.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXBASIC_EXTERNAL_LIBRARY_EXPANSION_BEYOND_9.md`  
### UXAI_4_PROMPT_ROADMAP.md
`uxb/docs/UXAI_4_PROMPT_ROADMAP.md` · 2026-05-25 · 1 KB  
**UXAI + UXMATH 4 Prompt Roadmap**  
Bu pakette yapıldı.  
Bölümler: Prompt 1 — UXMATH Core · Prompt 2 — UXAI Inference Core · Prompt 3 — Training / Optimizer / Loss · Prompt 4 — Integration / Examples / Release Gate  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAI_4_PROMPT_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAI_4_PROMPT_ROADMAP.md`  
### UXAIMATH_ROADMAP.md
`uxb/docs/UXAIMATH_ROADMAP.md` · 2026-05-25 · 0 KB  
**UXAIMATH Roadmap**  
Done in this package: activation functions pointer/tensor in-place helpers softmax losses and loss gradients initializers clipping SGD/momentum primitives dense forward helpers  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAIMATH_ROADMAP.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAIMATH_ROADMAP.md`  
### UXAIMATH_MODULE.md
`uxb/docs/UXAIMATH_MODULE.md` · 2026-05-25 · 0 KB  
**UXAIMATH — AI Math Layer**  
`uxaimath` is the AI-specific math layer above `uxtensor` and `uxmatrix`. It must not duplicate ordinary scalar BASIC math functions just to rename them. It provides AI-oriented activations, losses, initializers, gradients, metrics and dense forward helpers.  
Bölümler: Build · Smoke · Layer position  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAIMATH_MODULE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXAIMATH_MODULE.md`  
### STEP7_FINAL_MERGE_AND_IDE_CONTRACT.md
`uxb/docs/STEP7_FINAL_MERGE_AND_IDE_CONTRACT.md` · 2026-05-25 · 1 KB  
**UXBc Adım 7 Contract — Final Merge + VSCode Debugger Öncesi IDE**  
Bu adımın kapsamı:  
Bölümler: Kapsam · Ana klasör politikası · Final merge ne yapar? · IDE command contract · Kabul şartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP7_FINAL_MERGE_AND_IDE_CONTRACT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP7_FINAL_MERGE_AND_IDE_CONTRACT.md`  
### STEP6_COVERAGE_RELEASE_GATE_CONTRACT.md
`uxb/docs/STEP6_COVERAGE_RELEASE_GATE_CONTRACT.md` · 2026-05-25 · 1 KB  
**UXBc Adım 6 Contract — Coverage Gate + Full Test Runner**  
Adım 6'nın amacı yeni dil özelliği eklemek değildir. Amaç, mevcut compiler katmanlarının durumunu ölçmek, testleri matrix statülerine bağlamak ve kırılan katmanı açıkça raporlamaktır.  
Bölümler: Amaç · Ana kavramlar · Zorunlu kurallar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP6_COVERAGE_RELEASE_GATE_CONTRACT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP6_COVERAGE_RELEASE_GATE_CONTRACT.md`  
### STEP5_FP_COMPLETION_CONTRACT.md
`uxb/docs/STEP5_FP_COMPLETION_CONTRACT.md` · 2026-05-25 · 1 KB  
**UXBc Adım 5 Contract — Floating Point Completion**  
F80/F128/BIGF/BIGD/BALL tiplerini compiler içinde tek karar sistemine bağlamak.  
Bölümler: Amaç · Tip aileleri · Temel kural · Diagnostic kuralları · Promotion  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP5_FP_COMPLETION_CONTRACT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP5_FP_COMPLETION_CONTRACT.md`  
### STEP4_TYPE_CLASS_FFI_BACKEND_CONTRACT.md
`uxb/docs/STEP4_TYPE_CLASS_FFI_BACKEND_CONTRACT.md` · 2026-05-25 · 1 KB  
**UXBc Adım 4 Contract — TYPE / CLASS / FFI**  
TYPE, CLASS ve FFI sistemlerini MIR/x64 backend tarafında tek sözleşmeye bağlamak.  
Bölümler: Amaç · Katman sorumlulukları · Diagnostic ilkeleri · İlk gerçek kapsam · Ertelenen ama saklanmayacak kapsam  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP4_TYPE_CLASS_FFI_BACKEND_CONTRACT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STEP4_TYPE_CLASS_FFI_BACKEND_CONTRACT.md`  
### STAGE4_SOURCE_ARTIFACT_POLICY.md
`uxb/docs/STAGE4_SOURCE_ARTIFACT_POLICY.md` · 2026-05-25 · 0 KB  
**Stage-4 Source/Test/Artifact Policy**  
`uxb/src` kanonik kaynak ağacıdır. Root `tests/` kanonik test ağacı olacak şekilde düzenleme yapılır. `--apply` olmadan hiçbir dosya taşınmaz.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STAGE4_SOURCE_ARTIFACT_POLICY.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/STAGE4_SOURCE_ARTIFACT_POLICY.md`  
### PROMPT0_BASELINE_README.md
`uxb/docs/PROMPT0_BASELINE_README.md` · 2026-05-25 · 1 KB  
**Prompt 0 — UXBc Baseline Kilitleme**  
Bu paket yeni özellik eklemez. Amaç mevcut sistemi analiz etmek ve raporlamaktır.  
Bölümler: Çalıştırma · Çıktılar · Ne kontrol eder? · Durum sınıfları · Bana göndermen gerekenler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/PROMPT0_BASELINE_README.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/PROMPT0_BASELINE_README.md`  
### PLAN_PARCA4_PROGRESS.md
`uxb/docs/PLAN_PARCA4_PROGRESS.md` · 2026-05-25 · 1 KB  
**Plan Parca4/Parca4.5 Ilerleme**  
Ana kaynak agaci: temizlendi ve tek yapida tutuluyor. Stage/artik dosyalari: stage2bak/stage3bak temizlendi. Patch note artigi: arsive tasindi. Parca4 audit araci: mevcut ve calisiyor. Parca4.5 keyword matrix araci: mevcut ve calisiyor.  
Bölümler: Durum Ozeti (2026-05-25) · Kanit Dosyalari · Kalan Isler · Not  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/PLAN_PARCA4_PROGRESS.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/PLAN_PARCA4_PROGRESS.md`  
### MIR_X64_PROMPT3_EXPANSION_NOTES.md
`uxb/docs/MIR_X64_PROMPT3_EXPANSION_NOTES.md` · 2026-05-25 · 0 KB  
**MIR x64 Prompt-3 Expansion Notes**  
Bu yama, temiz UXBc paketinin üzerine önce F80/F128 external FP codegen yamasını korur, sonra MIR x64 emitter kapsamını büyütür.  
Bölümler: Artık desteklenen MIR x64 çekirdeği · Bilerek diagnostic kalanlar · Neden 192 keyword tamamlandı denmedi?  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_PROMPT3_EXPANSION_NOTES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_PROMPT3_EXPANSION_NOTES.md`  
### MIR_X64_COMPLETION_MODULES.md
`uxb/docs/MIR_X64_COMPLETION_MODULES.md` · 2026-05-25 · 0 KB  
**MIR x64 completion modules**  
This patch extends the native MIR x64 backend by adding focused modules instead of hiding missing work behind AST fallback.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_COMPLETION_MODULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_COMPLETION_MODULES.md`  
### MIR_X64_ALL_KEYWORD_SURFACE_COMPLETION.md
`uxb/docs/MIR_X64_ALL_KEYWORD_SURFACE_COMPLETION.md` · 2026-05-25 · 1 KB  
**MIR x64 Lexer/Parser Keyword Surface Completion**  
Bu yama `192 keyword sabittir` varsayımını kaldırır. Keyword sayısı her zaman `uxb/src/parser/lexer/lexer_keyword_table.fbs` içinden otomatik çıkarılır. Bu paket hazırlanırken çıkarılan sayı: **197**.  
Bölümler: Eklenen dosyalar · Prensip · Çalıştırma · Dürüst sınır  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_ALL_KEYWORD_SURFACE_COMPLETION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/MIR_X64_ALL_KEYWORD_SURFACE_COMPLETION.md`  
### HOOK_TRACE_STAGE3.md
`uxb/docs/HOOK_TRACE_STAGE3.md` · 2026-05-25 · 1 KB  
**uXBasiC Stage-3 Hook / Trace Sistemi**  
Bu hamle compiler davranışını değiştirmez. Ama her ana katmanın çalışmasını JSON olarak izlenebilir hale getirir.  
Bölümler: Yeni CLI seçenekleri · Üretilen dosyalar · İzlenen katmanlar · Neden önemli?  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/HOOK_TRACE_STAGE3.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/HOOK_TRACE_STAGE3.md`  
### FP_EXTENSION_ROADMAP_AFTER_STAGE4.md
`uxb/docs/FP_EXTENSION_ROADMAP_AFTER_STAGE4.md` · 2026-05-25 · 3 KB  
**Stage-4 Sonrası Floating Point Genişletme Roadmap'i**  
Bu belge Stage-4 workspace temizliğinden sonra uygulanacak floating point planını sabitler.  
Bölümler: Ana karar · Syntax kararı · FP-1: External FP Policy Katmanı · FP-2: F80 External Runtime Proof · FP-3: F80 Codegen Entegrasyonu · FP-4: F128 Fixed Runtime · FP-5: BIGF / BIGD / Promotion Matrix · BALL ileri aşama  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/FP_EXTENSION_ROADMAP_AFTER_STAGE4.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/FP_EXTENSION_ROADMAP_AFTER_STAGE4.md`  
### FP_EXTENSION_IMPLEMENTATION_PLAN.md
`uxb/docs/FP_EXTENSION_IMPLEMENTATION_PLAN.md` · 2026-05-25 · 0 KB  
**uXBasiC Floating Point Extension Implementation Plan**  
FP-1: `extfp_type_policy.fbs`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/FP_EXTENSION_IMPLEMENTATION_PLAN.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/FP_EXTENSION_IMPLEMENTATION_PLAN.md`  
### EXTFP_PATCH_APPLIED_SUMMARY.md
`uxb/docs/EXTFP_PATCH_APPLIED_SUMMARY.md` · 2026-05-25 · 1 KB  
**EXTFP F80/F128 codegen patch summary**  
Applied intent:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/EXTFP_PATCH_APPLIED_SUMMARY.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/EXTFP_PATCH_APPLIED_SUMMARY.md`  
### EXTFP_CODEGEN_COMPLETION_NOTES.md
`uxb/docs/EXTFP_CODEGEN_COMPLETION_NOTES.md` · 2026-05-25 · 0 KB  
**F80/F128 external FP codegen completion notes**  
This patch changes the x64 AST codegen policy for F80/F128:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/EXTFP_CODEGEN_COMPLETION_NOTES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/EXTFP_CODEGEN_COMPLETION_NOTES.md`  
### COPILOT_STEP7_VSCODE_BUILD_RUN_TEST_DASHBOARD.md
`uxb/docs/COPILOT_STEP7_VSCODE_BUILD_RUN_TEST_DASHBOARD.md` · 2026-05-25 · 3 KB  
**Copilot Adım 7 Görevi — VSCode Build/Run/Test/Dashboard**  
Copilot, bu görevde gerçek debugger yazmayacaksın. Debugger bundan sonraki ayrı iştir.  
Bölümler: Önce çalıştır · Kesin kurallar · Bu patch ile gelen yardımcı dosyalar · Copilot uygulama sırası · Kabul şartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP7_VSCODE_BUILD_RUN_TEST_DASHBOARD.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP7_VSCODE_BUILD_RUN_TEST_DASHBOARD.md`  
### COPILOT_STEP7B_LIBRARY_IMPORT_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP7B_LIBRARY_IMPORT_IMPLEMENTATION.md` · 2026-05-25 · 1 KB  
**Copilot Step7B Görevi — Kütüphane Import Sistemi**  
Copilot, bu görevde compiler çekirdeğini değiştirmeden ekli kütüphane paketlerini UXBc sistemine bağlayacaksın.  
Bölümler: Önce çalıştır · Kurallar · Copilot'un dolduracağı yerler · Kabul şartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP7B_LIBRARY_IMPORT_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP7B_LIBRARY_IMPORT_IMPLEMENTATION.md`  
### COPILOT_STEP6_TEST_MATRIX_BINDING_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP6_TEST_MATRIX_BINDING_IMPLEMENTATION.md` · 2026-05-25 · 3 KB  
**Copilot Adım 6 Görevi — Test Matrix Binding + Broken Layer Reporting**  
Copilot, bu görevde yeni compiler özelliği yazmayacaksın. Test ve coverage sistemini tamamlayacaksın.  
Bölümler: Önce çalıştır · Senin görevin · Beklenen manifest formatı · Expected status kuralları · Broken layer karar kuralları · Önceki adım açıklarını kapatma · Kabul şartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP6_TEST_MATRIX_BINDING_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP6_TEST_MATRIX_BINDING_IMPLEMENTATION.md`  
### COPILOT_STEP5_FP_COMPLETION_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP5_FP_COMPLETION_IMPLEMENTATION.md` · 2026-05-25 · 5 KB  
**Copilot Adım 5 Görevi — Floating Point Completion**  
Copilot, bu görevde F80/F128/BIGF/BIGD/BALL hattını tamamlayacaksın.  
Bölümler: Önce oku · Çok önemli önceki kodgen farkı · Kesin kurallar · Bu patch ile gelen yeni dosyalar · Include zinciri · Parser / semantic / MIR lowering · MIR opcode önerisi · MIR x64 emit  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP5_FP_COMPLETION_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP5_FP_COMPLETION_IMPLEMENTATION.md`  
### COPILOT_STEP4_TYPE_CLASS_FFI_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP4_TYPE_CLASS_FFI_IMPLEMENTATION.md` · 2026-05-25 · 5 KB  
**Copilot Adım 4 Görevi — TYPE / CLASS / FFI Gerçek Backend Bağlantısı**  
Copilot, bu görevde **TYPE / CLASS / FFI** hattını gerçek backend sözleşmesine bağlayacaksın.  
Bölümler: Önce oku · Kesin kurallar · Bu patch ile gelen yeni contract dosyaları · Include zinciri · CLI dil seçimi · Katman bazlı log · TYPE field backend · CLASS / METHOD backend  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP4_TYPE_CLASS_FFI_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP4_TYPE_CLASS_FFI_IMPLEMENTATION.md`  
### COPILOT_STEP4_MIR_LOWERING_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP4_MIR_LOWERING_IMPLEMENTATION.md` · 2026-05-25 · 1 KB  
**Copilot Step 4 — MIR Lowering Implementation Görevi**  
Copilot, önce şu komutu çalıştır:  
Bölümler: Kesin görev · Kurallar · CLI dikkat · Hata dili notu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP4_MIR_LOWERING_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP4_MIR_LOWERING_IMPLEMENTATION.md`  
### COPILOT_STEP3_RUNTIME_BACKED_MIR_X64_IMPLEMENTATION.md
`uxb/docs/COPILOT_STEP3_RUNTIME_BACKED_MIR_X64_IMPLEMENTATION.md` · 2026-05-25 · 4 KB  
**Copilot Adım 3 Görevi — Runtime-backed MIR x64**  
Copilot, bu görevde yeni mimari icat etmeyeceksin. Mevcut UXBc mimarisine eklenecek modülleri bağlayacaksın.  
Bölümler: Önce zorunlu oku · Kesin kurallar · Bu patch ile gelen yeni dosyalar · Include zinciri · Runtime symbol sözleşmesi · Test komutları · Kabul şartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP3_RUNTIME_BACKED_MIR_X64_IMPLEMENTATION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP3_RUNTIME_BACKED_MIR_X64_IMPLEMENTATION.md`  
### COPILOT_STEP2_MIR_LOWERING_GOREVI.md
`uxb/docs/COPILOT_STEP2_MIR_LOWERING_GOREVI.md` · 2026-05-25 · 1 KB  
**Copilot Alt Adım 2 — MIR Lowering Eksiklerini Kapat**  
Copilot, önce şunu çalıştır:  
Bölümler: Emirler · Test  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP2_MIR_LOWERING_GOREVI.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_STEP2_MIR_LOWERING_GOREVI.md`  
### COPILOT_MANDATORY_UXBASIC_PLAN.md
`uxb/docs/COPILOT_MANDATORY_UXBASIC_PLAN.md` · 2026-05-25 · 1 KB  
**uXBasiC Mandatory Development Plan**  
`uxb/src` kanonik compiler kaynagidir. Testler ideal olarak root `tests/` altinda tutulacaktir; gecis tamamlanana kadar mevcut `uxb/tests` korunur.  
Bölümler: Canonical source · JSON compatibility · Completed stages · Missing stages · Strict rules  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_MANDATORY_UXBASIC_PLAN.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/COPILOT_MANDATORY_UXBASIC_PLAN.md`  
### BROWSER_TARGET_MATRIX_COVERAGE_REPORT.md
`uxb/docs/BROWSER_TARGET_MATRIX_COVERAGE_REPORT.md` · 2026-05-25 · 1 KB  
**Browser Target Matrix Coverage Report**  
Language surface rows: 1122 Keyword rows: 197  
Bölümler: Language categories · JS policy counts · WASM policy counts · Karar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MATRIX_COVERAGE_REPORT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MATRIX_COVERAGE_REPORT.md`  
### BROWSER_TARGET_MATRIX_COMPLETE_NOTES.md
`uxb/docs/BROWSER_TARGET_MATRIX_COMPLETE_NOTES.md` · 2026-05-25 · 2 KB  
**uXBasic JS/WASM Matrix-Complete Browser Target Patch**  
Bu paket önceki JS/WASM MVP iskeletini dil yüzeyi ve anahtar kelime matrislerine göre genişletir.  
Bölümler: Neden önceki paket iskeletti? · Bu paket ne ekler? · Dış araçlar · Doğru mimari ayrımı · Önemli gerçek  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MATRIX_COMPLETE_NOTES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MATRIX_COMPLETE_NOTES.md`  
### BROWSER_TARGET_MASTER_PLAN.md
`uxb/docs/BROWSER_TARGET_MASTER_PLAN.md` · 2026-05-25 · 1 KB  
**uXBasic Browser Target Master Plan**  
Bu paket mevcut MIR hattına dokunmadan üç yeni hedef ekler:  
Bölümler: Mimari · Ayrım · MVP kapsamı · Kural  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MASTER_PLAN.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_MASTER_PLAN.md`  
### BROWSER_TARGET_COMPLETION_NOTES.md
`uxb/docs/BROWSER_TARGET_COMPLETION_NOTES.md` · 2026-05-25 · 1 KB  
**uXBasic Browser JS/WASM Patch - Tamamlama Notları**  
Bu sürüm ilk paketteki entegrasyon eksiklerini kapatır.  
Bölümler: Kapatılan eksikler · Hâlâ MVP kapsamı dışında olanlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_COMPLETION_NOTES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_TARGET_COMPLETION_NOTES.md`  
### BROWSER_PRO_TOOLCHAIN_AND_RUNTIME.md
`uxb/docs/BROWSER_PRO_TOOLCHAIN_AND_RUNTIME.md` · 2026-05-25 · 2 KB  
**uXBasic Browser/WASM Professional Toolchain and Runtime Layer**  
Bu paket, önceki JS/WASM matrix patch üzerine dört kapatma katmanı ekler:  
Bölümler: Kurulum · Localhost bridge · Profesyonel hybrid build · Güvenlik notu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_PRO_TOOLCHAIN_AND_RUNTIME.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BROWSER_PRO_TOOLCHAIN_AND_RUNTIME.md`  
### BIGF_BIGD_BALL_RUNTIME_COMPLETION.md
`uxb/docs/BIGF_BIGD_BALL_RUNTIME_COMPLETION.md` · 2026-05-25 · 1 KB  
**BIGF / BIGD / BALL Runtime Completion**  
This package adds a real external runtime DLL for uXBasiC high precision handle-backed types.  
Bölümler: Runtime DLL · Implemented families · Exported prefixes · Compiler policy · Smoke test · Honest boundary  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BIGF_BIGD_BALL_RUNTIME_COMPLETION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/BIGF_BIGD_BALL_RUNTIME_COMPLETION.md`  
### AST_CONTRACT.md
`uxb/docs/AST_CONTRACT.md` · 2026-05-25 · 2 KB  
**uXBasiC AST Sözleşmesi — Stage 2**  
Bu belge, `parser/ast.fbs` üzerinde davranış değiştirmeden çalışan `parser/ast_contract.fbs` katmanının amacını ve kullanım kuralını tanımlar.  
Bölümler: Amaç · Temel kural · Sözleşme · Yeni CLI önerisi · Neden bu hamle önemli?  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/AST_CONTRACT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/AST_CONTRACT.md`  
### APPLY_BROWSER_TARGET_PATCH.md
`uxb/docs/APPLY_BROWSER_TARGET_PATCH.md` · 2026-05-25 · 1 KB  
**Browser Target Patch Uygulama Kılavuzu**  
`src/main.bas` içinde şu include'lar görünmeli:  
Bölümler: 1. Patch uygula · 2. Kontrol et · 3. Derle ve smoke çalıştır · Not  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/APPLY_BROWSER_TARGET_PATCH.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/APPLY_BROWSER_TARGET_PATCH.md`  
### ADIM2_TOOLCHAIN_CLI_DIFF_GATE.md
`uxb/docs/ADIM2_TOOLCHAIN_CLI_DIFF_GATE.md` · 2026-05-25 · 1 KB  
**ADIM2 Toolchain CLI Differential Gate**  
Bu dokuman Adim 2.0 kapisini tanimlar. Bu adim yeni dil ozelligi yazmaz. Oncelik: toolchain, pipeline secimi, interpreter referansli native dogrulama.  
Bölümler: Kapsam · Komutlar · Uretilen ciktilar · Durum kurallari · Notlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ADIM2_TOOLCHAIN_CLI_DIFF_GATE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ADIM2_TOOLCHAIN_CLI_DIFF_GATE.md`  

## uxb/docs/adim41_cli_contract

### ADIM41_OUTPUT_TEMPLATES.md
`uxb/docs/adim41_cli_contract/output_templates/ADIM41_OUTPUT_TEMPLATES.md` · 2026-05-30 · 1 KB  
**ADIM41 CLI Çıktı Şablonları**  
Bu belge her CLI çıktısı için kabul edilebilir minimum dosya biçimini gösterir. Placeholder yasaktır.  
Bölümler: JSON ortak minimum · Lexer tokens JSON · AST JSON · MIR JSON · JS · WAT · HTML · Manifest JSON  
### UXB_CLI_COMMAND_FULL_CONTRACT_AUDIT_SOURCE.md
`uxb/docs/adim41_cli_contract/UXB_CLI_COMMAND_FULL_CONTRACT_AUDIT_SOURCE.md` · 2026-05-30 · 31 KB  
**uXBasic CLI Komutları: Kanonikleşme, 3 Harfli Kısa Komutlar ve Çıktı Sözleşmesi**  
Bu belge, verilen 119 CLI seçeneğini tek tek sınıflandırır. Amaç sadece CLI parser'a seçenek eklemek değildir; her komutun `main` içinde gerçek bir yaşam yeri, çıktı üreticisi, doğrulama kuralı ve test karşılığı olmasıdır.  
Bölümler: 1. Ana kararlar · 2. Sayısal özet · 3. CLI ana mimari · 4. Tam komut matrisi · 5. Türkçe seçenek kaldırma tablosu · 6. 3 harfli kısa komut kullanım örnekleri · 7. Çıktı dosyası şablonları · 8. VSCode eklentisi için kritik çıktı sözleşmesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXB_CLI_COMMAND_FULL_CONTRACT_AUDIT.md`  
### ADIM41_SUMMARY.md
`uxb/docs/adim41_cli_contract/ADIM41_SUMMARY.md` · 2026-05-30 · 0 KB  
**ADIM41 CLI Full Contract Patch**  
119 CLI seçeneğinin tümü için:  
Bölümler: Amaç · Sayılar · Türkçe alias kararı · Ana bağlantı  
### ADIM41_CLI_FULL_CONTRACT_TALIMATI.md
`uxb/docs/adim41_cli_contract/ADIM41_CLI_FULL_CONTRACT_TALIMATI.md` · 2026-05-30 · 2 KB  
**ADIM41 — CLI Full Contract Patch Talimatı**  
Bu yama, 119 CLI seçeneğini yalnız argüman olarak değil, gerçek output contract olarak ele alır.  
Bölümler: Kaynak karar · Eklenen dosyalar · Uygulama · Yasaklar · Çalıştırma · Başarı ölçütü  

## uxb/docs/adim42_source_driven

### ADIM42_SOURCE_DRIVEN_ANALYSIS.md
`uxb/docs/adim42_source_driven/ADIM42_SOURCE_DRIVEN_ANALYSIS.md` · 2026-05-30 · 2 KB  
**ADIM42 — src(30.05_4) Kaynak Odaklı ADIM36 Tamir Analizi**  
Bu analiz `src(30.05_4).zip` içindeki gerçek `src` klasörüne göre hazırlanmıştır.  
Bölümler: Kısa hüküm · P0 kökler · Yasaklar · Uygulama sırası  
### ADIM42_COPILOT_TALIMATI.md
`uxb/docs/adim42_source_driven/ADIM42_COPILOT_TALIMATI.md` · 2026-05-30 · 1 KB  
**ADIM42 Copilot Talimatı — Kaynak Odaklı ADIM36 Tamiri**  
`src(30.05_4).zip` kaynak durumu esas alınacak.  
Bölümler: Ön şart · Uygulama · Kritik kurallar · Çalıştırma  
### ADIM42_COPILOT_MERGE_QUEUE.md
`uxb/docs/adim42_source_driven/ADIM42_COPILOT_MERGE_QUEUE.md` · 2026-05-30 · 19 KB  
**ADIM42 Merge Queue**  
Bu dosya script tarafından üretildi. Amaç Copilot’un yamayı yarım uygulamasını engellemektir.  
Bölümler: Kesin yasaklar · Snippet -> hedef dosya kuyruğu · Uygulama sonrası zorunlu komutlar  

## uxb/docs/adim_referans

### ADIM13_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM13_COPILOT_TALIMATI.md` · 2026-10-26 · 8 KB  
**13 — ADIM 8: Backend x64 / x86 FreeBASIC Patch Talimatı**  
Bu belge `UXB_KATMAN_BAZLI_COPILOT_BELGE_SETI/13_ADIM8_BACKEND_X64_X86.md` plan adını korur. Dosya adlarını değiştirme. Yeni Python aracı yazma. Mevcut kodu komple ezme. Bu patch **kontrollü merge** patchidir.  
Bölümler: Kısa amaç · “typed” ne demek? · Uygulama kuralları · Eski kod nerede, yeni kod nereye? · Kopyalanacak yeni dosyalar · Mevcut dosyalarda merge yapılacak yerler · Include sırası · Terminal komutları  
S-kayıtları: S-666, S-688  
### ADIM40_HISTORY_LATEST_ANALYSIS.md
`uxb/docs/adim_referans/ADIM40_HISTORY_LATEST_ANALYSIS.md` · 2026-05-30 · 1 KB  
**ADIM40 — history/latest inceleme raporu**  
`history.zip` içinde 22 gate JSON bulundu. `latest.zip` içinde 16 gate JSON bulundu.  
Bölümler: Dosya durumu · En görünür kök hatalar · Not  
### ADIM40_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM40_COPILOT_TALIMATI.md` · 2026-05-30 · 3 KB  
**ADIM40 — ADIM36 Report-Driven Fixes + Latest Review Collector**  
`history.zip` ve `latest.zip` incelendi.  
Bölümler: Kaynak inceleme sonucu · Bu adımın amacı · Kesin dil kararları · Uygulama sırası · Tamir sıralaması  
### ADIM38_ADIM36_SECOND_WAVE_FIX_PLAN.md
`uxb/docs/adim_referans/ADIM38_ADIM36_SECOND_WAVE_FIX_PLAN.md` · 2026-05-30 · 2 KB  
**ADIM38 — ADIM36 İkinci Dalga Kök Hata Yamaları**  
Amaç: ADIM36 full surface stress suite içinde ADIM37 kapsamına girmeyen veya ADIM37'de eksik kalan kökleri kapatmak.  
Bölümler: Current1 raporuna göre kök sınıflar · Uygulama sırası  
### ADIM37_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM37_COPILOT_TALIMATI.md` · 2026-05-30 · 1 KB  
**ADIM37 Copilot Talimatı**  
Bu adım ADIM30 ve ADIM32B PASS durumunu bozmayacak dar tamir adımıdır.  
Bölümler: Yasaklar · Sıra · Çalıştırma  
### ADIM37_ADIM36_FAIL_ANALYSIS.md
`uxb/docs/adim_referans/ADIM37_ADIM36_FAIL_ANALYSIS.md` · 2026-05-30 · 2 KB  
**ADIM37 — ADIM36 Sonuç Analizi ve Dar Tamir Talimatı**  
`current1.zip` içindeki raporlara göre:  
Bölümler: Mevcut kesin durum · Anahtar kelime kararları · Öncelik sırası  
### ADIM36_SCOPE_AND_LIBRARY_MAP.md
`uxb/docs/adim_referans/ADIM36_SCOPE_AND_LIBRARY_MAP.md` · 2026-05-30 · 1 KB  
**ADIM36 — Kapsam ve Library Haritası**  
Bu paket geniş test yazar; runtime kütüphane DLL’lerini üretmez. Kütüphane testlerinde amaç önce parser/AST/semantic/MIR route’un varlığını görmek, sonra DLL doctor/build adımıyla gerçek native runtime desteğini doğrulamaktır.  
Bölümler: Kütüphane aileleri · Native-only kuralı  
### ADIM36_FULL_SURFACE_LIBRARY_STRESS_TALIMATI.md
`uxb/docs/adim_referans/ADIM36_FULL_SURFACE_LIBRARY_STRESS_TALIMATI.md` · 2026-05-30 · 2 KB  
**ADIM36 — Full Surface / Library / Import / Include Stress Suite**  
Bu paket ADIM35 BIG number canonical kararından sonra çalıştırılacak geniş test paketidir. Amaç yeni compiler özelliği yazmak değildir; **var olan yüzeyin 10 halkalı yaşam zincirinde nerede kırıldığını** göstermek ve negatif testleri büyütmektir.  
Bölümler: Ön koşul · 10 halka · Test kapsamı · Uygulama · Kurallar  
### ADIM36_10_CHAIN_ANALYSIS.md
`uxb/docs/adim_referans/ADIM36_10_CHAIN_ANALYSIS.md` · 2026-05-30 · 1 KB  
**ADIM36 — 10 Zincir Analizi Yenileme**  
Bu çalışma, daha önce ADIM30 ile yaptığımız “10 halkalı yaşam zinciri” testini genişletir.  
### ADIM35_BIG_NUMBER_CANONICAL_TALIMATI.md
`uxb/docs/adim_referans/ADIM35_BIG_NUMBER_CANONICAL_TALIMATI.md` · 2026-05-30 · 1 KB  
**ADIM35 — BIGI/BIGINT + BIGINIT Kanonik Tamamlama**  
Dil yüzeyi: `BIGI` ve `BIGINT` Internal canonical: `TYPE_BIGINT` JSON/type report: `BIGINT` `BIGINT` initializer olmayacak. Initializer builtin adı `BIGINIT` kalacak. `BIGF`, `BIGD`, `BALL`, `BIGI/BIGINT` ayrımı korunacak.  
Bölümler: Mutabakat · Desteklenecek syntax · Katman kuralları · Uygulama sırası  
### ADIM31_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM31_COPILOT_TALIMATI.md` · 2026-05-30 · 3 KB  
**ADIM31 — ADIM30 FAIL Ailelerini Kapatma Yamaları**  
Bu paket ADIM30 sonuçlarındaki gerçek kırılmaları hedefler. Amaç çalışan CORE_FLOW/BROWSER_META/BROWSER_CANVAS_PROGRAM zincirlerini bozmadan şu aileleri ilerletmektir:  
Bölümler: Kurallar · Uygulama · Beklenen iyileşmeler  
### ADIM30_10_ADIM_ZINCIR_TEST_TALIMATI.md
`uxb/docs/adim_referans/ADIM30_10_ADIM_ZINCIR_TEST_TALIMATI.md` · 2026-05-30 · 2 KB  
**ADIM30 — 10 Adımlı uXBasic Yaşam Zinciri Test Paketi**  
Bu paket yeni compiler özelliği eklemez. Amaç, bir uXBasic yüzey öğesinin gerçekten yaşayıp yaşamadığını 10 halkalı zincirde kanıtlamaktır.  
Bölümler: Ölçü zinciri · Kurallar · Dosyalar · Uygulama · Başarı ölçütü  
### ADIM25_26_27_UC_ADIM_KAPATMA_PLANI.md
`uxb/docs/adim_referans/ADIM25_26_27_UC_ADIM_KAPATMA_PLANI.md` · 2026-05-30 · 3 KB  
**ADIM25-26-27 — AST/MIR/WEB/CLI Kapatma Planı**  
Bu paket ADIM24 PASS sonrasında uygulanır. Amaç yeni büyük mimari icat etmek değil, konuşulan üç hedefi kapatmaktır:  
Bölümler: ADIM25 — AST -> MIR Coverage Gate · ADIM26 — MIR -> JS/WAT/WASM/BROWSER Coverage Gate · ADIM27 — CLI 3 Harfli Komut Zinciri Kapanışı · Uygulama · Copilot kısa emir  
### ADIM25_26_27_KISA_EMIR.txt
`uxb/docs/adim_referans/ADIM25_26_27_KISA_EMIR.txt` · 2026-05-30 · 0 KB  
**ADIM25_26_27_KISA_EMIR**  
ADIM25-26-27 yamasını uygula.  
### ADIM24_JS_SOURCE_EMIT_FIX_TALIMATI.md
`uxb/docs/adim_referans/ADIM24_JS_SOURCE_EMIT_FIX_TALIMATI.md` · 2026-05-30 · 2 KB  
**ADIM24 — JS Source Emit / MIR SourceLocation Uyumluluk Düzeltmesi**  
ADIM23 sonrası kalan ilk bloklayıcı `src/codegen/js/js_source_emit.fbs` dosyasındadır. Bu dosya eski bir MIR instruction modelini varsaymaktadır:  
Bölümler: Amaç · Uygulama · Komut · Beklenen · JS transpiler durumu  
### COPILOT_TEK_GOREV_SABLONU.md
`uxb/docs/adim_referans/copilot/COPILOT_TEK_GOREV_SABLONU.md` · 2026-05-29 · 0 KB  
**Copilot Tek Görev Şablonu**  
Aşağıdaki metni her görevde kullan.  
### ADIM29_ALL_RUNTIME_EXT_DLL_DOCTOR_TALIMATI.md
`uxb/docs/adim_referans/ADIM29_ALL_RUNTIME_EXT_DLL_DOCTOR_TALIMATI.md` · 2026-05-29 · 2 KB  
**ADIM29 — Tüm Runtime Extension DLL Doctor + Build Orchestrator**  
ADIM28 sadece FP runtime üçlüsünü doğruladı:  
Bölümler: Amaç · Kesin kurallar · Dosyalar · Kullanım · Beklenen raporlar · Copilot kısa emir  
### ADIM28_DERLEME_TEST_DLL_HAZIRLIK_TALIMATI.md
`uxb/docs/adim_referans/ADIM28_DERLEME_TEST_DLL_HAZIRLIK_TALIMATI.md` · 2026-05-29 · 1 KB  
**ADIM28 — Derleme, Test ve Runtime DLL Hazırlık**  
Bu paket ADIM25-26-27 sonrasında çıkan FreeBASIC uyumsuz `Replace()` hatalarını kapatır ve derleme/test aşamasına geçiş için iki script ekler.  
Bölümler: 1. FreeBASIC `Replace()` düzeltmesi · 2. Derleme/test scripti · 3. Runtime DLL doctor · Copilot kısa emir  
### ADIM22_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM22_COPILOT_TALIMATI.md` · 2026-05-29 · 1 KB  
**ADIM22 — Full Layer Expected Test Suite Copilot Talimatı**  
uXBasic geliştirme ortamını, tüm katmanların beklenen çıktılarını kullanarak test et.  
Bölümler: Görev · Uygulama · Yasak · Beklenen raporlar · PASS şartı  
### ADIM19_20_21_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM19_20_21_COPILOT_TALIMATI.md` · 2026-05-29 · 2 KB  
**ADIM 19-20-21 — Sözleşme/Gate Yamaları**  
Bu paket, 19/20/21 belgelerinin gereğini uygular.  
Bölümler: Kapsam · Kesin kural · Eklenecek dosyalar · Çalıştırma · Beklenen raporlar · PASS şartı · Not  
### ADIM18_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM18_COPILOT_TALIMATI.md` · 2026-05-29 · 2 KB  
**18 — ADIM 13: TEST SUITE / GATES / RELEASE**  
Bu adım **tamirat adımı değildir**. Derleme ve test çalıştırır, rapor üretir, release aday klasörü hazırlar; hata çıkarsa kaynak kodu düzeltmez.  
Bölümler: Kapsam · Değiştirilecek / eklenecek dosyalar · Bu adımda yasak · Uygulama komutları · Beklenen çıktılar · Bitme şartı  
### ADIM17_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM17_COPILOT_TALIMATI.md` · 2026-05-29 · 2 KB  
**ADIM17 / ADIM12 — CLI 3 Harf Komut Zinciri**  
Plan belgesi: `README/17_ADIM12_CLI_3_HARF_KOMUT_ZINCIRI.md`.  
Bölümler: Amaç · Değişmeyen kural · Yeni dosyalar · `src/main.bas` merge · `src/main_program_entry.fbs` merge · 3 harfli verbler · Derleme/gate  
### ADIM15_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM15_COPILOT_TALIMATI.md` · 2026-05-29 · 4 KB  
**ADIM 15 / ADIM 10 — FFI / Library / IMPORT / INCLUDE / DLL/API**  
Bu belge `README/15_ADIM10_FFI_LIBRARY_IMPORT_INCLUDE.md` planının uygulanması için hazırlanmıştır. Bu adım 14 numaralı JS/WAT/WASM/BROWSER backend adımından sonra gelir.  
Bölümler: Mutlak kurallar · Bu adım ne yapar? · Eklenecek yeni dosyalar · Mevcut dosyalara kontrollü merge · Derleme / kontrol komutu · Beklenen raporlar · Bitme şartı  
### ADIM14_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM14_COPILOT_TALIMATI.md` · 2026-05-29 · 6 KB  
**14 — ADIM9: JS / WAT / WASM / Browser Backend Profesyonel Yaması**  
Bu adım, önceki `13_ADIM8_BACKEND_X64_X86` yamasının devamıdır. 13. adım native x64/x86 tarafını hedefliyordu. 14. adım ise web hedeflerini kapatır:  
Bölümler: 0. Bu adımın anlamı · 1. Kesin kurallar · 2. Eski kod nerede? · 3. Yeni kod nereye eklenecek? · 4. Mevcut dosyalara merge edilecek küçük eklemeler · 5. Bu adım ne yapacak? · 6. Derleme ve test emri · 7. PASS koşulları  
### ADIM13_ESKI_YENI_DOSYA_HARITASI.md
`uxb/docs/adim_referans/ADIM13_ESKI_YENI_DOSYA_HARITASI.md` · 2026-05-29 · 2 KB  
**Adım 13 Eski Kod / Yeni Kod Haritası**  
`typed` kelimesi “tip bilgili” demektir. Eski kodda backend çoğu local değişkeni sadece isim olarak görüyordu:  
Bölümler: Typed açıklaması · Değişim tablosu · Ezme / merge kararı  
### ADIM10_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM10_COPILOT_TALIMATI.md` · 2026-05-29 · 5 KB  
**10 — ADIM5 Semantic / Type Binding / HIR / Layout FreeBASIC Yama Talimatı**  
Bu paket, `UXB_KATMAN_BAZLI_COPILOT_BELGE_SETI/10_ADIM5_SEMANTIC_TYPE_HIR_LAYOUT.md` belgesinin FreeBASIC yama dosyalarını içerir.  
Bölümler: Sert kurallar · Eklenecek yeni dosyalar · Değiştirilecek mevcut dosyalar · Test dosyaları · Çalıştırma · PASS şartı  
### ADIM08_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM08_COPILOT_TALIMATI.md` · 2026-05-29 · 2 KB  
**08 — ADIM3 PARSER: Uygulama Talimatı**  
Bu adım plan dosyalarını değiştirmeden uygulanacak. Yeni Python aracı yazma. Mevcut araçlarla ölç, FreeBASIC kodlarını ekle.  
Bölümler: Eklenecek dosyalar · Değiştirilecek dosyalar · Çalıştırılacak komutlar · Beklenen çıktı · Bitme şartı  
### ADIM12_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM12_COPILOT_TALIMATI.md` · 2026-05-28 · 4 KB  
**ADIM 12 / ADIM 7 — Interpreter Runtime FreeBASIC Patch Talimatı**  
Yeni Python aracı yazma. Mevcut `tools/audit`, `tools/control`, `compiler/scripts` araçlarını yeniden yazma. Kaynak dosya silme. `reports/control/current` içeriğini silmeden history altına taşı. Bu adım lexer/parser/backend adımı değildir; sadece interpreter/runtime adımıdır.  
Bölümler: Mutlak kurallar · 1. Patch dosyalarını kopyala · 2. Include ekle · 3. Runtime dispatcher davranışı · 4. MIR evaluator bağlantısı · 5. Çalıştırma · 6. Beklenen çıktılar · 7. Olası hatalar ve çözümler  
### ADIM11_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM11_COPILOT_TALIMATI.md` · 2026-05-28 · 4 KB  
**ADIM 11 / ADIM 6 — Copilot Talimatı**  
Bu belgeyi aynen uygula. Yorum yapmadan önce terminal komutlarını çalıştır.  
Bölümler: 1. Başlangıç temizliği: current → history · 2. Dosyaları kopyala · 3. `mir_model.fbs` değişikliği · 4. `mir.fbs` include değişikliği · 5. `MIROptimizeModule` değişikliği · 6. `main_program_entry.fbs` mandatory gate değişikliği · 7. Derleme · 8. Adım 11 gate testi  
### ADIM04_TEST_VE_TERMINAL_EMIRLERI.md
`uxb/docs/adim_referans/ADIM04_TEST_VE_TERMINAL_EMIRLERI.md` · 2026-05-28 · 3 KB  
**ADIM04 Terminal Emirleri**  
Repo kökü:  
Bölümler: 1. Current raporlarını history altına taşı · 2. Mevcut AST contract araçlarını çalıştır · 3. Derle · 4. Pozitif testleri çalıştır · 5. Negatif harness derle ve çalıştır · 6. Çıktıları kontrol et · Olası hatalar  
### ADIM04_DOSYA_YERLESIMI.md
`uxb/docs/adim_referans/ADIM04_DOSYA_YERLESIMI.md` · 2026-05-28 · 0 KB  
**ADIM04 Dosya Yerleşimi**  
En altta mevcut `#include once "ast_contract_validate.fbs"` satırının hemen altına ADIM04 include'ları eklenecek.  
Bölümler: Yeni dosyalar · Değiştirilecek dosyalar · Yeni test dosyaları · Yeni script  
### ADIM04_COPILOT_TALIMATI.md
`uxb/docs/adim_referans/ADIM04_COPILOT_TALIMATI.md` · 2026-05-28 · 2 KB  
**ADIM04 — AST Contract ve Hibrit Çocuk Modeli Copilot Talimatı**  
Bu adımın amacı parser sonrası AST gerçekliğini netleştirmektir.  
Bölümler: Mevcut araç kuralı · Eklenecek FreeBASIC dosyaları · `src/parser/ast_contract.fbs` include eklemesi · `src/main_program_entry.fbs` zorunlu gate değişikliği · Rapor üretimi · Beklenen sonuç  

## uxb/docs/ast

### UXB_AST_NODE_KINDS.md
`uxb/docs/ast/UXB_AST_NODE_KINDS.md` · 2026-11-30 · 6 KB  
**UXB AST Node Kinds**  
**EACH flags:** `FOR_EACH_STMT.flags & AST_FLAG_EACH_STATIC` means the source uses `FOR EACH STATIC`; without it, `FOR EACH` is a shallow value snapshot. `DO_EACH_STMT` remains live and does not use this flag.  
### UXB_AST_TO_LAYER_BINDING.md
`uxb/docs/ast/UXB_AST_TO_LAYER_BINDING.md` · 2026-07-27 · 0 KB  
**UXB AST To Layer Binding**  
See `docs/matrix/UXB_AST_LAYER_MATRIX.csv`.  
### UXB_AST_NODE_ROLES.md
`uxb/docs/ast/UXB_AST_NODE_ROLES.md` · 2026-07-27 · 0 KB  
**UXB AST Node Roles**  
See `docs/matrix/UXB_AST_NODE_ROLE_MATRIX.csv`.  
### UXB_AST_NODE_FIELDS.md
`uxb/docs/ast/UXB_AST_NODE_FIELDS.md` · 2026-07-27 · 0 KB  
**UXB AST Node Fields**  
Every node carries `kind,line,column`; declarations also require `value`.  
### UXB_AST_CONTRACT_TEST_RULES.md
`uxb/docs/ast/UXB_AST_CONTRACT_TEST_RULES.md` · 2026-07-27 · 0 KB  
**UXB AST Contract Test Rules**  
Each Step 2 test must request AST JSON and AST contract JSON with `--ast-contract-check`.  
### UXB_AST_CONTRACT_DECISION_RULES.md
`uxb/docs/ast/UXB_AST_CONTRACT_DECISION_RULES.md` · 2026-07-27 · 0 KB  
**UXB AST Contract Decision Rules**  
`IMPLEMENTED` requires real bindings for semantic, type/layout where needed, AST interpreter, MIR lowering and MIR verify. Missing critical bindings become `BROKEN`.  
### UXB_AST_CONTRACT.md
`uxb/docs/ast/UXB_AST_CONTRACT.md` · 2026-07-27 · 0 KB  
**UXB AST Contract**  
CONTROL_FLOW: `19` DECLARATION: `11` ERROR_HANDLING: `6` EXPRESSION: `17` FFI: `1` FILE_IO: `13` MEMORY: `11` MODULE_SYSTEM: `9` OOP: `23` PROGRAM_STRUCTURE: `1` RUNTIME_SERVICE: `8` STATEMENT: `21` TYPE_SYSTEM: `4`  
### UXB_AST_TO_LAYER_BINDING_COMPLETION.md
`uxb/docs/ast/UXB_AST_TO_LAYER_BINDING_COMPLETION.md` · 2026-05-27 · 0 KB  
**AST to Layer Binding Completion Rules**  
Import/include/alias/using/module/namespace/declaration metadata nodes are marked `COMPILE_TIME_ONLY` for execution layers. Layout is `NOT_APPLICABLE` unless the node defines a type or object layout.  
Bölümler: Compile-time-only nodes · Native-only nodes · Layout nodes · Runtime nodes · WASM/WAT  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_TO_LAYER_BINDING_COMPLETION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_TO_LAYER_BINDING_COMPLETION.md`  
### UXB_AST_CONTRACT_COMPLETION.md
`uxb/docs/ast/UXB_AST_CONTRACT_COMPLETION.md` · 2026-05-27 · 1 KB  
**uXBasic Step2 AST Contract Completion**  
This document records the Step2 contract completion overlay built after the MIR V4 bridge.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_COMPLETION.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_COMPLETION.md`  

## uxb/docs/control

### PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md
`uxb/docs/control/PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md` · 2026-11-09 · 16 KB  
**Paylaşılan parse, yokluk ve hata tartışmaları — kaynaklı inceleme**  
9 Kasım 2026. Bu belge sohbetlerden karar aktarımı ve mimari incelemedir; yeni API'lerin compiler'a uygulandığı veya altı motorda test edildiği anlamına gelmez. Bu tur üretim kaynağı değiştirilmedi.  
Bölümler: Kaynaklar ve karar önceliği · Son kullanıcı beyanlarıyla belirlenen yön · Sağlam olan mimari yön · Düzeltilmesi gereken teknik iddialar · Bulunan referans dosyalarındaki somut açıklar · Henüz kullanıcının yerine kesinleştirilmeyecek ayrıntılar · 9 Kasım canlı kaynak ile fark · Uygulama için önerilen sıra  
### TIP_DONUSUM_AILELERI_20261106.md
`uxb/docs/control/TIP_DONUSUM_AILELERI_20261106.md` · 2026-11-06 · 28 KB  
**uXBasic — bütün dönüşüm ailelerinin kaynak ve çalışma denetimi**  
**9 Kasım tarihli ek:** Bu dosya6Kasım kaynak/test durumudur; son kullanıcı tasarım beyanlarının yerine geçmez. NAN/NONE, BOOLEAN/ANY, yeni parse/CHECK/ERROR yönü ve Claude'un8Kasım FIX/SGN düzeltmeleri için [son sohbet incelemesi](PARSE_HATA_TIP_TARTISMASI_INCELEME_20261109.md) okunmalıdır. Özellikle aşağıdaki VAL(...  
Bölümler: 1. Aile haritası: hangi isimler ne işe yarıyor? · 2. CINT/CLNG/CSNG/CDBL ile FIX/INT arasındaki gerçek fark · 3. I8(), U32() ve bütün skaler tip ailesi · 4. Sayısal tipler arası örtük ve açık dönüşüm standardı · 5. STRING, WSTRING, Boolean, OBJECT, ANY, VARIANT ve diğer tipler · 6. VAL tam olarak nasıl çalışıyor? · 7. HEX/OCT/BIN/DEC: yazım, sayısal değer ve metin gösterimi · 8. Karakter, byte ve metin encoding ailesi  
S-kayıtları: S-030  
### S030_IPTAL_FINALLY_20261105.md
`uxb/docs/control/S030_IPTAL_FINALLY_20261105.md` · 2026-11-05 · 3 KB  
**S-030 — iptal sırasında FINALLY ve bellek standardı**  
5 Kasım 2026. Uygulama kabulü: compiler56/runtime14, Windows MIR-x64 ve AST-x64. S-735.1–5 doğrulandı; genel S-030 kapanmadı. Bu belge yeni sözdizimi kararı değildir.  
S-kayıtları: S-030, S-735  
### ADIM0_MIMARI_TEMIZLIK_HARITASI_20260529.md
`uxb/docs/control/ADIM0_MIMARI_TEMIZLIK_HARITASI_20260529.md` · 2026-05-29 · 2 KB  
**UXBc Mimari ve Sistematik Temizlik Haritasi (Guncel)**  
Tarih: 2026-05-29 Kural: Dosya silme yok, sadece kontrollu tasima (`Move-Item`).  
Bölümler: 1) Kanonik Mimari (Derleyici Omurgasi) · 2) Kanonik Operasyon Alanlari · 3) Python Arac Siniflari (amaca gore) · 4) Koruma Politikasi (dokunulmayacaklar) · 5) Emeklilik Politikasi · 6) Bu Tur Sonunda Durum Ozeti · 7) Mimarinin Temel Isletim Kurali  

## uxb/docs/docs

### section_h_validation_retired_release_kapanis_raporu_20260606.txt
`uxb/docs/docs/section_h_validation_retired_release_kapanis_raporu_20260606.txt` · 2026-06-06 · 2 KB  
**section_h_validation_retired_release_kapanis_raporu_20260606**  
SECTION H - VALIDASYON / RETIRED / RELEASE KAPATMA RAPORU - 2026-06-06  
### section_g_js_wat_wasm_browser_kapanis_raporu_20260606.txt
`uxb/docs/docs/section_g_js_wat_wasm_browser_kapanis_raporu_20260606.txt` · 2026-06-06 · 1 KB  
**section_g_js_wat_wasm_browser_kapanis_raporu_20260606**  
SECTION G JS WAT WASM BROWSER KAPANIS RAPORU - 2026-06-06  
### section_f_x64_backend_gercek_asm_kapanis_raporu_20260606.txt
`uxb/docs/docs/section_f_x64_backend_gercek_asm_kapanis_raporu_20260606.txt` · 2026-06-06 · 1 KB  
**section_f_x64_backend_gercek_asm_kapanis_raporu_20260606**  
PAKET F - X64 BACKEND GERCEK ASM KAPATMA RAPORU  
### x86_emekli_raporu_20260605_operator_yamasi.txt
`uxb/docs/docs/x86_emekli_raporu_20260605_operator_yamasi.txt` · 2026-06-05 · 0 KB  
**x86_emekli_raporu_20260605_operator_yamasi**  
uXBasic x86 emekli raporu - 20260605 operator yamasi  
### section_e_interpreter_runtime_service_kapanis_raporu_20260605.txt
`uxb/docs/docs/section_e_interpreter_runtime_service_kapanis_raporu_20260605.txt` · 2026-06-05 · 2 KB  
**section_e_interpreter_runtime_service_kapanis_raporu_20260605**  
SECTION E - INTERPRETER + RUNTIME SERVICE GERCEK BAGLAMA RAPORU - 2026-06-05  
### section_d_semantic_type_layout_mir_kapanis_raporu_20260605.txt
`uxb/docs/docs/section_d_semantic_type_layout_mir_kapanis_raporu_20260605.txt` · 2026-06-05 · 2 KB  
**section_d_semantic_type_layout_mir_kapanis_raporu_20260605**  
PAKET D - SEMANTIC / TYPE / LAYOUT / MIR KAPATMA RAPORU - 2026-06-05  
### section9_validation_test_gates_kapanis_raporu_20260605.txt
`uxb/docs/docs/section9_validation_test_gates_kapanis_raporu_20260605.txt` · 2026-06-05 · 1 KB  
**section9_validation_test_gates_kapanis_raporu_20260605**  
uXBasic Section-9 validation/test gates kapanis raporu - 2026-06-05  
### section7_mir_x64_kalan_kapanis_raporu_20260605.txt
`uxb/docs/docs/section7_mir_x64_kalan_kapanis_raporu_20260605.txt` · 2026-06-05 · 2 KB  
**section7_mir_x64_kalan_kapanis_raporu_20260605**  
SECTION 7 MIR X64 KALAN KAPANIS RAPORU - 2026-06-05  
### section6_runtime_service_kapanis_raporu_20260605.txt
`uxb/docs/docs/section6_runtime_service_kapanis_raporu_20260605.txt` · 2026-06-05 · 0 KB  
**section6_runtime_service_kapanis_raporu_20260605**  
SECTION-6 RUNTIME / SERVICE KAPANIS RAPORU - 20260605  
### section5_interpreter_hatlari_kapanis_raporu_20260605.txt
`uxb/docs/docs/section5_interpreter_hatlari_kapanis_raporu_20260605.txt` · 2026-06-05 · 0 KB  
**section5_interpreter_hatlari_kapanis_raporu_20260605**  
SECTION 5 INTERPRETER HATLARI KAPANIS RAPORU - 2026-06-05  
### section4_semantic_type_layout_mir_kapanis_raporu_20260605.txt
`uxb/docs/docs/section4_semantic_type_layout_mir_kapanis_raporu_20260605.txt` · 2026-06-05 · 2 KB  
**section4_semantic_type_layout_mir_kapanis_raporu_20260605**  
SECTION-4 SEMANTIC / TYPE / LAYOUT / MIR KAPANIS RAPORU - 2026-06-05  
### section3_lexer_parser_surface_kapanis_raporu_20260605.txt
`uxb/docs/docs/section3_lexer_parser_surface_kapanis_raporu_20260605.txt` · 2026-06-05 · 1 KB  
**section3_lexer_parser_surface_kapanis_raporu_20260605**  
uXBasic Section-3 Lexer / Parser / Surface Sözleşmesi Kapanış Raporu Tarih: 2026-06-05  
### section10_mir_enum_numeric_kapanis_raporu_20260605.txt
`uxb/docs/docs/section10_mir_enum_numeric_kapanis_raporu_20260605.txt` · 2026-06-05 · 0 KB  
**section10_mir_enum_numeric_kapanis_raporu_20260605**  
SECTION 10 KAPANIS RAPORU  
### preprocessor_a_b_uygulama_raporu_20260605.txt
`uxb/docs/docs/preprocessor_a_b_uygulama_raporu_20260605.txt` · 2026-06-05 · 1 KB  
**preprocessor_a_b_uygulama_raporu_20260605**  
uXBasic preprocessor A/B uygulama raporu - 2026-06-05  
### operator_logic16_yama_raporu_20260605_tamamlayici.txt
`uxb/docs/docs/operator_logic16_yama_raporu_20260605_tamamlayici.txt` · 2026-06-05 · 1 KB  
**operator_logic16_yama_raporu_20260605_tamamlayici**  
Operator + Logic16 tamamlayici yama raporu - 2026-06-05  
### operator_logic16_yama_raporu_20260605.txt
`uxb/docs/docs/operator_logic16_yama_raporu_20260605.txt` · 2026-06-05 · 1 KB  
**operator_logic16_yama_raporu_20260605**  
uXBasic operator / Logic16 yama raporu - 20260605  
### operator_logic16_tamamlayici_eksik_kontrol_20260605.txt
`uxb/docs/docs/operator_logic16_tamamlayici_eksik_kontrol_20260605.txt` · 2026-06-05 · 0 KB  
**operator_logic16_tamamlayici_eksik_kontrol_20260605**  
Eksik kontrol sonucu Bu rapor tamamlayici yamadan sonra eski karar kalintilarini izlemek icindir.  
### operator_logic16_kapanis_tamamlayici_20260605.txt
`uxb/docs/docs/operator_logic16_kapanis_tamamlayici_20260605.txt` · 2026-06-05 · 1 KB  
**operator_logic16_kapanis_tamamlayici_20260605**  
uXBasic operator/Logic16 kapanış tamamlayıcı raporu - 2026-06-05  
### json_build_root_policy_20260605.txt
`uxb/docs/docs/json_build_root_policy_20260605.txt` · 2026-06-05 · 1 KB  
**json_build_root_policy_20260605**  
JSON / BUILD ROOT POLICY - 2026-06-05  
### emekli_adaylari_20260605_bundle_ayirma.txt
`uxb/docs/docs/emekli_adaylari_20260605_bundle_ayirma.txt` · 2026-06-05 · 0 KB  
**emekli_adaylari_20260605_bundle_ayirma**  
uXBasic emekli adayi raporu - 2026-06-05  

## uxb/docs/kitaplar

### oop1_5_kalan_ayrisma_oop1024.txt
`uxb/docs/kitaplar/_ortak/oop_partisi_20261016/oop1_5_kalan_ayrisma_oop1024.txt` · 2026-10-17 · 12 KB  
**oop1_5_kalan_ayrisma_oop1024**  
iddia_oop1 :: 001 o01 DELETE sonrasi alan okuma AST HATA:3 | dtor | sonra | ERROR: AST interpreter basarisiz: exec: f MIR HATA:3 | dtor | sonra | ERROR: MIR interpreter basarisiz: field a x64 HATA:3 | dtor | sonra | field access on a null object reference:  
### oop1_5_fark_0253_oop1024.txt
`uxb/docs/kitaplar/_ortak/oop_partisi_20261016/oop1_5_fark_0253_oop1024.txt` · 2026-10-17 · 26 KB  
**oop1_5_fark_0253_oop1024**  
eski vaka: 147 · yeni vaka: 140 yenide olup eskide eşi olmayan: 0 aynı (vaka×motor): 630 · değişen: 210  
### heap_ayirma_olcum_oop1020.txt
`uxb/docs/kitaplar/_ortak/oop_partisi_20261016/heap_ayirma_olcum_oop1020.txt` · 2026-10-17 · 1 KB  
**heap_ayirma_olcum_oop1020**  
MIR ve AST yorumlayıcıda nesne ayırma ölçeği, düzeltme sonrası (S-583) - 2026-10-17 03:55, boşta makine (işlemci yükü ≈ %20) Program: CLASS Kutu / DIM v AS I32 / DIM k AS Kutu / FOR i = 1 TO N: k = NEW Kutu(): k.v = i: NEXT / PRINT k.v (uxb run ...; AST ve --interpreter-backend MIR) İki ikili art arda, aynı yük altı...  
S-kayıtları: S-583  
### heap_ayirma_olcum.txt
`uxb/docs/kitaplar/_ortak/oop_partisi_20261016/heap_ayirma_olcum.txt` · 2026-10-17 · 0 KB  
**heap_ayirma_olcum**  
MIR ve AST yorumlayıcıda nesne ayırma ölçeği (K-12, S-583) - ikili: bin\uxb_kilavuz_20261014_0253.exe, 2026-10-16 Program: CLASS Kutu / DIM v AS I32 / FOR i = 1 TO N: k = NEW Kutu(): k.v = i: NEXT / PRINT k.v (uxb run ...; AST ve --interpreter-backend MIR)  
S-kayıtları: S-583  
### memref_dolu_olcum.txt
`uxb/docs/kitaplar/_ortak/oop_partisi_20261016/memref_dolu_olcum.txt` · 2026-10-16 · 0 KB  
**memref_dolu_olcum**  
N= 10 AST rc=5 ERROR: AST interpreter basarisiz: exec: NATIVE PEEKD out of range: MemoryRef: stale pointer -- array A9 was released (REDIM/ERASE) after this address was taken N= 10 MIR rc=13 ERROR: MIR interpreter basarisiz: memory load failed: MemoryRef: stale pointer -- array a9 was released (REDIM/ERASE) after th...  
### import_c_derlenmez.uxb.txt
`uxb/docs/kitaplar/_ortak/ornekler/_reddedilen/import_c_derlenmez.uxb.txt` · 2026-10-08 · 0 KB  
**import_c_derlenmez.uxb**  
IMPORT(C, "docs/kitaplar/_ortak/ornekler/62_kv_dis/yerel/topla.c") DECLARE FUNCTION uxb_kitap_topla CDECL ALIAS "uxb_kitap_topla" (BYVAL a AS I32, BYVAL b AS I32) AS I32 PRINT 7  
### hashfile_embed_config_limit.txt
`uxb/docs/kitaplar/_ortak/ornekler/60_kv_onislemci/hashfile_embed_config_limit.txt` · 2026-10-08 · 0 KB  
**hashfile_embed_config_limit**  
25  
### asiri_yukleme_sayiya_gore.uxb.txt
`uxb/docs/kitaplar/_ortak/ornekler/_reddedilen/asiri_yukleme_sayiya_gore.uxb.txt` · 2026-10-07 · 0 KB  
**asiri_yukleme_sayiya_gore.uxb**  
' KONU: Aynı adlı işlevler (aşırı yükleme) ' KOMUTLAR: FUNCTION ' ACIKLAMA: Aynı adlı işlevler parametre SAYISI farklıysa birlikte tanımlanabilir; derleyici çağrıdaki argüman sayısına göre seçer. Yalnız tipi farklı olan imzalar çakışma sayılır. '= 3 6 FUNCTION Topla(a AS I32, b AS I32) AS I32 RETURN a + b END FUNCTION  
### operator_asiri.uxb.txt
`uxb/docs/kitaplar/_ortak/ornekler/22_kurallar/_reddedilen/operator_asiri.uxb.txt` · 2026-10-07 · 0 KB  
**operator_asiri.uxb**  
' KONU: OPERATOR + (kullanıcı operatörü) ' KOMUTLAR: CLASS OPERATOR ' ACIKLAMA: Sınıf, OPERATOR bildirimiyle + gibi operatörleri yeniden tanımlar. '= 4 CLASS Sayi PUBLIC DIM v AS I32 OPERATOR +(other AS Sayi) AS Sayi DIM r AS Sayi = NEW Sayi() r.v = v + other.v RETURN r END OPERATOR END CLASS  
### dim_shared.uxb.txt
`uxb/docs/kitaplar/_ortak/ornekler/22_kurallar/_reddedilen/dim_shared.uxb.txt` · 2026-10-07 · 0 KB  
**dim_shared.uxb**  
' KONU: DIM SHARED global değişken ' KOMUTLAR: DIM SHARED ' ACIKLAMA: DIM SHARED ile bildirilen üst düzey değişken rutinlerin içinden okunup yazılabilir. '= 5 '= 6 DIM SHARED sayac AS I32 = 5  
### kutuphane_yuzeyi.md
`uxb/docs/kitaplar/_ortak/kutuphane_yuzeyi.md` · 2026-10-07 · 261 KB  
**uXBasic kütüphane yüzeyi (libsx) — kaynaktan otomatik tarama**  
`tools/kitap/yuzey_tara.py` üretir. **Testte** = fonksiyonun tam adı (`namespace.Ad`) `tests/` ya da `examples/` altındaki bir programda geçiyor.  
Bölümler: uxaimath · uxarchive · uxcapi · uxclazz · uxclz · uxcollections · uxcompress · uxconfig  
### dil_yuzeyi.md
`uxb/docs/kitaplar/_ortak/dil_yuzeyi.md` · 2026-10-07 · 68 KB  
**uXBasic dil yüzeyi — kaynaktan otomatik tarama**  
`tools/kitap/yuzey_tara.py` üretir (`uxb mtx` matrisleri eksik olduğu için). Hücrede ✓ = o katmanın kaynağında bu adla eşleşen dal var (`Case "AD"` ya da `= "AD"`). **Beyan** = sözleşme/yüzey tablosunda geçiyor. **Test/örnek dosya** = `tests/`, `examples/`, `libsx/` altındaki kaç .uxb/.bas programında geçtiği (0 ise...  
Bölümler: 1. Anahtar kelimeler (lexer `IsKeyword`) · 2. Yerleşik fonksiyonlar / komutlar / seçenekler (anahtar kelime olmayan, katmanlarda dalı · 3. Derleyici iç adları (AST düğümü, MIR opcode, runtime çağrısı — kullanıcı yazmaz; sistem  
### UXBASIC_PROGRAMLAMA_KURALLARI.md
`uxb/docs/kitaplar/UXBASIC_PROGRAMLAMA_KURALLARI.md` · 2026-10-07 · 34 KB  
**uXBasic Programlama Kuralları**  
_Bu belge otomatik üretilir (`tools/kitap/kural_belgesi_uret.py`). Amaç: uXBasic kodu yazan kişinin ve yerel kodlayıcı modelin (uxcoder) dilin kurallarını, her yapının **çalışan** yazımını ve bilinen sınırları tek yerde görmesi._  
Bölümler: 0. Okuma kuralları (kanıt işaretleri) · 1. Temel kurallar (Mete'nin kesin kuralları) · 2. Program yapısı · 3. Değişken, sabit, dizi · 4. Operatörler · 5. Akış denetimi · 6. Metin ve matematik işlevleri · 7. Kayıtlar, yapılar, sayımlar, koleksiyonlar  
S-kayıtları: S-071, S-083, S-113, S-135, S-146  
### cevap.md
`uxb/docs/kitaplar/_ortak/dil_tanimi/alanlar/_deneme/cevap.md` · 2026-09-28 · 0 KB  
**cevap**  
Tamamlayamadım: hedef dosya oluşturma denemeleri `Access denied / EPERM` ile reddedildi. Ayrıca normal `exec` aracı da `codex-windows-sandbox-setup.exe` bulunamadığı için çalışmıyor. Bu yüzden doğrulama komutunu güvenilir biçimde çalıştırıp “son iki satır” çıktısını üretemedim.  
### YONERGE.md
`uxb/docs/kitaplar/_ortak/dil_tanimi/YONERGE.md` · 2026-09-28 · 9 KB  
**uXBasic Dil Tanımı — ekip yönergesi**  
Bu belge, **uXBasic Dil Tanımı**'nı (tek, kanonik belge: `docs/kitaplar/UXBASIC_DIL_TANIMI.md`) yazan herkes için bağlayıcıdır: Claude ajanları, Codex, Kimi, Gemini. Mete'nin isteği (2026-09-28):  
Bölümler: 1. Kesin yasaklar · 2. Mete'nin kesin tasarım kuralları (bilinenler) · 3. Kanonik tasarımın belirlenme sırası · 4. Araçlar · 5. Alan klasörü ve çıktılar · 6. Bölüm şablonu (`bolum.md`)  
S-kayıtları: S-030, S-036, S-146, S-171, S-172, S-190  
### UXBASIC_DIL_TANIMI.md
`uxb/docs/kitaplar/UXBASIC_DIL_TANIMI.md` · 2026-09-28 · 178 KB  
**uXBasic Dil Tanımı**  
_Üretim: 2026-09-28 23:20 — giriş bölümü (00_giris.md) henüz yazılmadı._  
Bölümler: İçindekiler · KARAR GEREKİYOR (0) · ÖNERİ (0) · uxaimath  (uxaimath; 46 fonksiyon/sub, 1 sabit, testte çağrılan 45) · uxarchive  (uxarchive; 8 fonksiyon/sub, 0 sabit, testte çağrılan 6) · uxcapi  (uxcapi; 108 fonksiyon/sub, 17 sabit, testte çağrılan 101) · uxclazz  (uxclazz_support; 5 fonksiyon/sub, 0 sabit, testte çağrılan 0) · uxclz  (uxclz; 43 fonksiyon/sub, 18 sabit, testte çağrılan 13)  

## uxb/docs/layout

### UXB_X64_WIN64_ABI_LAYOUT.md
`uxb/docs/layout/UXB_X64_WIN64_ABI_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB x64 Win64 ABI Layout**  
Integer/pointer args use RCX/RDX/R8/R9, FP args use XMM registers, stack has shadow space and 16-byte alignment.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_X64_WIN64_ABI_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_X64_WIN64_ABI_LAYOUT.md`  
### UXB_WASM_LAYOUT_RULES.md
`uxb/docs/layout/UXB_WASM_LAYOUT_RULES.md` · 2026-05-27 · 0 KB  
**UXB WASM Layout Rules**  
WASM direct values are i32/i64/f32/f64. Strings, objects and host services use memory/import/runtime decisions.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_WASM_LAYOUT_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_WASM_LAYOUT_RULES.md`  
### UXB_TYPE_LAYOUT.md
`uxb/docs/layout/UXB_TYPE_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB TYPE Layout**  
TYPE fields are ordered, aligned and assigned byte offsets.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_TYPE_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_TYPE_LAYOUT.md`  
### UXB_STRING_LAYOUT.md
`uxb/docs/layout/UXB_STRING_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB String Layout**  
STRING is represented as runtime-managed reference in native and host targets.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_STRING_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_STRING_LAYOUT.md`  
### UXB_LAYOUT_ENGINE.md
`uxb/docs/layout/UXB_LAYOUT_ENGINE.md` · 2026-05-27 · 0 KB  
**UXB Layout Engine**  
Builds TYPE/CLASS/array/string/pointer layout and blocks downstream when required layout is absent.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_LAYOUT_ENGINE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_LAYOUT_ENGINE.md`  
### UXB_JS_RUNTIME_LAYOUT.md
`uxb/docs/layout/UXB_JS_RUNTIME_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB JS Runtime Layout**  
JS target maps numbers to Number/BigInt policies and objects to runtime-managed JS objects.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_JS_RUNTIME_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_JS_RUNTIME_LAYOUT.md`  
### UXB_CLASS_LAYOUT.md
`uxb/docs/layout/UXB_CLASS_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB CLASS Layout**  
CLASS layout includes fields, methods, interface markers and vtable-related semantic state.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_CLASS_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_CLASS_LAYOUT.md`  
### UXB_ARRAY_LAYOUT.md
`uxb/docs/layout/UXB_ARRAY_LAYOUT.md` · 2026-05-27 · 0 KB  
**UXB Array Layout**  
Arrays use element type, element size, dimensions and stride.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_ARRAY_LAYOUT.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout/UXB_ARRAY_LAYOUT.md`  

## uxb/docs/matrix

### UXB_AST_LAYER_MATRIX.md
`uxb/docs/matrix/UXB_AST_LAYER_MATRIX.md` · 2026-07-27 · 19 KB  
**UXB AST Layer Matrix**  
ast_node_count: `144` final_decision_counts: `{"COMPILE_TIME_ONLY": 24, "IMPLEMENTED": 120}`  
### UXB_KEYWORD_LAYER_MATRIX.md
`uxb/docs/matrix/UXB_KEYWORD_LAYER_MATRIX.md` · 2026-05-31 · 34 KB  
**UXB Keyword Layer Matrix**  
surface_count: `268` scope: `lexer/parser/operators/file extensions/library surface`  
### UXB_WASM_TARGET_RULES.md
`uxb/docs/matrix/UXB_WASM_TARGET_RULES.md` · 2026-05-29 · 0 KB  
**UXB WASM Target Rules**  
uXBasic does not need to emit `.wasm` directly in Step 1. The first target path is:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_WASM_TARGET_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_WASM_TARGET_RULES.md`  
### UXB_SURFACE_DECISION_RULES.md
`uxb/docs/matrix/UXB_SURFACE_DECISION_RULES.md` · 2026-05-29 · 0 KB  
**UXB Surface Decision Rules**  
Lexer evidence without parser evidence sets `parser_status` to `MISSING`. Parser evidence without AST contract evidence sets `ast_contract_status` to `MISSING`. Runtime surfaces require at least one execution path among AST interpreter, MIR interpreter, MIR x64, JS, browser, or library binding. Compile-time surfaces...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_SURFACE_DECISION_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_SURFACE_DECISION_RULES.md`  
### UXB_LAYER_STATUS_ALLOWED_VALUES.md
`uxb/docs/matrix/UXB_LAYER_STATUS_ALLOWED_VALUES.md` · 2026-05-29 · 0 KB  
**UXB Layer Status Allowed Values**  
`IMPLEMENTED` `NOT_APPLICABLE` `COMPILE_TIME_ONLY` `RUNTIME_CALL` `NATIVE_ONLY` `JS_ONLY` `WASM_ONLY` `WASM_UNSUPPORTED` `BROWSER_ONLY` `DIAGNOSTIC_ONLY` `RESERVED` `REMOVED` `MISSING` `BROKEN`  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_LAYER_STATUS_ALLOWED_VALUES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_LAYER_STATUS_ALLOWED_VALUES.md`  
### UXB_EXTENSION_FILE_TYPES.md
`uxb/docs/matrix/UXB_EXTENSION_FILE_TYPES.md` · 2026-05-29 · 1 KB  
**UXB Extension File Types**  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_EXTENSION_FILE_TYPES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_EXTENSION_FILE_TYPES.md`  
### UXB_LEXER_KEYWORD_ENVANTERI.md
`uxb/docs/matrix/UXB_LEXER_KEYWORD_ENVANTERI.md` · 2026-05-26 · 11 KB  
**UXB Lexer Anahtar Kelime Envanteri**  
lexer_keyword_table sayisi: 198 lexer_preprocess sayisi: 14 birlesik (union) sayisi: 209  
Bölümler: Kaynak Notu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_LEXER_KEYWORD_ENVANTERI.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_LEXER_KEYWORD_ENVANTERI.md`  
### UXB_268_YUZEY_ANAHTAR_ENVANTERI.md
`uxb/docs/matrix/UXB_268_YUZEY_ANAHTAR_ENVANTERI.md` · 2026-05-26 · 44 KB  
**UXB 268 Yuzey Anahtar Envanteri**  
kaynak: docs/matrix/UXB_KEYWORD_LAYER_MATRIX.csv benzersiz surface sayisi: 268  
Bölümler: Notlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_268_YUZEY_ANAHTAR_ENVANTERI.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_268_YUZEY_ANAHTAR_ENVANTERI.md`  

## uxb/docs/mir

### UXB_STEP4_MIR_CANONICAL_LAYER.md
`uxb/docs/mir/UXB_STEP4_MIR_CANONICAL_LAYER.md` · 2026-05-27 · 0 KB  
**uXBasic Step4 MIR Canonical Layer**  
Bu katman `src/semantic/mir*.fbs` içinde yaşayan mevcut çalışan MIR yolunu silmez. `src/mir/` altında opcode, type, instruction, registry, lowering decision, verify contract ve JSON writer sözleşmesini tanımlar.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/mir/UXB_STEP4_MIR_CANONICAL_LAYER.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/mir/UXB_STEP4_MIR_CANONICAL_LAYER.md`  

## uxb/docs/patches

### UXB_TYPED_TASK_ROUTINES_REAL_STATIC_VERIFY.txt
`uxb/docs/patches/UXB_TYPED_TASK_ROUTINES_REAL_STATIC_VERIFY.txt` · 2026-07-28 · 5 KB  
**UXB_TYPED_TASK_ROUTINES_REAL_STATIC_VERIFY**  
UXB_TYPED_TASK_ROUTINES_REAL_20260728 static verification PASS file src/parser/parser/parser_stmt_event_pipe.fbs PASS marker src/parser/parser/parser_stmt_event_pipe.fbs: ParseParamList(ps, blockNode) PASS marker src/parser/parser/parser_stmt_event_pipe.fbs: return type is only valid for PIPE PASS marker src/parser/...  
### UXB_TYPED_TASK_ROUTINES_REAL_20260728.md
`uxb/docs/patches/UXB_TYPED_TASK_ROUTINES_REAL_20260728.md` · 2026-07-28 · 3 KB  
**UXB typed task routines — real patch**  
Patch ID: `UXB_TYPED_TASK_ROUTINES_REAL_20260728`  
Bölümler: Language contract · Implemented source layers · Deliberate safety decisions · Current limitations · Apply · Build and test  

## uxb/docs/semantic

### UXB_TARGET_SUPPORT_RULES.md
`uxb/docs/semantic/UXB_TARGET_SUPPORT_RULES.md` · 2026-05-27 · 0 KB  
**UXB Target Support Rules**  
Native-only nodes are not silently accepted by JS/WASM. File and host services become runtime calls. Pure arithmetic/control nodes can be direct target operations.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_TARGET_SUPPORT_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_TARGET_SUPPORT_RULES.md`  
### UXB_SYMBOL_TABLE.md
`uxb/docs/semantic/UXB_SYMBOL_TABLE.md` · 2026-05-27 · 0 KB  
**UXB Symbol Table**  
Symbols are tracked by kind, scope id, name, type name and AST node index.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SYMBOL_TABLE.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SYMBOL_TABLE.md`  
### UXB_SEMANTIC_PASS.md
`uxb/docs/semantic/UXB_SEMANTIC_PASS.md` · 2026-05-27 · 0 KB  
**UXB Semantic Pass**  
Step3 keeps the existing `src/semantic/semantic_pass.fbs` validator and strengthens it with a semantic/type/layout gate. The gate runs after existing class, interface, overload, constant folding, reachability and vtable checks.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_PASS.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_PASS.md`  
### UXB_SEMANTIC_ERROR_CODES.md
`uxb/docs/semantic/UXB_SEMANTIC_ERROR_CODES.md` · 2026-05-27 · 0 KB  
**UXB Semantic Error Codes**  
SEM_E_UNKNOWN_SYMBOL, SEM_E_DUPLICATE_SYMBOL, SEM_E_SCOPE_ESCAPE, SEM_E_CONST_ASSIGN, SEM_E_TYPE_MISMATCH, SEM_E_INVALID_CAST, SEM_E_UNKNOWN_TYPE, SEM_E_UNKNOWN_FIELD, SEM_E_UNKNOWN_METHOD, SEM_E_INVALID_CALL, SEM_E_BAD_ARG_COUNT, SEM_E_BAD_RETURN_TYPE, SEM_E_MISSING_LAYOUT, SEM_E_NATIVE_ONLY_TARGET, SEM_E_WASM_UNSU...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_ERROR_CODES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_ERROR_CODES.md`  
### UXB_SEMANTIC_DIAGNOSTICS.md
`uxb/docs/semantic/UXB_SEMANTIC_DIAGNOSTICS.md` · 2026-05-27 · 0 KB  
**UXB Semantic Diagnostics**  
Diagnostics are emitted with stable error codes from `semantic_error_codes.fbs`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_DIAGNOSTICS.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SEMANTIC_DIAGNOSTICS.md`  
### UXB_SCOPE_RULES.md
`uxb/docs/semantic/UXB_SCOPE_RULES.md` · 2026-05-27 · 0 KB  
**UXB Scope Rules**  
Global, module, namespace, class, function, block and loop scopes are represented by a stack. Lookup checks current scope first, then parents.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SCOPE_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic/UXB_SCOPE_RULES.md`  

## uxb/docs/tasarim

### uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md
`uxb/docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_V2_TR.md` · 2026-12-11 · 1420 KB · ◇ HEDEF ×79  
**uXBasic Hedeflenen Sistem ve Kullanma Kılavuzu**  
**Sürüm 2 · 2026-10-29 · Ana başvuru belgesi**  
Bölümler: 0.1 Bu belge ne işe yarar? · 0.2 Nasıl okunur? · 0.3 Etiketler · 0.4 Motorlar ve durum simgeleri · 0.5 Hızlı başlangıç · 0.6 Kısa sözlük · 0.7 Başlangıç için programlama kararları · 1.1 Amaç  
S-kayıtları: S-001, S-007, S-021, S-023, S-024, S-027, S-028, S-030, S-031, S-034, S-036, S-052, S-056, S-078, S-085, S-086, S-091, S-094, S-097, S-101 … (+507)  
### UXB OPP SISTEMI TASARIM VE TARTISMALARI.md
`uxb/docs/tasarim/UXB OPP SISTEMI TASARIM VE TARTISMALARI.md` · 2026-12-10 · 64 KB  
**uXBasic OOP Sistemi Tasarım Belgesi**  
Eklenen belgelere ve alınan kararlara uygun olarak, **uXBasic Nesne Yönelimli Programlama (OOP)** sisteminin tüm komutları, adları, işlevleri ve kod örnekleriyle detaylı tasarımı aşağıda sunulmuştur.  
Bölümler: 1. Temel Yapı ve Nesne Tanımlama · 2. Erişim Belirteçleri ve Kapsülleme · 3. Metotlar, Alıcı Sözlükleri ve Özellikler (Property) · 4. Kalıtım, Polimorfizm ve Arayüzler (Seçenek C1 - Mixin Destekli) · 5. Sihirli Metotlar (MAGIC Operator Loading) · 1. Çoklu Kalıtım (Multiple Inheritance: `EXTENDS A, B`) · 2. Karışımlar (Mixins / Traits: `MIXIN`) · 3. Çoklu Miras Altında Çok Biçimlilik (Polymorphism)  
### UXBASIC_KORUNAN_KARARLAR_20261109.md
`uxb/docs/tasarim/UXBASIC_KORUNAN_KARARLAR_20261109.md` · 2026-11-09 · 12 KB  
**uXBasic — Korunan Karar Cümleleri (K listesi)**  
**Tarih:** 9 Kasım 2026 **Kapsam:** Doğrudan kullanıcı kararları ve BSS 1.0 tarafından “korunan karar” olarak sınıflandırılan kısa cümleler. Bunlar uygulama/test PASS kanıtı değildir.  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXBASIC_KORUNAN_KARARLAR_20261109.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_KORUNAN_KARARLAR_20261109.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TARIHSEL/UXBASIC_KORUNAN_KARARLAR_20261109.md`  
### UXBASIC_KISA_KARAR_ILKELERI_20261109.md
`uxb/docs/tasarim/UXBASIC_KISA_KARAR_ILKELERI_20261109.md` · 2026-11-09 · 24 KB  
**uXBasic — Kısa Karar ve İlke Cümleleri Envanteri**  
**Tarih:** 9 Kasım 2026 **Nitellik:** Konuşma geçmişi ve erişilebilen tasarım belgelerinden derleme; **compiler test raporu değildir**. **Öncelik:** Son doğrudan kullanıcı kararı > eski kullanıcı kararı > sürümlü hedef belgesi > kod/test > yardımcı model önerisi.  
Bölümler: A. Dilin kimliği, sözdizimi ve adlandırma · B. İfade, komut, işlem ve çağrı semantiği · C. Akış, döngüler ve veriye erişim · D. Tipler, sayılar, metinler ve koleksiyonlar · E. Bellek, adresler ve sistem programlama · F. Dış çağrı, çalışma zamanı ve kütüphane sınırları · G. OOP, sınıflar ve dinamik nesne sistemi · H. Olaylar, görevler ve eşzamanlılık  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXBASIC_KISA_KARAR_ILKELERI_20261109.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/UXBASIC_KISA_KARAR_ILKELERI_20261109.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TARIHSEL/UXBASIC_KISA_KARAR_ILKELERI_20261109.md`  
### UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md
`uxb/docs/tasarim/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md` · 2026-11-04 · 464 KB  
**uXBasic Birleşik Sistem Sözleşmesi — BSS 1.0**  
ai_uretimi: true insan_dogrulamasi: "bekliyor" olusturma_tarihi: "2026-11-04" planlama_tarihi: "2026-11-04" surum: "BSS-1.0-review" compiler_imalati: "bu-teslimde-yapilmadi"  
Bölümler: Değişmeden korunan kararlar · Mimari · Net uygulama sırası · Okuma sırası · Korunan kullanıcı kararları · Yeni tasarımda önerilen seçimler · K11 / N15 — eski B kararı ve yeni elmas ayrıntısı · S01 — kaynak ve karar önceliği  
S-kayıtları: S-024, S-027, S-028, S-030, S-031, S-034, S-036, S-037, S-056, S-072, S-075, S-077, S-078, S-079, S-085, S-088, S-089, S-091, S-092, S-094 … (+74)  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md`  
### uXBasic_OOP_Tam_Sistem_Denetimi_2026-10-16.md
`uxb/docs/tasarim/uXBasic_OOP_Tam_Sistem_Denetimi_2026-10-16.md` · 2026-10-16 · 23 KB  
**uXBasic OOP Kaynak Kod Denetimi**  
**Tarih:** 16 Ekim 2026 **İncelenen kaynak:** `uxb(16.10).zip` (kullanıcının yüklediği paket) **Denetim türü:** Kaynak, mimari, gerçek çalışma zamanı alt-bileşen testleri, motor eşdeğerliği riskleri **Not:** Bu, bütün Windows derleyicilerinin çalıştırıldığı ve tam test matrisi tamamlandığı anlamına gelmez.  
Bölümler: 0. Yönetici özeti · 1. Mevcut OOP mimarisi ve bağlantıları · 2. Kanıtlı veya güçlü statik bulgular · 3. Yürütme motorlarının OOP kapsamı · 4. Eksik sayılabilecek modern OOP öğeleri: tasarım karşısında gerçek uygulama · 5. Önerilen hedef mimari: OOP çekirdeğini tekleştirme · 6. Uygulama iş emri sırası ve kabul sınamaları · 7. Her motor için zorunlu test matrisi  
### UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md
`uxb/docs/tasarim/UXB_S555_COKLU_KALITIM_B_VE_CAKISMA_DENETIMI_20261016_TR.md` · 2026-10-16 · 17 KB  
**S-555: Çoklu kalıtım (B seçeneği) ve çakışma denetimi anahtar sözcükleri**  
**Tarih:** 2026-10-16 · **Yazan:** Claude · **Durum:** `ACIK-TASARIM-KARARI-KAYITLI` (Mete: "B ile devam") **İlgili kayıtlar:** S-555 (çoklu kalıtım), S-556 … S-560 (arayüz mirası, iç içe sınıf, sınıf sabiti, arayüzde gövde, kurucu aşırı yükü), S-484 (`THIS`/`ME`), S-487 (`SUPER(...)`), S-360 (`ABSTRACT/FINAL/SEALED...  
Bölümler: 1. Karar ve Mete'nin fikri · 2. Sade anlatım (okuyan için) · 3. Kurallar · 4. Sözdizimi · 5. Örnekler · 6. Bugünkü durum (ölçüm: `bin\uxb_kilavuz_20261014_0253.exe`, altı yol, 2026-10-16) · 7. Uygulama planı (aşamalar, kabul ölçütleriyle) · 8. Kabul testleri (her biri altı yolda; beklenen çıktı kayıtlı)  
S-kayıtları: S-360, S-382, S-484, S-485, S-486, S-487, S-555, S-556, S-560, S-572, S-574, S-576, S-587  
### UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md
`uxb/docs/tasarim/UXB_S550_S551_DATA_READ_RESTORE_VE_VERI_SABITLERI_20261015_TR.md` · 2026-10-15 · 19 KB · ◇ HEDEF ×2  
**DATA / READ / RESTORE (etiketli) ve Python tarzı veri sabitleri: tasarım sözleşmesi**  
**Tarih:** 2026-10-15 · **Hazırlayan:** Claude (tasarım ve belgeleme) · **Karar sahibi:** Mete · **Durum:** tasarım onaylandı, **uygulanmadı** · **Uygulama:** Codex (kaynak) · **Doğrulama:** Claude (altı yolda, değer düzeyinde) · **Kayıtlar:** S-550 (`DATA`/`READ`/`RESTORE`), S-551 (veri sabitleri); ilgili: S-552 (`...  
Bölümler: 0. Mete'nin kararı · 1. Kapsam · 2. Bugünkü durum (ölçüm: `bin\uxb_kilavuz_20261014_0253.exe`, altı yol, 2026-10-15) · 3. Bölüm A: `DATA`, `READ`, `RESTORE` (etiketli) · 4. Bölüm B: Python tarzı veri sabitleri (S-551) · 5. Uygulama sırası ve ön koşullar · 6. Mete'ye ait olmayan, benim koyduğum varsayılanlar (değişebilir)  
S-kayıtları: S-157-L, S-326, S-409, S-410, S-495, S-500, S-545, S-549, S-550, S-551, S-552, S-566, S-567, S-568  
### UXB_S544_S549_S564_DECLARE_DOSYA_TUTAMACI_NULL_20261015_TR.md
`uxb/docs/tasarim/UXB_S544_S549_S564_DECLARE_DOSYA_TUTAMACI_NULL_20261015_TR.md` · 2026-10-15 · 14 KB · ◇ HEDEF ×3  
**Onaylanan kararların uygulama sözleşmesi: sıkı `DECLARE`, tipli dosya tutamacı ve `FREEFILE`, `NULL` ve `NOTHING`**  
**Tarih:** 2026-10-15 · **Hazırlayan:** Claude (tasarım ve belgeleme) · **Karar sahibi:** Mete · **Durum:** kararlar verildi, **uygulanmadı** · **Uygulama:** Codex (kaynak) · **Doğrulama:** Claude (altı yolda, değer düzeyinde) · **Kayıtlar:** S-544, S-548, S-549, S-554, S-564 (ilgili: S-395, S-545, S-555, S-326)  
Bölümler: 0. Mete'nin kararları (2026-10-15, akşam) · 1. Sıkı `DECLARE` kuralı (S-544) · 2. Tipli dosya tutamacı ve `FREEFILE` (S-549, S-548) · 3. `NULL` ve `NOTHING` (S-564) · 4. `NONE` ve `NODE` (S-554): eklenmeyecek · 5. Çoklu kalıtım (S-555): karar verildi, B (bkz. Bölüm 7) · 6. Uygulama sırası önerisi (Codex karar verir) · 7. 2026-10-16 eki: iki öneri kabul edildi, çoklu kalıtım kararı verildi  
S-kayıtları: S-326, S-329, S-360, S-395, S-485, S-487, S-544, S-545, S-548, S-549, S-553, S-554, S-555, S-564, S-574  
### UXB_S510_S511_S512_F32_DEGER_PARITESI_20261014_TR.md
`uxb/docs/tasarim/UXB_S510_S511_S512_F32_DEGER_PARITESI_20261014_TR.md` · 2026-10-14 · 4 KB  
**UXB S-510/S-511/S-512: F32 değer saklama, dönüşüm ve x64 parity**  
**Tarih:** 2026-10-14 **Sahip:** Codex **Durum:** Uygulandı ve AST/MIR/MIR-x64/AST-x64/JS kanıtıyla doğrulandı  
Bölümler: Tasarım sözleşmesi · Sorunların ortak kökü · Uygulama · Kabul fixture'ı · Kapsam sınırı ve sonraki halka  
S-kayıtları: S-510, S-511, S-512  
### UXB_S508_FIX_TYPE_20261014_TR.md
`uxb/docs/tasarim/UXB_S508_FIX_TYPE_20261014_TR.md` · 2026-10-14 · 1 KB  
**UXB S-508: FIX builtin statik turu**  
`FIX(x)` sayisal girdiyi sifira dogru keser ve statik sonucu `I32`'dir. Sonuc degiskene atanabilir, aritmetik ifadeye girebilir ve baska bir sayisal donusumun girdisi olabilir.  
Bölümler: Karar · Kok neden · Uygulama · Kanit  
S-kayıtları: S-508  
### UXB_S503_F32_STORAGE_20261014_TR.md
`uxb/docs/tasarim/UXB_S503_F32_STORAGE_20261014_TR.md` · 2026-10-14 · 1 KB  
**UXB S-503: F32 saklama siniri ve dizi paritysi**  
Bir deger `F32` degiskenine DIM baslangici, normal atama veya F32 dizi elemani saklamasi ile girdiginde tek duyarlikta yuvarlanir. Yazdirma da scalar F32 ile ayni yedi anlamli hane kuralini kullanir.  
Bölümler: Karar · Kok neden · Uygulama · Kanit  
S-kayıtları: S-503  
### UXB_S502_F32_ARRAY_DIRECT_20261014_TR.md
`uxb/docs/tasarim/UXB_S502_F32_ARRAY_DIRECT_20261014_TR.md` · 2026-10-14 · 0 KB  
**UXB S-502: F32 dizi elemaninin dogrudan kullanimi**  
`F32` dizi elemani, `PRINT`, `STR` veya `F64(...)` baglaminda dogrudan kullanildiginda scalar F32 ile ayni deger ve metin sozlesmesini korur.  
Bölümler: Karar · Kok neden · Uygulama · Kanit  
S-kayıtları: S-150, S-502  
### UXB_S500_LIBTYPE_TANI_SOZLESMESI_20261014_TR.md
`uxb/docs/tasarim/UXB_S500_LIBTYPE_TANI_SOZLESMESI_20261014_TR.md` · 2026-10-14 · 1 KB  
**uXBasic S-500: birinci sınıf kütüphane tipi tanı sözleşmesi**  
**Tarih:** 2026-10-14 **Durum:** Uygulandı ve doğrulandı **Kapsam:** provider hedef kapısı ve provider çalışma zamanı hataları  
Bölümler: Sorun · Uygulanan sözleşme · Kod ve kanıt  
S-kayıtları: S-500, S-501  
### UXB_S464_BOTH_KARSILASTIRMA_KAPISI_20261014_TR.md
`uxb/docs/tasarim/UXB_S464_BOTH_KARSILASTIRMA_KAPISI_20261014_TR.md` · 2026-10-14 · 2 KB  
**uXBasic S-464: AST/MIR BOTH karşılaştırma kapısı**  
**Tarih:** 2026-10-14 **Durum:** Uygulandı; canlı eşleşme ve başarısızlık yolları doğrulandı **Kapsam:** `run --interpreter-backend BOTH`  
Bölümler: Sorun · Bağlayıcı sözleşme · Uygulama · Kanıt  
S-kayıtları: S-459, S-460, S-464  
### UXB_S459_S460_KARISIK_STRING_SAYI_TIP_KAPISI_20261014_TR.md
`uxb/docs/tasarim/UXB_S459_S460_KARISIK_STRING_SAYI_TIP_KAPISI_20261014_TR.md` · 2026-10-14 · 3 KB  
**UXB S-459/S-460: karışık STRING ve sayısal operandlar**  
**Tarih:** 2026-10-14 **Sahip:** Codex **Durum:** Uygulandı ve altı üretim/yürütme yüzeyinde doğrulandı  
Bölümler: Karar · Kök sorun · Uygulama · Kabul kanıtı · Kapsam sınırı  
S-kayıtları: S-459, S-460  
### UXB_S219_ROTATE_WIDTH_20261014_TR.md
`uxb/docs/tasarim/UXB_S219_ROTATE_WIDTH_20261014_TR.md` · 2026-10-14 · 1 KB  
**UXB S-219: ROL/ROR Tür Genişliği ve İşaretlilik**  
`ROL` ve `ROR`, sol operandın statik tamsayı tür genişliğinde döndürülür. `U8/I8`, `U16/I16` ve `U32/I32` için bit halkası sırasıyla 8, 16 ve 32 bittir; sonuç signed türlerde iki'nin tümleyeni olarak, unsigned türlerde işaretsiz olarak gözlenir. Döndürme sayısı aynı genişlik maskesiyle normalize edilir.  
Bölümler: Kapsam · Kök neden · Uygulama · Kabul kanıtı  
S-kayıtları: S-219  
### UXB_S134_B4_2_PROVIDER_CAPABILITY_METADATA_20261014_TR.md
`uxb/docs/tasarim/UXB_S134_B4_2_PROVIDER_CAPABILITY_METADATA_20261014_TR.md` · 2026-10-14 · 2 KB  
**UXB S-134 B4.2 Provider Capability Metadata Kapi Karari**  
Tarih: 2026-10-14 Sorumlu: Codex Durum: Uygulandi ve dogrulandi  
Bölümler: Karar · Uygulama · Kanit · Acik sinir  
S-kayıtları: S-134  
### UXB_S134_B4_1_PROVIDER_OPERATION_ABI_20261014_TR.md
`uxb/docs/tasarim/UXB_S134_B4_1_PROVIDER_OPERATION_ABI_20261014_TR.md` · 2026-10-14 · 3 KB  
**UXB S-134 B4.1 Provider Operation ABI Kapi Karari**  
Tarih: 2026-10-14 Sorumlu: Codex Durum: Uygulandi ve dogrulandi  
Bölümler: Amac · Uygulanan registry matrisi · Canonical tani · Kaynak ve test kaniti · Kapsam siniri ve sonraki is  
S-kayıtları: S-134  
### UXB_S134_B3_LIFECYCLE_LOWERING_20261014_TR.md
`uxb/docs/tasarim/UXB_S134_B3_LIFECYCLE_LOWERING_20261014_TR.md` · 2026-10-14 · 3 KB  
**UXB S-134 B3 Lifecycle Lowering Karari**  
Tarih: 2026-10-14 Sorumlu: Codex Durum: MIR canonical lowering ve MIR provider kabul yolu tamamlandi  
Bölümler: Kapsam · Uygulanan lowering yuzeyleri · Kaynak degisiklikleri · Kanit · Acik sinirlar  
S-kayıtları: S-134  
### UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md
`uxb/docs/tasarim/UXB_GENEL_VERI_TIPI_VERI_YAPISI_VE_BIRINCI_SINIF_KUTUPHANE_TIPI_SISTEMI_20261014_TR.md` · 2026-10-14 · 48 KB  
**uXBasic Genel Veri Tipi, Veri Yapisi ve Birinci Sinif Kutuphane Tipi Sistemi**  
**Tarih:** 2026-10-14 **Durum:** Tasarim karari ve uygulama plani **Kapsam:** `uxb/` aktif derleyicisi, canonical MIR, native x64, AST/MIR yorumlayicisi, JS, WAT/WASM ve birinci sinif kutuphane tipleri  
Bölümler: 1. Temel mimari karari · 2. Mevcut kaynakla uzlastirma · 3. Birlesik tip modeli · 4. Tum mevcut veri tipi aileleri · 5. StorageDescriptor ve linear memory modeli · 6. String ve metin bellek sozlesmesi · 7. Veri yapilari ve koleksiyon protokolleri · 8. Birinci sinif kutuphane tipi sozlesmesi  
### uXBasic WASM hedefi Metinler için doğrusal bellek mimarisi.md
`uxb/docs/tasarim/uXBasic WASM hedefi Metinler için doğrusal bellek mimarisi.md` · 2026-10-13 · 18 KB  
**uXBasic WASM hedefi: Metinler için doğrusal bellek mimarisi**  
Benim önerim: uXBasic'in WASM hedefinde metinler, UTF-8 kodlamasıyla doğrusal bellekte saklanmalı; metin değişkenleri ise adres ve uzunluk bilgisi taşıyan bir yapı üzerinden yönetilmelidir.  
Bölümler: 1. WASM'da metinler neden özel bellek yönetimi gerektirir? · 2. Metin değişkeninin bellekteki gösterimi · `ptr` metnin bellek adresini verir. · `byte_len` metin içindeki `0` baytından etkilenmeden uzunluğu belirler. · `capacity` her eklemede yeniden bellek ayırmayı önlemeye yardımcı olur. · 3. Bellek yönetimi nasıl çalışmalı? · 4. Türkçe karakterler ve LEN meselesi · `LEN` Unicode kod noktalarını sayar.  
### UXB_S506_FLOAT_TO_INTEGER_TRUNCATION_20261013_TR.md
`uxb/docs/tasarim/UXB_S506_FLOAT_TO_INTEGER_TRUNCATION_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-506: ondalık değerden tamsayıya dönüşümde sıfıra doğru kesme**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve AST/MIR/native/JS kanıtıyla doğrulandı  
Bölümler: Sorun · Düzeltme · Kanıt · Açık sınır  
S-kayıtları: S-480, S-506  
### UXB_S505_UNARY_COMPARISON_RESULT_20261013_TR.md
`uxb/docs/tasarim/UXB_S505_UNARY_COMPARISON_RESULT_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-505: karşılaştırmaya uygulanan tekli eksinin kanonik sonucu**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve desteklenen hedeflerde doğrulandı  
Bölümler: Sorun · Düzeltme · Kanıt · Açık sınır  
S-kayıtları: S-150, S-505  
### UXB_S504_FLOAT_COMPARE_RESULT_TYPE_20261013_TR.md
`uxb/docs/tasarim/UXB_S504_FLOAT_COMPARE_RESULT_TYPE_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-504: ondalık karşılaştırma sonucunun Boolean türü**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve AST/MIR/native/JS kanıtıyla doğrulandı  
Bölümler: Sorun · Düzeltme · Kanıt  
S-kayıtları: S-446, S-504  
### UXB_S499_LIBTYPE_HEDEF_PROVIDER_KAPISI_20261013_TR.md
`uxb/docs/tasarim/UXB_S499_LIBTYPE_HEDEF_PROVIDER_KAPISI_20261013_TR.md` · 2026-10-13 · 3 KB  
**S-499 Birinci Sınıf Kütüphane Tipi Hedef Provider Kapısı**  
Tarih: 2026-10-13 Durum: Uygulandı ve doğrulandı  
Bölümler: Sorun · Uygulanan sözleşme · Tanı sözleşmesi · Doğrulama  
S-kayıtları: S-499  
### UXB_S498_RUNTIME_DIAGNOSTICS_PERSISTENCE_20261013_TR.md
`uxb/docs/tasarim/UXB_S498_RUNTIME_DIAGNOSTICS_PERSISTENCE_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-498: çalışma anı tanılarının yapılandırılmış kaydı**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve AST/MIR kanıtıyla doğrulandı  
Bölümler: Sorun · Düzeltme · Kanıt  
S-kayıtları: S-498  
### UXB_S497_FIELD_BITWISE_ASSIGNMENT_20261013_TR.md
`uxb/docs/tasarim/UXB_S497_FIELD_BITWISE_ASSIGNMENT_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-497: alanlara bit işlemi atamasının parser onarımı**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve altı yüzeyli odak testiyle doğrulandı  
Bölümler: Sorun · Düzeltme · Kanıt  
S-kayıtları: S-443, S-497  
### UXB_S485_OOP_BASE_CONSTRUCTOR_CHAIN_20261013_TR.md
`uxb/docs/tasarim/UXB_S485_OOP_BASE_CONSTRUCTOR_CHAIN_20261013_TR.md` · 2026-10-13 · 2 KB  
**UXB S-485: örtük taban kurucu zinciri**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Sıfır-parametreli zincir uygulandı ve doğrulandı; parametreli zincir açık  
Bölümler: Kapsam · Uygulama · Kanıt · Açık sınır  
S-kayıtları: S-484, S-485, S-486, S-487  
### UXB_S483_OOP_SEMANTIK_GUARD_20261013_TR.md
`uxb/docs/tasarim/UXB_S483_OOP_SEMANTIK_GUARD_20261013_TR.md` · 2026-10-13 · 1 KB  
**UXB S-483 OOP semantik sınır kapıları**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Kısmi uygulandı ve doğrulandı  
Bölümler: Kapsam · Uygulama · Kanıt · Açık devam halkası  
S-kayıtları: S-483, S-484, S-485, S-487  
### UXB_S480_AST_GERILEME_GERI_BAGLAMA_20261013_TR.md
`uxb/docs/tasarim/UXB_S480_AST_GERILEME_GERI_BAGLAMA_20261013_TR.md` · 2026-10-13 · 3 KB  
**UXB S-480 AST gerileme geri bağlama ve çalışma zamanı sınırları**  
**Tarih:** 2026-10-13 **Sahip:** Codex **Durum:** Uygulandı ve odak testleriyle doğrulandı  
Bölümler: Amaç · Uygulanan düzeltmeler · Kanıt · Kapsam ve açık sınır  
S-kayıtları: S-479, S-480, S-481  
### UXB_S446_F32_MOTOR_PARITY_20261013_TR.md
`uxb/docs/tasarim/UXB_S446_F32_MOTOR_PARITY_20261013_TR.md` · 2026-10-13 · 1 KB  
**S-446 — F32 motor parity halkası**  
**Durum:** YAPILDI-DOGRULANDI **Tarih:** 2026-10-13 **Kapsam:** AST yorumlayıcı, canonical MIR yorumlayıcı, MIR-x64 ve JS/Node  
Bölümler: Sorun · Uygulanan sözleşme · Değişen katmanlar · Doğrulama · Kapsam sınırı  
S-kayıtları: S-446  
### UXB_S445_DLL_ARGUMENT_TYPE_LIST_TANI_20261013_TR.md
`uxb/docs/tasarim/UXB_S445_DLL_ARGUMENT_TYPE_LIST_TANI_20261013_TR.md` · 2026-10-13 · 2 KB  
**S-445 — CALL(DLL) bilinmeyen argüman tip listesinin ortak reddi**  
**Durum:** YAPILDI-DOGRULANDI **Tarih:** 2026-10-13 **Kapsam:** AST, canonical MIR, MIR-x64, JS ve WAT/WASM derleme girişleri  
Bölümler: Sorun · Uygulanan sözleşme · Değişen katmanlar · Doğrulama · Kapsam sınırı  
S-kayıtları: S-445  
### UXB_S444_JS_UNCAUGHT_EXCEPTION_BOUNDARY_20261013_TR.md
`uxb/docs/tasarim/UXB_S444_JS_UNCAUGHT_EXCEPTION_BOUNDARY_20261013_TR.md` · 2026-10-13 · 2 KB  
**S-444 — JS yakalanmayan THROW/ASSERT sınırı**  
**Durum:** YAPILDI-DOGRULANDI (üst düzey yakalanmayan hata sınırı) **Tarih:** 2026-10-13 **Kapsam:** JavaScript üretimi ve Node çalıştırması  
Bölümler: Sorun · Uygulanan düzeltme · Doğrulama · Kapsam sınırı · Kabul kararı  
S-kayıtları: S-444  
### UXB_S443_MAGIC_BITWISE_OPERATOR_MIR_COVERAGE_20261013_TR.md
`uxb/docs/tasarim/UXB_S443_MAGIC_BITWISE_OPERATOR_MIR_COVERAGE_20261013_TR.md` · 2026-10-13 · 1 KB  
**uXBasic S-443 MAGIC bitwise operator ve AST-MIR coverage duzeltmesi**  
Tarih: 2026-10-13 Sorumlu: Codex Durum: YAPILDI-DOGRULANDI  
Bölümler: Sorunun gercek sekli · Uygulanan karar · Kabul testi · Kalan MAGIC yuzeyi  
S-kayıtları: S-443  
### UXB_S442_UNION_ORTAK_BELLEK_MIR_20261013_TR.md
`uxb/docs/tasarim/UXB_S442_UNION_ORTAK_BELLEK_MIR_20261013_TR.md` · 2026-10-13 · 4 KB  
**uXBasic S-442 UNION Ortak Bellek ve Canonical MIR Halkasi**  
Tarih: 2026-10-13 Sorumlu: Codex Durum: KISMEN-YAPILDI-DOGRULANDI  
Bölümler: Sorunun gercek sekli · Baglayici MIR sozlesmesi · Lowering kurallari · Backend karsiliklari · Kanit · Acik takip  
S-kayıtları: S-442  
### UXB_S441_CONST_YAZMA_TANI_DIKEYI_20261013_TR.md
`uxb/docs/tasarim/UXB_S441_CONST_YAZMA_TANI_DIKEYI_20261013_TR.md` · 2026-10-13 · 2 KB  
**uXBasic S-441 CONST Yazma Tani Dikey Halkasi**  
Tarih: 2026-10-13 Sorumlu: Codex Durum: YAPILDI-DOGRULANDI  
Bölümler: Karar · Uygulama · Kanit · Sinir  
S-kayıtları: S-440, S-441  
### UXB_S440_ORtak_Cagri_Tanisi_20261013_TR.md
`uxb/docs/tasarim/UXB_S440_ORtak_Cagri_Tanisi_20261013_TR.md` · 2026-10-13 · 1 KB  
**uXBasic S-440: Ortak Parantezli Cagri Sozlesmesi**  
`SUB`, `FUNCTION` ve metot cagrilari uXBasic kaynak yuzeyinde parantezli yazilir. `Selam("Ayse")`, `o.Selam()` ve acik `CALL Selam("Ayse")` gecerlidir. `Selam`, `Selam "Ayse"`, `o.Selam` ve `o.Yaz 5` bir dil ozelligi degildir; sessizce yok sayilmaz ve derleme hatasi verir.  
Bölümler: Karar · Uygulama noktasi · Tanilama sozlesmesi · Kabul kaniti · Acik sinir  
S-kayıtları: S-440  
### UXB_S410_LIBTYPE_TANI_DIKEY_HALKA_20261011_TR.md
`uxb/docs/tasarim/UXB_S410_LIBTYPE_TANI_DIKEY_HALKA_20261011_TR.md` · 2026-10-11 · 3 KB  
**UXB S410 Library Type Tani Dikey Halkasi**  
2026-10-11 tarihinde motor sadelestirme onerisi (S-409/T09) kabul edilmedi. AST, MIR, MIR-x64, AST-x64, JS ve WAT/WASM uretim yollari korunur. Bir komutun tasarim disi bir hedefte calismamasi, hedefe gore sessizce farkli davranis yerine ortak tanimlanmis bir diagnostic code ile bildirilmelidir.  
Bölümler: Baglayici karar · Bu halkanin kapsami · Kaynak degisiklikleri · Kanit · Acik kalanlar  
S-kayıtları: S-409, S-410  
### UXB_S404_MANIFEST_PAKET_STANDARDI_20261011_TR.md
`uxb/docs/tasarim/UXB_S404_MANIFEST_PAKET_STANDARDI_20261011_TR.md` · 2026-10-11 · 1 KB  
**uXBasic birinci sinif kutuphane tipi manifest paket standardi**  
Tarih: 2026-10-11 Durum: Kismen uygulandi, S-404 acik  
Bölümler: Uygulanan sozlesme · Provider siniri · Kanit · Sonraki halka  
S-kayıtları: S-404  
### UXB_MOTOR_SADELESTIRME_20261010_TR.md
`uxb/docs/tasarim/UXB_MOTOR_SADELESTIRME_20261010_TR.md` · 2026-10-10 · 7 KB  
**uXBasic durum ve motor sadeleştirme değerlendirmesi**  
Tarih: 2026-10-10, Codex. Mimari bölümü öneridir; motor kaldırma veya kullanıcı komutlarının davranışını değiştirme kararı alınmış değildir. Mete'nin son mesajındaki durum ve mimari tartışması isteğine yanıt olarak hazırlanmıştır.  
Bölümler: Doğrulanmış çalışma durumu · Harita ve kaynak kanıtı · Önerilen sadeleştirme · Geçiş sınırı ve kabul  
S-kayıtları: S-194  
### UXB_ONERILER_UYGULAMA_20261007_TR.md
`uxb/docs/tasarim/UXB_ONERILER_UYGULAMA_20261007_TR.md` · 2026-10-07 · 9 KB  
**uXBasic — önerilerin uygulanması, 7 Ekim 2026**  
Bu kayıt, `UXB_INCELEME_KARAR_ONERILERI_20261006_TR.md` belgesinin uygulama sonucudur. Mete'nin “sorunları çözmeye önerilenlerle devam et” talimatı önerilen yönü yetkilendirir. Önceki kararlar korunur; belgede anlatılan alternatifler seçilmiş sayılmaz. Genel compiler tamamlama hedefi hâlâ açıktır.  
Bölümler: Yapılan değişiklikler · Kabul kanıtları · Derleme ve geri dönüş · Açık işler  
S-kayıtları: S-083, S-132, S-166, S-176, S-185, S-191, S-194, S-195, S-196  
### UXB_KALAN_ISLER_UYGULAMA_20261007_TR.md
`uxb/docs/tasarim/UXB_KALAN_ISLER_UYGULAMA_20261007_TR.md` · 2026-10-07 · 14 KB  
**uXBasic — kalan işlerin uygulama kaydı, 2026-10-07**  
Mete'nin “uygulamada kalan işleri de tamamla, önerilere göre devam et” talimatıyla 2026-10-06 karar önerileri uygulanıyor. Bu kayıt önceki araştırmayı ve kanıtları tamamlar; bütün derleyicinin tamamlandığı anlamına gelmez. Geliştirme sorumlusu Codex.  
Bölümler: Doğrulanan sonuçlar · Uygulama sırasında bulunan ek hatalar · Kapanmamış kapsamlar · Tanı şeması bakımı · Yayın durumu · Son yayın ve kapsamlı kabul kaydı  
S-kayıtları: S-174, S-176, S-182, S-186, S-189, S-193, S-194, S-198, S-200, S-201, S-202  
### UXB_TEK_SORUMLU_KONSOLIDASYON_20261006_TR.md
`uxb/docs/tasarim/UXB_TEK_SORUMLU_KONSOLIDASYON_20261006_TR.md` · 2026-10-06 · 9 KB  
**uXBasic tek sorumlu konsolidasyonu**  
Tarih: 2026-10-06. Sorumlu: Codex. Mete'nin bu tarihteki talimatıyla eski ajan paylaşımı sona ermiştir. Eski CLAIM ve devir kayıtları tarihsel kanıttır. Kaynak ve belge silinmez. Mevcut değişiklikler korunur.  
Bölümler: Okuma ve karşılaştırma · Tasarım ile kaynak arasındaki başlıca açık sınırlar · Bu çalışmanın uygulama halkası · Az token ile devam etme · Taze test kayıtları  
S-kayıtları: S-030, S-112, S-113, S-122, S-123, S-134, S-135, S-136, S-146, S-150, S-153, S-157-L, S-159-L, S-166, S-169, S-170, S-172, S-173, S-175, S-178 … (+10)  
### UXB_INCELEME_KARAR_ONERILERI_20261006_TR.md
`uxb/docs/tasarim/UXB_INCELEME_KARAR_ONERILERI_20261006_TR.md` · 2026-10-06 · 28 KB  
**uXBasic inceleme ve karar önerileri**  
Mete için hazırlayan Codex. Tarih 6 Ekim 2026. Araştırma ve karar hazırlığı belgesi.  
Bölümler: Araştırmanın kapsamı ve kanıt sınırı · Çalıştırmaların sonucu · Bellek uyarısının araştırılması · Hata merkezi ve iki dil · Dil yüzeyindeki karar önerileri · Önceden kabul edilen tasarımların tamamlanması · Planlamaya geçerken kullanılacak öncelikler · Kanıt dosyaları ve ekler  
S-kayıtları: S-004, S-031, S-041, S-052, S-056, S-075, S-085, S-090, S-094, S-105, S-111, S-112, S-113, S-114, S-115, S-122, S-123, S-134, S-135, S-136 … (+16)  
### UXB_YEREL_UZMAN_PLANI_20260928_TR.md
`uxb/docs/tasarim/UXB_YEREL_UZMAN_PLANI_20260928_TR.md` · 2026-09-28 · 3 KB  
**uXBasic yerel uzmanı ("kardeş") — plan (2026-09-28)**  
**Amaç:** Bulutta çalışan ajanların (Claude, Codex, Gemini, Kimi, OpenClaw) yanında, **Mete'nin bilgisayarında, çevrimdışı** çalışan bir uXBasic uzmanı: uXBasic kaynak kodunu ve dil komutlarını bilen, test ve program yazmaya yardım eden, ileride VS Code eklentisi olacak yerel akıllı asistan. İlke: uXBasic insanlar k...  
Bölümler: Aşama 1 — Bilgi tabanı (bulut ajanlarının ürettiğinden) · Aşama 2 — Arama (RAG) · Aşama 3 — Derleyici hakem (kalite döngüsü) · Aşama 4 — VS Code eklentisi · Aşama 5 — Gerçek eğitim (ince ayar, sonra) · "Yapay zekâ için dil" ilkeleri (dil tasarımına geri besleme) · Sıra  
### uxbasic bellek tasarimi  ve coklu is modeli yeni gelistirmeler 24.09.26.md
`uxb/docs/tasarim/uxbasic bellek tasarimi  ve coklu is modeli yeni gelistirmeler 24.09.26.md` · 2026-09-25 · 305 KB  
**Sorun nereden çıkıyor?**  
Mete abi, S-030’daki mesele artık **“THREAD ve PARALEL gerçekten eşzamanlı çalışsın mı?”** değil. O kısmı zaten kararlaştırdık. Açık kalan konu, **başlatılan görevi programcının daha sonra nasıl yöneteceği ve sonucunu nasıl alacağı**.  
Bölümler: S-030'un şu anki gerçek durumu · Bugünkü SLOT aslında ne? · Ben burada bir şeyi artık net kilitlerdim · Dolayısıyla kaldırmak istediğim şey bu değildi · Ama aynı isim birden fazla ailede varsa? · SLOT sözdizimini böyle kilitleyebiliriz · 1. Önce kavramları kesin ayıralım · Son kararları kısa biçimde  
S-kayıtları: S-030, S-056  
### UXB_S146_GOREV_PAYLASIMLI_VERI_ONERISI_20260925_TR.md
`uxb/docs/tasarim/UXB_S146_GOREV_PAYLASIMLI_VERI_ONERISI_20260925_TR.md` · 2026-09-25 · 46 KB  
**S-146 — Görevler Arası Paylaşılan Veri: Tasarım Önerisi**  
Tarih: 2026-09-25 · Hazırlayan: Claude 1 · Durum: **D1–D6 KARARLANDI (Mete, 2026-09-25)** — Claude itirazları/ek maddeleri belgenin sonunda (§8); İ1, İ2 ve İ3 için Mete onayı bekleniyor · S-030 Faz 2'nin ön koşulu  
Bölümler: 1. Bugünkü durum (2026-09-25) · 2. K3'ün derleyici kuralları (Faz 2'den ÖNCE semantik katmanda, tüm motorlarda aynı) · 3. Açık paylaşım modeli önerisi (K3'ün "SHARED/ATOMIC/MUTEX benzeri açık paylaşım" maddesi · 4. Hedefler arası karşılık · 5. Faz 2 çalışma zamanı gereksinimleri (kayıt; bu belgenin kararlarıyla birlikte uygulanır · 6. Karar soruları (Mete) · D1: Geçişli görev güvenliği kesinlikle olacak · 1. “S-146 D1-D6 hangileri kilitlendi?”  
S-kayıtları: S-030, S-056, S-134, S-146, S-149, S-156, S-160, S-161, S-162, S-163  
### UXB_S030_FAZ2A_NATIVE_ASYNC_PLANI_20260925_TR.md
`uxb/docs/tasarim/UXB_S030_FAZ2A_NATIVE_ASYNC_PLANI_20260925_TR.md` · 2026-09-25 · 8 KB  
**S-030 Faz 2A — Native x64'te Gerçek Eşzamanlı Görevler: Bulgular ve Uygulama Planı**  
Tarih: 2026-09-25 · Hazırlayan: Claude 1 · Durum: **PLAN — uygulama sırası bu belgeye göre** Ön koşullar tamam: S-030 Faz 1/1B (AST + canonical MIR senkron referans), S-149 `TASK OF T`, S-146 izolasyon denetimi (R1–R6, geçişli etki analizi; `tests/task_model` 188/188).  
Bölümler: 1. Kodda bulunan durum (2026-09-25 incelemesi) · 2. Tasarım · 3. Uygulama adımları (her adım kendi testiyle kapanır) · 4. Riskler · 5. Uygulama durumu (2026-09-25 sonu)  
S-kayıtları: S-030, S-146, S-149, S-156  
### uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24 (1).md
`uxb/docs/tasarim/uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24 (1).md` · 2026-09-24 · 31 KB  
**uXBasic Hedeflenen Sistem ve Kullanma Kılavuzu**  
**Belge tarihi:** 24 Eylül 2026 **Temel:** `uxb(23.09).zip` kaynak ağacı + uXBasic için birlikte kararlaştırılmış hedef tasarımlar **Belge türü:** Hedeflenen tam sistemin kullanım ve mimari kılavuzu  
Bölümler: 3.1 Tamsayılar · 3.2 Kayan nokta ve geniş duyarlık · 3.3 Metin · 3.4 Sistem ve çalışma zamanı tipleri · 5.1 LIST · 5.2 DICT · 5.3 SET · 5.4 TYPE / STRUCT / UNION  
### UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md
`uxb/docs/tasarim/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md` · 2026-09-24 · 50 KB  
**uXBasic Birleşik Önişlemci + REM Meta + MIR Sistemi**  
Kaynak temeli: `uxb(23.09)(1).zip` (23.09.2026 kaynak ağacı)  
Bölümler: 1. Kaynak koddan çıkan kesin sonuç · 2. Karar: A/B komut kümeleri kaldırılmalı, önişlemci tekleştirilmeli · 3. PP seçicisi dışındaki mevcut %% komutları korunur · 4. REM %% meta komutları: önişlemcinin yerine değil, derleme modelinin üzerine · 5. REM %% dilini küçük tut · 6. PreprocessResult ile MetaRegistry ayrılmalı · 7. MIR gerçek merkez olmalı, ama hangi MIR? · 8. Dört motor/arka uç açısından tek sözleşme  
S-kayıtları: S-030, S-031, S-136, S-283, S-286, S-321, S-403, S-404, S-405  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_DESIGN_FROZEN_R1/kaynaklar/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/KAYNAK/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/KAYNAK/UXB_META_PREPROCESSOR_MIR_YENIDEN_YAPILANDIRMA_20260924.md`  
### UXB_KOD_TASARIM_UZLASTIRMA_DENETIMI_20260924_TR.md
`uxb/docs/tasarim/UXB_KOD_TASARIM_UZLASTIRMA_DENETIMI_20260924_TR.md` · 2026-09-24 · 16 KB  
**uXBasic Kod-Tasarım Uzlaştırma Denetimi**  
Tarih: 2026-09-24 Kapsam: canlı `uxb` kaynak ağacı, `docs/tasarim`, `ai_koordinasyon` ve ortak test/koordinasyon kayıtları.  
Bölümler: Kanıt Ölçeği · Yönetici Özeti · 1. Birinci Sınıf Kütüphane Tipi · 2. S-148: DIM İlk Değer Denetimi · 3. S-149: TASK Sonucunun Statik Tipi · 4. Diğer Tasarım Alanlarının Kod Karşılığı · 5. Ajan ve Belge Uzlaştırması · 6. Tasarım Çelişkileri  
S-kayıtları: S-030, S-107, S-112, S-113, S-114, S-134, S-135, S-148, S-149, S-153  
### UXB_KARAR_DENETIMI_VE_BIRLESIK_KALAN_ISLER_20260924_TR.md
`uxb/docs/tasarim/UXB_KARAR_DENETIMI_VE_BIRLESIK_KALAN_ISLER_20260924_TR.md` · 2026-09-24 · 20 KB  
**uXBasic karar denetimi ve birlesik kalan isler**  
Tarih: 2026-09-24. Hazirlayan: Codex. Durum: kaynak ve kayit denetimi; asagidaki yeni oneriler Mete onayi olmadan kesin dil karari degildir.  
Bölümler: 1. Kapsam ve kanit siniri · 2. Gecerli yon ve yerine gecen kararlar · 3. Onay icin tasarim duzeltmeleri · 4. Sistemlerin birlesik durumu · 5. Benim iki halkamin gercek durumu · 6. Kayit tutarsizliklari ve kapanis disiplini · 7. Uygulama sirasi ve sahipler · 8. Hemen karar verilebilecek kisa paket  
S-kayıtları: S-030, S-074, S-075, S-078, S-083, S-085, S-086, S-090, S-091, S-092, S-094, S-096, S-107, S-111, S-112, S-113, S-115, S-117, S-118, S-122 … (+13)  
### UXB_S134_LIBRARY_TYPE_LIFECYCLE_20260923_TR.md
`uxb/docs/tasarim/UXB_S134_LIBRARY_TYPE_LIFECYCLE_20260923_TR.md` · 2026-09-23 · 10 KB  
**S-134: Kutuphane Tipi Yasam Dongusu, Halka B1**  
Tarih: 2026-09-23. Uygulama sahibi: Codex. Ust plan: `UXB_20260923_SISTEM_TASARIM_KARARLARI_MEVCUT_DURUM_VE_IS_PLANI_TR.md`, Halka B.  
Bölümler: Uygulanan Sozlesme · Dogrulama Kurallari · Eski Manifestler · Gercek Calisma Siniri · Kabul Testleri · Sonraki Halka · 2026-09-25 Guncel Uygulama Notu · 2026-09-27 B6 Alan Kopyasi Kaniti  
S-kayıtları: S-112, S-134  
### UXB_20260923_SISTEM_TASARIM_KARARLARI_MEVCUT_DURUM_VE_IS_PLANI_TR.md
`uxb/docs/tasarim/UXB_20260923_SISTEM_TASARIM_KARARLARI_MEVCUT_DURUM_VE_IS_PLANI_TR.md` · 2026-09-23 · 20 KB  
**uXBasic 2026-09-23 Sistem Tasarim Kararlari, Mevcut Durum ve Is Plani**  
Tarih: 2026-09-23 Hazirlayan: Codex Ana kaynaklar: paylasilan ChatGPT sohbeti (`UXBasic Bellek Tasarımı`), 20.09 tasarim belgeleri, canli `ai_koordinasyon` defterleri ve mevcut kod agaci.  
Bölümler: 0. Okuma Anahtari · 1. Ana Kimlik Karari · 2. Cekirdegin Bilmesi Gereken Sey · 3. Birinci Sinif Kutuphane Tipi Paketi · 4. Canonical MIR Ilkesi · 5. Canli Kod Durumu: Birinci Sinif Kutuphane Tipi · 6. Acik Halka: Kutuphane Tipi Yasam Dongusu · 7. RATIONAL Constructor ve `1 / 3` Karari  
S-kayıtları: S-030, S-056, S-069, S-094, S-107, S-108, S-112, S-113, S-114, S-119, S-124, S-125, S-126, S-130, S-131, S-132, S-134, S-135, S-136  
### uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md
`uxb/docs/tasarim/uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md` · 2026-09-20 · 19 KB  
**uXBasic 18.09 → JavaScript / WAT-WASM Tam Yüzey Matrisi**  
Kaynak: `uxb(18.09).zip` içindeki güncel `src`, `include/modules` ve `libsx` ağaçları.  
Bölümler: 1. Kesin kaynak sayımları · 2. JS / WAT-WASM ana uyumluluk matrisi · 3. Anahtar sözcük yüzeyi · 4. Operatör yüzeyi · 5. Tip kayıtlı yerleşik işlevler · 6. 35 kanonik veri tipi · 7. Veri yapıları · 8. 47 üst düzey kütüphane modülü  
Aynı içerik: `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R1/UXB_20261201_TASARIM_FINAL_R1/TARIHSEL/uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md`, `uxb/doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/TEMEL_R1/TARIHSEL/uXBasic_18_09_JS_WASM_Tam_Yuzey_Matrisi.md`  
### UXB_TASARIM_UBASIC_UXBASIC_TIP_SISTEMI_KARSILASTIRMA_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_UBASIC_UXBASIC_TIP_SISTEMI_KARSILASTIRMA_20260920_TR.md` · 2026-09-20 · 13 KB  
**1. İki dilin temel yaklaşımı**  
Bunu karşılaştırmak **çok faydalı**, çünkü UBASIC ile uXBasic aynı BASIC ailesinden geliyor ama tip sistemi açısından neredeyse iki farklı felsefeyi temsil ediyor.  
Bölümler: uXBasic için daha büyük fikir  
### UXB_TASARIM_TYPED_POINTER_VE_RAW_PTR_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_TYPED_POINTER_VE_RAW_PTR_20260920_TR.md` · 2026-09-20 · 12 KB  
**Senin hatırladığın tasarım farklı**  
Mete abi, **hatırladığın tasarım ile 18.09'da doğruladığımız mevcut uXBasic davranışı aynı değil.** Burada önemli bir ayrım yakaladın.  
Bölümler: `VARPTR` daha da ilginçleşir · Ama bir sorun çıkıyor · 6502 düşüncesiyle de çelişmek zorunda değil · Sonuç · Ek: Kullanıcının kabul ettiği tasarım metni 3 (birebir kopya) · **1. Kesin iterasyon sözleşmesi** · **2. Ham bellek erişimi sözleşmesi** · **3. Sistem neyi yapmak zorunda değildir?**  
### UXB_TASARIM_PTR_BYTE_ARITMETIGI_VE_ARRAY_STRIDE_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_PTR_BYTE_ARITMETIGI_VE_ARRAY_STRIDE_20260920_TR.md` · 2026-09-20 · 14 KB  
**1. Kaynak kodunun söylediği kesin şey**  
Evet. Bu kez ZIP'in içindeki **gerçek 18.09 kaynak kodunu doğrudan taradım**. Özellikle `src/type_binding`, çalışma zamanı, canonical-MIR, x64 kod üretimi ve `ai_koordinasyon` kayıtlarında pointer aritmetiğini çapraz kontrol ettim.  
Bölümler: En önemli keşif  
S-kayıtları: S-036, S-071  
### UXB_TASARIM_KUTUPHANE_TIPI_CEKIRDEK_TIPI_AYRIMI_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_KUTUPHANE_TIPI_CEKIRDEK_TIPI_AYRIMI_20260920_TR.md` · 2026-09-20 · 9 KB  
**Üç farklı yol var**  
Evet, **UBASIC'teki eksik matematiksel kavramları uXBasic'e kazandırmak iyi fikir.** Ama hepsini çekirdek veri tipi yapmak gerekmiyor. Kütüphane kullanmak da x64 assembly üretimini bozmak zorunda değil.  
Bölümler: 2. Sıradan kütüphane · Sonra derleyici iyileştirmesi devreye girer · Bunun UBASIC'ten daha genel bir sonucu olur  
### UXB_TASARIM_JS_WASM_KUTUPHANE_TIPI_BACKENDLER_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_JS_WASM_KUTUPHANE_TIPI_BACKENDLER_20260920_TR.md` · 2026-09-20 · 17 KB  
**1. Kaynakta gerçekten üç ciddi çıktı yolu var**  
Mete abi, bu yön değişikliği yerinde. **18.09 ZIP'ini yeniden açıp bu kez özellikle JavaScript, tarayıcı, WAT/WASM ve 47 modüllük kütüphane sistemini birlikte taradım.** Önceki genel incelemeden daha net bir tablo çıktı.  
Bölümler: Doğrudan JS üretilen alanlar  
S-kayıtları: S-051  
### UXB_TASARIM_F80_MEMORYREF_AUTO_KARARLARI_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_F80_MEMORYREF_AUTO_KARARLARI_20260920_TR.md` · 2026-09-20 · 15 KB  
**1. F80 kaç bayt olmalı?**  
İnceledim. Yüklediğin dosya doğrudan soru-cevap biçiminde değil; önceki incelemede kalan **açık sorunları ve karar bekleyen noktaları** sıralıyor. Özellikle bellek, OOP, yineleyici, paralellik, motor eşliği ve kütüphane sorunları belirtilmiş. Bunları karar sorularına dönüştürdüğümüzde cevaplarım şöyle.  
Bölümler: 2. Skaler `VARPTR` nasıl düzeltilmeli?  
S-kayıtları: S-071, S-072  
### UXB_TASARIM_6502_ADRESLEME_VE_PTR_ARITMETIGI_20260920_TR.md
`uxb/docs/tasarim/UXB_TASARIM_6502_ADRESLEME_VE_PTR_ARITMETIGI_20260920_TR.md` · 2026-09-20 · 9 KB  
**Asıl ilginç fikir: 6502'yi taklit etmeyelim, adresleme modelini genelleştirelim**  
Evet. **Düşünce deneyi olarak çok verimli**, fakat “6502'nin bütün adresleme modlarını PTR operatörlerine ekleyelim” şeklinde yaparsak dil gereksiz biçimde tuhaflaşır. Son 18.09 kaynağına baktım. Mevcut tür bağlama katmanı zaten bilinçli olarak şu modeli kilitlemiş:  
Bölümler: Fakat C'nin yoluna düşmemeliyiz  
S-kayıtları: S-071  
### UXB_BIRINCI_SINIF_KUTUPHANE_TIPI_TASARIM_PAKETI_20260920_TR.md
`uxb/docs/tasarim/UXB_BIRINCI_SINIF_KUTUPHANE_TIPI_TASARIM_PAKETI_20260920_TR.md` · 2026-09-20 · 7 KB  
**uXBasic Birinci Sinif Kutuphane Tipi Tasarim Paketi**  
Tarih: 2026-09-20  
Bölümler: Kaynak Belgeler · Birinci Sinif Kutuphane Tipi · Canonical MIR Ilkesi · Raw PTR ve Typed Pointer Ayrimi · 6502 Adresleme Modelinden Alinan Ders · UBASIC'ten Alinacak Ders · JS / WAT / WASM Tasarim Kuralı · Kod Gercekligiyle Iliskili Mevcut Durum  
S-kayıtları: S-096, S-112, S-113, S-114, S-115  

## uxb/docs/type

### UXB_TYPE_SYSTEM.md
`uxb/docs/type/UXB_TYPE_SYSTEM.md` · 2026-05-27 · 0 KB  
**UXB Type System**  
The type system normalizes BASIC aliases into canonical compiler types and blocks unresolved/error types from downstream stages.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_SYSTEM.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_SYSTEM.md`  
### UXB_TYPE_RULES.md
`uxb/docs/type/UXB_TYPE_RULES.md` · 2026-05-27 · 0 KB  
**UXB Type Rules**  
Expressions are inferred before lowering. Assignments, calls, returns and FFI signatures are checked before MIR/backend stages.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_RULES.md`  
### UXB_TYPE_FFI_SIGNATURE_RULES.md
`uxb/docs/type/UXB_TYPE_FFI_SIGNATURE_RULES.md` · 2026-05-27 · 0 KB  
**UXB FFI Signature Rules**  
DLL/API calls require a resolved signature before they can be marked implemented. Pointer and string pointer forms are target-gated.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_FFI_SIGNATURE_RULES.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type/UXB_TYPE_FFI_SIGNATURE_RULES.md`  

## uxb/docs/uxb_pck_book

### uxbasic_ogrenim_kilavuzu_20260915_TR.md
`uxb/docs/uxb_pck_book/docs_build/uxbasic_ogrenim_kilavuzu_20260915_TR.md` · 2026-09-15 · 185 KB  
**uXBasic Öğrenim Kılavuzu**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 15.09.2026 Güncel Baskı (12.06_1 çekirdeği + Eylül 2026 ekleri) · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
### 30_preprocessor_a_b_ve_hedefli_derleme.md
`uxb/docs/uxb_pck_book/docs_src/30_preprocessor_a_b_ve_hedefli_derleme.md` · 2026-09-06 · 8 KB  
**30. Preprocessor A/B ve Hedefli Derleme**  
uXBasic preprocessor, kaynak kodun derleyiciye gitmeden önceki aklını temsil eder. Normal komutlar program çalışırken davranır; preprocessor yönergeleri ise kaynak dosya daha lexer katmanına gitmeden önce çalışır. Bu yüzden `%%IF` ile `IF` aynı şey değildir. `IF` runtime karar yapısıdır; `%%IF` kaynak seçme yapısıdır.  
Bölümler: 30.1. Değer tanımlama · 30.2. Koşullu kaynak seçme · 30.3. Döngülü preprocess · 30.4. Hedef seçme · 30.5. HTML, CSS ve JS blokları · 30.6. WAT/WASM blokları · 30.7. Asset ve manifest ailesi · 30.8. Güvenlik ve kapı yönergeleri  
### 36_abi10_quickjs_wasmtime_strict_ek.md
`uxb/docs/uxb_pck_book/docs_src/36_abi10_quickjs_wasmtime_strict_ek.md` · 2026-07-27 · 0 KB  
**ABI10, QuickJS, Wasmtime ve Strict Üretim Eki**  
Bu ek eski bölümleri yeniden yazmaz; güncel üretim sözleşmesini tamamlar.  
### 35_dis_kutuphane_ornekleri_ve_kalite_kapisi.md
`uxb/docs/uxb_pck_book/docs_src/35_dis_kutuphane_ornekleri_ve_kalite_kapisi.md` · 2026-07-27 · 2 KB  
**Dış Kütüphane Örnekleri ve Kalite Kapısı**  
Native ve interpreter ABI10 pointer/string round-trip: AST, MIR ve x64 AST/MIR. QuickJS native smoke ve compiler-generated JavaScript E2E. Wasmtime native smoke, browser WebAssembly köprüsü, AST/MIR wrapper ve compiler-generated WASM E2E. FFI policy: report-only allow/deny kaydı; strict deny, hash uyuşmazlığı, imza ...  
Bölümler: 27.07.2026 doğrulama matrisi  
### 34_dis_kutuphane_terminal_rehberi.md
`uxb/docs/uxb_pck_book/docs_src/34_dis_kutuphane_terminal_rehberi.md` · 2026-07-27 · 3 KB  
**Dış Kütüphane Terminal Rehberi**  
`UXB_FINAL_FFI_QUICKJS_RELEASE_GATE_PASS` ve `UXB_WASMTIME_CORE_GATE_PASS` işaretleri görülmeden dağıtım hazırlanmaz. Strict olumlu çağrı için hedef DLL gerçekten bulunmalı, hash eşleşmeli ve Authenticode imza konusu kayıtla aynı olmalıdır.  
Bölümler: Doğrulanmış üretim kapıları · Runtime extension DLL dosyalarını derleme · Dış kütüphane smoke testleri · Kitap örneklerini AST ve MIR yorumlayıcı ile çalıştırma · Compiler katman çıktılarıyla dış kütüphane örneği üretme · Registry ve wrapper yüzeyi raporu  
### 33_dis_kutuphaneler_ana_bolum.md
`uxb/docs/uxb_pck_book/docs_src/33_dis_kutuphaneler_ana_bolum.md` · 2026-07-27 · 4 KB  
**Dış Kütüphaneler Ana Bölümü**  
Güncel Windows x64 dış çağrı sözleşmesi `uxffi` API 131 ve en çok 10 argümandır. Desteklenen dönüş tipleri `VOID, I32, U32, I64, U64, F64, PTR, STRPTR`; argüman tipleri `I32, U32, I64, U64, F64, PTR, STRPTR`; çağrı düzenleri `CDECL` ve `STDCALL` biçimindedir. Pointer sonuçları ham adres olarak değil generation kontr...  
Bölümler: Güncel ABI10 ve güvenlik sözleşmesi  
### 00_kitap_kimligi_ve_yazim_yasasi.md
`uxb/docs/uxb_pck_book/docs_src/00_kitap_kimligi_ve_yazim_yasasi.md` · 2026-07-27 · 5 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı  
### .uxb_book_order.txt
`uxb/docs/uxb_pck_book/docs_src/.uxb_book_order.txt` · 2026-07-27 · 1 KB  
**.uxb_book_order**  
00_kitap_kimligi_ve_yazim_yasasi.md 01_kaynak_belgelerin_tek_kitaba_donusmesi.md 02_yirmi_adimlik_yazim_plani.md 03_kaynak_gercekligi_ve_kanit_haritasi.md 04_komut_yazim_sablonu_ve_tablo_yasasi.md 05_ilk_programlar_ve_ogrenme_yolu.md 06_operatorler_ve_ifade_kurma.md 07_akis_kontrolu.md 08_fonksiyonlar_rekursiyon_ic_...  
### uxbasic_resmi_teknik_kitap_20260727.md
`uxb/docs/uxb_pck_book/docs_build/uxbasic_resmi_teknik_kitap_20260727.md` · 2026-07-27 · 161 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
### PCK_GUNCELLIK_NOTU_20260727.md
`uxb/docs/uxb_pck_book/PCK_GUNCELLIK_NOTU_20260727.md` · 2026-07-27 · 0 KB  
**PCK belge güncellik notu — 27.07.2026**  
PCK klasöründeki eski ciltler ve tarihli analizler tarihsel kaynak olarak korunmuştur. İçerikleri topluca silinmemiş veya yeniden yazılmamıştır. Güncel ve üretimde bağlayıcı açıklamalar `docs_src/33`–`docs_src/36` bölümlerindedir.  
### uxtensor.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxtensor.md` · 2026-06-12 · 49 KB  
**Dış Kütüphane Referansı: `uxtensor`**  
`uxtensor` bölümü uXBasic’in tensor, çok boyutlu dizi ve temel lineer cebir için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxtensor/uxtensor.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birli...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxstats2.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxstats2.md` · 2026-06-12 · 75 KB  
**Dış Kütüphane Referansı: `uxstats2`**  
`uxstats2` bölümü uXBasic’in istatistik, hipotez testi ve veri analizi için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxstats/uxstats2.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikte ve...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxstats.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxstats.md` · 2026-06-12 · 33 KB  
**Dış Kütüphane Referansı: `uxstats`**  
`uxstats` bölümü uXBasic’in istatistik, hipotez testi ve veri analizi için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxstats/uxstats.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikte veri...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxonnx2.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxonnx2.md` · 2026-06-12 · 54 KB  
**Dış Kütüphane Referansı: `uxonnx2`**  
`uxonnx2` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxonnx2/uxonnx2.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçim...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxonnx.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxonnx.md` · 2026-06-12 · 27 KB  
**Dış Kütüphane Referansı: `uxonnx`**  
`uxonnx` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxonnx/uxonnx.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi b...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxnn3.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxnn3.md` · 2026-06-12 · 44 KB  
**Dış Kütüphane Referansı: `uxnn3`**  
`uxnn3` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxnn3/uxnn3.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birl...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxnn2.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxnn2.md` · 2026-06-12 · 32 KB  
**Dış Kütüphane Referansı: `uxnn2`**  
`uxnn2` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxnn2/uxnn2.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birl...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxnn.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxnn.md` · 2026-06-12 · 45 KB  
**Dış Kütüphane Referansı: `uxnn`**  
`uxnn` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxnn/uxnn.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikt...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxmatrix.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxmatrix.md` · 2026-06-12 · 42 KB  
**Dış Kütüphane Referansı: `uxmatrix`**  
`uxmatrix` bölümü uXBasic’in matris ve OpenBLAS destekli sayısal hesap için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxmatrix/uxmatrix.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikte v...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxmathcore.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxmathcore.md` · 2026-06-12 · 64 KB  
**Dış Kütüphane Referansı: `uxmathcore`**  
`uxmathcore` bölümü uXBasic’in tipli buffer, ham bellek ve temel matematik çekirdeği için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxmathcore/uxmathcore.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxmath.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxmath.md` · 2026-06-12 · 13 KB  
**Dış Kütüphane Referansı: `uxmath`**  
`uxmath` bölümü uXBasic’in vektör, sayısal yardımcı ve ham veri yüzeyi için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxmath/uxmath.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikte verilir.  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxllamax_placeholder.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxllamax_placeholder.md` · 2026-06-12 · 3 KB  
**Dış Kütüphane Referansı: `uxllamax_placeholder`**  
`uxllamax_placeholder` bölümü uXBasic’in yerel LLM, prompt çalıştırma ve düşük bellek profili için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxllamax/UXLLAMAX_PLACEHOLDER.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL r...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxllama.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxllama.md` · 2026-06-12 · 24 KB  
**Dış Kütüphane Referansı: `uxllama`**  
`uxllama` bölümü uXBasic’in yerel LLM, prompt çalıştırma ve düşük bellek profili için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxllama/uxllama.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi bi...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxgraph.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxgraph.md` · 2026-06-12 · 39 KB  
**Dış Kütüphane Referansı: `uxgraph`**  
`uxgraph` bölümü uXBasic’in graf, kenar, yol, bileşen ve ağ ölçümleri için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxgraph/uxgraph.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi birlikte veri...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxdataset.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxdataset.md` · 2026-06-12 · 45 KB  
**Dış Kütüphane Referansı: `uxdataset`**  
`uxdataset` bölümü uXBasic’in eğitim veri kümesi, batch, ölçekleme ve CSV akışı için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxdataset/uxdataset.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım biçimi...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxdataframe.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxdataframe.md` · 2026-06-12 · 40 KB  
**Dış Kütüphane Referansı: `uxdataframe`**  
`uxdataframe` bölümü uXBasic’in DuckDB tabanlı tablo, SQL ve veri çerçevesi işlemleri için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxdataframe/uxdataframe.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kulla...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxcollections.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxcollections.md` · 2026-06-12 · 34 KB  
**Dış Kütüphane Referansı: `uxcollections`**  
`uxcollections` bölümü uXBasic’in liste, yığın, kuyruk, sözlük, set ve ağaç koleksiyonları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxcollections/uxcollections.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### uxaimath.md
`uxb/docs/uxb_pck_book/docs_src/external_libraries/uxaimath.md` · 2026-06-12 · 64 KB  
**Dış Kütüphane Referansı: `uxaimath`**  
`uxaimath` bölümü uXBasic’in yapay zekâ, aktivasyon, eğitim ve sinir ağı yardımcıları için hazırladığı dış kütüphane wrapper yüzeyini açıklar. Bu belge doğrudan `libsx/uxaimath/uxaimath.bas` dosyasındaki imzalardan üretilmiştir. Her fonksiyon ayrı anlatılır; amaç, parametre, dönüş türü, dış DLL rotası ve kullanım bi...  
Bölümler: Kullanım başlangıcı · Fonksiyon aileleri · Hızlı fonksiyon tablosu · Fonksiyonların ayrıntılı anlatımı · Uzun kullanım senaryoları  
### .uxb_book_order (2).txt
`uxb/docs/uxb_pck_book/docs_src/.uxb_book_order (2).txt` · 2026-06-12 · 2 KB  
**.uxb_book_order (2)**  
00_kitap_kimligi_ve_yazim_yasasi.md 01_kaynak_belgelerin_tek_kitaba_donusmesi.md 02_yirmi_adimlik_yazim_plani.md 03_kaynak_gercekligi_ve_kanit_haritasi.md 04_komut_yazim_sablonu_ve_tablo_yasasi.md 05_ilk_programlar_ve_ogrenme_yolu.md 06_operatorler_ve_ifade_kurma.md 07_akis_kontrolu.md 08_fonksiyonlar_rekursiyon_ic_...  
### uxbasic_resmi_teknik_kitap_12_06_1 (2).md
`uxb/docs/uxb_pck_book/docs_build/uxbasic_resmi_teknik_kitap_12_06_1 (2).md` · 2026-06-12 · 890 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
### README_PCK_KITAP_YAMA_04.md
`uxb/docs/uxb_pck_book/README_PCK_KITAP_YAMA_04.md` · 2026-06-12 · 0 KB  
**uXBasic PCK Kitap Yama 04 - Dış Kütüphane Büyük Eki**  
Bu yama, uXBasic resmi teknik kitabına dış kütüphane bölümünü ekler.  
### statement_dispatch_cheat_sheet.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/statement_dispatch_cheat_sheet.md` · 2026-06-11 · 0 KB  
**Statement Dispatch Cheat Sheet**  
Bu liste `src/parser/parser/parser_stmt_registry.fbs` dosyasındaki dispatch girişlerinden çıkarılmıştır.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/cheat_sheets/statement_dispatch_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets/statement_dispatch_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/statement_dispatch_cheat_sheet.md`  
### runtime_service_cheat_sheet.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/runtime_service_cheat_sheet.md` · 2026-06-11 · 1 KB  
**Runtime Service Cheat Sheet**  
Bu liste `src/runtime/services/runtime_service_ids.fbs` dosyasındaki runtime servis adlarından çıkarılmıştır.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/cheat_sheets/runtime_service_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets/runtime_service_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/runtime_service_cheat_sheet.md`  
### nihai_hizli_basvuru_12_06_1.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/nihai_hizli_basvuru_12_06_1.md` · 2026-06-11 · 3 KB  
**Nihai Hızlı Başvuru — 12.06_1**  
Bölümler: Komut aileleri · Veri tipleri · Operatör aileleri · Preprocessor aileleri · Compiler katman komutları · Kanonik yanlış/doğru tablosu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/nihai_hizli_basvuru_12_06_1.md`  
### keyword_cheat_sheet.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/keyword_cheat_sheet.md` · 2026-06-11 · 2 KB  
**Lexer Keyword Cheat Sheet**  
Bu liste `src/parser/lexer/lexer_keyword_table.fbs` dosyasından çıkarılmıştır. Ana kitapta öğrenme sırası korunur; bu ek hızlı arama içindir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/cheat_sheets/keyword_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets/keyword_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/keyword_cheat_sheet.md`  
### generated_keyword_groups_12_06_1.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/generated_keyword_groups_12_06_1.md` · 2026-06-11 · 2 KB  
**Kaynak Keyword Grupları — 12.06_1**  
Bu tablo `lexer_keyword_table.fbs` yüzeyinden çıkarılmıştır. Ana kitapta görevler anlatılır; bu ek eksik kontrolü içindir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets/generated_keyword_groups_12_06_1.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/generated_keyword_groups_12_06_1.md`  
### cli_option_cheat_sheet.md
`uxb/docs/uxb_pck_book/docs_src/cheat_sheets/cli_option_cheat_sheet.md` · 2026-06-11 · 3 KB  
**CLI Option Cheat Sheet**  
Bu liste `src/cli/cli_registry_adim41.fbs` dosyasından çıkarılan seçenek adlarını içerir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/cheat_sheets/cli_option_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets/cli_option_cheat_sheet.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets/cli_option_cheat_sheet.md`  
### 32_test_disiplini_ve_belge_kalite_kapisi.md
`uxb/docs/uxb_pck_book/docs_src/32_test_disiplini_ve_belge_kalite_kapisi.md` · 2026-06-11 · 3 KB  
**32. Test Disiplini ve Belge Kalite Kapısı**  
Resmî teknik kitap, kaynak koddan koparsa kısa sürede eskiyen bir metne dönüşür. Bu yüzden uXBasic kitabında her ana bölüm, mümkün olduğunda test, örnek veya derleyici artefactı ile desteklenir. Kitapta yazılan örneklerin amacı güzel görünmek değildir; kaynak gerçekliğiyle bağ kurmaktır.  
Bölümler: 32.1. Project pack ana kapısı · 32.2. Odaklı test kapısı · 32.3. Expected test kapısı · 32.4. Belge örneklerini çalıştırma disiplini · 32.5. Kitap üretim kapısı · 32.6. Belge kalite kuralları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/32_test_disiplini_ve_belge_kalite_kapisi.md`  
### 31_backend_artefact_uretim_rehberi.md
`uxb/docs/uxb_pck_book/docs_src/31_backend_artefact_uretim_rehberi.md` · 2026-06-11 · 4 KB  
**31. Backend ve Artefact Üretim Rehberi**  
uXBasic’in güçlü tarafı yalnız kaynak kodu yorumlamak değildir. Aynı kaynak, hedefe göre farklı artefactlar üretebilir. Bu bölümde AST, MIR, runtime ve backend ilişkisi üzerinden JS, WAT/WASM ve x64 üretim hattı anlatılır.  
Bölümler: 31.1. AST ve MIR farkını örnekle görmek · 31.2. AST interpreter ve MIR interpreter · 31.3. JS hedefi · 31.4. Browser hedefi · 31.5. WAT/WASM hedefi · 31.6. x64 hedefi · 31.7. Artefact klasör düzeni  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/31_backend_artefact_uretim_rehberi.md`  
### 29_komut_fonksiyon_operator_veri_referansi_nihai.md
`uxb/docs/uxb_pck_book/docs_src/29_komut_fonksiyon_operator_veri_referansi_nihai.md` · 2026-06-11 · 7 KB  
**29. Nihai Referans: Komut, Fonksiyon, Operatör, Veri Tipi ve Veri Yapısı**  
Bu bölüm hızlı başvuru için yazılmıştır; fakat kuru liste değildir. Her aile önce görevine göre açıklanır, sonra sözdizimi ve örnekle bağlanır. uXBasic kitabında referans bölümü, okuyucuyu örneksiz bırakmamalıdır.  
Bölümler: 29.1. Temel giriş, çıkış ve değişken ailesi · 29.2. Akış kontrol ailesi · 29.3. Fonksiyon ve çağrı ailesi · 29.4. Operatör ailesi · 29.5. Veri tipi ailesi · 29.6. Veri yapısı ailesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/29_komut_fonksiyon_operator_veri_referansi_nihai.md`  
### 28_on_proje_programi_kitaplik.md
`uxb/docs/uxb_pck_book/docs_src/28_on_proje_programi_kitaplik.md` · 2026-06-11 · 10 KB  
**28. On Ayrı Proje Programı: Komutları Birleştirerek Öğrenme**  
Komutları tek tek öğrenmek gereklidir; fakat gerçek programcılık, komutları birleştirmeyi öğrenince başlar. Bu bölümde uXBasic için on ayrı küçük proje programı verilir. Her proje bir komut ailesini öne çıkarır, fakat yalnız o aileye kapanmaz. Değişken, operatör, koşul, döngü, fonksiyon, veri yapısı, dosya, preproce...  
Bölümler: Proje 1 — Tank sıcaklık izleyici · Proje 2 — Yem stok ve maliyet hesaplayıcı · Proje 3 — Su kalite puanlayıcı · Proje 4 — Ölçüm dosyası yazma ve okuma · Proje 5 — TYPE ile ölçüm kaydı · Proje 6 — NAMESPACE ve ALIAS ile modüler hesap · Proje 7 — Preprocessor ile hedef seçen program · Proje 8 — Büyük sayı ve geniş duyarlık gösterimi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/28_on_proje_programi_kitaplik.md`  
### 27_compiler_katmanlari_terminal_rehberi.md
`uxb/docs/uxb_pck_book/docs_src/27_compiler_katmanlari_terminal_rehberi.md` · 2026-06-11 · 13 KB  
**27. Derleyici Katmanlarından Sonuç Üreten Terminal Rehberi**  
uXBasic kitabı yalnızca komutların ne işe yaradığını anlatmaz; derleyicinin her katmanından nasıl çıktı alınacağını da gösterir. Çünkü modern bir dilde hata aramak, yalnızca programı çalıştırıp ekrana bakmak değildir. Kaynak dosyanın preprocess sonrası hâlini, token listesini, AST ağacını, HIR/MIR çıktısını, yorumla...  
Bölümler: 27.1. Ortak hazırlık · 27.2. Derleyiciyi üretmek · 27.3. Preprocessor A/B çıktısı almak · 27.4. Lexer ve token çıktısı almak · 27.5. Parser ve AST çıktısı almak · 27.6. AST sözleşme ve AST yorumlayıcı hattı · 27.7. Semantic ve HIR çıktısı almak · 27.8. MIR üretmek ve doğrulamak  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/27_compiler_katmanlari_terminal_rehberi.md`  
### 26_kaynak_yuzeyi_otomatik_ekler.md
`uxb/docs/uxb_pck_book/docs_src/26_kaynak_yuzeyi_otomatik_ekler.md` · 2026-06-11 · 1 KB  
**Kaynak Yüzeyi ve Otomatik Ekler**  
uXBasic kitabı elle yazılmış paragraflardan oluşur; fakat kitabın referans ekleri yalnız elle tutulmamalıdır. Çünkü kaynak kod değiştikçe keyword listesi, statement dispatch yüzeyi, runtime servisleri, CLI seçenekleri ve project pack örnekleri de değişebilir. Bu nedenle kitap üretim hattında otomatik ek çıkarıcı bul...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/26_kaynak_yuzeyi_otomatik_ekler.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/26_kaynak_yuzeyi_otomatik_ekler.md`  
### 25_project_pack_ornek_kutuphanesi.md
`uxb/docs/uxb_pck_book/docs_src/25_project_pack_ornek_kutuphanesi.md` · 2026-06-11 · 5 KB  
**Project Pack Örnek Kütüphanesi**  
uXBasic kitabının örnekleri boşlukta yazılmaz. Ana örnek havuzu `xtestx/project_packs` dizinidir. Bu dizindeki her pack, dilin bir ailesini temsil eder. Kitapta komut anlatılırken önce bu packlerdeki çalışan örnekler aranır; gerekirse örnek geliştirilir ama kaynak sözdizimiyle uyum korunur.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/25_project_pack_ornek_kutuphanesi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/25_project_pack_ornek_kutuphanesi.md`  
### 24_preprocessor_referansi_genis.md
`uxb/docs/uxb_pck_book/docs_src/24_preprocessor_referansi_genis.md` · 2026-06-11 · 7 KB  
**Preprocessor Referansı: Kaynağı Hedefe Hazırlama Dili**  
Preprocessor, uXBasic kaynak kodu parser katmanına ulaşmadan önce çalışan hazırlık katmanıdır. Bu katman sabit değerler kurabilir, koşullu bölümleri açıp kapatabilir, hedef platforma göre farklı kaynak parçaları seçebilir, HTML/JS/WAT blokları üretebilir, manifest bilgisi yazabilir ve asset dosyalarını hedef dizine ...  
Bölümler: Değer ve sembol ailesi · Koşul ailesi · Döngü ailesi · Hedef ve çıktı dizini ailesi · HTML, CSS ve JS blokları · WAT ve WASM ailesi · Asset ailesi · Güvenlik ve fail-close ailesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/24_preprocessor_referansi_genis.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/24_preprocessor_referansi_genis.md`  
### 23_operator_referansi_genis.md
`uxb/docs/uxb_pck_book/docs_src/23_operator_referansi_genis.md` · 2026-06-11 · 7 KB  
**Operatör Referansı: İfade Kurma, Öncelik ve Logic16**  
Operatörler, programın düşünme biçimini kurar. Değişkenler değer taşır; operatörler bu değerler arasında ilişki kurar. `a + b` bir toplama ifadesidir, `sicaklik > 22` bir karar ifadesidir, `izin AND sicaklikUygun` iki şartı birleştirir, `maske SHL 1` bitleri sola kaydırır. Bu yüzden operatör bölümü yalnız işaret lis...  
Bölümler: Aritmetik operatörler · Karşılaştırma operatörleri · Mantıksal ve bit düzeyi operatörler · Kaydırma ve döndürme · Logic16 ailesi · Pipe ve üçlü koşul · Atama operatörleri · Operatör öncelik özeti  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/23_operator_referansi_genis.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/23_operator_referansi_genis.md`  
### 22_komut_referansi_temel_giris_cikis.md
`uxb/docs/uxb_pck_book/docs_src/22_komut_referansi_temel_giris_cikis.md` · 2026-06-11 · 6 KB  
**Temel Komut Referansı: Yazdırma, Değişken ve Giriş Çıkış**  
uXBasic öğrenirken ilk görülen komutlar basit görünür; fakat kitabın dili açısından en önemli komutlar bunlardır. Çünkü okuyucu ilk defa kaynak kodun neye dönüştüğünü, değişkenin nasıl ad aldığını, değerin nasıl saklandığını ve sonucun nasıl gözlemlendiğini burada öğrenir. `PRINT`, `DIM`, `AS`, `CONST`, `INPUT`, `CL...  
Bölümler: PRINT · DIM ve AS · CONST · INPUT · CLS, COLOR ve LOCATE · INKEY ve GETKEY · Temel komutların birlikte akışı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/22_komut_referansi_temel_giris_cikis.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/22_komut_referansi_temel_giris_cikis.md`  
### 21_project_pack_omurga_tablosu.md
`uxb/docs/uxb_pck_book/docs_src/21_project_pack_omurga_tablosu.md` · 2026-06-11 · 4 KB  
**Project Pack Omurga Tablosu**  
Project pack dosyaları kitabın çalışan örnek deposudur. Her bölümde en az bir pack örneği kullanılır. Aşağıdaki tablo hangi paketin hangi konuyu taşıdığını gösterir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/21_project_pack_omurga_tablosu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/21_project_pack_omurga_tablosu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/21_project_pack_omurga_tablosu.md`  
### 20_kitap_uretim_hatti_ve_kalite_kapisi.md
`uxb/docs/uxb_pck_book/docs_src/20_kitap_uretim_hatti_ve_kalite_kapisi.md` · 2026-06-11 · 0 KB  
**Kitap Uretim Hatti Ve Kalite Kapisi**  
Bu bölüm `docs_src` parçalarının tek kitaba nasıl dönüştürüleceğini, tekrar ve boş cümle kapısının nasıl uygulanacağını ve yeni örneklerin project pack/test örneğiyle nasıl bağlanacağını tanımlar.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/20_kitap_uretim_hatti_ve_kalite_kapisi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/20_kitap_uretim_hatti_ve_kalite_kapisi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/20_kitap_uretim_hatti_ve_kalite_kapisi.md`  
### 19_backend_cli_cheat_sheet_detaylari.md
`uxb/docs/uxb_pck_book/docs_src/19_backend_cli_cheat_sheet_detaylari.md` · 2026-06-11 · 0 KB  
**Backend Cli Cheat Sheet Detaylari**  
Bu bölüm JS, WAT/WASM, x64, AST interpreter, MIR interpreter ve CLI seçeneklerini tek bakışta bulunur hale getirir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/19_backend_cli_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/19_backend_cli_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/19_backend_cli_cheat_sheet_detaylari.md`  
### 18_veri_tipi_ve_veri_yapisi_cheat_sheet_detaylari.md
`uxb/docs/uxb_pck_book/docs_src/18_veri_tipi_ve_veri_yapisi_cheat_sheet_detaylari.md` · 2026-06-11 · 0 KB  
**Veri Tipi Ve Veri Yapisi Cheat Sheet Detaylari**  
Bu bölüm sayısal tipler, metin, nesne, pointer ve koleksiyon yüzeyini hızlı başvuru düzenine taşır.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/18_veri_tipi_ve_veri_yapisi_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/18_veri_tipi_ve_veri_yapisi_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/18_veri_tipi_ve_veri_yapisi_cheat_sheet_detaylari.md`  
### 17_operator_cheat_sheet_detaylari.md
`uxb/docs/uxb_pck_book/docs_src/17_operator_cheat_sheet_detaylari.md` · 2026-06-11 · 0 KB  
**Operator Cheat Sheet Detaylari**  
Bu bölüm operatörlerin öncelik, bağlayıcılık, örnek ve AST/MIR karşılıklarını genişletir. Logic16 ailesi ayrıca tam tabloyla işlenecektir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/17_operator_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/17_operator_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/17_operator_cheat_sheet_detaylari.md`  
### 16_preprocessor_cheat_sheet_detaylari.md
`uxb/docs/uxb_pck_book/docs_src/16_preprocessor_cheat_sheet_detaylari.md` · 2026-06-11 · 0 KB  
**Preprocessor Cheat Sheet Detaylari**  
Bu bölüm preprocessor ailelerinin kısa başvuru tablosunu büyütür. Her `%%` yönergesi hedef, sözdizimi, örnek ve güvenlik notuyla yazılacaktır.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/16_preprocessor_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/16_preprocessor_cheat_sheet_detaylari.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/16_preprocessor_cheat_sheet_detaylari.md`  
### 15_komut_fonksiyon_referansina_hazirlik.md
`uxb/docs/uxb_pck_book/docs_src/15_komut_fonksiyon_referansina_hazirlik.md` · 2026-06-11 · 0 KB  
**Komut Fonksiyon Referansina Hazirlik**  
Bu bölüm sonraki yamalarda bütün komut ve fonksiyonları tek tek görev, syntax, parametre, örnek, beklenen çıktı ve katman bilgisiyle açacak referans alanıdır. İlk yamada tablo dili ve şablon kurulduğu için bu bölüm kontrollü biçimde büyütülecektir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/15_komut_fonksiyon_referansina_hazirlik.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/15_komut_fonksiyon_referansina_hazirlik.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/15_komut_fonksiyon_referansina_hazirlik.md`  
### 14_cheat_sheetler.md
`uxb/docs/uxb_pck_book/docs_src/14_cheat_sheetler.md` · 2026-06-11 · 2 KB  
**Cheat Sheetler ve Hızlı Başvuru**  
Bu bölüm kitabın sonunda yer alır. Ana kitap öğrenme sırasıyla yazılır; cheat sheetler ise hızlı bulma sırasıyla düzenlenir.  
Bölümler: Komut aileleri · Veri tipleri · Operatör aileleri · Yanlış keyword düzeltmeleri · Kaynak gerçekliği kısa sayılar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/14_cheat_sheetler.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/14_cheat_sheetler.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/14_cheat_sheetler.md`  
### 13_cli_build_test_yan_araclar.md
`uxb/docs/uxb_pck_book/docs_src/13_cli_build_test_yan_araclar.md` · 2026-06-11 · 1 KB  
**CLI, Build, Test ve Yan Araçlar**  
uXBasic kitabı yalnız dil sözdizimini anlatmaz; programcının dili nasıl doğrulayacağını da gösterir. Bir komutu öğrenmek kadar, onu test etmek ve raporunu okumak da önemlidir.  
Bölümler: Derleme · Project pack testleri · Expected testleri · Derin analiz · JSON çıktı ailesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/13_cli_build_test_yan_araclar.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/13_cli_build_test_yan_araclar.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/13_cli_build_test_yan_araclar.md`  
### 12_runtime_bellek_buyuk_sayi_backend.md
`uxb/docs/uxb_pck_book/docs_src/12_runtime_bellek_buyuk_sayi_backend.md` · 2026-06-11 · 2 KB  
**Runtime, Bellek, Büyük Sayı ve Backend Yolları**  
uXBasic’in komutları yalnız parser yüzeyinde kalmaz. Dosya, bellek, DLL, API, string, matematik, web, wasm ve x64 gibi hedefler runtime ve backend katmanlarıyla anlam kazanır. Bu bölüm, komutun çalıştığı katmanı açıkça gösterir.  
Bölümler: Dosya kanalı · Bellek yüzeyi · Büyük sayı · Event, thread, pipe ve paralel · AST, MIR ve backend  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/12_runtime_bellek_buyuk_sayi_backend.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/12_runtime_bellek_buyuk_sayi_backend.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/12_runtime_bellek_buyuk_sayi_backend.md`  
### 11_preprocessor.md
`uxb/docs/uxb_pck_book/docs_src/11_preprocessor.md` · 2026-06-11 · 2 KB  
**Preprocessor**  
Preprocessor, kaynak kod derleyiciye gitmeden önce çalışan üst düzenleyicidir. Kaynak dosyaya hedef, koşul, döngü, asset, manifest, HTML, JS, WAT ve güvenlik bilgisi ekleyebilir. Bu yüzden preprocessor yalnız birkaç `%%` komutu değil, uXBasic’in hedefe göre kaynak hazırlama dilidir.  
Bölümler: Değer tanımlama ve koşul · Include ve foreach ailesi · Web hedefi · Preprocessor aileleri  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/11_preprocessor.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/11_preprocessor.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/11_preprocessor.md`  
### 10_namespace_module_include_import_call.md
`uxb/docs/uxb_pck_book/docs_src/10_namespace_module_include_import_call.md` · 2026-06-11 · 2 KB  
**Namespace, Module, Include, Import ve Dış Çağrı Ayrımı**  
uXBasic büyüdükçe tek dosya program yetmez. Kod bölümlere ayrılır, isimler çakışmasın diye alanlara alınır, başlık dosyaları eklenir, dış kaynaklar build hattına bağlanır ve runtime sırasında DLL/API rotaları çağrılır. Bu bölümün ana görevi, birbirine benzeyen ama aynı olmayan yapıları ayırmaktır.  
Bölümler: Namespace, using ve alias · Module ve main · Include · Import · DECLARE ve CALL(DLL) · CALL(API)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/10_namespace_module_include_import_call.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/10_namespace_module_include_import_call.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/10_namespace_module_include_import_call.md`  
### 09_veri_yapilari_type_class_magic.md
`uxb/docs/uxb_pck_book/docs_src/09_veri_yapilari_type_class_magic.md` · 2026-06-11 · 2 KB  
**Veri Yapıları, TYPE, CLASS ve MAGIC**  
Tek değişken bir değer taşır. Dizi aynı türden birçok değeri tek ad altında toplar. `TYPE` birden çok alanı tek kayıt tipinde birleştirir. `CLASS` veriyle birlikte davranış da taşır. `MAGIC` ise sınıfın özel davranış sözleşmelerini tanımlar.  
Bölümler: Dizi · TYPE · CLASS ve MAGIC · Koleksiyon tip yüzeyi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/09_veri_yapilari_type_class_magic.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/09_veri_yapilari_type_class_magic.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/09_veri_yapilari_type_class_magic.md`  
### 08_fonksiyonlar_rekursiyon_ic_ice_cagri.md
`uxb/docs/uxb_pck_book/docs_src/08_fonksiyonlar_rekursiyon_ic_ice_cagri.md` · 2026-06-11 · 1 KB  
**Fonksiyonlar, Rekürsiyon ve İç İçe Çağrı**  
Fonksiyon, programın düşüncesini adlandırır. Aynı hesabı tekrar tekrar yazmak yerine bir kez tanımlar, sonra farklı değerlerle çağırırsın. uXBasic’te `FUNCTION` değer döndüren işlem bloğu, `SUB` değer döndürmeyen işlem bloğu, `RETURN` ise fonksiyondan çıkış ve sonuç verme yoludur.  
Bölümler: Temel fonksiyon · Rekürsiyon · İç içe çağrı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/08_fonksiyonlar_rekursiyon_ic_ice_cagri.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/08_fonksiyonlar_rekursiyon_ic_ice_cagri.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/08_fonksiyonlar_rekursiyon_ic_ice_cagri.md`  
### 07_akis_kontrolu.md
`uxb/docs/uxb_pck_book/docs_src/07_akis_kontrolu.md` · 2026-06-11 · 1 KB  
**Akış Kontrolü**  
Program yalnız yukarıdan aşağıya akan satırlar dizisi değildir. Karar ve döngü yapıları programın düşünme biçimini kurar. `IF` bir koşula göre yol seçer, `SELECT CASE` bir değeri çok kola ayırır, `FOR` sayısal tekrar kurar, `DO WHILE` koşul sürdükçe çalışır, `TRY` hata yakalama yüzeyi açar.  
Bölümler: IF ailesi · FOR ve dizi birlikte · DO WHILE · TRY, CATCH, FINALLY  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/07_akis_kontrolu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/07_akis_kontrolu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/07_akis_kontrolu.md`  
### 06_operatorler_ve_ifade_kurma.md
`uxb/docs/uxb_pck_book/docs_src/06_operatorler_ve_ifade_kurma.md` · 2026-06-11 · 2 KB  
**Operatörler ve İfade Kurma**  
Operatör, değerleri birbirine bağlayan küçük ama güçlü bir araçtır. `a + b` yalnız iki sayının toplamı değildir; AST içinde ikili ifade düğümü, MIR içinde işlem adımı, backend tarafında hedefe uygun hesap komutu demektir. uXBasic’te operatörler yalnız aritmetik değildir. Mantık, bit işlemi, karşılaştırma, atama, pip...  
Bölümler: Aritmetik operatörler · Mantık ve bit operatörleri · Eşitlik ve atama ayrımı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/06_operatorler_ve_ifade_kurma.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/06_operatorler_ve_ifade_kurma.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/06_operatorler_ve_ifade_kurma.md`  
### 05_ilk_programlar_ve_ogrenme_yolu.md
`uxb/docs/uxb_pck_book/docs_src/05_ilk_programlar_ve_ogrenme_yolu.md` · 2026-06-11 · 2 KB  
**İlk Programlar ve Öğrenme Yolu**  
uXBasic öğrenmeye `PRINT` ile başlamak doğrudur; fakat `PRINT` yalnızca ekrana yazı basmak değildir. Bir dilin ilk komutu, kaynak koddan çıktı üretimine giden hattı gösterir. Programcı bir satır yazar, lexer bu satırı tokenlara ayırır, parser `PRINT_STMT` benzeri bir AST düğümü kurar, ifade çözülür ve runtime çıktı ...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/05_ilk_programlar_ve_ogrenme_yolu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/05_ilk_programlar_ve_ogrenme_yolu.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/05_ilk_programlar_ve_ogrenme_yolu.md`  
### 04_komut_yazim_sablonu_ve_tablo_yasasi.md
`uxb/docs/uxb_pck_book/docs_src/04_komut_yazim_sablonu_ve_tablo_yasasi.md` · 2026-06-11 · 2 KB  
**Komut Yazım Şablonu ve Tablo Yasası**  
uXBasic kitabında her komut aynı kalıpla ezberletilmez; fakat her komut aynı ciddiyetle açıklanır. Okuyucu bir komut sayfasına baktığında dört şeyi hemen görmelidir: komutun görevi, yazım biçimi, küçük örneği ve hangi yapılarla birlikte kullanıldığı.  
Bölümler: Örnek komut sayfası: DIM · Tablo yasası  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/04_komut_yazim_sablonu_ve_tablo_yasasi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/04_komut_yazim_sablonu_ve_tablo_yasasi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/04_komut_yazim_sablonu_ve_tablo_yasasi.md`  
### 03_kaynak_gercekligi_ve_kanit_haritasi.md
`uxb/docs/uxb_pck_book/docs_src/03_kaynak_gercekligi_ve_kanit_haritasi.md` · 2026-06-11 · 7 KB  
**Kaynak Gerçekliği ve Kanıt Haritası**  
Bu kitap `12.06_1` çalışan kaynak baskısını esas alır. Kitapta bir özellik “çalışmıyor” diliyle anlatılmaz; özellik hangi katmanda yürüyorsa o katman yazılır. Bu yaklaşım hem dili sahiplenir hem de teknik dürüstlüğü korur. Bir komut AST yorumlayıcıda, başka bir komut MIR yorumlayıcıda, başka bir hedef JS/WAT/WASM ve...  
Bölümler: Kaynak yüzeyi özeti · Project pack sonucu · Kanıt seviyesinin kitap dili  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/03_kaynak_gercekligi_ve_kanit_haritasi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/03_kaynak_gercekligi_ve_kanit_haritasi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/03_kaynak_gercekligi_ve_kanit_haritasi.md`  
### 02_yirmi_adimlik_yazim_plani.md
`uxb/docs/uxb_pck_book/docs_src/02_yirmi_adimlik_yazim_plani.md` · 2026-06-11 · 4 KB  
**20 Adımlık Kitap Yazım Planı**  
Bu kitap yirmi adımda yazılır. Her adım bir belge parçası üretir, fakat parçalar birbirinden kopuk değildir. İlk adımlar kitabın yasasını ve kaynak gerçekliğini kurar; orta adımlar dilin komutlarını öğretir; son adımlar backend, yan araçlar, cheat sheet ve kalite kapısını tamamlar.  
Bölümler: 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü · 8. Fonksiyonlar, alt programlar ve iç içe çağrı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/02_yirmi_adimlik_yazim_plani.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/02_yirmi_adimlik_yazim_plani.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/02_yirmi_adimlik_yazim_plani.md`  
### 01_kaynak_belgelerin_tek_kitaba_donusmesi.md
`uxb/docs/uxb_pck_book/docs_src/01_kaynak_belgelerin_tek_kitaba_donusmesi.md` · 2026-06-11 · 5 KB  
**Kaynak Belgelerin Tek Kitaba Dönüşme Mantığı**  
uXBasic kitabı, birbirinden kopuk notların yan yana dizilmesiyle oluşmaz. Böyle yapılırsa ortaya büyük görünen ama okuyucuya yön göstermeyen bir metin çıkar. Bir bölüm aynı komutu üç defa anlatır, başka bir bölüm aynı sözdizimini farklı kelimelerle tekrar eder, tablolar birbirine benzer cümlelerle dolar ve okuyucu “...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/01_kaynak_belgelerin_tek_kitaba_donusmesi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/01_kaynak_belgelerin_tek_kitaba_donusmesi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/01_kaynak_belgelerin_tek_kitaba_donusmesi.md`  
### uxbasic_resmi_teknik_kitap_12_06_1.md
`uxb/docs/uxb_pck_book/docs_build/uxbasic_resmi_teknik_kitap_12_06_1.md` · 2026-06-11 · 146 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_build/uxbasic_resmi_teknik_kitap_12_06_1.md`  
### README_PCK_KITAP_YAMA_03.md
`uxb/docs/uxb_pck_book/README_PCK_KITAP_YAMA_03.md` · 2026-06-11 · 1 KB  
**uXBasic PCK Kitap Yaması 03**  
Bu yama, uXBasic resmî teknik kitabını son genişletme dalgasıyla büyütür. Derleyici kaynaklarına dokunmaz. `docs_src`, `docs_examples` ve `tools/docs` altına belge, örnek ve yardımcı komut dosyaları ekler.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/README_PCK_KITAP_YAMA_03.md`  
### README_PCK_KITAP_YAMA_02.md
`uxb/docs/uxb_pck_book/README_PCK_KITAP_YAMA_02.md` · 2026-06-11 · 1 KB  
**uXBasic PCK Kitap Yaması 02**  
Bu yama, 01 numaralı kitap yamasını genişletir. Derleyici kaynak kodunu değiştirmez; yalnızca `docs_src`, `docs_build` ve `tools/docs` altındaki belge üretim hattını günceller.  
Bölümler: Uygulama · Üretilenler · Ana ekler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/README_PCK_KITAP_YAMA_02.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/README_PCK_KITAP_YAMA_02.md`  
### README_PCK_KITAP_YAMA_01.md
`uxb/docs/uxb_pck_book/README_PCK_KITAP_YAMA_01.md` · 2026-06-11 · 1 KB  
**uXBasic PCK Kitap Yaması 01**  
Bu yama derleyici kaynaklarına dokunmaz. Yalnızca resmî teknik kitap üretim hattını ekler.  
Bölümler: İçerik · Uygulama · Kitabı yeniden üretme · Kaynak yüzeyi çıkarma  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/README_PCK_KITAP_YAMA_01.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/README_PCK_KITAP_YAMA_01.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/README_PCK_KITAP_YAMA_01.md`  

## uxb/docs/uxbasic kitap

### uXBasic_Her_Sey_Bir_Nesne_OOP_Veri_Yapilari_Kitabi.docx
`uxb/docs/uxbasic kitap/uXBasic_Her_Sey_Bir_Nesne_OOP_Veri_Yapilari_Kitabi.docx` · 2026-07-28 · 62 KB  
**Kaynak ve doğruluk ilkesi**  
uXBasic HER ŞEY BİR NESNE Veri yapıları, CLASS, TYPE, PROPERTY, MAGIC ve nesnesel sistem tasarımı  
Bölümler: Kullanılan temel terimler · İçindekiler ve öğrenme yolu · 1. Nesne, sorumluluk ve sözleşme · Nesne nedir? · Her şeyi nesneleştirmenin ölçüsü · Durum ve davranış · 2. TYPE ile veri modelleme · TYPE ne zaman?  
### uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.docx
`uxb/docs/uxbasic kitap/uXBasic_Profesyonel_Kullanma_Kilavuzu_Genislestirilmis_20260723.docx` · 2026-07-23 · 142 KB  
**burada değişken son eki değil, dosya kanalı işaretidir.**  
Table of Contents uXBasic Profesyonel Kullanma Kılavuzu7 src1, INLINE Native Contract ve Uygulamalı Laboratuvar Baskısı - 23 Temmuz 20267 Kaynak Dayanağı ve Bu Baskının Sözleşmesi7 Kitabı Nasıl Kullanmalısın?8 Bölüm 1 - İlk Program ve Derleyici Mimarisi9 Dosya uzantıları9 En önemli CLI fiilleri10 Bölüm 2 - Dilin Tem...  
### pckn.md
`uxb/docs/uxbasic kitap/pckn.md` · 2026-05-30 · 0 KB  
**uXBasic Programlayıcının Cep Kitabı — Ana Dosya**  
Bu ana dosya beş ciltlik cep kitabını gösterir.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pckn.md`  
### pckg.md
`uxb/docs/uxbasic kitap/pckg.md` · 2026-05-30 · 6 KB  
**uXBasic Programlayıcının Cep Kitabı**  
**Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans niyeti:** MIT Lisansı **Kaynak kabulü:** Bu genişletilmiş sürüm, `uxb(30.05_4).zip` son kaynak gerçekliği, `30.05_3` içindeki önceki gerçeklik notları, patch/readme/tools/kütüphane klasörleri ve önceki `pck*.md` çalışması üzerine kurulmuş...  
Bölümler: Kullanım hakkı, sorumluluk ve destek · İçindekiler · Kitabın okuma sırası · Kısa sözlük · Genişletilmiş ciltlerin gerçek okuma sırası  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pckg.md`  
### pckd.md
`uxb/docs/uxbasic kitap/pckd.md` · 2026-05-30 · 1 KB  
**uXBasic Programlayıcının Cep Kitabı**  
Bu ana dosya beş ciltlik kitabın kapısıdır. Bu sürümde tekrar eden tablo cümleleri temizlenmiş; her komut, fonksiyon, işleç, veri tipi, veri yapısı ve kütüphane için sözdizimi, kısa görev, kullanım yeri ve örnek yaklaşımı genişletilmiştir.  
Bölümler: İçindekiler · Bu sürümde düzeltilen yazım sorunu  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pckd.md`  
### pck5n.md
`uxb/docs/uxbasic kitap/pck5n.md` · 2026-05-30 · 9 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 5**  
uXBasic JS çıktısı `program.js` üretir. Tarayıcı tarafında `ux_runtime.js`, `ux_canvas2d.js`, `ux_audio.js`, `ux_file.js`, `ux_ai_bridge.js`, `ux_wasm_bridge.js` gibi çalışma zamanı dosyaları kullanılır.  
Bölümler: Tarayıcı, WAT/WASM, REST, Flask, Yapay Zeka, Bilimsel Analiz ve Derleyici Hileleri · Tarayıcı çıktısı: JS hattı · WAT/WASM hattı · Canvas, ses ve kullanıcı girdisi · REST API ve curl · Flask API ile konuşma · Yerel Llama ile mesajlaşma · ChatGPT/OpenAI ile mesajlaşma  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck5.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pck5n.md`  
### pck5g.md
`uxb/docs/uxbasic kitap/pck5g.md` · 2026-05-30 · 13 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 5**  
uXBasic dış dünyaya dört kapıdan çıkar: `DECLARE ... LIB ... ALIAS` ile imza bildirir, `CALL(DLL,...)` veya `CALL(API,...)` ile çağırır, `IMPORT(C/CPP/ASM,...)` ile derleme zamanında yerel dosya ekler, `%%JS_BEGIN`, `%%HTML_BEGIN`, `%%WAT_BEGIN` ile tarayıcı varlığı üretir. Bu düzen dilin çekirdeğini şişirmeden büyü...  
Bölümler: Dış dünya ile konuşma mantığı · JS ve tarayıcı çıktısı · WAT/WASM çıktısı · REST, curl ve Flask API · ChatGPT/OpenAI ile mesajlaşma · Gemini ile mesajlaşma · Yerel Llama ile çalışma · Bilimsel sahte veri ile Z testi, F testi ve ANOVA  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck5g.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck5.md`  
### pck5d.md
`uxb/docs/uxbasic kitap/pck5d.md` · 2026-05-30 · 6 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 5**  
Bu cilt programı dış dünyaya çıkarır. Tarayıcı çıktısı için JavaScript [tarayıcıda çalışan betik dili] (JavaScript), WAT [WebAssembly metin gösterimi] (WebAssembly Text) ve WASM [tarayıcı/çalışma zamanı için ikili ara hedef] (WebAssembly) kullanılır. ChatGPT/OpenAI örneği güncel Responses API çizgisini, Gemini örneğ...  
Bölümler: Tarayıcı için JS çıktısı · WAT/WASM çıktısından faydalanma · REST ve curl mantığı · Flask API ile yerel köprü · Yerel Llama ile konuşma · ChatGPT/OpenAI ile mesajlaşma köprüsü · Gemini ile mesajlaşma köprüsü · Bilimsel sahte veriyle Z testi, T testi ve F testi  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pck5d.md`  
### pck4n.md
`uxb/docs/uxbasic kitap/pck4n.md` · 2026-05-30 · 69 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 4**  
Bu ciltte her kütüphane ayrı düşünülür. Kitap varsayımı şudur: kütüphanelerin kodları tamamdır ve değişmeden çalışır. Yine de iyi kullanım için üç kural vardır: başlığı ekle, doğru tipi ver, sonucu test et.  
Bölümler: Kütüphaneler, Fonksiyon Tabloları ve Kullanım Yolları · `bigfp` — Çok büyük ve yüksek duyarlıklı sayı hesapları. · `fp128` — 128 bit kayan nokta işlemleri. · `fp80` — 80 bit geniş kayan nokta işlemleri. · `fpcommon` — Geniş sayı ortak yardımcıları. · `uxaimath` — Yapay zeka matematiği, aktivasyon, kayıp ve optimizasyon. · `uxcollections` — Liste, yığın, kuyruk, sözlük, küme, ağaç. · `uxdataframe` — Tablo/veri çerçevesi ve SQL benzeri veri işlemleri.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck4.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pck4n.md`  
### pck4g.md
`uxb/docs/uxbasic kitap/pck4g.md` · 2026-05-30 · 75 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 4**  
Bu cilt bütün kütüphanelerin çalıştığını varsayar. Kural değişmez: yeni anahtar sözcük eklemek yerine `INCLUDE`, `NAMESPACE`, `MODULE`, `ALIAS`, `USING`, `DECLARE`, `CALL(DLL,...)` ve sarmalayıcı dosyaları kullanılır.  
Bölümler: 1. bigfp · 2. fp128 · 3. fp80 · 4. uxaimath · 5. uxcollections · 6. uxdataframe · 7. uxgraph · 8. uxllama  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck4g.md`  
### pck4d.md
`uxb/docs/uxbasic kitap/pck4d.md` · 2026-05-30 · 305 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 4**  
Bu ciltte bütün kütüphanelerin çalıştığı varsayılır. Kütüphane kullanmanın ana kuralı şudur: önce dahil et, sonra handle veya değer üret, dönüşü kontrol et, işi yap, en sonda kaynağı kapat. Yeni komut eklemek yerine `INCLUDE`, `NAMESPACE`, `MODULE`, `ALIAS`, `USING`, `DECLARE`, `CALL(DLL,...)` ve sarmalayıcı dosyala...  
Bölümler: 1. bigfp · 2. fp128 · 3. fp80 · 4. uxaimath · 5. uxcollections · 6. uxdataframe · 7. uxgraph · 8. uxllama  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pck4d.md`  
### pck3n.md
`uxb/docs/uxbasic kitap/pck3n.md` · 2026-05-30 · 6 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 3**  
Değişken, programın kısa süreli hafızasıdır. Bir balık tartım çizelgesinde `agirlik`, `boy`, `tankNo`, `tarih` gibi adlar değişkendir. İyi değişken adı, yorum satırı okumadan anlam verir. `x` kısa deneme için olur; gerçek programda `gunlukYemMiktari` daha iyidir.  
Bölümler: Değişkenler, Veri Yapıları, Nesne Düzeni, Dosya, Olay ve Dış Bağlantı · Ana değişken düşüncesi · 1 boyutlu dizi · 2 boyutlu dizi · 3 boyutlu dizi · 4 boyutlu dizi · 5 boyutlu dizi · ARRAY, LIST, DICT, SET  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck3.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pck3n.md`  
### pck3g.md
`uxb/docs/uxbasic kitap/pck3g.md` · 2026-05-30 · 11 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 3**  
Değişken, bellekte bir kutudur. Tip, bu kutunun nasıl okunacağını söyler. `I32` ile tutulan değer tam sayıdır; `F64` ile tutulan değer kesirli bilimsel sayıdır; `PTR` veya `U64` ile tutulan değer çoğu zaman dış kütüphane handle bilgisidir. Bir handle doğrudan sayı gibi görünür ama aslında dış DLL içindeki nesnenin a...  
Bölümler: Değişken kuralları · 2, 3, 4 ve 5 boyutlu diziler · ARRAY, LIST, DICT, SET · Bellek ve pointer ailesi · Nesne yönelimli düzen · EVENT, PIPE, THREAD, PARALEL, SLOT · Veri yapılarının her biri için derin kullanım defteri · Program içi tablolar: sembol, tip, sabit ve hata tabloları  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck3g.md`  
### pck3d.md
`uxb/docs/uxbasic kitap/pck3d.md` · 2026-05-30 · 5 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 3**  
Bu cilt Cilt 2'deki komutları daha uzun program kalıplarına dönüştürür. Amaç, genç programcının `DIM`, `ARRAY`, `LIST`, `DICT`, `SET`, `CLASS`, `EVENT`, `PIPE`, `THREAD`, `PARALEL`, `SLOT`, kanca ve sarmalayıcı kavramlarını gerçek işlere bağlamasıdır.  
Bölümler: Değişken seçme rehberi · ARRAY — dizi · LIST — büyüyen liste · DICT — sözlük · SET — küme · Kanca [hook] ile geliştirme · Sarmalayıcı [wrapper] ile geliştirme · EVENT, PIPE, THREAD, PARALEL, SLOT ile anlamlı sistem  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pck3d.md`  
### pck2n.md
`uxb/docs/uxbasic kitap/pck2n.md` · 2026-05-30 · 77 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 2**  
Bu ciltte amaç komut ezberletmek değil, her komutun program içindeki yerini göstermektir. Önce anahtar kelimeleri görürsün; sonra gerçek parser dağıtımındaki komutlar gelir. Bir anahtar kelime lexer tarafından tanınıyor olabilir ama her hedefte aynı derinlikte işlenmeyebilir. Bu kitapta her şeyin çalıştığını varsayı...  
Bölümler: Dil Yüzeyi, Komutlar, Ön-İşleyici, Tipler, İşleçler ve Yerel Fonksiyonlar · Anahtar kelime tablosu · Parser komutları · Komutların tek tek kullanımı · Ön-işleyici komutları · Veri tipleri · İşleçler · Yerel fonksiyonlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck2.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pck2n.md`  
### pck2g.md
`uxb/docs/uxbasic kitap/pck2g.md` · 2026-05-30 · 142 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 2**  
Bu cilt dil yüzeyini öğretir. Tabloyu ezberlemek yerine her satırdan küçük program çıkar. Bir komutun görevi, sözdizimi ve iki satırlık örneği birlikte verilmiştir.  
Bölümler: Tüm anahtar sözcükler · Anahtar sözcüklerin tek tek kullanımı · Ön-işleyici komutları · Veri tipleri · İşleçler · Ek: Büyük sayı ailesi normal dil özelliği olarak nasıl düşünülür? · Ek: Ön-işleyici geliştirmelerinin normal kullanım kitabı  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck2g.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck2.md`  
### pck2d.md
`uxb/docs/uxbasic kitap/pck2d.md` · 2026-05-30 · 127 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 2**  
Bu ciltte tablo hücreleri kısa ve işe yarar tutuldu: sözdizimi ne yazacağını, görev ise komutun ne yaptığını söyler. Uzun anlatım tablonun altında sınıf başlıklarına ayrılmıştır. Böylece aynı cümle tekrarı yerine her komutun program yazarken nerede işe yaradığı görülür.  
Bölümler: Tüm anahtar sözcükler · Sınıflara göre komut anlatımı · Ön-işleyici komutları · İşleçlerin toplu özeti · Veri tiplerinin toplu özeti  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pck2d.md`  
### pck1n.md
`uxb/docs/uxbasic kitap/pck1n.md` · 2026-05-30 · 7 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 1**  
**Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans niyeti:** MIT Lisansı **Destek notu:** Bu belge ve uXBasic çalışmaları faydalı olursa 50 TL kullanım desteği veya 25$ bağış göndermeniz sevinç verir. IBAN bilgisi kesinleşince buraya yazılmalıdır: `IBAN: TR__ ____ ____ ____ ____ ____ __`.  
Bölümler: Başlangıç, Haklar, Dosyalar, Mimari ve Çalışma Mantığı · Kullanım hakkı ve sorumluluk sınırı · Ön söz · Genç programcıya öğütler · uXBasic dosyaları · Mimari katmanlar · Komut satırı ve kısa fiiller · Üretilen çıktı dosyaları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck1.md`, `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt/pck1n.md`  
### pck1g.md
`uxb/docs/uxbasic kitap/pck1g.md` · 2026-05-30 · 31 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 1**  
**Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans niyeti:** MIT Lisansı **Kaynak kabulü:** Bu genişletilmiş sürüm, `uxb(30.05_4).zip` son kaynak gerçekliği, `30.05_3` içindeki önceki gerçeklik notları, patch/readme/tools/kütüphane klasörleri ve önceki `pck*.md` çalışması üzerine kurulmuş...  
Bölümler: Kullanım hakkı, sorumluluk ve destek · Dosya uzantıları ve çıktılar · Komut satırı çıktıları · Mimari katmanlar · Hook ve wrapper düzeni · Araçlar ve test kapıları  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck1g.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck1.md`  
### pck1d.md
`uxb/docs/uxbasic kitap/pck1d.md` · 2026-05-30 · 6 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 1**  
Bu kitap uXBasic'i yalnız komut listesi olarak değil, çalışan bir düşünme aracı olarak anlatır. Genç programcı için en önemli bilgi şudur: program, bilgisayara verilen emirlerin kuru dizisi değildir; veri toplama, karar verme, dış dünya ile konuşma ve sonucu ölçme düzenidir. uXBasic bu düzeni BASIC tadında okunur bi...  
Bölümler: Ön söz · Kullanım hakkı, lisans ve sorumluluk · Genç programcıya öğütler · Dosya uzantıları · Mimari katmanlar · Kanca ve sarmalayıcı düşüncesi · Çıktılar ve raporlar  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis/pck1d.md`  
### pck.md
`uxb/docs/uxbasic kitap/pck.md` · 2026-05-30 · 47 KB  
**uXBasic Programlayıcının Cep Kitabı**  
**Dosya adı:** `pck.md` **Amaç:** uXBasic öğrenmek, uXBasic ile program yazmak ve uXBasic derleyicisini geliştirmek isteyen genç programcıya cep kitabı vermek. **Kaynak gerçekliği:** Bu kitap, `uxb(30.05_3).zip` içindeki kaynak ağacı, lexer, parser, MIR, çalışma zamanı servis kataloğu, kütüphane kayıtları, VSCode be...  
Bölümler: Kod gerçekliği notu · Bu kitap yedi çalışma oturumu olarak okunmalı · Komut gruplarını kullanma teknikleri · Cep özeti  
Aynı içerik: `uxb/docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis/pck.md`  

## uxb/docs/uxbasic_5_cilt

### cilt_3_freebasic_ile_derleyici_gelistirme.md
`uxb/docs/uxbasic_5_cilt/cilt_3_freebasic_ile_derleyici_gelistirme.md` · 2026-12-06 · 30 KB  
**Cilt III: FreeBASIC ile uXBasic Derleyici Geliştirme**  
Bu cilt uXBasic'i kullanan değil, uXBasic'i geliştiren programcı içindir. Amaç yeni sözdizimi ekleme yarışı değildir. Var olan dil sözleşmesini:  
Bölümler: Kitabın amacı · 1. Derlemeye gerçekten giren kaynak · 2. Kaynak ağacı · 3. Include paketleri · 4. FreeBASIC geliştirme kuralları · 5. Önişlemci A/B mimarisi · 6. Lexer · 7. İfade parser'ı  
S-kayıtları: S-492  
### cilt_1_dil_tip_sistemi_ve_arac_zinciri.md
`uxb/docs/uxbasic_5_cilt/cilt_1_dil_tip_sistemi_ve_arac_zinciri.md` · 2026-12-06 · 23 KB  
**Cilt I: uXBasic Dil, Tip Sistemi ve Araç Zinciri**  
Bu cilt, uXBasic kaynak dosyasının nasıl yazıldığını ve aynı kaynağın lexer, parser, semantik analiz, HIR/MIR, yorumlayıcı ve hedef backend yollarından nasıl geçirildiğini öğretir. Okur bölüm sonunda:  
Bölümler: Kitabın amacı · 1. Derleyiciyi tanıma · 2. Windows 11 x64 ortamı · 3. Kaynak dosya türleri · 4. CLI fiilleri · 5. Program yapısı · 6. Adlar, yorumlar ve ayraçlar · 7. Çekirdek tip sistemi  
S-kayıtları: S-492  
### x64_ffi.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/x64_ffi.output.txt` · 2026-07-25 · 0 KB  
**x64_ffi.output**  
INFO: uXBasic calistirildi INFO: Codegen route: MIR verified -> MIR emitter  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/x64_import.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/x64_inline.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/x64_ffi.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/x64_import.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/x64_inline.output.txt`  
### wat_string_fail_close.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/wat_string_fail_close.output.txt` · 2026-07-25 · 0 KB  
**wat_string_fail_close.output**  
INFO: uXBasic calistirildi ERROR: web backend pipeline basarisiz: WAT string linear-memory lowering is not implemented; refusing fake null handle for "WASM_SKOR="  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/wat_string_fail_close.output.txt`  
### wasm_runtime.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/wasm_runtime.output.txt` · 2026-07-25 · 0 KB  
**wasm_runtime.output**  
HIBRIT_WASM_PASS  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/wasm_runtime.output.txt`  
### reg_magic_hash_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_magic_hash_ast.output.txt` · 2026-07-25 · 0 KB  
**reg_magic_hash_ast.output**  
INFO: uXBasic calistirildi MAGIC_HASH=701 BOOK_REG_MAGIC_HASH_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_magic_hash_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_magic_hash_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_magic_hash_mir.output.txt`  
### reg_file_string_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_file_string_ast.output.txt` · 2026-07-25 · 0 KB  
**reg_file_string_ast.output**  
INFO: uXBasic calistirildi FILE_STRING=DOSYA:902 BOOK_REG_FILE_STRING_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_file_string_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_file_string_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_file_string_mir.output.txt`  
### reg_collection_type_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_collection_type_ast.output.txt` · 2026-07-25 · 0 KB  
**reg_collection_type_ast.output**  
INFO: uXBasic calistirildi COLLECTION_LEN_I32=2 BOOK_REG_COLLECTION_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_collection_type_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_collection_type_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_collection_type_mir.output.txt`  
### reg_collection_full_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_collection_full_ast.output.txt` · 2026-07-25 · 0 KB  
**reg_collection_full_ast.output**  
INFO: uXBasic calistirildi BOOK_REG_COLLECTION_FULL_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_collection_full_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_collection_full_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_collection_full_mir.output.txt`  
### reg_class_recursion_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_class_recursion_ast.output.txt` · 2026-07-25 · 0 KB  
**reg_class_recursion_ast.output**  
INFO: uXBasic calistirildi CLASS_RECURSION=36:18 BOOK_REG_CLASS_RECURSION_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/reg_class_recursion_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_class_recursion_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/reg_class_recursion_mir.output.txt`  
### kargo_stage4_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage4_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_stage4_ast.output**  
INFO: uXBasic calistirildi RAPOR_KOD=7401 RAPOR_DURUM=2 KARGO_ASAMA4_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage4_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage4_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage4_mir.output.txt`  
### kargo_stage3_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage3_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_stage3_ast.output**  
INFO: uXBasic calistirildi KUYRUK=2 SINIRLI_RISK=100 KARGO_ASAMA3_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage3_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage3_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage3_mir.output.txt`  
### kargo_stage2_recursion_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage2_recursion_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_stage2_recursion_ast.output**  
INFO: uXBasic calistirildi KOD_KONTROL=18 KARGO_ASAMA2_RECURSION_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage2_recursion_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage2_recursion_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage2_recursion_mir.output.txt`  
### kargo_stage2_oop_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage2_oop_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_stage2_oop_ast.output**  
INFO: uXBasic calistirildi RISK=85 KARGO_ASAMA2_OOP_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage2_oop_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage2_oop_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage2_oop_mir.output.txt`  
### kargo_stage1_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage1_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_stage1_ast.output**  
INFO: uXBasic calistirildi MODEL_KOD=7001 MODEL_UCRET=112 KARGO_ASAMA1_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_stage1_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage1_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_stage1_mir.output.txt`  
### kargo_main_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_main_ast.output.txt` · 2026-07-25 · 0 KB  
**kargo_main_ast.output**  
INFO: uXBasic calistirildi MERKEZ_KOD=7506 MERKEZ_UCRET=105 MERKEZ_RISK=100 KARGO_MERKEZI_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/kargo_main_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_main_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/kargo_main_mir.output.txt`  
### hibrit_core_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/hibrit_core_ast.output.txt` · 2026-07-25 · 0 KB  
**hibrit_core_ast.output**  
INFO: uXBasic calistirildi TESLIM_SKOR=154 HIBRIT_ASAMA1_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/hibrit_core_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/hibrit_core_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/hibrit_core_mir.output.txt`  
### cilt3_wasm_score_ast_mir_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt3_wasm_score_ast_mir_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt3_wasm_score_ast_mir_ast.output**  
INFO: uXBasic calistirildi WASM_SKOR=108 CILT3_WASM_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt3_wasm_score_ast_mir_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt3_wasm_score_ast_mir_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt3_wasm_score_ast_mir_mir.output.txt`  
### cilt3_pipeline_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt3_pipeline_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt3_pipeline_ast.output**  
INFO: uXBasic calistirildi PIPELINE_RISK=59 CILT3_PIPELINE_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt3_pipeline_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt3_pipeline_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt3_pipeline_mir.output.txt`  
### cilt2_recursion_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_recursion_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt2_recursion_ast.output**  
INFO: uXBasic calistirildi EBOB=21 CILT2_RECURSION_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_recursion_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_recursion_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_recursion_mir.output.txt`  
### cilt2_pipe_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_pipe_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt2_pipe_ast.output**  
INFO: uXBasic calistirildi SAF_PIPE_SONUC=150 CILT2_SAF_PIPE_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_pipe_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_pipe_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_pipe_mir.output.txt`  
### cilt2_oop_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_oop_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt2_oop_ast.output**  
INFO: uXBasic calistirildi OOP_TUTAR=70 CILT2_OOP_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_oop_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_oop_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_oop_mir.output.txt`  
### cilt2_collection_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_collection_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt2_collection_ast.output**  
INFO: uXBasic calistirildi KOLEKSIYON_ADET=2 CILT2_COLLECTION_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt2_collection_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_collection_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt2_collection_mir.output.txt`  
### cilt1_preprocessor_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_preprocessor_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt1_preprocessor_ast.output**  
INFO: uXBasic calistirildi META_TOPLAM=84 CILT1_PREPROCESSOR_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_preprocessor_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_preprocessor_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_preprocessor_mir.output.txt`  
### cilt1_kargo_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_kargo_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt1_kargo_ast.output**  
INFO: uXBasic calistirildi KARGO_UCRETI=79 CILT1_KARGO_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_kargo_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_kargo_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_kargo_mir.output.txt`  
### cilt1_bit_ast.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_bit_ast.output.txt` · 2026-07-25 · 0 KB  
**cilt1_bit_ast.output**  
INFO: uXBasic calistirildi PAKET_BAYRAKLARI=3 CILT1_BIT_PASS INFO: Bellek yurutme basarili  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/cilt1_bit_mir.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_bit_ast.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/cilt1_bit_mir.output.txt`  
### browser_runtime.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/browser_runtime.output.txt` · 2026-07-25 · 0 KB  
**browser_runtime.output**  
154 HIBRIT_PANO_PASS HIBRIT_BROWSER_PASS  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/browser_runtime.output.txt`  
### browser_emit.output.txt
`uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/browser_emit.output.txt` · 2026-07-25 · 0 KB  
**browser_emit.output**  
INFO: uXBasic calistirildi  
Aynı içerik: `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/semantic_json.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/wasm_emit.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/browser_emit.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/semantic_json.output.txt`, `uxb/docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/wasm_emit.output.txt`  
### book_file_string.txt
`uxb/docs/uxbasic_5_cilt/reports/book_file_string.txt` · 2026-07-25 · 0 KB  
**book_file_string**  
DOSYA 902  
### son_rapor.txt
`uxb/docs/uxbasic_5_cilt/examples/projects/kargo_merkezi/son_rapor.txt` · 2026-07-25 · 0 KB  
**son_rapor**  
7506 105 100  
### operasyon_raporu.txt
`uxb/docs/uxbasic_5_cilt/examples/projects/kargo_merkezi/operasyon_raporu.txt` · 2026-07-25 · 0 KB  
**operasyon_raporu**  
7401 2  
### cilt_5_buyuk_projeler_ve_surum_muhendisligi.md
`uxb/docs/uxbasic_5_cilt/cilt_5_buyuk_projeler_ve_surum_muhendisligi.md` · 2026-07-25 · 37 KB  
**uXBasic Beşinci Cilt**  
Bu cilt, ilk dört ciltte ayrı ayrı incelenen dil özelliklerini iki uygulamada birleştirir. Amaç yalnız uzun program yazmak değildir. Bir uXBasic projesinin gereksinimden kaynak koda, kaynak koddan AST/MIR yürütmesine, x64 veya web artifact'ına ve doğrulanmış dağıtım paketine nasıl götürüldüğünü göstermektir.  
Bölümler: Uygulamalı Büyük Projeler ve Sürüm Mühendisliği · 1. Bir program ne zaman çalışıyor sayılır? · 2. Proje dizini · 3. `.uxcli` yanıt dosyası · 4. Derleme kimliği ve artifact kökü · 5. Pozitif ve negatif test · 6. Diferansiyel test · 7. Gereksinimler  
### cilt_4_native_entegrasyon_ve_kutuphaneler.md
`uxb/docs/uxbasic_5_cilt/cilt_4_native_entegrasyon_ve_kutuphaneler.md` · 2026-07-25 · 19 KB  
**Cilt IV: Native Entegrasyon ve Standart Kütüphaneler**  
Bu cilt uXBasic programını Windows API, dış DLL, C/C++/ASM birimi, Python ve standart bilimsel runtime'larla birleştirir. Her entegrasyonda dört konu birlikte ele alınır:  
Bölümler: Kitabın amacı · 1. Native sınırın temel kuralları · 2. Win64 tip eşlemesi · 3. CALL'ın üç anlamı · 4. ABI10 çağrı biçimi · 5. DECLARE FUNCTION · 6. Allowlist ve fail-close · 7. Windows API örneği  
### cilt_2_veri_yapilari_paradigmalar_oop_gorevler.md
`uxb/docs/uxbasic_5_cilt/cilt_2_veri_yapilari_paradigmalar_oop_gorevler.md` · 2026-07-25 · 17 KB  
**Cilt II: Veri Yapıları, Paradigmalar, OOP ve Görevler**  
Bu cilt tek deyimlerden uygulama tasarımına geçer. Dizi, yapı, koleksiyon, namespace, modül, nesne, saf fonksiyon, özyineleme ve görev sistemi aynı dil içinde nasıl konumlanır sorusunu yanıtlar.  
Bölümler: Kitabın amacı · 1. Veri yapısı seçim tablosu · 2. Diziler · 3. TYPE ile yerleşimli veri · 4. ENUM · 5. Çekirdek LIST · 6. Çekirdek DICT · 7. Çekirdek SET  
### README.md
`uxb/docs/uxbasic_5_cilt/README.md` · 2026-07-25 · 4 KB  
**uXBasic Profesyonel Kitaplığı**  
Bu dizin uXBasic'i kullanmak ve FreeBASIC ile geliştirmek isteyenler için beş ciltlik kaynak odaklı kitaplığı içerir. Kitaplık, önceki kılavuzların yeniden düzenlenmiş özeti değildir. Dil ve derleyici sözleşmesi doğrudan `src`, `libsx`, `runtime_ext`, `tests` ve `xtestx` kaynaklarından çıkarılmıştır.  
Bölümler: Ciltler · Bilgi güven düzeyi · Kaynak önceliği · Örnek kaynaklar · Doğrulama ilkesi · Kapsam sınırları · Okuma yolları  

## uxb/docs/uxbasic_pck_kitaplar

### pck2_komut_siniflari_genis.md
`uxb/docs/uxbasic_pck_kitaplar/pck2_komut_siniflari_genis.md` · 2026-11-06 · 134 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 2**  
Bu ciltte tek kitaptaki güçlü anahtar sözcük tablosu korunur; fakat tablo altındaki anlatım artık yalnız kısa tanım değildir. Her sınıfta önce o sınıfın düşünme biçimi verilir, sonra sınıfa ait komutlar tek tek anlatılır, her komut için küçük bir kullanım gösterilir ve sınıf sonunda bir veya birkaç büyük örnekle kom...  
Bölümler: Tüm anahtar sözcükler · Sınıflara göre derin anlatım · Ön-işleyici komutları · Komutları öğrenirken uygulanacak çalışma yöntemi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck2_komut_siniflari_genis.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck2_komut_siniflari_genis.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck2_komut_siniflari_genis.txt`  
### pck1 (2).md
`uxb/docs/uxbasic_pck_kitaplar/pck1 (2).md` · 2026-06-15 · 68 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 1**  
**Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans niyeti:** MIT Lisansı **Kaynak kabulü:** Bu cilt `src(30.05_5).zip` gerçekliği ve yeni komut satırı sözleşmesi üstüne yazılmıştır. Her şeyin çalıştığı kabul edilmiştir. **Destek notu:** Bu belge ve uXBasic çalışmaları faydalı olursa 50 TL...  
Bölümler: Başlangıç, Kullanım Hakkı, Dosyalar, Mimari, Komut Satırı ve Ön-İşleyici · Kullanım hakkı ve sorumluluk sınırı · Ön söz · Genç programcıya öğütler · Mimari örnek: aynı dosyadan rapor, JS ve WAT üretmek · Genel komut satırı davranışı · Ön-işleyici ve sözcük çıktı komutları · Çözümleyici çıktı komutları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck1_cilt1_src30_05_5.md`, `uxb/docs/uxbasic_pck_kitaplar/pck1_cilt1_src30_05_5.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck1_cilt1_src30_05_5.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck1_cilt1_src30_05_5.txt`  
### 30_preprocessor_a_b_ve_hedefli_derleme.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/30_preprocessor_a_b_ve_hedefli_derleme.md` · 2026-06-11 · 6 KB  
**30. Preprocessor A/B ve Hedefli Derleme**  
uXBasic preprocessor, kaynak kodun derleyiciye gitmeden önceki aklını temsil eder. Normal komutlar program çalışırken davranır; preprocessor yönergeleri ise kaynak dosya daha lexer katmanına gitmeden önce çalışır. Bu yüzden `%%IF` ile `IF` aynı şey değildir. `IF` runtime karar yapısıdır; `%%IF` kaynak seçme yapısıdır.  
Bölümler: 30.1. Değer tanımlama · 30.2. Koşullu kaynak seçme · 30.3. Döngülü preprocess · 30.4. Hedef seçme · 30.5. HTML, CSS ve JS blokları · 30.6. WAT/WASM blokları · 30.7. Asset ve manifest ailesi · 30.8. Güvenlik ve kapı yönergeleri  
### .uxb_book_order.txt
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/.uxb_book_order.txt` · 2026-06-11 · 1 KB  
**.uxb_book_order**  
00_kitap_kimligi_ve_yazim_yasasi.md 01_kaynak_belgelerin_tek_kitaba_donusmesi.md 02_yirmi_adimlik_yazim_plani.md 03_kaynak_gercekligi_ve_kanit_haritasi.md 04_komut_yazim_sablonu_ve_tablo_yasasi.md 05_ilk_programlar_ve_ogrenme_yolu.md 06_operatorler_ve_ifade_kurma.md 07_akis_kontrolu.md 08_fonksiyonlar_rekursiyon_ic_...  
### .uxb_book_order.txt
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/.uxb_book_order.txt` · 2026-06-11 · 1 KB  
**.uxb_book_order**  
00_kitap_kimligi_ve_yazim_yasasi.md 01_kaynak_belgelerin_tek_kitaba_donusmesi.md 02_yirmi_adimlik_yazim_plani.md 03_kaynak_gercekligi_ve_kanit_haritasi.md 04_komut_yazim_sablonu_ve_tablo_yasasi.md 05_ilk_programlar_ve_ogrenme_yolu.md 06_operatorler_ve_ifade_kurma.md 07_akis_kontrolu.md 08_fonksiyonlar_rekursiyon_ic_...  
### uxbasic_resmi_teknik_kitap_12_06_1.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_build/uxbasic_resmi_teknik_kitap_12_06_1.md` · 2026-06-11 · 96 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
### 00_kitap_kimligi_ve_yazim_yasasi.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/00_kitap_kimligi_ve_yazim_yasasi.md` · 2026-06-11 · 5 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/00_kitap_kimligi_ve_yazim_yasasi.md`, `uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/00_kitap_kimligi_ve_yazim_yasasi.md`  
### .uxb_book_order.txt
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/.uxb_book_order.txt` · 2026-06-11 · 0 KB  
**.uxb_book_order**  
00_kitap_kimligi_ve_yazim_yasasi.md 01_kaynak_belgelerin_tek_kitaba_donusmesi.md 02_yirmi_adimlik_yazim_plani.md 03_kaynak_gercekligi_ve_kanit_haritasi.md 04_komut_yazim_sablonu_ve_tablo_yasasi.md 05_ilk_programlar_ve_ogrenme_yolu.md 06_operatorler_ve_ifade_kurma.md 07_akis_kontrolu.md 08_fonksiyonlar_rekursiyon_ic_...  
### uxbasic_resmi_teknik_kitap_12_06_1.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_build/uxbasic_resmi_teknik_kitap_12_06_1.md` · 2026-06-11 · 64 KB  
**uXBasic Resmî Teknik Kitabı**  
uXBasic, BASIC dilinin anlaşılır yazım biçimini modern derleyici mimarisiyle birleştiren çok hedefli bir programlama dilidir. Bu dilde amaç yalnızca birkaç komutu çalıştırmak değildir. Amaç; kaynak koddan başlayıp preprocess, lexer, parser, AST, semantic denetim, MIR, runtime servisleri ve hedef kod üretimine kadar ...  
Bölümler: 12.06_1 Çalışan Kaynak Baskısı · 1. Kitap kimliği ve yazım yasası · 2. PCK belgelerini tek kitaba dönüştürme mantığı · 3. Kaynak gerçekliği ve kanıt haritası · 4. İlk programlar ve öğrenme yolu · 5. Değişkenler, tipler ve bellekte düşünme · 6. Operatörler ve ifade kurma · 7. Akış kontrolü  
### uxb_include_dizini_ayrim_notu.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_include_dizini_ayrim_notu.md` · 2026-06-10 · 2 KB  
**uXBasic INCLUDE / %%INCLUDE Ayrım Notu**  
Bu not, `tests` klasöründeki gerçek çalışma sonucu ile `pck` belgelerinde tanımlanan include davranışını eşleştirir.  
Bölümler: Kural · Kod akışı · Test sınıflandırması · Çalışma sonucu · Not  
### UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR (1).txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR (1).txt` · 2026-06-02 · 21 KB  
**uXBasic TRUE/FALSE, BASIC eşitliği ve Logic16 operatörleri — tüm katman kesin karar**  
Bu dosya src.zip içindeki son kaynak ağacı incelenerek yazıldı. Önceki operatör yamaları doğru yöndeydi, fakat tüm katmanlara aynı anda davranış tanımı verilmediği için eksik kaldı. Bu paket önceki operatör paketlerinin üstüne uygulanacak tamamlayıcı pakettir.  
Bölümler: 1. Bilinen Kaynakta görülen gerçek durum · 2. Kesin boolean değeri · 3. Logic16 resmi operatör isimleri · 4. Kabul edilecek eş adlar · 5. İşlem önceliği ve yön · 6. AST çocuk modeli · 7. Tüm katmanlarda yapılacaklar  
### UXBASIC_CODEX_UYGULAMA_EMIR_PLANI.txt
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_CODEX_UYGULAMA_EMIR_PLANI.txt` · 2026-06-02 · 66 KB  
**UXBASIC_CODEX_UYGULAMA_EMIR_PLANI**  
UXBASIC / UXM SOURCE KURTARMA VE CODEX UYGULAMA EMIR PLANI Kaynak: src(1).zip taramasi Tarih: 2026-06-02  
### BURAYA_PCK_KITAP_BELGELERINI_KOPYALA.txt
`uxb/docs/uxbasic_pck_kitaplar/BURAYA_PCK_KITAP_BELGELERINI_KOPYALA.txt` · 2026-06-02 · 0 KB  
**BURAYA_PCK_KITAP_BELGELERINI_KOPYALA**  
PCK/kitap/buyuk belge kaynaklari burada tutulur. PDF/DOCX dosyalari V2de raw saklanir; txt/mdye cevrilen halleri belge klasorune konursa indexlenir.  
### cli seceneleri ve cli contract.txt
`uxb/docs/uxbasic_pck_kitaplar/cli seceneleri ve cli contract.txt` · 2026-06-01 · 30 KB  
**Parse markdown table rows from audit**  
anlasilan tum cli komutlar var. o halde belirtilen kurallarda yamasini yaz.  
Bölümler: JSON ortak minimum  
### UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR.txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR.txt` · 2026-06-01 · 10 KB  
**uXBasic TRUE/FALSE, BASIC eşitliği ve Logic16 operatörleri — tüm katman kesin karar**  
Bu dosya src.zip içindeki son kaynak ağacı incelenerek yazıldı. Önceki operatör yamaları doğru yöndeydi, fakat tüm katmanlara aynı anda davranış tanımı verilmediği için eksik kaldı. Bu paket önceki operatör paketlerinin üstüne uygulanacak tamamlayıcı pakettir.  
Bölümler: 1. Kaynakta görülen gerçek durum · 2. Kesin boolean değeri · 3. Logic16 resmi operatör isimleri · 4. Kabul edilecek eş adlar · 5. İşlem önceliği ve yön · 6. AST çocuk modeli · 7. Tüm katmanlarda yapılacaklar  
### pck_tek_kitap.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck_tek_kitap.md` · 2026-05-31 · 670 KB  
**uXBasic Programlayıcının Cep Kitabı**  
**Tek kitap sürümü:** `pck_tek_kitap.md` **Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans durumu:** MIT Lisansı niyetiyle hazırlanmıştır. **Kaynak kabulü:** Bu dosya, `uxbasic kitap.zip` içindeki `pck*.md` ve `pck1<harf>.md` ailesinin bütün sürümlerini, ayrıca `uxb(30.05_4).zip` içindek...  
Bölümler: Ön söz · Kullanım hakkı ve sorumluluk · Bu tek kitap nasıl birleştirildi? · İçindekiler · uXBasic kaynak ağacından gelen çalışma kararları · Kullanım hakkı, sorumluluk ve destek · Dosya uzantıları ve çıktılar · Komut satırı çıktıları  
### pck_src30_05_5_guncel.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck_src30_05_5_guncel.md` · 2026-05-31 · 370 KB  
**uXBasic Programlayıcının Cep Kitabı — src(30.05_5) Birleşik Güncel Baskı**  
Bu kitap, daha önce üretilmiş `pck.md` ve `pck1*` … `pck5*` dosyalarındaki dağınık bilgi, tablo ve örnekleri tek akışta birleştirir. Bu baskıda `src(30.05_5).zip` kaynak ağacı son gerçeklik kabul edilmiştir; yamalarda görünen yeni kararlar artık “yama” değil, dilin normal çalışma yüzeyi gibi anlatılır. Kitap program...  
Bölümler: Kullanım hakkı, lisans ve sorumluluk · Son gerçeklik: src(30.05_5) ile gelen ana yüzey · İçindekiler · Komut satırı ve çıktı sözleşmesi · Akış ve karar · Hata yakalama ve güvenli çıkış · Olay ve eşzamanlılık · Yordam, çağrı ve dış bağlantı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck_src30_05_5_guncel.txt`  
### PATCH_KARAR_DOKUMANLARI_BIRLESIK.txt
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/evidence_docs/PATCH_KARAR_DOKUMANLARI_BIRLESIK.txt` · 2026-05-31 · 49 KB  
**uxbasic_logic16_all_layers_patch/docs/UXB_LOGIC16_OPERATOR_ALL_LAYERS_KESIN_KARAR.txt**  
Bu dosya src.zip içindeki son kaynak ağacı incelenerek yazıldı. Önceki operatör yamaları doğru yöndeydi, fakat tüm katmanlara aynı anda davranış tanımı verilmediği için eksik kaldı. Bu paket önceki operatör paketlerinin üstüne uygulanacak tamamlayıcı pakettir.  
Bölümler: 1. Kaynakta görülen gerçek durum · 2. Kesin boolean değeri · 3. Logic16 resmi operatör isimleri · 4. Kabul edilecek eş adlar · 5. İşlem önceliği ve yön · 6. AST çocuk modeli · 7. Tüm katmanlarda yapılacaklar · 1. Kaynakta görülen gerçek durum  
### UXB_LLM_EGITIM_VERI_FABRIKASI_NOTU.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_LLM_EGITIM_VERI_FABRIKASI_NOTU.md` · 2026-05-31 · 1 KB  
**UXB LLM Eğitim Veri Fabrikası Notu**  
uXBasic’i LLM’ye öğretmenin en değerli yolu kitap değil, derleyici çıktılı gerçek veri üretmektir.  
Bölümler: Ana kayıt paketi · Veri türleri · Model ayrımı · Kural  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_LLM_EGITIM_VERI_FABRIKASI_NOTU.txt`  
### UXB_KURTARMA_REGRESYON_GUNLUGU.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_KURTARMA_REGRESYON_GUNLUGU.md` · 2026-05-31 · 1 KB  
**UXB Kurtarma ve Regresyon Günlüğü**  
Bu dosya, 31.05 tarihli ADIM36/ADIM45 snapshot ve raporlardan çıkarılan ana olayı özetler.  
Bölümler: Zaman akışı · ADIM43 manuel takip listesi · Kurtarma ilkesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_KURTARMA_REGRESYON_GUNLUGU.txt`  
### UXB_IPTAL_RED_KARARLAR.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_IPTAL_RED_KARARLAR.md` · 2026-05-31 · 1 KB  
**UXB İptal, Reddedilen ve Yanlış Karar Defteri**  
Bu dosya, tekrar ortaya çıkıp sistemi bozmasın diye istenmeyen kararları tutar.  
Bölümler: Aktif dil yüzeyine alınmayacaklar · Dikkat gerektiren kararlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_IPTAL_RED_KARARLAR.txt`  
### UXB_FULL_SURFACE_PARITY_YASAM_DONGUSU.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_FULL_SURFACE_PARITY_YASAM_DONGUSU.md` · 2026-05-31 · 2 KB  
**UXB Full Surface Parity Yaşam Döngüsü**  
Lexer yüzeyindeki her öğe mimaride yaşam döngüsüne sahip olmak zorundadır. Bir öğe bazı hedeflerde çalışmayabilir; fakat bu bile uygulamadır. Çünkü desteklenmeyen hedefte açık diagnostic üretmek de gerçek davranıştır.  
Bölümler: Kural · Katman matrisi · Implementation zorunlu mu? · İlk kapatılması gereken yüzeyler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_FULL_SURFACE_PARITY_YASAM_DONGUSU.txt`  
### UXB_DIL_YUZEYI_TOPLU_OZET.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_DIL_YUZEYI_TOPLU_OZET.md` · 2026-05-31 · 2 KB  
**UXB Dil Yüzeyi Toplu Özeti**  
Bu dosya tüm özellikleri tek tek uygulama kodu gibi tekrar üretmez; hangi yüzeylerin izlenmesi gerektiğini imalat listesi olarak tutar.  
Bölümler: Komut aileleri · Ön-işleyici yüzeyi · Veri tipleri · Veri yapıları · Yerel fonksiyonlar · Operatörler · Kütüphane aileleri · Hedefler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_DIL_YUZEYI_TOPLU_OZET.txt`  
### UXB_ANA_IMALAT_KARAR_DEFTERI.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_ANA_IMALAT_KARAR_DEFTERI.md` · 2026-05-31 · 4 KB  
**UXB Ana İmalat Karar Defteri**  
Bu dosya, uXBasic’in imalatında bilinmesi gereken ana kararları toparlar. Buradaki amaç kitap yazmak değil, derleyici üretiminde karar kaybını engellemektir.  
Bölümler: A. Dil kimliği · B. Full Surface Parity kararı · C. Operatör kararları · D. TRUE/FALSE ve Logic16 · E. Kanonik anahtar kararları · F. IMPORT kararı · G. CLI kararları · H. Test ve çıktı kararı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs/UXB_ANA_IMALAT_KARAR_DEFTERI.txt`  
### README_ANA_IMALAT_BILGI_BANKASI.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/README_ANA_IMALAT_BILGI_BANKASI.md` · 2026-05-31 · 3 KB  
**uXBasic Ana İmalat Bilgi Bankası**  
**Amaç:** Bu klasör, bugüne kadar oluşan uXBasic bilgilerini tek bir imalat belleği olarak toplar. Burada yeni kitap yazılmadı; PCK kitapları, operator/logic16 kararları, full-surface parity analizleri, kurtarma raporları ve kaynak zip manifestleri aynı pakette düzenlendi.  
Bölümler: 1. Ana hedef · 2. Kaynak zipleri · 3. Ana klasörler · 4. Durum özeti · 5. En önemli kurallar · 6. Kullanılacak ana dosyalar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/README_ANA_IMALAT_BILGI_BANKASI.txt`  
### uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU (1).txt
`uxb/docs/uxbasic_pck_kitaplar/uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU (1).txt` · 2026-05-31 · 14 KB  
**uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU (1)**  
uXBasic Operatör Gerçekliği, Öncelik Tablosu ve Kesin Yama Notu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/uXBasic_OPERATORLER_KESIN_SOZ_DIZIMI_ONCELIK_VE_YAMA_NOTU.txt`  
### src_zip_loss_audit_report.md
`uxb/docs/uxbasic_pck_kitaplar/src_zip_loss_audit_report.md` · 2026-05-31 · 6 KB  
**src.zip Kayıp/Silinen Modül İnceleme Raporu**  
Son `src.zip`, `src(30.05_5).zip` tabanına göre **kaynak modül kaybı içeriyor**. Bu yalnız sıkıştırma farkı değil: `src(30.05_5).zip` içinde bulunan **18 kaynak dosya `src.zip` içinde yok**. Ayrıca 73 ortak dosyada içerik değişmiş; en büyük küçülmeler `lexer_preprocess.fbs`, `type_infer_expr.fbs`, `semantic_step3_ga...  
Bölümler: Özet karar · Boyut karşılaştırması · src.zip içinde kaybolan dosyalar · En büyük küçülen ortak dosyalar · ADIM45/Copilot ekranı ile src.zip tutarsızlığı · ADIM36/ADIM45 rapor kanıtı · Hüküm · Önerilen güvenli işlem  
### pck3_cilt3_degisken_veri_nesne_hook_wrapper.md
`uxb/docs/uxbasic_pck_kitaplar/pck3_cilt3_degisken_veri_nesne_hook_wrapper.md` · 2026-05-31 · 41 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 3**  
**Hazırlayan:** Zühtü Mete Dinler **Cilt amacı:** 2. ciltteki komut tablosunu tekrar etmek değil; o komutları gerçek program kurma düzenine çevirmek. **Kaynak kabulü:** `src(30.05_5)` son gerçeklik kabul edilmiştir. Bu ciltte `BIGI`, `BIGINT`, `BIGD`, `BIGF`, `BALL`, koleksiyonlar, olay sistemi, kanca [derleyici akı...  
Bölümler: Değişkenler, Veri Yapıları, Nesne Düzeni, Kanca, Sarmalayıcı ve Eşzamanlı Tasarım · 1. Değişken düşüncesi: ad, tip, ömür, kapsam · 2. Tip ailesi ve sayı seçimi · 3. Diziler: 1, 2, 3, 4 ve 5 boyutlu düşünme · 4. LIST, DICT, SET ve ARRAY ile tablo kurma · 5. Tampon, işaretçi, ham bellek ve güvenli handle düzeni · 6. TYPE, CLASS ve nesne düzeni · 7. NAMESPACE, MODULE, USING, ALIAS, INCLUDE ve IMPORT ile proje örgüsü  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck3_cilt3_degisken_veri_nesne_hook_wrapper.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck3.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck3_cilt3_degisken_veri_nesne_hook_wrapper.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck3_cilt3_degisken_veri_nesne_hook_wrapper.txt`  
### pck (1).md
`uxb/docs/uxbasic_pck_kitaplar/pck (1).md` · 2026-05-31 · 254 KB  
**uXBasic Programlayıcının Cep Kitabı — src(30.05_5) Birleşik Güncel Baskı**  
Bu kitap, daha önce üretilmiş `pck.md` ve `pck1*` … `pck5*` dosyalarındaki dağınık bilgi, tablo ve örnekleri tek akışta birleştirir. Bu baskıda `src(30.05_5).zip` kaynak ağacı son gerçeklik kabul edilmiştir; yamalarda görünen yeni kararlar artık “yama” değil, dilin normal çalışma yüzeyi gibi anlatılır. Kitap program...  
Bölümler: Kullanım hakkı, lisans ve sorumluluk · Son gerçeklik: src(30.05_5) ile gelen ana yüzey · İçindekiler · Komut satırı ve çıktı sözleşmesi · Akış ve karar · Hata yakalama ve güvenli çıkış · Olay ve eşzamanlılık · Yordam, çağrı ve dış bağlantı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck_src30_05_5_guncel.md`, `uxb/docs/uxbasic_pck_kitaplar/pck_src30_05_5_guncel.txt`  
### adim50_src_taban_son_ozellik_analizi (1).md
`uxb/docs/uxbasic_pck_kitaplar/adim50_src_taban_son_ozellik_analizi (1).md` · 2026-05-31 · 11 KB  
**Adım 50 – `src` ZIP taban-son özellik ve kayıp analizi**  
Bu raporda taban `src(30.05_1).zip`, son paket `src(31.05_3).zip` kabul edilmiştir. Karşılaştırma dosya adı, açılmış boyut, CRC ve sembol taramasına göre yapılmıştır.  
Bölümler: 1. Net hüküm · 2. Kronolojik ZIP özeti · 3. Sıralı değişim akışı · 4. Tabana göre yeni eklenen dosyalar ve görünen amaçları · 5. Eklenen özellik aileleri · 6. Tabana göre dosya kaybı · 7. Fakat sembol/API kaybı ve riskler · 8. Son paket `31.05_3`te küçülen/kaybolmuş olabilecek davranışlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/adim50_src_taban_son_ozellik_analizi (2).md`, `uxb/docs/uxbasic_pck_kitaplar/adim50_src_taban_son_ozellik_analizi.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/adim50_src_taban_son_ozellik_analizi.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/adim50_src_taban_son_ozellik_analizi.md`  
### adim50_kaldirilan_sembol_baglanti_analizi.md
`uxb/docs/uxbasic_pck_kitaplar/adim50_kaldirilan_sembol_baglanti_analizi.md` · 2026-05-31 · 18 KB  
**Adım 50 - Önceki ZIPlerden kaldırılan sembol/değişken bağlantı analizi**  
Taban seri: src(30.05_1).zip → son zip: src(31.05_3).zip. Bu analiz önceki ZIPlerde tanımlı olup son ZIPte aynı isimle tanımı kalmayan sembolleri inceler.  
Bölümler: Kısa hüküm · Kritik/Yüksek geri alma tablosu · Tüm kaldırılan semboller  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/adim50_kaldirilan_sembol_baglanti_analizi.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/adim50_kaldirilan_sembol_baglanti_analizi.md`  
### UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR.txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR.txt` · 2026-05-31 · 8 KB  
**UXB_TRUE_FALSE_LOGIC16_KESIN_KARAR**  
uXBasic TRUE/FALSE ve 16 Mantıksal Operatör Kesin Söz Dizimi  
### UXB_OPERATOR_LOGIC16_LAYER_MATRIX.txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_OPERATOR_LOGIC16_LAYER_MATRIX.txt` · 2026-05-31 · 2 KB  
**Operatör katman matrisi**  
### UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_OPERATOR_ESITLIK_BASIC_UYUMLULUK_KESIN_KARAR.txt` · 2026-05-31 · 12 KB  
**uXBasic Operatör Kesin Söz Dizimi, Öncelik, Yön ve BASIC Eşitlik Uyumluluğu**  
Bu belge, src(30.05_5) kaynak ağacındaki lexer/parser operatör gerçekliği üzerine hazırlanmış kesin düzeltme notudur. Amaç, uXBasic'te hem BASIC kökenli `IF a = b THEN` yazımını korumak hem de modern `a == b` karşılaştırmasını resmi hale getirmektir.  
### UXB_FULL_SURFACE_PARITY_NO_YORUM_VE_GOREV_LISTESI.txt
`uxb/docs/uxbasic_pck_kitaplar/UXB_FULL_SURFACE_PARITY_NO_YORUM_VE_GOREV_LISTESI.txt` · 2026-05-31 · 20 KB  
**UXB_FULL_SURFACE_PARITY_NO_YORUM_VE_GOREV_LISTESI**  
uXBasic Full Surface Parity — NO Hücreleri Yorum ve Görev Listesi Bu rapor, `uxbasic_full_surface_parity_analysis_3105_2` çıktısındaki keyword/operator coverage proxy tablolarından türetilmiştir. Amaç, tabloda görülen `NO` değerlerinin ne anlama geldiğini ve hangi katmanda ne yapılması gerektiğini saf Türkçe ile açı...  
### README.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/README.md` · 2026-05-31 · 1 KB  
**UXBasic Ana İmalat Bilgi Paketi**  
Bu paket, 29.05 sonrası uXBasic üretim hattını yeniden kurmak için hazırlanmış **bilgi ve karar arşividir**. Kaynak kodu tekrar üretmek için değil; hangi kararın, hangi ZIP/yama/belge hattından geldiğini kaybetmemek için kullanılır.  
Bölümler: Paket kapsamı · Altın kaynak sırası · Kesin uyarı  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/README.md`  
### KURULUM_VE_DOGRULAMA_DISIPLINI.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/07_KURULUM_DOGRULAMA/KURULUM_VE_DOGRULAMA_DISIPLINI.md` · 2026-05-31 · 1 KB  
**Bundan Sonra Kullanılacak Kurulum ve Doğrulama Disiplini**  
Yeni imalat tabanı olarak önce `src_31_05_3_ADIM50_MASTER_V2.zip` açılmalıdır. Eski ZIP’lerden dosya komple ezme yapılmayacak; gerekirse bu bilgi paketindeki tablolarla sembol/fragman taşınacaktır.  
Bölümler: 1. Kaynak seçimi · 2. Yasak komutlar · 3. İlk statik kontroller · 4. Derleme/test sırası · 5. Raporlama  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/07_KURULUM_DOGRULAMA/KURULUM_VE_DOGRULAMA_DISIPLINI.md`  
### src_zip_kronolojik_analiz_raporu.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/src_zip_kronolojik_analiz_raporu.md` · 2026-05-31 · 7 KB  
**src ZIP kronolojik analiz raporu**  
Not: ZIP arşivinin gerçek oluşturulma zamanı ZIP formatında güvenilir tek alan olarak saklanmaz; burada sıralama dosya adındaki tarih/sıra (`30.05_1` ... `31.05_3`) ve ZIP içindeki dosya zaman damgalarıyla yapılmıştır.  
Bölümler: 1) ZIP özet tablosu · 2) Sıralı farklar · 3) Taban dosya = en eski ZIP · 4) En son ZIP hakkında hüküm · 5) Son ZIPte tabana göre yeni gelen dosyalar · 6) Son ZIPte önceki ZIPe göre en çok küçülen dosyalar · 7) Son ZIPte önceki ZIPe göre en çok büyüyen dosyalar · 8) 31.05_0 / 31.05_1 / 31.05_2 notu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/src_zip_kronolojik_analiz_raporu.md`  
### RAPTOR_HASAR_TESPIT_VE_KURTARMA_NOTU.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/RAPTOR_HASAR_TESPIT_VE_KURTARMA_NOTU.md` · 2026-05-31 · 3 KB  
**Raptor/Copilot Hasar Tespit ve Kurtarma Notu**  
Bu çalışma ağacı temiz değil. Üzerinde doğrudan ezme, merge veya push yapılmamalı.  
Bölümler: Kısa karar · Tehlikeli görünen alanlar · Ezilirse ne olur? · En güvenli kurtarma yolu · Raptor/Copilot için net hüküm  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/RAPTOR_HASAR_TESPIT_VE_KURTARMA_NOTU.md`  
### COPILOT_UXB_CONTENT_INCELEME_RAPORU.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/COPILOT_UXB_CONTENT_INCELEME_RAPORU.md` · 2026-05-31 · 4 KB  
**COPILOT_UXB_CONTENT_KOPYA İnceleme Raporu**  
İncelenen dosya: `COPILOT_UXB_CONTENT_KOPYA.zip` Zip içindeki metin dosyası: 25 Tekil içerik sayısı (SHA1): 18 `git clean`: 0 `git reset`: 0 `git restore`: 1 (komut değil, yardım metni olarak bulundu) `Remove-Item`/silme benzeri: 5 (UXBasic hattında değil; geçici `.tmp_*` dosyaları için) `git add`: 25 `git commit`: ...  
Bölümler: Ana hüküm · Kanıtlanan komut aileleri · Silme açısından sonuç · Şimdi önerilen güvenli işlem · İlgili dosya özet tablosu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/COPILOT_UXB_CONTENT_INCELEME_RAPORU.md`  
### src7_oop_runtime_step2_notes.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_oop_runtime_step2_notes.md` · 2026-05-31 · 2 KB  
**src7 OOP Runtime Step 2 Patch**  
Bu paket, src7 feature matrix raporundaki CLASS METHOD / CONSTRUCTOR / DESTRUCTOR kopukluğunu kapatmak için hazırlanmıştır.  
Bölümler: Değişen parçalar · Test · Kalan eksikler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_oop_runtime_step2_notes.md`  
### src7_mir_delete_step3_notes.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_mir_delete_step3_notes.md` · 2026-05-31 · 0 KB  
**src7 MIR DELETE Step 3 Patch**  
Bu paket, feature matrix raporunda `DELETE` için görünen MIR/MIR evaluator boşluğunu kapatmak üzere hazırlanmıştır.  
Bölümler: Değişen dosyalar · Dürüst sınır · Test  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_mir_delete_step3_notes.md`  
### src7_completion_patch_notes.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_completion_patch_notes.md` · 2026-05-31 · 0 KB  
**src7 completion patch notes**  
Bu paket, feature matrix'te gorunen en kritik kopukluklardan biri olan `CLASS METHOD / CONSTRUCTOR / DESTRUCTOR body` sorununa odaklanir.  
Bölümler: Degisen dosyalar · Yeni test · Bilerek tamamlanmayanlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/src7_completion_patch_notes.md`  
### yapilanlar.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/yapilanlar.md` · 2026-05-31 · 72 KB  
**Yapilanlar**  
x64 codegen'de class method dispatch zinciri tamamlandi: method owner type cozumleme receiver'in RCX lane'ine yerlestirilmesi prologue'da THIS/ME local bind field resolver'da THIS/ME type fallback CLASS routine emit (method/ctor/dtor) x64 emit pass'ine baglandi. DIM class variable pointer storage lane'i aktif edildi...  
Bölümler: 2026-04-30 · 2026-04-30 · 2026-04-29 · 2026-04-13 · 2026-04-12 · 2026-04-11 · 2026-04-08 · Commit Kaydi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/yapilanlar.md`  
### uxbasic_mimari.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/uxbasic_mimari.md` · 2026-05-31 · 9 KB  
**uXBasic Compiler Mimarisi**  
uXBasic su an cok katmanli bir compiler + interpreter mimarisine sahip:  
Bölümler: 1. Genel Bakis · 1.1 Anahtarlamali Yurutme (ARGE Parse Komutlari) · 2. Dizin Bazli Katmanlar · 3. Derleme Akisi · 4. CALL(DLL) ve IMPORT Mimarisi · 5. x64 Build Lane'in Guncel Durumu · 6. Su Anki Gucler · 7. Su Anki Sinirlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/uxbasic_mimari.md`  
### unutmaman.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/unutmaman.md` · 2026-05-31 · 7 KB  
**Şu an src15 gerçek durumu**  
unutmaman gereken bir seyde hem debuh modda hemde normal modda bizim tup raporlarimiz log dosyalarina kaydediliyor. ayrica her katmanin ciktilari json olarak kayit ediliyor. simdi asagidaki plani harfiyen uygula. gerekirse gelistirmelerini yap. not src15 su anki src klasorunun ziplenerek sistem olusturmak icin baska...  
Bölümler: Debug token sayısı nedir? · Çıkış sistemi için doğru plan · 8A-2.5 — Merkezi çıktı/log sistemi · Compiler çıktısı ile program çıktısı ayrımı · Derlenen dosyaya özel log  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/unutmaman.md`  
### uXBasic_8A_8B_8C_klasor_agaci_plan_belgesi.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/uXBasic_8A_8B_8C_klasor_agaci_plan_belgesi.md` · 2026-05-31 · 31 KB  
**uXBasic Hamle 8A / 8B / 8C Plan Belgesi ve Yeni Klasör Ağacı Taslağı**  
**Tarih:** 2026-05-02 **Amaç:** Önceki sohbet kayıtlarında dağınık halde geçen Hamle 8A, 8B, 8C ayrımını ve uXBasic için hedeflenen yeni klasör ağacı planını tek belgede toplamak.  
Bölümler: 1. Ana bağlam · 2. Hamle 8A — Hamle 1–7 Kapanış Borçları ve Coverage Temizleme · 3. 8A Alt İşleri · 4. Hamle 8B — OOP / VTable / Interface / Operator Overload Genişletmesi · 5. Hamle 8C — Klasör Ağacı, Modülerleşme ve Manifest Temizliği · 6. Yeni uXBasic Klasör Ağacı Planı · 7. Mevcut `src17` yapısından yeni yapıya geçiş haritası · 8. 8C geçiş kuralları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/uXBasic_8A_8B_8C_klasor_agaci_plan_belgesi.md`  
### src17_mimari_eksiklik_raporu.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/src17_mimari_eksiklik_raporu.md` · 2026-05-31 · 16 KB  
**uXBasic `src17` Mimari İnceleme ve Eksiklik Raporu**  
**Tarih:** 2026-05-02 **İncelenen paketler:** `src10`, `src11`, `src13`, `src15`, `src16`, `src17` **Ana odak:** `src17` kaynak gerçekliği, önceki bağlamdaki 8A/8A-3/8A-4 beklentileriyle karşılaştırma.  
Bölümler: 1. Kısa hüküm · 2. Sürüm karşılaştırma özeti · 3. `src17` mimari yapısı · 4. Bağlamdaki kritik hatalar `src17`de giderilmiş mi? · 5. Açık büyük eksiklikler · 6. Hamle 8A açısından durum · 7. Mimari risk sınıflandırması · 8. Önceliklendirilmiş yapılacaklar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/src17_mimari_eksiklik_raporu.md`  
### plan.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/plan.md` · 2026-05-31 · 9 KB  
**uXBasic Fazli Operasyon Plani**  
Tarih: 2026-04-11 Kapsam: Dilin tum katmanlarindaki eksikleri sistematik olarak kapatma plani  
Bölümler: 1) Referans Dokumanlar · 1.1) Kanonik Dokuman Modeli · 1.2) Bugun Bitirme (2026-04-20) - Tek Kritik Yol · 2) Fazlar · 3) Sayisal Oncelik ve Birliktelik · 4) Isletim Kurali · 4.1) Son Oneriler Zorunlu Raporlama Kurali · 5) Otonom Cok Ajanli Paralel Isletim  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/plan.md`  
### pek2.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/pek2.md` · 2026-05-31 · 26 KB  
**uXBasic Teknik El Kitabi (pek2.md)**  
Bu belge, proje gercegini tek yerde toplamak icin yazildi.  
Bölümler: 0) Bu Belgenin Sozlesmesi · 1) Projede Nerede Kalindi? · 2) Belgeler Arasi Farklar ve Celiski Cozumu · 3) Lexical Katman (Token Kurallari) · 4) Expression Sistemi · 5) Komutlar (Statement) - Sistematik Rehber · 5.1 Temel Komutlar · 5.2 Atama ve Sayac Komutlari  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/pek2.md`  
### pek.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/pek.md` · 2026-05-31 · 24 KB  
**uXBasic Teknik Kitap (pek.md)**  
Bu dokumanin amaci, proje gercegini parser ve test kaynaklarindan cikartip tek yerde, celiskisiz ve sistematik halde sunmaktir.  
Bölümler: 0. Amac ve Okuma Sekli · 1. Projede Nerede Kalindik? (Durum Ozeti) · 2. Mevcut Dokumanlara Elestirel Degerlendirme · 3. Dil Cekirdegi: Lexer ve Parser Gercegi · 4. Statement Komut Referansi (Syntax + Ornek) · 4.0 Atama ve ifade tabanli statementlar · 4.1 Kontrol akis komutlari · 4.2 Deklarasyon ve program yapisi komutlari  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/pek.md`  
### include.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/include.md` · 2026-05-31 · 93 KB  
**🔴 1. `#include` nedir? (FreeBASIC tarafı)**  
Ama AST JSON sorunu hâlâ duruyor. Artık sebep büyük ihtimalle şunlardan biri:  
Bölümler: 🟢 2. `%%INCLUDE` nedir? (uXBasic tarafı) · ⚠️ Kritik ayrım · 💥 Problem nerede çıktı? · 🔥 Neden yanlış? · 🧠 Doğru mimari · ⚠️ src12’de yapılan değişim neden riskli? · 🧨 Büyük hata tipi (çok önemli) · 🎯 Sana net teşhis  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/include.md`  
### inceleme.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/inceleme.md` · 2026-05-31 · 22 KB  
**PCK2.MD Uyum Incelemesi (Kod + Dokumantasyon + Test Plani)**  
Tarih: 2026-04-21 Kapsam: PCK2.MD dosyasinin bastan sona okunmasi (1-4548), mevcut kod tabani (`src/*`), test manifest/plani (`tests/manifest.csv`, `tests/plan/command_compatibility_win11.csv`) ve ana dokumanlar (`PCK4.md`, `ProgramcininElKitabi.md`) ile karsilastirma.  
Bölümler: 1) Yurutme Ozeti · 2) Metodoloji · 3) Kritik Bulgular (Yuksek Oncelik) · 4) Komut/Syntax Uyum Matrisi (Ozet) · 5) PCK2 Icindeki Yapisal Sorunlar · 6) Belge Bazli Uyum Durumu · EK-01: Tablolu Kanit Ozeti (Append-Only) · 9. Parser-Uyumlu Standart Söz Dizimi Komutları ve Dahili Fonksiyonlar Durumu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/inceleme.md`  
### analiz.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/analiz.md` · 2026-05-31 · 21 KB  
**Ajan Analizleri (Kelimesi Kelimesine)**  
Şimdi tam görseli oluşturabilirim. Bulguları kompakt rapor halinde sunuyorum:  
Bölümler: Ajan Analizi 1 - Stride completion audit · FOR EACH Pointer İterasyonunda elemStrideBytes Semantiği — Tamamlanma Kanıtı · Ajan Analizi 2 - Width diagnostics audit · **Hata Mesaj Formatı** (layout.fbs) · **Test Kasları** (run_memory_width_semantics.bas) · **Backward Uyumluluk** (WIDTH MISMATCH substring) · **Bilgiler Kaynağı** · Ajan Analizi 3 - Stride fail-fast vectors audit  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/analiz.md`  
### WORK_QUEUE.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/WORK_QUEUE.md` · 2026-05-31 · 17 KB  
**uXbasic Work Queue (Plan-Aligned)**  
Kanonik kural plan.md dosyasindadir: Her teslim/yanit sonunda Son oneriler bolumu zorunludur. Bu bolumde, mevcut prompt istek durumu ve onceki promptlardan kalan eksikler birlikte raporlanir.  
Bölümler: Capraz Not (Plan Uyum) · Sira 1 - Parser Cekirdegi · Sira 2 - Legacy Davranis Portu · Sira 3 - Syntax Geçis Kurallari · Sira 4 - Timer Genisletmesi · Sira 5 - Dogrulama · Sira 6 - Gercek AST Uretimi · Sira 7 - Dinamik Token Yonetimi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/WORK_QUEUE.md`  
### Untitled-1.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/Untitled-1.md` · 2026-05-31 · 31 KB  
**🔴 1. `#include` nedir? (FreeBASIC tarafı)**  
`#include` = **FreeBASIC’in kendi preprocessor komutu**  
Bölümler: 🟢 2. `%%INCLUDE` nedir? (uXBasic tarafı) · ⚠️ Kritik ayrım · 💥 Problem nerede çıktı? · 🔥 Neden yanlış? · 🧠 Doğru mimari · ⚠️ src12’de yapılan değişim neden riskli? · 🧨 Büyük hata tipi (çok önemli) · 🎯 Sana net teşhis  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/Untitled-1.md`  
### UXBASIC_EVENT_PIPE_THREAD_PLAN.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/UXBASIC_EVENT_PIPE_THREAD_PLAN.md` · 2026-05-31 · 7 KB  
**uXBasic Event / Thread / Paralel / Pipe / Slot Tasarim Plani**  
Tarih: 2026-04-23  
Bölümler: 1. Temel Ilke · 2. Slot Modeli · 3. Onerilen Syntax · 4. CALL(API, ...) Tasarimi · 5. AST Node Onerileri · 6. Runtime MVP · 7. MIR MVP · 8. x64 MVP  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/UXBASIC_EVENT_PIPE_THREAD_PLAN.md`  
### UBASIC031_RAPOR.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/UBASIC031_RAPOR.md` · 2026-05-31 · 9 KB  
**ubasic031 Klasor Raporu**  
`ubasic031`, oyun klasoru degil; UltraBasic adli QB benzeri bir derleyici ve onun runtime (ASM) altyapisidir.  
Bölümler: Nedir? · Ne ise yarar? · Klasor Icerigi (Ana Bilesenler) · Derleme Akisi (Ozet) · Not · Kisa Ozet · Bu Klasor Ne Ise Yarar? · Tam Yapi Duzeni  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/UBASIC031_RAPOR.md`  
### TYPE_FIELD_STATUS.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/TYPE_FIELD_STATUS.md` · 2026-05-31 · 1 KB  
**TYPE_FIELD_STATUS**  
Tarih: 2026-04-30 Faz: Hamle 5 (TYPE layout ve field access)  
Bölümler: Ozet · Katman Durumu · Hamle 5 Testleri (50-54) · Ek Kanit · Acik Is  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/TYPE_FIELD_STATUS.md`  
### START_HEREx.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/START_HEREx.md` · 2026-05-31 · 3 KB  
**uXBasic Baslangic Rehberi**  
Bu dosya bilgisayari cok iyi bilmeyen ama uXBasic'i denemek isteyen kisi icin yazildi.  
Bölümler: 1. Gerekli programlar · 2. Hangi dosyayi acacagim · 3. Ilk program nasil yazilir · 4. Compiler nasil derlenir · 5. Yazdigim `.bas` dosyasini nasil calistiracagim · 6. Hazir denenecek ornekler · 7. Grafik arayuz su an calisiyor mu · 8. Sonuclari nerede gorecegim  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/START_HEREx.md`  
### ProgramcininElKitabi.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.md` · 2026-05-31 · 7 KB  
**uXBasic Programcinin El Kitabi**  
Bu dokuman parser gercegi + test plani uzerinden standardize edilmis tek referanstir. Hedef profil: Windows 11 x64.  
Bölümler: 1. Amac · 2. Lexer Gercegi ve Yazim Kurali · 3. Tip Sistemi (Parser Builtin) · 4. Parser Uyumlu Standart Soz Dizimi · 5. Intrinsic Fonksiyon Imzalari (Parser Validation) · 6. Parser Uyumlu Ornekler · 7. Komut Durum Matrisi (Ozet) · 8. Bilincli Olarak Kaldirilan Hatali/Karmasik Kullanimlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.standardized.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.standardized.md`  
### Programcinin Cep Kitabi.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/Programcinin Cep Kitabi.md` · 2026-05-31 · 126 KB  
**uXBasic Teknik Kitap (pck.md)**  
uXBasic, Windows 11 (64-bit) için tasarlanmış, yüksek performanslı ve düşük seviyeli donanım erişimi sunan bir sistem programlama dilidir. Bu belge, uXBasic'in hem kullanıcıları (programcılar) hem de geliştiricileri (compiler mimarları) için bu belge tek ve mutlak doğru kaynaktır. Dilin tasarımından sözdizimine, ver...  
Bölümler: 0.1 Niyet ve Kapsam · 0.2 Belge Yapısı ve Kullanımı · 0.3 Terminoloji ve Teknik Terimler · 0.4 Sürüm ve Güncelleme Politikası · 0.5 Geri Bildirim ve Katkı Sağlama · 0.6 Güvenlik ve Sorumluluk Reddi · 0.7 Lisans ve Telif Hakları · 0.8 Kısaltmalar ve Semboller  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/Programcinin Cep Kitabi.md`  
### PEK3.MD
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PEK3.MD` · 2026-05-31 · 19 KB  
**uXBasic Teknik El Kitabi**  
Surum Tarihi: 9 Nisan 2026 Hedef Profil: Windows 11 x64 Belge Sinifi: Ana Referans Dokuman  
Bölümler: Icindekiler · 1. Onsoz · 2. Tesekkur · 3. Belgenin Kapsami ve Sozlesmesi · 4. Dogrulama Hiyerarsisi ve Celiski Cozum Protokolu · 5. Dilin Temelleri (Kisa, Tekil, Normatif) · 6. Parser-Semantik-Runtime Uyum Matrisi · 7. Komut ve Fonksiyon Tablolari  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PEK3.MD`  
### PCK5.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK5.md` · 2026-05-31 · 13 KB  
**PCK5 - uXBasic Onayli Dil Yuzeyi ve Ornekler**  
Bu belge "planlanan dil"i degil, repoda kod ve testlerle dogrulanmis ya da bu turdaki compiler build lane'i ile teyit edilmis yuzeyi toplar.  
Bölümler: 1. Kapsam · 2. Program Yapisi · 3. Komutlar · 4. Dahili Fonksiyonlar · 5. Operatorler · 6. Degiskenler · 7. Veri Tipleri · 8. Veri Yapilari  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK5.md`  
### PCK4.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK4.md` · 2026-05-31 · 27 KB  
**uXBasic Programci ve Mimar Kitabi (PCK4)**  
Bu belge uXBasic dilinin mevcut parser/semantic/runtime gercegine gore hazirlanmis resmi teknik ozet ve yol haritasidir.  
Bölümler: 1. Dil Ozeti ve Soz Dizimi Tablolari · 2. uXBasic Derleyici ve Runtime Mimarisi · 3. UXSTAT: Ilk Resmi uXBasic DLL (Istatistik Modulu) · 4. Uygulama Plani: UXSTAT-0 -> UXSTAT-1 · 5. Kapanis · 6. Baslangictan Ileriye uXBasic Egitim Bolumu · 7. Append-Only Komut Referansi (Detayli) · 8. Append-Only Fonksiyon Referansi (Detayli)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK4.md`  
### PCK3.MD
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK3.MD` · 2026-05-31 · 13 KB  
**uXBasic Programcinin Cep ve Muhendislik Kitabi (PCK3)**  
Bu belge, PCK2 merkez alinarak hazirlandi. Hedef: yeni baslayandan compiler gelistiricisine net yol sunmak.  
Bölümler: Icindekiler · 1) Hedef, Kapsam, Yontem · 2) Yazim Kurallari ve Dil Sozlesmesi · 3) Anahtar Kelime Siniflari · 4) Temel Syntax ve Calisma Ornekleri · 5) Runtime Hata Kodlari ve Fail-Fast Modeli · 6) uXBasic Mimarisi: Modul Modul Calisma Mantigi · 7) Sifirdan Compiler Kurma Dersi (uXBasic Yol Haritasi)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK3.MD`  
### PCK2.MD
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK2.MD` · 2026-05-31 · 240 KB  
**uXBasic Programcinin El Kitabi**  
Bu dokuman parser gercegi + test plani uzerinden standardize edilmis tek referanstir. Hedef profil: Windows 11 x64.  
Bölümler: 1. Amac · 2. Lexer Gercegi ve Yazim Kurali · 3. Tip Sistemi (Parser Builtin) · 4. Parser Uyumlu Standart Soz Dizimi · 5. Intrinsic Fonksiyon Imzalari (Parser Validation) · 6. Parser Uyumlu Ornekler · 7. Komut Durum Matrisi (Ozet) · 8. Bilincli Olarak Kaldirilan Hatali/Karmasik Kullanimlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/PCK2.MD`  
### NATIVE_X64_STATUS.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/NATIVE_X64_STATUS.md` · 2026-05-31 · 2 KB  
**NATIVE_X64_STATUS**  
Tarih: 2026-04-30 Odak: Hamle 5 x64 backend  
Bölümler: Tamamlananlar · Kanit · Karar · Hamle 6 Durumu (2026-04-30)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/NATIVE_X64_STATUS.md`  
### MIR_STATUS.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/MIR_STATUS.md` · 2026-05-31 · 1 KB  
**MIR_STATUS**  
Tarih: 2026-04-30 Odak: Hamle 5 TYPE field access  
Bölümler: Ozet · Test Durumu · Not · Sonuc · Hamle 6 Durumu (2026-04-30)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/MIR_STATUS.md`  
### FILE_MANIFEST.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/FILE_MANIFEST.md` · 2026-05-31 · 6 KB  
**uXBasic Dosya Manifestosu ve Modulerlesme Kurallari**  
Tarih: 2026-04-23  
Bölümler: 1. Refactor Guvenlik Kurallari · 2. Katman Sahipligi · 3. Boyut Durumu · 4. Onerilen Yeni Dosya Manifestosu · 5. Yeni Dil Ozellikleri Icin Dosya Sahipligi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/FILE_MANIFEST.md`  
### COMPILER_TODO.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_TODO.md` · 2026-05-31 · 11 KB  
**Compiler Command Coverage TODO**  
Bu not, `src` taramasi sonrasinda compiler katmanlarinin mevcut durumunu ve bu turde yapilan kapatma islerini ozetler.  
Bölümler: Hamle 6 Kapanis Notu (2026-04-30) · Pipeline Ozeti · Bu Turde Kapatilan Bosluklar · Kalan En Yakin Kirmizilar · Kalan Isler · Hamle 5 Kapanis Notu (2026-04-30) · Hedef Ornek Regresyonlar  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_TODO.md`  
### COMPILER_PARITY_MATRIX.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_PARITY_MATRIX.md` · 2026-05-31 · 3 KB  
**COMPILER_PARITY_MATRIX**  
Tarih: 2026-04-30 Kapsam: Hamle 5 kanit ozeti  
Bölümler: TYPE Field Access Parity · Kanit Komutlari · Durum Notu · Hamle 6 CLASS Basic Object Model Parity (2026-04-30)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_PARITY_MATRIX.md`  
### COMPILER_FILE_MANIFEST.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_FILE_MANIFEST.md` · 2026-05-31 · 3 KB  
**uXBasic Compiler File Manifest**  
Bu dosya, mimari analiz raporundaki modulerlestirme sirasini repo ustunden kanonik hale getirir.  
Bölümler: 1. Kanonik Dogal Sira · 2. Uygulanan Durum · 3. Hedef Parcalama Sinirlari · 4. Coverage Sprint Baglantisi · 5. Su Anki Sonraki Dogal Adim  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_FILE_MANIFEST.md`  
### COMPILER_COVERAGEeski.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_COVERAGEeski.md` · 2026-05-31 · 176 KB  
**uXBasic Kanonik Compiler Coverage Matrisi**  
Tarih: 2026-04-25  
Bölümler: 1. Katman Kolonlari · 2. Oncelikli Coverage Matrisi · 2.1 2026-04-24 Izleme Notu · 3. Katman Bazli Kirmizilar · 4. Sprint Sirasi · 4.1 7 Hamlede Tam Kapanis Plani · 4.2 Hamle Takip Matrisi · 4.3 yeni hamleler ve plan  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_COVERAGEeski.md`  
### COMPILER_COVERAGE.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_COVERAGE.md` · 2026-05-31 · 165 KB  
**uXBasic Kanonik Compiler Coverage Matrisi**  
Tarih: 2026-04-25  
Bölümler: 1. Katman Kolonlari · 2. Oncelikli Coverage Matrisi · 2.1 2026-04-24 Izleme Notu · 3. Katman Bazli Kirmizilar · 2.2 Hamle 8 Kalan 7 Adim Plani · 4. Sprint Sirasi · 4.1 7 Hamlede Tam Kapanis Plani · 4.2 Hamle Takip Matrisi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/COMPILER_COVERAGE.md`  
### yeniplan.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/yeniplan.md` · 2026-05-31 · 32 KB  
**uXBasic İstatistik Modülü - Eksiksiz Uygulama Planı**  
Anladım. VS Code'da çalışan bir yapay zeka/yardımcı için **A'dan Z'ye eksiksiz bir plan** hazırlıyorum. Bu plan, tüm detaylarıyla uygulanabilir olmalı.  
Bölümler: 1. PROJE YAPISI (Klasör Hiyerarşisi) · 2. C++ DLL DETAYLI TASARIMI · 3. BASIC WRAPPER TASARIMI · 4. DERLEME VE KURULUM · 5. KULLANIM ÖRNEKLERİ · 6. GELİŞTİRME AŞAMALARI (VS Code için) · 7. VS CODE YAPILANDIRMASI  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/yeniplan.md`  
### uxbasic_dll_scope_codegen_master_plan.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/uxbasic_dll_scope_codegen_master_plan.md` · 2026-05-31 · 16 KB  
**uXBasic DLL Scope + Codegen Master Plani**  
Tarih: 2026-04-15 Amac: uXBasic'te ilk resmi DLL olarak istatistik sistemini hazirlarken, genel DLL altyapisini da baska DLL'leri calistirabilecek cekirdek seviyeye getirmek.  
Bölümler: 1) Calisma Dizini Uyumlama · 2) Kod Gerceklik Durumu (Ozet) · 3) Fazlar · 4) Word Dokumani Konularinin Uygulanma Sekli · 5) Matris Izleme Kurali · 6) Ilk Sprint Gorev Listesi (Baslat) · 7) Risk ve Koruma · 8) Python Kutuphaneleri (Elestirel Karar)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/uxbasic_dll_scope_codegen_master_plan.md`  
### uXbasic Calistirilabilir Anahtarlar ve kullanimlari.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/uXbasic Calistirilabilir Anahtarlar ve kullanimlari.md` · 2026-05-31 · 25 KB  
**uXbasic Calistirilabilir Anahtarlar ve kullanimlari**  
**uXBasic Tamamlanmış Çalıştırılabilir Anahtar Kelimeler ve Özellikler Dokümanı**  
Bölümler: uXBasic Derleyici Komut Satırı Argümanları (--flags) · 1. Program Yapısı ve Giriş Noktaları · 2. Komutlar (Statements) · 3. Intrinsic Fonksiyonlar · 4. Operatörler · 5. Veri Tipleri · 6. Veri Yapıları ve OOP Özellikleri · 7. FFI, DLL ve API Çağrıları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/uXbasic Calistirilabilir Anahtarlar ve kullanimlari.md`  
### sonplan.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/sonplan.md` · 2026-05-31 · 70 KB  
**sonplan**  
**uXBasic**, FreeBASIC (fbc) ile yazılmış **özel bir BASIC derleyicisi** (self-hosted değil, fbc üzerinde çalışan bir frontend + runtime). Klasör yapısı ve dosyalar incelendiğinde, bu bir **modüler, tek-parça kaynak derleyici** projesi gibi duruyor.  
Bölümler: Genel Yapı ve Mimari · Derleyici Akışı (main.bas) · main.bas ve Include Bundle İlişki Analizi (2026-04-21) · Güçlü Yönler / İlginç Özellikler · Eksikler ve Potansiyel Zayıf Yönler (İnceleme Sonucu) · Özet Değerlendirme · 1. KRİTİK / BLOKE EDİCİ EKSİKLER (Proje şu an "tam derleyici" olmaktan çok uzak) · 2. ÖNEMLİ TASARIM / MİMARİ EKSİKLER  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/sonplan.md`  
### istatistik.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/istatistik.md` · 2026-05-31 · 31 KB  
**Profesyonel İstatistiksel Veri Motoru (DataFrame Tabanlı)**  
Evet, çok daha profesyonel bir yapı kuralım. Excel ve SPSS'in güçlü yönlerini birleştiren, kategorik veri dönüşümü, çoklu sütunlar (DataFrame) ve eksik veri yönetimi ile tam teşekküllü bir istatistiksel veri motoru tasarlayalım.  
Bölümler: 1. Mimari Genel Bakış · 2. Çekirdek Veri Yapıları (C/C++) · 3. BASIC Sözdizimi - Profesyonel Veri Yönetimi · 4. İmplementasyon Detayları · 5. Bellek ve Performans Optimizasyonu  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/istatistik.md`  
### incelemeplani.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/incelemeplani.md` · 2026-05-31 · 9 KB  
**incelemeplani**  
2026-04-24 durum notu:  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/incelemeplani.md`  
### dll_plani.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/dll_plani.md` · 2026-05-31 · 118 KB  
**uXBasic Mevcut Durum Analizi**  
Anladım. uXBasic compiler yapısına ve syntax'ına uygun, **gerçekçi ve implemente edilebilir** bir istatistiksel veri yapısı tasarlayacağım. Önce mevcut dokümanları inceleyerek compiler'ın gerçek durumunu ve kabiliyetlerini anlamalıyım.  
Bölümler: uXBasic Uyumlu İstatistiksel Veri Yapısı Tasarımı · Özet: Neden Bu Tasarım Uygun? · Seçenek A: Dış Modül (External Library) · Seçenek B: Derleyici İçine Gömülü (Intrinsic) · Seçenek C: Hibrit (Önerilen) · Karar Matrisi · Benim Önerim: Seçenek C (Hibrit) - Aşamalı · Teknik Karar: Şimdi Ne Yapalım?  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/dll_plani.md`  
### c.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/c.md` · 2026-05-31 · 31 KB  
**uXBasic Programcının Cep Kitabı (V1.0)**  
Bu belge, uXBasic dilinin tam ve sistematik bir referans kaynağıdır. Windows 11 (64-bit) mimarisine ve modern derleyici standartlarına uygun olarak hazırlanmıştır. Amacı, bir programcının dili sıfırdan öğrenmesini veya mevcut bilgi birikimini derleyicinin güncel yetkinlikleriyle güncellemesini sağlamaktır.  
Bölümler: Bölüm 1: Dil Sözleşmesi ve Temel Kurallar · Bölüm 2: Veri Tipleri ve Bellek Modeli · Bölüm 3: Operatörler ve İfade Sistemi · Bölüm 4: Program Akış Kontrolü · Bölüm 5: Prosedürler (SUB) ve Fonksiyonlar (FUNCTION) · Bölüm 6: Bellek Yönetimi ve Düşük Seviye Erişim · Bölüm 7: Giriş/Çıkış ve Ekran Yönetimi · Bölüm 8: Dosya İşlemleri  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/c.md`  
### audit report.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/audit report.md` · 2026-05-31 · 36 KB  
**DENETİM RAPORU: uXBasic Planlama Boşlukları ve Aksiyonel Kapatmalar**  
AUDIT REPORT: uXBasic Planning Gaps & Actionable Closures Date: 17 Nisan 2026 | Thoroughness: Complete read-only analysis of 9 major planning documents  
Bölümler: 1) TÜM YOK/KISMEN/PLAN DURUMLARI (Tamamlanmamış Kalemler) · 2) KANITLAR: MEVCUT vs EKSİK · 3) İLK 5 AKSİYONEL KAPATMA (Hemen Kodlanabilir) · ÖZET TABLO: Faz Bazlı Planlama Olgunluğu · A) MEVCUT X64/X86 FFI SEMBOL ÇÖZÜMLEME BAĞLAMA KONUMLARI · B) ÇALIŞMA ZAMANI ÇAĞRI YÜRÜTME YOLU (Sembol Çözümleme Bağlama) · C) INTEROP ESERLERİ ÇIKTI YAPISI · D) ANA DERLEYİCİ GİRİŞ NOKTASI  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/audit report.md`  
### compiler_feature_matrix.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/compiler_feature_matrix.md` · 2026-05-31 · 21 KB  
**uXBasic src7 Compiler Feature Matrix**  
Bu belge `tools/feature_matrix.py` ile `src7` kaynak agacindan statik olarak uretilir. `Var`, kaynak kodunda o katmana ait dogrudan destek izi bulundugu anlamina gelir; davranissal dogrulama icin ayrica test kosmak gerekir.  
Bölümler: Kritik sonuç · Kanıt izleri  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/compiler_feature_matrix.md`  
### HAMLE8_MATRIX_POINTER.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context/HAMLE8_MATRIX_POINTER.md` · 2026-05-31 · 0 KB  
**Hamle 8 Matrix Pointer**  
Canonical matrix report: reports/HAMLE8_KOD_GERCEKLIGI_MATRIS_2026-05-02.md  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context/HAMLE8_MATRIX_POINTER.md`  
### CANONICAL_SOURCES.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context/CANONICAL_SOURCES.md` · 2026-05-31 · 0 KB  
**Canonical Sources and Update Order**  
reports/HAMLE8_KOD_GERCEKLIGI_MATRIS_2026-05-02.md COMPILER_COVERAGE.md COMPILER_TODO.md reports/HAMLE8A3_PATCH_REPORT_2026-05-02.md  
Bölümler: Sources · Update Order (single truth flow) · Coverage Update Contract  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context/CANONICAL_SOURCES.md`  
### TEAM_PROTOCOL.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/TEAM_PROTOCOL.md` · 2026-05-31 · 0 KB  
**Team Protocol (Codex + Copilot)**  
One owner per file cluster at a time. Before edit, create lock file under .codex/locks. If unexpected edits appear in owned files, stop and sync via TASK_BOARD. No broad refactor while another agent is touching the same area.  
Bölümler: Conflict Prevention · Lock Format · Required Workflow · Scope Split for Current Sprint  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/TEAM_PROTOCOL.md`  
### TASK_BOARD.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/TASK_BOARD.md` · 2026-05-31 · 1 KB  
**Hamle 8 Task Board**  
Date: 2026-05-02  
Bölümler: Active Owners · Current Priority Queue · Shared File Rule  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/TASK_BOARD.md`  
### README.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/README.md` · 2026-05-31 · 0 KB  
**.codex Workspace Coordination**  
This folder is the live coordination root for multi-agent work on uXBasic Hamle 8.  
Bölümler: Canonical Sources · Non-Negotiable Rule  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/README.md`  
### UXB_KEYWORD_LAYER_MATRIX.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_KEYWORD_LAYER_MATRIX.md` · 2026-05-31 · 35 KB  
**UXB Keyword Layer Matrix**  
surface_count: `268` scope: `lexer/parser/operators/file extensions/library surface`  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_KEYWORD_LAYER_MATRIX.md`  
### UXB_AST_LAYER_MATRIX.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_AST_LAYER_MATRIX.md` · 2026-05-31 · 0 KB  
**UXB AST Layer Matrix**  
Generated from the merged Step2 + MIR V4 contract reality. All layer cells carry explicit decisions.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix/UXB_AST_LAYER_MATRIX.md`  
### UXB_AST_TO_LAYER_BINDING.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_TO_LAYER_BINDING.md` · 2026-05-31 · 0 KB  
**UXB AST To Layer Binding**  
See `docs/matrix/UXB_AST_LAYER_MATRIX.csv`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_TO_LAYER_BINDING.md`  
### UXB_AST_NODE_ROLES.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_ROLES.md` · 2026-05-31 · 0 KB  
**UXB AST Node Roles**  
See `docs/matrix/UXB_AST_NODE_ROLE_MATRIX.csv`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_ROLES.md`  
### UXB_AST_NODE_KINDS.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_KINDS.md` · 2026-05-31 · 5 KB  
**UXB AST Node Kinds**  
`ALIAS_STMT`: `MODULE_SYSTEM` / `STATEMENT` `ALIAS_TARGET`: `MODULE_SYSTEM` / `STATEMENT` `ASSERT_STMT`: `ERROR_HANDLING` / `STATEMENT` `ASSIGN_STMT`: `STATEMENT` / `STATEMENT` `BINARY`: `EXPRESSION` / `EXPRESSION` `BLOCK`: `STATEMENT` / `STRUCTURE` `BOOLEAN`: `EXPRESSION` / `EXPRESSION` `CALL_EXPR`: `EXPRESSION` / ...  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_KINDS.md`  
### UXB_AST_NODE_FIELDS.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_FIELDS.md` · 2026-05-31 · 0 KB  
**UXB AST Node Fields**  
Every node carries `kind,line,column`; declarations also require `value`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_NODE_FIELDS.md`  
### UXB_AST_CONTRACT_TEST_RULES.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_TEST_RULES.md` · 2026-05-31 · 0 KB  
**UXB AST Contract Test Rules**  
Each Step 2 test must request AST JSON and AST contract JSON with `--ast-contract-check`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_TEST_RULES.md`  
### UXB_AST_CONTRACT_DECISION_RULES.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_DECISION_RULES.md` · 2026-05-31 · 0 KB  
**UXB AST Contract Decision Rules**  
`IMPLEMENTED` requires real bindings for semantic, type/layout where needed, AST interpreter, MIR lowering and MIR verify. Missing critical bindings become `BROKEN`.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT_DECISION_RULES.md`  
### UXB_AST_CONTRACT.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT.md` · 2026-05-31 · 0 KB  
**UXB AST Contract**  
CONTROL_FLOW: `19` DECLARATION: `11` ERROR_HANDLING: `6` EXPRESSION: `17` FFI: `1` FILE_IO: `13` MEMORY: `11` MODULE_SYSTEM: `9` OOP: `23` PROGRAM_STRUCTURE: `1` RUNTIME_SERVICE: `8` STATEMENT: `12` TYPE_SYSTEM: `4`  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast/UXB_AST_CONTRACT.md`  
### UXB_FILE_TYPES_AND_INCLUDE_POLICY.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md` · 2026-05-31 · 1 KB  
**UXBc Dosya Türleri ve Include Politikası**  
UXBc üç kaynak türünü okuyabilir hale gelmelidir:  
Bölümler: Amaç · .bas · .uxm · .uxmh · Include kuralları · Neden .uxmh? · Gelecek CLI  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/UXB_FILE_TYPES_AND_INCLUDE_POLICY.md`  
### KEYWORD_LAYER_MATRIX_POLICY.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/KEYWORD_LAYER_MATRIX_POLICY.md` · 2026-05-31 · 1 KB  
**Keyword Layer Matrix Policy**  
Bu dokuman keyword/layer matrisi icin mimari karar politikasini tanimlar.  
Bölümler: Amaç · Canonical Karar Statuleri · Uretim Modeli · Gate  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/KEYWORD_LAYER_MATRIX_POLICY.md`  
### README.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/compiler/README.md` · 2026-05-31 · 0 KB  
**uxb Compiler Overlay**  
Bu klasor, var olan compiler kaynaklarini degistirmeden katman bazli sarmalayici/hook duzeni sunar.  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/compiler/README.md`  
### LEXER_PREPROCESSOR_YUZEY_SARTNAMESI.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/03_YUZEY_PREPROCESSOR_LEXER/LEXER_PREPROCESSOR_YUZEY_SARTNAMESI.md` · 2026-05-31 · 2 KB  
**Lexer ve Preprocessor Yüzey Şartnamesi**  
Aktif master V2 kaynaklardan çıkarılan keyword listesi `lexer_aktif_keyword_listesi_master_v2.csv` içindedir. Fakat CSV tek başına yeterli değildir; aşağıdaki kararlar esas alınır.  
Bölümler: Lexer yüzeyinde aktif olması gereken ana aileler · Preprocessor yüzeyi · Negatif yüzey testleri  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/03_YUZEY_PREPROCESSOR_LEXER/LEXER_PREPROCESSOR_YUZEY_SARTNAMESI.md`  
### KATMAN_BAG_HARITASI.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/02_MIMARI_KATMAN_MATRISLERI/KATMAN_BAG_HARITASI.md` · 2026-05-31 · 2 KB  
**UXBasic Katmanlar Arası Bağ Haritası**  
Bu belge, bir yüzey özelliğinin hangi katmanlarda karşılık bulması gerektiğini gösterir. Bundan sonra hiçbir yama yalnız tek dosyayı değiştirmiş sayılmamalı; zincirdeki etkileri kontrol edilmelidir.  
Bölümler: Standart zincir · Örnek: `PARALEL` komutu · Örnek: FFI/DLL/API · Örnek: Preprocessor RAW_JS  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/02_MIMARI_KATMAN_MATRISLERI/KATMAN_BAG_HARITASI.md`  
### ADIM_29_50_KRONOLOJI.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/01_KRONOLOJI_VE_KURTARMA/ADIM_29_50_KRONOLOJI.md` · 2026-05-31 · 1 KB  
**29.05 → 31.05 / Adım 50 Kronoloji ve Kurtarma Hattı**  
28.05 civarı: kitap/PCK belge seti, browser JS/WASM planları, AST/MIR/layout/type/backend matrisleri. 29.05: Adım aileleri, backend/web/CLI/contract gate çalışmaları, rapor ve test runner yoğunlaşması. 30.05 saat 20 sonrası: ana aktif kaynak hattı `src(30.05_4)` ve sonrası kabul edilir. Adım36: full surface suite 94...  
Bölümler: Bilinen yüksek seviye akış · 30.05 20 sonrası kaynak ZIP hattı · Sonuç  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/01_KRONOLOJI_VE_KURTARMA/ADIM_29_50_KRONOLOJI.md`  
### UXBASIC_ANA_IMALAT_SARTNAMESI.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER/UXBASIC_ANA_IMALAT_SARTNAMESI.md` · 2026-05-31 · 6 KB  
**UXBasic Ana İmalat Şartnamesi — Adım 50 Master Bilgi Dosyası**  
Bu dosya, bundan sonra uXBasic compiler/interpreter/transpiler imalatında **ana karar dosyası** olarak kabul edilmelidir. Amaç: daha önce planlanan mimariyi ve 29.05 sonrası yamalarla kurulan bağlantıları kaybetmeden devam etmek.  
Bölümler: 1. Dilin amacı · 2. Kanonik anahtar kelime kararları · 3. Import / DLL / API kesin ayrımı · 4. Mimari katmanlar · 5. Hedef hatları · 6. Veri tipleri ve veri yapıları · 7. OOP sistemi · 8. Preprocessor ve meta-artifact sistemi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER/UXBASIC_ANA_IMALAT_SARTNAMESI.md`  
### KESIN_KARARLAR_VE_IPTALLER.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER/KESIN_KARARLAR_VE_IPTALLER.md` · 2026-05-31 · 1 KB  
**Kesin Kabul ve İptal Edilen Kararlar**  
`PARALEL` doğru komuttur; `PARALLEL` alias değildir. `THREAD` doğru komuttur; `THREAT` alias değildir. `MAGIC` doğru sihirli metot yüzeyidir; `SIHIRLIMETOT` kaldırılmıştır. `IMPORT` yalnız derleme zamanı kaynak ekleme içindir: `IMPORT(C,...)`, `IMPORT(CPP,...)`, `IMPORT(ASM,...)`. DLL/API çağrısı `DECLARE ... LIB .....  
Bölümler: Kesin kabul edilenler · İptal edilen / yanlış kabul edilenler · Açık kalan ama karar gerektirenler  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER/KESIN_KARARLAR_VE_IPTALLER.md`  
### README_COPILOT_LOGIC16_ALL_LAYERS.txt
`uxb/docs/uxbasic_pck_kitaplar/README_COPILOT_LOGIC16_ALL_LAYERS.txt` · 2026-05-31 · 1 KB  
**Copilot uygulama talimatı — uXBasic Logic16 tüm katman yaması**  
Bu paket, önceki operatör yamalarının üstüne uygulanır. Önce şu dosyayı oku:  
### ADIM50_MASTER_V2_RAPOR.md
`uxb/docs/uxbasic_pck_kitaplar/ADIM50_MASTER_V2_RAPOR.md` · 2026-05-31 · 3 KB  
**ADIM50 Master V2 İnceleme ve Kurtarma Raporu**  
Bu paket, Mete abi'nin kanonik kararlarına göre `src(31.05_3)` hattını kayıpsız toparlamak için hazırlandı.  
Bölümler: Temel kararlar · Bu turda yapılan gerçek düzeltme · Statik doğrulama sonucu · Korunan ana bağlantılar · Kalan yapılacak iş  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM50_MASTER_V2_RAPOR.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM50_MASTER_V2_RAPOR.md`  
### ADIM50_MASTER_V1_RAPOR.md
`uxb/docs/uxbasic_pck_kitaplar/ADIM50_MASTER_V1_RAPOR.md` · 2026-05-31 · 1 KB  
**ADIM50 Master V1 - kanonik yüzey ve yeniden kurma sistemi**  
Bu paket 1/5 hamlesidir. Amaç önce zemini düzeltmektir: son kaynak gövdesi korunur, fakat hatalı yüzey sözcükleri temizlenir.  
Bölümler: Kesin karar · Uygulanan işlem · Bundan sonraki 4 hamle  
### ADIM50_KAYIPSIZ_KURTARMA_RAPORU.md
`uxb/docs/uxbasic_pck_kitaplar/ADIM50_KAYIPSIZ_KURTARMA_RAPORU.md` · 2026-05-31 · 4 KB  
**ADIM50 Kayipsiz Kurtarma Raporu**  
Bu rapor son kaynak adayını `src(31.05_3).zip` kabul ederek, onceki ZIPlerde olup son pakette davranis/API olarak eksilen noktalarin kurtarilmasi icin hazirlandi.  
Bölümler: Kronolojik ZIP sirasi · Uygulanan kurtarma kararlari · Degistirilen dosyalar · Kullanim · Not  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM50_KAYIPSIZ_KURTARMA_RAPORU.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM50_KAYIPSIZ_KURTARMA_RAPORU.md`  
### ADIM36_HATA_ANALIZI_VE_YAMA_NOTU.md
`uxb/docs/uxbasic_pck_kitaplar/ADIM36_HATA_ANALIZI_VE_YAMA_NOTU.md` · 2026-05-31 · 7 KB  
**uXBasic ADIM36 Hata Analizi ve Yama Notu**  
Kaynak paket: `src(31.05_2).zip` Test sonuc paketi: `current.zip`  
Bölümler: Genel durum · FAIL satirlari · Kok neden yorumu · Degisen kaynak dosyalari · Beklenen test etkisi · Uygulama  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM36_HATA_ANALIZI_VE_YAMA_NOTU.md`, `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR/ADIM36_HATA_ANALIZI_VE_YAMA_NOTU.md`  
### pck_tek_kitap.md
`uxb/docs/uxbasic_pck_kitaplar/pck_tek_kitap.md` · 2026-05-30 · 642 KB  
**uXBasic Programlayıcının Cep Kitabı**  
**Tek kitap sürümü:** `pck_tek_kitap.md` **Hazırlayan:** Zühtü Mete Dinler **İletişim:** zmetedinler@gmail.com **Lisans durumu:** MIT Lisansı niyetiyle hazırlanmıştır. **Kaynak kabulü:** Bu dosya, `uxbasic kitap.zip` içindeki `pck*.md` ve `pck1<harf>.md` ailesinin bütün sürümlerini, ayrıca `uxb(30.05_4).zip` içindek...  
Bölümler: Ön söz · Kullanım hakkı ve sorumluluk · Bu tek kitap nasıl birleştirildi? · İçindekiler · uXBasic kaynak ağacından gelen çalışma kararları · Kullanım hakkı, sorumluluk ve destek · Dosya uzantıları ve çıktılar · Komut satırı çıktıları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck_tek_kitap.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck_tek_kitap.txt`  
### pck6.md
`uxb/docs/uxbasic_pck_kitaplar/pck6.md` · 2026-05-30 · 34 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 6**  
**Hazırlayan:** Zühtü Mete Dinler **Amaç:** uXBasic dilini bir yapay zekaya öğretmek için kitap, test, örnek çıktı, veri seti ve küçük model eğitim düzeni kurmak. **Durum:** Cilt 1–5 programcıya dili öğretmek için kullanılabilir. Cilt 6 ise dili makineye öğretmek için yazılmıştır. **Varsayım:** uXBasic derleyicisi, ...  
Bölümler: Yapay Zekaya uXBasic Öğretme, Eğitim Verisi Kurma, Model Seçimi ve Eksik Konuları Tamamlam · 1. Kitap bitti mi? · 2. Kitapta olsa iyi olurdu dediğim ek konular · 3. Yapay zekaya uXBasic öğretmenin üç yolu · 4. İlk küçük model seçimi · 5. uXBasic öğretim veri seti nasıl olmalı? · 6. Eğitim veri seti aileleri · 7. Örnek eğitim kartları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck6_cilt6_ai_egitim.md`, `uxb/docs/uxbasic_pck_kitaplar/pck6_cilt6_ai_egitim.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck6.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck6_cilt6_ai_egitim.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck6_cilt6_ai_egitim.txt`  
### pck5_cilt5_web_ai_analiz.md
`uxb/docs/uxbasic_pck_kitaplar/pck5_cilt5_web_ai_analiz.md` · 2026-05-30 · 41 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 5**  
Bu cilt, ilk dört cildin üstüne kurulur. Birinci ciltte dosya ve mimariyi, ikinci ciltte komut sınıflarını, üçüncü ciltte değişkenleri ve veri yapılarını, dördüncü ciltte kütüphaneleri gördün. Beşinci ciltte artık uXBasic programını dış dünyaya çıkarıyoruz: tarayıcıya sayfa üretiyoruz, JavaScript [tarayıcı dili] (Ja...  
Bölümler: Tarayıcı, JS, WAT/WASM, API, Yapay Zeka, Bilimsel Analiz ve Son Ustalık Defteri · Web çıktı dosyaları · Web CLI komutları · Büyük örnek 1 — Aynı kaynaktan tarayıcı paneli ve rapor · Tekil kullanım notları · Büyük örnek 2 — Tarayıcıda canlı tank izleme · WAT/WASM fonksiyon ve çıktı tablosu · Tekil kullanım notları  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck5_cilt5_web_ai_analiz.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck5_cilt5_web_ai_analiz.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck5_cilt5_web_ai_analiz.txt`  
### pck4_cilt4_kutuphaneler_runtime.md
`uxb/docs/uxbasic_pck_kitaplar/pck4_cilt4_kutuphaneler_runtime.md` · 2026-05-30 · 43 KB  
**uXBasic Programlayıcının Cep Kitabı — Cilt 4**  
Bu cilt, ilk üç ciltte kurulan temel düşüncenin dış dünyaya açılan kapısıdır. Bir program değişken, dizi, sınıf ve döngü ile kendi içinde çalışabilir; fakat gerçek hayatta dosya okuyacak, veri tablosu işleyecek, büyük sayı hesaplayacak, yapay zeka modeline soru soracak, graf çizecek, DLL çağıracak, tarayıcıda ses ve...  
Bölümler: Kütüphaneler, Fonksiyonlar, Dış Çalışma Zamanı ve Test Alışkanlığı · 4.1 Kütüphane kullanmanın genel yolu · 4.2 INCLUDE, DECLARE, CALL, CALL(DLL) ve CALL(API) · 4.3 Çalışma zamanı servisleri · `bigfp` fonksiyon ailesi  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/pck4_cilt4_kutuphaneler_runtime.txt`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck4.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck4_cilt4_kutuphaneler_runtime.md`, `uxb/docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books/pck4_cilt4_kutuphaneler_runtime.txt`  
### README_ADIM19_20_21.md
`uxb/docs/uxbasic_pck_kitaplar/README_ADIM19_20_21.md` · 2026-05-29 · 0 KB  
**UXB ADIM 19-20-21 Contract Patch**  
Bu paket üç sözleşmeyi uygular:  
### uxbasic_compiler_analiz_ve_yol_haritasi.md
`uxb/docs/uxbasic_pck_kitaplar/uxbasic_compiler_analiz_ve_yol_haritasi.md` · 2026-05-28 · 36 KB  
**uXBasic Compiler — Derinlemesine Analiz ve Endüstriyel Yol Haritası**  
Proje kayda değer bir olgunluk seviyesinde. Lexer, parser, AST, semantic pass, HIR taslağı, MIR modeli + lowering, MIR verifier, AST + MIR interpreter, x64 NASM codegen (~5 143 satır), JS ve WASM/WAT backend'leri, runtime service dispatcher ve VSCode extension mevcut. Surface registry 1 114 satır. Adım planları (1–6...  
Bölümler: BÖLÜM 0 — Sistemin Gerçek Durumu (Özet) · BÖLÜM 1 — Katman Katman Eleştiri · BÖLÜM 2 — CLI Tasarımı · BÖLÜM 3 — Katmanlar Arası Bağlantı Güçlendirme Planı · BÖLÜM 4 — Gerçek Çalışan Bir Derleyici İçin Zorunluluklar · BÖLÜM 5 — Adım Adım Uygulama Planı · BÖLÜM 6 — Hedef ve Ulaşılabilirlik · EK — Hangi Başka Derleyicilerde Var, Bizde Yok  
### surface_lifecycle_gate.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/reference_csv/adim0_surface/surface_lifecycle_gate.md` · 2026-05-28 · 0 KB  
**uXBasic Surface Lifecycle Gate**  
Status: **FAIL**  
Bölümler: Summary · Gate Rules  
### 13_COPILOT_UYGULAMA_SIRASI.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/13_COPILOT_UYGULAMA_SIRASI.md` · 2026-05-28 · 1 KB  
**13 — Copilot'a Verilecek Uygulama Sırası**  
Aşağıdaki sırayı bozma. Her belge ayrı verilecek.  
Bölümler: Her Copilot konuşmasına eklenecek kısa emir · Her adım sonrası benden istenecek paket  
### 12_ADIM10_TEST_RAPOR_RELEASE_GATE.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/12_ADIM10_TEST_RAPOR_RELEASE_GATE.md` · 2026-05-28 · 1 KB  
**12 — ADIM10: Test, Rapor, Release Gate ve Kapatma Döngüsü**  
Her adım gerçek expected/actual testlerle kapanacak. Rapor üretmeyen adım tamamlanmış sayılmayacak.  
Bölümler: Amaç · Test klasör düzeni · Zorunlu rapor dosyaları · error_classification.csv kolonları · Master gate kuralı · Copilot kapanış görevi · Pozitif testler · Negatif testler  
### 11_ADIM9_MAIN_ENTRY_ROUTER.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/11_ADIM9_MAIN_ENTRY_ROUTER.md` · 2026-05-28 · 2 KB  
**11 — ADIM9: Tek Giriş, Üç Route — Minimal / Standard / Full**  
Birden fazla main/entry dosyasının yarattığı karar dağınıklığı kaldırılacak. Tek gerçek giriş `UXBCompilerMain(cli)` olacak. Üç route aynı frontend/semantic/HIR/MIR kalitesini paylaşacak.  
Bölümler: Amaç · Kod gerçeği · Yeni modüller · Route kararı · CLI örnekleri · İş planı · Pozitif testler · Negatif testler  
### 10_ADIM8_BACKEND_PIPELINE_WABT.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/10_ADIM8_BACKEND_PIPELINE_WABT.md` · 2026-05-28 · 2 KB  
**10 — ADIM8: Backend Pipeline, x64, JS, WAT, WASM ve WABT**  
HIR → MIR → Backend zinciri tek backend pipeline ile bağlanacak. `backend_step6.fbs` dispatch kapısı korunacak ama doğrudan main içinden dağınık çağrılmayacak.  
Bölümler: Amaç · Çözülecek sorunlar · Yeni modüller · İş planı · Toolchain düzeni · Pozitif testler · Negatif testler · Çıktı  
### 09_ADIM7_INTERPRETER_RUNTIME_PARITY.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/09_ADIM7_INTERPRETER_RUNTIME_PARITY.md` · 2026-05-28 · 2 KB  
**09 — ADIM7: AST Interpreter, MIR Interpreter, Runtime ve Parity**  
AST interpreter ve MIR interpreter ayrı modüler katmanlar olarak korunacak. Biri diğerinin yerine geçmeyecek. İkisi de CLI ile açılıp kapanabilir olacak ve aynı programda aynı beklenen sonucu vermelidir.  
Bölümler: Amaç · Temel karar · Çözülecek sorunlar · Yeni/değiştirilecek modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 08_ADIM6_MIR_BUILDER_TYPED_STORAGE_VERIFY.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/08_ADIM6_MIR_BUILDER_TYPED_STORAGE_VERIFY.md` · 2026-05-28 · 2 KB  
**08 — ADIM6: MIR Modeli, Builder, Typed Storage ve Mandatory Gate**  
MIR instruction üretimi güvenli hale getirilecek. MIR local/param storage tip bilgisi taşıyacak. MIR verifier opt-in olmaktan çıkıp zorunlu gate olacak.  
Bölümler: Amaç · Çözülecek sorunlar · Yeni modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 07_ADIM5_SYMBOL_SCOPE_HASH_HIR_BRIDGE.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/07_ADIM5_SYMBOL_SCOPE_HASH_HIR_BRIDGE.md` · 2026-05-28 · 2 KB  
**07 — ADIM5: Symbol, Scope, Hash ve HIR Bridge**  
Tek sembol otoritesi kurulacak. HIR kendi bağımsız sembol tablosunu compiler truth olarak kullanmayacak. AST → HIR → MIR arasında symbolIndex, scopeId, typeName taşınacak.  
Bölümler: Amaç · Çözülecek sorunlar · Yeni modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 06_ADIM4_AST_CONTRACT_HIBRIT_COCUK.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/06_ADIM4_AST_CONTRACT_HIBRIT_COCUK.md` · 2026-05-28 · 1 KB  
**06 — ADIM4: AST Contract ve Hibrit Çocuk Modeli**  
AST'nin iki çocuk sistemi bilinçli hale getirilecek. left/right tamamen kaldırılmayacak; sadece expression shortcut olarak sınırlandırılacak.  
Bölümler: Amaç · Temel karar · Çözülecek sorunlar · Değiştirilecek/eklenecek modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 05_ADIM3_PARSER_ERROR_RECOVERY_SCOPE.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/05_ADIM3_PARSER_ERROR_RECOVERY_SCOPE.md` · 2026-05-28 · 1 KB  
**05 — ADIM3: Parser, Scope Başlangıcı ve Error Recovery**  
Parser tek hatada çökmeden kontrollü hata toparlama yapacak. Parser yüzeyi AST contract'a doğru veri verecek.  
Bölümler: Amaç · Çözülecek sorunlar · Değiştirilecek/eklenecek modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 04_ADIM2_LEXER_PREPROCESSOR.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/04_ADIM2_LEXER_PREPROCESSOR.md` · 2026-05-28 · 1 KB  
**04 — ADIM2: Lexer ve Preprocessor**  
Lexer surface genişliği korunacak. Token sistemi hızlı ve hataya kapalı hale getirilecek. Preprocessor meta komutları lexer yaşam döngüsüne açık şekilde bağlanacak.  
Bölümler: Amaç · Çözülecek sorunlar · Oluşturulacak/değiştirilecek modüller · İş planı · Pozitif testler · Negatif testler · Çıktı  
### 03_ADIM1_SURFACE_LIFECYCLE_CSV_KAPISI.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/03_ADIM1_SURFACE_LIFECYCLE_CSV_KAPISI.md` · 2026-05-28 · 1 KB  
**03 — ADIM1: Surface Lifecycle CSV Kapısı**  
Lexer surface öğeleri tek tek yaşam döngüsü satırına bağlanacak. Her surface için hangi katmanda karşılığı olduğu, hangi katmanda olmadığı ve hangi hedefte neden bloklandığı açık görülecek.  
Bölümler: Amaç · Mevcut CSV kontrol sonucu · Copilot'a görev · Kullanılacak mevcut CSV'ler · Yeni üretilecek raporlar · CSV kolon kuralı · Kabul kuralı  
### 02_ADIM0_INVENTORY_SILMEDEN_TEMIZLIK.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/02_ADIM0_INVENTORY_SILMEDEN_TEMIZLIK.md` · 2026-05-28 · 2 KB  
**02 — ADIM0: Inventory Temelli Silmeden Temizlik**  
İlk iş kod yazmak değildir. İlk iş proje ağacını inventory belgesine göre sınıflandırmak ve hiçbir dosyayı silmeden temizlik planı çıkarmaktır.  
Bölümler: Amaç · Copilot'a verilecek görev · Girdi · Oluşturulacak araçlar · Emekli klasörleri · Üretilecek raporlar · Sınıflar · Pozitif test  
### 01_COPILOT_ANA_KURALLAR.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/01_COPILOT_ANA_KURALLAR.md` · 2026-05-28 · 1 KB  
**01 — Copilot Ana Kurallar, Emirler ve Statüler**  
Bu proje uXBasic içindir. Yeni mimari icat etme. Var olan mimariyi kırmadan güçlendir.  
Bölümler: Copilot'a ana emir · Mutlak yasaklar · Kullanılacak statüler · Hata sınıfları · Çalışma biçimi · Kabul kuralı · Kanonik klasörler  
### 00_OKU_BENI_DIZIN.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs/00_OKU_BENI_DIZIN.md` · 2026-05-28 · 1 KB  
**UXB Nihai Copilot Planı — 28.05**  
Bu paket, önceki planları tek son plana indirir. Amaç Copilot'a tek dev metin değil, her biri ayrı uygulanabilir belge vermektir.  
### TEK_SON_PLAN_BIRLESIK.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/TEK_SON_PLAN_BIRLESIK.md` · 2026-05-28 · 28 KB  
**UXB Nihai Copilot Planı — 28.05**  
Bu paket, önceki planları tek son plana indirir. Amaç Copilot'a tek dev metin değil, her biri ayrı uygulanabilir belge vermektir.  
Bölümler: Copilot'a ana emir · Mutlak yasaklar · Kullanılacak statüler · Hata sınıfları · Çalışma biçimi · Kabul kuralı · Kanonik klasörler · Amaç  
### README.md
`uxb/docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/README.md` · 2026-05-28 · 1 KB  
**UXB Nihai Copilot Plan Paketi — 28.05**  
Bu paket tek son planın ayrılmış belge setidir.  
Bölümler: Kullanım sırası · Ana CSV'ler · Referans CSV'ler · İlk emir  
### README.md
`uxb/docs/uxbasic_pck_kitaplar/README.md` · 2026-05-28 · 0 KB  
**UXB ADIM04 AST Contract Patch**  
Copilot için ana belge: `docs/ADIM04_COPILOT_TALIMATI.md`.  
### uxb4_patch_integration_report.md
`uxb/docs/uxbasic_pck_kitaplar/uxb4_patch_integration_report.md` · 2026-05-26 · 9 KB  
**uxb(4).zip patch integration audit**  
Bu rapor, gönderilen paketlerdeki dosyaların `uxb(4).zip` kaynak ağacına işlenip işlenmediğini statik dosya-yolu ve SHA-256 içerik karşılaştırmasıyla kontrol eder.  
Bölümler: Özet · Kritik sonuç · Kaynakta mevcut JS/WASM izleri · Paket bazlı eksiklerden örnekler · Teknik hüküm  
### uxb_mimari_kod_gercekligi_analizi.md
`uxb/docs/uxbasic_pck_kitaplar/uxb_mimari_kod_gercekligi_analizi.md` · 2026-05-17 · 16 KB  
**uXBasiC / uxb Kaynak Kod Mimari ve Kod-Gerçekliği Analizi**  
Bu rapor, `/mnt/data/uxb.zip` içindeki `uxb/` ağacının statik incelemesine dayanır. Kod çalıştırılmamıştır; dosya yapısı, include zinciri, CLI yüzeyi, test çıktıları, TODO/unsupported izleri ve mevcut mimari belgeler incelenmiştir.  
Bölümler: 1. Kısa hüküm · 2. Dosya istatistiği · 3. Temel kaynak ağacı · 4. Aktif giriş dosyası · 5. Ana include zinciri · 6. Çalışma hattı · 7. CLI yüzeyi · 8. Katman analizi  
### UXBASIC_X64_X86_MASTER_EXECUTION_PLAN_2026-04-20.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/UXBASIC_X64_X86_MASTER_EXECUTION_PLAN_2026-04-20.md` · 2026-04-20 · 2 KB  
**uXBasic x64/x86-64 Master Yurutme Plani (2026-04-20)**  
Bu dokuman, tum plan dosyalari + matris + kod gerceginden uretilmis tek uygulama planidir.  
Bölümler: 1) Net Durum Analizi · 2) Hedef · 3) Uygulama Fazlari · 4) Kanit Kapilari · 5) Bu Tur Uygulananlar · 6) Sonraki Isler (sirali) · 7) Bu Tur Kapanis Kaniti (2026-04-20)  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/UXBASIC_X64_X86_MASTER_EXECUTION_PLAN_2026-04-20.md`  
### BUGUN_BITIRME_UXCOMPILER_2026-04-20.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/BUGUN_BITIRME_UXCOMPILER_2026-04-20.md` · 2026-04-20 · 2 KB  
**uXCompiler Bugun Bitirme Plani (2026-04-20)**  
Bu plan, repo icindeki tum ana planlarin ortak kesitini tek bir uygulama sirasina indirger. Kaynaklar: plan.md, spec/IR_RUNTIME_MASTER_PLAN.md, spec/PSRT_OK_KAPANIS_MASTER_PLANI.md, reports/uxbasic_operasyonel_eksiklik_matrisi.md, release/RELEASE_CHECKLIST.md.  
Bölümler: 1) Bitirme Tanimlari · 2) Bugunun Kritik Yolu (P0) · 3) Planlanmis Tum Adimlarin Birlesik Sirasi · 4) Bugun Disi Backlog (Sahipli) · 5) Zaman Kutulu Uygulama (Bugun) · 6) Dur/Karar Kurali  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan/BUGUN_BITIRME_UXCOMPILER_2026-04-20.md`  
### ProgramcininElKitabi.backup.2026-04-09.md
`uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.backup.2026-04-09.md` · 2026-04-09 · 108 KB  
**ProgramcininElKitabi**  
uXBasic, UBASIC031 kod tabaninin modern Windows ortaminda yasamasini hedefleyen bir derleyici modernizasyon projesidir. Bu projenin temel amaci, BASIC ailesinden gelen pratik yazim dilini korurken, derleme zincirini bugunun platform gereksinimlerine uygun hale getirmektir. QBasic benzeri yazim disiplini sayesinde he...  
Bölümler: Giris · Tesekkur Ve Tarihsel Hikaye · uXBasic Calisma Kurallari · Syntax Ve Operator Kurallari · Tip Sistemi (Planli Ve Desteklenen) · Komut Ve Fonksiyon Katalogu · Build Ve Dagitim Notlari · Sozlesme Ozet Ceklisti  
Aynı içerik: `uxb/docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes/ProgramcininElKitabi.backup.2026-04-09.md`  

## uxb/docs/uxjsruntime

### UXJSRT_PRODUCTION_PLAN_TR.md
`uxb/docs/uxjsruntime/UXJSRT_PRODUCTION_PLAN_TR.md` · 2026-07-26 · 2 KB  
**UXJSRT son üretim genişletme planı**  
sürümlü QuickJS fetch ve hash doğrulama statik QuickJS bağlantılı `uxjsrt.dll` I32 runtime/context/result handle tabloları eval/eval_file JSON argümanlı çağrı Promise/job queue çağrısı JSON sonuç ve hata bellek, stack, süre limitleri `globalThis.uxb` common contract QuickJS provider geçici emitter uyumluluk köprüsü ...  
Bölümler: Mimari · Sprint 1 — çekirdek (bu yamada) · Sprint 2 — modül yükleyici · Sprint 3 — native servis kayıt sistemi · Sprint 4 — emitter'ın doğrudan globalThis.uxb kullanması · Sprint 5 — dağıtım · Sprint 6 — üretim kapıları · Sonraki hedef  
### UXJSRT_C_ABI_CONTRACT.md
`uxb/docs/uxjsruntime/UXJSRT_C_ABI_CONTRACT.md` · 2026-07-26 · 1 KB  
**UXJSRT C ABI sözleşmesi v1**  
DLL sınırından QuickJS pointer'ı geçmez. Runtime, context ve result değerleri I32 nesne kimliğidir.  
Bölümler: Tasarım ilkesi · Handle ömrü · Eşzamanlılık · Eval bayrakları · Async sınırı · Sonuç biçimi  
### QUICKJS_DOWNLOAD_LAYOUT_TR.md
`uxb/docs/uxjsruntime/QUICKJS_DOWNLOAD_LAYOUT_TR.md` · 2026-07-26 · 0 KB  
**QuickJS indirme ve klasör düzeni**  
Kaynak arşivi resmi Bellard URL'sinden alınır ve SHA-256 doğrulanmadan açılmaz.  
### CODEX_GPT_MINI4_WORK_ORDER_TR.md
`uxb/docs/uxjsruntime/CODEX_GPT_MINI4_WORK_ORDER_TR.md` · 2026-07-26 · 4 KB  
**Codex GPT Mini 4 çalışma emri — UXJSRT**  
WASM, Node, Duktape, npm, WebGPU ve yeni dil özellikleri bu iş emrinin dışındadır.  
Bölümler: Tek hedef · Başlama ön koşulu · Değişmez kararlar · Uygulama sırası · Değiştirilmeyecek alanlar · Tamamlandı ölçütü  
### CODEX_GPT_MINI4_HANDOFF_PROMPT_TR.txt
`uxb/docs/uxjsruntime/CODEX_GPT_MINI4_HANDOFF_PROMPT_TR.txt` · 2026-07-26 · 1 KB  
**CODEX_GPT_MINI4_HANDOFF_PROMPT_TR**  
UXJSRT işi için yalnız şu hedefe odaklan:  

## uxb/spec

### TYPE_TABLE_FEASIBILITY_WIN11.md
`uxb/spec/TYPE_TABLE_FEASIBILITY_WIN11.md` · 2026-09-24 · 2 KB  
**TYPE_TABLE Feasibility (Win11 x64)**  
Bu belge, ProgramcininElKitabi icindeki "Basic Dilinin Calistirilabilir Ogeler" tablosunun derleyiciye eklenebilirlik analizidir.  
Bölümler: Kapsam · Hizli Karar Ozeti · Neyi dogru bulduk? · Neyi yanlis bulduk? · Nasil uygulanir? (One-shot, guvenli) · Enjeksiyon ve guvenlik notu  
### PSRT_OK_KAPANIS_MASTER_PLANI.md
`uxb/spec/PSRT_OK_KAPANIS_MASTER_PLANI.md` · 2026-09-24 · 10 KB  
**PSRT-OK Kapanis Master Plani**  
Tarih: 2026-04-14 Kaynak matris: reports/uxbasic_operasyonel_eksiklik_matrisi.md  
Bölümler: 1) Kapsam Kurali · 2) Hard Blocker Kaydi (Acik ve Isimlendirilmis) · 3) Paralel Lane Modeli (5 Ajan) · 4) W1..W6 Dalga Plani · 5) Bagimlilik Haritasi (Ne Neyden Once) · 6) RACI-Benzeri Sorumluluk Onerisi (5 Paralel Ajan) · 7) Kapanis Kriteri (Program Seviyesi) · 8) Birlesik Plan Delta (2026-04-15)  
### NEXT_PHASE_ENTRY_CRITERIA.md
`uxb/spec/NEXT_PHASE_ENTRY_CRITERIA.md` · 2026-09-24 · 3 KB  
**Sonraki Faz Giris Kriterleri**  
Tarih: 2026-04-11 Amac: Parser + Runtime odakli sonraki faza giris icin olculebilir teknik kriterler  
Bölümler: 1) Test Kriterleri · 2) Semantik Kriterleri · 3) Runtime Kriterleri · 4) Dokumantasyon Kriterleri · 5) CI/Gate Kriterleri · 6) FFI-1 Giris Kriterleri · Giris Karari  
### NESTED_MEMORY_LAYOUT_SPEC.md
`uxb/spec/NESTED_MEMORY_LAYOUT_SPEC.md` · 2026-09-24 · 8 KB  
**Nested Memory Layout Spec (Win11 x64, incremental)**  
Durum: Proposed Tarih: 2026-04-10 Hedef: TYPE/ARRAY ic ice yapilar icin deterministik bellek yerlesimi ve adresleme  
Bölümler: 1. Problem ve kapsam · 2. Mimari baglam (mevcut kodla uyum) · 3. Veri modeli · 3.1 Layout tipleri · 3.2 Kayitlar · 3.3 Temel boyut/alignment tablosu (Win11 x64) · 4. Alignment/padding politikasi · 5. Recursive SizeOf algoritmasi  
### LANGUAGE_CONTRACT.md
`uxb/spec/LANGUAGE_CONTRACT.md` · 2026-09-24 · 4 KB  
**uXbasic Language Contract (R2)**  
QB 7.1 style syntax, strict declarations. No variable/type suffix identifiers in declarations (e.g. `x$`, `n%`, `v!`). Command/intrinsic names use non-suffix form only (`INKEY`, `MID`, `STR`, `UCASE`, `LCASE`, `CHR`, `STRING`). Win11 x64 profile is the active development target. Predeclare `SUB/FUNCTION` with `DECLA...  
Bölümler: Core Rules · Inline Model · Operators (delta) · Timer · Include/Import · Procedure Declarations · Type and Constant Declarations · Input Statements  
### IR_RUNTIME_MASTER_PLAN.md
`uxb/spec/IR_RUNTIME_MASTER_PLAN.md` · 2026-09-24 · 34 KB  
**IR + Runtime Master Plan**  
Tarih: 2026-04-11 Amac: uXBasic dil yuzeyini operasyonel hale getirmek icin IR ve runtime katmanlarini fazli ve olculebilir bicimde tamamlamak.  
Bölümler: 1) Cekirdek Hedefler · 1.1) Paralel Dalga (Lane) Modeli · 2) Katman Modeli · 3) Fazli Uygulama Plani · 4) Sayisal Model: Oncelik ve Birliktelik (Resmi) · 5) Float ve Promotion Kurallari · 6) Test Stratejisi · 7) Riskler ve Onlemler  
