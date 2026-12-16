#include "uxcobol_rt.h"

#include <stdio.h>
#include <string.h>

void uxcobol_text_init(char *dst, size_t width, const char *src) {
    size_t n = src ? strlen(src) : 0;
    if (n > width) n = width;
    memset(dst, ' ', width);
    if (n) memcpy(dst, src, n);
    dst[width] = '\0';
}

void uxcobol_text_move(char *dst, size_t width, const char *src, size_t src_width) {
    size_t n = src_width < width ? src_width : width;
    memset(dst, ' ', width);
    if (n) memcpy(dst, src, n);
    dst[width] = '\0';
}

void uxcobol_display_text(const char *src, size_t width) {
    fwrite(src, 1, width, stdout);
}

void uxcobol_display_i64(int64_t value) {
    printf("%lld", (long long)value);
}

void uxcobol_display_end(void) {
    putchar('\n');
}

int64_t uxcobol_accept_i64(void) {
    long long value = 0;
    if (scanf("%lld", &value) != 1) return 0;
    return (int64_t)value;
}

void uxcobol_accept_text(char *dst, size_t width) {
    char buffer[4096];
    if (!fgets(buffer, sizeof(buffer), stdin)) {
        uxcobol_text_init(dst, width, "");
        return;
    }
    buffer[strcspn(buffer, "\r\n")] = '\0';
    uxcobol_text_init(dst, width, buffer);
}
