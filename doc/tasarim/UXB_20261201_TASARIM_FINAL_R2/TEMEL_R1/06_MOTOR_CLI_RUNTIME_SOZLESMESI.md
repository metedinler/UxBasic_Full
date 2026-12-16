# uXBasic — Altı motor, CLI, çalışma zamanı ve taşınabilirlik sözleşmesi (R1)

**Kapsam:** R1-06…12; D30-17/18/21/22/28, F30-01/03/09/10/12. Mevcut kaynak ile hedef ayrımı korunur. Aşağıdaki teknik gerçekleştirme yöntemleri, yeni zorunlu dil sözdizimi değil, mevcut tasarımın imalat seçenekleridir.

## 1. Ortak semantik, farklı fiziksel hedef

| Ürün yolu | Görevi | Kabul |
|---|---|---|
| AST | Kaynak düzeyi yorumlayıcı | Aynı tip/ifade/yan etki/ömrü; bağımsız karşılaştırma |
| MIR | Kanonik ara temsil yorumlayıcı | Verifier'dan geçen modül; açık sonuç ve tanı |
| AST-x64 | Mevcut doğrudan native yol | F30-01 gereği korunur; aynı dil sözleşmesi |
| MIR-x64 | Kanonik lowering + NASM/native runtime | Gerçek assembler/link/ABI ve yürütüm |
| JS | JavaScript artifact + uygun host/runtime | Node ve browser farklı provider profili |
| WAT/WASM | WAT metni + WASM binary + host runtime | WAT doğrula, binary üret ve gerçek instantiate/run; tek hedef ailesi |

Ortada tek tip/simge/operand/diagnostic kaydı, tek MIR sözleşmesi ve tek doğrulama otoritesi. Eski AST-x64 silinmez; legacy iç referans ve test yolları altı ürün yoluyla karıştırılmaz. 32-bit x86 emekliliği korunur; yeni C/C++ hedefi mevcut altı yerine geçmez. Fiziksel temsil ve native ABI farklı olabilir; aynı kaynak için sonuç, tür, yan etki sırası, hata, owner/lifetime ve belgelenmiş kaynak kuralı eşdeğer olmalıdır. Host OS değişkeni, saat, RNG, dosya ve ağ gibi dış girdiler sabit fixture ile karşılaştırılır.

## 2. Dil kapsamı ve kaynak matrisleri

`04_MOTOR_TAM_YUZEY_MATRISI.tsv` bütün birleşik kayıt adları için altı geçmiş sütun, altı hedef sütun taşır. Markdown aynı bilgiyi okunabilir biçimde sunar. Tarihsel 268 satırlık kaynak matrisi, güncel 341 surface kayıt kümesi ve 115 builtin kaydı birbirinin yerine geçmez. Eski source matrix `IMPLEMENTED` değeri bir arşiv iddiasıdır; yeniden çalıştırılmış PASS değildir. Yeni 487 ad/biçim sayısı; token, operator, alias, deyim, tip ve iç yardımcılar dahil birleşimdir, benzersiz public fonksiyon sayısı değildir. Kaynak `@` tokenı 96/64 uXm servis çağrısını uXBasic'e taşımaz. 2.505 kütüphane deklarasyonu ayrıca TSV'de ayrı kayıtlar olarak bulunur. Her overload, literal tipi, çağrı biçimi, generic arity, target capability ve host profili için kabul alt satırı üretilebilir; geniş aile kodu bu ayrıntıyı silmez.

| Sınıf | Uygulama yükümlülüğü |
|---|---|
| E (eşdeğer) | Tüm altı hedefte gerçek davranış; opcode veya ortak runtime/provider |
| R (runtime hassasiyet/temsil) | Gerçek hassasiyet ve özel değerler; yanlış daraltma yok |
| H (host) | Yetenek ve izinle gerçek sağlayıcı; yoksa açık ret |
| A (adres) | Adres alanı ve kökeni açık; platform dışına ham adres taşınmaz |
| P (provider) | Kütüphane ABI, sürüm, gerçek çağrı ve ömür |
| N (native) | Hedef mimari/ABI için gerçek yerel kod |
| C (compile-time) | Ortak frontend ve etkisi; runtime no-op uydurma yok |
| X / Q / I | Yasak/taşınamaz; tarihsel aidiyet belirsiz; iç öğe. Public başarı gibi gösterilmez. |

