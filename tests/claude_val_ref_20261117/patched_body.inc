struct UxbValResult {
    bool radix = false;
    int64_t bits = 0;
    double number = 0.0;
};

// TIP-P0 (Mete 2026-11-06/07, D1 + D8): S-737 korunur; iki fark:
//  D1: hic rakam okunamazsa sonuc 0 degil NaN ("sayi degil" yoklugu). K9: "inf"/"nan" metni rakam
//      tasimadigi icin NaN olur (metin anahtar sozcuk sayilmaz).
//  D8: 0x/0o/0b onekleri de okunur (yalniz isaretsiz, &H/&O/&B ailesi gibi). "0x"/"0xZ" -> ondalik "0".
// Rakam okunan her girdinin sonucu S-737 ile bit-bit aynidir (tests/claude_val_ref_20261117 esligi).
// Heap yok: anlamli 800 basamaktan sonrasi sticky basamakla kisaltilir (dogru yuvarlama korunur).
static int uxb_val_hex(int c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
static int uxb_val_radix(const char* q, int base, int64_t* bits) {
    uint64_t acc = 0;
    int nd = 0;
    for (; *q; ++q) {
        const int d = uxb_val_hex(static_cast<unsigned char>(*q));
        if (d < 0 || d >= base) break;
        acc = acc * static_cast<uint64_t>(base) + static_cast<uint64_t>(d);
        ++nd;
    }
    *bits = static_cast<int64_t>(acc);
    return nd;
}
UxbValResult uxb_val_parse(const char* value) {
    UxbValResult r;
    r.number = std::numeric_limits<double>::quiet_NaN();
    if (!value) return r;
    const char* p = value;
    while (*p == ' ' || *p == '\t' || *p == '\n' || *p == '\r' || *p == '\v' || *p == '\f') ++p;
    if (*p == '&') {
        int base = 0;
        switch (p[1]) {
            case 'H': case 'h': base = 16; break;
            case 'O': case 'o': base = 8; break;
            case 'B': case 'b': base = 2; break;
            default: break;
        }
        if (base == 0) return r;
        int64_t bits = 0;
        if (uxb_val_radix(p + 2, base, &bits) == 0) return r;
        r.radix = true;
        r.bits = bits;
        r.number = static_cast<double>(bits);
        return r;
    }
    if (p[0] == '0') {
        int base = 0;
        switch (p[1]) {
            case 'x': case 'X': base = 16; break;
            case 'o': case 'O': base = 8; break;
            case 'b': case 'B': base = 2; break;
            default: break;
        }
        int64_t bits = 0;
        if (base != 0 && uxb_val_radix(p + 2, base, &bits) > 0) {
            r.radix = true;
            r.bits = bits;
            r.number = static_cast<double>(bits);
            return r;
        }
    }
    enum { kSigMax = 800 };
    char buf[kSigMax + 64];
    std::size_t k = 0;
    const char* q = p;
    bool neg = false;
    if (*q == '+' || *q == '-') { neg = (*q == '-'); ++q; }
    long long dexp = 0;
    int nsig = 0, nd = 0;
    bool sticky = false, leading = true;
    while (*q >= '0' && *q <= '9') {
        ++nd;
        if (leading && *q == '0') { ++q; continue; }
        leading = false;
        if (nsig < kSigMax) { buf[k++] = *q; ++nsig; }
        else { ++dexp; if (*q != '0') sticky = true; }
        ++q;
    }
    if (*q == '.') {
        ++q;
        while (*q >= '0' && *q <= '9') {
            ++nd;
            if (leading && *q == '0') { --dexp; ++q; continue; }
            leading = false;
            if (nsig < kSigMax) { buf[k++] = *q; ++nsig; --dexp; }
            else if (*q != '0') sticky = true;
            ++q;
        }
    }
    if (nd == 0) return r;
    if (*q == 'e' || *q == 'E' || *q == 'd' || *q == 'D') {
        const char* x = q + 1;
        bool eneg = false;
        long long ev = 0;
        int ed = 0;
        if (*x == '+' || *x == '-') { eneg = (*x == '-'); ++x; }
        while (*x >= '0' && *x <= '9') { if (ev < 100000000LL) ev = ev * 10 + (*x - '0'); ++x; ++ed; }
        if (ed > 0) dexp += eneg ? -ev : ev;
    }
    if (nsig == 0) { r.number = neg ? -0.0 : 0.0; return r; }
    if (sticky) { buf[k++] = '1'; --dexp; }
    if (dexp > 100000000LL) dexp = 100000000LL;
    if (dexp < -100000000LL) dexp = -100000000LL;
    std::snprintf(buf + k, sizeof(buf) - k, "e%lld", dexp);
    const double v = std::strtod(buf, nullptr);
    r.number = neg ? -v : v;
    return r;
}
