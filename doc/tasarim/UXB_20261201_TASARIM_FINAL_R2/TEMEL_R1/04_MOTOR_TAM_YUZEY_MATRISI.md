# Altı motor — kaynak envanteri, eski durum ve hedef kabul matrisi

**2026-12-01 / R1.** Bu tabloda eski matristeki durum metinleri olduğu gibi tutulur. Bunlar yeni PASS değil; güncel kodun derlenip yürütülmesiyle doğrulanacak. Hedef sütunları bir imalat yükümlülüğüdür, mevcut destek iddiası değildir. WAT ve WASM ayrı artifact doğrulaması, tek yürütme ailesidir.

Kaynak kod işaretleri: S = `src/surface/uxb_surface_registry.fbs::UXBSurfaceKnown`; L = `src/parser/lexer/lexer_keyword_table.fbs` satırı; B = `src/type_binding/type_builtin_registry.fbs` satırı; P = `src/parser/parser/parser_stmt_registry.fbs` satırı; T = `src/type_binding/type_kinds.fbs` satırı; H = arşivdeki `docs/matrix/UXB_KEYWORD_LAYER_MATRIX.csv` kayıt ID'si; D = D30/F30 ve önceki hedef sözleşme ek yüzeyi. `?` eşleşen eski kayıt yok. Aynı adın birden çok rolü olabilir, rol bazında test edilir. Eski 268 satırlık tablo yeni yüzeyi tam temsil etmez. Kütüphane API'leri ayrı TSV'de.

**Hedef kodları:** E = eşdeğer dil davranışı zorunlu (doğrudan veya runtime); R = hassasiyet/temsil sağlayıcısı zorunlu; H = yetkili host/provider varsa gerçek işlev, yoksa açık ret; A = adres alanı/owner sözleşmesine bağlı; P = gerçek kütüphane sağlayıcısı; N = native hedef kodu; C = ortak compile-time/sözdizimi, bağımsız runtime opcode gerektirmez; B = hedefe özel artifact; I = internal; X = o biçim yasak/taşınamaz; Q = aidiyet veya tarihsel kayıt çözülmeden public kabul yok. Bir X/Q, mevcut hedef özelliği kaldırma yetkisi değildir. Koşullu H/A/P için olumlu sağlayıcı testi ve eksik sağlayıcı negatif testi ayrı tutulur. `VAL` ve `IFF` gibi çok anlamlı yüzeyler bağlama göre sınanır. Matrix'teki tarihsel ad/surface kaydı tek başına dil kararına dönüşmez.

**487 benzersiz ad/biçim** (341 surface adı, 115 builtin kuralı, 241 lexer adı, 93 dispatch/alt biçim, 41 iç tip kayıt adı, 268 tarihsel satır ve hedef ekleri; kümeler örtüşür).

