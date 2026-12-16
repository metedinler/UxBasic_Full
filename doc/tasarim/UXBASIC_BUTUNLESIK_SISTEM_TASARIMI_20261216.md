# uXBasic — Bütünleşik sayısal, bildirimsel ve kütüphane sistemi
## Teknik şartname, mimari sözleşme ve uygulama planı

**Belge kimliği:** UXB-BIS-20261216-R1  
**Tarih:** 16 Aralık 2026  
**Statü:** Birleştirilmiş teknik tasarım; yeni öneriler proje sahibi onayına tabidir.  
**Kapsam:** LIBTYPE v1/v2, kesin rasyonel ve sabit ölçekli ondalık aritmetik, BIG ailesi, ABI BINARY, COBOL kayıt uyumluluğu ve ayrı UX-COBOL derleyicisi, fonksiyonel ve bildirimsel programlama, ortak kütüphane ve sağlayıcı sistemi, tekil MIR ve çoklu hedefler.

---

## 0. Belgenin amacı ve statü sistemi

Bu belge 16 Aralık tarihli sekiz girdi metnindeki tasarımları, tarihsel kaynak bulgularını ve önceki görüşmelerde aktarılan R2 kararlarını **tek bir sistem sözleşmesine** indirger. Amaç yeni bir uXBasic çekirdeği icat etmek değil, mevcut mimarinin tekrarlarını azaltarak yeteneklerini tamamlamaktır.

| İşaret | Anlamı |
|---|---|
| K | Girdilerde korunmuş karar olarak aktarılan sözleşme |
| H | Önceki belgelerde tanımlanmış hedef; çalışır kod olduğu anlamına gelmez |
| B | Tarihsel kaynak, manifest veya envanter bulgusu |
| Y | Bu belgede somutlaştırılan yeni öneri; onaya tabi |
| D | Güncel kaynak/derleme/çalışma testiyle doğrulanması gereken konu |

Girdi metinleri önceki araştırmaları tanımlar; son kaynak ağacının eksiksiz denetimi değildir. Belgedeki hedef sözdizimleri mevcut derleyici ile çalıştırılmış örnekler değildir. Önerilen dahili kayıtlar, servis ve dosya isimleri mevcut kodda bulunmuş gibi yorumlanamaz. Yeni tasarımın kabulü, uygulanmış olmasından ayrı bir aşamadır. Kullanıcı tarafından önceden alınan kanonik kararların asli metni, uyuşmazlık durumunda bu senteze önceliklidir.

**Ana ilke:** Önce mevcut yeteneği bul, sonra gerçek eksikliği kapat. Aynı algoritmayı, kayıt tablosunu, tip sistemini, yorumlayıcıyı veya çalışma zamanı motorunu ikinci kez yazma.

## İçindekiler

1. Kaynak sentezi ve çelişki çözümü
2. Bütünleşik mimari
3. Tip, işlem ve provider registry
4. Sayısal tipler ve dönüşümler
5. LIBTYPE v1/v2 ve RATIONAL
6. FIXEDPOINT ve DECIMAL profili
7. Fiziksel kayıt, BCD ve ABI BINARY
8. Matematik ve kütüphane bütünleşmesi
9. Bildirimsel akış ve klasik döngüler
10. TABLE ve analitik sorgular
11. Lambda, closure, EFFECTS, PIPE ve reaktif sistem
12. Tekil MIR ve hedefler
13. UX-COBOL derleyici tasarımı
14. Manifest ve fiziksel dağıtım
15. Testler, benchmark ve kabul ölçütleri
16. Uygulama safhaları ve karar defteri
17. Ek: kütüphane kataloğu ve kaynaklar

# 1. Kaynak sentezi ve çelişki çözümü

## 1.1. Girdiler

| Kaynak | Ana konu | Yeni sistemdeki konumu |
|---|---|---|
| S1 — 095136 metni | COBOL, fixed-point, kayıt layout'u, performans | İhtiyaç analizi; benchmark iddiası deneysel kanıt değildir. |
| S2 — (2) 095225 | Eski UX-COBOL, BIGD, decimal ve COMP-3 | Exact aritmetik ve codec; ilk yeni core DECIMAL önerisi daha sonraki LIBTYPE kararıyla daraltılır. |
| S3 — (3)(6) | R2 sayısal kurallar | Yeni çekirdek geniş integer ve tekrar parse/round motoru önerileri iptal. |
| S4 — (4)(2) | BIGINIT, BIGI/BIGF/BIGD/BALL, F80 | Hassasiyet, temsil ve scale ayrı kavramlar. |
| S5 — (5)(1) | LIBTYPE, RATIONAL, FIXEDPOINT | Exact tiplerin birinci sınıf kütüphane tipleri olarak bağlanması. |
| S6 — (6) | Matematik ve kütüphaneler | Ortak tampon/ownership, operation registry, var olan provider'lar. |
| S7 — (7) | Manifest ve DLL envanteri | 47 kanonik kitaplık, 94 tarihsel DLL; farklı zaman ve sayım evrenleri. |
| S8 — (8) | JavaScript, imperative/declarative | MAP/FILTER/REDUCE, STREAM, TABLE, lambda, EACH, EFFECTS, OBSERVABLE. |

## 1.2. Çelişki çözme tablosu

| Eski öneri veya yanlış varsayım | Bütünleşik yaklaşım |
|---|---|
| I128/U128/I512 çekirdek tamsayı tipleri | D-023 korunur. BIGI ve LIBTYPE temsil seçenekleri; geniş ara işlem public core type değildir. |
| BIGD finansal sabit noktalı sayıdır | BIGD tarihsel kaynakta MPFR tabanlı bilimsel ondalık hassasiyettir, fixed scale değildir. |
| BIGD'nin anlamını değiştirmek | Var olan semantiği koru, exact decimal ayrı LIBTYPE sözleşmesi. |
| Yeni core DECIMAL + DEC_* MIR komutları | Önce LIBTYPE v2, generic operation dispatch ve mevcut MIR; yalnız kanıtlanmış ihtiyaçta extension. |
| FIXEDPOINT(B,S) = DECIMAL(P,S) | Bit aralığı ile ondalık digit aralığı farklı, tek exact matematik motoru. |
| Her tür için ayrı VAL ve rounding motoru | Tipli parse, rounding, hata ve CHECK altyapısına adapter. |
| RATIONAL ve fixed için ayrı büyük sayı motoru | Ortak kesin katsayı aritmetiği, farklı tip invariantları. |
| Native STRUCT disk kaydı ile eşit | Native/C ABI ayrı, ABI BINARY wire codec ayrı, BCD onun açık codec'idir. |
| FOR eski ve kaçınılması gereken yapı | Klasik döngü ve bildirimsel yapı eşit derecede meşru. Seçim işe ve ölçüme bağlı. |
| Bütün matematik DLL'leri tek DLL olmalı | Tip/işlem/sahiplik sözleşmesi ortak; uzman motorlar ve bağımsız paketler kalır. |
| Manifestte kayıt = çalışan DLL | Hayır; kaynak, build, export/import, load ve execution ayrı kanıt. |
| 47, 94, 86, 1.131, 2.422 aynı varlık sayısı | Farklı snapshot ve envanter evreni. |
| COBOL komutları uXBasic'e eklenmeli | UX-COBOL ayrı frontend, ortak aritmetik/codec/MIR sözleşmesi tüketicisi. |
| JS/WASM her native kütüphaneyi çalıştırır | Açık backend capability, provider veya host import; destek yoksa fail-close. |

# 2. Bütünleşik mimari

~~~text
 Uygulamalar / ayrı UX-COBOL frontend / bilim / finans / AI / oyun
                                 |
 uXBasic: BASIC + LIBTYPE + GENERIC + STREAM + TABLE + PIPE + EVENT
                                 |
 Lexer -> Parser -> AST -> Binding -> Type/Effect/Ownership Resolution
                                 |
       Type Registry --- Operation Registry --- Provider Registry
                                 |
                    Kanonik typed MIR + verifier
                                 |
   AST yürüten | MIR yürüten | x64 native | C transpiler
                          | Linux native | JS/WASM profili
                                 |
            Ortak runtime ABI, error bridge, provider adapter
                                 |
  Exact integer       Tipli numeric buffer       Stream / Query
  LIBTYPE yaşam       Shape/Layout               Event/Scheduler
                                 |
  GMP/MPFR/BIGI       uxmathcore                 uxdataframe/DuckDB
  uxmath/uxgsl        uxmatrix/uxtensor          uxcollections
  uxstats/uxstats2    uxaimath/uxnn/uxonnx        uxb_runtime
                                 |
              Platform yükleyici / DLL / SO / host imports
~~~

Ortak kayıt tablosu algoritma motoru değildir. Örneğin matris kendi veri sahibinin üzerinden ortak tampon görünümü sunabilir; bütün matrisleri ikinci bir yığına kopyalamak gerekmez.

## 2.1. Sorumluluklar

| Katman | Kanonik sorumluluk | Yasaklanan tekrar |
|---|---|---|
| Lexer/parser | Grammar, token, kaynak izi | DLL çözümleme ve runtime matematik |
| Resolver | Binding, overload, tip, etki, layout ve ownership | Her backend'de ayrı semantik çözümleme |
| Type registry | Type identity, generic, layout, lifecycle | Paralel bağımsız tip tabloları |
| Operation registry | Op identity, imza, result rule, conversion, effects | Her kitaplık için aynı operation'ın bağımsız semantiği |
| Provider registry | Type/op/backend uyumlu motor seçimi | Yaklaşık motorun exact işlemin yerine sessizce geçmesi |
| MIR | Tiplenmiş akış, sahiplik, hata yolları | Tekrar string adı arama |
| Backend | Lowering, hedef ABI, kod üretimi | Parser ve semantik MIR'yi yeniden üretmek |
| Runtime | Bellek, handle, callback, görev, event, FFI | Mevcut uzman algoritmaları çoğaltmak |
| Kütüphane | Uzman algoritma, provider adapter | Dil grammar'ını yorumlamak |
| Paket | Kaynak/binary/test bağlama | Eski manifest sayısını güncel binary kabul etmek |

TypeId, OpId, ProviderId sayısal iç kimlikleri sıcak işlem yolunda kullanılır. İsim ve alias çözümü frontend/bağlama sınırında gerçekleşir. Sıcak yollardaki map/cache ve binary symbol cache ana registry'nin türetilmiş indeksleridir, ayrı otorite değildir. Public komut adlandırması ve case-insensitive çözüm korunur; dış native sembol adı gerçek ABI'nin case-sensitive yazımını kullanabilir.

## 2.2. Değişmez ilkeler

- Bir matematiksel işlemin bir kanonik anlamı; imzaya, tipe ve hedefe göre birden çok implementation.
- Derleme zamanı semantics ile runtime provider implementation ayrıdır.
- Backend eşdeğerliği aynı fiziksel temsil değil aynı görünür anlam, hata, değerlendirme sırası, ownership ve rounding politikasıdır.
- Source/manifest/physical binary/API/test kanıtı aynı commit ve build id ile ilişkilendirilir.
- uXm ve uXBasic birbirinden ayrıdır; uXm servis komutları yanlışlıkla uXBasic'e aktarılmaz.
- Kitaplıkların lisansları, dağıtım koşulları ve target link biçimi bileşen bazlı denetlenir.
- Mevcut kodun başarısını varsayarak yeni tasarımın hazır olduğunu ilan etme; her safhada negatif testler ve parity gerekir.

# 3. Tip, işlem ve sağlayıcı registry

## 3.1. TypeRef (K/H: F-010, F-014…F-019; D-080/D-081)

Mantıksal kayıt taslağı (Y; gerçek struct adı değildir):

~~~text
TypeRef
  type_id             compilation-local numeric id
  stable_key          namespace + name + semantic revision
  family              scalar / record / library / ...
  args[]              canonical TypeId veya doğrulanmış sabit parametre
  generic_origin      template key
  storage_kind        VALUE | MANAGED | BORROW | OPAQUE_TOKEN
  layout_id           LayoutRegistry ref
  ownership_id        OwnershipRegistry ref
  traits              numeric / ordered / hashable / iterable ...
  op_set_id           OperationRegistry ref
  requirements        logical capabilities
~~~

TypeId build'ler arasında sabit sayı olmak zorunda değildir. Kalıcı metadata stable_key ve schema hash taşır. Generic kimlik template, kanonik parametreler ve target/layout/uyumlu provider revision ile tekilleştirilir. TypeRef içinde DLL ismi değil gereken capability bulunur.

Layout kaydı: sizeBytes, alignmentBytes, strideBytes, storage representation, field descriptor (FieldId/offset/TypeId), padding, native ABI ve optional wireCodecId. Layout resolver saf ve deterministik; size × count, offset + size overflow checked. F80 payload, object size ve stride ayrı; SIZEOF native storage, wire uzunluğu codec metadata'dır.

| Ownership | Kopyalama | Ömür sonu |
|---|---|---|
| Trivial VALUE | BITCOPY | NONE |
| Managed inline | Tanımlı COPY/MOVE | DROP |
| Ref-counted | RETAIN veya gerçek clone | RELEASE |
| Unique owner | MOVE; copy ancak açık clone | DROP |
| Borrow/view | Owner lease, süre sınırı | Lease end |
| Opaque token | Provider validate, retain/transfer policy | Release + invalidation |

Opaque U64 token gerçek PTR değildir. Provider, type/domain/generation doğrular. Owner kapanırken yaşayan view varsa sözleşmeye göre release ertelenir veya işlemin geçersiz olduğu bildirilir. Native callback'in tuttuğu owner lease de aynı kurala bağlıdır.

## 3.2. Operation registry

~~~text
OperationDescriptor:
  op_id, canonical_name, signature_pattern, overload_constraints
  result_type_rule, conversion_policy, error_and_overflow_rule
  evaluation_order, effect_set, ownership
  shape_constraints, const_eval_policy
  optional_intrinsic_key, decision_refs[]
~~~

Örneğin ADD için I64, RATIONAL, FIXEDPOINT veya MATRIX overload'u vardır. Elementwise MUL ile MATMUL aynı matematiksel işlem değildir. SUM integer exact ve SUM F64 reduction, aynı public isimle farklı typed imzalara bağlanabilir. Adların benzer olması kodu birleştirmek için yeterli değildir. İmza, semantik, precision, shape, mutation, error ve ownership eşdeğer olmalıdır.

## 3.3. Provider registry

~~~text
ProviderDescriptor:
  provider_id, stable_key, semantic_revision, library_id
  api_version, abi_revision, target_triples
  operations[], compatible_type_patterns[], storage_contract
  capabilities[], dependencies[], lifetime, thread/reentrancy
  availability_probe, fallback_policy, priority
~~~

Seçim sırası: exact semantic match → type/shape → backend → ABI/ownership → version/dependencies → profile/priority. Fallback aynı görünür semantiği sağlamalıdır. Approximate fallback exact aritmetik için kabul edilmez. Destek yoksa diagnostic, null handle ile devam yok. Runtime dinamik provider seçimi varsa actual provider kaydı raporlanır.

