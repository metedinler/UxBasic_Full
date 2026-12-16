/* uxb_val_ref.c — VAL() referans ayrıştırıcısı (Claude, 2026-11-17)
 *
 * Kaynak sözleşme: native/uxb_runtime/uxb_runtime_mir.cpp::uxb_val_parse (S-737, K9).
 * Bu dosya ÜRETİM KAYNAĞI DEĞİLDİR; tests/ altında referans/oracle olarak durur.
 *
 * mode = UXB_VAL_LEGACY : S-737 ile bit-bit aynı (eşlik kanıtı için)
 * mode = UXB_VAL_2026   : Mete kararları uygulanmış:
 *    D1 (2026-11-06/07): hiç rakam okunamazsa sonuç 0 değil NaN ("sayı değil" yokluğu)
 *    D8 (2026-11-07)   : 0x / 0o / 0b önekleri de okunur (kaynak literal kuralıyla aynı aile)
 *    K9 korunur        : "inf"/"nan" metni sayı değildir -> rakam yok -> NaN (D1 sonucu)
 *    Önek okuma korunur: "12abc" -> 12, "1.#INF" -> 1, "1e" -> 1
 *
 * Heap yok (legacy std::string kopyası yerine sabit yığın tamponu + sticky kısaltma),
 * locale bağımsız (ayrıştırıcı noktayı kendisi tanır; strtod'a yalnız C-locale biçimi verilir
 * ve ondalık ayırıcı çalışma anındaki locale'e göre yazılır).
 */
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <locale.h>
#include <math.h>
#include <stdio.h>

enum { UXB_VAL_LEGACY = 0, UXB_VAL_2026 = 1 };

#define SIG_MAX 800   /* F64 için doğru yuvarlamaya yeten anlamlı basamak + sticky */

static int is_ws(int c) { return c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\v' || c == '\f'; }

static int hexval(int c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static double canon_nan(void) { uint64_t b = 0x7FF8000000000000ULL; double d; memcpy(&d, &b, 8); return d; }

/* Radix gövdesi: legacy gibi 64 bit sarar (acc*base denetimsiz), ilk geçersiz rakamda durur. */
static int read_radix(const char *q, int base, int64_t *bits) {
    uint64_t acc = 0; int nd = 0;
    for (; *q; ++q) {
        int d = hexval((unsigned char)*q);
        if (d < 0 || d >= base) break;
        acc = acc * (uint64_t)base + (uint64_t)d; nd++;
    }
    *bits = (int64_t)acc;
    return nd;
}

/* is_radix: 1 ise *bits geçerli (I64 bit deseni), dönüş değeri F64 karşılığı. */
double uxb_val_ref(const char *value, int mode, int *is_radix, int64_t *bits) {
    *is_radix = 0; *bits = 0;
    if (!value) return mode == UXB_VAL_2026 ? canon_nan() : 0.0;
    const char *p = value;
    while (is_ws((unsigned char)*p)) ++p;

    if (*p == '&') {                                   /* &H &O &B (S-737) */
        int base = 0;
        switch (p[1]) { case 'H': case 'h': base = 16; break; case 'O': case 'o': base = 8; break;
                        case 'B': case 'b': base = 2; break; default: break; }
        if (base == 0) return mode == UXB_VAL_2026 ? canon_nan() : 0.0;
        int nd = read_radix(p + 2, base, bits);
        if (nd == 0 && mode == UXB_VAL_2026) { *bits = 0; return canon_nan(); }
        *is_radix = 1;
        return (double)*bits;
    }
    if (mode == UXB_VAL_2026 && p[0] == '0') {         /* D8: 0x 0o 0b (yalnız işaretsiz, & ailesi gibi) */
        int base = 0;
        switch (p[1]) { case 'x': case 'X': base = 16; break; case 'o': case 'O': base = 8; break;
                        case 'b': case 'B': base = 2; break; default: break; }
        if (base) {
            int64_t b2; int nd = read_radix(p + 2, base, &b2);
            if (nd > 0) { *is_radix = 1; *bits = b2; return (double)b2; }
            /* "0x", "0xZ": önek rakamı yok -> legacy gibi ondalık "0" okunur */
        }
    }

    /* Ondalık: [+-] D* [. D*] [eEdD [+-] D+], en az bir rakam şart. */
    char buf[SIG_MAX + 64];
    size_t k = 0;
    const char *q = p;
    int neg = 0;
    if (*q == '+' || *q == '-') { neg = (*q == '-'); q++; }
    long long dexp = 0;            /* kısaltma/kesir kaydırması için ondalık üs düzeltmesi */
    int nsig = 0, nd = 0, sticky = 0, leading = 1;
    while (*q >= '0' && *q <= '9') {
        nd++;
        if (leading && *q == '0') { q++; continue; }   /* baştaki sıfırlar anlamlı değil */
        leading = 0;
        if (nsig < SIG_MAX) buf[k++] = *q, nsig++;
        else { dexp++; if (*q != '0') sticky = 1; }
        q++;
    }
    if (*q == '.') {
        q++;
        while (*q >= '0' && *q <= '9') {
            nd++;
            if (leading && *q == '0') { dexp--; q++; continue; }
            leading = 0;
            if (nsig < SIG_MAX) { buf[k++] = *q; nsig++; dexp--; }
            else if (*q != '0') sticky = 1;
            q++;
        }
    }
    if (nd == 0) return mode == UXB_VAL_2026 ? canon_nan() : 0.0;
    if (*q == 'e' || *q == 'E' || *q == 'd' || *q == 'D') {
        const char *x = q + 1; int eneg = 0; long long ev = 0; int ed = 0;
        if (*x == '+' || *x == '-') { eneg = (*x == '-'); x++; }
        while (*x >= '0' && *x <= '9') { if (ev < 100000000LL) ev = ev * 10 + (*x - '0'); x++; ed++; }
        if (ed > 0) dexp += eneg ? -ev : ev;          /* rakamsız üs legacy gibi yok sayılır */
    }
    if (nsig == 0) return neg ? -0.0 : 0.0;            /* yalnız sıfırlar */
    if (sticky) buf[k++] = '1', dexp--;                /* atılan sıfırdan farklı basamak: yuvarlama yönü korunur */
    if (dexp > 100000000LL) dexp = 100000000LL;
    if (dexp < -100000000LL) dexp = -100000000LL;
    /* "0.<mantis>e<dexp+k>" değil; doğrudan "<mantis>e<dexp>" (tamsayı mantis) */
    char tail[32];
    int tl = snprintf(tail, sizeof tail, "e%lld", dexp);
    memcpy(buf + k, tail, (size_t)tl + 1);
    double v = strtod(buf, NULL);                      /* nokta yok: locale'den bağımsız */
    return neg ? -v : v;
}
