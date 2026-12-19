#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "../../runtime_ext/uxjsruntime/uxjsrt.h"
int main(void) {
    int rt = uxjs_runtime_create(), ctx = uxjs_context_create(rt);
    assert(uxjs_install_native_host(ctx));
    assert(rt && ctx && uxjs_runtime_set_time_limit_ms(rt, 50));
    assert(uxjs_eval(ctx, "function add(a,b){return a+b;} function slow(){return {toJSON(){while(true){}}}}", "case", 0));
    int value = uxjs_call_json(ctx, "add", "[2,3]");
    assert(value && !strcmp(uxjs_result_json(ctx, value), "5"));
    assert(uxjs_result_free(ctx, value));
    value = uxjs_call_json(ctx, "slow", "[]");
    assert(value && !*uxjs_result_json(ctx, value));
    assert(uxjs_result_free(ctx, value));
    assert(!uxjs_eval(ctx, "while(true){}", "case", 0));
    assert(uxjs_eval(ctx, "1+2", "case", 0));
    assert(uxjs_context_free(ctx));
    assert(uxjs_runtime_free(rt));
    puts("183 PASS");
}