Bir özelliğin aynı semantiği sağlayan daha yavaş emülasyonu kabul edilebilir. Performans farkı ölçülür. Emülasyon, native paralelliği veya gerçek OS çağrısını sahte başarıya çeviremez. Yeni bir hedef desteği, hedefin fiziksel imkânsızlığını gizlemek değil, taşınabilir anlamını gerçek provider ile gerçekleştirmektir.

## 3. Hedef kısıtlarını çözme yöntemleri

| Sistem | AST/MIR/native | JS | WAT/WASM | Zorunlu sınır |
|---|---|---|---|---|
| I8…U32, BOOLEAN | Tipli width/signed işlem | Number ve açık bit genişliği/mask; BOOLEAN -1/0 | i32 + width/sign | WRAP/CHECK ve CINT/FIX/ROUND ortak |
| I64/U64 | 64-bit native | BigInt + signed/unsigned normalizasyon | i64; JS host bridge BigInt | 2^53 üstü Number'a düşme yok |
| TipN | Sentinel ve ortak aritmetik | Genişliğe uygun sentinel; BigInt gerekirse | i32/i64 + helper | K-E, işlem öncesi hatalı doygunluk yok |
| F32/F64 | IEEE ve dönüşüm politikası | Number + doğru F32 round helper | f32/f64 | NaN/INF, signed zero, hassasiyet/hata eşliği |
| F80/F128 | Native/yazılım runtime | Software binary precision veya WASM yardımcı modülü | Linear memory + yazılım runtime | F80 10-byte payload/16 stride korunur; F64 fallback yok |
| BIGI/BIGF/BIGD/BALL/RATIONAL | LIBTYPE/gerçek runtime | BIGI için BigInt veya aynı kesin provider; diğerleri gerçek precision runtime | Derlenmiş sayısal provider ve handle | Bellek, precision, rounding, BALL enclosure ve ABI ayrı |
| STRING/WSTRING | Yönetilen metin, foreign pointer ayrımı | UTF-16 host string'den kanonik UTF-8/UTF-16 birim yardımcıları | Linear memory descriptor + UTF codec | İç NUL, LEN/CPLEN, Unicode iterasyon aynı |
| ARRAY/TYPE/STRUCT/UNION | TypeLayout, gerçek rawData | ArrayBuffer/DataView/TypedArray veya yönetilen kayıt | Linear memory + stride/offset | ABI, PACK/ALIGN ve owner; FFI native layout yalnız uygun hedef |
| LIST/DICT/SET/ANY/OBJECT | Tipli owner, snapshot/live | Runtime koleksiyon/tutamaç | Runtime koleksiyon + linear memory | Sığ snapshot, STATIC, iterator cleanup |
| CLASS/INTERFACE/OOP | Vtable, tek G, alias/delete | JS runtime object veya canonical descriptor | Nesne descriptor/handle + dispatch tablosu | THIS/ME, ctor/dtor, offset, private erişim, gerçek ömür |
| PTR/REF/PEEK/POKE/MEM* | NATIVE ve VIRTUAL ayrımı | Buffer/DataView MemoryRef; Node native addon yalnız yetkili hostta | Linear memory offset; host handle/import | JS/WASM'da rastgele native OS adresi yok; ham pointer sorumluluğu programcı; REF güvenli sözleşme |
| CALL(DLL/API), CODEPTR | Gerçek native ABI ve imza | Node native addon/host broker veya taşınabilir provider | Typed import/export, function table veya WASI host | Browser doğrudan Win DLL yüklemez; uzak servis yerel pointer/ABI değildir |
| INLINE ham x64 | Gerçek native executable/bridge varsa | Portatif rutin/provider veya native host köprüsü | WAT/portable routine/provider; raw x64 doğrudan yok | Ham makine kodunun genel semantik çevirisi vaat edilmez |
| Dosya I/O | Native FS | Node fs; browser izinli File API/OPFS/virtual fs | WASI/host import, browser storage bridge | Yol, seek, binary, izin, ömür; erişim yoksa tanı |
| SHELL/EXEC/EXECS/RUN | OS süreç sağlayıcısı | Node child process veya yetkili host | Yetkili host process provider | Browser/WASI core keyfî OS süreç çalıştırmaz; uzak görev farklı provider |
| THREAD/PARALEL/TASK | Gerçek worker, join/cancel | Web Workers / Node worker_threads | WASM thread host/shared memory veya host worker | Gerçek paralellik; eşzamanlılık taklidi PASS değil, cancel/join ayrı |
| EVENT/PIPE/STREAM/OBSERVABLE | Task/iterator/owner | Event loop ve worker provider | Host event/stream bridge | Backpressure ve sıra, kapatma, iptal, gerçek asenkronluk |
| Konsol, klavye, saat | Native terminal | Node terminal veya browser adapter | Host console/import | INKEY nonblocking, GETKEY waiting; event loop'u kilitlemeden sözleşme; mümkün değilse açık ret |
| TABLE / bilimsel kütüphane | Gerçek native provider | JS/Node veya WASM derlemesi | Taşınabilir C/C++ provider ya da typed host | Şema, NULL/NaN, precision, gerçek provider testleri |
| Web/DOM/CANVAS/WEBGPU | Host API veya ayrı köprü | Doğrudan izinli browser provider | JS import/host bridge | Native konsol ortamında DOM varmış gibi yapma |
| PP/META | Ortak compiler host | Aynı üretilen program/artifact | Aynı üretilen program/artifact | Compile-time komutun WASM runtime opcode'u olması gerekmez |

