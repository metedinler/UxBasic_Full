# UXB-BIS-20261216 uygulama planı ve R2 birleşim kaydı

Bu kayıt, `doc/tasarim/UXBASIC_BUTUNLESIK_SISTEM_TASARIMI_20261216.md` belgesini
R2/V2 ana yol haritasına ekler. BIS yeni bir paralel çekirdek veya ikinci MIR
oluşturmaz; tasarımın kendi 16. bölümündeki P0–P13 sırasını mevcut R2 kanıtlarıyla
eşler.

## Birleşim ilkesi

1. R2/D30/BDS içinde K olarak alınmış kararlar önceliklidir.
2. BIS içindeki Y maddeleri proje sahibi onayı olmadan K veya uygulanmış özellik
   sayılmaz.
3. Mevcut registry, typed MIR, runtime ve provider yolları yeniden kullanılacak;
   aynı semantiği ikinci tabloda veya DLL'de çoğaltan yama kabul edilmeyecek.
4. Her yeni BIS özelliği için AST/MIR/native x64/JS/WASM kapsamı, pozitif-negatif
   test, ownership/error/rounding kanıtı ve koordinasyon kaydı gerekir.

## Güncel eşleme

| BIS fazı | R2/V2 karşılığı | Mevcut kanıt | Sonraki iş |
|---|---|---|---|
| P0/P1 | belge, registry ve sorun envanteri | R2 yol haritası, S kayıtları, build/test katalogları | BIS kaynak/karar matrisi ve gerçek sembol taraması |
| P2 | numeric/VAL/ROUND/CHECK | validation 24/24, numeric paketleri | BIGD/BIGI/F80 gerçek hedef matrisi |
| P3 | R2-A1 LIBTYPE/RATIONAL | library 47/47, RATIONAL WASM/native 2/2 | lifecycle/compound genişletilmiş kanıt |
| P4 | LIBTYPE v2 generic resolver | generic collection TypeRef ve provider kayıtları | TypeId/OperationDescriptor mevcut tablolarla tasarım denetimi |
| P5/P6 | yeni exact fixed/codec | uygulanmış değil | onay bekleyen FIXEDPOINT/DECIMAL ve ABI BINARY tasarımı |
| P7/P8 | stream/lambda/provider | iterator ve TASK altyapısı mevcut | STREAM/closure gerçek sözleşme ve parity |
| P9/P10 | TABLE/OBSERVABLE | provider hedefleri, EVENT/SLOT mevcut | ayrı grammar icat etmeden typed plan/probe |
| P11–P13 | canonical MIR, UX-COBOL, release | canonical MIR ve CLI kapıları kısmi | P0–P1 denetimi bitmeden yeni frontend açmamak |

## Çelişki veya karar bekleyen noktalar

- BIS FIXEDPOINT(B,S), DECIMAL(P,S) ve public exact temporary önerilerini Y olarak
  sınıflıyor; mevcut R2 belgelerinde bunlar tamamlanmış K değildir. Public sözdizimi
  ve sınırlar onaylanmadan lexer'a yeni global keyword eklenmeyecek.
- BIS exact provider için “mevcut motor veya minimal adapter DLL” kararını P0/P1
  sonrasına bırakıyor. Mevcut `uxb_runtime`/LIBTYPE provider yolları ölçülmeden yeni
  DLL yazılmayacak.
- ABI BINARY/COMP-3 native struct eşitliği değildir; wire codec ayrı kalmalıdır.
  Bu R2 native layout kararlarıyla çelişmez, fakat aynı fixture'ın native ve wire
  olarak yanlış paylaşılmaması gerekir.
- UX-COBOL ayrı frontend'dir; uXBasic lexer'ına COBOL keyword'leri eklenmeyecek.
  Mete'nin netleştirmesiyle COBOL uyumluluk kayıt/decimal profili type-system ve
  ortak codec/provider sözleşmesinde yer alacak; COBOL komutları yine ayrı frontend
  grammar'ında kalacak.
- `BIGINIT` hedefi kaldırılmadı: BIGI/BIGF/BIGD/BALL ve ileride COBOL exact decimal
  profilleri ortak typed numeric/provider girişinden kurulacak; yeni public grammar
  veya ayrı DLL, mevcut provider envanteri ve P2/P3 kanıtından önce açılmayacak.
- TABLE/STREAM/closure hedef sözdizimleri BIS'te örnek/öneridir; çalışan kod gibi
  belgelenmeyecek. Her biri önce capability ve fail-closed fixture ile açılacak.

## İlk uygulanabilir dilim

R2-A6 OPTION/RESULT frontend metadata dilimi BIS nullable/missing modelinin ön
koşuludur. Şu an parser/AST deklarasyonları ve 3/3 frontend testi vardır; semantic
variant, MATCH, SOME/OK/ERR ve runtime backendleri açık kalır. Sonraki güvenli adım
TypeRef/OperationRegistry tasarımını mevcut type registry ve LIBTYPE tablolarıyla
eşleştiren salt-okunur envanter ve ardından küçük bir OPTION/NONE semantic kapısıdır.

## Claude devir bildirimi

Claude’a devredilen compiler/CLI kapsamı (S-778 BIGINT JS bölme, S-766 performans)
korunur. BIS P0/P1 registry ve karar denetimi ortak koordinasyon işi olarak
bildirilir; aynı kaynak dosyasında iki bağımsız registry otoritesi oluşturulmaz.

