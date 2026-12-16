# UXBc `_work/projects/default/runs` Derin İçerik Analizi


Bu rapor, yüklenen `runsornek.zip` içindeki run çıktıları ve `UXBc_Cleaninventory.zip` içindeki dosya envanteri üzerinden üretildi.


## 1. Özet


- Örnek run klasörü sayısı: **58**

- `differential_report.json` bulunan run sayısı: **57**

- Raporu eksik run sayısı: **1**

- Benzersiz test dosyası sayısı: **30**

- AST/MIR çıktı uyuşmazlığı olan run sayısı: **14**



## 2. Katman durum pivotu


| layer | status | count | rate |
| --- | --- | --- | --- |
| ast | FAIL | 2 | 0.034 |
| ast | NO_REPORT | 1 | 0.017 |
| ast | PASS | 55 | 0.948 |
| mir | FAIL | 6 | 0.103 |
| mir | NO_REPORT | 1 | 0.017 |
| mir | PASS | 51 | 0.879 |
| x64_ast | FAIL | 5 | 0.086 |
| x64_ast | NO_REPORT | 1 | 0.017 |
| x64_ast | PASS | 52 | 0.897 |
| mir_x64 | FAIL | 2 | 0.034 |
| mir_x64 | NO_REPORT | 1 | 0.017 |
| mir_x64 | PASS | 19 | 0.328 |
| mir_x64 | TOOLCHAIN_OR_FILE_MISSING | 36 | 0.621 |



## 3. Kırılan katman özeti


| broken_layer | run_count | unique_test_count | top_features | sample_tests | sample_cause |
| --- | --- | --- | --- | --- | --- |
| MIR_X64_CODEGEN | 19 | 8 | basic_print_dim:19;boolean_compare:19;float_f64_int:19;ffi_call_dll_api:13;control_if_select:11;loop_for_do:8;array_r... | 16_uxb_ffi_preprocess_inline__dup1.bas;16_uxb_ffi_preprocess_inline_ilk__dup1.bas;18__dup1.bas;19__dup1.bas;20__dup1.... | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DLL' not present in lexer... |
| PASS_ALL_OBSERVED | 19 | 12 | basic_print_dim:19;boolean_compare:19;float_f64_int:19;control_if_select:12;loop_for_do:7;assert_error_guard:3;each_l... | 17__dup1.bas;21_matrix_flow_if_select_exitif__dup1.bas;22_matrix_loops_for_do__dup1.bas;23_matrix_each_loops__dup1.ba... |  |
| INTERPRETER_SEMANTIC_MISMATCH | 10 | 4 | basic_print_dim:10;boolean_compare:10;float_f64_int:10;string_len:5;loop_for_do:5;class_interface:3;control_if_select... | 1__dup1.bas;28_matrix_class_interface__dup1.bas;30_matrix_intrinsics_math_time_random__dup1.bas;31_uxb_windows_kernel... | AST ve MIR interpreter PASS ama çıktı farklı |
| MIR_INTERPRETER | 4 | 2 | basic_print_dim:4;boolean_compare:4;float_f64_int:4;memory_intrinsics:2;type_offset:2;control_if_select:2;loop_for_do... | 15_uxb_memory_intrinsics__dup1.bas;16__dup1.bas | MIR: CALL arguman cozumlene medi fn=VARPTR raw=root |
| X64_AST_CODEGEN | 3 | 1 | basic_print_dim:3;boolean_compare:3;ffi_call_dll_api:3;float_f64_int:3;windows_kernel:3 | 17_uxb_api_call_probe__dup1.bas | returncode=3221225477 |
| SOURCE_LOAD | 2 | 2 | assert_error_guard:2;basic_print_dim:2;boolean_compare:2;control_if_select:2;float_f64_int:2;math_intrinsics:2;memory... | run_call_dll_alias_exec_ast__dup1.bas;run_input_exec_ast__dup1.bas | test_harness_file_requires_extract_src |
| RUNNER_REPORT_MISSING | 1 | 1 | basic_print_dim:1;float_f64_int:1 | mir_x64_input_print.bas | reports/differential_report.json yok |



## 4. Test bazlı karar özeti