### Bağlama protokolü

1. Token/operator kanonik kimliğe bağlanır.
2. Operand ve literal TypeRef'leri çözümlenir.
3. Overload kümesi, constraints ve conversion matrix uygulanır.
4. ResultRule sonucu hesaplar; belirsizlik açık cast veya tanı ister.
5. Provider capability ve ABI doğrulanır.
6. Ownership/cleanup yolları eklenir.
7. Typed MIR kaydı üretilir; backend sayısal ID üzerinden çalışır.
8. Tanı/debug için public isim, kaynak span, stable key ve provider korunur.

Önerilen şema yalnız mevcut kayıtların denetiminden sonra eklenir; örneğin:

~~~json
{
  "schema": "uxb.operation.proposal.v1",
  "semanticKey": "numeric.exact.fixed.add@1",
  "operation": "ADD",
  "operands": ["FIXEDPOINT", "FIXEDPOINT"],
  "resultRule": "exactScaleMax",
  "evaluation": "leftToRightOnce",
  "effects": ["ALLOC", "THROW"],
  "bindings": [
    {"provider": "exactInteger", "implementation": "checkedSmall"},
    {"provider": "exactInteger", "implementation": "wideExact"}
  ],
  "fallbackPolicy": "sameSemanticsOnly",
  "status": "proposed"
}
~~~

ALLOC/THROW burada muhafazakâr üst sınır olabilir. Optimize edilmiş çağrının gerçekten daha dar etki kümesi olduğu ispatlanabilir; effect annotation tek başına güvenli yürütme garantisi değildir.

# 4. Sayısal tipler ve dönüşümler

## 4.1. Mevcut aileleri koruma

| Tip | Temsil | Matematiksel amaç |
|---|---|---|
| I8…I64, U8…U64 | Sabit genişlikli tamsayı | Temsil aralığında exact; R2 taşma kuralları |
| TipN | İlgili integer genişliği + sentinel | NAN/INF ve doygunluk R2; ordinary integer ile karışmaz |
| F32/F64 | İkili kayan nokta | Yaklaşık değer |
| F80 | Extended precision | 10 byte payload; native stride/ABI ayrıca doğrulanır |
| F128 | Yüksek ikili hassasiyet | Approximate float |
| BIGI | GMP/büyük tamsayı heap handle | Kaynak sınırları içinde exact |
| BIGF(p) | MPFR, p bit hassasiyet | Bilimsel yaklaşık hesap |
| BIGD(d) | MPFR, anlamlı decimal digit ile ayarlanan ikili hassasiyet | Fixed decimal değildir |
| BALL(p) | Merkez/radius veya kapsama modeli | Güvenli enclosure ancak doğru dışa rounding ile |
| RATIONAL | NUM/DEN I64 referans LIBTYPE | Exact kesir |
| FIXEDPOINT/DECIMAL | Önerilen exact coefficient ve scale | Kurumsal/finansal hesaplar |

S4'te BIGD için yaklaşık MPFR hassasiyet formülü ceil(d×log2(10))+16 olarak aktarılır. d=80 için yaklaşık 282 bit. Bu formül ve BIGD default değeri bütün runtime kurucularında doğrulanmalıdır: eski kılavuzların biri 80 bit, diğeri 80 decimal digit belirtmiştir. Hassasiyeti artırmak 0.1'i ikili sonlu temsilde exact decimal yapmaz. BIGD(80) noktadan sonra 80 basamak değildir. BIGI'nin handle'ı 64 bit ise payload hassasiyeti 64 bit demek değildir.

~~~basic
' Önceki belgelerdeki BIGINIT hedef örnekleri
DIM a AS BIGF(256)
a = BIGINIT(BIGF, "1.2345", 256)
DIM b AS BIGD(80)
b = BIGINIT("BIGD", "123.45", 80)
DIM c AS BALL(256)
c = BIGINIT(BALL, "3.14", 256)
~~~

BIGINIT gerçek overload/default, BIGF/BALL round, BIGD precision propagation, BIGI 0 precision formu, allocation ve stale token davranışı D görevleridir. BALL matematiksel enclosure ile deneysel standard sapmayı otomatik eşitlemez. F80'i 10 payload byte olduğu için her ABI'de 10 stride kabul etme; alignment, arrays, return, FFI ve serialization ayrı test edilir.

## 4.2. Ortak rounding sözleşmesi

R2 D-029…D-041 çerçevesi korunur. FLOOR, CEIL, TRUNC, EVEN, AWAY matematiksel yönleri:

| x | FLOOR | CEIL | TRUNC | EVEN | AWAY |
|---:|---:|---:|---:|---:|---:|
| 2.5 | 2 | 3 | 2 | 2 | 3 |
| 3.5 | 3 | 4 | 3 | 4 | 4 |
| -2.5 | -3 | -2 | -2 | -2 | -3 |
| -3.5 | -4 | -3 | -3 | -4 | -4 |
| -2.1 | -3 | -2 | -2 | -2 | -2 |

AWAY, en yakına ve eşitlikte sıfırdan uzağa; her küsuratı dışa taşıyan ceiling benzeri yön değil. ROUND default EVEN bilgisi korunur. INT/FIX/CINT/CLNG ve explicit cast result type/alias kuralları değiştirilmez; S3'te CLNG sonucu I32 olarak geçmektedir, özgün R2 ve test ile doğrulamadan I64'e çevrilmez.

CHECK'in mevcut integer/TipN semantiği korunur. Yeni exact LIBTYPE representability invariantı her durumda denetlenir (Y); CHECK OFF ile invalid decimal katsayının wrap edilmesine izin verilmez. Rounding, cast, precision ve overflow ayrı işlemlerdir.

## 4.3. Conversion matrix (Y: LIBTYPE entegrasyonu)

| Kaynak → hedef | Politika |
|---|---|
| Integer → integer | R2 signed/unsigned ve aralık |
| Integer → fixed | Katsayı × 10^S; exact, aralık denetimli |
| Fixed → integer | Açık cast, mevcut TRUNC veya seçilen rounding |
| Fixed → fixed | Scale alignment; kayıplı küçültme explicit rounding |
| Exact → float/BIGF/BIGD | Açık kayıplı conversion |
| Float → fixed | Örtük dönüşüm yok, hedef rounding explicit; decimal metin dönüşümünden farklı |
| RATIONAL → fixed | Exact quotient/remainder, hedef scale ve rounding |
| Fixed → RATIONAL | C/10^S, normalize, v1 aralık doğrula |
| BALL → scalar | Belirsizlik kaybı explicit |
| NAN/INF TipN → exact | Temsil edilemez; hata/açık OPTION profili |

I64/U64 ve BIGI hiçbir exact yolda F64 üzerinden taşınmaz. NaN/inf hedef exact tipin normal değeri değildir. Dönüşüm dışında tipli literal bağlamı korunur.

## 4.4. Tipli parse

R2 D-050…D-055: VALI32 ve mevcut tipli VAL ailesi, VAL(OF T,s), T.Parse, STRICT default, LAX explicit. Tipsiz VAL ve VALINT geri gelmez. 6101 boş metin, 6102 syntax, 6103 range hatası. Yeni LIBTYPE adapter'i sign/digits/fraction/exponent olarak ayrıştırılan tokenı exact katsayıya geçirir; F64 intermediate kullanılmaz. Locale/parasal simgeler default numeric parse'a gizlice eklenmez; UI/record codec ayrı. Exact olarak atılabilir trailing zero ile kayıplı scale azaltma ayrılır. Yeni hata kodu gerekiyorsa mevcut diagnostic registry'den benzersiz atanır.

# 5. LIBTYPE v1/v2 ve RATIONAL

## 5.1. v1 referans RATIONAL

S5'te belirtilen manifest: manifests/library_types/uxmath/rational.library_type.json. Tarihsel model:

| Alan | Değer |
|---|---|
| NUM / DEN | I64 / I64 |
| Size / align | 16 byte / 8 byte (hedef doğrulaması gerekir) |
| Storage / copy | VALUE / BITCOPY |
| Clone / drop | BITCOPY / NONE |
| Operatörler | ADD SUB MUL DIV EQ NE LT LE GT GE CMP |
| MAGIC | TOSTRING CLONE HASH |

Invariant: DEN>0, gcd(abs(NUM),DEN)=1, zero=0/1. Son normalize değer I64'e sığmazsa error. I64_MIN için signed abs overflow engellenir, wide/unsigned magnitude kullanılır.

a/b+c/d: g=gcd(b,d), t=a*(d/g)+c*(b/g), u=(b/g)*d; normalize t/u ve final fit.  
Sub: aynı, eksi. Mul: çapraz gcd ile sadeleştir, çarp, normalize. Div: c=0 hata, c/d ters çevir ve normalize. Compare exact çapraz çarpım veya güvenli kesir karşılaştırma. F64 kullanma.

| Test | Sonuç |
|---|---|
| 1/3 + 1/6 | 1/2 |
| -2/-4 | 1/2 |
| 0/-8 | 0/1 |
| 2/0 | Hata |
| I64_MAX/1 + 1/1 | v1 aralık hatası |
| 3037000500/3037000501 × 3037000501/3037000500 | 1/1 |

## 5.2. v2 generic ve layout resolver

K/H: F-014 ile v1 sözleşmesi korunmalı, v2 generic ve layout resolver kapsamı. Y somutlaştırma:

- Versioned manifest reader; eski v1 descriptor anlamı değişmez.
- Generic template ile type parametre ve constant parameter ayrı. Sabit parametre domain kontrolü; örneğin bit/scale negatif olamaz.
- Singleton specialization registry, TypeId ve hedef/layout revizyonuna bağlanır.
- LayoutResolver saf, target-aware, size/align/stride, storage, ABI capability döndürür. Dinamik runtime precision ile statik layout karıştırılmaz.
- Operation slots typed pattern, overload ve MAGIC mevcut çözümlemeye bağlanır.
- COPY/CLONE/DROP/FORMAT/HASH, borrow, owner ve error contract doğrulanır.
- Unsupported target veya eksik provider erken tanı.
- Numeric/algebraic trait açılması explicit capability ile; her LIBTYPE numeric değildir.

Sıra: RATIONAL v1 kabul → v2 küçük generic/layout örneği → fixed decimal → matrix/tensor/complex adapter → gerçek ihtiyaca göre BIGRATIONAL, BIGCOMPLEX, QUATERNION, POLYNOMIAL, INTERVAL, DUAL, UNIT, DATAFRAME/GRAPH vb. INTERVAL ile BALL örtüşmesi önce analiz edilir. Yeni tip adayları otomatik onaylanmış çekirdek tipler değildir.

# 6. FIXEDPOINT ve DECIMAL profili (Y)

## 6.1. Matematik

İki nominal profil, tek exact coefficient engine. Hedef sözdizimi LIBTYPE v2 ve constant parameter desteğine bağlıdır.

- FIXEDPOINT(B,S): signed B-bit katsayı C, scale S.
- DECIMAL(P,S): signed en çok P decimal digit katsayı C, scale S.
- x=C×10^-S. B ikili storage/range sınırı, P decimal basamak sınırı, S ondalık ölçek.
- Önerilen ilk kapsam B ∈ {8,16,32,64,128,256,512}; 0≤S≤floor((B−1)log10(2)). DECIMAL 1≤P≤38, 0≤S≤P. Bu limitler release politikasıdır, matematiksel zorunluluk değil; sağlayıcı ile genişletilebilir.
- Signed ilk kapsam; unsigned format codec'te veya ayrı profil kararında.
- DECIMAL yeni core type değildir. İki profil aynı exact provider/round/parser hizmetine bağlanır.

| Profil | C sınırı | Aralık |
|---|---|---|
| FIXEDPOINT(8,2) | -128…127 | -1.28…1.27 |
| FIXEDPOINT(16,2) | -32768…32767 | -327.68…327.67 |
| FIXEDPOINT(64,2) | -9223372036854775808…9223372036854775807 | -92233720368547758.08…92233720368547758.07 |
| DECIMAL(5,2) | -99999…99999 | -999.99…999.99 |
| DECIMAL(12,2) | ±(10^12-1) | ±9999999999.99 |
| FIXEDPOINT(512,40) | -2^511…2^511-1 | Geniş exact katsayı |

B≤64 mevcut signed scalar; P≤18 için I64 yeterli, P=19 tüm decimal aralığına yetmez. Daha geniş tip için BIGI-backed managed coefficient veya kanıtlı fixed limb payload. B=512 bit matematiksel capacity 64 byte; managed storage/minimum allocation otomatik 64 byte değildir.

## 6.2. Provider

~~~text
 Fixed / Rational descriptor
           |
 ExactInteger abstraction (one provider contract)
     /                              \
 checked native small path      wide exact BIGI/GMP path
     \                              /
      final invariant + range check
~~~

Önce uxb_bigfp/GMP, uxmathcore, RATIONAL ve integer helpers taranır. Ortak exact engine mevcut modülde yaşayabilir; yeni DLL ancak bağımlılık yönü ve ölçülen gereksinim bunu gerektirirse. GMP struct'ı public ABI sınırından çıkmaz. Checked small intermediate sığmazsa exact wide yola geçebilir; final result sığıyorsa ara taşma gerçek hata değildir. C signed overflow UB, signed MIN abs ve MIN / -1 engellenir. Hedef x64 geniş çarpım intrinsic kullanabilir; yeni public I128/U128 gerekmez.

## 6.3. İşlem semantiği

| İşlem | Kesin ara sonuç |
|---|---|
| ADD/SUB | S=max(Sa,Sb); C=Ca×10^(S−Sa) ± Cb×10^(S−Sb) |
| MUL | S=Sa+Sb; C=Ca×Cb |
| DIV | Exact rational quotient; hedef S_out ve rounding belirlenmeli |
| CMP/EQ | Exact scale alignment/kesir karşılaştırması |
| NEG/ABS | Exact coefficient; final range |
| RESCALE | Delta≥0 ise 10^delta ile çarp; aksi halde quotient/remainder rounding |
| SUM | Exact accumulator; terminal scale/range |
| AVG | Exact SUM/count; explicit scale/round; empty NONE |

**Ara sonuç modeli:** ADD/SUB/MUL aynı ifade içinde exact temporary (katsayı + scale) ile değerlendirilir. Tipli assignment, explicit cast, arg/return veya terminal result sınırında destination representability kontrol edilir. Bu transient, yeni public core data type değildir; typed MIR'de cleanup/owner tanımlanır. Destinasyon olmayan veya inference belirsiz bir ifadede exact derived LIBTYPE specialization mümkün değilse explicit type/scale istenir. Integer ile fixed mixing (integer scale=0) ancak R2 overload rules ile uyumlu ise örtük; float/BIGD mixing explicit.