| Öğe | Tür | Kaynak | AST | MIR | AST-x64 | MIR-x64 | JS | WAT/WASM | Çözüm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ! | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| != | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| % | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-187 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| %= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-188 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| & | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-189 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| && | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| &= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-190 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ( | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-191 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ) | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-192 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| * | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ** | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| **= | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| *= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-194 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| + | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ++ | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-196 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| += | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-197 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| , | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-198 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| - | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-199 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| -- | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-200 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| -= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-201 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| . | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-202 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| .AST.JSON | FILE_EXTENSION | S,H:UXB-SURFACE-118 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .BAS | FILE_EXTENSION | S,H:UXB-SURFACE-119 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .BI | FILE_EXTENSION | S,H:UXB-SURFACE-120 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .H | FILE_EXTENSION | S,H:UXB-SURFACE-121 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .HX | FILE_EXTENSION | S,H:UXB-SURFACE-122 | Q | Q | Q | Q | Q | Q | Tarihsel dosya kaydı; .hx yeni başlık hedefi değil, .uxm ayrı dil aidiyeti. |
| .JS | FILE_EXTENSION | S,H:UXB-SURFACE-123 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .JSON | FILE_EXTENSION | S,H:UXB-SURFACE-124 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .MIR.JSON | FILE_EXTENSION | S,H:UXB-SURFACE-125 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .UXB | FILE_EXTENSION | S,H:UXB-SURFACE-126 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .UXBASIC | FILE_EXTENSION | S,H:UXB-SURFACE-127 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .UXM | FILE_EXTENSION | S,H:UXB-SURFACE-128 | Q | Q | Q | Q | Q | Q | Tarihsel dosya kaydı; .hx yeni başlık hedefi değil, .uxm ayrı dil aidiyeti. |
| .UXMH | FILE_EXTENSION | S,H:UXB-SURFACE-129 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .WASM | FILE_EXTENSION | S,H:UXB-SURFACE-130 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| .WAT | FILE_EXTENSION | S,H:UXB-SURFACE-131 | C | C | C | C | C | C | Dosya/araç sözleşmesi, runtime opcode değil; .HX/.UXM gibi tarihsel kayıtlar yeni public biçim kabulü değildir. |
| / | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-203 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| /= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-204 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| : | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-205 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| < | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-206 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| << | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-207 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| <<= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-208 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| <= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-209 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| <> | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-210 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| = | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-211 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| == | LEXICAL | S | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| > | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-212 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| >= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-213 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| >> | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-214 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| >>= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-215 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ? | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| @ | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-216 | Q | Q | Q | Q | Q | Q | Token kaydı; 96/64 uXm servis biçimleri uXBasic hedefi DEĞİL. Başka belgeli @ bağlamları ayrı tutulur. |
| ABI | DIRECTIVE | S,L:179 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ABS | BUILTIN_FUNCTION | S,L:201,B:43,H:UXB-SURFACE-001 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ABSTRACT | DIRECTIVE | S,L:179,P:145,H:UXB-SURFACE-058 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ABSTRACT CLASS | STATEMENT | P:145 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ACTOR CLASS | PROCEDURE_OOP | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ADAPT | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ALIAS | DIRECTIVE | S,L:183,P:154,H:UXB-SURFACE-059 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ALIGN | DIRECTIVE | S,L:179 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| AND | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-217 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ANDALSO | OPERATOR / bağlamsal biçim | L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| ANY | TYPE/STRUCTURE | T:29 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ARCHIVE | RUNTIME_LIBRARY | S,H:UXB-SURFACE-142 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| ARRAY | TYPE/STRUCTURE | S,L:199,T:26,H:UXB-SURFACE-054 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| AS | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-102 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ASC | BUILTIN_FUNCTION | S,L:201,B:37,H:UXB-SURFACE-002 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ASSERT | BASIC_STATEMENT | S,L:169,P:131,H:UXB-SURFACE-113 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ATN | BUILTIN_FUNCTION | S,L:201,B:47,H:UXB-SURFACE-003 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ATOMIC | BUILTIN_TASK | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| AUDIO | RUNTIME_LIBRARY | S,H:UXB-SURFACE-143 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| BALL | TYPE/STRUCTURE | S,L:195,B:79,T:20,H:UXB-SURFACE-249 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BASE | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| BIGD | TYPE/STRUCTURE | S,L:195,B:78,T:19,H:UXB-SURFACE-250 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BIGF | TYPE/STRUCTURE | S,L:195,B:77,T:18,H:UXB-SURFACE-251 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BIGI | TYPE | D | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BIGINIT | BUILTIN | B:74 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BIGINT | TYPE/STRUCTURE | T:17 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| BOOLEAN | TYPE/STRUCTURE | S,L:195,T:4,H:UXB-SURFACE-252 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| BORROWED | DECLARATION | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| BREAK | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| BREAK VALUE | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| BROWSER | RUNTIME_LIBRARY | S,H:UXB-SURFACE-144 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| BYREF | DIRECTIVE | S,L:195,H:UXB-SURFACE-060 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| BYTE | DATA_TYPE | S,H:UXB-SURFACE-253 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| BYVAL | DIRECTIVE | S,L:195,H:UXB-SURFACE-061 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| CALL | BASIC_STATEMENT | S,L:177,P:115,H:UXB-SURFACE-234 | E | E | E | E | E | E | Normal uXBasic çağrısı tüm altıda; CALL(DLL/API) gerçek native/host capability ile ayrı test. |
| CANCEL | BUILTIN_TASK | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| CANVAS | RUNTIME_LIBRARY | S,H:UXB-SURFACE-145 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| CASE | BASIC_STATEMENT | S,L:167,H:UXB-SURFACE-080 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| CASTPTR | BUILTIN | B:71 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| CATCH | BASIC_STATEMENT | S,L:169,H:UXB-SURFACE-114 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CDBL | BUILTIN_FUNCTION | S,L:203,B:61,H:UXB-SURFACE-004 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CDECL | DIRECTIVE | S,L:195,H:UXB-SURFACE-062 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| CHECK | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| CHR | BUILTIN_FUNCTION | S,L:201,B:38,H:UXB-SURFACE-005 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CIMP | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| CINT | BUILTIN_FUNCTION | S,L:203,B:58,H:UXB-SURFACE-006 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CLASS | TYPE/STRUCTURE | S,L:179,P:144,T:31,H:UXB-SURFACE-235 | E | E | E | E | E | E | Gerçek OOP nesne kimliği, dispatch, layout/owner ve tek G; ACTOR CLASS ayrı worker sözleşmesi. |
| CLNG | BUILTIN_FUNCTION | S,L:203,B:59,H:UXB-SURFACE-007 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CLOSE | BASIC_STATEMENT | S,L:187,P:170,H:UXB-SURFACE-132 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| CLS | BASIC_STATEMENT | S,L:189,P:176,H:UXB-SURFACE-133 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| CODEPTR | BUILTIN_FUNCTION | S,L:201,B:106,H:UXB-SURFACE-163 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| CODEVAR | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| COLOR | BASIC_STATEMENT | S,L:189,P:175,H:UXB-SURFACE-134 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| CONST | BASIC_STATEMENT | S,L:179,P:137,H:UXB-SURFACE-103 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CONSTRUCTOR | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-236 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CONTINUE | BASIC_STATEMENT | S,L:175,P:127 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| COS | BUILTIN_FUNCTION | S,L:201,B:45,H:UXB-SURFACE-008 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CRYPTO | RUNTIME_LIBRARY | S,H:UXB-SURFACE-146 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| CSNG | BUILTIN_FUNCTION | S,L:203,B:60,H:UXB-SURFACE-009 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CSRLIN | BUILTIN | B:125 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| CURL | RUNTIME_LIBRARY | S,H:UXB-SURFACE-147 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| DATA_PARALLEL | PROCEDURE_OOP | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| DEC | BUILTIN_FUNCTION | S,L:205,P:178,H:UXB-SURFACE-164 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DECLARE | BASIC_STATEMENT | S,L:177,P:134,H:UXB-SURFACE-237 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DECORATOR | BUILTIN_FUNCTION | S,L:179,H:UXB-SURFACE-010 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DEFBYT | BASIC_STATEMENT | S,L:185,P:161,H:UXB-SURFACE-104 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFDBL | BASIC_STATEMENT | S,L:185,P:158,H:UXB-SURFACE-105 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFEXT | BASIC_STATEMENT | S,L:185,P:159,H:UXB-SURFACE-106 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFINT | BASIC_STATEMENT | S,L:185,P:155,H:UXB-SURFACE-107 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFLNG | BASIC_STATEMENT | S,L:185,P:156,H:UXB-SURFACE-108 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFSNG | BASIC_STATEMENT | S,L:185,P:157,H:UXB-SURFACE-109 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DEFSTR | BASIC_STATEMENT | S,L:185,P:160,H:UXB-SURFACE-110 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| DELETE | BASIC_STATEMENT | S,L:179,P:132,H:UXB-SURFACE-238 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DERIVE | DECLARATION | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| DESTRUCTOR | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-239 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICT | BASIC_STATEMENT | S,L:199,H:UXB-SURFACE-055 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| DICT OF K,V | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| DICTCLEAR | BUILTIN | B:100 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICTGET | BUILTIN | B:98 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICTHAS | BUILTIN | B:97 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICTLEN | BUILTIN | B:96 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICTNEW | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| DICTSET | BUILTIN | B:99 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DICT_NEW | BUILTIN | B:109 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DIM | BASIC_STATEMENT | S,L:179,P:138,H:UXB-SURFACE-111 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DLL_HANDLE | TYPE/STRUCTURE | T:34 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| DO | BASIC_STATEMENT | S,L:175,P:122,H:UXB-SURFACE-081 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| DO EACH | STATEMENT | P:122,D | E | E | E | E | E | E | Canlı, belgeli sağlayıcı mutasyon kuralı. |
| EACH | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-082 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| EFFECTS | DIAGNOSTIC_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ELSE | BASIC_STATEMENT | S,L:167,H:UXB-SURFACE-083 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ELSEIF | BASIC_STATEMENT | S,L:167,H:UXB-SURFACE-084 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| END | BASIC_STATEMENT | S,L:167,P:128,H:UXB-SURFACE-085 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| END CHECK | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ENSURES | DIAGNOSTIC_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ENUM | BASIC_STATEMENT | S,L:179,P:149 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| EOF | BUILTIN_FUNCTION | S,L:201,B:111,H:UXB-SURFACE-011 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| EQA | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| EQV | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| ERRPATH | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ERRVAR | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| EVENT | BUILTIN_FUNCTION | S,L:171,P:196,H:UXB-SURFACE-012 | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| EXCLUDE | PROCEDURE_OOP | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| EXEC | BUILTIN | D | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| EXECS | BUILTIN | D | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| EXIT | BASIC_STATEMENT | S,L:175,P:126,H:UXB-SURFACE-086 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| EXP | BUILTIN_FUNCTION | S,L:201,B:49,H:UXB-SURFACE-013 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| F128 | TYPE/STRUCTURE | S,L:195,B:76,T:16,H:UXB-SURFACE-254 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| F32 | TYPE/STRUCTURE | S,L:195,T:13,H:UXB-SURFACE-255 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| F64 | TYPE/STRUCTURE | S,L:195,T:14,H:UXB-SURFACE-256 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| F80 | TYPE/STRUCTURE | S,L:195,B:75,T:15,H:UXB-SURFACE-257 | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| FALSE | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| FILE_HANDLE | TYPE/STRUCTURE | T:35 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| FINAL | DIRECTIVE | S,L:179,P:146,H:UXB-SURFACE-063 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| FINAL CLASS | STATEMENT | P:146 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| FINALLY | BASIC_STATEMENT | S,L:169,H:UXB-SURFACE-115 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| FIX | BUILTIN_FUNCTION | S,L:203,B:122,H:UXB-SURFACE-014 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| FOR | BASIC_STATEMENT | S,L:175,P:120,H:UXB-SURFACE-087 | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| FOR AWAIT | CONTROL_FLOW | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| FOR EACH | STATEMENT | P:120,D | E | E | E | E | E | E | Tam sığ başlangıç değer snapshot; owner/close. |
| FOR EACH STATIC | CONTROL_FLOW | D | E | E | E | E | E | E | Kopyasız mevcut bellek, programcı değişmezlik ve ömür garantisi. |
| FRIEND | DIRECTIVE | S,L:181,H:UXB-SURFACE-064 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| FUNCTION | BASIC_STATEMENT | S,L:177,P:136,H:UXB-SURFACE-240 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| FUNCTION_PTR | TYPE/STRUCTURE | T:33 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| GET | BASIC_STATEMENT | S,L:187,P:171,H:UXB-SURFACE-135 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| GETKEY | BUILTIN_FUNCTION | S,L:201,B:123,H:UXB-SURFACE-015 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| GOSUB | BASIC_STATEMENT | S,L:177,P:124,H:UXB-SURFACE-088 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| GOTO | BASIC_STATEMENT | S,L:177,P:123,H:UXB-SURFACE-089 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| GRAPHICS | RUNTIME_LIBRARY | S,H:UXB-SURFACE-148 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| HTTP | RUNTIME_LIBRARY | S,H:UXB-SURFACE-149 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| I16 | TYPE/STRUCTURE | S,L:195,T:7,H:UXB-SURFACE-258 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| I16N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| I32 | TYPE/STRUCTURE | S,L:195,T:9,H:UXB-SURFACE-259 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| I32N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| I64 | TYPE/STRUCTURE | S,L:195,T:11,H:UXB-SURFACE-260 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| I64N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| I8 | TYPE/STRUCTURE | S,L:195,T:5,H:UXB-SURFACE-261 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| I8N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| IDA | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| IDB | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| IF | BASIC_STATEMENT | S,L:167,P:118,H:UXB-SURFACE-090 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| IFF | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| IMAGE | RUNTIME_LIBRARY | S,H:UXB-SURFACE-150 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| IMMUTABLE | DIRECTIVE | S,L:181,H:UXB-SURFACE-065 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| IMP | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| IMPLEMENTS | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-241 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| IMPORT | DIRECTIVE | S,L:179,P:165,H:UXB-SURFACE-066 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| IN | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-091 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| INC | BUILTIN_FUNCTION | S,L:205,P:177,H:UXB-SURFACE-165 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| INCLUDE | DIRECTIVE | S,L:179,P:163,H:UXB-SURFACE-067 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| INF | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| INJECT | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| INKEY | BUILTIN_FUNCTION | S,L:201,B:124,H:UXB-SURFACE-016 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| INLINE | BUILTIN_FUNCTION | S,L:193,P:114,H:UXB-SURFACE-017 | H | H | N | N | H | H | Ham x64 bloğu yalnız uygun native ABI/gerçek köprü; JS/WASM doğrudan x64 çalıştırmaz. Portatif alternatif veya doğrulanmış host sağlayıcı yoksa ret. REM %%MIR INLINE ayrı compile-time politikası. |
| INPUT | BASIC_STATEMENT | S,L:187,B:67,P:167,H:UXB-SURFACE-136 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| INPUTF | STATEMENT | P:168 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| INSTR | BUILTIN | B:36 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| INT | BUILTIN_FUNCTION | S,L:201,B:55,H:UXB-SURFACE-018 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| INTERFACE | TYPE/STRUCTURE | S,L:179,P:148,T:32,H:UXB-SURFACE-242 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| INVARIANT | DIAGNOSTIC_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| IS | BASIC_STATEMENT | S,L:167,H:UXB-SURFACE-092 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ISANY | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ISFINITE | BUILTIN_FUNCTION | S,B:134 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ISINF | BUILTIN_FUNCTION | S,B:133 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ISNAN | BUILTIN_FUNCTION | S,B:132 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| JOIN | BUILTIN_TASK | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| JSON | RUNTIME_LIBRARY | S,H:UXB-SURFACE-151 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| JS_OBJECT | TYPE/STRUCTURE | T:36 | H | H | H | H | H | H | Hedef nesnesi yalnız gerçek sağlayıcı/bridge varsa; diğer hedefte açık ret. |
| LBOUND | BUILTIN_FUNCTION | S,B:115 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LCASE | BUILTIN_FUNCTION | S,L:201,B:62,H:UXB-SURFACE-019 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LEFT | BUILTIN | B:33 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LEN | BUILTIN_FUNCTION | S,L:201,B:29,H:UXB-SURFACE-020 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LIBTYPE | STATEMENT | L:179,P:164,D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| LIST | BASIC_STATEMENT | S,L:199,H:UXB-SURFACE-056 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| LIST OF T | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| LISTADD | BUILTIN | B:93 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LISTCLEAR | BUILTIN | B:95 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LISTGET | BUILTIN | B:91 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LISTLEN | BUILTIN | B:90 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LISTNEW | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| LISTREMOVE | BUILTIN | B:94 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LISTSET | BUILTIN | B:92 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LIST_NEW | BUILTIN | B:108 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LLAMA | RUNTIME_LIBRARY | S,H:UXB-SURFACE-152 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| LOCATE | BASIC_STATEMENT | S,L:189,P:174,H:UXB-SURFACE-137 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| LOCK | BASIC_STATEMENT | S | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| LOF | BUILTIN_FUNCTION | S,L:201,B:112,H:UXB-SURFACE-021 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| LOG | BUILTIN_FUNCTION | S,L:201,B:48,H:UXB-SURFACE-022 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LOOP | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-093 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| LPTR | BUILTIN_FUNCTION | S,L:201,B:107,H:UXB-SURFACE-166 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| LTRIM | BUILTIN_FUNCTION | S,L:201,B:65,H:UXB-SURFACE-023 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| LUA | RUNTIME_LIBRARY | S,H:UXB-SURFACE-153 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| MAGIC | BUILTIN_FUNCTION | S,L:179,H:UXB-SURFACE-024 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| MAIN | DIRECTIVE | S,L:183,P:152,H:UXB-SURFACE-186 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| MATCH | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| MATH | RUNTIME_LIBRARY | S,H:UXB-SURFACE-154 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| MEMCOPY | BUILTIN_FUNCTION | S | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMCOPYB | BUILTIN_FUNCTION | S,L:205,P:184,H:UXB-SURFACE-167 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMCOPYD | BUILTIN_FUNCTION | S,L:205,P:188,H:UXB-SURFACE-168 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMCOPYQ | BUILTIN_FUNCTION | S,L:205,P:194 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMCOPYW | BUILTIN_FUNCTION | S,L:205,P:187,H:UXB-SURFACE-169 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMFILL | BUILTIN_FUNCTION | S | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMFILLB | BUILTIN_FUNCTION | S,L:205,P:185,H:UXB-SURFACE-170 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMFILLD | BUILTIN_FUNCTION | S,L:205,P:190,H:UXB-SURFACE-171 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMFILLQ | BUILTIN_FUNCTION | S,L:205,P:195 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| MEMFILLW | BUILTIN_FUNCTION | S,L:205,P:189,H:UXB-SURFACE-172 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| METHOD | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-243 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| MID | BUILTIN_FUNCTION | S,L:201,B:35,H:UXB-SURFACE-025 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| MIXIN | BUILTIN_FUNCTION | S,L:179,H:UXB-SURFACE-026 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| MOD | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-218 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| MODULE | DIRECTIVE | S,L:183,P:151,H:UXB-SURFACE-068 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| MUTABLE | DIRECTIVE | S,L:181,H:UXB-SURFACE-069 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| MUTEX | TYPE/STRUCTURE | T:41,D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| NAMESPACE | DIRECTIVE | S,L:183,P:150,H:UXB-SURFACE-070 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| NAN | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| NAND | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NATIVE | BUILTIN_FUNCTION | S,L:205 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| NCIMP | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NEW | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-244 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| NEXT | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-094 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| NIMP | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NONE | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| NOR | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NOT | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-219 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| NOTA | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NOTB | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| NULL | TYPE/STRUCTURE | T:44 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| NXOR | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| OBJECT | TYPE/STRUCTURE | S,L:195,T:27,H:UXB-SURFACE-262 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| OBSERVABLE | TYPE | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| OBSERVABLE OF T | DECLARATION | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| OFF | BUILTIN_FUNCTION | S,L:171,P:202,H:UXB-SURFACE-027 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OFFSETOF | BUILTIN_FUNCTION | S,L:201,B:81,H:UXB-SURFACE-173 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OLD | DIAGNOSTIC_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ON | BUILTIN_FUNCTION | S,L:171,P:201,H:UXB-SURFACE-028 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ONE | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ONNX | RUNTIME_LIBRARY | S,H:UXB-SURFACE-155 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| OPEN | BASIC_STATEMENT | S,L:187,P:169,H:UXB-SURFACE-138 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| OPERATOR | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-245 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OPTION | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| OPTION OF T | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| OR | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-220 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ORELSE | OPERATOR / bağlamsal biçim | L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| OS | RUNTIME_LIBRARY | S,H:UXB-SURFACE-156 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| OUTPATH | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OUTVAR | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OVERRIDE | BUILTIN_FUNCTION | S,L:179,H:UXB-SURFACE-029 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| OWNED | DECLARATION | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| PACK | DIRECTIVE | S,L:179 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| PARALEL | BUILTIN_FUNCTION | S,L:171,P:198,H:UXB-SURFACE-030 | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| PARALLEL | builtin_function | H:UXB-SURFACE-031 | X | X | X | X | X | X | Aktif yeni public hedef değil; D30/F30 veya son kullanıcı kararı. |
| PEEK | BUILTIN_FUNCTION | S,L:205,B:82 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PEEKB | BUILTIN_FUNCTION | S,L:205,B:83,H:UXB-SURFACE-174 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PEEKD | BUILTIN_FUNCTION | S,L:205,B:89,H:UXB-SURFACE-175 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PEEKQ | BUILTIN_FUNCTION | S,L:205,B:113 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PEEKS | BUILTIN_FUNCTION | S,L:205 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PEEKW | BUILTIN_FUNCTION | S,L:205,B:84,H:UXB-SURFACE-176 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PIPE | BUILTIN_FUNCTION | S,L:171,P:199,H:UXB-SURFACE-032 | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| POKE | BUILTIN_FUNCTION | S,L:205,P:183,H:UXB-SURFACE-177 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POKEB | BUILTIN_FUNCTION | S,L:205,P:180,H:UXB-SURFACE-178 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POKED | BUILTIN_FUNCTION | S,L:205,P:182,H:UXB-SURFACE-179 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POKEQ | BUILTIN_FUNCTION | S,L:205,P:193 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POKES | BUILTIN_FUNCTION | S,L:205,P:186,H:UXB-SURFACE-180 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POKEW | BUILTIN_FUNCTION | S,L:205,P:181,H:UXB-SURFACE-181 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| POS | BUILTIN | B:126 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| PREFER | PROCEDURE_OOP | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| PRINT | BASIC_STATEMENT | S,L:187,P:113,H:UXB-SURFACE-139 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| PRIVATE | DIRECTIVE | S,L:181,H:UXB-SURFACE-071 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| PROLOG | RUNTIME_LIBRARY | S,H:UXB-SURFACE-157 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| PROPERTY | BASIC_STATEMENT | S,L:179,H:UXB-SURFACE-246 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| PROTECTED | DIRECTIVE | S,L:181,H:UXB-SURFACE-072 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| PTR | TYPE/STRUCTURE | S,L:195,B:70,T:23,H:UXB-SURFACE-263 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PTR TO T | DECLARATION | D | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| PUBLIC | DIRECTIVE | S,L:181,H:UXB-SURFACE-073 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| PUT | BASIC_STATEMENT | S,L:187,P:172,H:UXB-SURFACE-140 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| RANDOMIZE | BUILTIN_FUNCTION | S,L:203,P:179,H:UXB-SURFACE-033 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| RATIONAL | TYPE | D | R | R | R | R | R | R | Doğru hassasiyet ve özel değerler; mevcut LIBTYPE/runtime provider, software precision; sessiz F64 fallback yok. |
| READONLY | DIRECTIVE | S,L:181,H:UXB-SURFACE-074 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| REDIM | BASIC_STATEMENT | S,L:179,P:140,H:UXB-SURFACE-112 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| REF | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| REF TO T | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| REF(a) | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| REGEX | RUNTIME_LIBRARY | S,H:UXB-SURFACE-158 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| RENAME | PROCEDURE_OOP | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| REQUIRES | DIAGNOSTIC_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| RESTRICTED | DIRECTIVE | S,L:181,H:UXB-SURFACE-075 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| RESULT | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| RESULT OF T,E | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| RETURN | BASIC_STATEMENT | S,L:177,P:125,H:UXB-SURFACE-095 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| RIGHT | BUILTIN | B:34 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| RND | BUILTIN_FUNCTION | S,L:203,B:52,H:UXB-SURFACE-034 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ROL | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-221 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ROR | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-222 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ROUND | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| RTRIM | BUILTIN_FUNCTION | S,L:201,B:66,H:UXB-SURFACE-035 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| RUN | BUILTIN | D | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| RUNPATH | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SADD | BUILTIN_FUNCTION | S,L:201,B:73,H:UXB-SURFACE-182 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| SEALED | DIRECTIVE | S,L:179,P:147,H:UXB-SURFACE-076 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| SEALED CLASS | STATEMENT | P:147 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SEEK | BASIC_STATEMENT | S,L:187,P:173,H:UXB-SURFACE-141 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| SELECT | BASIC_STATEMENT | S,L:167,P:119,H:UXB-SURFACE-096 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SERVER | RUNTIME_LIBRARY | S,H:UXB-SURFACE-159 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| SET | BASIC_STATEMENT | S,L:199,H:UXB-SURFACE-057 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| SET OF T | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| SETADD | BUILTIN | B:103 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SETCLEAR | BUILTIN | B:105 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SETHAS | BUILTIN | B:102 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SETLEN | BUILTIN | B:101 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SETNEW | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| SETNEWOFFSET | BUILTIN_FUNCTION | S,L:205,P:191,H:UXB-SURFACE-183 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| SETREMOVE | BUILTIN | B:104 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SETSTRINGSIZE | BUILTIN_FUNCTION | S,L:201,P:162,H:UXB-SURFACE-036 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SET_NEW | BUILTIN | B:110 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SGN | BUILTIN_FUNCTION | S,L:201,B:54,H:UXB-SURFACE-037 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SHADOW | DECLARATION | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| SHELL | BASIC_STATEMENT | S,L:193,P:116 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| SHL | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-223 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SHR | EXPRESSION_OPERATOR | S,L:191,H:UXB-SURFACE-224 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SIHIRLIMETOT | builtin_function | H:UXB-SURFACE-038 | X | X | X | X | X | X | Aktif yeni public hedef değil; D30/F30 veya son kullanıcı kararı. |
| SIN | BUILTIN_FUNCTION | S,L:201,B:44,H:UXB-SURFACE-039 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SIZEOF | BUILTIN_FUNCTION | S,L:201,B:80,H:UXB-SURFACE-184 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SLOT | BUILTIN_FUNCTION | S,L:171,P:200,H:UXB-SURFACE-040 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SPACE | BUILTIN_FUNCTION | S,L:201,H:UXB-SURFACE-041 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SPAWN | BUILTIN_TASK | L:173,D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| SQLITE | RUNTIME_LIBRARY | S,H:UXB-SURFACE-160 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| SQR | BUILTIN_FUNCTION | S,L:203,B:50,H:UXB-SURFACE-042 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SQRT | BUILTIN_FUNCTION | S,L:201,B:51,H:UXB-SURFACE-043 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| STATIC | DIRECTIVE | S,L:179,P:139,H:UXB-SURFACE-077 | C | C | C | C | C | C | Bağlamsal bildirim/iterasyon politikası; STATIC değişken ömrü ve FOR EACH STATIC kopyasız çalışma ayrı test. |
| STDCALL | DIRECTIVE | S,L:195,H:UXB-SURFACE-078 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| STEP | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-097 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| STR | BUILTIN_FUNCTION | S,L:201,B:32,H:UXB-SURFACE-044 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| STREAM | TYPE | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| STREAM OF T | DECLARATION | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| STRING | TYPE/STRUCTURE | S,L:201,B:130,T:21,H:UXB-SURFACE-264 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| STRINGX | RUNTIME_LIBRARY | S,H:UXB-SURFACE-161 | P | P | P | P | P | P | LIBTYPE/bağlı kütüphane provider; her API için imza, target ve test. |
| STRPTR | TYPE/STRUCTURE | S,L:195,B:68,T:24,H:UXB-SURFACE-045 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| STRUCT | BASIC_STATEMENT | S,L:179,P:142 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| SUB | BASIC_STATEMENT | S,L:177,P:135,H:UXB-SURFACE-247 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| SUPER | PROCEDURE_OOP | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| TABLE | TYPE | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| TABLE OF T | DECLARATION | D | P | P | P | P | P | P | Ortak iterator/task/event/typed provider sözleşmesi; gerçek source, kapanış, cancellation, buffer ve hedef testi. |
| TAN | BUILTIN_FUNCTION | S,L:201,B:46,H:UXB-SURFACE-046 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TASK | TYPE/STRUCTURE | S,L:197,T:38 | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| TASK OF T | DECLARATION | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| TASKGROUP | TYPE/STRUCTURE | S,L:197,T:39 | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| TASKGROUP.ADD | BUILTIN_TASK | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| TASKSCOPE | CONTROL_FLOW | D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| THEN | BASIC_STATEMENT | S,L:167,H:UXB-SURFACE-098 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| THREAD | BUILTIN_FUNCTION | S,L:171,P:197,H:UXB-SURFACE-047 | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| THREAT | builtin_function | H:UXB-SURFACE-048 | X | X | X | X | X | X | Aktif yeni public hedef değil; D30/F30 veya son kullanıcı kararı. |
| THROW | BASIC_STATEMENT | S,L:169,P:130,H:UXB-SURFACE-116 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TIMEOUT | LEXICAL | L:193 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TIMER | BUILTIN_FUNCTION | S,L:201,B:53,H:UXB-SURFACE-049 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| TO | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-099 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| TRIGGER | BUILTIN_FUNCTION | S,L:171,P:203,H:UXB-SURFACE-050 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TRIM | BUILTIN | B:64 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TRUE | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TRY | BASIC_STATEMENT | S,L:169,P:129,H:UXB-SURFACE-117 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| TYPE | TYPE/STRUCTURE | S,L:179,P:141,T:30,H:UXB-SURFACE-248 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| TYPE_ERROR | TYPE/STRUCTURE | T:46 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| TYPE_UNKNOWN | TYPE/STRUCTURE | T:45 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| U16 | TYPE/STRUCTURE | S,L:195,T:8,H:UXB-SURFACE-265 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| U16N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| U32 | TYPE/STRUCTURE | S,L:195,T:10,H:UXB-SURFACE-266 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| U32N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| U64 | TYPE/STRUCTURE | S,L:195,T:12,H:UXB-SURFACE-267 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| U64N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| U8 | TYPE/STRUCTURE | S,L:195,T:6,H:UXB-SURFACE-268 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| U8N | TYPE | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| UBOUND | BUILTIN_FUNCTION | S,B:116 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| UCASE | BUILTIN_FUNCTION | S,L:201,B:63,H:UXB-SURFACE-051 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| UNION | BASIC_STATEMENT | S,L:179,P:143 | E | E | E | E | E | E | Bildirim ortak frontend; değer/yerleşim/öğe/sahiplik ve kullanım davranışları tüm hedeflerde. Native ABI ve yönetilen alan ayrımı. |
| UNSAFE | BASIC_STATEMENT | S,D | H | H | H | H | H | H | Gerçek görev/worker/atomik destek; senkron taklit paralellik kanıtı değildir. |
| UNTIL | BASIC_STATEMENT | S,L:175,H:UXB-SURFACE-100 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| USES | DECLARATION | D | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| USING | DIRECTIVE | S,L:183,P:153,H:UXB-SURFACE-079 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| VAL | BUILTIN_FUNCTION | S,L:201,B:30,H:UXB-SURFACE-052 | E | E | E | E | E | E | Yalnız tipli VAL(OF T,...) ve tipli VAL ailesi; eski tipsiz kayıt başarı değildir. |
| VAL(OF T,...) | BUILTIN | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| VALF32 | BUILTIN_FUNCTION | S,B:144 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALF64 | BUILTIN_FUNCTION | S,B:145 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI16 | BUILTIN_FUNCTION | S,B:138 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI16N | BUILTIN_FUNCTION | S,B:161 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI32 | BUILTIN_FUNCTION | S,B:140 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI32N | BUILTIN_FUNCTION | S,B:163 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI64 | BUILTIN_FUNCTION | S,B:142 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI64N | BUILTIN_FUNCTION | S,B:165 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI8 | BUILTIN_FUNCTION | S,B:136 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALI8N | BUILTIN_FUNCTION | S,B:159 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALINT | BUILTIN | B:31 | X | X | X | X | X | X | D30/F30: tipsiz eski public parse yüzeyi kaldırılmış; tipli VAL kullan. |
| VALU16 | BUILTIN_FUNCTION | S,B:139 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU16N | BUILTIN_FUNCTION | S,B:162 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU32 | BUILTIN_FUNCTION | S,B:141 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU32N | BUILTIN_FUNCTION | S,B:164 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU64 | BUILTIN_FUNCTION | S,B:143 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU64N | BUILTIN_FUNCTION | S,B:166 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU8 | BUILTIN_FUNCTION | S,B:137 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALU8N | BUILTIN_FUNCTION | S,B:160 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VALUE | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| VARIANT | TYPE/STRUCTURE | T:28 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| VARPTR | BUILTIN_FUNCTION | S,L:201,B:72,H:UXB-SURFACE-185 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| VIRTUAL | BUILTIN_FUNCTION | S,L:179,P:192,H:UXB-SURFACE-053 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| VOID | TYPE/STRUCTURE | T:3 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| WASM_EXTERNREF | TYPE/STRUCTURE | T:37 | H | H | H | H | H | H | Hedef nesnesi yalnız gerçek sağlayıcı/bridge varsa; diğer hedefte açık ret. |
| WEBGPU | RUNTIME_LIBRARY | S,H:UXB-SURFACE-162 | H | H | H | H | H | H | Host capability, izin ve gerçek sağlayıcı gerekli; browserda native OS eşdeğerliği varsayma. |
| WEND | BASIC_STATEMENT | S,L:175 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| WHILE | BASIC_STATEMENT | S,L:175,P:121,H:UXB-SURFACE-101 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| WHILE LET | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| WSTRING | TYPE/STRUCTURE | T:22 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| WSTRPTR | TYPE/STRUCTURE | B:69,T:25 | A | A | A | A | A | A | Native host adresi yalnız native/yetkili sağlayıcı; JS buffer ve WASM linear memory adres/offset ayrı. Raw sorumluluk programcı; VIRTUAL/REF sözleşmesi korunur. |
| XNOR | OPERATOR / bağlamsal biçim | S,L:191 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| XOR | OPERATOR / bağlamsal biçim | S,L:191,H:UXB-SURFACE-225 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| YIELD | CONTROL_FLOW | D | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. D30/F30 veya önceki tasarım yüzeyi; uygulama statüsü ayrıca doğrulanacak. |
| ZERO | LEXICAL | S,L:195 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| [ | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-226 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| \ | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-227 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| \= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-228 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| ] | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-229 | C | C | C | C | C | C | Derleme/sözdizimi aşaması; oluşan programın etkisi gerektiğinde tüm hedeflerde. |
| ^ | OPERATOR / bağlamsal biçim | S,H:UXB-SURFACE-230 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| ^= | OPERATOR / bağlamsal biçim | S,H:UXB-SURFACE-231 | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| _UXB_VALF32_VALUE | BUILTIN | B:156 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALF64_VALUE | BUILTIN | B:157 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALI16_VALUE | BUILTIN | B:150 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALI32_VALUE | BUILTIN | B:152 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALI64_VALUE | BUILTIN | B:154 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALI8_VALUE | BUILTIN | B:148 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALU16_VALUE | BUILTIN | B:151 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALU32_VALUE | BUILTIN | B:153 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALU64_VALUE | BUILTIN | B:155 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VALU8_VALUE | BUILTIN | B:149 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| _UXB_VAL_STATUS | BUILTIN | B:147 | I | I | I | I | I | I | İç yardımcı/tanı türü; public komut değildir. |
| \| | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-232 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| \|= | EXPRESSION_OPERATOR | S,H:UXB-SURFACE-233 | E | E | E | E | E | E | Kanonik sonuç, tip, hata, yan etki ve ömür eşliği; doğrudan veya ortak yardımcı. |
| \|> | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| \|\| | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |
| ~ | OPERATOR / bağlamsal biçim | S | E | E | E | E | E | E | D30/F30 kanonik operator/bağlam, gerçek operand tipi, precedence ve değerlendirme sırası; token tek başına public overload kanıtı değil. |