| source | run_count | category | features | ast_pass | mir_pass | x64_ast_pass | mir_x64_pass | ast_mir_equal_false | broken_layers | sample_cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15_uxb_memory_intrinsics__dup1.bas | 2 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;float_f64_int;memory_intrinsics;type_offset | 2 | 0 | 2 | 0 | 2 | MIR_INTERPRETER:2 | MIR: CALL arguman cozumlene medi fn=VARPTR raw=root |
| 16__dup1.bas | 2 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do;time_random | 2 | 0 | 2 | 0 | 2 | MIR_INTERPRETER:2 | WARN: [WARN][MIR_INTERPRETER] UXB_MIR_INTERPRETER_FAILED: MIR: İkili işlem operand tipleri uyumsuz; ERROR: MIR interp... |
| 16_uxb_ffi_preprocess_inline__dup1.bas | 2 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | array_redim;basic_print_dim;boolean_compare;control_if_select;ffi_call_dll_api;float_f64_int;loop_for_do;preprocess_m... | 2 | 2 | 2 | 0 | 0 | MIR_X64_CODEGEN:2 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DLL' not present in lexer... |
| 16_uxb_ffi_preprocess_inline_ilk__dup1.bas | 3 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | array_redim;basic_print_dim;boolean_compare;control_if_select;ffi_call_dll_api;float_f64_int;loop_for_do;preprocess_m... | 3 | 3 | 3 | 0 | 0 | MIR_X64_CODEGEN:3 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DLL' not present in lexer... |
| 17__dup1.bas | 3 | DEVAMLI_CALISAN | assert_error_guard;basic_print_dim;boolean_compare;control_if_select;float_f64_int | 3 | 3 | 3 | 3 | 0 | PASS_ALL_OBSERVED:3 |  |
| 17_uxb_api_call_probe__dup1.bas | 3 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;ffi_call_dll_api;float_f64_int;windows_kernel | 3 | 3 | 0 | 0 | 0 | X64_AST_CODEGEN:3 | returncode=3221225477 |
| 18__dup1.bas | 3 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;dict_collection;ffi_call_dll_api;float_f64_int | 3 | 3 | 3 | 0 | 0 | MIR_X64_CODEGEN:3 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DICT_NEW' not present in ... |
| 19__dup1.bas | 3 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;control_if_select;float_f64_int;function_recursion;loop_for_do;type_offset | 3 | 3 | 3 | 0 | 0 | MIR_X64_CODEGEN:3 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DOGRULA' not present in l... |
| 1__dup1.bas | 5 | CALISIYOR_AMA_SONUC_TUTARSIZ | basic_print_dim;boolean_compare;float_f64_int;string_len | 5 | 5 | 5 | 0 | 5 | INTERPRETER_SEMANTIC_MISMATCH:5 | AST ve MIR interpreter PASS ama çıktı farklı |
| 20__dup1.bas | 3 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;control_if_select;ffi_call_dll_api;float_f64_int;function_recursion | 3 | 3 | 3 | 0 | 0 | MIR_X64_CODEGEN:3 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DUGUMYAZ' not present in ... |
| 21_matrix_flow_if_select_exitif__dup1.bas | 3 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;control_if_select;float_f64_int | 3 | 3 | 3 | 3 | 0 | PASS_ALL_OBSERVED:3 |  |
| 22_matrix_loops_for_do__dup1.bas | 2 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do | 2 | 2 | 2 | 2 | 0 | PASS_ALL_OBSERVED:2 |  |
| 23_matrix_each_loops__dup1.bas | 2 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;each_loop;float_f64_int;loop_for_do | 2 | 2 | 2 | 2 | 0 | PASS_ALL_OBSERVED:2 |  |
| 24_matrix_dim_redim__dup1.bas | 2 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | array_redim;basic_print_dim;boolean_compare;float_f64_int | 2 | 2 | 2 | 0 | 0 | MIR_X64_CODEGEN:2 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode REDIM is recognized but not implemente... |
| 25_matrix_deftype_setstringsize__dup1.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;float_f64_int;string_len;type_offset | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| 26_matrix_memory_intrinsics__dup1.bas | 1 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;float_f64_int;memory_intrinsics | 1 | 1 | 1 | 0 | 0 | MIR_X64_CODEGEN:1 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: CALL target recognized but native call loweri... |
| 27_matrix_namespace_module_main_alias__dup1.bas | 2 | MIR_X64_CALISMIYOR_YA_DA_DIAGNOSTIC | basic_print_dim;boolean_compare;ffi_call_dll_api;float_f64_int;namespace_module_alias;windows_kernel | 2 | 2 | 2 | 0 | 0 | MIR_X64_CODEGEN:2 | WARN: [WARN][MIR_X64_CODEGEN] UXB_MIR_X64_EMIT_FAILED: MIR x64 emitter: opcode CALL target 'DLL' not present in lexer... |
| 28_matrix_class_interface__dup1.bas | 3 | CALISIYOR_AMA_SONUC_TUTARSIZ | basic_print_dim;boolean_compare;class_interface;control_if_select;float_f64_int;function_recursion;loop_for_do | 3 | 3 | 3 | 0 | 3 | INTERPRETER_SEMANTIC_MISMATCH:3 | AST ve MIR interpreter PASS ama çıktı farklı |
| 29_matrix_preprocess_if_define__dup1.bas | 2 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;control_if_select;float_f64_int;preprocess_meta | 2 | 2 | 2 | 2 | 0 | PASS_ALL_OBSERVED:2 |  |
| 2__dup1.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;float_f64_int | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| 30_matrix_intrinsics_math_time_random__dup1.bas | 1 | CALISIYOR_AMA_SONUC_TUTARSIZ | basic_print_dim;boolean_compare;float_f64_int;loop_for_do;math_intrinsics;time_random | 1 | 1 | 1 | 0 | 1 | INTERPRETER_SEMANTIC_MISMATCH:1 | AST ve MIR interpreter PASS ama çıktı farklı |
| 31_uxb_windows_kernel_sleep_tick__dup1.bas | 1 | CALISIYOR_AMA_SONUC_TUTARSIZ | basic_print_dim;boolean_compare;ffi_call_dll_api;float_f64_int;loop_for_do;windows_kernel | 1 | 1 | 1 | 0 | 1 | INTERPRETER_SEMANTIC_MISMATCH:1 | AST ve MIR interpreter PASS ama çıktı farklı |
| mir_x64_control_select_for.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| mir_x64_dim_arith_print.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;float_f64_int | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| mir_x64_field_synthetic.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;float_f64_int;type_offset | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| mir_x64_for_next_logic.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;float_f64_int;loop_for_do;math_intrinsics | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| mir_x64_if_loop_logic.bas | 1 | DEVAMLI_CALISAN | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do;math_intrinsics | 1 | 1 | 1 | 1 | 0 | PASS_ALL_OBSERVED:1 |  |
| mir_x64_input_print.bas | 1 | HIC_CALISMAYAN_AST | basic_print_dim;float_f64_int | 0 | 0 | 0 | 0 | 0 | RUNNER_REPORT_MISSING:1 | reports/differential_report.json yok |
| run_call_dll_alias_exec_ast__dup1.bas | 1 | HIC_CALISMAYAN_AST | assert_error_guard;basic_print_dim;boolean_compare;control_if_select;ffi_call_dll_api;float_f64_int;function_recursio... | 0 | 0 | 0 | 0 | 0 | SOURCE_LOAD:1 | test_harness_file_requires_extract_src |
| run_input_exec_ast__dup1.bas | 1 | HIC_CALISMAYAN_AST | assert_error_guard;basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do;math_intrinsics;memory... | 0 | 0 | 0 | 0 | 0 | SOURCE_LOAD:1 | test_harness_file_requires_extract_src |



