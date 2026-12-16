# uXBasic test kataloğu

Üretim: `pwsh -NoProfile -File tests/uxb_test.ps1 -KatalogYenile` (2026-12-12 00:22). Elle düzenlemeyin; açıklama koşucunun `.SYNOPSIS`/ilk yorum satırından gelir.

Koşu: `pwsh -NoProfile -File tests/uxb_test.ps1 -Uxb <exe> [-Paket ...] [-Haric ...] [-Aralik 1-20] [-Paralel N] [-Zorla]` — sonuçlar `reports/test_son_durum.md`.

Toplam 230 klasör; koşuculu 90.

| # | Paket | Koşucu | exe param | Program | Beklenen dosya | Ne sınar |
|---|---|---|---|---|---|---|
| 1 | abi_model | `run_abi_model_tests.ps1` | Uxb | 6 | 0 | S-079 tur ABI (SIZEOF, F80 yuk 10 / adim 16): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile... |
| 2 | adim04 | — |  | 4 | 0 |  |
| 3 | adim07 | — |  | 6 | 0 |  |
| 4 | adim08 | — |  | 6 | 0 |  |
| 5 | adim10 | — |  | 4 | 0 |  |
| 6 | adim11 | — |  | 6 | 0 |  |
| 7 | adim12 | — |  | 16 | 0 |  |
| 8 | adim13 | — |  | 5 | 0 |  |
| 9 | adim14 | — |  | 5 | 0 |  |
| 10 | adim15 | — |  | 6 | 0 |  |
| 11 | adim16 | — |  | 7 | 0 |  |
| 12 | adim17 | — |  | 3 | 0 |  |
| 13 | adim18 | — |  | 2 | 0 |  |
| 14 | adim30_10step | — |  | 12 | 0 |  |
| 15 | adim32b_strict | — |  | 8 | 0 |  |
| 16 | adim34_preprocessor | — |  | 1 | 0 |  |
| 17 | adim35_big_number | — |  | 5 | 0 |  |
| 18 | adim36_full_surface | — |  | 104 | 0 |  |
| 19 | array_bounds | `run_array_bounds_tests.ps1` | Uxb | 11 | 0 | S-101 LBOUND/UBOUND: her test AST, canonical-MIR, native x64 (bld), legacy AST-x64 ve JS (jsw + node) motorlarinda calistirilir; ciktilar expected/<ad>.txt i... |
| 20 | array_param_model | — |  | 1 | 0 |  |
| 21 | array_params | `run_array_param_tests.ps1` | Uxb | 18 | 0 | S-068 dizi parametreleri (arr AS T[]) + dizi argumani dogrulamasi: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar ... |
| 22 | artifact_contract | `run_artifact_contract_tests.ps1` | Uxb | 2 | 0 | S-759: artefakt sozlesmesi denetimi (tool_py\tools\Stools\artifact_schema_check.py). kaynak_kanonik   : derleyicinin kendi varsayilan cikti yollari R2 cekird... |
| 23 | ast | — |  | 2 | 0 |  |
| 24 | basicCodeTests | `run_basiccodetest_matrix.ps1` | CompilerPath | 128 | 0 |  |
| 25 | browser | — |  | 5 | 0 |  |
| 26 | browser_json | — |  | 0 | 0 |  |
| 27 | byref_lvalue_20261119 | — |  | 3 | 0 |  |
| 28 | catch_ozel_degisken | — |  | 13 | 0 |  |
| 29 | cl07_boolean_arithmetic | — |  | 7 | 2 |  |
| 30 | claude_for_tip | — |  | 1 | 0 |  |
| 31 | claude_kayit | — |  | 44 | 0 |  |
| 32 | claude_val_ref_20261117 | — |  | 0 | 0 |  |
| 33 | cli_flags | `run_cli_flag_tests.ps1` | Uxb | 2 | 0 | CLI bayrak/fiil testleri (Mete'nin CLI denetim programinin ilk parcasi): her durum uxb'yi verilen argumanlarla calistirir; cikis kodu ve (birlesik stdout+std... |
| 34 | cli_mir_semantic | `run_cli_mir_semantic_tests.ps1` | Uxb | 3 | 0 |  |
| 35 | cli_redesign | `run_cli_redesign_tests.ps1` | Uxb | 4 | 0 | R2 CLI yeniden tasarimi testleri (docs/analiz/UXB_CLI_YENIDEN_TASARIM_20261210.md). Olumlu durumlar: kisa secenekler, yeni fiiller, -o / -J yonlendirmesi, -D... |
| 36 | compiler_consolidation | `run_consolidation_tests.ps1` | Uxb | 169 | 0 |  |
| 37 | console_cursor | — |  | 8 | 0 |  |
| 38 | const_scope | `run_const_scope_tests.ps1` | Uxb | 2 | 0 | S-140: CONST kapsami. Modul duzeyi, NAMESPACE ve rutin ici sabitler (tamsayi, F64, STRING) ilgili kapsamda gorunur; ayni adli parametre/yerel sabiti golgeler... |
| 39 | coordination_20260913 | — |  | 25 | 0 |  |
| 40 | coordination_20260924 | — |  | 4 | 0 |  |
| 41 | coordination_20260925 | — |  | 4 | 0 |  |
| 42 | declare_shadow_olcum | — |  | 0 | 0 |  |
| 43 | declare_siki | `run_declare_siki_tests.ps1` | Uxb | 32 | 0 | S-544, Mete 2026-10-28: DECLARE optional, including forward calls. Historical neg_ forward-use fixtures now require actual successful output. |
| 44 | design_comparison_20261103 | — |  | 7 | 0 |  |
| 45 | design_review_20261109 | — |  | 11 | 0 |  |
| 46 | diagnostics | `run_const_write_tests.ps1` | Uxb | 37 | 0 |  |
| 47 | donusum_metin_reddi | — |  | 15 | 0 |  |
| 48 | dosya_tutamaci | `run_dosya_tutamaci_tests.ps1` | Uxb | 21 | 0 | S-548 / S-549: FREEFILE ve FILE_HANDLE. Her program AST, MIR, native x64 (bld), eski AST-x64 ve istege bagli JS / WASM'da kosulur (expected\<ad>.engines.txt)... |
| 49 | each_typed_20261116 | — |  | 29 | 0 |  |
| 50 | ecosystem | `run_ecosystem_hardening.ps1` |  | 0 | 0 |  |
| 51 | eliza_tr | — |  | 2 | 0 |  |
| 52 | enum_tests | — |  | 632 | 5 |  |
| 53 | exceptions_cross | `run_exceptions_cross_tests.ps1` | Uxb | 5 | 0 | S-160: THROW/ASSERT istisnasi rutin sinirini gecer (cagirandaki TRY yakalar; TRY disinda program durur; gorevde gorev hatasi). Kosucu tests/task_model ile ay... |
| 54 | expected | — |  | 0 | 3 |  |
| 55 | fixtures | — |  | 9 | 0 |  |
| 56 | float_text | `run_float_text_tests.ps1` | Uxb | 3 | 0 | S-142b: ondalik sayi metni her motorda ayni kural: tipin izin verdigi hane sayisi (F64 16, F32 7), ilave sifir yok, us en az iki haneli ("1e+20"), inf/nan ya... |
| 57 | fp_ext | — |  | 10 | 0 |  |
| 58 | fp_runtime | — |  | 0 | 0 |  |
| 59 | full_layer | — |  | 13 | 2 |  |
| 60 | hata_katalogu | `run_hata_katalogu_tests.ps1` | Uxb | 0 | 0 | S-771 tek hata katalogu (i18n/hata_katalogu.csv) ve iki dilli ileti gosterimi testleri. |
| 61 | helpers | — |  | 0 | 0 |  |
| 62 | hir | — |  | 0 | 0 |  |
| 63 | integration | — |  | 0 | 0 |  |
| 64 | iterators | `run_dict_pair_web_tests.ps1` | Uxb | 34 | 0 |  |
| 65 | kalici_build | `run_kalici_build_tests.ps1` | Uxb | 0 | 0 | S-773: kalici build klasoru testleri. --run-id verilmeyen calisma build/son yuvasina yazar; ayni anda calisan ikinci derleme son_2'yi alir; |
| 66 | knowledge_pipeline | — |  | 3 | 0 |  |
| 67 | kv_kapanis | `run_kv_kapanis_tests.ps1` | Uxb | 138 | 0 | Kilavuz V2 kayitlarinin (SORUN_TAKIP S-numaralari) kapanis testleri. Dosya adi onekleri kaydi gosterir (s623_..., s569_...). Secim (2026-12-11): -Filtre <par... |
| 68 | language_guards | `run_language_guard_tests.ps1` | Uxb | 27 | 0 | Dil korumalari (rezerve adlar vb.) -- derleme zamani hatalari: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expe... |
| 69 | legacy_astx64_20261119 | — |  | 4 | 0 |  |
| 70 | libraries | — |  | 42 | 0 |  |
| 71 | library_surface_gaps | `run_library_surface_tests.ps1` | Uxb | 35 | 0 |  |
| 72 | library_type_contract | `run_library_type_tests.ps1`, `run_rational_web_tests.ps1`, `run_rational_wasm_native_tests.ps1` | Compiler | 37 | 0 | RATIONAL JS/WASM gerçek yürütme ve native fail-closed kapısı |
| 73 | r2_collection_literals | `list_literal_basic.uxb`, `neg_list_literal_missing_bracket.uxb` | AST/MIR/x64/JS/WASM | 4 | 1 | A3 `[]` LIST literal dikey dilimi; hedef değişkene initializer copy hâlâ açık |
| 73 | logic_bridges | `run_logic_bridges_tests.ps1` | Uxb | 2 | 0 | uxlogic koprusu (Lua 5.4, SWI-Prolog, bulanik mantik) testleri: logic_smoke (olumlu) ve logic_negative (bozuk Lua, olmayan dosya, olmayan Prolog betigi) prog... |
| 74 | magic_guards | — |  | 1 | 0 |  |
| 75 | manifests | — |  | 0 | 0 |  |
| 76 | matematik_metin_reddi | — |  | 17 | 0 |  |
| 77 | memory_model | `run_memory_model_tests.ps1` | Uxb | 7 | 0 | S-069/S-071 bellek modeli regresyonu: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile birebir... |
| 78 | memoryref_model | `run_memoryref_model_tests.ps1` | Uxb | 5 | 0 | S-056 MemoryRef (dizi isaretcisi sinir/omur denetimi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad... |
| 79 | mir | — |  | 0 | 0 |  |
| 80 | mir_full_json_v2 | `run_mir_full_json_v2_smoke.ps1` | Uxb | 1 | 0 |  |
| 81 | mir_x64_completion | — |  | 4 | 0 |  |
| 82 | mir_x64_prompt3 | — |  | 4 | 0 |  |
| 83 | multimedia_wrappers | — |  | 4 | 0 |  |
| 84 | native | — |  | 0 | 0 |  |
| 85 | native_nul | `run_native_nul_tests.ps1` | Uxb | 6 | 0 |  |
| 86 | native_runtime | — |  | 0 | 0 |  |
| 87 | numeric_model | `run_numeric_model_tests.ps1` | Uxb | 5 | 0 | S-077/S-078 sayisal model regresyonu (U64/I64/dar tamsayi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expecte... |
| 88 | oop | — |  | 3 | 0 |  |
| 89 | oop_class_arrays | `run_oop_class_array_tests.ps1` | Uxb | 12 | 0 |  |
| 90 | oop_codex1 | — |  | 7 | 0 |  |
| 91 | oop_contract | — |  | 18 | 0 |  |
| 92 | oop_multidim | `run_oop_multidim_tests.ps1` | Uxb | 13 | 0 |  |
| 93 | oop_multidim_compat | — |  | 3 | 0 |  |
| 94 | oop_parity | `run_oop_parity_tests.ps1` | Uxb | 144 | 0 | S-037 OOP esitligi (sinif/kalitim/sanal dagitim/SUPER/arayuz/erisim): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktil... |
| 95 | oop_redim | `run_oop_redim_tests.ps1` | Uxb | 19 | 0 |  |
| 96 | oop_remaining | `run_oop_remaining_tests.ps1` | Uxb | 14 | 0 |  |
| 97 | openviking_20261118 | — |  | 0 | 0 |  |
| 98 | operators_codex2 | `run.ps1` | Compiler | 8 | 6 |  |
| 99 | options | — |  | 1 | 0 |  |
| 100 | output_isolation | `run_output_isolation_tests.ps1` | Uxb | 8 | 0 |  |
| 101 | output_policy | — |  | 1 | 0 |  |
| 102 | p11_scalar_each_typed | — |  | 10 | 0 |  |
| 103 | p13a_cfg_20261118 | — |  | 3 | 0 |  |
| 104 | p13a_expanded_20261118 | — |  | 1 | 0 |  |
| 105 | p13a_stmtseq_20261117 | — |  | 2 | 0 |  |
| 106 | p13b_dtor_20261118 | — |  | 3 | 0 |  |
| 107 | p13b_internal_calls_20261118 | — |  | 5 | 0 |  |
| 108 | p13c_cli_20261118 | — |  | 4 | 0 |  |
| 109 | p1b_ieee_provider_guard | — |  | 4 | 0 |  |
| 110 | plan | — |  | 0 | 0 |  |
| 111 | plan_comparison_20261104 | — |  | 14 | 0 |  |
| 112 | preprocessor_effects | `run_effects_tests.ps1` | Uxb | 0 | 0 | S-672: every preprocessor directive must have an observable effect (see ai_koordinasyon\ONISLEMCI_ETKI_MATRISI_20261025.md). |
| 113 | preprocessor_unified | `run_unified_tests.ps1` | Uxb | 0 | 0 |  |
| 114 | print_zones | `run_print_zone_tests.ps1` | Uxb | 4 | 0 |  |
| 115 | probes | — |  | 40 | 0 |  |
| 116 | program_end | `run_program_end_tests.ps1` | Uxb | 3 | 0 | S-156: END semantigi -- dort motorlu karsilastirma task_model kosucusuyla ayni (expected\_engines.txt, teste ozel expected\<ad>.engines.txt). Ayrica kosucu y... |
| 117 | r2_cli_surface | `run_r2_cli_surface_tests.ps1` | Compiler | 3 | 0 |  |
| 118 | r2_collection_js | `run_r2_collection_js_tests.ps1` | Compiler | 4 | 1 |  |
| 119 | r2_collection_wasm | `run_r2_collection_wasm_tests.ps1` | Compiler | 0 | 0 |  |
| 120 | r2_contracts | `run_tests.ps1` | Uxb | 17 | 0 | tests/r2_contracts: R2 D30-25 / N07 (yol haritasi A12) REQUIRES / ENSURES / OLD / RESULT. Her program alti yolda kosulur: AST, MIR yorumlayici; eski AST-x64 ... |
| 121 | r2_data_read_restore | `run_native_tests.ps1` | Compiler | 6 | 0 | S-773: --run-id verilmeyen derleme kalici build/son yuvasina yazar; "en yeni klasor" aramasi yerine sabit kimlik verilir ve onceki program.exe once silinir (... |
| 122 | r2_each_static | `run_r2_each_static_tests.ps1` | Compiler | 4 | 0 |  |
| 123 | r2_f80_storage | `run_r2_f80_storage_tests.ps1` | Compiler | 3 | 0 |  |
| 124 | r2_file_types | `run_r2_file_type_tests.ps1` | Uxb | 376 | 0 |  |
| 125 | r2_header_policy | `run_header_policy_tests.ps1` | Uxb | 410 | 0 |  |
| 126 | r2_hex_float | `run_tests.ps1` | Compiler | 2 | 0 |  |
| 127 | r2_len_array | `run_tests.ps1` | Compiler | 5 | 0 |  |
| 128 | r2_len_selectors | `run_probe.ps1` |  | 2 | 0 |  |
| 129 | r2_numeric_surface | `run_r2_numeric_surface_tests.ps1` | Compiler | 4 | 0 |  |
| 130 | r2_ptr_ref | `run_inline_field_backend_tests.ps1` | Compiler | 27 | 0 |  |
| 131 | r2_record_return | `run_tests.ps1` | Compiler | 17 | 0 |  |
| 132 | r2_recursive_type | `run_tests.ps1` | Uxb | 9 | 0 |  |
| 133 | r2_round | `run_tests.ps1` | Compiler | 2 | 0 |  |
| 134 | r2_round_negative | — |  | 1 | 0 |  |
| 135 | r2_s061 | `run_r2_s061_tests.ps1` | Compiler | 2 | 0 |  |
| 136 | r2_s086 | `run_r2_s086_tests.ps1` | Compiler | 2 | 0 |  |
| 137 | r2_s091 | `run_r2_s091_tests.ps1` | Compiler | 2 | 0 |  |
| 138 | r2_s171 | `run_r2_s171_tests.ps1` | Compiler | 2 | 0 |  |
| 139 | r2_s424 | `run_r2_s424_tests.ps1` | Compiler | 4 | 0 |  |
| 140 | r2_string_edge | `run_tests.ps1` | Compiler | 2 | 0 | S-773: --run-id verilmeyen derleme kalici build/son yuvasina yazar; "en yeni klasor" yerine sabit kimlik. |
| 141 | r2_surface_registry | `run_tests.ps1` |  | 0 | 0 |  |
| 142 | r2_typed_collections | `run_tests.ps1` | Compiler | 13 | 0 |  |
| 143 | r2_uxclazz | `run_tests.ps1` |  | 0 | 0 |  |
| 144 | r2_val_radix | `run_tests.ps1` | Compiler | 2 | 0 |  |
| 145 | r2_wstring_each | `run_r2_wstring_each_tests.ps1` | Compiler | 3 | 0 |  |
| 146 | r2_x64_controlflow_array | `run_tests.ps1` | Uxb | 3 | 0 |  |
| 147 | routine_scope | `run_routine_scope_tests.ps1` | Uxb | 4 | 0 | S-167 (BYREF takma ad) + S-168 (rutin yereli/parametresi globali golgeler): dort motorlu karsilastirma task_model kosucusuyla ayni (expected\_engines.txt, te... |
| 148 | runtime | — |  | 0 | 0 |  |
| 149 | s078_sabit_katlama | — |  | 13 | 0 |  |
| 150 | s085_js_genis | — |  | 1 | 0 |  |
| 151 | s227_declared_20261118 | — |  | 1 | 0 |  |
| 152 | s734_snapshot_lifecycle | — |  | 2 | 0 |  |
| 153 | sadd_model | `run_sadd_model_tests.ps1` | Uxb | 9 | 0 | S-076 SADD (string verisinin gercek adresi): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64'te calistirilir; ciktilar expected/<ad>.txt ile ... |
| 154 | step2_ast_contract | — |  | 22 | 0 |  |
| 155 | step3_semantic_type_layout | — |  | 25 | 0 |  |
| 156 | step4 | — |  | 3 | 0 |  |
| 157 | step5 | — |  | 4 | 0 |  |
| 158 | string_lifetime | `run_string_lifetime_tests.ps1` | Uxb | 7 | 0 | S-157: STRING degiskeni / dizi elemani / TYPE ve CLASS alani / yerel donus metni, kendisinden sonraki metin islemlerinde ezilmemeli. Dort motorlu karsilastir... |
| 159 | struct_union_uxcapi | `run_struct_union_uxcapi_smoke.ps1` | Uxb | 2 | 0 |  |
| 160 | submitted_20261028 | — |  | 99 | 6 |  |
| 161 | submitted_20261029 | — |  | 5 | 0 |  |
| 162 | support | `controlled_process.ps1` |  | 0 | 0 | Shared library-test process boundary: isolated working directory, exit code, bounded execution, and complete redirected output. No workspace cleanup. |
| 163 | surface_gaps | `run_surface_gap_tests.ps1` | Uxb | 2 | 0 |  |
| 164 | surum | `run_surum_tests.ps1` | Uxb | 0 | 0 | S-770: surum numarasi tek kaynaktan gelir (YAPAY_ZEKA_KURALLARI.md §6). Denetimler: olumlu: src/common/uxb_version.fbs MAJOR.MINOR.PATCH = UXB_VERSION_TEXT =... |
| 165 | task_legacy_v2 | `run_task_legacy_v2_tests.ps1` | Uxb | 15 | 0 |  |
| 166 | task_model | `run_task_model_tests.ps1` | Uxb | 48 | 0 | S-030 TASK/SPAWN/TASKGROUP modeli: her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64 motorlarinda calistirilir. expected/_engines.txt  : motor ... |
| 167 | task_native | `run_task_native_tests.ps1` | Uxb | 6 | 0 | S-030 Faz 2A: YALNIZ native x64'te anlamli gercek eszamanlilik testleri (AST/MIR senkron referansta bu programlar ya sonsuza kadar doner -- iptal testi -- ya... |
| 168 | task_provider_completion | `run_aggregate_assign_tests.ps1` | Uxb | 188 | 0 |  |
| 169 | task_sync | `run_task_sync_tests.ps1` | Uxb | 28 | 0 | S-146 Model D (otomatik senkron, LOCK, MUTEX, ATOMIC, UNSAFE): her test AST, canonical-MIR, native x64 (bld) ve legacy AST-x64 motorlarinda calistirilir (koş... |
| 170 | taz_suite | — |  | 52 | 0 |  |
| 171 | tests | — |  | 7 | 0 |  |
| 172 | timer_tanimi | `run_timer_tanimi_tests.ps1` | Uxb | 8 | 0 | S-624: TIMER = yerel gece yarisindan beri gecen saniye (F64, kesirli), altı yolun hepsinde AYNI tanim. Her program AST, MIR, native x64 (bld), eski AST-x64, ... |
| 173 | tip_p0_p1_20261118 | `check_generated_guard.ps1` |  | 13 | 1 | Load only the exact production guard definition. Do not run the build script. |
| 174 | tip_p1_integration_20261118 | — |  | 25 | 0 |  |
| 175 | tip_p1_nan_inf | — |  | 1 | 0 |  |
| 176 | tip_p2_parse_20261119 | — |  | 15 | 0 |  |
| 177 | tip_p4_conv_20261121 | — |  | 3 | 0 |  |
| 178 | tip_p4_error_20261121 | — |  | 11 | 0 |  |
| 179 | tip_p5_check_20261121 | — |  | 5 | 0 |  |
| 180 | tip_p6_ad_20261122 | — |  | 19 | 0 |  |
| 181 | tipn_p3_20261119 | — |  | 7 | 0 |  |
| 182 | tmp_retired | — |  | 12 | 0 |  |
| 183 | trace | — |  | 0 | 0 |  |
| 184 | turkce_ad | `run_turkce_ad_tests.ps1` | Uxb | 26 | 0 |  |
| 185 | type_conversion_audit | — |  | 5 | 0 |  |
| 186 | type_conversion_boolean | — |  | 2 | 0 |  |
| 187 | type_conversion_edges | — |  | 5 | 0 |  |
| 188 | typed_task_routines | `run_typed_task_tests.ps1` | Uxb | 21 | 0 | Line endings differ per backend (AST writes CRLF, MIR writes LF) and a trailing newline is not meaningful here.  Compare on normalized text. |
| 189 | uxaimath | — |  | 1 | 0 |  |
| 190 | uxbasic_hamle1_chain_patch | — |  | 0 | 0 |  |
| 191 | uxbasic_hamle2_runtime_chain_patch | — |  | 1 | 0 |  |
| 192 | uxbasic_hamle3_mir_x64_chain_patch | — |  | 0 | 0 |  |
| 193 | uxbasic_hamle4_chain_tests | — |  | 0 | 2 |  |
| 194 | uxclazz_codex1 | — |  | 0 | 0 |  |
| 195 | uxclz | `run_uxclz_host_parity.ps1` | Uxb | 1 | 0 |  |
| 196 | uxcollections | — |  | 1 | 0 |  |
| 197 | uxdataframe | — |  | 1 | 0 |  |
| 198 | uxdataset | — |  | 1 | 0 |  |
| 199 | uxgraph | — |  | 1 | 0 |  |
| 200 | uxllama | — |  | 1 | 0 |  |
| 201 | uxllamax | — |  | 1 | 0 |  |
| 202 | uxmath | — |  | 1 | 0 |  |
| 203 | uxmathcore | — |  | 1 | 0 |  |
| 204 | uxmatrix | — |  | 1 | 0 |  |
| 205 | uxnn | — |  | 1 | 0 |  |
| 206 | uxnn2 | — |  | 1 | 0 |  |
| 207 | uxnn3 | — |  | 1 | 0 |  |
| 208 | uxonnx | — |  | 1 | 0 |  |
| 209 | uxonnx2 | — |  | 1 | 0 |  |
| 210 | uxstats | — |  | 2 | 0 |  |
| 211 | uxstats2 | — |  | 1 | 0 |  |
| 212 | uxtensor | — |  | 1 | 0 |  |
| 213 | v2_design_audit_20261103 | — |  | 30 | 0 |  |
| 214 | v2_design_gaps_20261103 | — |  | 10 | 0 |  |
| 215 | val_taban_oneki | — |  | 3 | 0 |  |
| 216 | validation | `run_validation_tests.ps1` | Uxb | 5 | 0 | tests/validation: validate-all kapisinin "gerekli dogrulama testleri" (validation_required_tests_check.py) icin istedigi dort program + bir olumsuz durum, be... |
| 217 | vscode_extension_smoke | — |  | 2 | 0 |  |
| 218 | wasm | — |  | 2 | 0 |  |
| 219 | wasm_file_provider | — |  | 12 | 0 |  |
| 220 | wasm_memory_s023 | — |  | 1 | 0 |  |
| 221 | wasm_model | `run_wasm_model_tests.ps1` | Uxb | 19 | 0 | WASM/WAT ve JS davranis testleri (S-102: WASM/JS ciktisini GERCEKTEN calistiran guvenilir kosucu). Her program: AST yorumlayici (dil referansi), WASM (uxb wa... |
| 222 | wasm_types | `run_wasm_types_tests.ps1` | Uxb | 24 | 0 |  |
| 223 | web_control_flow | — |  | 3 | 0 |  |
| 224 | x86_emeklilik | `run_x86_emeklilik_tests.ps1` | Uxb | 7 | 0 | S-666 (x86 emeklilik, Asama 3): x86 adi hangi yoldan verilirse verilsin ayni acik emekli iletisi doner. 1) CLI: `x86` fiili, --emit-x86, --target-x86, --targ... |
| 225 | yama1_shell_byte | — |  | 4 | 0 |  |
| 226 | yama2_task_blocks | — |  | 4 | 0 |  |
| 227 | yama3_slot_table | — |  | 3 | 0 |  |
| 228 | yama4_trigger | — |  | 4 | 0 |  |
| 229 | yama5_runtime_tasktable | — |  | 5 | 0 |  |
| 230 | yama6_runtime | — |  | 5 | 0 |  |
| 231 | r2_collection_literals | `run_collection_literal_tests.ps1`, `run_native_tests.ps1`, `run_wasm_tests.ps1` | Uxb | 30 | 5 | R2-A3/D-062/D-063: LIST/DICT/SET literal, typed parameter read/mutation, element copy ve handle-assignment alias AST/MIR/JS/native/WASM pozitifleri; beşinci negatif kapı açık CLONE yüzeyi uygulanana kadar fail-closed kalır. |
