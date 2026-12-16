#include <stdio.h>
#include "../../runtime_ext/uxcollections/uxcollections.h"
int main(void){
    void* l=uxc_list_new(); uxc_list_push_f64(l,1.5); uxc_list_push_f64(l,2.5); printf("list_count=%lld list0=%.3f\n",(long long)uxc_list_count(l),uxc_list_get_f64(l,0)); uxc_list_free(l);
    void* s=uxc_stack_new(); uxc_stack_push_f64(s,7.0); printf("stack_pop=%.3f\n",uxc_stack_pop_f64(s)); uxc_stack_free(s);
    void* q=uxc_queue_new(); uxc_queue_push_f64(q,3.0); uxc_queue_push_f64(q,4.0); printf("queue_pop=%.3f\n",uxc_queue_pop_f64(q)); uxc_queue_free(q);
    void* d=uxc_dict_new(); uxc_dict_set_f64(d,"a",9.0); printf("dict_has=%d dict_a=%.3f\n",uxc_dict_has(d,"a"),uxc_dict_get_f64(d,"a")); uxc_dict_free(d);
    void* set=uxc_set_new(); uxc_set_add(set,"mete"); printf("set_contains=%d\n",uxc_set_contains(set,"mete")); uxc_set_free(set);
    void* t=uxc_tree_new(); uxc_tree_set_f64(t,"b",2.0); uxc_tree_set_f64(t,"a",1.0); printf("tree_a=%.3f\n",uxc_tree_get_f64(t,"a")); uxc_tree_free(t);
    return 0;
}