## 5. Özellik/komut ailesi özeti


| feature | run_count | unique_test_count | category | ast_pass_rate | mir_pass_rate | x64_ast_pass_rate | mir_x64_pass_rate | ast_mir_mismatch_count | top_broken_layers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| array_redim | 7 | 3 | MIR_X64_YOK_DIAGNOSTIC | 1.0 | 1.0 | 1.0 | 0.0 | 0 | MIR_X64_CODEGEN:7 |
| assert_error_guard | 5 | 3 | KISMEN_CALISAN | 0.6 | 0.6 | 0.6 | 0.6 | 0 | PASS_ALL_OBSERVED:3;SOURCE_LOAD:2 |
| basic_print_dim | 58 | 30 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.948 | 0.879 | 0.897 | 0.328 | 14 | MIR_X64_CODEGEN:19;PASS_ALL_OBSERVED:19;INTERPRETER_SEMANTIC_MISMATCH:10;MIR_INTERPRETER:4;X64_AST_CODEGEN:3 |
| boolean_compare | 57 | 29 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.965 | 0.895 | 0.912 | 0.333 | 14 | MIR_X64_CODEGEN:19;PASS_ALL_OBSERVED:19;INTERPRETER_SEMANTIC_MISMATCH:10;MIR_INTERPRETER:4;X64_AST_CODEGEN:3 |
| class_interface | 3 | 1 | CALISIYOR_AMA_SONUC_TUTARSIZ | 1.0 | 1.0 | 1.0 | 0.0 | 3 | INTERPRETER_SEMANTIC_MISMATCH:3 |
| control_if_select | 30 | 14 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.933 | 0.867 | 0.933 | 0.4 | 5 | PASS_ALL_OBSERVED:12;MIR_X64_CODEGEN:11;INTERPRETER_SEMANTIC_MISMATCH:3;MIR_INTERPRETER:2;SOURCE_LOAD:2 |
| dict_collection | 3 | 1 | MIR_X64_YOK_DIAGNOSTIC | 1.0 | 1.0 | 1.0 | 0.0 | 0 | MIR_X64_CODEGEN:3 |
| each_loop | 2 | 1 | DEVAMLI_CALISAN_TUM_KATMAN | 1.0 | 1.0 | 1.0 | 1.0 | 0 | PASS_ALL_OBSERVED:2 |
| ffi_call_dll_api | 18 | 8 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.944 | 0.944 | 0.778 | 0.0 | 1 | MIR_X64_CODEGEN:13;X64_AST_CODEGEN:3;INTERPRETER_SEMANTIC_MISMATCH:1;SOURCE_LOAD:1 |
| float_f64_int | 58 | 30 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.948 | 0.879 | 0.897 | 0.328 | 14 | MIR_X64_CODEGEN:19;PASS_ALL_OBSERVED:19;INTERPRETER_SEMANTIC_MISMATCH:10;MIR_INTERPRETER:4;X64_AST_CODEGEN:3 |
| function_recursion | 10 | 4 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.9 | 0.9 | 0.9 | 0.0 | 3 | MIR_X64_CODEGEN:6;INTERPRETER_SEMANTIC_MISMATCH:3;SOURCE_LOAD:1 |
| loop_for_do | 23 | 13 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.957 | 0.87 | 0.957 | 0.304 | 7 | MIR_X64_CODEGEN:8;PASS_ALL_OBSERVED:7;INTERPRETER_SEMANTIC_MISMATCH:5;MIR_INTERPRETER:2;SOURCE_LOAD:1 |
| math_intrinsics | 5 | 5 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.6 | 0.6 | 0.6 | 0.4 | 1 | PASS_ALL_OBSERVED:2;SOURCE_LOAD:2;INTERPRETER_SEMANTIC_MISMATCH:1 |
| memory_intrinsics | 5 | 4 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.6 | 0.2 | 0.6 | 0.0 | 2 | MIR_INTERPRETER:2;SOURCE_LOAD:2;MIR_X64_CODEGEN:1 |
| namespace_module_alias | 3 | 2 | MIR_X64_YOK_DIAGNOSTIC | 0.667 | 0.667 | 0.667 | 0.0 | 0 | MIR_X64_CODEGEN:2;SOURCE_LOAD:1 |
| preprocess_meta | 7 | 3 | KISMEN_CALISAN | 1.0 | 1.0 | 1.0 | 0.286 | 0 | MIR_X64_CODEGEN:5;PASS_ALL_OBSERVED:2 |
| string_len | 6 | 2 | CALISIYOR_AMA_SONUC_TUTARSIZ | 1.0 | 1.0 | 1.0 | 0.167 | 5 | INTERPRETER_SEMANTIC_MISMATCH:5;PASS_ALL_OBSERVED:1 |
| test_harness_input | 2 | 2 | HIC_CALISMIYOR_AST | 0.0 | 0.0 | 0.0 | 0.0 | 0 | SOURCE_LOAD:2 |
| time_random | 4 | 3 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.75 | 0.25 | 0.75 | 0.0 | 3 | MIR_INTERPRETER:2;INTERPRETER_SEMANTIC_MISMATCH:1;SOURCE_LOAD:1 |
| type_offset | 7 | 4 | CALISIYOR_AMA_SONUC_TUTARSIZ | 1.0 | 0.714 | 1.0 | 0.286 | 2 | MIR_X64_CODEGEN:3;MIR_INTERPRETER:2;PASS_ALL_OBSERVED:2 |
| windows_kernel | 12 | 6 | CALISIYOR_AMA_SONUC_TUTARSIZ | 0.917 | 0.917 | 0.667 | 0.0 | 1 | MIR_X64_CODEGEN:7;X64_AST_CODEGEN:3;INTERPRETER_SEMANTIC_MISMATCH:1;SOURCE_LOAD:1 |



