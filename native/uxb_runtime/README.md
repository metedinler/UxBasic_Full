# uxb_runtime.dll ve libuxb_runtime.so

Kanonik 0..255 SLOT tablosunun native backendidir. Dil sözdizimi burada tanımlanmaz.
FreeBASIC AST/MIR katmanları aynı EVENT/PIPE/THREAD/PARALEL/SLOT/TRIGGER yüzeyini kullanır.

Backend seçimi:

- `UXB_RT_BACKEND=auto` — EVENT/PIPE/THREAD için libuv, PARALEL için oneTBB; yoksa std fallback.
- `UXB_RT_BACKEND=std`
- `UXB_RT_BACKEND=libuv`
- `UXB_RT_BACKEND=tbb`
- `UXB_TBB_THREADS=4`
- `UXB_NATIVE_INTERP_CALLBACKS=0` — interpreter callbacklerini kapatıp senkron fallback kullanır.

Derleme:

```powershell
.\native\uxb_runtime\build_runtime_dll.bat
```

Çıktıların çalışma kopyası `bin\uxb_runtime.dll`, dağıtım kopyası
`dist\libraries\bin\uxb_runtime.dll` olur.

## SLOT kaydının değiştirilmesi

Başarılı `uxb_task_register` ve `uxb_slot_bind` çağrıları önceki geri çağrıyı
ve bağlam işaretçisini temizler. Yeni kaydın son adımında
`uxb_task_set_callback` çağırın. Aynı kaydı duraklatmak ve sürdürmek için
`uxb_slot_off` ve `uxb_slot_on` kullanın. Bu iki işlem bağlamı korur.
Yeniden bağlama sırasında çalışmakta olan geri çağrı bitene kadar eski
bağlamın ömrü çağıran tarafından korunmalıdır.