### 3.1. Kademeli çözüm ilkesi (yeni backend değil)

1. Var olan kanonik MIR opcode'unu ve native hedef çözümünü bul. Aynı opcode için tekrar tip kuralı yazma.
2. Hedefte doğrudan eşdeğer işlem varsa kullan; yoksa aynı semantiği gerçekleştiren runtime yardımcı veya yazılım emülasyonu kullan.
3. Mevcut C/C++ kütüphane bağımlılığının hedef derlemesi mümkünse WASM provider üret. Derlenebilirlik, ABI, lisans ve test doğrulanmadan destek iddiası yok.
4. Native dış kaynak gerekirse tipli host imports/provider; parametre, buffer, sahiplik, error ve async bağlama doğrulanır. Native Win64 adresi wasm32 offset'i gibi kullanılamaz.
5. Host izni/işlevi yoksa yetenek tanısı; kullanıcıya gereken profile ilişkin açıklama. Yanlış sonuç, boş veri, 0, no-op veya F64'e sessiz indirgeme yok.

Bu sıra gerçek native raw assembly veya arbitrary pointer erişimini her tarayıcıda sağlamayı vaat etmez. Normal hesaplama, koleksiyon, OOP, kontrol akışı gibi portatif anlamların tüm altı yolda tamamlanması ise bağlayıcı hedeftir.

### 3.2. Dış teknik dayanaklar (1 Aralık araştırması)

Aşağıdaki kaynaklar platform imkanlarını doğrulamak için kullanılmıştır; uXBasic uygulamasının varlığına kanıt değildir.

