# AST ve MIR sayısal geçişi

Kaynak sürüm metedinler/uXBasic main 1f1edf4. Bu çalışma, doc/tasarim altındaki ortak kanonik MIR hedefini esas alır. Derleyicinin farklı hedeflerinde kod üretimi ve çalışma zamanı desteği ayrı ayrı doğrulanmalıdır.

## Bir düğüm veya komut nasıl bulunur?

- AST için `src/parser/ast_kind_table.fbs` dosyasında eski adı veya `UXB_AST_KIND_` sabitini arayın. Mevcut sayıları koruyun. Yeni satırı sona ekleyin ve `ast_kind_index.fbs` içindeki son kimlik sınırını güncelleyin. `kindId` normalize edilmiş adı, `kindExactId` tam yazımı eşleştirir. Bilinmeyen adlar sıfır kimliğine düşer ve özgün yazım korunur.
- MIR için `src/mir/mir_opcode_catalog.bi` dosyasındaki satırda ham yazım, kayıtlı olma durumu, kanonik hedef ve JS, WASM, x64 karşılıkları birlikte bulunur. Örneğin REDIM mevcut diziyi boyutlandırır. ARRAY_NEW farklı bir işlemdir. Bir yazımın tabloda bulunması tek başına yürütme desteği vermez.
- MIR tablosunu yazıma göre ASCII sıralı ve 1'den başlayarak kesintisiz tutun. Son kimlik UXB_OPID_MAX ile aynı olmalıdır. Bu iç numaraları dosyaya yazmayın. JSON ve tanılama geriye uyumlu adları kullanır. Dinamik yüzeyler için eski çözümleme yolu sürer.
- `src/mir/mir_instruction_record.fbs` tek komut kaydıdır. UXBMIRInstructionRecord, MIRIRInstruction için uyumluluk adıdır. resultName ve sourceLine gibi alanlar result ve srcLoc verilerine erişir. Semantik geçiş kaydı kopyalar, yürütme türünü ve komutunu çözer. Blok etiketleri ve ABI için gereken dönüşümler köprüde kalır.
- Komut ve düğüm oluştururken opcode ve kind özelliklerine yazın. Geçişlerde opcodeId, UXBMIRCanonicalId ve kindId okuyun. Eski metin alanlarına karşılık gelen özellikler özel yazımları da korur. Eski ikili kayıt yerleşimine bağımlı bileşenler yeniden derlenmelidir.

## Tekrarlanabilir kontroller

FreeBASIC 1.10.1 ile depo kökünden Linux üzerinde çalıştırın.

```sh
fbc -exx -i . tests/compiler_consolidation/numeric_ir.bas -x /tmp/uxb_numeric_ir
/tmp/uxb_numeric_ir
pwsh -NoProfile -File tools/validate_test_naming.ps1
node tests/libraries/uxwasmrt/browser_bridge_smoke.mjs .
```

Sayısal test 218 AST türünü ve 738 MIR yazımını dolaşır. Eski adlar, bilinmeyen girdiler, çocuk araması, kayıt kopyası, son operand, kaynak konumu ve hedef yönlendirmesi denetlenir. WebAssembly testi mevcut örneği çalıştırır.

Geçiş sırasında ayrı bir karşılaştırma çalışmasında 738 girdinin eski ve yeni tanınma durumu, kanonik adı, grubu, sonuç türü ve üç hedef eşlemesi aynı çıktı. Eksik file_type_registry.fbs nedeniyle bu karşılaştırmada iki tarafta dosya uzantısı algılama kapsam dışı tutuldu. Eski ve yeni aritmetik ve karşılaştırma yolları 738 yazım, üç sayı türü bileşimi ve iki işlem ailesinde karşılaştırıldı. 4.428 karşılaştırma aynı sonucu verdi. Test girdileri 7 ve 2 ile 7,25 ve 2,5 değerlerinden seçildi. Bildirilen türe daraltma bu çalışmaya dahil edilmedi.

## Açık kalan entegrasyon

Komut ve düğüm seçiminin önemli yolları sayısaldır. Bazı yerel yardımcılar, yüzey adları, metin biçimindeki işleçler, imza ve grup kurallarında metin işlemleri sürüyor. Windows üzerinde tam derleme, uçtan uca program testleri ve performans ölçümü yapılmadı.

src/main.bas üzerinden statik include taramasında aşağıdaki 29 dosya adı src içinde bulunamadı. Koşullu başvurular da listelenmiştir. Win64 derlemesinin ilk durduğu dosya uxb_tool_locations.fbs oldu.

```text
cli_options_r2.fbs
file_type_registry.fbs
json_flat_reader.fbs
layout_string_owners.fbs
mir_exc_fields.fbs
mir_interp_iterator.fbs
mir_x64_bignum.fbs
parser_stmt_data_read.fbs
semantic_check_block.fbs
semantic_contracts.fbs
semantic_conv_check.fbs
semantic_error_object.fbs
semantic_field_init.fbs
semantic_legacy_byref.fbs
semantic_naming.fbs
semantic_parse_family.fbs
semantic_text_args.fbs
semantic_tipn.fbs
semantic_value_copy.fbs
source_origin_map.fbs
uxb_ffi_dll_path.fbs
uxb_parse_family.fbs
uxb_parse_num.fbs
uxb_text_instr.fbs
uxb_text_len.fbs
uxb_tool_locations.fbs
uxb_val_text.fbs
x64_codegen_bignum.fbs
x64_runtime_bundle.fbs
```
