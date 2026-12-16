# uXBasic Hamle-3: MIR/x64 zincirli nesne-metot çağrısı yaması

## Amaç

Hamle-1 parser tarafında `CALL_EXPR.left` içine gerçek receiver AST bilgisini koydu. Hamle-2 runtime/interpreter tarafında bunu kullanmaya başladı. Hamle-3 aynı sözleşmeyi MIR ve x64/codegen tarafına taşır.

Hedef zincirler:

```basic
obj.child.method()
factory().method()
obj.method().next()
a.b.c()
obj.child.method(f(g(1)), other.x.y())
```

## Değişen dosyalar

```text
src/semantic/mir_model.fbs
src/semantic/mir_lower_expr.fbs
src/semantic/mir_lower_stmt.fbs
src/codegen/x64/code_generator.fbs
src/codegen/x64/mir_x64_codegen.fbs
src/codegen/x64/mir_x64_field_synthetic.fbs
```

## MIR tarafındaki yeni sözleşme

Yeni opcode sabitleri:

```text
MIR_OP_METHOD_CALL = "METHOD_CALL"
MIR_OP_FIELD_GET   = "FIELD_GET"
```

`METHOD_CALL` operand sözleşmesi:

```text
result = çağrı sonucu temp
operand0 = çözülmüş hedef sembol veya __METHOD_CALL__:metot
operand1 = receiver temp/değer
operand2 = metot yaprak adı
operand3 = receiver tipi
operand4.. = normal argümanlar
```

Örnek:

```basic
obj.child.method(x)
```

beklenen lowering mantığı:

```text
t1 = LOAD_FIELD obj, child   veya mevcut field-load yolu
t2 = METHOD_CALL ParentChild_METHOD, t1, METHOD, ChildType, x
```

Bu yama mevcut `CALL` yapısını bozmaz; receiver AST yoksa eski string tabanlı yol çalışmaya devam eder.

## x64 AST/codegen tarafındaki yeni davranış

Eski x64 yolu sadece ilk noktadan ayırıyordu:

```text
obj.method -> owner=obj, method=method
```

Bu yüzden şunlar güvenilir değildi:

```basic
obj.child.method()
factory().method()
obj.method().next()
```

Yeni x64 yolu şunu yapar:

```text
CALL_EXPR.left varsa:
    receiver expression türünü çöz
    receiver expression değerini üret
    receiver'ı gizli ilk argüman olarak çağrıya ekle
    method leaf adını kullan
```

Böylece receiver artık sadece değişken adı değil, şu expression türleri olabilir:

```text
IDENT / THIS / ME
FIELD_EXPR / MEMBER_EXPR
CALL_EXPR
NEW_EXPR
```

## Sınırlar

Bu paket Hamle-3 içindir. Güvenilir tam sonuç için sıralama:

```text
Hamle-1 parser/AST
Hamle-2 runtime/interpreter
Hamle-3 MIR/x64/codegen
Hamle-4 regresyon/test paketi
```

MIR x64 canonical path içinde `__VT_SLOT__:` sanal slot çağrısı için güvenli hata verilir; AST x64 yolunda vtable slot çağrısı zaten mevcut `X64EmitRoutineCall` mekanizmasıyla sürdürülür.

## Kurulum

Paket içindeki dosyaları kaynak ağacına aynı yollara kopyala:

```text
patched/src/semantic/mir_model.fbs              -> src/semantic/mir_model.fbs
patched/src/semantic/mir_lower_expr.fbs         -> src/semantic/mir_lower_expr.fbs
patched/src/semantic/mir_lower_stmt.fbs         -> src/semantic/mir_lower_stmt.fbs
patched/src/codegen/x64/code_generator.fbs      -> src/codegen/x64/code_generator.fbs
patched/src/codegen/x64/mir_x64_codegen.fbs     -> src/codegen/x64/mir_x64_codegen.fbs
patched/src/codegen/x64/mir_x64_field_synthetic.fbs -> src/codegen/x64/mir_x64_field_synthetic.fbs
```

Alternatif olarak:

```text
hamle3_mir_x64_chain.patch
```

## Test

Statik yama kontrolü:

```bat
tools\tests\run_hamle3_mir_x64_chain_patch.bat
```

PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File tools\tests\run_hamle3_mir_x64_chain_patch.ps1
```

Örnek test kaynağı:

```text
tests/mir/hamle3_chain_mir_x64.uxb
```

## Hamle-4'te yapılacaklar

Hamle-4 artık geniş test/regresyon paketi olmalı:

```text
parser AST JSON kontrolü
runtime çıktı testi
MIR JSON'da METHOD_CALL kontrolü
x64 ASM'de receiver'ın ilk argüman olma kontrolü
hatalı/null receiver testleri
recursion + chain karma testleri
```
