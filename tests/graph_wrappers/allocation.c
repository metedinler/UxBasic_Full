/* Inject failure during edge growth. Compile this test alone. */
#include <assert.h>
#include <stdlib.h>
static int fail_after;
static void *test_realloc(void *p, size_t n) {
    if (fail_after && --fail_after == 0) return NULL;
    return realloc(p, n);
}
#define realloc test_realloc
#include "../../runtime_ext/uxgraph/uxgraph_igraph.c"
#undef realloc

int main(void) {
    void *g = uxgraph_make_path(17, 0);
    assert(g && uxgraph_ecount(g) == 16);
    for (int i = 1; i <= 2; ++i) {
        fail_after = i;
        assert(!uxgraph_add_edge(g, 0, 16));
        assert(uxgraph_ecount(g) == 16);
        assert(uxgraph_shortest_distance(g, 16, 0) == 16);
    }
    assert(uxgraph_add_edge(g, 0, 16));
    assert(uxgraph_shortest_distance(g, 16, 0) == 1);
    uxgraph_free(g);
    fail_after = 2;
    assert(!uxgraph_make_complete(5, 0));
    return 0;
}
