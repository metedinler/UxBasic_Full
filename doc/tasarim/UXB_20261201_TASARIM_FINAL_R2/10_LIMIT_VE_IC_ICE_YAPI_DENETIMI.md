# R2 — Çalışma sınırları, döngüler ve iç içe yapılar

**Durum:** Kaynak ve karar karşılaştırması; test raporu değildir. J bölümündeki 36 kısa kaydın ayrıntı dayanağı. K/H hedefini U uygulama değeriyle değiştirme.

## 1. 40.000 tur ve sonsuz döngü

S-110 (`ai_koordinasyon/SORUN_TAKIP.md:2198–2200`, `KARAR_VE_GOREV_DEFTERI.md:395–433`) 20 Eylül 2026'da gerçek bir 40.000 turluk hesaplamanın eski MIR 250.000 talimat sınırına takılmasını kaydeder. Eski AST bütçesi 1.000.000 iterasyondu. Karar: normal çalışmada zorunlu adım sınırı yok. `src/common/step_budget.fbs:4–29` varsayılan 0 ve açık `--max-steps` politikasıyla bu hedefi taşır.

40.000 boş turdan sonra programın otomatik durduğu yönünde bir karar doğrulanmadı. Bu olay sonsuz döngü koruması değildi. Örneğin 1..40000 toplamı matematiksel olarak 800020000'dir; geçerli program bu değere erişmeden genel 40.000 tur sınırıyla kesilmemeli. Örnek bu turda çalıştırılmadı.

`src/interpreter/mir/mir_interp.fbs:1341–1357` aynı instruction konumunda 10.000'i aşan tekrar denetimini yalnız `ctx.stepLimit>0` iken etkinleştirir. Bu, her boş gövdeli döngüyü veya tüm sonsuz CFG çevrimlerini tespit eden bir algoritma değildir. Birden çok instruction arasında dönen loop aynı konum denetimine hiç takılmayabilir. Pozitif `--max-steps N` genel yürütme bütçesi isteğidir; AST tur/adım ve MIR instruction birimleri birebir olmayabilir. Native executable bu interpreter bütçesiyle otomatik enstrümante edilmez. `DO ... LOOP` gerçek sonsuz döngü olabilir; normal çalışmada kullanıcı iptali, hata veya açık guard yoksa kendiliğinden sonlanma garantisi yoktur.

## 2. Dondurulmuş hedefler ve gerçek kaynak limitleri