Daha dar scale'e atama yalnız kayıpsız ise implicit. Kayıplı ise explicit rounding. DIV sıfır hata; bağlamdan scale/round gelmiyorsa tanı. Kaynak operandlar soldan sağa birer kez değerlendirilir. Hedef değişken yalnız bütün kontroller başarılıysa güncellenir; dış yan etkilerin otomatik rollback'i anlamına gelmez.

### Exact division / rounding

a=Ca×10^-Sa, b=Cb×10^-Sb. k=Sb−Sa+S_out.

~~~text
if Cb == 0: error
N = Ca * 10^max(k,0)
D = Cb * 10^max(-k,0)
if D < 0: N = -N; D = -D
sign = sign(N)
q,r = divmod(abs(N), D)     // q>=0, 0<=r<D
if r == 0: magnitude=q
else:
  TRUNC: magnitude=q
  FLOOR: magnitude=q+(sign<0)
  CEIL:  magnitude=q+(sign>0)
  EVEN:  magnitude=q+(2*r>D or (2*r==D and q_is_odd))
  AWAY:  magnitude=q+(2*r>=D)
Cout = sign*magnitude
validate destination coefficient interval
commit result
~~~

Aynı quotient/remainder motoru scale küçültmede kullanılır. 2*r taşabilecekse r ve D−r kıyaslanır. Exponent/scale/byte/limb kaynak guard'ları allocation öncesinde. Hata yollarında temporary drop; exact aritmetik hata sonucu silent zero dönmez.

| Örnek | Exact ara | Hedef |
|---|---|---|
| 0.10+0.20 | C=30,S=2 | 0.30 |
| 125000.1234+150.25 | C=1251503734,S=4 | 125150.3734 |
| 12.34×2.515 | C=3103510,S=5 | 31.03510 |
| Aynı, S=2 EVEN | exact | 31.04 |
| Aynı, S=2 TRUNC | exact | 31.03 |
| 1/3, S_out=4 EVEN | N=10000,D=3 | 0.3333 |
| 2.345, S=2 EVEN | tie | 2.34 |
| 2.345, S=2 AWAY | tie | 2.35 |
| -2.345, S=2 FLOOR | remainder | -2.35 |
| -2.345, S=2 CEIL | remainder | -2.34 |

## 6.4. Parse/literal ve çıktı

Decimal token digits/scale bilgisi AST'de kaybolmamalı; önceden F64'e çevirip fixed'e cast etmek exact literal için yanlış. İlk güvenli yol tipli metin parse; context-typed literal sonra. Hedef örnek:

~~~basic
' Önerilen LIBTYPE v2 yüzeyi; güncel derleyicide doğrulanmamıştır
DIM balance AS DECIMAL(18,4)
DIM amount AS DECIMAL(12,2)
balance = VAL(OF DECIMAL(18,4), "125000.1234")
amount = VAL(OF DECIMAL(12,2), "150.25")
balance = balance + amount
PRINT balance
' Beklenen: 125150.3734
~~~

Canonical format: dot separator, nominal S basamak; negative zero normalize; locale UI katmanında. Same numeric value different scale ise numeric CMP EQ; dictionary mixed nominal type equality'ye izin veriyor ise hash normalize coefficient/scale ile aynı olmalıdır. Tipler eşdeğer değilse type identity hash sözleşmesinde korunur. Parse(format(x),T)=x; wire roundtrip ayrı.

Hatalar: invalid parameter, syntax, empty, zero divisor, inexact assignment, overflow, unsupported target, resource limit, stale handle. Var olan registry kodlarıyla eşlenir, bu belgede çakışan yeni sayısal hata kodu uydurulmaz. Assignment başarısızsa eski hedef değer korunmalı.

# 7. Fiziksel kayıt, BCD ve ABI BINARY

R2 D-069/D-073…D-076/D-087:

| Alan | Sözleşme |
|---|---|
| Native TYPE/STRUCT | Hedef layout, pack/align/size/stride/offsetof |
| UNION | Field offset 0; max storage round alignment; managed fields default ret |
| ABI C | Hedef C ABI, explicit packing; aggregate/callback adapter |
| ABI BINARY | Bağımsız wire codec; default PACK1 ALIGN1 little endian LSB0 |
| Bitfield | İlk scope unsigned, width/range, komşu bit korunur |
| Binary record | Raw byte buffer; managed/PTR/F80 otomatik wire'a taşınmaz |
| COMP-3 | Ayrı packed decimal nibble codec |

## 7.1. Packed decimal sözleşmesi (Y)

P toplam basamak, S fractional scale, P−S integer kapasitesi. Signed COMP-3 size=floor(P/2)+1 byte. Sign son nibble. İlk canonical profile positive C, negative D, unsigned F; diğer varyantları dialect allowlist ile açık destekle. Scale wire içinde ayrı saklanmaz, PIC/schema'dan gelir.

| PIC / değer | Bytes (hex) |
|---|---|
| S9(5)V99, +12345.67 | 12 34 56 7C |
| S9(5)V99, -12345.67 | 12 34 56 7D |
| P=6 S=2, +1234.56 | 01 23 45 6C |
| P=4 S=2, 0.00 | 00 00 0C |

Encode: schema doğrula → exact quantize veya explicit rounding → P digit/range → left zero-pad P digits → P çift ise leading pad nibble 0 → sign → byte üret → buffer boundary ve atomic commit. Decode: tam length → pad doğrula → digits 0…9 → sign allowlist → exact C=C*10+digit → sign ve zero normalize → destination fit. Malformed nibble 12 3A 56 7C reddedilir; 12 34 56 71 invalid sign; P=6 için 11 23 45 6C invalid leading pad. Üreticinin EBCDIC/COMP dialect'i codec profile ile doğrulanır. COMP-3 aritmetik motoru değil fiziksel format.

## 7.2. Örnek record layout (öneri, grammar değil)

~~~text
CustomerRecord file schema v1 (17 bytes)
offset 0   length 4  CustomerId   U32 little endian
offset 4   length 6  Balance      COMP3 P=10 S=2
offset 10  length 6  CreditLimit  COMP3 P=10 S=2
offset 16  length 1  Status       U8
~~~

Native CustomerRecord managed DECIMAL alanları taşıyabilir, memory memcpy ile 17 byte wire olmaz. Codec alan bazlı dönüşüm yapar; offset/size taşma ve bound, byte order ve encoding ayrı kontrol. Schema revizyonu migration olmadan eski dosyayı overwrite etmez.

## 7.3. COBOL veri tanımlarının karşılığı

| COBOL | Çözüm |
|---|---|
| PIC 9 / S9, V | Decimal type profile, display/binary/packed codec |
| PIC X(n) | Fixed length string/bytes, padding/encoding |
| COMP/COMP-5 | Dialect-specific binary integer codec/width/truncation |
| REDEFINES | Overlay/union benzeri shared byte view; group layout'a göre |
| OCCURS / DEPENDING ON | Array/stride, runtime bounds, schema |
| MOVE / COMPUTE | Frontend explicit destination scale/round/truncate |
| COPY / REPLACING | Ayrı UX-COBOL preprocessor ve kaynak izi |
| Sequential files | uxfs, record framing |
| Indexed files | Record-key adapter; SQLite var diye legacy format birebir olmaz |
| Encoding | EBCDIC/ASCII/UTF-8 ve açık code page policy |

# 8. Matematik ve kütüphane bütünleşmesi

## 8.1. Kütüphane sorumluluk matrisi (Y: kanonik operasyon sahipliği)

Bu tablo hangi işlem grubuna ilk başvurulacağını gösterir; var olan export'ları kaldırma talimatı değildir. Öncelik, güncel kaynak taramasında ortaya çıkan gerçek semantik ve API durumuna göre kesinleştirilir. Dış kütüphane ile fallback kaynakları aynı imza, sonuç ve hata kontratı sağladığında interchangeable olabilir.

| İşlem ailesi | İlk incelenecek mevcut motor | Diğer tüketiciler/adapter |
|---|---|---|
| Exact integer, büyük hassasiyet | uxb_bigfp/GMP/MPFR | RATIONAL, FIXEDPOINT, BIG aileleri |
| Temel scalar, rounding, dönüşüm | Core numeric registry, uxmathcore | Bütün matematik modülleri |
| Tipli buffer, vector, Dot/Norm/AXPY | uxmathcore | uxmath, uxmatrix, uxtensor, stats, AI |
| Genel math, polinom, ODE | uxmath | Bilim, modelleme |
| Özel fonksiyonlar, RNG, complex, root/integration | uxgsl/GSL | İstatistik, fizik, biyoloji |
| Dense matrix, solve/decomposition | uxmatrix/OpenBLAS veya mevcut fallback | Tensor, statistik, AI |
| Rank/dtype/shape tabanlı numeric data | uxtensor | Matris adapter, AI, model |
| Descriptive statistics | uxstats | Dataset/table |
| Advanced statistics/econometrics | uxstats2 | GLM ileride |
| Graph topology | uxgraph | Network/algorithms |
| Activation/loss/optimizer kernels | uxaimath | uxnn, uxnn2, uxnn3 |
| Network training | uxnn ailesi | Dataset/aimath/tensor |
| Inference | uxonnx/uxonnx2, uxllama | Model-specific provider |
| Typed table/dataframe | uxdataframe/DuckDB | TABLE grammar |
| Data prep/split/scaler/batch | uxdataset | Training/GLM |
| Generic collection/iterator | uxcollections + mevcut core iterator | STREAM/FOR EACH |
| Runtime scheduling/event | uxb_runtime | OBSERVABLE/PIPE/TASK |
| C FFI, callbacks, aggregate | uxffi, uxcapi | Diğer sağlayıcılar |

## 8.2. Tekrar analizi nasıl yürütülür?

İsim eşitliği ile duplicate kararı verilmez. Her public wrapper, native export, implementation ve vendor fonksiyonu aşağıdaki kayıtlarla eşleştirilir:

~~~text
module/function -> export symbol -> native implementation -> vendor call(s)
  public signature, native signature, calling convention, argument count
  mathematical operation, input dtype, output dtype, shape/layout
  mutates?, allocates?, owner?, error/status?, numerical method
  precision, rounding, overflow, special values, deterministic profile
  target availability, source path and line, tests, license
~~~

Örnek: uxmath.Dot ve uxmathcore.Dot aynı dtype/strides ve sum error modeline sahip ise canonical Dot operation'a iki görünüm olabilir. uxaimath activation fonksiyonu scalar sigmoid ile in-place tensor kernel farklı imzaya sahip, aynı matematiksel contract'ın iki implementation'ıdır; her iki export korunabilir. uxmatrix.Mul matrix product iken uxtensor.Mul elementwise ise duplicate değildir. GSL root solver ile uxmath root method farklı durdurma/solver state olabilir, semantic equivalence kanıtı olmadan alias olmaz.

Sınıflandırma: EXACT_ALIAS, SAME_OPERATION_DIFFERENT_PROVIDER, SAME_NAME_DIFFERENT_SEMANTICS, WRAPPER_ONLY, NATIVE_ONLY, FALLBACK, DEPRECATED_WITH_ADAPTER, UNKNOWN. Her aday için çağrı grafiği ve test. Önce wrappers normalize edilir, daha sonra gerçekten redundant implementation kaldırılır. Deprecated API için eski isim ve ABI bir uyumluluk süresi boyunca adapter üzerinden çalışır.

## 8.3. Ortak numeric buffer sözleşmesi

S6'da uxmathcore BufferCreate/BufferCast/BufferSlice, Dot/Norm/AXPY ve Resize gibi yetenekler belirtilmiştir. İlk aday mevcut uxmathcore altyapısıdır. Ancak eski raporda I64/U64'ün Double üzerinden geçirilmesi tespit edildiğinden mevcut temsil önce test edilir. Bu riski çözmeden sayısal buffer standardı ilan edilmez.

Mantıksal BufferView (Y):

~~~text
BufferView
  owner_token    provider-validated lease
  data_handle    logical buffer storage OR validated native pointer
  dtype_id       canonical TypeId
  rank
  shape[]        nonnegative dimensions
  strides[]      bytes in native view; unit explicit
  byte_offset
  capacity_bytes
  logical_element_count
  layout         row-major / column-major / strided / opaque
  access         readonly / mutable
  contiguous
  device         CPU or provider-specific capability
  ownership      owned / borrowed + valid duration
~~~

- Rank 0 scalar ve length 0 buffer ayrı; product(shape) overflow checked.
- Strides signed desteği gerekiyorsa min/max reachable byte offsets checked; ilk kapsam nonnegative stride olabilir. Negative stride desteği ilan edilmeden ters view kopya/adapter gerektirir.
- Offset, size, alignment, capacity ve dtype tam doğrulama; uxtensor F64 data ptr'ı F32 kabul edilemez.
- I64/U64 değerler exact erişimle taşınır. F64 dönüşüm gerekiyorsa açık CAST ve precision policy.
- Buffer owner kapandığında view dangling olamaz. Reallocation/resize sırasında borrow lease geçersizleşmemeli; ya resize ret ya copy-on-write/versioned allocation.
- Mutable alias ve overlapped operation için provider capability açık. Copy overlap durumunda memmove eşdeğeri; in-place math sadece destekli.
- Device veya opaque storage ham CPU pointer olarak verilmez; explicit host transfer.
- Allocation sayılarını ve bytes copied metricini test et.

## 8.4. Matris ve tensor

S6 kaynak bulgularına göre uxmatrix row-major double data region, OpenBLAS/fallback; uxtensor dtype alanıyla F32/F64/I64 native yetenek adayları. Wrapper her native özelliği açmayabilir. Yapılacaklar:

1. Dtype metadata ve gerçek export/usage doğrulaması.
2. Existing matrix/tensor owners için ortak BufferView adapter.
3. Shape ve stride check; row/column-major risklerini explicit mapping ile.
4. MATMUL contract: A m×k, B k×n, result m×n; k mismatch error; empty size politika; input overwrite yoksa belirt.
5. Elementwise op broadcasting: ilk mevcut davranış korunur, yeni broadcasting önerisi ayrı karar; silent reshape yok.
6. F64 decomposition, pivot, singularity/status semantics mevcut provider dokümanından çıkarılır.
7. BLAS fallback tolerance testi, bitwise parity zorunlu olmayan float sonuçları için norm/ULP/relative threshold tanımlanır.
8. LIBTYPE MATRIX ve TENSOR adapter, operator slots ve ownership tamamlandıktan sonra kayıt.

S6'da uxaimath.TensorGELU'nun uxtensor.DataPtr(t) ve Size(t) ile uxaimath_gelu_inplace_f64 native işlevine bağlandığı kaynak örneği vardır. Bu önemli bir mevcut köprü, ancak her dtype için güvenli olduğunu veya lease'in uygulandığını kanıtlamaz. Adapter F64/contiguous/range/mutable/owner doğrular. F32 ve I64 için doğru kernel yoksa error/explicit cast. Pointer'ı handle sanmak veya U64 tokenı ham PTR olarak geçirmek yasaktır.

