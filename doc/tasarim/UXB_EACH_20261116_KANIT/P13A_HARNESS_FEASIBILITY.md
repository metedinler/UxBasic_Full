# P13-a / S-030 A3 — stmtSeq=0 harness yapılabilirliği

17 Kasım 2026. Bu belge yalnız salt okunur kaynak incelemesidir. Derleyici, FreeBASIC sürücüsü, test, RAG veya başka bir servis çalıştırılmadı. Üretim kaynağı, mevcut testler ve ortak takip belgeleri değiştirilmedi. Tek test sahibi root olarak kalır.

## Sonuç

`stmtSeq=0` sınırını programatik MIR üzerinden kurmak teknik olarak mümkündür: mevcut `MIRModule` nesnesi ve instruction dizileri FreeBASIC test sürücülerinde doğrudan erişilebiliyor. Ancak hazır, güncel bağımlılıklarıyla derlendiği kanıtlı bir **MIR mutasyonu → native emitter → sahiplik ölçümü** unit harness bulunamadı. Var olan eski sürücüler yeniden kullanılabilecek örneklerdir; mevcut adayın doğrulanmış testleri sayılmaz. Yeni public importer veya CLI yüzeyine ihtiyaç olduğuna dair bir engel bulunmadı.

## Mevcut örneklerin gerçek kapsamı

- `tests/run_err_mir_lowering__dup1.bas:1–6`: token/lexer/parser, semantic_pass, HIR ve semantic/MIR include zinciri. `:91` ve `:116` AST'den `MIRBuildModuleFromAST` çağırıyor; `:97` ve `:120` modülü `MIRRunModule` ile yürütüyor. `:8` gerçek runtime nesne çözümleyicisi yerine test stub'ı var. Bu nedenle CLASS ömrü kabul sürücüsü değildir.
- `tests/helpers/mir_test_common__dup1.fbs:9–26`: lexer/parser başlatma, MIR kurma ve yorumlayıcıya verme yardımcıları bulunuyor. Bu dosya tek başına tam frontend include paketi değildir.
- `tests/run_mir_cfg_dispatch_full__dup1.bas:32` ve `:151`: MIRModule üzerinde CFG inceleme örneği var. Okunan `.bas/.fbs` testlerinde `gMirInstr` kurma veya instruction metadata'sını değiştirme örneği bulunmadı.
- `tests/adim11/harness/adim11_bad_mir_manual.bas:1–2`: gerçek bozuk MIR kurmuyor; açıklama ve `PRINT "manual harness"` içeriyor. Dosya adına bakılarak hazır programatik harness sayılmamalı.
- `tests/run_err_backend_hooks__dup1.bas:7–8`: AST-x64 ve FFI emitter include ediyor; MIR-native cleanup harness'i değil. `:53–59` MIR kısmı yine yorumlayıcıya gidiyor. Eski TRY passthrough beklentileri de güncel native davranış için oracle olarak alınmamalı.
- `tools/run_err_codegen_parity_gate.ps1:11–15` sürücüleri `__dup1` içermeyen adlarla arıyor. Bu üç ilgili `.bas` yolunun mevcut olmadığı, `__dup1` sürümlerinin bulunduğu kontrol edildi. `:39–56` kaynak yoksa eski EXE kullanma yolu var. Bu koşucu değiştirilmeden çalıştırılırsa taze sürücü derleme kanıtı garanti etmez; bu incelemede çalıştırılmadı.

## Hangi veri yapısı ve API sınırı kullanılabilir?

`src/semantic/mir_model.fbs:4–23` içindeki `MIRIRInstruction` gerçek native emitter'ın okuduğu instruction'dır. `stmtSeq`, `tryTargetPlus1`, `cancelTargetPlus1`, `resultType` aynı kayıttadır. Modül/function/block/instruction dizileri `:24–87` içinde erişilebilir alanlardır. `gMirInstr` `:151` satırında yorumlayıcı için paylaşılan geçerli instruction kaydıdır; native emitter bu globali tüketmez. `src/semantic/mir_evaluator_tail_rest.fbs:648` her adımda onu modülün instruction dizisinden yeniden doldurur. Yalnız `gMirInstr` değiştirmek kalıcı modül mutasyonu veya native cleanup testi değildir.

İki builder ailesi karıştırılmamalı:

1. `src/semantic/mir_instruction_builder.fbs:21,60,78` → `MIRInstrBuilder` / `MIRIRInstruction`. Model, operand role ve opcode signature include'ları dosyanın `:4–6` satırlarında. Builder opcode/operand sayısını denetler; module/function/block tahsis etmez. `MIRBuilderToInstruction` içinde `stmtSeq` veya TRY bağlamı doldurulmaz. Ayrıca `b.resultType` bu dönüşümde instruction'a kopyalanmıyor; çıplak builder kullanımının sahipli STRING türünü kendiliğinden kurduğu varsayılmamalı. Bu statik API sınırıdır; bu inceleme ayrı bir düzeltme uygulamaz.
2. `src/semantic/mir_emit_api.fbs:6–24` → `MIRCommitInstruction`. Önceden ayrılmış modül/function/block gerekir; `gMIRCurrentStmtSeq`, TRY/cancel/finally globallerinden bağlamı doldurur. Global scope bağlamı testler arasında izole edilmelidir.
3. `src/mir/mir_builder.fbs:7–16` → başka kanonik kayıt ailesi, `UXBMIRInstructionRecord` / `UXBMIRContext`. Bu builder doğrudan `MIRIRInstruction.stmtSeq` veya native cleanup sınırını temsil etmiyor.

