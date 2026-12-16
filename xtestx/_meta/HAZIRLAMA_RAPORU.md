# xtestx hazırlama raporu

## Role göre dosya sayıları

| Rol | Sayı |
|---|---:|
| active_test | 239 |
| asset_support | 8 |
| duplicate | 484 |
| harness | 13 |
| ignored | 17 |
| include_support | 9 |
| mirror_duplicate | 720 |
| retired_candidate | 12 |
| tool_legacy | 18 |

## Aktif test polaritesi

| Polarite | Sayı |
|---|---:|
| negative | 61 |
| positive | 178 |

## Aktif suite dağılımı

| Suite | Sayı |
|---|---:|
| negative/general | 16 |
| negative/preprocessor | 11 |
| negative/runtime | 2 |
| negative/semantic | 24 |
| negative/syntax | 5 |
| negative/target_gate | 3 |
| positive/00_smoke_core | 14 |
| positive/01_control_flow | 21 |
| positive/02_data_structures | 11 |
| positive/03_type_memory_pointer | 22 |
| positive/04_oop_magic | 48 |
| positive/05_functions_recursion | 8 |
| positive/06_namespace_module_alias | 2 |
| positive/07_include_import | 6 |
| positive/08_event_thread_pipe | 8 |
| positive/09_file_io | 2 |
| positive/10_numeric_big_extfp | 10 |
| positive/11_ffi_external_routes | 1 |
| positive/12_browser_wasm_js | 10 |
| positive/13_preprocessor_meta | 1 |
| positive/99_misc | 14 |

## Sonraki güvenli adımlar

1. `python xtestx\_runners\run_xtestx_source_tests.py --root . --tests xtestx` ile yeni suite'i çalıştır.
2. Raporları `reports/xtestx/` altında incele.
3. Memnunsan eski `tests` klasörünü zaman damgalı zip yapıp `retired/` altına taşı.
4. `xtestx` klasörünü `tests` olarak yeniden adlandır.