## 8.5. İstatistik, GSL, GLM ve bilimsel sistem

İlk amaç ikinci GSL/matris motoru yazmak değil, mevcut yetenekleri tipli bağlamaktır. Gamma/Beta/Bessel/Airy/Coulomb/Debye/Legendre/Zeta/hypergeometric/Erf, RNG, integration ve root solver adayları uxgsl'de; GSL wrapper min API version ve native callback capability güncel manifestle doğrulanır. GSL exact decimal motoru değildir.

GLM sonraki ayrı domain paketi (Y). uxstats2 + uxmatrix + uxgsl + uxdataset/uxdataframe üzerinden IRLS/maximum likelihood altyapısı tasarlanabilir. Önce capability taraması: Gaussian/binomial/Poisson, NB2, ZIP, ZINB, link/dispersion, missing policy, convergence/status, covariance ve standard error. Var olan algoritmalar yeniden uygulanmaz. GLM family'sinin tümü şu anda çalışıyor iddiası yoktur. Sayısal doğrulama independent fixture/reference sonuçlarıyla yapılır; p-değerlerinde approximate algorithm veya tail underflow kullanıcıya bildirilir.

Polinom, complex ve vector için önce uxmath/uxgsl/uxmathcore implementation'ı; LIBTYPE yalnız yüzey/ownership bağlar. FLOAT precision ile RATIONAL exact profile aynı operasyon olmak zorunda değildir. Matris ve data frame typed public surface eğitim, bilimsel araştırma ve biyoproses için yüksek seviye ergonomi sunarken native kernel gerektiğinde doğrudan çağrılabilir.

## 8.6. Kütüphane kabul örneği

Birinci sınıf MATRIX hedef yüzeyi:

~~~basic
' Hedef örnek; MATRIX LIBTYPE adapter tamamlanmadan kullanılabilirlik iddiası yoktur
DIM A AS MATRIX
DIM B AS MATRIX
DIM C AS MATRIX
' A ve B uygun shape ile oluşturulmuş kabul edilir.
C = A * B
~~~

Resolver MATRIX MUL slotunu matematiksel matris çarpımı olarak bağlamış ise uxmatrix_mul/matching canonical provider çağrılır. Kullanıcı A * B yazdığı için yeni matris algoritması yazılmaz. C'nin owner'ı ve A/B lease'i operation result contract ile belirlenir. 2×3 ve 3×2 matriste 2×2 sonuç; uyumsuz 2×3 ile 2×2 error; input mutation test.

# 9. Bildirimsel akış ve klasik döngüler

## 9.1. Paradigma ayrımı

Emirsel programlama nasıl yapılacağını, bildirimsel programlama istediğimiz sonucu tarif eder. Fonksiyonel koleksiyon işlemleri çoğu durumda bildirimseldir ancak callback yan etki yapabilir; MAP tek başına saf/immutable program garantisi değildir. Klasik FOR daha düşük seviyede kontrol ve özel algoritma için vazgeçilmezdir. Modern JS motorları uygun callback'leri optimize edebilir; FOR her zaman hızlı, MAP her zaman yavaş iddiası geçersizdir. JS standard Array map/filter eager arayapı üretirken iterator helpers/generator tembel zincir kurabilir.

K: C-001 klasik FOR/NEXT, DO/LOOP, WHILE/WEND, IF/SELECT/GOTO/GOSUB/EXIT. C-002…C-007 FOR EACH sığ snapshot, DO EACH canlı okuma, BREAK/CONTINUE semantics. H: D-082/D-083, BSS CMD-10/11/12, U075–U077 lazy STREAM / MAP / FILTER / REDUCE / TAKE / SKIP / lambda.

## 9.2. Aynı algoritma, üç yüzey

~~~basic
' Klasik yaklaşım
DIM toplam AS I32 = 0
FOR EACH x IN 1, 2, 3, 4
    DIM y AS I32 = x * 2
    IF y > 4 THEN
        toplam += y
    END IF
NEXT
PRINT toplam
~~~

~~~basic
' BSS 1.0'dan aktarılan hedef ifade
DIM toplam AS I32
toplam = sayilar.MAP(x => x * 2).FILTER(x => x > 4).REDUCE(0, (a,b) => a+b)
PRINT toplam
~~~

~~~javascript
const toplam = [1,2,3,4]
  .map(x => x * 2)
  .filter(x => x > 4)
  .reduce((a,b) => a+b, 0);
~~~

Matematiksel çıktı: 14. uXBasic'te REDUCE seed sırası ilk argüman; JS'de callback sonra seed. Bunları birebir aynı çağrı formatı sayma.

## 9.3. FOR EACH ve DO EACH

| Konu | FOR EACH | DO EACH |
|---|---|---|
| Source expression | Girişte bir kez | Source sözleşmesi; skaler listede sıra geldikçe |
| Skaler virgüllü liste | Her expression girişte bir kez | İlgili öğe sırası geldiğinde bir kez |
| Collection membership | Girişte independent shallow snapshot | Canlı provider okuma |
| Mutasyon | Sonraki membership snapshot'tan | Provider kurallarına bağlı |
| Derin copy | Hayır | Hayır |
| BREAK / CONTINUE | Destek | Destek |
| Early exit cleanup | Snapshot ve owner release | Iterator close/lease release |
| Indeks/ikinci değişken | İlgili type adapter semantiği | İlgili provider kuralları |

Dizi/LIST için index sırası; DICT key/value; SET üye; STRING/WSTRING Unicode kod noktası ve sıra bilgisi gibi tarihsel kılavuz yüzeyleri gerçek parser/provider ile doğrulanır. Virgüllü listeyi birden fazla iterable concat grameri sanma. Snapshot membership değişmez, referans nesnesinin içeriği değişebilir. DO EACH mutasyonunun sonsuz dolaşımı veya index kayması kullanıcı/provider sorumluluğunda açıklanır; invalid iterator memory corruption'a izin vermez. BREAK döngüyü keser, bu döngünün ELSE kolunu çalıştırmaz; CONTINUE aynı döngüde sıradaki iterasyona geçer; RETURN çevreleyen yordam/lambda dönüşüdür.

## 9.4. STREAM temel modeli

Generic tek tüketimli typed stream; normal collection bir stream değildir. Source adapter gerektiğinde LIST/ARRAY/TABLE/vb. veriyi iterator'a dönüştürür. Source'un snapshot/live/borrow visibility politikası explicit olmalıdır; FOR EACH snapshot semantiği STREAM'e kendiliğinden taşınmaz.

~~~text
Iterator<T> / StreamState:
  state     NEW | ACTIVE | EXHAUSTED | FAILED | CLOSED
  source_owner / lease
  element_type_id
  next operation
  close operation
  optional cancellation / resource budget
  current execution context and cleanup chain

next:
  NEW -> ACTIVE, generator first resume
  ACTIVE -> value | END | error
  END -> EXHAUSTED; release according to close contract
  error -> FAILED; cleanup
close:
  all outstanding valid resources release, finally exactly once
  CLOSED is terminal; repeat close idempotent
~~~

Gerçek IIterator<T> ve Next/Close API'si daha önceki interface/OPTION/RESULT contract'ından türetilir; yeni paralel iterator interface gerekmez. Element NONE ile stream END ayrılmalıdır. Generator body oluşturulurken çalışmaz, ilk Next'te başlar; YIELD askıya alır. Normal handle döndüren rutin RETURN kullanabilir; generator payload RETURN ile dönmez (D-082). Close askıda FINALLY/drop'u çalıştırır; hata önceliği R2 cleanup rules.

## 9.5. İşlemlerin exact sözleşmesi

| İşlem | İmza mantığı | Davranış |
|---|---|---|
| MAP | Stream<T>, T→U → Stream<U> | Callback tüketimde, öğe başına bir kez |
| FILTER | Stream<T>, T→Boolean → Stream<T> | TRUE seç; callback bir kez |
| TAKE(n) | Stream<T>→Stream<T> | En çok n item; n=0 hiç Next çağırmamalı |
| SKIP(n) | Stream<T>→Stream<T> | İlk n item tüket; ardından kalan |
| REDUCE(seed,f) | Stream<T>, A, (A,T)→A → A | Terminal left fold; empty=seed |
| TO LIST | Stream<T>→LIST<T> | Terminal materialization |
| SNAPSHOT | Source→snapshot adapter | Explicit capture; shallow policy |
| CLOSE | Stream→void/status | Upstream cleanup, idempotent |

n negatif ise syntax/type/runtime range error; count integer. TAKE n=0 için yalnız kaynak elde edilmişse gereken owner cleanup; generator body yan etkisi tetiklenmemeli. REDUCE initial value bir kez değerlendirilir; empty kaynak seed ile sonuç. Callback exception/hata -> stream failure + upstream close. Bir terminal tüketimden sonra yeniden kullanım varsayılan hata; replayable collection tekrar ayrı yeni stream yaratır. Iterator öğesi managed ise map/filter/drop ve reducer state assignment ownership kurallarına uyar.

### Lazy yürütme algoritması

~~~text
Map.next:
  v=upstream.next()
  if END or error: propagate
  return f(v) with ownership transfer

Filter.next:
  loop:
    v=upstream.next()
    if END or error: propagate
    if predicate(v): return v
    drop rejected owned value

Take.next:
  if remaining==0: close upstream, return END
  v=upstream.next()
  if END or error: propagate
  remaining -= 1
  return v

Reduce:
  state=seed
  try:
    while item from stream:
      state=step(state,item)  // once, left-to-right
    return state
  finally: close stream
~~~

Take son öğeyi verdikten sonra terminal consumer Next istemeyebilir; consumer veya scope Close garantisi gereklidir. Infinite source üzerinde FILTER hiç eşleşme bulamazsa sonlanma garanti değildir; TAKE output limit her zaman upstream iş sınırı değildir. MAX_ITER/MAX_MS/MAX_SIZE guard'larının mevcut tasarımı kullanılabilir; time guard deterministic sonuç değil kaynak limitidir.

## 9.6. Fusion ve performans

Lazy implementation bağımsız ara dizileri zorunlu kılmaz, ama callback çağrı, iterator dispatch, closure allocation ve boxing maliyetleri olabilir. Önce doğru iterator pipeline, sonra kanıtlı fusion.

Örnek zincir: MAP(x×2) → FILTER(x>4) → REDUCE(sum).
Tek döngü lowering ancak aynı görünür değerlendirme sırası/side effects/error/drop/yield preserved ise:

~~~text
acc = seed
for item from source:
  tmp = map(item)
  if pred(tmp):
    acc = step(acc,tmp)
return acc
~~~

Bu örnek tek exact STREAM zincirinin lazy gözlemini korur. Eager Array.map önce bütün map callback'lerini, sonra filter callback'lerini çalıştırır; eager API'yi otomatik lazy'e dönüştürmek yan etki sırasını bozabilir. Pure callback bile exception ve termination özellikleri ayrı; operator fusion reorder için ayrıca kanıt. Vectorization/parallel reduce F64 sum sırasını değiştirebilir; strict mode aynı sıra, explicit fast mode tolerance ve reproducibility politikasıyla.

Bellek teorisi: N=1,000,000 F64, input 7.629 MiB; filter pass rate %50 ise eager ara numeric payload N×8 + 0.5N×8 = 11.444 MiB. Lazy pipeline full intermediate allocation gerektirmeyebilir; actual peak ölçülür. Bu JS heap footprint veya uXBasic benchmark değildir. Time complexity lineer olsa da constant factors, alloc, copy ve cache farkı vardır.

## 9.7. Early termination geliştirme adayları (Y)

FIND/SOME/EVERY/NONE gibi terminal işlemler kullanıcı ihtiyacına göre mevcut iterator operations ile karşılanabiliyorsa yeni keyword gerektirmez. Short-circuit ve upstream close şartı. İlk kapsamda TAKE + mevcut REDUCE/FOR/BREAK yeterli olabilir. JavaScript forEach doğrudan BREAK desteklemez; JS find/some/every erken durur. uXBasic FOR EACH tam imperative control sağlar. Bunlar alternatiflerdir, birbirinin mutlak üstünlüğü değildir.

# 10. TABLE ve analitik sorgu

## 10.1. Korunan D30-27 / D-084…D-086 / U082

TABLE nominal şemalı managed reference; storage provider (uxdataframe/DuckDB) ayrıdır. Kapsam FROM/JOIN/WHERE/GROUP BY/SELECT/ORDER BY. TABLE özgün ikinci SQL engine değil typed query plan ve provider adapter. Result materialized, logical snapshot source once. ORDER BY yoksa sıra garanti edilmez. Nullable alan OPTION/NONE; SQL NULL içeride, public NULL keyword geri dönmez. WHERE yalnız TRUE satırlarını seçer, FALSE ve UNKNOWN elenir. NAN normal numeric NAN; missing ile eşit değildir.

~~~basic
' D30-27 sözleşmesindeki hedef örnek
TYPE Olcum
    tank AS I32
    ph AS F64
    sicaklik AS OPTION OF F64
END TYPE
DIM olcumler AS TABLE OF Olcum
DIM sonuc = FROM olcumler AS o
    WHERE o.ph >= 6.5 ANDALSO o.ph <= 8.5
    GROUP BY o.tank
    SELECT o.tank AS tank, AVG(o.sicaklik) AS ort
    ORDER BY tank ASC
~~~

DIM inference route mevcut grammar'da bulunmuyorsa explicit typed assignment veya planlanan inference işi; çalışıyor varsayılmaz.

## 10.2. Typed query IR (Y; ayrı MIR değil)

~~~text
QueryPlan:
  source_nodes[]   TableRef + SchemaId + alias symbol + snapshot
  join_nodes[]     kind, predicate expression ID, resulting schema
  where_expr       typed boolean/nullable predicate
  group_keys[]     typed field/expression IDs
  projections[]    name/type/aggregate binding/nullable
  ordering[]       field/expression, ASC/DESC, tie policy
  result_schema_id
  materialization, provider_capability, source_spans
~~~

Bu plan MIR içindeki typed operation payload veya mevcut query descriptor'dır; ayrı genel amaçlı interpreter değildir. Column resolution SchemaId/FieldId ile, kaynak alias lexical scope'dan ayrılır. Unknown/ambiguous column compile diagnostic. Query provider parametreleri typed binding üzerinden alır; string SQL birleştirmesi injection riskini taşır, user data SQL literaline dönüştürülmez. Generated SQL gerekiyorsa güvenli identifier escaping + parameter binding. Query expression'ı provider translate edemiyorsa explicit supported local evaluation veya diagnostic; silent row-level approximation yok.

## 10.3. Sorgu sözleşmesi

