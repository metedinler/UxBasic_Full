#include <stdio.h>
#include "../../runtime_ext/uxgraph/uxgraph.h"

int main(void) {
    void *g = uxgraph_create(5, 0);
    if (!g) return 2;
    uxgraph_add_edge(g, 0, 1);
    uxgraph_add_edge(g, 1, 2);
    uxgraph_add_edge(g, 2, 3);
    uxgraph_add_edge(g, 3, 4);
    uxgraph_add_edge(g, 4, 0);

    printf("v=%d e=%d directed=%d\n", uxgraph_vcount(g), uxgraph_ecount(g), uxgraph_is_directed(g));
    printf("degree0=%d\n", uxgraph_degree(g, 0));
    printf("dist0to3=%d\n", uxgraph_shortest_distance(g, 0, 3));
    printf("connected=%d comps=%d density=%.6f\n", uxgraph_is_connected(g), uxgraph_components_count(g), uxgraph_density(g));

    void *deg = uxgraph_degree_vector(g, 0);
    if (deg) {
        printf("degree_vector_count=%d first=%.0f\n", uxgraph_vec_count(deg), uxgraph_vec_get(deg, 0));
        uxgraph_vec_free(deg);
    }

    uxgraph_free(g);
    return 0;
}
