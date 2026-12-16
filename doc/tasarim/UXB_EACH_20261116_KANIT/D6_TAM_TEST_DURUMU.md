# D6 tam test — canlı durum

Son tamamlanan paket zamanı: 2026-11-17T07:21:28.8371857+03:00.

**Tamamlandı ve kimlik denetimi geçti; çıkış kodu0: 72/72 paket; 4707/4707 kontrol başarılı.**

Bu kontroller geçerli programların beklenen çıktısını ve geçersiz programların doğru reddedilmesini birlikte kapsar; toplam özellik sayısı değildir. S-030 ve S-135 kapanmadı.

Aday SHA256: d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d. D6 EXE/runtime/test dosyaları ve tarihli kaynak snapshot sabit. Çalışma ağacında sonraki tanı düzeltmesi ayrı hazırlanıyor; bu koşu o yeni kodu ölçmez.

| Tamamlanan paket | Geçen / toplam | Sonuç |
|---|---:|---|
| compiler_consolidation | 268 / 268 | GECTI |
| numeric_model | 20 / 20 | GECTI |
| library_type_contract | 45 / 45 | GECTI |
| libtype_target_gate | 8 / 8 | GECTI |
| abi_model | 23 / 23 | GECTI |
| memoryref_model | 16 / 16 | GECTI |
| memory_model | 28 / 28 | GECTI |
| array_params | 67 / 67 | GECTI |
| sadd_model | 36 / 36 | GECTI |
| language_guards | 108 / 108 | GECTI |
| oop_parity | 780 / 780 | GECTI |
| oop_remaining | 72 / 72 | GECTI |
| oop_class_arrays | 72 / 72 | GECTI |
| wasm_types | 138 / 138 | GECTI |
| task_legacy_v2 | 54 / 54 | GECTI |
| task_aggregate_assign | 70 / 70 | GECTI |
| task_lvalue_sync | 86 / 86 | GECTI |
| task_argument_sync | 206 / 206 | GECTI |
| task_scalar_sync | 28 / 28 | GECTI |
| task_loader_contract | 24 / 24 | GECTI |
| native_nul | 36 / 36 | GECTI |
| task_nul | 3 / 3 | GECTI |
| print_zones | 24 / 24 | GECTI |
| console_cursor | 41 / 41 | GECTI |
| oop_redim | 114 / 114 | GECTI |
| oop_multidim | 78 / 78 | GECTI |
| declare_siki | 176 / 176 | GECTI |
| dosya_tutamaci | 86 / 86 | GECTI |
| turkce_ad | 150 / 150 | GECTI |
| array_bounds | 34 / 34 | GECTI |
| iterators | 44 / 44 | GECTI |
| typed_task | 33 / 33 | GECTI |
| task_model | 192 / 192 | GECTI |
| program_end | 12 / 12 | GECTI |
| string_lifetime | 21 / 21 | GECTI |
| record_return_gate | 12 / 12 | GECTI |
| task_native | 54 / 54 | GECTI |
| task_sync | 112 / 112 | GECTI |
| routine_scope | 16 / 16 | GECTI |
| exceptions_cross | 20 / 20 | GECTI |
| uxgsl | 32 / 32 | GECTI |
| uxraylib | 12 / 12 | GECTI |
| uxsdl3 | 32 / 32 | GECTI |
| const_scope | 10 / 10 | GECTI |
| float_text | 14 / 14 | GECTI |
| wasm_model | 57 / 57 | GECTI |
| cli_flags | 59 / 59 | GECTI |
| output_isolation | 52 / 52 | GECTI |
| preprocessor_unified | 40 / 40 | GECTI |
| web_report_evidence | 6 / 6 | GECTI |
| cli_mir_semantic | 12 / 12 | GECTI |
| diagnostics | 15 / 15 | GECTI |
| const_write | 35 / 35 | GECTI |
| union_overlay | 6 / 6 | GECTI |
| magic_bitwise | 8 / 8 | GECTI |
| js_exceptions | 4 / 4 | GECTI |
| dll_type_list | 5 / 5 | GECTI |
| f32_parity | 4 / 4 | GECTI |
| s480_ast_regressions | 8 / 8 | GECTI |
| s502_f32_array_direct | 5 / 5 | GECTI |
| s503_f32_storage | 5 / 5 | GECTI |
| s505_unary_comparison | 7 / 7 | GECTI |
| s506_float_to_integer | 5 / 5 | GECTI |
| s508_fix_type | 5 / 5 | GECTI |
| s510_mir_f32_rounding | 5 / 5 | GECTI |
| s459_mixed_numeric_string | 29 / 29 | GECTI |
| s464_interpreter_compare | 3 / 3 | GECTI |
| s500_libtype_diagnostics | 3 / 3 | GECTI |
| s219_rotate_width | 6 / 6 | GECTI |
| kv_kapanis | 649 / 649 | GECTI |
| preprocessor_effects | 133 / 133 | GECTI |
| x86_emeklilik | 34 / 34 | GECTI |

Ham ilerleme: TAM_MODEL_D6ACF1_20261117.md.progress.json; paket günlükleri: TAM_MODEL_D6ACF1_20261117.md.logs/. Koşucu son raporu bütün paketler bittikten sonra TAM_MODEL_D6ACF1_20261117.md dosyasına yazar.

Ayrı odak sonuçları: yeni kökler51/51; geniş olumlu örnekler122/129 (önceden bilinen7 LIST/DICT ve geniş tamsayı web açığı sürüyor); ret sidecar eşitliği78/78. Terminal tanı katmanında36/78 yanlış sınıflandırma ve66 semantik tanıda konum eksikliği açık; full72 sonucundan ayrı değerlendirilir.

Son kapsam: yalnız tam72 ve kanıtların korunması. RAG bekçisi idle durumda durduruldu. Yeni indeks/model/eğitim hazırlığı yok; önceki veri hazırlığı model eğitimi değildir.

Son doğrulama:19/19 kimlik eşleşmesi,72/72 günlük dosyası, beklenmeyen kaynak farkı0. Sonradan değişen7 tanı kaynağı D6 ölçümüne dahil değildir. Kanıt: TAM_MODEL_D6ACF1_BITIS_DOGRULAMA.json ve TAM_MODEL_D6ACF1_BITIS_SUREC.json.
