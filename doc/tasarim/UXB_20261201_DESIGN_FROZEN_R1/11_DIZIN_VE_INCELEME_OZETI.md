# Dizin ve inceleme özeti

Aktif kök: `C:/Users/mete/Downloads/BasicOyunSource/UXBc_Clean/UXBc/uxb`. Üst kökteki AGENTS.md okundu; aktif kökte/uxb içinde proje CLAUDE.md bulunmadı. Üçüncü taraf talimatlar proje kuralları sayılmadı. `DURUM`, `SORULAR_CEVAPLAR`, `SORUN_TAKIP`, `KARAR_VE_GOREV_DEFTERI`, META planı ve PP etki matrisi incelendi. Dosya silinmedi, başka task/Claude süreci yönetilmedi.

Dosya sistemi dolaşımı: 150958 dizin, 315244 dosya adı; bunlar vendor/build/cache/arşivleri de içerir ve eşsiz aktif compiler girdisi sayısı değildir. `doc`/`docs`/`ai_koordinasyon` altında 2627 dosya envanteri çıkarıldı. Bu sayılar **envanterdir, bütün içeriklerin satır satır semantik incelemesi değildir**. Seçili karar/sözleşme ve kaynaklar 02 belge ile manifestte belirtilir.

## Bütün birinci seviye dizinlerin alt toplamları

| Dizin | Kendisi ve alt dizin sayısı | Altındaki dosya sayısı |
|---|---|---|
| . | 1 | 351 |
| .claude | 17 | 23 |
| .git | 27 | 64 |
| .github | 2 | 3 |
| .gitnexus | 9 | 17 |
| .patch_backup | 1138 | 5880 |
| .vscode | 1 | 2 |
| Snapshoots | 1 | 39 |
| UXB_010_UXPYTHON_SYSTEM | 15 | 15 |
| UXB_TYPED_TASK_ROUTINES_REAL_20260728 | 15 | 46 |
| Yeni klasör | 1 | 8 |
| _claude_kuyruk | 5 | 274 |
| _retired | 14 | 44 |
| _work | 4 | 0 |
| ai_koordinasyon | 43 | 261 |
| backend | 2 | 0 |
| backups | 1 | 0 |
| bin | 20 | 165 |
| build | 78277 | 138680 |
| compiler | 4 | 140 |
| dist | 123 | 625 |
| distribution | 1 | 4 |
| doc | 20 | 358 |
| docs | 230 | 2008 |
| emirler | 1 | 0 |
| examples | 4 | 8 |
| extras | 5 | 7 |
| frontend | 2 | 1 |
| game | 93 | 338 |
| history | 1 | 0 |
| i18n | 1 | 2 |
| ide | 1 | 1 |
| include | 5 | 93 |
| libs | 1 | 2 |
| libsx | 49 | 83 |
| logs | 1 | 1 |
| manifests | 4 | 30 |
| native | 5 | 41 |
| out | 1 | 44 |
| patches | 2 | 2 |
| planyap | 1 | 12 |
| products | 5 | 1 |
| release | 1 | 4 |
| release_assets | 7 | 114 |
| reports | 43158 | 87705 |
| runtime | 6 | 23 |
| runtime_ext | 96 | 588 |
| scripts | 1 | 0 |
| snippets | 8 | 54 |
| spec | 1 | 6 |
| src | 64 | 634 |
| tekdosyaklsoru | 356 | 9092 |
| test_results | 1146 | 902 |
| test_results_asm | 937 | 1135 |
| tests | 1231 | 6828 |
| tmp | 364 | 4387 |
| tool_py | 50 | 283 |
| tools | 3063 | 12995 |
| uXBasic_OOP_JS_WASM_MIR_Stage5_patch | 7 | 11 |
| uXBasic_OOP_MIR_X64_PATCH_Stage5 | 5 | 0 |
| uXBasic_PATCH1_Canonical_OOP_MIR_20260809 | 13 | 21 |
| uXBasic_PATCH2_OOP_ABI_20260809 | 12 | 21 |
| uXBasic_PATCH3_Memory_ABI_20260809 | 32 | 57 |
| uXBasic_PATCH4_Array_Buffer_Collection_Memory_ABI_20260809 | 20 | 32 |
| uXBasic_PATCH5_Iterator_Integration_Hardening_20260809 | 19 | 25 |
| uxb | 18830 | 39074 |
| uxotcc_dual_target | 8 | 30 |
| uxr_runner_package | 10 | 28 |
| vscode-extension | 12 | 31 |
| xtestx | 1348 | 1491 |

## İşlev özeti

