#include <stdio.h>
#include "../../runtime_ext/uxdataset/uxdataset.h"
int main(void){
    void* ds=uxdataset_create(4,2,1);
    if(!ds) return 2;
    for(int r=0;r<4;r++){
        uxdataset_set_x(ds,r,0,(double)r);
        uxdataset_set_x(ds,r,1,(double)(r+1));
        uxdataset_set_y(ds,r,0,(double)(r%2));
    }
    printf("rows=%d input=%d target=%d\n", uxdataset_row_count(ds), uxdataset_input_dim(ds), uxdataset_target_dim(ds));
    void* sc=uxdataset_scaler_fit_standard(ds);
    uxdataset_scaler_transform(sc,ds);
    printf("x00=%.6f\n", uxdataset_get_x(ds,0,0));
    void* train=uxdataset_split_train(ds,0.5,1234);
    void* test=uxdataset_split_test(ds,0.5,1234);
    printf("train=%d test=%d\n", uxdataset_row_count(train), uxdataset_row_count(test));
    void* bl=uxdataset_batch_create(ds,2,1,55);
    while(uxdataset_batch_next(bl)) printf("batch=%d firstx=%.6f\n", uxdataset_batch_rows(bl), uxdataset_batch_get_x(bl,0,0));
    uxdataset_batch_free(bl); uxdataset_free(train); uxdataset_free(test); uxdataset_scaler_free(sc); uxdataset_free(ds);
    return 0;
}
