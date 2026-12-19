#include <assert.h>
#define UXZ_MAX_BYTES 131072u
#define UXHTTP_MAX_RESPONSE 8u
#include "../../runtime_ext/uxcompress/uxcompress.c"
#include "../../runtime_ext/uxhttp/uxhttp.c"
int main(void) {
    static unsigned char raw[UXZ_MAX_BYTES+1];
    for (size_t i = 0; i < sizeof raw; i++) raw[i] = (unsigned char)(i*i + i/243);
    uxb_handle h = uxcompress_buffer(raw, UXZ_MAX_BYTES, 1);
    const void *src = uxcompress_blob_data(h);
    size_t n = uxcompress_blob_size(h);
    uxb_handle b = uxdecompress_buffer(src, n, 0);
    assert(b && uxcompress_blob_size(b) == UXZ_MAX_BYTES);
    assert(!memcmp(raw, uxcompress_blob_data(b), UXZ_MAX_BYTES));
    uxcompress_blob_free(b);
    assert(!uxdecompress_buffer(src, n, UXZ_MAX_BYTES+1));
    assert(!uxdecompress_buffer(src, n-1, 0));
    uxcompress_blob_free(h);
    h = uxcompress_buffer(raw, sizeof raw, 1);
    assert(!uxdecompress_buffer(uxcompress_blob_data(h), uxcompress_blob_size(h), 0));
    uxcompress_blob_free(h);
    puts("181 PASS");
    uxhttp_handle req = {0};
    assert(write_memory("abcd", 2, 2, &req) == 4);
    assert(write_memory("efgh", 1, 4, &req) == 4);
    assert(!write_memory("i", 1, 1, &req));
    assert(!write_memory("i", SIZE_MAX, 2, &req));
    assert(req.response_size == 8 && !strcmp(req.response, "abcdefgh"));
    free(req.response);
    puts("182 PASS");
}