| Clause | Semantik |
|---|---|
| FROM | Source expression once, owner/transaction/snapshot |
| JOIN | INNER/LEFT/RIGHT ilk kapsam; default INNER, ON typed predicate |
| WHERE | TRUE only, missing/UNKNOWN elenir |
| GROUP BY | Key type/comparator/hash policy; NULL group kuralı provider parity ile açık |
| SELECT | Grouped scalar field key olmalı veya aggregate içinde |
| ORDER BY | Stable defined sort; tie input order ancak giriş sırası tanımlıysa |
| Result | Materialized TABLE; source mutation sonuca sızmaz |

LEFT/RIGHT unmatched row nullable fields. Duplicate key join multiplicity korunur (birden çok eşleşme). ORDER BY tie'da deterministik sonuç isteniyorsa unique secondary key. Provider'ın input sırası garanti edilmemişse stable sort tek başına determinism vermez.

| Aggregate | Boş/dolu olmayan grup | Nonempty |
|---|---|---|
| COUNT(*) | 0 | Bütün satırlar |
| COUNT(col) | 0 | Mevcut değerler |
| SUM/AVG/MIN/MAX | NONE | Typed result, missing exclusion ve precision policy |

F64 SUM/AVG order/parallel farkı profile göre. DECIMAL aggregation exact accumulator ve destination bounds; DuckDB DECIMAL scale/range uyumlu mu doğrulanır, provider arithmetic differences için adapter; exact contract yoksa opt-out/diagnostic. TABLE strict semantics açık, library SQL engine'in davranışıyla farklıysa native provider'ın semantiğini sessizce dayatma.

## 10.4. Örnek veri ve beklenen tablo

| tank | ph | sicaklik |
|---:|---:|---:|
| 1 | 7.1 | 20 |
| 1 | 7.5 | 24 |
| 1 | 8.8 | 30 |
| 2 | 6.9 | NONE |
| 2 | 7.0 | 26 |
| 3 | 5.9 | 18 |

Önce WHERE 8.8 ve 5.9 satırlarını eler. Sonra group: tank1 AVG=22; tank2 AVG=26 (missing hariç). Tank3 sonuçta yoktur. ORDER BY tank1 sonra tank2. Bu matematiksel fixture, uygulama kabul testinde tüm destekli backend/provider kombinasyonlarıyla karşılaştırılır.

## 10.5. STREAM–TABLE sınırı

TABLE sonucu eager materialized; STREAM single-pass lazy. TABLE → STREAM adapter görünür snapshot policy; STREAM → TABLE materialization schema, finite bound, ownership, missing/error policy ister. Infinite stream doğrudan TABLE'e dönüştürülemez; guard/take açık olmalı. Query optimization pushdown mümkün ise aynı filter/NULL/effect semantics gerekir. Arbitrary effectful lambda, SQL WHERE'e otomatik push edilmez. İkinci DuckDB storage yığını oluşturma zorunlu değildir; logical table owner existing provider'a bağlanır.

# 11. Lambda, closure, EFFECTS, PIPE ve reaktif sistem

## 11.1. Lambda/closure

R2 B-032…B-035, D30-24. Lambda body oluşturma sırasında yürütülmez. Parameter ve capture evaluation sırası belirtilen sırada, birer kez. Default BYVAL, BYREF/BYSHARED açık; escaping stack borrow owner proof olmadan ret. BYVAL reference tipi nesnenin derin clone'u değildir; value/owner contract.

~~~text
Closure:
  function_code_id
  environment_layout_id
  captured_values[] (by-value / borrowed / shared)
  lifetime + drop operation + effect upper bound
  call signature type_id
~~~

Closure environment ile raw CODEPTR ve FFI callback bridge ayrı ABI kavramı. Native FFI callback trampoline gerekiyorsa mevcut uxcapi/uxffi mekanizması kullanılır. Callback asenkron saklanıyorsa capture owner lease sürer; call sonrası stale stack address kullanılamaz. Callback error, C boundary üzerinden UB/exception kaçışı olarak değil status/error bridge ile taşınır.

Lambda evaluation mevcut resolver ile TypeId ve overload çözümüne bağlanır. Parameter inference açık ambiguous durumunda annotation ister. Lambda generics return inference, recursive lambda identifiers ve capture yaşamı ayrı testler.

## 11.2. EFFECTS

D30 etki ailesi: PURE, READ, WRITE, IO, FFI, ALLOC, SPAWN, THROW, NONDETERMINISTIC. Annotation yok legacy programı reddetmez. UNKNOWN extern effects explicit. Effect inference call graph SCC fixed point; dynamic dispatch ve callback target set üzerinden conservative upper bound; override üst sözleşmeyi genişletemez.

~~~basic
FUNCTION Kare(x AS F64) AS F64 EFFECTS PURE
    RETURN x * x
END FUNCTION
~~~

PURE dış gözlemlenebilir yan etki yok anlamındadır; her zaman başarılı sonlanma, deterministic exception ve kaynak tüketmeme ile aynı değildir. Etki declaration capability/permission sandbox değildir. Contract check için required effect + safe termination ayrı özellik. MAP/FILTER fusion effect proof, evaluation order ve failure semantics ile. PURE annotation yalansa compile-time doğrulama mümkün olduğunda diagnostic, analiz edilemez extern için UNKNOWN.

## 11.3. PIPE

Mevcut adlandırılmış PIPE ve |> operator davranışı korunur. Anonim değer üreten blok daha sonraki kararlara göre VALUE ile tamamlanır; eski BSS örneğinde görülen YIELD önerisi, R2 B-032 ayrımına göre generator işlevinden farklı değildir diye kullanılamaz: VALUE en yakın değer bloğu, YIELD generator, RETURN yordam/lambda. Tam anonim PIPE grammar R2 asli metninden doğrulanmadan yeni yüzey ilan edilmez.

Önerilen lowering: input expression once → typed block context → body → VALUE exit → cleanup. Nested loops BREAK/CONTINUE en yakın ilgili loop target'ına; VALUE loop break değildir. INPUT contextual binding, console INPUT keyword'ünü global olarak yeniden tanımlamaz.

## 11.4. OBSERVABLE / SUBSCRIBE / EMIT

H: BSS CMD-27/U083 ve D30 etki/reaktif contract. İkinci event engine yok; EVENT/SLOT/TRIGGER ve uxb_runtime scheduler mevcut altyapısı kullanılır.

~~~text
ObservableState: ACTIVE / COMPLETE / ERROR / DISPOSED
Subscriber:
  subscription_id, callback closure, owner lease
  active, in_flight count, scheduler profile
Source:
  subscribers registry, bounded queue (async mode)
  sequence/order policy, terminal event state
~~~

Default synchronous, async explicit scheduler. EMIT callback'leri belirlenen provider order ile çağırır; callback listesi snapshot/lease altında alınır, user code queue/registry lock altında yürütülmez. Self-dispose yeni callback engeller, in-flight callback dönüşte drop. Dış dispose, quiescence beklemesi gerekli ise lock bırakır; subscriber kendi callback thread'ini beklemez. COMPLETE/ERROR once, post-terminal Emit error. Async bounded queue overflow politikası açık (block/drop/error, default mevcut contract); seçilmemişse sessiz drop yok. Source cancel/dispose cleanup upstream'e iletilir.

Örnek uygulama uXForms: sıcaklık ölçümü değişince gösterge UI thread'inde güncellenir. Native background callback UI thread affinity'yi ihlal etmez; scheduler adapter üzerinden dispatch. Subscription bir form owner'a bağlı, form kapanınca dispose. Observable bir mutable global state'in otomatik thread-safe olması anlamına gelmez.

## 11.5. Paralellik

THREAD/TASK/PARALEL, TASKGROUP, FOR AWAIT ve supervisor hedefleri mevcut runtime altyapısına bağlı. STREAM default synchronous single consumer. Paralel MAP/REDUCE için explicit profile; worker closure share-safe, owned/disjoint buffer, cancellation ve order restore policy. Floating sum association değişimine açık onay; exact summa grouping final overflow rules aynıysa parallelizable, ancak callback effect order değişmemeli. Yeni scheduler yazma yerine libuv/oneTBB ile mevcut uxb_runtime capabilities denetlenir.

# 12. Tekil MIR, derleyici ve hedefler

## 12.1. Amaç

Kullanıcının uzun vadeli MIR birleştirme ve sayısal denetime geçiş hedefiyle uyumlu: normal syntax ve LIBTYPE/STREAM/TABLE extension aynı semantic MIR'e iner. Dil özelliği başına AST interpreter, MIR interpreter, x64 ve C backend'de dört bağımsız anlam tanımı yasaktır. AST interpreter geçiş sürecinde mevcut davranışı sürdürür; shared runtime op contract ve parity test ile MIR referansına yakınlaştırılır.

~~~text
Source -> AST (syntax, span)
        -> Bound AST (symbols, typed expressions, effects, ownership)
        -> Typed MIR (SSA or current canonical MIR model)
        -> MIR verifier
        -> mandatory lowering / opt passes
        -> target lowering
        -> machine or textual target / interpretation
~~~

SSA seçimi yeni zorunlu karar değildir: mevcut MIR'nin basic block/value/ref modeli önce analiz edilir. Tekil MIR mutlaka tek dev kaynak dosyası demek değildir; modüllere ayrılır fakat opcode registry, verification ve semantics tek otoriteden.

## 12.2. MIR operation örnekleri (mantıksal)

~~~text
a:TypeId1 = LOAD symbolA
b:TypeId2 = LOAD symbolB
t:ExactTemporary = OP_CALL OpId.ADD [a,b] binding:BindingId
r:TypeId3 = CONVERT t -> TypeId3 policy:PolicyId
STORE symbolResult,r
DROP t if owned
~~~

Mevcut MIR op formatı varsa kullanılır. DEC_ADD/DEC_MUL/DEC_DIV gibi ayrı instruction ailesi ancak typed OP_CALL + CONVERT ile semantik karşılanamıyorsa, verifier ve tüm backend etkisi değerlendirilerek kabul edilir. Gerekirse generic intrinsic key, inlining ve specialized codegen; yeni core decimal opcode şart değildir.

STREAM lowering iterator state machine/loop veya runtime call; TABLE typed plan payload; OBSERVABLE runtime event operations. MIR verifier şunları denetler: used value defined; type mismatch; valid control-flow target; ownership/move/drop; layout size/arg count; provider ABI/capability; cleanup on exceptional edge. Optimizer error veya evaluation order değiştiremez.

## 12.3. String tabanlı iç denetimlerin azaltılması

Önce çağrı grafiği ve arama profili: tüm opcode string comparison, keyword list, datatype enum, alias map, runtime/AST/MIR dispatch, codegen conditionals, duplicate table generators. Benzer tablo olmak duplicate kanıtı değildir: parser keywords ile debug names aynı underlying ID'ye bağlı ayrı view olabilir.

1. Kanonik stable key + enum ID mapping çıkar.
2. Mevcut consumer tablolarının aynı generated definition üzerinden üretilebilirliğini doğrula.
3. Cheap identity numeric ID; debug string lookup only when necessary.
4. Aynı isimde farklı semantics olan operation'lar ayrılır.
5. Migration adapter eski string representation'ı ID'ye çevirir; bilinmeyen tag diagnostic.
6. Golden tests, source spans, serialized schema version.
7. Aynı commit öncesi/sonrası compile/runtime benchmark.
8. Başarılı parity sonrası obsolete consumer tablosunu kaldır.

Önerilen fiziksel dizin ayrımı, mevcut kaynak dizinleri incelendikten sonra eşlenir:

~~~text
src/<existing-mir-root>/
  registry/       generated IDs / descriptors
  model/          blocks, values, types, sources
  builder/        canonical construction helpers
  verify/         type/control/ownership/ABI checks
  lower/          AST-to-MIR, structured operations
  passes/         fold, simplify, proven fusion, DCE
  execute/        MIR interpreter
  adapters/       provider and runtime contract boundaries
  targets/        x64, C, future Linux, JS/WASM
~~~

Bu path'ler var olan gerçek dizinlerin yeniden yazımı için talimat değil örnek decomposition. Önce gerçek MIR arbitrarily büyük dosyaları, include order, globals, cycle'lar ve registry çakışmaları bulunur. Büyük dosya bölmenin tek başına hız kazandırdığı kabul edilmez.

## 12.4. Optimizasyon sırası

- Constant fold exact integer/decimal parse, known scale, safe arithmetic.
- Scale powers cache; rescale cancel, multiplication güçleri küçük checked path.
- Escape/ownership analysis; trivial value inline, managed gerekli yerde retain/drop.
- Inlining builtin/provider fast path yalnız ABI ve error invariants aynı.
- Stream fusion ve redundant temporary elimination; debug/source map korunur.
- Typed numeric buffer kernel bulk dispatch ve vectorization.
- Parallel profile explicit; sonuç precision politika uyumu.

Örnek sabit ölçek: C=a×100 + b aynı scale ise her iterasyonda 10^S hesaplanmaz. Compile-time factor canonical count. Overflow check elimination yalnız range proof; CHECK'i sessiz kapatma yok. Provider DLL çağrısını per-element yapmak pahalıysa batch adapter değerlendirilir; bulk callback değişen order/ownership'i korur.

## 12.5. Backend capability matrisi (hedef, bugün çalışıyor iddiası değil)

| Özellik | AST/MIR interp | Win64 native | C transpiler | Linux native | JS/WASM |
|---|---|---|---|---|---|
| Core arithmetic | Shared semantics | Scalar lowering | C checked helpers | Target ABI | Exact integer strategy |
| RATIONAL/fixed | Shared provider | Inline/FFI | Runtime library | SO/provider | Native substitute veya host import |
| BIGF/BIGD/BALL | Handle adapter | MPFR/runtime | C runtime | Linux GMP/MPFR | Açık provider yoksa reject |
| STREAM/lambda | Iterator/state | Machine state | C state machine | Target runtime | Equivalent iterator/state |
| TABLE | Provider | DuckDB adapter | C adapter | Linux provider | Explicit substitute/import |
| OBSERVABLE | Runtime | uxb_runtime | Runtime adapter | Scheduler provider | Açık event host |
| ABI BINARY | Codec | Aynı codec | C helpers | Target-independent | Byte array codec |
| Native FFI | uxffi/uxcapi | Direct/bridge | Target C ABI | SysV adapter | Fail-close absent host import |

Windows x64 Microsoft ABI, ABI10 mevcut max 10 arg, mixed typed list ve uxffi bridge; dynamic uxcapi ABI ayrı descriptor capability, arbitrary arity ABI10 ile karıştırılmaz. Linux x86-64 SysV parameter registers, stack alignment, aggregate, varargs, long double, name loading yeniden denetlenir. Windows DLL → SO dosya uzantısı değiştirmek yeterli değildir. C transpiler hedefi UB-free checked codegen, aliasing ve struct layout doğrulaması ister; MIR'nin ikinci syntax'ı değildir. JS Number I64/U64 exact değil; JS BigInt veya exact runtime adapter; F80/F128 eksik provider ile silent F64 narrowing yok. JS/WASM mixed native import explicit.

