#include <stdio.h>
#include "../../runtime_ext/uxstats/uxstats.h"

int main(void) {
    void *x = uxstats_vec_create(8);
    void *y = uxstats_vec_create(8);
    if (!x || !y) return 2;

    uxstats_vec_push(x, 1.0); uxstats_vec_push(y, 2.0);
    uxstats_vec_push(x, 2.0); uxstats_vec_push(y, 4.0);
    uxstats_vec_push(x, 3.0); uxstats_vec_push(y, 6.0);
    uxstats_vec_push(x, 4.0); uxstats_vec_push(y, 8.0);

    printf("version=%d\n", uxstats_version());
    printf("count=%d\n", uxstats_vec_count(x));
    printf("mean=%.6f\n", uxstats_vec_mean(x));
    printf("stddev_samp=%.6f\n", uxstats_vec_stddev_samp(x));
    printf("median=%.6f\n", uxstats_vec_median(x));
    printf("p75=%.6f\n", uxstats_vec_percentile(x, 75.0));
    printf("corr=%.6f\n", uxstats_vec_correlation(x, y));
    printf("slope=%.6f\n", uxstats_vec_regression_slope(x, y));
    printf("intercept=%.6f\n", uxstats_vec_regression_intercept(x, y));
    printf("r2=%.6f\n", uxstats_vec_regression_r2(x, y));

    uxstats_vec_free(x);
    uxstats_vec_free(y);
    return 0;
}