## 6. AST-MIR çıktı uyuşmazlıkları


| source | run_id | features | ast_output | mir_output | suspected_issue |
| --- | --- | --- | --- | --- | --- |
| 1__dup1.bas | 20260525_123534 | basic_print_dim;boolean_compare;float_f64_int;string_len | 42\n1\n3\n-1\n314 | 42\n12\n3\n-1\n314 | LEN/string semantics mismatch; MIR likely correct length |
| 1__dup1.bas | 20260525_131501 | basic_print_dim;boolean_compare;float_f64_int;string_len | 42\n1\n3\n-1\n314 | 42\n12\n3\n-1\n314 | LEN/string semantics mismatch; MIR likely correct length |
| 1__dup1.bas | 20260525_151832 | basic_print_dim;boolean_compare;float_f64_int;string_len | 42\n1\n3\n-1\n314 | 42\n12\n3\n-1\n314 | LEN/string semantics mismatch; MIR likely correct length |
| 15_uxb_memory_intrinsics__dup1.bas | 20260525_170035 | basic_print_dim;boolean_compare;float_f64_int;memory_intrinsics;type_offset | a,b,c=81924660305419896\nu,v=13398287454020\nptrs=41167093557879797904201305208864 |  | memory intrinsic MIR failure/mismatch |
| 16__dup1.bas | 20260525_170037 | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do;time_random | 1071252\n1071297\n1860818303\n1 |  | time/random/math intrinsic semantic mismatch |
| 1__dup1.bas | 20260525_170104 | basic_print_dim;boolean_compare;float_f64_int;string_len | 42\n1\n3\n-1\n314 | 42\n12\n3\n-1\n314 | LEN/string semantics mismatch; MIR likely correct length |
| 28_matrix_class_interface__dup1.bas | 20260525_171055 | basic_print_dim;boolean_compare;class_interface;control_if_select;float_f64_int;function_recursion;loop_for_do | 42 | 11 | CLASS/interface method dispatch mismatch |
| 28_matrix_class_interface__dup1.bas | 20260525_172930 | basic_print_dim;boolean_compare;class_interface;control_if_select;float_f64_int;function_recursion;loop_for_do | 42 | 11 | CLASS/interface method dispatch mismatch |
| 28_matrix_class_interface__dup1.bas | 20260525_172937 | basic_print_dim;boolean_compare;class_interface;control_if_select;float_f64_int;function_recursion;loop_for_do | 42 | 11 | CLASS/interface method dispatch mismatch |
| 30_matrix_intrinsics_math_time_random__dup1.bas | 20260525_172940 | basic_print_dim;boolean_compare;float_f64_int;loop_for_do;math_intrinsics;time_random | 5\n9\n-1\n4\n0\n1\n0\n1\n3\n0\n1132524799\n1072995 | 5\n9\n-1\n4\n0\n1\n0\n0.7853981633974483\n2.718281828459045\n0\n0.5273729779291898\n1072995.6762341 | time/random/math intrinsic semantic mismatch |
| 31_uxb_windows_kernel_sleep_tick__dup1.bas | 20260525_172942 | basic_print_dim;boolean_compare;ffi_call_dll_api;float_f64_int;loop_for_do;windows_kernel | delta:\n31\ntick:\n1073003734 | delta:\n31\ntick:\n1073004687 | time/random/math intrinsic semantic mismatch |
| 15_uxb_memory_intrinsics__dup1.bas | 20260525_195146 | basic_print_dim;boolean_compare;float_f64_int;memory_intrinsics;type_offset | a,b,c=81924660305419896\nu,v=13398287454020\nptrs=41167093557879797904201305208864 |  | memory intrinsic MIR failure/mismatch |
| 16__dup1.bas | 20260525_195149 | basic_print_dim;boolean_compare;control_if_select;float_f64_int;loop_for_do;time_random | 1081525\n1081570\n1860818303\n1 |  | time/random/math intrinsic semantic mismatch |
| 1__dup1.bas | 20260525_195227 | basic_print_dim;boolean_compare;float_f64_int;string_len | 42\n1\n3\n-1\n314 | 42\n12\n3\n-1\n314 | LEN/string semantics mismatch; MIR likely correct length |



