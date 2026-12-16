# uXBasic S-288 / G-DIL-9 | ÖNERİLEN YAMA (kaynak tabanı: 2026-10-16)

Bu paket, 2026-10-16 tarihli `uxb(16.10).zip` arşivindeki iki parser dosyasına ilişkin bir taslak kaynak yamasıdır. 2026-10-27 tarihli `uxb_k1022zh.exe` üzerinde derleme ve motor testleri çalıştırılmamıştır. Derlenmiş bir çözüm olduğu iddia edilmez.

## Mimari karar

A: S-128'e uygun olarak, üst düzey SUB, FUNCTION ve DECLARE adları yerleşik çağrı adlarıyla çakışamaz. `DIM left`, `TYPE ... left`, parametreler ve `ns.Left` gibi nitelendirilmiş adlar etkilenmez. Lexer's `IsKeyword()` **DEĞİŞTİRİLMEDİ**.

## Kaynak değişiklikleri

- `src/parser/parser/parser_shared.fbs`: lexer'ın anahtar sözcüğü olmayan fakat runtime veya tür kayıt tablosunda yerleşik çağrı olarak bilinen **41 ad** için bildirime özel denetim.
- `src/parser/parser/parser_stmt_decl_proc.fbs`: mevcut S-128 denetimine ikinci koşul, bu koşul için ayrık ve aynı motorlarda çalışan parser hatası.
- `S288_onerilen_yama.patch`: iki dosya için birleşik diff.
- `tests/S288`: negatif ve pozitif test kaynakları, statik kapsam denetimi.

## Kabul

- Negatifler parse aşamasında, motor seçiminden bağımsız olarak, `reserved uXBasic builtin function name` ile reddedilir. `FUNCTION Str` gibi eski S-128 negatifleri kendi mevcut `reserved uXBasic keyword` tanısını korur.
- Pozitif: `DIM left`, `DIM right`, TYPE alanları ve `LEFT("abcd",2)` doğru çalışır. Pozitif yazdırma sonucu: `7`, `4`, `ab`, `7` (satır başı/boşluk biçimi motora göre ayrıca kontrol edilmeli).
- `NAMESPACE/MODULE ... Left` yalnızca nitelendirilmiş (`ns.Left`) çağrıyla ayrıca pozitif parite testinden geçirilmelidir. Bu taslak bilinçli olarak namespace semantiğini değiştirmez.
- Eski AST-x64 ile JS/WASM için motor testi çalıştırılmadı; proje motor parite koşusu gereklidir.

## Kayıt listesi koruması

`python tests/S288/check_registry_coverage.py <uxbasic-kök-dizini>`

Kodla isim listesi arasındaki sapmayı engeller; çalışma zamanı paritesi veya derleyici doğrulaması yerine geçmez. `HEX/OCT/BIN` tür kayıt tablosunda yoktur: bu, S-288 çözümünden ayrı incelenmesi gereken bir tür kayıt tutarlılığıdır.
