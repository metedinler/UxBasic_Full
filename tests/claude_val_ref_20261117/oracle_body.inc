struct UxbValResult {
    bool radix = false;
    int64_t bits = 0;
    double number = 0.0;
};

UxbValResult uxb_val_parse(const char* value) {
    UxbValResult r;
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
        uint64_t acc = 0;
        for (const char* q = p + 2; *q; ++q) {
            int digit = -1;
            if (*q >= '0' && *q <= '9') digit = *q - '0';
            else if (*q >= 'a' && *q <= 'f') digit = *q - 'a' + 10;
            else if (*q >= 'A' && *q <= 'F') digit = *q - 'A' + 10;
            if (digit < 0 || digit >= base) break;
            acc = acc * static_cast<uint64_t>(base) + static_cast<uint64_t>(digit);
        }
        r.radix = true;
        r.bits = static_cast<int64_t>(acc);
        r.number = static_cast<double>(r.bits);
        return r;
    }
    std::string clean;
    const char* q = p;
    if (*q == '+' || *q == '-') clean.push_back(*q++);
    std::size_t digits = 0;
    while (*q >= '0' && *q <= '9') { clean.push_back(*q++); ++digits; }
    if (*q == '.') {
        clean.push_back(*q++);
        while (*q >= '0' && *q <= '9') { clean.push_back(*q++); ++digits; }
    }
    if (digits == 0) return r;
    if (*q == 'e' || *q == 'E' || *q == 'd' || *q == 'D') {
        const char* x = q + 1;
        std::string exponent = "e";
        if (*x == '+' || *x == '-') exponent.push_back(*x++);
        std::size_t expDigits = 0;
        while (*x >= '0' && *x <= '9') { exponent.push_back(*x++); ++expDigits; }
        if (expDigits > 0) clean += exponent;
    }
    r.number = std::strtod(clean.c_str(), nullptr);
    return r;
}
