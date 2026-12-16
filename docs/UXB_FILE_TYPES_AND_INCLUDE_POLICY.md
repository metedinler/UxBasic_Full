# UXBc Dosya Türleri ve Include Politikası

## Güncel R2 sözleşmesi — 6 Aralık 2026

### Başlık gövdesi ve kaynak kökeni — ikinci uygulama dilimi

Başlık içinde serbest `PRINT`, `INPUT`, döngü, değişken başlatma, MAIN veya
yordam gövdesi yazılmaz. Kod `.bas/.uxb` içinde, arayüz/bildirim
`.uxbh/.uxh` içinde tutulur. Başlıktan normal bir uygulama modülü INCLUDE
edildiğinde o modülün kaynak rolü korunur; gövdesi header diye etiketlenmez.
Başlıkta çalışma zamanı deyimi `UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED` ile
reddedilir. Dosya, özgün satır ve sütun hem terminalde hem birleşik tanı
JSON'unda başlığa aittir; iç içe INCLUDE ve PP üretimi bu rolü kaldırmaz.

İkinci dilim adayı `codex_r2_header_v5_20261206/uxb.exe` üzerinde 138/138
başlık/köken kontrolü geçti: bunun 48'i sekiz programın altı motorda gerçek
çalışması, 84'ü 14 gövde reddinin altı hedef kontrolü, altısı kaynak konumu
kontrolüdür. Bu, bütün S-492'nin veya bütün bildirim varyantlarının kabulü
değildir. Source-kind/include-path/header-surface CLI kapanış alt-kapısı ve
çıplak `CLASS Name` sınıf ileri bildirimi aynı R2 uygulama diliminde doğrulanır;
tam sınıf gövdeleri başlıkta hâlâ bildirime aykırıdır.

Sınıf gövdesi ayrımı `codex_r2_class_forward_v2_20261206/uxb.exe` adayıyla
sıkılaştırıldı: çıplak `CLASS Name` ileri bildirimdir; `END CLASS` veya `DIM` /
metot üyesi görülen gövdeler `UXB_HEADER_SIDE_EFFECT_NOT_ALLOWED` ile reddedilir.
Header/köken paketi bu sürümde **156/156 PASS** verdi.

Bağlayıcı tasarım `doc/tasarim/UXB_20261201_TASARIM_FINAL_R2/` içindedir.
Aşağıdaki eski `.uxm/.uxmh` anlatımı tarihsel tasarımdır; aktif uzantı hükmü değildir.

| Rol | Uzantılar |
|---|---|
| Doğrudan çalıştırılan kaynak | `.bas`, `.uxb` |
| Başlık | `.uxbh`, `.uxh`; doğrudan çalıştırılmaz |
| Normal INCLUDE | `.bas`, `.uxb`, `.uxbh`, `.uxh`, uyumluluk için `.bi`, `.inc` |
| Ham `%%INCLUDE` | `.uxbh`, `.uxh`, `.bi`, `.inc`; `.bas/.uxb` faz kısıtı korunur |
| NASM çıktı / ASM-NASM IMPORT | Çıktı `.asm/.nasm`; IMPORT ayrıca `.s` |
| Önişlenmiş çıktı | Tam olarak `.txt/.bas/.uxb/.uxbh` |
| CLI response | `.uxcli` veya `@file` |

Uzantı kıyası büyük/küçük harfe duyarsızdır. `.uxbasic/.uxm/.uxmh/.hx`
aktif uXBasic kaynak/header değildir. uXm ayrı dildir. Tek rol kaynağı
`src/common/file_type_registry.fbs`; parser ve gerçek erken INCLUDE açma
noktası aynı kaydı tüketir. Normal INCLUDE başlık bildirimi örneği:

```basic
INCLUDE "constants.uxbh"
PRINT answer
```