| Alan | R1'de ele alınan kapsam |
|---|---|
| src/parser, type_binding, semantic, mir | Keyword/type/surface/builtin/AST düğümleri ve ortak anlam hedefi |
| codegen/x64/js/wasm, runtime/native/runtime_ext | Motor/host/ABI/provider sınırları; bu tur kaynak değişimi ve build yok |
| libsx, include/modules, manifests | 46 library ve FUNCTION/SUB kaynak kayıtları; public API tamlığı ayrıca |
| ai_koordinasyon | En yeni durum/kararlar, açık issue ve önceki dar kabuller; yeni ölçüm sayılmadı |
| doc/tasarim, docs ve altları | Tam yol envanteri + ilgili özgün META/karar/dondurma belgelerinin içerik incelemesi |
| tools/maintenance ve UxbRAG | Mevcut Python araçları, indeks/RAG sorgusu, bekçi/servis durumu ve additive patch kabulü |
| tests/xtestx/reports/build | Tarihsel kanıt ile yeni test ayrımı; compiler program testleri çalıştırılmadı |
| .git, backups, arşiv/kopya/vendor dizinleri | Yalnız ad/konum özeti; aktif kaynak diye birleştirilmedi |

## Dokümantasyon alt dizinleri

| Dizin | Doğrudan dosya | Alt dizin |
|---|---|---|
| ai_koordinasyon | 64 | 1 |
| ai_koordinasyon/gelen_yamalar | 0 | 5 |
| ai_koordinasyon/gelen_yamalar/20261029 | 0 | 8 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR10_20261028 | 1 | 2 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR10_20261028/ai_koordinasyon | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR10_20261028/kod_onerileri | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR11_20261028 (1) | 1 | 2 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR11_20261028 (1)/ai_koordinasyon | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR11_20261028 (1)/kod_onerileri | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR12_20261028 | 1 | 2 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR12_20261028/ai_koordinasyon | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR12_20261028/kod_onerileri | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR13_20261028 | 1 | 1 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR13_20261028/ai_koordinasyon | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR9_20261028 (1) | 1 | 2 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR9_20261028 (1)/ai_koordinasyon | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_COZUM_TUR9_20261028 (1)/kod_onerileri | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029 | 0 | 1 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_S_STRATEJIK_COZUM_20261029/UXB_S_STRATEJIK_COZUM_20261029 | 8 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029 | 8 | 1 |
| ai_koordinasyon/gelen_yamalar/20261029/UXB_TUR15_ARTIMSAL_COZUM_20261029/yamalar | 1 | 0 |
| ai_koordinasyon/gelen_yamalar/20261029/_outer | 18 | 0 |
| ai_koordinasyon/gelen_yamalar/20261117_claude_S078_sabit_katlama | 3 | 0 |
| ai_koordinasyon/gelen_yamalar/20261117_claude_tip_p0 | 4 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip | 3 | 2 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip/patches | 4 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests | 0 | 2 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests/claude_val_ref_20261117 | 0 | 1 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests/claude_val_ref_20261117/js | 8 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip/tests/tip_p1_nan_inf | 2 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2 | 45 | 3 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/probe | 5 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/test | 6 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests | 0 | 9 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/byref_lvalue_20261119 | 4 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/legacy_astx64_20261119 | 5 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tipn_p3_20261119 | 8 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p2_parse_20261119 | 16 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p4_conv_20261121 | 4 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p4_error_20261121 | 12 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p5_check_20261121 | 6 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/tip_p6_ad_20261122 | 12 | 0 |
| ai_koordinasyon/gelen_yamalar/20261118_claude_tip_p2/tests/v2_design_audit_20261103 | 1 | 0 |
| doc | 0 | 1 |
| doc/tasarim | 15 | 6 |
| doc/tasarim/UXB_BILGI_20261118_KANIT | 34 | 0 |
| doc/tasarim/UXB_DENETIM_20261110_KANIT | 6 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT | 83 | 8 |
| doc/tasarim/UXB_EACH_20261116_KANIT/gitnexus_d6_hazirlik | 2 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim | 7 | 3 |
| doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim/cl01_1f2287 | 3 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim/focused | 1 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/loader_onarim/once | 1 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/once | 0 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/openviking_bridge_probe | 13 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/ortak_inceleme | 4 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/rag_onarim | 15 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/TAM_MODEL_20261117.md.logs | 40 | 0 |
| doc/tasarim/UXB_EACH_20261116_KANIT/TAM_MODEL_D6ACF1_20261117.md.logs | 72 | 0 |
| doc/tasarim/UXB_OPENVIKING_20261118_KANIT | 30 | 0 |
| doc/tasarim/UXB_P13_20261118_KANIT | 8 | 0 |
| doc/tasarim/UXB_TIP_P0_P1_S078_20261118_KANIT | 21 | 1 |
| doc/tasarim/UXB_TIP_P0_P1_S078_20261118_KANIT/TAM72_729E_PARCA2.md.logs | 3 | 0 |
| docs | 205 | 21 |
| docs/adim41_cli_contract | 5 | 1 |
| docs/adim41_cli_contract/output_templates | 1 | 0 |
| docs/adim42_source_driven | 4 | 0 |
| docs/adim_referans | 50 | 2 |
| docs/adim_referans/contracts | 3 | 0 |
| docs/adim_referans/copilot | 1 | 0 |
| docs/ast | 9 | 0 |
| docs/control | 4 | 0 |
| docs/docs | 21 | 0 |
| docs/ide | 1 | 0 |
| docs/kitaplar | 2 | 6 |
| docs/kitaplar/1_PCK_cep_kilavuzu | 0 | 0 |
| docs/kitaplar/2_sistem_programlama_rehberi | 0 | 0 |
| docs/kitaplar/3_programlama_rehberi_ve_kutuphaneler | 0 | 0 |
| docs/kitaplar/4_algoritmalar | 0 | 0 |
| docs/kitaplar/5_cheatsheet | 0 | 0 |
| docs/kitaplar/_ortak | 23 | 7 |
| docs/kitaplar/_ortak/dil_tanimi | 2 | 1 |
| docs/kitaplar/_ortak/dil_tanimi/alanlar | 0 | 1 |
| docs/kitaplar/_ortak/dil_tanimi/alanlar/_deneme | 1 | 1 |
| docs/kitaplar/_ortak/dil_tanimi/alanlar/_deneme/ornekler | 0 | 0 |
| docs/kitaplar/_ortak/karar_partisi_20261015 | 10 | 0 |
| docs/kitaplar/_ortak/matrisler | 0 | 1 |
| docs/kitaplar/_ortak/matrisler/09_28_2026_20_47_33 | 0 | 2 |
| docs/kitaplar/_ortak/matrisler/09_28_2026_20_47_33/json | 0 | 2 |
| docs/kitaplar/_ortak/matrisler/09_28_2026_20_47_33/json/live | 2 | 0 |
| docs/kitaplar/_ortak/matrisler/09_28_2026_20_47_33/json/runtime | 1 | 0 |
| docs/kitaplar/_ortak/matrisler/09_28_2026_20_47_33/logs | 2 | 0 |
| docs/kitaplar/_ortak/oop_partisi_20261016 | 12 | 0 |
| docs/kitaplar/_ortak/ornekler | 0 | 47 |
| docs/kitaplar/_ortak/ornekler/00_yoklama | 32 | 0 |
| docs/kitaplar/_ortak/ornekler/01_akis | 9 | 0 |
| docs/kitaplar/_ortak/ornekler/02_hata | 3 | 0 |
| docs/kitaplar/_ortak/ornekler/03_olay | 4 | 0 |
| docs/kitaplar/_ortak/ornekler/04_gorev | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/05_dongu | 7 | 0 |
| docs/kitaplar/_ortak/ornekler/06_rutin | 7 | 0 |
| docs/kitaplar/_ortak/ornekler/07_yapi | 9 | 0 |
| docs/kitaplar/_ortak/ornekler/08_erisim | 1 | 0 |
| docs/kitaplar/_ortak/ornekler/09_kapsam | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/10_deftype | 3 | 0 |
| docs/kitaplar/_ortak/ornekler/11_io | 4 | 0 |
| docs/kitaplar/_ortak/ornekler/12_ekran | 1 | 0 |
| docs/kitaplar/_ortak/ornekler/13_operator | 11 | 0 |
| docs/kitaplar/_ortak/ornekler/14_shell | 1 | 0 |
| docs/kitaplar/_ortak/ornekler/15_tipler | 8 | 0 |
| docs/kitaplar/_ortak/ornekler/16_koleksiyon | 3 | 0 |
| docs/kitaplar/_ortak/ornekler/17_metin | 9 | 0 |
| docs/kitaplar/_ortak/ornekler/18_matematik | 6 | 0 |
| docs/kitaplar/_ortak/ornekler/19_bellek | 6 | 0 |
| docs/kitaplar/_ortak/ornekler/20_esz | 3 | 0 |
| docs/kitaplar/_ortak/ornekler/21_onislemci | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/22_kurallar | 15 | 1 |
| docs/kitaplar/_ortak/ornekler/22_kurallar/_reddedilen | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/23_tasarim | 9 | 0 |
| docs/kitaplar/_ortak/ornekler/40_kv_baslangic | 3 | 0 |
| docs/kitaplar/_ortak/ornekler/41_kv_yapi | 8 | 0 |
| docs/kitaplar/_ortak/ornekler/42_kv_tipler | 8 | 0 |
| docs/kitaplar/_ortak/ornekler/43_kv_degisken | 5 | 0 |
| docs/kitaplar/_ortak/ornekler/44_kv_isleclar | 7 | 0 |
| docs/kitaplar/_ortak/ornekler/45_kv_akis | 4 | 0 |
| docs/kitaplar/_ortak/ornekler/46_kv_yordam | 6 | 0 |
| docs/kitaplar/_ortak/ornekler/47_kv_metin | 5 | 0 |
| docs/kitaplar/_ortak/ornekler/48_kv_veri | 4 | 0 |
| docs/kitaplar/_ortak/ornekler/49_kv_nesne | 6 | 0 |
| docs/kitaplar/_ortak/ornekler/50_kv_hata | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/51_kv_dosya | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/52_kv_bellek | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/53_kv_gorev | 10 | 0 |
| docs/kitaplar/_ortak/ornekler/60_kv_onislemci | 15 | 0 |
| docs/kitaplar/_ortak/ornekler/61_kv_modul | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/62_kv_dis | 1 | 0 |
| docs/kitaplar/_ortak/ornekler/63_kv_kutuphane_tipi | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/64_kv_kutuphane | 22 | 1 |
| docs/kitaplar/_ortak/ornekler/64_kv_kutuphane/py_yardimci | 1 | 0 |
| docs/kitaplar/_ortak/ornekler/65_kv_kutuphane_kisa | 6 | 0 |
| docs/kitaplar/_ortak/ornekler/66_kv_ic_ice | 7 | 0 |
| docs/kitaplar/_ortak/ornekler/67_kv_buyuk_program | 2 | 0 |
| docs/kitaplar/_ortak/ornekler/_reddedilen | 2 | 1 |
| docs/kitaplar/_ortak/ornekler/_reddedilen/yerel_import_kaynagi | 1 | 0 |
| docs/kitaplar/_ortak/soru_partisi_20261015 | 8 | 0 |
| docs/kitaplar/_ortak/_eski | 3 | 0 |
| docs/layout | 8 | 0 |
| docs/matrix | 23 | 0 |
| docs/mir | 1 | 0 |
| docs/patches | 2 | 0 |
| docs/schemas | 1 | 0 |
| docs/semantic | 6 | 0 |
| docs/tasarim | 68 | 0 |
| docs/type | 5 | 0 |
| docs/uxbasic kitap | 33 | 3 |
| docs/uxbasic kitap/uXBasic_PCK_5_Cilt | 6 | 0 |
| docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Derinlestirilmis | 6 | 0 |
| docs/uxbasic kitap/uXBasic_PCK_5_Cilt_Gelistirilmis | 7 | 0 |
| docs/uxbasic_5_cilt | 7 | 2 |
| docs/uxbasic_5_cilt/examples | 0 | 6 |
| docs/uxbasic_5_cilt/examples/cilt1 | 3 | 0 |
| docs/uxbasic_5_cilt/examples/cilt2 | 4 | 0 |
| docs/uxbasic_5_cilt/examples/cilt3 | 3 | 0 |
| docs/uxbasic_5_cilt/examples/cilt4 | 3 | 1 |
| docs/uxbasic_5_cilt/examples/cilt4/native | 3 | 0 |
| docs/uxbasic_5_cilt/examples/projects | 0 | 2 |
| docs/uxbasic_5_cilt/examples/projects/hibrit_pano | 6 | 0 |
| docs/uxbasic_5_cilt/examples/projects/kargo_merkezi | 10 | 0 |
| docs/uxbasic_5_cilt/examples/regressions | 5 | 0 |
| docs/uxbasic_5_cilt/reports | 6 | 4 |
| docs/uxbasic_5_cilt/reports/book_runs | 0 | 2 |
| docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230 | 56 | 2 |
| docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/browser | 4 | 0 |
| docs/uxbasic_5_cilt/reports/book_runs/final_20260725_0230/wasm | 4 | 0 |
| docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01 | 56 | 2 |
| docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/browser | 4 | 0 |
| docs/uxbasic_5_cilt/reports/book_runs/sourcefix_20260725_01/wasm | 4 | 0 |
| docs/uxbasic_5_cilt/reports/manual_browser | 4 | 0 |
| docs/uxbasic_5_cilt/reports/manual_wasm | 4 | 0 |
| docs/uxbasic_5_cilt/reports/manual_x64 | 4 | 0 |
| docs/uxbasic_pck_kitaplar | 54 | 6 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi | 2 | 6 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/analyses | 5 | 0 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/docs | 12 | 0 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/evidence_docs | 1 | 0 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/manifests | 12 | 0 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/patch_decisions | 8 | 0 |
| docs/uxbasic_pck_kitaplar/uxbasic_ana_imalat_bilgi_bankasi/pck_books | 23 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI | 1 | 9 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/01_KRONOLOJI_VE_KURTARMA | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/02_MIMARI_KATMAN_MATRISLERI | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/03_YUZEY_PREPROCESSOR_LEXER | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI | 1 | 3 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex | 0 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex | 3 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs | 0 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs | 4 | 2 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan | 12 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes | 37 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs | 0 | 2 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/compiler | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs | 111 | 6 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast | 9 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout | 8 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix | 23 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/mir | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic | 6 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type | 5 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR | 21 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/06_MANIFESTLER | 3 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/07_KURULUM_DOGRULAMA | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI | 1 | 8 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/00_ANA_BELGELER | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/01_KRONOLOJI_VE_KURTARMA | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/02_MIMARI_KATMAN_MATRISLERI | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/03_YUZEY_PREPROCESSOR_LEXER | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI | 1 | 3 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex | 0 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex | 3 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_codex/.codex/context | 2 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs | 0 | 1 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs | 4 | 2 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/plan | 12 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxbasic_repo2_docs/docs/root-notes | 37 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs | 0 | 2 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/compiler | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs | 111 | 6 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/ast | 9 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/layout | 8 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/matrix | 23 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/mir | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/semantic | 6 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/04_KAYNAK_BELGE_ARSIVI/uxb_28_05_1_docs/docs/type | 5 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/05_MEVCUT_RAPORLAR | 21 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/06_MANIFESTLER | 3 | 0 |
| docs/uxbasic_pck_kitaplar/UXBASIC_ANA_IMALAT_BILGI_PAKETI/UXBASIC_ANA_IMALAT_BILGI_PAKETI/07_KURULUM_DOGRULAMA | 1 | 0 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05 | 3 | 3 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/csv | 7 | 0 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/docs | 14 | 0 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/reference_csv | 0 | 2 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/reference_csv/adim0_surface | 7 | 0 |
| docs/uxbasic_pck_kitaplar/UXB_NIHAI_COPILOT_PLAN_28_05/reference_csv/repo_existing_matrices | 8 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01 | 2 | 3 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_build | 1 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src | 23 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/docs_src/cheat_sheets | 4 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/tools | 0 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_01/tools/docs | 2 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02 | 4 | 3 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_build | 1 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src | 28 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/docs_src/cheat_sheets | 5 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/tools | 0 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_02/tools/docs | 2 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03 | 6 | 4 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_build | 1 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_examples | 0 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_examples/book_projects | 10 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src | 34 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/docs_src/cheat_sheets | 6 | 0 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/tools | 0 | 1 |
| docs/uxbasic_pck_kitaplar/uxb_pck_book_yama_03/tools/docs | 4 | 0 |
| docs/uxb_pck_book | 9 | 4 |
| docs/uxb_pck_book/docs_build | 4 | 0 |
| docs/uxb_pck_book/docs_examples | 0 | 2 |
| docs/uxb_pck_book/docs_examples/book_projects | 10 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries | 0 | 18 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxaimath | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxcollections | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxdataframe | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxdataset | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxgraph | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxllama | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxllamax_placeholder | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxmath | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxmathcore | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxmatrix | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxnn | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxnn2 | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxnn3 | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxonnx | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxonnx2 | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxstats | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxstats2 | 5 | 0 |
| docs/uxb_pck_book/docs_examples/external_libraries/uxtensor | 5 | 0 |
| docs/uxb_pck_book/docs_src | 39 | 2 |
| docs/uxb_pck_book/docs_src/cheat_sheets | 6 | 0 |
| docs/uxb_pck_book/docs_src/external_libraries | 18 | 0 |
| docs/uxb_pck_book/tools | 0 | 1 |
| docs/uxb_pck_book/tools/docs | 6 | 0 |
| docs/uxjsruntime | 5 | 0 |

Tam dokümantasyon dosya yolları `BELGE_DOSYA_ENVANTERI.json` içindedir. Şifre/kimlik bilgisi içeren ayarların içerikleri pakete alınmadı. Tüm 150 bin dizinin uzun yol listesini teslim paketine doldurmak yerine bütün kökler ve dokümantasyon alt dizinleri burada özetlendi.