# 13. UX-COBOL — ayrı derleyici

## 13.1. Tarihsel durum (B)

S2'ye göre 28 Temmuz UX-COBOL-1 tasarımı: uxcobol_design_20260728.zip, UXCOBOL1_SPEC_TR.md, src/uxcobol.uxb, runtime/uxcobol_rt.c, scripts/build.ps1, examples/payroll.cob. Stage-0 doğrudan C99 üreten prototip olup gerçek COBOL-MIR uzun vadeli hedefti. 13 Ağustos'ta ertelenmiş; tamamlanmış COBOL compiler olarak kabul edilemez. Örnek eski field arrays fieldName/fieldKind/fieldWidth/fieldSigned/fieldInitNum; gösterilen kısımda scale sütunu yok. Mevcut kaynakta tekrar denetlenir.

## 13.2. Hedef yol

~~~text
 COBOL source fixed/free
 -> format normalization + COPY preprocessor/source map
 -> lexer/parser
 -> COBOL AST
 -> symbol/record/PIC resolver
 -> strict dialect semantic analysis
 -> common typed semantics adapter
 -> canonical MIR subset (if verified compatibility)
 -> C/Win64/Linux/WASM target as capabilities permit
       |
       +-> exact arithmetic + RecordCodec + file runtime
~~~

Birinci aşama mevcut Stage-0 C99 ve minimal subset'i restore/test; doğrudan C çıkışı ancak ortak semantics helper sözleşmesine bağlanır. İkinci aşama COBOL-specific AST/semantic descriptor'lar kalır, ortak MIR adaptation proof aşamasında; COBOL-MIR adında ikinci genel optimization engine kurulmaz. Domain-specific record lowering ara plan olabilir, genel program MIR tek hedef.

## 13.3. Program ve field descriptor

~~~text
CobolField:
  field_id, parent_group_id, qualified_name, level_number
  category/picture, usage_codec_id, signedness
  digit_precision, scale, edited_picture
  native_type_ref, wire_size, fixed_offset, alignment
  occurs_min/max, depends_on_field_id, stride
  redefine_target_id / overlay
  initial_value token or exact coefficient
  encoding, dialect_profile, source_span
~~~

PIC parser 9/X/S/V/P, edit symbols ilk kapsam sınırı, precision/scale ve special cases açık tanı. Nested group layout ve REDEFINES maximum span, OCCURS bounds checked, dynamic offset provider contract. Descriptor name resolution qualified scope, duplicate fields ve source diagnostics.

### İşlem örneği

~~~cobol
01 BALANCE  PIC S9(12)V99 COMP-3.
01 TRAN-AMT PIC S9(10)V99 COMP-3.
ADD TRAN-AMT TO BALANCE
~~~

Resolve picture P/S, parse/load record codec → exact ADD → explicit COBOL destination rule (dialect ROUNDED/truncation/ON SIZE ERROR) → range check → commit record. uXBasic fixed default ile COBOL dialect kurallarının bir olduğunu varsayma. ON SIZE ERROR destekleniyorsa, branch ve prior value preservation ayrı fixtures.

## 13.4. Yol kapsamı

| Aşama | Destek hedefi |
|---|---|
| C0 | Önceki division, PIC 9/S9/X, MOVE, COMPUTE, DISPLAY, ACCEPT, IF, PERFORM UNTIL; unsupported diagnostic |
| C1 | PIC V, exact decimal ve rounding/size error |
| C2 | ABI BINARY COMP-3, binary/display numeric, EBCDIC/ASCII codecs |
| C3 | Group, OCCURS, REDEFINES, COPY |
| C4 | Sequential/adapted indexed file, record I/O status |
| C5 | Canonical MIR/backend parity, larger fixtures |
| C6 | Dialect compatibility matrix ve açık kapsam; tam COBOL standard claim yok |

GnuCOBOL gibi referans implementation ile seçili aynı dialect/profile fixture'ları karşılaştırılır; input/output byte-for-byte, error code normalization, chosen rounding mode ve runtime result. Java/COBOL hız anekdotu benchmark kanıtı değil. COBOL uyumu, uXBasic bilimsel hesap üstünlüğü gibi genel ifadeler ölçüt yerine geçmez.

# 14. Manifest, fiziksel envanter ve dağıtım

## 14.1. Tarihsel kanıtların ayrımı

| Sayı | Anlamı |
|---:|---|
| 29 | İlk eski manifest kaydı |
| 45+1 / 46 | Temmuz onarımı sonrası library/wrapper sayımı |
| 47 | S7'de okunan GitHub ana manifestindeki kayıtlar |
| 10 / 37 | required=true / diğer 47 kanonik modül |
| 1 | uxcabi.dll compatibility alias |
| 86 | Eski paketin bin dizini DLL sayımı |
| 94 | 29 Temmuz birleşik bin + dist/libraries/bin DLL sayımı |
| 1.048 | Onarım raporu kanonik wrapper API |
| 1.120 | Onarım wrapper ABI denetim çağrıları |
| 1.131 | 29 Temmuz JSON inventory wrapper kayıtları |
| 2.422 | Ekim kılavuzundaki genişletilmiş yüzey envanteri |

S7'nin aktardığı Git blob SHA ana manifest edf6a2c1a92f47d73464ed572440a762569db3ae, şema uxb.library_system.v3, version 2026.07.29-ecosystem-hardening-v1. Tarihsel inventory 2026-07-29, önceki konuşmada blob d74397a26a6fb63fb26663479022b56b55abd127. Bunlar bu belge hazırlanırken yeniden canlı Git sorgusu yapılmadan aktarılan tarihsel kimliklerdir. Ana manifest sonradan genişlemiş; eski inventory aynı commit'e ait olmayabilir. uxsdl3 güncel olarak aktarılan 319 export notu ile eski 6 export kaydı karşılaştırılırken versiyon farkı gözetilir. uxgsl, uxclz ana manifestte mevcut, July inventory'de yok; Aralık binary eksikliği ispat edilmiş değildir. uxllamax wrapper, separate DLL değil; uxcabi alias.

29 Temmuz onarım raporu: kaynak 31→0 hata, layout 2→0, 1.120 wrapper çağrısı/0 hata, 45 DLL export ve import PASS, duplicate/unmanaged wrappers 0. Onarım eksik DLL'leri yeniden Windows'ta derlememiş. Bu nedenle güncel tam build ve package doğrulaması gereklidir.

## 14.2. Dört yetkili katman

| Katman | Mevcut / önerilen bağ |
|---|---|
| Source/build manifest | manifests/uxb_library_system.json; kaynak, wrapper, header, build/dependencies, ABI, targets |
| Physical binary inventory | manifests/uxb_dll_inventory.json; PE/ELF file, hash, size, imports/exports, paths, alias |
| API/capability catalog | Mevcut generator/operation registry genişletme; wrapper/native/vendor/TypeRef mapping |
| Validation evidence | Build/test/audit results, target, revision, checksum, parity, known failures |

Her kayıt end-to-end lineage: repo/commit + dirty status → source manifest hash → target/toolchain/dependency lock → actual build execution → binary hash/arch/import closure → runtime load/API version → smoke and semantic tests → distribution build id. Kaynak manifest el ile düzenlenebilir contract; physical inventory otomatik türetilir, yeniden elle yazılmaz; API catalog mevcut inventory_dll_and_wrappers.py ve başka mevcut generators ile eşleştirilir.

### Örnek öneri (logical schema, build-ready manifest değil)

~~~json
{
  "schema": "uxb.evidence.proposal.v1",
  "componentId": "uxmatrix",
  "sourceRevision": "<git-commit>",
  "buildId": "<unique-build>",
  "target": "x86_64-windows-msvcabi",
  "manifestHash": "<sha256>",
  "binary": {
    "path": "dist/libraries/bin/uxmatrix.dll",
    "sha256": "<actual-hash>",
    "sizeBytes": null,
    "architecture": "x86_64",
    "exports": [],
    "imports": []
  },
  "apiCatalogId": "<generated-catalog>",
  "validation": {
    "source": "untested", "build": "untested", "load": "untested",
    "abi": "untested", "semantics": "untested", "parity": "untested"
  }
}
~~~

Placeholder'lar gerçek production envanterinde kabul edilmez. Ayrı audit file'da unknown durum temsil edilebilir. Required bir library için missing binary release blocker; optional absent ise capability false ve diagnostic. Üçüncü taraf ve test DLL'leri ayrı kategori. Aynı SHA ve isim varyantı alias mı duplicate mi açık. Aynı DLL adı farklı SHA ile bin ve dist içinde bulunursa stale conflict olarak işaretle; arama sırası ve deployment policy kanonik.

## 14.3. Güncel tarama prosedürü

1. Kullanıcının yetkili checkout/ZIP sürümünü belirle; commit/sha, arşiv hash, timestamp. Değişiklik yapmadan inventory.
2. manifests, src, native, runtime_ext, libsx, libs, include/modules, tests/libraries, compiler/scripts, tools, bin, dist/libraries/bin, dist/libraries/deps/lib incelenir (yollar ana manifestteki tanımlı konumlardan doğrulanır).
3. Manifest record, physical file, source/build script, header/wrapper eşleştir.
4. Native exports ve imports binaires üzerinden analiz; DLL/SO architecture, ABI/API version.
5. Wrapper CALL(DLL/API) imzaları, CDECL/STDCALL, mixed typed parameter list, max args, return PTR vs opaque U64; aggregate/callback rules.
6. Third-party dependency transitive closure ve redistribution license.
7. Source/toolchain version trace; actual clean build. Build başarısızsa rapor, eski DLL ile PASS sanma.
8. Strict load smoke and import resolution. Wrong architecture, stale DLL version, missing optional target diagnostic.
9. Semantic tests and parity; generation handles, cleanup, numeric exact, snapshot/live.
10. Build manifest, inventory ve audit aynı build ID altında generate. Publish yalnız acceptance gate.

## 14.4. Mevcut ABI sözleşmesi

S7 ve önceki manifest içeriği: UXB-C-ABI10 Windows x64/Microsoft x64, max_args=10; typed argument list mixed çağrılar, uxffi.dll libffi bridge min API v131 (tarihsel manifest), uxcapi.dll dynamic aggregate bridge min API v200 ve uxcabi.dll alias. Native STRUCT natural C ABI; packed/non-native layout ve UNION-by-value için pointer/generated adapter; STRPTR snapshot/copy contract. API versions current binary ile probe. FFI handle copy/drop, stale generation, string buffer length, callback lifetimes ve unsupported web native path test.

Linux'ta SO isimleri ve DSO dependencies providers üzerinden. Örneğin canonical uxmath module, Windows uxmath.dll, Linux libuxmath.so veya gerçekten derleme sisteminin seçtiği ada map olabilir. İsimler burada örnek; gerçek port sonucu. Runtime dynamic loader search güvenli path, dependency version, explicit failure; untrusted current directory fallback yok. ABI fork target-owned; semantic contract ortak.

# 15. Test, güvenilirlik ve benchmark

## 15.1. Tarihsel hata adayları (D)

| Hatanın tarihsel kaynağı (S6/S7) | Yeniden doğrulama |
|---|---|
| uxmathcore I64/U64 Double intermediate | Exact values at 2^53±1, min/max, buffer copy/cast/stride |
| uxnn3 stack buffer overflow | ASan/UBSan veya mevcut Windows memory diagnostics; batch shapes, large layer |
| uxnn3 batch size ignored | Same fixture batch=1/2/N, actual update count ve result |
| uxtensor native yetenekler wrapper'a açılmıyor | Header/export/wrapper matching, dtype/reshape tests |
| uxstats2 bazı p-değerleri yaklaşık | Independent reference, tails, tolerances documented |
| Common ownership missing | Allocation/retain/drop/borrow tests, double release, stale generation |
| Manifest mismatch | Source/binary/deps/alias inventory gate |
| Missing tests/rebuild sources | Clean checkout -> reproducible test/build |

Bu tablo güncel açık bug listesi değil, kapatılması kanıt isteyen tarihsel risklerdir. Yeni bulgular issue id ve source location ile kaydedilir.

## 15.2. Minimum kabul vektörleri

| ID | Test | Beklenen |
|---|---|---|
| NUM-001 | I64/U64 9007199254740993 değerini typed buffer roundtrip | Exact aynı değer |
| NUM-002 | I64 min/max ve U64 max parse | Kayıpsız / aralık hatası |
| NUM-003 | VAL empty/syntax/range | 6101/6102/6103 mevcut sözleşmesi |
| NUM-004 | signed/unsigned ortak tip ve CHECK edge | R2'ye uygun |
| NUM-005 | TipN sentinel propagation/saturation | R2 fixture |
| NUM-006 | ROUND ±2.5 ±3.5 tüm kipler | Bölüm 4 tablosu |
| BIG-001 | BIGINIT BIGF/BIGD/BALL precision metadata | Belgelenmiş birimler, var/default route |
| BIG-002 | F80 array, record, ABI, return, payload/stride | Target layout tutarlı |
| BIG-003 | BIGI large exact integer + clone/drop | Exact ve leak/stale handle yok |
| RAT-001 | 1/3+1/6, zero, min normalization | 1/2, 0/1, safe |
| RAT-002 | Denominator=0, final overflow | Error, target değişmez |
| FIX-001 | 0.10+0.20 | 0.30 |
| FIX-002 | S=4 + S=2 | 125150.3734 |
| FIX-003 | Multiplication, division, positive/negative tie | Bölüm 6 fixtures |
| FIX-004 | FIXEDPOINT(8,2) -1.28,+1.27,1.28 | first two OK, third overflow |
| FIX-005 | DECIMAL(5,2) ±999.99, ±1000 | bound OK, out of range error |
| FIX-006 | Wide intermediate final fits | Sadece final overflow hata |
| FIX-007 | Inexact assignment no explicit round | Diagnostic/error |
| FIX-008 | divide by zero, invalid bits/scale/precision | Error before commit |
| FIX-009 | text parse/format roundtrip, mixed float cast | exact roundtrip/explicit conversion required |
| WIRE-001 | 12345.67 → COMP3 | 12 34 56 7C |
| WIRE-002 | negative, even P pad, unsigned profile | valid canonical bytes |
| WIRE-003 | invalid digit/sign/pad/length | no partial write |
| WIRE-004 | 17-byte example, native alignment differs | both codec/backend fixtures |
| LIB-001 | v1 manifest load and v2 specialization | backward compatibility, stable layout |
| LIB-002 | managed owner/drop and invalid token | no leak/UAF/double free |
| LIB-003 | unsupported provider/old ABI DLL | fail-close diagnostic |
| BUF-001 | A 2×3 times B 3×2 | 2×2 right values |
| BUF-002 | F32 tensor through F64-only GELU | reject or explicit adapter |
| BUF-003 | view with resize/owner release | no stale pointer |
| BUF-004 | stride/shape/offset overflow | checked diagnostic |
| EACH-001 | mutate membership in FOR EACH | snapshot iteration unaffected |
| EACH-002 | mutate membership in DO EACH | provider live policy, safety |
| EACH-003 | scalar side effects, BREAK/CONTINUE/ELSE | evaluation once/scope R2 |
| STR-001 | MAP FILTER REDUCE [1,2,3,4] | 14 |
| STR-002 | Empty REDUCE | Seed |
| STR-003 | TAKE(0) on generator with side effect | no generator resume |
| STR-004 | TAKE(2), SKIP(3), callback error | counts/order/close |
| STR-005 | Second consumption, nested close, partial terminal | policy error + finally once |
| STR-006 | Fused vs unfused effectful callback sequence | identical trace or no optimization |
| STR-007 | infinite source, guard/cancel | bounded failure cleanup |
| QRY-001 | Section 10 pH fixture | tank1=22; tank2=26 |
| QRY-002 | Missing TRUE/FALSE/UNKNOWN and NAN distinction | D30 contract |
| QRY-003 | LEFT JOIN, duplicate key, nullable fields | expected multiplicity |
| QRY-004 | empty SUM/AVG/COUNT | NONE/NONE/0 |
| QRY-005 | ORDER BY ties and unique secondary key | deterministic under specified order |
| QRY-006 | source modification after materialization | result unchanged |
| LAM-001 | BYVAL/BYREF escape | correct capture; unsafe escape reject |
| LAM-002 | callback stored after closure creation | valid lease or explicit rejection |
| EFF-001 | PURE annotation with IO/external unknown | verifier/strict context error |
| OBS-001 | synchronous callbacks self-dispose | no deadlock, no future delivery |
| OBS-002 | async cancel and terminal once | close/drain per policy |
| MIR-001 | same program all supported backends | same meaning/errors/ownership |
| MIR-002 | malformed typed MIR | verifier rejects |
| MIR-003 | string registry migration old alias | same binding ID and diagnostic |
| PKG-001 | stale/missing/wrong architecture library | no false PASS |
| COB-001 | Stage-0 payroll fixture | expected output |
| COB-002 | PIC V rounding and size error | selected dialect profile |
| COB-003 | COBOL COMP-3 imported/exported records | bytes and values match |

