# CL-01 ilk adayın odak kabulü — 17 Kasım 2026

Aday: `1f2287c89f784dae9162ba0acb1d37d793a8e163f35f36f40fedf11048a99bc0`. Aynı EXE ve seçili runtime kimliğiyle gerçek motor yürütmeleri. İkinci aday hazırlanıyor; bu kayıt ilk adayın hatalarını saklar. 72 paketlik tam regresyon bu aday için başlatılmadı.

| Paket | Geçen / toplam | Kalanın anlamı |
|---|---:|---|
| baseline | 43 / 48 | Beş eski LIST/DICT destek veya host açığı |
| typed | 28 / 30 | JS geniş integer Number hassasiyeti, WASM i32 literal sınırı |
| scopes | 28 / 30 | Yalnız WASM F32/F64 ARRAY öğe tipi kaybı |
| owners | 4 / 6 | RETURN+FINALLY iki native: STRING builtin yanlış OBJECT çıkarımı |
| owners_throw | 2 / 3 | Capture failure MIR-x64: aynı STRING statik ret; leak ölçülmedi |
| class | 6 / 6 | Altı motorda7; JS NaN→BigInt regresyonu giderildi |
| rejections | 78 / 78 | 78 beklenen ret; JSON code/layer/message aynı |
| loader | 8 / 8 | 4 gerçek paket pozitif +4 gerçek beklenen build reddi |
| relative | 1 / 1 | Göreli ..\out artık array-bounds çökmesi üretmiyor |

Ret başarısı çalışan dil özelliği değildir. Owner geçmeyen üç hücre semantic aşamada durdu; sayaç ölçülemedi, sıfır sızıntı denmez. Geçen altı owner hücresi gerçek 0 owner / 0 byte farkı verdi. Genel S030/S135 açık.

## ARRAY widening alt vakaları

Bu 36 alt değerlendirme, 6 program yürütmesinden türetilmiştir; toplam test sayısına 36 yeni çalıştırma olarak eklenmez.

| Alt vaka | AST | MIR | MIR-x64 | AST-x64 | JS | WASM |
|---|---|---|---|---|---|---|
| I32→F64 FOR | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ |
| I32→F64 DO | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ |
| F32→F64 FOR | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | KALDI: 1,2 |
| F32→F64 DO | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | KALDI: 1,2 |
| U8→U32 FOR | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ |
| U8→U32 DO | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ | GEÇTİ |

## Yakın kapsamın global ARRAY yerine seçilmesi

PARAM, LOCAL ve korunmuş GLOBAL ayrı çıktı etiketleriyle ölçüldü. Alt değerlendirmeler aynı altı program yürütmesindendir.

| Grup | AST | MIR | MIR-x64 | AST-x64 | JS | WASM |
|---|---|---|---|---|---|---|
| PARAM | GEÇTİ: 7,7 | GEÇTİ: 7,7 | GEÇTİ: 7,7 | GEÇTİ: 7,7 | GEÇTİ: 7,7 | GEÇTİ: 7,7 |
| LOCAL | GEÇTİ: 9,9 | GEÇTİ: 9,9 | GEÇTİ: 9,9 | GEÇTİ: 9,9 | GEÇTİ: 9,9 | GEÇTİ: 9,9 |
| GLOBAL | GEÇTİ: 100,200 | GEÇTİ: 100,200 | GEÇTİ: 100,200 | GEÇTİ: 100,200 | GEÇTİ: 100,200 | GEÇTİ: 100,200 |

## STRING statik çıkarımı ve geniş integer ayrımı

`STRING(16,65)` sıradan STRING atamasında eski `1c` ve ilk `1f` adayında da OBJECT sanılıp reddediliyor. EACH eski kapıyı atladığı için1c ile çalışıyordu; ortak gate bu mevcut statik hatayı ortaya çıkardı. Kaynak sahibi STRING→TYPE_STRING imzasını ve MIR LOAD_INDEXED elementType bilgisini ikinci adaya ekliyor. Kapı atlanmadı, ret oracle'ı bu yasal metni reddetmeye çevrilmedi.

İzole pozitif I64/U64 MAX testi: eski `1c` JS `-9.223372036854776e+18;0`, ilk `1f` `9.223372036854776e+18;1.844674407370955e+19`. Yeni işaret/sıfır sarımı giderilmiş, tam değer hassasiyeti hâlâ yanlış; kesin 64 bit oracle iki adayda da KALDI. Claude'un ayrı `i64_u64` dosyasındaki MIN aritmetik ifadesi ilk `1f` gate'inde F64→I64 ret verdi; o ret tam 64 bit desteği kanıtı değildir.

JSON retlerinde bilinen kaynak konumu 12/78: iki parser arity vakasının12hücresi konum bildiriyor; 66 semantic hücre line 0 / known=false sınırını koruyor. Kod/katman/mesaj eşliği geçti diye konum standardı kapatılmadı.

Ham dosya yolları, bütün SHA'lar ve alt vaka çıktıları `CL01_ODAK_1F2287_MANIFESTI.json` içindedir. Önceki başarısız ve ara aday kayıtları silinmedi.
