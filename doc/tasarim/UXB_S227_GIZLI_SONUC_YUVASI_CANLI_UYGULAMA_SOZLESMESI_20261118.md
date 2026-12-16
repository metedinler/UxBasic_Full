# S-227 — Gizli sonuç yuvası: canlı uygulama sözleşmesi

**Durum:** Uygulama öncesi canlı-kod sözleşmesi; yeni özellik uygulanmış sayılmaz.  
**Bağlayıcı karar:** uXBasic iç çağrılarında caller-allocated hidden result slot. Public C/FFI ABI değişmez.  
**Kapsam:** `FUNCTION ... AS TYPE` ve ileride owning aggregate sonuçları. Mevcut `UXB_RECORD_RETURN_UNSUPPORTED` kapısı, uçtan uca bütün koşullar sağlanana kadar korunur.

## 1. Canlı kodun gösterdiği engel

Bu ABI, yalnızca çağrıya bir pointer eklemek değildir. Bugünkü değer taşıyıcıları aggregate sahibi değildir:

| Katman | Bugünkü taşıyıcı | S-227 için eksik olan |
|---|---|---|
| AST | `src/runtime/exec/exec_types.fbs` içindeki `ExecValue`: sayı, STRING ve dış handle | TYPE kimliği, alan/değer sahipliği, kısmi kopya rollback'i |
| MIR | `src/semantic/mir_model.fbs` içindeki `MIRValue`: scalar/STRING/ARRAY | RECORD değeri veya açık caller-result-slot referansı |
| MIR interpreter | `MIRInvokeUserFunction` sonucu `__result__` üzerinden düz `MIRValue` kopyalar | Callee frame'i kapanmadan sonucu dış yuvaya devretme ve hata cleanup'ı |
| x64 | `MIRX64EmitUserCallInstruction` scalar/BYREF/array argümanlarını Win64 ABI ile taşır; sonuç register'dadır | Record local için boyut/hizalama, gizli argüman, register kayması ve epilog öncesi transfer |
| WASM | `UXBWasmEmitFunction` scalar sonuç için WASM `(result i32/f32/f64)` üretir | Linear-memory result yuvası, frame/stack ömrü ve pointer sonucu sözleşmesi |
| JS | `src/codegen/js` MIR fonksiyonları JS dönüş değerini taşır | Ortak sahiplikli record hücresi ve hata halinde aynı rollback davranışı |

Bu yüzden semantik reddi şimdi kaldırmak yanlış olur. Tek motorun kısmi desteği, kullanıcının kararlaştırdığı tüm üretim katmanlarında tutarlı davranış şartını bozar.

## 2. İç ABI sözleşmesi

