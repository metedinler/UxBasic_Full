#include <stdio.h>
#include "../../runtime_ext/uxstats2/uxstats2.h"
static void push(void*h,double v){ uxstats2_vec_push(h,v); }
int main(void){
    void *x=uxstats2_vec_create(16), *y=uxstats2_vec_create(16), *g=uxstats2_vec_create(16), *e=uxstats2_vec_create(16);
    if(!x||!y||!g||!e) return 2;
    for(int i=0;i<8;i++){ push(x,(double)(i+1)); push(y,(double)(2*(i+1)+1)); push(g,i<4?1.0:2.0); push(e,(i%2==0)?0.4:-0.2); }
    printf("version=%d\n", uxstats2_version());
    printf("one_t_p=%.6f\n", uxstats2_one_sample_t_p(x, 4.0));
    printf("welch_p=%.6f\n", uxstats2_welch_t_p(x,y));
    printf("pooled_p=%.6f\n", uxstats2_pooled_t_p(x,y));
    printf("paired_p=%.6f\n", uxstats2_paired_t_p(x,y));
    printf("z_p=%.6f\n", uxstats2_one_sample_z_p(x,4.0,2.0));
    printf("prop_p=%.6f\n", uxstats2_one_prop_z_p(55,100,0.50));
    printf("fvar_p=%.6f\n", uxstats2_f_variance_p(x,y));
    printf("chisq2x2_p=%.6f\n", uxstats2_chisq_2x2_p(10,20,20,10));
    printf("anova_f=%.6f p=%.6f\n", uxstats2_anova_oneway_f(x,g), uxstats2_anova_oneway_p(x,g));
    printf("posthoc_bonf=%.6f q=%.6f scheffe=%.6f\n", uxstats2_posthoc_bonferroni_t_p(x,g,1.0,2.0,1), uxstats2_posthoc_tukey_q(x,g,1.0,2.0), uxstats2_posthoc_scheffe_f(x,g,1.0,2.0));
    printf("cov=%.6f corr=%.6f vif=%.6f\n", uxstats2_covariance_samp(x,y), uxstats2_correlation(x,y), uxstats2_vif_pair(x,y));
    printf("reg_slope=%.6f r2=%.6f fp=%.6f\n", uxstats2_regression_slope(x,y), uxstats2_regression_r2(x,y), uxstats2_regression_f_p(x,y));
    printf("dw=%.6f bg_p=%.6f\n", uxstats2_durbin_watson(e), uxstats2_breusch_godfrey_p(e,1));
    printf("adf=%.6f adf_p=%.6f\n", uxstats2_adf_stat(x), uxstats2_adf_p_approx(x));
    printf("ancova_p=%.6f hotelling_p=%.6f\n", uxstats2_ancova_binary_p(y,x,g,1.0,2.0), uxstats2_hotelling_p_2d(x,y,g,1.0,2.0));
    uxstats2_vec_free(x); uxstats2_vec_free(y); uxstats2_vec_free(g); uxstats2_vec_free(e); return 0;
}
