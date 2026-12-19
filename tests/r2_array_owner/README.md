# S-035, S-068, S-101 ve S-113 — REDIM sonrasında dizi ve başvuru

Bir T[] parametresine geçirilen dizinin güncel sınırları ve hücreleri,
REDIM başka bir yordamdan çağrılsa bile sahibinde görünür. REF(a)
alındığı andaki nesle bağlıdır. REDIM PRESERVE değerleri korurken eski
başvuruyla okumayı ve yazmayı geçersiz kılar. Yeni REF güncel diziyi
görür. Bir başka dizinin REDIM işlemi canlı başvuruyu etkilemez.

Win64 sarmalayıcısının yolunu compiler değişkenine, yeni bir çıktı
dizininin yolunu out değişkenine vererek depo kökünden çalıştırın.

```bash
bash tools/cloud_win64.sh test python3 -B tests/support/run_six_engine_parity.py \
  --compiler "$compiler" --suite tests/r2_array_owner --out "$out/direct" \
  --runtime-errors tests/r2_array_owner/errors.json --response-artifacts --exact-lines
node tests/r2_array_owner/check_hosts.js "$out/direct"
bash tools/cloud_win64.sh test python3 -B tests/r2_array_owner/check_refs.py \
  "$compiler" "$out/refs"
bash tools/cloud_win64.sh test python3 -B tests/r2_x64_controlflow_array/check_regression.py \
  "$compiler" "$out/arrays"
```

İlk komut altı motorda dört çıktı ve iki hata örneğini çalıştırır.
İkinci komut JS kaynağı ve üretilen WASM çalışma zamanı üzerinde
10.000'er yenilemeyle başvuru ömrünü ve WASM tablosunun boyutunu sınar.
Son iki komut mevcut REF ve dizi örneklerinin beklenen sonuçlarını
kullanır. Çok boyutlu nesne dizisinin özgün parameter_resize örneği
son gruptadır. Üye yordamlar ve kaçan yerel başvurular bu grubun
kapsamı dışındadır.