## 15.3. Property-based ve differential testing (Y)

- Exact fixed random coefficients within profile; compare add/sub/mul/div via independent integer reference (Python arbitrary integers + decimal rounding context sized correctly). Decimal reference must not accidentally round mid-expression. Random scale/negative tie, overflow, very large intermediate, lexical malformed.
- RATIONAL random fractions, normalization, operation identities, cross products against independent exact fractional model. Associativity yalnız final fit ve no intermediate error constraints altında.
- Serialization fuzz: bytes length, nibbles, bitfields, offset/size overflow, decoder rejects invalid input, roundtrip canonical data.
- Streams random finite collections, callback counter, effect trace, empty, take/skip extremes, early break, exceptions.
- TABLE random nullable fixture/wide decimal, duplicate joins and expected counts. Compare independent reference with chosen semantics, not arbitrary SQL dialect assumptions.
- Handle fuzz generation/type/domain, double close, owner destroyed, callback after dispose. Memory sanitizer/test counters; leak count returns to baseline.
- Regression tests each corrected historical source bug.

Golden tests source code + input + expected stdout/stderr/status/typed result bytes, target metadata and revision. A single test harness drives AST/MIR interpreter/x64/C/other supported targets; no divergent hand-edited expectations unless documented target-specific behavior. Float metrics use ULP/absolute/relative tolerance appropriate to algorithm; no fixed universal epsilon. Exact/codec byte test has zero tolerance. Concurrency test repeatable scheduler trace where possible; nonrepeatability case separate.

## 15.4. Benchmark protocol

Question: Can declarative STREAM reach hand-written FOR performance without semantic change? Can exact decimal match/approach existing scaled I64 in valid ranges? Does common BufferView reduce copy? Benchmark not marketing.

| Benchmark | Cases |
|---|---|
| Fixed add/mul | Scale aligned/mixed, small I64, frequent wide fallback, final overflow |
| Division/quantize | Positive/negative, tie, high scale, wide |
| RATIONAL | Normalize, gcd, cancellations |
| Packed codec | Small and large batches, valid/invalid records |
| Stream | 1k/1M/10M elements, map/filter/reduce, early take, callback allocations |
| TABLE | Filter selectivity, grouped agg, join cardinality, NULL, decimal |
| Buffer | Owned copy vs strided view, BLAS/fallback, dtype conversion |
| Compiler | Cold/warm parse/resolve/MIR, TypeId numeric vs string dispatch |
| COBOL | Same workload, same dialect/range/rounding and output |

Use same dataset, same output verification, hardware/OS, compiler flags/provider version, warmup, repeated timed trials, median and dispersion, wall/CPU, allocations/peak memory, copies, throughput. Report confidence/sample size; do not compare debug uXBasic with optimized COBOL or vice versa. Separate first-run DLL load/JIT from steady state, and parse/compile/link from execution. JS engine JIT warmup noted. For large inputs, memory measurement includes actual runtime representation; theoretical F64 size only labeled theoretical.

Release perf gate (Y): establish baseline first; no material regression without explained tradeoff. Candidate threshold >10% median regression on stable workload requires review and repeat measurements, not automatic failure from noisy data. For exact correctness no speed tradeoff. No claims 10× faster before tests.

# 16. Uygulama safhaları ve karar defteri

## 16.1. Bağımlılık diyagramı

~~~text
P0 Source/decision baseline
          |
P1 registry/mir survey ---- P2 numeric/core proof
          |                         |
          +------- P3 LIBTYPE v1/RATIONAL
                           |
                    P4 LIBTYPE v2 + exact provider
                           |
                    P5 FIXEDPOINT/DECIMAL
                           |
                    P6 ABI BINARY/COMP3
          P1+P2 -> P7 Buffer/provider adapters
          P1+P3 -> P8 Lambda/STREAM
          P7+P8 -> P9 TABLE
          P1+P8 -> P10 OBSERVABLE
          P1 + validated features -> P11 canonical MIR optimization/targets
          P5+P6+P11 -> P12 UX-COBOL
          all -> P13 release inventory and quality gate
~~~

Windows hata temizliği ve tasarım kabulü öncelikli. Linux ve C transpiler pipeline, tekil semantic MIR doğrulandıktan sonra ayrı hedef dalları. Paralel çalışmalar bağımlılık ve merge kuralları ile; aynı registry dosyasını bağımsız iki otoriteye dönüştürme yok.

## 16.2. Work breakdown

| Faz / priority | İş paketi | Girdi | Çıkış & kabul kapısı |
|---|---|---|---|
| P0 / P0 | Son kaynak/ZIP, manifest/decision baseline; R2/BSS/D30 asli metinler, AGENTS | Güncel repo | Exact commit/arşiv hash, source tree, feature-status matrix; no edits |
| P1 / P0 | Parser/AST/MIR/type/op/dispatch/table inventory; duplicate candidates | P0 | Call graph, actual paths, IDs and semantics map; single owner design |
| P2 / P0 | Numeric regression, VAL/ROUND/CHECK, BIG precision/F80, integer buffer | P0 | NUM/BIG tests, historical bug status |
| P3 / P0 | LIBTYPE v1 and RATIONAL proof | P1,P2 | v1 layout/lifetime/operator/overflow tests |
| P4 / P1 | v2 generic resolver + exact integer provider reuse | P3 | backwards compatible manifests, TypeId/cache, wide fallback |
| P5 / P1 | FIXEDPOINT/DECIMAL descriptor, parse, round, conversion, operators | P4 | All FIX vectors, randomized independent tests |
| P6 / P1 | ABI BINARY field/codec and COMP-3 | P5 + layout proof | Byte codec strict tests, mixed native and wire layout |
| P7 / P1 | Numeric buffer common view and math provider adapters | P1,P2 | Shape/dtype/lease, wrapper capability map |
| P8 / P1 | Lambda/closure + STREAM/iterator semantics | P1,P3 | Lazy/effect/cleanup/parity; feature fallbacks fail-close |
| P9 / P2 | TABLE typed plan + existing DuckDB provider | P7,P8 | QRY fixtures, NULL/scale/group semantics |
| P10 / P2 | OBSERVABLE over EVENT/SLOT runtime | P8 | Reentrancy, terminal, dispose, scheduler tests |
| P11 / P2 | MIR consolidation, enum IDs, native optimization, C/Linux target | P1 and tested features | One semantic model, target parity and benchmark |
| P12 / P3 | UX-COBOL C0…C6 | P5,P6,P11 | Chosen dialect fixtures, no blanket standard claim |
| P13 / continuous | Manifest/physical inventory/API/test generator; packaging | Each phase | Reproducible build, actual binary hashes and exact status |

Priority numbers here engineering order, calendar deadline değildir. Effort tahmini ancak P0/P1 sonrası gerçek dosya miktarı, missing dependencies, available Windows/Linux toolchain ve tests belirlenince yapılır. Kaynak dosya adları gerçek tarama yapılmadan görevlerde kesin path olarak yazılmaz. Her patch küçük, reversible ve tek sorumluluğu olan değişiklik. Her fazdan sonra known-failure list; test edilen target versionları; previous stable artifact intact.

## 16.3. Karar kayıtları

| ID | Statü | Sözleşme |
|---|---|---|
| BIS-001 | K | R2 D-023: I128/U128 core eklenmez, BIGI kullanılır |
| BIS-002 | K | D-029…D-055 numeric parse/round/check rules korunur |
| BIS-003 | B/D | BIGD MPFR, scientific precision; implementation/default doğrulanır |
| BIS-004 | K/H | LIBTYPE v1 korunur; generic/layout resolver v2 |
| BIS-005 | K | RATIONAL exact v1, normalized, range check |
| BIS-006 | Y | Fixed bits/scale ve decimal digits/scale iki profile, one exact engine |
| BIS-007 | Y | Exact transient arithmetic, destination commit boundary |
| BIS-008 | Y | DIV explicit scale/round; narrowing only exact implicitly |
| BIS-009 | K/H | ABI BINARY independent wire codec; default pack/align/byte/bit order |
| BIS-010 | Y | COMP-3 schema and codec, dialect-specific sign/encoding |
| BIS-011 | Y | One OperationDescriptor + providers, numeric internal IDs |
| BIS-012 | Y | Common BufferView and lease, no forced monolithic DLL |
| BIS-013 | K | FOR EACH snapshot, DO EACH live; no deep copy promise |
| BIS-014 | H | STREAM lazy, single consumption, seed and Close |
| BIS-015 | Y | Typed stream state machine and conservative fusion |
| BIS-016 | H | TABLE typed schema, materialized result, missing/agg/order rules |
| BIS-017 | Y | Existing DuckDB provider adapter + typed plan |
| BIS-018 | H | Lambda capture semantics and closure lifetime |
| BIS-019 | H | EFFECTS and reactive OBSERVABLE, existing EVENT/SLOT engine |
| BIS-020 | Y | Canonical typed MIR consolidation before separate target ports |
| BIS-021 | Y | UX-COBOL separate frontend, common runtime semantics |
| BIS-022 | B/D | 47 manifest / 94 old inventory, physical current status unverified |
| BIS-023 | Y | Four linked inventory/evidence layers plus actual revision/build IDs |
| BIS-024 | Y | Fail-close capability, no approximate silent fallback |
| BIS-025 | Y | Regression, differential, property, fuzz, ABI, parity gates |
| BIS-026 | Y | New LIBTYPE public spellings and constant profile bounds approval required |

## 16.4. Risk kaydı

| Risk | Etki | Önlem / gate |
|---|---|---|
| FIXEDPOINT grammar çakışması | Legacy parse break | Contextual LIBTYPE generic grammar, parser regression |
| Exact temporary büyümesi | Memory/resource blowup | Explicit exponent/width/byte budgets, guard, checked allocation |
| Managed BIGI ownership | Leak/UAF | Generation handles, retain/drop invariants, error-path tests |
| Constant folding farklı rounding | Wrong financial result | Shared exact evaluator, independent reference |
| Legacy DECIMAL/VAL ambiguity | Semantic mismatch | No implicit float conversion, explicit profile |
| Wire vs native mistaken | File corruption | Field codecs, size checks, byte fixtures |
| DuckDB numeric semantics mismatch | Silent approximation | Typed provider capability and parity |
| Stream fusion side effects reorder | Wrong behavior | Trace tests, pure/termination proof or no fuse |
| Reactive disposal deadlock | UI lock/crash | No callback under lock, in-flight lease and quiescence |
| Duplicated MIR changes | Backend drift | Single registry and canonical typed model |
| Old DLL shadow | Wrong ABI/version | File hash + load path + version probe |
| GPL/vendor distribution obligations | Package compliance | Per-module license inventory and release review |
| Scope creep | Unfinished core | Phase gates, new type/library only after real gap |

## 16.5. Proje sahibinin onayına sunulan noktalar

- FIXEDPOINT(B,S) ve DECIMAL(P,S) adları ile iki profilin public syntax/limits; DECIMAL'ı core olarak eklememe tercihi.
- Kesin temporary ara değer, destination-boundary quantization ve implicit narrowing kısıtı.
- Decimal division explicit scale/round; COBOL frontend ayrı dialect lowering.
- Exact arithmetic provider mevcut motorlarda mı, bağımsız minimal adapter DLL'de mi? P0/P1 sonuçlarından sonra karar.
- Common BufferView, provider selection, typed op ID ve MIR refactor migration sırası.
- STREAM fusion, explicit parallel float profile ve unsupported provider policies.
- İlk UX-COBOL dialect, record encoding ve test kapsamı.

Onay gelmeden teknik şartnamenin yeni Y hükümleri eski K kararları gibi kaynak deposuna işlenmez.

# 17. Ekler — mevcut ekosistem kataloğu, kaynaklar ve teslim sınırı

## 17.1. Kanonik 47 kütüphane (S7 aktarımı)

Aşağıdaki liste geçmiş GitHub manifest bulgusudur. Kütüphanelerin işlevleri ve hedef bağlantıları tasarım içindir, bugünkü binary çalışma garantisi değil. required=true 10: uxb_runtime, uxmathcore, uxmath, uxstats, uxstats2, uxdataset, uxffi, fp80, fp128, bigfp. uxcapi bridge olsa da manifest required=false; çekirdek profile tier=bridge içerebilir, bu farklı sayım.

