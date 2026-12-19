# CLASS INVARIANT

R2 D30-25 kapsamında sınıfın kendi alanlarına dayanan bir veya daha
fazla koşul yazılabilir. [Hesap örneği](inv_account.uxb) geçerli
çağrıyı, hatalı dönüşü ve sonraki çağrının reddini gösterir.

```basic
CLASS Account
    DIM balance AS I32
    INVARIANT balance >= 0
    METHOD AddValue(delta AS I32) AS I32
        balance = balance + delta
        RETURN balance
    END METHOD
END CLASS
```

Dışarıya açık örnek yöntemlerinde koşul girişte ve başarılı dönüşte
çalışır. Açık kurucunun sonunda CONSTRUCTOR denetimi yapılır. Koşul
yanlışsa yakalanabilir UXB_CONTRACT_INVARIANT hatası oluşur. Atanmış
değer geri alınmaz. Yöntem kendi hatasını fırlattıysa asıl hata korunur.
Aynı nesnede THIS üzerinden doğrudan çağrılan sanal olmayan yardımcı
yöntem, geçici olarak bozuk durumu düzeltebilir. Doğrudan bir alana
atama tek başına yöntem çağrısı oluşturmaz.

```bash
python tests/r2_numeric_surface/check_invariant.py bin/uxb.exe build/r2-run/invariant
```

Test aracı altı motorda tam çıktı ve tanı denetimi yapar. Her AST'de
üretilen THROW ifadelerini ve MIR üreten beş yolda karşılık gelen
sabitleri ayrıca sayar. TYPE, örtük kurucu, kurucudan erken RETURN,
sanal iç çağrılar, diğer nesne adları üzerinden yeniden giriş, özellikler,
OFF profili ve sınıf yöntemi REQUIRES/ENSURES birleşimi kapsam dışındadır.
