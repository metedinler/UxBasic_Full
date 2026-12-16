#include <stdio.h>
#include "../../runtime_ext/uxonnx/uxonnx.h"

int main(int argc, char **argv) {
    const char *dep_dir = argc > 1 ? argv[1] : "uxb\\dist\\runtime_ext\\deps\\uxonnx";
    if (!uxonnx_global_init(dep_dir)) {
        printf("INIT_ERROR=%s\n", uxonnx_last_error(NULL));
        return 2;
    }
    printf("ORT_VERSION=%s\n", uxonnx_runtime_version());
    void *t = uxonnx_tensor_create_2d_f32(1, 3);
    if (!t) return 3;
    uxonnx_tensor_set_f32(t, 0, 1.0);
    uxonnx_tensor_set_f32(t, 1, 2.0);
    uxonnx_tensor_set_f32(t, 2, 3.0);
    printf("TENSOR_COUNT=%lld FIRST=%.3f LAST=%.3f\n", uxonnx_tensor_count(t), uxonnx_tensor_get_f32(t,0), uxonnx_tensor_get_f32(t,2));
    uxonnx_tensor_free(t);
    if (argc > 2) {
        void *s = uxonnx_session_create(argv[2], 1);
        if (!s) { printf("SESSION_ERROR=%s\n", uxonnx_last_error(NULL)); return 4; }
        printf("INPUTS=%lld OUTPUTS=%lld\n", uxonnx_input_count(s), uxonnx_output_count(s));
        printf("INPUT0=%s OUTPUT0=%s\n", uxonnx_input_name(s,0), uxonnx_output_name(s,0));
        uxonnx_session_free(s);
    }
    return 0;
}