| Alan | Hedef/karar | 30 Kasım kaynak bulgusu | İş |
|---|---|---|---|
| Runtime varsayılan bütçe | 0, sınırsız (K/S-110) | `common/step_budget.fbs:4–29` | Uzun geçerli döngü regresyonu |
| Opt-in guard | `--max-steps N` (K) | MIR same-PC >10000 yalnız opt-in | Birimleri belgeler, açık hatayı koru |
| User routine recursion | 255 etkin çağrı (K/D30-07/R1-09) | AST `runtime/exec/exec_types.fbs:7–18`, MIR `interpreter/mir/mir_interp_state.fbs:58–63`: 1000 | 255 hedefi tüm motorlarda; internal helper sayılmaz |
| Fiziksel stack | Ayrı kaynak sınırı | `common/uxb_stackdepth.fbs:25–38`: stack payı, frame tahminleri, min 8; build comment gerçek test değil | Platform stack yetersizliği açık hata |
| IF/döngü nesting | Genel 255 lexical sınırı doğrulanmadı | Legacy `codegen/x64/stmt_emitters/x64_codegen_stmt_flow_core.fbs:25,128,244`; `code_generator.fbs:6645,7009,7138`: 255 korumaları | Uygulama tavanını dil kararı sayma; eşliği test et |
| ARRAY rank | 1..255 (H/D30-07/12) | `runtime/exec/exec_array_dim.fbs:67–89`, `semantic/mir_lower_array_dim.fbs:21`: 255 | Rank, eleman sayısı, stride ve allocation farklı |
| SLOT | 0..255 (K) | `runtime/exec/exec_slot_manager.fbs:637` | 256 kimlik, thread/task tavanı değil |
| GOSUB | Mevcut sözleşme; ayrı dönüş yığını | `runtime/memory_exec.fbs:5132–5138` legacy farklı; `interpreter/ast/ast_interp_control.fbs:69`, `interpreter/mir/mir_interp_dispatch.fbs:31` 4096 | Parite; 255 routine kuralını otomatik kopyalama |
| Win64 FFI | ABI10, 10 arg (mevcut sözleşme) | FFI kayıtları | Genel FUNCTION/SUB arity tavanı değil |
| Task lane | Ortak görev sözleşmesi | `semantic/mir_lower_slot_lane.fbs:369` >15 arg ret | 15'i bütün task diline genelleme |
| TYPE kopyası | Sonlu geçerli value layout | `semantic/mir_lower_stmt.fbs:1291`, `mir_lower_stmt_core_split.fbs:25`: >8 | Sessiz erken çıkış riskini kaldır, kaynak kapasitesi açık ret |
| TYPE initializer/copy | Sonlu geçerli value layout | `semantic/semantic_field_init.fbs:141,165`, `semantic/semantic_value_copy.fbs:284,362`: >32 | AST/MIR derin kayıt paritesi |
| Layout/owner traversal | Sonlu layout, güvenli yaşam | `semantic/layout/layout_string_owners.fbs:8`, `runtime/exec/exec_class_layout_helpers.fbs:321`: >64 | Referans döngüsü ve value cycle ayrımı |
| Generic instantiation | Ayrı compile-time kaynak maliyeti | 255 runtime kuralının generic recursion'a uygulanacağına kanıt yok | Sonsuz specialization açık tanı; yeni keyfi dil sınırı yok |
| PP EXPANDLIMIT | Varsayılan 100000, izinli 1..10000000 (K, 02.11 C02) | `preprocessor/preprocess_engine.fbs:119,2224–2233`; karar defteri 7324–7334 | Derleme zamanı, runtime değil |
| PP block nesting | U uygulama koruması | `preprocess_engine.fbs:2754–2760` 64 | Sınırda açık tanı |
| PP recursive call | U uygulama koruması | `preprocess_engine.fbs:3054–3057` depth>16 ret | Include ve expansion aynı çağrı zincirini kullanabilir; bağımsız tavan diye sunma |
| PP FOR/REPEAT | EXPANDLIMIT | `preprocess_engine.fbs:3008–3039` check; FOREACH yolunda aynı check görülmedi | PP/META parite kabulü |
| Include araması | Cycle, once, köken ve güvenli yol | `preprocess_engine.fbs:1404–1440,1450–1457`: ancestor 0..16 ve ayrı 32 deneme | Arama adımı ≠ recursive include depth |
| CLI response | Mevcut davranış | `cli/cli_response_file.fbs:60` depth>8 | Runtime call değil |
| CLI tablo | U | `cli/cli_args.fbs:4–6`: 512 arg, 256 flag/value | Açık kapasite hatası |
| MemoryRef | Sahiplik ve fail-close (S-582) | `common/memory_ref_limits.fbs:3–4`: 4096 initial/65536 max | Kayıtlı alanı sessiz korumasız bırakma; raw PTR sorumluluğu ayrı |
| AST vars | U | `runtime/exec/exec_types.fbs:14`: 8192 | Genel değişken sayısı kararı değil |
| Parser error recovery | U | `parser/parser/parser_adim08_error_recovery.fbs:5`: 64 | Tanı toplama sınırı, program öğesi sayısı değil |
| HIR scope | U | `semantic/hir.fbs:82,453`: 256 scope depth/symbol count | Genel lexical sınır değil |
| AST traversal | U | `runtime/exec/exec_call_dispatch_helpers.fbs:675`:256; `parser/parser_namespace_vars.fbs:34,48`:400 | Sessiz atlama riskini incele |
| Trace/error | U | `runtime/hook_trace.fbs:21–22` 2048 event/96 layer; `common/error_system_adim45.fbs:6–7` 300/60 KiB | Trace dolumu programı durdurmaz varsayımı test edilir |
| PP kayıt tabloları | U | `preprocessor/preprocess_meta_model.fbs:58–105`:2048 block,1024 çeşitli kayıt,513 WAT import slot,128 template/deprecated,16 section | Fiziksel dizi yuvası kabul edilmiş öğe sayısıyla aynı olmayabilir |
| String pin / FFI / library route | U | `common/string_pin.fbs:16` 8192; `runtime/ffi_registry.fbs:6` 1024; `runtime/services/runtime_library_registry_adim15.fbs:12` 512 | Kapasiteyi açık bildir |
| Legacy x64 | U | `codegen/x64/cg_context.fbs`, `code_generator.fbs:8233–8237` 2048 string frame/local,4095 type check | Genel dil sınırı değil |
| VIRTUAL başlangıç | U | `codegen/x64/mir_x64_context.fbs:447`, `codegen/wasm/wat/wat_memory.fbs:20` 1048576 | 1 MiB evrensel bellek sınırı değil |

