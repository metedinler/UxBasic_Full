#include <assert.h>
#include <stdio.h>
#include <string.h>

/* Each program compiles the extension against the production dependencies. */
#ifdef CHECK_ZSTD
#define UXCOMPRESS_MAX_OUTPUT 8
#include "../../runtime_ext/uxcompress/uxcompress.c"
int main(void) {
    for (int n = 8; n <= 9; n++) {
        uxb_handle src = uxcompress_buffer("123456789", n, 1);
        assert(src);
        const void *data = uxcompress_blob_data(src);
        uint64_t size = uxcompress_blob_size(src);
        assert(!uxdecompress_buffer(data, size, 9));
        assert(strstr(uxcompress_error(), "output limit"));
        uxb_handle out = uxdecompress_buffer(data, size, 0);
        if (n == 8) {
            assert(out && uxcompress_blob_size(out) == 8);
            assert(!memcmp(uxcompress_blob_data(out), "12345678", 8));
            uxcompress_blob_free(out);
        } else {
            assert(!out && strstr(uxcompress_error(), "output limit"));
        }
        uxcompress_blob_free(src);
    }
    puts("PASS Win64 Zstandard boundary and rejection");
}
#elif defined(CHECK_ARCHIVE)
#define UXARCHIVE_MAX_BYTES 8
#define UXARCHIVE_MAX_ENTRIES 2
#include "../../runtime_ext/uxarchive/uxarchive.c"
int main(void) {
    assert(uxarchive_count("ok.zip") == 2);
    assert(uxarchive_extract_all("ok.zip", "ok") == 2);
    assert(uxarchive_extract_all("bytes.zip", "bytes") == -1);
    assert(strstr(uxarchive_error(), "output limit"));
    assert(uxarchive_extract_all("entries.zip", "entries") == -1);
    assert(strstr(uxarchive_error(), "entry limit"));
    puts("PASS Win64 archive extraction and rejection");
}
#elif defined(CHECK_HTTP)
#define UXHTTP_MAX_RESPONSE 8
#include "../../runtime_ext/uxhttp/uxhttp.c"
int main(int argc, char **argv) {
    assert(argc == 2);
    uxb_handle h = uxhttp_open();
    assert(h && uxhttp_set_timeout_ms(h, 3000));
    for (int n = 8; n <= 10; n++) {
        char url[128];
        snprintf(url, sizeof url, "%s/%d", argv[1], n == 10 ? 3 : n);
        assert(uxhttp_set_url(h, url));
        if (n == 9) {
            assert(uxhttp_perform(h) == CURLE_FILESIZE_EXCEEDED);
            assert(!uxhttp_response_size(h) && !*uxhttp_response_text(h));
            assert(strstr(uxhttp_error(h), "response limit"));
        } else {
            assert(!uxhttp_perform(h) && uxhttp_status(h) == 200);
            assert(!strcmp(uxhttp_response_text(h), n == 8 ? "12345678" : "123"));
        }
    }
    uxhttp_close(h);
    puts("PASS Win64 HTTP boundary, rejection and reuse");
}
#endif