## 7. Dosya/envanter özeti


- Envanterde görülen dosya kayıt sayısı: **23372**

- Envanter toplam boyutu: **2.952 GB**

- Envanterde `_work/projects/default/runs` toplamı: **69.525 MB**



### En büyük dosyalar


| size_mb | path |
| --- | --- |
| 375.566 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\archive\onnxruntime-win-x64-1.26.0\lib\onnxruntime.pdb |
| 375.566 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\lib\onnxruntime.pdb |
| 302.756 | UXBc\uxb\uxbx.zip |
| 294.698 | UXBc\UXBc.zip |
| 273.207 | UXBc\uxb\dist\runtime_ext\deps\uxonnx2\download\onnxruntime-win-x64-1.18.1\lib\onnxruntime.pdb |
| 267.578 | UXBc(yeni5).zip |
| 191.231 | UXBc\uxb\dist.zip |
| 136.645 | UXBc(yeni4).zip |
| 72.17 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\archive\onnxruntime-win-x64-1.26.0.zip |
| 51.836 | UXBc\uxb\dist\runtime_ext\deps\uxonnx2\download\onnxruntime-win-x64-1.18.1.zip |
| 50.876 | uxb(2).zip |
| 46.405 | uxb.zip |
| 35.572 | UXBc\uxb\dist\runtime_ext\deps\uxdataframe\downloads\extract\duckdb.exe |
| 22.374 | UXBc\tools\FreeBASIC-1.10.1-win64\bin\libexec\gcc\x86_64-w64-mingw32\9.3.0\cc1.exe |
| 22.183 | UXBc\tools\FreeBASIC-1.10.1-win64\bin\libexec\gcc\i686-w64-mingw32\9.3.0\cc1.exe |
| 14.208 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\onnxruntime.dll |
| 14.208 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\archive\onnxruntime-win-x64-1.26.0\lib\onnxruntime.dll |
| 14.208 | UXBc\uxb\dist\runtime_ext\deps\uxonnx\lib\onnxruntime.dll |
| 12.49 | UXBc\uxb\dist\runtime_ext\deps\uxdataframe\downloads\duckdb_cli-windows-amd64.zip |
| 10.266 | UXBc\uxb\dist\runtime_ext\deps\uxonnx2\onnxruntime.dll |
| 10.266 | UXBc\uxb\dist\runtime_ext\deps\uxonnx2\download\onnxruntime-win-x64-1.18.1\lib\onnxruntime.dll |
| 8.13 | UXBc\tools\FreeBASIC-1.10.1-win64\lib\win64\libgcc.a |
| 6.721 | UXBc\tools\FreeBASIC-1.10.1-win64\lib\win64\libstdc++.a |
| 6.657 | UXBc\tools\FreeBASIC-1.10.1-win64\lib\win32\libgcc.a |
| 4.478 | UXBc(yeni3).zip |



