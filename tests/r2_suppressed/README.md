# D30-23 — FINALLY ek hataları

Kısa ve tür belirtilmiş CATCH, FINALLY sırasında oluşan ek hataları
oluşma sırasıyla dolaşır. Ana hata ayrı kalır. Bu aşamada her ek
hatanın Code ve Message alanları salt okunur. İlk sekiz ek hata
saklanır. SuppressedOmittedCount bu sınır dışında kalan sayıdır.

```basic
TRY
    TRY
        THROW 41
    FINALLY
        THROW 72
    END TRY
CATCH e AS ERROR
    PRINT e.Code
    FOR EACH item IN e.Suppressed
        PRINT item.Code
        PRINT item.Message
    NEXT
    PRINT e.SuppressedOmittedCount
END TRY
```

Beklenen dört satır sırasıyla 41, 72, THROW 72 ve 0.

Bulut Win64 kurulumunda depo kökünden çalıştırılır. Çıktı yolları
test sürücüsünün oluşturacağı boş konumları gösterir.

```bash
D=/workspace/scratch/uxbasic
bash tools/cloud_win64.sh test python3 -B tests/support/run_six_engine_parity.py \
  --compiler "$D/compiler" --suite tests/r2_suppressed --out "$D/suppressed" \
  --response-artifacts --exact-lines
bash tools/cloud_win64.sh test python3 -B tests/r2_suppressed/check_negative.py \
  "$D/compiler" "$D/suppressed-negative"
```

Bu testler Cause, yıkıcılar, bellek tükenmesi ve ek hataların kendi
içlerindeki hata ağaçlarını kapsamaz.
