# Tüm gözlenen dil yüzeyi: hedef motor matrisi

Kodlar **hedef yoldur**, bugünkü destek/PASS değildir: T = ortak taşınabilir semantik; R = yazılım/runtime sayısal veya veri sağlayıcısı; H = açık host/ABI/provider koşulu; N = native hedefe özgü yol; C = compile-time/artifact tüketimi; X = bu makine kodunun doğrudan hedefte karşılığı yok; D = kaldırılmış public yüzey, negatif kabul; ? = yalnız envanter kaydı, anlam/aidiyet ayrıca doğrulanır. Her satır için yeni test kanıtı U = bu oturumda çalıştırılmadı. WAT = WASM metinsel çıktı yolu, bağımsız motor değildir. H/R/T işaretleri uygulama taahhüdünün yolunu gösterir; eksiklerin bugün tamamlandığını söylemez.

Kaynakta bir adın bulunması normatif olarak korunacağı anlamına gelmez. D30/F30 kaldırma kararları registry'deki eski aliaslardan üstündür. `.UXM` gibi uzantılar veya `@` token'ı uXm servis gramerini uXBasic'e eklemez. Satır yolu ve SHA `KAYNAK_MANIFESTI.json` ile izlenir.

## Kanonik surface registry

344 Case görünümü, 341 benzersiz ad. MAGIC/PARALEL/THREAD ikişer kez yazılmıştır; üç mükerrer yeni dil özelliği sayılmaz.

