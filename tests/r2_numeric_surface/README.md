# R2 sayı ve metin denetimi

Windows üzerinde ilk komut altı motoru çalıştırır. Linux üzerinde ikinci komut
aynı örneklere ELF64 ekler. Her çalıştırmaya yeni bir çıktı dizini verin.

```powershell
python tests/r2_numeric_surface/run_tests.py bin/uxb.exe build/r2-run
```

```bash
export UXB_NATIVE_RUNTIME_DIR=/path/to/win64-runtime
python3 tests/r2_numeric_surface/run_tests.py linux/run_uxb.sh build/r2-run --elf64
python3 tests/r2_numeric_surface/coverage.py build/r2-run
```

Linux komutu uXBasiC-Linux deposundaki derlenmiş derleyiciyi kullanır.
Full deposundan çalıştırırken linux/run_uxb.sh yerine o betiğin tam yolunu
verin. Node.js, wat2wasm, NASM, MinGW ve Wine gerekir. NASM, CCWIN ve WINE
ortam değişkenleri araçların yollarını seçer. Windows çalışma zamanı dizini
uxb_runtime.dll, libuxb_runtime.dll.a ve bağımlı DLL dosyalarını içermelidir.

Olumlu denetimler yalnız CRLF ile LF farkını yok sayar. Hatalı girdi
sıfırdan büyük çıkış kodu ve beklenen tanıyı gerektirir. results.json
tüm sonuçları, six_engines/results.json üretim ve çalıştırma adımlarını,
her olumsuz örneğin stage.json dosyası gerçek hata metnini saklar.

r2.tsv içindeki SAMPLE_PASS ilgili olumlu programın ve ilgili hatalı girdilerin
o motorda geçtiğini gösterir. INCOMPLETE eksik koşu, FAIL başarısız sonuç,
UNMAPPED bu pakette eşleme bulunmadığı anlamına gelir. R2 sırası başlık
hariç 1 ile başlar. HEX, OCT ve BIN matriste ayrı satırlar değildir.
STRING işlevinin testi STRING türünün tüm sözleşmesini kapsamaz.

Karekök için yalnız SQR geçerlidir. SQRT satırında REMOVED_PASS, eski adın
TIP-P6 tanısıyla reddedildiğini belirtir. Olumlu işlev sayısına eklenmez.

İkili işleçlerde sağ operandın eksikliği, işlevlerde eksik ve fazla
argüman sınanır. ^ bit düzeyinde XOR, ** üs alma işlemidir. Linux
üzerinde NAN ve INF için önce linux/build_runtime.sh çalıştırın.

S-809 gereği NXOR, EQV, EQA ve işleç IFF satırları da REMOVED_PASS
olarak izlenir. select.uxb IFF işlevinin iki dalını ve XNOR sonucunu
doğrular. flow_cases.py her hatalı örneğin beklenen tanısını ve
kapsadığı satırları belirtir. İşlev ve işleç satırlarının yanı sıra
flow.uxb için tanımlı satırlar da sonuç dizinine yazılır.

UXB_TEST_JOBS değişkeni olumsuz örneklerin aynı anda kaç ayrı dizinde
çalışabileceğini belirler. Varsayılan değer 1'dir.
