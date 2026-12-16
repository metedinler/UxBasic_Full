# uXBasic Hamle-2: Runtime zincirli nesne/metot çağrısı yaması

## Amaç

Hamle-1 parser yaması `CALL_EXPR.left` içine gerçek receiver AST bilgisini koydu. Hamle-2 bu bilgiyi runtime/interpreter tarafında kullanır.

Hedeflenen kullanımlar:

```basic
obj.child.method()
factory().method()
obj.method().next()
a.b.c()
```

## Değişen dosyalar

```text
src/runtime/exec/exec_call_dispatch_helpers.fbs
src/runtime/memory_exec.fbs
```

## Ana fikir

Eski sistem metot çağrısını string olarak parçalıyordu:

```text
"obj.method" -> owner="obj", method="method"
```

Bu, yalnız tek seviyede güvenilirdi. Şunlar güvenli değildi:

```basic
obj.child.method()
factory().method()
obj.method().next()
```

Yeni sistem, `CALL_EXPR.left` varsa şu yolu izler:

```text
CALL_EXPR.left -> receiver expression olarak değerlendir
receiver adresini bul
runtime vtable üstünden gerçek sınıfı bul
son metot adını çağır
```

## Eklenen helper fonksiyonlar

```text
ExecMethodLeafName
ExecResolveReceiverExpr
ExecResolveReceiverMethodRoutineIndex
ExecTryEvalReceiverMethodCall
```

## Geri uyumluluk

Şunlar eski yoldan çalışmaya devam eder:

```basic
ClassName.method()
SUPER.method()
```

Çünkü `IDENT` receiver bir sınıf adıysa ve değişken değilse Hamle-2 resolver `-1` döndürür; `memory_exec.fbs` eski `ExecEvalMethodCall` yoluna düşer.

## Kurulum

Paket içindeki dosyaları hedef kaynak ağacına kopyala:

```text
patched/src/runtime/exec/exec_call_dispatch_helpers.fbs -> src/runtime/exec/exec_call_dispatch_helpers.fbs
patched/src/runtime/memory_exec.fbs                   -> src/runtime/memory_exec.fbs
```

Alternatif:

```text
hamle2_runtime_chain.patch
```

## Test

Statik kaynak kontrolü:

```bat
tools\tests\run_hamle2_runtime_chain_patch.bat
```

PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File tools\tests\run_hamle2_runtime_chain_patch.ps1
```

Örnek runtime test kaynağı:

```text
tests/runtime/hamle2_chain_runtime.uxb
```

## Hamle-2'nin sınırı

Bu yama runtime/interpreter içindir. MIR lowering ve x64 codegen hâlâ Hamle-3 konusudur.

Hamle-3'te hedef temsil:

```text
MIR_FIELD_GET receiver, field
MIR_METHOD_CALL receiver, method, args
```

## Beklenen sonuç

Parser Hamle-1 uygulanmışsa runtime artık şu zincirleri string parçalama yerine gerçek receiver çözümüyle çalıştırabilir:

```basic
obj.child.method()
factory().method()
obj.method().next()
a.b.c()
```