| Ad | Kaynak grubu | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak | Koşul / çözüm yolu |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ! | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:591 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| != | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:593 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| % | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:13 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| %= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:15 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| & | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:17 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| && | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:595 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| &= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:19 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ( | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:21 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ) | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:23 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| * | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:25 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ** | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:597 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| **= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:599 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| *= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:27 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| + | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:29 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ++ | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:31 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| += | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:33 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| , | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:35 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| - | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:37 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| -- | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:39 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| -= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:41 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| . | OPERATOR | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:43 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .AST.JSON | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:45 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .BAS | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:47 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .BI | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:49 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .H | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:51 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .HX | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:53 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .JS | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:55 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .JSON | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:57 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .MIR.JSON | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:59 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .UXB | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:61 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .UXBASIC | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:63 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .UXM | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:65 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .UXMH | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:67 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .WASM | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:69 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| .WAT | FILE_TYPE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:71 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| / | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:73 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| /= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:75 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| : | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:77 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| < | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:79 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| << | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:81 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| <<= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:83 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| <= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:85 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| <> | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:87 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| = | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:89 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| == | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:601 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| > | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:91 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| >= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:93 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| >> | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:95 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| >>= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:97 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ? | IO | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:603 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| @ | OPERATOR | ? | ? | ? | ? | ? | ? | ? | U | src/surface/uxb_surface_registry.fbs:99 | Token var; uXm altı servis biçimi çekirdek hedefi değildir |
| ABI | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:101 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| ABS | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:103 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ABSTRACT | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:105 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| ALIAS | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:109 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| ALIGN | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:107 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| AND | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:111 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ARCHIVE | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:113 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ARRAY | COLLECTION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:115 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| AS | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:117 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ASC | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:119 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ASSERT | DIAGNOSTIC_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:121 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ATN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:123 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| AUDIO | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:125 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| BALL | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:127 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BIGD | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:129 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BIGF | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:131 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BOOLEAN | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:133 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| BROWSER | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:135 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| BYREF | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:137 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| BYTE | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:139 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| BYVAL | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:141 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| CALL | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:143 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CANVAS | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:145 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| CASE | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:147 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CATCH | DIAGNOSTIC_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:149 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CDBL | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:151 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CDECL | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:153 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| CHR | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:155 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CIMP | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:635 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CINT | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:157 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CLASS | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:159 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CLNG | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:161 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CLOSE | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:163 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| CLS | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:165 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| CODEPTR | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:167 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| COLOR | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:169 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| CONST | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:171 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CONSTRUCTOR | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:173 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CONTINUE | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:225 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| COS | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:175 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CRYPTO | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:177 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CSNG | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:179 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CURL | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:181 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| DEC | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:183 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DECLARE | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:185 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DECORATOR | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:187 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFBYT | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:189 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFDBL | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:191 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFEXT | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:193 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFINT | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:195 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFLNG | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:197 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFSNG | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:199 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DEFSTR | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:201 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DELETE | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:203 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DESTRUCTOR | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:205 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICT | COLLECTION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:207 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DIM | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:209 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DO | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:211 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EACH | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:213 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ELSE | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:215 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ELSEIF | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:217 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| END | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:219 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ENUM | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:649 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EOF | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:221 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| EQA | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:629 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EQV | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:627 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EVENT | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:223 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| EXIT | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:225 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EXP | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:227 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| F128 | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:229 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| F32 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:231 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| F64 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:233 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| F80 | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:235 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| FALSE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:613 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| FINAL | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:237 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| FINALLY | DIAGNOSTIC_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:239 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| FIX | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:241 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| FOR | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:243 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| FRIEND | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:245 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| FUNCTION | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:247 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| GET | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:249 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| GETKEY | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:251 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| GOSUB | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:253 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| GOTO | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:255 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| GRAPHICS | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:257 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| HTTP | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:259 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| I16 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:261 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| I32 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:263 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| I64 | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:265 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| I8 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:267 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IDA | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:641 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IDB | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:643 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IF | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:269 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IFF | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:631 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IMAGE | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:271 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IMMUTABLE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:273 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| IMP | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:633 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IMPLEMENTS | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:275 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IMPORT | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:277 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| IN | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:279 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INC | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:281 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INCLUDE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:283 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| INF | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:475 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INKEY | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:285 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| INLINE | BUILTIN | H | H | N | N | X | X | X | U | src/surface/uxb_surface_registry.fbs:287 | Ham x64 assembly; işlevsel eşdeğer uXBasic rutin ayrı yol |
| INPUT | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:289 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| INT | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:291 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INTERFACE | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:293 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| IS | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:295 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISFINITE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:475 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISINF | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:475 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISNAN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:475 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| JSON | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:297 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LBOUND | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:489 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LCASE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:299 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LEN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:301 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LIST | COLLECTION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:303 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LLAMA | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:305 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LOCATE | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:307 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| LOCK | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:309 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LOF | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:311 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| LOG | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:313 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LOOP | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:315 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LPTR | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:317 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| LTRIM | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:319 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LUA | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:321 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MAGIC | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:323 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MAIN | MODULE | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:325 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| MATH | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:327 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MEMCOPY | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:329 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MEMCOPYB | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:331 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMCOPYD | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:333 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMCOPYQ | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:335 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMCOPYW | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:337 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMFILL | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:339 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MEMFILLB | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:341 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMFILLD | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:343 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMFILLQ | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:345 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| MEMFILLW | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:347 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| METHOD | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:349 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MID | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:351 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MIXIN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:353 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MOD | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:355 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MODULE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:357 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| MUTABLE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:359 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| NAMESPACE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:361 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| NAN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:475 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NAND | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:619 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NATIVE | BUILTIN | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:651 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| NCIMP | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:639 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NEW | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:363 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NEXT | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:365 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NIMP | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:637 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NOR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:621 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NOT | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:367 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NOTA | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:645 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NOTB | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:647 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| NXOR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:625 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OBJECT | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:369 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OFF | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:371 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OFFSETOF | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:373 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ON | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:375 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ONE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:617 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ONNX | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:377 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OPEN | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:379 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| OPERATOR | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:381 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:383 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OS | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:385 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OVERRIDE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:387 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| PACK | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:389 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| PARALEL | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:391 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| PEEK | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:395 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKB | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:397 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKD | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:399 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKQ | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:401 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKS | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:653 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKW | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:403 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PIPE | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:405 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| POKE | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:407 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| POKEB | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:409 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| POKED | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:411 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| POKEQ | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:413 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| POKES | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:415 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| POKEW | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:417 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PRINT | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:419 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| PRIVATE | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:421 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| PROLOG | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:423 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| PROPERTY | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:425 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| PROTECTED | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:427 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| PTR | TYPE | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:429 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PUBLIC | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:431 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| PUT | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:433 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| RANDOMIZE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:435 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| READONLY | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:437 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| REDIM | DECLARATION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:439 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| REGEX | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:441 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RESTRICTED | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:443 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| RETURN | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:445 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RND | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:447 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ROL | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:449 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ROR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:451 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RTRIM | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:453 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SADD | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:455 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| SEALED | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:457 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| SEEK | IO | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:459 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| SELECT | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:463 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SERVER | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:465 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SET | COLLECTION | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:467 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETNEWOFFSET | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:469 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETSTRINGSIZE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:471 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SGN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:473 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SHELL | IO | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:461 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| SHL | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:479 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SHR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:481 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SIN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:485 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SIZEOF | MEMORY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:487 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SLOT | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:493 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| SPACE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:495 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SQLITE | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:497 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| SQR | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:499 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SQRT | BUILTIN | D | D | D | D | D | D | D | U | src/surface/uxb_surface_registry.fbs:501 | D30-06: kaldırılmış public ad; iç kayıt tarihsel olabilir |
| STATIC | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:503 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| STDCALL | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:505 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| STEP | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:507 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| STR | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:509 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| STRING | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:511 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| STRINGX | LIBRARY | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:513 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| STRPTR | BUILTIN | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:515 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| STRUCT | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:541 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SUB | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:517 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TAN | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:519 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TASK | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:521 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TASKGROUP | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:523 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| THEN | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:525 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| THREAD | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:527 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| THROW | DIAGNOSTIC_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:531 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TIMER | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:533 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TO | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:535 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TRIGGER | BUILTIN | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:537 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TRUE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:611 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TRY | DIAGNOSTIC_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:539 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TYPE | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:545 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| U16 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:547 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| U32 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:549 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| U64 | TYPE | R | R | R | R | R | R | R | U | src/surface/uxb_surface_registry.fbs:551 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| U8 | TYPE | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:553 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UBOUND | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:491 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UCASE | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:555 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UNION | PROCEDURE_OOP | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:543 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UNSAFE | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:557 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UNTIL | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:559 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| USING | COMPILE_TIME | C | C | C | C | C | C | C | U | src/surface/uxb_surface_registry.fbs:561 | Frontend/artifact bağlamı; bağımsız runtime komutu değildir |
| VAL | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:563 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALF32 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALF64 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI16 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI16N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI32 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI32N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI64 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI64N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI8 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI8N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU16 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU16N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU32 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU32N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU64 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU64N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU8 | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU8N | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:477 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VARPTR | MEMORY | H | H | N | N | H | H | H | U | src/surface/uxb_surface_registry.fbs:565 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| VIRTUAL | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:567 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| WEBGPU | LIBRARY | H | H | H | H | H | H | H | U | src/surface/uxb_surface_registry.fbs:569 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| WEND | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:655 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| WHILE | CONTROL_FLOW | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:571 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| XNOR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:623 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| XOR | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:573 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ZERO | BUILTIN | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:615 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| [ | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:575 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \ | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:577 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:579 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ] | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:581 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ^ | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:583 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ^= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:585 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \| | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:587 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \|= | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:589 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \|> | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:609 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| \|\| | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:607 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ~ | OPERATOR | T | T | T | T | T | T | T | U | src/surface/uxb_surface_registry.fbs:605 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |

