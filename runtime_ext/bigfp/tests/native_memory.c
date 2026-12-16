/* Linux peak RSS probe. Run each workload in a separate process. */
#include "uxb_bigi_gmp.h"
#include <sys/resource.h>
#include <stdio.h>
#include <assert.h>
#include <string.h>

int main(int argc, char **argv) {
    int managed = argc == 3 && !strcmp(argv[2],"collect");
    if ((!managed && argc != 2) || (strcmp(argv[1],"distinct") && strcmp(argv[1],"repeated"))) return 2;
    int distinct = !strcmp(argv[1],"distinct");
    const char *one = __uxb_rt_big_native_init("BIGI","1",0);
    const char *value = one, *saved = NULL;
    int reclaimed = 0;
    for (int i=0; i<200000; ++i) {
        value = __uxb_rt_big_native_binop("BIGI",1,distinct ? value : one,one,0);
        assert(value);
        if (i == 100) saved = value;
        if (managed) {
            const void *roots[] = {one, saved, value};
            reclaimed += __uxb_rt_big_collect(roots, 3);
        }
    }
    assert(!strcmp(saved,distinct ? "102" : "2"));
    assert(!strcmp(value,distinct ? "200001" : "2"));
    if (managed && distinct) assert(reclaimed >= 199745);
    struct rusage usage;
    if (getrusage(RUSAGE_SELF,&usage)) return 1;
    printf("%s %ld KiB reclaimed=%d\n",argv[1],usage.ru_maxrss,reclaimed);
}
