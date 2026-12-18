#include "uxb_bigfp.h"
#include "uxb_bigi_gmp.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int (*size)(void);
    void *(*init)(int);
    void (*release)(void *);
    int (*precision)(void *);
    int (*parse)(const char *, void *);
    void (*format)(void *, char *, int);
    void (*copy)(void *, void *);
    void (*ops[4])(void *, void *, void *);
    int (*cmp)(void *, void *);
} Api;

#define API(p,prec,cmp) {p##_handle_size,p##_init,p##_free,prec,p##_from_str,p##_to_str, \
    p##_copy,{p##_add,p##_sub,p##_mul,p##_div},cmp}

static void check_native(void) {
    int status = -1;
    assert(!__uxb_rt_big_native_init_checked("BALL", "0.1 +/- 0", 150000, &status));
    assert(status == UXB_BALL_SHORT_BUFFER);
    const char *exact = __uxb_rt_big_native_init_checked("BALL", "1", 150000, &status);
    assert(exact && !strcmp(exact, "1 +/- 0") && status == UXB_BIG_OK);
    assert(!__uxb_rt_big_native_binop_checked("BALL", 4, "1", "1 +/- 1", &status));
    assert(status == UXB_BALL_ZERO_DIVISOR);
    assert(!__uxb_rt_big_native_binop_checked("BALL", 4, "1", "0", &status));
    assert(status == UXB_BALL_ZERO_DIVISOR);
    const char *point = __uxb_rt_big_native_binop_checked("BALL", 4, "4", "2", &status);
    assert(point && !strcmp(point, "2 +/- 0") && status == UXB_BIG_OK);
    assert(!__uxb_rt_big_native_binop_checked("BALL", 4, "bad", "2", &status));
    assert(status != UXB_BALL_ZERO_DIVISOR);
    const char *a = __uxb_rt_big_native_init("BIGF", "1", 128);
    const char *b = __uxb_rt_big_native_init("BIGF", "3", 128);
    const char *q = __uxb_rt_big_native_binop("BIGF", 4, a, b, 0);
    assert(q && !strcmp(q, "0.3333333333333333333333333333333333333338"));
    const char *tiny = __uxb_rt_big_native_init("BIGF", "1e-90", 384);
    const char *larger = __uxb_rt_big_native_binop("BIGF", 1, a, tiny, 0);
    assert(__uxb_rt_big_native_cmp("BIGF", larger, a, 0) == 1);
    assert(__uxb_rt_big_native_cmp("BIGD", larger, a, 0) == 2);
    assert(!__uxb_rt_big_native_binop("BIGF", 4, a, "0", 0));
    assert(!__uxb_rt_big_native_binop("BIGF", 6, a, b, 0));
    const char *d1 = __uxb_rt_big_native_init("BIGD", "1.001", 2);
    const char *d2 = __uxb_rt_big_native_init("BIGD", "1.002", 2);
    assert(d1 && d2 && !strcmp(d1, d2));
    assert(__uxb_rt_big_native_cmp("BIGD", d1, d2, 0) == -1);
    const char *saved = __uxb_rt_big_native_init("BIGI", "42", 0);
    assert(saved && saved == __uxb_rt_big_native_init("BIGINT", "042", 0));
    assert(__uxb_rt_big_native_cmp("BIGD", saved, "42", 0) == 2);
    const char *sum = saved;
    for (int i=0; i<8192; ++i) {
        sum = __uxb_rt_big_native_binop("BIGI", 1, sum, "1", 0);
        assert(sum);
    }
    const void *roots[] = {saved, sum, larger, q, b, saved};
    assert(__uxb_rt_big_collect(roots, 6) > 8000);
    assert(__uxb_rt_big_collect(roots, 6) == 0);
    assert(!strcmp(saved, "42") && !strcmp(sum, "8234"));
    assert(__uxb_rt_big_native_cmp("BIGF", larger, "1", 0) == 1);
    assert(!strcmp(__uxb_rt_big_native_binop("BIGF", 3, q, b, 0), "1"));
}

