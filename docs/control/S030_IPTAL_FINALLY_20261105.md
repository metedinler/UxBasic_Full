# S-030 — iptal sırasında FINALLY ve bellek standardı

5 Kasım 2026. Uygulama kabulü: compiler56/runtime14, Windows MIR-x64 ve AST-x64. S-735.1–5 doğrulandı; genel S-030 kapanmadı. Bu belge yeni sözdizimi kararı değildir.

`CANCEL()` işbirlikçi iptal ister. Üretilmiş bir iptal noktasında görev normal koduna devam etmez; CATCH'e girmez, terk edilen TRY'ların FINALLY bloklarını içten dışa çalıştırır. Sonra yerel sahiplikleri ve çıkılan kilitleri bırakıp çağırana iptali taşır. `WAIT()` sonrasında durum `CANCELLED` olur.

```basic
THREAD Spin(signal AS I64) AS I32
    DIM live AS STRING = "AB" + CHR(0) + "CD"
    TRY
        UNSAFE
            CALL(DLL, "kernel32.dll", "SetEvent", I32, STDCALL, "I64", signal)
        END UNSAFE
        DO
        LOOP
    FINALLY
        PRINT "FINALLY-RAN"
        PRINT LEN(live)
        PRINT ASC(MID(live, 3, 1))
    END TRY
    RETURN 0
END THREAD
```

Tam çalıştırılabilir kaynak `tests/task_provider_completion/s030_handoff/cancel_finally.uxb` içindedir. Ana program event'i bekleyip CANCEL/WAIT yapar. Doğru çıktı `0 / FINALLY-RAN / 5 / 0 / CANCELLED`. Önce52'de FINALLY satırları atlanıyordu.

FINALLY'nin çağırdığı sonlu helper kendi döngüsünde bekleyen iptal yüzünden erken dönmez. Yalnız çağrı süresince görev başına erteleme derinliği kullanılır; istek silinmez. Normal FINALLY sonrasındaki döngü yeniden iptal edilebilir. Bu protokol yeni kullanıcı API'si değildir. Sonsuz bir FINALLY'yi zorla öldürme veya dış FFI kodunu her an kesme garantisi vermez.

Yerel STRING ve STRING alanlı dizi hücreleri blok belleğinden önce bırakılır. Borrowed parametreler callee tarafından bırakılmaz. Canlı değerler FINALLY içinde okunabilir. Yerel dizi/STRING kullanan iptal testinde görev tamamlandıktan sonra STRING kayıt/bayt ve dizi blok/bayt farkları0/0 ölçülür; bu süreç RSS ölçümü değildir.

RAX/XMM0 korunur; I64/F64 sonuçlu helper örnekleri ve iç sıfır baytı test edilir. MIR JSON, CATCH hedefinden ayrı iptal hedefini ve cleanup derinliğini gösterir. Ölçülen RAM ek yükü task başına bir64-bit derinlik alanı ve MIR task modülü frame'inde40 bayt gizli yuva (hizalama ayrıca); hız benchmark'ı yapılmadı.

Kalan kapsam: FINALLY'nin yeni THROW üretmesi ve hata önceliği/rollback, nested worker istisna durumuS734, imported MIR kesin yaşam analizi, bütün escaping aggregate/CLASS/FFI ve gerçek JS/WASM görev sağlayıcıları. Sıralı yorumlayıcıların çalışması gerçek worker iptali kanıtı değildir. Son56 sonrası canlı JS VAL değişikliği kendi yeni adayında doğrulanmalıdır.

Kanıt: `reports/s030_handoff_20261105/SONUC.md` ve `manifest.json`; ilerleme `ai_koordinasyon/S030_KAPANIS_MATRISI_20261105.md`. Yeni dil özellikleri için BSS K/N karar ayrımı geçerliliğini korur.

Etiketli FINALLY de geçerlidir. Derleyici her kaynak TRY için tek FINALLY etiketi üretir; iptal bu etikete gider. RETURN için eski gövde çoğaltma kısıtı iptale taşınmaz.55 yanlış ret/56 iki native olumlu etiket testi ayrı kaydedilmiştir. Hedef tablosu compiler context'indedir; program RAM'ine AST tablosu eklenmez.
