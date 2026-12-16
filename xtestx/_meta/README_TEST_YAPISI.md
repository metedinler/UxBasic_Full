# xtestx temiz uXBasic test altyapısı

Bu klasör `prepare_uxb_xtestx.py` tarafından üretildi.

## Ana kararlar

- `.bas` ve `.uxb` dosyaları yalnızca gerçek uXBasic kaynak testi ise aktif suite'e alınır.
- `.uxbh`, `.uxmh`, `.inc`, `.bi` header dosyaları standalone test yapılmaz; destek/include dosyasıdır.
- `harness`, `manual_probe`, `#include once ../../src/...`, `run_x64_*`, `run_x86_*`, `codex_*` gibi iç derleyici harness dosyaları `_harness/` veya `_retired_candidates/` altına ayrılır.
- `enum_tests/` tekrar ağaç olduğu için aktif teste alınmaz.
- `__dup1` ve hash kopyaları aktif teste alınmaz.
- Negatif testlerde bütün fazların düşmesi beklenmez; hata hangi faza aitse manifestte o faz yazılır.

## Sayılar

```json
{
  "roles": {
    "harness": 13,
    "active_test": 239,
    "include_support": 9,
    "duplicate": 484,
    "ignored": 17,
    "asset_support": 8,
    "tool_legacy": 18,
    "mirror_duplicate": 720,
    "retired_candidate": 12
  },
  "active_by_suite": {
    "positive/99_misc": 14,
    "positive/04_oop_magic": 48,
    "positive/01_control_flow": 21,
    "negative/syntax": 5,
    "negative/preprocessor": 11,
    "positive/07_include_import": 6,
    "positive/13_preprocessor_meta": 1,
    "negative/general": 16,
    "negative/semantic": 24,
    "positive/03_type_memory_pointer": 22,
    "positive/00_smoke_core": 14,
    "negative/runtime": 2,
    "positive/10_numeric_big_extfp": 10,
    "positive/12_browser_wasm_js": 10,
    "negative/target_gate": 3,
    "positive/05_functions_recursion": 8,
    "positive/02_data_structures": 11,
    "positive/11_ffi_external_routes": 1,
    "positive/08_event_thread_pipe": 8,
    "positive/06_namespace_module_alias": 2,
    "positive/09_file_io": 2
  }
}
```

## Çalıştırma

Proje kökünden:

```powershell
python xtestx/_runners/run_xtestx_source_tests.py --root . --tests xtestx
```

`xtestx` klasörünü `tests` olarak yeniden adlandırdıktan sonra:

```powershell
python tests/_runners/run_xtestx_source_tests.py --root . --tests tests
```

Raporlar:

```text
reports/xtestx/<timestamp>/xtestx_results.csv
reports/xtestx/<timestamp>/xtestx_summary.json
reports/xtestx/<timestamp>/xtestx_summary.md
```
