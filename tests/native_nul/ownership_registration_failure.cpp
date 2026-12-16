// Link this translation unit with the other runtime sources, not mir.cpp twice.
// Inject a real std allocator failure at the map node allocation. The source
// and ownership registry are the production implementation, not a test copy.
#include <new>
#include <cstdlib>
static bool fail_next_new = false;
void* operator new(std::size_t size) {
    if (fail_next_new) { fail_next_new = false; throw std::bad_alloc(); }
    if (void* p = std::malloc(size)) return p;
    throw std::bad_alloc();
}
void operator delete(void* p) noexcept { std::free(p); }
void operator delete(void* p, std::size_t) noexcept { std::free(p); }
#ifndef UXB_OWNERSHIP_RUNTIME_SOURCE
#define UXB_OWNERSHIP_RUNTIME_SOURCE "../../native/uxb_runtime/uxb_runtime_mir.cpp"
#endif
#include UXB_OWNERSHIP_RUNTIME_SOURCE
static const char* destination = nullptr;
static const char* original = nullptr;
static void inspect_after_failure() {
    // The failure path must release the registry mutex before exit handlers.
    // Never dereference possibly freed old storage in the baseline probe.
    if (!owned_text_mutex.try_lock()) {
        std::fputs("FAIL: ownership mutex retained at fatal exit\n", stderr);
        std::_Exit(9);
    }
    std::lock_guard<std::mutex> lock(owned_text_mutex, std::adopt_lock);
    const auto it = owned_texts().find(original);
    if (fail_next_new || destination != original || it == owned_texts().end() ||
        it->second.owner != &destination || owned_texts().size() != 1) {
        std::fputs("FAIL: original ownership lost\n", stderr);
        std::_Exit(9);
    }
    std::fputs("PASS: original ownership retained after allocation failure\n", stderr);
}
int main(int argc, char**) {
    std::set_terminate([] {
        std::fputs("FAIL: uncaught ownership allocation failure\n", stderr);
        std::_Exit(9);
    });
    if (__uxb_rt_str_store(&destination, "old") != 1) return 3;
    original = destination;
    std::atexit(inspect_after_failure);
    // Small strings use SSO; malloc(copy) is independent of operator new.
    // The next C++ allocation is the ownership map's new node.
    fail_next_new = true;
    __uxb_rt_str_store(&destination, argc > 1
        ? "a long source that requires allocating the snapshot before registration"
        : "new");
    return 4; // must terminate through the runtime diagnostic, not escape
}
