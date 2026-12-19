#include "uxffi.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
extern uint64_t uxffi_probe_owned_buffers(void);
extern uint64_t uxffi_probe_active_calls(void);
static char err[256];
static int invoke(const char *name, int kind, uint64_t *out) {
    return uxffi_invoke10("fixture.dll", name, kind, 0, NULL, NULL, NULL,
                          out, NULL, err, sizeof(err));
}
int main(void) {
    uint64_t a, b, c;
    char text[4];
    assert(!invoke("fixture_item", UXFFI_PTR, NULL));
    assert(strstr(err, "destination"));
    assert(invoke("fixture_empty", UXFFI_STRPTR, &a) && !a);
    assert(invoke("fixture_item", UXFFI_PTR, &a) && a);
    assert(invoke("fixture_text", UXFFI_STRPTR, &b) && b);
    assert(uxffi_probe_owned_buffers() == 1);
    assert(!invoke("fixture_item", UXFFI_PTR, &c) && !c);
    assert(strstr(err, "table is full"));
    assert(invoke("fixture_count", UXFFI_I32, &c) && c == 1);
    assert(uxffi_copy_string(b, text, sizeof(text)) && strcmp(text, "ok") == 0);
    assert(!uxffi_probe_owned_buffers());
    assert(invoke("fixture_item", UXFFI_PTR, &c) && c && c != b);
    assert(!uxffi_release_handle(b));
    assert(uxffi_release_handle(a) && uxffi_release_handle(c));
    assert(!uxffi_probe_active_calls());
    uxffi_shutdown();
    puts("PASS FFI reservation, null, capacity, release and reuse");
}
