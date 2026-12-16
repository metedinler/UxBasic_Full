#include <stdio.h>
#include "../../runtime_ext/uxnn2/uxnn2.h"
int main(void){
    uxnn2_seed(1234);
    void* n=uxnn2_network_create(2);
    uxnn2_network_add_dense(n,4,3);
    uxnn2_network_add_dense(n,1,1);
    uxnn2_network_init(n,2,0.0);
    uxnn2_set_optimizer(n,2,0.05);
    uxnn2_set_optimizer_params(n,0.9,0.999,1e-8,0.0);
    double x[8]={0,0, 0,1, 1,0, 1,1};
    double y[4]={0,1,1,0};
    double loss=uxnn2_train_array_mse_ptr(n,x,y,4,2000,1);
    double out[1];
    for(int i=0;i<4;i++){uxnn2_forward_ptr(n,x+i*2,out); printf("xor%d=%f\n",i,out[0]);}
    printf("loss=%f layers=%d outdim=%d\n",loss,uxnn2_network_layer_count(n),uxnn2_network_output_dim(n));
    uxnn2_save(n,"uxb/dist/runtime_ext/uxnn2_xor.uxn2");
    uxnn2_network_free(n);
    void* m=uxnn2_load("uxb/dist/runtime_ext/uxnn2_xor.uxn2");
    if(!m) return 3;
    uxnn2_forward_ptr(m,x+2,out); printf("loaded=%f\n",out[0]);
    uxnn2_network_free(m);
    return 0;
}
