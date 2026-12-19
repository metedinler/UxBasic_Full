#include "uxjsrt.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    int runtime = uxjs_runtime_create();
    int ctx = uxjs_context_create(runtime);
    assert(ctx && uxjs_install_native_host(ctx));
    assert(uxjs_runtime_set_time_limit_ms(runtime, 25));
    assert(uxjs_eval(ctx,
        "function answer(){return 42} function delayed(){return Promise.resolve(42)}"
        "function work(){let n=0;for(let i=0;i<50000000;i++)n+=i;return n}"
        "function report(){return {toJSON:work}}",
        "deadline.js", 0));
    int report = uxjs_call_json(ctx, "report", "[]");
    assert(report);
    assert(!*uxjs_result_json(ctx, report));
    assert(*uxjs_last_error(ctx));
    assert(uxjs_result_free(ctx, report));
    assert(!uxjs_call_json(ctx, "work", "[]"));
    assert(*uxjs_last_error(ctx));
    int answer = uxjs_call_json(ctx, "answer", "[]");
    assert(answer && strcmp(uxjs_result_json(ctx, answer), "42") == 0);
    assert(uxjs_result_free(ctx, answer));
    int delayed = uxjs_call_json_await(ctx, "delayed", "[]", 10);
    assert(delayed && strcmp(uxjs_result_json(ctx, delayed), "42") == 0);
    assert(uxjs_result_free(ctx, delayed));
    assert(uxjs_context_free(ctx));
    assert(uxjs_runtime_free(runtime));
    puts("PASS QuickJS call, encoding deadline, recovery and await");
    return 0;
}
