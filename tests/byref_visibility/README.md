# BYREF görünürlük testleri

S-167 ve KAPSAM-024 için her çağrıda iki parametrenin aynı hücreyi
paylaşabilmesini ve çağrı bitmeden yazılan değerin görülebilmesini sınar.

- `forward` aynı yereli iki kez aktarır, başka bir rutine iletir ve global
  değişkeni özyinelemeli çağrıda okur. Yerel gölgeleme globali değiştirmemelidir.
- `distinct` aynı rutini farklı, ters sıralı ve tekrarlanan global
  argümanlarla çağırır. Önceki çağrının parametre eşlemesi taşınmamalıdır.
- `twin` sanal metotta iki parametreden de aynı değişkene yazar.
- `override_alias` temel sınıf üzerinden çağrılan farklı parametre adlı
  alt sınıf metodunun aynı hücreye iki kez yazmasını bekler.
- `method_stack` nesne adresinden sonraki yazmaçlarda ve yığında taşınan
  BYVAL ve BYREF parametrelerini birlikte sınar.
- `method_double` F64 adresinin kayan noktalı sayı olarak yorumlanmadığını
  ve çarpımın çağıranın değişkenine yazıldığını sınar.

Linux deposunun kökünde derlenmiş uxb, Node.js ve WABT ile çalıştırma

```sh
python3 tests/support/run_six_engine_parity.py \
  --compiler linux/run_uxb.sh --suite tests/byref_visibility \
  --out "$(mktemp -d)/results" --engines AST MIR JS WASM
```

Windows'ta derleyici olarak `bin/uxb.exe` seçilip motor listesine
`AST-x64 MIR-x64` eklenebilir. WASM modülüyle aynı derlemenin ürettiği
`ux_wasm_runtime.js` dosyasını kullanın. Sanal çağrı için host 94'ün
ikinci argümanı negatif ise modüldeki çağrı yerine ait slot ve metot
eşlemesini gösterir. Normal slot değerleri sıfırdan başlar.
