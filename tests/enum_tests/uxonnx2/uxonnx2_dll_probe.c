#include <stdio.h>
#include "../../runtime_ext/uxonnx2/uxonnx2.h"
int main(int argc, char **argv) {
    const char *dep = argc > 1 ? argv[1] : "uxb\\dist\\runtime_ext\\deps\\uxonnx2";
    printf("init=%d\n", uxonnx2_init(dep));
    printf("version=%s\n", uxonnx2_version());
    printf("directml=%d cuda=%d\n", uxonnx2_provider_available(1), uxonnx2_provider_available(2));
    void *t = uxonnx2_tensor_create_2d(UXONNX2_DTYPE_F32, 1, 4);
    if(!t) { printf("tensor failed: %s\n", uxonnx2_last_error()); return 2; }
    uxonnx2_tensor_set_f64(t, 0, 1.25);
    uxonnx2_tensor_set_f64(t, 3, 9.5);
    printf("rank=%lld count=%lld v0=%f v3=%f\n", uxonnx2_tensor_rank(t), uxonnx2_tensor_count(t), uxonnx2_tensor_get_f64(t,0), uxonnx2_tensor_get_f64(t,3));
    uxonnx2_tensor_free(t);
    if(argc > 2) {
        void *s = uxonnx2_session_create_advanced(argv[2], UXONNX2_PROVIDER_CPU, 1, 0, 2);
        printf("session=%p err=%s\n", s, uxonnx2_last_error());
        if(s) { printf("inputs=%lld outputs=%lld\n", uxonnx2_session_input_count(s), uxonnx2_session_output_count(s)); uxonnx2_session_free(s); }
    }
    return 0;
}
