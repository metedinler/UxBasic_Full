# UX-COBOL-1 Dil Sözleşmesi

## 1. Amaç

UX-COBOL-1, uXBasic ile yazılan UXCOBOL derleyicisinin ilk üretim alt kümesidir. Amaç tam COBOL uyumluluğu değil; COBOL'un okunabilir bölüm yapısını, sabit genişlikli veri alanlarını ve iş odaklı fiillerini doğru semantiklerle çalıştıran küçük bir çekirdek oluşturmaktır.

## 2. Kaynak biçimi

- Varsayılan: `FREE`.
- İsteğe bağlı: `FIXED`; kolon 1-6 sıra alanı, kolon 7 gösterge alanı, kolon 8-72 program metni olarak ele alınır.
- Anahtar sözcükler büyük/küçük harfe duyarsızdır.
- `*>` satır içi yorum desteklenir.
- Nokta, division/section/paragraph ve cümle sınırı olarak tanınır.

## 3. Bölümler

Zorunlu:

- `IDENTIFICATION DIVISION.`
- `PROGRAM-ID. ad.`
- `DATA DIVISION.`
- `WORKING-STORAGE SECTION.`
- `PROCEDURE DIVISION.`

İsteğe bağlı ve ilk sürümde metadata olarak atlanan:

- `ENVIRONMENT DIVISION.`

## 4. Veri tanımları

İlk sürüm:

```cobol
01 WS-COUNT PIC 9(5) VALUE 0.
01 WS-SIGNED PIC S9(7) VALUE -10.
01 WS-NAME PIC X(30) VALUE "METE".
```

Destek:

- Seviye: `01`, `05`, `10`, `15`, `20`, `25`, `30`, `35`, `40`, `45`, `49`, `77`.
- `PIC 9`, `PIC 9(n)`.
- `PIC S9`, `PIC S9(n)`.
- `PIC X`, `PIC X(n)`.
- `VALUE` tamsayı veya metin.
- `USAGE DISPLAY` varsayılandır.

İlk sürümde group item yalnız ad alanı sağlar; `REDEFINES`, `OCCURS`, `COMP`, `COMP-3`, `V`, editing picture ve 88 seviye sonraki katmandadır.

## 5. Prosedür fiilleri

```cobol
MOVE 10 TO WS-A
MOVE WS-A TO WS-B
ADD 1 TO WS-A
SUBTRACT 1 FROM WS-A
MULTIPLY 2 BY WS-A
DIVIDE 2 INTO WS-A
COMPUTE WS-C = WS-A + WS-B * 3
DISPLAY "VALUE=" WS-C
ACCEPT WS-A
IF WS-A >= 10
    DISPLAY "OK"
ELSE
    DISPLAY "LOW"
END-IF
PERFORM UNTIL WS-A >= 100
    ADD 1 TO WS-A
END-PERFORM
STOP RUN
```

## 6. Sayısal model

UX-COBOL-1 tamsayı PIC alanlarını hostta `I64`, üretilen C kodunda `int64_t` olarak taşır. Alan genişliği semantic denetim metadata'sıdır. Atama ve aritmetik sonrası hedef PIC basamak sınırı denetlenebilir. İlk prototip taşma durumunda derleme/runtime uyarısı üretir; tam COBOL truncation seçenekleri sonraki sürümdedir.

## 7. Alfasayısal model

`PIC X(n)` her zaman tam `n` karakterdir. Kısa değerler sağdan boşlukla doldurulur; uzun değerler `n` karaktere kesilir. C backendinde `char[n+1]` ayrılır; son byte yalnız host kolaylığı için NUL'dur ve COBOL alan uzunluğuna dahil değildir.

## 8. COBOL-MIR tasarımı

Veri işlemleri:

- `FIELD_NUM id`
- `FIELD_TEXT id,width`
- `LOAD_NUM id`
- `STORE_NUM id`
- `LOAD_TEXT id`
- `MOVE_TEXT dst,src`
- `CONST_I64 value`
- `CONST_TEXT poolId`
- `ADD_I64`, `SUB_I64`, `MUL_I64`, `DIV_I64`
- `CMP_EQ`, `CMP_NE`, `CMP_LT`, `CMP_LE`, `CMP_GT`, `CMP_GE`

Kontrol:

- `IF_BEGIN id`, `ELSE id`, `IF_END id`
- `LOOP_BEGIN id`, `LOOP_TEST id`, `LOOP_END id`
- `PARAGRAPH name`
- `PERFORM_CALL name`
- `STOP_RUN code`

I/O:

- `DISPLAY_NUM id`
- `DISPLAY_TEXT id`
- `DISPLAY_LITERAL poolId`
- `DISPLAY_END`
- `ACCEPT_NUM id`
- `ACCEPT_TEXT id`

## 9. Hedefler

### Aşama A — C99 backend

İlk güvenilir hedef. Sabit genişlikli alan ve sayısal runtime `uxcobol_rt.c` içindedir.

### Aşama B — Win64 NASM

`I64` sayısal alanlar `.bss/.data`; metinler sabit genişlikli byte blokları. DISPLAY/ACCEPT küçük runtime DLL veya statik nesne üzerinden çağrılır.

### Aşama C — WAT/WASM

Working-storage linear memory'de sabit offsetlerle yerleşir. PIC X alanları byte blokları, sayılar `i64` olarak tutulur. Host I/O importları kullanılır.

## 10. Bilinçli olarak sonraya bırakılan COBOL özellikleri

- `FILE SECTION`, `SELECT`, `FD`, `OPEN/READ/WRITE/REWRITE/CLOSE`
- `OCCURS`, `INDEXED BY`, `SEARCH`
- `REDEFINES`
- `COMP`, `COMP-3`, packed decimal
- Ondalık `V` ve numeric editing
- 88-level condition names
- `EVALUATE`, `STRING`, `UNSTRING`, `INSPECT`
- Alt program `CALL ... USING`
- Report Writer, Screen Section, CICS/DB2 gömülü komutları
