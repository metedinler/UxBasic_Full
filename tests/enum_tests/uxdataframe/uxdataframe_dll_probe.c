#include <stdio.h>
#include <stdlib.h>
#include "../../runtime_ext/uxdataframe/uxdataframe.h"

int main(void) {
    FILE* f = fopen("uxb/dist/runtime_ext/uxdf_probe.csv", "w");
    if (!f) return 2;
    fprintf(f, "id,x,y,grp\n1,1.0,2.0,A\n2,2.0,4.0,A\n3,3.0,6.0,B\n");
    fclose(f);

    printf("duckdb_available=%d\n", uxdf_duckdb_available());
    printf("duckdb_version=%s\n", uxdf_duckdb_version());
    void* df = uxdf_load_csv("uxb/dist/runtime_ext/uxdf_probe.csv", 1);
    if (!df) { printf("load failed: %s\n", uxdf_last_error(NULL)); return 3; }
    printf("rows=%lld cols=%d\n", uxdf_row_count(df), uxdf_col_count(df));
    printf("col0=%s col1=%s\n", uxdf_col_name(df,0), uxdf_col_name(df,1));
    printf("cell=%f text=%s\n", uxdf_get_f64(df,1,2), uxdf_get_text(df,0,3));
    void* q = uxdf_query(df, "SELECT grp, AVG(y) AS my FROM uxdf_1 GROUP BY grp ORDER BY grp");
    // Query table name is unknown to the user, so also test wrapper helpers.
    void* h = uxdf_head(df, 2);
    printf("head_rows=%lld\n", uxdf_row_count(h));
    void* m = uxdf_to_f64_matrix(uxdf_select(df, "x,y"));
    if (m) {
        printf("matrix=%lldx%d first=%f\n", uxdf_matrix_rows(m), uxdf_matrix_cols(m), uxdf_matrix_get(m,0,0));
        uxdf_matrix_free(m);
    }
    if (q) uxdf_free(q);
    if (h) uxdf_free(h);
    uxdf_to_csv(df, "uxb/dist/runtime_ext/uxdf_out.csv");
    uxdf_free(df);
    return 0;
}
