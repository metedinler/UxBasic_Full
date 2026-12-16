#include "uxb_bigi_gmp.h"
#include <pthread.h>
#include <assert.h>
#include <string.h>
static const char *one;
static void *run(void *arg){
    (void)arg;
    for(int i=0;i<500;i++){
        const char *x=__uxb_rt_big_native_binop("BIGF",1,one,"1",0);
        assert(x && !strcmp(x,"2"));
        assert(__uxb_rt_big_native_cmp("BIGF",x,one,0)==1);
    }
    return NULL;
}
int main(void){
    one=__uxb_rt_big_native_init("BIGF","1",128);
    pthread_t jobs[8];
    for(int i=0;i<8;i++) assert(!pthread_create(&jobs[i],NULL,run,NULL));
    for(int i=0;i<8;i++) assert(!pthread_join(jobs[i],NULL));
}
