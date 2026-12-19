#include <stddef.h>
static int calls;
__declspec(dllexport) int fixture_count(void) { return calls; }
__declspec(dllexport) void *fixture_item(void) { ++calls; return &calls; }
__declspec(dllexport) const char *fixture_text(void) { return "ok"; }
__declspec(dllexport) const char *fixture_empty(void) { return NULL; }