## 115 builtin tip kuralı

Bunlar overload evreninin tamamı değildir. VAL(s) eski kuralı source inventory olarak görünse de D30-06 hedefi `VAL(OF T,s)` biçimidir. Registry dönüş tipi örneğin ABS/ROUND için bütün overload semantiğini tek başına belirlemez.

| Ad | Kaynak dönüş | Argüman politikası | Kaynak hedef politikası | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Satır | Yol |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LEN | TYPE_I32 | STRING:1 | ALL | T | T | T | T | T | T | T | U | 29 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VAL | TYPE_F64 | STRING:1 | ALL | T | T | T | T | T | T | T | U | 30 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALINT | TYPE_I32 | STRING:1 | ALL | D | D | D | D | D | D | D | U | 31 | D30-06: kaldırılmış public ad; iç kayıt tarihsel olabilir |
| STR | TYPE_STRING | ANY:1 | ALL | T | T | T | T | T | T | T | U | 32 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LEFT | TYPE_STRING | STRING,INT | ALL | T | T | T | T | T | T | T | U | 33 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RIGHT | TYPE_STRING | STRING,INT | ALL | T | T | T | T | T | T | T | U | 34 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| MID | TYPE_STRING | STRING,INT[,INT] | ALL | T | T | T | T | T | T | T | U | 35 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INSTR | TYPE_I32 | STRING,STRING | ALL | T | T | T | T | T | T | T | U | 36 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ASC | TYPE_I32 | STRING:1 | ALL | T | T | T | T | T | T | T | U | 37 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CHR | TYPE_STRING | INT:1 | ALL | T | T | T | T | T | T | T | U | 38 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ABS | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 43 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SIN | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 44 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| COS | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 45 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TAN | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 46 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ATN | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 47 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LOG | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 48 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EXP | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 49 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SQR | TYPE_F64 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 50 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SQRT | TYPE_F64 | NUMONLY:1 | ALL | D | D | D | D | D | D | D | U | 51 | D30-06: kaldırılmış public ad; iç kayıt tarihsel olabilir |
| RND | TYPE_F64 | OPTIONAL_SEED | ALL | T | T | T | T | T | T | T | U | 52 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TIMER | TYPE_F64 | NOARGS | ALL | H | H | H | H | H | H | H | U | 53 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| SGN | TYPE_I32 | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 54 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INT | TYPE_I32 | NUMERIC:1 | ALL | T | T | T | T | T | T | T | U | 55 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CINT | TYPE_I32 | NOTTEXT:1 | ALL | T | T | T | T | T | T | T | U | 58 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CLNG | TYPE_I32 | NOTTEXT:1 | ALL | T | T | T | T | T | T | T | U | 59 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CSNG | TYPE_F32 | NOTTEXT:1 | ALL | T | T | T | T | T | T | T | U | 60 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CDBL | TYPE_F64 | NOTTEXT:1 | ALL | T | T | T | T | T | T | T | U | 61 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LCASE | TYPE_STRING | STRING:1 | ALL | T | T | T | T | T | T | T | U | 62 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UCASE | TYPE_STRING | STRING:1 | ALL | T | T | T | T | T | T | T | U | 63 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| TRIM | TYPE_STRING | STRING:1 | ALL | T | T | T | T | T | T | T | U | 64 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LTRIM | TYPE_STRING | STRING:1 | ALL | T | T | T | T | T | T | T | U | 65 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RTRIM | TYPE_STRING | STRING:1 | ALL | T | T | T | T | T | T | T | U | 66 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| INPUT | TYPE_STRING | OPTIONAL_PROMPT | CONSOLE_RUNTIME | H | H | H | H | H | H | H | U | 67 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| STRPTR | TYPE_STRPTR | STRING:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 68 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| WSTRPTR | TYPE_WSTRPTR | WSTRING:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 69 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PTR | TYPE_PTR | ANY:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 70 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| CASTPTR | TYPE_PTR | TYPE,VALUE | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 71 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| VARPTR | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 72 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| SADD | TYPE_PTR | STRING:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 73 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| BIGINIT | TYPE_BIGFLOAT | BIG_EXTERNAL_INIT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 74 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| F80 | TYPE_F80 | EXTFP_CONSTRUCT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 75 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| F128 | TYPE_F128 | EXTFP_CONSTRUCT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 76 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BIGF | TYPE_BIGFLOAT | EXTFP_CONSTRUCT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 77 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BIGD | TYPE_BIGD | EXTFP_CONSTRUCT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 78 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| BALL | TYPE_BALL | EXTFP_CONSTRUCT | EXTFP_RUNTIME | R | R | R | R | R | R | R | U | 79 | Geniş sayı/BigInt/soft-float provider; F64 daraltma yok |
| SIZEOF | TYPE_I32 | TYPE:1 | ALL | T | T | T | T | T | T | T | U | 80 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OFFSETOF | TYPE_I32 | TYPE,STRING | ALL | T | T | T | T | T | T | T | U | 81 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| PEEK | TYPE_I32 | PTR:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 82 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKB | TYPE_U8 | PTR:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 83 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKW | TYPE_U16 | PTR:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 84 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| PEEKD | TYPE_U32 | PTR:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 89 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| LISTLEN | TYPE_I32 | LIST:1 | ALL | T | T | T | T | T | T | T | U | 90 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LISTGET | TYPE_OBJECT | LIST,INT | ALL | T | T | T | T | T | T | T | U | 91 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LISTSET | TYPE_BOOL | LIST,INT,ANY | ALL | T | T | T | T | T | T | T | U | 92 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LISTADD | TYPE_BOOL | LIST,ANY | ALL | T | T | T | T | T | T | T | U | 93 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LISTREMOVE | TYPE_BOOL | LIST,INT | ALL | T | T | T | T | T | T | T | U | 94 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LISTCLEAR | TYPE_BOOL | LIST:1 | ALL | T | T | T | T | T | T | T | U | 95 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICTLEN | TYPE_I32 | DICT:1 | ALL | T | T | T | T | T | T | T | U | 96 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICTHAS | TYPE_BOOL | DICT,STRING | ALL | T | T | T | T | T | T | T | U | 97 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICTGET | TYPE_OBJECT | DICT,STRING | ALL | T | T | T | T | T | T | T | U | 98 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICTSET | TYPE_BOOL | DICT,STRING,ANY | ALL | T | T | T | T | T | T | T | U | 99 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICTCLEAR | TYPE_BOOL | DICT:1 | ALL | T | T | T | T | T | T | T | U | 100 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETLEN | TYPE_I32 | SET:1 | ALL | T | T | T | T | T | T | T | U | 101 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETHAS | TYPE_BOOL | SET,STRING | ALL | T | T | T | T | T | T | T | U | 102 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETADD | TYPE_BOOL | SET,STRING | ALL | T | T | T | T | T | T | T | U | 103 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETREMOVE | TYPE_BOOL | SET,STRING | ALL | T | T | T | T | T | T | T | U | 104 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SETCLEAR | TYPE_BOOL | SET:1 | ALL | T | T | T | T | T | T | T | U | 105 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CODEPTR | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 106 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| LPTR | TYPE_PTR | IDENT:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 107 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| LIST_NEW | "LIST" | NOARGS | ALL | T | T | T | T | T | T | T | U | 108 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| DICT_NEW | "DICT" | NOARGS | ALL | T | T | T | T | T | T | T | U | 109 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SET_NEW | "SET" | NOARGS | ALL | T | T | T | T | T | T | T | U | 110 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| EOF | TYPE_I32 | INT:1 | CONSOLE_RUNTIME | H | H | H | H | H | H | H | U | 111 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| LOF | TYPE_I32 | INT:1 | CONSOLE_RUNTIME | H | H | H | H | H | H | H | U | 112 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| PEEKQ | TYPE_U64 | PTR:1 | NATIVE_RUNTIME | H | H | N | N | H | H | H | U | 113 | Native ABI/adres; webde yalnız açık marshalling/linear-memory/host adapter |
| LBOUND | TYPE_I32 | ARRAY[,INT] | ALL | T | T | T | T | T | T | T | U | 115 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| UBOUND | TYPE_I32 | ARRAY[,INT] | ALL | T | T | T | T | T | T | T | U | 116 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| FIX | TYPE_I32 | NOTTEXT:1 | ALL | T | T | T | T | T | T | T | U | 122 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| GETKEY | TYPE_I32 | NOARGS | CONSOLE_RUNTIME | H | H | H | H | H | H | H | U | 123 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| INKEY | TYPE_I32 | FLAGS[,STATE] | CONSOLE_RUNTIME | H | H | H | H | H | H | H | U | 124 | Runtime/host/provider gerekir; host yoksa tanılı ret |
| CSRLIN | TYPE_I32 | NOARGS | ALL | T | T | T | T | T | T | T | U | 125 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| POS | TYPE_I32 | NOARGS | ALL | T | T | T | T | T | T | T | U | 126 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| STRING | TYPE_STRING | ANY,ANY | ALL | T | T | T | T | T | T | T | U | 130 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISNAN | TYPE_BOOL | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 132 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISINF | TYPE_BOOL | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 133 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ISFINITE | TYPE_BOOL | NUMONLY:1 | ALL | T | T | T | T | T | T | T | U | 134 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI8 | "I8" | PARSE:STRING[,OUT:I8[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 136 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU8 | "U8" | PARSE:STRING[,OUT:U8[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 137 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI16 | "I16" | PARSE:STRING[,OUT:I16[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 138 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU16 | "U16" | PARSE:STRING[,OUT:U16[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 139 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI32 | "I32" | PARSE:STRING[,OUT:I32[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 140 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU32 | "U32" | PARSE:STRING[,OUT:U32[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 141 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI64 | "I64" | PARSE:STRING[,OUT:I64[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 142 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU64 | "U64" | PARSE:STRING[,OUT:U64[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 143 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALF32 | "F32" | PARSE:STRING[,OUT:F32[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 144 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALF64 | "F64" | PARSE:STRING[,OUT:F64[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 145 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VAL_STATUS | "I32" | STRING,I32,I32 | ALL | T | T | T | T | T | T | T | U | 147 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALI8_VALUE | "I8" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 148 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALU8_VALUE | "U8" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 149 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALI16_VALUE | "I16" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 150 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALU16_VALUE | "U16" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 151 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALI32_VALUE | "I32" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 152 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALU32_VALUE | "U32" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 153 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALI64_VALUE | "I64" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 154 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALU64_VALUE | "U64" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 155 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALF32_VALUE | "F32" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 156 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| _UXB_VALF64_VALUE | "F64" | STRING,I32 | ALL | T | T | T | T | T | T | T | U | 157 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI8N | "I8" | PARSE:STRING[,OUT:I8N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 159 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU8N | "U8" | PARSE:STRING[,OUT:U8N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 160 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI16N | "I16" | PARSE:STRING[,OUT:I16N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 161 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU16N | "U16" | PARSE:STRING[,OUT:U16N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 162 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI32N | "I32" | PARSE:STRING[,OUT:I32N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 163 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU32N | "U32" | PARSE:STRING[,OUT:U32N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 164 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALI64N | "I64" | PARSE:STRING[,OUT:I64N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 165 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| VALU64N | "U64" | PARSE:STRING[,OUT:U64N[,OUT:I32]][,LAX] | ALL | T | T | T | T | T | T | T | U | 166 | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |

## Registry dışında lexer keyword kapsamı

IsKeyword içindeki 241 benzersiz keyword gözlendi. Aşağıdaki tabloda yalnız surface listesinde olmayanlar verilir; kesişim yukarıda zaten yer alır. Contextual isimler ve IDENT üzerinden tanınan fonksiyonlar lexer keyword olmak zorunda değildir.

| Keyword | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Yol |
|---|---|---|---|---|---|---|---|---|---|
| ANDALSO | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| CODEVAR | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ERRPATH | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ERRVAR | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| LIBTYPE | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| ORELSE | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OUTPATH | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| OUTVAR | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| RUNPATH | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |
| SPAWN | H | H | H | H | H | H | H | U | Runtime/host/provider gerekir; host yoksa tanılı ret |
| TIMEOUT | T | T | T | T | T | T | T | U | Ortak semantic/lowering/runtime ile aynı dil anlamı hedefi |

## Lexer işleçleri ve surface dışı yazımlar

Lexer okuyucusundaki 52 ayrı OP yazımı tarandı. Surface registry içinde bulunmayanlar aşağıdadır. Örneğin ==, ** ve |> yalnız 341 listesine bakılarak kaybedilemez. Tanınan noktalama bağımsız yürütülebilir komut değildir; !/~/?/# gibi öğelerin gramer bağlamı ayrıca gerekir.

| Yazım | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| =+ | T | T | T | T | T | T | T | U | src/parser/lexer/lexer_readers.fbs:264 |
| =- | T | T | T | T | T | T | T | U | src/parser/lexer/lexer_readers.fbs:264 |
| # | T | T | T | T | T | T | T | U | src/parser/lexer/lexer_readers.fbs:272 |
| ; | T | T | T | T | T | T | T | U | src/parser/lexer/lexer_readers.fbs:272 |

## Parser bağlamında ayrıca sınanan yazımlar

Doğrudan IsKw/MatchKw çağrılarından gözlenen, surface ve keyword listelerinde bulunmayan yazımlar. Bunlar yeni küresel keyword ilanı değildir; contextual gramerin gözlenen kaynak izidir.

| Yazım | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| EXTENDS | T | T | T | T | T | T | T | U | src/parser/parser/parser_stmt_decl_core.fbs:1368 |
