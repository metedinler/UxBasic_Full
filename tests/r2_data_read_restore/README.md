# DATA, READ ve RESTORE

Depo kökünde yeni bir sonuç dizini seçin. Araç ve DLL ayarları
[sayı ve metin testleriyle](../r2_numeric_surface/README.md) aynıdır.
Linux ELF64 için önce linux/build_runtime.sh çalıştırın.

```sh
python3 tests/r2_data_read_restore/run_tests.py linux/run_uxb.sh build/data-check --elf64
```

Windows üzerinde son seçeneği kaldırın ve derleyici olarak bin/uxb.exe
verin. execution/results.json program çıktılarını ve çalışma zamanı
tanılarını, diagnostics.json derleme sırasında reddedilen girdileri tutar.
