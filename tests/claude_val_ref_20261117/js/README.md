# JS/WASM VAL paritesi (TIP-P0)

| Dosya | Amaç |
|---|---|
| gen_inputs.py | 220041 girdi üretir: elle seçilmiş uç girdiler + rastgele girdiler. Çıktı: `inputs.jsonl`, `inputs.nul` (NUL ayraçlı; "\n" içeren girdiler bölünmesin diye). |
| cref.c | C referansı (mode 1 = D1+D8); `inputs.nul`'u okur, F64 bitlerini hex yazar. |
| extract_val.py | Teslim edilen üretilmiş `.fbs`'ten `uxbVal` gövdesini geri çıkarır (x_js.js, x_wasm.js). |
| jsparity.js | `uxbVal` ile aynı girdileri işler; hex bit çıktısı. NaN kanonik `7ff8…`. |
| lib.py, build_*.py | Yamaların üretim betikleri: kaynak `.js` geri kurma, düzenleme, gerçek üreticiyi koşma, CRLF koruma. |

```
python3 gen_inputs.py                       # girdileri üret
gcc -O2 cref.c -o cref && ./cref < inputs.nul > c.out
python3 -I extract_val.py                   # teslim .fbs -> x_js.js / x_wasm.js
sed "s/uxbval.js/x_js.js/" jsparity.js > p_js.js && node p_js.js < inputs.jsonl > js.out
cmp js.out c.out && echo BIT ESIT
```
