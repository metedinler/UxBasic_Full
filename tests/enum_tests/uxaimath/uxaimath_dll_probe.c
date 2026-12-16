#include <stdio.h>
#include <math.h>
#include "../../runtime_ext/uxaimath/uxaimath.h"
int main(void) {
    double x[4] = {-1.0, 0.0, 1.0, 2.0};
    double y[4] = {0};
    uxaimath_softmax_f64(x, y, 4);
    printf("backend=%s\n", uxaimath_backend());
    printf("sigmoid0=%f\n", uxaimath_sigmoid(0.0));
    printf("softmax_sum=%f\n", y[0]+y[1]+y[2]+y[3]);
    double yt[3] = {1.0,0.0,1.0};
    double yp[3] = {0.9,0.2,0.7};
    printf("mse=%f\n", uxaimath_mse_f64(yt, yp, 3));
    double w[6] = {1,2,3,4,5,6};
    double b[2] = {0.5, -0.5};
    double in[3] = {1,1,1};
    double out[2] = {0};
    uxaimath_dense_forward_f64(in,w,b,out,3,2);
    printf("dense=%f,%f\n", out[0], out[1]);
    return 0;
}