### En büyük uzantı grupları


| extension | count | total_mb |
| --- | --- | --- |
| .zip | 91 | 1456.798 |
| .pdb | 6 | 1025.508 |
| .a | 1290 | 174.01 |
| .exe | 43 | 142.177 |
| .dll | 38 | 78.524 |
| .json | 6998 | 48.574 |
| .bi | 1589 | 27.469 |
| .nasm | 756 | 15.132 |
| .fbs | 944 | 13.693 |
| .log | 3575 | 13.442 |
| .bas | 4014 | 5.789 |
| .obj | 5 | 5.255 |
| .csv | 811 | 3.661 |
| .h | 89 | 3.427 |
| .txt | 1191 | 2.906 |
| .md | 1083 | 2.735 |
| .py | 126 | 0.774 |
| .tga | 13 | 0.529 |
| .bmp | 31 | 0.521 |
| .raw | 3 | 0.344 |
| .c | 79 | 0.335 |
| .ps1 | 33 | 0.244 |
| .bat | 348 | 0.185 |
| .js | 19 | 0.18 |
| .o | 12 | 0.173 |



## 8. Ana teknik sonuçlar


1. `_work/projects/default/runs` yapısı doğru yöne gitmiş: her run içinde AST interpreter, MIR interpreter, x64 AST ASM, MIR x64 ASM, JSON, log, diagnostic ve report ayrımı var. Bu yapı korunmalı.
2. Örneklerde AST interpreter çoğunlukla çalışıyor; MIR interpreter memory intrinsic ve time/random gibi alanlarda kırılıyor veya AST ile farklı sonuç veriyor.
3. `1__dup1.bas` testinde AST `LEN("UXBasic Test")` için `1`, MIR `12` üretiyor. Bu büyük ihtimalle AST string LEN semantik hatasıdır; MIR sonucu daha makul.
4. `28_matrix_class_interface__dup1.bas` testinde AST `42`, MIR `11` üretiyor. CLASS/interface veya method dispatch semantiği AST ve MIR arasında aynı değil.
5. `15_uxb_memory_intrinsics__dup1.bas` testlerinde MIR interpreter `VARPTR root` argüman çözümlemesinde kırılıyor. Aynı testin AST tarafı çalışıyor.
6. `17_uxb_api_call_probe__dup1.bas` testinde AST/MIR interpreter çalışıyor; x64 AST codegen process crash kodu `3221225477` ile düşüyor; MIR x64 ise `CALL target API` lowering desteklenmediği için diagnostic veriyor.
7. MIR x64 tarafındaki birçok `TOOLCHAIN_OR_FILE_MISSING` sınıflandırması gerçekte salt toolchain değil; log içinde `MIR x64 emitter: ... pending/not present` var. Runner sınıflandırması iyileştirilmeli.
8. `run_input_exec_ast__dup1.bas` ve `run_call_dll_alias_exec_ast__dup1.bas` testleri gerçek kaynak değil, test harness gibi algılanmış; bunlar `--extract-src` akışına alınmalı veya test manifestinde farklı kategoriye konmalı.
9. Envanterde asıl disk şişmesi `_work/runs` değil; `.pdb`, `.zip`, dependency archive ve `dist/runtime_ext/deps` altındaki ONNX/DuckDB gibi paketlerdir.



## 9. Önerilen düzeltme sırası


1. Runner sınıflandırmasını düzelt: logda `MIR x64 emitter` varsa `TOOLCHAIN_OR_FILE_MISSING` yerine `MIR_X64_CODEGEN_PENDING/DIAGNOSTIC` yaz.
2. `LEN` AST semantiğini düzelt veya AST/MIR ortak string runtime semantiğine bağla.
3. MIR interpreter’da `VARPTR`, `PEEK/POKE`, `MEMCOPY/MEMFILL` argüman çözümlemesini tamamla.
4. CLASS/interface AST-MIR semantik farkını çöz: method dispatch, field/default value ve interface mapping aynı sonuç vermeli.
5. FFI/API testlerini üçe ayır: interpreter-report-only, AST x64 native, MIR x64 native. API target `API`/`DLL` keywordleri MIR call target olarak yanlış normalize edilmemeli.
6. Test harness dosyalarını normal program gibi koşma; `--extract-src` veya ayrı `HARNESS_TEST` kategorisine al.
7. `_work/projects/default/runs` için periyodik özet üreten bu analiz aracını `uxb/tools` altına koy.