1. Compiler, fonksiyon dönüş türünün `TYPE`/aggregate olup olmadığını ve canonical layout'un byte size, alignment, alan türleri, dizi stride'ları ve nested layout bilgilerini çağrıdan önce çözer.
2. Çağıran, çağrı frame'inde layout'a uygun bir sonuç yuvası ayırır. Yuva başlangıçta **uninitialized** durumundadır; alanlar tek tek başarıyla kuruldukça initialized alan/öğe sayacı ilerler.
3. Gizli yuva pointer'ı iç uXBasic çağrısının ilk ABI parametresidir. Kullanıcı parametreleri bundan sonra mevcut sırayla gelir. x64 register/stack ataması bu ek parametreyi hesaba katar; dış C/FFI çağrılarında bu kural kullanılmaz.
4. Callee, `RETURN expr` için kaynak değeri callee frame temizlenmeden önce yuvaya **owner-aware clone** eder. `MOVE` ancak dilin mevcut sahiplik kuralı açıkça transferi garanti ediyorsa seçilebilir; aksi halde clone kullanılır.
5. Her alan/array öğesi yazımı, kendi lifecycle sağlayıcısının `COPY/CLONE` sözleşmesine göre yapılır. Hata halinde yalnız initialized alanlar ters sırada bırakılır; yuva caller'a tamamlanmış değer olarak sunulmaz.
6. Başarıyla tamamlanınca yuva `READY` durumuna geçer. Caller sonucu yerel değişkene aktarır; yerel değer sahipliği kurulduktan sonra geçici yuva bırakılır. Caller'ın sonraki hatası, normal scope cleanup üzerinden aynı owned değeri bırakır.
7. Callee `THROW`, cancellation veya clone hatasıyla çıkarsa callee kaynak frame'i normal cleanup'tan geçer, yuva partial rollback yapar ve aynı hata caller'a taşınır. FINALLY/ikinci hata davranışı mevcut hata sözleşmesiyle aynı kalır.
8. Recursive calls her aktivasyon için ayrı yuva kullanır. Global/shared tek bir geçici yuva yasaktır.
9. Desteklenmeyen field ABI, opaque provider veya layout durumunda bütün motorlarda aynı tanı kodu ve kaynak konumu ile fail-closed olunur.
10. MIR `CALL` kaydındaki mevcut `result` alanı caller'ın ayırdığı sonuç yuvasının kimliğidir; ayrı bir `hiddenResultSlot` alanı eklenmez. Scalar çağrılarda bugünkü anlamı (dönüşü yazılan local) korunur; aggregate çağrıda aynı local aggregate storage olur. Canonical MIR fonksiyon imzasındaki `return_type` ile bu storage'ı eşler. Hedef kod bu local'ın adresini hidden ABI argümanı olarak iletir; RET aggregate için skaler register/WASM stack değeri taşımaz. Canonical JSON/export/import bu mevcut `result` ve dönüş tipi bilgisini kaybetmemelidir.

## 3. Uygulama sırası ve dosya alanları

### S227-A — mevcut MIR slot kimliğini doğrula; yalnız eksik round-trip'i tamamla

- Canlı `MIRIRInstruction.result/resultType`, canonical `UXBMIRInstructionRecord.resultName/resultType` ve function `returnType` alanları zaten var; bridge bunları taşıyor ve full/module JSON exporter'ları yazıyor. Bu nedenle redundant hidden-slot operandı veya ABI alanı eklenmez.
- Önce gerçek record-result CALL üretilen kaynak için `CALL.result` local'ı ile bu local'ın record type bilgisinin canonical build/export/import boyunca korunduğunu doğrula. Mevcut skaler metadata testleri record sonucu kanıtlamaz.
- Yalnız round-trip'te kayıp bulunursa ilgili serializer/importer'ı düzelt. Scalar fonksiyonlarda mevcut CALL/RET davranışı aynen korunur.
- `src/semantic/mir_lower_expr.fbs` ve `src/semantic/mir_lower_stmt*.fbs`: semantic ret açılmadan, ileride caller slotu çağıran scope'a bağlanacak; `RETURN expr` hedef slotu açıkça kullanacak.
- `src/semantic/mir_full_exporter_json.fbs`, `src/semantic/mir_module_exporter_json.fbs` ve canonical bridge: `result` local + `return_type` ilişkisinin gözlenebilir ve round-trip korunması.
- Başlangıç kapısı: mevcut record-result üretebilen test IR/fixture üzerinde MIR yapısal round-trip ve scalar mevcut davranış. Henüz semantic guard açılmaz. Bu fixture, kaynak dil semantic gate'ini delerek destek varmış gibi sunulmamalıdır.

### S227-B — tek sahipli aggregate transfer planı

- `src/semantic/layout/layout_type_table.fbs` / `layout_shared_core.fbs`: record alanlarını layout sırasıyla gezilebilir descriptor'a dönüştür.
- `src/semantic/library_type_contract.fbs`: kullanıcı TYPE ve library type lifecycle işlemlerini tek transfer planına bağla; provider yoksa açık hata üret.
- Transfer planı desteklenen scalar, STRING, nested TYPE ve fixed/dynamic array alanlarını bildirir. UNION aktif üye bilgisi, opaque external owner, CLASS identity veya bilinmeyen provider varsa bu halka onları sessizce byte-copy yapmaz; ayrı kuralla desteklenene kadar reddeder.
- Clone başarısızlığında initialized alanlar için ters sırada DROP/rollback zorunludur.

