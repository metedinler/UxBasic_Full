#include <windows.h>
#include <stdio.h>
#include <string.h>
int main(int argc, char **argv) {
    if (argc != 2 || strcmp(argv[1], "two words")) return 1;
    for (int i=0; i<300; ++i) {
        if (GetFileAttributesA("parent.txt") != INVALID_FILE_ATTRIBUTES) {
            FILE *file=fopen("child.txt","w");
            if(!file) return 2;
            fprintf(file,"%lu\n",(unsigned long)GetCurrentProcessId());
            return fclose(file);
        }
        Sleep(10);
    }
    return 3;
}
