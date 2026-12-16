# uXBasic Hamle-1: Zincirli nesne/metot parser-AST yaması

## Amaç

Bu yama şu kullanımların parser tarafında güvenilir AST olarak temsil edilmesi için hazırlanmıştır:

```basic
obj.child.method()
factory().method()
obj.method().next()
a.b.c()
obj.child.method(f(g(1)), other.x.y())
```

Hamle-1 sadece **parser/AST sözleşmesini** düzeltir. Runtime/interpreter, MIR ve x64 davranışı Hamle-2/3'te bağlanacaktır.

## Değişen dosya

```text
src/parser/parser/parser_expr.fbs
```

## Yapılan ana değişiklik

Eski parser, noktalı metot çağrısında alıcı ifadeyi kaybediyordu. Örneğin:

```basic
obj.child.method()
```

eski yaklaşımda büyük ölçüde sadece string olarak:

```text
CALL_EXPR value="child.method" veya benzeri eksik/yanlış yol
```

haline gelebiliyordu. Bu da `obj.child` alıcısını runtime/codegen aşamasında güvenilir biçimde çözdürmüyordu.

Yeni sözleşme:

```text
CALL_EXPR
  value = eski uyumluluk için dotted ad: "obj.child.method"
  op    = "."
  left  = gerçek receiver AST: FIELD_EXPR(value="child", left=IDENT("obj"))
  children = sadece metot argümanları
```

Böylece mevcut argüman listesi bozulmaz. Hamle-2 runtime tarafı `CALL_EXPR.left` alıcısını değerlendirerek metodu çağıracaktır.

## Desteklenen parser çıktısı

### `obj.child.method()`

```text
CALL_EXPR value="obj.child.method"
  left: FIELD_EXPR value="child"
    left: IDENT value="obj"
```

### `factory().method()`

```text
CALL_EXPR value="factory.method"
  left: CALL_EXPR value="factory"
```

### `obj.method().next()`

```text
CALL_EXPR value="obj.method.next"
  left: CALL_EXPR value="obj.method"
    left: IDENT value="obj"
```

### `a.b.c()`

```text
CALL_EXPR value="a.b.c"
  left: FIELD_EXPR value="b"
    left: IDENT value="a"
```

## Kurulum

Yama paketindeki dosyayı kaynak ağacına kopyala:

```text
patched/src/parser/parser/parser_expr.fbs
```

hedefe:

```text
src/parser/parser/parser_expr.fbs
```

Alternatif olarak unified diff kullanılabilir:

```text
hamle1_parser_ast_chain.patch
```

## Test

Paket içindeki test dosyası:

```text
tests/parser/hamle1_chain_postfix.uxb
```

Statik kaynak kontrolü:

```bat
tools\tests\run_hamle1_chain_ast.bat
```

Derleyici ile parse-only AST JSON testi:

```bat
tools\tests\run_hamle1_chain_ast.bat path\to\uxbasic.exe
```

PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File tools\tests\run_hamle1_chain_ast.ps1
powershell -ExecutionPolicy Bypass -File tools\tests\run_hamle1_chain_ast.ps1 -Compiler path\to\uxbasic.exe
```

Test scripti `--compiler` verilmezse yalnızca kaynak yamasının statik varlığını kontrol eder. `--compiler` verilirse AST JSON üretir ve receiver zincirini JSON üzerinden doğrular.

## Bu hamlede bilerek yapılmayanlar

- Runtime metot çağrı çözümü yapılmadı.
- `ExecSplitMethodCallName` değiştirilmedi.
- MIR opcode/lowering değiştirilmedi.
- `X64SplitMethodCallName` değiştirilmedi.

Bunlar Hamle-2 ve Hamle-3 konusudur.

## Sonraki hamle

Hamle-2'de interpreter/runtime tarafı şuna göre değiştirilecek:

```text
CALL_EXPR.left varsa:
    receiver = EvalExpr(left)
    methodName = son üye adı
    args = children
    receiver.method(args) çağır
```

