#include "../uxb_runtime.h"
#include <cstdio>

#define CHECK(expr) do { if (!(expr)) { \
    std::fprintf(stderr, "line %d failed: %s (%s)\n", __LINE__, #expr, uxb_last_error()); \
    return 1; } } while (false)

static int UXB_RT_CDECL tick(int id, int input, int* output, void* context) {
    ++*static_cast<int*>(context);
    *output = id + input;
    return UXB_RT_SUCCESS;
}

int main() {
    CHECK(uxb_rt_init());
    int calls[UXB_RT_MAX_SLOTS] = {};
    int value = 0;
    for (int id = 0; id < UXB_RT_MAX_SLOTS; ++id) {
        CHECK(uxb_task_register(id, UXB_RT_TASK_EVENT, "Tick"));
        CHECK(uxb_task_set_callback(id, tick, &calls[id]));
    }
    for (int id = 0; id < UXB_RT_MAX_SLOTS; ++id) {
        CHECK(uxb_slot_off(id));
        CHECK(!uxb_task_trigger(id, 1, &value));
        CHECK(uxb_slot_on(id));
        CHECK(!uxb_slot_bind(id, 0, "Invalid"));
        CHECK(!uxb_task_register(id, UXB_RT_TASK_EVENT, ""));
        CHECK(uxb_task_trigger(id, 2, &value));
        CHECK(value == id + 2 && calls[id] == 1);

        CHECK(uxb_slot_bind(id, UXB_RT_TASK_EVENT, "New"));
        CHECK(!uxb_task_trigger(id, 3, &value));
        CHECK(calls[id] == 1);
        int fresh = 0;
        CHECK(uxb_task_set_callback(id, tick, &fresh));
        CHECK(uxb_task_trigger(id, 4, &value));
        CHECK(value == id + 4 && fresh == 1 && calls[id] == 1);
        CHECK(uxb_task_register(id, UXB_RT_TASK_EVENT, "New"));
        CHECK(!uxb_task_trigger(id, 5, &value));
        CHECK(fresh == 1);
    }
    CHECK(uxb_rt_shutdown());
    std::puts("PASS 256 rebindings, OFF/ON, invalid and same-name registrations");
}