`constants.uxbh` içinde `CONST answer AS I32 = 42` bulunabilir.
Kaynak kabulü, başlığın serbest yan etki içermediğinin doğrulanmasıyla aynı
kapı değildir. Serbest başlık gövdesi reddi ikinci dilimde ölçüldü;
S-492'nin kalan bildirim yüzeyleri açık izlenir. İlk dilim ölçümü:
`reports/r2_20261206/`; çalışma paketinin başarısı bütün S-492'yi kapatmaz.

### R2 CLI yüzeyi — 6 Aralık 2026

`--source-kind auto|bas|uxb|uxbh|uxh` uzantıyla açık rolü karşılaştırır;
uyuşmazlık `CLI_SOURCE_KIND_MISMATCH`, geçersiz değer
`CLI_SOURCE_KIND_INVALID` ile non-zero döner. Header rolü execute yetkisi
vermez.

`--include-path <klasör>` INCLUDE aramasında kaynak dosyasının bulunduğu dizin
ve doğrudan yol denemesinden sonra, verilen kökleri komut satırındaki sırayla
denetler. Bulunamayan dosya `LEX_INCLUDE_FAILED` olarak kalır.

`--emit-header-surface-json-out <dosya>` yalnız `.uxbh/.uxh` için gerçek
`uxb.header_surface.v1` JSON üretir; `schema`, `status`, `source`, `role`,
`declarations` ve `declaration_count` alanları bulunur. Kaynak programda
kullanılırsa `UXB_HEADER_SURFACE_REQUIRES_HEADER` ile reddedilir.

Ölçüm: `tests/r2_cli_surface/run_tests.py` **6/6 PASS**; aynı aday header
paketi **138/138 PASS**, CLI merkezi paketi **59/59 PASS**.

## Tarihsel 25 Mayıs tasarımı

## Amaç

UXBc üç kaynak türünü okuyabilir hale gelmelidir:

```text
.bas   Ana program veya normal BASIC kaynak dosyası
.uxm   uXBasiC modül dosyası
.uxmh  uXBasiC header dosyası
```

## .bas

Ana program veya normal kaynak dosyasıdır.

İçerebilir:

- tüm executable statement'lar
- DIM / TYPE / CLASS
- PRINT / INPUT / OPEN / CALL
- INCLUDE
- IMPORT
- FUNCTION / SUB

## .uxm

Modül dosyasıdır.

İçerebilir:

- namespace/module alanı
- FUNCTION / SUB
- TYPE / CLASS
- sabitler
- private/public üyeler
- executable initialization bloğu ancak açıkça izin verilirse

## .uxmh

Header dosyasıdır.

Temiz okuma ve bağımlılık yönetimi içindir.

İçerebilir:

- DECLARE SUB / FUNCTION
- TYPE declaration
- CLASS forward declaration
- CONST
- ENUM
- ALIAS
- USING
- NAMESPACE declaration
- IMPORT declaration
- INCLUDE başka header
- FFI signature declaration
- EXTFP runtime declarations

İçermemesi gerekenler:

- serbest executable PRINT/INPUT/LOOP statement
- dosya açma/yazma gibi runtime side-effect
- ana program gövdesi

## Include kuralları

```basic
INCLUDE "core.uxmh"
INCLUDE "math.uxm"
INCLUDE "program_part.bas"
```

Üç dosya türünde de dilin komutları parse edilebilir. Fakat semantic policy, `.uxmh` içinde side-effect statement görürse diagnostic vermelidir:

```text
UXMH_HEADER_SIDE_EFFECT_NOT_ALLOWED
```

## Neden .uxmh?

C/C++ header mantığını uXBasiC'e taşımak için:

```text
arayüz bildirimi
tip sözleşmesi
FFI sözleşmesi
modül public yüzeyi
```

kaynak gövdesinden ayrılır.

## Gelecek CLI

```text
--source-kind auto|bas|uxm|uxmh
--include-path <path>
--emit-header-surface-json-out <path>
```

Bu adımda sadece tasarım ve örnek header dosyaları eklenir. Copilot semantic policy'yi sonraki adımda bağlayacaktır.