### S227-C — ortak runtime value ve interpreter

- `src/semantic/mir_model.fbs` ve `src/semantic/mir_evaluator_tail_controlflow.fbs`: record slot referansını ve hazır/partial state'i temsil et; `MIRInvokeUserFunction` sonucu `__result__` scalar yoluna zorlamadan slot üzerinden geri versin.
- `src/runtime/exec/exec_types.fbs` ve AST çağrı/RETURN cleanup modülleri: aynı değer/slot lifecycle modelini AST için kur.
- Hata, recursion, re-entry ve nested cleanup yollarında caller slotlarının aktivasyon bazında ayrıldığını doğrula.

### S227-D — hedef üreticileri

- Native x64: `src/codegen/x64/mir_x64_codegen.fbs` CALL/RET, `mir_x64_typed_locals.fbs` slot layout, frame cleanup/exception epilogları. Hidden pointer ilk iç parametredir; public FFI emitter değişmez.
- JS: `src/codegen/js/js_emitter.fbs`, `js_stmt_emit.fbs` ve `runtime/js/common/ux_runtime_core.js`; JS host object'ini sahiplik modeli yerine kullanma, ortak descriptor/cleanup kurallarını uygula.
- WASM: `src/codegen/wasm/wasm_emitter.fbs`, typed instruction ve value runtime; pointer `i32` olarak linear memory'de aynı layout'a işaret eder. Caller/callee frame sınırı ve alignment doğrulanmadan scalar `(result ...)` yoluna TYPE ekleme.
- Legacy AST-x64: aynı slot sözleşmesi uygulanamıyorsa kullanıcı TYPE sonucu için ortak semantic ret korunur.

### S227-E — semantic gate'i açma koşulu

Guard ancak tek doğrulama sahibinin aynı kaynak kimliğiyle şu matrisi tamamlaması halinde dar ve açıkça tanımlı desteklenen alan kümesi için açılır:

- AST, canonical MIR interpreter, native x64, JS, WASM; varsa AST-x64 için aynı kabul veya aynı semantic ret.
- Scalar-only TYPE; STRING alanı; nested TYPE; array alanı; recursive function; iki ardışık çağrı; alias kaynağı; clone sırasında hata; callee THROW; FINALLY; cancellation.
- Her durumda sonuç alanlarının gözlenen değeri, tek drop sayısı, partial rollback sayısı ve eşdeğer hata kodu ölçülür.
- FFI export/import yüzeyi ve DLL ABI'sinin değişmediği ayrıca kanıtlanır.
- Başarılı alan kümesi belgelenir; desteklenmeyen alan kombinasyonları aynı compiler tanısıyla reddedilir.

## 4. Şu anki durum

Canonical return-type metadata ve record-return fail-closed kapıları ölçülerek kapandı; bunlar S-227 altyapı kapılarıdır. `CALL.result/resultType` ve function `returnType` mevcut olduğu için redundant ABI alanı eklenmedi. `declaredResultType`/JSON `declared_type` exact source type'ı yürütme taşıyıcısından ayırır. Final proof `S227A_DECLARED_TYPE_BITIS_DOGRULAMA.json` SHA256 `9dcd7a19b9b9e90cbd7c1d5baaf301f371dca84e7ad24ffeb7127c9c74ce8a63`: scalar CLI12/12, fail-closed/scalar guard12/12, same-TU export metadata8/8. Bare `Point→POINT`; prefixed `TYPE_Point→TYPE_OBJECT`; parsed `TPOINT→TPOINT`. Tüm named TYPE'ların OBJECT'e normalize olduğu iddiası yanlıştır. Product importer, import/export round-trip, layout transfer, actual record return ve semantic gate açılışı bu ölçümde yoktur. Semantic ret korunur; S-227 ve S-030 açık.