- MDN, [Using the WebAssembly JavaScript API](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Using_the_JavaScript_API) ve [WebAssembly.Memory](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Memory): JS ile typed import/export ve linear memory paylaşımı, ArrayBuffer/SharedArrayBuffer mekanizması. Native süreç adresiyle aynı adres alanı değildir.
- MDN, [Agent communication and coordination](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Agent_communication_and_coordination): worker iletişimi ve browser shared memory için cross-origin isolation gereksinimleri; gerçek thread/atomik sağlayıcısının gerekliliği.
- WebAssembly/WASI, [WASI Capabilities](https://github.com/WebAssembly/WASI/blob/main/docs/Capabilities.md): host kaynakları capability/handle üzerinden; dosya, ağ, saat vb. sağlayıcının verdiği haklarla mümkündür. WASI host'un bütün native Windows API'lerini desteklediği anlamına gelmez.
- FLINT, [Introduction](https://flintlib.org/doc/guide/getting-started/introduction.html): arbitrary precision ve ball arithmetic gerçek kütüphane yetenekleri. uXBasic için GMP/MPFR/FLINT benzeri provider seçeneğini destekler; bu araştırma herhangi bir mevcut WASM build'in uXBasic'te çalıştığını kanıtlamaz.

## 4. CLI — mevcut sözleşmenin korunması

Kaynak `src/cli/cli_registry_adim41.fbs`: indeks 0..171, 172 dolu seçenek kaydı; `src/cli/cli_help.fbs:40–95`; `src/cli/cli_route_matrix.fbs:8–29`. Tam liste 03 belgesinde. IDE ve CLI aynı registry/route katmanını kullanır; `hlp` çıktısı gerçek seçenek desteği ile eşleşmeli. Registry'de removed/tarihsel kayıtlar bulunabilir. Bunlar yeniden etkinleştirilmez. CLI option adları, uXBasic çekirdek identifier `_` kuralının ayrı kanalıdır.

| Mevcut kaynak route / seçenek | Görevi | Kabul |
|---|---|---|
| `uxb lex kaynak` | Lexer token/diagnostics | Kaynak izi ve exit |
| `uxb par kaynak` | Parser syntax | AST/diagnostics |
| `uxb ast kaynak` | AST contract/JSON | Gerçek AST |
| `uxb sem kaynak` | Semantic/type/layout | Gerçek TypeRef |
| `uxb hir kaynak` | HIR envanteri | Kaynak HIR |
| `uxb mir kaynak` | MIR üretim/verifier | MIR üretimi yürütme ile aynı değil |
| `uxb int kaynak` | AST uyumlu interpreter varsayılan | F30, 11 Temmuz düzeltmesi |
| `--interpreter-backend=AST/MIR` | Açık yorumlayıcı seçimi | Gerçek seçilen backend ve çıktı |
| `uxb x64 kaynak --x64-mode=MIR --emit-x64-nasm --emit-x64-nasm-out out.asm` | Native MIR→NASM | ASM, mode ve diagnostics |
| `--x64-mode=AST` | Mevcut AST-x64 yolu | Gerçek AST emitter; F30-01 |
| `uxb jsw kaynak` / `--emit-js` | JS artifact | Node/browser profile ve runtime |
| `uxb wat kaynak` / `--emit-wat`, `--emit-wasm` | WAT/WASM üretimi | Gerçek WAT ve WASM doğrulaması |
| `uxb bld kaynak` | Native build | Gerçek obj/exe, araç hatası ve exit |
| `uxb run kaynak` | Runtime çalıştırma | Açık backend ve program sonucu |
| `uxb chk kaynak` | Tüm doğrulama | `--validate-all`, fail-fast sözleşmesi |
| `uxb fmt`, `map`, `doc`, `rel`, `mtx`, `hlp`, `ver` | Araç/rapor/yardım | Route ve artifact testi |
| `uxb @komutlar.uxcli` | CLI response-file | Kaynak `.uxcli`, quote, cycle, argüman ve hata |
| `--target` / `--stop-after` | Hedef ve faz | Sonraki fazı çalıştırmaz; geçersiz hedef ret |
| `--diag-format`, `--error-limit`, `--message-lang` | Tanı biçimi/sınır/dil | Hata kodu sabit; Türkçe UTF-8 mesaj, hata kaybolmaz |
| `--time-passes`, `--trace`, `--debug` | İzleme | Program stdout ile compiler log ayrılır |
| `--quiet` | Log azaltma | Gerçek hata/exit korunur |
| `--emit-*` ve `*-out` | Üretim tetikleyici ve çıktı yolu | Path tek başına gerçek artifact üretmiş sayılmaz |
| `--x64-mode`, `--codegen-source` | Native route/policy | Aynı kaynak kararını çoğaltmaz |
| `--extfp-strict`, `--enable-extfp-runtime`, `--extfp-runtime-dir` | Geniş sayı runtime | Provider/precision ve negatif test |
| `--artifact-root`, `--out-root`, `--run-id` | Build/çıktı kimliği | Path ve manifest ilişkisi |
| `--max-steps` | Yorumlayıcı çalışma sınırı | 0 sınırsız; N pozitifse adım bütçesi |
| `--task-workers` | Native worker sayısı | 1..1024, varsayılan CPU sayısı (help); runtime doğrulaması |
| `--virtual` | Sanal bellek yapılandırması | Registry örneği `--virtual=2M,16G`; tam sözleşme mevcut parser/runtime'dan, farklı bir limit icat edilmez |
| `--emit-x86`, `--target-x86` | Tarihsel emekli x86 | `CLI_TARGET_RETIRED`; x64'e sessiz yönlendirme yok |
| `--pp`, `--preprocessor` | Kaldırılmış A/B seçicisi | Removed; no-op yok |

Örnekler kaynak registry ve D30'dan alınmıştır; komutları bu oturumda çalıştırmadım. `--interpreter-backend=...` gibi değer biçimleri, registry/parser uyumuyla sınanır. D30-21 `uxb info --contract`, `uxb info --capabilities --json`, `--alloc-report`, `--effect-report` hedef CLI ekleridir; şu an hazır oldukları iddia edilmez. `--asm-only`, `--obj-only`, `--exe`, `--diag`, `--opt-report`, `-x` gibi tarihsel geliştirme yolları sözleşmede mevcut gerçek route ile karşılaştırılır; alias icat edilmez veya mevcut bağımlı komut kaldırılmaz. Registry/help/dispatch/IDE bağı aynı testle kapatılır.

## 5. Runtime yapılandırma ve limitler

| Alan | Normatif davranış |
|---|---|
| 255 çağrı sınırı | D30/F30: etkin iç içe kullanıcı rutin çağrısı; doğrudan/karşılıklı recursion; aşım açık tanı. PP expansion/compile instantiation ayrı. |
| `--max-steps` | CLI help'e göre yorumlayıcı adım bütçesi, 0 varsayılan sınırsız. Genel 40.000 zorunlu tur sınırı geri gelmez. Native instruction sayacı değildir. |
| `EXPANDLIMIT` | PP/META faz bütçesi, kaynak genişletme; runtime döngü veya recursion sınırı yerine geçmez. |
| `--task-workers` | Gerçek native worker sayısı; JS/WASM host worker limitleri ayrı provider. Adet ile eşzamanlılık ve görev bitişi karıştırılmaz. |
| `--virtual` ve NATIVE/VIRTUAL/AUTO | Belirli address space, origin ve provider; raw/native programcı sorumluluğu, güvenli REF/managed erişim owner denetimini korur. |
| `CHECK ... END CHECK` | Mevcut normal tamsayı overflow sistemi; 6105. Yeni OPTION OVERFLOW sistemi kurulmaz. TipN ve dönüşüm tanısı ayrı. |
| `FOR EACH` / STATIC / DO EACH | Tam sığ snapshot / mevcut bellek garantisi / live; zorunlu COW yok. Ham PTR bozarsa programcı sorumlu. |
| Görev yaşamı | S-146 Model D, LOCK/ATOMIC/MUTEX; scope/owner, cancellation vs completion, join ve cleanup. |
| Runtime profil | Host native/Node/browser/WASI, ABI, provider hash ve yetenekleri açık; tek runtime adı her ortamın aynı olduğu anlamına gelmez. |
| Hata/log | stdout/stderr/exit/diagnostics ayrımı; asıl ve suppressed hata kaybolmaz. |
| Limit birleştirme | N08: aynı tür, birim, kapsam içindeki daha sıkı sınır; bellek, süre, recursion, worker farklı. |
| Optimizasyon | Değer/yan etki/hata/ömrü korunur; kullanıcı garantileri gizli heap/işlem maliyetine dönüştürülmez. |

S-030 kaynak yaşamı, S-031 iterator ve S-034 verifier ön koşulları korunur. S-036/S-056/S-094 rawData/layout ve MemoryRef ayrımını iptal etme. S-085 JS BigInt ve wasm i64; S-079/091/092 F80 payload/stride ve format; S-107 Unicode; S-409 altı motor; S-666 x86 emekliliği. Native dış OS özellikleri, JS/WASM provider desteği ve platform izni ayrı capability alanlarıdır.

## 6. Kabul raporu

Her özellik/overload/host profili için aynı kayıt şeması:

```text
feature_id, spelling, role, signature, expected_type,
source_sha256, compiler_build_id, language_contract_id=R1,
mir_schema_version, runtime_abi_id, target, host, provider_hashes,
parse, semantic, lower, verify, emit, execute, expected, actual,
stdout, stderr, exit_code, diagnostic_code, lifetime_result,
positive_test_id, negative_test_id, artifact_paths, status
```

`REGISTERED`, `PLANNED`, `PARTIAL`, `UNVERIFIED`, `IMPLEMENTED-VERIFIED`, `UNSUPPORTED-HOST`, `RETIRED` birbirine karıştırılmaz. Kaynak satırı bulunması IMPLEMENTED-VERIFIED değildir. Gerçek test için compiler/runtime hash'leri, artifact, komut, gerçek stdout/stderr ve bağımsız oracle şarttır. WAT parse/validation ve wasm binary run iki ayrı kapıdır. Kütüphane declaration testinin yeterliliği: symbol resolve + imza/ABI + çağrı + lifecycle + hata. Hem provider olan hem olmayan hedef testi. Kapanmayan test açık iş olarak kalır, tasarım yeniden açılmaz.

### Ek: kaynakta doğrulanan üç runtime seçeneği

| Seçenek | Gerçek kaynak hükmü | Kaynak |
|---|---|---|
| `--virtual=2M,16G` | Program başında RAM[,DISK] sanal alanı. VIRTUAL deyimi runtime'da yeniden yapılandırabilir. `VMemInit` mevcut kaynakta varsayılan RAM 1048576, disk 0, alt RAM sınırı 65536; yeniden yapılandırma önceki içeriği korumaz. Disk uzantısı başarısızlığı hata sonucudur. | `cli_registry_adim41.fbs:1916–1926`, `main_program_entry.fbs:266–268`, `runtime/memory_vm.fbs:186–212` |
| `--max-steps 100000` | AST run ve canonical MIR için isteğe bağlı adım bütçesi. Varsayılan 0. Mevcut parser en çok 18 basamaklı rakam dizisini kabul eder; negatif veya geçersiz biçim exit 2. Native derlemelerde bu bütçe geçerli değildir. | `main_program_entry.fbs:468–484`, `common/step_budget.fbs`, registry 1928–1938 |
| `--task-workers 4` | 1..1024, iki x64 yolunun native SPAWN worker sayısına gömülür; verilmezse AUTO. Registry sözleşmesinde runtime `UXB_TASK_WORKERS` ortam değeri gömülü değerden önceliklidir. Yorumlayıcılarda senkron referans davranışı gerçek paralellik iddiası değildir. | `main_program_entry.fbs:486–506`, registry 1940–1950 |

Sanal adresleme için eski helper'ların sentinel dönüşü (örneğin `VMemPeekQ` sınır dışı yolda 0 döndürüyor) tek başına public güvenli erişim sözleşmesinin tamamlandığı anlamına gelmez. S-036/S-056/S-094 ve D30 ham/güvenli ayrımı uygulanır; public tanı zinciri kaynak düzeyinde izlenir. Kaynakta doğrulanan başlangıç sınırları ile yeni hedeflerin bütün hostlarda sağlayıcı yeterliliği ayrı tutulur.
