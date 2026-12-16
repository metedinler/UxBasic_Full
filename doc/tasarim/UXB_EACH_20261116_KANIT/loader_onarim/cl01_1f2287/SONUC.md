# CL-01 nihai 1f2287 — yalnız loader kabulü

Sonuç: **8/8 geçti**. Tarih: 17 Kasım 2026.

Derleyici: `C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\build\compilers\codex_cl01_final_20261117\uxb.exe`.
Derleyici SHA256: `1f2287c89f784dae9162ba0acb1d37d793a8e163f35f36f40fedf11048a99bc0`.
Koşucu SHA256: `29fff5fbb93014f846077fbdcb5765ac26e0ee393c30e3042b69b25b4d72dfbe`.

Runtime: `C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\build\runtime\codex_each_20261116`. Dinamik hata sınaması, önceki koşudaki aynı gerçek full/TBB DLL kopyasını kullandı; full runtime SHA256: `c4e57609d1b37064ff74c8e4d2df77b741e662b75a766be1ae7eb7713cffb617`.

| Motor | Denetim | Gerçek sonuç | Durum |
|---|---|---|---|
| x64 | Minimal std paket, System32 PATH | PRINT 42; exit 0 | GEÇTİ |
| x64 | Gerekli DLL kilidi, kopya reddi | Build/link exit 1; uxb_runtime.dll kopyası reddedildi | GEÇTİ |
| x64 | Dinamik full paket, System32 PATH | PRINT 42; exit 0 | GEÇTİ |
| x64 | Gerçek once export eksikliği, win32=127 | Build/link exit 14; win32=127 | GEÇTİ |
| AST-x64 | Minimal std paket, System32 PATH | PRINT 42; exit 0 | GEÇTİ |
| AST-x64 | Gerekli DLL kilidi, kopya reddi | Build/link exit 1; uxb_runtime.dll kopyası reddedildi | GEÇTİ |
| AST-x64 | Dinamik full paket, System32 PATH | PRINT 42; exit 0 | GEÇTİ |
| AST-x64 | Gerçek once export eksikliği, win32=127 | Build/link exit 14; win32=127 | GEÇTİ |

Pozitiflerde gerçek program yürütüldü; olumsuzlarda gerçek paket kopyası veya export bozukluğu build tarafından reddedildi. Test atlanmadı. Üretim/compiler veya test aracı değiştirilmedi; yeni derleme, full 72 paket, RAG hattı, semantik corpus veya model eğitimi başlatılmadı. Bu dar kabul, bilinen WASM float ARRAY bulgusunu veya genel CL-01/S030 kapanışını doğrulamaz.

Ham komutlar, stdout/stderr ve DLL hashleri `summary.json`; sekiz kontrol ve sabit kimlikler `identity_and_checks.json` içindedir. Önceki 1c ölçümleri ayrı klasörlerinde korundu.