## Eski durum matrisi

| Öğe | AST | MIR | AST-x64 | MIR-x64 | JS | WAT/WASM |
| --- | --- | --- | --- | --- | --- | --- |
| ! | ? | ? | ? | ? | ? | ? |
| != | ? | ? | ? | ? | ? | ? |
| % | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| %= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| & | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| && | ? | ? | ? | ? | ? | ? |
| &= | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ( | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ) | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| * | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| ** | ? | ? | ? | ? | ? | ? |
| **= | ? | ? | ? | ? | ? | ? |
| *= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| + | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| ++ | IMPLEMENTED | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| += | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| , | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| - | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| -- | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| -= | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| . | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| .AST.JSON | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .BAS | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .BI | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .H | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .HX | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .JS | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .JSON | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .MIR.JSON | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .UXB | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .UXBASIC | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .UXM | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .UXMH | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .WASM | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| .WAT | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE |
| / | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| /= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| : | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| < | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| << | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| <<= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | MISSING | WASM_UNSUPPORTED |
| <= | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| <> | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| = | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| == | ? | ? | ? | ? | ? | ? |
| > | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| >= | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| >> | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| >>= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | MISSING | WASM_UNSUPPORTED |
| ? | ? | ? | ? | ? | ? | ? |
| @ | IMPLEMENTED | MISSING | MISSING | MISSING | MISSING | WASM_UNSUPPORTED |
| ABI | ? | ? | ? | ? | ? | ? |
| ABS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ABSTRACT | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| ABSTRACT CLASS | ? | ? | ? | ? | ? | ? |
| ACTOR CLASS | ? | ? | ? | ? | ? | ? |
| ADAPT | ? | ? | ? | ? | ? | ? |
| ALIAS | IMPLEMENTED | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| ALIGN | ? | ? | ? | ? | ? | ? |
| AND | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ANDALSO | ? | ? | ? | ? | ? | ? |
| ANY | ? | ? | ? | ? | ? | ? |
| ARCHIVE | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| ARRAY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| AS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| ASC | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ASSERT | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ATN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ATOMIC | ? | ? | ? | ? | ? | ? |
| AUDIO | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| BALL | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| BASE | ? | ? | ? | ? | ? | ? |
| BIGD | IMPLEMENTED | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| BIGF | IMPLEMENTED | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| BIGI | ? | ? | ? | ? | ? | ? |
| BIGINIT | ? | ? | ? | ? | ? | ? |
| BIGINT | ? | ? | ? | ? | ? | ? |
| BOOLEAN | MISSING | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| BORROWED | ? | ? | ? | ? | ? | ? |
| BREAK | ? | ? | ? | ? | ? | ? |
| BREAK VALUE | ? | ? | ? | ? | ? | ? |
| BROWSER | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | JS_ONLY | BROWSER_ONLY |
| BYREF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| BYTE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| BYVAL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| CALL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| CANCEL | ? | ? | ? | ? | ? | ? |
| CANVAS | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | JS_ONLY | BROWSER_ONLY |
| CASE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| CASTPTR | ? | ? | ? | ? | ? | ? |
| CATCH | IMPLEMENTED | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CDBL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CDECL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| CHECK | ? | ? | ? | ? | ? | ? |
| CHR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CIMP | ? | ? | ? | ? | ? | ? |
| CINT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CLASS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| CLNG | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CLOSE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| CLS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| CODEPTR | IMPLEMENTED | MISSING | MISSING | MISSING | NATIVE_ONLY | WASM_UNSUPPORTED |
| CODEVAR | ? | ? | ? | ? | ? | ? |
| COLOR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| CONST | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| CONSTRUCTOR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| CONTINUE | ? | ? | ? | ? | ? | ? |
| COS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CRYPTO | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| CSNG | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| CSRLIN | ? | ? | ? | ? | ? | ? |
| CURL | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| DATA_PARALLEL | ? | ? | ? | ? | ? | ? |
| DEC | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| DECLARE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| DECORATOR | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| DEFBYT | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFDBL | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFEXT | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFINT | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFLNG | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFSNG | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DEFSTR | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| DELETE | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| DERIVE | ? | ? | ? | ? | ? | ? |
| DESTRUCTOR | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| DICT | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| DICT OF K,V | ? | ? | ? | ? | ? | ? |
| DICTCLEAR | ? | ? | ? | ? | ? | ? |
| DICTGET | ? | ? | ? | ? | ? | ? |
| DICTHAS | ? | ? | ? | ? | ? | ? |
| DICTLEN | ? | ? | ? | ? | ? | ? |
| DICTNEW | ? | ? | ? | ? | ? | ? |
| DICTSET | ? | ? | ? | ? | ? | ? |
| DICT_NEW | ? | ? | ? | ? | ? | ? |
| DIM | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| DLL_HANDLE | ? | ? | ? | ? | ? | ? |
| DO | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| DO EACH | ? | ? | ? | ? | ? | ? |
| EACH | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| EFFECTS | ? | ? | ? | ? | ? | ? |
| ELSE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| ELSEIF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| END | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| END CHECK | ? | ? | ? | ? | ? | ? |
| ENSURES | ? | ? | ? | ? | ? | ? |
| ENUM | ? | ? | ? | ? | ? | ? |
| EOF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| EQA | ? | ? | ? | ? | ? | ? |
| EQV | ? | ? | ? | ? | ? | ? |
| ERRPATH | ? | ? | ? | ? | ? | ? |
| ERRVAR | ? | ? | ? | ? | ? | ? |
| EVENT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| EXCLUDE | ? | ? | ? | ? | ? | ? |
| EXEC | ? | ? | ? | ? | ? | ? |
| EXECS | ? | ? | ? | ? | ? | ? |
| EXIT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| EXP | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| F128 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| F32 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| F64 | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| F80 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| FALSE | ? | ? | ? | ? | ? | ? |
| FILE_HANDLE | ? | ? | ? | ? | ? | ? |
| FINAL | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| FINAL CLASS | ? | ? | ? | ? | ? | ? |
| FINALLY | IMPLEMENTED | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| FIX | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| FOR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| FOR AWAIT | ? | ? | ? | ? | ? | ? |
| FOR EACH | ? | ? | ? | ? | ? | ? |
| FOR EACH STATIC | ? | ? | ? | ? | ? | ? |
| FRIEND | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| FUNCTION | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| FUNCTION_PTR | ? | ? | ? | ? | ? | ? |
| GET | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| GETKEY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | RUNTIME_CALL |
| GOSUB | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| GOTO | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| GRAPHICS | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| HTTP | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | JS_ONLY | WASM_UNSUPPORTED |
| I16 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| I16N | ? | ? | ? | ? | ? | ? |
| I32 | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| I32N | ? | ? | ? | ? | ? | ? |
| I64 | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING |
| I64N | ? | ? | ? | ? | ? | ? |
| I8 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| I8N | ? | ? | ? | ? | ? | ? |
| IDA | ? | ? | ? | ? | ? | ? |
| IDB | ? | ? | ? | ? | ? | ? |
| IF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| IFF | ? | ? | ? | ? | ? | ? |
| IMAGE | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| IMMUTABLE | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| IMP | ? | ? | ? | ? | ? | ? |
| IMPLEMENTS | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| IMPORT | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| IN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| INC | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| INCLUDE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| INF | ? | ? | ? | ? | ? | ? |
| INJECT | ? | ? | ? | ? | ? | ? |
| INKEY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | RUNTIME_CALL |
| INLINE | IMPLEMENTED | MISSING | MISSING | MISSING | NATIVE_ONLY | WASM_UNSUPPORTED |
| INPUT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| INPUTF | ? | ? | ? | ? | ? | ? |
| INSTR | ? | ? | ? | ? | ? | ? |
| INT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| INTERFACE | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| INVARIANT | ? | ? | ? | ? | ? | ? |
| IS | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ISANY | ? | ? | ? | ? | ? | ? |
| ISFINITE | ? | ? | ? | ? | ? | ? |
| ISINF | ? | ? | ? | ? | ? | ? |
| ISNAN | ? | ? | ? | ? | ? | ? |
| JOIN | ? | ? | ? | ? | ? | ? |
| JSON | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | JS_ONLY | WASM_UNSUPPORTED |
| JS_OBJECT | ? | ? | ? | ? | ? | ? |
| LBOUND | ? | ? | ? | ? | ? | ? |
| LCASE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| LEFT | ? | ? | ? | ? | ? | ? |
| LEN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| LIBTYPE | ? | ? | ? | ? | ? | ? |
| LIST | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| LIST OF T | ? | ? | ? | ? | ? | ? |
| LISTADD | ? | ? | ? | ? | ? | ? |
| LISTCLEAR | ? | ? | ? | ? | ? | ? |
| LISTGET | ? | ? | ? | ? | ? | ? |
| LISTLEN | ? | ? | ? | ? | ? | ? |
| LISTNEW | ? | ? | ? | ? | ? | ? |
| LISTREMOVE | ? | ? | ? | ? | ? | ? |
| LISTSET | ? | ? | ? | ? | ? | ? |
| LIST_NEW | ? | ? | ? | ? | ? | ? |
| LLAMA | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| LOCATE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| LOCK | ? | ? | ? | ? | ? | ? |
| LOF | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| LOG | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| LOOP | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| LPTR | IMPLEMENTED | MISSING | MISSING | MISSING | NATIVE_ONLY | WASM_UNSUPPORTED |
| LTRIM | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| LUA | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| MAGIC | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| MAIN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| MATCH | ? | ? | ? | ? | ? | ? |
| MATH | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| MEMCOPY | ? | ? | ? | ? | ? | ? |
| MEMCOPYB | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| MEMCOPYD | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| MEMCOPYQ | ? | ? | ? | ? | ? | ? |
| MEMCOPYW | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| MEMFILL | ? | ? | ? | ? | ? | ? |
| MEMFILLB | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| MEMFILLD | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| MEMFILLQ | ? | ? | ? | ? | ? | ? |
| MEMFILLW | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| METHOD | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| MID | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| MIXIN | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| MOD | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| MODULE | IMPLEMENTED | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| MUTABLE | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| MUTEX | ? | ? | ? | ? | ? | ? |
| NAMESPACE | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| NAN | ? | ? | ? | ? | ? | ? |
| NAND | ? | ? | ? | ? | ? | ? |
| NATIVE | ? | ? | ? | ? | ? | ? |
| NCIMP | ? | ? | ? | ? | ? | ? |
| NEW | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| NEXT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| NIMP | ? | ? | ? | ? | ? | ? |
| NONE | ? | ? | ? | ? | ? | ? |
| NOR | ? | ? | ? | ? | ? | ? |
| NOT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| NOTA | ? | ? | ? | ? | ? | ? |
| NOTB | ? | ? | ? | ? | ? | ? |
| NULL | ? | ? | ? | ? | ? | ? |
| NXOR | ? | ? | ? | ? | ? | ? |
| OBJECT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| OBSERVABLE | ? | ? | ? | ? | ? | ? |
| OBSERVABLE OF T | ? | ? | ? | ? | ? | ? |
| OFF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| OFFSETOF | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| OLD | ? | ? | ? | ? | ? | ? |
| ON | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ONE | ? | ? | ? | ? | ? | ? |
| ONNX | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| OPEN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| OPERATOR | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| OPTION | ? | ? | ? | ? | ? | ? |
| OPTION OF T | ? | ? | ? | ? | ? | ? |
| OR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ORELSE | ? | ? | ? | ? | ? | ? |
| OS | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| OUTPATH | ? | ? | ? | ? | ? | ? |
| OUTVAR | ? | ? | ? | ? | ? | ? |
| OVERRIDE | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| OWNED | ? | ? | ? | ? | ? | ? |
| PACK | ? | ? | ? | ? | ? | ? |
| PARALEL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| PARALLEL | MISSING | MISSING | MISSING | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| PEEK | ? | ? | ? | ? | ? | ? |
| PEEKB | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| PEEKD | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| PEEKQ | ? | ? | ? | ? | ? | ? |
| PEEKS | ? | ? | ? | ? | ? | ? |
| PEEKW | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| PIPE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| POKE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| POKEB | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| POKED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| POKEQ | ? | ? | ? | ? | ? | ? |
| POKES | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| POKEW | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| POS | ? | ? | ? | ? | ? | ? |
| PREFER | ? | ? | ? | ? | ? | ? |
| PRINT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| PRIVATE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| PROLOG | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| PROPERTY | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| PROTECTED | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| PTR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| PTR TO T | ? | ? | ? | ? | ? | ? |
| PUBLIC | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| PUT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| RANDOMIZE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| RATIONAL | ? | ? | ? | ? | ? | ? |
| READONLY | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| REDIM | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| REF | ? | ? | ? | ? | ? | ? |
| REF TO T | ? | ? | ? | ? | ? | ? |
| REF(a) | ? | ? | ? | ? | ? | ? |
| REGEX | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| RENAME | ? | ? | ? | ? | ? | ? |
| REQUIRES | ? | ? | ? | ? | ? | ? |
| RESTRICTED | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| RESULT | ? | ? | ? | ? | ? | ? |
| RESULT OF T,E | ? | ? | ? | ? | ? | ? |
| RETURN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| RIGHT | ? | ? | ? | ? | ? | ? |
| RND | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ROL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ROR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ROUND | ? | ? | ? | ? | ? | ? |
| RTRIM | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| RUN | ? | ? | ? | ? | ? | ? |
| RUNPATH | ? | ? | ? | ? | ? | ? |
| SADD | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | NATIVE_ONLY | WASM_UNSUPPORTED |
| SEALED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| SEALED CLASS | ? | ? | ? | ? | ? | ? |
| SEEK | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | RUNTIME_CALL |
| SELECT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SERVER | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| SET | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SET OF T | ? | ? | ? | ? | ? | ? |
| SETADD | ? | ? | ? | ? | ? | ? |
| SETCLEAR | ? | ? | ? | ? | ? | ? |
| SETHAS | ? | ? | ? | ? | ? | ? |
| SETLEN | ? | ? | ? | ? | ? | ? |
| SETNEW | ? | ? | ? | ? | ? | ? |
| SETNEWOFFSET | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| SETREMOVE | ? | ? | ? | ? | ? | ? |
| SETSTRINGSIZE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SET_NEW | ? | ? | ? | ? | ? | ? |
| SGN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| SHADOW | ? | ? | ? | ? | ? | ? |
| SHELL | ? | ? | ? | ? | ? | ? |
| SHL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SHR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SIHIRLIMETOT | MISSING | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| SIN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SIZEOF | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| SLOT | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SPACE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SPAWN | ? | ? | ? | ? | ? | ? |
| SQLITE | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| SQR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| SQRT | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| STATIC | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| STDCALL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| STEP | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| STR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| STREAM | ? | ? | ? | ? | ? | ? |
| STREAM OF T | ? | ? | ? | ? | ? | ? |
| STRING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| STRINGX | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | NATIVE_ONLY | WASM_UNSUPPORTED |
| STRPTR | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| STRUCT | ? | ? | ? | ? | ? | ? |
| SUB | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| SUPER | ? | ? | ? | ? | ? | ? |
| TABLE | ? | ? | ? | ? | ? | ? |
| TABLE OF T | ? | ? | ? | ? | ? | ? |
| TAN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| TASK | ? | ? | ? | ? | ? | ? |
| TASK OF T | ? | ? | ? | ? | ? | ? |
| TASKGROUP | ? | ? | ? | ? | ? | ? |
| TASKGROUP.ADD | ? | ? | ? | ? | ? | ? |
| TASKSCOPE | ? | ? | ? | ? | ? | ? |
| THEN | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| THREAD | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| THREAT | MISSING | MISSING | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| THROW | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| TIMEOUT | ? | ? | ? | ? | ? | ? |
| TIMER | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | RUNTIME_CALL |
| TO | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED |
| TRIGGER | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| TRIM | ? | ? | ? | ? | ? | ? |
| TRUE | ? | ? | ? | ? | ? | ? |
| TRY | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| TYPE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| TYPE_ERROR | ? | ? | ? | ? | ? | ? |
| TYPE_UNKNOWN | ? | ? | ? | ? | ? | ? |
| U16 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| U16N | ? | ? | ? | ? | ? | ? |
| U32 | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| U32N | ? | ? | ? | ? | ? | ? |
| U64 | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| U64N | ? | ? | ? | ? | ? | ? |
| U8 | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| U8N | ? | ? | ? | ? | ? | ? |
| UBOUND | ? | ? | ? | ? | ? | ? |
| UCASE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| UNION | ? | ? | ? | ? | ? | ? |
| UNSAFE | ? | ? | ? | ? | ? | ? |
| UNTIL | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING |
| USES | ? | ? | ? | ? | ? | ? |
| USING | IMPLEMENTED | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | COMPILE_TIME_ONLY | IMPLEMENTED | IMPLEMENTED |
| VAL | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| VAL(OF T,...) | ? | ? | ? | ? | ? | ? |
| VALF32 | ? | ? | ? | ? | ? | ? |
| VALF64 | ? | ? | ? | ? | ? | ? |
| VALI16 | ? | ? | ? | ? | ? | ? |
| VALI16N | ? | ? | ? | ? | ? | ? |
| VALI32 | ? | ? | ? | ? | ? | ? |
| VALI32N | ? | ? | ? | ? | ? | ? |
| VALI64 | ? | ? | ? | ? | ? | ? |
| VALI64N | ? | ? | ? | ? | ? | ? |
| VALI8 | ? | ? | ? | ? | ? | ? |
| VALI8N | ? | ? | ? | ? | ? | ? |
| VALINT | ? | ? | ? | ? | ? | ? |
| VALU16 | ? | ? | ? | ? | ? | ? |
| VALU16N | ? | ? | ? | ? | ? | ? |
| VALU32 | ? | ? | ? | ? | ? | ? |
| VALU32N | ? | ? | ? | ? | ? | ? |
| VALU64 | ? | ? | ? | ? | ? | ? |
| VALU64N | ? | ? | ? | ? | ? | ? |
| VALU8 | ? | ? | ? | ? | ? | ? |
| VALU8N | ? | ? | ? | ? | ? | ? |
| VALUE | ? | ? | ? | ? | ? | ? |
| VARIANT | ? | ? | ? | ? | ? | ? |
| VARPTR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | NATIVE_ONLY | WASM_UNSUPPORTED |
| VIRTUAL | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| VOID | ? | ? | ? | ? | ? | ? |
| WASM_EXTERNREF | ? | ? | ? | ? | ? | ? |
| WEBGPU | RUNTIME_CALL | RUNTIME_CALL | NATIVE_ONLY | NATIVE_ONLY | JS_ONLY | BROWSER_ONLY |
| WEND | ? | ? | ? | ? | ? | ? |
| WHILE | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| WHILE LET | ? | ? | ? | ? | ? | ? |
| WSTRING | ? | ? | ? | ? | ? | ? |
| WSTRPTR | ? | ? | ? | ? | ? | ? |
| XNOR | ? | ? | ? | ? | ? | ? |
| XOR | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| YIELD | ? | ? | ? | ? | ? | ? |
| ZERO | ? | ? | ? | ? | ? | ? |
| [ | IMPLEMENTED | IMPLEMENTED | MISSING | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| \ | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED |
| \= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ] | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| ^ | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | IMPLEMENTED | WASM_UNSUPPORTED |
| ^= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | MISSING | WASM_UNSUPPORTED |
| _UXB_VALF32_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALF64_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALI16_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALI32_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALI64_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALI8_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALU16_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALU32_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALU64_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VALU8_VALUE | ? | ? | ? | ? | ? | ? |
| _UXB_VAL_STATUS | ? | ? | ? | ? | ? | ? |
| \| | IMPLEMENTED | MISSING | IMPLEMENTED | IMPLEMENTED | IMPLEMENTED | WASM_UNSUPPORTED |
| \|= | IMPLEMENTED | MISSING | IMPLEMENTED | MISSING | MISSING | WASM_UNSUPPORTED |
| \|> | ? | ? | ? | ? | ? | ? |
| \|\| | ? | ? | ? | ? | ? | ? |
| ~ | ? | ? | ? | ? | ? | ? |
