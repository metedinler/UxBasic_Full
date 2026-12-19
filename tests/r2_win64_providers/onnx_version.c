#include "uxonnx.h"
#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    if (!uxonnx_global_init(NULL)) {
        puts(uxonnx_last_error(NULL));
        return 2;
    }
    const char *version = uxonnx_runtime_version();
    if (!version) return 3;
    puts(version);
    return strcmp(version, argv[1]) != 0;
}
