# uXBasic Hamle-4 Zincirli Nesne/Metot Test Paketi

Bu paket Hamle 1, Hamle 2 ve Hamle 3 yamalarının beraber çalışıp çalışmadığını sınar.
Amaç şu dört kullanımın güvenilir hale geldiğini kanıtlamaktır:

```basic
obj.child.method()
factory().method()
obj.method().next()
a.b.c()
```

## Paket içeriği

```text
tests/hamle4/hamle4_chain_ast_contract.uxb
    Parser/AST testi. CALL_EXPR.left receiver ağacı ve FIELD_EXPR/MEMBER_EXPR zinciri aranır.

tests/hamle4/hamle4_chain_runtime_ok.uxb
    Runtime/interpreter pozitif test. Beklenen çıktı 4 satır 11'dir.

tests/hamle4/hamle4_chain_error_null_receiver.uxb
    Null/boş receiver hata testi. Sessiz crash değil, anlamlı runtime hatası beklenir.

tests/hamle4/hamle4_chain_recursion.uxb
    Recursive fonksiyonun döndürdüğü nesne üzerinde zincirli metot testi.

tests/hamle4/hamle4_chain_mir_contract.uxb
    MIR JSON içinde METHOD_CALL ve FIELD_GET/LOAD_FIELD sözleşmesi aranır.

tests/hamle4/hamle4_chain_x64_contract.uxb
    x64 AST/MIR codegen tarafında zincirli çağrının unsupported/pending hatasına düşmediği kontrol edilir.

tools/tests/hamle4_chain_runner.py
    Tüm testleri çalıştıran Python runner.

tools/tests/run_hamle4_chain_tests.bat
    Windows CMD runner.

tools/tests/run_hamle4_chain_tests.ps1
    PowerShell runner.
```

## Kurulum

Bu paketi uXBasic proje köküne aç:

```text
uxbasic/
  src/
  tools/tests/hamle4_chain_runner.py
  tests/hamle4/*.uxb
  expected/*.txt
```

Hamle 1, Hamle 2 ve Hamle 3 yamaları uygulanmış olmalı.

## Sadece kaynak sözleşmesi kontrolü

Derleyici/exe henüz hazır değilse:

```bat
tools\tests\run_hamle4_chain_tests.bat
```

veya:

```powershell
.\tools\tests\run_hamle4_chain_tests.ps1
```

Bu modda runner şu kaynak izlerini arar:

```text
Hamle-1: CALL_EXPR.left receiver AST
Hamle-2: ExecTryEvalReceiverMethodCall runtime yolu
Hamle-3: MIR_OP_METHOD_CALL / MIR_OP_FIELD_GET
Hamle-3: x64 receiver expression/type yolu
```

## Gerçek derleyici testi

Derlenmiş uxb.exe varsa:

```bat
tools\tests\run_hamle4_chain_tests.bat .\bin\uxb.exe
```

veya:

```powershell
.\tools\tests\run_hamle4_chain_tests.ps1 -UxbExe .\bin\uxb.exe -RequireCompiler
```

Runner şu komutları dener:

```text
uxb ast <test> --ast-json-out <out>
uxb int <test> --execmem --stdout-out <out> --run-report-json-out <out>
uxb mir <test> --mir-verify --mir-json-out <out>
uxb x64 <test> --x64-mode=BOTH --emit-x64-nasm --emit-x64-nasm-out <out>
```

## Başarı ölçütü

Hamle-4 başarılı sayılması için:

```text
1. Kaynak sözleşme testleri PASS olmalı.
2. AST JSON içinde CALL_EXPR + FIELD_EXPR/MEMBER_EXPR + left görünmeli.
3. Runtime OK testi 11,11,11,11 üretmeli.
4. Null receiver testi kontrollü hata üretmeli, crash etmemeli.
5. Recursion + chain testi 3 üretmeli.
6. MIR JSON içinde METHOD_CALL ve FIELD_GET/LOAD_FIELD görünmeli.
7. x64 çıktısı unsupported/pending/not implemented/TODO/FIXME izine düşmemeli.
```

## Not

Bu paket Hamle 4 test paketidir; kaynak kod yaması içermez. Kaynak kod değişiklikleri Hamle 1, Hamle 2 ve Hamle 3 paketlerinde yapılmıştır.