Kaynak yolları `src/` köküne göredir; `ai_koordinasyon/` ayrı köktür. U satırlarının sayıları kaynak sabiti veya yerel kontrolün gözlemidir; tüm motorlarda fiili max kapasite olarak ölçülmedi.

## 3. İç içe veri tiplerinin anlamı

Sonlu TYPE içine TYPE, dizi, koleksiyon ve referans alanı koymak ile TYPE'ın kendisini sonsuz boyutta değer olarak içermesi farklıdır. Doğrudan veya dolaylı by-value cycle sonlu layout üretmediği için reddedilir. Referans/handle üzerinden döngü, o veri tipinin sahiplik sözleşmesine tabidir. CLASS gövdesi TYPE içine inline fiziksel değer gibi yerleştirilmez; izinli OBJECT/ref ayrı. Generic type parametresi sayısı, generic specialization depth, array rank, TYPE copy traversal depth, inheritance path ve routine recursion ayrı metriklerdir.

8/32/64 kaynak yardımcı sınırları için yeni bir keyfi ortak sayısal dil sınırı seçilmedi. 9, 33, 65 düzeyli **sonlu** kayıtlar ile doğrudan/karşılıklı value cycle; deep copy, field init, layout, STR/JSON, cleanup yolları sınanır. Hedefte geçerli programı sessiz eksik kopyalamak yerine destekle veya açık kaynak/target tanısı üret. Bu testler henüz yürütülmedi.

## 4. Mevcut guard hedefi: D30-25 / N08

`WITH GUARD MAXITER/MAXMS/MAXSIZE` yeni R2 icadı değildir. Açık guard etkinse MAXITER gövde girişini sayar ve N+1 öncesi hata; MAXMS monotonic safe-point denetimi, blocking FFI zorla kesilmez; MAXSIZE provider byte kapasitesi. Aynı tür ve kapsam limitleri en sıkı değerle birleşir, farklı birimler birleştirilmez. İç içe bağımsız döngü sayaçları tek küresel sayaç haline gelmez. Guard kullanılmadığında gereksiz clock/counter/heap maliyeti yüklenmez. Mevcut CHECK tamsayı taşması için ayrıdır.

## 5. Uygulama kabul kapısı

Önceki P0–P8 / S-110 / S-030 / S-034 / S-582 ve R1 motor paritesi korunur. 40.000 ve daha uzun normal döngü; açık step guard; sonsuz loop dış test timeout; recursive 254/255/256 etkin aktivasyon; karşılıklı recursion; nested IF/DO/FOR; rank 1/255/256; deep TYPE; PP EXPANDLIMIT min/max, FOR/FOREACH/REPEAT; CLI nesting; MemoryRef kapasitesi; malformed input; tüm motorların hata ve normal sonuçları için pozitif/negatif vektör oluştur. Sonsuz loop testini dış harness timeout ile kesmek yeni dil semantiği değildir. Bütün testler gerçek çalıştırma kanıtı gerektirir; bu belge PASS üretmez.