| # | Modül | DLL | Görev/entegrasyon |
|---:|---|---|---|
| 1 | uxb_runtime | uxb_runtime.dll | Runtime/event/task/thread/scheduler |
| 2 | uxmathcore | uxmathcore.dll | Typed buffer/basic numeric operations |
| 3 | uxmath | uxmath.dll | General math/polynomial/ODE |
| 4 | uxstats | uxstats.dll | Descriptive stats |
| 5 | uxstats2 | uxstats2.dll | Advanced stats/econometrics |
| 6 | uxgsl | uxgsl.dll | GSL special functions/root/complex/etc. |
| 7 | uxdataset | uxdataset.dll | Dataset/transform/batch |
| 8 | uxffi | uxffi.dll | libffi shared ABI10 bridge |
| 9 | uxcapi | uxcapi.dll | C ABI dynamic callback/aggregate; uxcabi alias |
| 10 | uxraylib | uxraylib.dll | Raylib multimedia primary |
| 11 | uxsdl3 | uxsdl3.dll | SDL3 separate multimedia fallback |
| 12 | uxterminal | uxterminal.dll | Terminal UI/sprite/camera |
| 13 | uxlogic | uxlogic.dll | Lua/Prolog/fuzzy logic |
| 14 | uxclz | uxclz.dll | OOP runtime registry/dispatch |
| 15 | uxpython | uxpython.dll | CPython embedding |
| 16 | uxjsruntime | uxjsrt.dll | QuickJS bridge |
| 17 | fp80 | uxb_fp80.dll | Extended precision |
| 18 | fp128 | uxb_fp128.dll | Quad precision |
| 19 | bigfp | uxb_bigfp.dll | BIGI/BIGF/BIGD/BALL |
| 20 | uxaimath | uxaimath.dll | Activation/loss/optimizer |
| 21 | uxmatrix | uxmatrix.dll | Matrix/linear algebra |
| 22 | uxgraph | uxgraph.dll | Graph algorithms |
| 23 | uxnn | uxnn.dll | Neural network |
| 24 | uxtensor | uxtensor.dll | Tensor/dtype/shape |
| 25 | uxcollections | uxcollections.dll | Collection structures |
| 26 | uxdataframe | uxdataframe.dll | DuckDB; TABLE provider candidate |
| 27 | uxllama | uxllama.dll | Local LLM |
| 28 | uxnn2 | uxnn2.dll | Extended NN |
| 29 | uxnn3 | uxnn3.dll | Dataset/training |
| 30 | uxonnx | uxonnx.dll | ONNX inference |
| 31 | uxonnx2 | uxonnx2.dll | Advanced ONNX I/O/tensor |
| 32 | uxwasmrt | uxwasmrt.dll | Wasmtime |
| 33 | uxsqlite | uxsqlite.dll | SQLite |
| 34 | uxhttp | uxhttp.dll | HTTP/network |
| 35 | uxjson | uxjson.dll | JSON |
| 36 | uxregex | uxregex.dll | PCRE2 regex |
| 37 | uxcompress | uxcompress.dll | Compression |
| 38 | uxarchive | uxarchive.dll | Archives |
| 39 | uxcrypto | uxcrypto.dll | Cryptography |
| 40 | uxsystem | uxsystem.dll | OS/system |
| 41 | uxfs | uxfs.dll | Files/directories |
| 42 | uxpath | uxpath.dll | Paths |
| 43 | uxprocess | uxprocess.dll | Processes |
| 44 | uxlog | uxlog.dll | Logging |
| 45 | uxconfig | uxconfig.dll | Configuration |
| 46 | uxdatetime | uxdatetime.dll | Date/time |
| 47 | uxuuid | uxuuid.dll | UUID |

uxllamax wrapper ayrı DLL değildir. uxscalar_module, uxclazz_support gibi S6'da belirtilen modül isimleri 47 canonical DLL kaydı dışında ayrı wrapper/helper varlıkları olabilir; güncel inventory ile ilişkilendirilir, yeni DLL sayısına eklenmez.

## 17.2. Kaynak ve izlenebilirlik

Birincil girdiler bu oturuma eklenen sekiz metindir:

| Ref | Dosya | Kullanıldığı bölümler |
|---|---|---|
| S1 | Yapıştırılan metin(20261216-095136).txt | 1, 6, 13, 15 |
| S2 | Yapıştırılan metin (2)(20261216-095225).txt | 1, 4, 6, 7, 13 |
| S3 | Yapıştırılan metin (3)(6).txt | 1, 4, 5, 6 |
| S4 | Yapıştırılan metin (4)(2).txt | 4, 6 |
| S5 | Yapıştırılan metin (5)(1).txt | 3, 5, 6, 8, 12 |
| S6 | Yapıştırılan metin (6).txt | 8, 14, 15, 17 |
| S7 | Yapıştırılan metin (7).txt | 14, 17 |
| S8 | Yapıştırılan metin (8).txt | 9, 10, 11, 12 |

Bu metinlerde atıf yapılan asli belgeler (bu oturumda yeniden tam içerik denetimi yapılmamış önceki kanıtlar):

- UXBASIC_KORUNAN_KARARLAR_20261201_R2.md
- UXBASIC_KISA_KARAR_ILKELERI_20261201_R2.md
- 01_KARAR_SOZLESMESI_20261130.md / 01_KARAR_SOZLESMESI_D30.md
- UXB_BSS_1_0_BIRLESIK_SISTEM_20261104.md
- uXBasic_Hedeflenen_Sistem_ve_Kullanma_Kilavuzu_TR_2026-09-24_v2.md
- uXBasic_Kullanma_Kilavuzu_Kisim2_Dil_Basvurusu.md
- uXBasic_Kullanma_Kilavuzu_Kisim3_Kutuphane_Basvurusu (1).md
- UXBASIC_MATEMATIK_VE_TUM_KUTUPHANELER_EKSIKLIK_RAPORU_20260801.md
- UXB_LIBRARY_SYSTEM_REPAIR_20260729_ANALIZ_VE_YAMA_RAPORU.md
- UXB_LIBRARY_SYSTEM_REPAIR_20260729_VALIDATION_SUMMARY.json
- UXB_DLL_WRAPPER_API_ENVANTERI_20260729.md
- 03_YUZEY_VE_KUTUPHANE_ENVANTERI.md
- UXCOBOL1_SPEC_TR.md, eski UX-COBOL Stage-0 dosyaları.

Tarihsel GitHub kaynak linkleri:

- https://github.com/metedinler/uXBasic/blob/main/manifests/uxb_library_system.json
- https://github.com/metedinler/uXBasic/blob/main/manifests/uxb_dll_inventory.json
- https://github.com/metedinler/uXBasic/blob/6b7436e707f001b9651e27e6fd1bbf09aef0358f/runtime_ext/bigfp/uxb_bigfp_mpfr.c
- https://github.com/metedinler/uXBasic/blob/6b7436e707f001b9651e27e6fd1bbf09aef0358f/runtime_ext/uxtensor/uxtensor.c
- https://github.com/metedinler/uXBasic/blob/6b7436e707f001b9651e27e6fd1bbf09aef0358f/libsx/uxaimath/uxaimath.bas

Önceki görüşmede oluşturulan uxbasic_dll_katalogu_20261213.md ve uxbasic_manifest_karsilastirma_20261213.json, denetim kataloglarıdır; build manifesti değildir. Bu belge onları değiştirmez. S7'deki tarihsel envanterin tamamı aşağıdaki ekte korunur.

## 17.3. 94 tarihsel DLL kaydı (S7 tablosu)

29 Temmuz 2026 envanterinden aktarılmıştır. Export sayısı user API sayısı değildir. Aktarılan konum ve export değerleri o snapshot içindir. Güncel binary varlığı ve hash bu belgeyle doğrulanmamıştır.

| DLL ve kategori | Export | Konum |
|---|---:|---|
| duckdb.dll — Veri                     | 3533   | bin        |
| glfw3.dll — Grafik                    | 134    | dist       |
| libarchive-13.dll — Arşiv             | 455    | bin        |
| libb2-1.dll — Kriptografi             | 22     | bin        |
| libbrotlicommon.dll — Sıkıştırma      | 11     | bin        |
| libbrotlidec.dll — Sıkıştırma         | 14     | bin        |
| libbz2-1.dll — Sıkıştırma             | 35     | bin        |
| libcrypto-3-x64.dll — Kriptografi     | 5906   | bin        |
| libcurl-4.dll — Ağ                    | 100    | bin        |
| libexpat-1.dll — Metin                | 71     | bin        |
| libffi-8.dll — Runtime                | 55     | bin        |
| libgcc_s_seh-1.dll — Runtime          | 128    | bin + dist |
| libgfortran-5.dll — Runtime           | 2171   | bin        |
| libglib-2.0-0.dll — Veri              | 1912   | bin        |
| libgmp-10.dll — Matematik             | 900    | bin        |
| libgomp-1.dll — Runtime               | 766    | bin        |
| libiconv-2.dll — Metin                | 10     | bin        |
| libidn2-0.dll — Ağ                    | 23     | bin        |
| libintl-8.dll — Metin                 | 175    | bin        |
| liblz4.dll — Sıkıştırma               | 100    | bin        |
| liblzma-5.dll — Sıkıştırma            | 114    | bin        |
| libmpfr-6.dll — Matematik             | 438    | bin        |
| libopenblas.dll — Matematik           | 14566  | bin        |
| libpcre2-8-0.dll — Metin              | 79     | bin        |
| libpsl-5.dll — Ağ                     | 24     | bin        |
| libquadmath-0.dll — Matematik         | 127    | bin        |
| libraylib.dll — Grafik                | 2033   | dist       |
| libsodium-26.dll — Kriptografi        | 902    | bin        |
| libsqlite3-0.dll — Veri               | 365    | bin        |
| libssh2-1.dll — Ağ                    | 141    | bin        |
| libstdc++-6.dll — Runtime             | 7052   | bin + dist |
| libtbb12.dll — Runtime                | 112    | bin + dist |
| libtbbbind_2_5.dll — Runtime          | 9      | bin        |
| libtbbmalloc.dll — Runtime            | 27     | bin        |
| libunistring-5.dll — Metin            | 785    | bin        |
| libuv-1.dll — Runtime                 | 318    | bin + dist |
| libwinpthread-1.dll — Runtime         | 156    | bin + dist |
| libzstd.dll — Sıkıştırma              | 598    | bin        |
| lua54.dll — Dil                       | 154    | dist       |
| onnxruntime.dll — AI                  | 2      | bin        |
| onnxruntime_providers_shared.dll — AI | 2      | bin        |
| SDL3.dll — Grafik                     | 1271   | dist       |
| uxaimath.dll — AI                     | 40     | bin + dist |
| uxarchive.dll — Arşiv                 | 4      | bin + dist |
| uxb_abi10_test.dll — Test             | 7      | bin + dist |
| uxb_bigfp.dll — Matematik             | 51     | bin + dist |
| uxb_ffi_contract_test.dll — Test      | 3      | bin        |
| uxb_fp128.dll — Matematik             | 11     | bin + dist |
| uxb_fp80.dll — Matematik              | 11     | bin + dist |
| uxb_runtime.dll — Runtime             | 74     | bin + dist |
| uxcabi.dll — Runtime                  | 108    | bin + dist |
| uxcabi_aggregate_test.dll — Test      | 4      | bin        |
| uxcapi.dll — Runtime                  | 108    | bin + dist |
| uxcollections.dll — Veri              | 69     | bin + dist |
| uxcompress.dll — Sıkıştırma           | 10     | bin + dist |
| uxconfig.dll — Sistem                 | 17     | bin + dist |
| uxcrypto.dll — Kriptografi            | 13     | bin + dist |
| uxdataframe.dll — Veri                | 31     | bin + dist |
| uxdataset.dll — Veri                  | 34     | bin + dist |
| uxdatetime.dll — Sistem               | 13     | bin + dist |
| uxffi.dll — Runtime                   | 8      | bin + dist |
| uxfs.dll — Sistem                     | 24     | bin + dist |
| uxgraph.dll — Matematik               | 30     | bin + dist |
| uxhttp.dll — Ağ                       | 15     | bin + dist |
| uxjson.dll — Metin                    | 16     | bin + dist |
| uxjsrt.dll — Dil                      | 22     | bin        |
| uxllama.dll — AI                      | 18     | bin + dist |
| uxlog.dll — Sistem                    | 14     | bin + dist |
| uxlogic.dll — Dil                     | 18     | dist       |
| uxmath.dll — Matematik                | 42     | bin + dist |
| uxmathcore.dll — Matematik            | 66     | bin + dist |
| uxmatrix.dll — Matematik              | 43     | bin + dist |
| uxnn.dll — AI                         | 31     | bin + dist |
| uxnn2.dll — AI                        | 23     | bin + dist |
| uxnn3.dll — AI                        | 35     | bin + dist |
| uxonnx.dll — AI                       | 22     | bin + dist |
| uxonnx2.dll — AI                      | 43     | bin + dist |
| uxonnx_test.dll — Test                | 22     | bin        |
| uxpath.dll — Sistem                   | 15     | bin + dist |
| uxprocess.dll — Sistem                | 13     | bin + dist |
| uxpython.dll — Dil                    | 17     | bin + dist |
| uxraylib.dll — Grafik                 | 93     | dist       |
| uxregex.dll — Metin                   | 10     | bin + dist |
| uxsdl3.dll — Grafik                   | 6      | dist       |
| uxsqlite.dll — Veri                   | 20     | bin + dist |
| uxstats.dll — Matematik               | 40     | bin + dist |
| uxstats2.dll — Matematik              | 56     | bin + dist |
| uxsystem.dll — Sistem                 | 26     | bin + dist |
| uxtensor.dll — Matematik              | 44     | bin + dist |
| uxterminal.dll — Grafik               | 9      | dist       |
| uxuuid.dll — Sistem                   | 10     | bin + dist |
| uxwasmrt.dll — Dil                    | 17     | bin        |
| wasmtime.dll — Dil                    | 758    | bin        |
| zlib1.dll — Sıkıştırma                | 114    | bin        |

## 17.4. Nihai teslim sınırı

Bu belge, yeni uXBasic sisteminin teknik şartnamesi ve gerçekleştirim planıdır. **Bir uygulama yaması, hazır derleyici veya doğrulanmış binary paketi değildir.** Son güncel kaynak kodu incelenmeden tarihsel sorunlar hâlâ var ya da kapanmış kabul edilmemiştir. Belgedeki FIXEDPOINT/DECIMAL profil sınırları, exact temporary, ortak BufferView, codec profile, registry veri yapıları, optimizasyon ve faz sırası bu sentezde önerilen ve proje sahibi onayı gerektiren somut kararlardır. Özelliklerin uygulanması ve destek iddiası ancak Bölüm 15–16 kabul kapılarıyla gerçekleşir.

**Son mimari sonuç:** uXBasic çekirdeğini şişirmeden, mevcut LIBTYPE ve kesin aritmetik olanaklarını kullanarak finansal/kurumsal hesapları; mevcut STREAM/TABLE/closure ve event mimarisini kullanarak bildirimsel programlamayı; mevcut matematik, veri ve AI motorlarını ortak tip/işlem/ownership sözleşmesi altında birleştir. Tek semantik MIR üzerinden destekli hedefleri üret, kaynak ve binary gerçeğini tekil kanıt zincirinde denetlenebilir tut.