int main(void) {
    check_native();
    Api api[] = {API(uxb_bigf,uxb_bigf_precision,uxb_bigf_cmp),
                 API(uxb_bigd,uxb_bigd_precision_digits,uxb_bigd_cmp),
                 API(uxb_ball,uxb_ball_precision,uxb_ball_cmp_mid)};
    char buf[512];
    assert(uxb_big_runtime_version() == 1);
    for (int i=0; i<3; ++i) {
        Api f=api[i];
        void *a=f.init(128), *b=f.init(128), *r=f.init(128);
        assert(a && b && r && f.size()==sizeof(void*) && f.precision(a)==128);
        assert(!f.parse("bad",a) && f.parse("12",a) && f.parse("3",b));
        assert(f.cmp(a,b)>0);
        f.copy(a,r);
        assert(!f.cmp(a,r));
        const char *expected[]={"15","9","36","4"};
        for (int j=0;j<4;++j) {
            f.ops[j](a,b,r);
            f.format(r,buf,sizeof buf);
            assert(f.parse(buf,r));
            assert(f.parse(expected[j],b) && !f.cmp(r,b));
            assert(f.parse("3",b));
        }
        if (i==2) assert(!f.parse("4 +/- -1",r));
        f.release(a); f.release(b); f.release(r);
    }
    void *a=uxb_bigi_init(), *b=uxb_bigi_init(), *r=uxb_bigi_init();
    assert(uxb_bigi_from_str(a,"17",10) && uxb_bigi_from_str(b,"5",10));
    assert(uxb_bigi_cmp(a,b)>0);
    int (*ops[])(void*,void*,void*)={uxb_bigi_add,uxb_bigi_sub,uxb_bigi_mul,uxb_bigi_tdiv_q,uxb_bigi_mod};
    const char *values[]={"22","12","85","3","2"};
    for(int j=0;j<5;++j) {
        assert(ops[j](r,a,b) && uxb_bigi_to_str(r,buf,sizeof buf,10));
        assert(!strcmp(buf,values[j]));
    }
    uxb_bigi_free(a); uxb_bigi_free(b); uxb_bigi_free(r);
    const char *kinds[]={"BIGI","BIGF","BIGD","BALL"};
    for(int i=0;i<4;++i) {
        const char *k=kinds[i];
        void *h=__uxb_rt_biginit(k,"9007199254740993",128);
        assert(h && __uxb_rt_big_to_str(k,h,buf,sizeof buf));
        assert(__uxb_rt_big_cmp_text(k,buf,"9007199254740992",128)>0);
        __uxb_rt_big_free(k,h);
        const char *x=__uxb_rt_biginit_text(k,"12",128);
        assert(x);
        const char *y=__uxb_rt_big_binop_text(k,4,x,"2",128);
        assert(y && !strcmp(y,i==3?"6 +/- 0":"6"));
        assert(!__uxb_rt_big_binop_text(k,4,x,"-0",128));
        free((void*)x); free((void*)y);
    }
    void *x = uxb_ball_init(256), *y = uxb_ball_init(64);
    assert(uxb_ball_from_str("7.1",x));
    uxb_ball_to_str(x,buf,sizeof buf);
    assert(strstr(buf," +/- 0") != NULL);
    assert(uxb_ball_from_str("4 +/- 1",x));
    uxb_ball_copy(x,y);
    assert(!uxb_ball_equal_exact(x,y));
    assert(uxb_ball_equal_exact(x,x));
    void *z = uxb_ball_init(256);
    assert(uxb_ball_from_str("4 +/- 2",z) && !uxb_ball_equal_exact(x,z));
    uxb_ball_free(z);
    uxb_ball_mul(x,y,x);
    uxb_ball_to_str(x,buf,sizeof buf);
    assert(!strcmp(buf,"16 +/- 9"));
    uxb_ball_to_str(x,buf,5);
    assert(!buf[0]);
    assert(__uxb_rt_big_status("BALL",x) == UXB_BALL_SHORT_BUFFER);
    uxb_ball_to_str(x,buf,sizeof buf);
    assert(__uxb_rt_big_status("BALL",x) == UXB_BIG_OK);
    assert(uxb_ball_from_str("-1 +/- 1",y));
    uxb_ball_div(x,y,x);
    uxb_ball_to_str(x,buf,sizeof buf);
    assert(!buf[0] && __uxb_rt_big_status("BALL",x) == UXB_BALL_ZERO_DIVISOR);
    assert(__uxb_rt_big_status("BALL",y) == UXB_BIG_OK);
    assert(uxb_ball_from_str("1",x) && __uxb_rt_big_status("BALL",x) == UXB_BIG_OK);
    uxb_ball_free(x); uxb_ball_free(y);
    puts("PASS BIGI BIGF BIGD BALL");
}