## Builder ve pass sırası

`src/semantic/mir_tail.fbs:955–1038` içindeki `MIRBuildModuleFromAST` modülü ve scope sayaçlarını sıfırlar; AST lowering ve result-type annotation'dan sonra `MIRSyncPassModule` (`:1025`), `MIRExcPassModule` (`:1028`), Boolean normalizasyonu ve CFG finalization çalışır. Normal statement lowering `src/semantic/mir_lower_stmt.fbs:1652–1658` içinde pozitif bir sayaç atar ve dış sayacı geri yükler. Dolayısıyla sıradan kaynak programından yalnız normal CLI ile `stmtSeq=0` iç statement sınırını seçmek beklenmez; test sürücüsünde modülün görünür olması ayrı bir imkândır.

`src/semantic/mir_exc_pass.fbs:70–72` pass'in AST'de THROW/ASSERT arayarak erken döndüğünü gösterir. Tamamen boş ParseState ve programatik MIR, bu pass'i kendiliğinden çalıştırmaz. `:61–65` sentetik hata aktarım talimatlarına kaynak instruction'ın stmtSeq/TRY/cancel/finally alanlarını kopyalar. Zaten `MIRBuildModuleFromAST` ile dönmüş modüle pass'i tekrar uygulamak, normal builder sırasını taklit etmek değildir. Bu ayrım test öncesi açıkça seçilmeli; mevcut pass'in idempotent olduğu varsayılmamalı.

`src/semantic/mir_verifier.fbs:98–236` opcode, operand, branch hedefi ve bazı tip eksiklerini denetliyor; `stmtSeq` denetimi yok. Sonuç taşıyan instruction'da type eksikliği warning sayılıyor (`:219–231`). Sadece verifier'ın başarılı çağrılması cleanup/liveness kabulü değildir.

## stmtSeq=0 için sınırın gerçek yeri

`src/codegen/x64/mir_x64_codegen.fbs:1287` hata JMP'sinde özel STRING geçicisi bırakmayı yalnız `ins.stmtSeq > 0`, etkin TRY ve eşleşen hedef koşuluyla başlatır. `:1291–1319` yalnız owned `__T` slotlarını seçer; parametre/local deklarasyonlarını ve başka statement'ta kullanılan değerleri korur. `stmtSeq=0` bu erken ifade temizliğini atlar. Bu tek başına fonksiyon sonunda kalıcı sızıntı kanıtı değildir: `:2048–2068` normal fonksiyon epilogunda owned STRING slotlarını ayrıca bırakır. Sınır testi, hata sonrası CATCH/FINALLY içinde erken bırakma ile fonksiyon çıkışındaki güvenlik temizliğini ayırt etmelidir. Bu incelemede davranış ölçülmedi.

Native API gerçekten vardır: `src/codegen/x64/mir_x64_codegen.fbs:2190` `MIRX64EmitModule(m, outPath, errText)` verilen `MIRModule` nesnesinden NASM dosyası üretir. `:2219–2224` gerçek function emitter'a iner. Mevcut CLI bağları `src/main_program_entry_part2.fbs:411,465,528,586` satırlarında. `:602` üretilen ASM metnini var olan `X64BuildRunArtifactsFromAsmNamed` yoluna geçirir. Bu yordam `src/build/x64_build_pipeline.fbs:1017` içinde; önceki `:936,1005` yordamları da mevcut. Bunlar yeni CLI/importer gerektirmeyen iç API'lerdir; çağrılmaları dosya yazma, assembler/linker ve süreç yürütme doğurur. Bu görevde hiçbiri çağrılmadı.

## Dahil etme ve maliyet sınırı

Küçük model/builder incelemesi dar include ile mümkün görünür. Gerçek güncel lowering/native sürücüsü daha geniş compiler bağlamına bağlıdır. Canlı sıra `src/main.bas:3–26` ve `src/build/main_frontend_include_bundle.fbs:24–26`, `main_semantic_include_bundle.fbs:19–21`, `main_backend_include_bundle.fbs:25–28` içinde belgelenir. Native dosyanın tek yazımla include edilmesi özellikle zorunlu tutulmuş; farklı göreli yollarla duplicate include geçmişi vardır. Eski `__dup1` sürücüsünün eski include sırası bugünkü kaynaklarla derlenebilir diye kesinlenemez. `main.bas` tamamını include etmek de test-only sürücüye CLI girişini (`:27`) taşır.

Bu nedenle maliyet iki ayrı seviyedir: model üzerinde metadata kurma/okuma dar; gerçek native cleanup için güncel include/link/runtime/probe bağımlılıklarını doğrulamak daha geniştir. Süre tahmini veya derleme garantisi verilmez. Yeni test kaynağı `tests/` altında, aday EXE/NASM/program çıktısı ayrı scratch/output kökünde, probe ve runtime kimlikleri açık olarak tutulabilecek izolasyon noktalarıdır. Üretim compiler'a test hook'u veya yeni public importer eklenmesi gerektiği bu incelemeden çıkmaz.

`../AGENTS.md`, güncel DURUM/SORULAR_CEVAPLAR ve S030 matrisi okundu. Depo ve üstünde ilgili CLAUDE.md bulunmadı; depodaki tarihsel `CLAUDE_CODEX_KOORDINASYON_PROTOKOLU_TR.md` ve daha yeni AGENTS/güncel koordinasyon sınırları ayrılarak okundu. Bu yalnız yapılabilirlik raporudur; P13-a veya genel S030 kapanışı değildir.
