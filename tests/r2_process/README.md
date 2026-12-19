# EXEC ve RUN

`EXEC("exit 7")` kabuk komutunu bekler ve I32 çıkış kodu olarak 7 verir.
`RUN("program.exe " + CHR(34) + "two words" + CHR(34))` doğrudan
programı başlatır ve bitmesini beklemeden I64 süreç kimliğini verir.
Başlatılamayan program için tanı `RUN launch failed` olur. İkisi de
bir STRING alır. Aynı adla tanımlı kullanıcı yordamları korunur.

Win64 için derleyiciyle birlikte uxb_program_start içeren uxb_runtime.dll
ve içe aktarma kitaplığını yeniden derleyin. JS ve WASM üzerinde yalnızca
güvenilen programlar için Node ana makinesine runtime/js/node/uxb_shell.cjs
dosyasını --require ile yükleyin. Bu izin işletim sistemi komutlarına
erişim sağlar. Tarayıcıda bu erişim kendiliğinden verilmez.

Depo kökünde geçici ve yeni bir çıktı diziniyle çalıştırın.

```sh
python tests/r2_numeric_surface/check_process.py "$UXB_WRAPPER" build/process
```

Test, CCWIN ile Win64 yardımcı programını derler. Wine altında Node için
aynı protokolü child.py yürütür. Çocuk süreç ebeveynin kaydını bekler ve
kendi PID değerini ayrı dosyaya yazar. Test iki dosyayı karşılaştırır.
