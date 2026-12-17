# S-805 ve S-806

```sh
python3 tests/r2_error_fields/run_tests.py bin/uxb.exe build/error-fields
```

Her motor aynı hata nesnesini kısa ve uzun CATCH biçimiyle okur.
Kod 6102, satır 2, sütun 5 ve kaynak yordam RAISEME beklenir.
S-732 sözleşmesinde Source hata üreten yordamın adıdır. File için
dosya adını sınamak üzere sürücü ve üst klasörler RIGHT ile atılır.
Engine alanında motorun kendi etiketi aranır. MIR-x64 etiketi x64'tür.
Diğer alanlar her motorda ve iki yazımda aynı olmalıdır.

Her motorun klasöründe üretilen kaynaklar, beklenen 13 satır ve
execution/results.json bulunur. Her koşuda yeni bir çıktı dizini kullanın.
